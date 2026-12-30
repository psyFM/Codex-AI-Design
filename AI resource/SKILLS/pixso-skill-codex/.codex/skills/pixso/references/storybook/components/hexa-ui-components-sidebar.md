# Sidebar

id: `hexa-ui-components-sidebar`
Импорт в React: `import { Sidebar } from '@kl/hexa-ui'`

Боковая панель, область навигации. Появлется при нажатии на элемент с действием.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `className` | string |  |  | The class name of the container of the Sidebar dialog |
| `footer` | ReactNode |  |  | @deprecated use footerLeft / footerRight |
| `footerLeft` | ReactNode |  |  | The footerRight of the Sidebar |
| `footerRight` | ReactNode |  |  | The footerLeft of the Sidebar |
| `getContainer` | string \| false \| HTMLElement \| getContainerFunc |  |  | The node where Sidebar will be put |
| `mask` | boolean |  |  | Whether to show mask or not |
| `title` | ReactNode |  |  | The title of the Sidebar |
| `visible` | boolean |  |  | Whether the Sidebar dialog is visible or not |
| `zIndex` | number |  |  | The z-index of the Sidebar |
| `flex` | boolean |  |  | Is Sidebar adaptive to viewport |
| `headerActions` | ReactNode |  |  | Header actions should be placed at corner of Sidebar |
| `subtitle` | ReactNode |  |  | The subtitle of the Sidebar |
| `titlePrefix` | ReactNode |  |  | The element that is showing before the title |
| `titlePostfix` | ReactNode |  |  | The element that is showing after the title |
| `bodyStyle` | CSSProperties |  |  | Style of the Sidebar content part |
| `onClose` | ((e: KeyboardEvent<HTMLDivElement> \| MouseEvent<HTMLDivElement \| HTMLButtonElement, MouseEvent>) => void) |  |  | Specify a callback that will be called when a user clicks mask, close button or Cancel button |
| `destroyOnClose` | boolean |  |  | Whether to unmount child components on closing Sidebar or not |
| `subHeader` | ReactNode |  |  | An element placed below the Title at the bottom of the Header |
| `truncateTitle` | boolean |  |  | @deprecated use titleLineClamp. If titleLineClamp >= 1 then truncateTitle: true |
| `titleLineClamp` | number |  |  | Number of not truncated lines, see https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/line-clamp |
| `noPaddingContent` | boolean |  |  | Remove padding from content |
| `closeTestId` | string |  |  | Specific testId for close button, is needed for autotests |
| `afterVisibleChange` | ((visible: boolean) => void) |  |  | Callback after the animation ends when switching drawers |
| `size` | extraSmall / small / medium / large |  |  | Size |
| `theme` | light / dark |  |  | Custom theme |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Sidebar: `?path=/story/hexa-ui-components-sidebar--basic`
- Sidebar With Two Button: `?path=/story/hexa-ui-components-sidebar--sidebar-with-two-button`
- With Header Actions: `?path=/story/hexa-ui-components-sidebar--with-header-actions`
- Expandable: `?path=/story/hexa-ui-components-sidebar--expandable`
- With Subtitle: `?path=/story/hexa-ui-components-sidebar--with-subtitle`
- With Long Title: `?path=/story/hexa-ui-components-sidebar--with-long-title`
- With Fixed Elements: `?path=/story/hexa-ui-components-sidebar--with-fixed-elements`
- Without Overlay: `?path=/story/hexa-ui-components-sidebar--without-overlay`
- Sizes: `?path=/story/hexa-ui-components-sidebar--sizes`
- With Footer: `?path=/story/hexa-ui-components-sidebar--with-footer`
- Overlap: `?path=/story/hexa-ui-components-sidebar--overlap`
- Close Confirmation: `?path=/story/hexa-ui-components-sidebar--close-confirmation`
- Color Tokens: `?path=/story/hexa-ui-components-sidebar--color-tokens`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-sidebar--docs`
