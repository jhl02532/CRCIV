# 볼바키아의 그늘 아래 숨은 지도: 제주와 내륙을 가르는 빨간집모기의 세균 군집

여름밤 사람 사는 곳 가까이에서 흔히 만나는 모기가 빨간집모기 무리다. 이 모기들은 웨스트나일바이러스, 조류 말라리아, 사상충 등을 옮기고, 국내에서는 일본뇌염바이러스의 2차 매개체로 꼽힌다. 이 모기의 몸속에는 수많은 세균이 함께 살며, 이 세균 군집, 곧 **마이크로바이옴**은 모기가 병원체를 옮기는 능력과 수명에까지 영향을 줄 수 있다.

문제는 그 군집을 들여다보려 하면 한 세균이 시야를 가린다는 점이다. 어미에서 새끼로 대물림되는 공생세균 ***Wolbachia*(볼바키아)**가 염기서열 데이터의 절반 가까이를 차지하기 때문이다. 이 정도로 한 세균이 우세하면 풍부도를 반영하는 분석은 사실상 *Wolbachia*의 양만 비추고, 그 아래 다른 세균들의 지역 차이는 묻히기 쉽다.

이 연구는 국내 빨간집모기 복합종의 마이크로바이옴을 처음으로 전국 규모에서 조사했다. 그리고 *Wolbachia*의 그늘을 걷어내자 **제주도와 내륙의 모기가 서로 다른 세균 군집을 지닌다**는 사실이 드러났다. 반면 습성이 뚜렷이 다른 두 형(form)의 군집은 거의 구별되지 않았다.

> **Lee, J.-H., Lee, H.-I., & Kwon, H.-W. (2026).** *Wolbachia* dominance and host-form-consistent geographic structuring of the *Culex pipiens* complex microbiome across the Republic of Korea. *Frontiers in Microbiology*, 17, 1984743. https://doi.org/10.3389/fmicb.2026.1984743

---

## 연구 배경

모기의 마이크로바이옴은 발달, 면역, 행동, 매개 능력(vector competence)에 영향을 준다. 그중 *Wolbachia*는 세포질 불화합성으로 모기 개체군을 억제하거나 아르보바이러스 전파를 막을 수 있어 방제 수단으로 주목받아 왔다. wMel 균주를 지닌 *Aedes aegypti*를 대규모로 방사해 뎅기열 발생과 입원을 줄인 사례도 있다.

빨간집모기 복합종(*Culex pipiens* complex)은 겉모습은 비슷하지만 흡혈 선호(조류 대 포유류), 무흡혈 산란(autogeny), 휴면이 서로 다른 분류군으로 이루어진다. 국내에서는 **빨간집모기(*Cx. pipiens pallens*, cpp)**와 **지하집모기(*Cx. pipiens* form *molestus*, cpm)**가 함께 사는데, 형태로는 구별할 수 없어 분자 동정이 필요하다. 국내 개체군에는 살충제 저항성 돌연변이가 널리 퍼져 있어, *Wolbachia*나 마이크로바이옴을 이용한 생물학적 방제에 대한 관심도 커졌다.

그러나 국내 연구는 여러 모기 종을 함께 다루거나 두 지역에 한정된 조사에 머물렀다. 한 공생세균이 분석을 지배할 때 겉보기 군집 구조 가운데 얼마가 *Wolbachia* 자체이고 얼마가 다른 세균의 차이인지도, 두 형의 군집이 다른지도 알려지지 않았다.

**연구 질문**: 국내 빨간집모기 복합종에서 *Wolbachia*는 얼마나 우세한가? 두 형(cpm 대 cpp)의 세균 군집은 다른가? *Wolbachia*의 영향을 감안하면 지리적 구조가 드러나는가?

---

## 연구 설계: 전국 22개 권역, 보름간의 조사

시료는 질병관리청 기후변화 매개체 감시 거점센터를 통해 2022년 8월 1~15일 전국 22개 감시 권역에서 채집한 성충 암컷이다. 두 형은 *ace-2* 유전자의 형 특이 PCR로 구별했고, 권역과 형별로 묶어 23개 채집 지점에서 **29개 풀(pool) 시료**(cpm 16, cpp 13)를 만들었다. 풀 하나에는 암컷 2~10마리가 들어갔다. 두 형이 모두 채집된 권역은 7곳이었다.

표면을 소독한 모기에서 DNA를 추출해 16S rRNA 유전자의 V3–V4 영역을 Illumina MiSeq으로 읽었고, QIIME 2와 DADA2로 처리해 판독 390만 2,558개를 얻었다.

---

## 분석 전략: *Wolbachia*를 걷어내고 다시 보기

