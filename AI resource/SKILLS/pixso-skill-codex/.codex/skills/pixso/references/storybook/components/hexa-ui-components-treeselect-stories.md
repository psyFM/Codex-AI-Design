# TreeSelect

id: `hexa-ui-components-treeselect-stories`
Импорт в React: `import { TreeSelect } from '@kl/hexa-ui'`

Компонент TreeSelect похож на Select, но значения представлены в виде дерева. Подходит для любых данных, представленных в виде иерархии

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |
| `theme` | light / dark |  |  | Custom theme |
| `validationStatus` | default / error / success |  |  | Validation status |

## Примеры (stories)

- Basic: `?path=/story/hexa-ui-components-treeselect-stories--basic`
- Checkable: `?path=/story/hexa-ui-components-treeselect-stories--checkable`
- Color Tokens: `?path=/story/hexa-ui-components-treeselect-stories--color-tokens`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-treeselect-stories--docs`
