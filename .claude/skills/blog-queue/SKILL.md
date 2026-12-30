---
name: blog-queue
description: CRCIV 홈페이지 블로그에 새 글을 씁니다. 리뷰하지 않은 연구실 논문(새로 나온 논문 포함)은 한국어·영어 리뷰를 써서 바로 게시하고, 그런 논문이 없으면 관련 분야 동향 논문이나 Nature·Science·Cell급 주요 논문 후보를 골라 사용자와 상의한 뒤 리뷰합니다. "/blog-queue", "블로그 글 써줘", "새 논문 리뷰 올려줘", GitHub의 "새 논문 리뷰 필요"·"블로그 글 상의" 알림을 받았을 때 사용합니다.
---

# 블로그 글 쓰기

운영 방식(2026-12-23 사용자 결정):
- **연구실 논문은 나오는 대로 바로 리뷰해서 게시한다.** 주 1회 대기열로 미루지 않는다.
- **새 연구실 논문이 없을 때는 사용자와 상의한다.** 관련 분야 동향 논문이나 NSC(Nature·Science·Cell 및 자매지)급 주요 논문 후보를 골라 보여 주고, 사용자가 고른 것만 리뷰한다. 사용자 확인 없이 외부 논문 리뷰를 게시하지 않는다.
- 매주 월요일 GitHub Actions(`.github/workflows/blog-weekly.yml`)가 새 논문을 찾아 "새 논문 리뷰 필요" 이슈를, 새 논문도 대기 글도 없으면 "블로그 글 상의" 이슈를 연다. 대기열(`_blog/queue.json`)에 글이 있으면 그 주에 한 편 게시한다(뉴스레터 기사 등 천천히 내보낼 글에 쓴다).

## 0. 시작
1. `git pull --ff-only git@github.com:jhl02532/CRCIV.git main` 으로 최신 상태를 받는다.
2. `_blog/guidelines.md`를 끝까지 읽는다. **이 지침이 아래 기본 규칙보다 우선한다.**
3. 문체 표본으로 게시된 리뷰 두 편을 읽는다: `assets/posts/review_paper10_CulexWolbachia2026.md`(그림 포함)와 최근 게시된 다른 리뷰 하나.
4. `python3 tools/blog_candidates.py` 로 후보를 본다.

## 1. 연구실 논문이 있을 때 → 바로 리뷰·게시
- 대상: "리뷰 목록에서 아직 쓰지 않은 논문"(`_blog/review_plan.json`) 전부, 그리고 "리뷰 목록 밖의 새 논문" 중 **연구실 논문**.
  - 연구실 논문 판단: 권형욱 교수(Hyung Wook Kwon, 인천대) 교신이거나 연구실 구성원(`team_data.json`, 졸업생 `alumni` 포함)이 1저자이고, 주제가 연구분야 페이지의 5개 분야(곤충 감각인지, 질병 매개체 제어, 비교 유전체학, 바이오센서 & AI, 기후변화 생태학 & 노화)에 맞는 것.
  - 연구소 논문 판단: 중점연구소 과제번호(2020R1A6A1A03041954)를 사사했거나, 저자 소속에 매개체감염병연구소(Convergence Research Center for Insect Vectors, 인천대)가 적힌 논문 중 대학중점연구소 지정(2020년) 이후에 나온 것. 연구실 논문이 아니면 CRCIV 탭에만 넣고 블로그 리뷰 대상은 아니다.
  - 연구실 논문이면 `_blog/review_plan.json`의 `papers` 끝에 출판일 순서로 추가한다. 아니면(다른 연구팀, 동명이인, 관심분야 밖) `excluded`에 사유와 함께 옮겨 다시 알림이 오지 않게 한다. 애매하면 사용자에게 묻는다.
  - 논문 목록(`assets/js/publications_data.js`)에 없는 연구실 논문이면 함께 추가한다(기존 항목과 같은 형식, labs에 SNBL·CRCIV).
  - 후보 목록 끝의 "논문 목록에 없는 연구소 논문"은 Crossref로 서지를 확인해 `labs: ["CRCIV"]`로 논문 목록에 추가한다(정정 공고·표지 그림은 제외).
- 여러 편이면 논문 1~2편마다 하위 에이전트를 하나씩 병렬로 띄운다(각자 자기 파일만 쓰게 한다). 에이전트에게는 2절의 규칙, 지침 파일, 문체 표본 경로를 그대로 전달한다.
- 다 쓰면 3절대로 바로 게시한다.

