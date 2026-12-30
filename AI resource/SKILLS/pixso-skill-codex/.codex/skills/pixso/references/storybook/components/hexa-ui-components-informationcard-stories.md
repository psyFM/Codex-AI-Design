# InformationCard

id: `hexa-ui-components-informationcard-stories`
Импорт в React: `import { InformationCard } from '@kl/hexa-ui'`

Компонент InformationCard используется для группировки информации и опций для одной сущности.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `theme` | light / dark |  |  | Custom theme |
| `size` | small / medium |  |  | Card size |
| `style` | CSSProperties |  |  | Inline styles |
| `width` | string \| number | auto |  | Card width |
| `type` | horizontal / vertical / center | vertical |  | Card type |
| `selected` | boolean | false |  | Selected state |
| `disabled` | boolean | false |  | Disabled state |
| `interactive` | boolean | false |  | If interactive |
| `onClick` | MouseEventHandler<HTMLElement> |  |  | On click handler |
| `value` | ReactNode |  |  | Card value |
| `leftSide` | ReactNode |  |  | Left icon (with or without badge) |
| `title` | ReactNode |  |  | Card title |
| `description` | string |  |  | Card description |
| `rightCorner` | ReactNode |  |  | Right corner control |
| `footer` | ReactNode |  |  | Controls |
| `children` | ReactNode |  |  | Custom content |
| `className` | string |  |  | Component className |
| `leftSideClassName` | string |  |  | Left icon className |
| `titleClassName` | string |  |  | Title className |
| `descriptionClassName` | string |  |  | Description className |
| `rightCornerClassName` | string |  |  | Right corner className |
| `contentClassName` | string |  |  | Content className |
| `footerClassName` | string |  |  | Footer className |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Basic: `?path=/story/hexa-ui-components-informationcard-stories--basic`
- With Left Side And Footer: `?path=/story/hexa-ui-components-informationcard-stories--with-left-side-and-footer`
- With Children: `?path=/story/hexa-ui-components-informationcard-stories--with-children`
- Types: `?path=/story/hexa-ui-components-informationcard-stories--types`
- Controllable: `?path=/story/hexa-ui-components-informationcard-stories--controllable`
- Two Cards With Custom Height: `?path=/story/hexa-ui-components-informationcard-stories--two-cards-with-custom-height`
- Color Tokens: `?path=/story/hexa-ui-components-informationcard-stories--color-tokens`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-informationcard-stories--docs`
