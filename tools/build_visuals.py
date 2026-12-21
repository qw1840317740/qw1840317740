#!/usr/bin/env python3
"""Render flagship trilingual visual assets for the ISLANDO GitHub portfolio."""

from __future__ import annotations

import base64
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
PORTFOLIO_DIR = ROOT / "portfolio"

CONTACT_EMAIL = os.environ.get("PORTFOLIO_EMAIL", "").strip()
CONTACT_SITE = os.environ.get("PORTFOLIO_WEBSITE", "").strip()


def b64_img(path: Path) -> str:
    data = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:image/png;base64,{data}"


COMMON_CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  background: #F7F5EE;
  color: #0F282D;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Noto Sans CJK JP", "Noto Sans CJK SC", sans-serif;
  -webkit-font-smoothing: antialiased;
  text-rendering: geometricPrecision;
}
body.lang-ja {
  font-family: "Noto Sans CJK JP", -apple-system, BlinkMacSystemFont, sans-serif;
}
body.lang-zh {
  font-family: "Noto Sans CJK SC", -apple-system, BlinkMacSystemFont, sans-serif;
}
.mono {
  font-family: "DejaVu Sans Mono", "Liberation Mono", ui-monospace, monospace;
  font-variant-numeric: tabular-nums;
}
.serif-en {
  font-family: Georgia, "Liberation Serif", "Noto Serif CJK JP", "Noto Serif CJK SC", serif;
}
.serif-cjk {
  font-family: "Noto Serif CJK JP", "Noto Serif CJK SC", Georgia, serif;
}
.lang-zh .serif-cjk {
  font-family: "Noto Serif CJK SC", "Noto Serif CJK JP", Georgia, serif;
}
.frame {
  width: 825px;
  padding: 28px 36px 26px;
  background: #F7F5EE;
  position: relative;
  border: 1px solid #DCD9CE;
}
.masthead {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-bottom: 13px;
  border-bottom: 1.5px solid #0F282D;
  font-size: 10.5px;
  font-weight: 700;
  letter-spacing: 0.1em;
  text-transform: uppercase;
}
.brand {
  display: flex;
  align-items: center;
  gap: 9px;
  color: #0F282D;
}
.seal {
  display: inline-block;
  width: 11px;
  height: 11px;
  background: #C2462D;
  transform: skewX(-15deg);
  flex-shrink: 0;
}
.masthead-right {
  color: #3E5557;
  display: flex;
  align-items: center;
  gap: 12px;
}
.dot {
  color: #9AA8A4;
}
"""


def contact_tail(default_label: str) -> str:
    parts = [default_label, "GITHUB.COM/QW1840317740"]
    if CONTACT_SITE:
        parts.append(CONTACT_SITE.upper())
    if CONTACT_EMAIL:
        parts.append(CONTACT_EMAIL.upper())
    return ' <span class="dot">·</span> '.join(parts)


def hero_html(lang: str) -> str:
    copy = {
        "en": {
            "kicker": "ISLANDO  /  FULL-STACK & AI PRODUCT ENGINEERING",
            "right": contact_tail("REMOTE-READY · UTC+9"),
            "title": "Production commerce,<br>deterministic AI workflows,<br>and verifiable systems.",
            "sub": "End-to-end ownership from product architecture, multilingual UIs, and 3D configurators to transactional Java/Rust backends, LLM guardrails, and AWS/GCP operations.",
            "ledger_title": "CORE STACK & RUNTIME BOUNDARIES",
            "rows": [
                ("FRONTEND & 3D", "TypeScript · Next.js · React · Vue 3 · Three.js / WebGL"),
                ("BACKEND & CORE", "Java 17 · Rust · Axum · WebAssembly · Node.js"),
                ("DATA & STORAGE", "MySQL · PostgreSQL · Redis · SQLite · Prisma"),
                ("CLOUD & AI OPS", "AWS · GCP · Docker · Caddy · GitHub Actions · LLM Evals"),
            ],
            "metrics": [
                ("01 / LIVE COMMERCE", "+112%", "Order growth (43.4% paid)", "Operated solo on AWS across 2 consecutive 14-day cohorts"),
                ("02 / CONCURRENCY LAB", "1 / 24", "Single ledger commit", "2-JVM payment race & -59.2% P95 catalog index drill in CI"),
                ("03 / RUST → WASM", "Dual", "Server + offline core", "Shared domain rules across Axum API & zero-install browser app"),
                ("04 / 3D & CI PIPELINE", "93 s", "Median deploy (19/20)", "Hash-diff Firebase release & WebGL-independent quote state"),
            ],
            "serif_cls": "serif-en",
            "title_size": "32px",
            "title_lh": "1.12",
        },
        "ja": {
            "kicker": "ISLANDO  /  フルスタック Web 開発・AI プロダクト設計",
            "right": contact_tail("リモート対応 · UTC+9"),
            "title": "本番稼働の越境EC、<br>検証可能なAIワークフロー、<br>根拠あるシステム設計。",
            "sub": "要件定義から多言語ストア・3D製品カスタム、Java/Rustによる堅牢なバックエンド、AI出力の承認ガードレール、AWS/GCP運用まで一貫して単独で完遂します。",
            "ledger_title": "主要技術スタックと担当領域",
            "rows": [
                ("フロント・3D", "TypeScript · Next.js · React · Vue 3 · Three.js / WebGL"),
                ("バックエンド", "Java 17 · Rust · Axum · WebAssembly · Node.js"),
                ("データ基盤", "MySQL · PostgreSQL · Redis · SQLite · Prisma"),
                ("クラウド・AI", "AWS · GCP · Docker · Caddy · GitHub Actions · LLM 制御"),
            ],
            "metrics": [
                ("01 / 本番稼働 越境EC", "+112%", "注文数増（決済率 43.4%）", "3言語ストアから仕入・出荷管理、AWS運用まで単独担当"),
                ("02 / 並列決済・DB実験", "1 / 24", "二重計上ゼロを実証", "2 JVM・24接続の同時入金とP95遅延 -59.2% をCIで再現"),
                ("03 / RUST + WASM", "共通核", "サーバー＆オフライン", "Axumとブラウザ版で審査ロジックを共有・Rustテスト18件"),
                ("04 / 3D・自動配信", "93 秒", "デプロイ中央値 (19/20成功)", "WebGL非依存の見積状態管理とハッシュ差分デプロイ"),
            ],
            "serif_cls": "serif-cjk",
            "title_size": "27.5px",
            "title_lh": "1.26",
        },
        "zh": {
            "kicker": "ISLANDO  /  全栈 Web 工程与可控 AI 产品开发",
            "right": contact_tail("支持远程协作 · UTC+9"),
            "title": "在营跨境商业系统、<br>可控 AI 工作流与<br>可公开验证的工程实践。",
            "sub": "从业务需求定义、多语言商城与 3D 定制器，到高并发 Java/Rust 交易后端、AI 确定性护栏工具链及 AWS/GCP 云端运维，提供端到端独立交付。",
            "ledger_title": "主力技术栈与交付边界",
            "rows": [
                ("前端与 3D 交互", "TypeScript · Next.js · React · Vue 3 · Three.js / WebGL"),
                ("后端与同构核心", "Java 17 · Rust · Axum · WebAssembly · Node.js"),
                ("数据库与缓存", "MySQL · PostgreSQL · Redis · SQLite · Prisma"),
                ("云运维与 AI 工程", "AWS · GCP · Docker · Caddy · GitHub Actions · LLM 护栏"),
            ],
            "metrics": [
                ("01 / 在营跨境电商", "+112%", "订单增长（付款占比 43.4%）", "独立负责三语商城、合并采购履约后台与 AWS 生产运维"),
                ("02 / 并发与索引实验室", "1 / 24", "并发确认唯一入账", "双 JVM 24 连接抢锁实验，5 万商品覆盖索引 P95 降 59.2%"),
                ("03 / RUST → WASM", "双端同构", "Axum 服务端 + 离线版", "Minato 海外获客工作台共享审批拦截核心，18 项测试护航"),
                ("04 / 3D 定制与流水线", "93 秒", "部署中位耗时 (19/20成功)", "3D 渲染与询价状态解耦，基于文件哈希增量预渲染发布"),
            ],
            "serif_cls": "serif-cjk",
            "title_size": "28.5px",
            "title_lh": "1.25",
        },
    }[lang]

    rows_html = "".join(
        f"""
        <div class="stack-row">
          <span class="stack-k mono">{k}</span>
          <span class="stack-v">{v}</span>
        </div>
        """
        for k, v in copy["rows"]
    )

    metrics_html = "".join(
        f"""
        <div class="metric-card">
          <div class="metric-tag mono">{tag}</div>
          <div class="metric-num {copy['serif_cls']}">{num}</div>
          <div class="metric-label">{label}</div>
          <div class="metric-desc">{desc}</div>
        </div>
        """
        for tag, num, label, desc in copy["metrics"]
    )

    return f"""<!doctype html>
