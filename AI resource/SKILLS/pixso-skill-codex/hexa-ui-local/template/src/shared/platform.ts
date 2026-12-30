// Система, на которой открыт прототип: от неё зависят подписи и сами горячие клавиши (замечание дизайнера:
// HTML должен понимать, Mac это или Windows). Один источник для всего прототипа — таблица и виджет комментариев.
// userAgentData — новый API (Chromium), navigator.platform — запасной (Safari, Firefox), userAgent — последний.
type NavigatorUAData = { platform?: string }
const source = (): string => {
  const nav = navigator as Navigator & { userAgentData?: NavigatorUAData }
  return nav.userAgentData?.platform || navigator.platform || navigator.userAgent || ''
}

export const IS_MAC = /mac|iphone|ipad|ipod/i.test(source())

/** Клавиша-модификатор команд: на Windows и Linux — Ctrl; на Mac — ⌘ (её показываем в подписях) и Ctrl тоже:
 *  дизайнеры, привыкшие к Windows, жмут на Mac Ctrl+C, и без этого тост и копирование молча пропадали (замечание дизайнера) */
export const isCommandKey = (event: KeyboardEvent) => (IS_MAC ? event.metaKey !== event.ctrlKey : event.ctrlKey && !event.metaKey)

/** Подпись сочетания: hotkey('C') → «⌘C» на Mac, «Ctrl+C» на Windows */
export const hotkey = (key: string) => (IS_MAC ? `⌘${key}` : `Ctrl+${key}`)

/** Подпись сочетания с Option / Alt: altHotkey('C') → «⌥C» на Mac, «Alt+C» на Windows */
export const altHotkey = (key: string) => (IS_MAC ? `⌥${key}` : `Alt+${key}`)
