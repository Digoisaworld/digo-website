from pathlib import Path
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from xml.sax.saxutils import escape

root = Path(os.environ["PROJECT_DIR"])
app = root / "src/App.tsx"
s = app.read_text(encoding="utf-8")

marker = '        <section className="container section" id="roadmap"'
if 'id="vision"' not in s:
    pos = s.find(marker)
    if pos < 0:
        raise SystemExit("Roadmap section marker not found; refusing to alter the page.")
    vision = """        <section className="container section vision-section" id="vision" aria-labelledby="vision-title">
          <div className="vision-heading"><div><SectionLabel index="05">Beyond the token</SectionLabel><h2 className="section-title" id="vision-title">Build useful things.<br /><span>Keep moving.</span></h2></div><a className="button button-outline" href="whitepaper/digo-whitepaper.pdf" target="_blank" rel="noreferrer">Read the DIGO whitepaper <ExternalLink size={15} /></a></div>
          <p className="section-intro vision-intro">DIGO is not intended to be only a token or a game. Our long-term ambition is to build applications, intelligent systems and digital services that help people, businesses and communities solve practical problems. We want to stay in the field, keep learning, and demonstrate the capability of the DIGO software team through real products and transparent progress.</p>
          <div className="vision-grid">
            <article className="vision-card"><span>01 · Proposed</span><h3>DIGO Digital Asset Exchange</h3><p>A future exchange concept focused on clear market information and a safer, understandable user experience. Any launch depends on legal, security, technical and partner readiness.</p></article>
            <article className="vision-card"><span>02 · Planned</span><h3>Anpardaz Super App</h3><p>A connected digital-services platform bringing useful tools, services and intelligent workflows into one experience.</p></article>
            <article className="vision-card"><span>03 · In development direction</span><h3>Applied AI & intelligent agents</h3><p>AI assistants, task-oriented agents and automation that can help people and organisations learn, create and work more effectively.</p></article>
            <article className="vision-card"><span>04 · Ongoing</span><h3>DIGO Play & community</h3><p>More game experiences, challenges and community activities, with reward rules communicated clearly before implementation.</p></article>
            <article className="vision-card"><span>05 · Exploratory</span><h3>Developer & creator tools</h3><p>APIs, practical utilities and automation tools that help builders turn ideas into useful digital products.</p></article>
            <article className="vision-card"><span>06 · Exploratory</span><h3>Digital solutions for real needs</h3><p>We intend to explore education technology, smart service platforms, payment experiences and tools for businesses and communities.</p></article>
          </div>
          <div className="vision-commitment"><span className="eyebrow">Community · transparency · long-term work</span><h3>To everyone who holds DIGO: thank you for being part of the journey.</h3><p>We respect the trust of our community and intend to stand beside it through consistent work, useful releases and honest updates. We do not promise profits or financial returns. We will distinguish what is live today from what is planned, proposed or still being researched.</p><p>The initial supply reference is 100,000,000,000 DIGO. A token-burn programme is an intended part of our long-term supply-management direction; no amount or schedule is being represented as approved or completed. Any future burn must be announced and verifiable on-chain. The mint authority has not been revoked, so the supply must not be described as permanently fixed.</p></div>
          <div className="vision-dates"><article><strong>30 Nov 2026 – 30 May 2027</strong><span>Telegram airdrop campaign availability window. Participation, eligibility and rewards remain subject to campaign rules; availability does not guarantee a payout.</span></article><article><strong>From 30 Apr 2027</strong><span>Planned start of outreach and applications to CoinGecko, wallets and potential exchanges. Third parties make independent decisions; no listing or approval is guaranteed.</span></article><article><strong>July 2027 · target</strong><span>Target to evaluate possible conversion of eligible game points into usable DIGO tokens. Points are not tokens today; conversion is not guaranteed and depends on final published rules and eligibility.</span></article></div>
          <p className="vision-disclaimer">Roadmap dates are targets and may change. Follow the official X account <a href="https://x.com/DigoAicoin" target="_blank" rel="noreferrer">@DigoAicoin</a> for material announcements.</p>
        </section>

"""
    s = s[:pos] + vision + s[pos:]

