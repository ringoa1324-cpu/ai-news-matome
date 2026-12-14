#!/usr/bin/env python3
"""Render the static AI news site from data/news.json.

AdSense: after approval, set ADSENSE_CLIENT (e.g. "ca-pub-1234567890123456")
and ADSENSE_SLOT below, then run: python3 build.py
Also replace the placeholder line in ads.txt with the line AdSense gives you.
"""
import html, json, pathlib

ROOT = pathlib.Path(__file__).parent
ADSENSE_CLIENT = ""  # e.g. "ca-pub-XXXXXXXXXXXXXXXX"
ADSENSE_SLOT = ""    # e.g. "1234567890"
SITE_URL = "https://ringoa1324-cpu.github.io/ai-news-matome/"

CSS = """
:root{color-scheme:light dark;--bg:#faf9f6;--paper:#fffdf9;--text:#1c1b18;--muted:#6f6a61;--accent:#b3402a;--line:#e3ded3;--soft:#f1ede3}
@media(prefers-color-scheme:dark){:root{--bg:#171613;--paper:#1e1c19;--text:#f0ece3;--muted:#a89f91;--accent:#e07856;--line:#38332c;--soft:#26231f}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--text);font-family:-apple-system,BlinkMacSystemFont,"Hiragino Sans","Noto Sans JP",sans-serif;line-height:1.85;-webkit-font-smoothing:antialiased}
.wrap{max-width:1080px;margin:0 auto;padding:0 22px}
header{padding:26px 0 0}
.masthead{display:flex;justify-content:space-between;align-items:baseline;gap:16px;border-bottom:3px double var(--text);padding-bottom:14px;font-size:13px;letter-spacing:.14em;color:var(--muted)}
.masthead b{color:var(--accent);font-weight:700}
.hero{display:grid;grid-template-columns:1fr auto;gap:24px;align-items:end;padding:44px 0 30px;border-bottom:1px solid var(--line)}
h1{font-family:"Hiragino Mincho ProN","Yu Mincho",Georgia,serif;font-weight:600;font-size:clamp(40px,8vw,76px);line-height:1.12;letter-spacing:.01em;margin:0}
.hero p{margin:16px 0 0;font-size:17px;color:var(--muted);max-width:34em}
.edition{text-align:right;font-family:Georgia,serif}
.edition .day{font-size:56px;line-height:1;display:block}
.edition span{color:var(--muted);font-size:13px;letter-spacing:.12em}
main{padding:30px 0 60px}
.intro{font-family:"Hiragino Mincho ProN","Yu Mincho",serif;font-size:20px;line-height:1.9;max-width:38em;margin:0 0 8px}
.controls{display:flex;gap:4px;flex-wrap:wrap;align-items:center;border-bottom:1px solid var(--line);margin:26px 0 6px;padding-bottom:0}
input[type=search]{flex:1;min-width:180px;border:0;background:transparent;color:var(--text);font-size:15px;padding:10px 2px;outline:none}
input[type=search]::placeholder{color:var(--muted)}
button{border:0;background:transparent;color:var(--muted);font-size:14px;padding:10px 12px;cursor:pointer;border-bottom:2px solid transparent;margin-bottom:-1px}
button:hover{color:var(--text)}button.active{color:var(--text);font-weight:700;border-bottom-color:var(--accent)}
#list{display:grid;grid-template-columns:1fr 1fr;column-gap:44px}
.card{border-top:1px solid var(--line);padding:28px 0 30px}
.card.featured{grid-column:1/-1;padding-top:34px}
.num{font-family:Georgia,serif;color:var(--accent);font-size:15px;margin-right:14px}
.tag{font-size:12px;font-weight:700;letter-spacing:.16em;color:var(--muted)}
.date{color:var(--muted);font-size:13px;margin-left:10px}
.card h2{font-family:"Hiragino Mincho ProN","Yu Mincho",serif;font-weight:600;font-size:23px;line-height:1.5;margin:12px 0 10px}
.card.featured h2{font-size:clamp(28px,4.5vw,40px);max-width:22em}
.card p{margin:0 0 12px;color:color-mix(in srgb,var(--text) 88%,var(--muted))}
.card.featured p{font-size:17px;max-width:46em}
.why{background:var(--soft);padding:14px 18px;font-size:14.5px}
.why strong{display:block;font-size:12px;letter-spacing:.16em;color:var(--accent);margin-bottom:4px}
.source{font-size:13.5px;color:var(--muted)}
.source a{color:var(--text);text-decoration-color:var(--accent);text-underline-offset:3px}
.ad{grid-column:1/-1;border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:22px 0;text-align:center;color:var(--muted);font-size:12px;letter-spacing:.2em;margin:10px 0}
footer{border-top:3px double var(--text);padding:26px 0 44px;color:var(--muted);font-size:14px}
footer a{color:var(--text);margin-right:18px;text-decoration:none}
footer a:hover{text-decoration:underline}
.page h1{font-size:clamp(32px,6vw,52px)}
.page main{max-width:760px}
.compare-controls{display:flex;gap:14px;flex-wrap:wrap;align-items:end;margin:24px 0}
.compare-controls label{font-size:12px;letter-spacing:.16em;color:var(--muted);display:block;margin-bottom:6px}
select{font-size:16px;padding:9px 12px;border:1px solid var(--line);border-radius:4px;background:var(--paper);color:var(--text)}
.vs{font-family:Georgia,serif;font-style:italic;color:var(--accent);font-size:20px;padding-bottom:8px}
.diff{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:1px;background:var(--line);border:1px solid var(--line);margin:8px 0 30px}
.diff div{background:var(--paper);padding:16px 18px}
.diff b{display:block;font-family:Georgia,serif;font-size:26px;font-weight:500}
.diff span{font-size:12px;letter-spacing:.14em;color:var(--muted)}
.columns{display:grid;grid-template-columns:1fr 1fr;gap:44px}
.col h3{font-family:"Hiragino Mincho ProN","Yu Mincho",serif;font-size:26px;margin:0 0 4px}
.col .intro{font-size:16px}
.archive-list{list-style:none;padding:0}
.archive-list li{border-top:1px solid var(--line);padding:18px 0;display:flex;gap:22px;align-items:baseline;flex-wrap:wrap}
.archive-list .d{font-family:Georgia,serif;font-size:22px}
.archive-list a{color:var(--text)}
@media(max-width:720px){.columns{grid-template-columns:1fr}{.hero{grid-template-columns:1fr}.edition{text-align:left}.edition .day{display:inline;font-size:34px;margin-right:8px}#list{grid-template-columns:1fr}.controls{overflow-x:auto;flex-wrap:nowrap}button{white-space:nowrap}}
"""