<html><head><meta charset="utf-8">
<style>
{COMMON_CSS}
.hero-grid {{
  display: grid;
  grid-template-columns: 1.1fr 1.06fr;
  gap: 24px;
  padding: 22px 0 20px;
  align-items: stretch;
}}
.headline {{
  font-size: {copy['title_size']};
  line-height: {copy['title_lh']};
  letter-spacing: -0.025em;
  font-weight: 600;
  color: #0F282D;
  margin-bottom: 12px;
}}
.subtitle {{
  font-size: 12.4px;
  line-height: 1.58;
  color: #3B5154;
  max-width: 47ch;
}}
.ledger {{
  background: #EFECE2;
  border-top: 2px solid #0F282D;
  padding: 13px 15px 11px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}}
.ledger-hd {{
  font-size: 9.5px;
  font-weight: 700;
  letter-spacing: 0.1em;
  color: #005F50;
  margin-bottom: 8px;
  text-transform: uppercase;
}}
.stack-row {{
  display: flex;
  flex-direction: column;
  padding: 5.5px 0;
  border-top: 1px solid #D7D4C8;
}}
.stack-k {{
  font-size: 9px;
  font-weight: 700;
  letter-spacing: 0.06em;
  color: #607373;
  margin-bottom: 1.5px;
}}
.stack-v {{
  font-size: 10.3px;
  font-weight: 600;
  color: #132F35;
  line-height: 1.35;
  white-space: nowrap;
}}
.metrics {{
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 16px;
  padding-top: 14px;
  border-top: 1px solid #C8D0CA;
}}
.metric-card {{
  border-top: 2.5px solid #005F50;
  padding-top: 9px;
}}
.metric-card:first-child {{
  border-top-color: #C2462D;
}}
.metric-tag {{
  font-size: 9px;
  font-weight: 700;
  letter-spacing: 0.06em;
  color: #5C7070;
  margin-bottom: 4px;
}}
.metric-num {{
  font-size: 24px;
  font-weight: 600;
  color: #00584A;
  line-height: 1.08;
  margin-bottom: 3px;
}}
.metric-card:first-child .metric-num {{
  color: #0F282D;
}}
.metric-label {{
  font-size: 11px;
  font-weight: 700;
  color: #0F282D;
  margin-bottom: 3px;
}}
.metric-desc {{
  font-size: 10px;
  line-height: 1.42;
  color: #485E60;
}}
</style></head>
<body class="lang-{lang}">
  <div class="frame" id="capture">
    <div class="masthead mono">
      <div class="brand"><span class="seal"></span><span>{copy['kicker']}</span></div>
      <div class="masthead-right">{copy['right']}</div>
    </div>
    <div class="hero-grid">
      <div>
        <h1 class="headline {copy['serif_cls']}">{copy['title']}</h1>
        <p class="subtitle">{copy['sub']}</p>
      </div>
      <div class="ledger">
        <div class="ledger-hd mono">{copy['ledger_title']}</div>
        {rows_html}
      </div>
    </div>
    <div class="metrics">
      {metrics_html}
    </div>
  </div>
