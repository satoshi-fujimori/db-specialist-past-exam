# DBスペシャリスト午後問題演習アプリ 仕様と実装方針

このファイルが仕様と実装方針の正本。実装を変えたら同じPRで更新する。

## 目的と範囲

データベーススペシャリスト試験の科目B（午後Ⅰ・午後Ⅱ）の過去問を、CBTに近い形式で解くアプリを作る。まずは令和7年度のデータで画面を試作する。

| 項目 | 方針 |
| --- | --- |
| 構成 | フロントエンドのみ（React。ビルドはViteを想定） |
| バックエンド・DB | 持たない。後でDBを入れる場合も、JSONを正とする |
| 問題文 | 問題冊子のページ画像をそのまま表示する |
| 解答データ | 静的JSON |
| 途中保存 | localStorageに自動保存 |
| 履歴管理・AI採点 | 行わない |
| 作図 | 行わない。関連はプルダウンで選ぶ |

## 画面と回答形式

画面はページ画像と回答欄で構成し、回答欄は `input_type` で切り替える。操作は[DBスペシャリストのCBT操作ガイド](https://cbt-s.com/examinee/files/examination/17981766741.pdf)に寄せる。

| input\_type | 使う設問 | 画面の部品 | R07の件数 |
| --- | --- | --- | --- |
| text | 記述、穴埋め | 入力欄。`max_length` があれば字数を表示 | 42 |
| select | 選択肢から選ぶ | プルダウン | 9 |
| schema | 属性名の穴埋め | 属性名の入力と、なし・主キー・外部キーの選択 | 7 |
| relationship | ER図のリレーションシップ | エンティティ・線の種類・エンティティの3つのプルダウンを1行にする | 6 |
| relation\_define | 関係スキーマを書く | 関係名の入力と、属性の行 | 3 |

- 画面の流れは、問題を選ぶ → 解く → 解答例と見比べる、の順にする。
- ページ画像には、問題のページと表記ルールのページ（`pages.notation_rules`）の両方を開けるようにする。
- 出典（`source`）を画面に表示する。

## データ仕様

データは年度ごとに1ファイルで、現在は `json/R07.json`（5問、67項目）がある。保存先は `D:\git-workspace\db-specialist-past-exam` で、元のPDFは `pdf/` にある。

```json
{
  "year": "R07",
  "problems": [{
    "source": "出典：…",
    "exam": {"year":"R07","term":"秋期","category":"DB","section":"PM1","number":1},
    "question_pdf": "2025r07a_db_pm1_qs.pdf",
    "pages": {"notation_rules":[3,4,5], "question":[6,7,8,9,10,11]},
    "questions": [{"id":"R07-PM1-Q1-…", "input_type":"…", "config":{}, "answer":[]}]
  }]
}
```

| input\_type | config | answer の要素 |
| --- | --- | --- |
| text | label, max\_length（どちらも任意） | 文字列。複数ある場合はいずれも解答例 |
| select | choices, label | 正解の選択肢 |
| schema | key\_types, blanks（欄の記号） | {label, answer: \[{name, key}\]} |
| relationship | entity\_choices, line\_types, new\_entity\_count | {from, line\_type, to, subtype\_group} |
| relation\_define | key\_types, name\_source と関係名の情報 | {relation, attributes: \[{name, key}\]} |

- `key` は NONE・PK・FK のいずれか。
- `line_type` は ONE\_TO\_ONE・ONE\_TO\_MANY・SUPER\_SUB のいずれか。`subtype_group` は SUPER\_SUB だけに付く。
- ONE\_TO\_MANY は from が1側、SUPER\_SUB は from がスーパータイプ。
- エンティティを追加させる設問は、正解の名称を `answer_entities` に持つ。
- 別解などの補足は `note` に持つ。
- `pages` はPDFのページ番号（冊子の印字ページではない）。

## 採点

記述は自己採点（○△×）とし、選ぶ形式と名称の穴埋めは自動で照合する。IPAは設問ごとの配点を公表していないため、点数は出さない。

| 対象 | 比較の方法 |
| --- | --- |
| 記述、箇条書きの解答例 | 解答例をすべて表示して自己採点 |
| select、短い語句 | 一致で判定。外れた場合も自分で○にできるようにする |
| schema、relation\_define の属性 | 順不同。名称とキー区分の両方を比べる |
| relationship の ONE\_TO\_ONE | 左右を入れ替えても正解 |
| relationship の ONE\_TO\_MANY、SUPER\_SUB | 向きも比べる |
| 同じ組の線が複数 | 本数まで比べる（重複を除かない） |
| subtype\_group | 番号そのものではなく、分け方が同じかを比べる |

文字列は、全角と半角、空白、カンマの違いをそろえてから比べる（NFKC正規化など）。

## 実装時の注意点

一番の注意は、`answer` の中身が回答中の画面に漏れないようにすること。

**答えの漏れ**

- 回答欄の行数を `answer` の件数に合わせない。CBTでもプルダウンの数と解答数は一致しないので、余分な行を用意する。
- 回答欄は `config` だけで作る。schema の欄の記号は `config.blanks` にある。
- `answer_entities` は表示しない。利用者が入力した名称を、関連のプルダウンに追加する。
- 空欄のエンティティは「a」のまま選択肢に出す。

**データの特性**

- 同じエンティティ間の2本線（棚とDC資材在庫）や、自分自身への関連（棚と棚）がある。
- 属性名の `［　］` は削らずに持っている。採点で括弧の有無をどう扱うかは、問題文を確認して決める。
- 解答を置く欄を問わない例がある（午後Ⅱ問2の基準在庫数はケでもキでもよい）。自動判定には反映していないので、`note` を画面に出す。
- relation\_define の関係名は `config.name_source` で分ける。`given` は `relation_names` を表示する。`input` は利用者が入力する（欄の数は示さない）。`question` は `name_question_id` の設問で入力した名称を使う（`relation_count` 件）。

**正確性**

- 文字列は解答例PDFの抽出テキストと突き合わせた。改行で一致しなかったものは画像で確認した。
- 下線（主キー・外部キー）と図の線は目視で読んでいるため、誤りがあり得る。
- 午後Ⅰ問1は利用者が解答例と照合済み。他の4問は未照合で、午後Ⅱ問2と午後Ⅰ問2を優先して確認する。

## 試作の進め方と未決事項

試作のゴールは、R07の問題を解いて解答例と見比べられること。残りの年度（令和6年度〜平成21年度）のJSON化は、データの形が固まってから行う。

1. 問題PDFをページ画像に変換するスクリプトを作る。
2. React の雛形を作り、JSONとページ画像を読み込んで表示する。
3. 回答欄を作る。text・select から始め、schema、relation\_define、relationship の順に足す。
4. 途中保存を入れる。キーは `dbsp:draft:<examId>`（例の examId は `R07-PM1-Q1`）とし、保存データに version を持たせる。
5. 採点と解答例の表示を作る。
6. R07を解いてみて、JSONの形を見直す。

**未決事項**

- [x] 欄の記号と関係名の情報は `config` に置く（対応済み）
- [ ] `［　］` 付き属性の採点方法
- [ ] 残りの年度をどこまで作るか
