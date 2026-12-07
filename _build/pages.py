#!/usr/bin/env python3
"""Build the 遷居 HK2UK Property concept site: python3 _build/pages.py
Chinese (zh-Hant-HK) at /, English at /en/. Content sits side by side as L(en, zh)."""
import hashlib, html, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OFFICIAL = "https://www.hk2ukproperty.com/"
UXC = "https://ux-circles.com/professionals"
WA = "447469720107"
MOB, MOB_T = "+44 7469 720107", "+447469720107"
OFF, OFF_T = "+44 1925 748633", "+441925748633"
EMAIL = "info@hk2ukproperty.com"
YT = "https://www.youtube.com/@hk2ukproperty"
FB = "https://www.facebook.com/hk2ukproperty"


def ver():
    h = hashlib.md5()
    for p in ("assets/site.css", "assets/site.js", "assets/map.js", "assets/fonts.css"):
        fp = os.path.join(ROOT, p)
        if os.path.exists(fp):
            h.update(open(fp, "rb").read())
    return h.hexdigest()[:8]


V = ver()
LANG = "zh"


def L(en, zh):
    return zh if LANG == "zh" else en


def e(s):
    return html.escape(s, quote=True)


# ---------- icons ----------
I_WA = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.3.1-.2 0-.3 0-.5l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.1-1.2l-.4-.3Z"/></svg>'
I_TEL = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2Z"/></svg>'
I_PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="11" fill="#c8202e"/><path d="M10 8l6 4-6 4z" fill="#fff"/></svg>'
I_ARR = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
BRUSH = ('<svg class="brush" viewBox="0 0 112 40" aria-hidden="true" fill="currentColor">'
         '<path d="M2 33c22-6 50-14 78-21 9-2 18-5 26-6 3 0 4 2 1 4-12 7-34 14-52 20-6 2-6 4 1 3 12-1 26-5 38-8 2 0 3 1 1 2-14 5-32 9-46 10-9 1-12-4-3-8 14-6 34-12 46-17-26 6-56 15-86 24-4 1-6-2-4-3Z"/></svg>')
CORNERS = '<span class="vf-corners{c}" aria-hidden="true"><i></i><i></i><i></i><i></i></span>'


def corners(extra=""):
    return CORNERS.format(c=(" " + extra) if extra else "")


def pic(name, alt, sizes="(max-width:760px) 100vw, 33vw", root="", eager=False):
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (f'<img src="{root}assets/photos/{name}-800.webp" '
            f'srcset="{root}assets/photos/{name}-800.webp 800w, {root}assets/photos/{name}-1600.webp 1600w" '
            f'sizes="{sizes}" alt="{e(alt)}" {load}>')


# ---------- data ----------
TAPES = [
    ("Holly Grange", "Warrington WA5", "Bloor Homes", "5FL2LrxkGlQ", 53.3993, -2.6392),
    ("Oakwood Fields", "Warrington WA3", "Redrow", "XGB4R1bDMxI", 53.4566, -2.5479),
    ("Rothwells Farm", "Golborne WA3", "Taylor Wimpey", "NhrZdNLxS4Y", 53.4769, -2.5965),
    ("Bridgewater View", "Daresbury WA4", "Castle Green", "h-FJr9ev5gI", 53.3380, -2.6330),
    ("Sherdley Green", "St Helens WA9", "Taylor Wimpey", "FjieIyYTM8k", 53.4361, -2.7194),
    ("Standish Grange", "Wigan WN6", "Bloor Homes", "DmYxjm7qa9A", 53.5860, -2.6630),
    ("Foxcote", "Stockport SK8", "Bloor Homes", "_L_mPQS4GTY", 53.3793, -2.2090),
    ("East Hollinsfield", "Middleton M24", "Taylor Wimpey", "MK29p-T_uyE", 53.5560, -2.2120),
    ("Mill Vale", "Middleton M24", "Kellen Homes", "b2mfNZqUO30", 53.5470, -2.1840),
    ("Wistaston Brook", "Crewe CW2", "Bloor Homes", "ftrvodpkVGk", 53.0793, -2.4462),
    ("Hudson Meadows", "Congleton CW12", "Bloor Homes", "PV8hcgwFFwY", 53.1667, -2.2145),
    ("Garvey Glade", "Nottingham NG5", "Countryside", "J0sJJCDeGrI", 52.9973, -1.1444),
    ("Alvaredus", "Nottingham NG11", "Countryside", "8Alu-PWOBGg", 52.8988, -1.1739),
]
TOWNS = [("Manchester", 53.4808, -2.2426), ("Liverpool", 53.4084, -2.9916), ("Stockport", 53.4106, -2.1575),
         ("Wigan", 53.5450, -2.6325), ("Crewe", 53.0979, -2.4416), ("Sale", 53.4250, -2.3187),
         ("Altrincham", 53.3838, -2.3547), ("Bolton", 53.5769, -2.4282), ("Leeds", 53.8008, -1.5491),
         ("Warrington", 53.3900, -2.5970)]
OFFICE = (53.4798, -2.6406)
BOUNDS = [[-3.12, 52.98], [-1.42, 53.86]]


def fallback_svg():
    """Sketch of the coverage area, shown until (or if) the live map loads."""
    W, H = 800, 690
    (lo0, la0), (lo1, la1) = BOUNDS

    def xy(lat, lon):
        return round((lon - lo0) / (lo1 - lo0) * W, 1), round((la1 - lat) / (la1 - la0) * H, 1)
    s = [f'<svg class="fallback" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice" aria-hidden="true">',
         f'<rect width="{W}" height="{H}" fill="#f4f2f0"/>']
    ox, oy = xy(*OFFICE)
    for name, la, lo in TOWNS:
        x, y = xy(la, lo)
        s.append(f'<line x1="{ox}" y1="{oy}" x2="{x}" y2="{y}" stroke="#efc3ca" stroke-width="1.5" stroke-dasharray="4 5"/>')
    for name, la, lo in TOWNS:
        x, y = xy(la, lo)
        s.append(f'<circle cx="{x}" cy="{y}" r="4" fill="#141414"/><text x="{x+8}" y="{y+5}" font-family="Barlow Condensed,sans-serif" font-weight="600" font-size="17" fill="#141414">{name.upper()}</text>')
    for i, t in enumerate(TAPES, 1):
        x, y = xy(t[4], t[5])
        s.append(f'<circle cx="{x}" cy="{y}" r="7" fill="#c8202e" stroke="#fff" stroke-width="2"/>')
    s.append(f'<rect x="{ox-30}" y="{oy-34}" width="60" height="26" rx="3" fill="#141414"/><text x="{ox}" y="{oy-15}" text-anchor="middle" font-size="15" fill="#fff" font-family="Noto Sans TC,sans-serif">遷居</text>')
    s.append('</svg>')
    return "".join(s)


