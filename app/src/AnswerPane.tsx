import { problemId } from './data'
import type { Problem } from './types'

// 回答欄は次の段階で作る。今は設問の一覧と形式だけを表示する。
export default function AnswerPane({ problem }: { problem: Problem }) {
  const prefix = `${problemId(problem)}-`

  return (
    <section className="pane">
      <div className="scroll">
        <ul className="questions">
          {problem.questions.map((q) => (
            <li key={q.id}>
              <span>設問 {q.id.replace(prefix, '')}</span>
              <code>{q.input_type}</code>
            </li>
          ))}
        </ul>
      </div>
    </section>
  )
}
