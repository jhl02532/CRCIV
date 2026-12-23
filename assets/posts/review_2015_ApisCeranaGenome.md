# 토종벌의 설계도를 펼치다: 동양꿀벌 전장 유전체가 보여 준 냄새·맛·면역 유전자

꿀벌은 사회 행동과 신경 기능을 연구하는 모델 생물이다. 2006년 서양꿀벌(*Apis mellifera*)의 유전체가 발표되면서 꿀벌 연구는 분자 수준으로 크게 넓어졌다. 그러나 아시아에서 수천 년 동안 길러 온 동양꿀벌(*Apis cerana*, 토종벌)의 유전체는 해독되지 않은 채로 남아 있었다.

동양꿀벌은 서양꿀벌과 가까운 친척이지만 여러 면에서 다르다. 날갯짓이 더 빠르고 비행 경로가 예측하기 어렵게 지그재그를 그리며, 말벌이 오면 일벌이 뭉쳐 공 모양으로 감싸 방어하고, 꿀벌응애에 저항성이 있다. 반면 최근에는 질병에 크게 시달려, 국내에서는 낭충봉아부패병 바이러스(SBV) 감염으로 동양꿀벌 봉군의 90% 이상이 무너졌다. 이런 차이와 취약성의 분자적 바탕을 알려면 유전체가 필요했다.

이 연구는 동양꿀벌의 전장 유전체를 해독하고, 일곱 가지 조직의 전사체 자료를 이용해 유전자 목록을 만들었다. 연구진은 이를 동양꿀벌의 첫 전장 유전체 보고라고 밝혔다. 그리고 꿀벌의 사회생활에 중요한 **화학 감각 수용체**와 **면역 유전자**를 특히 공들여 찾아, 서양꿀벌과 같은 유전자를 갖고 있으면서도 더듬이에서 그 유전자를 쓰는 방식은 서로 다르다는 것을 보였다.

> **Park, D., Jung, J. W., Choi, B.-S., Jayakodi, M., Lee, J., Lim, J., Yu, Y., Choi, Y.-S., Lee, M.-L., Park, Y., Choi, I.-Y., Yang, T.-J., Edwards, O. R., Nah, G., & Kwon, H. W. (2015).** Uncovering the novel characteristics of Asian honey bee, *Apis cerana*, by whole genome sequencing. *BMC Genomics*, 16, 1. https://doi.org/10.1186/1471-2164-16-1

---

## 연구 배경

꿀벌속(*Apis*)은 아시아의 8종과 서양의 1종으로 이루어진다. 현생 꿀벌의 조상은 후기 플라이스토세(약 100만~200만 년 전) 중동에 격리되어 있었고, 이 집단에서 서양꿀벌 계통은 아프리카로, 동양꿀벌 계통은 유럽과 아시아로 퍼져 나갔다. 서로 다른 환경에서 진화한 결과 두 종은 오늘날 다른 행동과 생리적 특성을 보인다. 동양꿀벌은 극한 기후에 적응하고, 오래 날며, 털 고르기와 위생 행동이 뛰어나고, 무리 단위의 방어를 한다. 위험이 닥치면 경비벌이 경보 페로몬을 내어 무리의 행동을 이끈다.

이처럼 냄새와 맛으로 이루어지는 의사소통은 꿀벌 사회를 유지하는 핵심이다. 그러나 동양꿀벌에서는 이를 담당하는 유전자도, 질병에 맞서는 면역 유전자도 체계적으로 정리되어 있지 않았다.

**연구 질문**: 동양꿀벌의 유전체는 어떻게 구성되어 있는가? 동양꿀벌에만 있는 유전자는 어떤 기능과 관련되는가? 화학 감각 수용체와 면역 유전자는 서양꿀벌과 어떻게 같고 다른가?

---

## 해독과 조립: 수벌로 읽은 유전체

꿀벌은 수벌이 반수체(염색체 한 벌)이므로, 연구진은 한 봉군에서 얻은 수벌을 썼다. 장내 미생물의 유전체가 섞이지 않도록 중장을 제거한 뒤 DNA를 추출했다. 짧은 단편(500 bp)과 긴 단편(3 kb, 10 kb) 라이브러리를 Illumina로 읽어 유전체를 152배로 덮었고, AllPaths-LG로 조립했다.

조립된 유전체는 스캐폴드 2,430개, 총 2억 2,800만 염기(228 Mb)로, 추정 유전체 크기 238 Mb의 96%를 덮었다. 스캐폴드 N50은 1,421 kb로, 서양꿀벌 초기 조립본(359 kb)과 개선 조립본(997 kb)보다 길었다. GC 함량은 30%로 서양꿀벌(33%)과 비슷했다. 미토콘드리아 유전체 전체(15,915 bp)도 하나의 콘티그로 얻었다.

---

## 유전자 목록 만들기

