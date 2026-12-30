# CodeViewer

id: `hexa-ui-components-codeviewer-stories`
Импорт в React: `import { CodeViewer } from '@kl/hexa-ui'`

Нотации и языки по умолчанию: HTML, JSON, XML, JavaScript, JSX, TypeScript, TSX.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `theme` | light / dark |  |  | Custom theme |
| `className` | string |  |  | Custom class name |
| `wrapperClassName` | string |  |  | Wrapper class name |
| `initialValue` | string \| null |  |  | Initial code |
| `onChange` | ((text: string, update: ViewUpdate) => unknown) |  |  | On change handler |
| `readonly` | boolean |  |  | Readonly state |
| `validationStatus` | default / error / success |  |  | Validation status |
| `resizable` | boolean |  |  | Resizable view |
| `resizeAxis` | none / both / x / y |  |  | Resize axis |
| `language` | string \| number \| symbol |  | да | Language |
| `linter` | LintSource |  |  | Linter source |
| `completions` | Extension |  |  | Custom completions source |
| `customLanguages` | CustomLanguages |  |  | Custom languages |
| `width` | number |  |  | Width |
| `height` | number |  |  | Height |
| `linesHighlighted` | string[] |  |  | Lines ['from1-to1', 'from2', ..., 'fromN-toN'] to be highlighted in readonly state |
| `minConstraints` | [number, number] |  |  | Minimal size constraints |
| `maxConstraints` | [number, number] |  |  | Maximal size constraints |
| `lineWrapping` | boolean |  |  | Enable line wrapping |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Basic: `?path=/story/hexa-ui-components-codeviewer-stories--basic`
- Example HTML: `?path=/story/hexa-ui-components-codeviewer-stories--example-html`
- Example JSON: `?path=/story/hexa-ui-components-codeviewer-stories--example-json`
- Example JSON With Completions: `?path=/story/hexa-ui-components-codeviewer-stories--example-json-with-completions`
- Example XML: `?path=/story/hexa-ui-components-codeviewer-stories--example-xml`
- Example Yara: `?path=/story/hexa-ui-components-codeviewer-stories--example-yara`
- Example TSX: `?path=/story/hexa-ui-components-codeviewer-stories--example-tsx`
- With Linter: `?path=/story/hexa-ui-components-codeviewer-stories--with-linter`
- Color Tokens: `?path=/story/hexa-ui-components-codeviewer-stories--color-tokens`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-codeviewer-stories--docs`
