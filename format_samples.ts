// The 43 texts behind data/formats.csv: eight datasets of the TOON benchmark, cut to fewer rows, in up to six formats.
//
//   git clone https://github.com/toon-format/toon && git -C toon checkout 7c9067d07fda1d12269605bd187ffe523662de32
//   (cd toon && npx pnpm@12.16.1 install --frozen-lockfile --ignore-scripts --filter @toon/benchmarks)
//   TZ=America/Sao_Paulo node format_samples.ts toon formats
//   uv run token_tax.py count formats/*.txt
//
// Needs Node 24. The datasets and the encoders are TOON's own code. The time zone matters: their analytics generator
// reads the day of the week in local time. Every text is compared with its SHA-256 in data/formats.csv.
import { createHash } from 'node:crypto'
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs'
import { resolve } from 'node:path'
import { pathToFileURL } from 'node:url'

const [toon, out] = process.argv.slice(2)
if (!toon || !out) throw new Error('usage: node format_samples.ts <toon clone> <output folder>')

const load = (file: string) => import(pathToFileURL(resolve(toon, 'benchmarks/src', file)).href)
const { TOKEN_EFFICIENCY_DATASETS } = await load('datasets.ts')
const { FORMATS, supportsCSV } = await load('formats.ts')

// Rows kept from each dataset. The ones not listed are whole.
const ROWS: Record<string, number> = { tabular: 200, nested: 60, 'event-logs': 150, keyed: 150, 'nested-group': 120 }

const published = new Map(readFileSync(new URL('data/formats.csv', import.meta.url), 'utf8').trim().split('\n').slice(1)
  .map((line) => line.split(',')).map((cells) => [`${cells[0]}.${cells[1]}`, cells.at(-1)]))

mkdirSync(out, { recursive: true })
let different = 0
for (const dataset of TOKEN_EFFICIENCY_DATASETS) {
  let data = dataset.data
  const rows = ROWS[dataset.name]
  if (rows) {
    const [key, all] = Object.entries<any>(data)[0]!
    data = { ...data, [key]: Array.isArray(all) ? all.slice(0, rows) : Object.fromEntries(Object.entries(all).slice(0, rows)) }
  }
  for (const format of Object.values<any>(FORMATS)) {
    if (format.name === 'csv' && !supportsCSV(dataset)) continue
    const id = `${dataset.name}.${format.name}`
    const text = format.encode(data)
    writeFileSync(resolve(out, `${id}.txt`), text)
    if (createHash('sha256').update(text).digest('hex') !== published.get(id)) {
      different++
      console.log(`${id}: this is not the text we counted (SHA-256 differs)`)
    }
  }
}
console.log(`${published.size} texts published, ${different} differ`)
