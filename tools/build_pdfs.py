#!/usr/bin/env python3
"""Render magazine-grade A4 one-page portfolio PDFs (EN/JA/ZH) and 3-page commerce case study PDFs (EN/JA/ZH)."""

from __future__ import annotations

import base64
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
PORTFOLIO_DIR = ROOT / "portfolio"
COMMERCE_DIR = PORTFOLIO_DIR / "commerce"

CONTACT_EMAIL = os.environ.get("PORTFOLIO_EMAIL", "").strip()
CONTACT_SITE = os.environ.get("PORTFOLIO_WEBSITE", "").strip()
REPO_WEB = "https://github.com/qw1840317740/qw1840317740/blob/main"


def b64_img(path: Path) -> str:
    data = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:image/png;base64,{data}"


PDF_BASE_CSS = """
@page {
  size: A4 portrait;
  margin: 0;
}
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body {
  width: 210mm;
  background: #FFFFFF;
  color: #0F282D;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Noto Sans CJK JP", "Noto Sans CJK SC", sans-serif;
  -webkit-print-color-adjust: exact;
  print-color-adjust: exact;
  -webkit-font-smoothing: antialiased;
}
body.lang-ja { font-family: "Noto Sans CJK JP", -apple-system, sans-serif; }
body.lang-zh { font-family: "Noto Sans CJK SC", -apple-system, sans-serif; }
.mono {
  font-family: "DejaVu Sans Mono", "Liberation Mono", ui-monospace, monospace;
  font-variant-numeric: tabular-nums;
}
.serif-en { font-family: Georgia, "Liberation Serif", "Noto Serif CJK JP", serif; }
.serif-cjk { font-family: "Noto Serif CJK JP", "Noto Serif CJK SC", Georgia, serif; }
.lang-zh .serif-cjk { font-family: "Noto Serif CJK SC", "Noto Serif CJK JP", Georgia, serif; }
a {
  color: #00584A;
  text-decoration: underline;
  text-underline-offset: 2px;
  font-weight: 600;
}
.seal {
  display: inline-block;
  width: 9.5px;
  height: 9.5px;
  background: #C2462D;
  transform: skewX(-15deg);
  margin-right: 7px;
  vertical-align: middle;
}
"""


def contact_links_html(profile_url: str, remote_label: str) -> str:
    items = [f"<span>{remote_label}</span>", f'<a href="{profile_url}">github.com/qw1840317740</a>']
    if CONTACT_SITE:
        href = CONTACT_SITE if CONTACT_SITE.startswith("http") else f"https://{CONTACT_SITE}"
        items.append(f'<a href="{href}">{CONTACT_SITE}</a>')
    if CONTACT_EMAIL:
        items.append(f'<a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>')
    return ' &nbsp;·&nbsp; '.join(items)


