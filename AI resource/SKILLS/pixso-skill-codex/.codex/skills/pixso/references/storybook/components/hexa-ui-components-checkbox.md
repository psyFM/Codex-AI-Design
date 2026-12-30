# Checkbox

id: `hexa-ui-components-checkbox`
Импорт в React: `import { Checkbox } from '@kl/hexa-ui'`

Checkbox — элемент для переключения булева состояния с опциональной подписью Checkbox — элемент выбора в формах, фильтрах и настройках: пользователь включает или выключает опцию, подтверждает условие или выбирает несколько значений из набора. Подпись формулируется как утверждение («Запомнить меня», «Показывать скрытые файлы»), а не как название действия. Для выбора одного значения из…

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `className` | string |  |  | Custom class name |
| `children` | ReactNode |  |  | React children |
| `theme` | light / dark |  |  | Custom theme |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |
| `readonly` | boolean |  |  | Is readonly |
| `invalid` | boolean |  |  | Is invalid |
| `role` | string | checkbox-group |  | HTML role |
| `onFocus` | FocusEventHandler |  |  | Called when the checkbox is focused |
| `required` | boolean |  |  | If form label is required |
| `tooltip` | ReactNode |  |  | Form label tooltip content |
| `mode` | primary / secondary | primary |  | Form label mode |
| `description` | string |  |  |  |
| `dependentElement` | ReactNode |  |  |  |

## Примеры (stories)

- Playground: `?path=/story/hexa-ui-components-checkbox--playground`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-checkbox--docs`
