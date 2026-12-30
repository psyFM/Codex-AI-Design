# WeeklySchedule

id: `other-weeklyschedule`
Импорт в React: `import { WeeklySchedule } from '@kl/hexa-ui'`

Компонент с выбором расписания по дням недели

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `initialState` | InitialSchedule |  | да | Initial state of the schedule, specified as an object with days of the week, each day of the week consists of array x24(one index - one hour) consisting of 0\|… |
| `onChange` | (value: InitialSchedule) => void |  | да | function that saves the schedule from component |
| `daysOfWeek` | DaysOfWeek |  | да | dictionaries for days of the week |
| `legend` | Legend |  | да | dictionaries for legend |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |
| `theme` | light / dark |  |  |  |

## Примеры (stories)

- Basic: `?path=/story/other-weeklyschedule--basic`
- With Initial Selected: `?path=/story/other-weeklyschedule--with-initial-selected`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/other-weeklyschedule--docs`
