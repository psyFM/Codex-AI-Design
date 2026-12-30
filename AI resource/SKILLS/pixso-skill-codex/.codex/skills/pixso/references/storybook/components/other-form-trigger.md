# FormTrigger

id: `other-form-trigger`
Импорт в React: `import { FormTrigger } from '@kl/hexa-ui'`

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |
| `actionText` | ReactNode |  |  | Button text |
| `description` | ReactNode |  |  | Description |
| `onClick` | MouseEventHandler<HTMLElement> |  | да | Called after clicking |
| `title` | ReactNode |  | да | Title |
| `type` | link / button | FormTriggerType.Link |  | Link or Button type |
| `role` | string |  |  | HTML role |
| `disabled` | boolean |  |  | Disable component |

## Примеры (stories)

- Basic: `?path=/story/other-form-trigger--basic`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/other-form-trigger--docs`