# Add Vision to the primary navigation and footer without changing existing routes.
s = s.replace("    ['Roadmap', '#roadmap'],", "    ['Vision', '#vision'],\n    ['Roadmap', '#roadmap'],", 1)
s = s.replace('<a href="#roadmap">Roadmap</a><a href="#faq">FAQ</a>', '<a href="#vision">Vision</a><a href="#roadmap">Roadmap</a><a href="#faq">FAQ</a>', 1)
app.write_text(s, encoding="utf-8")

css = root / "src/styles/index.css"
css_text = css.read_text(encoding="utf-8")
if ".vision-section{" not in css_text:
    css_text += """
/* DIGO vision and whitepaper section */
.vision-heading{display:flex;align-items:flex-end;justify-content:space-between;gap:24px;margin-bottom:22px}
.vision-intro{max-width:900px;margin:0 0 28px;line-height:1.8}
.vision-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.vision-card{padding:22px;border:1px solid rgba(255,255,255,.1);border-radius:16px;background:rgba(255,255,255,.025);min-height:190px}
.vision-card>span{font-size:.72rem;letter-spacing:.08em;text-transform:uppercase;color:var(--lime,#c9ff56)}
.vision-card h3{margin:14px 0 9px;font-size:1.12rem}
.vision-card p,.vision-commitment p,.vision-dates span{color:var(--muted,#a9b0a7);line-height:1.75;font-size:.92rem}
.vision-commitment{margin-top:18px;padding:clamp(22px,3vw,34px);border:1px solid rgba(201,255,86,.25);border-radius:18px;background:linear-gradient(135deg,rgba(201,255,86,.07),rgba(255,255,255,.018))}
.vision-commitment h3{font-size:clamp(1.25rem,2vw,1.8rem);margin:12px 0}
.vision-dates{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-top:16px}
.vision-dates article{padding:18px;border-radius:14px;background:rgba(255,255,255,.035);display:flex;flex-direction:column;gap:9px}
.vision-dates strong{font-size:.95rem;color:var(--lime,#c9ff56)}
.vision-disclaimer{margin-top:18px;color:var(--muted,#a9b0a7);font-size:.85rem}
.vision-disclaimer a{color:var(--lime,#c9ff56)}
@media(max-width:850px){.vision-grid{grid-template-columns:repeat(2,minmax(0,1fr))}.vision-dates{grid-template-columns:1fr}}
@media(max-width:600px){.vision-heading{align-items:flex-start;flex-direction:column}.vision-grid{grid-template-columns:1fr}.vision-card{min-height:0}}
"""
    css.write_text(css_text, encoding="utf-8")


