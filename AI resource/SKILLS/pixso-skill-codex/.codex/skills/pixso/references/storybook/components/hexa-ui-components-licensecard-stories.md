# LicenseCard

id: `hexa-ui-components-licensecard-stories`
Импорт в React: `import { LicenseCard } from '@kl/hexa-ui'`

LicenseCard компонент для отображения лицензий продуктов Лаборатории Касперского

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `theme` | light / dark |  |  | License Card theme |
| `mode` | warning / valid / expiresSoon / expired / finished / notActivated | valid |  | License Card mode |
| `title` | string |  |  | License title |
| `number` | string |  | да | License number |
| `minWidth` | string \| number | auto |  | License Card min-width |
| `expirationDate` | Date |  |  | License expiration date |
| `daysRemaining` | number |  |  | License days remaining |
| `activationDate` | Date |  |  | License activation date |
| `term` | number |  |  | License term |
| `iconBefore` | ReactNode |  |  | Icon display before the title |
| `elementAfter` | ReactNode |  |  | Element display after the title (only visible in compact mode) |
| `compact` | boolean | false |  | Compact layout mode |
| `leftSideClassName` | string |  |  | Left icon className |
| `rightSideClassName` | string |  |  | Right icon className |
| `actions` | ReactNode |  |  | Actions |
| `children` | ReactNode |  |  | Content of the Card |
| `style` | CSSProperties |  |  | Inline styles |
| `className` | string |  |  | Component className |
| `statusSection` | boolean | true |  | Show / hide status section |
| `validitySection` | boolean | true |  | Show / hide validity section |
| `licenseKeyStatus` | string |  |  | Label for license status |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Basic: `?path=/story/hexa-ui-components-licensecard-stories--basic`
- With Icon Before: `?path=/story/hexa-ui-components-licensecard-stories--with-icon-before`
- With Actions: `?path=/story/hexa-ui-components-licensecard-stories--with-actions`
- With Children: `?path=/story/hexa-ui-components-licensecard-stories--with-children`
- Only Children: `?path=/story/hexa-ui-components-licensecard-stories--only-children`
- Compact: `?path=/story/hexa-ui-components-licensecard-stories--compact`
- Color Tokens: `?path=/story/hexa-ui-components-licensecard-stories--color-tokens`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-licensecard-stories--docs`
