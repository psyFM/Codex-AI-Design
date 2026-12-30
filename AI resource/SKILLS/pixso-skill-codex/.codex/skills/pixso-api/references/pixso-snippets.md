# Фрагменты для eval_script

Когда читать: пишешь скрипт для `eval_script` — страница, экран, Comment, карточка задачи, секция, выбор строк, аудит цветов, скрытые слои, версии.

## Содержание

- [1. Новая страница и экран клоном](#1-новая-страница-и-экран-клоном)
- [2. Comment под экраном и подпись над флоу](#2-comment-под-экраном-и-подпись-над-флоу)
- [3. Карточка задачи](#3-карточка-задачи)
- [4. Секция сценария](#4-секция-сценария)
- [5. Выбор строк таблицы (только видимые)](#5-выбор-строк-таблицы-только-видимые)
- [6. Аудит цветов и стилей (правило 13)](#6-аудит-цветов-и-стилей-правило-13)
- [7. Очистка скрытых слоёв](#7-очистка-скрытых-слоёв)
- [8. Проверка версий компонентов](#8-проверка-версий-компонентов)

Проверены в файле «2.0 EDL». Идентификаторы примерные: подставляй свои. Каркас записи и ловушки: [Pixso MCP](pixso-mcp.md#сборка). Ключи компонентов: [поиск компонента](component-search.md).

## 1. Новая страница и экран клоном

```js
const page = pixso.createPage(); page.name = "Название мокапа из TFS";
await pixso.setCurrentPageAsync(page);
const s = pixso.getNodeById(ИД_ГОТОВОГО_ЭКРАНА).clone();
page.appendChild(s); s.name = "Раздел — 01. Состояние"; s.resize(1920, 900);
```

Клон сохраняет заливки и привязки к библиотеке, как у дизайнера. Лишнее убери по имени (`child.remove()`). Вложенную таблицу растяни под 1920 вручную: тулбар тянется сам, таблица нет.

## 2. Comment под экраном и подпись над флоу

Только библиотечный `Flow bar` ([схема файла](../../ngfw-mockups/references/file-structure.md#подпись-над-флоу-и-comment)). Клон старого персикового `Comment` не бери.

```js
const set = await pixso.importComponentSetByKeyAsync("b98d160b2faea446c693e97f777247611d730759");
const v = name => set.children.find(x => x.name === "Variant=" + name);
const c = v("Annotation").createInstance(); section.appendChild(c);
c.x = screen.x; c.y = screen.y + screen.height + 40; c.resize(screen.width, c.height);
c.setProperties({ "Annotation#465:16": "Текст пояснения" }); c.name = "Comment";
const h = v("Primary header").createInstance(); section.appendChild(h);
h.x = firstScreen.x; h.y = firstScreen.y - h.height - 80; h.resize(lastRight - firstScreen.x, h.height);
h.setProperties({ "✏️ Title#465:5": "Название сценария" }); h.name = "Flow bar";
```

## 3. Карточка задачи

```js
const comp = await pixso.importComponentByKeyAsync("8b4159acf3242d942e0dd26ec33e305100e5ecfe");
const card = comp.createInstance(); page.appendChild(card); card.name = "Карточка задачи";
// по умолчанию статус «Черновик» и дизайнер Victoria Osipova — значения спроси у дизайнера, сам не выбирай:
// card.findAll(n=>n.name==="🛠️ status")[0].setProperties({Status:"…"}); …("🛠️ designer")…setProperties({name:"Maxim Kuznetsov"})
const P = card.componentProperties;                       // берём только существующие ключи
const pk = pre => Object.keys(P).find(k => k.startsWith(pre));
card.setProperties({ [pk("✏️ title")]: "[Design] …", [pk("✏️ id")]: "…", [pk("✏️ date")]: "ДД.ММ.ГГГГ",
                     [pk("description")]: true, [pk("links")]: false, [pk("date")]: true });
// описание — текстовый узел, у него нет своего свойства
const d = card.findAll(x => x.type === "TEXT").find(t => t.characters === "Описание задачи");
await pixso.loadFontAsync(d.fontName); d.characters = "…";
// статус и исполнитель — подмена вложенных наборов на варианты из каталога
const sets = card.findAll(x => x.type === "INSTANCE" && x.mainComponent?.parent?.type === "COMPONENT_SET");
const st = sets.find(i => i.mainComponent.parent.name === "🛠️ status");
st.swapComponent(await pixso.importComponentByKeyAsync(КЛЮЧ_ВАРИАНТА_СТАТУСА));
const de = sets.find(i => i.mainComponent.parent.name === "🛠️ designer");
de.swapComponent(await pixso.importComponentByKeyAsync(КЛЮЧ_ИСПОЛНИТЕЛЯ));
// ссылка на задачу
const idT = card.findAll(x => x.type === "TEXT").find(t => t.characters === "…");
idT.hyperlink = { type: "URL", value: "https://…/_workitems/edit/…" };
```

Ключи вариантов статуса и исполнителя: наборы `🛠️ status` и `🛠️ designer` в `pixso-library/catalog.json`. В каталоге есть только `Status=Дизайн` и `name=Maxim Kuznetsov`; остальные появятся после [съёма](pixso-library/harvest.md) с файлов, где они использованы.

## 4. Секция сценария

```js
const sec = pixso.createSection(); sec.name = "Название сценария";
sec.x = 0; sec.y = Math.round(card.height + 200);
const top = 120 + ВЫСОТА_ШАПКИ_ФЛОУ + 80;                 // поле 120, шапка флоу, 80 до кадров
sec.resizeWithoutConstraints(ШИРИНА, ВЫСОТА);            // 120 слева + экраны + 120 справа; top + 900 + 40 + Comment + 120
frames.forEach((f, i) => { sec.appendChild(f); f.x = 120 + i * 2000; f.y = top; });
comments.forEach((c, i) => { sec.appendChild(c); c.x = 120 + i * 2000; c.y = top + 900 + 40; });
```

Стиль секции копируй у существующей секции того же файла:

```js
const ref = pixso.getNodeById(ИД_СУЩЕСТВУЮЩЕЙ_СЕКЦИИ);
sec.fills = JSON.parse(JSON.stringify(ref.fills)); sec.strokes = JSON.parse(JSON.stringify(ref.strokes));
sec.strokeWeight = ref.strokeWeight; sec.cornerRadius = ref.cornerRadius;
```

Шаг между экранами 2000 px (1920 + 80). Все отступы — [схема файла](../../ngfw-mockups/references/file-structure.md#отступы-секции). Координаты детей секции относительные. Фон страницы скриптом не меняется: [тёмный фон](../../ngfw-mockups/references/file-structure.md#тёмный-фон).

## 5. Выбор строк таблицы (только видимые)

```js
const vis = n => { for (let x = n; x && x.type !== "PAGE"; x = x.parent) if (x.visible === false) return false; return true; };
const rows = edl.findAll(x => x.type === "FRAME" && x.name === "row" && vis(x) && x.findOne(y => y.type === "INSTANCE" && y.name === "checkbox"));
const [header, ...data] = rows;                           // первая видимая row — шапка
header.findOne(x => x.name === "checkbox").setProperties({ indeterminate: "true" });
data[1].findOne(x => x.name === "checkbox").setProperties({ selected: "true" });
```

После смены `state` кнопки тулбара перезапиши её текст (`"✏️ text#39700:24"`): [ловушки свойств](hexa-props.md#ловушки).

## 6. Аудит цветов и стилей (правило 13)

Проверяй только «свои» узлы, не лежащие внутри экземпляров:

```js
const own = n => { for (let x = n.parent; x && x.type !== "PAGE" && x !== root; x = x.parent) if (x.type === "INSTANCE") return false; return true; };
const bad = { fills: [], text: [] };
for (const n of root.findAll(() => true).filter(own)) {
  if (n.type === "INSTANCE") continue;
  const f = (n.fills && n.fills !== pixso.mixed) ? n.fills.filter(p => p.visible !== false && p.type === "SOLID") : [];
  const bound = n.fillStyleId || (n.boundVariables?.fills?.length) || f.some(p => p.boundVariables?.color);
  if (f.length && !bound) bad.fills.push({ id: n.id, n: n.name });
  if (n.type === "TEXT" && !n.textStyleId) bad.text.push({ id: n.id, t: n.characters.slice(0, 20) });
}
```

Привязка заливки к переменной библиотеки:

```js
const cols = await pixso.teamLibrary.getAvailableLibraryVariableCollectionsAsync();
const pc = cols.find(c => c.name === "product_colors");
const vars = await pixso.teamLibrary.getVariablesInLibraryCollectionAsync(pc.key);
const v = await pixso.variables.importVariableByKeyAsync(vars.find(x => x.name === "background/global").key);
f.fills = [pixso.variables.setBoundVariableForPaint(f.fills[0], "color", v)];
// проверка значения в текущей теме: v.resolveForConsumer(f).value
```

Значение переменной типа alias в `valuesByMode` напрямую не читается: используй `resolveForConsumer`. Имена коллекций и цветов: [переменные](pixso-design-system.md#переменные).

## 7. Очистка скрытых слоёв

Удаляет скрытые верхнеуровневые узлы вне экземпляров. В `frames` передай кадры и главные локальные компоненты файла. Внутри экземпляров ничего не трогает: там слой не удалить без разъединения. Правило: [версии и скрытые слои](pixso-design-system.md#версии-и-скрытые-слои).

```js
const insideInstance = n => { for (let x = n.parent; x && x.type !== "PAGE" && x.type !== "SECTION"; x = x.parent) if (x.type === "INSTANCE") return true; return false; };
for (const f of frames) {
  const hidden = f.findAll(x => x.visible === false);
  const top = hidden.filter(n => { for (let x = n.parent; x && x !== f; x = x.parent) if (x.visible === false) return false; return true; });
  for (const n of top) if (!insideInstance(n)) n.remove();      // остальное только считай и назови в отчёте
}
```

## 8. Проверка версий компонентов

Возвращает компоненты старше версии 6 (`old`) и без версии в описании (`unknown`).

```js
const map = new Map();
for (const f of frames) for (const i of f.findAll(x => x.type === "INSTANCE")) {
  const m = i.mainComponent; if (!m) continue;
  const base = m.parent && m.parent.type === "COMPONENT_SET" ? m.parent : m;
  const v = ((base.description || "") + " " + (m.description || "")).match(/v\s*(\d+)\.(\d+)/i);
  const key = base.key || base.id, rec = map.get(key) || { name: base.name, ver: v ? v[1] + "." + v[2] : null, n: 0 };
  rec.n++; map.set(key, rec);
}
const all = [...map.values()];
return { old: all.filter(r => r.ver && +r.ver.split(".")[0] < 6), unknown: all.filter(r => !r.ver && !/^(8|16|24|32|48)\s*\//.test(r.name)).map(r => r.name) };
```
