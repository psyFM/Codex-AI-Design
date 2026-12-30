// Слой комментариев дизайнера поверх прототипа. Собран на компонентах Hexa UI.
// Включён в режиме разработки (npm run dev) и в любой сборке с ?review в адресе.
// Комментарий привязан к элементу (CSS-селектор), экрану (адрес) и размеру окна.
// Хранение: review/comments.json через review-plugin.ts (dev и vite preview); без сервера — localStorage + «Скачать JSON».
// «Исправить» ставит открытым комментариям requestedAt; скрипт слежения (pixso/scripts/watch_comments.py) шлёт их Claude в чат.
//
// Устройство (приёмы Vercel Toolbar, Figma, Intercom):
// — парящая кнопка в углу; её можно утащить, при отпускании она прилипает к ближайшему углу и запоминает его;
// — клик открывает панель-всплывашку, привязанную к кнопке (растёт от неё вверх или вниз, выравнивается по стороне угла);
// — «Комментировать» закрывает панель и включает режим: сверху плашка-подсказка, на странице подсветка элемента;
// — клик по элементу открывает карточку ввода рядом с ним; пины с номерами — на открытых комментариях;
// — Esc и клик вне панели закрывают её (light dismiss); Esc не уходит в продукт, пока слой активен.
// Это инструмент ревью, не часть продукта: в сверку с Pixso слой не входит.
import {
  Button, Divider, SegmentedButton, Space, Tag, Text, Textbox, Tooltip,
} from '@kaspersky/hexa-ui'
import { ConfigProvider } from '@kaspersky/hexa-ui/design-system/context'
import { spacing } from '@kaspersky/hexa-ui/design-system/spacing'
import { ThemeKey } from '@kaspersky/hexa-ui/design-system/types'
// Иконка только в самой кнопке: у текстовых кнопок иконок нет
import { CrossS, Message } from '@kaspersky/hexa-ui-icons/16'
import { CSSProperties, PointerEvent as ReactPointerEvent, useCallback, useEffect, useRef, useState } from 'react'
import ReactDOM from 'react-dom'

type Comment = {
  id: string
  n: number
  createdAt: string
  text: string
  url: string
  title: string
  selector: string
  elText: string
  rect: { x: number; y: number; w: number; h: number }
  viewport: { w: number; h: number }
  status: 'open' | 'done'
  /** Дизайнер нажал «Исправить»: Claude получает комментарий в чат (скрипт слежения watch_comments.py) */
  requestedAt?: string
  resolution?: string
}

type Filter = 'open' | 'done'
type Corner = 'br' | 'bl' | 'tr' | 'tl'

const API = '/__review/comments'
const LS = 'review-comments'
const LS_CORNER = 'review-corner'
const UI = 'data-review-ui'
// Выше окон и сайдбара продукта (1000), ниже подсказок Hexa (1070): подсказки панели видны поверх неё.
// Нативный Popover API (top layer) не берём: он перекрыл бы подсказки Hexa, которые рисуются порталом в body.
const Z = 1060
const MARGIN = 16
// Кнопка и панель: размеры нужны для прилипания к углу и для ограничения высоты списка
const FAB = 48
const PANEL_W = 380
const ACCENT_BORDER = '2px solid var(--border--color--purple)'
const SHADOW = '0 12px 32px var(--elevation--large--2), 0 2px 6px var(--elevation--medium--2)'
const DRAG_THRESHOLD = 4

const here = () => location.pathname + location.hash

function selectorOf(el: Element): string {
  const parts: string[] = []
  let cur: Element | null = el
  while (cur && cur !== document.body && parts.length < 8) {
    const tid = cur.getAttribute('data-testid')
    if (tid) { parts.unshift(`[data-testid="${CSS.escape(tid)}"]`); break }
    if (cur.id) { parts.unshift(`#${CSS.escape(cur.id)}`); break }
    const tag = cur.tagName.toLowerCase()
    const parent: Element | null = cur.parentElement
    const same = parent ? Array.from(parent.children).filter((c) => c.tagName === cur!.tagName) : []
    parts.unshift(same.length > 1 ? `${tag}:nth-of-type(${same.indexOf(cur) + 1})` : tag)
    cur = parent
  }
  return parts.join(' > ')
}

