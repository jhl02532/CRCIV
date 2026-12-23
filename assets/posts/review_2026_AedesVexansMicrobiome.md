# 볼바키아가 거의 없는 모기: 지역과 계절에 따라 달라지는 금빛숲모기의 세균 군집

물가를 중심으로 흔히 나타나 사람과 야생동물, 가축을 가리지 않고 공격적으로 무는 모기가 금빛숲모기(*Aedes vexans*)다. 웨스트나일바이러스(WNV)의 주 매개체는 집모기류지만, 금빛숲모기도 그 바이러스를 옮길 수 있는 2차 매개체로 꼽힌다. 국내에서는 이 모기의 개체수가 2011년 이후 3.0~7.8배 늘었다는 보고가 있고, 비무장지대 인근의 금빛숲모기에서는 판문점 플라비바이러스가 확인되기도 했다.

모기의 몸속에는 수많은 세균이 산다. 이 세균 군집, 곧 **마이크로바이옴**은 모기의 면역을 조절하고 병원체와 직접 부딪히면서 모기가 바이러스를 얼마나 잘 옮기는지에 영향을 줄 수 있다. 그렇다면 금빛숲모기의 세균 군집은 사는 곳과 계절에 따라 어떻게 달라질까?

이 연구는 전국 16개 지점에서 초여름부터 초가을까지 세 차례 채집한 금빛숲모기의 마이크로바이옴을 분석했다. 그 결과 식물 병원균으로 알려진 ***Dickeya***가 군집의 큰 몫을 차지했고, 많은 모기에 흔한 공생세균 ***Wolbachia*(볼바키아)**는 세 시료에서만 적은 양으로 검출되었다.

> **Maigoro, A. Y., Lee, J. H., Heo, D.-R., Yun, B.-R., Lee, H. I., & Kwon, H.-W. (2026).** Spatiotemporal variation in the microbiome of *Aedes vexans* from Korea reveals regional markers linked to environmental risk factors. *Microbiology Spectrum*, 14(5), e02587-25. https://doi.org/10.1128/spectrum.02587-25

---

## 연구 배경

모기가 병원체를 옮기는 과정은 모기, 병원체, 척추동물 숙주 사이의 복잡한 상호작용으로 결정된다. 흡혈이나 꿀을 빨아 먹은 뒤 병원체는 중장에 들어가 증식하고, 지방체와 신경 조직을 거쳐 침샘에 이른다. 이 과정의 중심에 중장 마이크로바이옴이 있다.

마이크로바이옴 가운데 가장 많이 연구된 것은 어미에서 자손으로 대물림되는 *Wolbachia*다. *Wolbachia*는 *Aedes aegypti*와 *Ae. albopictus*에서 뎅기바이러스를 억제하며, 이 성질을 이용해 인위적으로 감염시킨 모기를 방사하는 방제 사업도 진행되어 왔다. 다만 숙주와 바이러스 조합에 따라 바이러스 증식을 오히려 돕는 경우도 보고되었다.

모기의 세균 군집은 유충기의 물 환경, 성충기의 지리, 먹이, 기후에 따라 달라진다. 연구실은 앞서 북부 12개 지점의 말라리아 매개 모기 마이크로바이옴을 조사했지만(Lee et al., 2023), 섬을 포함한 전국 규모에서, 그리고 여러 계절에 걸쳐 금빛숲모기의 세균 군집을 추적한 연구는 없었다.

**연구 질문**: 국내 금빛숲모기의 마이크로바이옴은 지역과 계절에 따라 어떻게 달라지는가? 지역을 가려낼 수 있는 세균 지표가 있는가? 그리고 *Wolbachia*는 얼마나 있는가?

---

## 연구 설계: 16개 지점, 세 번의 계절

시료는 질병관리청 매개체분석과와 전국 16개 권역 매개체 감시 거점센터가 BG-Sentinel 트랩과 블랙라이트 트랩으로 함께 채집했다(그림 1A). 채집은 6월(초여름), 8월(한여름), 9월(초가을)의 세 시기에 이루어졌고, 형태 검색표로 종을 동정한 성충만 분석했다. 생태적으로 비슷한 환경에서 잡힌 모기만 포함했다.

채집된 금빛숲모기는 모두 **1,861마리**로, 6월에 1,088마리, 8월에 599마리, 9월에 174마리였다. 시료 하나에 최대 10마리를 묶어 **36개 시료**를 만들었다. 제주(JJ)는 9월에만 채집되었다.

모기 몸 전체에서 DNA를 추출하고 16S rRNA 유전자의 V3–V4 영역을 Illumina MiSeq(2 × 300 bp)으로 읽었다. 판독 수는 6월 198만 8,731개, 8월 103만 1,419개, 9월 91만 3,364개였다. QIIME 2와 DADA2로 오류를 바로잡고 키메라를 제거했으며, 분류는 문(phylum)에서 속(genus) 수준까지만 했다. 16S 분석으로는 종 수준을 구별할 해상도가 부족하기 때문이다.

---

## 분석 방법: 다양도, 고유 세균, 네트워크, 해외 비교

