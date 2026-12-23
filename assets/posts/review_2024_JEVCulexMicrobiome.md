# 일본뇌염 모기 두 종의 몸속 세균 지도: 종보다 채집지가 갈랐다

**작은빨간집모기(*Culex tritaeniorhynchus*)**는 일본뇌염바이러스(JEV)의 주요 매개체로, 아시아와 아프리카, 중동, 남유럽에 널리 퍼져 있다. 그런데 국내에서는 다른 집모기인 *Culex orientalis*에서도 일본뇌염바이러스가 확인된 적이 있다. 이 모기가 일본뇌염을 옮기는 데 얼마나 관여하는지는 아직 잘 모른다.

모기의 몸속에는 수많은 세균이 산다. 이 세균 군집, 곧 **마이크로바이옴**은 모기의 발달과 면역, 병원체를 옮기는 능력에 영향을 줄 수 있다. 세균의 구성이 사는 곳에 따라 달라진다면, 몸속 세균은 모기가 어디서 자랐는지를 알려 주는 표지가 될 수도 있다. 그러나 국내 일본뇌염 매개 모기의 마이크로바이옴은 거의 알려지지 않았다.

이 연구는 전국 철새 도래지에서 채집한 두 모기 종의 세균 군집을 비교했다. 두 종의 군집은 통계적으로 구별되지 않을 만큼 닮았고, 군집 구성을 가른 것은 **종보다 채집 지점**이었다.

> **Lee, J.-H., Lee, H.-I., & Kwon, H.-W. (2024).** Geographical Characteristics of *Culex tritaeniorhynchus* and *Culex orientalis* Microbiomes in Korea. *Insects*, 15, 201. https://doi.org/10.3390/insects15030201

---

## 연구 배경

모기는 꽃꿀을 먹고 동물의 피를 빠는 과정에서 많은 세균을 얻는다. 모기 마이크로바이옴은 기본 생존에 필요한 핵심 군집과 특정 환경에서만 얻는 환경 군집으로 나뉘며, 여러 나라의 연구에서 지역에 따라 군집이 다르다는 결과가 보고되었다. *Wolbachia*, *Serratia*, *Asaia*, *Pantoea*, *Chromobacterium* 같은 세균은 지카, 뎅기, 말라리아 등의 전파에 관여하는 것으로 밝혀졌고, wMel 균주 *Wolbachia*를 지닌 *Aedes aegypti*를 퍼뜨려 뎅기열을 줄인 사례도 있다.

세균을 이용한 방제 전략을 쓰려면 먼저 그 지역 모기가 어떤 세균을 지니는지 알아야 한다. 그러나 국내 일본뇌염 매개 모기의 마이크로바이옴은 조사된 적이 거의 없었다.

**연구 질문**: 국내 작은빨간집모기와 *Cx. orientalis*는 어떤 세균 군집을 지니는가? 군집은 종에 따라 다른가, 채집 지역에 따라 다른가? 지역 특이 세균을 서식지 추적 표지로 쓸 수 있는가?

---

## 연구 설계: 철새 도래지 12곳의 여름 모기

시료는 질병관리청 기후변화 매개체 감시 거점센터의 지원으로 2021년 8월 1~15일 전국 12개 농촌 지역의 철새 서식지에서 채집했다. 지점마다 CDC 블랙라이트 트랩 2개와 BG-Sentinel 트랩 1개를 드라이아이스 유인원과 함께 설치했다. 암컷을 형태로 동정한 결과 작은빨간집모기 617마리, *Cx. orientalis* 54마리가 잡혔고, 두 종이 함께 나온 곳은 9곳이었다. 작은빨간집모기는 주로 남부에서, *Cx. orientalis*는 주로 북부에서 많이 잡혔다.

모기는 최대 10마리씩 묶어 DNA를 추출했고, 16S rRNA 유전자의 V3–V4 영역을 Illumina MiSeq으로 읽어 유효 판독 53만 6,574개를 얻었다. 분석은 QIIME 2와 EzBioCloud로 했다.

---

## 분석 전략: 같은 곳에서 잡힌 두 종을 나란히

종의 차이와 지역의 차이를 떼어 보려면 같은 지점에서 잡힌 두 종을 비교하는 것이 좋다. 연구진은 두 종이 함께 채집된 지점만 골랐고, 1% 미만인 세균 묶음이 판독의 30%를 넘는 시료 3개를 품질 기준에 따라 뺐다. 그 결과 **6개 지점(4, 5, 6, 9, 10, 11번)의 두 종, 모두 12개 풀**이 비교 대상이 되었다.

다양도는 Shannon 지수로, 군집 간 거리는 Bray–Curtis 거리의 주좌표분석(PCoA)과 PERMANOVA로 비교했다. 지역 표지 후보는 지점별 상대 풍부도를 Kruskal–Wallis 검정으로 비교해 골랐다.

