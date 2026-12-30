# Search

id: `hexa-ui-components-search-stories`
Импорт в React: `import { Search } from '@kl/hexa-ui'`

Компонент можно использовать для поиска контента.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `disabled` | boolean |  |  | Disabled |
| `value` | string |  |  | Controlled Value |
| `className` | string |  |  |  |
| `kl-id` | string |  |  |  |
| `onChange` | ((value: string, mask?: IMaskInputProps) => void) |  |  | Handler |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |
| `onClearClick` | (() => void) |  |  |  |
| `showClearButton` | boolean |  |  |  |
| `validationStatus` | default / error / success |  |  | Validation status |
| `searchIconTestId` | string |  |  |  |
| `dropdownOverlay` | DropdownOverlayProp |  |  |  |

## Примеры (stories)

- Basic: `?path=/story/hexa-ui-components-search-stories--basic`
- With Result: `?path=/story/hexa-ui-components-search-stories--with-result`
- Color Tokens: `?path=/story/hexa-ui-components-search-stories--color-tokens`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-search-stories--docs`
