// Линт макета Pixso: правила, которых нет во встроенных check_layout и query_all_unique_props.
// Только читает: ничего не меняет в файле. Запуск: через eval_script, ОДИН кадр за вызов.
// Готовый текст с подставленными id собирает: python3 -I ~/.claude/skills/pixso-api/scripts/lint.py js <id кадра>
// Правила, серьёзность и почему: ~/.claude/skills/pixso-api/references/lint.md
const FRAME_ID = "__FRAME_ID__";
const KNOWN_COMPONENTS = __KNOWN__;   // имена наборов из манифеста: кадр с таким именем похож на разъединённый экземпляр
// Релиз сценария: --release, иначе номер в начале названия файла Pixso («2.1 Разделение правил FW на секции»)
const RELEASE = "__RELEASE__" || ((/^(\d+(?:\.\d+)*)\b/.exec((pixso.root && pixso.root.name) || "") || [])[1] || "");
const TIME_BUDGET_MS = 20000;         // дальше обход останавливается, ответ помечается partial: большие кадры не валят таймаут
const MAX_EXAMPLES = 6;

const t0 = Date.now();
const root = pixso.getNodeById(FRAME_ID);
if (!root) return { error: "Узел не найден: " + FRAME_ID };

const SERVICE = /^(Frame|Group|Rectangle|Ellipse|Vector|Line|Polygon|Star|Auto Layout( Horizontal| Vertical)?|Section|Component|Instance|Layer|Union|Subtract|Slice)\s*\d*$/i;
const ROOT_NAME = /^.+ — \d{2}\. .+$/;      // правило 15: «Раздел — NN. Состояние»
const insideInstance = n => { for (let x = n.parent; x && x !== root.parent && x.type !== "PAGE"; x = x.parent) if (x.type === "INSTANCE") return true; return false; };
const hiddenChain = n => { for (let x = n.parent; x && x !== root; x = x.parent) if (x.visible === false) return true; return false; };
const inComment = n => { for (let x = n; x && x.type !== "PAGE"; x = x.parent) if (x.name === "Comment") return true; return false; };   // Comment — пометка для людей, цвет и шрифт как у дизайнера
const solid = p => p && p.visible !== false && p.type === "SOLID";
const bound = (n, key) => !!(n[key + "StyleId"] || (n.boundVariables && n.boundVariables[key] && n.boundVariables[key].length));
const paintBound = p => !!(p.boundVariables && p.boundVariables.color);
const known = new Set(KNOWN_COMPONENTS.map(s => s.toLowerCase()));

const R = { detached: [], hex: [], textNoStyle: [], noAutoLayout: [], serviceName: [], rootName: [], oldVersion: [], unknownVersion: [], notAllowed: [], releaseAbove: [], releaseUnknown: [], inLibrary: [], toolbarOverflow: [], hiddenOwn: [], hiddenInInstance: 0, hiddenByProp: 0 };
let propRefsSeen = false, detachedInfoSeen = false, partial = false, visited = 0;
const versions = new Map();

if (root.type === "FRAME" && !ROOT_NAME.test(root.name)) R.rootName.push({ id: root.id, n: root.name });

