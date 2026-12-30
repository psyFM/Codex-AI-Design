// Комментарии дизайнера к прототипу: dev-сервер и `vite preview` хранят их в review/comments.json.
// Claude читает этот файл, правит прототип и ставит комментарию status "done" и resolution.
// Слой комментариев — инструмент ревью, а не часть продукта: в сверку с Pixso не входит.
import fs from 'node:fs'
import path from 'node:path'
import type { Plugin, Connect } from 'vite'

const FILE = path.resolve(process.cwd(), 'review/comments.json')

function read(): unknown[] {
  try { return JSON.parse(fs.readFileSync(FILE, 'utf8')) } catch { return [] }
}

const handler: Connect.NextHandleFunction = (req, res, next) => {
  if (!req.url || !req.url.startsWith('/__review/comments')) return next()
  if (req.method === 'GET') {
    res.setHeader('Content-Type', 'application/json; charset=utf-8')
    res.end(JSON.stringify(read()))
    return
  }
  if (req.method === 'PUT') {
    let body = ''
    req.on('data', (c) => { body += c; if (body.length > 2_000_000) req.destroy() })
    req.on('end', () => {
      try {
        const data = JSON.parse(body)
        if (!Array.isArray(data)) throw new Error('not array')
        fs.mkdirSync(path.dirname(FILE), { recursive: true })
        fs.writeFileSync(FILE, JSON.stringify(data, null, 2) + '\n')
        res.statusCode = 204
        res.end()
      } catch {
        res.statusCode = 400
        res.end('bad json')
      }
    })
    return
  }
  res.statusCode = 405
  res.end()
}

export default function reviewComments(): Plugin {
  return {
    name: 'review-comments',
    configureServer(server) { server.middlewares.use(handler) },
    configurePreviewServer(server) { server.middlewares.use(handler) },
  }
}
