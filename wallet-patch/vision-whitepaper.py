from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from xml.sax.saxutils import escape

app = Path(__import__('os').environ['PROJECT_DIR']) / 'src/App.tsx'
s = app.read_text()
anchor_pos = s.find('timeline-panel')
if anchor_pos >= 0:
    insert_pos = s.rfind('<div', 0, anchor_pos)
else:
    disclaimer_pos = s.find('vision-disclaimer')
    insert_pos = s.rfind('<p', 0, disclaimer_pos) if disclaimer_pos >= 0 else -1
if insert_pos < 0:
    raise SystemExit('Could not locate a safe insertion point inside the Vision section; refusing to alter the page.')
insert = """<div className="supply-commitment"><span className="eyebrow">Community commitment · supply & trust</span><h3>More than a token. A community we intend to stand beside.</h3><p>The initial supply is 100 billion DIGO. We recognise that the supply is substantial, and a token-burn programme is part of our intended long-term supply-management direction. Any burn will be verifiable on-chain and announced in advance; amounts, schedule and conditions will be published only when formally approved. We will never present a planned burn as already completed.</p><p>Every person who chooses to hold DIGO becomes part of the wider project community. We value that trust and intend to earn it through consistent work, transparent updates and useful products—not promises of profit. We are organised, ambitious and at the beginning of a much larger journey. DIGO is not intended to be only a game: we want to build technology that can help people, businesses and communities solve real problems.</p><p>We will keep learning, building and releasing new applications. We hope our future work will demonstrate the capability of the DIGO software team over time.</p></div>\n          """
s = s[:insert_pos] + insert + s[insert_pos:]
app.write_text(s)

# Add a restrained visual treatment that follows the existing palette.
css = Path(__import__('os').environ['PROJECT_DIR']) / 'src/styles/index.css'
with css.open('a') as f:
    f.write("""
.supply-commitment{margin:28px 0 22px;padding:clamp(20px,3vw,32px);border:1px solid rgba(201,255,86,.28);border-radius:18px;background:linear-gradient(135deg,rgba(201,255,86,.07),rgba(255,255,255,.018));}
.supply-commitment h3{max-width:760px;margin:12px 0;font-size:clamp(1.35rem,2.4vw,2rem);line-height:1.2;letter-spacing:-.03em}
.supply-commitment p{max-width:900px;color:var(--muted,#a9b0a7);line-height:1.75;margin:10px 0}
""")

