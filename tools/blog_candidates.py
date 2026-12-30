#!/usr/bin/env python3
"""
블로그 글로 만들 소재 후보를 찾습니다(/blog-queue 명령이 사용).

    python3 tools/blog_candidates.py          # 사람이 읽는 목록
    python3 tools/blog_candidates.py --json   # 기계용 JSON

1) 리뷰 목록(_blog/review_plan.json): 출판 순서대로 정리한 연구실 논문 중 아직 쓰지 않은 것(위에서부터)
2) 새 논문: 중점연구소 과제번호를 사사한 논문 + 소속에 매개체감염병연구소(인천대)가 적힌 논문
   + 권형욱 교수 논문(최근 2년) 중 리뷰 목록에 없고 아직 리뷰하지 않은 것(목록 작성 이후 나온 논문은 우선 리뷰).
   소속만 맞고 권형욱 교수가 저자가 아닌 논문(연구소 다른 연구실 논문)은 블로그 후보가 아니라
   '논문 목록에 없는 연구소 논문'(site_missing)으로만 알려 줍니다.
3) 뉴스레터: 영문 번역까지 끝난 호 중 아직 블로그 글로 만들지 않은 호
"리뷰함"은 게시된 글(blog_data.json의 doi)·초안 메타데이터·대기열·sources_done 의 DOI로 판단합니다.
(본문 참고문헌에 인용된 DOI는 세지 않습니다.)
"""
import glob
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AWARD = '2020R1A6A1A03041954'
TOPIC = re.compile(r'bee|apis|mosquito|insect|vector|culex|aedes|anopheles|wolbachia|honey|pollen|tick|culicoides|'
                   r'olfact|entomolog|lepidoptera|arthropod|malaria|pest|varroa|tropilaelaps|spider', re.I)
UA = {'User-Agent': 'crciv-homepage-sync/1.0'}
# 소속 표기: "Convergence Research Center for Insect Vectors, Incheon National University" 등.
# 다른 기관의 'insect vector' 부서를 잘못 잡지 않도록 같은 소속 문자열 안에 인천이 함께 있어야 한다
AFF_QUERY = 'Convergence Research Center for Insect Vectors Incheon National University'
AFF_MATCH = re.compile(r'(insect vector|매개체\s*감염병).*(incheon|인천)|(incheon|인천).*(insect vector|매개체\s*감염병)', re.I)


def load(path, default):
    try:
        with open(os.path.join(ROOT, path), encoding='utf-8') as f:
            return json.load(f)
    except (OSError, ValueError):
        return default


def crossref(params):
    url = 'https://api.crossref.org/works?' + urllib.parse.urlencode(params)
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
            return json.load(r)['message']['items']
    except urllib.error.URLError as e:
        # macOS 파이썬의 인증서 설정 문제 등: curl로 다시 시도
        if 'CERTIFICATE' not in str(e):
            raise
        out = subprocess.run(['curl', '-fsS', '-m', '60', '-A', UA['User-Agent'], url],
                             capture_output=True, text=True, check=True).stdout
        return json.loads(out)['message']['items']


def covered_dois():
    dois = set()
    for f in glob.glob(os.path.join(ROOT, '_blog', 'drafts', '*.json')):
        with open(f, encoding='utf-8') as fh:
            doi = json.load(fh).get('doi')
        if doi:
            dois.add(str(doi).lower())
    q = load('_blog/queue.json', {})
    dois |= {str(x.get('doi', '')).lower() for x in q.get('items', []) if x.get('doi')}
    dois |= {d.lower() for d in q.get('sources_done', {}).get('dois', [])}
    for p in load('blog_data.json', {}).get('items', []):
        if p.get('doi'):
            dois.add(str(p['doi']).lower())
    return dois


def newsletter_candidates():
    q = load('_blog/queue.json', {})
    done = set(q.get('sources_done', {}).get('newsletter_issues', []))
    out = []
    for x in sorted(load('newsletter_data.json', {}).get('items', []), key=lambda x: x['issue']):
        if x['issue'] in done:
            continue
        en = os.path.join(ROOT, 'newsletter', 'en', f"{x['issue']:03d}.json")
        arts = []
        if os.path.exists(en):
            with open(en, encoding='utf-8') as f:
                arts = [{'section': a.get('section', ''), 'title': a.get('title', '')} for a in json.load(f).get('articles', [])]
        out.append({'issue': x['issue'], 'year': x['year'], 'month': x['month'], 'topic': x.get('topic'),
                    'pdf': x.get('file'), 'english': os.path.exists(en), 'articles': arts})
    return out