# DIGO Exchange and proprietary Network roadmap section
if 'id="exchange-network"' not in s:
    marker = '        <section className="container section" id="roadmap"'
    pos = s.find(marker)
    if pos < 0: raise SystemExit("Roadmap marker not found; refusing to alter the page.")
    launch = """        <section className="container section exchange-network-section" id="exchange-network" aria-labelledby="exchange-network-title">
          <div className="launch-kicker">THE NEXT CHAPTER OF DIGO · COMING SOON</div>
          <div className="launch-heading"><div><SectionLabel index="06">What we are building next</SectionLabel><h2 className="section-title" id="exchange-network-title">DIGO Exchange &amp;<br /><span>DIGO Network</span></h2></div><span className="launch-status">IN DEVELOPMENT ROADMAP</span></div>
          <p dir="rtl" className="section-intro launch-intro">صرافی و شبکه اختصاصی بلاکچین DIGO در راه‌اند. دو مسیر توسعه بلندمدت برای گسترش زیرساخت و محصولات اکوسیستم DIGO. تاریخ‌ها اهداف برنامه‌ریزی هستند و به آمادگی فنی، امنیتی، حقوقی و عملیاتی وابسته‌اند.</p>
          <div className="launch-grid">
            <article className="launch-card"><span className="launch-eyebrow">01 · PLANNED PRODUCT</span><h3 dir="rtl">صرافی DIGO در حال راه‌اندازی</h3><p className="launch-english">DIGO Exchange — Coming Soon</p>
              <p dir="rtl">توسعه صرافی اختصاصی DIGO با تمرکز بر تجربه کاربری شفاف، ابزارهای معاملاتی قابل فهم و امنیت. عرضه عمومی پس از تکمیل الزامات حقوقی، امنیتی، فنی و عملیاتی دنبال خواهد شد.</p>
              <div className="launch-date"><span>هدف برنامه‌ریزی‌شده راه‌اندازی</span><strong>آوریل ۲۰۲۷</strong><small>حدود چهار ماه پس از این به‌روزرسانی</small></div>
              <div className="demo-downloads" id="exchange-demo"><span className="demo-label">نسخه نمایشی اپلیکیشن صرافی</span><div className="demo-buttons">
                <button className="button button-lime" type="button" disabled aria-disabled="true">دانلود نسخه Android · به‌زودی</button>
                <button className="button button-outline" type="button" disabled aria-disabled="true">نسخه iPhone / iOS · به‌زودی</button>
              </div><small>فایل‌های رسمی پس از آماده‌سازی و بررسی امنیتی در همین بخش قرار می‌گیرند.</small></div>
            </article>
            <article className="launch-card"><span className="launch-eyebrow">02 · LONG-TERM INFRASTRUCTURE</span><h3 dir="rtl">شبکه Digo</h3><p className="launch-english">DIGO Network — Coming Soon</p>
              <p dir="rtl">برنامه توسعه زیرساخت بلاکچین اختصاصی DIGO برای پشتیبانی از محصولات، ابزارهای توسعه‌دهندگان و خدمات دیجیتال اکوسیستم. معماری، مدل اجماع، اقتصاد شبکه و الزامات امنیتی پیش از عرضه طراحی و ارزیابی خواهند شد.</p>
              <div className="launch-date"><span>هدف برنامه‌ریزی‌شده</span><strong>سه‌ماهه چهارم ۲۰۲۷</strong><small>هدف اولیه: تا پایان سال ۲۰۲۷</small></div>
              <div className="network-points"><span>معماری و طراحی پروتکل</span><span>ابزارهای توسعه‌دهندگان</span><span>ارزیابی امنیت و آمادگی شبکه</span></div>
            </article>
          </div>
          <p dir="rtl" className="launch-disclaimer">وضعیت هر دو محصول «برنامه‌ریزی‌شده» است؛ این صفحه به معنی فعال بودن صرافی یا راه‌اندازی شبکه اختصاصی نیست. زمان‌بندی‌ها ممکن است با توجه به بررسی‌های فنی، امنیتی، حقوقی و منابع پروژه تغییر کنند. هیچ فهرست‌شدن یا بازده مالی تضمین نمی‌شود.</p>
        </section>

"""
    s = s[:pos] + launch + s[pos:]
    s = s.replace("    ['Vision', '#vision'],", "    ['Vision', '#vision'],\n    ['Exchange & Network', '#exchange-network'],", 1)
    s = s.replace('<a href="#vision">Vision</a><a href="#roadmap">Roadmap</a>', '<a href="#vision">Vision</a><a href="#exchange-network">Exchange &amp; Network</a><a href="#roadmap">Roadmap</a>', 1)
    app.write_text(s, encoding="utf-8")

