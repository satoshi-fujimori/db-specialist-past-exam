import { useState } from 'react'
import { problemId, problems, problemTitle } from './data'
import AnswerPane from './AnswerPane'
import PageViewer from './PageViewer'

export default function App() {
  // 画面の状態は「どの問題を選んでいるか」だけ。変更すると画面が描き直される。
  const [selectedId, setSelectedId] = useState(problemId(problems[0]))
  const problem = problems.find((p) => problemId(p) === selectedId)!

  return (
    <div className="app">
      <header>
        <h1>DBスペシャリスト 午後問題演習</h1>
        <select value={selectedId} onChange={(e) => setSelectedId(e.target.value)}>
          {problems.map((p) => (
            <option key={problemId(p)} value={problemId(p)}>
              {problemTitle(p)}
            </option>
          ))}
        </select>
        <span className="source">{problem.source}</span>
      </header>
      <main>
        {/* key を変えると、問題を切り替えたときに表示位置が先頭に戻る */}
        <PageViewer key={`page-${selectedId}`} problem={problem} />
        <AnswerPane key={`answer-${selectedId}`} problem={problem} />
      </main>
    </div>
  )
}
