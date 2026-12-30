// Валидатор целостности макетов Pixso. Запускается через eval_script (копируй текст целиком).
// Перед запуском задай FRAME_IDS: id корневых экранов. Возвращает счётчики и первые примеры по правилам.
// Правила и ложные срабатывания описаны в references/bug-catalog.md.
const FRAME_IDS = [/* "2793:466411", ... */];

const LEAK = new Set(["Button", "validationText", "slot", "description", "Ссылка", "Text", "Title", "Label", "Header", "Option 1", "Option 2", "Tag", "Instance", "EDL 007", "name.sert", "Hhj3h23fjfhfdh3298", "Help text", "Unassigned", "Search example"]);
const vis = n => { for (let x = n; x && x.type !== "PAGE"; x = x.parent) if (x.visible === false) return false; return true; };
const inChain = (n, re) => { for (let x = n; x && x.type !== "PAGE"; x = x.parent) if (re.test(x.name)) return true; return false; };
const bb = n => n.absoluteBoundingBox;
const cut = (arr, k = 4) => ({ n: arr.length, s: arr.slice(0, k) });

const report = {};
for (const id of FRAME_IDS) {
  const f = pixso.getNodeById(id);
  const R = { leak: [], zero: [], hiddenLabel: [], missingFont: [], oob: [], overlap: [], stale: [], squashed: [], scaledContainer: [] };
  const all = f.findAll(() => true).filter(vis);

  for (const n of all) {
    // 1. Подписи: «заводские» тексты, пустые, нулевого размера, прозрачные, без шрифта
    if (n.type === "TEXT") {
      const b = bb(n), s = n.characters.trim();
      if (LEAK.has(s) && !inChain(n, /cell header|header|row$/i)) R.leak.push({ id: n.id, t: s, p: n.parent.name });
      if ((s === "" || b.width <= 1 || b.height <= 1) && !inChain(n, /^input|text area|password/i)) R.zero.push({ id: n.id, t: s.slice(0, 12) });   // пустые поля ввода допустимы
      const fills = (n.fills && n.fills !== pixso.mixed) ? n.fills.filter(p => p.visible !== false && (p.opacity === undefined || p.opacity > 0)) : [1];
      if (n.opacity === 0 || fills.length === 0) R.hiddenLabel.push({ id: n.id, t: s.slice(0, 16) });
      if (n.hasMissingFont) R.missingFont.push({ id: n.id, t: s.slice(0, 12) });
    }

    // 2. Выход за рамки родителя (кроме оверлеев и модалок). Тексты с фикс. шириной дают ложные срабатывания: проверь глазами
    const p = n.parent;
    if (p && p.type !== "PAGE" && p.type !== "SECTION" && n.layoutPositioning !== "ABSOLUTE" && !/overlay|Modals|modal/i.test(n.name)) {
      const a = bb(n), c = bb(p);
      if (a.width > 0 && (a.x < c.x - 2 || a.y < c.y - 2 || a.x + a.width > c.x + c.width + 2 || a.y + a.height > c.y + c.height + 2))
        R.oob.push({ id: n.id, n: n.name.slice(0, 22), t: n.type === "TEXT" ? n.characters.slice(0, 10) : undefined });
    }

    // 3. Авто-лейаут: наложение соседей и сбитые координаты (признак того, что раскладка не пересчиталась)
    if ((n.type === "FRAME" || n.type === "INSTANCE" || n.type === "COMPONENT") && n.layoutMode && n.layoutMode !== "NONE") {
      const kids = (n.children || []).filter(k => k.visible !== false && k.layoutPositioning !== "ABSOLUTE");
      const horiz = n.layoutMode === "HORIZONTAL", sp = n.itemSpacing || 0;
      const spaced = (n.primaryAxisAlignItems || "").includes("SPACE");
      for (let i = 1; i < kids.length; i++) {
        const a = kids[i - 1], b = kids[i];
        const pa = horiz ? a.x + a.width : a.y + a.height, pb = horiz ? b.x : b.y;
        if (pb < pa - 2) R.overlap.push({ id: n.id, n: n.name.slice(0, 20), child: b.name.slice(0, 16), by: Math.round(pa - pb) });
        else if (!spaced && Math.abs(pb - (pa + sp)) > 1.5) R.stale.push({ id: n.id, n: n.name.slice(0, 20), gap: Math.round(pb - pa), exp: sp });
      }
    }

    // 4. Перекошенные экземпляры (иконки и маленькие элементы) и контейнеры меньше содержимого
    if (n.type === "INSTANCE" && n.mainComponent && n.mainComponent.width && n.mainComponent.height) {
      const m = n.mainComponent;
      if (/^(8|12|16|24|32|48)\s*\//.test(n.name) && Math.abs((n.width / n.height) / (m.width / m.height) - 1) > 0.02)   // только иконки
        R.squashed.push({ id: n.id, n: n.name.slice(0, 24), w: +n.width.toFixed(1), h: +n.height.toFixed(1), mw: +m.width.toFixed(1), mh: +m.height.toFixed(1) });
    }
    if ((n.type === "INSTANCE" || n.type === "FRAME") && n.children && n.children.length && !/overlay/i.test(n.name)) {
      const kids = n.children.filter(k => k.visible !== false && k.layoutPositioning !== "ABSOLUTE");
      if (kids.length === 1 && kids[0].type === "INSTANCE" && Math.abs(kids[0].height - n.height) > 2 && n.layoutMode === "NONE")
        R.scaledContainer.push({ id: n.id, n: n.name.slice(0, 20), container: Math.round(n.height), inner: Math.round(kids[0].height) });
    }
  }
  report[id] = {}; for (const k of Object.keys(R)) report[id][k] = cut(R[k]);
  report[id].nodes = all.length;
}
return report;
