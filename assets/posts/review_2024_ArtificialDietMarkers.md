# 겨울을 난 꿀벌의 봄 밥상: 인공 먹이의 효과를 유전자 표지로 읽다

이른 봄의 벌통은 배가 고프다. 겨울을 버틴 일벌들은 새끼를 다시 길러야 하지만, 들판에는 아직 꽃이 드물다. 꿀벌은 꽃가루에서 단백질을 얻는데, 꽃가루가 끊기면 벌통에 저장해 둔 꿀벌빵(bee bread)을 먼저 쓰고, 그다음엔 자기 몸의 비축분을 깎아 쓴다. 이 상태가 길어지면 새끼를 더는 기를 수 없다.

그래서 양봉가들은 꽃가루가 부족한 이른 봄, 건조한 여름, 추운 가을에 **대용 먹이(꽃가루 대용 인공 먹이)**를 준다. 그러나 여러 대용 먹이의 효과를 일관되게 뒷받침하는 연구는 부족하고, 진짜 꽃가루는 비싼 데다 병을 옮길 수도 있다. 무엇보다 어떤 먹이가 꿀벌에게 "좋은지"를 판단할 표준 분자 지표가 없다.

이 연구는 겨울을 난 서양꿀벌 군집에 네 가지 인공 먹이를 주고, 먹이 단백질이 꿀벌의 몸으로 얼마나 옮겨 가는지, 바이러스와 면역·발달 유전자가 어떻게 변하는지를 함께 측정했다. 그리고 통계와 기계학습으로 먹이에 반응하는 **표지 유전자 여섯 개**를 골라, 어느 인공 먹이가 천연 먹이인 꿀벌빵에 가장 가까운지 비교했다.

> **Frunze, O., Kim, H., Lee, J.-H., & Kwon, H.-W. (2024).** The Effects of Artificial Diets on the Expression of Molecular Marker Genes Related to Honey Bee Health. *International Journal of Molecular Sciences*, 25, 4271. https://doi.org/10.3390/ijms25084271

---

## 연구 배경

단백질은 꿀벌 몸에서 지방체 발달, 에너지 저장, 난황 단백질인 비텔로제닌(vitellogenin)과 항균 펩타이드의 생산에 쓰인다. 육아벌의 머리에 있는 하인두샘이 자라려면 꽃가루를 먹어야 하고, 꽃가루가 끊긴 벌통에서는 일벌이 어린 애벌레를 먹어 치우는 일까지 일어난다. 연구진은 이런 이유로 꿀벌이 단백질 결핍을 연구하기 좋은 모델이라고 보았다.

영양과 면역의 관계도 중요하다. 다른 곤충에서 먹이를 바꾸면 면역 유전자(Toll, Imd 경로)가 비면역 유전자보다 더 강하게 반응한다는 보고가 있다. 그러나 먹이 단백질과 면역의 관계에 대한 관심에 비해, 가장 좋은 먹이를 가려낼 표준적인 분자 효과와 영양 표지는 정립되지 않았다.

**연구 질문**: 인공 먹이마다 단백질 함량, 소화율, 몸 단백질로의 전환은 얼마나 다른가? 먹이는 봄철 바이러스 수준과 면역·발달 유전자 발현을 어떻게 바꾸는가? 어떤 유전자가 영양 상태의 표지가 될 수 있고, 어느 인공 먹이가 꿀벌빵에 가장 가까운가?

---

## 실험 설계: 강릉 양봉장의 15개 군집

시험은 2023년 강릉 양봉장의 서양꿀벌(*Apis mellifera ligustica*) 15개 군집에서, 자연 꽃가루와 꿀이 드문 이른 봄에 했다. 다섯 집단에 군집을 세 개씩 배정했다.

- **Diet 1, Diet 2**: 맥주효모, 설탕, 난황 등을 바탕으로 한 시험용 대용 먹이. 두 먹이 모두 콩 단백 소재(Soytide)를 넣었고, Diet 1은 감귤즙을 더 많이, Diet 2는 감귤즙을 줄이는 대신 사과즙과 클로렐라 분말을 넣었다.
- **Megabee**: 꽃가루 없이 식물 단백질을 섞은 미국 시판 먹이
- **Control-P**: 천연 꿀과 꿀벌빵이 든 소비만 받은 양성 대조군
- **Control-N**: 대용 먹이를 받았지만 3월 말부터 석고병(chalkbrood) 증상이 나타나 5월 말에 무너진 군집. 연구진은 이를 굶긴 음성 대조군이 아닌 "정상이 아닌" 군집으로 분류했다.

급이 전인 2월 16일과 20일간 급이한 뒤인 3월 8일에 월동벌을 채취했다. 3월 말에는 새로 나온 벌을, 급이를 끝내고 한 달쯤 지난 4월 20일에는 육아벌과 꽃가루를 지고 돌아오는 수확벌을 채취해 장기 효과를 보았다.

---

## 측정과 분석: 단백질, 유전자, 그리고 기계학습

먹이와 꿀벌의 머리, 가슴, 배(소화관 제거), 뒷창자의 수용성 단백질을 BCA 방법으로 따로 쟀다. 먹이의 단백질과 뒷창자에 남은 단백질을 비교해 소화율을 계산했다.

