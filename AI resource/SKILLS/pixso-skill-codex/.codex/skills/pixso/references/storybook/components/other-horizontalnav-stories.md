# HorizontalNav

id: `other-horizontalnav-stories`
Импорт в React: `import { HorizontalNav } from '@kl/hexa-ui'`

HorizontalNav — это интерактивный компонент...

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `activeKey` | string |  |  | Current horizontal navigation item key |
| `className` | string |  |  | Custom class name |
| `style` | CSSProperties |  |  | Inline styles |
| `borderless` | boolean | false |  |  |
| `items` | HorizontalNavItemProps[] |  |  |  |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- HorizontalNav: `?path=/story/other-horizontalnav-stories--horizontal-nav-basic`
- Borderless: `?path=/story/other-horizontalnav-stories--borderless`
- Controllable Active Key: `?path=/story/other-horizontalnav-stories--controllable-active-key`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/other-horizontalnav-stories--docs`