동양꿀벌은 발현 서열 자료가 적었기 때문에, 연구진은 여러 근거를 합치는 방식으로 유전자를 찾았다. 뇌, 더듬이, 하인두선, 장, 지방체, 독샘, 애벌레의 RNA-seq 자료를 조립하고, 유전체 서열 기반 예측과 서양꿀벌 유전자와의 상동성을 MAKER로 통합한 뒤 수작업으로 다듬었다. 그렇게 확정한 공식 유전자 세트(OGS v1.0)는 **10,651개**로, 서양꿀벌 OGS v1.0(10,157개)과 비슷했다. 6,338개(60%)가 하나 이상의 GO 기능 용어를 얻었고, 효소 1,696개가 대사 경로 125개에 분류되었다.

---

## 주요 발견

### 1. 동양꿀벌에만 있는 유전자 2,182개

연구진은 서양꿀벌, 기생벌 *Nasonia vitripennis*, 초파리(*Drosophila melanogaster*)와 단백질을 비교해 상동 유전자 무리를 나누었다(그림 1). 동양꿀벌에만 있는 2,182개 유전자에서는 신경근 접합, 근육 기관 발달, 근육 세포 분화 같은 기능이 유의하게 풍부했다. 연구진은 동양꿀벌의 빠른 날갯짓(초당 306회, 서양꿀벌 235회)과 독특한 비행 방식이 이와 관련될 수 있다고 보면서도, 후속 연구로 확인해야 한다고 덧붙였다. 두 꿀벌에만 공통으로 있는 1,061개 유전자에서는 "냄새 지각"과 "화학 자극 지각" 기능이 풍부했다.

<figure>
<img src="assets/img/blog/review_2015_ApisCeranaGenome/fig1.jpg" alt="동양꿀벌, 서양꿀벌, Nasonia vitripennis, 초파리의 상동 단백질 무리를 비교한 네 집합 벤 다이어그램">
<figcaption><strong>그림 1.</strong> 곤충 네 종 유전체의 상동 단백질 무리 비교. 동양꿀벌(주황)을 잘 알려진 곤충 모델인 초파리 <em>D. melanogaster</em>(파랑), 기생벌 <em>N. vitripennis</em>(보라), 서양꿀벌 <em>A. mellifera</em>(빨강)와 비교했다. 초파리와 기생벌은 비사회성, 두 꿀벌은 사회성 곤충이다. 동양꿀벌에만 있는 단백질은 2,182개다. 출처: Park et al. (2015), <em>BMC Genomics</em> 16, 1, Fig. 2. CC BY 4.0.</figcaption>
</figure>

### 2. 냄새 수용체 119개: 같은 유전자, 다른 발현

연구진은 미각 수용체(Gr) 10개, 냄새 수용체(Or) 119개, 이온성 수용체(Ir) 10개를 찾았다. 냄새 수용체는 고르게 흩어져 있지 않고 몇 곳에 무리 지어 있었다. 스캐폴드 3에 37개, 스캐폴드 103에 15개, 스캐폴드 139에 17개가 늘어서 있었고, 서양꿀벌 2번 염색체의 냄새 수용체 무리와 유전자 배열 순서가 보존되어 있었다(그림 2C). AcOr5는 곤충 공동 수용체 Orco와 상동이었고, 여왕 페로몬(9-ODA) 수용체로 밝혀진 서양꿀벌 AmOr11과 1:1로 대응하는 AcOr30은 서열이 98.7% 같아, 여왕 페로몬 성분이 두 종에서 보존되었을 가능성을 시사했다.

차이는 발현에서 나타났다. 두 종의 더듬이 전사체를 비교하자 44개 냄새 수용체는 서양꿀벌에서, 56개는 동양꿀벌에서 더 많이 발현되었고, 7개(AcOr21, 38, 40, 45, 56, 58, 116)는 동양꿀벌에서만 발현되었다(그림 2B). 연구진은 이를 두 종이 서로 다른 범위의 냄새를 받아들일 수 있다는 뜻으로 해석했다.

<figure>
<img src="assets/img/blog/review_2015_ApisCeranaGenome/fig2.jpg" alt="동양꿀벌과 서양꿀벌 냄새 수용체의 계통수, 더듬이 발현 열지도, 유전자 배열 보존을 보여 주는 세 패널 그림">
<figcaption><strong>그림 2.</strong> 냄새 수용체(Or) 유전자군. (A) 동양꿀벌(빨강), 서양꿀벌(파랑), 초파리 냄새 수용체 단백질로 만든 계통수. (B) RPKM 값으로 본 두 종(왼쪽 동양꿀벌, 오른쪽 서양꿀벌)의 상대적 Or 발현. 빨강이 상대적으로 높은 발현이다. (C) 동양꿀벌과 서양꿀벌 Or 유전자의 미세 배열 보존(microsynteny). 왼쪽은 동양꿀벌 스캐폴드, 오른쪽은 서양꿀벌 염색체 번호다. 출처: Park et al. (2015), <em>BMC Genomics</em> 16, 1, Fig. 4. CC BY 4.0.</figcaption>
</figure>

### 3. 맛과 이온성 수용체