# Generate the downloadable whitepaper PDF from the approved roadmap wording.
out = Path(__import__('os').environ['PROJECT_DIR']) / 'public/whitepaper/digo-whitepaper.pdf'
out.parent.mkdir(parents=True, exist_ok=True)
doc = SimpleDocTemplate(str(out), pagesize=A4, rightMargin=20*mm, leftMargin=20*mm, topMargin=19*mm, bottomMargin=18*mm, title='DIGO Project Whitepaper & Roadmap', author='DIGO Project')
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='DTitle', parent=styles['Title'], fontName='Helvetica-Bold', fontSize=25, leading=30, textColor=colors.HexColor('#17231a'), spaceAfter=8))
styles.add(ParagraphStyle(name='DSub', parent=styles['Normal'], fontSize=9, leading=14, textColor=colors.HexColor('#647064'), spaceAfter=16))
styles.add(ParagraphStyle(name='H', parent=styles['Heading2'], fontSize=14, leading=18, textColor=colors.HexColor('#243b2b'), spaceBefore=13, spaceAfter=6))
styles.add(ParagraphStyle(name='P', parent=styles['BodyText'], fontSize=9.2, leading=14, spaceAfter=7))
styles.add(ParagraphStyle(name='Small', parent=styles['BodyText'], fontSize=8, leading=11, textColor=colors.HexColor('#555f56'), spaceAfter=5))
story = [Paragraph('DIGO', styles['DTitle']), Paragraph('PROJECT WHITEPAPER &amp; ROADMAP · VERSION 1.1 · 30 NOVEMBER 2026<br/>Solana Mainnet Beta · Official updates: X @DigoAicoin', styles['DSub'])]
sections = [
('1. Executive summary', 'DIGO is a community-led digital asset and a broader technology-building initiative on Solana. The token is one part of the ecosystem, not the whole project. Our purpose is to keep learning, building, testing and releasing useful products. We want to remain active in technology and create applications that address real needs. This document describes intentions and targets, not guaranteed outcomes.'),
('2. Vision and mission', 'We are building toward an evolving ecosystem across artificial intelligence, digital services, interactive entertainment and accessible financial technology. We aim to turn promising ideas into practical applications, communicate progress honestly, and distinguish live products from prototypes and plans. We are at the beginning; our ambition is to demonstrate the strength of the DIGO software team through consistent delivery.'),
('3. Product and technology directions', '<b>DIGO digital-asset exchange (proposed):</b> A possible exchange experience focused on clear market information and understandable user journeys. Any launch depends on technical readiness, applicable law, licensing, security reviews and suitable partners.<br/><br/><b>Anpardaz Super App (planned):</b> A unified digital-services environment combining useful services, productivity tools, accounts and intelligent workflows.<br/><br/><b>AI systems and agents:</b> AI assistants, task-oriented agents, workflow automation and applied AI for learning, creating, organising and helping people and organisations work more effectively.<br/><br/><b>DIGO Play:</b> More levels, game modes, seasonal challenges, community missions and transparent reward mechanics.<br/><br/><b>Developer and creator tools:</b> APIs, automation utilities and tools that help builders turn ideas into working products.<br/><br/><b>Digital public-good and business tools:</b> We intend to explore practical solutions for people, companies and communities, including smart payments, digital identity, education technology and accessible service platforms. These are research directions, not promises that every concept will launch.'),
('4. Community, airdrop and game points', '<b>Telegram airdrop availability:</b> The campaign is planned to be available from <b>30 November 2026 through 30 May 2027</b>. Access is through the official Telegram campaign link on the website. Availability does not guarantee eligibility or a reward. Campaign rules, anti-abuse checks, limits and applicable restrictions apply.<br/><br/><b>Game points:</b> The current target is <b>July 2027</b> to evaluate and potentially convert eligible DIGO game points into usable DIGO tokens. Points are not tokens today, are not transferable token balances and do not guarantee an allocation. Any conversion depends on final public rules, eligibility, anti-cheat checks, technical readiness, token availability and applicable requirements. The methodology will be published before implementation.'),
('5. Supply, token burns and community trust', 'The initial token supply is <b>100,000,000,000 DIGO</b> with 8 decimals. The project recognises that this is a substantial supply. A token-burn programme is part of our intended long-term supply-management direction. Any burn must be verifiable on-chain and publicly announced; the amount, schedule and conditions will be disclosed only after formal approval. A planned burn must never be confused with a completed burn. The mint authority has not been revoked; therefore the supply must not be described as permanently fixed.<br/><br/>Every person who chooses to hold DIGO becomes part of the wider project community. We value that trust and intend to earn it through disciplined work, transparent communication and useful products. We cannot promise financial returns, but we can commit to treating the community with respect and sharing material progress honestly.'),
('6. Listings and discoverability', 'Starting <b>30 April 2027</b>, the project plans to begin applications and outreach for market-data platforms such as CoinGecko, additional wallet visibility and potential exchange opportunities. These are application and outreach targets only. Each third party independently decides whether to review, accept, integrate or list an asset. No approval, listing, liquidity or trading volume is guaranteed.'),
('7. Roadmap', '<b>30 November 2026:</b> Publish project direction, maintain the website, support the Android game and open the Telegram campaign subject to its rules.<br/><br/><b>30 November 2026 – 30 May 2027:</b> Airdrop availability window; improve game and community experiences; research AI and digital-service products.<br/><br/><b>From 30 April 2027:</b> Begin CoinGecko applications/outreach, wallet visibility requests and exchange listing outreach where appropriate.<br/><br/><b>July 2027 (planned):</b> Target evaluation and possible conversion of eligible game points under rules published in advance.<br/><br/><b>2027 and beyond:</b> Continue developing AI systems, Anpardaz Super App capabilities, digital-asset tools, games, developer utilities and new technology experiments. Dates are targets and may change.'),
('8. Communications and transparency', 'Important announcements, product releases, campaign rule changes and material roadmap updates will be published through the official X account <b>@DigoAicoin</b>. Telegram is used for community participation and campaign access. We will distinguish live features, prototypes, applications submitted and future plans. Beware of impersonators and never share wallet seed phrases or private keys.'),
('9. Important notice', 'This document is informational as of 30 November 2026. It is not investment, financial, legal, tax or trading advice, nor an offer or solicitation to buy or sell any asset. Digital assets are volatile and may result in partial or total loss. No profit, token value, liquidity, exchange listing, wallet integration, airdrop reward, burn amount or future product is guaranteed. Roadmap items may be delayed, changed or cancelled. Participation and any points conversion are subject to separate final terms and applicable laws.')
]
for title, body in sections:
    story += [Paragraph(escape(title), styles['H']), Paragraph(body, styles['P'])]
story += [Spacer(1,8), Paragraph('<b>DIGO — Build useful things. Keep moving. Stay transparent.</b>', styles['P'])]
def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont('Helvetica', 8)
    canvas.setFillColor(colors.HexColor('#7b857b'))
    canvas.drawString(20*mm, 10*mm, 'DIGO Project Whitepaper · Version 1.1')
    canvas.drawRightString(A4[0]-20*mm, 10*mm, f'Page {doc.page}')
    canvas.restoreState()
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print('DIGO website vision patch and PDF whitepaper generated.')