</body></html>"""


def systems_html(lang: str) -> str:
    copy = {
        "en": {
            "kicker": "03  /  WEB GRAPHICS & TRANSACTIONAL SYSTEMS",
            "right": "ANONYMIZED PRODUCTION & CONTRACT VERIFICATION",
            "left_num": "01",
            "left_title": "3D Configurator & Renderer-Independent Quote State",
            "left_stack": "Three.js · WebGL · Prerender Pipeline · GitHub Actions · Firebase Hosting",
            "left_desc": "Decoupled canonical product selections from the 3D scene graph so quote drafts stay accurate even when WebGL is unavailable or context-lost.",
            "boxes": [
                ("3D VIEWPORT", "Three.js Materials & Logo UV"),
                ("CANONICAL STORE", "Model · Material · Qty · Specs"),
                ("QUOTE & CI RELEASE", "Draft Payload & Hash-Diff Upload"),
            ],
            "checks_left": [
                ("BROWSER DEGRADATION", "WebGL ON & OFF PASS", "Chromium verified: switching SKU design and quantity updates quote drafts identically without 3D context."),
                ("RELEASE RELIABILITY", "19 / 20 GREEN · 93s MEDIAN", "Automated prerender + SHA file-hash diffing to Firebase Hosting (as of Dec 14, 2026; excludes queue wait)."),
            ],
            "right_num": "02",
            "right_title": "Verified Transactional & AI Business Contracts",
            "contracts": [
                ("Server-Authoritative Repricing", "Next.js · TypeScript · React", "6 / 6 PASS", "Ignores stale cart price (900 → catalog 1,200 × 2 = 2,400); blocks empty cart, missing SKU, or unverified user."),
                ("Atomic B2B Bulk Inquiry", "Node.js · PostgreSQL · SMTP", "3 / 3 PASS", "Shared inquiry ID across receipt & staff alert; rolls back DB transaction when mail gateway rejects delivery."),
                ("Multilingual Auto Lead Pipeline", "Next.js · next-intl · Prisma · Zod", "SCHEMA GUARD", "Localized intake validated via Zod before Prisma persistence, paired with operator quote-tracking console."),
                ("Human-Gated AI Sales Workspace", "TypeScript · PostgreSQL · LLM API", "HUMAN REVIEW", "Unifies prospect discovery, site extraction, fit scoring, and revision prompts while locking outbound send to staff."),
            ],
        },
        "ja": {
            "kicker": "03  /  3D Web グラフィックスと業務トランザクション設計",
            "right": "匿名化案件の設計判断とローカル契約テスト",
            "left_num": "01",
            "left_title": "3D 製品カスタムと描画非依存の見積設計",
            "left_stack": "Three.js · WebGL · 事前レンダリング · GitHub Actions · Firebase Hosting",
            "left_desc": "3D 描画と選択状態のストアを分離。WebGL が無効・非対応の端末でも仕様変更が正確に見積依頼へ反映される設計としました。",
            "boxes": [
                ("3D 描画層", "Three.js 素材<br>ロゴ配置"),
                ("正規化状態ストア", "形状・素材<br>数量・仕様"),
                ("見積・差分配信", "下書き出力<br>ハッシュ転送"),
            ],
            "checks_left": [
                ("ブラウザ縮退検証", "WebGL 有効 / 無効 合格", "Chromium で両方検証し、3D 描画の有無にかかわらず形状・数量の変更が見積下書きに反映されることを確認。"),
                ("自動デプロイ実績", "19 / 20 成功 · 中央値 93秒", "事前描画とファイルハッシュ差分転送を自動化（2026年12月14日時点、待機時間除く）。手作業の転送漏れを防止。"),
            ],
            "right_num": "02",
            "right_title": "業務システムの境界防御と検証結果",
            "contracts": [
                ("サーバー側での単価再取得・決済計算", "Next.js · TypeScript · React", "6 / 6 合格", "カートの旧単価(900)を無視し最新単価(1,200×2=2,400)で計算。空カート・未ログイン・未認証での保存を遮断。"),
                ("法人卸売の一括見積とロールバック", "Node.js · PostgreSQL · SMTP", "3 / 3 合格", "受付画面と通知メールで番号を統一。メール送信拒否時はDBをロールバックし、不正メール時はAPI呼び出しを抑止。"),
                ("多言語の自動車購入支援・査定受付", "Next.js · next-intl · Prisma · Zod", "型・入力検証", "next-intl で多言語化し、購入条件を Zod で検証後 Prisma に保存。管理画面で見積提示と確認状況を一元追跡。"),
                ("担当者承認つきの AI 営業支援ツール", "TypeScript · PostgreSQL · LLM API", "有人承認制御", "見込み客検索・サイト要約・適合度評価・修正指示を統合し、最終確認と送信判断は必ず担当者が行う構成。"),
            ],
        },
        "zh": {
            "kicker": "03  /  3D 交互定制与交易型业务系统契约",
            "right": "匿名商业项目架构解耦与边界验证",
            "left_num": "01",
            "left_title": "3D 产品定制器与渲染无关的询价状态架构",
            "left_stack": "Three.js · WebGL · 静态预渲染 · GitHub Actions · Firebase Hosting",
            "left_desc": "将规范化的商品配置状态与 Three.js 3D 渲染管线彻底解耦；即便客户端禁用 WebGL 或上下文丢失，询价草稿依然精准同步。",
            "boxes": [
                ("3D 渲染视图", "Three.js 材质<br>Logo 自由拖拽"),
                ("独立配置状态源", "款式 · 材质<br>数量 · 规格"),
                ("询价与增量发布", "直读配置参数<br>文件哈希上传"),
            ],
            "checks_left": [
                ("WebGL 降级实测", "开启 / 关闭双模式通过", "在 Chromium 中分别开启与禁用 WebGL，切换款式和修改数量后，询价草稿均一致更新，无渲染阻塞。"),
                ("哈希增量部署流水线", "19 / 20 成功 · 中位 93 秒", "自动预渲染并按文件哈希增量上传 Firebase（截至 2026-12-14 主分支近 20 次推送，不含排队），消除漏传错传。"),
            ],
            "right_num": "02",
            "right_title": "核心业务接口的防御式契约验证",
            "contracts": [
                ("服务端权威重核价与订单守卫", "Next.js · TypeScript · React", "6 / 6 通过", "忽略购物车旧单价(900)，按目录现价(1,200×2=2,400)重算；空车、商品缺失、未登录或未验证账号均零写入。"),
                ("B2B 批量询价与邮件失败回滚", "Node.js · PostgreSQL · SMTP", "3 / 3 通过", "客户回执与内部通知共用询价单号；邮件服务拒收时回滚数据库事务，邮箱格式非法时不触发下游调用。"),
                ("多语言汽车服务与强类型询盘管线", "Next.js · next-intl · Prisma · Zod", "强类型校验", "next-intl 构建多语言路由，Zod 校验购车需求后经 Prisma 落库，运营后台统一跟踪报价与确认进度。"),
                ("保留人工审批权的 AI 销售工作台", "TypeScript · PostgreSQL · LLM API", "人工闭环审核", "整合潜客检索、站点资料提取、匹配评分与定向改写草拟，将最终发送决策严格保留给销售人员。"),
            ],
        },
    }[lang]

    b0, b1, b2 = copy["boxes"]
    checks_html = "".join(
        f"""
        <div class="evidence-box">
          <div class="ev-top mono"><span>{k}</span><span class="badge">{badge}</span></div>
          <p>{desc}</p>
        </div>
        """
        for k, badge, desc in copy["checks_left"]
    )

    contracts_html = "".join(
        f"""
        <div class="contract-item">
          <div class="c-head">
            <div>
              <div class="c-title">{title}</div>
              <div class="c-stack mono">{stack}</div>
            </div>
            <span class="c-pill mono">{pill}</span>
          </div>
          <p class="c-desc">{desc}</p>
        </div>
        """
        for title, stack, pill, desc in copy["contracts"]
    )

    return f"""<!doctype html>
