# FormLabel

id: `hexa-ui-components-formlabel`
Импорт в React: `import { FormLabel } from '@kl/hexa-ui'`

FormLabel — подпись поля формы с опциональной меткой обязательности, подсказкой и тегами FormLabel сопровождает элементы ввода там, где пользователю нужно понять назначение поля до взаимодействия с ним: в формах, фильтрах, настройках и мастерах. Подпись связывает текст с контролом и может дополняться меткой обязательности, краткой подсказкой и тегами статуса или категории. Для составных полей с…

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `kl-id` | string |  |  |  |
| `required` | boolean |  |  | Is required |
| `disabled` | boolean |  |  | Is disabled |
| `readOnly` | boolean |  |  | Is readonly |
| `tagsAfter` | string[] |  |  | Tags after label |
| `tooltip` | ReactNode |  |  | Popover content |
| `getPopupContainer` | ((triggerNode: HTMLElement) => HTMLElement) |  |  | Parent Node which the popover should be rendered to |
| `popoverPlacement` | left / right / top / bottom |  |  | Popover position relative to the info icon |
| `popoverWidth` | number |  |  | Custom width for popover |
| `theme` | light / dark |  |  | Custom theme |
| `mode` | primary / secondary |  |  | Color mode |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Playground: `?path=/story/hexa-ui-components-formlabel--playground`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-formlabel--docs`