function find(sel: string): Element | null {
  try { return document.querySelector(sel) } catch { return null }
}

// Подсказки Hexa рисуются порталом в body вне панели: тоже считаем интерфейсом ревью
function isUi(t: EventTarget | null) {
  return t instanceof Element && !!t.closest(`[${UI}], .ant-tooltip`)
}

function readCorner(): Corner {
  try {
    const v = localStorage.getItem(LS_CORNER)
    if (v === 'br' || v === 'bl' || v === 'tr' || v === 'tl') return v
  } catch { /* нет хранилища */ }
  return 'br'
}

// Нижний правый угол занят служебной кнопкой «States» (80 px, отступ 24). Кнопку ревью ставим в ряд с ней, левее,
// в пустую часть футера окна: над футером она закрывала бы пагинацию и выбор «20 / page», прижатые к низу таблицы
const cornerOffset = (c: Corner) => ({
  x: c === 'br' ? 24 + 80 + MARGIN : MARGIN,
  y: MARGIN,
})

// Координаты левого верхнего угла кнопки в углу окна: нужны, чтобы плавно «прилипнуть» после перетаскивания
function cornerXY(c: Corner) {
  const o = cornerOffset(c)
  return {
    x: c === 'br' || c === 'tr' ? innerWidth - FAB - o.x : o.x,
    y: c === 'br' || c === 'bl' ? innerHeight - FAB - o.y : o.y,
  }
}

const nearestCorner = (cx: number, cy: number): Corner =>
  `${cy > innerHeight / 2 ? 'b' : 't'}${cx > innerWidth / 2 ? 'r' : 'l'}` as Corner

// Карточка парящего слоя: заливка панели Hexa, акцентная рамка и тень — отличает слой от интерфейса продукта
const card = (extra?: CSSProperties): CSSProperties => ({
  boxSizing: 'border-box',
  background: 'var(--panel--bg--enabled)',
  border: ACCENT_BORDER,
  borderRadius: 12,
  boxShadow: SHADOW,
  padding: spacing.grouped,
  ...extra,
})

// Появление панели: прозрачность и сдвиг на 8 px от кнопки. Слой — инструмент ревью, обычный CSS здесь допустим.
const KEYFRAMES = `
@keyframes review-pop-up { from { opacity: 0; transform: translateY(8px) } to { opacity: 1; transform: none } }
@keyframes review-pop-down { from { opacity: 0; transform: translateY(-8px) } to { opacity: 1; transform: none } }
@keyframes review-fade { from { opacity: 0 } to { opacity: 1 } }
`

