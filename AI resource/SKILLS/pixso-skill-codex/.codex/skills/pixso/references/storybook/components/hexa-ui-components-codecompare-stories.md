# CodeCompare

id: `hexa-ui-components-codecompare-stories`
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

- Code Compare: `?path=/story/hexa-ui-components-codecompare-stories--code-compare`
- Compare Mode: `?path=/story/hexa-ui-components-codecompare-stories--compare-mode`
- No Values: `?path=/story/hexa-ui-components-codecompare-stories--no-values`
- Equal Values: `?path=/story/hexa-ui-components-codecompare-stories--equal-values`
- Empty Values: `?path=/story/hexa-ui-components-codecompare-stories--empty-values`
- Right Options: `?path=/story/hexa-ui-components-codecompare-stories--right-options`
- No Values Loading: `?path=/story/hexa-ui-components-codecompare-stories--no-values-loading`
- Loading With Code: `?path=/story/hexa-ui-components-codecompare-stories--loading-with-code`
- Many Changes: `?path=/story/hexa-ui-components-codecompare-stories--many-changes`
- Readonly: `?path=/story/hexa-ui-components-codecompare-stories--readonly`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-codecompare-stories--docs`
