---
name: blog-queue
description: CRCIV 홈페이지 블로그의 게시 대기열을 채웁니다. 새 뉴스레터 기사와 아직 리뷰하지 않은 연구실·중점연구소 논문으로 한국어·영어 글을 쓰고 _blog/queue.json에 넣은 뒤 커밋·푸시합니다. "블로그 대기열 채워줘", "/blog-queue", "블로그 글 만들어줘", 대기열 부족 알림을 받았을 때 사용합니다. 매주 월요일 09:00 GitHub Actions가 대기열에서 한 편씩 자동 게시합니다.
---

# 블로그 대기열 채우기

매주 월요일 09:00(KST)에 `.github/workflows/blog-weekly.yml`이 `_blog/queue.json`의 맨 위 글을 한 편 게시한다.
이 명령은 그 대기열이 마르지 않게 한 달에 한 번 채운다. 사용자가 검토하지 않아도 되도록, 정확성 규칙을 스스로 지킨다.

## 0. 시작
1. `_blog/guidelines.md`를 끝까지 읽는다. **이 지침이 아래 기본 규칙보다 우선한다.**
   - 지침 머리의 상태가 "작성 중"이면 새 글을 모두 `--draft`로 넣는다(자동 게시 안 됨). "확정"이면 `queued`로 넣는다.
   - 상태가 "확정"인데 `_blog/queue.json`의 `"paused"`가 `true`이면 `false`로 바꾼다.
2. `git pull --ff-only git@github.com:jhl02532/CRCIV.git main` 으로 최신 상태를 받는다(Actions가 매주 커밋한다).
3. 기존 글 2편을 문체 표본으로 읽는다: 최근 게시된 `assets/posts/review_paper1*.md` 중 하나와 칼럼이 있으면 칼럼 하나.

## 1. 소재 고르기
`python3 tools/blog_candidates.py` 로 후보를 본다.
- **목표:** 게시 대기(queued+draft) 글이 8편이 되도록, 한 번에 최대 6편까지 쓴다.
- **우선순위:** 지침 5절을 따른다. 기본값은 ① 연구실(SNBL) 구성원이 저자인 새 논문 ② 새 뉴스레터의 감염병 칼럼 ③ 새 뉴스레터의 연구소 소식 모음 ④ 중점연구소 사사 논문 중 다른 연구팀 논문.
- 논문 후보 목록에는 동명이인 논문이 섞일 수 있다. 저자에 권형욱 교수(Hyung Wook Kwon, 인천대)가 있거나 과제번호 2020R1A6A1A03041954를 사사한 것만 쓴다. 의심되면 쓰지 않는다.
- 같은 달 대기열에 같은 분류가 몰리지 않게 섞는다.

## 2. 글 쓰기
글마다 `_blog/drafts/`에 파일 세 개를 만든다. 여러 편이면 글마다 하위 에이전트를 하나씩 병렬로 띄워도 된다(각자 자기 파일만 쓰게 한다).

- `<slug>.md` 한국어 본문, `<slug>.en.md` 영어 본문(같은 구성의 충실한 번역), `<slug>.json` 메타데이터
- **slug 규칙**
  - 논문 리뷰: `review_paperNN_짧은이름연도` (NN은 `assets/posts/`와 `_blog/drafts/`에 있는 가장 큰 번호 + 1)
  - 감염병 칼럼: `column_NNN_짧은이름` (NNN = 뉴스레터 호수)
  - 연구소 소식 모음: `news_NNN_YYYYMM`
- **메타데이터 키:** slug, title, title_en, summary(한국어 1~2문장), summary_en, category_ko(모기·매개체 / 꿀벌 / AI·센서 / 감염병 칼럼 / 연구소 소식), category(영문, 자동으로 맞춰짐), tags(영문 4개, 밑줄 연결), source("paper" 또는 "newsletter"), 논문이면 doi·paper_date, 뉴스레터면 newsletter_issue, 초록만 읽었으면 note에 그 사실.

### 논문 리뷰
- Crossref(`curl -A "crciv-homepage-sync/1.0" https://api.crossref.org/works/<DOI>`)로 저자·권·논문번호·날짜를 확인하고, 전문은 출판사 페이지나 Europe PMC에서 읽는다. 개인정보를 요청에 넣지 않는다.
- **정확성:** 수치·종명·방법·결과는 논문에 있는 것만. 저자가 하지 않은 해석이나 "최초" 주장 금지. 저자가 밝힌 한계는 유지.
- 전문을 못 읽으면 초록 범위로만 쓰고 `note`에 남긴다. 지침이 허용하지 않으면 그 논문은 건너뛴다.
- 구성과 분량은 지침 2절.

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