const stack = [root];
while (stack.length) {
  if (Date.now() - t0 > TIME_BUDGET_MS) { partial = true; break; }
  const n = stack.pop(); visited++;
  const inInst = n !== root && insideInstance(n);
  if (n.componentPropertyReferences) propRefsSeen = true;

  // Скрытые слои: управляемые свойством — это состояние; остальные — мусор (правило 17)
  if (n !== root && n.visible === false && !hiddenChain(n)) {
    const byProp = !!(n.componentPropertyReferences && n.componentPropertyReferences.visible);
    if (byProp) R.hiddenByProp++;
    else if (inInst) R.hiddenInInstance++;
    else R.hiddenOwn.push({ id: n.id, n: n.name.slice(0, 30) });
  }

  if (!inInst) {
    // Служебные имена (правило 15)
    if (n !== root && ["FRAME", "GROUP", "SECTION", "COMPONENT", "COMPONENT_SET"].includes(n.type) && SERVICE.test(n.name.trim()))
      R.serviceName.push({ id: n.id, n: n.name });

    // Разъединённый экземпляр: Pixso/Figma помечают detachedInfo; запасной признак — кадр с именем библиотечного набора
    if (n.type === "FRAME") {
      if (n.detachedInfo !== undefined) detachedInfoSeen = true;
      if (n.detachedInfo || known.has(n.name.toLowerCase())) R.detached.push({ id: n.id, n: n.name.slice(0, 30), how: n.detachedInfo ? "detachedInfo" : "имя" });
    }

    // Цвет вне переменных и стилей (правило 13)
    if (n.type !== "INSTANCE" && !inComment(n)) {
      for (const key of ["fills", "strokes"]) {
        const ps = n[key];
        if (!ps || ps === pixso.mixed || !ps.length) continue;
        const raw = ps.filter(solid).filter(p => !paintBound(p));
        if (raw.length && !bound(n, key === "fills" ? "fill" : "stroke")) {
          const c = raw[0].color, hex = "#" + [c.r, c.g, c.b].map(v => Math.round(v * 255).toString(16).padStart(2, "0")).join("");
          R.hex.push({ id: n.id, n: n.name.slice(0, 24), key, hex });
        }
      }
      if (n.type === "TEXT" && !n.textStyleId) R.textNoStyle.push({ id: n.id, t: n.characters.slice(0, 20) });
    }

    // Кадр без auto layout с несколькими детьми (правило 21–22: ровность держит раскладка, не координаты)
    // корневой экран не считаем: окна и оверлеи стоят в нём абсолютно (схема файла)
    if (n !== root && n.type === "FRAME" && n.layoutMode === "NONE" && n.children && n.children.filter(k => k.visible !== false).length >= 2)
      R.noAutoLayout.push({ id: n.id, n: n.name.slice(0, 30), kids: n.children.length });
  }

  // Версии компонентов (правило 17): по описанию набора, например «v 6.0.2»
  if (n.type === "INSTANCE" && n.mainComponent) {
    const m = n.mainComponent, base = m.parent && m.parent.type === "COMPONENT_SET" ? m.parent : m;
    const k = base.key || base.id;
    if (!versions.has(k)) {
      const v = ((base.description || "") + " " + (m.description || "")).match(/v\s*(\d+)\.(\d+)/i);
      versions.set(k, { name: base.name, key: base.key || null, ver: v ? v[1] + "." + v[2] : null, uses: 0, remote: !!m.remote, node: base });
    }
    versions.get(k).uses++;
    // Тулбар (правило 12): кнопки не влезают — лишние уходят в «⋮» свойствами numberOfButtons + showMore, а не своим набором кнопок
    if (base.name === "🛠️ toolbar left items" && R.toolbarOverflow.length < 20) {
      const cp = n.componentProperties || {}; let nb = null, more = null;
      for (const key in cp) { if (key.startsWith("numberOfButtons")) nb = cp[key].value; if (key.startsWith("showMore")) more = cp[key].value; }
      const b = n.absoluteBoundingBox; let hit = null;
      if (b && n.parent && n.parent.children) for (const s of n.parent.children) {
        const sb = s.absoluteBoundingBox;
        if (s === n || s.visible === false || !sb) continue;
        if (sb.x < b.x + b.width - 1 && sb.x + sb.width > b.x + 1 && sb.y < b.y + b.height && sb.y + sb.height > b.y) { hit = "«" + s.name + "»"; break; }
      }
      // кнопка вылезает за правый край блока (блок обрезает содержимое — кнопку не видно)
      if (!hit && b) { const q = [...(n.children || [])]; for (let d = 0; d < 2 && !hit; d++) { const next = []; for (const c of q) { const cb = c.absoluteBoundingBox; if (c.visible === false || !cb) continue; if (cb.x + cb.width > b.x + b.width + 1) { hit = "правый край блока (" + c.name + ")"; break; } if (c.children) next.push(...c.children); } q.splice(0, q.length, ...next); } }
      if (nb === "swapInstance" || hit) R.toolbarOverflow.push({ id: n.id, name: n.name, why: (hit ? "кнопки заходят за " + hit : "свой набор кнопок (swapInstance): «⋮» сам не появится, проверь ширину") + "; numberOfButtons=" + nb + ", showMore=" + more });
    }
    // «свой» экземпляр: поставлен в кадр нами или лежит в локальном компоненте файла. Вложенный в библиотечный компонент — забота библиотеки
    let near = null; for (let x = n.parent; x && x !== root.parent && x.type !== "PAGE"; x = x.parent) if (x.type === "INSTANCE") { near = x; break; }
    if (!near || !near.mainComponent || !near.mainComponent.remote) versions.get(k).own = true;
  }
  if (n.children) for (const c of n.children) stack.push(c);
}

