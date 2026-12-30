# LockGroup

id: `hexa-ui-components-lockgroup-stories`
Импорт в React: `import { LockGroup } from '@kl/hexa-ui'`

Замок открыт — редактировать связанные с замком настройки можно, замок закрыт — редактирование распространяемой настройки запрещено

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `children` | ReactNode |  |  | Dependant from LockGroup components |
| `className` | string |  |  | CSS class to customize predefined LockGroup styles |
| `informationText` | ReactNode \| FC |  |  | Hint (Text or React component) to describe LockGroup behaviour with information icon and tooltip |
| `isHideLock` | boolean |  |  | Flag to hide lock icon. Header, Toggle and other parts are visible by default, they managed by different flags |
| `isHideControl` | boolean |  |  | Flag to hide lock icon, Toggle and whole right parts of LockGroup. Header and other parts are visible by default, they managed by different flags |
| `isLockClosed` | boolean |  |  | Flag to open or close lock and enable or disable Toggle |
| `isLockStatusNotDefined` | boolean |  |  | Flag to show NotDefined LockGroup status. It can happen when 2 dependant controls inherited from 2 different policies |
| `isLockDisabled` | boolean |  |  | Flag to disable Toggle, it will be impossible to change lock status |
| `isGroupDisabled` | boolean |  |  | Flag to disable dependant components |
| `isStandalone` | boolean |  |  | Flag to show LockGroup as standalone component: only lock icon and Toggle without header and dependant components |
| `onLockChange` | ((checked: boolean) => void) |  |  | Callback to handle Toggle change (and lock) |
| `statusText` | ReactNode |  |  | Text near Toggle and lock |
| `isChildrenOutlined` | boolean |  |  | Flag to show border around dependant components |
| `title` | ReactNode |  |  | Text which will be shown in LockGroup Header |
| `titleLevel` | H4 / H5 / H6 |  |  | Level for LockGroup Header — H6, H5, H4 |
| `titleTags` | string[] |  |  | @deprecated Use titleElementAfterInstead. List of Tags near Header. Used for example to show supported operating system for LockGroup |
| `titleElementAfter` | ReactNode |  |  | Element to render after title |
| `statusIcon` | warning |  |  | Status icon |
| `statusTooltip` | string |  |  | Tooltip text for status icon |
| `theme` | any |  |  | Custom theme |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Basic: `?path=/story/hexa-ui-components-lockgroup-stories--basic`
- With Information Text: `?path=/story/hexa-ui-components-lockgroup-stories--with-information-text`
- Element After: `?path=/story/hexa-ui-components-lockgroup-stories--element-after`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-lockgroup-stories--docs`
