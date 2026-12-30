#!/usr/bin/env python3
"""홈페이지 데이터 점검.

모든 데이터 파일이 읽히는지, 필수 항목이 비었는지, 중복·형식 오류·없는 파일 경로가 있는지 확인합니다.
오류가 있으면 종료 코드 1을 돌려줍니다(GitHub Actions에서 푸시마다 실행).

실행: python3 tools/validate.py
"""
import collections
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

errors, warnings = [], []
err = errors.append
warn = warnings.append


def load_json(path):
    try:
        with open(path, encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        err(f'{path}: JSON을 읽을 수 없음 ({e})')
        return None


def load_js_array(path, var):
    """`const var = [...];` 형태의 JS 파일에서 배열을 JSON으로 읽는다."""
    try:
        s = open(path, encoding='utf-8').read()
        if f'const {var}' not in s:
            err(f'{path}: const {var} 를 찾을 수 없음')
            return None
        return json.loads(s[s.index('['):s.rindex(']') + 1])
    except Exception as e:
        err(f'{path}: 배열을 읽을 수 없음 ({e})')
        return None


def check_path(owner, p):
    if not p or not isinstance(p, str) or p.startswith(('http', '#', 'mailto:')):
        return
    p = p.split('?')[0].split('#')[0]
    if p.endswith('.html') and '?' in p:
        return
    if not os.path.exists(p):
        err(f'{owner}: 파일 없음 → {p}')


DATE = re.compile(r'^\d{4}(-\d{2}(-\d{2})?)?$')
PERIOD = re.compile(r'^\d{4}-\d{2}-\d{2}~\d{4}-\d{2}-\d{2}$')
DOI = re.compile(r'^10\.\d{4,9}/\S+$')

# --- 논문 ---
pubs = load_js_array('assets/js/publications_data.js', 'publicationsData') or []
seen_doi, seen_title = collections.Counter(), collections.Counter()
for i, p in enumerate(pubs):
    tag = f'publications[{i}] "{str(p.get("title", ""))[:40]}"'
    if not p.get('title'):
        err(f'{tag}: 제목 없음')
    if not isinstance(p.get('year'), int):
        err(f'{tag}: year가 숫자가 아님')
    if p.get('date') and not DATE.match(str(p['date'])):
        err(f'{tag}: date 형식 오류 {p["date"]}')
    if not set(p.get('labs') or []) <= {'SNBL', 'CRCIV'} or not p.get('labs'):
        err(f'{tag}: labs 값 오류 {p.get("labs")}')
    if 'CRCIV' in (p.get('labs') or []) and isinstance(p.get('year'), int) and p['year'] < 2020:
        err(f'{tag}: 연구소 지정(2020년) 이전 논문에 CRCIV 표시')
    if p.get('category') not in {'Sensory', 'Vector Control', 'Genomics', 'Biosensors', 'Ecology', 'Collaborative'}:
        err(f'{tag}: category 값 오류 {p.get("category")}')
    doi = p.get('doi') or '#'
    if doi != '#':
        if not DOI.match(doi):
            err(f'{tag}: DOI 형식 오류 {doi}')
        seen_doi[doi.lower()] += 1
    else:
        warn(f'{tag}: DOI 없음')
    seen_title[re.sub(r'[^a-z0-9가-힣]', '', re.sub(r'<[^>]+>|\*', '', str(p.get('title', '')).lower()))] += 1
for d, n in seen_doi.items():
    if n > 1:
        err(f'publications: DOI 중복 {d} ({n}회)')
for t, n in seen_title.items():
    if n > 1 and t:
        err(f'publications: 제목 중복 "{t[:40]}" ({n}회)')

# --- 과제 ---
proj = load_json('projects_data.json') or {}
for i, x in enumerate(proj.get('items', [])):
    tag = f'projects[{i}] "{x.get("title", "")[:40]}"'
    if not x.get('title'):
        err(f'{tag}: 제목 없음')
    if not PERIOD.match(x.get('period', '')):
        warn(f'{tag}: 기간 형식 오류 "{x.get("period")}"')

# --- 팀 ---
team = load_json('team_data.json') or {}
for group, members in team.items():
    for m in (members if isinstance(members, list) else [members]):
        if isinstance(m, dict):
            check_path(f'team.{group} {m.get("name_en") or m.get("name")}', m.get('image'))

# --- 블로그·뉴스·뉴스레터 ---
blog = load_json('blog_data.json') or {}
for x in blog.get('items', []):
    check_path(f'blog "{x.get("title", "")[:30]}"', x.get('image'))
    if x.get('file'):
        check_path(f'blog "{x.get("title", "")[:30]}"', x.get('file'))
slugs = collections.Counter(x.get('slug') for x in blog.get('items', []))
for sl, c in slugs.items():
    if sl and c > 1:
        err(f'blog: 같은 slug가 {c}번 → {sl}')
for x in blog.get('items', []):
    sl = x.get('slug')
    if sl and str(x.get('link', '')).startswith('post.html'):
        check_path(f'blog {sl}', f'assets/posts/{sl}.md')
        for f in (f'assets/posts/{sl}.md', f'assets/posts/en/{sl}.md'):
            if os.path.exists(f):
                for src in re.findall(r'src="(assets/img/blog/[^"]+)"', open(f, encoding='utf-8').read()):
                    check_path(f'blog {sl} 그림', src)
        if x.get('en'):
            check_path(f'blog {sl}', f'assets/posts/en/{sl}.md')
        if not DATE.match(str(x.get('date', ''))):
            warn(f'blog {sl}: 날짜 형식이 YYYY-MM-DD가 아님 ({x.get("date")})')

# --- 블로그 대기열 ---
queue = load_json('_blog/queue.json') if os.path.exists('_blog/queue.json') else None
if queue is not None:
    for x in queue.get('items', []):
        sl = x.get('slug')
        if not sl:
            err('_blog/queue.json: slug 없는 항목')
            continue
        if x.get('status') not in ('queued', 'draft'):
            err(f'_blog/queue.json {sl}: status는 queued 또는 draft')
        if sl in slugs:
            err(f'_blog/queue.json {sl}: 이미 게시된 글')
        check_path(f'대기열 {sl}', f'_blog/drafts/{sl}.md')
        for f in (f'_blog/drafts/{sl}.md', f'_blog/drafts/{sl}.en.md'):
            if os.path.exists(f):
                for src in re.findall(r'src="(assets/img/blog/[^"]+)"', open(f, encoding='utf-8').read()):
                    check_path(f'대기열 {sl} 그림', src.replace(f'assets/img/blog/{sl}/', f'_blog/drafts/{sl}/'))
        for k in ('title', 'summary', 'category_ko'):
            if not x.get(k):
                err(f'_blog/queue.json {sl}: {k} 없음')
    n_q = sum(1 for x in queue.get('items', []) if x.get('status') == 'queued')
    if n_q < 3 and not queue.get('paused'):
        warn(f'블로그 대기열에 게시 대기 글이 {n_q}편뿐입니다(/blog-queue로 채우기)')
news = load_json('news_data.json') or {}
for x in news.get('items', []):
    check_path(f'news "{x.get("title", "")[:30]}"', x.get('image'))
nl = load_json('newsletter_data.json') or {}
issues = collections.Counter()
for x in nl.get('items', []):
    issues[x.get('issue')] += 1
    check_path(f'newsletter {x.get("issue")}호', x.get('file'))
    check_path(f'newsletter {x.get("issue")}호', x.get('cover'))
for n, c in issues.items():
    if c > 1:
        err(f'newsletter: {n}호 중복')

# --- 영어 번역 사전 키 짝 맞춤 ---
lab = open('assets/js/lab_info.js', encoding='utf-8').read()
blocks = re.findall(r'translations:\s*\{(.*?)\n        \}', lab, re.S)
if len(blocks) == 2:
    ko, en = (set(re.findall(r'^\s*([A-Za-z0-9_]+)\s*:', b, re.M)) for b in blocks)
    for k in sorted(ko - en):
        warn(f'lab_info.js: 영어 번역 없음 → {k}')
    for k in sorted(en - ko):
        warn(f'lab_info.js: 한국어 번역 없음 → {k}')

print(f'논문 {len(pubs)}편, 과제 {len(proj.get("items", []))}건, 뉴스레터 {len(nl.get("items", []))}호 점검')
for w in warnings:
    print('경고:', w)
for e in errors:
    print('오류:', e)
print(f'오류 {len(errors)}건, 경고 {len(warnings)}건')
sys.exit(1 if errors else 0)
