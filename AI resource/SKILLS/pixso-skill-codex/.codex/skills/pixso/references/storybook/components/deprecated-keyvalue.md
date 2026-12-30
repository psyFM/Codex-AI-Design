# KeyValue

id: `deprecated-keyvalue`
Импорт в React: `import { KeyValue } from '@kl/hexa-ui'`

Используется для структурирования информации.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `gridLayout` | AnyStyledComponent \| LayoutDescriptor |  |  | Set key-value view as grid and apply config from gridLayout |
| `keyRequired` | boolean |  |  | Is key label required |
| `keyTooltip` | ReactNode |  |  | Key label tooltip |
| `keyMode` | primary / secondary |  |  | Key label mode |
| `labelPosition` | none / right / aside / top |  |  | Key label position |
| `data` | KeyValuePair[] |  |  | Key-value pairs (use unique `key` prop in `KeyValuePair` to avoid rerendering of `data` list) |
| `rowHeight` | number |  |  | Row height |
| `padding` | number |  |  | Padding between key-value pairs |
| `keysMargin` | number |  |  | Right margin of key |
| `wrapperClasses` | { keyClassName?: string; valueClassName?: string; } \| undefined |  |  | Wrapper classes |
| `theme` | light / dark |  |  | Custom theme |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Basic: `?path=/story/deprecated-keyvalue--basic`
- Custom Classes: `?path=/story/deprecated-keyvalue--custom-classes`
- Key Value With Update Value State: `?path=/story/deprecated-keyvalue--key-value-with-update-value-state`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/deprecated-keyvalue--docs`