def ad_slot(label):
    if ADSENSE_CLIENT and ADSENSE_SLOT:
        return f'''<div class="ad"><div>広告</div><ins class="adsbygoogle" style="display:block" data-ad-client="{ADSENSE_CLIENT}" data-ad-slot="{ADSENSE_SLOT}" data-ad-format="auto" data-full-width-responsive="true"></ins><script>(adsbygoogle=window.adsbygoogle||[]).push({{}});</script></div>'''
    return '<div class="ad">PR</div>'

def head(title, desc):
    adsense = f'<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={ADSENSE_CLIENT}" crossorigin="anonymous"></script>' if ADSENSE_CLIENT else "<!-- AdSense: approval code goes here (set ADSENSE_CLIENT in build.py) -->"
    return f"""<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="website"><meta property="og:url" content="{SITE_URL}">
<link rel="canonical" href="{SITE_URL}">{adsense}<style>{CSS}</style></head>"""

def footer():
    return """<footer><div class="wrap">
<a href="./">トップ</a><a href="compare.html">昔と今を比較</a><a href="archive.html">過去の版</a><a href="about.html">このサイトについて</a><a href="privacy.html">プライバシーポリシー</a>
<p>各記事の要約は当サイトが独自に作成しています。正確な内容は出典リンク先でご確認ください。</p>
</div></footer></body></html>"""

