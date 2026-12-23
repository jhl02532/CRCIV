---
name: blog-queue
description: CRCIV 홈페이지 블로그의 게시 대기열을 채웁니다. 연구실 논문 리뷰 목록(출판 순서)의 다음 논문, 새로 나온 연구실 논문, 새 뉴스레터 기사로 한국어·영어 글을 쓰고 _blog/queue.json에 넣은 뒤 커밋·푸시합니다. "블로그 대기열 채워줘", "/blog-queue", "블로그 글 만들어줘", 대기열 부족 알림을 받았을 때 사용합니다. 매주 월요일 09:00 GitHub Actions가 대기열에서 한 편씩 자동 게시합니다.
---

# 블로그 대기열 채우기

매주 월요일 09:00(KST)에 `.github/workflows/blog-weekly.yml`이 `_blog/queue.json`의 맨 위 글을 한 편 게시한다.
이 명령은 그 대기열이 마르지 않게 한 달에 한 번 채운다. 사용자가 검토하지 않아도 되도록, 정확성 규칙을 스스로 지킨다.

## 0. 시작
1. `_blog/guidelines.md`를 끝까지 읽는다. **이 지침이 아래 기본 규칙보다 우선한다.**
   - 지침 머리의 상태가 "작성 중"이면 새 글을 모두 `--draft`로 넣는다(자동 게시 안 됨). "확정"이면 `queued`로 넣는다.
   - 상태가 "확정"인데 `_blog/queue.json`의 `"paused"`가 `true`이면 `false`로 바꾼다.
2. `git pull --ff-only git@github.com:jhl02532/CRCIV.git main` 으로 최신 상태를 받는다(Actions가 매주 커밋한다).
3. 게시된 글 2편을 문체 표본으로 읽는다: `assets/posts/review_paper10_CulexWolbachia2026.md`(그림 포함 표본)와 최근 게시된 다른 리뷰 하나, 칼럼이 있으면 칼럼 하나.