---

## 주요 발견

### 1. 두 종의 세균 군집은 구별되지 않았다

종 사이의 Shannon 다양도는 차이가 없었고(Kruskal–Wallis H = 0.10, p = 0.74), PERMANOVA에서도 두 종의 군집은 유의하게 다르지 않았다. 지점별로 보면 *Cx. orientalis*의 다양도는 지역에 따라 유의하게 달랐고(9번 지점이 가장 높음), 작은빨간집모기는 6번 지점이 가장 높았지만 지점 간 차이가 유의하지 않았다.

검출된 43개 속 가운데 작은빨간집모기에서 26개, *Cx. orientalis*에서 31개가 나왔고, **14개 속(32.6%)을 두 종이 공유**했다. *Pantoea*, AF166259_g, *Asaia*, *Erwinia*, *Serratia*가 두 종 모두에서 우세한 공유 속이었다. Enterobacterales_uc와 *Diplorickettsia*는 *Cx. orientalis*에서만 나왔다.

### 2. 지점마다 다른 세균이 군집을 차지했다

세균은 7개 문으로 나뉘었고, 프로테오박테리아, 스피로헤타, 방선균, 후벽균이 전체의 95% 이상을 차지했다(그림 1A, B). 프로테오박테리아가 대체로 우세했지만 지점에 따라 크게 달랐다. 작은빨간집모기 4·6번과 *Cx. orientalis* 9·11번 시료에서는 90%를 넘은 반면, 10번 지점에서는 두 종 모두 스피로헤타가 50%를 넘었고, 5번 지점에서는 방선균이 다른 지점보다 많았다.

과 수준에서는 32개 과가 분류되었고 상위 10개 과가 70% 이상을 차지했다(그림 1C, D). 가장 많은 과는 *Erwiniaceae*였고, 그다음이 10번 지점 두 종에서 가장 많았던 *Spirochaetaceae*였다. 9번 지점에서는 두 종 모두 *Acetobacteraceae*가 많았다.

<figure>
<img src="assets/img/blog/review_2024_JEVCulexMicrobiome/fig1.jpg" alt="6개 지점의 두 모기 종 풀 시료별 문과 과 수준 세균 조성 막대그래프와 전체 평균">
<figcaption><strong>그림 1.</strong> 6개 지점에서 채집한 <em>Culex tritaeniorhynchus</em>(Ct)와 <em>Culex orientalis</em>(Co) 암컷 성충의 세균 군집 조성. 막대 하나가 한 종의 풀 시료 하나다. (A) 문 수준, (C) 과 수준 조성. (B, D) 전체 지점 평균(각각 문, 과 수준). 출처: Lee et al. (2024), <em>Insects</em> 15, 201, Fig. 4. CC BY 4.0.</figcaption>
</figure>

### 3. 군집은 종이 아니라 채집지별로 모였다

Bray–Curtis 거리의 주좌표분석에서 **5, 6, 9, 10번 지점은 두 종이 지점별로 모였다**(그림 2). 특히 4번과 10번 지점의 모기는 두 종 모두 다른 지점의 모기와 멀리 떨어져 있었다. 연구진은 이를 바탕으로 군집 구성의 변이가 주로 채집 지점에 따라 나타난다고 결론지었다. 다만 5번 지점에서는 같은 곳에서 잡혔는데도 두 종의 군집이 뚜렷이 달랐다.

<figure>
<img src="assets/img/blog/review_2024_JEVCulexMicrobiome/fig2.jpg" alt="두 모기 종의 세균 군집을 채집 지점별 색으로 표시한 Bray–Curtis 주좌표분석 그림">
<figcaption><strong>그림 2.</strong> 채집 지점에 따른 <em>Culex tritaeniorhynchus</em>(사각형)와 <em>Culex orientalis</em>(별) 암컷 성충 마이크로바이옴의 Bray–Curtis 거리 주좌표분석(PCoA). 색은 채집 지점(4, 5, 6, 9, 10, 11번)을 나타낸다. 출처: Lee et al. (2024), <em>Insects</em> 15, 201, Fig. 3. CC BY 4.0.</figcaption>
</figure>

### 4. 지역 표지 후보

연구진은 지점 특이 세균을 4개 지점에서 골랐다. 4번 지점은 *Pantoea* JTJJ_s 무리(상대 풍부도 38.7%), 5번은 *Micrococcales*, 6번은 *Gibbsiella quercinecans*와 *Serratia ficaria* 무리, 10번은 스피로헤타 *Entomospira*(59.8%)가 대표 후보였다. 이 후보들은 보정 전 p &lt; 0.05 기준으로 골랐으며, 같은 표에 실린 FDR 보정 p값은 약 0.77이었다.

