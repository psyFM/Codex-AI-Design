import ReactDOM from 'react-dom'
import '@kaspersky/hexa-ui/design-system/global-style/styles.css'
// Компактная шапка таблиц и сплошная линия под ней — обход Table 6.430.1 (hexa-ui gotchas, «Компактная шапка»)
import './shared/tableCompact.css'
import App from './App'
import ReviewLayer, { reviewEnabled } from './review/ReviewLayer'

// React 17: ReactDOM.render, не createRoot
ReactDOM.render(
  <>
    <App />
    {reviewEnabled() && <ReviewLayer />}
  </>,
  document.getElementById('root')
)
