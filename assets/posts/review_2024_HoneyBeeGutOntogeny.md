# 애벌레에서 외역벌까지: 여름 꿀벌의 장내 세균은 자라면서 어떻게 바뀌는가

다 자란 일벌 한 마리의 장에는 많게는 10억(10⁹) 개의 세균이 산다. 이 세균들은 먹이 소화를 돕고, 병원체를 막고, 꿀벌의 행동과 면역, 발달에까지 관여한다. 성충의 장내 세균은 여덟 가지 주요 계통형이 전체의 최대 95%를 차지할 만큼 구성이 단순하다.

그런데 꿀벌은 평생 같은 장을 지니고 사는 것이 아니다. 애벌레로 자라 번데기를 거쳐 성충이 되고, 성충이 된 뒤에도 육아를 맡다가 밖으로 나가 먹이를 모으는 외역벌이 된다. 먹는 것, 만나는 동료, 머무는 장소가 단계마다 바뀌니 장 속 세균도 따라 바뀔 수밖에 없다. 그리고 세균의 구성이 바뀌면, 꿀벌의 면역계가 마주하는 자극도 달라진다.

이 논문은 여름철 서양꿀벌(*Apis mellifera*)의 네 발달 단계에서 장내 세균 군집을 조사하고, 그람음성균이 만드는 내독소(지질다당류, LPS)의 생산 잠재력을 컴퓨터 분석(in silico)으로 예측해 단계별 "면역 자극 잠재력"을 비교했다.

> **Maigoro, A. Y., Lee, J.-H., Kim, H., Frunze, O., & Kwon, H.-W. (2024).** Gut Microbiota of *Apis mellifera* at Selected Ontogenetic Stages and Their Immunogenic Potential during Summer. *Pathogens*, 13, 122. https://doi.org/10.3390/pathogens13020122

---

## 연구 배경

최근 수십 년 동안 꿀벌 군집이 갑자기 사라지는 군집붕괴현상(CCD)이 여름을 포함한 여러 계절에 보고되었다. 농약, 기후변화, 병원체 감염, 항생제 남용 등이 원인으로 꼽히는데, 이런 요인은 꿀벌과 긴밀하게 얽힌 장내 세균에도 영향을 준다. 앞선 연구들은 일벌의 장내 세균이 발달 단계에 따라 바뀐다는 것을 보였지만, 조사가 주로 성충 일벌에 머물렀다.

면역 쪽에서 보면 장내 세균의 구성은 중요한 의미를 갖는다. 곤충은 선천 면역에 전적으로 의존하는데, 그람음성균의 세포막을 이루는 LPS는 혈구를 활성화하는 강한 면역 자극 물질이다. LPS의 핵심 부분인 지질 A(Lipid A)를 마지막 단계에서 완성하는 효소가 LpxL과 LpxM이다. 따라서 어떤 단계에 어떤 그람음성균이 얼마나 있는지를 알면, 그 단계 꿀벌의 면역계가 받을 수 있는 자극의 크기를 가늠해 볼 수 있다.

**연구 질문**: 여름철 서양꿀벌의 5령 유충, 갓 출방한 벌, 육아벌, 외역벌은 장내 세균 군집이 어떻게 다르며, 각 단계의 LPS 내독소 생산 잠재력은 어떻게 예측되는가?

---

## 연구 설계: 한여름 한 양봉장의 네 발달 단계

시료는 2023년 6월 인천대학교 해안 지역 양봉장의 건강하고 강한 군집 3개에서 모았다.

- **5령 유충**: 유충이 있는 벌집 일부를 잘라 33 °C로 유지하며 실험실로 옮겼다(육아벌과 접촉하지 않게 했다)
- **갓 출방한 벌**: 번데기가 든 소비를 33 °C, 습도 55% 배양기에 두고, 24시간 안에 나온 벌을 모았다
- **육아벌**: 군집 안에서 유충 근처에서 육아 활동을 하던 벌
- **외역벌**: 다리에 꽃가루를 달고 벌통 입구로 들어오던 벌

육아벌과 외역벌은 같은 조건에서 비교하기 위해 하루에 채집했다. 성충은 몸 표면을 소독한 뒤 식도부터 직장까지 장 전체를 떼어 냈고, 유충은 장을 분리하지 않고 몸 전체를 썼다. 반복마다 세 마리를 묶어 썼다.

---

## 분석 방법: 16S 유전자로 세균을 세고, 효소 유무로 내독소를 예측하다

### 1. 장내 세균 군집 분석

