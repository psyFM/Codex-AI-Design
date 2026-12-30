# HexadecimalView

id: `early-adopt-hexadecimalview`
Импорт в React: `import { HexadecimalView } from '@kl/hexa-ui'`

Hexadecimal View — компонент для отображения сырых данных. Принимает как ArrayBuffer (view для ArrayBuffer), так и сырые данные в формате строки

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `content` | string \| ArrayBuffer |  | да |  |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |
| `kl-id` | string |  |  |  |

## Примеры (stories)

- Basic: `?path=/story/early-adopt-hexadecimalview--basic`
- Different Breakpoints: `?path=/story/early-adopt-hexadecimalview--different-breakpoints`
- With Long Content: `?path=/story/early-adopt-hexadecimalview--with-long-content`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/early-adopt-hexadecimalview--docs`
