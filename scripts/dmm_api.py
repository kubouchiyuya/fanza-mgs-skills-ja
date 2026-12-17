#!/usr/bin/env python3
"""DMMウェブサービス 商品情報API クライアント（公式APIのみ）。

FANZAの作品検索・ランキング・新作確認を、公式API
https://api.dmm.com/affiliate/v3/ItemList 経由で行う。
スクレイピングや非公式エンドポイントは使わない。

認証情報は環境変数からのみ読む:
  DMM_API_ID        DMMウェブサービスのAPI ID
  DMM_AFFILIATE_ID  末尾990-999のアフィリエイトID

使い方:
  python3 dmm_api.py search --keyword キーワード [--hits 10] [--sort date]
  python3 dmm_api.py ranking [--sort rank|review|date] [--hits 10]
  python3 dmm_api.py new [--hits 10]
  共通オプション: --floor videoa --output text|json --dry-run
"""

import argparse
import json
import os
import sys
import urllib.parse
import urllib.request

API_ENDPOINT = "https://api.dmm.com/affiliate/v3/ItemList"
SORT_CHOICES = ("rank", "date", "review", "price", "-price")


def build_params(args, api_id, affiliate_id):
    params = {
        "api_id": api_id,
        "affiliate_id": affiliate_id,
        "site": "FANZA",
        "service": "digital",
        "floor": args.floor,
        "hits": str(args.hits),
        "sort": args.sort,
        "output": "json",
    }
    if args.command == "search" and args.keyword:
        params["keyword"] = args.keyword
    return params


def masked_url(params):
    shown = dict(params)
    for key in ("api_id", "affiliate_id"):
        if shown.get(key):
            shown[key] = "***"
    return API_ENDPOINT + "?" + urllib.parse.urlencode(shown)


def fetch(params):
    url = API_ENDPOINT + "?" + urllib.parse.urlencode(params)
    request = urllib.request.Request(
        url, headers={"User-Agent": "fanza-mgs-skills-ja/0.1 (official API client)"}
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.loads(response.read().decode("utf-8"))


def format_text(payload):
    result = payload.get("result", {})
    items = result.get("items", [])
    if not items:
        return "該当する作品がありませんでした。"
    lines = []
    for i, item in enumerate(items, 1):
        info = item.get("iteminfo", {})
        actresses = "、".join(a.get("name", "") for a in info.get("actress", []))
        makers = "、".join(m.get("name", "") for m in info.get("maker", []))
        lines.append(f"{i}. {item.get('title', '(タイトルなし)')}")
        meta = []
        if item.get("content_id"):
            meta.append(f"品番: {item['content_id']}")
        if item.get("date"):
            meta.append(f"発売日: {item['date'][:10]}")
        if makers:
            meta.append(f"メーカー: {makers}")
        if meta:
            lines.append("   " + " / ".join(meta))
        if actresses:
            lines.append(f"   出演者: {actresses}")
        prices = item.get("prices", {})
        if prices.get("price"):
            lines.append(f"   価格: {prices['price']}円")
        review = item.get("review", {})
        if review.get("average"):
            lines.append(f"   評価: {review['average']}")
        if item.get("affiliateURL"):
            lines.append(f"   リンク: {item['affiliateURL']}")
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description="DMM商品情報API（公式）クライアント")
    sub = parser.add_subparsers(dest="command", required=True)

    def common(p, default_sort):
        p.add_argument("--hits", type=int, default=10, help="取得件数（既定10）")
        p.add_argument("--sort", choices=SORT_CHOICES, default=default_sort)
        p.add_argument("--floor", default="videoa", help="フロア（既定 videoa）")
        p.add_argument("--output", choices=("text", "json"), default="text")
        p.add_argument("--dry-run", action="store_true",
                       help="リクエストURL（認証情報マスク済み）だけ表示する")

    p_search = sub.add_parser("search", help="キーワード検索")
    p_search.add_argument("--keyword", required=True)
    common(p_search, "rank")

    p_ranking = sub.add_parser("ranking", help="人気順・評価順ランキング")
    common(p_ranking, "rank")

    p_new = sub.add_parser("new", help="新作（新着順）")
    common(p_new, "date")

    args = parser.parse_args(argv)

    api_id = os.environ.get("DMM_API_ID", "")
    affiliate_id = os.environ.get("DMM_AFFILIATE_ID", "")
    params = build_params(args, api_id, affiliate_id)

    if args.dry_run:
        print(masked_url(params))
        if not api_id or not affiliate_id:
            print("注意: DMM_API_ID / DMM_AFFILIATE_ID が未設定です。"
                  "実リクエストには環境変数の設定が必要です。", file=sys.stderr)
        return 0

    if not api_id or not affiliate_id:
        print("エラー: 環境変数 DMM_API_ID と DMM_AFFILIATE_ID を設定してください。\n"
              "DMMアフィリエイトのオーナー登録後、DMMウェブサービスでAPI IDを取得し、\n"
              "アフィリエイトIDは末尾990-999のものを使ってください。\n"
              "認証情報をチャットやコードに貼らないでください。", file=sys.stderr)
        return 2

    try:
        payload = fetch(params)
    except Exception as exc:  # ネットワーク・APIエラー
        print(f"エラー: APIリクエストに失敗しました: {exc}", file=sys.stderr)
        return 1

    if args.output == "json":
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(format_text(payload))
    return 0


if __name__ == "__main__":
    sys.exit(main())
