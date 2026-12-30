# Wizard

id: `hexa-ui-components-wizard-stories`
Импорт в React: `import { Wizard } from '@kl/hexa-ui'`

Компонент Wizard позволяет пользователям проходить через последовательность шагов для выполнения определённой задачи. Компонент может быть представлен в виде сайдбара, страницы или модального окна.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `view` | page / sidebar / modal |  | да |  |
| `className` | string |  |  |  |
| `steps` | StepConfig[] |  | да |  |
| `lastItem` | boolean | true |  |  |
| `activeStep` | number |  |  |  |
| `initialStep` | number |  |  |  |
| `onStepChange` | ((step: number) => void) |  |  |  |
| `onFinish` | (() => void) |  |  |  |
| `onCancel` | (() => void) |  |  |  |
| `cancelButtonText` | string |  |  |  |
| `backButtonText` | string |  |  |  |
| `nextButtonText` | string |  |  |  |
| `finishButtonText` | string |  |  |  |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `isVertical` | boolean |  |  |  |
| `footerAdditionalElement` | ReactNode |  |  |  |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |
| `stepStackText` | ((currentStep: number, totalSteps: number) => string) |  |  |  |
| `modal` | (Pick<ModalProps, "visible"> & { title?: string; }) |  |  |  |
| `sidebar` | Pick<SidebarProps, "title" \| "size" \| "onClose" \| "mask" \| "visible" \| "zIndex" \| "flex" \| "headerActions" \| "s… |  |  |  |

## Примеры (stories)

- Page: `?path=/story/hexa-ui-components-wizard-stories--page`
- Page Vertical: `?path=/story/hexa-ui-components-wizard-stories--page-vertical`
- Sidebar: `?path=/story/hexa-ui-components-wizard-stories--sidebar`
- Modal: `?path=/story/hexa-ui-components-wizard-stories--modal`
- Page One Step: `?path=/story/hexa-ui-components-wizard-stories--page-one-step`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-wizard-stories--docs`