# ---------- shared chrome ----------
def preloads(root):
    """Preload the hero's fonts: the latin files of the display, mono and Chinese faces."""
    fp = os.path.join(ROOT, "assets", "fonts.css")
    if not os.path.exists(fp):
        return ""
    import re
    css = open(fp).read()
    want = []
    for fam in ("Barlow Condensed", "DM Mono"):
        m = re.search(r'font-family:"%s"[^}]*?url\("fonts/([^"]+)"\)[^}]*unicode-range:U\+0000' % fam, css)
        if m and m.group(1) not in want:
            want.append(m.group(1))
    want.append("noto-sans-tc-900.woff2" if LANG == "zh" else None)
    return "".join(f'<link rel="preload" href="{root}assets/fonts/{f}" as="font" type="font/woff2" crossorigin>\n' for f in want if f)


def head(title, desc, path, root):
    zh_url, en_url = "https://uxcircles.github.io/hk2ukproperty/" + path, "https://uxcircles.github.io/hk2ukproperty/en/" + path
    lang = "zh-Hant-HK" if LANG == "zh" else "en-GB"
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="noindex, nofollow">
<link rel="alternate" hreflang="zh-Hant-HK" href="{zh_url}">
<link rel="alternate" hreflang="en-GB" href="{en_url}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="https://uxcircles.github.io/hk2ukproperty/assets/photos/hero-1600.jpg">
<meta name="theme-color" content="#0d0d0d">
<link rel="icon" href="{root}assets/img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="{root}assets/img/favicon-64.png" type="image/png" sizes="64x64">
<link rel="apple-touch-icon" href="{root}assets/img/apple-touch-icon.png">
{preloads(root)}<link rel="stylesheet" href="{root}assets/fonts.css?v={V}">
<link rel="stylesheet" href="{root}assets/site.css?v={V}">
</head>
<body>
<a class="skip" href="#main">{L("Skip to content", "跳到主要內容")}</a>
'''


def concept_bar():
    """Standard UX CIRCLES concept bar (same markup and behaviour as the other concept sites)."""
    ext = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg>'
    return f'''<div class="concept-bar" role="note">
  <div class="wrap concept-inner">
    <p><span class="concept-tag">Concept</span><span class="concept-long">{L(f'Redesign concept. Not the <a href="{OFFICIAL}" target="_blank" rel="noopener">official HK2UK Property website</a>.', f'網站改版概念設計，並非 <a href="{OFFICIAL}" target="_blank" rel="noopener">遷居 HK2UK Property 官方網站</a>。')}</span></p>
    <a href="{UXC}" target="_blank" rel="noopener"><span class="concept-by">Designed by </span><strong>UX CIRCLES</strong> {ext}</a>
  </div>
</div>
'''


def logo(root):
    home = root + ("" if LANG == "zh" else "en/")
    return f'<a class="logo" href="{home}" aria-label="{L("遷居 HK2UK Property, home", "遷居 HK2UK Property 首頁")}">{BRUSH}<span class="zh" lang="zh-Hant-HK">遷居</span><span class="en" lang="en">HK 2 UK Property</span></a>'


def nav_items(home):
    return [
        (home + "#services", L("Services", "服務"), "CH 01–06"),
        (home + "#tapes", L("Tours", "片庫"), "TAPE 01–13"),
        (home + "#roadmap", L("Roadmap", "置業路線"), "SHOT 01–11"),
        (home + "#stamp-duty", L("Stamp Duty", "印花稅"), "SDLT"),
        (home + "#coverage", L("Area", "範圍"), "WA12"),
        (home + "#contact", L("Contact", "聯絡"), "WhatsApp"),
    ]


def header(root, other_href):
    home = "" if True else ""
    items = nav_items("")
    nav = "".join(f'<a href="{h}">{t}</a>' for h, t, _ in items)
    drawer = "".join(f'<a class="d" href="{h}">{t}<span>{k}</span></a>' for h, t, k in items)
    other = L("中文", "EN")
    other_lang = L('lang="zh-Hant-HK"', 'lang="en"')
    wa_txt = L("WhatsApp us", "WhatsApp 查詢")
    return f'''<header class="hdr"><div class="wrap">
{logo(root)}
<nav class="nav" aria-label="{L("Main", "主選單")}">{nav}</nav>
<div class="clock" aria-label="{L("Time in Hong Kong and the UK", "香港及英國時間")}"><span><span class="dot" aria-hidden="true"></span>HK <b data-tz="Asia/Hong_Kong">--:--</b></span><span>UK <b data-tz="Europe/London">--:--</b></span></div>
<a class="lang" href="{other_href}" {other_lang} hreflang="{L("zh-Hant-HK", "en")}">{other}</a>
<a class="btn btn-ink btn-wa" href="https://wa.me/{WA}" target="_blank" rel="noopener">{I_WA}{wa_txt}</a>
<button class="menu-btn" aria-expanded="false" aria-controls="drawer"><span></span><b class="sr">{L("Menu", "選單")}</b></button>
</div>
</header>
<div class="drawer" id="drawer">
{drawer}
<div class="row"><a class="btn btn-rec" href="https://wa.me/{WA}" target="_blank" rel="noopener">{I_WA}{wa_txt}</a><a class="btn btn-line" href="{other_href}" {other_lang}>{L("中文版", "English")}</a></div>
<p class="clockm">HK <span data-tz="Asia/Hong_Kong">--:--</span> · UK <span data-tz="Europe/London">--:--</span></p>
</div>
'''


def footer(root, other_href, privacy_href):
    return f'''<footer class="ftr"><div class="wrap">