## 2. 글 쓰기 규칙
글마다 `_blog/drafts/`에 `<slug>.md`(한국어), `<slug>.en.md`(영어, 같은 구성의 충실한 번역), `<slug>.json`(메타데이터), 그림이 있으면 `<slug>/figN.jpg`.
- **slug:** 연구실 논문 `review_<출판연도>_<영문짧은이름>`, 외부 논문 `trend_<출판연도>_<영문짧은이름>`, 감염병 칼럼 `column_NNN_짧은이름`, 연구소 소식 `news_NNN_YYYYMM`.
- **메타데이터:** slug, doi, paper_date(YYYY-MM-DD), title, title_en, summary(한국어 1~2문장), summary_en, category_ko(모기·매개체 / 꿀벌 / AI·센서 / 연구 동향 / 감염병 칼럼 / 연구소 소식), category(영문, 자동 맞춤), tags(영문 4개, 밑줄 연결), source("paper" 연구실 논문 / "external" 외부 논문 / "newsletter"), 뉴스레터면 newsletter_issue, 초록만 읽었으면 note. 제목·요약에 별표(*) 금지.
- **자료:** Crossref(`curl -A "crciv-homepage-sync/1.0" https://api.crossref.org/works/<DOI>`)로 서지 사항, 전문은 출판사 페이지·PubMed Central·Europe PMC. 개인정보를 요청에 넣지 않는다. 유료벽·봇 차단·CAPTCHA는 우회하지 않는다.
- **정확성:** 수치·종명·방법·결과는 논문에 있는 것만. 저자가 하지 않은 해석, "최초" 주장 금지. 저자가 밝힌 한계 유지. 원문 안의 불일치는 본문·표 기준으로 쓰고 보고에 남긴다.
- **구성·분량:** 지침 2절. 외부 논문은 지침 2-2절.
- **그림:** 지침 2-1(라이선스를 직접 확인. CC BY 계열만 수록, 그 밖은 원문 그림 링크). 받은 그림은 열어서 확인한다.
- 뉴스레터 기사: 한국어 원문 `python3 tools/newsletter_text.py <호수>`, 영어 `newsletter/en/<호수 3자리>.json`. 원문 사실만, 개인 연락처는 옮기지 않는다.

## 3. 게시
글마다:
```bash
python3 tools/blog_queue_add.py <slug>             # 대기열에 넣고 대표 이미지 생성
python3 tools/blog_publish.py --slug <slug>        # 바로 게시(본문·그림 이동, blog_data·sitemap·RSS·공유 페이지 갱신)
```
여러 편을 한 번에 게시할 때는 **출판일이 오래된 논문부터** 게시한다(목록 맨 위에 최신 논문이 오도록).
천천히 내보낼 글(뉴스레터 기사 등)은 `blog_queue_add.py`만 하고 두면 매주 월요일 한 편씩 게시된다.
`python3 tools/validate.py`가 오류 0건인지 확인한 뒤:
```bash
git add -A _blog assets blog_data.json feed.xml sitemap.xml p
git commit -m "blog: <글 제목 요약> 게시"
git push git@github.com:jhl02532/CRCIV.git main
```
커밋 메시지 끝에는 이 세션의 공동 작성자 표기를 붙인다. 열려 있는 "새 논문 리뷰 필요" 이슈는 사용자에게 닫으라고 알린다.

## 4. 연구실 논문이 없을 때 → 사용자와 상의
1. 최근 3~6개월 사이 나온 논문에서 후보 5~8편을 고른다.
   - **동향 논문:** 연구실 5개 분야의 주요 학술지(예: PNAS, eLife, Current Biology, PLoS Pathogens, Insect Biochem Mol Biol, Molecular Ecology, Microbiome, Nature Communications 등)에서 화제가 된 논문, 연구실 주제와 직접 맞닿은 논문.
   - **NSC급 주요 논문:** Nature, Science, Cell 및 자매지(Nature Ecology & Evolution, Nature Microbiology, Science Advances 등)에 실린 곤충·매개체·꿀벌·감각·감염병 관련 논문.
   - PubMed·Crossref·학술지 목차로 찾고, 실제 출판된 논문인지 DOI로 확인한다. 이미 리뷰한 DOI는 빼고, 같은 주제 연속은 피한다.
2. 후보마다 한 줄: 학술지·날짜, 제목, 왜 소개할 만한지, 연구실 주제와의 연결, 라이선스(그림 수록 가능 여부), 전문 접근 가능 여부.
3. 사용자에게 보여 주고 고르게 한다. **고른 것만** 2절(지침 2-2절 포함)대로 쓰고 3절대로 게시한다.
4. 새 뉴스레터가 나왔다면 그 기사도 후보로 함께 제시한다.

## 5. 보고
게시한 글(제목, 분류, DOI 또는 뉴스레터 호수), 초록만 읽은 글, 그림을 못 넣은 글과 이유, 원문에서 발견한 불일치, 목록에 추가하거나 제외한 논문을 짧게 알린다.