연구진은 성격이 다른 **다섯 가지 거리 척도**로 군집을 비교했다. Bray–Curtis와 가중 UniFrac은 풍부도를 반영하고, Jaccard와 비가중 UniFrac은 세균의 유무만 본다. 다섯 번째인 Aitchison 거리는 *Wolbachia*를 뺀 나머지, 곧 **상주 군집(resident community)**을 로그 비율로 변환해 계산했다. 로그 비율은 *Wolbachia*를 빼도 나머지 세균 사이의 관계가 변하지 않으며, 연구진은 *Wolbachia*를 남긴 채로도 분석을 반복했다.

풀 크기, *Wolbachia* 풍부도, 위도·경도는 공변량으로 넣었다. 음성 대조군을 시퀀싱하지 않았기 때문에, 시약 오염균이나 척추동물 유래 세균 목록에 오른 속(79개, 확장 목록 114개)을 제거하고 주요 분석을 다시 했다.

---

## 주요 발견

### 1. 군집의 절반 가까이가 *Wolbachia*였다

*Wolbachia*는 세균 군집의 평균 **45.1%**를 차지했고, 풀에 따라 2.4%에서 94.7%까지 달랐다(그림 1). 29개 풀 중 18개에서 가장 많은 속이었고, 나머지 풀에서는 다른 한 세균이 군집을 차지했다. 이 우세는 풍부도 기반 분석을 그대로 좌우했다. Bray–Curtis 주좌표분석의 첫 축은 *Wolbachia* 풍부도와 거의 완벽하게 상관했고(rho = −0.99), *Wolbachia* 풍부도가 가중 UniFrac 변이의 43.4%를 설명했다.

<figure>
<img src="assets/img/blog/review_paper10_CulexWolbachia2026/fig1.jpg" alt="29개 빨간집모기 풀 시료의 속 수준 세균 군집 조성을 Wolbachia 비율 순으로 늘어놓은 누적 막대그래프">
<figcaption><strong>그림 1.</strong> 29개 풀 시료의 속 수준 세균 군집 조성. 막대는 각 풀의 판독 상대 풍부도(%)이며, <em>Wolbachia</em> 상대 풍부도가 높은 순으로 정렬했다. 가장 많은 12개 속 수준 계통을 표시하고(속 수준에서 분류되지 않은 계통은 과 이름으로 표기) 나머지는 “Other”로 묶었다. 가로축 시료 이름의 색은 형을 나타낸다(파랑 cpm, 빨강 cpp). 출처: Lee et al. (2026), <em>Front. Microbiol.</em> 17, 1984743, Fig. 2. CC BY 4.0.</figcaption>
</figure>

### 2. *Wolbachia*가 다른 세균을 몰아낸 것은 아니었다

원자료에서는 *Wolbachia*가 많을수록 Shannon 다양도가 낮았지만(r = −0.60), 관찰된 ASV 수와는 거의 상관이 없었다(r = −0.05). *Wolbachia*를 빼고 다시 계산하자 속 수준 Shannon 다양도의 상관은 r = −0.52에서 **+0.40**으로 뒤집혔다. *Wolbachia*는 군집의 균등도를 낮출 뿐 다른 세균의 종류를 줄이지는 않았다.

### 3. 제주와 내륙의 모기는 다른 세균을 지닌다

권역당 시료가 대부분 하나뿐이어서 22개 권역 단위로는 검정력이 부족했다. 제주와 내륙 두 구역으로 묶자 구조가 드러났다. 상주 군집의 Aitchison 거리에서 두 구역은 뚜렷이 갈렸고(R² = 0.093, p = 0.001; 그림 2), *Wolbachia*를 남겨 두어도 결과는 같았다. 다중 검정 보정 후에도 비가중 UniFrac, Jaccard, Aitchison에서 유의했다.

<figure>
<img src="assets/img/blog/review_paper10_CulexWolbachia2026/fig2.jpg" alt="Wolbachia를 뺀 상주 군집의 주좌표분석 그림으로, 제주와 내륙 시료가 따로 모여 있다">
<figcaption><strong>그림 2.</strong> <em>Wolbachia</em>를 뺀 상주 군집(CLR 변환, 29개 풀 × 953개 속)의 Aitchison 거리 주좌표분석. 점 하나가 풀 하나다. (A) 구역별 표시(제주 11, 내륙 18): PERMANOVA R² = 0.093, p = 0.001. (B) 도별 표시(9개 도): 도 효과는 전체로는 유의했지만(p = 0.012) 내륙 시료만으로는 검출되지 않아(p = 0.624), 제주–내륙 대비와 독립적이지 않았다. 출처: Lee et al. (2026), <em>Front. Microbiol.</em> 17, 1984743, Fig. 6. CC BY 4.0.</figcaption>
</figure>