장 DNA에서 세균 16S rRNA 유전자의 V3–V4 구간을 증폭해 Illumina MiSeq으로 읽고, QIIME2와 DADA2로 정리한 뒤 SILVA 138.1 데이터베이스로 분류했다. 다양성은 Shannon 지수(Kruskal–Wallis 검정)와 가중 UniFrac 거리 기반 주좌표분석(PCoA), PERMANOVA로 비교했다. 베타 다양성 비교는 연구실의 말라리아 매개 모기 마이크로바이옴 연구(Lee et al., 2023) 방법을 따랐다. 최종 분석에는 11개 시료가 쓰였는데, 5령 유충은 2개, 나머지 단계는 3개씩이었다.

### 2. 내독소 생산 잠재력 예측

검출된 세균을 속(genus) 수준에서 그람양성과 그람음성으로 나누고, 속까지 분류되지 않은 것은 "기타"로 두었다. 이어 그람음성균 각 속에 LPS 마지막 단계 효소 LpxL과 LpxM이 있는지를 UniProt에서 확인해, 단계별로 내독소를 만들 수 있는 세균의 비율을 계산했다. 실제 LPS 양을 잰 것이 아니라 세균 구성에서 추정한 값이다.

---

## 주요 발견

### 1. 어린 무리와 일벌 무리는 세균 군집이 달랐다

Shannon 다양성 지수는 어린 무리(5령 유충, 갓 출방한 벌)와 일벌 무리(육아벌, 외역벌) 사이에서 차이를 보였다. 쌍별 비교에서 갓 출방한 벌과 육아벌·외역벌의 차이는 p = 0.04였고, 다중검정 보정 후 q = 0.12였다. 5령 유충과 일벌 무리는 p = 0.08, 육아벌과 외역벌은 p = 0.82였다. 종 풍부도는 5령 유충 20, 갓 출방한 벌 34, 육아벌 36, 외역벌 29였다. 주좌표분석에서는 육아벌과 외역벌 시료가 서로 가깝게 모였고, 어린 무리의 시료는 이들과 떨어져 있었다.

### 2. 끝까지 남는 세균, 한 단계에만 있는 세균

문 수준에서는 네 단계 모두 프로테오박테리아와 후벽균이 우세했고, 남세균(Cyanobacteria)은 5령 유충과 갓 출방한 벌에서 많았다. 속 수준에서 *Lactobacillus*와 *Gilliamella*는 네 단계 모두에서 나타났다(그림 1). 육아벌과 외역벌에서는 *Lactobacillus*, *Gilliamella*, *Frischella*가 우세했고, 5령 유충에서는 *Frischella*와 *Tyzzerella*가, 갓 출방한 벌에서는 *Gilliamella*가 많았다.

<figure>
<img src="assets/img/blog/review_2024_HoneyBeeGutOntogeny/fig1.jpg" alt="5령 유충, 갓 출방한 벌, 육아벌, 외역벌의 장내 세균 속 수준 상대 풍부도를 쌓은 막대그래프">
<figcaption><strong>그림 1.</strong> 네 발달 단계(5령 유충, 갓 출방한 벌, 육아벌, 외역벌)의 장내 세균 구성(속 수준). 상대 풍부도 1%를 넘는 속만 100%로 다시 맞추어 나타냈고, 1% 미만은 ETC로 묶었다. 출처: Maigoro et al. (2024), <em>Pathogens</em> 13, 122, Fig. 5. CC BY 4.0.</figcaption>
</figure>

5령 유충에는 다른 단계에서 보이지 않는 네 속, *Tyzzerella*, *Fructobacillus*, *Escherichia-Shigella*, *Bombella*가 있었다. 연구진은 번데기가 되기 전 유충의 장이 앞뒤로 이어져 있지 않다는 점이 성충과 다른 세균 군집의 한 이유일 수 있다고 보았다. 반대로 *Bifidobacterium*은 일벌에서만 나타났고 육아벌과 외역벌에서 각각 약 2%를 차지했다. Rhizobiaceae도 육아벌과 외역벌에서만 검출되었다.

육아벌에서 외역벌로 가면서 *Lactobacillus*는 59%에서 41%로 줄고, *Gilliamella*는 19%에서 23%로 늘었다. 연구진은 나이가 들수록 *Gilliamella*가 늘어난다는 선행 연구와 같은 경향이라고 설명했다.

### 3. 5령 유충과 외역벌에서 높았던 내독소 생산 잠재력

그람음성균의 비율은 5령 유충 58%, 외역벌 54%로 높았고, 육아벌에서는 그람양성균이 61%로 우세했다(그람음성균 36%). 갓 출방한 벌은 그람음성균이 43%였지만 속까지 분류되지 않은 "기타"의 비중이 컸다. LpxL·LpxM 보유 여부로 계산한 내독소 생산 잠재력은 5령 유충과 외역벌에서 다른 두 단계보다 높았다(그림 2). LPS 연구의 모델 생물인 대장균이 속한 *Escherichia-Shigella*는 5령 유충에서만 나타났다.

