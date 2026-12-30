# Button

id: `hexa-ui-components-splitbutton`
Импорт в React: `import { Button } from '@kl/hexa-ui'`

Button — это интерактивный компонент, который используется для инициирования действий или выполнения команд в пользовательском интерфейсе, такие как отправка форм, запуск процессов или навигация по страницам.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `size` | small / medium / large / extraLarge | medium |  | Size |
| `theme` | light / dark |  |  | Custom theme |
| `mode` | ai / primary / secondary / tertiary / dangerFilled / dangerOutlined | primary |  | Color mode |
| `id` | string |  |  | Element id |
| `disabled` | boolean |  |  | Disabled state |
| `loading` | boolean |  |  | Loading state |
| `loadingSecond` | boolean |  |  | Loading state second |
| `className` | string |  |  | Css class |
| `iconBefore` | ReactNode |  |  | Icon before text |
| `iconAfter` | ReactNode |  |  | Icon after text |
| `onClick` | MouseEventHandler<HTMLElement> |  |  | On click handler |
| `text` | string |  |  | Text |
| `type` | button / submit / reset | button |  | HTML attribute 'type' |
| `isPressed` | boolean |  |  | Display in :active state |
| `children` | ReactNode |  |  | React children |
| `style` | CSSProperties |  |  |  |
| `form` | string |  |  | Html form attribute |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Playground: `?path=/story/hexa-ui-components-splitbutton--playground`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-splitbutton--docs`