<html><head><meta charset="utf-8">
<style>
{COMMON_CSS}
.cols {{
  display: grid;
  grid-template-columns: 1.02fr 1.12fr;
  gap: 24px;
  padding-top: 16px;
}}
.panel-hd {{
  display: flex;
  align-items: baseline;
  gap: 8px;
  margin-bottom: 5px;
}}
.num {{
  color: #C2462D;
  font-size: 12px;
  font-weight: 700;
}}
.panel-title {{
  font-size: 15.2px;
  font-weight: 700;
  color: #0F282D;
  line-height: 1.28;
}}
.stack-line {{
  font-size: 10px;
  color: #005F50;
  font-weight: 700;
  margin-bottom: 8px;
}}
.lead {{
  font-size: 11.2px;
  line-height: 1.5;
  color: #3B5154;
  margin-bottom: 12px;
}}
.arch-diagram {{
  background: #EFECE2;
  border: 1px solid #D3D0C4;
  padding: 11px 10px;
  display: grid;
  grid-template-columns: 1fr 18px 1.08fr 18px 1fr;
  align-items: center;
  margin-bottom: 12px;
}}
.node {{
  background: #FBF9F4;
  border: 1px solid #BFC8C2;
  padding: 8px 7px;
  text-align: center;
}}
.node.core {{
  background: #00584A;
  border-color: #00584A;
  color: #FFFFFF;
}}
.node-k {{
  font-size: 8.5px;
  font-weight: 700;
  letter-spacing: 0.05em;
  margin-bottom: 3px;
  color: #556B6B;
}}
.node.core .node-k {{
  color: #CBE5DF;
}}
.node-v {{
  font-size: 9.5px;
  font-weight: 600;
  line-height: 1.32;
}}
.arrow {{
  text-align: center;
  font-size: 12px;
  color: #00584A;
  font-weight: 700;
}}
.evidence-box {{
  border-top: 1.5px solid #005F50;
  background: #F1EFE7;
  padding: 8.5px 11px;
  margin-bottom: 9px;
}}
.ev-top {{
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 9.5px;
  font-weight: 700;
  color: #496061;
  margin-bottom: 4px;
}}
.badge {{
  color: #00584A;
  background: #DCEAE5;
  padding: 1.5px 6px;
}}
.evidence-box p {{
  font-size: 10.4px;
  line-height: 1.44;
  color: #1F393E;
}}
.right-col {{
  border-left: 1px solid #CFD5CF;
  padding-left: 22px;
}}
.contract-item {{
  padding: 8.5px 0;
  border-bottom: 1px solid #DCD9CE;
}}
.contract-item:last-child {{
  border-bottom: none;
  padding-bottom: 0;
}}
.c-head {{
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 8px;
  margin-bottom: 3px;
}}
.c-title {{
  font-size: 12.2px;
  font-weight: 700;
  color: #0F282D;
}}
.c-stack {{
  font-size: 9.5px;
  color: #5A6F70;
}}
.c-pill {{
  font-size: 9px;
  font-weight: 700;
  color: #00584A;
  border: 1px solid #8AB3A9;
  background: #E8F1EE;
  padding: 2px 6px;
  white-space: nowrap;
}}
.c-desc {{
  font-size: 10.4px;
  line-height: 1.43;
  color: #3B5154;
}}
</style></head>
<body class="lang-{lang}">
  <div class="frame" id="capture">
    <div class="masthead mono">
      <div class="brand"><span class="seal"></span><span>{copy['kicker']}</span></div>
      <div class="masthead-right">{copy['right']}</div>
    </div>
    <div class="cols">
      <div>
        <div class="panel-hd">
          <span class="num mono">{copy['left_num']}</span>
          <h2 class="panel-title">{copy['left_title']}</h2>
        </div>
        <div class="stack-line mono">{copy['left_stack']}</div>
        <p class="lead">{copy['left_desc']}</p>
        <div class="arch-diagram">
          <div class="node">
            <div class="node-k mono">{b0[0]}</div>
            <div class="node-v">{b0[1]}</div>
          </div>
          <div class="arrow mono">⇄</div>
          <div class="node core">
            <div class="node-k mono">{b1[0]}</div>
            <div class="node-v">{b1[1]}</div>
          </div>
          <div class="arrow mono">→</div>
          <div class="node">
            <div class="node-k mono">{b2[0]}</div>
            <div class="node-v">{b2[1]}</div>
          </div>
        </div>
        {checks_html}
      </div>
      <div class="right-col">
        <div class="panel-hd" style="margin-bottom:8px">
          <span class="num mono">{copy['right_num']}</span>
          <h2 class="panel-title">{copy['right_title']}</h2>
        </div>
        {contracts_html}
      </div>
    </div>
  </div>