def main():
    data = json.loads((ROOT / "data/news.json").read_text(encoding="utf-8"))
    cats = ["すべて"] + sorted({i["category"] for i in data["items"]})
    cards = []
    for idx, item in enumerate(data["items"]):
        if idx == 3:
            cards.append(ad_slot("記事中"))
        cards.append(f"""<article class="card{' featured' if idx==0 else ''}" data-category="{html.escape(item['category'])}" data-text="{html.escape(item['title'] + item['summary'])}">
<span class="num">{idx+1:02d}</span><span class="tag">{html.escape(item['category'])}</span><span class="date">{html.escape(item['date'])}</span>
<h2>{html.escape(item['title'])}</h2><p>{html.escape(item['summary'])}</p>
<p class="why"><strong>なぜ重要か</strong>{html.escape(item['why'])}</p>
<p class="source">出典：<a href="{html.escape(item['source_url'])}" target="_blank" rel="noopener noreferrer">{html.escape(item['source_name'])}</a></p>
</article>""")
    buttons = "".join(f'<button data-cat="{html.escape(c)}" class="{"active" if c=="すべて" else ""}">{html.escape(c)}</button>' for c in cats)
    page = head(f"{data['site_title']} | {data['edition_date']}", data["tagline"]) + f"""
<body><header><div class="wrap">
<div class="masthead"><span><b>●</b> DAILY BRIEFING</span><span>毎日0時更新 ／ <a href="compare.html" style="color:inherit">昔と今を比較</a></span></div>
<div class="hero"><div><h1>{html.escape(data['site_title'])}</h1>
<p>{html.escape(data['tagline'])}</p></div>
<div class="edition"><span class="day">{html.escape(data['edition_date'][8:10])}</span><span>{html.escape(data['edition_date'][:7].replace('-',' / '))} EDITION</span></div></div>
</div></header>
<main><div class="wrap"><p class="intro">{html.escape(data['intro'])}</p>
{ad_slot("上部")}
<div class="controls"><input type="search" id="q" placeholder="キーワードで探す">{buttons}</div>
<div id="list">{''.join(cards)}</div>
{ad_slot("下部")}
</div></main>
<script>
let cat='すべて';const q=document.getElementById('q');
function apply(){{const s=q.value.trim().toLowerCase();document.querySelectorAll('.card').forEach(c=>{{
c.style.display=((cat==='すべて'||c.dataset.category===cat)&&(!s||c.dataset.text.toLowerCase().includes(s)))?'':'none';}});}}
q.addEventListener('input',apply);
document.querySelectorAll('button[data-cat]').forEach(b=>b.onclick=()=>{{cat=b.dataset.cat;
document.querySelectorAll('button[data-cat]').forEach(x=>x.classList.toggle('active',x===b));apply();}});
</script>""" + footer()
    (ROOT / "index.html").write_text(page, encoding="utf-8")

    about = head("このサイトについて | AIニュースまとめ", "AIニュースまとめの運営方針") + """
<body class="page"><header><div class="wrap"><div class="masthead"><span><b>●</b> AIニュースまとめ</span><span>ABOUT</span></div><div class="hero"><h1>このサイトについて</h1></div></div></header>
<main><div class="wrap">
<p>「AIニュースまとめ」は、AIに関する主要な発表・報道を毎日0時（日本時間）に更新し、短い要約と「なぜ重要か」、出典リンクを添えて紹介する個人運営サイトです。</p>
<h2>編集方針</h2>
<ul><li>要約は出典の文章を転載せず、独自に作成します。</li>
<li>確認できない情報は断定せず、出典を明示します。</li>
<li>製品価格・提供範囲などは発表時点の情報であり、変更される場合があります。</li></ul>
<h2>お問い合わせ</h2>
<p>掲載内容の訂正依頼は、GitHubリポジトリのIssueからお願いします。</p>
<p><a href="https://github.com/ringoa1324-cpu/ai-news-matome/issues">GitHub Issues</a></p>
</div></main>""" + footer()
    (ROOT / "about.html").write_text(about, encoding="utf-8")

    privacy = head("プライバシーポリシー | AIニュースまとめ", "AIニュースまとめのプライバシーポリシー") + """
<body class="page"><header><div class="wrap"><div class="masthead"><span><b>●</b> AIニュースまとめ</span><span>PRIVACY</span></div><div class="hero"><h1>プライバシーポリシー</h1></div></div></header>
<main><div class="wrap">
<h2>広告について</h2>
<p>当サイトでは、第三者配信の広告サービス（Google AdSense等）を利用する場合があります。広告配信事業者は、ユーザーの興味に応じた広告を表示するため、Cookie等を使用することがあります。Cookieを無効にする方法やGoogleの広告に関する詳細は、Googleのポリシーと規約をご確認ください。</p>
<h2>アクセス解析について</h2>
<p>当サイトでは、サイト改善のためにアクセス解析ツールを利用する場合があります。その際、トラフィックデータの収集のためにCookieが使用されることがありますが、個人を特定するものではありません。</p>
<h2>免責事項</h2>
<p>当サイトの情報は正確性に努めていますが、内容の完全性・最新性を保証するものではありません。掲載情報の利用により生じた損害について、当サイトは責任を負いかねます。重要な判断の際は出典元の公式情報をご確認ください。</p>
<h2>著作権</h2>
<p>当サイトの要約文の著作権は運営者に帰属します。出典先記事の権利は各権利者に帰属します。</p>
</div></main>""" + footer()
    (ROOT / "privacy.html").write_text(privacy, encoding="utf-8")


    # --- archive & compare ---
    editions_dir = ROOT / "data/editions"
    editions_dir.mkdir(parents=True, exist_ok=True)
    (editions_dir / f"{data['edition_date']}.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    editions = []
    for f in sorted(editions_dir.glob("*.json")):
        try:
            editions.append(json.loads(f.read_text(encoding="utf-8")))
        except Exception:
            pass
    editions.sort(key=lambda e: e["edition_date"])

    rows = "".join(
        f'<li><span class="d">{html.escape(e["edition_date"])}</span>'
        f'<span>{len(e["items"])}件</span><span>{html.escape(e["intro"][:60])}…</span>'
        f'<a href="compare.html?now={html.escape(e["edition_date"])}">この版を今として比較</a></li>'
        for e in reversed(editions))
    archive = head("過去の版 | AIニュースまとめ", "AIニュースまとめの過去の版一覧") + f"""
<body class="page"><header><div class="wrap"><div class="masthead"><span><b>●</b> AIニュースまとめ</span><span>ARCHIVE</span></div>
<div class="hero"><h1>過去の版</h1></div></div></header>
<main><div class="wrap"><ul class="archive-list">{rows}</ul>
<p><a href="compare.html">昔と今を並べて比較する →</a></p></div></main>""" + footer()
    (ROOT / "archive.html").write_text(archive, encoding="utf-8")

    editions_json = json.dumps(editions, ensure_ascii=False).replace("</", "<\\/")
    compare = head("昔と今を比較 | AIニュースまとめ", "AIニュースの昔の版と今の版を並べて比較できます") + f"""
<body><header><div class="wrap"><div class="masthead"><span><b>●</b> AIニュースまとめ</span><span>COMPARE</span></div>
<div class="hero"><div><h1>昔と今を比較</h1>
<p>日付を選ぶと、その頃の話題と今の話題を並べて見られます。何が新しくなり、何が続いているか。</p></div></div>
</div></header>
<main><div class="wrap">
<div class="compare-controls">
<div><label>昔</label><select id="then"></select></div><div class="vs">vs</div>
<div><label>今</label><select id="now"></select></div></div>
<div class="diff" id="diff"></div>
<div class="columns"><section class="col" id="col-then"></section><section class="col" id="col-now"></section></div>
</div></main>
<script>
const EDITIONS={editions_json};
const thenSel=document.getElementById('then'),nowSel=document.getElementById('now');
EDITIONS.forEach(e=>{{thenSel.add(new Option(e.edition_date+'版',e.edition_date));nowSel.add(new Option(e.edition_date+'版',e.edition_date));}});
const q=new URLSearchParams(location.search);
thenSel.value=q.get('then')||EDITIONS[0].edition_date;
nowSel.value=q.get('now')||EDITIONS[EDITIONS.length-1].edition_date;
const esc=s=>s.replace(/[&<>"]/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[c]));
function cats(e){{return [...new Set(e.items.map(i=>i.category))];}}
function col(e,label){{
 return '<h3>'+e.edition_date+'版</h3><p class="intro">'+esc(e.intro)+'</p>'+e.items.map((i,n)=>
 '<article class="card"><span class="num">'+String(n+1).padStart(2,'0')+'</span><span class="tag">'+esc(i.category)+'</span><span class="date">'+esc(i.date)+'</span><h2>'+esc(i.title)+'</h2><p>'+esc(i.summary)+'</p><p class="source">出典：<a href="'+esc(i.source_url)+'" target="_blank" rel="noopener noreferrer">'+esc(i.source_name)+'</a></p></article>').join('');
}}
function render(){{
 const a=EDITIONS.find(e=>e.edition_date===thenSel.value),b=EDITIONS.find(e=>e.edition_date===nowSel.value);
 const days=Math.round((new Date(b.edition_date)-new Date(a.edition_date))/86400000);
 const newCats=cats(b).filter(c=>!cats(a).includes(c));
 const goneCats=cats(a).filter(c=>!cats(b).includes(c));
 document.getElementById('diff').innerHTML=
  '<div><b>'+days+'日</b><span>あいだの期間</span></div>'+
  '<div><b>'+a.items.length+' → '+b.items.length+'件</b><span>掲載件数</span></div>'+
  '<div><b>'+(newCats.join('・')||'なし')+'</b><span>今になって増えた分野</span></div>'+
  '<div><b>'+(goneCats.join('・')||'なし')+'</b><span>昔だけにあった分野</span></div>';
 document.getElementById('col-then').innerHTML=col(a,'昔');
 document.getElementById('col-now').innerHTML=col(b,'今');
 history.replaceState(null,'','?then='+a.edition_date+'&now='+b.edition_date);
}}
thenSel.onchange=render;nowSel.onchange=render;render();
</script>""" + footer()
    (ROOT / "compare.html").write_text(compare, encoding="utf-8")

    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"<url><loc>{SITE_URL}{p}</loc><lastmod>{data['edition_date']}</lastmod></url>\n" for p in ["", "about.html", "privacy.html", "compare.html", "archive.html"])
        + "</urlset>\n", encoding="utf-8")
    print("built", data["edition_date"], len(data["items"]), "items")

if __name__ == "__main__":
    main()
