import type { Problem, YearData } from './types'

// ../json にある年度ファイルをすべて読み込む。年度を足しても、ここは直さなくてよい。
const files = import.meta.glob<YearData>('../../json/*.json', { eager: true, import: 'default' })

export const problems: Problem[] = Object.values(files)
  .sort((a, b) => b.year.localeCompare(a.year))
  .flatMap((file) => file.problems)

const SECTION_LABEL = { PM1: '午後Ⅰ', PM2: '午後Ⅱ' }

/** 例: R07-PM1-Q1 */
export function problemId(p: Problem): string {
  return `${p.exam.year}-${p.exam.section}-Q${p.exam.number}`
}

/** 例: R07 秋期 午後Ⅰ 問1 */
export function problemTitle(p: Problem): string {
  const { year, term, section, number } = p.exam
  return `${year} ${term} ${SECTION_LABEL[section]} 問${number}`
}

/** 問題ページの画像。public/ 配下のファイルは URL のルートから参照できる。 */
export function pageImageUrl(p: Problem, page: number): string {
  const dir = p.question_pdf.replace(/\.pdf$/, '')
  return `${import.meta.env.BASE_URL}pages/${dir}/${String(page).padStart(2, '0')}.png`
}
