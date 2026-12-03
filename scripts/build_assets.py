"""Generate the portfolio's public CV and social cover from public copy."""
import argparse
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, KeepTogether

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument('--cover-only', action='store_true', help='Regenerate the social cover without changing the CV')
parser.add_argument('--font-dir', type=Path, default=Path('/System/Library/Fonts/Supplemental'))
args = parser.parse_args()
font_dir = args.font_dir
OUT = ROOT / 'assets'
OUT.mkdir(exist_ok=True)
BLUE = '#2446e8'
INK = '#17243a'
MUTED = '#526079'

def font(size, bold=False):
    return ImageFont.truetype(str(font_dir / ('Arial Bold.ttf' if bold else 'Arial.ttf')), size)

# Dark blueprint sharing cover; keep the downloadable CV on white for printing.
BLUE, INK, MUTED = '#b9a2d8', '#f1eff5', '#aaa5b3'
def cover_font(size, bold=False):
    face = ImageFont.truetype(str(OUT / 'JetBrainsMono.ttf'), size)
    face.set_variation_by_axes([700 if bold else 400])
    return face

image = Image.new('RGB', (1200, 630), '#101014')
d = ImageDraw.Draw(image)
for x in range(0,1200,40):
    d.line((x,0,x,630), fill='#1b1821')
for y in range(0,630,40):
    d.line((0,y,1200,y), fill='#1b1821')
d.rectangle((0, 0, 16, 630), fill=BLUE)
logo = Image.open(OUT / 'logo-preview.png').convert('RGBA')
logo.thumbnail((84, 84), Image.Resampling.LANCZOS)
image.paste(logo, (54, 39), logo)
d.text((140, 70), 'EVGENII PANICHEV', font=cover_font(18, True), fill=INK)
d.text((62, 166), 'Full-Stack &', font=cover_font(58, True), fill=INK)
d.text((62, 248), 'AI Engineering', font=cover_font(58, True), fill=BLUE)
d.text((66, 354), 'Products. Developer tools. Reliable systems.', font=cover_font(20), fill=MUTED)
d.line((66, 423, 740, 423), fill='#51405f', width=2)
d.text((66, 454), 'TypeScript  /  Node.js  /  React  /  PostgreSQL', font=cover_font(18), fill=INK)
d.text((66, 548), 'SELECTED WORK & CV', font=cover_font(17, True), fill=BLUE)
d.text((66, 578), 'microwavedev.github.io', font=cover_font(14), fill=MUTED)
# A code-native architecture motif matching the site's explanatory sketches.
for y, title, sub, active in [(150, 'Web applications', 'React / Vue', False), (280, 'APIs & services', 'TypeScript / Node.js', True), (410, 'AI & data', 'LLMs / PostgreSQL', False)]:
    if y != 150:
        d.line((979, y-44, 979, y), fill='#806497', width=3)
    d.rounded_rectangle((815, y, 1143, y+87), radius=0, fill=BLUE if active else '#19171f', outline=BLUE if active else '#675475', width=2)
    d.text((839, y+16), title, font=cover_font(18, True), fill='#101014' if active else INK)
    d.text((839, y+49), sub, font=cover_font(14), fill='#302638' if active else MUTED)
image.save(OUT / 'social-preview.png', optimize=True)

if args.cover_only:
    raise SystemExit(0)

BLUE, INK, MUTED = '#2446e8', '#17243a', '#526079'

pdfmetrics.registerFont(TTFont('Portfolio', str(font_dir / 'Arial.ttf')))
pdfmetrics.registerFont(TTFont('PortfolioBold', str(font_dir / 'Arial Bold.ttf')))
pdfmetrics.registerFontFamily('Portfolio', normal='Portfolio', bold='PortfolioBold', italic='Portfolio', boldItalic='PortfolioBold')
styles = {
    'name': ParagraphStyle('name', fontName='PortfolioBold', fontSize=25, leading=29, textColor=colors.HexColor(INK), spaceAfter=7),
    'title': ParagraphStyle('title', fontName='PortfolioBold', fontSize=11, leading=16, textColor=colors.HexColor(BLUE), spaceAfter=8),
    'contact': ParagraphStyle('contact', fontName='Portfolio', fontSize=9, leading=14, textColor=colors.HexColor(MUTED), spaceAfter=4),
    'section': ParagraphStyle('section', fontName='PortfolioBold', fontSize=11, leading=15, textColor=colors.HexColor(BLUE), spaceBefore=12, spaceAfter=5),
    'role': ParagraphStyle('role', fontName='PortfolioBold', fontSize=10.4, leading=15, textColor=colors.HexColor(INK), spaceBefore=8, spaceAfter=3),
    'meta': ParagraphStyle('meta', fontName='Portfolio', fontSize=8.7, leading=13, textColor=colors.HexColor(MUTED), spaceAfter=7),
    'body': ParagraphStyle('body', fontName='Portfolio', fontSize=9.6, leading=14.5, textColor=colors.HexColor(INK), spaceAfter=4),
    'bullet': ParagraphStyle('bullet', fontName='Portfolio', fontSize=9.4, leading=14, textColor=colors.HexColor(INK), leftIndent=11, firstLineIndent=-9, spaceAfter=3),
}
story = []
def p(text, kind='body'):
    story.append(Paragraph(text, styles[kind]))
