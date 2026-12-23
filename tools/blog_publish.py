#!/usr/bin/env python3
"""
블로그 대기열에서 다음 글 한 편을 게시합니다. 매주 월요일 09:00(KST)에 GitHub Actions가 실행합니다.

    python3 tools/blog_publish.py              # 다음 글 1편 게시
    python3 tools/blog_publish.py --dry-run    # 무엇이 게시될지만 출력
    python3 tools/blog_publish.py --slug X     # 특정 글을 바로 게시(대기 상태여야 함)

대기열: _blog/queue.json
  {
    "paused": false,                 # true면 아무것도 게시하지 않음
    "items": [ {slug, status: "queued"|"draft", ...메타데이터}, ... ],   # 위에서부터 순서대로 게시
    "sources_done": {"newsletter_issues": [...], "dois": [...]}       # 이미 글로 만든 소재(중복 방지)
  }
본문: _blog/drafts/<slug>.md(한국어), <slug>.en.md(영어, 선택), <slug>.jpg(대표 이미지, 선택), <slug>/figN.jpg(본문 그림, 선택)

게시하면 본문을 assets/posts/(영어는 assets/posts/en/), 이미지를 assets/img/blog/로 옮기고
blog_data.json 맨 위에 추가한 뒤 sitemap·RSS·공유 페이지를 다시 만듭니다.
GitHub Actions에서는 결과를 GITHUB_OUTPUT(published, remaining)으로 넘깁니다.
"""
import json
import math
import os
import re
import shutil
import sys
from datetime import datetime, timezone, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import build_seo  # noqa: E402

KST = timezone(timedelta(hours=9))
QUEUE = os.path.join(ROOT, '_blog', 'queue.json')
DRAFTS = os.path.join(ROOT, '_blog', 'drafts')
META_KEYS = ['title', 'title_en', 'summary', 'summary_en', 'category', 'category_ko', 'tags',
             'source', 'doi', 'paper_date', 'newsletter_issue', 'author', 'author_en']


def load(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def save(path, data):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write('\n')


def read_minutes(md_text):
    # 한국어 본문 기준 분당 약 500자
    chars = len(re.sub(r'\s+', '', md_text))
    return max(3, math.ceil(chars / 500))


def output(**kw):
    path = os.environ.get('GITHUB_OUTPUT')
    if path:
        with open(path, 'a', encoding='utf-8') as f:
            for k, v in kw.items():
                f.write(f'{k}={v}\n')


def main():
    dry = '--dry-run' in sys.argv
    want = sys.argv[sys.argv.index('--slug') + 1] if '--slug' in sys.argv else None

    queue = load(QUEUE)
    items = queue.get('items', [])
    queued = [x for x in items if x.get('status') == 'queued']
    if queue.get('paused'):
        print('대기열이 일시 정지 상태입니다(_blog/queue.json의 "paused"). 게시하지 않습니다.')
        output(published='', remaining=len(queued), paused='true')
        return
    if want:
        pick = next((x for x in queued if x['slug'] == want), None)
        if not pick:
            raise SystemExit(f'대기 중인 글 중에 {want}이(가) 없습니다.')
    else:
        pick = queued[0] if queued else None
    if not pick:
        print('게시할 글이 없습니다(대기열 비어 있음).')
        output(published='', remaining=0)
        return

    slug = re.sub(r'[^\w.-]', '', pick['slug'])
    md_ko = os.path.join(DRAFTS, f'{slug}.md')
    md_en = os.path.join(DRAFTS, f'{slug}.en.md')
    cover = os.path.join(DRAFTS, f'{slug}.jpg')
    if not os.path.exists(md_ko):
        raise SystemExit(f'본문 파일이 없습니다: _blog/drafts/{slug}.md')

    blog = load(os.path.join(ROOT, 'blog_data.json'))
    posts = blog.get('items', [])
    if any(p.get('slug') == slug for p in posts):
        raise SystemExit(f'이미 게시된 글입니다: {slug}')

    today = datetime.now(KST).strftime('%Y-%m-%d')
    with open(md_ko, encoding='utf-8') as f:
        minutes = read_minutes(f.read())
    post = {'id': max([int(p.get('id', 0)) for p in posts] + [0]) + 1, 'slug': slug}
    for k in META_KEYS:
        if pick.get(k) not in (None, '', []):
            post[k] = pick[k]
    post['date'] = today
    post['readTime'] = f'{minutes} min read'
    post['image'] = f'assets/img/blog/{slug}.jpg' if os.path.exists(cover) else pick.get('image', '')
    post['link'] = f'post.html?id={slug}'
    post['en'] = os.path.exists(md_en)

    print(f'게시: {slug} ({today}) - {post.get("title", "")}')
    remaining = len(queued) - 1
    if dry:
        print(f'(시험 실행) 남은 대기 글 {remaining}편')
        return

    os.makedirs(os.path.join(ROOT, 'assets', 'posts', 'en'), exist_ok=True)
    os.makedirs(os.path.join(ROOT, 'assets', 'img', 'blog'), exist_ok=True)
    shutil.move(md_ko, os.path.join(ROOT, 'assets', 'posts', f'{slug}.md'))
    if post['en']:
        shutil.move(md_en, os.path.join(ROOT, 'assets', 'posts', 'en', f'{slug}.md'))
    if os.path.exists(cover):
        shutil.move(cover, os.path.join(ROOT, 'assets', 'img', 'blog', f'{slug}.jpg'))
    figdir = os.path.join(DRAFTS, slug)
    if os.path.isdir(figdir):  # 본문 그림(_blog/drafts/<slug>/figN.jpg → assets/img/blog/<slug>/)
        dest = os.path.join(ROOT, 'assets', 'img', 'blog', slug)
        if os.path.isdir(dest):
            shutil.rmtree(dest)
        shutil.move(figdir, dest)
    meta_file = os.path.join(DRAFTS, f'{slug}.json')
    if os.path.exists(meta_file):
        os.remove(meta_file)

    blog['items'] = [post] + posts
    save(os.path.join(ROOT, 'blog_data.json'), blog)
    queue['items'] = [x for x in items if x is not pick]
    save(QUEUE, queue)
    build_seo.build()

    print(f'남은 대기 글 {remaining}편')
    output(published=slug, remaining=remaining)


if __name__ == '__main__':
    main()
