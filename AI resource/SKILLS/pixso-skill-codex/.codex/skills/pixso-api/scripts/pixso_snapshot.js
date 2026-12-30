// Снимок кадра Pixso для сверки с HTML (parity_html.py). Вставь в eval_script, подставь id кадра.
// Возвращает {id, name, size, items:[{text,x,y,w,h}]}: видимые тексты, координаты от левого верхнего угла кадра.
// Один кадр за вызов (правило A1: вызовы по одному). Результат сохрани в JSON-файл и передай parity_compare.py.
// Почему findAll и getNodeById, а не рекурсия и getNodeByIdAsync: так вызов укладывается в таймаут (18 мс против таймаута на тестовом кадре).
const FRAME_ID = "<id кадра>";
const frame = pixso.getNodeById(FRAME_ID);
const fb = frame.absoluteBoundingBox;
const hidden = (n) => { for (let x = n; x && x !== frame; x = x.parent) if (x.visible === false) return true; return false; };
const items = frame.findAll((n) => n.type === "TEXT")
  .filter((n) => !hidden(n) && n.absoluteBoundingBox && (n.characters || "").trim())
  .map((n) => { const b = n.absoluteBoundingBox; return { text: n.characters.replace(/\s+/g, " ").trim(), x: Math.round((b.x - fb.x) * 10) / 10, y: Math.round((b.y - fb.y) * 10) / 10, w: Math.round(b.width * 10) / 10, h: Math.round(b.height * 10) / 10 }; });
return { id: frame.id, name: frame.name, size: [Math.round(fb.width), Math.round(fb.height)], items };