---

## 연구의 의의

이 연구는 국내 일본뇌염 매개 모기 두 종의 마이크로바이옴을 전국 여러 지점에서 비교한 기준 자료다. 두 종은 같은 곳에 살 때 속 수준에서 32.6%를 공유하고 다양도와 차등 풍부도에서 차이가 없었는데, 연구진은 두 종이 비슷한 생태적 지위를 차지할 수 있다고 해석했다. 이는 *Cx. orientalis*가 일본뇌염바이러스를 옮길 가능성을 집중적으로 연구해야 한다는 주장으로 이어졌고, 연구진은 *Cx. orientalis*를 앞으로의 일본뇌염 감시에 포함하자고 권고했다.

방제 측면에서는 두 종 모두에서 *Pantoea agglomerans*와 *Asaia bogorensis*가 함께 나온 점이 주목되었다. *P. agglomerans*는 말라리아모기 중장에서 항말라리아 효과 단백질을 만들어 분비하는 데 쓰인 바 있고, *Asaia*는 유충과 성충이 먹이로 얻기도 하고 어미에서 새끼로 물려받기도 한다. 연구진은 두 세균을 모기의 매개 능력을 바꾸는 **파라트랜스제닉(paratransgenic)** 모기 개발의 유망한 후보로 보았고, *Pantoea*가 이 모기들에서 일본뇌염바이러스에 대한 방어에 관여하는지 확인할 필요가 있다고 밝혔다. 또 *Wolbachia*가 우세했던 다른 집모기 연구들과 달리, 이번 두 종에서는 *Erwiniaceae* 같은 다른 세균이 우세했다.

해석의 범위도 분명하다. 시료는 2021년 8월 보름 동안 한 차례 채집되었고, 지점마다 두 종 풀이 하나씩이다. 연구진은 해안에 가까운 5, 10, 11번 지점의 생태계가 다를 수 있다고 보았고, 유충 서식 수역이나 성충의 먹이와 흡혈 같은 환경 요인이 군집에 영향을 준다고 적었지만, 이번 연구에서 이를 함께 조사하지는 않았다. 그래서 모기와 주변 환경 자료를 함께 모아 데이터베이스를 만들고, 시간과 공간에 걸친 조사로 넓히는 것을 다음 과제로 제시했다. 지역 표지가 모기 이동이나 유입 모기 추적에 쓰이려면 이런 반복 조사가 먼저 필요하다.

이 논문은 말라리아 매개 모기를 다룬 연구실의 2023년 마이크로바이옴 연구를 일본뇌염 매개 모기로 넓힌 것이며, 이후 빨간집모기 복합종 연구(2026)로 이어졌다. 염기서열 자료는 NCBI BioProject PRJNA847343에 공개되어 있다.

---

## 참고문헌

- Lee, J.-H., Lee, H.-I., & Kwon, H.-W. (2024). Geographical Characteristics of *Culex tritaeniorhynchus* and *Culex orientalis* Microbiomes in Korea. *Insects*, 15, 201. https://doi.org/10.3390/insects15030201
- Lee, J. H., Kim, H.-W., Mustafa, B., Lee, H. I., & Kwon, H. W. (2023). The relationships between microbiome diversity and epidemiology in domestic species of malaria-mediated mosquitoes of Korea. *Scientific Reports*, 13, 9081. https://doi.org/10.1038/s41598-023-35641-3
- Kim, H., Cha, G.-W., Jeong, Y. E., Lee, W.-G., Chang, K. S., Roh, J. Y., Yang, S. C., Park, M. Y., Park, C., & Shin, E.-H. (2015). Detection of Japanese Encephalitis Virus Genotype V in *Culex orientalis* and *Culex pipiens* (Diptera: Culicidae) in Korea. *PLoS ONE*, 10, e0116547. https://doi.org/10.1371/journal.pone.0116547
- Wang, S., Ghosh, A. K., Bongio, N., Stebbings, K. A., Lampe, D. J., & Jacobs-Lorena, M. (2012). Fighting malaria with engineered symbiotic bacteria from vector mosquitoes. *Proceedings of the National Academy of Sciences USA*, 109, 12734–12739. https://doi.org/10.1073/pnas.1204158109
- Utarini, A., et al. (2021). Efficacy of *Wolbachia*-infected mosquito deployments for the control of dengue. *New England Journal of Medicine*, 384, 2177–2186. https://doi.org/10.1056/NEJMoa2030243
- Lee, J.-H., Lee, H.-I., & Kwon, H.-W. (2026). *Wolbachia* dominance and host-form-consistent geographic structuring of the *Culex pipiens* complex microbiome across the Republic of Korea. *Frontiers in Microbiology*, 17, 1984743. https://doi.org/10.3389/fmicb.2026.1984743
