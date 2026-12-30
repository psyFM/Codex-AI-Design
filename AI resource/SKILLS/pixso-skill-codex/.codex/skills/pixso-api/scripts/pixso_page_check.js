// Проверка страницы целиком: то, что видно только по раскладке страницы, а не внутри одного кадра.
// Только читает. Запуск: через eval_script, ОДНА страница за вызов. Задай PAGE_ID.
// Ловит ошибки из образцов дизайнеров (каталог экранов, «Что не повторять»). Правила и почему: references/lint.md
const PAGE_ID = "__PAGE_ID__";
const SECTION_IDS = [];   // большая страница не укладывается в один вызов: задай id секций и проверяй по частям
const TIME_BUDGET_MS = 12000;   // дальше обход останавливается, ответ помечается partial; при 20 с вызов на IPFIX упал по таймауту
const t0 = Date.now();
let visited = 0;
const page = pixso.root.children.find(p => p.id === PAGE_ID);
if (!page) return { error: "Страница не найдена: " + PAGE_ID };

const OVERLAY = /^(modal|modals|popover|tooltip|dropdown|context_menu|notification|sidebar)\b/i;
const CARD = /карточка задачи/i;
const R = { noCard: [], outsideSection: [], noComment: [], commentName: [], commentNotComponent: [], cardNotLibrary: [], overlayOutsideFrame: [], raster: [], stateCopies: [], widthMismatch: [], lorem: [] };
// Comment узнаём по имени или по светло-персиковой заливке (≈ #FFEFCE, схема файла): в образцах он бывает «Auto Layout Horizontal»
const peach = n => n.fills && n.fills !== pixso.mixed && n.fills.some && n.fills.some(p => p.type === "SOLID" && p.visible !== false && p.color.r > 0.97 && p.color.g > 0.88 && p.color.g < 0.98 && p.color.b > 0.72 && p.color.b < 0.9);
// Comment и подпись флоу — только библиотечный Flow bar из [B2B][USE] Hexa-UI Tools (решение дизайнера 03.12.2026)
const FLOW_SET_KEY = "b98d160b2faea446c693e97f777247611d730759";
const CARD_KEY = "8b4159acf3242d942e0dd26ec33e305100e5ecfe";
const flowVariant = n => { if (n.type !== "INSTANCE" || !n.mainComponent) return null; const m = n.mainComponent, set = m.parent && m.parent.type === "COMPONENT_SET" ? m.parent : null; return set && (set.key === FLOW_SET_KEY || set.name === "Flow bar") ? m.name : null; };
const isFlowHeader = n => /header/i.test(flowVariant(n) || "");
const isComment = n => n.name === "Comment" || /Annotation/.test(flowVariant(n) || "") || (n.type === "FRAME" && peach(n));
const LOREM = /lorem|ipsum|test ?\d|тест ?\d|^label$|^text$|^title$/i;

// 1. Всё внутри секций (правило 16); вне секций только карточка задачи
// 0. Карточка задачи над макетами — всегда, без исключений (правило 11, решение дизайнера 20.11.2026)
let cards = 0;
for (const n of SECTION_IDS.length ? [] : page.children) {
  if (n.type === "SECTION") continue;
  const isCard = CARD.test(n.name) || (n.type === "INSTANCE" && n.mainComponent && CARD.test((n.mainComponent.parent && n.mainComponent.parent.name) || n.mainComponent.name));
  if (isCard) { cards++; if (n.type !== "INSTANCE" || !n.mainComponent || n.mainComponent.key !== CARD_KEY) R.cardNotLibrary.push({ id: n.id, n: n.name.slice(0, 30) }); }
  else R.outsideSection.push({ id: n.id, n: n.name.slice(0, 30), type: n.type });
}
const hasSections = page.children.some(n => n.type === "SECTION");
if (!SECTION_IDS.length && hasSections && !cards) R.noCard.push({ id: page.id, n: page.name.slice(0, 40) });

