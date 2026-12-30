import { useEffect, useState } from 'react'
import { Button, Text, Toggle } from '@kaspersky/hexa-ui'
import { ConfigProvider } from '@kaspersky/hexa-ui/design-system/context'
import { GlobalStyle } from '@kaspersky/hexa-ui/design-system/global-style'
import { themeColors } from '@kaspersky/hexa-ui/design-system/tokens'
import { ThemeKey } from '@kaspersky/hexa-ui/design-system/types'

export default function App () {
  const [theme, setTheme] = useState<ThemeKey>(ThemeKey.Light)
  const [enabled, setEnabled] = useState(true)

  // CSS-переменные тёмной темы объявлены под .theme-dark
  useEffect(() => {
    document.body.classList.toggle('theme-dark', theme === ThemeKey.Dark)
  }, [theme])

  const isDark = theme === ThemeKey.Dark

  return (
    <ConfigProvider theme={theme} locale='en-us'>
      <GlobalStyle />
      {/* ДС не красит body — фон страницы из токена */}
      <div style={{ minHeight: '100vh', boxSizing: 'border-box', padding: 24, display: 'flex', flexDirection: 'column', gap: 16, background: themeColors.bg.base[theme] }}>
        <Text type='H3'>Hexa UI app</Text>
        <Toggle checked={enabled} onChange={setEnabled}>Example toggle</Toggle>
        <div style={{ display: 'flex', gap: 8 }}>
          <Button mode='primary' text='Primary' />
          <Button mode='secondary' text={isDark ? 'Light theme' : 'Dark theme'}
            onClick={() => setTheme(isDark ? ThemeKey.Light : ThemeKey.Dark)} />
        </div>
      </div>
    </ConfigProvider>
  )
}
