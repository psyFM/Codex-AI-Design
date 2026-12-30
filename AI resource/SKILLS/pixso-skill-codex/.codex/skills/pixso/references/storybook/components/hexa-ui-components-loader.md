# Loader

id: `hexa-ui-components-loader`
Импорт в React: `import { Loader } from '@kl/hexa-ui'`

Компонент отвечающий за загрузку и запуск новых процессов

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `centered` | boolean |  |  | Is centered |
| `delay` | number |  |  | Specifies a delay in milliseconds for loading state (prevent flush) |
| `spinning` | boolean | true |  | Whether Spin is visible |
| `className` | string |  |  | Spinner className |
| `tip` | ReactNode |  |  | Customize description content when Spin has children |
| `theme` | light / dark |  |  | Custom theme |
| `mode` | default / inverted | default |  | Color mode |
| `size` | extraSmall / small / medium / large / extraLarge / extraSmall / small / medium / large / extraLarge | small |  | Size |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Playground: `?path=/story/hexa-ui-components-loader--playground`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-loader--docs`