<div class="grid">
<div>{logo(root)}
<p>HK 2 UK Property Management Ltd<br>{L("Registered in England and Wales, company no. 12978561", "英格蘭及威爾斯註冊公司，編號 12978561")}<br>{L("Registered office", "註冊地址")}: 128 City Road, London EC1V 2NX</p></div>
<div><h4>{L("Office", "辦公室")}</h4><p>First Floor, 14 The Parks<br>Newton-le-Willows WA12 0JQ</p><p><a href="tel:{MOB_T}">{MOB}</a><br><a href="tel:{OFF_T}">{OFF}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
<div><h4>{L("More", "更多")}</h4><ul>
<li><a href="{YT}" target="_blank" rel="noopener">YouTube @hk2ukproperty</a></li>
<li><a href="{FB}" target="_blank" rel="noopener">Facebook</a></li>
<li><a href="{privacy_href}">{L("Privacy notice", "私隱聲明")}</a></li>
<li><a href="{other_href}" {L('lang="zh-Hant-HK"', 'lang="en"')}>{L("中文版", "English version")}</a></li>
</ul></div>
</div>
<div class="base"><span class="concept-note">{L("Unofficial redesign concept by", "非官方改版概念，設計：")} <a href="{UXC}" target="_blank" rel="noopener">UX CIRCLES</a></span><span>{L("Photos and videos: HK2UK Property", "相片及影片：遷居 HK2UK Property")}</span></div>
</div></footer>
'''


def mbar():
    return f'''<nav class="mbar" aria-label="{L("Quick actions", "快速聯絡")}">
<a href="tel:{MOB_T}">{I_TEL}{L("Call", "致電")}</a>
<a href="https://wa.me/{WA}" target="_blank" rel="noopener">{I_WA}WhatsApp</a>
<a class="go" href="#contact">{L("Book", "預約睇樓")}</a>
</nav>
'''


def tail(root):
    return f'<script src="{root}assets/site.js?v={V}" defer></script>\n</body>\n</html>\n'


# ---------- home ----------
def home(root):
    other = ("en/" if LANG == "zh" else "../")
    privacy = "privacy.html"
    o = [head(L("HK2UK Property (遷居) | Buying, renting and letting in North West England, filmed for you in Hong Kong",
                "遷居 HK2UK Property｜英國西北買樓、租屋、放租｜一鏡到底實地睇樓"),
              L("HK2UK Property films each house in one unbroken take so Hong Kong families can see it before they fly, then helps with the offer, solicitor, survey and keys. Based near Warrington.",
                "「遷居」團隊親身到英國各區睇樓，以一鏡到底影片記錄物業實況，再協助出價、律師、驗屋至收鎖匙。以 Warrington 為中心，服務英國西北。"),
              "", root),
         concept_bar(), header(root, other), '<main id="main">']

    # HERO — the viewfinder
    o.append(f'''<section class="hero" aria-labelledby="h1">
<div class="frame vf">
<picture><source media="(max-width:760px)" srcset="{root}assets/photos/hero-800.webp"><img class="ph" src="{root}assets/photos/hero-1600.webp" alt="{L("Open-plan kitchen and dining room in a new-build show home, photographed by HK2UK Property", "新屋示範單位的開放式廚房及飯廳，遷居實地拍攝")}" fetchpriority="high" width="1600" height="900"></picture>
{corners()}
<div class="hud hud-tl" aria-hidden="true"><span class="rec">REC</span><span class="take">{L("One take", "一鏡到底")}</span></div>
<div class="hud hud-tr" aria-hidden="true"><span class="fmt">{L("No cuts", "不剪接")}</span><span data-timecode>00:06:44:00</span><span class="bat"></span></div>
<div class="hud hud-c" aria-hidden="true"></div>
<div class="hud hud-br" aria-hidden="true">CAM A<br>{L("North West England", "英格蘭西北")}</div>
<div class="copy">
<h1 id="h1">{L("Walk through the house before your flight lands", "<span class=\"nb\">未落機，</span><span class=\"nb\">已經睇過間屋</span>")}</h1>
<p class="sub">{L("We go to the house, film it in one unbroken take and send it to you, so you see the real thing from Hong Kong. Then we stay with you through the offer, the solicitor, the survey and the keys.",
                  "「遷居」團隊親身到英國各區睇樓，以一鏡到底影片記錄物業實況，讓你人在香港也如親臨現場。睇啱之後，出價、議價、律師、驗屋到收鎖匙，全程有人跟進。")}</p>
<div class="ctas"><a class="btn btn-rec" href="https://wa.me/{WA}?text={L("Hello%2C%20I%27d%20like%20to%20arrange%20a%20filmed%20viewing", "%E4%BD%A0%E5%A5%BD%EF%BC%8C%E6%88%91%E6%83%B3%E9%A0%90%E7%B4%84%E5%AF%A6%E5%9C%B0%E7%9D%87%E6%A8%93")}" target="_blank" rel="noopener">{I_WA}{L("Book a filmed viewing", "WhatsApp 預約睇樓")}</a><a class="btn btn-line" href="#tapes">{L("Watch our tours", "睇我哋拍過嘅屋")}</a></div>
</div>
</div>
<p class="facts"><span><b>800+</b> {L("families helped to buy", "個家庭經遷居購入物業")}</span><span><b>300</b> {L("families helped to rent", "個家庭經遷居租屋")}</span><span>{L("Cantonese · English", "廣東話 · English")}</span><span>{L("45 min around Warrington", "Warrington 周邊 45 分鐘車程")}</span></p>
</section>
''')

    # TAPE LOG
    cards = []
    for i, (name, where, dev, vid, la, lo) in enumerate(TAPES, 1):
        cards.append(f'''<li><a class="tape" href="https://www.youtube.com/watch?v={vid}" target="_blank" rel="noopener">
<span class="strip" aria-hidden="true"></span>
<span class="body"><span class="no"><span>TAPE {i:02d}</span><span>YouTube</span></span>
<span class="name">{name}</span><span class="where">{where}</span><span class="dev">{dev}</span>
<span class="play">{I_PLAY}{L("Watch the tour", "播放實地影片")}</span></span></a></li>''')
    o.append(f'''<section class="tapes" id="tapes" aria-labelledby="tapes-h">
