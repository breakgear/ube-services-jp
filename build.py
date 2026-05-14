"""Generate index.html from _parsed.json + _translations.py."""
import json, sys, html
from _translations import CV, WS, TO, TYPE_MAP, SECTOR_MAP, duration_jp

with open('_parsed.json', encoding='utf-8') as f:
    data = json.load(f)

# Icon by sector/category — emoji fallback
CV_ICONS = {
    'Agriculture': '🌱', 'Food & Beverage': '🍽', 'Financial Services': '💳',
    'Technology': '🛰', 'Manufacturing & Engineering': '⚙', 'Transportation': '🚍',
    'Education': '🎓', 'Environmental Services': '🌳', 'Social Enterprise': '🤝',
    'Healthcare': '🏥', 'Architecture': '🏛', 'Digital Media': '🎬',
    'E-commerce': '🛒', 'Enterprise Solution': '💼', 'Enterprise Solutions': '💼',
    'Government-linked': '🏛', 'Human Resources': '👥', 'ICT & Media': '📡',
    'Lifestyle & Entertainment': '🎉', 'Media & Entertainment': '🎬',
    'Sustainability': '♻', 'Travel & Hospitality': '✈',
}
WS_ICONS = {
    'Artisan Sauce Making': '🥢', 'Basic Bicycle Maintenance': '🔧',
    'Bike Cruise': '🚴', 'Coffee Appreciation': '☕',
    'DIY Chocolate Bar Making': '🍫', 'Food Donation Drive': '🤲',
    'GoodWorks': '🎨', 'Grow Your Own Mushrooms': '🍄',
    'Ice Cream Making': '🍦', 'Perfume Making': '🌸',
    'Soya Sauce Appreciation': '🍶', 'Upcycling Workshop': '♻',
}
TO_ICONS = {
    'Art Science Musuem': '🎨', 'Changi Airport: The Jewel Connection': '✈',
    'Chinatown': '🏮', 'Kampong Gelam': '🕌', 'Little India': '🪔',
    'Marina Barrage Sustainability Gallery': '💧', 'Maritime Gallery Guided Tour': '⚓',
    'Monetary Authority of Singapore (MAS)': '🏦',
    'National University of Singapore': '🎓', 'One-north': '🌐',
    'Peranakan Museum': '🌺', 'Singapore City Gallery @ URA': '🏙',
    'Singapore Discovery Center - Permanent': '🇸🇬',
    'Singapore Street Food & Night Tour': '🌃', 'Smart Nation Guided Tour': '💡',
    'Tribe Tours': '🤝',
}

def esc(s):
    return html.escape(s or '', quote=False)

def render_card(entry, jp, sec_key):
    """Render one program card."""
    name_jp = jp['name_jp']
    name_en = entry['name']
    about_jp = jp.get('about_jp', '')
    kpis = jp.get('kpis_jp', [])

    # Icon
    if sec_key == 'company_visit':
        icon = CV_ICONS.get(entry.get('sector', ''), '🏢')
    elif sec_key == 'workshop':
        icon = WS_ICONS.get(entry['name'], '🛠')
    else:
        icon = TO_ICONS.get(entry['name'], '📍')

    # Tags
    tags = []
    if sec_key == 'company_visit':
        if entry.get('type'):
            tags.append(('type', TYPE_MAP.get(entry['type'], entry['type'])))
        if entry.get('sector'):
            tags.append(('sector', SECTOR_MAP.get(entry['sector'], entry['sector'])))
        if jp.get('tech_jp'):
            tags.append(('tech', jp['tech_jp']))
    dur = duration_jp(entry.get('duration', ''))
    if dur:
        tags.append(('duration', f'所要時間 {dur}'))

    tag_html = '\n'.join(
        f'        <span class="tag tag-{kind}">{esc(val)}</span>'
        for kind, val in tags
    )

    kpi_html = '\n'.join(
        f'''        <li>
          <strong>{esc(k.get("title", ""))}</strong>
          <span>{esc(k.get("desc", ""))}</span>
        </li>'''
        for k in kpis
    )

    return f'''      <article class="program-card" id="p{entry['page']}">
        <div class="program-icon">{icon}</div>
        <div class="program-body">
          <h3 class="program-name">{esc(name_jp)}</h3>
          <p class="program-name-en">{esc(name_en)}</p>
          <div class="program-tags">
{tag_html}
          </div>
          <p class="program-about">{esc(about_jp)}</p>
          <p class="program-kpi-label">学べる3つのポイント</p>
          <ul class="program-kpis">
{kpi_html}
          </ul>
        </div>
      </article>'''


