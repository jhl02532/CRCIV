# 꿀벌이 싫어하는 냄새를 컴퓨터로 찾다: 머신러닝이 고른 기피 물질, 들판의 꿀벌을 돌려세우다

서양꿀벌(*Apis mellifera*)은 식량 작물의 3분의 1 가까이의 꽃가루받이를 돕는다. 그런데 지난 10년 동안 양봉가들은 해마다 벌통의 60% 넘게 잃는다고 보고했고, 기생충인 응애, 기후변화, 농약이 원인으로 꼽힌다. 농약을 뿌린 밭에서 먹이를 모은 일벌은 잔류 농약을 벌통으로 가져오고, 이는 치사량 아래의 농도에서도 군집의 생존을 위협한다.

미국 캘리포니아대학교 리버사이드(UC Riverside) 연구진은 꿀벌이 싫어하는 냄새 물질을 농약에 섞어, 꿀벌이 농약을 친 작물에 다가가지 않게 하자고 제안한다. 걸림돌은 그런 냄새를 찾기 어렵다는 점이다. 꿀벌은 170개가 넘는 냄새 수용체 유전자와 21개의 IR 유전자로 냄새를 맡는다. 연구진에 따르면 곤충 냄새 수용체 계열이 밝혀진 뒤 20년 동안 미국 환경보호청(EPA)에 새 기피제용으로 등록된 새 기피 냄새 물질은 하나도 없었다.

이 연구는 UC 리버사이드 분자·세포·시스템생물학과의 Joel Kowalewski와 같은 대학 곤충학과 통합꿀벌연구센터(CIBER)의 Barbara F. Baer-Imhoof가 공동 제1저자로, 분자·세포·시스템생물학과의 Anandasankar Ray가 교신저자로 참여해 *eLife*에 발표했다. 연구진은 분자의 3차원 구조만으로 꿀벌 기피 여부를 예측하는 **머신러닝 모델**을 만들고, 실험실 행동 시험 결과를 다시 학습시키는 두 번의 과정을 거쳐 후보를 골랐다. 그렇게 고른 물질들은 실험실을 넘어 **들판을 자유롭게 나는 꿀벌**까지 물리쳤다.

> **Kowalewski, J., Baer-Imhoof, B. F., Guda, T., Luy, M., DePalma, P., Baer, B., & Ray, A. (2026).** Machine learning of honey bee olfactory behavior identifies repellent odorants in free-flying bees in the field. *eLife*, 14, RP104831. https://doi.org/10.7554/eLife.104831

---

## 연구 배경

꿀벌의 더듬이에 닿는 냄새 물질은 대부분 여러 수용체를 동시에 켜거나 끈다. 이 조합 덕분에 적은 수의 수용체로 무수한 냄새를 구별하지만, 그만큼 모델링은 어렵다. 냄새 평가에서 행동 결정에 이르는 경로도 아직 잘 모르며, 연구진은 수용체 수준의 예측 모델을 세울 만큼 후각계를 알려면 수년과 막대한 비용이 든다고 보았다.

연구진은 앞서 머신러닝으로 모기 기피제와 사람의 냄새 지각을 예측했지만, 모기와 달리 꿀벌은 기피 물질 자료가 훨씬 적다. 기존 꿀벌 기피 후보인 2-헵타논이나 라벤더·타임 정유는 효과가 낮아 농업 현장에서 실용적이지 않았다.

**연구 질문**: 적은 꿀벌 행동 자료만으로 화학 구조에서 기피 여부를 예측할 수 있는가? 예측된 물질은 실험실과 들판의 꿀벌을 실제로 물리치는가? 그리고 다른 곤충까지 물리치지는 않는가?

---

## 방법 1: 3차원 구조로 '싫은 냄새'를 배우다

연구진은 기존 문헌에서 꿀벌의 냄새 행동 자료를 모아 학습 세트를 만들었다. 처음에는 184개, 다음 단계에서는 203개 물질이다. 문헌의 기피 점수(최대 5)가 1을 넘으면 '기피', 중립이나 유인이면 '비활성'으로 나누고, 자료를 학습용과 시험용으로 90:10으로 나눴다.