<div class="wrap"><div class="head"><div>
<span class="tc">13 TAPES · YOUTUBE @HK2UKPROPERTY</span>
<h2 id="tapes-h">{L("Developments we've filmed", "我哋拍過嘅新屋苑")}</h2>
<p class="lead">{L("Each tour walks from the street, through every room, to the back garden in a single take. These are the new-build tours on our YouTube channel.",
                  "每段影片由街外行入屋，逐間房睇，一直行到後花園，中間冇剪接。以下是遷居 YouTube 頻道上的新屋實地拍攝。")}</p>
</div><span class="scrollhint" aria-hidden="true">{L("Scroll →", "向右捲動 →")}</span></div></div>
<ul class="reel" aria-label="{L("Filmed tours", "實地影片")}">{"".join(cards)}</ul>
<div class="wrap"><p class="note">{L("Past filming. Homes shown may have sold; ask on WhatsApp for what's available now.", "以上為過往拍攝片段，不代表現時仍有單位出售，最新盤源請 WhatsApp 查詢。")}</p></div>
</section>
''')

    # SERVICES
    svc = [
        ("kitchen-island", L("New build", "新建物業"),
         L("Full-service sourcing for a new home, from reservation to completion", "一站式新屋搜尋及跟進服務，協助你完成整個交易"),
         [L("Works with the major developers", "合作遍及各大發展商"),
          L("Follows your purchase from reservation to completion", "由預訂樓盤至成交，全程跟進"),
          L("A team member at your key meetings with the developer", "與發展商的會議，均有同事在場協助"),
          L("Keeps your solicitor and the exchange of contracts moving", "協助與律師溝通，跟進交換合約"),
          L("A snagging report to send to the developer", "提供執漏報告（snagging report），方便與發展商跟進"),
          L("Handover inspection, with the house explained in Cantonese", "陪同驗收新屋，以廣東話講解設備用法及保養"),
          L("Can collect your keys and hand them over when you land", "如有需要可代收樓及鎖匙，待你到埗後面交")], None, ""),
        ("lounge", L("Second-hand homes", "二手物業"),
         L("To live in or to let", "自住或收租物業均可"),
         [L("No viewing fees and no hidden extras", "無額外睇屋費及其他隱藏收費"),
          L("Market information and advice for what you need", "按你的需要提供二手市場資訊及意見"),
          L("On-site viewing, filmed in one take", "實地考察，以一鏡到底影片記錄"),
          L("Offers, negotiation and talking to the seller", "協助出價、議價及與賣方溝通"),
          L("Introductions to solicitors, surveyors and mortgage brokers", "介紹律師、測量師及按揭經紀"),
          L("With you when you collect the keys", "陪同收樓及收鎖匙")],
         L("North West, 45 min around Warrington", "英國西北 · Warrington 周邊 45 分鐘車程"), ""),
        ("bedroom", L("Finding a rental", "租屋服務"),
         L("A rented home lined up before you arrive", "到埗前，先安排好落腳的地方"),
         [L("No viewing fees and no hidden extras", "無額外睇屋費及其他隱藏收費"),
          L("Viewings filmed so you can decide from abroad", "實地考察並以影片記錄，方便你作決定"),
          L("Offers and talking to the landlord or agent", "出價及與業主、代理溝通"),
          L("Help signing the tenancy agreement", "協助簽署租約"),
          L("With you when you collect the keys from the agent", "陪同向物業代理收鎖匙"),
          L("Water, electricity, gas and Council Tax set up", "協助申請水、電、煤及市政稅（Council Tax）")],
         L("North West, 45 min around Warrington", "英國西北 · Warrington 周邊 45 分鐘車程"), ""),
        ("dining", L("Selling your UK home", "物業放售"),
         L("Anywhere in the UK, no regional limits", "服務遍及全英國，不限地區"),
         [L("Listed on Rightmove for maximum exposure", "於 Rightmove 展示物業，提高曝光"),
          L("A free market valuation before you decide", "免費市場價值分析，業主分析後才決定是否放售"),
          L("Professional photos and video", "專業物業攝影及影片"),
          L("Solicitor arranged and kept on track", "安排律師並保持緊密聯繫"),
          L("Buyer enquiries and viewings handled", "與潛在買家溝通、安排睇樓"),
          L("Transparent fees, nothing hidden", "收費公開透明，無隱藏費用")],
         None, f'<a href="#sell">{L("Why owners sell", "業主為何放售")} →</a>'),
        ("skylight", L("Letting and management", "租務管理"),
         L("For owners who would rather not deal with tenants from Hong Kong", "人在香港，不想親自處理租客"),
         [L("A one-stop service from buying to letting", "由購入到放租，一條龍服務"),
          L("Tenants found and checked, including Right to Rent and references", "尋找租客，完成 Right to Rent 及背景審查"),
          L("Inventory check and tenancy agreement", "Inventory check 及草擬租約"),
          L("Day-to-day tenant enquiries, so you aren't disturbed", "處理租客日常查詢，不需打擾業主"),
          L("Certificates and paperwork for a legal let", "確保物業合法出租，包括所需證書及文件")],
         L("Management fee: <b>9% + VAT</b> of rent achieved", "管理費：每月租金 <b>9% + VAT</b>"), ""),
        ("open-plan", L("Supported Living investment", "投資項目 · Supported Living"),
         L("Homes leased to housing providers working with the local council", "由地方政府（Local Council）策劃、認可機構管理的 Supported Living House"),
         [L("Leases of 5 to 25 years with the rent set in the contract", "5 至 25 年長租約，合約列明保證租金"),
          L("Maintenance covered for the length of the contract", "合約期內維修保養開支全包"),
          L("Utilities, Council Tax and management fees included", "水電煤、市政稅及管理費全包"),
          L("Guaranteed-rent scheme for 3–4 bed semis or larger in Manchester, Warrington, Stockport, Bolton and Wigan", "「你有屋 我包租」：3–4 房半獨立屋或以上，Manchester、Warrington、Stockport、Bolton、Wigan")],
         None, f'<p class="risk">{L("Returns and lease terms depend on the actual contract. Property values and rents can fall as well as rise; have a solicitor read the lease before you commit.", "回報及租約條款以實際合約為準。物業價值及租金可升可跌，簽約前請先由律師審閱合約。")}</p>'),
    ]
    cards = []
    for n, (photo, title, q, items, fee, extra) in enumerate(svc, 1):
        lis = "".join(f"<li>{x}</li>" for x in items)
        fee_html = f'<p class="fee">{fee}</p>' if fee else ""
        cards.append(f'''<article class="card{" invest" if n == 6 else ""}">
