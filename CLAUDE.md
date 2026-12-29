# CLAUDE.md

## 概要
データベーススペシャリスト試験の科目B（午後Ⅰ・午後Ⅱ）の過去問を、CBTに近い形式で解くアプリ。
利用者は受験する本人。フロントエンドのみで、バックエンド・DBは持たない。

## 設計文書
| 場所 | 役割 |
|---|---|
| `docs/design.md` | 仕様と実装方針の正本。実装を変えたら同じPRで更新する |
| `progress.md` | 解答データ作成の進捗と課題 |
| `docs/handover.md` | 現在地、解答データの作り方、未解決の点 |
| `json/` | 解答データの正本（年度ごと） |

- `docs/design.md` の「未決事項」は、決まったことにしない。選択肢を示して人間に決めてもらう。
- `json/` の解答は、IPAの解答例との照合なしに書き換えない。
- `pdf/` と `app/public/pages/` はコミットしない。
- 回答中の画面には `answer` と `answer_entities` を表示しない。

## コマンド・構成
`app/`（React / TypeScript / Vite）で実行する。起動手順と構成は `app/README.md`。

```bash
npm install
npm run dev     # http://localhost:5173
npm run build   # 型検査（tsc）とビルド
```
テストは未導入（`npm test` はまだない）。

@AGENTS.md