# Keep the existing roadmap cards consistent with the new milestone section.
roadmap_file = root / "src/data/token.ts"
roadmap_text = roadmap_file.read_text(encoding="utf-8")
if "DIGO Exchange launch target" not in roadmap_text:
    roadmap_marker = "] as const"
    roadmap_pos = roadmap_text.find(roadmap_marker, roadmap_text.find("export const roadmap"))
    if roadmap_pos < 0:
        raise SystemExit("Roadmap data terminator not found; refusing to alter token data.")
    milestones = """  ,
  {
    phase: '04',
    title: 'DIGO Exchange launch target',
    text: 'April 2027 is the planned target for a DIGO exchange product. Launch depends on legal, security, technical and operational readiness; this is not a guarantee.',
    state: 'planned',
  },
  {
    phase: '05',
    title: 'DIGO Network target',
    text: 'Target by 31 December 2027 for an initial proprietary DIGO blockchain network, subject to protocol design, testing, independent security assessment and readiness.',
    state: 'planned',
  },
"""
    roadmap_text = roadmap_text[:roadmap_pos] + milestones + roadmap_text[roadmap_pos:]
    roadmap_file.write_text(roadmap_text, encoding="utf-8")

css_text = css.read_text(encoding="utf-8")
if ".exchange-network-section{" not in css_text:
    css_text += """
/* DIGO Exchange and proprietary network roadmap */
.exchange-network-section{position:relative;overflow:hidden}
.launch-kicker{display:inline-flex;padding:8px 13px;border:1px solid rgba(201,255,86,.3);border-radius:999px;color:var(--lime,#c9ff56);font-size:.72rem;letter-spacing:.13em;margin-bottom:20px}
.launch-heading{display:flex;align-items:flex-end;justify-content:space-between;gap:20px}
.launch-status{font-size:.7rem;letter-spacing:.1em;color:var(--lime,#c9ff56);border:1px solid rgba(201,255,86,.25);padding:9px 12px;border-radius:999px}
.launch-intro{max-width:920px;line-height:1.9}
.launch-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px;margin-top:30px}
.launch-card{position:relative;padding:clamp(22px,3vw,34px);border:1px solid rgba(255,255,255,.12);border-radius:22px;background:linear-gradient(145deg,rgba(255,255,255,.055),rgba(255,255,255,.015));overflow:hidden}
.launch-card:before{content:"";position:absolute;inset:0 auto 0 0;width:3px;background:var(--lime,#c9ff56)}
.launch-eyebrow,.demo-label{color:var(--lime,#c9ff56);font-size:.72rem;letter-spacing:.1em}
.launch-card h3{font-size:clamp(1.35rem,2.4vw,2rem);margin:18px 0 5px}
.launch-english{color:var(--lime,#c9ff56);font-weight:600;margin:0 0 18px}
.launch-card>p:not(.launch-english){line-height:1.85;color:var(--muted,#a9b0a7)}
.launch-date{display:flex;flex-direction:column;gap:5px;margin:24px 0;padding:16px;border-radius:14px;background:rgba(201,255,86,.07);border:1px solid rgba(201,255,86,.18)}
.launch-date span,.launch-date small{font-size:.78rem;color:var(--muted,#a9b0a7)}
.launch-date strong{font-size:1.3rem;color:var(--lime,#c9ff56)}
.demo-downloads{display:flex;flex-direction:column;gap:12px;margin-top:20px}
.demo-buttons{display:flex;flex-wrap:wrap;gap:10px}
.demo-buttons button:disabled{opacity:.62;cursor:not-allowed;filter:saturate(.6)}
.demo-downloads>small{font-size:.75rem;color:var(--muted,#a9b0a7);line-height:1.6}
.network-points{display:grid;gap:9px;margin-top:18px}
.network-points span{padding:10px 12px;border-radius:10px;background:rgba(255,255,255,.035);font-size:.86rem}
.network-points span:before{content:"↗";color:var(--lime,#c9ff56);margin-right:9px}
.launch-disclaimer{margin-top:20px;font-size:.82rem;line-height:1.8;color:var(--muted,#a9b0a7)}
@media(max-width:760px){.launch-heading{align-items:flex-start;flex-direction:column}.launch-grid{grid-template-columns:1fr}.demo-buttons{flex-direction:column}.demo-buttons button{width:100%}}
"""
    css.write_text(css_text, encoding="utf-8")


