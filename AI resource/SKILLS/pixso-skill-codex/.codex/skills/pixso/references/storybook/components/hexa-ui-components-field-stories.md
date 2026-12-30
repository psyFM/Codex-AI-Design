# Field

id: `hexa-ui-components-field-stories`
Импорт в React: `import { Field } from '@kl/hexa-ui'`

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `className` | string |  |  | Custom class name of the field wrapper or fiels items |
| `wrapperClassNames` | { labelClassName?: string; controlClassName?: string; } \| undefined |  |  |  |
| `label` | ReactNode |  |  | Label text. If undefined, label isn't shown |
| `labelPosition` | top / after / before | top |  | Position of the label |
| `labelType` | default / stretch / full | default |  | Label type |
| `control` | ReactElement<any, string \| JSXElementConstructor<any>> |  |  | Control item |
| `controlWidth` | number |  |  | Custom width of control in px |
| `additionalComponent` | ReactNode |  |  | Additional component after description and message |
| `description` | string |  |  | Text under control |
| `message` | string |  |  | Message text |
| `messageMode` | error / success / warning / common | error |  | Message color mode |
| `onHelpClick` | (() => void) |  |  | Handler on help icon click |
| `getPopupContainer` | ((triggerNode: HTMLElement) => HTMLElement) |  |  | Parent Node which the popover should be rendered to |
| `gridLayout` | string \| { firstCol?: string; secondCol?: string; } \| undefined |  |  | Grid values for grid-template-columns. If it is set, it overrides labelPosition and labelType |
| `gridPreset` | 4fr 8fr / 6fr / 8fr / 12fr / 3fr 6fr / 4fr 6fr / 3fr 8fr |  |  |  |
| `popoverPlacement` | left / right / top / bottom |  |  | Popover position relative to the info icon |
| `popoverWidth` | number |  |  | Custom width for popover |
| `required` | boolean | false |  | Is required |
| `style` | CSSProperties |  |  |  |
| `tooltip` | ReactNode |  |  | Popover content |
| `theme` | light / dark |  |  | Custom theme |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Basic: `?path=/story/hexa-ui-components-field-stories--basic`
- Label Additions: `?path=/story/hexa-ui-components-field-stories--label-additions`
- Label Positions: `?path=/story/hexa-ui-components-field-stories--label-positions`
- Description: `?path=/story/hexa-ui-components-field-stories--description`
- Validation: `?path=/story/hexa-ui-components-field-stories--validation`
- Disabled: `?path=/story/hexa-ui-components-field-stories--disabled`
- Additional Component: `?path=/story/hexa-ui-components-field-stories--additional-component`
- Label Types: `?path=/story/hexa-ui-components-field-stories--label-types`
- Grid Layout: `?path=/story/hexa-ui-components-field-stories--grid-layout`
- Custom Label: `?path=/story/hexa-ui-components-field-stories--custom-label`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-field-stories--docs`