## 1. 소재 고르기
`python3 tools/blog_candidates.py` 로 후보를 본다.
- **목표:** 게시 대기(queued+draft) 글이 8편이 되도록, 한 번에 최대 6편까지 쓴다.
- **우선순위:** 지침 5절을 따른다.
  1. "리뷰 목록 밖의 새 논문" 중 **연구실(SNBL) 논문**(`assets/js/publications_data.js`에서 labs에 SNBL, 또는 권형욱 교수 교신·연구실 구성원 1저자). 쓰고 나면 `_blog/review_plan.json`의 `papers` 끝에 출판일과 함께 추가한다.
  2. "리뷰 목록에서 아직 쓰지 않은 논문"을 **위에서부터 순서대로**(#번호 순). 건너뛰지 않는다. 전문도 초록도 읽을 수 없는 논문만 건너뛰고, 그 사유를 그 항목의 `skip`에 적는다.
  3. 새 뉴스레터 기사는 한 번에 1~2편까지, 대기열에서 논문 리뷰 3~4편마다 한 편꼴로 끼워 넣는다.
- 목록 밖 논문 중 연구소 다른 연구팀 논문, 동명이인 논문(다른 분야의 같은 이름), 목록의 `excluded` 논문은 쓰지 않는다.

## 2. 글 쓰기
글마다 `_blog/drafts/`에 파일 세 개를 만든다. 여러 편이면 글마다 하위 에이전트를 하나씩 병렬로 띄워도 된다(각자 자기 파일만 쓰게 한다).

- `<slug>.md` 한국어 본문, `<slug>.en.md` 영어 본문(같은 구성의 충실한 번역), `<slug>.json` 메타데이터
- **slug 규칙**
  - 논문 리뷰: `review_<출판연도>_<영문짧은이름>` (예: `review_2006_AnophelesProboscisOlfaction`)
  - 감염병 칼럼: `column_NNN_짧은이름` (NNN = 뉴스레터 호수)
  - 연구소 소식 모음: `news_NNN_YYYYMM`
- **메타데이터 키:** slug, title, title_en, summary(한국어 1~2문장), summary_en, category_ko(모기·매개체 / 꿀벌 / AI·센서 / 감염병 칼럼 / 연구소 소식), category(영문, 자동으로 맞춰짐), tags(영문 4개, 밑줄 연결), source("paper" 또는 "newsletter"), 논문이면 doi·paper_date, 뉴스레터면 newsletter_issue, 초록만 읽었으면 note에 그 사실.

### 논문 리뷰
- 하위 에이전트에게 맡길 때는 이 저장소의 `_blog/guidelines.md`, 승인된 문체 표본(게시된 `assets/posts/review_*` 두 편), 위 slug·메타데이터 규칙, 그림 규칙(지침 2-1)을 그대로 전달한다.
- Crossref(`curl -A "crciv-homepage-sync/1.0" https://api.crossref.org/works/<DOI>`)로 저자·권·논문번호·날짜를 확인하고, 전문은 출판사 페이지나 Europe PMC에서 읽는다. 개인정보를 요청에 넣지 않는다.
- **정확성:** 수치·종명·방법·결과는 논문에 있는 것만. 저자가 하지 않은 해석이나 "최초" 주장 금지. 저자가 밝힌 한계는 유지.
- 전문을 못 읽으면 초록 범위로만 쓰고 `note`에 남긴다. 지침이 허용하지 않으면 그 논문은 건너뛴다.
- 구성과 분량은 지침 2절.
- **그림:** 지침 2-1에 따라 라이선스를 직접 확인한다. CC BY 계열이면 핵심 그림 1~2개를 `_blog/drafts/<slug>/figN.jpg`로 받아 넣고, 아니면 넣지 않고 원문 그림 링크를 둔다. 받은 그림은 열어서 맞는 그림인지 확인한다. 게시할 때 그림 폴더는 자동으로 `assets/img/blog/<slug>/`로 옮겨진다.

### 뉴스레터 기사
- 한국어 원문: `python3 tools/newsletter_text.py <호수>`. 영어: `newsletter/en/<호수 3자리>.json`의 articles.
- 칼럼은 원문 사실만으로 블로그 길이로 다듬는다. 연구소 소식은 그 달의 학회·수상·협약·현장 활동을 한 편으로 묶는다.
- 원문에 있는 개인 연락처(이메일·전화)는 옮기지 않는다.
- SNBL 논문 게재 소식은 따로 논문 리뷰로 쓰므로 연구소 소식에서는 한 줄로만 언급한다.

## 3. 대기열에 넣기
글마다:
```bash
python3 tools/blog_queue_add.py <slug>          # 지침이 "확정"일 때
python3 tools/blog_queue_add.py <slug> --draft  # 지침이 "작성 중"일 때
```
대표 이미지(<slug>.jpg)는 자동으로 만들어진다. 다 넣었으면 `python3 tools/validate.py`가 오류 0건인지 확인한다.
뉴스레터 한 호에서 쓸 기사가 없었다면 `_blog/queue.json`의 `sources_done.newsletter_issues`에 그 호수를 직접 추가해 다시 후보에 오르지 않게 한다.

## 4. 반영
```bash
git add _blog
git commit -m "blog: 대기열에 N편 추가"
git push git@github.com:jhl02532/CRCIV.git main
```
커밋 메시지 끝에는 이 세션의 공동 작성자 표기를 붙인다.

## 5. 보고
쓴 글의 제목·분류·소재(논문 DOI 또는 뉴스레터 호수), 초록만 읽은 글, 건너뛴 후보와 이유, 남은 대기 글 수, 다음 게시 예정 글을 짧게 알린다.

## 참고
- 게시 순서는 `_blog/queue.json`의 `items` 순서다. 순서를 바꾸려면 배열 순서를 바꾼다.
- 특정 글을 바로 게시: GitHub Actions의 "Weekly blog post"를 수동 실행하거나 `python3 tools/blog_publish.py --slug <slug>` 후 커밋·푸시.
- 자동 게시를 멈추려면 `_blog/queue.json`의 `"paused": true`.