각 물질은 RDKit로 3차원 구조를 만들어 MMFF94 역장으로 최적화한 뒤, AlvaDesc로 분자 모양 등을 나타내는 물리화학 특징 5,290개를 계산했다. RBF 커널 서포트 벡터 머신(SVM)과 재귀적 특징 제거로 250개 분할(10겹 교차검증 25회 반복)에서 특징 중요도를 평가하고, 다른 알고리즘으로 다시 순위를 매겨 1차 모델의 특징 45개를 골랐다. 최종 예측은 SVM, 그래디언트 부스팅, 정칙화 랜덤 포레스트 세 알고리즘을 합친 것이며, 교차검증 평균 AUC는 0.88이었다.

이 모델로 MolPort 데이터베이스의 약 4,500만 개 분자를 평가해, 기피 점수 0.9 이상인 구조적으로 다양한 139개 물질을 골랐다.

---

## 방법 2: 시험 결과를 다시 학습에 넣다

학습 세트에는 벤즈알데하이드나 제라니올처럼 다른 곤충도 쫓는 물질이 있었다. 농약에 섞을 기피제라면 해충은 쫓지 않는 편이 낫기에, 연구진은 후보 일부를 사과식초 미끼 덫으로 노랑초파리(*Drosophila melanogaster*)에 먼저 시험하고, 초파리의 덫 진입을 50% 미만으로만 줄인 물질을 꿀벌 시험에 넘겼다.

꿀벌 시험은 지름 15 cm 페트리 접시에서 한 두 선택 시험이다. 양쪽 여과지에 용매(아세톤)와 후보 물질을 처리하고 그 위에 꿀물을 올린 뒤, 채집벌 나이(13~19일령)의 배고픈 일벌 5마리를 넣고 1시간 동안 촬영해 첫 번째 벌이 어느 쪽 꿀을 먼저 먹는지 기록했다. 1차 후보 15개 중 다수에서 벌이 대조 쪽을 더 찾았지만, McNemar 검정에서 유의한 것은 BR1(p = 0.001)과 대조 기피제 DEET(p < 0.0001)뿐이었다.

연구진은 이 15개 물질의 정량 자료를 학습 세트에 더해 모델을 다시 만들고, 약 1,000만 개 화합물을 새로 탐색했다. 증발 속도가 들판의 효과 지속 시간에 영향을 줄 수 있어, 1,931개 화합물로 증기압 예측 모델도 만들었다. 그리고 예측 기피값이 높으면서 세 증기압 범주(매우 낮은 고체·액체, 낮은 액체)에 드는 28개를 골랐다. 2차 시험에서는 꿀물 대신 순수한 꿀 70 μL를 써서 참여율이 68%에서 81%로 올랐고, 1시간 뒤 양쪽 꿀의 섭취량도 평가할 수 있었다.

---

## 주요 발견

### 1. 2차 후보 대다수가 실험실 꿀벌을 물리쳤다

2차 후보 대부분에서 첫 번째 벌은 대조 쪽 꿀을 골랐다(그림 1B). 그림에 유의 표시가 붙은 것은 28개 중 13개였고, 이 기피 효과는 3개 이상의 서로 다른 봉군에서 반복되었다. 28개 중 15개에서는 벌이 처리 쪽 꿀을 대조 쪽보다 유의하게 덜 먹었다(그림 1C).

<figure>
<img src="assets/img/blog/trend_2026_HoneyBeeRepellentML/fig1.jpg" alt="두 단계 머신러닝 과정, 2차 후보 28개에 대한 꿀벌의 첫 선택과 꿀 섭취량, 상위 7개 물질에 대한 초파리 덫 진입률을 보여 주는 그림">
<figcaption><strong>그림 1.</strong> 머신러닝 모델의 반복 학습과 예측 기피 물질의 시험. (A) 두 단계로 이루어진 계산·행동 시험 과정. (B) 두 선택 접시 시험에서 첫 번째 벌이 기피 물질 쪽 또는 대조 쪽을 고른 비율(%). 양쪽 용기에 순수한 꿀 70 μl를 넣었다. (C) 두 선택 접시 시험에서 양쪽 용기의 평균 꿀 섭취량(N = 460 접시). (D) 들판 시험에 쓸 처리량(0.1 mg/cm²)의 예측 기피 물질을 넣고 10% 사과식초로 유인한 덫에 들어간 초파리의 평균 비율(N = 10~14회, 회당 약 20마리). 출처: Kowalewski et al. (2026), <em>eLife</em> 14, RP104831, Fig. 3. CC BY 4.0.</figcaption>
</figure>

