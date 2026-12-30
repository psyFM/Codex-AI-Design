# Формулировки GUI

Когда читать: пишешь любой текст интерфейса — окно, тултип, ошибку, подпись под полем, кнопку.

Источник: документ «Общие формулировки в GUI», версия 6. В нём только английские тексты. Русские и продуктовые тексты бери из DocLoc. DocLoc нет — пометь тексты как временные и скажи в отчёте. Сам не переводи и перевод за утверждённый не выдавай.

## Как применять

1. Перед любым текстом найди контекст в таблицах ниже.
2. Вместо `<entities>` подставь реальное название сущности, сохрани число (единственное или множественное).
3. Кнопки пиши как в таблице: заглавная первая буква, без лишних слов.
4. Контекста нет — не придумывай: возьми из DocLoc или пометь как временный и спроси.

## Пунктуация

| Где | Точка |
| --- | --- |
| Текст в окнах и диалогах (описание под заголовком) | Ставится |
| Чёрный тултип-подсказка | Не ставится. Исключение: подсказка о лимите из двух фраз, точки стоят |
| Ошибки валидации и ошибки в поповерах | Не ставится |
| Серая подпись под полем ввода | Ставится |

Первая строка правила о пунктуации в источнике содержит опечатку («айек»), её смысл неясен. Сверх таблицы её не применяй, при сомнении спроси дизайнера.

## Диалоги и тултипы

| Контекст | Заголовок или текст | Кнопки |
| --- | --- | --- |
| Тултип у disabled-кнопки создания (лимит) | The limit on number of entities has been reached. To create a new entity, delete an existing one. | — |
| Закрытие с несохранёнными изменениями | **Close without saving?** All the changes will be lost. | Cancel, Close |
| Включение Override | **Override settings?** Settings won't be synchronized with the network template and won't be updated if the template is updated. | Override, Cancel |
| Восстановление настроек шаблона | **Restore template settings?** If you proceed, the current settings will be overridden by the network template settings. You won't be able to restore the current settings. | Restore (красная), Cancel |
| Удаление выбранных сущностей | **Delete selected `<entities>`?** You can't restore deleted `<entities>`. | Delete, Cancel |
| Удаление невозможно: созданы в шаблонах | **Unable to delete selected `<entities>`** The following `<entities>` that you are trying to delete were created in templates and can't be deleted: `<список>` | — |
| Удаление невозможно: используются в правилах | **Unable to delete selected `<entities>`** One or more selected `<entities>` are used in security, decryption or NAT rules. Remove these services from the following security, decryption or NAT rules, and try again: | — |

В последней строке слово «services» зашито в текст источника. Для другой сущности подставь её название по смыслу и сверь с DocLoc.

## Подпись под полем

Диапазон и значение по умолчанию — в одной подписи: «Enter a value from `<1>` to `<2>`. The default `<file size/value>` is `<10 MB>`.»

## Переключатели и выбор

| Контекст | Формулировка |
| --- | --- |
| Массовое включение | Use all / Don't use any |
| Использование в сущности | Use in `<entity>` / Don't use |
| Режим списка | All / Used |

Названия состояний Toggle (On / Off, Yes / No): [паттерны NGFW](ngfw-ux-patterns.md). По-русски подпись переключателя всегда «Вкл.» / «Выкл.», и для Yes / No тоже, не «Да» / «Нет» (решение дизайнера 01.12.2026).

## Ошибки валидации

Без точки в конце.

- Incorrect value
- Unable to save changes
- This field can't be empty
- Fill in at least one field
- Value must be unique
- The maximum length is {0} characters
- Incorrect file format
- The object can't be saved. The object limit has been reached
- The value must be a valid IPv4 address or a domain name

Секция «заполнить хотя бы одно поле»: для Section Message бери формулировку паттернов NGFW — «Specify at least one `<entity>`» / «Укажите хотя бы одну `<сущность>`». «Fill in at least one field» — для обычной ошибки поля. Формулировки конфликтуют в одном месте — спроси дизайнера.
