# Select

id: `hexa-ui-components-select-stories`
Импорт в React: `import { Select } from '@kl/hexa-ui'`

Компонент, который позволяет выбрать значение из вариантов

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `theme` | light / dark |  |  | Custom theme |
| `renderFooter` | (() => Element) |  |  | Footer renderer |
| `renderHeader` | (() => Element) |  |  | Header renderer |
| `renderDropdown` | ((menu: ReactElement<any, string \| JSXElementConstructor<any>>) => ReactElement<any, string \| JSXElementConstructor<a… |  |  | Entire dropdown renderer. This prop is directly passing to Antd Select |
| `id` | string |  |  |  |
| `mode` | multiple / tags |  |  | Set mode of Select |
| `allowClear` | boolean |  |  | Show clear button |
| `autoClearSearchValue` | boolean | true |  | Whether the current search will be cleared on selecting an item. Only applies when mode is set to multiple or tags |
| `autoFocus` | boolean | false |  | Get focus by default |
| `defaultValue` | LabelValue \| LabelValue[] |  |  | Initial selected option |
| `disabled` | boolean | false |  | Whether disabled select |
| `readOnly` | boolean |  |  | Is readonly |
| `validationStatus` | default / error / success | default |  | Validation status |
| `dropdownClassName` | string |  |  | The class name of dropdown menu |
| `dropdownMaxHeight` | number |  |  |  |
| `filterOption` | boolean \| ((input: string, option: OptionProp) => boolean) |  |  | If true, filter options by input, if function, filter options against it. The function will receive two arguments, inputValue and option, if the function retur… |
| `filterSort` | ((optionA: OptionProp, optionB: OptionProp) => number) |  |  | Sort function for search options sorting, see Array.sort's compareFunction |
| `getPopupContainer` | ((node: HTMLElement) => HTMLElement) |  |  | Parent Node which the selector should be rendered to |
| `closeOnParentScroll` | boolean |  |  | If set to true, the select container will close when the parent scrollable element is scrolled |
| `loading` | boolean | false |  | Indicate loading state |
| `loadingError` | string \| ReactElement<any, string \| JSXElementConstructor<any>> |  |  | Loading error content showing in the dropdown. Overrides notFoundContent, options and notFoundContent props |
| `maxTagCount` | number \| "responsive" |  |  | Max tag count to show. responsive will cost render performance |
| `maxTagPlaceholder` | ReactNode \| ((omittedValues: DisplayValueType[]) => ReactNode) |  |  | Placeholder for not showing tags |
| `maxTagTextLength` | number |  |  | Max tag text length to show |
| `notFoundContent` | ReactNode |  |  | Specify content to show when no result matches |
| `open` | boolean |  |  | Controlled open state of dropdown |
| `optionFilterProp` | string | label |  | Which prop value of option will be used for filter if filterOption is true. If options is set, it should be set to label |
| `optionLabelProp` | string | label |  | Which prop value of option will render as content of select |
| `options` | OptionType[] |  |  | Select options. Will get better perf than jsx definition |
| `placeholder` | ReactNode |  |  | Placeholder of select |
| `placement` | topLeft / topRight / bottomLeft / bottomRight | bottomLeft |  | The position where the selection box pops up |
| `searchValue` | string |  |  | The current input "search" text |
| `showArrow` | boolean | true |  | Whether to show the drop-down arrow |
| `showSearch` | boolean | false |  | Whether select is searchable |
| `tokenSeparators` | string[] |  |  | Separator used to tokenize, only applies when mode="tags" |
| `allowNonUniqueValues` | boolean |  |  | Allowed add non unique values in tag mode. In this mode the original value lies in title field. Value of any element have LabeledValue type even if you give it… |
| `value` | LabelValue \| LabelValue[] |  |  | Current selected option (considered as a immutable array) |
| `virtual` | boolean | false |  | Disable virtual scroll when set to false |
| `hasMore` | boolean |  |  | Show spinner at the end of options |
| `onLoadMore` | (() => void) |  |  | Called when the user scrolls to the end of options. Using with *hasMore* prop Note: Does not work if the *virtual* prop is false Note 2: Trigger the function o… |
| `onBlur` | FocusEventHandler |  |  | Called when blur |
| `onChange` | ((value: any, option: OptionProp \| OptionProp[]) => void) |  |  | Called when select an option or input value change |
| `onClear` | (() => void) |  |  | Called when clear |
| `onDeselect` | ((value: SelectValue, option: OptionProp \| OptionProp[]) => void) |  |  | Called when an option is deselected, param is the selected option's value. Only called for multiple or tags, effective in multiple or tags mode only |
| `onDropdownVisibleChange` | ((open: boolean) => void) |  |  | Called when dropdown opens |
| `onFocus` | FocusEventHandler |  |  | Called when focused |
| `onInputKeyDown` | (() => void) |  |  | Called when key is pressed |
| `onMouseEnter` | (() => void) |  |  | Called when mouse enter |
| `onMouseLeave` | (() => void) |  |  | Called when mouse leaves |
| `onPopupScroll` | (() => void) |  |  | Called when dropdown scrolls |
| `onSearch` | ((value: string) => void) |  |  | Callback function that is fired when input changed |
| `onSelect` | ((value: SelectValue, option: OptionProp \| OptionProp[]) => void) |  |  | Called when an option is selected, the params are option's value (or key) and option instance |
| `labelInValue` | boolean |  |  | Whether to embed label in value, turn the format of value from string to { value: string, label: ReactNode } |
| `className` | string |  |  | Custom class name |
| `style` | CSSProperties |  |  |  |
| `tagRender` | ((props: CustomTagProps) => ReactElement<any, string \| JSXElementConstructor<any>>) |  |  | Customize tag render, only applies when mode is set to multiple or tags |
| `dropdownStyle` | CSSProperties |  |  | The style of dropdown menu |
| `usePortal` | boolean |  |  | Shorthand getPopupContainer={() => document.body} |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Basic: `?path=/story/hexa-ui-components-select-stories--basic`
- With Default Value: `?path=/story/hexa-ui-components-select-stories--with-default-value`
- With Disabled: `?path=/story/hexa-ui-components-select-stories--with-disabled`
- With Validation Statuses: `?path=/story/hexa-ui-components-select-stories--with-validation-statuses`
- Multiselect: `?path=/story/hexa-ui-components-select-stories--multiselect`
- Multiselect With Search: `?path=/story/hexa-ui-components-select-stories--multiselect-with-search`
- Select With Search: `?path=/story/hexa-ui-components-select-stories--select-with-search`
- With Show Search And Allow Clear: `?path=/story/hexa-ui-components-select-stories--with-show-search-and-allow-clear`
- Tags: `?path=/story/hexa-ui-components-select-stories--tags`
- With Footer: `?path=/story/hexa-ui-components-select-stories--with-footer`
- With Header: `?path=/story/hexa-ui-components-select-stories--with-header`
- Custom Dropdown: `?path=/story/hexa-ui-components-select-stories--custom-dropdown`
- With Actions: `?path=/story/hexa-ui-components-select-stories--with-actions`
- With Custom Elements: `?path=/story/hexa-ui-components-select-stories--with-custom-elements`
- Select With Grouped Options: `?path=/story/hexa-ui-components-select-stories--select-with-grouped-options`
- Loading: `?path=/story/hexa-ui-components-select-stories--loading`
- Loading More Options: `?path=/story/hexa-ui-components-select-stories--loading-more-options`
- Loading Error: `?path=/story/hexa-ui-components-select-stories--loading-error`
- No Data: `?path=/story/hexa-ui-components-select-stories--no-data`
- Parent Scroll: `?path=/story/hexa-ui-components-select-stories--parent-scroll`
- Color Tokens: `?path=/story/hexa-ui-components-select-stories--color-tokens`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-select-stories--docs`
