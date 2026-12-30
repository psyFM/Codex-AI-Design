# TextDiff

id: `hexa-ui-components-textdiff-stories`
Импорт в React: `import { TextDiff } from '@kl/hexa-ui'`

Компонент TextDiff отображает различия между двумя текстовыми значениями, выделяя добавленные, удалённые и изменённые фрагменты.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `className` | string |  |  | Custom class |
| `newText` | string |  |  | Text that will be shown as "added" |
| `oldText` | string |  |  | Text that will be shown as "removed" |
| `textType` | "MTR3" \| "MTR4" \| "BTM2" \| "BTM3" \| "BTM4" \| "BTM5" \| "BTR2" \| "BTR3" \| "BTR4" \| "BTR5" \| "BTS4" \| "H1" \| "… |  |  | Type of text |
| `theme` | light / dark |  |  | Custom theme |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Basic: `?path=/story/hexa-ui-components-textdiff-stories--basic`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-textdiff-stories--docs`