<div class="shot">{pic(photo, title, root=root)}{corners("sm")}<span class="ch">CH {n:02d}</span></div>
<div class="in"><h3>{title}</h3><p class="q">{q}</p><ul>{lis}</ul>{extra}{fee_html}</div></article>''')
    o.append(f'''<section class="sec" id="services" aria-labelledby="svc-h"><div class="wrap">
<div class="sec-head"><h2 id="svc-h">{L("Buying, renting, selling, letting: it starts with someone standing in the room", "買、租、賣、收租，都由實地睇一轉開始")}</h2>
<p class="lead">{L("The team are British-born Chinese who have lived in the UK for over 30 years. They follow the property market, and the families arriving from Hong Kong, every day.",
                  "團隊由在英國土生土長的 BBC（British-born Chinese）組成，在英國生活超過 30 年，每日緊貼英國樓市及港人移民情況。")}</p></div>
<div class="svc">{"".join(cards)}</div>
</div></section>
''')

    # ROADMAP — shot list
    steps = [
        (L("Set a budget and choose an area", "訂立買屋預算及地區選擇"), L("Area advice for what you need", "按你的需要提供地區意見"), True),
        (L("Narrow it down by amenities, transport, schools and surroundings", "從生活配套、交通、學校及居住環境篩選地區"), L("Local market information", "提供當地市場資訊"), True),
        (L("Find the right property and type of home", "物色心水物業及房屋類型"), L("We search and go to see it", "搜尋樓盤，親身睇樓"), True),
        (L("If you need a mortgage, get an Agreement in Principle (AIP) first", "如需按揭，先申請 AIP（Agreement in Principle）"), L("Introductions to mortgage brokers", "介紹按揭經紀"), True),
        (L("See the property's real condition in person", "實地了解物業狀況"), L("Filmed in one take, so you can see it from Hong Kong", "一鏡到底拍片，你在香港也看得到"), True),
        (L("Make a formal offer and send documents to the agent", "正式向物業代理出價及提交文件"), L("Offers and negotiation", "協助出價、議價"), True),
        (L("Once the seller accepts, apply for the mortgage", "賣方接受出價後，正式申請按揭"), L("Your mortgage broker", "由你的按揭經紀處理"), False),
        (L("Appoint a solicitor to handle the exchange of contracts", "委託律師跟進交換買賣合約"), L("Solicitor introductions and follow-up", "介紹律師，跟進進度"), True),
        (L("Arrange a surveyor to inspect the property", "安排測量師驗屋"), L("Surveyor quotes for the survey you need", "按需要提供測量師報價"), True),
        (L("Buy buildings insurance before completion", "成交前購買 Buildings Insurance（建築物保險）"), L("You arrange", "由你安排"), False),
        (L("Exchange, complete and collect the keys", "交換合約，成交及收鎖匙"), L("With you at the keys", "陪同收樓、收鎖匙"), True),
    ]
    lis = "".join(f'<li><span class="n">SHOT {i:02d}</span><span class="t">{t}</span><span class="us{" on" if on else ""}">{u}</span></li>'
                  for i, (t, u, on) in enumerate(steps, 1))
    o.append(f'''<section class="sec shots" id="roadmap" aria-labelledby="rm-h"><div class="wrap">
<div class="sec-head"><h2 id="rm-h">{L("Buying a home in England, shot by shot", "英國置業路線圖：十一個鏡頭")}</h2>
<p class="lead">{L("From budget to keys. The red dots mark the steps we do with you.", "由訂立預算到收鎖匙。紅點標示「遷居」陪你一起做的步驟。")}</p></div>
<ol class="shotlist">{lis}</ol>
<p class="legend"><span>{L("HK2UK Property helps", "遷居協助")}</span></p>
</div></section>
''')

    # STAMP DUTY TOOL
    o.append(f'''<section class="sec" id="stamp-duty" aria-labelledby="sd-h"><div class="wrap">
<div class="sec-head"><h2 id="sd-h">{L("Stamp Duty, worked out before you offer", "印花稅，出價前先計一計")}</h2>
<p class="lead">{L("For homes in England and Northern Ireland, at the rates in force since 1 April 2025. The one Hong Kong buyers miss most often: still owning a flat in Hong Kong adds 5% to every band.",
                  "適用於英格蘭及北愛爾蘭住宅物業，按 2025 年 4 月 1 日起的稅率計算。香港買家最常忽略的一點：仍持有香港物業，每個稅階都要多付 5%。")}</p></div>
