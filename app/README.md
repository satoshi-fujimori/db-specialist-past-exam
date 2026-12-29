# DBスペシャリスト 午後問題演習アプリ（試作）

## 起動
```
cd app
npm install
npm run dev
```
表示された URL（通常は http://localhost:5173 ）をブラウザで開く。

## 構成
| 場所 | 内容 |
| --- | --- |
| `../json/` | 解答データ（年度ごと） |
| `../pdf/` | IPA の問題冊子・解答例 |
| `public/pages/` | 問題冊子のページ画像 |
| `scripts/make-pages.py` | ページ画像の作成（画像がある分は飛ばす） |
| `src/App.tsx` | 画面全体と問題の選択 |
| `src/PageViewer.tsx` | ページ画像の表示 |
| `src/AnswerPane.tsx` | 回答欄（現在は設問一覧のみ） |
| `src/data.ts` / `src/types.ts` | JSON の読み込みと型 |

## 出典
問題は IPA の過去問題。画面に年度・試験区分・問番号を表示する。
