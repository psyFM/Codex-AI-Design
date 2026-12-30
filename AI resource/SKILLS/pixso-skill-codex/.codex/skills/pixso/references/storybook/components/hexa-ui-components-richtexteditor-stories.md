# RichTextEditorContainer

id: `hexa-ui-components-richtexteditor-stories`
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

- Rich Text Enabled: `?path=/story/hexa-ui-components-richtexteditor-stories--rich-text-enabled`
- Read Only: `?path=/story/hexa-ui-components-richtexteditor-stories--read-only`
- Empty: `?path=/story/hexa-ui-components-richtexteditor-stories--empty`
- Custom Placeholder: `?path=/story/hexa-ui-components-richtexteditor-stories--custom-placeholder`
- With Text Limit: `?path=/story/hexa-ui-components-richtexteditor-stories--with-text-limit`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-richtexteditor-stories--docs`