군집 안의 다양도는 Shannon 지수로, 군집 사이의 차이는 Jaccard와 Bray–Curtis 거리로 비교했다. 검정에는 Kruskal–Wallis 검정과 PERMANOVA(999회 순열)를 쓰고 Benjamini–Hochberg 방법으로 다중 검정을 보정했다.

여기에 세 가지 분석을 더했다. 지역마다 그 지역에서만 나온 세균 속을 세었고, 베이지안 모형 기반 상관 네트워크(r = 0.5, P < 0.05 기준)로 채집 지점 사이의 군집 유사성을 그렸다. 또 캐나다 금빛숲모기의 공개 마이크로바이옴 데이터(Novakova et al., 2017)와 비교해 국내 모기에만 있는 세균을 찾았다.

---

## 주요 발견

### 1. 프로테오박테리아가 주류, 그 안에서 *Dickeya*와 *Spiroplasma*

문 수준에서는 Proteobacteria가 가장 많고 넓게 분포했으며, Firmicutes, Bacteroidota, Actinobacteria가 뒤를 이었다(그림 1D). 속 수준에서는 *Dickeya*, *Spiroplasma*, Enterobacterales가 가장 많았고, 세 시기의 평균에서도 *Dickeya*가 1위였다(그림 1E). 다양도는 강원(GW2) 시료가 가장 높고 제주가 그다음이었으며, 경기(GG) 시료가 가장 낮았다. 주좌표분석에서 채집 시기가 바뀌어도 늘 함께 묶이는 지점(CC2, CC3, GN1, GW2)이 있었고, 시기에 따라 위치가 바뀌는 지점(GB1, SD2)도 있었다.

<figure>
<img src="assets/img/blog/review_2026_AedesVexansMicrobiome/fig1.jpg" alt="금빛숲모기 채집 지점 지도와 희박화 곡선, 주좌표분석, 문 수준 조성, 월별 주요 속의 비율을 담은 그림">
<figcaption><strong>그림 1.</strong> 금빛숲모기 채집 지점과 마이크로바이옴의 전체 모습. (A) 16개 채집 지점. 말라리아 발생 보고와 웨스트나일바이러스 감염에 취약한 수역 면적을 기준으로 골랐다. (B) 잡음 제거 후 판독 수에 따른 희박화 곡선. (C) 속 수준 세균 군집의 주좌표분석. (D) 채집 지점별 문 수준 조성으로, Proteobacteria, Firmicutes, Bacteroidota가 우세하다. (E) 6월, 8월, 9월과 전체 평균의 주요 속 비율. 출처: Maigoro et al. (2026), <em>Microbiol. Spectr.</em> 14, e02587-25, Fig. 1. CC BY 4.0.</figcaption>
</figure>

### 2. 계절에 따라 다시 짜이는 군집

PERMANOVA에서 베타 다양도는 지역과 계절 모두에 따라 유의하게 달랐다(P < 0.05). 6월 시료는 Bacteroidota의 기여가 커 다양했고, 8월에는 Proteobacteria가 강하게 우세해지며 다양도가 줄었다. 9월에는 Bacteroidota와 Actinobacteriota가 여러 지역에 퍼져 다양도가 가장 넓었다. 기온과 강수량이 높아지는 한여름 8월에는 *Dickeya*가 압도적으로 많아졌는데, 연구진은 그 상대 풍부도가 두 배 넘게 늘었다고 보고했다.

지역 안에서도 변화가 컸다. 경기(GG)는 채집량이 시기에 따라 거의 변하지 않았지만 6월의 *Spiroplasma*·*Dickeya* 중심 군집이 8월에는 *Asaia*, *Pseudomonas*까지 포함한 다양한 군집으로 바뀌었다. 채집량이 줄어든 지역에서는 Enterobacterales가 줄고 *Asaia*가 늘어나는 경향이 보였다.

### 3. 지역마다 다른 고유 세균

그 지역에서만 나온 속은 충청(CC)이 약 21개로 가장 많고, 강원(GW) 17개, 전북(JB) 2개 순이었다. 9월에만 채집된 제주 모기는 다른 지역과 전혀 다른 조성을 보였는데, 주로 포유류 숙주와 관련된 Muribaculaceae, Lachnospiraceae, *Bacteroides* 등이 많았다. 상관 네트워크에서는 제주와 수도권 SD2 지점이 유의하게 연결되었고, 연구진은 두 곳이 모두 섬 지역으로 분류된다는 점을 들었다.

### 4. 국내 모기에만 있는 *Dickeya*

캐나다 데이터와 비교하자 *Dickeya*, *Lactococcus*, Acetobacteraceae는 국내 시료에서만 확인되었다. 그중 *Dickeya*는 여러 국내 지점에서 꾸준히 나오고 해외 데이터에는 없어, 연구진은 이를 국내 모기를 가려내는 지역 지표 후보로 제시했다. 반면 *Spiroplasma*, Enterobacterales, *Asaia*, *Pseudomonas*, *Acinetobacter*, *Microbacterium* 6개는 두 나라에 공통이었다. 연구진은 *Dickeya*가 작물 병원균을 많이 포함하는 속이라는 점에서, 모기가 감염된 작물의 꿀을 먹으며 얻었을 가능성을 제시했다.

