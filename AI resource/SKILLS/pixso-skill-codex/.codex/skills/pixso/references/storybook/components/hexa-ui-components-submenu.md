# Submenu

id: `hexa-ui-components-submenu`
Импорт в React: `import { Submenu } from '@kl/hexa-ui'`

Описание компонента Submenu — вертикальная навигация для разделов и вложенных пунктов в сайдбаре. Используйте компонент, когда выбор пункта должен открывать связанное содержимое рядом с навигацией. items Обязательный проп. Массив элементов подменю. Элемент имеет вариант row , title или divider ; у row могут быть вложенные пункты. Submenu Item: варианты title — заголовок группы. row — строка с…

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `theme` | light / dark |  |  | Custom theme |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |
| `items` | SubmenuItemProps[] |  | да | Array of submenu items |
| `defaultActiveKey` | string |  |  | Initial submenu item key, if activeKey is not set |
| `activeKey` | string |  |  | Current submenu item key |
| `onChange` | ((activeKey: string) => void) |  |  | Callback executed when active submenu item is changed |
| `truncateText` | boolean |  |  | Should truncate text if the text is too long |
| `collapseOnTextClick` | boolean |  |  | Should collapse submenu item tree when clicking on its text |
| `elementBefore` | ReactNode |  |  | Element before |
| `elementAfter` | ReactNode |  |  | Element after |

## Примеры (stories)

- Playground: `?path=/story/hexa-ui-components-submenu--playground`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-submenu--docs`