풍부도 기반 척도에서는 *Wolbachia*가 오히려 지리적 신호를 가리고 있었다. *Wolbachia* 풍부도를 공변량으로 넣자 가중 UniFrac의 구역 효과가 p = 0.039에서 0.006으로 강해졌다. 이 차이는 두 형 각각에서 나타났고, 풀 크기 보정, 도시 지점만의 분석, 114개 속 제거 후에도 유지되었다. 제주 군집은 내륙보다 더 고르고(Pielou 균등도 0.420 대 0.297) 계통 다양도는 낮았다(Faith's PD 31.5 대 52.0).

반면 내륙 안에서는 대부분의 척도에서 도 단위 차이가 검출되지 않았다. 지리적 구조는 제주와 내륙 사이에서만 입증된 셈이다.

### 4. 습성이 다른 두 형, 비슷한 세균 군집

지하집모기와 빨간집모기는 흡혈 대상과 산란, 휴면 방식이 다르지만 마이크로바이옴은 비슷했다. 알파 다양도와 *Wolbachia* 풍부도는 형에 따라 다르지 않았고, 다섯 척도 중 네 개에서 차이가 없었다. 비가중 UniFrac만 명목상 차이를 보였으나(p = 0.012) 보정 후에는 유의하지 않았다. 연구진은 두 형의 차이가 있더라도 어떤 세균 계통이 있느냐의 작은 차이에 그친다고 해석했다.

### 5. 해석을 보류한 결과들

제주에서 더 적은 22개 속이 검출되었지만 그중 16개가 오염 의심 목록에 속해, 연구진은 생물학적 해석을 하지 않았다. 29개 풀 모두에서 나온 13개 속(*Acinetobacter*, *Pseudomonas* 등)도 같은 이유로 핵심 마이크로바이옴이라 부르지 않았다.

---

## 연구의 의의

첫 번째 교훈은 방법론적이다. 한 공생세균이 염기서열 데이터를 지배하는 매개체에서는 풍부도 기반 분석이 지리적 구조를 가릴 수 있고, 로그 비율, 유무 기반, 공변량 보정 분석을 함께 쓰면 그 구조를 되찾을 수 있다.

두 번째로, 이 연구는 국내 빨간집모기 복합종 마이크로바이옴의 한여름 기준점을 세웠다. 방제 측면에서 연구진은 두 방식을 구별한다. wMel 방식의 바이러스 차단은 외래 균주를 쓰지만, 국내 빨간집모기는 이미 토착 *Wolbachia*(wPip)를 지니고 있어 불화합성을 이용한 개체군 억제 쪽과 관련이 있다. 다만 이번 데이터는 *Wolbachia*를 속 수준까지만 구별하므로 균주 판별이 먼저다.

연구진은 한계도 분명히 밝혔다. 15개 권역에서 한 형만 채집되어 형과 지역이 일부 겹치고, 음성 대조군이 없어 형 간 비교와 저빈도 세균의 지위는 잠정적이다. 다만 제주–내륙 대비는 어느 쪽에도 기대지 않는다. 모든 시료가 한여름 보름 동안 채집되어 다른 계절에도 같은지는 검증되지 않았다. 상시 하천이 없는 제주의 유충 서식 수원, 기후, 식생의 차이가 군집을 가른다는 설명도 채집지 환경을 측정하지 않아 아직 가설이다.

이 논문은 말라리아 매개 모기(2023), *Cx. tritaeniorhynchus*와 *Cx. orientalis*(2024)에 이은 연구실의 전국 감시 기반 마이크로바이옴 연구를 빨간집모기 복합종으로 넓힌 것이다. 염기서열 데이터(NCBI BioProject PRJNA1479552)와 분석 코드는 모두 공개되어 있다.

---

## 참고문헌

- Lee, J.-H., Lee, H.-I., & Kwon, H.-W. (2026). *Wolbachia* dominance and host-form-consistent geographic structuring of the *Culex pipiens* complex microbiome across the Republic of Korea. *Frontiers in Microbiology*, 17, 1984743. https://doi.org/10.3389/fmicb.2026.1984743
- Lee, J. H., Kim, H.-W., Mustafa, B., Lee, H. I., & Kwon, H. W. (2023). The relationships between microbiome diversity and epidemiology in domestic species of malaria-mediated mosquitoes of Korea. *Scientific Reports*, 13, 9081. https://doi.org/10.1038/s41598-023-35641-3
- Lee, J.-H., Lee, H.-I., & Kwon, H.-W. (2024). Geographical characteristics of *Culex tritaeniorhynchus* and *Culex orientalis* microbiomes in Korea. *Insects*, 15, 201. https://doi.org/10.3390/insects15030201
- Utarini, A., et al. (2021). Efficacy of *Wolbachia*-infected mosquito deployments for the control of dengue. *New England Journal of Medicine*, 384, 2177–2186. https://doi.org/10.1056/NEJMoa2030243
- Schrieke, H., et al. (2022). The mosquito microbiome includes habitat-specific but rare symbionts. *Computational and Structural Biotechnology Journal*, 20, 410–420. https://doi.org/10.1016/j.csbj.2021.12.019
- Salter, S. J., et al. (2014). Reagent and laboratory contamination can critically impact sequence-based microbiome analyses. *BMC Biology*, 12, 87. https://doi.org/10.1186/s12915-014-0087-z
