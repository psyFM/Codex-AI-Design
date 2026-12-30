# Toggle

id: `hexa-ui-components-toggle`
Импорт в React: `import { Toggle } from '@kl/hexa-ui'`

Toggle — элемент управления для переключения булевого состояния Toggle применяется для немедленного переключения настройки или функции без дополнительного подтверждения — когда изменение вступает в силу сразу. Используйте для бинарных параметров: включить/выключить функцию, активировать/деактивировать режим, показать/скрыть элемент интерфейса. Не используйте Toggle для выбора из более чем двух…

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `disabled` | boolean |  |  | Disabled state |
| `className` | string |  |  | Custom class name |
| `children` | ReactNode |  |  | React children |
| `readonly` | boolean |  |  | Readonly state |
| `labelPosition` | after / before |  |  | Label position |
| `text` | string |  |  | Text |
| `required` | boolean |  |  | If form label is required |
| `tooltip` | ReactNode |  |  | Form label tooltip |
| `description` | string |  |  |  |
| `dependentElement` | ReactNode |  |  |  |
| `theme` | light / dark |  |  | Custom theme |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Playground: `?path=/story/hexa-ui-components-toggle--playground`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-toggle--docs`
