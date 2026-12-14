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
:root{color-scheme:light dark;--bg:#f6f7fb;--card:#fff;--text:#17202b;--muted:#5b6b7c;--accent:#2563eb;--line:#e2e8f0}
@media(prefers-color-scheme:dark){:root{--bg:#0d1320;--card:#162033;--text:#edf2f8;--muted:#a7b4c4;--accent:#7aa7ff;--line:#26334d}}
*{box-sizing:border-box}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Hiragino Sans","Noto Sans JP",sans-serif;background:var(--bg);color:var(--text);line-height:1.75}
header{background:linear-gradient(135deg,#0f2a5c,#2563eb);color:#fff;padding:44px 20px 34px}
.wrap{max-width:880px;margin:0 auto;padding:0 18px}
header h1{margin:0 0 6px;font-size:clamp(28px,6vw,44px);letter-spacing:.02em}
header p{margin:0;opacity:.92}.meta{margin-top:14px;font-size:14px;opacity:.85}
main{padding:26px 0 50px}.intro{font-size:17px;margin:0 0 20px}
.controls{display:flex;gap:10px;flex-wrap:wrap;margin:18px 0}
input[type=search]{flex:1;min-width:200px;padding:11px 14px;border:1px solid var(--line);border-radius:999px;background:var(--card);color:var(--text);font-size:16px}
button{padding:9px 15px;border:1px solid var(--line);border-radius:999px;background:var(--card);color:var(--text);cursor:pointer}
button.active{background:var(--accent);color:#fff;border-color:var(--accent)}
.card{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px;margin:16px 0;box-shadow:0 4px 18px rgba(15,42,92,.06)}
.tag{display:inline-block;font-size:12px;font-weight:700;color:var(--accent);border:1px solid var(--accent);border-radius:999px;padding:2px 10px;margin-right:8px}
.date{color:var(--muted);font-size:13px}.card h2{font-size:21px;line-height:1.45;margin:10px 0 8px}
.why{background:var(--bg);border-left:4px solid var(--accent);padding:10px 14px;border-radius:0 10px 10px 0}
.source{font-size:14px}.source a{color:var(--accent)}
.ad{border:1px dashed var(--line);border-radius:14px;padding:18px;text-align:center;color:var(--muted);font-size:13px;margin:22px 0;background:var(--card)}
footer{border-top:1px solid var(--line);padding:26px 0 40px;color:var(--muted);font-size:14px}
footer a{color:var(--accent);margin-right:16px}
"""

def ad_slot(label):
    if ADSENSE_CLIENT and ADSENSE_SLOT:
        return f'''<div class="ad"><div>広告</div><ins class="adsbygoogle" style="display:block" data-ad-client="{ADSENSE_CLIENT}" data-ad-slot="{ADSENSE_SLOT}" data-ad-format="auto" data-full-width-responsive="true"></ins><script>(adsbygoogle=window.adsbygoogle||[]).push({{}});</script></div>'''
    return f'<div class="ad">広告枠（{label}）<br>AdSense審査通過後にここへ広告が表示されます</div>'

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
<a href="./">トップ</a><a href="about.html">このサイトについて</a><a href="privacy.html">プライバシーポリシー</a>
<p>各記事の要約は当サイトが独自に作成しています。正確な内容は出典リンク先でご確認ください。</p>
</div></footer></body></html>"""

def main():
    data = json.loads((ROOT / "data/news.json").read_text(encoding="utf-8"))
    cats = ["すべて"] + sorted({i["category"] for i in data["items"]})
    cards = []
    for idx, item in enumerate(data["items"]):
        if idx == 3:
            cards.append(ad_slot("記事中"))
        cards.append(f"""<article class="card" data-category="{html.escape(item['category'])}" data-text="{html.escape(item['title'] + item['summary'])}">
<span class="tag">{html.escape(item['category'])}</span><span class="date">{html.escape(item['date'])}</span>
<h2>{html.escape(item['title'])}</h2><p>{html.escape(item['summary'])}</p>
<p class="why"><strong>なぜ重要か：</strong>{html.escape(item['why'])}</p>
<p class="source">出典：<a href="{html.escape(item['source_url'])}" target="_blank" rel="noopener noreferrer">{html.escape(item['source_name'])}</a></p>
</article>""")
    buttons = "".join(f'<button data-cat="{html.escape(c)}" class="{"active" if c=="すべて" else ""}">{html.escape(c)}</button>' for c in cats)
    page = head(f"{data['site_title']} | {data['edition_date']}", data["tagline"]) + f"""
<body><header><div class="wrap"><h1>{html.escape(data['site_title'])}</h1>
<p>{html.escape(data['tagline'])}</p>
<p class="meta">{html.escape(data['edition_date'])}版 ／ 最終更新 {html.escape(data['updated_at'][:16].replace('T',' '))} JST</p></div></header>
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
<body><header><div class="wrap"><h1>このサイトについて</h1></div></header>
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
<body><header><div class="wrap"><h1>プライバシーポリシー</h1></div></header>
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

    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"<url><loc>{SITE_URL}{p}</loc><lastmod>{data['edition_date']}</lastmod></url>\n" for p in ["", "about.html", "privacy.html"])
        + "</urlset>\n", encoding="utf-8")
    print("built", data["edition_date"], len(data["items"]), "items")

if __name__ == "__main__":
    main()
