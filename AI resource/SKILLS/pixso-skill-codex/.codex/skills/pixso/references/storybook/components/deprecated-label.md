# Label

id: `deprecated-label`
Импорт в React: `import { Label } from '@kl/hexa-ui'`

Компонент для лэйбла, как независимого, так и в составе других компонентов.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `children` | ((string \| number \| boolean \| {} \| ReactElement<any, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \… |  |  | React children |
| `kl-id` | string |  |  |  |
| `position` | none / right / aside / top |  |  | Position of label 'none' \| 'top' \| 'aside' \| 'right' |
| `text` | ReactNode |  |  | Text of label, required not works with ReactNode |
| `errorText` | string |  |  | Text under label |
| `disabled` | boolean |  |  | Prop that disable label |
| `type` | default / stretch / full |  |  | Size of label in page 'default' \| 'full' \| 'stretch' |
| `tooltip` | ReactNode |  |  | 'i' icon with tooltip after text in label |
| `required` | boolean |  |  | Indication that label is required works only with text type 'string' |
| `htmlFor` | string |  |  | Sets the object to which the given label object is assigned |
| `theme` | light / dark |  |  | Custom theme |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Basic: `?path=/story/deprecated-label--basic`
- Position: `?path=/story/deprecated-label--position`
- Type: `?path=/story/deprecated-label--type`
- Other: `?path=/story/deprecated-label--other`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/deprecated-label--docs`
