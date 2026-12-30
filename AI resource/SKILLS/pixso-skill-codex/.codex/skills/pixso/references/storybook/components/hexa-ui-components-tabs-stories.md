# Tabs

id: `hexa-ui-components-tabs-stories`
Импорт в React: `import { Tabs } from '@kl/hexa-ui'`

Переключения в одном окне, между несколькими вкладками.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `theme` | light / dark |  |  | Custom theme |
| `tabBarExtraContent` | ReactNode \| ComplexTabBarExtraContent |  |  | Extra content at left and right side of tabs. Intends should be set manually (until design review) |
| `className` | string |  |  | TabPane's className |
| `tabPosition` | left / top | top |  | Tabs position. @deprecated Vertical tabs are not recommended. Use Submenu component instead. |
| `activeKey` | string |  |  | Current TabPane's key |
| `defaultActiveKey` | string |  |  | Initial active TabPane's key, if activeKey is not set |
| `onChange` | ((activeKey: string) => boolean \| void \| Promise<boolean \| void>) |  |  | Callback executed when active tab is changed If `false` is returned, tab transition will be prevented |
| `onTabClick` | ((activeKey: string, e: KeyboardEvent<Element> \| MouseEvent<Element, MouseEvent>) => void) |  |  | Callback executed when tab is clicked |
| `style` | CSSProperties |  |  | Style properties |
| `destroyInactiveTabPane` | boolean | false |  | Whether destroy inactive TabPane when change tab |
| `padding` | boolean | false |  | Add horizontal padding (24px) |
| `noMargin` | boolean | false |  | Removes the margin from the component |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Basic: `?path=/story/hexa-ui-components-tabs-stories--basic`
- With Icon And Number: `?path=/story/hexa-ui-components-tabs-stories--with-icon-and-number`
- With Indicator: `?path=/story/hexa-ui-components-tabs-stories--with-indicator`
- With Info Icon: `?path=/story/hexa-ui-components-tabs-stories--with-info-icon`
- With Disabled: `?path=/story/hexa-ui-components-tabs-stories--with-disabled`
- Collapsed Horizontal Group: `?path=/story/hexa-ui-components-tabs-stories--collapsed-horizontal-group`
- Collapsed In Narrow Container: `?path=/story/hexa-ui-components-tabs-stories--collapsed-in-narrow-container`
- With Extra Content: `?path=/story/hexa-ui-components-tabs-stories--with-extra-content`
- Sidebar With Dynamic Tabs: `?path=/story/hexa-ui-components-tabs-stories--sidebar-with-dynamic-tabs`
- Stretched In Height: `?path=/story/hexa-ui-components-tabs-stories--stretched-in-height`
- With Textbox: `?path=/story/hexa-ui-components-tabs-stories--with-textbox`
- With Prevent Tab Change: `?path=/story/hexa-ui-components-tabs-stories--with-prevent-tab-change`
- Color Tokens: `?path=/story/hexa-ui-components-tabs-stories--color-tokens`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-tabs-stories--docs`