### 2. 꿀벌을 쫓은 물질이 초파리는 쫓지 않았다

가장 강한 기피 효과를 보인 일곱 물질 ethyl m-tolylacetate(BR3.15), N-(3-ethoxypropyl)(2-iodophenyl)carboxamide(BR3.30), ethyl 2-(2,3-dihydro-1H-inden-1-yl)acetate(BR3.3A), 3-bromo-N-ethylbenzamide(BR3.47), ethyl 2-iodobenzoate(BR3.81), 2-isopropoxy-1,2-diphenylethanone(BR4.5), hexanophenone(BR3.5)을 들판 처리 농도(약 0.1 mg/cm²)로 시험하자, 초파리는 어느 물질도 대조군보다 피하지 않았다(그림 1D). 연구진은 새 기피 물질이 초파리 같은 다른 곤충은 쫓지 않음을 시사한다고 보았다.

### 3. 들판의 꿀벌도 처리된 먹이를 피했다

마지막 시험은 들판의 채집벌이 주인 없는 꿀을 훔쳐 가는 도봉(robbing) 습성을 이용했다. 연구진은 꿀을 물에 50%로 희석해 뿌린 밀랍 소초판 세 장에 각각 용매(아세톤), 후보 물질, DEET를 같은 양(약 0.1 mg/cm²)으로 처리해 벌통 줄 5 m 앞에 세웠다. 소초판 위치는 무작위로 바꿨고, 대조가 더는 벌을 끌지 못하는 25분까지 5분 간격으로 벌을 셌다.

<figure>
<img src="assets/img/blog/trend_2026_HoneyBeeRepellentML/fig2.jpg" alt="들판 도봉 시험 사진과 소초판별 방문 꿀벌 수의 시간 변화, 누적 방문 수 막대그래프">
<figcaption><strong>그림 2.</strong> 도봉 시험을 이용한 상위 기피 물질의 들판 시험. (A) 도봉 시험 장면. (B) 각 물질(0.1 mg/cm²)을 처리한 소초판에 찾아온 채집벌 평균 수의 시간 변화. 매 시험에서 DEET를 양성 대조, 아세톤을 음성 대조로 썼다(N = 6~18). (C) B의 시점들에서 센 벌 수를 합한 물질별 평균. (D) 원래 농도(0.1 mg/cm²)와 절반 농도(0.05 mg/cm²)로 시험한 두 물질의 평균 누적 방문 수(N = 4). 쌍별 비교에는 Kruskal–Wallis 검정을 썼다. 출처: Kowalewski et al. (2026), <em>eLife</em> 14, RP104831, Fig. 4. CC BY 4.0.</figcaption>
</figure>

본문에 따르면 일곱 물질 모두 기피 효과를 보였고, 그중 세 물질은 시험이 끝날 때까지 꿀벌을 물리쳤다(그림 2B). 그림 2C에서 아세톤 대조보다 누적 방문 수가 유의하게 적다는 표시가 붙은 것은 hexanophenone(BR3.5)을 뺀 여섯 물질이다. BR3.5는 처음 5분 동안은 방문이 적었지만 15분부터는 대조와 비슷하거나 더 많았다. 가장 점수가 높았던 BR4.5와 BR3.81은 절반 농도(0.05 mg/cm²)에서도 유의한 기피 효과를 보였는데(그림 2D), 연구진은 공개된 심사 답변에서 절반 농도에서는 기피 효과가 줄었다고 밝혔다.

---

## 연구의 의의

연구진은 이 결과가 화학 구조만으로 꿀벌의 기피 반응을 모델링하고 수백만 개 화합물에서 강한 기피 물질을 효율적으로 골라낼 수 있음을 보여 준다고 정리했다. 들판 시험은 기피 냄새로 처리 구역의 꿀벌 활동을 줄여 농약 노출 위험을 낮출 수 있음을 시사하며, 연구진은 같은 접근을 다른 종에도 넓힐 수 있다고 보았다.