유전자는 정량 PCR로 13개를 측정했다. 활성산소 제거 효소(*SOD1*, *SOD2*, *Trxr1*), 선천면역 경로(Toll: *spz*, *dorsal 1*; Imd: *PGRP-LC*, *relish*; JAK/STAT: *domeless*), 항균 펩타이드(*defensin 2*, *apid 1*), 영양·발달 유전자(*vg*, *JHAMT*, *TOR1*)다. 날개불구바이러스(DWV)와 낭충봉아부패병바이러스(SBV)도 함께 쟀다.

단백질 지표와 유전자 발현을 합친 18개 변수로 계층적 군집분석(AHC)과 주성분분석(PCA)을 하고, 일래스틱넷(elastic net) 회귀로 먹이·몸 부위 단백질을 가장 잘 예측하는 유전자를 골랐다.

---

## 주요 발견

### 1. 단백질이 많고 잘 소화되는 먹이는 꿀벌빵과 Diet 2

꿀벌빵의 단백질 함량은 **20.59%**였고 그중 **73.56%**가 소화되었다. 인공 먹이 가운데서는 Diet 2가 수용성 단백질 8.81%, 소화율 43.54%로 가장 높았다(그림 1). 먹이의 단백질 함량과 소화율은 매우 강하게 상관했다(r = 0.974). 소화율을 단백질 함량으로 나눈 값은 대부분 3.05~3.57이었지만 Diet 2는 4.9로 더 높았다. 20일 급이 뒤 꿀벌빵은 머리와 가슴의 단백질을, Diet 2는 지방체가 있는 배의 단백질을 더 많이 늘렸다.

<figure>
<img src="assets/img/blog/review_2024_ArtificialDietMarkers/fig1.jpg" alt="다섯 먹이 집단의 먹이 단백질 함량과 소화율, 꿀벌 머리·가슴·배의 단백질 농도와 급이 중 변화를 비교한 막대그래프">
<figcaption><strong>그림 1.</strong> 이른 봄 급이 뒤 월동 꿀벌에서 먹이의 단백질 함량과 꿀벌 몸으로의 전환(시료 채취 2023년 3월 8일). (A) 먹이의 단백질 비율과 꿀벌의 단백질 소화율. (B) 꿀벌 머리, 가슴, 배(소화관 제거)의 단백질 농도. (C) 급이 기간 동안의 단백질 농도 변화(먹이 단백질이 몸 단백질로 전환된 양, 배는 소화관 제거). 막대 위 글자는 일원분산분석과 Duncan 사후검정(p &lt; 0.05)에 따른 유의 차이다. 출처: Frunze et al. (2024), <em>Int. J. Mol. Sci.</em> 25, 4271, Fig. 1. CC BY 4.0.</figcaption>
</figure>

### 2. 바이러스: 이른 봄엔 대용 먹이 쪽이 낮았지만, 오래가지는 않았다

SBV는 검출되지 않았다. DWV는 급이 전후(2월 16일과 3월 8일) 모두 대용 먹이 군집의 벌에서 월동 꿀벌빵을 먹은 Control-P보다 낮았다. 그러나 자연 꽃가루가 나오고 비행이 늘어난 3월 말에는 Diet 2 군집만 낮은 수준을 유지했다. 4월 20일에는 모든 군집의 육아벌에서 DWV가 낮았지만 수확벌은 군집에 따라 높기도 낮기도 해, 연구진은 일의 종류에 따른 차이를 시사하며 대용 먹이의 장기 효과는 거의 없거나 판단할 수 없다고 보았다.

### 3. 기계학습이 고른 여섯 개의 표지 유전자

AHC와 PCA 모두에서 Diet 2와 Control-P의 벌이 가까이 모였다. PCA의 첫 주성분이 변이의 49.34%를 설명했고, 적재값 상위 5개는 *SOD2*, *SOD1*, *dorsal 1*, *JHAMT*, *TOR1*이었다. 일래스틱넷 네 모델 중 먹이 단백질 모델(모델 1)의 평균제곱오차가 1.983으로 가장 낮았고, 결정계수는 모델 1과 2에서 0.935와 0.915였다. 모든 모델에서 *TOR1*, *SOD1*, *defensin 2*가 주된 변수였고, *vg*는 몸 부위 단백질과, *JHAMT*와 *Trxr1*은 먹이·배 단백질과 연관되었다. 이렇게 고른 표지가 **SOD1, Trxr1, defensin 2, JHAMT, TOR1, vg**다.

Diet 2를 먹은 벌에서는 *defensin 2*가 늘었고, 나머지 표지는 급이 뒤 줄어드는 경향을 보이며 Control-P에 가까워졌다(그림 2). *JHAMT*는 Control-P와 유의한 차이가 없었고, *TOR1*, *SOD1*, *Trxr1*은 겹쳤으며, *vg*는 Control-P보다 낮았다. 연구진은 Diet 2의 효과가 꿀벌빵에 견줄 만하다고 판단했다.

