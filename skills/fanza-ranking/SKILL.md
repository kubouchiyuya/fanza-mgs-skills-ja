---
name: fanza-ranking
description: "FANZA（DMM）のランキングと新作を公式DMM商品情報APIの並び順で確認する（日本語版・R18+）。人気順・評価順・新着順の上位10件を番号付きで出力する。スクレイピングはしない。認証情報は環境変数。"
---

# FANZAランキング・新作チェック（公式API）

> R18+。公式APIの `sort` パラメータで並び替えた結果を「ランキング」として提示する。公式ランキングページの転載ではない。

## 手順

```bash
python3 scripts/dmm_api.py ranking --sort rank --hits 10    # 人気順
python3 scripts/dmm_api.py ranking --sort review --hits 10  # 評価順
python3 scripts/dmm_api.py new --hits 10                    # 新着順
```

- フロアは既定 `videoa`（動画）。他フロアは `references/dmm-api.md` 参照。
- 期間指定（日次・週次・月次）は公式APIに無いため、並び順と発売日で代替し、その旨を明記する。

## 出力形式

上位10件を番号付きで出す。

```text
FANZA 人気順トップ10（公式API・YYYY-MM-DD取得）
1. 作品タイトル（品番 / メーカー / 発売日）
2. ...
```

- タイトルは原文のまま。露骨な言い換えや煽りは加えない。
- 取得日時と並び順を必ず添える（数字の出所を曖昧にしない）。
- 同じ条件の再取得は避け、前回結果を再利用する。定期監視が要る場合は低頻度（1日1回程度）に留める。

## 禁止事項

- ランキングページのスクレイピング、非公式API。
- 順位の捏造（API結果に無い順位付けをしない）。
