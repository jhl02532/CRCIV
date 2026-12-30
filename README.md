# CRCIV (Convergence Research Center for Insect Vector)

## 매개체감염병연구소

**소속:** 인천대학교 (Incheon National University)  
**연구소장:** 권형욱 (Prof. Hyung Wook Kwon)  
**주소:** 인천광역시 연수구 하모니로 265 인천대학교 41호관(바이오컴플렉스) 501호

---

## 홈페이지 개요

CRCIV의 공식 홈페이지입니다. 곤충 감각생리, 질병 매개체 제어, 비교 게노믹스, 그리고 바이오센서 기술을 연구하는 센터를 소개합니다.

### 📚 주요 페이지

- **index.html** - 홈페이지 메인 페이지
- **research.html** - 5대 연구 분야 상세 소개
- **publications.html** - 논문 및 출판물 목록
- **team.html** - 연구팀 소개
  - 구성원은 `team_data.json`에서 고칩니다. 졸업생은 `"alumni"` 배열에 넣으면 팀원 페이지 맨 아래 **Alumni** 칸에 나타납니다(비어 있으면 숨김).
    예: `{"name_ko": "홍길동", "name_en": "Gil-Dong Hong", "degree_ko": "박사 (2020)", "degree_en": "Ph.D. (2020)", "now_ko": "○○대학교 조교수", "now_en": "Assistant Professor, ○○ University"}`
- **newsletter.html** - 연구소 소식지 CRCIV MAGAZINE (PDF)
- **contact.html** - 연락처 및 문의

---

## 🔬 연구 분야

### 1. Insect Taste Receptors (곤충 미각 수용체)
- Apis mellifera, Apis cerana의 맛 감지 메커니즘
- 모기 등 질병 벡터의 미각 신경생물학

### 2. Disease Vector Control (질병 매개체 제어)
- 모기의 혈액 섭식 행동 연구
- 살충제 및 기피제 효과성 평가

### 3. Insect Olfaction (곤충 후각)
- 안테나 구조 및 냄새 수용체 분석
- 종 간 후각 시스템 비교

### 4. Comparative Genomics (비교 게노믹스)
- Apis cerana 게놈 시퀀싱
- 곤충 종 간 진화 특성 분석
- lincRNA 및 유전자 발현 연구

### 5. Biosensors & AI Applications (바이오센서 & AI)
- 곤충 수용체 기반 바이오전자 혀 개발
- 식품 품질 검사 시스템
- 화학 센싱 플랫폼

---

## 📊 주요 성과

- 논문 수는 `assets/js/publications_data.js` 목록에서 자동 계산됩니다.
- 인용 수는 `assets/js/lab_info.js`의 `stats.citations` 한 곳에서 관리합니다 (Google Scholar 기준으로 갱신).

---

## 🛠️ 기술 스택

- **Frontend:** HTML5, CSS3, JavaScript
- **Design:** Responsive Design, Modern UI
- **Hosting:** GitHub Pages
- **Version Control:** Git

---

## 📝 논문 데이터 출처

논문 목록은 `assets/js/publications_data.js`에 있습니다.

- `labs`: `SNBL`(연구실 논문), `CRCIV`(연구소 대학중점연구소 실적). 연구소 참여 연구자의 논문은 `CRCIV`만 붙입니다.
- `date`: 게재일(`YYYY-MM-DD`, 온라인 게재일 우선). 논문 페이지는 연도 → 게재일 순으로 최신 논문이 위에 오도록 정렬합니다.
- `category`: `Sensory`, `Vector Control`, `Genomics`, `Biosensors`, `Ecology`, `Collaborative` 중 하나.
- 연구소 실적 엑셀(`연구논문_*.xlsx`)에 새 논문을 넣고 `update_data.command`를 실행하면 Crossref에서 서지정보를 찾아 `CRCIV` 탭에 추가합니다. 연구실 논문이면 `SNBL`과 분류를 직접 고쳐 주세요.
- 연구소 사사(대학중점연구소, NRF `2020R1A6A1A03041954`)가 있는 논문은 Crossref `award.number`, PubMed `[Grant Number]`, Europe PMC 전문 검색으로 찾을 수 있습니다.

