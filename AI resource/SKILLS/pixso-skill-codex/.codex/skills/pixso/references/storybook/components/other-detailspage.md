# DetailsPage

id: `other-detailspage`
Импорт в React: `import { DetailsPage } from '@kl/hexa-ui'`

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `title` | ReactNode |  |  | The title of the Sidebar |
| `className` | string |  |  | The class name of the container of the Sidebar dialog |
| `theme` | light / dark |  |  | Custom theme |
| `onClose` | ((e: KeyboardEvent<HTMLDivElement> \| MouseEvent<HTMLDivElement \| HTMLButtonElement, MouseEvent>) => void) |  |  | Specify a callback that will be called when a user clicks mask, close button or Cancel button |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |
| `mask` | boolean |  |  | Whether to show mask or not |
| `footerLeft` | ReactNode |  |  | The footerRight of the Sidebar |
| `footerRight` | ReactNode |  |  | The footerLeft of the Sidebar |
| `getContainer` | string \| false \| HTMLElement \| getContainerFunc |  |  | The node where Sidebar will be put |
| `visible` | boolean |  |  | Whether the Sidebar dialog is visible or not |
| `zIndex` | number |  |  | The z-index of the Sidebar |
| `flex` | boolean |  |  | Is Sidebar adaptive to viewport |
| `headerActions` | ReactNode |  |  | Header actions should be placed at corner of Sidebar |
| `subtitle` | ReactNode |  |  | The subtitle of the Sidebar |
| `titlePrefix` | ReactNode |  |  | The element that is showing before the title |
| `titlePostfix` | ReactNode |  |  | The element that is showing after the title |
| `bodyStyle` | CSSProperties |  |  | Style of the Sidebar content part |
| `destroyOnClose` | boolean |  |  | Whether to unmount child components on closing Sidebar or not |
| `subHeader` | ReactNode |  |  | An element placed below the Title at the bottom of the Header |
| `truncateTitle` | boolean |  |  | @deprecated use titleLineClamp. If titleLineClamp >= 1 then truncateTitle: true |
| `titleLineClamp` | number |  |  | Number of not truncated lines, see https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/line-clamp |
| `noPaddingContent` | boolean |  |  | Remove padding from content |
| `closeTestId` | string |  |  | Specific testId for close button, is needed for autotests |
| `afterVisibleChange` | ((visible: boolean) => void) |  |  | Callback after the animation ends when switching drawers |
| `onChange` | ((activeKey: string) => void) |  |  | Callback executed when active submenu item is changed |
| `defaultActiveKey` | string |  |  | Initial submenu item key, if activeKey is not set |
| `navigation` | DetailsPageTabPane[] |  |  |  |
| `actions` | Partial<Record<"FIRST_ACTION" \| "SECOND_ACTION" \| "THIRD_ACTION", ActionType>> |  |  |  |

## Примеры (stories)

- Basic: `?path=/story/other-detailspage--basic`
- With Three Actions: `?path=/story/other-detailspage--with-three-actions`
- Without Actions: `?path=/story/other-detailspage--without-actions`
- Without Navigation: `?path=/story/other-detailspage--without-navigation`
- With Default Active Key: `?path=/story/other-detailspage--with-default-active-key`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/other-detailspage--docs`