# Generate the downloadable whitepaper PDF.
out = root / "public/whitepaper/digo-whitepaper.pdf"
out.parent.mkdir(parents=True, exist_ok=True)
doc = SimpleDocTemplate(str(out), pagesize=A4, rightMargin=19*mm, leftMargin=19*mm, topMargin=18*mm, bottomMargin=17*mm, title="DIGO Project Whitepaper and Roadmap", author="DIGO Project")
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="DIGOtitle", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=26, leading=31, textColor=colors.HexColor("#17231a"), spaceAfter=8))
styles.add(ParagraphStyle(name="DIGOsub", parent=styles["Normal"], fontSize=9, leading=14, textColor=colors.HexColor("#647064"), spaceAfter=17))
styles.add(ParagraphStyle(name="DIGOhead", parent=styles["Heading2"], fontSize=14, leading=18, textColor=colors.HexColor("#243b2b"), spaceBefore=13, spaceAfter=6))
styles.add(ParagraphStyle(name="DIGObody", parent=styles["BodyText"], fontSize=9.2, leading=14, spaceAfter=7))
story = [Paragraph("DIGO", styles["DIGOtitle"]), Paragraph("PROJECT WHITEPAPER &amp; ROADMAP · VERSION 1.2 · 11 DECEMBER 2026<br/>Solana Mainnet Beta · Official updates: X @DigoAicoin", styles["DIGOsub"])]
chapters = [
("1. Executive summary", "DIGO is a community-led digital asset and a broader technology-building initiative on Solana. The token is one part of the ecosystem, not the whole project. Our purpose is to keep learning, building, testing and releasing useful products. This document describes intentions and targets, not guaranteed outcomes."),
("2. Vision and mission", "We are building toward an evolving ecosystem across artificial intelligence, digital services, interactive entertainment and accessible technology. We aim to turn promising ideas into practical applications, communicate progress honestly, and distinguish live products from prototypes and plans. We are at the beginning; our ambition is to demonstrate the capability of the DIGO software team through consistent delivery."),
("3. Product and technology directions", "<b>DIGO Digital Asset Exchange (proposed):</b> A possible exchange experience focused on clear market information and understandable user journeys. Any launch depends on applicable law, licensing, security reviews, technical readiness and suitable partners.<br/><br/><b>Anpardaz Super App (planned):</b> A unified digital-services environment combining useful services, productivity tools and intelligent workflows.<br/><br/><b>AI systems and agents:</b> AI assistants, task-oriented agents and workflow automation for learning, creating, organising and helping people and organisations work more effectively.<br/><br/><b>DIGO Play:</b> More levels, game modes, seasonal challenges and community missions, with transparent reward mechanics.<br/><br/><b>Developer and creator tools:</b> APIs, automation utilities and tools that help builders turn ideas into working products.<br/><br/><b>Digital solutions:</b> We intend to explore education technology, smart service platforms, payment experiences and tools for businesses and communities. These are research directions, not promises that every concept will launch."),
("4. Community and airdrop", "<b>Telegram airdrop availability:</b> The campaign is planned to be available from <b>30 November 2026 through 30 May 2027</b>. Availability does not guarantee eligibility or a reward. Campaign rules, anti-abuse checks, limits and applicable restrictions apply."),
("5. Game points", "The current target is <b>July 2027</b> to evaluate and potentially convert eligible DIGO game points into usable DIGO tokens. Points are not tokens today, are not transferable token balances and do not guarantee an allocation. Any conversion depends on final public rules, eligibility, anti-cheat checks, technical readiness, token availability and applicable requirements. The methodology will be published before implementation."),
("6. Supply, burns and community trust", "The initial token supply is <b>100,000,000,000 DIGO</b> with 8 decimals. A token-burn programme is part of our intended long-term supply-management direction. Any burn must be verifiable on-chain and publicly announced; the amount, schedule and conditions will be disclosed only after formal approval. A planned burn must never be confused with a completed burn. The mint authority has not been revoked; therefore the supply must not be described as permanently fixed.<br/><br/>Every person who chooses to hold DIGO becomes part of the wider project community. We value that trust and intend to earn it through disciplined work, transparent communication and useful products. We cannot promise financial returns, but we can commit to treating the community with respect and sharing material progress honestly."),
("7. Listings and discoverability", "Starting <b>30 April 2027</b>, the project plans to begin applications and outreach for market-data platforms such as CoinGecko, additional wallet visibility and potential exchange opportunities. These are application and outreach targets only. Each third party independently decides whether to review, accept, integrate or list an asset. No approval, listing, liquidity or trading volume is guaranteed."),
("8. DIGO Exchange and proprietary DIGO Network", "<b>DIGO Exchange — planned target: April 2027.</b> The project intends to work toward launching a DIGO-branded exchange product approximately four months after this document date. This target depends on legal and regulatory assessment, licensing where required, security review, custody and operational controls, liquidity arrangements, technical testing and partner readiness. It is not a guarantee of launch, and the website does not represent that an exchange is currently operating.<br/><br/><b>DIGO Network — long-term target: by 31 December 2027.</b> The project intends to investigate and develop a proprietary blockchain network for the DIGO ecosystem. Protocol architecture, consensus, validator design, token economics, interoperability, security model and migration implications remain to be designed and independently assessed. This is a development objective, not a live network or finalized technical specification. The existing DIGO token remains on Solana Mainnet Beta unless and until any separately announced, technically verified migration is completed with clear user safeguards."),
("9. Roadmap", "<b>30 November 2026:</b> Publish project direction and maintain the website, Android game and community campaign.<br/><br/><b>30 November 2026 – 30 May 2027:</b> Airdrop availability window; improve game and community experiences; research AI and digital-service products.<br/><br/><b>From 30 April 2027:</b> Begin CoinGecko applications/outreach, wallet visibility requests and exchange listing outreach where appropriate.<br/><br/><b>July 2027 (planned target):</b> Evaluate possible conversion of eligible game points under rules published in advance.<br/><br/><b>April 2027 (planned target):</b> Target launch window for the DIGO Exchange demo and exchange product, subject to legal, security, technical and operational readiness.<br/><br/><b>By 31 December 2027 (long-term target):</b> Target to complete the initial launch of the proprietary DIGO blockchain network, subject to protocol design, independent security assessment, testing and operational readiness.<br/><br/><b>2027 and beyond:</b> Continue developing AI systems, Anpardaz Super App capabilities, digital-asset tools, games, developer utilities and new technology experiments. Dates are targets and may change."),
("10. Communications and transparency", "Important announcements, product releases, campaign rule changes and material roadmap updates will be published through the official X account <b>@DigoAicoin</b>. We will distinguish live features, prototypes, applications submitted and future plans. Beware of impersonators and never share wallet seed phrases or private keys."),
("11. Important notice", "This document is informational as of 11 December 2026. It is not investment, financial, legal, tax or trading advice, nor an offer or solicitation to buy or sell any asset. Digital assets are volatile and may result in partial or total loss. No profit, token value, liquidity, exchange listing, wallet integration, airdrop reward, burn amount or future product is guaranteed. Roadmap items may be delayed, changed or cancelled. Participation and any points conversion are subject to separate final terms and applicable laws.")
]
for title, body in chapters:
    story.extend([Paragraph(escape(title), styles["DIGOhead"]), Paragraph(body, styles["DIGObody"])])
story.extend([Spacer(1, 8), Paragraph("<b>DIGO — Build useful things. Keep moving. Stay transparent.</b>", styles["DIGObody"])])
def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#7b857b"))
    canvas.drawString(19*mm, 9*mm, "DIGO Project Whitepaper · Version 1.2")
    canvas.drawRightString(A4[0]-19*mm, 9*mm, f"Page {doc.page}")
    canvas.restoreState()
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("DIGO Exchange/Network section inserted and Whitepaper v1.2 generated.")
