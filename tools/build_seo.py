#!/usr/bin/env python3
"""
검색·공유용 파일을 데이터에서 다시 만듭니다. 손으로 고치지 말고 이 스크립트를 실행하세요.

- sitemap.xml   : 주요 페이지(한·영), 영문 뉴스레터, 블로그 글
- feed.xml      : 블로그 RSS (최신 30편)
- p/<slug>.html : 블로그 글마다 공유용 페이지(한국어), p/en/<slug>.html(영어)
                  카카오톡·슬랙 등에 링크를 붙이면 글 제목·요약·대표 이미지가 미리보기로 나오고,
                  사람이 열면 post.html?id=<slug> 로 바로 넘어갑니다.

실행: python3 tools/build_seo.py   (tools/blog_publish.py 가 게시할 때마다 자동 실행)
"""
import html
import json
import os
import re
from datetime import datetime, timezone, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = 'https://jhl02532.github.io/CRCIV/'
KST = timezone(timedelta(hours=9))
DEFAULT_IMAGE = 'assets/img/og_image.jpg'

PAGES = [('', 1.0), ('research.html', .8), ('projects.html', .8), ('publications.html', .8),
         ('blog.html', .7), ('newsletter.html', .7), ('team.html', .7), ('contact.html', .6)]


def load(path, default=None):
    try:
        with open(os.path.join(ROOT, path), encoding='utf-8') as f:
            return json.load(f)
    except (OSError, ValueError):
        return default


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full) or '.', exist_ok=True)
    old = None
    if os.path.exists(full):
        with open(full, encoding='utf-8') as f:
            old = f.read()
    if old != text:
        with open(full, 'w', encoding='utf-8') as f:
            f.write(text)


def plain(text):
    """마크다운 이탤릭 표시(*...*)를 걷어낸 글자."""
    return re.sub(r'\*([^*]+)\*', r'\1', str(text or '')).strip()


def esc(text):
    return html.escape(str(text or ''), quote=True)


def abs_url(path):
    path = str(path or '')
    if path.startswith('http'):
        return path
    return BASE + path.lstrip('/')


def today():
    return datetime.now(KST).strftime('%Y-%m-%d')


def blog_posts():
    data = load('blog_data.json', {}) or {}
    return [p for p in data.get('items', []) if p.get('slug') and str(p.get('link', '')).startswith('post.html')]


# ---------------------------------------------------------------- share pages
SHARE_TEMPLATE = """<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} | CRCIV</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex, follow">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="CRCIV">
<meta property="og:locale" content="{locale}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{share_url}">
<meta property="og:image" content="{image}">
<meta name="twitter:card" content="summary_large_image">
<meta property="article:published_time" content="{date}">
<meta http-equiv="refresh" content="0; url={target}">
<script>location.replace({target_js});</script>
</head>
<body>
<p><a href="{target}">{title}</a></p>
</body>
</html>
"""


def build_share_pages(posts):
    keep = set()
    for p in posts:
        slug = re.sub(r'[^\w.-]', '', p['slug'])
        image = abs_url(p.get('image') or DEFAULT_IMAGE)
        for lang in ('ko', 'en'):
            title = plain(p.get('title_en') if lang == 'en' and p.get('title_en') else p.get('title'))
            desc = plain(p.get('summary_en') if lang == 'en' and p.get('summary_en') else p.get('summary'))
            rel = f'p/{slug}.html' if lang == 'ko' else f'p/en/{slug}.html'
            target_rel = f'post.html?id={slug}' + ('&lang=en' if lang == 'en' else '')
            up = '../' if lang == 'ko' else '../../'
            target = up + target_rel
            write(rel, SHARE_TEMPLATE.format(
                lang=lang, title=esc(title), desc=esc(desc), locale='en_US' if lang == 'en' else 'ko_KR',
                canonical=esc(abs_url(target_rel)), share_url=esc(abs_url(rel)), image=esc(image),
                date=esc(p.get('date', '')), target=esc(target), target_js=json.dumps(target)))
            keep.add(rel)
    # 블로그에서 빠진 글의 공유 페이지는 지운다
    for sub in ('p', 'p/en'):
        d = os.path.join(ROOT, sub)
        if not os.path.isdir(d):
            continue
        for name in os.listdir(d):
            rel = f'{sub}/{name}'
            if name.endswith('.html') and rel not in keep:
                os.remove(os.path.join(ROOT, rel))