def render_section(title_jp, title_en, eyebrow, entries, jp_dict, sec_key, anchor):
    cards = []
    for e in entries:
        jp = jp_dict.get(e['page'])
        if not jp:
            print(f'WARN: no translation for page {e["page"]}', file=sys.stderr)
            continue
        cards.append(render_card(e, jp, sec_key))
    return f'''  <section id="{anchor}" class="programs-section">
    <div class="section-head">
      <span class="eyebrow">{eyebrow}</span>
      <h2>{title_jp}<br><span class="title-en">{title_en}</span></h2>
      <div class="divider"></div>
      <p class="section-count"><span class="num">{len(cards)}</span>件のプログラム</p>
    </div>
    <div class="program-grid">
{chr(10).join(cards)}
    </div>
  </section>'''


# Build sections
section_cv = render_section(
    '企業訪問', 'Company Visits',
    'COMPANY VISITS', data['company_visit'], CV, 'company_visit', 'company-visits'
)
section_ws = render_section(
    'ハンズオン・ワークショップ', 'Hands-on Workshops',
    'HANDS-ON WORKSHOPS', data['workshop'], WS, 'workshop', 'workshops'
)
section_to = render_section(
    'ガイド付きツアー', 'Guided Walks & Tours',
    'GUIDED WALKS & TOURS', data['tour'], TO, 'tour', 'tours'
)

total = len(data['company_visit']) + len(data['workshop']) + len(data['tour'])

# Quick index (program list with anchors) for nav
def index_links(entries, jp_dict):
    items = []
    for e in entries:
        jp = jp_dict.get(e['page'])
        if not jp: continue
        items.append(f'<a href="#p{e["page"]}">{esc(jp["name_jp"].split("（")[0])}</a>')
    return items

cv_links = index_links(data['company_visit'], CV)
ws_links = index_links(data['workshop'], WS)
to_links = index_links(data['tour'], TO)


