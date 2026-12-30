# Gallery

id: `other-gallery`
Импорт в React: `import { Gallery } from '@kl/hexa-ui'`

Компонент галереи. Используется для презентации скринов в миниатюре и разворота на весь экран.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `screensList` | ScreensListType |  | да | An array with images. Could be simple strings or objects with { preview: string, full: string } structure. |
| `value` | CurrentImage |  |  | A name of opened full screen image. Pass it if you want to make the gallery controllable. |
| `onChange` | HandleChangeCurrentImage |  |  | «value» change handler. Pass it if you want to make the gallery controllable. |
| `createSrc` | CreateImagePath |  |  | A full path creator. For example, when image names in the «screensList» ["1.png", "2.png"] need to be converted to ["https://url/1.png", "https://url/2.png"], … |
| `handleCustomImageLoad` | CustomLoader |  |  | Custom image loader. Pass it if you have special API to fetch images. Accepts image name and should return string that could be accepted by «src» attribute (ba… |
| `zoomInText` | ReactNode |  |  | Tooltip text for the zoom in button in the fullscreen image view. |
| `zoomOutText` | ReactNode |  |  | Tooltip text for the zoom out button in the fullscreen image view. |
| `imageLoadingFailureText` | ReactNode |  |  | A text of message indicating image loading failure in the fullscreen image view. |
| `screenPerPage` | 15 / 5 / 10 / 20 / 25 / 30 / 35 / 40 / 45 / 50 |  |  | Count of screens per page. Must be a multiple of 5, i.e. 5 or 10 or 15 and so on. Default is 10. |
| `hasConditionalPaging` | boolean |  |  | Should hide pagination when there are not enough screenshots for two or more pages. |
| `rootSelector` | string \| null |  |  | A selector of the root component of the app. Makes it blurry when fullscreen image is open. Default value is #root. Pass null if you want to remove blur behavi… |
| `noDataText` | string |  |  | Text which is displayed under icon when there is no screenshots available |
| `columnsNumber` | number |  |  | The number of columns |

## Примеры (stories)

- Simple: `?path=/story/other-gallery--simple`
- Simple With Fullscreens Only: `?path=/story/other-gallery--simple-with-fullscreens-only`
- Simple With Custom Src: `?path=/story/other-gallery--simple-with-custom-src`
- Simple With Broken Url: `?path=/story/other-gallery--simple-with-broken-url`
- Simple Controllable: `?path=/story/other-gallery--simple-controllable`
- Simple With Custom Per Page: `?path=/story/other-gallery--simple-with-custom-per-page`
- With Custom Loader: `?path=/story/other-gallery--with-custom-loader`
- With Custom Loader Controllable: `?path=/story/other-gallery--with-custom-loader-controllable`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/other-gallery--docs`
