# 開発の流れ

Issue(人間) → 実装と実装説明(AI) → CIとAIレビュー → 意図と差分のレビュー、マージ(人間)

1. `git switch main && git pull`
2. `git switch -c dev/12-short-name`（Issue #12 の例）
3. push して main 宛てのPRを作る
4. 自分の指摘を書く
5. 別の新しいClaude Codeセッションで `/review-issue 12`
6. CI成功と確認完了後、Squash mergeしてブランチを削除

## GitHubで手動設定すること（2026-12-30に設定済み）

リポジトリの画面で設定し、終わった項目にチェックを付ける。

リポジトリは公開（public）を前提にする。公開なら、GitHubの無料プランでもルールセットが強制される。非公開に変える場合、無料プランでは強制されない。

公開するので、PDFとページ画像（`pdf/`、`app/public/pages/`）はコミットしない。

### 公開設定

Settings → General → Danger Zone

- [x] リポジトリが Public になっていることを確認する（Private なら Change visibility で変える）

### ブランチ保護

Settings → Rules → Rulesets → New ruleset → New branch ruleset

- [x] Ruleset Name を `protect-main`、Enforcement status を Active にする
- [x] Bypass list は空のままにする
- [x] Target branches → Add target → Include default branch
- [x] Restrict deletions をオン
- [x] Block force pushes をオン
- [x] Require a pull request before merging をオン。Required approvals は 0（自分のPRは自分で承認できないため）
- [x] Require status checks to pass をオンにし、`app` と `security` を追加（候補に出ない場合は、CIを一度実行してから）

### マージ方法

Settings → General → Pull Requests

- [x] Allow squash merging だけをオン（merge commit と rebase merging はオフ）
- [x] Automatically delete head branches をオン

### 設定では防げないこと

AIが利用者の認証情報で操作すると、GitHubは本人と区別できない。マージは人間が画面から行う。