def onepage_html(lang: str, store_img: str) -> str:
    cfg = {
        "en": {
            "title_doc": "ISLANDO | Full-Stack & AI Product Engineering Portfolio",
            "profile_url": "https://github.com/qw1840317740",
            "kicker": "ISLANDO &nbsp;/&nbsp; FULL-STACK &amp; AI PRODUCT ENGINEERING",
            "remote": "REMOTE-READY (UTC+9)",
            "serif": "serif-en",
            "h1": "Production commerce, deterministic AI workflows, and verifiable systems.",
            "intro": "I take multilingual stores, 3D configurators, and B2B sales workspaces from requirements and UI/backend architecture through cloud deployment and operations (AWS & GCP). Probabilistic LLM workflows are wrapped in deterministic database, schema, and compliance guardrails.",
            "metrics": [
                ("01 / LIVE COMMERCE", "+112%", "Order growth · 43.4% paid", "Consecutive 14-day production cohorts"),
                ("02 / PAYMENT RACE LAB", "1 / 24", "Single ledger commit", "2 JVMs · -59.2% P95 MySQL index drill"),
                ("03 / RUST → WASM", "Dual", "Axum + zero-install core", "18 Rust integration & E2E checks"),
                ("04 / 3D & CI PIPELINE", "93 s", "Median deploy (19/20)", "Hash-diff release & WebGL fallback"),
            ],
            "s1_title": "Live Cross-Border Store & Concurrency Lab",
            "s1_tag": "01 / PRODUCTION & LAB",
            "s1_stack": "Vue 3 · Java 17 (Yudao) · MySQL 8 · Redis · Docker · Caddy · AWS Lightsail",
            "s1_p": "Sole engineer owning the trilingual storefront (EN / ZH-Hans / ZH-Hant), Java backend extensions, and AWS operations. Built a dual-view fulfillment console aggregating SKUs across open orders for purchasing while preserving per-order packing breakdowns.",
            "s1_box": "<strong>Engineering Lab (2-JVM / 24-Worker Payment Race):</strong> Standalone Java + MySQL fault suite proving <code>FOR UPDATE</code> row locks + dual unique constraints post <strong>1 ledger + 1 outbox row</strong> across 24 concurrent confirms, survive mid-transaction JVM kills, and cut 50k-item P95 latency by <strong>59.2%</strong> (verified via index-drop reversal).",
            "s1_links": [
                ("System Architecture", f"{REPO_WEB}/portfolio/commerce/README.en.md"),
                ("3-Page Case PDF", f"{REPO_WEB}/portfolio/commerce/ec-case-en.pdf"),
                ("Concurrency Lab", f"{REPO_WEB}/engineering-lab/README.en.md"),
                ("GitHub Actions Run", "https://github.com/qw1840317740/qw1840317740/actions/runs/49436207620"),
            ],
            "s1_cap": "Anonymized live storefront UI",
            "s2_title": "Interactive Open Source · Minato",
            "s2_tag": "02 / OPEN SOURCE",
            "s2_stack": "Rust · Axum · SQLite · WebAssembly · Canvas Globe",
            "s2_p": "Overseas B2B buyer qualification, source-excerpt verification, and proposal approval workspace for Japanese SMEs (Arita porcelain & Yame matcha). Server and zero-install browser editions share one Rust crate; deterministic rules block unverified delivery promises (e.g., <em>'We ship within three days.'</em>) and no-solicitation leads before PDF/CSV handoff.",
            "s2_links": [
                ("Live Demo (No Sign-In)", "https://minato-porcelain.grittyhero4096.chatgpt.site"),
                ("GitHub Source", "https://github.com/qw1840317740/minato"),
                ("18 Rust Tests", "https://github.com/qw1840317740/minato/blob/main/tests/flow.rs"),
                ("Offline Bundle (ZIP)", "https://github.com/qw1840317740/minato/raw/refs/heads/main/docs/Minato-demo.zip"),
                ("Handoff PDF", "https://github.com/qw1840317740/minato/blob/main/docs/handoff.pdf"),
            ],
            "s3_title": "3D Web Graphics & Transactional Business Systems",
            "s3_tag": "03 / CLIENT SYSTEMS",
            "s3_items": [
                ("3D Configurator & Quote Engine", "Three.js · WebGL · GitHub Actions · Firebase", "Selection store decoupled from 3D rendering (verified in Chromium with WebGL ON & OFF). Hash-diff prerender pipeline: 19/20 green deploys, 93 s median."),
                ("Server-Authoritative Checkout & Orders", "Next.js · TypeScript · React", "Recomputes catalog prices server-side (stale 900 → live 1,200 × 2 = 2,400); 6/6 order API contract checks passed with zero invalid writes."),
                ("Atomic B2B Bulk Inquiry & Auto Intake", "Node.js · Next.js · PostgreSQL · Prisma · Zod", "Shared inquiry IDs with DB rollback on SMTP failure (3/3 checks); multilingual Zod-validated automotive quote pipeline."),
                ("Human-Gated AI Sales Workspace", "Next.js · TypeScript · PostgreSQL · LLM API", "Integrates prospect search, site extraction, fit scoring, and guided revision drafting while locking final send authority to staff."),
            ],
            "s4_title": "AI Agent Infrastructure",
            "s4_tag": "04 / AI TOOLING",
            "s4_items": [
                ("Branch Map", "https://github.com/qw1840317740/branch-map", "Python · JS · Graphviz — Live multi-route reasoning canvas for Codex with HTTP 304 ETag caching & invalid-edge snapshot protection."),
                ("Whiplash", "https://github.com/qw1840317740/whiplash", "Python · Zero-Dep · CI — Deterministic Stop-hook completion gate for Claude Code & Codex (43 unit/regression tests passing in CI)."),
            ],
            "foot_left": "FULL PORTFOLIO & REPRODUCIBLE HARNESSES",
            "foot_url": f"{REPO_WEB}/README.md",
            "foot_label": "github.com/qw1840317740/qw1840317740",
        },
        "ja": {
            "title_doc": "ISLANDO | フルスタック Web 開発・AI プロダクト実績サマリー",
            "profile_url": f"{REPO_WEB}/README.ja.md",
            "kicker": "ISLANDO &nbsp;/&nbsp; フルスタック WEB 開発・AI プロダクト設計",
            "remote": "リモート対応 (UTC+9 · EN/JA/ZH)",
            "serif": "serif-cjk",
            "h1": "本番稼働の越境EC、検証可能なAIワークフロー、根拠あるシステム設計。",
            "intro": "多言語EC、3D製品カスタム、B2B営業支援ツールを要件定義からフロント・バックエンド実装、AWS/GCP運用まで一貫して単独で担当。生成AIや非同期処理の不確実性を、DB制約・型スキーマ・決定論的ガードレールで制御します。",
            "metrics": [
                ("01 / 本番稼働 越境EC", "+112%", "注文数増（決済率 43.4%）", "連続する14日間コホートの本番実績"),
                ("02 / 並列決済・DB実験", "1 / 24", "二重計上ゼロを実証", "2 JVM同時確定 & P95遅延 -59.2%"),
                ("03 / RUST + WASM", "共通核", "サーバー＆ブラウザ完結", "Rust統合テスト18件・E2E検証済"),
                ("04 / 3D・自動配信", "93 秒", "デプロイ中央値 (19/20)", "WebGL非依存状態管理＆ハッシュ配信"),
            ],
            "s1_title": "運営中の越境ECと並列トランザクション検証",
            "s1_tag": "01 / PRODUCTION & LAB",
            "s1_stack": "Vue 3 · Java 17 (Yudao) · MySQL 8 · Redis · Docker · Caddy · AWS Lightsail",
            "s1_p": "3言語ストア（簡・繁・英）の開発、Javaバックエンド拡張、AWS運用を単独で担当。複数注文をまたぐ商品別の仕入れ集計と、梱包時の注文別内訳照合を同一明細上で両立しました。",
            "s1_box": "<strong>Engineering Lab（2 JVM・24接続の同時入金レース）：</strong>本番コード非公開のまま信頼性を第三者が検証できるJava+MySQL独立実験。行ロックと二重一意制約で<strong>入金1件・Outbox 1件</strong>を保証し、強制終了後の再試行や5万件商品の索引効果（<strong>P95 -59.2%</strong>、削除再計測つき）をCIで再現。",
            "s1_links": [
                ("画面・設計詳細", f"{REPO_WEB}/portfolio/commerce/README.ja.md"),
                ("詳細事例 PDF (3頁)", f"{REPO_WEB}/portfolio/commerce/ec-case-ja.pdf"),
                ("並列決済ラボ", f"{REPO_WEB}/engineering-lab/README.md"),
                ("GitHub Actions 結果", "https://github.com/qw1840317740/qw1840317740/actions/runs/49436207620"),
            ],
            "s1_cap": "実ストア画面の抜粋（架空商品）",
            "s2_title": "公開コード＆デモ · Minato（海外営業ワークスペース）",
            "s2_tag": "02 / OPEN SOURCE",
            "s2_stack": "Rust · Axum · SQLite · WebAssembly · Canvas 球面地図",
            "s2_p": "有田焼・八女抹茶を題材に、海外候補企業の選定・根拠原文の照合・英文提案の承認から営業シートPDF/CSV出力までを一気通貫で実装。AxumサーバーとオフラインWASM版でRustコアを共有し、未確認の納期約束（例：<em>We ship within three days.</em>）や営業辞退企業への作成を決定論的に阻止します。",
            "s2_links": [
                ("公開デモ（ログイン不要）", "https://minato-porcelain.grittyhero4096.chatgpt.site"),
                ("GitHub ソース", "https://github.com/qw1840317740/minato"),
                ("Rust テスト 18件", "https://github.com/qw1840317740/minato/blob/main/tests/flow.rs"),
                ("オフライン版 ZIP", "https://github.com/qw1840317740/minato/raw/refs/heads/main/docs/Minato-demo.zip"),
                ("営業シート PDF", "https://github.com/qw1840317740/minato/blob/main/docs/handoff.pdf"),
            ],
            "s3_title": "3D Web グラフィックス・業務システム開発実績",
            "s3_tag": "03 / CLIENT SYSTEMS",
            "s3_items": [
                ("3D 製品カスタム・見積依頼", "Three.js · WebGL · GitHub Actions · Firebase", "3D描画と選択状態を分離し、WebGL有効・無効の双方で見積反映を確認。ハッシュ差分自動公開で直近20回中19回成功・中央値93秒。"),
                ("ECサイト・サーバー権威の受注計算", "Next.js · TypeScript · React", "注文時に最新単価をサーバーで再取得（旧900→最新1,200×2=2,400）。空カートや未認証を遮断し注文API 6項目合格。"),
                ("法人卸売一括見積・多言語査定受付", "Node.js · Next.js · PostgreSQL · Prisma · Zod", "受付と通知メールで番号を統一し送信失敗時はDBロールバック（3項目合格）。Zod+Prismaによる多言語自動車見積管理も実装。"),
                ("担当者承認つきの AI 営業支援ツール", "Next.js · TypeScript · PostgreSQL · LLM API", "見込み客調査・サイト整理・適合度評価・改稿指示を統合し、最終確認と送信判断は必ず人間が行う安全設計。"),
            ],
            "s4_title": "AI エージェント制御ツール",
            "s4_tag": "04 / AI TOOLING",
            "s4_items": [
                ("Branch Map", "https://github.com/qw1840317740/branch-map", "Python · JS · Graphviz — Codexでの議論分岐・合流を可視化。HTTP 304応答と不正接続時の直前スナップショット保護を実装。"),
                ("Whiplash", "https://github.com/qw1840317740/whiplash", "Python · 依存ゼロ · CI — Claude Code / Codexの途中終了を防ぐ完了検証フック（43件の単体・回帰テストがCIで稼働）。"),
            ],
            "foot_left": "全ドキュメント・再現手順一覧",
            "foot_url": f"{REPO_WEB}/README.ja.md",
            "foot_label": "github.com/qw1840317740 (日本語プロフィール)",
        },
        "zh": {
            "title_doc": "ISLANDO | 全栈 Web 工程与可控 AI 产品单页作品集",
            "profile_url": f"{REPO_WEB}/README.zh.md",
            "kicker": "ISLANDO &nbsp;/&nbsp; 全栈 WEB 工程与可控 AI 产品开发",
            "remote": "支持远程协作 (UTC+9 · EN/JA/ZH)",
            "serif": "serif-cjk",
            "h1": "在营跨境商业系统、可控 AI 工作流与可验证的工程实践。",
            "intro": "独立负责多语言商城、3D 定制器与 AI 销售工具从需求设计、前后端架构到 AWS / GCP 云部署运维的全生命周期交付；坚持用数据库约束、强类型契约与确定性状态机兜底概率型 AI 与高并发边界。",
            "metrics": [
                ("01 / 在营跨境电商", "+112%", "订单增长 · 付款率 43.4%", "连续两个14天生产同期群实绩"),
                ("02 / 并发与索引实验", "1 / 24", "双 JVM 并发唯一入账", "5万商品覆盖索引 P95 降 59.2%"),
                ("03 / RUST → WASM", "双端同构", "Axum 服务端 + 离线版", "共享审批核心 · 18 项测试护航"),
                ("04 / 3D 定制与流水线", "93 秒", "部署中位耗时 (19/20)", "渲染与状态解耦 · 文件哈希发布"),
            ],
            "s1_title": "在营跨境电商与高并发事务验证实验室",
            "s1_tag": "01 / PRODUCTION & LAB",
            "s1_stack": "Vue 3 · Java 17 (Yudao) · MySQL 8 · Redis · Docker · Caddy · AWS Lightsail",
            "s1_p": "作为唯一工程师独立负责三语商城（简/繁/英）、Java 17 后端扩展与 AWS 运维。构建跨订单同款合并采购（排除暂缓单）与单订单逐件核对打包的双视图履约后台，并实现乱序报价防覆盖与乐观更新失败回滚。",
            "s1_box": "<strong>Engineering Lab（双 JVM 24 连接抢锁实验）：</strong>独立合成数据故障套件，证明订单行 <code>FOR UPDATE</code> 排他锁 + 双唯一约束在 24 并发确认下稳定写入 <strong>1 条流水与 1 条事件</strong>、进程强杀后干净回滚，并通过“删索引复测”证实 5 万商品查询 <strong>P95 下降 59.2%</strong> 并非缓存预热假象。",
            "s1_links": [
                ("系统架构详述", f"{REPO_WEB}/portfolio/commerce/README.md"),
                ("深度案例 PDF (3页)", f"{REPO_WEB}/portfolio/commerce/ec-case-zh.pdf"),
                ("并发实验源码", f"{REPO_WEB}/engineering-lab/README.zh.md"),
                ("GitHub Actions 复跑", "https://github.com/qw1840317740/qw1840317740/actions/runs/49436207620"),
            ],
            "s1_cap": "原商城界面局部（虚构商品）",
            "s2_title": "交互式开源代表作 · Minato（海外客户开发工作台）",
            "s2_tag": "02 / OPEN SOURCE",
            "s2_stack": "Rust · Axum · SQLite · WebAssembly · Canvas 球面航路",
            "s2_p": "面向日本中小企业出海（有田烧/八女抹茶案例）的潜客评分、原文核对与英文提案治理工作台。Axum 服务端与免安装浏览器版共享 Rust 核心：确定性拦截无依据交期承诺（如 <em>We ship within three days.</em>）及拒收推销客户，支持导出交接单 PDF 与 CSV。",
            "s2_links": [
                ("免登录在线体验", "https://minato-porcelain.grittyhero4096.chatgpt.site"),
                ("GitHub 源码", "https://github.com/qw1840317740/minato"),
                ("18 项 Rust 测试", "https://github.com/qw1840317740/minato/blob/main/tests/flow.rs"),
                ("离线演示包 ZIP", "https://github.com/qw1840317740/minato/raw/refs/heads/main/docs/Minato-demo.zip"),
                ("交接单 PDF 样例", "https://github.com/qw1840317740/minato/blob/main/docs/handoff.pdf"),
            ],
            "s3_title": "3D 交互定制与交易型业务系统契约",
            "s3_tag": "03 / CLIENT SYSTEMS",
            "s3_items": [
                ("3D 产品定制器与增量发布", "Three.js · WebGL · GitHub Actions · Firebase", "配置状态与 3D 渲染解耦（Chromium 开启/禁用 WebGL 均同步更新询价草稿）；按文件哈希增量预渲染发布，近 20 次主分支推送 19 次成功、中位 93 秒。"),
                ("服务端权威重核价与订单后台", "Next.js · TypeScript · React", "下单时忽略购物车旧单价(900)，按目录现价(1,200×2=2,400)结合税费优惠重算；6 项订单契约检查通过，拦截空车与未验证会话。"),
                ("B2B 批量询价回滚与多语言询盘", "Node.js · Next.js · PostgreSQL · Prisma · Zod", "回执与通知共用单号，邮件拒收时回滚事务（3 项通过）；另基于 next-intl + Zod + Prisma 构建多语言购车询盘与报价跟踪后台。"),
                ("保留人工审批权的 AI 销售工作台", "Next.js · TypeScript · PostgreSQL · LLM API", "整合潜客检索、站点提取、匹配度评分与定向改写草拟，将最终外发决策权严格锁定给人工审核。"),
            ],
            "s4_title": "开源 AI Agent 基础设施",
            "s4_tag": "04 / AI TOOLING",
            "s4_items": [
                ("Branch Map", "https://github.com/qw1840317740/branch-map", "Python · JS · Graphviz — Codex 多路线推演与合流实时画布，支持 HTTP 304 ETag 缓存与非法连线快照隔离保护。"),
                ("Whiplash", "https://github.com/qw1840317740/whiplash", "Python · 零依赖 · CI — Claude Code 与 Codex 确定性完成度门禁钩子（43 项单元与会话隔离回归测试在 CI 持续运行）。"),
            ],
            "foot_left": "完整三语作品集与复跑脚本",
            "foot_url": f"{REPO_WEB}/README.zh.md",
            "foot_label": "github.com/qw1840317740 (中文主页)",
        },
    }[lang]

    metrics_html = "".join(
        f"""
        <div class="m-col">
          <div class="m-tag mono">{t}</div>
          <div class="m-val {cfg['serif']}">{v}</div>
          <div class="m-lbl">{l}</div>
          <div class="m-sub">{s}</div>
        </div>
        """
        for t, v, l, s in cfg["metrics"]
    )

    s1_links = " &nbsp;·&nbsp; ".join(f'<a href="{u}">{lbl}</a>' for lbl, u in cfg["s1_links"])
    s2_links = " &nbsp;·&nbsp; ".join(f'<a href="{u}">{lbl}</a>' for lbl, u in cfg["s2_links"])

    s3_html = "".join(
        f"""
        <div class="sys-item">
          <div class="sys-title">{t}</div>
          <div class="sys-stack mono">{st}</div>
          <p>{d}</p>
        </div>
        """
        for t, st, d in cfg["s3_items"]
    )

    s4_html = "".join(
        f"""
        <div class="ai-card">
          <div class="ai-top"><a href="{u}">{name}</a></div>
          <p>{desc}</p>
        </div>
        """
        for name, u, desc in cfg["s4_items"]
    )

    gov = {
        "en": (
            "VERIFICATION-FIRST AI & REMOTE WORKFLOW",
            "Deterministic invariants (DB row locks, Zod/Prisma schemas, Rust approval gates, CI harnesses) wrap every probabilistic LLM or async boundary. Fluent async collaboration across English, Japanese, and Chinese (UTC+9).",
        ),
        "ja": (
            "本番品質の AI 統制とリモート開発体制",
            "台帳記帳・単価再計算・提案承認・エージェント完了判定はすべて DB 制約・型スキーマ・自動テストで決定論的に保証。英語・日本語・中国語の 3 言語で非同期リモート開発（UTC+9）に対応します。",
        ),
        "zh": (
            "生产级 AI 确定性治理与跨时区协作",
            "资金入账、实时重核价、外发合规拦截与 Agent 停止门禁均由数据库约束、强类型契约与自动化测试套件兜底。支持英 / 日 / 中三语异步远程协作（UTC+9）。",
        ),
    }[lang]

    return f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8">
