import { useState } from 'react'
import { pageImageUrl } from './data'
import type { Problem } from './types'

type Tab = 'question' | 'notation_rules'

export default function PageViewer({ problem }: { problem: Problem }) {
  const [tab, setTab] = useState<Tab>('question')

  return (
    <section className="pane">
      <nav>
        <button aria-pressed={tab === 'question'} onClick={() => setTab('question')}>
          問題
        </button>
        <button aria-pressed={tab === 'notation_rules'} onClick={() => setTab('notation_rules')}>
          表記ルール
        </button>
      </nav>
      {/* key にタブ名を入れ、切り替えたら先頭から表示する */}
      <div className="scroll" key={tab}>
        {problem.pages[tab].map((page) => (
          <img key={page} src={pageImageUrl(problem, page)} alt={`PDFの${page}ページ`} />
        ))}
      </div>
    </section>
  )
}