### 5. *Wolbachia*는 세 시료에서만

*Wolbachia*는 16개 지점 가운데 세 시료, 곧 8월의 충청(CC2)과 전남(JN1), 6월의 수도권(SD2)에서만 적은 양으로 나왔고 9월에는 검출되지 않았다(그림 2). 같은 공생세균인 *Spiroplasma*가 세 시기 모두 넓게 분포하며 6월에 가장 많았던 것과 대조된다. 연구진은 *Wolbachia*가 이 개체군에서 안정적으로 유지되지 않는다고 보았다. 또 *Wolbachia*가 바이러스 증식을 억제한다는 기존 연구에 비추어, 그 부재가 웨스트나일바이러스에 대한 취약성을 높일 수 있다는 가설을 제시했다.

<figure>
<img src="assets/img/blog/review_2026_AedesVexansMicrobiome/fig2.jpg" alt="Spiroplasma와 Wolbachia의 시기별, 채집 지점별 풍부도를 비교한 막대그래프">
<figcaption><strong>그림 2.</strong> <em>Spiroplasma</em>와 <em>Wolbachia</em>의 분포. (A) 시기별 <em>Spiroplasma</em> 풍부도: 6월에 가장 많고 8월에 줄었다가 9월에 일부 회복했다. (B) 시기별 <em>Wolbachia</em> 풍부도: 6월과 8월에만 검출되었다. (C) 채집 지점·시기별 <em>Spiroplasma</em> 풍부도. (D) <em>Wolbachia</em>가 검출된 세 시료(CC2 8월, JN1 8월, SD2 6월). 출처: Maigoro et al. (2026), <em>Microbiol. Spectr.</em> 14, e02587-25, Fig. 8. CC BY 4.0.</figcaption>
</figure>

---

## 연구의 의의

이 연구는 국내 금빛숲모기의 세균 군집을 섬을 포함한 16개 지점과 세 계절에 걸쳐 그려 냈다. 군집은 고정된 것이 아니라 지역과 계절에 따라 다시 짜였고, 국내 모기에만 나타난 *Dickeya*는 지역 지표 후보로, *Asaia*와 Enterobacterales는 모기 채집량과 함께 변하는 세균으로 제시되었다. 연구진은 이런 고유 세균 신호가 마이크로바이옴 기반 매개체 감시의 기초가 될 수 있다고 보았다.

연구실의 다른 감시 기반 연구와 나란히 놓으면 대비도 뚜렷하다. 같은 전국 감시망으로 조사한 빨간집모기 복합종에서는 *Wolbachia*가 군집의 절반 가까이를 차지했지만(Lee et al., 2026), 금빛숲모기에서는 거의 나오지 않았다.

연구진은 한계도 밝혔다. 기온, 습도, 강수와 세균 군집의 관계는 같은 기간의 기상 자료로 직접 검정하지 않았으므로, 환경 요인의 영향은 아직 가설이다. *Dickeya*가 대물림되는 공생세균인지 환경에서 잠시 얻는 세균인지도 밝혀지지 않았다. 해외 비교는 웨스트나일바이러스 전파 위험이 낮은 캐나다 개체군과의 비교였으므로, 바이러스 유행 지역의 금빛숲모기와 직접 비교해야 지표로서의 의미를 확인할 수 있다. *Wolbachia* 부재와 바이러스 취약성의 연결도 이번 연구에서 시험하지 않은 가설이다.

---

## 참고문헌

- Maigoro, A. Y., Lee, J. H., Heo, D.-R., Yun, B.-R., Lee, H. I., & Kwon, H.-W. (2026). Spatiotemporal variation in the microbiome of *Aedes vexans* from Korea reveals regional markers linked to environmental risk factors. *Microbiology Spectrum*, 14(5), e02587-25. https://doi.org/10.1128/spectrum.02587-25
- Lee, J. H., Kim, H.-W., Mustafa, B., Lee, H. I., & Kwon, H. W. (2023). The relationships between microbiome diversity and epidemiology in domestic species of malaria-mediated mosquitoes of Korea. *Scientific Reports*, 13, 9081. https://doi.org/10.1038/s41598-023-35641-3
- Lee, J.-H., Lee, H.-I., & Kwon, H.-W. (2026). *Wolbachia* dominance and host-form-consistent geographic structuring of the *Culex pipiens* complex microbiome across the Republic of Korea. *Frontiers in Microbiology*, 17, 1984743. https://doi.org/10.3389/fmicb.2026.1984743
- Novakova, E., Woodhams, D. C., Rodríguez-Ruano, S. M., Brucker, R. M., Leff, J. W., Maharaj, A., Amir, A., Knight, R., & Scott, J. (2017). Mosquito microbiome dynamics, a background for prevalence and seasonality of West Nile virus. *Frontiers in Microbiology*, 8, 526. https://doi.org/10.3389/fmicb.2017.00526