<div class="sdlt">
<form id="sdlt" novalidate>
<div class="field"><label for="price">{L("Purchase price", "樓價")}</label>
<div class="money"><span aria-hidden="true">£</span><input id="price" inputmode="numeric" autocomplete="off" value="300,000" aria-describedby="price-hint"></div>
<div class="presets" id="price-hint">{"".join(f'<button type="button" data-price="{p}">£{p//1000}k</button>' for p in (200000, 300000, 450000, 600000))}</div></div>
<fieldset class="field"><legend>{L("After buying, you will own", "購入後，你名下會有")}</legend>
<label class="opt"><input type="radio" name="who" value="ftb"><span>{L("This home, and I've never owned one before", "只有這一間，而且從未擁有過住宅")}<small>{L("First-time buyer relief, up to £500,000", "首次置業寬減，樓價 £500,000 或以下")}</small></span></label>
<label class="opt"><input type="radio" name="who" value="home" checked><span>{L("Only this home", "只有這一間")}<small>{L("e.g. your Hong Kong flat is already sold", "例如香港物業已經賣出")}</small></span></label>
<label class="opt"><input type="radio" name="who" value="extra"><span>{L("This home and another, anywhere in the world", "這一間，加上其他任何地方的住宅")}<small>{L("Including a flat you still own in Hong Kong", "包括仍持有的香港物業")}</small></span></label>
</fieldset>
<label class="opt"><input type="checkbox" id="nonres"><span>{L("I spent fewer than 183 days in the UK in the 12 months before buying", "購買前 12 個月內，我在英國少於 183 日")}<small>{L("Non-UK resident surcharge, 2%", "非英國居民附加稅 2%")}</small></span></label>
</form>
<div class="out vf" id="sdlt-out" aria-live="polite">
<span class="label" style="color:#9a9a9a">{L("Estimated Stamp Duty", "估算印花稅")}</span>
<div class="total mono">£0</div><div class="eff"></div>
<table><thead><tr><th>{L("Band", "稅階")}</th><th>{L("Rate", "稅率")}</th><th>{L("Tax", "稅款")}</th></tr></thead><tbody></tbody></table>
<div class="callout" hidden></div>
<p class="fine">{L("An estimate, not tax advice. Your own circumstances can change the figure; check with", "只供參考，並非稅務意見。實際稅款視乎個人情況，請以")} <a href="https://www.tax.service.gov.uk/calculate-stamp-duty-land-tax/" target="_blank" rel="noopener">{L("HMRC's SDLT calculator", "HMRC 的 SDLT 計算機")}</a> {L("and your solicitor.", "及律師意見為準。")}</p>
</div>
</div>
</div></section>
''')

    # SELLING
    jobs = [L("A new kitchen or bathroom", "安裝新廚房、新浴室"),
            L("Damp proof course renewed", "更新 Damp Proof Course（防潮層）"),
            L("Chimney and wall re-pointing", "修復煙囪及外牆（Re-pointing）"),
            L("A new roof", "更換屋頂（Re-roofing）"),
            L("Condensation complaints, so whole-house ventilation", "租客投訴 Condensation，需安裝全屋抽氣系統")]
    ticks = [L("Listed on Rightmove, the UK's largest property site", "於英國最大的物業搜尋網站 Rightmove 展示物業"),
             L("Anywhere in the UK, no regional limits", "服務遍及全英國，不限地區"),
             L("A free market analysis first; you decide after", "免費市場價值分析，業主看過才決定是否放售"),
             L("Solicitor arranged, paperwork handled to protect you", "安排律師，全程處理文件，保障業主權益"),
             L("Professional photos and video of the property", "專業物業攝影及影片")]
    o.append(f'''<section class="sec sell" id="sell" aria-labelledby="sell-h"><div class="wrap grid">
<div>
<h2 id="sell-h">{L("Tired of being a landlord from 6,000 miles away?", "英國物業收租疲乏？")}</h2>
<p class="lead" style="margin-top:18px">{L("You bought to collect a steady rent. Instead the agent keeps sending repair bills that eat the return. Whether you want the money back or a different strategy, we can sell it for you.",
                                         "原本打算穩穩收租，卻常被物業代理通知各種昂貴維修，嚴重影響回報。無論想套現，還是轉換投資策略，「遷居」都可以協助你放售。")}</p>
<ul class="ticks">{"".join(f"<li>{t}</li>" for t in ticks)}</ul>
<a class="btn btn-rec" href="https://wa.me/{WA}?text={L("Hello%2C%20I%27d%20like%20a%20free%20market%20analysis%20for%20my%20UK%20property", "%E4%BD%A0%E5%A5%BD%EF%BC%8C%E6%88%91%E6%83%B3%E9%A0%90%E7%B4%84%E5%85%8D%E8%B2%BB%E7%89%A9%E6%A5%AD%E5%B8%82%E5%A0%B4%E5%88%86%E6%9E%90")}" target="_blank" rel="noopener">{I_WA}{L("Book a free market analysis", "預約免費市場分析")}</a>
<p class="risk" style="color:#a8a8a8;margin-top:14px">{L("We have a lot of cases and a small team, so please book ahead.", "由於個案眾多而人手有限，敬請預先預約。")}</p>
</div>
<div class="jobsheet"><h3><span>{L("Agent repair requests", "代理維修通知")}</span><span>{L("the usual", "常見")}</span></h3>
<ol>{"".join(f"<li>{j}</li>" for j in jobs)}</ol><span class="stamp" aria-hidden="true">{L("SOUND FAMILIAR?", "似曾相識？")}</span></div>
</div></section>
''')

    # COVERAGE MAP
    md = {"bounds": BOUNDS, "office": {"lat": OFFICE[0], "lon": OFFICE[1]},
          "towns": [{"name": n, "lat": la, "lon": lo} for n, la, lo in TOWNS],
          "tapes": [{"n": f"{i:02d}", "label": f"TAPE {i:02d} · {t[0]}, {t[1]}", "lat": t[4], "lon": t[5],
                     "url": f"https://www.youtube.com/watch?v={t[3]}"} for i, t in enumerate(TAPES, 1)]}
    o.append(f'''<section class="sec cover" id="coverage" aria-labelledby="cv-h"><div class="wrap grid">
<div>
<h2 id="cv-h">{L("Warrington at the centre", "以 Warrington 為中心")}</h2>
<p class="lead" style="margin-top:18px">{L("Buying second-hand and renting: North West England, within about 45 minutes' drive of Warrington. Selling: anywhere in the UK.",
                                         "二手買賣及租屋服務覆蓋英國西北，Warrington 周邊約 45 分鐘車程；物業放售則遍及全英國。")}</p>
<ul class="towns">{"".join(f"<li>{n}</li>" for n, _, _ in TOWNS if n != "Warrington")}</ul>
<address class="addr"><span>HK 2 UK Property Management Ltd</span><span>First Floor, 14 The Parks</span><span>Newton-le-Willows WA12 0JQ</span>
<span style="margin-top:10px"><a href="tel:{MOB_T}">{MOB}</a> · <a href="tel:{OFF_T}">{OFF}</a></span></address>
<p class="maphint">{L("Black: our office. Red: developments we've filmed (postcode district, approximate); tap one to watch.", "黑色：遷居辦公室。紅點：已拍攝的新屋苑（郵區大概位置），按一下即可觀看影片。")}</p>
</div>
<div class="mapbox">{fallback_svg()}<div id="map" data-root="{root}" data-v="{V}" role="region" aria-label="{L("Map of the area we cover", "服務範圍地圖")}"></div>{corners("ink")}</div>
<script type="application/json" id="map-data">{json.dumps(md, ensure_ascii=False)}</script>
</div></section>
''')

    # ABOUT
    o.append(f'''<section class="sec about" id="about" aria-labelledby="ab-h" style="padding-top:0"><div class="wrap grid">
