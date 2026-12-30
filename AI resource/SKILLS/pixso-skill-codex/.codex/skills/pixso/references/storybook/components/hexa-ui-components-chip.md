# Chip

id: `hexa-ui-components-chip`
Импорт в React: `import { Chip } from '@kl/hexa-ui'`

Описание компонента Chip показывает выбранное условие и даёт возможность его снять. Chip используется там, где значение уже выбрано и его можно убрать сразу: сбросить один фильтр или убрать категорию из списка. Контент В фильтрах таблиц лейбл Chip содержит выбранное условие. Используется пара «параметр: значение», например «Приоритет: высокий». В Chip всегда есть текст и иконка удаления: по ним…

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `theme` | light / dark |  |  | Custom theme |
| `size` | medium / large |  |  | Chip size |
| `label` | ReactNode |  |  | Chip label |
| `icon` | ReactElement<any, string \| JSXElementConstructor<any>> |  |  | Icon before label |
| `counter` | number |  |  | Counter value |
| `disabled` | boolean | false |  | Disabled state |
| `truncationWidth` | number |  |  | The width at which the chip will be truncated |
| `onClose` | ((e?: MouseEvent<HTMLElement, MouseEvent>) => void) |  |  | Callback executed when tag is closed |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Playground: `?path=/story/hexa-ui-components-chip--playground`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-chip--docs`
