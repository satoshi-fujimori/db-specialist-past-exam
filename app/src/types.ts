// json/*.json の形。Java でいう DTO にあたる。

export type InputType = 'text' | 'select' | 'schema' | 'relationship' | 'relation_define'

export interface Question {
  id: string
  input_type: InputType
  config: Record<string, unknown> // 回答欄を作るための情報（回答中に使ってよい）
  answer: unknown[] //               正解（答え合わせのときだけ使う）
  answer_entities?: string[] //      正解（同上）
  note?: string
}

export interface Problem {
  source: string
  exam: {
    year: string
    term: string
    category: string
    section: 'PM1' | 'PM2'
    number: number
  }
  question_pdf: string
  pages: { notation_rules: number[]; question: number[] }
  questions: Question[]
}

export interface YearData {
  year: string
  problems: Problem[]
}
