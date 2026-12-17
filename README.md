# FANZA / MGS スキル日本語版（fanza-mgs-skills-ja）

> **R18+** 本リポジトリは成人向けコンテンツのアフィリエイト運用を支援するエージェントスキル集です。18歳未満の方は利用できません。利用者は日本の法令および各サービスの規約を遵守してください。

FANZA（DMM）とMGS動画のアフィリエイト運用を、AIエージェント（Codex / Claude Code / Grok Build / Muse / Gemini・Antigravity）で安全に行うための日本語スキル集です。

## 設計方針（安全・規約第一）

このリポジトリの核は「公式ルートのみ」です。

- **FANZAのデータ取得は公式DMMウェブサービス「商品情報API」のみ**を使います。スクレイピングや非公式エンドポイントは使いません。
- **MGS動画にはAPIが無い**ため、利用者が提示した作品URLからアフィリエイトリンクを生成し、素材利用ルールを守って投稿文を作る運用に限定します。スクレイピングはしません。
- 認証情報は環境変数のみで受け渡し、コードやリポジトリに含めません。
- 読み取り専用・低頻度アクセスを前提とし、投稿は必ず人間の承認を経ます。

## スキル一覧

| スキル | 用途 |
|---|---|
| `fanza-search` | 公式APIでキーワード・出演者・メーカー検索 |
| `fanza-ranking` | 公式APIの並び順でランキング・新作チェック（上位10件を番号付きで出力） |
| `fanza-affiliate-post` | APIデータからX／ブログ向けアフィリエイト投稿文を下書き（承認制） |
| `mgs-affiliate` | MGSリンク生成、素材ルール、品番SEO、X投稿下書き（承認制） |
| `adult-affiliate-compliance` | FANZA／MGS／Xの規約・BAN回避チェックリスト |

ルートの `SKILL.md`（`fanza-mgs-marketing-ja`）が振り分け役です。

## セットアップ

### 1. DMMアフィリエイト登録とAPI ID取得

1. DMMアフィリエイトのオーナー登録を行う（国内で運営するサイトが対象。サイトごとに審査があります）。
2. DMMウェブサービスでAPI IDを取得する（1会員につき1つ）。
3. アフィリエイトIDは末尾が `990`〜`999` のものを使う（API利用時の要件）。

規約上、APIを使って作るサイト／アプリにはDMMアフィリエイトのリンク設置が必須です。最新規約は必ず公式で確認してください。

### 2. 環境変数

```bash
cp .env.example .env   # .env はコミットしない
export DMM_API_ID="..."          # DMMウェブサービスのAPI ID
export DMM_AFFILIATE_ID="..."    # 末尾990-999のアフィリエイトID
export MGS_AFFILIATE_CODE="..."  # MGSアフィリエイトコード
```

### 3. 動作確認（認証情報なしでも可）

```bash
python3 scripts/dmm_api.py search --keyword テスト --dry-run
```

リクエストURL（認証情報はマスク表示）だけを表示します。実リクエストは環境変数を設定してから `--dry-run` を外してください。

## インストール（エージェント別）

スキルはオープンな `SKILL.md` 形式なので、対応エージェント間で共通利用できます。

### Claude Code

```text
/plugin marketplace add kubouchiyuya/fanza-mgs-skills-ja
/plugin install fanza-mgs-skills-ja@fanza-mgs-skills-ja
```

### Codex

```bash
codex plugin marketplace add https://github.com/kubouchiyuya/fanza-mgs-skills-ja
# または skills/ 配下を .agents/skills/ にコピー
cp -r skills/* .agents/skills/
```

### Grok Build

```bash
cp -r skills/* ~/.grok/skills/
```

Grok BuildはClaude Code形式のスキルも読めるため、既存配置のままでも認識されます。

### Gemini / Antigravity

```bash
npx skills add kubouchiyuya/fanza-mgs-skills-ja --list
npx skills add kubouchiyuya/fanza-mgs-skills-ja --skill fanza-search
```

### Muse

`skills/` 配下の各フォルダをカスタムスキルとしてコピーして使います。

## 安全・規約ポリシー

- スクレイピング、非公式API、年齢確認の回避は行いません。
- 素材（パッケージ画像・サンプル画像・サンプル動画）は各サービスの許可範囲内でのみ使い、無断キャプチャや画像加工はしません。
- 投稿前に必ず人間が内容とリンクを確認します。自動投稿はしません。
- アクセス頻度は必要最小限にし、レート制限を尊重します。
- 詳細は `skills/adult-affiliate-compliance/SKILL.md` と `references/` を参照してください。

## ライセンス

MIT License（`LICENSE` 参照）。本リポジトリは独自実装です。

## クレジット / 着想元

新作チェック、ランキング、出演者追跡、検索、上位10件出力といった**概念**は、既存のコミュニティスキル（zxcnny930/avbuzz、dmm-ranking-lite）から着想を得ました。コードや文章はコピーしておらず、公式API前提でクリーンルーム実装しています。各プロジェクトとは無関係であり、DMM／FANZA／MGS動画の公式プロジェクトでもありません。
