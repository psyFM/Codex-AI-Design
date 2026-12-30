# Severity

id: `other-severity`
Импорт в React: `import { Severity } from '@kl/hexa-ui'`

Его можно использовать для установления статуса сущностям внутри приложения.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `disabled` | boolean |  |  | Is disabled |
| `label` | ReactNode |  |  | Label |
| `size` | small / medium |  |  | Size |
| `children` | (((string \| number \| boolean \| {} \| ReactElement<any, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> … |  |  | Content |
| `kl-id` | string |  |  |  |
| `onClose` | ((e?: MouseEvent<HTMLElement, MouseEvent>) => void) |  |  | Callback executed when tag is closed |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |
| `icon` | ReactNode |  |  | Icon |
| `truncation` | TruncationProps |  |  | Config for tag truncation |
| `outlined` | boolean |  |  | Is outlined |
| `interactive` | boolean |  |  | Make tag interactive |
| `isResponsive` | boolean |  |  | Flag that makes tag responsive If this option is enabled tag behaves like a block element |
| `theme` | light / dark |  |  | Custom theme |
| `mode` | high / low / info / medium / critical / positive |  | да | Color mode |

## Примеры (stories)

- Basic: `?path=/story/other-severity--basic`
- L 18 N: `?path=/story/other-severity--l-18-n`
- Interactive: `?path=/story/other-severity--interactive`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/other-severity--docs`
