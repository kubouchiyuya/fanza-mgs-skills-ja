# DMM商品情報API リファレンス（要約）

公式ドキュメントの要約。最新仕様はDMMウェブサービスの公式ガイドで確認すること。

## エンドポイント

```text
GET https://api.dmm.com/affiliate/v3/ItemList
```

## 必須パラメータ

| パラメータ | 内容 |
|---|---|
| `api_id` | DMMウェブサービスのAPI ID（1会員につき1つ） |
| `affiliate_id` | アフィリエイトID（末尾990〜999） |
| `site` | `FANZA`（成人向け）／ `DMM.com`（一般） |
| `output` | `json` 推奨 |

## 主な任意パラメータ

| パラメータ | 内容 |
|---|---|
| `service` | `digital` など |
| `floor` | フロア。動画は `videoa`、素人系・同人・ブックス等は公式ガイドのフロア一覧参照 |
| `keyword` | キーワード検索（タイトル・出演者名等） |
| `hits` | 取得件数 |
| `offset` | 取得開始位置 |
| `sort` | `rank`（人気順）／ `date`（新着順）／ `review`（評価順）／ `price`・`-price`（価格順） |
| `gte_date` / `lte_date` | 発売日の範囲指定 |

## レスポンス（主な項目）

- `result.items[]`：作品リスト
  - `title` / `content_id`（品番）/ `date`（発売日）
  - `iteminfo.actress[]` / `iteminfo.maker[]` / `iteminfo.genre[]`
  - `prices.price`、`review.average`
  - `affiliateURL`（アフィリエイトリンク。設置必須）
  - `imageURL`（公式画像URL）

## 利用条件の要点

- 利用はDMMアフィリエイトのオーナー登録済み会員のみ。国内運営サイト対象、サイトごとに審査。
- APIで作るサイト／アプリにはアフィリエイトリンク設置が必須。
- API IDは他人に知られないよう管理する。
- スクレイピングは規約違反。公式APIを使う。