# ---------------------------------------------------------------- RSS
def build_feed(posts):
    def rfc822(date):
        try:
            d = datetime.strptime(str(date)[:10], '%Y-%m-%d').replace(hour=9, tzinfo=KST)
        except ValueError:
            d = datetime.now(KST)
        return d.strftime('%a, %d %b %Y %H:%M:%S +0900')

    items = sorted(posts, key=lambda p: str(p.get('date', '')), reverse=True)[:30]
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">',
           '<channel>',
           '  <title>CRCIV 블로그</title>',
           f'  <link>{BASE}blog.html</link>',
           f'  <atom:link href="{BASE}feed.xml" rel="self" type="application/rss+xml"/>',
           '  <description>인천대학교 매개체감염병연구소(CRCIV) 연구팀의 논문 리뷰와 연구 소식</description>',
           '  <language>ko</language>',
           f'  <lastBuildDate>{rfc822(items[0].get("date") if items else today())}</lastBuildDate>']
    for p in items:
        url = f'{BASE}post.html?id={p["slug"]}'
        out += ['  <item>',
                f'    <title>{esc(plain(p.get("title")))}</title>',
                f'    <link>{esc(url)}</link>',
                f'    <guid isPermaLink="true">{esc(url)}</guid>',
                f'    <pubDate>{rfc822(p.get("date"))}</pubDate>',
                f'    <category>{esc(p.get("category_ko") or p.get("category") or "")}</category>',
                f'    <description>{esc(plain(p.get("summary")))}</description>',
                '  </item>']
    out += ['</channel>', '</rss>']
    write('feed.xml', '\n'.join(out) + '\n')


# ---------------------------------------------------------------- sitemap
def build_sitemap(posts):
    # 날짜가 매일 바뀌어 불필요한 변경이 생기지 않도록, 가장 최근 글의 날짜를 기준으로 삼는다
    dates = [str(p.get('date'))[:10] for p in posts if re.match(r'\d{4}-\d{2}-\d{2}', str(p.get('date', '')))]
    d = max(dates) if dates else today()
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']

    def url(loc, prio, alts=None, lastmod=d):
        out.append('  <url>')
        out.append(f'    <loc>{esc(loc)}</loc>')
        for lang, href in (alts or []):
            out.append(f'    <xhtml:link rel="alternate" hreflang="{lang}" href="{esc(href)}"/>')
        out.append(f'    <lastmod>{lastmod}</lastmod>')
        out.append(f'    <priority>{prio}</priority>')
        out.append('  </url>')

    for page, prio in PAGES:
        ko = BASE + page
        en = ko + '?lang=en'
        alts = [('ko', ko), ('en', en), ('x-default', ko)]
        url(ko, prio, alts)
        url(en, round(prio - 0.1, 1), alts)

    for p in sorted(posts, key=lambda p: str(p.get('date', '')), reverse=True):
        ko = f'{BASE}post.html?id={p["slug"]}'
        en = ko + '&lang=en'
        alts = [('ko', ko), ('en', en), ('x-default', ko)]
        lastmod = str(p.get('date') or d)[:10]
        if not re.match(r'\d{4}-\d{2}-\d{2}$', lastmod):
            lastmod = d
        url(ko, 0.6, alts, lastmod)
        url(en, 0.5, alts, lastmod)

    nl = (load('newsletter_data.json', {}) or {}).get('items', [])
    for x in sorted(nl, key=lambda x: -int(x.get('issue', 0))):
        if x.get('english'):
            url(f'{BASE}newsletter-issue.html?issue={x["issue"]}&lang=en', 0.5)

    out.append('</urlset>')
    write('sitemap.xml', '\n'.join(out) + '\n')


def build():
    posts = blog_posts()
    build_share_pages(posts)
    build_feed(posts)
    build_sitemap(posts)
    return len(posts)


if __name__ == '__main__':
    n = build()
    print(f'sitemap.xml, feed.xml, 공유 페이지 {n}편 갱신')
