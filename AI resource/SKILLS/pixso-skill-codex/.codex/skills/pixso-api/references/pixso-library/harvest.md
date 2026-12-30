# Обновление каталога ключей

Каталог собирается из рабочих файлов, где уже стоят экземпляры библиотечных компонентов. Выполняется чтение, файл не меняется.

## 1. Снять ключи

Выполни в каждом нужном файле через `eval_script` (нужны права редактирования, они требуются для запуска скрипта). Результат длиннее лимита сохранится в файл, путь покажет инструмент.

```js
const map = new Map();
for (const pg of pixso.root.children) {
  for (const i of pg.findAll(x => x.type === "INSTANCE")) {
    const m = i.mainComponent;
    if (!m || !m.remote || !m.key || map.has(m.key)) continue;
    const set = m.parent && m.parent.type === "COMPONENT_SET" ? m.parent : null;
    map.set(m.key, { k: m.key, n: m.name, s: set ? set.name : null, sk: set ? set.key : null,
      d: ((set ? set.description : m.description) || "").slice(0, 60) });
  }
}
const sets = new Map();
for (const a of map.values()) {
  const id = a.sk || a.k;
  if (!sets.has(id)) sets.set(id, { set: a.s || a.n, setKey: a.sk, desc: a.d, variants: [] });
  sets.get(id).variants.push({ n: a.n, k: a.k });
}
return [...sets.values()];
```

## 2. Собрать каталог

```bash
python3 -I ~/.codex/skills/pixso-api/scripts/build_catalog.py <файл-результат-1> <файл-результат-2> ...
```

Скрипт объединяет выгрузки, определяет иконки по имени (`16 / …`), читает версию из описания и пересоздаёт `catalog.json` и `CATALOG.md`. Укажи в аргументах `--source "название файла"` для записи в источники (по одному на файл).

## 3. Проверить

- Число наборов выросло или не уменьшилось.
- Импортируй по ключу один компонент из нового каталога (см. [вставка по ключу](../component-search.md#вставка-по-ключу)).