<div class="pic">{pic("bay-window", L("Living room with a bay window in a new-build home", "新屋客廳及窗台"), "(max-width:900px) 100vw, 50vw", root)}{corners()}</div>
<div>
<h2 id="ab-h">{L("Set up as Hong Kong families started to arrive", "與香港人一同經歷時代變遷")}</h2>
<p style="margin-top:18px">{L("HK2UK Property was set up after the BNO 5+1 route opened. We started by recommending our own home town, Warrington, as a place to live, and in our first two years helped more than 800 families buy in the areas they wanted and 300 families rent.",
                           "「遷居」在 BNO 5+1 計劃後成立，成立初期以我們在英國的家 Warrington 為重心，推薦給香港人作為居住地之一。短短兩年間，已協助超過 800 個家庭購入心儀地區的物業，以及多達 300 個家庭租住理想區域，開始新生活。")}</p>
<p>{L("What we know about the market, and the many ways a purchase can go wrong, goes into one aim: that you can move straight into your new home when you arrive, without having bought it sight unseen.",
     "憑著對英國樓市的多年認識，以及在不同交易中累積的經驗，我們減低港人對「隔山買牛」的疑慮，在過程中幫你避開各種風險，讓你抵達後即可安心入住。")}</p>
<div class="nums"><div><b>800+</b><span>{L("families helped to buy", "個家庭購入物業")}</span></div><div><b>300</b><span>{L("families helped to rent", "個家庭租住新居")}</span></div></div>
<p class="src">{L("Figures as published on the HK2UK Property website. Interviewed by BBC News.", "數字來自遷居網站「關於我們」。曾接受 BBC News 訪問。")}</p>
<div class="social"><a href="{YT}" target="_blank" rel="noopener">▶ YouTube</a><a href="{FB}" target="_blank" rel="noopener">Facebook</a><a href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp</a></div>
</div>
</div></section>
''')

    # CONTACT
    opts = [L("New build", "新建物業"), L("Second-hand home", "二手物業"), L("Finding a rental", "租屋"),
            L("Selling my UK home", "物業放售"), L("Letting and management", "租務管理"),
            L("Supported Living investment", "投資項目"), L("Something else", "其他")]
    o.append(f'''<section class="sec contact" id="contact" aria-labelledby="ct-h"><div class="wrap grid">
<div>
<h2 id="ct-h">{L("Tell us where to look. We'll go and film it", "話我哋知想睇邊區，我哋去拍")}</h2>
<p class="lead" style="margin-top:18px;color:#3d3d3d">{L("WhatsApp is quickest. Hong Kong is 8 hours ahead of the UK in winter and 7 in summer, so leave us a message any time.",
                                                         "WhatsApp 最快。香港比英國快 8 小時（夏令時間快 7 小時），任何時間都可以留言。")}</p>
<ul class="lines">
<li><span class="k">WhatsApp</span><a href="https://wa.me/{WA}" target="_blank" rel="noopener">{MOB}</a></li>
<li><span class="k">{L("Mobile", "手提")}</span><a href="tel:{MOB_T}">{MOB}</a></li>
<li><span class="k">{L("Office", "辦公室")}</span><a href="tel:{OFF_T}">{OFF}</a></li>
<li><span class="k">{L("Email", "電郵")}</span><a href="mailto:{EMAIL}">{EMAIL}</a></li>
</ul>
</div>
<form class="form" id="enquiry" novalidate>
<div data-req><label for="f-name">{L("Name", "姓名")} *</label><input id="f-name" name="name" autocomplete="name"><p class="err">{L("Please enter your name", "請填寫姓名")}</p></div>
<div data-req><label for="f-contact">{L("Phone or WhatsApp", "電話／WhatsApp")} *</label><input id="f-contact" name="contact" type="tel" autocomplete="tel" placeholder="+852 / +44"><p class="err">{L("Please enter a phone or WhatsApp number", "請輸入電話或 WhatsApp 號碼")}</p></div>
<div class="full"><label for="f-email">{L("Email", "電郵")}</label><input id="f-email" name="email" type="email" autocomplete="email"></div>
<div data-req><label for="f-service">{L("What do you need?", "需要甚麼服務？")} *</label><select id="f-service" name="service"><option value="">{L("Choose one", "請選擇")}</option>{"".join(f"<option>{x}</option>" for x in opts)}</select><p class="err">{L("Please choose a service", "請選擇服務")}</p></div>
<div><label for="f-area">{L("Area and budget", "地區及預算")}</label><input id="f-area" name="area" placeholder="{L("e.g. Warrington, £300k", "例如 Warrington、£300k")}"></div>
<div class="full"><label for="f-msg">{L("Message", "內容")}</label><textarea id="f-msg" name="msg" placeholder="{L("When are you arriving? Schools, bedrooms, anything we should know", "預計何時到英國？學校、房數，或任何我們應該知道的事")}"></textarea></div>
<div class="full send"><button class="btn btn-rec" type="submit">{I_WA}{L("Send on WhatsApp", "WhatsApp 發送")}</button><button class="btn btn-ink" type="button" data-mail>{L("Send by email", "電郵發送")}</button></div>
<p class="full note">{L("Nothing is stored on this website. The button opens WhatsApp or your email with your answers filled in, and you send it yourself.",
                        "本網站不會儲存任何資料。按下按鈕後會開啟 WhatsApp 或電郵，並已填好內容，由你自行發送。")}</p>
