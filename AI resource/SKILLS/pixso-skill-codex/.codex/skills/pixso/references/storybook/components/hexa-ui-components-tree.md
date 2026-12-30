# TreeList

id: `hexa-ui-components-tree`
Импорт в React: `import { TreeList } from '@kl/hexa-ui'`

Компонент Tree предназначен для отображения иерархической структуры

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `theme` | light / dark |  |  | Custom theme |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |
| `loadData` | ((treeNode: EventDataNode) => Promise<void>) |  |  | Load data asynchronously |
| `icon` | ReactNode \| ((props: AntTreeNodeProps) => ReactNode) |  |  | Custom treeNode icon |
| `onSelect` | ((selectedKeys: Key[], info: { event: "select"; selected: boolean; node: EventDataNode; selectedNodes: (DataNode \| Bas… |  |  | Callback function for when the onSelect event occurs |
| `showIcon` | boolean |  |  | Shows an icon before a TreeNode's title. There is no default for this |
| `selectedKeys` | Key[] |  |  | Specifies the keys of the selected treeNodes |
| `treeData` | DataNode[] |  |  | The treeNodes data Array, if set it then you need not construct children TreeNode. (key should be unique across the whole array) |
| `disabled` | boolean | false |  | Whether disabled the tree |
| `draggable` | boolean \| DraggableFn \| DraggableConfig | false |  | Specifies whether this Tree or the node is draggable |
| `showLine` | boolean |  |  | Show tree line |
| `checkChildren` | boolean | true |  | Whether to check children if the parent node is checked. Has no effect if checkStrictly is true |
| `checkParents` | boolean | false |  | Whether to check/half check/uncheck parents if the node is checked. Has no effect if checkStrictly is true |
| `checkStrictly` | boolean | false |  | Check treeNode precisely; parent treeNode and children treeNodes are not associated |
| `onCheck` | ((checkedKeys: Key[] \| { checked: Key[]; halfChecked: Key[]; }, e: TreeCheckEvent) => void) |  |  | Callback function for when the onCheck event occurs |
| `checkedKeys` | Key[] |  |  | Specifies the keys of the checked treeNodes |
| `onExpand` | ((newExpandedKeys: Key[], info: { node: EventDataNode; expanded: boolean; nativeEvent: MouseEvent; }) => void) |  |  | Callback function for when a treeNode is expanded or collapsed |
| `expandedKeys` | Key[] |  |  | Specifies the keys of the expanded treeNodes |
| `onLoad` | ((loadedKeys: Key[], info: { event: "load"; node: EventDataNode; }) => void) |  |  | Callback function for when a treeNode is loaded by loadData function |
| `loadedKeys` | Key[] |  |  | Specifies the keys of the loaded treeNodes by loadData function |
| `autoExpandParent` | boolean |  |  | Whether to automatically expand a parent treeNode |
| `onDragStart` | ((info: NodeDragEventParams) => void) |  |  | Callback function for when the onDragStart event occurs |
| `onDragEnter` | ((info: NodeDragEventParams & { expandedKeys: Key[]; }) => void) |  |  | Callback function for when the onDragEnter event occurs |
| `onDragOver` | ((info: NodeDragEventParams) => void) |  |  | Callback function for when the onDragOver event occurs |
| `onDragLeave` | ((info: NodeDragEventParams) => void) |  |  | Callback function for when the onDragLeave event occurs |
| `onDragEnd` | ((info: NodeDragEventParams) => void) |  |  | Callback function for when the onDragEnd event occurs |
| `onDrop` | ((info: NodeDropEventParams) => void) |  |  | Callback function for when the onDrop event occurs |
| `onActionClick` | ((node: DataNode) => void) |  |  | Callback function for when the onClick event occurs on settings button |
| `renderAction` | (({ children, node }: PropsWithChildren<{ node: DataNode; }>) => void) |  |  | Custom render action. Children is ActionButton(Gear) |
| `actionIcon` | ReactNode |  |  | Custom action icon. Default is <SettingsGear /> |
| `defaultCheckedKeys` | Key[] |  |  | Specify the keys of the default checked treeNodes |
| `defaultExpandedKeys` | Key[] |  |  | Specify the keys of the default expanded treeNodes |
| `blockNode` | boolean |  |  | Whether treeNode fill remaining horizontal space |
| `allowUncheck` | boolean |  |  | Whether user can uncheck an item |
| `height` | number |  |  | Config virtual scroll height. Will not support horizontal scroll when enable this |
| `virtual` | boolean |  |  | Disable virtual scroll when set to false |
| `invalid` | boolean | false |  | Is invalid |
| `mode` | readOnly / multipleChoice / singleChoice | readOnly |  |  |

## Примеры (stories)

- Tree List Basic: `?path=/story/hexa-ui-components-tree--tree-list-basic`
- Tree List With Lines: `?path=/story/hexa-ui-components-tree--tree-list-with-lines`
- Tree List Load Data Asynchronously: `?path=/story/hexa-ui-components-tree--tree-list-load-data-asynchronously`
- Tree List With Search: `?path=/story/hexa-ui-components-tree--tree-list-with-search`
- Tree List With Search - Flat List: `?path=/story/hexa-ui-components-tree--tree-list-with-search-flat-list`
- Tree Nav Basic: `?path=/story/hexa-ui-components-tree--tree-nav-basic`
- Tree Nav With Lines: `?path=/story/hexa-ui-components-tree--tree-nav-with-lines`
- Tree Nav Multiple Choice With A Lot Of Data: `?path=/story/hexa-ui-components-tree--tree-nav-multiple-choice-with-a-lot-of-data`
- Tree Nav Load Data Asynchronously: `?path=/story/hexa-ui-components-tree--tree-nav-load-data-asynchronously`
- Tree Nav Draggable: `?path=/story/hexa-ui-components-tree--tree-nav-draggable`
- Tree Nav With Icons In Panel: `?path=/story/hexa-ui-components-tree--tree-nav-with-icons-in-panel`
- Color Tokens: `?path=/story/hexa-ui-components-tree--color-tokens`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-tree--docs`