def bullet(text):
    p('- '+text, 'bullet')
def role(title, meta, bullets):
    # Keep the heading attached to its metadata and first contribution.
    start = len(story)
    p(title, 'role')
    p(meta, 'meta')
    bullet(bullets[0])
    first = story[start:]
    del story[start:]
    story.append(KeepTogether(first))
    for text in bullets[1:]:
        bullet(text)

p('Evgenii Panichev', 'name')
p('Senior Full-Stack Engineer | TypeScript, Node.js &amp; AI Applications', 'title')
p('Porto, Portugal | Authorized to work in Portugal | Remote / hybrid Porto or Lisbon', 'contact')
p('<link href="mailto:microwave.developer@gmail.com">microwave.developer@gmail.com</link> | <link href="https://microwavedev.github.io/">Portfolio</link> | <link href="https://github.com/MicrowaveDev">GitHub</link> | <link href="https://www.linkedin.com/in/evgenii-panichev/">LinkedIn</link>', 'contact')
p('PROFILE', 'section')
p('Senior full-stack engineer with 10+ years building web applications, backend services and developer tools. Owns full-stack architecture and delivery; builds AI support and orchestrates coding agents across the SDLC.')
p('CORE SKILLS', 'section')
p('<b>Applications:</b> TypeScript, JavaScript, Node.js, Express, REST, GraphQL, WebSocket, SSE.<br/><b>Primary frontend:</b> Vue/Nuxt. <b>Additional frontend experience:</b> React, React Native.<br/><b>AI and data:</b> LLM APIs, RAG, PostgreSQL/pgvector, SQL, MySQL, MongoDB, Elasticsearch.<br/><b>Testing and delivery:</b> Playwright, integration/E2E testing, CI/CD (GitHub Actions), Docker, Git.<br/><b>Engineering tools:</b> Claude Code, Codex, Python CLI tooling, requirements-based verification.<br/><b>Additional:</b> Solidity, ethers, Hardhat, Foundry; Java/Spring maintenance.')
p('PROFESSIONAL EXPERIENCE', 'section')
role('Confidential startup - Senior Full-Stack Engineer', 'October 2024 - Present | Team: 5 | Scope: 13 repositories', [
    'Defined architecture for crypto inheritance and asset recovery; developed and deployed smart contracts, built a shared Vue/Nuxt core and mentored a frontend developer, taking the frontend from MVP to production readiness. MVP recorded <b>66 purchases at 1 ETH each</b>.',
    'Built shared transaction and workflow recovery spanning <b>29 user-flow scenarios</b> across multichain purchases, contract setup, editing and backup import.',
    'Built context-aware support for purchase and contract-setup workflows, connecting the current screen to a Node.js/Express RAG backend with PostgreSQL/pgvector, streaming, output validation and deterministic fallbacks.',
    'Added wallet-signature/on-chain access checks and used LLM-as-a-judge to review support conversations against source evidence. Fixed preprocessing that stripped <b>557K characters (18.3%)</b> before RAG indexing; verified the rebuilt index across <b>46 source files</b>.',
    'Optimized Nuxt startup and route preloading: reduced the startup bundle by <b>51% before gzip</b> and contract-details opening time by <b>80-86%</b> in controlled browser benchmarks.',
    'Implemented transactional cache publication using serializable isolation, row-level locking and revision checks.',
    'Formalized <link href="https://www.linkedin.com/feed/update/urn:li:activity:7528607049878884352/" color="#2446e8"><b>219 requirements and linked 964 rules to automated tests</b></link> (92.5% of detailed rules) for regression checks on changes made by coding agents. Optimized and parallelized a Playwright suite, reducing runtime by <b>around 70%</b>.',
    'Integrated Claude Code and Codex into multi-repository planning, implementation, automated testing and review. Built focused-context CLI tools and hooks with estimated input-token savings of around 80%.'
])
p('OPEN-SOURCE PROJECT', 'section')
role('GeeSome - Creator &amp; Full-Stack Developer', 'Personal project | Ongoing | <link href="https://github.com/galtproject/geesome-node" color="#2446e8">Backend</link> | <link href="https://github.com/galtproject/geesome-ui" color="#2446e8">Frontend</link> | <link href="https://github.com/galtproject/geesome-node/pull/1313" color="#2446e8">Agent API PR</link>', [
    'Independently built the TypeScript/Node.js backend and Vue frontend for IPFS media storage, blogs and social publishing, with PostgreSQL and configurable modules. Built agent-friendly APIs and Docker build/test/deployment tooling with revision-verified images.'
])
story.append(PageBreak())
p('Evgenii Panichev', 'title')
p('PROFESSIONAL EXPERIENCE - CONTINUED', 'section')
role('Confidential DeFi project - Smart Contract &amp; Full-Stack Engineer', 'May 2023 - September 2024 | Return engagement | Team: 4', [
    'Returned to the same project as in 2020-2022. Built a TypeScript service turning custom off-chain logic into transaction data, with Docker-isolated execution, stalled-run termination and resource cleanup.',
    'Improved WebSocket/RPC recovery, reducing total weekly connection-related downtime from around one hour to a few seconds.',
    'Built transaction telemetry and an operator dashboard linking signed worker reports to transaction receipts and on-chain activity.',
    'Built <b>23 system-level integration scenarios</b> and contributed to a <b>250+ test smart-contract suite</b>.',
    'Built referral and rewards workflows spanning wallet-signed participation, transaction-based points, epoch calculations and reward-allocation reports.'
])
role('Confidential DeFi protocol - Smart Contract &amp; Frontend Engineer', 'October 2022 - April 2023 | Team: 4', [
    'Built staking, reward-claiming, token-locking and governance interfaces, including a React staking and voting application for an external client.',
    'Developed and deployed staking integrations and reward-distribution contracts for a protocol with <b>$500K in staked tokens at peak</b>.'
])
role('Confidential DeFi project - Smart Contract &amp; Full-Stack Engineer', 'August 2020 - September 2022 | Team: 4 | Scope: 6 repositories', [
    'Built a shared TypeScript core used across five product frontends for wallet connections, contract interactions, transaction handling and data caching.',
    'Developed staking, vault and index contracts for products with <b>over $1M in staked tokens at peak</b>, plus Vue/TypeScript interfaces and historical-price GraphQL integrations.'
])
role('Galt Project - Full-Stack &amp; Smart Contract Engineer', 'September 2017 - July 2020 | Team: 4 | Scope: 8 repositories', [
    'Delivered a real-estate and community-governance proof of concept. Built a Node.js/TypeScript property-indexing backend and optimized MySQL spatial queries with composite indexes and identifier-first filtering.',
    'Developed an IPFS media service and ownership-gated chat. Separately maintained a React Native loyalty application; maintained GitLab CI build jobs.'
])
role('LANIT-Partner - Software Developer', 'August 2016 - August 2017', [
    'Maintained a Node.js/AngularJS billing application, built a D3.js billing dashboard and delivered customer-requested analytics changes. Worked with MongoDB and Elasticsearch and supported a Java/Spring application.'
])
p('EDUCATION &amp; LANGUAGES', 'section')
p("Bachelor's Degree in Innovation Engineering and Management<br/>Pacific National University, 2012-2016.<br/><b>English:</b> professional technical and client communication.")

def footer(canvas, doc):
    canvas.setStrokeColor(colors.HexColor('#dce2ed'))
    canvas.line(42, 37, A4[0]-42, 37)
    canvas.setFont('Portfolio', 8)
    canvas.setFillColor(colors.HexColor(MUTED))
    canvas.drawString(42, 24, 'microwavedev.github.io')
    canvas.drawRightString(A4[0]-42, 24, str(doc.page))

doc = SimpleDocTemplate(str(OUT / 'Evgenii_Panichev_CV.pdf'), pagesize=A4, rightMargin=42, leftMargin=42, topMargin=36, bottomMargin=49, title='Evgenii Panichev - Senior Full-Stack Engineer', author='Evgenii Panichev')
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print('Created public CV and social-preview.png')