<title>{cfg['title_doc']}</title>
<style>
{PDF_BASE_CSS}
.sheet {{
  width: 210mm;
  height: 296.5mm;
  padding: 12.5mm 14mm 11mm;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  background: #FFFFFF;
  overflow: hidden;
}}
.topbar {{
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-bottom: 7px;
  border-bottom: 1.5px solid #0F282D;
  font-size: 8.6px;
  letter-spacing: 0.08em;
}}
.topbar-l {{ font-weight: 700; color: #0F282D; }}
.topbar-r {{ color: #3B5154; }}
.topbar-r a {{ font-weight: 700; color: #0F282D; }}
h1 {{
  font-size: 20.5px;
  line-height: 1.2;
  letter-spacing: -0.02em;
  color: #0F282D;
  margin: 10px 0 6px;
  font-weight: 600;
}}
.lang-ja h1, .lang-zh h1 {{
  font-size: 18.5px;
  line-height: 1.26;
}}
.intro {{
  font-size: 9.8px;
  line-height: 1.52;
  color: #354B4E;
  margin-bottom: 10px;
}}
.metrics {{
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 11px;
  background: #F7F5EE;
  border: 1px solid #DFDDD2;
  padding: 8.5px 11px;
  margin-bottom: 11px;
}}
.m-col {{
  border-top: 2px solid #005F50;
  padding-top: 5px;
}}
.m-col:first-child {{ border-top-color: #C2462D; }}
.m-tag {{ font-size: 7.5px; font-weight: 700; color: #5C7070; letter-spacing: 0.04em; }}
.m-val {{ font-size: 16.5px; font-weight: 600; color: #00584A; line-height: 1.15; margin: 2px 0; }}
.m-col:first-child .m-val {{ color: #0F282D; }}
.m-lbl {{ font-size: 8.7px; font-weight: 700; color: #0F282D; }}
.m-sub {{ font-size: 7.8px; color: #516668; line-height: 1.32; margin-top: 1.5px; }}

.sec-hd {{
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  border-bottom: 1px solid #C8D0CA;
  padding-bottom: 3.5px;
  margin-bottom: 7px;
}}
.sec-hd h2 {{
  font-size: 12px;
  font-weight: 700;
  color: #00584A;
}}
.sec-hd span {{
  font-size: 8px;
  font-weight: 700;
  letter-spacing: 0.08em;
  color: #5A6F70;
}}
.s1-grid {{
  display: grid;
  grid-template-columns: 1.48fr 0.92fr;
  gap: 13px;
  align-items: start;
  margin-bottom: 10px;
}}
.stack {{
  font-size: 8.7px;
  font-weight: 700;
  color: #0F282D;
  margin-bottom: 4px;
}}
.body-p {{
  font-size: 9.4px;
  line-height: 1.48;
  color: #263D40;
  margin-bottom: 6px;
}}
.callout {{
  background: #F3F6F4;
  border-left: 2.5px solid #005F50;
  padding: 6px 8.5px;
  font-size: 8.7px;
  line-height: 1.45;
  color: #1B3539;
  margin-bottom: 6px;
}}
.callout code {{
  font-family: "DejaVu Sans Mono", monospace;
  font-size: 8px;
  background: #E2ECE8;
  padding: 0 3px;
}}
.links-row {{
  font-size: 8.7px;
}}
.shot-card {{
  border: 1px solid #D5D9D4;
  background: #FAF9F5;
  padding: 5px;
  text-align: center;
}}
.shot-card img {{
  width: 100%;
  height: 126px;
  object-fit: cover;
  object-position: top;
  display: block;
}}
.shot-cap {{
  font-size: 7.7px;
  color: #5C7070;
  margin-top: 3.5px;
}}
.s2-wrap {{
  margin-bottom: 10px;
}}
.s2-top {{
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  margin-bottom: 3.5px;
}}
.sys-grid {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 8px 12px;
  margin-bottom: 10px;
}}
.sys-item {{
  background: #FAF9F5;
  border-top: 1.5px solid #C8D0CA;
  padding: 6px 8px 5.5px;
}}
.sys-title {{
  font-size: 9.5px;
  font-weight: 700;
  color: #0F282D;
  margin-bottom: 1.5px;
}}
.sys-stack {{
  font-size: 7.7px;
  color: #00584A;
  font-weight: 700;
  margin-bottom: 3px;
}}
.sys-item p {{
  font-size: 8.5px;
  line-height: 1.42;
  color: #384E50;
}}
.ai-box {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
  margin-bottom: 9px;
}}
.ai-card {{
  background: #F7F5EE;
  border-left: 2px solid #0F282D;
  padding: 5.5px 8px;
}}
.ai-top {{
  font-size: 9.3px;
  margin-bottom: 2px;
}}
.ai-card p {{
  font-size: 8.3px;
  line-height: 1.4;
  color: #2E4548;
}}
.gov-strip {{
  background: #EFECE2;
  border-top: 1px solid #C8D0CA;
  padding: 6px 9px;
  display: flex;
  flex-direction: column;
  gap: 2px;
}}
.gov-k {{
  font-size: 7.6px;
  font-weight: 700;
  letter-spacing: 0.08em;
  color: #00584A;
}}
.gov-p {{
  font-size: 8.3px;
  line-height: 1.4;
  color: #1F373B;
}}
.foot {{
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-top: 1px solid #0F282D;
  padding-top: 5.5px;
  font-size: 8px;
  color: #485E60;
}}
</style></head>
<body class="lang-{lang}">
  <div class="sheet">
    <div>
      <div class="topbar mono">
        <div class="topbar-l"><span class="seal"></span>{cfg['kicker']}</div>
        <div class="topbar-r">{contact_links_html(cfg['profile_url'], cfg['remote'])}</div>
      </div>
      <h1 class="{cfg['serif']}">{cfg['h1']}</h1>
      <p class="intro">{cfg['intro']}</p>
      <div class="metrics">{metrics_html}</div>

      <div class="sec-hd">
        <h2>{cfg['s1_title']}</h2>
        <span class="mono">{cfg['s1_tag']}</span>
      </div>
      <div class="s1-grid">
        <div>
          <div class="stack mono">{cfg['s1_stack']}</div>
          <p class="body-p">{cfg['s1_p']}</p>
          <div class="callout">{cfg['s1_box']}</div>
          <div class="links-row">{s1_links}</div>
        </div>
        <div class="shot-card">
          <img src="{store_img}" alt="Storefront">
          <div class="shot-cap">{cfg['s1_cap']}</div>
        </div>
      </div>

      <div class="s2-wrap">
        <div class="sec-hd">
          <h2>{cfg['s2_title']}</h2>
          <span class="mono">{cfg['s2_tag']}</span>
        </div>
        <div class="s2-top">
          <span class="stack mono" style="margin:0">{cfg['s2_stack']}</span>
        </div>
        <p class="body-p" style="margin-top:3px">{cfg['s2_p']}</p>
        <div class="links-row">{s2_links}</div>
      </div>

      <div>
        <div class="sec-hd">
          <h2>{cfg['s3_title']}</h2>
          <span class="mono">{cfg['s3_tag']}</span>
        </div>
        <div class="sys-grid">{s3_html}</div>
      </div>

      <div>
        <div class="sec-hd">
          <h2>{cfg['s4_title']}</h2>
          <span class="mono">{cfg['s4_tag']}</span>
        </div>
        <div class="ai-box">{s4_html}</div>
      </div>

      <div class="gov-strip">
        <div class="gov-k mono">{gov[0]}</div>
        <div class="gov-p">{gov[1]}</div>
      </div>
    </div>

    <div class="foot mono">
      <span>{cfg['foot_left']}</span>
      <a href="{cfg['foot_url']}">{cfg['foot_label']}</a>
    </div>
  </div>
</body></html>"""


def commerce_case_html(lang: str, assets: dict[str, str]) -> str:
    copy = {
        "en": {
            "doc_title": "Cross-Border Commerce Case Study | ISLANDO",
            "profile_url": "https://github.com/qw1840317740",
            "lab_url": f"{REPO_WEB}/engineering-lab/README.en.md",
            "p1_tag": "COMMERCE  /  OVERVIEW",
            "p1_h1": "Cross-Border Commerce · Storefront to Fulfillment",
            "p1_lead": "Sole engineer owning requirements, a trilingual Vue 3 storefront, Java 17 backend extensions, and AWS Lightsail operations—connecting international checkout through consolidated purchasing, order-level packing, and post-purchase support.",
            "p1_pillars": [
                ("Trilingual Storefront", "Simplified Chinese, Traditional Chinese, and English catalog with search, ranked collections, and weight-aware product specs."),
                ("Consolidated Purchasing", "Aggregates item demand across awaiting-shipment orders while keeping per-order packing checklists on the same line items."),
                ("Automated AWS Ops", "Docker + Caddy HTTPS stack on AWS Lightsail with scheduled backups, log classification, prerendering, and payment reminders."),
            ],
            "p1_note": "Captured locally from the live store codebase using fictional stationery items, masked totals, and test orders. Cohort trajectory below comes from production weekly rollups.",
            "p1_s1": "01  End-to-End Order Lifecycle",
            "p1_steps": ["Select SKU", "Shipping Quote", "Verify Payment", "Consolidate Buy", "Pack & Dispatch", "Track & Support"],
            "p1_s2": "02  Production Cohort Trajectory & Payment Lab",
            "p1_growth_img": assets["growth_en"],
            "p1_growth_note": "Order volume rose +112%, new registrations +65.5%, and paid-order share moved from 28.0% to 43.4% (+15.4 pp) across two consecutive 14-day cohorts (as of Dec 14, 2026 noon JST; includes refunds and unattempted checkouts—not processor approval rate, and not attributed to a Dec 11 issuer-guidance note).",
            "p1_lab_note": "Companion synthetic proof: Engineering Lab exercises 24 concurrent confirms across 2 JVMs (1 ledger commit, 23 replays) and a 50k-row MySQL index drill (-59.2% P95).",
            "p1_lab_link": "Inspect Engineering Lab & CI Run →",
            "p2_tag": "COMMERCE  /  SHOPPING EXPERIENCE",
            "p2_h1": "From Product Selection to After-Sales Support",
            "p2_01": "01  Inspect specs & billable weight, then adjust cart quantities",
            "p2_02": "02  Server-verified checkout quotes",
            "p2_02_p": "Changing quantities or coupons requests a sequenced server quote splitting merchandise, international EMS shipping, and handling fees. Missing recipient or address fields highlight inline before submission.",
            "p2_03": "03  Track parcel progress & submit item-level claims",
            "p2_03_l_t": "Customer Order Center",
            "p2_03_l_p": "Filter orders by payment/shipment state. Buyers can update recipient details before processing starts and inspect dispatch photos and tracking numbers after shipment.",
            "p2_03_r_t": "Structured After-Sales Claims",
            "p2_03_r_p": "Select affected SKU, quantity, and defect reason. Validation prompts for missing descriptions and unboxing evidence delivery channels.",
            "p2_foot_note": "Verified locally in Chromium against mock API responses without touching live customer orders or real payment gateways.",
            "p3_tag": "COMMERCE  /  OPERATIONS & ENGINEERING",
            "p3_h1": "Fulfillment Console & Architectural Trade-Offs",
            "p3_lead": "Buyers source inventory by total SKU deficit, while packers verify boxes by customer order. Both projections read the same underlying order lines—above, row 1 needs 3 units total (2 sourced, 1 remaining) while held orders stay excluded.",
            "p3_01": "01  Runtime Topology",
            "p3_arch_img": assets["arch_en"],
            "p3_arch_p": "Java 17 (Yudao) verifies payment provider signatures, currency, and amount. Duplicate captures or post-cancellation arrivals flag operators for refund review instead of corrupting order state.",
            "p3_02": "02  Engineering Decisions & Verification Results",
            "p3_rows": [
                ("Out-of-order quotes", "Assign monotonic sequence IDs so only the newest quote updates checkout. Delayed response #1 until #2 rendered; newer total stayed intact."),
                ("Delayed payment callback", "Poll provider on return when still pending. Simulated confirmation on poll #2 advanced order to dispatch; 6 unconfirmed polls expand support help with order ID prefilled."),
                ("Failed purchase save", "Optimistically toggle UI, then reload server truth on error. Simulated write failure restored prior progress without double-submitting sourced items."),
                ("Multilingual SEO", "Scheduled prerendering of products, categories, and articles with sitemap, canonical URLs, and hreflang alternates."),
            ],
            "footer_brand": "ISLANDO  /  FULL-STACK & AI PRODUCT ENGINEERING",
        },
        "ja": {
            "doc_title": "越境ECの開発・運用 詳細事例 | ISLANDO",
            "profile_url": f"{REPO_WEB}/README.ja.md",
            "lab_url": f"{REPO_WEB}/engineering-lab/README.md",
            "p1_tag": "COMMERCE  /  OVERVIEW",
            "p1_h1": "越境ECの開発・運用",
            "p1_lead": "日本から海外へ商品を届けるストアで、要件整理から多言語の画面開発、Java バックエンドの拡張、AWS での運用まで一人で担当。購入者の注文から、仕入れ、出荷、購入後のサポートまでをつないだ。",
            "p1_pillars": [
                ("多言語ストア", "簡体字・繁体字・英語に対応。商品検索、カテゴリ、売れ筋順の一覧から重量仕様つきの商品詳細へ進める。"),
                ("受注・仕入れ管理", "注文をまたいで必要な商品数を集計し、仕入れ後は注文別の明細で梱包内容を照合する。"),
                ("運用基盤", "AWS Lightsail 上に Docker + Caddy で構築。ログ収集、バックアップ、事前描画、未払い通知を自動化した。"),
            ],
            "p1_note": "画面は実際のストアをローカルで起動して撮影。店舗情報、商品、注文、販促画像、一部の文言を差し替え、金額を非表示にした。文具は説明用の架空の商品。",
            "p1_s1": "01  購入から出荷まで",
            "p1_steps": ["商品選択", "配送先入力", "入金照合", "仕入れ集計", "梱包・出荷", "追跡・サポート"],
            "p1_s2": "02  本番データで見た注文の推移と並列決済検証",
            "p1_growth_img": assets["growth_ja"],
            "p1_growth_note": "注文数は112%増、新規会員登録は65.5%増。注文日別に集計した決済済み注文の割合は28.0%から43.4%へ（+15.4pt）。出典：2026年12月14日正午（JST）の本番週次集計（返金分・決済未試行分を含み、12月11日の案内変更への因果帰属は行っていない）。",
            "p1_lab_note": "独立検証ラボ：2 JVM・24接続の同時入金レース（入金1件・重複23件）と5万件商品のインデックス計測（P95 -59.2%）をCIで公開再現。",
            "p1_lab_link": "Engineering Lab と CI 実行ログを見る →",
            "p2_tag": "COMMERCE  /  SHOPPING EXPERIENCE",
            "p2_h1": "商品選びから購入後のサポートまで",
            "p2_01": "01  商品の仕様と配送重量を確認し、カートで数量を調整",
            "p2_02": "02  注文内容を確認",
            "p2_02_p": "商品やクーポンの変更時に再計算を依頼し、国際送料と手数料を分けて表示する。住所などに入力漏れがあれば、該当欄に修正内容を示す。",
            "p2_03": "03  注文の進捗を確認し、商品単位で問い合わせる",
            "p2_03_l_t": "マイページ",
            "p2_03_l_p": "未払い、発送待ち、発送済みなどの状態で注文を絞り込める。処理開始前は配送先の修正、出荷後は発送時の写真や配送状況の確認ができる。",
            "p2_03_r_t": "不足・破損の申請",
            "p2_03_r_p": "商品、数量、理由を選び、状況と資料の提供方法を記入する。不足項目があればその場で案内する。",
            "p2_foot_note": "Chromium と模擬 API で商品選択、数量変更、注文・申請フォームの入力チェックを確認。本番注文や実決済は操作していない。",
            "p3_tag": "COMMERCE  /  OPERATIONS & ENGINEERING",
            "p3_h1": "仕入れと出荷を支える業務システム",
            "p3_lead": "仕入れ時は商品ごとの残数、梱包時は注文別の内訳が必要になる。両方を同じ明細から表示するようにした。上のテスト例では、先頭の商品は合計3点のうち2点を仕入れ済みで残りは1点。保留中の注文は集計から外れる。",
            "p3_01": "01  構成と役割",
            "p3_arch_img": assets["arch_ja"],
            "p3_arch_p": "Java 17 と Yudao で外部決済と連携。決済通知の署名、通貨、金額を検証し、二重入金やキャンセル後の入金は返金確認の対象として運営者に通知する。",
            "p3_02": "02  設計上の判断と確認結果",
            "p3_rows": [
                ("見積もりの競合", "リクエストに連番を付けて最新の結果だけを採用。テストで最初の応答を遅らせたところ、後から届いても新しい見積もりが維持された。"),
                ("決済通知の遅延", "決済画面から戻っても未払いなら照会する。模擬応答で2回目に入金を確認すると発送待ちに移行。6回未確認の場合はヘルプを開き、問い合わせ下書きに注文番号を引き継ぐ。"),
                ("仕入れの保存失敗", "チェック操作を先に画面へ反映し、保存失敗時は記録を再取得する。模擬エラーで元の進捗に戻り、仕入れ済みの明細が再送されないことを確認した。"),
                ("多言語の検索対応", "商品、カテゴリ、記事を定期的に事前レンダリングし、サイトマップを生成。canonical と hreflang で正規 URL と各言語のページを指定する。"),
            ],
            "footer_brand": "ISLANDO  /  FULL-STACK & AI PRODUCT DEVELOPMENT",
        },
        "zh": {
            "doc_title": "在营跨境电商开发与履约深度案例 | ISLANDO",
            "profile_url": f"{REPO_WEB}/README.zh.md",
            "lab_url": f"{REPO_WEB}/engineering-lab/README.zh.md",
            "p1_tag": "COMMERCE  /  OVERVIEW",
            "p1_h1": "跨境电商 · 从三语商城到采购履约",
            "p1_lead": "作为唯一工程师独立负责这家在营跨境商城的需求设计、三语 Vue 3 前端、Java 17 后端扩展与 AWS Lightsail 运维，打通国际选购结算、合并采购、按单核对打包与售后全链路。",
            "p1_pillars": [
                ("三语跨境商城", "支持简中、繁中、英文选购，提供商品检索、热卖榜单及含计费重量的商品规格详情。"),
                ("合并采购与按单打包", "跨订单按商品汇总待采购缺口（自动排除暂缓单），同时保留每笔订单明细供打包逐件核对。"),
                ("自动化容器运维", "基于 AWS Lightsail + Docker + Caddy 构建，定时执行备份、日志分类、预渲染与未付款提醒。"),
            ],
            "p1_note": "界面截图取自原商城前端与独立挂载的采购组件，使用虚构文具商品、测试订单及模拟接口替换真实经营数据并隐藏金额；下方增长指标来自生产库周汇总。",
            "p1_s1": "01  从下单到履约的全链路闭环",
            "p1_steps": ["商品选购", "国际运费试算", "支付验签查单", "同款合并采购", "按单核对打包", "物流跟踪与售后"],
            "p1_s2": "02  生产运营走势与高并发入账实验室",
            "p1_growth_img": assets["growth_zh"],
            "p1_growth_note": "对比 2026年11月16–29日与11月30日–12月13日两个连续14天周期：订单量增长 +112%，新注册增长 +65.5%，订单付款占比由 28.0% 升至 43.4%（+15.4个百分点；截至12月14日中午JST生产周汇总，含退款及未尝试支付订单，不做12月11日提示改动的强行归因）。",
            "p1_lab_note": "配套合成数据实验室：双 JVM 24 连接并发确认同一笔付款（唯一入账 + 23 次幂等重放）与 5 万商品索引压测（P95 下降 59.2%，含删索引复测）。",
            "p1_lab_link": "查看 Engineering Lab 源码与 GitHub Actions 复跑 →",
            "p2_tag": "COMMERCE  /  SHOPPING EXPERIENCE",
            "p2_h1": "买家体验 · 从加购核价到售后跟进",
            "p2_01": "01  查看商品规格与计费重量，实时同步购物车件数",
            "p2_02": "02  服务端实时报价与结算校验",
            "p2_02_p": "商品数量或优惠券变更时向服务端请求带序号的最新报价，分列商品金额、国际 EMS 运费与手续费；缺失收件人、手机号或地址时就地高亮拦截。",
            "p2_03": "03  按状态追踪国际物流，按商品明细发起售后",
            "p2_03_l_t": "个人中心与物流追踪",
            "p2_03_l_p": "支持按待付款、待发货、已发货筛选订单；处理开始前允许修改收件信息，发货后可查看打包发货照片与国际物流轨迹。",
            "p2_03_r_t": "结构化售后申请",
            "p2_03_r_p": "按问题商品、件数与原因提交申请，自动校验缺失的问题描述与开箱视频/照片凭证提供方式。",
            "p2_foot_note": "使用 Chromium 与本地模拟接口验证选品、改数、结算与售后校验，未操作任何生产订单或发起真实扣款。",
            "p3_tag": "COMMERCE  /  OPERATIONS & ENGINEERING",
            "p3_h1": "运营履约后台与工程架构取舍",
            "p3_lead": "采购时关注同款商品总缺口，打包时关注单笔订单归属明细。双视图共享同一套底层订单行：上方样例首行合计需 3 件（已采 2 件、缺 1 件），暂缓订单保留可见但不计入本次汇总。",
            "p3_01": "01  系统架构拓扑",
            "p3_arch_img": assets["arch_zh"],
            "p3_arch_p": "Java 17 (Yudao) 严格校验第三方支付回调签名、币种与金额；重复入账或订单取消后晚到的款项单独标记并通知运营确认退款。",
            "p3_02": "02  核心场景的防御式设计与验证结果",
            "p3_rows": [
                ("购物车改价乱序返回", "为每次报价请求分配单调递增序号，仅采纳最新响应。人为延迟首个响应待第二次先渲染，首个晚到后页面仍保持最新报价。"),
                ("收银台返回支付延迟", "返回仍待付时主动向支付机构查单。模拟第二次查单确认后自动转待发货；连续 6 次未确认则展开帮助并在客服草稿自动带入订单号。"),
                ("采购勾选保存失败", "界面乐观更新，写入失败时重新拉取服务端权威记录。模拟保存报错后进度准确回退，暂缓单不混入且已采项不重复提交。"),
                ("多语言搜索引擎可见性", "定时预渲染商品、分类与文章页并生成站点地图，通过 canonical 与 hreflang 标明规范地址与多语种映射。"),
            ],
            "footer_brand": "ISLANDO  /  FULL-STACK & AI PRODUCT ENGINEERING",
        },
    }[lang]

    pillars_html = "".join(
        f"""<div class="pillar"><h3>{t}</h3><p>{p}</p></div>"""
        for t, p in copy["p1_pillars"]
    )
    steps_html = '<span class="step-arr">→</span>'.join(
        f'<span class="step-n">{s}</span>' for s in copy["p1_steps"]
    )
    rows_html = "".join(
        f"""<tr><th>{k}</th><td>{v}</td></tr>""" for k, v in copy["p3_rows"]
    )

    return f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8">
<title>{copy['doc_title']}</title>
<style>
{PDF_BASE_CSS}
.page {{
  width: 210mm;
  height: 296.5mm;
  padding: 13mm 15mm 12mm;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  page-break-after: always;
  overflow: hidden;
}}
.page:last-child {{ page-break-after: auto; }}
.hd, .ft {{
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 8.8px;
  letter-spacing: 0.08em;
}}
.hd {{
  border-bottom: 1.5px solid #0F282D;
  padding-bottom: 7px;
  font-weight: 700;
}}
.ft {{
  border-top: 1px solid #0F282D;
  padding-top: 6px;
  color: #4A5F61;
}}
h1 {{
  font-size: 22px;
  font-weight: 700;
  color: #0F282D;
  margin: 12px 0 6px;
  letter-spacing: -0.02em;
}}
.lead {{
  font-size: 10.5px;
  line-height: 1.55;
  color: #2D4447;
  margin-bottom: 11px;
}}
.p1-hero {{
  display: grid;
  grid-template-columns: 1.38fr 1fr;
  gap: 16px;
  align-items: stretch;
  margin-bottom: 7px;
}}
.frame-img {{
  border: 1px solid #D8DCD8;
  background: #FAF9F5;
  padding: 5px;
}}
.frame-img img {{
  width: 100%;
  display: block;
}}
.pillar {{
  border-bottom: 1px solid #DCD9CE;
  padding: 7px 0;
}}
.pillar:first-child {{ padding-top: 0; }}
.pillar:last-child {{ border-bottom: none; }}
.pillar h3 {{
  font-size: 11.5px;
  color: #00584A;
  margin-bottom: 3px;
}}
.pillar p {{
  font-size: 9.6px;
  line-height: 1.48;
  color: #354C4E;
}}
.caption {{
  font-size: 8.5px;
  color: #576B6C;
  line-height: 1.42;
  margin-bottom: 10px;
}}
.sec-k {{
  font-size: 11.5px;
  font-weight: 700;
  color: #0F282D;
  margin-bottom: 7px;
}}
.sec-k b {{
  color: #C2462D;
  font-family: "DejaVu Sans Mono", monospace;
  margin-right: 6px;
}}
.flow-bar {{
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-top: 1px solid #C8D0CA;
  border-bottom: 1px solid #C8D0CA;
  padding: 8px 4px;
  margin-bottom: 11px;
  font-size: 9.8px;
  font-weight: 700;
}}
.step-arr {{ color: #005F50; font-weight: 400; }}
.growth-box {{
  background: #F7F5EE;
  border: 1px solid #E0DDD2;
  padding: 9px 11px;
}}
.growth-box img {{
  width: 100%;
  display: block;
  margin-bottom: 7px;
}}
.growth-p {{
  font-size: 9px;
  line-height: 1.46;
  color: #2B4245;
  margin-bottom: 4px;
}}
.p2-top {{
  display: grid;
  grid-template-columns: 1.35fr 0.85fr;
  gap: 12px;
  margin-bottom: 10px;
}}
.p2-mid {{
  display: grid;
  grid-template-columns: 1.38fr 0.82fr;
  gap: 14px;
  align-items: center;
  margin-bottom: 10px;
}}
.p2-bot {{
  display: grid;
  grid-template-columns: 1.25fr 0.95fr;
  gap: 14px;
  align-items: start;
}}
.sub-card h3 {{
  font-size: 11px;
  color: #00584A;
  margin: 6px 0 3px;
}}
.sub-card p {{
  font-size: 9.3px;
  line-height: 1.46;
  color: #354C4E;
}}
.arch-box {{
  background: #F7F5EE;
  border: 1px solid #DFDDD2;
  padding: 9px 11px;
  margin-bottom: 8px;
}}
.arch-box img {{
  width: 100%;
  display: block;
}}
table.decisions {{
  width: 100%;
  border-collapse: collapse;
  margin-top: 4px;
}}
table.decisions th, table.decisions td {{
  border-top: 1px solid #D3D9D5;
  padding: 7px 6px;
  vertical-align: top;
  text-align: left;
  font-size: 9.3px;
  line-height: 1.45;
}}
table.decisions th {{
  width: 24%;
  color: #00584A;
  font-weight: 700;
  padding-left: 0;
}}
</style></head>
<body class="lang-{lang}">
  <!-- PAGE 1 -->
  <div class="page">
    <div>
      <div class="hd mono">
        <span><span class="seal"></span><a href="{copy['profile_url']}" style="color:#0F282D;text-decoration:none">ISLANDO</a></span>
        <span>{copy['p1_tag']}</span>
      </div>
      <h1>{copy['p1_h1']}</h1>
      <p class="lead">{copy['p1_lead']}</p>
      <div class="p1-hero">
        <div class="frame-img"><img src="{assets['store']}" alt="Storefront"></div>
        <div>{pillars_html}</div>
      </div>
      <p class="caption">{copy['p1_note']}</p>

      <div class="sec-k">{copy['p1_s1']}</div>
      <div class="flow-bar">{steps_html}</div>

      <div class="sec-k">{copy['p1_s2']}</div>
      <div class="growth-box">
        <img src="{copy['p1_growth_img']}" alt="Cohort trajectory">
        <p class="growth-p">{copy['p1_growth_note']}</p>
        <p class="growth-p" style="margin-bottom:0">{copy['p1_lab_note']} <a href="{copy['lab_url']}">{copy['p1_lab_link']}</a></p>
      </div>
    </div>
    <div class="ft mono">
      <span>{copy['footer_brand']}</span>
      <span><a href="{copy['profile_url']}">github.com/qw1840317740</a> &nbsp;·&nbsp; 01 / 03</span>
    </div>
  </div>

  <!-- PAGE 2 -->
  <div class="page">
    <div>
      <div class="hd mono">
        <span><span class="seal"></span><a href="{copy['profile_url']}" style="color:#0F282D;text-decoration:none">ISLANDO</a></span>
        <span>{copy['p2_tag']}</span>
      </div>
      <h1>{copy['p2_h1']}</h1>
      <div class="sec-k">{copy['p2_01']}</div>
      <div class="p2-top">
        <div class="frame-img"><img src="{assets['detail']}" style="max-height:170px;object-fit:contain" alt="Detail"></div>
        <div class="frame-img"><img src="{assets['cart']}" style="max-height:170px;object-fit:contain" alt="Cart"></div>
      </div>

      <div class="p2-mid">
        <div class="frame-img"><img src="{assets['checkout']}" style="max-height:165px;object-fit:contain" alt="Checkout"></div>
        <div>
          <div class="sec-k">{copy['p2_02']}</div>
          <p class="lead" style="font-size:9.6px;margin:0">{copy['p2_02_p']}</p>
        </div>
      </div>

      <div class="sec-k">{copy['p2_03']}</div>
      <div class="p2-bot">
        <div class="sub-card">
          <div class="frame-img"><img src="{assets['list']}" style="max-height:195px;object-fit:contain" alt="Orders"></div>
          <h3>{copy['p2_03_l_t']}</h3>
          <p>{copy['p2_03_l_p']}</p>
        </div>
        <div class="sub-card">
          <div class="frame-img"><img src="{assets['returns']}" style="max-height:195px;object-fit:contain" alt="Returns"></div>
          <h3>{copy['p2_03_r_t']}</h3>
          <p>{copy['p2_03_r_p']}</p>
        </div>
      </div>
      <p class="caption" style="margin-top:8px;margin-bottom:0">{copy['p2_foot_note']}</p>
    </div>
    <div class="ft mono">
      <span>{copy['footer_brand']}</span>
      <span><a href="{copy['profile_url']}">github.com/qw1840317740</a> &nbsp;·&nbsp; 02 / 03</span>
    </div>
  </div>

  <!-- PAGE 3 -->
  <div class="page">
    <div>
      <div class="hd mono">
        <span><span class="seal"></span><a href="{copy['profile_url']}" style="color:#0F282D;text-decoration:none">ISLANDO</a></span>
        <span>{copy['p3_tag']}</span>
      </div>
      <h1>{copy['p3_h1']}</h1>
      <div class="frame-img" style="margin:8px 0"><img src="{assets['purchase']}" alt="Purchasing"></div>
      <p class="lead" style="font-size:9.7px">{copy['p3_lead']}</p>

      <div class="sec-k">{copy['p3_01']}</div>
      <div class="arch-box"><img src="{copy['p3_arch_img']}" alt="Architecture"></div>
      <p class="lead" style="font-size:9.5px;margin-bottom:10px">{copy['p3_arch_p']}</p>

      <div class="sec-k">{copy['p3_02']}</div>
      <table class="decisions"><tbody>{rows_html}</tbody></table>
    </div>
    <div class="ft mono">
      <span>{copy['footer_brand']}</span>
      <span><a href="{copy['lab_url']}">Engineering Lab</a> &nbsp;·&nbsp; 03 / 03</span>
    </div>
  </div>
</body></html>"""


def main() -> None:
    assets = {
        "store": b64_img(COMMERCE_DIR / "store.png"),
        "detail": b64_img(COMMERCE_DIR / "detail.png"),
        "cart": b64_img(COMMERCE_DIR / "cart.png"),
        "checkout": b64_img(COMMERCE_DIR / "checkout.png"),
        "list": b64_img(COMMERCE_DIR / "list.png"),
        "returns": b64_img(COMMERCE_DIR / "returns.png"),
        "purchase": b64_img(COMMERCE_DIR / "purchase.png"),
        "growth_en": b64_img(COMMERCE_DIR / "growth-en.png"),
        "growth_ja": b64_img(COMMERCE_DIR / "growth-ja.png"),
        "growth_zh": b64_img(COMMERCE_DIR / "growth-zh.png"),
        "arch_en": b64_img(COMMERCE_DIR / "architecture-en.png"),
        "arch_ja": b64_img(COMMERCE_DIR / "architecture-ja.png"),
        "arch_zh": b64_img(COMMERCE_DIR / "architecture-zh.png"),
    }

    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        page = browser.new_page()
        for lang in ("en", "ja", "zh"):
            out_one = PORTFOLIO_DIR / f"ISLANDO-{lang}.pdf"
            page.set_content(onepage_html(lang, assets["store"]), wait_until="load")
            page.pdf(path=str(out_one), format="A4", print_background=True)
            print(f"Rendered {out_one.relative_to(ROOT)}")

            out_case = COMMERCE_DIR / f"ec-case-{lang}.pdf"
            page.set_content(commerce_case_html(lang, assets), wait_until="load")
            page.pdf(path=str(out_case), format="A4", print_background=True)
            print(f"Rendered {out_case.relative_to(ROOT)}")
        browser.close()


if __name__ == "__main__":
    main()
