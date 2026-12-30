# Checkbox

id: `hexa-ui-components-checkboxgroup`
Импорт в React: `import { Checkbox } from '@kl/hexa-ui'`

CheckboxGroup — группа связанных чекбоксов с общими настройками и единым выбором нескольких значений CheckboxGroup — когда пользователь выбирает несколько значений из одного набора опций: фильтры, настройки с несколькими флагами, списки разрешений. Группу сопровождайте общим заголовком поля ( Field ), а не отдельными чекбоксами без связи. Для одного булева выбора используйте [ Checkbox…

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

- Playground: `?path=/story/hexa-ui-components-checkboxgroup--playground`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-checkboxgroup--docs`