HTML = f'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>UBE Services Deck 2025 — シンガポール体験プログラム カタログ</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@300;400;500;700;900&family=Outfit:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<style>
  :root {{
    --navy-deep: #0A1F3D;
    --navy: #133862;
    --navy-mid: #1E4E85;
    --blue: #4FA9D8;
    --blue-light: #E8F4FB;
    --blue-soft: #F2F8FC;
    --cream: #FAFAF7;
    --text: #1F2937;
    --text-mid: #4B5563;
    --text-muted: #6B7280;
    --line: #E5E7EB;
    --accent: #FFB547;
    --tag-bg: #F3F4F6;
  }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html {{ scroll-behavior: smooth; scroll-padding-top: 64px; }}
  body {{
    font-family: 'Noto Sans JP', sans-serif;
    color: var(--text);
    background: var(--cream);
    line-height: 1.75;
    font-weight: 400;
    -webkit-font-smoothing: antialiased;
  }}
  .num {{ font-family: 'Outfit', sans-serif; font-feature-settings: 'tnum'; }}

  /* ===== Navigation ===== */
  nav {{
    position: fixed; top: 0; left: 0; right: 0; z-index: 100;
    background: rgba(255,255,255,0.92);
    backdrop-filter: blur(16px); -webkit-backdrop-filter: blur(16px);
    border-bottom: 1px solid var(--line);
    padding: 14px 32px;
    display: flex; justify-content: space-between; align-items: center;
  }}
  .logo {{ display: flex; align-items: center; gap: 10px; font-weight: 700; color: var(--navy); font-size: 16px; }}
  .logo-mark {{
    width: 36px; height: 36px; border-radius: 10px;
    background: var(--navy); color: white;
    display: flex; align-items: center; justify-content: center;
    font-weight: 800; font-size: 14px;
    font-family: 'Outfit', sans-serif;
    letter-spacing: 0.05em;
  }}
  nav .menu {{ display: flex; gap: 24px; font-size: 13px; }}
  nav .menu a {{ color: var(--text-mid); text-decoration: none; transition: color 0.2s; font-weight: 500; }}
  nav .menu a:hover {{ color: var(--blue); }}
  @media (max-width: 768px) {{ nav .menu {{ display: none; }} }}

  /* ===== Sections ===== */
  section {{
    padding: 100px 32px;
    max-width: 1280px;
    margin: 0 auto;
  }}
  @media (max-width: 768px) {{ section {{ padding: 64px 20px; }} }}

  .eyebrow {{
    font-size: 12px; font-weight: 600;
    color: var(--blue);
    letter-spacing: 0.25em; text-transform: uppercase;
    margin-bottom: 16px;
    display: inline-block;
  }}
  h2 {{
    font-size: clamp(32px, 5vw, 52px);
    font-weight: 900;
    color: var(--navy-deep);
    line-height: 1.15;
    letter-spacing: -0.02em;
    margin-bottom: 20px;
  }}
  h2 .title-en {{
    font-family: 'Outfit', sans-serif;
    font-size: 0.55em;
    color: var(--blue);
    font-weight: 600;
    letter-spacing: 0.02em;
  }}
  .lead {{
    font-size: 18px; color: var(--text-mid);
    max-width: 720px; line-height: 1.85;
  }}
  .divider {{
    width: 48px; height: 4px; background: var(--blue);
    margin: 24px 0 28px; border-radius: 2px;
  }}

  /* ===== Hero ===== */
  .hero {{
    min-height: 95vh;
    background: linear-gradient(135deg, var(--navy-deep) 0%, var(--navy-mid) 100%);
    color: white;
    display: flex; align-items: center;
    padding: 120px 32px 80px;
    position: relative;
    overflow: hidden;
    max-width: none;
  }}
  .hero::before {{
    content: ''; position: absolute;
    top: -150px; right: -150px;
    width: 600px; height: 600px;
    border-radius: 50%;
    background: radial-gradient(circle, rgba(79,169,216,0.25), transparent 70%);
  }}
  .hero::after {{
    content: ''; position: absolute;
    bottom: -200px; left: -100px;
    width: 500px; height: 500px;
    border-radius: 50%;
    background: radial-gradient(circle, rgba(255,181,71,0.15), transparent 70%);
  }}
  .hero-content {{
    max-width: 1280px; margin: 0 auto; width: 100%;
    position: relative; z-index: 1;
  }}
  .hero-eyebrow {{
    font-family: 'Outfit', sans-serif;
    font-size: 14px; letter-spacing: 0.3em; text-transform: uppercase;
    color: var(--blue); font-weight: 600;
    margin-bottom: 24px;
  }}
  .hero h1 {{
    font-size: clamp(40px, 6.5vw, 72px);
    font-weight: 900;
    letter-spacing: -0.03em;
    line-height: 1.1;
    margin-bottom: 24px;
    max-width: 900px;
  }}
  .hero h1 .hl {{ color: var(--blue); }}
  .hero .tagline {{
    font-size: clamp(17px, 2vw, 22px);
    color: rgba(255,255,255,0.85);
    margin-bottom: 48px;
    max-width: 700px;
    line-height: 1.7;
  }}
  .hero-stats {{
    display: grid; grid-template-columns: repeat(4, 1fr);
    gap: 32px;
    margin-top: 24px;
    padding-top: 40px;
    border-top: 1px solid rgba(255,255,255,0.15);
    max-width: 800px;
  }}
  @media (max-width: 700px) {{
    .hero-stats {{ grid-template-columns: repeat(2, 1fr); gap: 24px; }}
  }}
  .stat-num {{
    font-family: 'Outfit', sans-serif;
    font-size: clamp(36px, 5vw, 56px);
    font-weight: 900;
    color: var(--blue);
    line-height: 1;
    margin-bottom: 6px;
  }}
  .stat-label {{
    font-size: 13px;
    color: rgba(255,255,255,0.7);
    letter-spacing: 0.05em;
  }}

  /* ===== Intro ===== */
  .intro {{
    background: white;
  }}
  .intro-grid {{
    display: grid; grid-template-columns: 1.2fr 1fr; gap: 60px; align-items: center;
  }}
  @media (max-width: 900px) {{ .intro-grid {{ grid-template-columns: 1fr; gap: 32px; }} }}
  .intro-cards {{
    display: grid; grid-template-columns: 1fr 1fr; gap: 16px;
  }}
  .mini-card {{
    background: var(--blue-soft);
    border-radius: 12px;
    padding: 20px;
    text-align: center;
  }}
  .mini-card .ico {{ font-size: 28px; margin-bottom: 8px; }}
  .mini-card .num {{ font-size: 28px; font-weight: 800; color: var(--navy); }}
  .mini-card .lbl {{ font-size: 12px; color: var(--text-mid); margin-top: 4px; }}

  /* ===== Section Head ===== */
  .section-head {{
    margin-bottom: 48px;
    max-width: 920px;
  }}
  .section-count {{
    color: var(--text-muted);
    font-size: 14px;
    margin-top: 8px;
  }}
  .section-count .num {{ font-size: 18px; font-weight: 700; color: var(--navy); }}

  /* ===== Program Card ===== */
  .program-grid {{
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 20px;
  }}
  @media (max-width: 900px) {{ .program-grid {{ grid-template-columns: 1fr; }} }}

  .program-card {{
    background: white;
    border: 1px solid var(--line);
    border-radius: 16px;
    padding: 28px;
    display: flex;
    gap: 20px;
    transition: transform 0.25s, box-shadow 0.25s, border-color 0.25s;
  }}
  .program-card:hover {{
    transform: translateY(-3px);
    box-shadow: 0 12px 32px rgba(15,42,77,0.06);
    border-color: var(--blue);
  }}
  .program-icon {{
    flex-shrink: 0;
    width: 56px; height: 56px;
    border-radius: 14px;
    background: var(--blue-light);
    display: flex; align-items: center; justify-content: center;
    font-size: 28px;
  }}
  .program-body {{ flex: 1; min-width: 0; }}
  .program-name {{
    font-size: 19px;
    font-weight: 700;
    color: var(--navy-deep);
    line-height: 1.4;
    margin-bottom: 4px;
  }}
  .program-name-en {{
    font-family: 'Outfit', sans-serif;
    font-size: 13px;
    color: var(--text-muted);
    margin-bottom: 14px;
    font-weight: 500;
  }}
  .program-tags {{
    display: flex; flex-wrap: wrap; gap: 6px;
    margin-bottom: 16px;
  }}
  .tag {{
    font-size: 11px;
    padding: 4px 10px;
    border-radius: 20px;
    background: var(--tag-bg);
    color: var(--text-mid);
    font-weight: 500;
    line-height: 1.5;
  }}
  .tag-type {{ background: #FEF3E2; color: #B45309; }}
  .tag-sector {{ background: var(--blue-light); color: var(--navy); }}
  .tag-tech {{ background: #F0F4FF; color: #4338CA; }}
  .tag-duration {{ background: #ECFDF5; color: #047857; }}
  .program-about {{
    font-size: 14px;
    color: var(--text-mid);
    line-height: 1.85;
    margin-bottom: 18px;
  }}
  .program-kpi-label {{
    font-size: 11px;
    font-weight: 600;
    color: var(--blue);
    letter-spacing: 0.15em;
    text-transform: uppercase;
    margin-bottom: 10px;
  }}
  .program-kpis {{
    list-style: none;
    display: flex; flex-direction: column; gap: 10px;
  }}
  .program-kpis li {{
    font-size: 13px;
    line-height: 1.75;
    padding-left: 18px;
    position: relative;
    color: var(--text-mid);
  }}
  .program-kpis li::before {{
    content: '✓';
    position: absolute; left: 0; top: 0;
    color: var(--blue); font-weight: 700;
  }}
  .program-kpis strong {{
    color: var(--navy);
    font-weight: 700;
    margin-right: 6px;
  }}

  /* ===== Footer ===== */
  footer {{
    background: var(--navy-deep);
    color: white;
    padding: 80px 32px 40px;
    margin-top: 60px;
  }}
  .footer-inner {{
    max-width: 1280px;
    margin: 0 auto;
  }}
  .footer-eyebrow {{
    font-family: 'Outfit', sans-serif;
    font-size: 13px; letter-spacing: 0.3em; text-transform: uppercase;
    color: var(--blue); margin-bottom: 20px;
  }}
  footer h3 {{
    font-size: clamp(28px, 4vw, 40px);
    font-weight: 900;
    color: white;
    margin-bottom: 32px;
    line-height: 1.2;
  }}
  .contact-grid {{
    display: grid; grid-template-columns: repeat(3, 1fr); gap: 24px;
    margin-bottom: 60px;
  }}
  @media (max-width: 700px) {{ .contact-grid {{ grid-template-columns: 1fr; }} }}
  .contact-item {{
    color: rgba(255,255,255,0.7);
  }}
  .contact-item .label {{
    font-size: 11px; letter-spacing: 0.2em; text-transform: uppercase;
    color: var(--blue); margin-bottom: 8px;
  }}
  .contact-item .value {{
    font-size: 17px; color: white; font-weight: 500;
  }}
  .copyright {{
    border-top: 1px solid rgba(255,255,255,0.12);
    padding-top: 24px;
    font-size: 13px;
    color: rgba(255,255,255,0.5);
    display: flex; justify-content: space-between; flex-wrap: wrap; gap: 12px;
  }}
</style>
</head>
<body>

<nav>
  <div class="logo">
    <div class="logo-mark">UBE</div>
    Services Deck 2025
  </div>
  <div class="menu">
    <a href="#company-visits">企業訪問</a>
    <a href="#workshops">ワークショップ</a>
    <a href="#tours">ガイドツアー</a>
    <a href="#contact">お問い合わせ</a>
  </div>
</nav>

<!-- ========== HERO ========== -->
<section class="hero">
  <div class="hero-content">
    <div class="hero-eyebrow">Plug &amp; Play Programmes · 2025</div>
    <h1>シンガポールの<br><span class="hl">体験プログラム</span>カタログ</h1>
    <p class="tagline">企業訪問・ハンズオンワークショップ・ガイド付きツアー。<br>
      シンガポールの最先端ビジネスとカルチャーに<br class="hide-sm">直接触れる<span class="num">{total}</span>の体験プログラム。</p>
    <div class="hero-stats">
      <div>
        <div class="stat-num">{len(data['company_visit'])}</div>
        <div class="stat-label">企業訪問</div>
      </div>
      <div>
        <div class="stat-num">{len(data['workshop'])}</div>
        <div class="stat-label">ワークショップ</div>
      </div>
      <div>
        <div class="stat-num">{len(data['tour'])}</div>
        <div class="stat-label">ガイドツアー</div>
      </div>
      <div>
        <div class="stat-num">{total}</div>
        <div class="stat-label">合計プログラム</div>
      </div>
    </div>
  </div>
</section>

<!-- ========== INTRO ========== -->
<section class="intro">
  <div class="intro-grid">
    <div>
      <span class="eyebrow">About the Catalogue</span>
      <h2>シンガポールを<br>「教科書」にする体験</h2>
      <div class="divider"></div>
      <p class="lead">
        UBE Services Deckは、シンガポール現地の企業・施設・コミュニティで実施できる、
        テーラーメイド型の学習プログラム集です。<br><br>
        中小企業から多国籍企業のR&Dセンター、社会的企業、教育機関、文化施設まで、
        参加者の関心領域に合わせて自由に組み合わせ可能。
        企業研修・教育旅行・視察ミッション・CSR活動など、目的別にカスタマイズできます。
      </p>
    </div>
    <div class="intro-cards">
      <div class="mini-card">
        <div class="ico">🏢</div>
        <div class="num">{len(data['company_visit'])}</div>
        <div class="lbl">企業・施設訪問</div>
      </div>
      <div class="mini-card">
        <div class="ico">🛠</div>
        <div class="num">{len(data['workshop'])}</div>
        <div class="lbl">ハンズオン体験</div>
      </div>
      <div class="mini-card">
        <div class="ico">🚶</div>
        <div class="num">{len(data['tour'])}</div>
        <div class="lbl">ガイド付きツアー</div>
      </div>
      <div class="mini-card">
        <div class="ico">🌐</div>
        <div class="num">EN/<br>日本語</div>
        <div class="lbl">対応言語</div>
      </div>
    </div>
  </div>
</section>

<!-- ========== COMPANY VISITS ========== -->
{section_cv}

<!-- ========== WORKSHOPS ========== -->
{section_ws}

<!-- ========== TOURS ========== -->
{section_to}

<!-- ========== FOOTER / CONTACT ========== -->
<footer id="contact">
  <div class="footer-inner">
    <div class="footer-eyebrow">Get in touch</div>
    <h3>シンガポールでの<br>ビジネス体験プログラムを始めましょう</h3>
    <div class="contact-grid">
      <div class="contact-item">
        <div class="label">Email</div>
        <div class="value">Info@ubesg.com</div>
      </div>
      <div class="contact-item">
        <div class="label">Phone</div>
        <div class="value">+65 8686 1854</div>
      </div>
      <div class="contact-item">
        <div class="label">Web</div>
        <div class="value">www.ubesg.com</div>
      </div>
    </div>
    <div class="copyright">
      <div>© 2025 UBE Singapore · Programme details subject to change</div>
      <div>本資料は UBE Services Deck 2025（英文オリジナル）を日本語化したものです</div>
    </div>
  </div>
</footer>

</body>
</html>'''

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(HTML)

print(f'Wrote index.html ({len(HTML):,} bytes)')
print(f'  Total programs: {total}')
print(f'  CV: {len(data["company_visit"])}, WS: {len(data["workshop"])}, TO: {len(data["tour"])}')
