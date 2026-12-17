---
name: fanza-mgs-marketing-ja
description: "FANZA（DMM）とMGS動画のアフィリエイト運用スキル集（日本語版・R18+）。公式DMM商品情報APIでの検索・ランキング・新作チェック、MGSリンク生成と素材ルール、X／ブログ投稿の下書き、規約・BAN回避チェックを行う。スクレイピングと非公式APIは使わない。投稿は承認制。"
---

# FANZA / MGS マーケティングスキル（日本語版）

> R18+。成人向けアフィリエイト運用専用。18歳未満の利用は不可。

FANZA（DMM）とMGS動画のアフィリエイト運用を、安全な公式ルートだけで行うためのスキル集です。各スキルは下書きと確認までを担当し、投稿は必ず利用者の承認後に行います。

## 振り分け

- **作品を探す**（キーワード・出演者・メーカー）→ `fanza-search`
- **ランキング・新作を見る** → `fanza-ranking`
- **FANZA作品の投稿文を作る** → `fanza-affiliate-post`
- **MGS作品のリンク・投稿文を作る** → `mgs-affiliate`
- **規約・BAN回避を確認する** → `adult-affiliate-compliance`

## 共通ルール

1. FANZAのデータは公式DMM商品情報APIのみ。スクレイピング・非公式エンドポイント禁止。
2. MGSは利用者が提示した作品URLからのみ作業する。スクレイピング禁止。
3. 認証情報は環境変数（`DMM_API_ID` / `DMM_AFFILIATE_ID` / `MGS_AFFILIATE_CODE`）のみ。出力やログに含めない。
4. 読み取り専用・低頻度。レート制限を尊重する。
5. 投稿・公開は承認制。自動投稿しない。
6. 素材は許可範囲内のみ。無断キャプチャ・画像加工禁止。
7. 露骨な描写は書かない。運用・紹介レベルの表現に留める。

詳細は `references/`（dmm-api.md / mgs-rules.md / x-posting-rules.md）を参照。
