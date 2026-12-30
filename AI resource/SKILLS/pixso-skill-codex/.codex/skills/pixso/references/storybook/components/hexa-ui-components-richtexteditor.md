# RichTextEditorContainer

id: `hexa-ui-components-richtexteditor`
Импорт в React: `import { RichTextEditorContainer } from '@kl/hexa-ui'`

Компонент для редактирования форматированного текста на базе Slate. Содержит готовый набор плагинов форматирования.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `textareaMode` | boolean \| RichTextEditorTextareaProps | false |  |  |
| `plugins` | Plugins |  | да |  |
| `limitTextSize` | number |  |  |  |
| `dividerPluginsProps` | DividerProps | { direction: 'vertical', mode: 'bold' } |  |  |
| `onChange` | (value: Descendant[]) => void |  | да |  |
| `enabled` | boolean | true |  |  |
| `autoFocus` | boolean | true |  |  |
| `readOnly` | boolean |  |  |  |
| `initialValue` | Descendant[] | [ { type: CustomFormats.PARAGRAPH, chil… |  |  |
| `placeholder` | string |  |  |  |
| `renderPlaceholder` | ((props: RenderPlaceholderProps) => ReactNode) |  |  |  |
| `onFocus` | (() => void) |  |  |  |
| `onBlur` | (() => void) |  |  |  |
| `testId` | string |  |  |  |
| `onHover` | ((isHovered: boolean) => void) |  |  |  |

## Примеры (stories)

- Playground: `?path=/story/hexa-ui-components-richtexteditor--playground`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-richtexteditor--docs`