<figure>
<img src="assets/img/blog/review_2024_HoneyBeeGutOntogeny/fig2.jpg" alt="지질 A 합성 모식도와 발달 단계별 그람양성·그람음성 비율, 예측 내독소 생산 잠재력, 내독소 생산 세균 목록">
<figcaption><strong>그림 2.</strong> 발달 단계별 예측 내독소 생산 잠재력. (A) LPS의 안쪽 부분인 지질 A 내독소를 만드는 마지막 단계 효소 LpxL과 LpxM의 모식도. (B) 네 단계 장내 세균의 그람양성·그람음성 구성. (C) 속 수준에서 계산한 단계별 예측 LPS 최종 산물 분포와 상대 풍부도. (D) LPS 내독소를 만드는 세균 목록과 단계별 생산 비율. 붉은 상자는 LPS 연구 모델로 쓰이는 대장균이 속한 <em>Escherichia-Shigella</em>. 출처: Maigoro et al. (2024), <em>Pathogens</em> 13, 122, Fig. 7. CC BY 4.0.</figcaption>
</figure>

---

## 연구의 의의

이 연구는 성충 일벌에 머물던 꿀벌 장내 세균 조사를 5령 유충까지 넓혀, 여름철 한 양봉장에서 네 발달 단계의 세균 군집을 나란히 비교했다. *Lactobacillus*와 *Gilliamella*가 유충부터 외역벌까지 모든 단계에 남아 있었다는 점에서, 연구진은 이 두 속이 꿀벌 발달에 진화적으로 중요할 것이라고 보았다. 또 세균 구성에서 내독소 생산 잠재력을 예측하는 방법을 꿀벌에 적용해, 단계마다 면역계가 받을 수 있는 자극이 다를 수 있다는 가설을 제시했다.

연구진은 실용적인 제안도 남겼다. 일벌 가운데 육아벌의 면역 자극 잠재력이 낮았으므로, 군집 생존에서 육아벌이 맡는 역할을 생각하면 양봉가가 육아벌에 더 신경 써야 한다는 것이다. 또 모든 단계에 보존된 *Lactobacillus*는 장내 세균 균형을 되돌리는 프로바이오틱스나 분변 미생물 이식 후보로서의 가능성을 다시 보여 준다고 했다.

한계도 분명하다. 5령 유충 시료가 2개뿐인 등 표본 수가 적었고, 내독소 잠재력은 실제 측정이 아닌 in silico 예측이다. 연구진은 여러 꿀벌 종과 계절에 걸쳐 발달 단계별 LPS 발현량을 실험으로 재야 하며, 기회감염 병원체인 *Serratia marcescens*나 바이러스에 맞서는 *Gilliamella*의 역할도 단계별로 밝혀야 한다고 제안했다. 염기서열 자료는 NCBI BioProject(PRJNA1068260)에 공개되어 있다.

꿀벌의 장은 자라는 동안 세입자를 바꾼다. 누가 남고 누가 떠나는지를 아는 것은, 그 시기의 꿀벌이 병원체 앞에서 얼마나 단단할지를 묻는 출발점이 된다.

---

## 참고문헌

- Maigoro, A. Y., Lee, J.-H., Kim, H., Frunze, O., & Kwon, H.-W. (2024). Gut Microbiota of *Apis mellifera* at Selected Ontogenetic Stages and Their Immunogenic Potential during Summer. *Pathogens*, 13, 122. https://doi.org/10.3390/pathogens13020122
- Lee, J. H., Kim, H.-W., Mustafa, B., Lee, H. I., & Kwon, H. W. (2023). The relationships between microbiome diversity and epidemiology in domestic species of malaria-mediated mosquitoes of Korea. *Scientific Reports*, 13, 9081. https://doi.org/10.1038/s41598-023-35641-3
- Martinson, V. G., Moy, J., & Moran, N. A. (2012). Establishment of Characteristic Gut Bacteria during Development of the Honeybee Worker. *Applied and Environmental Microbiology*, 78, 2830–2840. https://doi.org/10.1128/AEM.07810-11
- Copeland, D. C., Maes, P. W., Mott, B. M., & Anderson, K. E. (2022). Changes in gut microbiota and metabolism associated with phenotypic plasticity in the honey bee *Apis mellifera*. *Frontiers in Microbiology*, 13, 1059001. https://doi.org/10.3389/fmicb.2022.1059001