</form>
</div></section>
''')
    o.append("</main>")
    o.append(footer(root, other, privacy))
    o.append(mbar())
    o.append(tail(root))
    return "".join(o)


# ---------- privacy notice (their current page is blank) ----------
def privacy(root):
    other = ("en/privacy.html" if LANG == "zh" else "../privacy.html")
    home_href = "./"
    secs = [
        (L("Who we are", "我們是誰"),
         L("HK 2 UK Property Management Ltd (trading as HK2UK Property, 遷居) is the controller of the personal data described here. Company no. 12978561, registered office 128 City Road, London EC1V 2NX. Office: First Floor, 14 The Parks, Newton-le-Willows WA12 0JQ. Contact: info@hk2ukproperty.com, +44 1925 748633.",
           "HK 2 UK Property Management Ltd（以「遷居」HK2UK Property 名義經營）是本聲明所述個人資料的控制者。公司編號 12978561，註冊地址 128 City Road, London EC1V 2NX；辦公室 First Floor, 14 The Parks, Newton-le-Willows WA12 0JQ。聯絡：info@hk2ukproperty.com，+44 1925 748633。")),
        (L("What we collect", "我們收集的資料"),
         L("Your name, phone or WhatsApp number, email, the service you are interested in, your area and budget, and anything you tell us in a message. If you go ahead with a purchase, sale or letting, we also collect the identity and address documents the law requires, and details of the property.",
           "你的姓名、電話或 WhatsApp 號碼、電郵、感興趣的服務、地區及預算，以及你在訊息中告訴我們的內容。如你繼續進行買賣或租賃，我們亦會收集法律要求的身份及地址證明文件，以及物業資料。")),
        (L("Why we use it, and our lawful basis", "使用目的及法律依據"),
         L("To answer your enquiry and take steps you ask for before a contract (contract); to provide the service you have engaged us for (contract); to carry out anti-money-laundering, Right to Rent and other checks the law requires (legal obligation); and to keep proper business records (legitimate interests).",
           "回覆你的查詢，以及應你要求在簽約前採取的步驟（合約）；提供你委託的服務（合約）；進行法律要求的反洗錢、Right to Rent 及其他審查（法律責任）；保存適當的業務紀錄（正當利益）。")),
        (L("Who we share it with", "與誰分享"),
         L("Only where needed for your transaction and with your knowledge: solicitors, surveyors, mortgage brokers, developers, estate and letting agents, referencing agencies, and the authorities when the law requires it. We do not sell your data.",
           "只在交易需要並在你知情下分享：律師、測量師、按揭經紀、發展商、地產及租務代理、背景審查機構，以及法律要求時的有關當局。我們不會出售你的資料。")),
        (L("Messages between the UK and Hong Kong", "英港之間的通訊"),
         L("Many clients contact us from Hong Kong, and we use WhatsApp and email to reply. Those services may process data outside the UK. We only send what is needed for your enquiry.",
           "很多客人在香港聯絡我們，我們會以 WhatsApp 及電郵回覆，這些服務可能在英國以外處理資料。我們只會傳送處理查詢所需的內容。")),
        (L("How long we keep it", "保存期限"),
         L("Enquiries that do not go ahead: up to 2 years. Transaction records and identity checks: at least 5 years after the business relationship ends, as the money laundering regulations require.",
           "未有進行交易的查詢：最多 2 年。交易紀錄及身份審查：按反洗錢法規，於業務關係結束後保存最少 5 年。")),
        (L("Your rights", "你的權利"),
         L("You can ask for a copy of your data, ask us to correct or delete it, object to how we use it, or ask us to restrict it. Email info@hk2ukproperty.com. If you are unhappy with how we handle your data, you can complain to the Information Commissioner's Office (ico.org.uk, 0303 123 1113).",
           "你可以要求索取資料副本、更正或刪除資料、反對或限制我們使用資料，請電郵 info@hk2ukproperty.com。如對我們處理資料的方式不滿，可向英國資訊專員辦公室（ICO，ico.org.uk，0303 123 1113）投訴。")),
        (L("Cookies", "Cookies"),
         L("This concept site sets no cookies and has no analytics. The map loads tiles from OpenFreeMap and videos open on YouTube, which have their own privacy policies.",
           "本概念網站不使用 cookies，亦沒有分析工具。地圖從 OpenFreeMap 載入，影片在 YouTube 開啟，兩者各有其私隱政策。")),
    ]
    body = "".join(f"<h2>{h}</h2><p>{p}</p>" for h, p in secs)
    return "".join([
        head(L("Privacy notice | HK2UK Property (遷居)", "私隱聲明｜遷居 HK2UK Property"),
             L("How HK2UK Property uses your personal data.", "遷居 HK2UK Property 如何使用你的個人資料。"), "privacy.html", root),
        concept_bar(), header(root, other).replace('href="#', f'href="{home_href}#'),
        f'''<main id="main" class="doc">
<h1>{L("Privacy notice", "私隱聲明")}</h1>
<p class="draft">{L("Draft written for this concept, because the privacy page on the current site is blank. HK2UK Property needs to review it before use.", "此為本概念所撰寫的草稿，因為現有網站的私隱聲明頁是空白的。正式使用前需由遷居審閱。")}</p>
{body}
<p style="margin-top:30px;color:var(--soft)">{L("Last updated: December 2026", "最後更新：2026 年 12 月")}</p>
</main>''',
        footer(root, other, "privacy.html"), mbar().replace('href="#contact"', f'href="{home_href}#contact"'), tail(root)])


def notfound():
    global LANG
    LANG = "zh"
    root = "/hk2ukproperty/"
    return "".join([
        head("冇訊號 No signal｜遷居 HK2UK Property", "找不到此頁。", "404.html", root),
        concept_bar(), header(root, root + "en/").replace('href="#', f'href="{root}#'),
        f'''<main id="main" class="nosignal"><div class="box vf">{corners()}
<span class="rec" style="font-size:13px">REC</span>
<p class="big" lang="en">NO SIGNAL</p>
<h1 style="font-size:28px">找不到這一頁</h1>
<p lang="en">This page isn't here. The tape may have been moved.</p>
<p><a class="btn btn-rec" href="{root}">返回首頁</a> <a class="btn btn-line" href="{root}en/" lang="en">English home</a></p>
</div></main>''',
        mbar().replace('href="#contact"', f'href="{root}#contact"'), tail(root)])


def write(rel, s):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(s)


def main():
    global LANG
    for lang, root, base in (("zh", "", ""), ("en", "../", "en/")):
        LANG = lang
        write(base + "index.html", home(root))
        write(base + "privacy.html", privacy(root))
    write("404.html", notfound())
    write("robots.txt", "User-agent: *\nDisallow: /\n")
    print("built, v=" + V)


if __name__ == "__main__":
    main()