// 2. Секции: Comment под каждым кадром (правило 9), оверлеи внутри кадра, одна ширина у кадров одного ряда
for (const sec of page.children.filter(n => n.type === "SECTION" && (!SECTION_IDS.length || SECTION_IDS.includes(n.id)))) {
  if (Date.now() - t0 > TIME_BUDGET_MS) break;
  const kids = sec.children.filter(k => k.visible !== false);
  const comments = kids.filter(isComment);
  for (const c of comments) if (c.name !== "Comment") R.commentName.push({ id: c.id, n: c.name.slice(0, 30) });
  for (const c of comments) if (!flowVariant(c)) R.commentNotComponent.push({ id: c.id, n: c.name.slice(0, 30) });
  const frames = kids.filter(k => (k.type === "FRAME" || k.type === "INSTANCE") && !isComment(k) && !isFlowHeader(k));
  for (const f of frames) {
    if (f.type === "INSTANCE" && OVERLAY.test(f.name) && !/screen overlay/i.test(f.name)) {
      // одиночный сайдбар на полотне допустим (схема дизайнеров), окно и поповер — нет
      if (!/^sidebar/i.test(f.name)) { R.overlayOutsideFrame.push({ id: f.id, n: f.name.slice(0, 30) }); continue; }   // Comment ему не нужен
    }
    const below = comments.find(c => Math.abs(c.x - f.x) <= 4 && c.y >= f.y + f.height && c.y - (f.y + f.height) <= 120);
    const spans = comments.find(c => c.x <= f.x + 4 && c.x + c.width >= f.x + f.width - 4 && c.y >= f.y + f.height && c.y - (f.y + f.height) <= 120);
    if (!below && !spans) R.noComment.push({ id: f.id, n: f.name.slice(0, 40) });
  }
  // экраны одного ряда (одна y) с шириной 1920+ должны быть одной ширины (образцы: «разные ширины кадров одного экрана»)
  const rows = new Map();
  for (const f of frames.filter(f => f.width >= 1600)) { const k = Math.round(f.y / 50); (rows.get(k) || rows.set(k, []).get(k)).push(f); }
  for (const row of rows.values()) {
    const ws = [...new Set(row.map(f => Math.round(f.width)))];
    if (ws.length > 1) R.widthMismatch.push({ section: sec.name.slice(0, 30), widths: ws });
  }
  // 3. Растровые скриншоты вместо живого экрана: картинка больше 600×400 внутри секции
  // 3–4. Один обход секции стеком с проверкой времени: два findAll по 13 экранам не укладывались в 20 с (20.11.2026)
  const stack = [...sec.children];
  while (stack.length) {
    if (Date.now() - t0 > TIME_BUDGET_MS) break;
    const n = stack.pop(); visited++;
    if (n.visible === false) continue;                       // скрытое не показывается: не заглушка и не скриншот
    const fills = n.fills && n.fills !== pixso.mixed ? n.fills : [];
    if (fills.some && fills.some(p => p.type === "IMAGE" && p.visible !== false) && n.width > 600 && n.height > 400)
      R.raster.push({ id: n.id, n: n.name.slice(0, 30), w: Math.round(n.width), h: Math.round(n.height) });
    if (n.type === "TEXT" && R.lorem.length < 30 && LOREM.test(n.characters.trim()) && !/header|cell header/i.test(n.parent ? n.parent.name : ""))
      R.lorem.push({ id: n.id, t: n.characters.slice(0, 20) });
    if (n.children) for (const c of n.children) stack.push(c);
  }
}

// 5. Отдельный компонент под каждое состояние вместо свойств (правило 22): локальные компоненты «X 2», «X readonly», «No X»
// ищем только на этой странице и на страницах «Local components»: обход всего файла не укладывается в таймаут
const locals = [];
// в экземпляры и компоненты не спускаемся: главные компоненты в них не лежат, а обход внутрь съедает время
for (const p of pixso.root.children.filter(p => p.id === PAGE_ID || /local components/i.test(p.name))) {
  const st = [...p.children];
  while (st.length && Date.now() - t0 <= TIME_BUDGET_MS) {
    const n = st.pop();
    if (n.type === "COMPONENT") { locals.push(n.name); continue; }
    if (n.type === "INSTANCE" || n.type === "COMPONENT_SET") continue;
    if (n.children) for (const c of n.children) st.push(c);
  }
}
const base = s => s.replace(/\s*(\d+|readonly|read-only|in device|ошибка|error|empty|пусто|copy|копия)$/i, "").replace(/^(no|нет)\s+/i, "").trim().toLowerCase();
const groups = new Map();
for (const n of locals) { const b = base(n); if (b && b !== n.toLowerCase()) (groups.get(b) || groups.set(b, []).get(b)).push(n); }
for (const [b, names] of groups) if (names.length >= 1 && locals.some(n => n.toLowerCase() === b)) R.stateCopies.push({ base: b, copies: names.slice(0, 5) });

const out = { page: { id: page.id, name: page.name }, visited, ms: Date.now() - t0, partial: Date.now() - t0 > TIME_BUDGET_MS, counts: {}, examples: {} };
for (const [k, v] of Object.entries(R)) { out.counts[k] = v.length; if (v.length) out.examples[k] = v.slice(0, 6); }
return out;