<figure>
<img src="assets/img/blog/review_2024_ArtificialDietMarkers/fig2.jpg" alt="여섯 표지 유전자 발현의 원형 그림과 다섯 꿀벌 집단의 13개 유전자 발현 열지도">
<figcaption><strong>그림 2.</strong> 영양과 머리·가슴·배 단백질에 따라 선정한 표지 유전자의 발현(시료 채취 2023년 3월 8일). (A) 여섯 표지 유전자 발현의 원형 그림. (B) 꿀벌 집단(가로)과 13개 유전자(세로)를 군집화한 열지도로, 표지 유전자는 파란 점선 상자로 표시했다. 상자의 A는 영양 반응에 따른 유의한 상향 조절, B–D는 하향 조절을 뜻한다(p &lt; 0.05, 일원분산분석과 Duncan 사후검정). 출처: Frunze et al. (2024), <em>Int. J. Mol. Sci.</em> 25, 4271, Fig. 5. CC BY 4.0.</figcaption>
</figure>

### 4. 병이 오기 전 먼저 움직인 면역 유전자

급이 뒤 대부분의 벌에서 *SOD1*은 줄고 *SOD2*는 늘었으며, *dorsal 1*, *relish*, *defensin 2*가 대체로 늘었다(Diet 1의 *defensin 2*는 반대). 눈에 띄는 것은 Control-N이다. 3월 8일 이 군집의 벌에서만 세 면역 경로의 인식 단계 유전자(*spz*, *PGRP-LC*, *domeless*)와 항균 펩타이드 *apid 1*이 유의하게 늘었는데, 석고병 증상은 그 뒤인 3월 말에 나타났다. 연구진은 인식 단계 유전자를 석고병 같은 건강 문제를 찾는 후속 연구의 후보로 제안했다.

### 5. 휴면에서 발달로: 영양이 켜는 분자 스위치

*TOR1*은 급이 뒤 전반적으로 줄었다. Control-N과 Diet 1에서는 *vg*가 줄고 *JHAMT*가 늘었는데, 연구진은 이를 꿀벌의 노화에 해당하는 변화로 보았다. 이를 바탕으로 연구진은 월동벌이 휴면에서 발달로 넘어갈 때 영양 자극이 *JHAMT* 증가와 *TOR1*, *vg* 감소로 이어진다는 분자 모델을 제시했다.

---

## 연구의 의의

이 연구는 인공 먹이를 고르는 기준을 단백질 함량과 소화율, 몸으로의 전환, 그리고 유전자 표지로 넓혔다. 이 기준에서 Diet 2는 천연 먹이인 꿀벌빵과 가장 비슷한 특성을 보였다. 또 건강이 나빠진 벌은 같은 먹이에도 건강한 벌과 다르게 반응했고, 면역 인식 유전자가 증상보다 먼저 움직였다.

연구진은 한계도 분명히 했다. 군집이 일찍 무너져 현장 실험이 중단되는 것을 막으려고 굶긴 음성 대조군을 두지 않았기 때문에, 표지 유전자의 증가와 감소가 건강에 좋은지 나쁜지 판정하지 않았다. 유전자 발현의 과다, 정상, 과소 수준도 아직 표준화되지 않았다. 대용 먹이가 DWV에 주는 효과는 안정적이라고 말할 수 없었고, 이른 봄 급이의 장기 효과도 판단할 수 없었다.

이 논문은 같은 해 연구실이 발표한 이른 봄 대용 먹이 비교 연구(Kim et al., 2024)와 함께, 기후 변화 속에서 계절적 영양 결핍을 덜어 줄 먹이를 분자 지표로 고르는 연구실의 작업을 잇는다.

---

## 참고문헌

- Frunze, O., Kim, H., Lee, J.-H., & Kwon, H.-W. (2024). The Effects of Artificial Diets on the Expression of Molecular Marker Genes Related to Honey Bee Health. *International Journal of Molecular Sciences*, 25, 4271. https://doi.org/10.3390/ijms25084271
- Kim, H., Frunze, O., Maigoro, A. Y., Lee, M.-L., Lee, J.-H., & Kwon, H.-W. (2024). Comparative Study of the Effect of Pollen Substitute Diets on Honey Bees during Early Spring. *Insects*, 15, 101. https://doi.org/10.3390/insects15020101
- Brodschneider, R., & Crailsheim, K. (2010). Nutrition and health in honey bees. *Apidologie*, 41, 278–294. https://doi.org/10.1051/apido/2010012
- Noordyke, E. R., & Ellis, J. D. (2021). Reviewing the efficacy of pollen substitutes as a management tool for improving the health and productivity of western honey bee (*Apis mellifera*) colonies. *Frontiers in Sustainable Food Systems*, 5, 772897. https://doi.org/10.3389/fsufs.2021.772897
- DeGrandi-Hoffman, G., Chen, Y., Rivera, R., Carroll, M., Chambers, M., Hidalgo, G., & Watkins de Jong, E. (2016). Honey bee colonies provided with natural forage have lower pathogen loads and higher overwinter survival than those fed protein supplements. *Apidologie*, 47, 186–196. https://doi.org/10.1007/s13592-015-0386-6