def paper_candidates():
    since = f'{date.today().year - 2}-01-01'
    found = {}
    batches = [
        {'filter': f'award.number:{AWARD}', 'rows': 200},
        {'query.author': 'Hyung Wook Kwon', 'filter': f'from-pub-date:{since},type:journal-article', 'rows': 200},
        {'query.affiliation': AFF_QUERY, 'filter': f'from-pub-date:{since},type:journal-article', 'rows': 200},
    ]
    for params in batches:
        try:
            items = crossref(params)
        except Exception as e:  # 네트워크 오류는 후보 없음으로 처리
            print(f'Crossref 조회 실패: {e}', file=sys.stderr)
            continue
        for it in items:
            authors = [f"{a.get('given', '')} {a.get('family', '')}".strip() for a in it.get('author', [])]
            if 'query.author' in params and not any(re.search(r'Kwon', a) and re.search(r'Hyung|H\.? ?W', a) for a in authors):
                continue
            aff_list = [af.get('name', '') for au in it.get('author', []) for af in au.get('affiliation', [])]
            affs = ' '.join(aff_list)
            crciv_aff = any(AFF_MATCH.search(a) for a in aff_list)
            if 'query.affiliation' in params and not crciv_aff:
                continue
            doi = it['DOI'].lower()
            parts = (it.get('issued', {}).get('date-parts') or [[None]])[0]
            prev = found.get(doi, {})
            found[doi] = {
                'doi': doi,
                'title': (it.get('title') or [''])[0],
                'journal': (it.get('container-title') or [''])[0],
                'date': '-'.join(f'{p:02d}' if i else str(p) for i, p in enumerate(parts) if p),
                'first_author': authors[0] if authors else '',
                'kwon_author': any(re.search(r'Kwon', a) and re.search(r'Hyung|H\.? ?W', a) for a in authors),
                'award': prev.get('award', False) or 'award.number' in str(params.get('filter', '')),
                'crciv_aff': prev.get('crciv_aff', False) or crciv_aff,
                'type': it.get('type'),
                'incheon': 'incheon' in affs.lower(),
            }
    covered = covered_dois()
    src = open(os.path.join(ROOT, 'assets', 'js', 'publications_data.js'), encoding='utf-8').read().lower()
    out = []
    for doi, x in found.items():
        x['on_site'] = doi in src
        if doi in covered or x['type'] not in ('journal-article', None):
            continue
        if re.match(r'(correction|erratum|retraction)', x['title'], re.I):  # 정정 공고는 리뷰 대상이 아님
            continue
        # 연구소 다른 연구실 논문(소속만 맞고 권형욱 교수가 저자가 아님)은 블로그 후보에서 뺀다
        if x['crciv_aff'] and not x['award'] and not x['kwon_author']:
            continue
        # 동명이인(다른 분야의 같은 이름) 논문 걸러내기: 사사·논문 목록·인천대 소속·곤충 관련 제목 중 하나는 맞아야 함
        if not (x['award'] or x['on_site'] or x['incheon'] or TOPIC.search(x['title'])):
            continue
        out.append(x)
    out.sort(key=lambda x: x['date'], reverse=True)
    # 논문 목록(publications_data.js)에 아직 없는 연구소 논문: 사사 또는 소속이 확인된 것
    missing = [x for x in found.values() if not x['on_site'] and (x['award'] or x['crciv_aff'])
               and x['date'][:4] >= '2020'  # 대학중점연구소 지정(2020년) 이후 논문만 연구소 논문
               and x['type'] in ('journal-article', None)
               and not re.match(r'(correction|erratum|retraction)', x['title'], re.I)]
    missing.sort(key=lambda x: x['date'], reverse=True)
    return out, missing


def plan_candidates():
    plan = load('_blog/review_plan.json', {})
    covered = covered_dois()
    return [dict(p, order=i) for i, p in enumerate(plan.get('papers', []), 1) if p['doi'].lower() not in covered]


def main():
    plan = plan_candidates()
    in_plan = {p['doi'].lower() for p in load('_blog/review_plan.json', {}).get('papers', [])}
    excluded = {e.get('doi', '').lower() for e in load('_blog/review_plan.json', {}).get('excluded', [])}
    cands, missing = paper_candidates()
    papers = [x for x in cands if x['doi'] not in in_plan and x['doi'] not in excluded]
    src = open(os.path.join(ROOT, 'assets', 'js', 'publications_data.js'), encoding='utf-8').read()
    pubs = json.loads(src[src.index('['):src.rindex(']') + 1])
    snbl = {str(p.get('doi', '')).lower() for p in pubs if 'SNBL' in p.get('labs', [])}
    for x in papers:
        x['snbl'] = x['doi'] in snbl
    papers.sort(key=lambda x: (not x['snbl'], x['date']))
    res = {'plan': plan, 'newsletters': newsletter_candidates(), 'papers': papers, 'site_missing': missing}
    if '--json' in sys.argv:
        print(json.dumps(res, ensure_ascii=False, indent=2))
        return
    print(f"== 리뷰 목록에서 아직 쓰지 않은 논문 {len(plan)}편 (위에서부터 차례로)")
    for x in plan[:12]:
        print(f"  #{x['order']} {x['date']} {x['venue'][:30]} | {x['title'][:70]} | {x['doi']} [{x['area']}]")
    if len(plan) > 12:
        print(f"  … 외 {len(plan) - 12}편")
    print(f"== 아직 글로 만들지 않은 뉴스레터 {len(res['newsletters'])}호")
    for x in res['newsletters']:
        print(f"  {x['issue']}호 {x['year']}.{x['month']:02d} {x['topic']} (영문 {'있음' if x['english'] else '없음'}, 기사 {len(x['articles'])}건)")
    print(f"== 리뷰 목록 밖의 새 논문 {len(res['papers'])}편 (연구실 논문이면 우선 리뷰, 아니면 판단)")
    for x in res['papers']:
        tag = ('연구실 ' if x['snbl'] else '') + ('사사' if x['award'] else '') + (' 권형욱' if x['kwon_author'] else '') + ('' if x['on_site'] else ' 논문목록에없음')
        print(f"  {x['date']} {x['journal'][:30]} | {x['title'][:70]} | {x['doi']} [{tag.strip()}]")
    print(f"== 논문 목록에 없는 연구소 논문 {len(missing)}편 (사사·소속 확인, CRCIV 탭에 추가)")
    for x in missing:
        why = '사사' if x['award'] else '소속'
        print(f"  {x['date']} {x['journal'][:30]} | {x['title'][:70]} | {x['doi']} [{why}]")


if __name__ == '__main__':
    main()
