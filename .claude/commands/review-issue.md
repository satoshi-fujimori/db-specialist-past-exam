---
description: Issueと差分を照らして指摘だけを出すレビュー
argument-hint: <Issue番号>
---
docs/review/ai-review-prompt.md を読み、その指示に従ってレビューしてください。

- 対象Issue: #$ARGUMENTS（`gh issue view $ARGUMENTS` で取得。取得できなければ本文の貼り付けを依頼する）
- 差分: `git diff main...HEAD`
- コードの修正、コミット、PRへの投稿はしない