</body></html>"""


def ai_tooling_html(lang: str, bm_src: str, wl_src: str) -> str:
    copy = {
        "en": {
            "kicker": "04  /  OPEN-SOURCE AI AGENT INFRASTRUCTURE & VERIFICATION",
            "right": "PUBLIC REPOSITORIES · REPRODUCIBLE SUITES",
            "c1_tag": "CODEX PLUGIN · PYTHON + JS",
            "c1_title": "Branch Map · Live Multi-Route Reasoning Canvas",
            "c1_pill": "HTTP 304 · SNAPSHOT GUARD",
            "c1_desc": "Maintains evolving solution branches, evidence scope, and convergence criteria while brainstorming with Codex. Unchanged polls return 304; invalid edges reject cleanly without corrupting the last valid PNG snapshot.",
            "c2_tag": "CLAUDE CODE & CODEX HOOK",
            "c2_title": "Whiplash · Deterministic Agent Completion Gate",
            "c2_pill": "43 TESTS · ACTIONS CI",
            "c2_desc": "Removes premature 'Should I continue?' stops from long-horizon coding tasks. Enforces checklist & test verification before turn exit, while isolating passive skill descriptions so unrelated sessions are never hijacked.",
        },
        "ja": {
            "kicker": "04  /  公開ソースで見る AI エージェント制御・開発ツール",
            "right": "PUBLIC REPOSITORIES · ローカル＆CIで再現可能",
            "c1_tag": "CODEX プラグイン · PYTHON + JS",
            "c1_title": "Branch Map · 議論の分岐を保つライブプレビュー",
            "c1_pill": "HTTP 304 応答 · 破損防止",
            "c1_desc": "AI との検討ルート・根拠・保留理由を1枚の図で継続更新。未変更時は HTTP 304 を返し、不正な接続エラー時も直前の正常なスナップショットを保護します。",
            "c2_tag": "CLAUDE CODE & CODEX フック",
            "c2_title": "Whiplash · AI の途中終了を防ぐ完了検証フック",
            "c2_pill": "43 テスト合格 · CI 自動実行",
            "c2_desc": "計画と検証コマンドが通るまでエージェントの勝手な終了をブロック。ツール説明の自動表示と実呼び出しを区別し、無関係なセッションへの誤介入を防ぎます。",
        },
        "zh": {
            "kicker": "04  /  开源 AI Agent 基础设施与确定性验收护栏",
            "right": "公开源码仓库 · 支持本地与 CI 完整复跑",
            "c1_tag": "CODEX 插件 · PYTHON + JS",
            "c1_title": "Branch Map · 多路线推演与跨分支合流实时画布",
            "c1_pill": "HTTP 304 缓存 · 快照隔离",
            "c1_desc": "在头脑风暴中持续追踪路线分叉、新证据影响范围与合流条件。内容未变返回 304；遇到非法连线时拒绝渲染并保留上一版有效快照。",
            "c2_tag": "CLAUDE CODE & CODEX 钩子",
            "c2_title": "Whiplash · 接管 Coding Agent 停止判定的验收引擎",
            "c2_pill": "43 项测试通过 · CI 绿标",
            "c2_desc": "消除长任务中途停下追问“要继续吗”的痛点：仅当计划完成且验证命令通过才放行结束，并通过会话归属回归测试防止误拦无关会话。",
        },
    }[lang]

    return f"""<!doctype html>
