# Modal

id: `hexa-ui-components-modal-stories`
Импорт в React: `import { Modal } from '@kl/hexa-ui'`

Компонент Modal используется для отображения какой-либо информации или для подтверждения действия без перехода на другую страницу.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `header` | ReactNode |  |  | Header |
| `content` | ReactNode |  |  | Content |
| `actions` | Partial<Record<"FIRST_ACTION" \| "SECOND_ACTION" \| "THIRD_ACTION", ActionType>> |  |  | Actions set, use the actions prop to let users act on the content in the modal |
| `customButtons` | ActionType[] |  |  | More buttons for modal, need for backward compatibility with console Confirmation Popup |
| `footerExtra` | ReactNode |  |  | Extra footer content. For Onboarding component only |
| `mode` | default / error / success / warning / ai / onboarding |  |  | Color mode |
| `size` | small / large |  |  | Size |
| `theme` | light / dark |  |  | Custom theme |
| `dialog` | { position: ModalPosition; } |  |  | Enables dialog mode: no overlay, non-blocking, always small size, aligned to bottom with configurable horizontal position. |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Basic: `?path=/story/hexa-ui-components-modal-stories--basic`
- Without Footer: `?path=/story/hexa-ui-components-modal-stories--without-footer`
- With Three Action Buttons: `?path=/story/hexa-ui-components-modal-stories--with-three-action-buttons`
- With Custom Buttons: `?path=/story/hexa-ui-components-modal-stories--with-custom-buttons`
- With Scroll And Long Title: `?path=/story/hexa-ui-components-modal-stories--with-scroll-and-long-title`
- Custom Modal Render: `?path=/story/hexa-ui-components-modal-stories--custom-modal-render`
- With Loading And Disabled Buttons: `?path=/story/hexa-ui-components-modal-stories--with-loading-and-disabled-buttons`
- Non Closable: `?path=/story/hexa-ui-components-modal-stories--non-closable`
- Dialog: `?path=/story/hexa-ui-components-modal-stories--dialog`
- Color Tokens: `?path=/story/hexa-ui-components-modal-stories--color-tokens`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-modal-stories--docs`
