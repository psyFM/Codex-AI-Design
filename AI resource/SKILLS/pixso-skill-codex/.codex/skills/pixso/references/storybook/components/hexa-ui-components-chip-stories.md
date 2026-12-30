# Chip

id: `hexa-ui-components-chip-stories`
Импорт в React: `import { Chip } from '@kl/hexa-ui'`

В качестве основы используется AntdTag из библиотеки Antd.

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

- Basic: `?path=/story/hexa-ui-components-chip-stories--basic`
- With Icon: `?path=/story/hexa-ui-components-chip-stories--with-icon`
- With Counter: `?path=/story/hexa-ui-components-chip-stories--with-counter`
- With Icon And Counter: `?path=/story/hexa-ui-components-chip-stories--with-icon-and-counter`
- Size: `?path=/story/hexa-ui-components-chip-stories--size`
- Truncate Width: `?path=/story/hexa-ui-components-chip-stories--truncate-width`
- Color Tokens: `?path=/story/hexa-ui-components-chip-stories--color-tokens`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-chip-stories--docs`
