// Выгрузка для манифеста компонентов. Только читает. Запуск: через eval_script в рабочем файле,
// где подключены библиотеки USE (в файле дизайн-системы eval_script не работает: нет права редактирования).
// Два режима, каждый вызов отдельно (вызовы Pixso MCP строго по одному):
//   MODE = "list"  — все компоненты библиотек [USE] и [NGFW] Local components (без иконок): имя, ключ, тип, версия.
//   MODE = "props" — свойства наборов и одиночных компонентов из SET_KEYS: не больше 7 за вызов (13 прошло, 15 упало по таймауту, 20.11.2026).
// Ответы сохрани в файлы и собери манифест: python3 -I ~/.claude/skills/pixso-api/scripts/build_manifest.py
const MODE = "list";
const SET_KEYS = [/* "ключ набора", ... */];
const WITH_ICONS = false;   // [DRO][USE] Icons (3000+) и [DRO] [USE] Illustrations (3287): ответ превысит лимит (620 тыс. символов, 20.11.2026). Иконки берутся по имени

if (MODE === "list") {
  const libs = (await pixso.getLibraryListAsync()).filter(l => /\[USE\]|\[NGFW\] Local/.test(l.name) && (WITH_ICONS || !/Icons|Illustrations/.test(l.name)));
  const out = [];
  for (const l of libs) {
    const lib = await pixso.getLibraryByKeyAsync(l.key);
    for (const c of lib.componentList || []) {
      const d = c.description || "";
      const v = d.match(/v\s*(\d+\.\d+(\.\d+)?)/i);
      out.push({ lib: l.name, name: c.name, key: c.key, type: c.type, page: c.pageName || null, version: v ? v[1] : null,
        desc: d.replace(/\s+/g, " ").slice(0, 80) });
    }
  }
  return { mode: "list", date: new Date().toISOString().slice(0, 10), libraries: libs.map(l => l.name), components: out };
}

if (MODE === "props") {
  const out = [], failed = [];
  for (const key of SET_KEYS.slice(0, 7)) {
    try {
      // набор (COMPONENT_SET) или одиночный компонент (COMPONENT): у toolbar и context_menu — второе
      const set = await pixso.importComponentSetByKeyAsync(key).catch(() => pixso.importComponentByKeyAsync(key));
      const defs = set.componentPropertyDefinitions || {};
      const props = {};
      for (const [k, d] of Object.entries(defs)) props[k] = d.type === "INSTANCE_SWAP" ? { type: d.type } : { type: d.type, default: d.defaultValue, options: d.variantOptions || undefined };
      // варианты не перечисляем: у button их 240, ответ раздувается; оси и значения уже есть в props (VARIANT)
      out.push({ key, name: set.name.trim(), variantCount: set.type === "COMPONENT_SET" ? set.children.length : 0, props });
    } catch (e) { failed.push({ key, error: String(e).slice(0, 80) }); }
  }
  return JSON.stringify({ mode: "props", components: out, failed });   // строкой: так ответ можно сохранить в файл как есть
}
return { error: "MODE должен быть list или props" };