## 📰 뉴스레터

새 호 PDF를 `newsletter/` 폴더에 넣고 `python3 tools/newsletter_sync.py`를 실행하면 파일 이름 정리, 표지 이미지 생성, `newsletter_data.json` 갱신이 한 번에 됩니다(`pymupdf` 필요). 영문 번역은 `newsletter/en/NNN.json`(`topic_en`, `sections_en`, `articles`)에 두면 카드와 영문 보기(`newsletter-issue.html?issue=NNN`)에 반영됩니다.

## 🌐 영어 버전

- 화면 문구: `assets/js/lab_info.js`의 `ko`/`en` `translations`, 또는 각 페이지의 `labInfo.addTranslations({ko, en})`. HTML 요소에는 `data-translate="키"`를 붙입니다.
- 데이터: 같은 항목에 `title_en`, `summary_en`, `agency_en`처럼 `_en` 필드를 두면 영어 모드에서 `L(obj, 'title')`가 자동으로 고릅니다. 동기화 스크립트는 기존 `_en` 필드를 지우지 않습니다.
- 블로그 리뷰 본문(`assets/posts/*.md`)과 뉴스레터 PDF 원문은 한국어만 있습니다.

## ✍️ 블로그 운영

- **연구실 논문은 나오는 대로 바로 리뷰해서 게시합니다.** 이 폴더에서 Claude Code로 `/blog-queue`를 실행하면 리뷰하지 않은 연구실 논문의 한·영 리뷰를 써서 바로 게시합니다(`.claude/skills/blog-queue/SKILL.md`).
- **새 연구실 논문이 없으면** `/blog-queue`가 관련 분야 동향 논문이나 Nature·Science·Cell급 주요 논문 후보를 골라 보여 주고, 고른 것만 리뷰합니다.
- **매주 월요일 09:00(KST)** GitHub Actions(`.github/workflows/blog-weekly.yml`)가 Crossref에서 새 논문을 찾아 "새 논문 리뷰 필요" 이슈를, 새 논문도 게시 대기 글도 없으면 "블로그 글 상의" 이슈를 엽니다(GitHub가 이메일로 알려 줌). 대기열(`_blog/queue.json`)에 글이 있으면 그 주에 한 편 게시합니다.
- 블로그는 두 섹션으로 나뉩니다: **SNBL 논문 리뷰**(연구실 논문·뉴스레터 글)와 **연구 동향**(다른 연구진 논문, 메타데이터 `source: "external"`). 연구 동향 섹션 주소는 `blog.html?section=trends`입니다.
- 리뷰한 연구실 논문 목록은 `_blog/review_plan.json`(리뷰 대상 `papers`, 제외한 논문 `excluded`), 글쓰기 규칙은 `_blog/guidelines.md`에 있습니다.

## 🔧 데이터 갱신과 점검

- `update_data.command`(또는 `bash tools/sync.sh`): 엑셀 → 과제·논문, 뉴스레터 PDF → 목록, 마지막으로 점검까지 한 번에 실행합니다.
- `python3 tools/validate.py`: 데이터 파일 형식·중복·누락 파일을 점검합니다. GitHub에 푸시할 때마다 Actions에서도 자동으로 돌아갑니다.

---

## 📧 연락처

**Email:** hwkwon@inu.ac.kr  
**Phone:** +82-32-835-4428  
**Address:** Room 501, Biocomplex (Bldg 41), Incheon National University, 265 Harmony-ro, Yeonsu-gu, Incheon, Korea

---

## 📄 라이선스

© 2026 CRCIV. All rights reserved.

---

## 최종 업데이트

- **날짜:** December 22, 2026
- **상태:** Active