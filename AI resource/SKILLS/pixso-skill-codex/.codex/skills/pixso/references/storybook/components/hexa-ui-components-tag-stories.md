# Tag

id: `hexa-ui-components-tag-stories`
Импорт в React: `import { Tag } from '@kl/hexa-ui'`

Его можно использовать для маркировки по измерению или свойству а так же при категоризации.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `size` | small / medium |  |  | Size |
| `theme` | light / dark |  |  | Custom theme |
| `mode` | neutral / purple / grey / marina / red / marengo / emerald / orange / yellow / violet / grass / ai |  |  | Color mode |
| `children` | ((string \| number \| boolean \| {} \| ReactElement<any, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \… |  |  | Content |
| `kl-id` | string |  |  |  |
| `icon` | ReactNode |  |  | Icon |
| `closable` | boolean |  |  | Is it closable? |
| `truncation` | TruncationProps |  |  | Config for tag truncation |
| `outlined` | boolean |  |  | Is outlined |
| `interactive` | boolean |  |  | Make tag interactive |
| `label` | ReactNode |  |  | Label |
| `disabled` | boolean |  |  | Is disabled |
| `readOnly` | boolean |  |  | Is readonly |
| `invalid` | boolean \| null |  |  | Is invalid |
| `onClose` | ((e?: MouseEvent<HTMLElement, MouseEvent>) => void) |  |  | Callback executed when tag is closed |
| `isResponsive` | boolean |  |  | Flag that makes tag responsive If this option is enabled tag behaves like a block element |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- States: `?path=/story/hexa-ui-components-tag-stories--states`
- Mode Variants: `?path=/story/hexa-ui-components-tag-stories--mode-variants`
- Basic: `?path=/story/hexa-ui-components-tag-stories--basic`
- Max Chars Tag: `?path=/story/hexa-ui-components-tag-stories--max-chars-tag`
- Responsive Tag: `?path=/story/hexa-ui-components-tag-stories--responsive-tag`
- Reduction Group: `?path=/story/hexa-ui-components-tag-stories--reduction-group`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-tag-stories--docs`
