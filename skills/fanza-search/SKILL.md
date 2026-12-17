---
name: fanza-search
description: "FANZA（DMM）の作品を公式DMM商品情報APIで検索する（日本語版・R18+）。キーワード・出演者・メーカー・品番での検索、新作の確認に使う。スクレイピングや非公式APIは使わない。認証情報は環境変数DMM_API_IDとDMM_AFFILIATE_ID（末尾990-999）。"
---

# FANZA検索（公式API）

> R18+。データ取得は公式DMMウェブサービス「商品情報API」のみ。

## 手順

1. 環境変数 `DMM_API_ID` と `DMM_AFFILIATE_ID` があるか確認する。無ければ、DMMアフィリエイト登録とAPI ID取得の案内（README参照）をして止まる。認証情報をチャットで聞かない。
2. リポジトリ同梱の `scripts/dmm_api.py` を使う。

```bash
python3 scripts/dmm_api.py search --keyword "<キーワード>" --hits 10
python3 scripts/dmm_api.py search --keyword "<出演者名>" --sort date
python3 scripts/dmm_api.py new --hits 10
```

3. まず `--dry-run` でリクエスト内容（認証情報マスク済み）を確認できる。

## 出力形式（日本語）

番号付きリストで、各作品について次を出す。

```text
1. 作品タイトル
   品番: XXX-000 / 発売日: YYYY-MM-DD / メーカー: ○○
   出演者: ○○、○○
   価格: ○,○○○円 / 評価: ○.○
   リンク: （アフィリエイトリンク）
```

- 露骨な描写は書かない。タイトルとメタ情報の提示に留める。
- リンクはAPIが返すアフィリエイトリンクをそのまま使う（規約上リンク設置必須）。
- 件数は必要最小限（既定10件）。連続リクエストは避け、結果を再利用する。

## 禁止事項

- スクレイピング、非公式エンドポイント、年齢確認の回避。
- 認証情報を出力・ログ・ファイルに残すこと。
- 取得データをリンク無しで再配布すること。
