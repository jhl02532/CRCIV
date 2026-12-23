#!/usr/bin/env python3
"""
_blog/drafts/ 에 써 둔 글을 게시 대기열(_blog/queue.json) 맨 뒤에 넣습니다.

    python3 tools/blog_queue_add.py <slug>            # 바로 게시 대기(queued)
    python3 tools/blog_queue_add.py <slug> --draft    # 검토 전 초안(draft): 자동 게시하지 않음
    python3 tools/blog_queue_add.py --approve <slug>  # 초안을 게시 대기로 바꿈

필요한 파일: _blog/drafts/<slug>.md(한국어 본문), <slug>.json(메타데이터)
선택: <slug>.en.md(영어 본문). 대표 이미지(<slug>.jpg)가 없으면 자동으로 만듭니다.
메타데이터 필수 키: slug, title, title_en, summary, summary_en, category, category_ko, tags, source
  source가 "paper"(연구실 논문) 또는 "external"(다른 연구진의 동향·주요 논문)이면 doi, "newsletter"이면 newsletter_issue 도 넣습니다.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
QUEUE = os.path.join(ROOT, '_blog', 'queue.json')
DRAFTS = os.path.join(ROOT, '_blog', 'drafts')
REQUIRED = ['slug', 'title', 'title_en', 'summary', 'summary_en', 'category', 'category_ko', 'tags', 'source']
CATEGORIES = {'모기·매개체': 'Mosquitoes & Vectors', '꿀벌': 'Honey Bees', 'AI·센서': 'AI & Sensors',
              '감염병 칼럼': 'Disease Column', '연구소 소식': 'Center News', '연구 동향': 'Research Trends'}


def load_queue():
    if os.path.exists(QUEUE):
        with open(QUEUE, encoding='utf-8') as f:
            return json.load(f)
    return {'paused': False, 'items': [], 'sources_done': {'newsletter_issues': [], 'dois': []}}


def save_queue(q):
    with open(QUEUE, 'w', encoding='utf-8') as f:
        json.dump(q, f, ensure_ascii=False, indent=2)
        f.write('\n')


def add(slug, status):
    with open(os.path.join(DRAFTS, f'{slug}.json'), encoding='utf-8') as f:
        meta = json.load(f)
    missing = [k for k in REQUIRED if not meta.get(k)]
    if missing:
        raise SystemExit(f'{slug}.json에 없는 값: {", ".join(missing)}')
    if meta['category_ko'] not in CATEGORIES:
        raise SystemExit(f'category_ko는 다음 중 하나여야 합니다: {", ".join(CATEGORIES)}')
    meta['category'] = CATEGORIES[meta['category_ko']]
    if not os.path.exists(os.path.join(DRAFTS, f'{slug}.md')):
        raise SystemExit(f'본문이 없습니다: _blog/drafts/{slug}.md')
    if not os.path.exists(os.path.join(DRAFTS, f'{slug}.jpg')):
        import blog_cover
        blog_cover.make_cover(meta['title'], meta['category_ko'], os.path.join(DRAFTS, f'{slug}.jpg'),
                              seed=sum(map(ord, slug)))

    q = load_queue()
    q['items'] = [x for x in q['items'] if x.get('slug') != slug]
    q['items'].append(dict(meta, status=status))
    done = q.setdefault('sources_done', {'newsletter_issues': [], 'dois': []})
    if meta.get('doi') and meta['doi'].lower() not in [d.lower() for d in done.setdefault('dois', [])]:
        done['dois'].append(meta['doi'].lower())
    if meta.get('newsletter_issue'):
        n = int(meta['newsletter_issue'])
        if n not in done.setdefault('newsletter_issues', []):
            done['newsletter_issues'].append(n)
            done['newsletter_issues'].sort()
    save_queue(q)
    n_q = sum(1 for x in q['items'] if x.get('status') == 'queued')
    print(f'{slug}: {status} 로 추가 (게시 대기 {n_q}편)')


def approve(slug):
    q = load_queue()
    hit = [x for x in q['items'] if x.get('slug') == slug]
    if not hit:
        raise SystemExit(f'대기열에 없습니다: {slug}')
    hit[0]['status'] = 'queued'
    save_queue(q)
    print(f'{slug}: 게시 대기로 변경')


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if not args:
        raise SystemExit(__doc__)
    if '--approve' in sys.argv:
        approve(args[0])
    else:
        add(args[0], 'draft' if '--draft' in sys.argv else 'queued')
