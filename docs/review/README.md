# 開発の流れ

Issue(人間) → 実装と実装説明(AI) → CIとAIレビュー → 意図と差分のレビュー、マージ(人間)

1. `git switch main && git pull`
2. `git switch -c dev/12-short-name`（Issue #12 の例）
3. push して main 宛てのPRを作る
4. 自分の指摘を書く
5. 別の新しいClaude Codeセッションで `/review-issue 12`
6. CI成功と確認完了後、Squash mergeしてブランチを削除