// Библиотека каждого компонента (правило 3): getLibraryInfoAsync отдаёт название библиотеки (проверено 20.11.2026).
// Так ловится экземпляр из легаси-библиотеки, которая в файле уже отключена: экземпляр остаётся в кадре.
const ALLOWED_LIB = /USE|^\[NGFW\] Local components$/;
for (const r of versions.values()) {
  if (!r.remote || !r.node.getLibraryInfoAsync || Date.now() - t0 > 25000) continue;
  try { const li = await r.node.getLibraryInfoAsync(); r.lib = li && li.name; } catch (e) { r.lib = null; }
  if (!r.lib || ALLOWED_LIB.test(r.lib)) continue;
  // Библиотека релиза продукта («2.1 RBAC»): можно, если её релиз не выше релиза сценария (решение дизайнера 03.12.2026)
  const m = /^(\d+(?:\.\d+)*)\b/.exec(r.lib);
  if (m && r.own) {
    const cmp = (a, b) => { const x = a.split(".").map(Number), y = b.split(".").map(Number); for (let i = 0; i < Math.max(x.length, y.length); i++) { const d = (x[i] || 0) - (y[i] || 0); if (d) return d; } return 0; };
    if (!RELEASE) R.releaseUnknown.push({ name: r.name, key: r.key, why: "библиотека " + r.lib + " (релиз " + m[1] + "), релиз сценария не задан", uses: r.uses });
    else if (cmp(m[1], RELEASE) > 0) R.releaseAbove.push({ name: r.name, key: r.key, why: "библиотека " + r.lib + ": релиз " + m[1] + " выше релиза сценария " + RELEASE, uses: r.uses });
    continue;
  }
  (r.own ? R.notAllowed : R.inLibrary).push({ name: r.name, key: r.key, why: "библиотека " + r.lib + " без USE", uses: r.uses });
}
for (const r of versions.values()) delete r.node;
for (const r of versions.values()) {
  // версия — только из свойств компонента (описание набора «v 6.1.0»); цифры в названии не читаем: это релиз продукта или что угодно
  if (r.ver && +r.ver.split(".")[0] < 6) (r.own ? R.oldVersion : R.inLibrary).push({ name: r.name, key: r.key, ver: r.ver, lib: r.lib, uses: r.uses });
  else if (!r.ver && r.own && r.remote && /Hexa-UI$/.test(r.lib || "")) R.unknownVersion.push(r.name);   // версия обязательна только у компонентов Hexa-UI; у локальных NGFW её нет
}
const out = { frame: { id: root.id, name: root.name, type: root.type, w: Math.round(root.width), h: Math.round(root.height) },
  visited, partial, ms: Date.now() - t0, api: { componentPropertyReferences: propRefsSeen, detachedInfo: detachedInfoSeen }, counts: {}, examples: {} };
for (const [k, v] of Object.entries(R)) {
  out.counts[k] = Array.isArray(v) ? v.length : v;
  if (Array.isArray(v) && v.length) out.examples[k] = v.slice(0, MAX_EXAMPLES);
}
return out;