한계도 있다. 1차 학습 자료는 시험 방법과 농도가 제각각인 옛 연구들에서 모은 적은 자료였다. 심사자는 2차 학습의 개선을 보여 줄 정량 근거가 부족하다고 지적했고, 연구진은 답변에서 행동 시험 성공률이 1차 약 20%에서 2차 50% 이상으로 올랐다고 밝혔다. 초파리는 실제 농업 해충이 아니며, 진짜 해충에 대한 시험은 이번 연구 범위 밖이었다. 들판 시험도 실제 농약 처리 작물이 아닌 벌통 앞 소초판에서 했고, 절반 농도는 두 물질에서만 추가로 시험했다. 연구진은 효과의 최적화, 꿀벌 행동과 군집 건강에 미치는 장기 영향, 해충 관리에 통합할 적용 방법을 더 연구해야 한다고 밝혔다. 코드는 특허 출원 중이라 요청 시 비상업적 용도로만 제공되며, 일부 저자는 관련 특허의 발명자다.

---

## 우리 연구와의 연결

연구소는 서양꿀벌(*Apis mellifera*)과 동양꿀벌(*Apis cerana*)의 더듬이 후각을 비교했고, 응애 방제제 플루발리네이트나 제초제 2,4-D가 치사량 아래에서도 꿀벌의 후각 반응과 학습·기억을 떨어뜨린다고 보고해 왔다. 이번 연구는 같은 문제를 농약 노출 자체를 줄이는 쪽에서 다룬다. 다만 기피 물질은 서양꿀벌에서만 시험되었으므로, 동양꿀벌에서 어떻게 작용할지는 이 논문으로 알 수 없다.

연구소는 식물 정유와 바닐린을 섞은 모기 기피제를 실험실과 들판에서 시험한 바 있고, 바이오센서와 인공지능을 결합하는 연구도 하고 있다. 냄새 물질의 구조로 곤충의 행동을 예측하는 이번 접근은 기피 물질 탐색에 인공지능을 쓰는 한 방식으로 참고할 만하다.

---

## 참고문헌

- Kowalewski, J., Baer-Imhoof, B. F., Guda, T., Luy, M., DePalma, P., Baer, B., & Ray, A. (2026). Machine learning of honey bee olfactory behavior identifies repellent odorants in free-flying bees in the field. *eLife*, 14, RP104831. https://doi.org/10.7554/eLife.104831
- Robertson, H. M., & Wanner, K. W. (2006). The chemoreceptor superfamily in the honey bee, *Apis mellifera*: expansion of the odorant, but not gustatory, receptor family. *Genome Research*, 16, 1395–1403. https://doi.org/10.1101/gr.5057506
- Paoli, M., & Galizia, C. G. (2021). Olfactory coding in honeybees. *Cell and Tissue Research*, 383, 35–58. https://doi.org/10.1007/s00441-020-03385-5
- Rieth, J. P., Wilson, W. T., & Levin, M. D. (1986). Repelling honeybees from insecticide-treated flowers with 2-heptanone. *Journal of Apicultural Research*, 25, 78–84. https://doi.org/10.1080/00218839.1986.11100697
- Jung, J. W., Park, K. W., Oh, H.-W., & Kwon, H. W. (2014). Structural and functional differences in the antennal olfactory system of worker honey bees of *Apis mellifera* and *Apis cerana*. *Journal of Asia-Pacific Entomology*, 17(3), 639–646. https://doi.org/10.1016/j.aspen.2014.01.012
- Lim, S., Yunusbaev, U., Ilyasov, R., Lee, H. S., & Kwon, H. W. (2020). Abdominal contact of fluvalinate induces olfactory deficit in *Apis mellifera*. *Pesticide Biochemistry and Physiology*, 164, 221–227. https://doi.org/10.1016/j.pestbp.2020.02.005
- Yun, Y., Kim, H. J., Lim, S.-H., Lee, J.-H., & Kwon, H. W. (2023). Cognitive impairment caused by abdominal exposure with fluvalinate in the Western honey bee, *Apis mellifera*. *Apidologie*, 54, 48. https://doi.org/10.1007/s13592-023-01026-8
- Kim, H., Frunze, O., Kim, K.-H., & Kwon, H.-W. (2025). Sub-lethal exposure to 2,4-Dichlorophenoxyacetic acid disrupts nursing and foraging behaviors in honey bees. *Environmental Pollution*, 368, 125812. https://doi.org/10.1016/j.envpol.2025.125812
- Kwon, H. W., Kim, S.-I., Chang, K.-S., Clark, J. M., & Ahn, Y.-J. (2011). Enhanced repellency of binary mixtures of *Zanthoxylum armatum* seed oil, vanillin, and their aerosols to mosquitoes under laboratory and field conditions. *Journal of Medical Entomology*, 48(1), 61–66. https://doi.org/10.1603/ME10042
