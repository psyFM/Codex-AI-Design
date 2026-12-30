# Dropdown

id: `hexa-ui-components-dropdown-stories`
Импорт в React: `import { Dropdown } from '@kl/hexa-ui'`

Вспомогательный компонент отображения выпадающего списка с произвольным содержимым

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `overlay` | DropdownOverlayProp |  | да | The dropdown menu |
| `header` | DropdownStickyProp |  |  | Header element of dropdown menu |
| `footer` | DropdownStickyProp |  |  | Footer element of dropdown menu |
| `selectedItemsKeys` | string[] |  |  | The dropdown menu selected keys |
| `trigger` | string[] |  |  | The trigger mode which executes the dropdown action. Note that hover can't be used on touchscreens |
| `onVisibleChange` | ((visible: boolean) => void) |  |  | Called when the visible state is changed. Not trigger when hidden by click item |
| `onOverlayClick` | ((event: Event) => void) |  |  | Called when overlay is clicked |
| `onOverlaySelect` | SelectEventHandler |  |  | Called when menu item is selected |
| `closeOnSelect` | boolean |  |  | Close the dropdown when a menu item is selected. Set to `false` for multi-select menus. Default `true` |
| `visible` | boolean |  |  | Whether the dropdown menu is currently visible |
| `disabled` | boolean |  |  | Whether the dropdown menu is disabled |
| `loading` | boolean |  |  | Is loading |
| `placement` | topLeft / top / topRight / bottomLeft / bottom / bottomRight / bottomCenter / topCenter |  |  | Placement of popup menu |
| `overlayClassName` | string |  |  | The class name of the dropdown root element |
| `overlayStyle` | CSSProperties |  |  |  |
| `className` | string |  |  | Css class |
| `popupMaxHeight` | number |  |  | Set max height for dropdownMenu in pixels |
| `popupMaxWidth` | number |  |  | Set max width for dropdownMenu in pixels |
| `getPopupContainer` | ((node: HTMLElement) => HTMLElement) |  |  | To set the container of the dropdown menu |
| `children` | ReactNode |  |  | React children |
| `usePortal` | boolean |  |  | Shorthand getPopupContainer={() => document.body} |
| `closeOnScroll` | boolean |  |  | Close dropdown on scroll outside of dropdown overlay |
| `closeOnWindowBlur` | boolean |  |  | Close dropdown when browser window loses focus |
| `theme` | light / dark |  |  | Custom theme |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Overlay: `?path=/story/hexa-ui-components-dropdown-stories--overlay`
- Within Scrollable Container: `?path=/story/hexa-ui-components-dropdown-stories--within-scrollable-container`
- With Sticky Header And Footer: `?path=/story/hexa-ui-components-dropdown-stories--with-sticky-header-and-footer`
- Custom Popup Container: `?path=/story/hexa-ui-components-dropdown-stories--custom-popup-container`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-dropdown-stories--docs`
