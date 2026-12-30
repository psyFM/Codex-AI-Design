# Uploader

id: `hexa-ui-components-uploader`
Импорт в React: `import { Uploader } from '@kl/hexa-ui'`

Компонент Uploader используется для загрузки файлов пользователями на платформу. Он позволяет выбрать один или несколько файлов вручную или перетаскиванием (drag and drop) в интерфейс. Upload автоматически проверяет размер, количество и формат файлов, чтобы соответствовать установленным ограничениям, и информирует пользователя о возникших ошибках

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `className` | string |  |  |  |
| `disabled` | boolean |  |  |  |
| `description` | ReactNode |  |  |  |
| `fileList` | UploadFile<any>[] |  |  |  |
| `fullHeight` | boolean |  |  | Expand the drag and drop container vertically as much as possible. Only for `medium` size |
| `manual` | boolean |  |  | Do not upload automatically |
| `maxCount` | number |  |  | Max number of files that can be uploaded |
| `maxFileSize` | number |  |  | Max size of a single file (Kilobyte) |
| `maxTotalSize` | number |  |  | Max size of all files (Kilobyte) |
| `onChange` | ((info: UploadChangeParam) => void) |  |  |  |
| `onDownload` | ((file: UploadFile<any>) => void) |  |  |  |
| `onDownloadAll` | (() => void) |  |  |  |
| `onRemove` | ((file: UploadFile<any>) => void) |  |  |  |
| `showProgress` | boolean |  |  | Should show progress of uploading files |
| `size` | small / medium | medium |  |  |
| `style` | CSSProperties |  |  |  |
| `theme` | light / dark |  |  |  |
| `truncateFileName` | boolean | true |  | Shorten a long file name with ellipses if it doesn't fit on one line |
| `validationStatus` | default / error |  |  |  |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Playground: `?path=/story/hexa-ui-components-uploader--playground`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-uploader--docs`