export default function ReviewLayer() {
  const [items, setItems] = useState<Comment[]>([])
  const [server, setServer] = useState(true)
  const [mode, setMode] = useState(false)
  const [open, setOpen] = useState(false)
  const [filter, setFilter] = useState<Filter>('open')
  const [corner, setCorner] = useState<Corner>(readCorner)
  // Перетаскивание кнопки: до отпускания и во время «прилипания» кнопка позиционируется по left/top
  const [drag, setDrag] = useState<{ x: number; y: number; settling: boolean } | null>(null)
  const [draft, setDraft] = useState<{ el: Element; text: string } | null>(null)
  const [hover, setHover] = useState<DOMRect | null>(null)
  const [, tick] = useState(0)
  const loaded = useRef(false)
  const fabRef = useRef<HTMLDivElement>(null)

  useEffect(() => {
    fetch(API).then((r) => {
      if (!r.ok || !(r.headers.get('content-type') || '').includes('json')) throw new Error()
      return r.json()
    }).then((d) => { setItems(d); loaded.current = true })
      .catch(() => {
        setServer(false)
        try { setItems(JSON.parse(localStorage.getItem(LS) || '[]')) } catch { /* пусто */ }
        loaded.current = true
      })
    let n = 0
    const t = setInterval(() => {
      tick((x) => x + 1)
      // Раз в ~3 секунды подтягиваем файл: ответы Claude и статусы видны без перезагрузки
      if (++n % 4 === 0 && loaded.current) {
        fetch(API).then((r) => (r.ok ? r.json() : Promise.reject())).then((d) => { if (Array.isArray(d)) setItems(d) }).catch(() => { /* нет сервера */ })
      }
    }, 800)
    const onKey = (e: KeyboardEvent) => {
      if (e.altKey && e.code === 'KeyC') { setOpen(false); setMode((m) => !m) }
    }
    window.addEventListener('keydown', onKey)
    return () => { clearInterval(t); window.removeEventListener('keydown', onKey) }
  }, [])

  const save = useCallback((next: Comment[]) => {
    setItems(next)
    if (server) {
      fetch(API, { method: 'PUT', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(next) })
        .catch(() => setServer(false))
    } else {
      try { localStorage.setItem(LS, JSON.stringify(next)) } catch { /* нет хранилища */ }
    }
  }, [server])

  // Esc слоя не должен доходить до интерфейса продукта (иначе закроется сайдбар или окно под ним).
  // Перехватываем в фазе захвата и только пока слой активен: режим комментария, черновик или открытая панель.
  // Слой не активен — Esc идёт в продукт как обычно.
  useEffect(() => {
    if (!mode && !draft && !open) return
    const onEsc = (e: KeyboardEvent) => {
      if (e.key !== 'Escape') return
      e.stopImmediatePropagation()
      e.preventDefault()
      if (draft) setDraft(null)
      else if (mode) setMode(false)
      else setOpen(false)
    }
    window.addEventListener('keydown', onEsc, true)
    return () => window.removeEventListener('keydown', onEsc, true)
  }, [mode, draft, open])

  // Клик вне панели закрывает её (light dismiss). Клик не блокируем: он работает в продукте как обычно.
  useEffect(() => {
    if (!open) return
    const onDown = (e: PointerEvent) => { if (!isUi(e.target)) setOpen(false) }
    document.addEventListener('pointerdown', onDown, true)
    return () => document.removeEventListener('pointerdown', onDown, true)
  }, [open])

  // Захват клика по элементу в режиме комментария
  useEffect(() => {
    if (!mode) { setHover(null); return }
    const move = (e: MouseEvent) => {
      if (isUi(e.target) || draft) return
      setHover((e.target as Element).getBoundingClientRect())
    }
    const click = (e: MouseEvent) => {
      if (isUi(e.target)) return
      e.preventDefault(); e.stopPropagation()
      // привязка к осмысленному элементу (кнопка, поле, ячейка), а не к span внутри него
      const t = e.target as Element
      const el = t.closest('button, a, input, select, textarea, label, th, td, h1, h2, h3, h4, h5, h6, [role]') || t
      if (!draft) setDraft({ el, text: '' })
    }
    const block = (e: Event) => { if (!isUi(e.target)) { e.preventDefault(); e.stopPropagation() } }
    document.addEventListener('mousemove', move, true)
    document.addEventListener('click', click, true)
    document.addEventListener('mousedown', block, true)
    document.addEventListener('mouseup', block, true)
    return () => {
      document.removeEventListener('mousemove', move, true)
      document.removeEventListener('click', click, true)
      document.removeEventListener('mousedown', block, true)
      document.removeEventListener('mouseup', block, true)
    }
  }, [mode, draft])

  const add = () => {
    if (!draft || !draft.text.trim()) return
    const r = draft.el.getBoundingClientRect()
    const c: Comment = {
      id: Math.random().toString(36).slice(2, 10),
      n: items.reduce((m, i) => Math.max(m, i.n), 0) + 1,
      createdAt: new Date().toISOString(),
      text: draft.text.trim(),
      url: here(),
      title: document.title,
      selector: selectorOf(draft.el),
      elText: ((draft.el as HTMLElement).innerText || draft.el.textContent || '').trim().slice(0, 80),
      rect: { x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height) },
      viewport: { w: innerWidth, h: innerHeight },
      status: 'open',
    }
    save([...items, c]); setDraft(null); setMode(false)
  }

  // «Исправить»: помечаем открытые комментарии запросом. Файл читаем заново и правим его версию,
  // чтобы не затереть статусы и ответы, которые Claude записал, пока страница была открыта.
  const requestFix = async () => {
    if (!server) return
    try {
      const r = await fetch(API)
      const fresh: Comment[] = r.ok ? await r.json() : items
      const at = new Date().toISOString()
      const next = fresh.map((c) => (c.status === 'open' && !c.requestedAt ? { ...c, requestedAt: at } : c))
      await fetch(API, { method: 'PUT', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(next) })
      setItems(next)
    } catch { setServer(false) }
  }

  const download = () => {
    const a = document.createElement('a')
    a.href = URL.createObjectURL(new Blob([JSON.stringify(items, null, 2)], { type: 'application/json' }))
    a.download = 'comments.json'; a.click()
  }

  const show = (c: Comment) => {
    if (c.url !== here()) { location.hash = c.url.split('#')[1] || '' }
    setTimeout(() => find(c.selector)?.scrollIntoView({ block: 'center', behavior: 'smooth' }), 300)
  }

  // ——— кнопка: тащится, прилипает к углу; короткий клик открывает и закрывает панель ———
  const onFabDown = (e: ReactPointerEvent) => {
    if (e.button !== 0) return
    const el = fabRef.current
    if (!el) return
    const r = el.getBoundingClientRect()
    const dx = e.clientX - r.x
    const dy = e.clientY - r.y
    const startX = e.clientX
    const startY = e.clientY
    let moved = false
    let last = { x: r.x, y: r.y }
    const move = (ev: PointerEvent) => {
      if (!moved && Math.hypot(ev.clientX - startX, ev.clientY - startY) < DRAG_THRESHOLD) return
      if (!moved) { moved = true; setOpen(false) }
      last = {
        x: Math.min(Math.max(0, ev.clientX - dx), innerWidth - FAB),
        y: Math.min(Math.max(0, ev.clientY - dy), innerHeight - FAB),
      }
      setDrag({ ...last, settling: false })
    }
    const up = () => {
      window.removeEventListener('pointermove', move)
      window.removeEventListener('pointerup', up)
      if (!moved) { if (mode) { setMode(false); setDraft(null) } else setOpen((o) => !o); return }
      const next = nearestCorner(last.x + FAB / 2, last.y + FAB / 2)
      try { localStorage.setItem(LS_CORNER, next) } catch { /* нет хранилища */ }
      setCorner(next)
      setDrag({ ...cornerXY(next), settling: true })
      // После перехода возвращаемся к позиционированию по краям окна: окно можно менять без пересчёта
      window.setTimeout(() => setDrag(null), 260)
    }
    window.addEventListener('pointermove', move)
    window.addEventListener('pointerup', up)
  }

  const onPage = items.filter((c) => c.url === here() && c.status === 'open')
  const openCount = items.filter((c) => c.status === 'open').length
  const doneCount = items.filter((c) => c.status === 'done').length
  const toSend = items.filter((c) => c.status === 'open' && !c.requestedAt).length
  const sent = items.filter((c) => c.status === 'open' && c.requestedAt).length
  const shown = items.filter((c) => c.status === filter)
  const dr = draft?.el.getBoundingClientRect()

  const isBottom = corner[0] === 'b'
  const isRight = corner[1] === 'r'
  const off = cornerOffset(corner)

  // Контейнер кнопки и панели: по краям окна; во время перетаскивания — по координатам указателя
  const dock: CSSProperties = drag
    ? { position: 'fixed', zIndex: Z, left: drag.x, top: drag.y, transition: drag.settling ? 'left .24s ease, top .24s ease' : 'none' }
    : {
        position: 'fixed', zIndex: Z, display: 'flex', gap: 12,
        flexDirection: isBottom ? 'column-reverse' : 'column',
        alignItems: isRight ? 'flex-end' : 'flex-start',
        ...(isBottom ? { bottom: off.y } : { top: off.y }),
        ...(isRight ? { right: off.x } : { left: off.x }),
      }

  const fabActive = open || mode
  // Список ограничиваем по высоте окна: панель не должна вылезать за экран при любой высоте
  const listMax = Math.max(120, innerHeight - 330)

  const list = (
    <Space direction="vertical" gap="related" align="stretch" wrap="nowrap" width="100%">
      <SegmentedButton isStretch value={[filter]} onChange={(v: string[]) => v[0] && setFilter(v[0] as Filter)}
        items={[{ value: 'open', text: `Открытые ${openCount}` }, { value: 'done', text: `Исправленные ${doneCount}` }]} />
      {!server && (
        <Space direction="vertical" gap="related" align="stretch" wrap="nowrap">
          <Text type="BTR4">Нет сервера ревью: комментарии лежат в этом браузере. Скачайте JSON и отдайте Claude.</Text>
          <Button mode="secondary" text="Скачать JSON" onClick={download} />
        </Space>
      )}
      {shown.length === 0 && (
        <Text type="BTR3">{filter === 'done' ? 'Исправленных комментариев пока нет.' : 'Открытых комментариев нет. Нажмите «Комментировать» и кликните по элементу.'}</Text>
      )}
      <div style={{ maxHeight: listMax, overflowY: 'auto' }}>
        {[...shown].reverse().map((c) => (
          <Space key={c.id} direction="vertical" gap="related" align="stretch" wrap="nowrap" width="100%">
            <Divider />
            <Space gap="related" align="start" wrap="nowrap">
              <Tag size="small" mode={c.status === 'done' ? 'grey' : 'purple'}>{c.n}</Tag>
              <Text type="BTR3">{c.text}</Text>
            </Space>
            <Text type="BTR4">{c.url}{c.elText ? ` · «${c.elText.slice(0, 40)}»` : ''}</Text>
            {c.status === 'open' && c.requestedAt && <div><Tag size="small" mode="marina">Отправлено Claude</Tag></div>}
            {c.resolution && (
              <Space gap="related" align="start" wrap="nowrap">
                <Tag size="small" mode="emerald">Claude</Tag>
                <Text type="BTR3">{c.resolution}</Text>
              </Space>
            )}
            <Space gap="related" align="center" wrap="wrap">
              <Button mode="tertiary" size="small" text="Показать" onClick={() => { setOpen(false); show(c) }} />
              <Button mode="tertiary" size="small"
                text={c.status === 'open' ? 'Готово' : 'Открыть снова'}
                onClick={() => save(items.map((i) => (i.id === c.id ? { ...i, status: i.status === 'open' ? 'done' : 'open', requestedAt: undefined } : i)))} />
              <Button mode="tertiary" size="small" text="Удалить" onClick={() => save(items.filter((i) => i.id !== c.id))} />
            </Space>
          </Space>
        ))}
      </div>
    </Space>
  )

  const panel = open && !drag && (
    <div role="dialog" aria-label="Ревью прототипа"
      style={card({ width: PANEL_W, animation: `${isBottom ? 'review-pop-up' : 'review-pop-down'} .14s ease-out` })}>
      <Space direction="vertical" gap="grouped" align="stretch" wrap="nowrap" width="100%">
        <Text type="BTM3">Ревью прототипа</Text>
        {list}
        <Divider />
        <Space gap="related" align="center" justify="flex-end" wrap="wrap">
          <Button mode="secondary" text="Комментировать" onClick={() => { setOpen(false); setMode(true) }} />
          {server && openCount > 0 && (
            <Tooltip text="Отправить открытые комментарии Claude в чат: он исправит прототип и ответит здесь">
              <Button mode="primary" disabled={toSend === 0} onClick={requestFix}
                text={toSend > 0 ? `Исправить (${toSend})` : `Отправлено · ждём Claude (${sent})`} />
            </Tooltip>
          )}
        </Space>
      </Space>
    </div>
  )

  return ReactDOM.createPortal(
    <ConfigProvider theme={ThemeKey.Light} locale="en-us">
      <style>{KEYFRAMES}</style>
      <div {...{ [UI]: '' }}>
        {hover && mode && !draft && (
          <div style={{ position: 'fixed', zIndex: Z - 5, pointerEvents: 'none', left: hover.x, top: hover.y, width: hover.width, height: hover.height,
            outline: '2px solid var(--border--color--purple)', background: 'var(--bg--purple_subtle--enabled)' }} />
        )}

        {mode && !draft && (
          // Плашка-подсказка режима: по центру сверху, чтобы не закрывать ни кнопку, ни панель
          <div style={card({ position: 'fixed', zIndex: Z, top: MARGIN, left: '50%', transform: 'translateX(-50%)', padding: spacing.related, animation: 'review-fade .14s ease-out' })}>
            <Space gap="grouped" align="center" wrap="nowrap">
              <Text type="BTM3">Кликните по элементу, к которому нужен комментарий</Text>
              <Button mode="secondary" size="small" text="Отмена · Esc" onClick={() => setMode(false)} />
            </Space>
          </div>
        )}

        {onPage.map((c) => {
          const el = find(c.selector)
          const r = el?.getBoundingClientRect()
          const x = r ? r.x + r.width - 10 : c.rect.x + c.rect.w - 10
          const y = r ? r.y - 10 : c.rect.y - 10
          return (
            <div key={c.id} onClick={() => { setFilter('open'); setOpen(true) }}
              style={{ position: 'fixed', zIndex: Z - 5, left: Math.max(0, x), top: Math.max(0, y), cursor: 'pointer', opacity: el ? 1 : 0.5 }}>
              <Tooltip text={c.text}><Tag size="small" mode="purple" interactive>{c.n}</Tag></Tooltip>
            </div>
          )
        })}

        {draft && dr && (
          // Карточка ввода рядом с элементом, как пин-всплывашка в Figma; не вылезает за края окна
          <div style={card({
            position: 'fixed', zIndex: Z, width: 340,
            left: Math.max(MARGIN, Math.min(dr.x, innerWidth - 340 - MARGIN)),
            top: Math.max(MARGIN, Math.min(dr.y + dr.height + 8, innerHeight - 230)),
            animation: 'review-fade .14s ease-out',
          })}
          onKeyDown={(e) => { if (e.key === 'Enter' && (e.metaKey || e.ctrlKey)) add() }}>
            <Space direction="vertical" gap="related" align="stretch" wrap="nowrap" width="100%">
              <Text type="BTM3">Что поправить?</Text>
              <Textbox.Textarea autoFocus value={draft.text} onChange={(text: string) => setDraft({ ...draft, text })} />
              <Space gap="related" justify="flex-end" wrap="nowrap">
                <Button mode="secondary" text="Отмена" onClick={() => setDraft(null)} />
                <Button mode="primary" text="Сохранить ⌘↵" disabled={!draft.text.trim()} onClick={add} />
              </Space>
            </Space>
          </div>
        )}

        <div style={dock}>
          <div ref={fabRef} onPointerDown={onFabDown} role="button" aria-label={open ? 'Закрыть ревью' : 'Открыть ревью'}
            style={{
              width: FAB, height: FAB, borderRadius: '50%', boxSizing: 'border-box', position: 'relative',
              display: 'flex', alignItems: 'center', justifyContent: 'center',
              cursor: drag ? 'grabbing' : 'grab', touchAction: 'none', userSelect: 'none',
              background: fabActive ? 'var(--bg--purple_subtle--enabled)' : 'var(--panel--bg--enabled)',
              border: ACCENT_BORDER, boxShadow: SHADOW,
              color: 'var(--border--color--purple)',
            }}>
            {fabActive ? <CrossS /> : <Message />}
            {!fabActive && openCount > 0 && (
              <span style={{
                position: 'absolute', top: -6, right: -6, minWidth: 20, height: 20, padding: '0 6px', boxSizing: 'border-box',
                borderRadius: 10, background: 'var(--border--color--purple)', color: 'var(--panel--bg--enabled)',
                fontSize: 12, lineHeight: '20px', textAlign: 'center', pointerEvents: 'none',
              }}>{openCount}</span>
            )}
          </div>
          {panel}
        </div>
      </div>
    </ConfigProvider>,
    document.body,
  )
}

export const reviewEnabled = () => import.meta.env.DEV || new URLSearchParams(location.search).has('review')
