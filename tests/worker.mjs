import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import worker from '../site/worker.mjs'
const call=(path,method='GET')=>worker.fetch(new Request('https://example.org'+path,{method}))
assert.equal(await (await call('/')).text(),readFileSync('site/index.html','utf8'))
assert.deepEqual(Buffer.from(await (await call('/turret.webp')).arrayBuffer()),readFileSync('site/turret.webp'))
assert.equal((await call('/cmd','POST')).status,405)
assert.equal((await call('/data')).status,404)
assert.equal(await (await call('/','HEAD')).text(),'')