미각 수용체 10개는 모두 서양꿀벌 수용체와 단순한 상동 관계를 보였다. AcGr1과 AcGr2는 초파리 당 수용체 계통에, AcGr3은 초파리 과당 수용체 DmGr43a와 같은 무리에 속했다. 쓴맛 수용체는 사라진 것으로 보였고, 초파리 이산화탄소 수용체의 상동 유전자도 서양꿀벌처럼 없었다. 더듬이 전사체에서 당 수용체 후보 Gr1, Gr2는 동양꿀벌에서 더 많이 발현되어, 연구진은 동양꿀벌이 당을 더 잘 감지할 수 있다고 추정했다. 이온성 수용체 10개 가운데는 곤충 더듬이에서 보존된 Ir8a, Ir25a 등 6개의 상동 유전자가 있었고, 발현 양상은 두 종이 달랐다.

### 4. 면역 유전자와 반복 서열

면역 유전자 상동체 160개를 찾았고, 수작업으로 11개를 더 확인했다. Toll, Imd, Jak/Stat, JNK 경로의 주요 구성 요소가 모두 있었지만, Imd 경로의 FADD, Dredd, Kenny와 Toll 경로의 Pelle는 검출되지 않았다. 반복 서열은 유전체의 6.48%였고, 서양꿀벌에 비해 전이인자가 눈에 띄게 적었다. DNA 전이인자는 0.11%(서양꿀벌 0.57%)였고 LINE과 SINE은 검출되지 않았으며, LTR 요소만 서양꿀벌보다 많았다(0.1% 대 0.02%).

---

## 연구의 의의

이 연구는 동양꿀벌의 유전체와 유전자 세트를 공개해, 사회성 곤충의 의사소통과 행동을 종 사이에서 비교하는 연구의 자원을 마련했다. 연구진은 동양꿀벌이 근육 운동과 신경 신호 전달에서 고유한 특징을 지니며, 화학 감각 수용체 유전자군의 규모는 서양꿀벌과 비슷하지만 발현에서는 뚜렷한 차이가 있어 냄새 지각 능력이 다를 수 있다고 정리했다. 면역 유전자 목록은 질병에 시달리는 동양꿀벌의 방어 기전을 연구하는 출발점이 된다.

연구진이 밝힌 한계도 있다. 조립본의 9.79%가 미확정 염기(N)여서 반복 서열은 과소평가되었을 수 있다. 동양꿀벌 고유 유전자와 비행 방식의 관계, 수용체들의 기능과 리간드, 면역 유전자의 역할은 모두 후속 기능 연구의 과제로 남았다. 수용체 발현 비교는 더듬이 전사체에 근거한 것이다.

이 논문은 동양꿀벌 더듬이에 후각 감각모가 더 많고 Orco 단백질이 더 많이 발현된다는 연구실의 2014년 비교 연구에 이어, 두 꿀벌의 후각 차이를 유전자 수준으로 넓혔다. 유전체 자료는 NCBI BioProject PRJNA235974로 공개되어 있다.

---

## 참고문헌

- Park, D., Jung, J. W., Choi, B.-S., Jayakodi, M., Lee, J., Lim, J., Yu, Y., Choi, Y.-S., Lee, M.-L., Park, Y., Choi, I.-Y., Yang, T.-J., Edwards, O. R., Nah, G., & Kwon, H. W. (2015). Uncovering the novel characteristics of Asian honey bee, *Apis cerana*, by whole genome sequencing. *BMC Genomics*, 16, 1. https://doi.org/10.1186/1471-2164-16-1
- Jung, J. W., Park, K. W., Oh, H.-W., & Kwon, H. W. (2014). Structural and functional differences in the antennal olfactory system of worker honey bees of *Apis mellifera* and *Apis cerana*. *Journal of Asia-Pacific Entomology*, 17(3), 639–646. https://doi.org/10.1016/j.aspen.2014.01.012
- Honeybee Genome Sequencing Consortium. (2006). Insights into social insects from the genome of the honeybee *Apis mellifera*. *Nature*, 443, 931–949. https://doi.org/10.1038/nature05260
- Elsik, C. G., Worley, K. C., Bennett, A. K., Beye, M., Camara, F., Childers, C. P., et al. (2014). Finding the missing honey bee genes: lessons learned from a genome upgrade. *BMC Genomics*, 15, 86. https://doi.org/10.1186/1471-2164-15-86
- Robertson, H. M., & Wanner, K. W. (2006). The chemoreceptor superfamily in the honey bee, *Apis mellifera*: expansion of the odorant, but not gustatory, receptor family. *Genome Research*, 16, 1395–1403. https://doi.org/10.1101/gr.5057506
- Wanner, K. W., Nichols, A. S., Walden, K. K. O., Brockmann, A., Luetje, C. W., & Robertson, H. M. (2007). A honey bee odorant receptor for the queen substance 9-oxo-2-decenoic acid. *Proceedings of the National Academy of Sciences USA*, 104, 14383–14388. https://doi.org/10.1073/pnas.0705459104