<html><head><meta charset="utf-8">
<style>
{COMMON_CSS}
.diptych {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 22px;
  padding-top: 15px;
}}
.card {{
  display: flex;
  flex-direction: column;
}}
.card-top {{
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 4px;
}}
.tag {{
  font-size: 9px;
  font-weight: 700;
  color: #5A6F70;
  letter-spacing: 0.05em;
}}
.pill {{
  font-size: 8.8px;
  font-weight: 700;
  color: #00584A;
  background: #DCEAE5;
  padding: 2px 6px;
}}
.title {{
  font-size: 14.5px;
  font-weight: 700;
  color: #0F282D;
  margin-bottom: 6px;
}}
.shot-wrap {{
  background: #EAE7DC;
  border: 1px solid #CFCBC0;
  padding: 8px;
  margin-bottom: 8px;
  height: 205px;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
}}
.shot-wrap img {{
  max-width: 100%;
  max-height: 100%;
  object-fit: contain;
  display: block;
}}
.desc {{
  font-size: 10.6px;
  line-height: 1.48;
  color: #3B5154;
}}
</style></head>
<body class="lang-{lang}">
  <div class="frame" id="capture">
    <div class="masthead mono">
      <div class="brand"><span class="seal"></span><span>{copy['kicker']}</span></div>
      <div class="masthead-right">{copy['right']}</div>
    </div>
    <div class="diptych">
      <div class="card">
        <div class="card-top mono"><span class="tag">{copy['c1_tag']}</span><span class="pill">{copy['c1_pill']}</span></div>
        <h2 class="title">{copy['c1_title']}</h2>
        <div class="shot-wrap"><img src="{bm_src}" alt="Branch Map"></div>
        <p class="desc">{copy['c1_desc']}</p>
      </div>
      <div class="card">
        <div class="card-top mono"><span class="tag">{copy['c2_tag']}</span><span class="pill">{copy['c2_pill']}</span></div>
        <h2 class="title">{copy['c2_title']}</h2>
        <div class="shot-wrap"><img src="{wl_src}" alt="Whiplash"></div>
        <p class="desc">{copy['c2_desc']}</p>
      </div>
    </div>
  </div>
</body></html>"""


def main() -> None:
    bm_src = b64_img(PORTFOLIO_DIR / "branch-map.png")
    wl_src = b64_img(PORTFOLIO_DIR / "whiplash.png")

    jobs: list[tuple[Path, str]] = []
    for lang in ("en", "ja", "zh"):
        jobs.append((PORTFOLIO_DIR / f"hero-{lang}.png", hero_html(lang)))
        jobs.append((PORTFOLIO_DIR / f"systems-{lang}.png", systems_html(lang)))
        jobs.append((PORTFOLIO_DIR / f"ai-tooling-{lang}.png", ai_tooling_html(lang, bm_src, wl_src)))

    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        context = browser.new_context(viewport={"width": 900, "height": 900}, device_scale_factor=2)
        page = context.new_page()
        for out_path, html in jobs:
            page.set_content(html, wait_until="load")
            el = page.locator("#capture")
            el.screenshot(path=str(out_path))
            print(f"Rendered {out_path.relative_to(ROOT)}")
        browser.close()


if __name__ == "__main__":
    main()
