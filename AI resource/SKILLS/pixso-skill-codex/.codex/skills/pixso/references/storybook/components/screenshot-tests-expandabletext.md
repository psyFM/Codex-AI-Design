# ExpandableText

id: `screenshot-tests-expandabletext`
Импорт в React: `import { ExpandableText } from '@kl/hexa-ui'`

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `children` | unknown |  |  |  |
| `kl-id` | string |  |  |  |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |
| `type` | "MTR3" \| "MTR4" \| "BTM2" \| "BTM3" \| "BTM4" \| "BTM5" \| "BTR2" \| "BTR3" \| "BTR4" \| "BTR5" \| "BTS4" \| "H1" \| "… | BTR3 |  | Text Type |
| `theme` | light / dark |  |  | Custom theme |
| `themedColor` | "disabled" \| "high" \| "low" \| "info" \| "medium" \| "critical" \| "positive" \| "primary" \| "secondary" \| "seconda… |  |  | @deprecated Use 'color' prop instead |
| `htmlTag` | span / h1 / h2 / h3 / h4 / h5 / h6 / p |  |  |  |
| `altText` | string |  |  | Alternative text |
| `onExpand` | ((expanded: boolean) => void) |  |  | Function-trigger when text expanded |
| `useGradient` | boolean | false |  | Fades the trailing edge of clipped text into the background behind it |

## Примеры (stories)

- States: `?path=/story/screenshot-tests-expandabletext--states`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/screenshot-tests-expandabletext--docs`
