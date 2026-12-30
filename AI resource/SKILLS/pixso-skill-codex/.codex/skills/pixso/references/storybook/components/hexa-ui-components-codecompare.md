# CodeCompare

id: `hexa-ui-components-codecompare`
Импорт в React: `import { CodeCompare } from '@kl/hexa-ui'`

Code compare — компонент для визуального сравнения двух версий кода, конфигурационных файлов или данных.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `options` | IVersionOption[] |  | да |  |
| `rightOptions` | IVersionOption[] |  |  |  |
| `compareMode` | unified / split | split |  |  |
| `oldVersion` | IVersionOption |  |  |  |
| `newVersion` | IVersionOption |  |  |  |
| `oldValue` | string |  |  |  |
| `newValue` | string |  |  |  |
| `loading` | boolean | false |  |  |
| `readOnly` | boolean | false |  |  |
| `onVersionChange` | ((leftVersion?: IVersionOption, rightVersion?: IVersionOption) => void) \| undefined |  |  |  |

## Примеры (stories)

- Playground: `?path=/story/hexa-ui-components-codecompare--playground`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-codecompare--docs`
