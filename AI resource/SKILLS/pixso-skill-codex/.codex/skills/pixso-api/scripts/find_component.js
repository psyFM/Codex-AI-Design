// Поиск компонента в библиотеках Pixso по запросу. Запускается через eval_script (копируй текст целиком).
// Задай QUERY: слова на английском и русском, которые описывают нужное (например, "table settings columns").
// Ищет в библиотеках [USE] и [NGFW] Local components по названию, странице, категориям и описанию.
// Возвращает до 12 лучших совпадений: библиотека, имя, тип, версия, ключ. Дальше: importComponentSetByKeyAsync(ключ).
const QUERY = "table settings columns";

const words = QUERY.toLowerCase().split(/\s+/).filter(Boolean);
const libs = (await pixso.getLibraryListAsync()).filter(l => /\[USE\]|\[NGFW\] Local/.test(l.name));
const hits = [];
for (const l of libs) {
  const lib = await pixso.getLibraryByKeyAsync(l.key);
  for (const c of lib.componentList) {
    const name = c.name.toLowerCase(), page = (c.pageName || "").toLowerCase();
    const hay = [name, page, (c.categories || []).join(" ").toLowerCase(), (c.description || "").toLowerCase()].join(" ");
    let score = 0;
    for (const w of words) {
      if (name === w) score += 6; else if (name.includes(w)) score += 4;
      if (page.includes(w)) score += 2;
      if (hay.includes(w)) score += 1;
    }
    if (score > 0) {
      const v = (c.description || "").match(/v\s*(\d+\.\d+(\.\d+)?)/i);
      hits.push({ score, lib: l.name, name: c.name, page: c.pageName, type: c.type, version: v ? v[1] : null, key: c.key });
    }
  }
}
hits.sort((a, b) => b.score - a.score);
return { libraries: libs.map(l => l.name), hits: hits.slice(0, 12) };
