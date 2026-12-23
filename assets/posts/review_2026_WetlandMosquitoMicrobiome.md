# 같은 늪, 다른 세균: 습지에 함께 사는 모기 11종의 마이크로바이옴을 가른 것은 종과 볼바키아였다

모기의 몸속에 사는 세균 군집, 곧 **마이크로바이옴**은 흡혈한 피의 소화, 유충의 발달, 면역에 관여하고 병원체를 옮기는 능력에도 영향을 준다. 그렇다면 이 군집은 무엇이 결정할까? 모기가 어떤 종이냐일까, 어디에서 자랐느냐일까?

야외 조사로 답하기는 생각보다 어렵다. 종마다 사는 곳과 활동 계절이 달라, 다른 종을 비교하면 대개 다른 장소와 시기까지 함께 비교하게 되기 때문이다.

이 연구는 이 문제를 피하기 위해 **한 장소에 함께 사는 여러 종**을 같은 시기에 함께 채집했다. 국내 습지 두 곳에서 모기 11종을 모아 세균 군집을 비교하자, 같은 환경을 공유하는데도 **종이 다르면 세균 군집이 뚜렷이 달랐고**, 그 차이의 상당 부분은 어미에서 새끼로 대물림되는 공생세균 ***Wolbachia*(볼바키아)**의 감염 여부와 맞물려 있었다.

> **Lee, J.-H., Lee, H.-I., & Kwon, H. W. (2026).** Host Species Identity and *Wolbachia* Infection are the Dominant Correlates of Bacterial Community Structure in Co-occurring Mosquitoes from Two South Korean Wetlands. *Microbial Ecology*. https://doi.org/10.1007/s00248-026-02929-6

---

## 연구 배경

*Wolbachia*는 마이크로바이옴을 이용한 매개체 방제에서 가장 앞서 있는 사례다. 이 세균은 세포질 불화합성을 일으켜 숙주 개체군에 퍼지고, 감염된 모기에서 뎅기바이러스 같은 아르보바이러스의 증식을 억제한다. 이를 바탕으로 두 가지 방제가 현장에 적용되었다. 감염 모기를 풀어 야생 개체군을 전파가 어려운 모기로 바꾸는 **개체군 대체**와, 감염 수컷을 대량 방사해 야생 암컷이 알을 낳지 못하게 하는 **불화합 곤충 기법(IIT)**이다. 어느 방식이 맞는지는 대상 모기가 이미 *Wolbachia*를 지니고 있느냐에 달려 있어, 토착 모기의 감염 현황 조사가 방제의 실질적인 전제 조건이 된다.

그 밖의 세균 군집은 유충 서식지 물에서 얻는 세균과, 숙주의 장 환경이 어떤 세균을 남기느냐는 '숙주 거르기'가 함께 만든다고 여겨진다. 두 힘 중 어느 쪽이 큰지는 연구마다 엇갈려 왔다.

국내에는 말라리아를 옮기는 얼룩날개모기류와 일본뇌염 매개 모기 등 보건상 중요한 모기가 살지만, 국내 16S 기반 연구는 한 번에 한두 종에서 세 종까지만 다뤘다. 습지에 흔한 *Cx. bitaeniorhynchus*, *Ae. lineatopennis*, *Mansonia uniformis*, *Coquillettidia ochracea*의 세균 군집은 저자들이 아는 한 기술된 적이 없었다.

**연구 질문**: 같은 습지에 함께 사는 모기들은 서로 다른 세균 군집을 지니는가? 종의 차이와 장소의 차이 중 어느 쪽이 더 큰가? 그리고 국내 모기 종들의 토착 *Wolbachia* 현황은 어떠한가?

---

## 연구 설계: 두 습지, 같은 밤, 11종

채집은 2022년 9월, 약 240 km 떨어진 두 습지에서 이루어졌다. 한 곳은 해안 매립지에 조성한 인공 습지인 **안산갈대습지공원(AG)**, 다른 한 곳은 내륙의 자연 담수 늪인 **창녕 팔락늪(CN)**이다. 낮에 활동하는 모기를 잘 잡는 BG-Sentinel 트랩과 밤에 활동하는 모기를 잘 잡는 CDC 유문등을 같은 날 밤 함께 운영했다(17시~다음 날 9시).

형태로 종을 동정하고 흡혈한 암컷은 제외한 뒤, 종과 장소별로 최대 10마리씩 묶어 6개 속(*Aedes*, *Anopheles*, *Culex*, *Mansonia*, *Armigeres*, *Coquillettidia*) 11종에서 **풀(pool) 시료 40개**를 만들었다. 8종은 두 습지 모두에서 채집되었다.

표면 소독한 몸 전체에서 16S rRNA 유전자의 V3–V4 영역을 Illumina MiSeq으로 읽었다. 한 세균(*Haematospirillum*)이 판독의 약 98%를 차지한 풀 하나는 기술적 이상치로 빼, 최종 분석에는 **11종 39개 풀**이 쓰였다.

---

## 분석 전략: 여러 잣대로 재고, *Wolbachia*를 빼고 다시 보기

통계 비교에는 풀이 3개 이상인 7종(32개 풀)을 썼고, 풀이 적은 4종은 기술적으로만 제시했다. 군집 차이는 풍부도를 반영하는 Bray–Curtis와 가중 UniFrac, 세균의 유무만 보는 비가중 UniFrac, 그리고 모든 세균을 동등하게 다루는 로그 비율 기반 Aitchison 거리로 측정했고, 종과 장소를 함께 넣은 PERMANOVA로 각각이 설명하는 변이를 나누었다.

한 세균이 판독을 많이 차지하면 나머지 세균의 비율과 검출 수는 저절로 줄어든다. 그래서 연구진은 *Wolbachia* 판독을 뺀 뒤 모든 풀을 같은 깊이(18,000 판독)로 맞추어 다시 비교했다. 음성·양성 대조군을 시퀀싱하지 않았기 때문에, 시약 오염균 목록의 속과 decontam이 지목한 서열을 제거하고 주요 분석을 반복했다.

---

## 주요 발견

### 1. *Wolbachia*는 종을 겹치지 않는 두 무리로 나눴다

전체 군집에서 가장 많은 속은 *Wolbachia*(평균 29.10%)였고 *Acinetobacter*(15.97%)가 뒤를 이었다. *Wolbachia*는 39개 풀 중 38개에서 검출되었지만, 그 비율은 종에 따라 겹치지 않는 두 범위로 갈렸다. 흰줄숲모기(*Ae. albopictus*), 빨간집모기(*Cx. pipiens*), 큰검정들모기(*Ar. subalbatus*), *Man. uniformis*, *Coq. ochracea*의 모든 풀에서는 18.6~83.2%였고, 작은빨간집모기(*Cx. tritaeniorhynchus*), 얼룩날개모기류(*Anopheles* spp.), 금빛숲모기(*Ae. vexans*), *Cx. bitaeniorhynchus*, *Ae. lineatopennis*의 모든 풀에서는 1.3% 미만이었다. *Cx. orientalis*는 0.4~6.0%였다.

### 2. *Wolbachia*가 많은 종은 다른 세균도 적었다

39개 풀 전체에서 *Wolbachia*가 많을수록 Shannon 다양도가 낮았다(Spearman ρ = −0.79). 이 관계는 *Wolbachia* 판독을 빼고 같은 깊이로 맞춘 뒤에도 종 사이에서 유지되어(ρ = −0.66), *Wolbachia*가 우세한 종은 함께 사는 세균의 종류 자체가 적었다. 반면 빨간집모기 안에서는 나머지 군집의 다양도가 *Wolbachia* 비율에 따라 줄지 않았다(ρ = 0.50, p = 0.10). 한 종 안의 풀 간 차이는 주로 *Wolbachia* 비율 그 자체를 반영한 셈이다.

### 3. 어떤 잣대로 재도 종이 장소보다 컸다

숙주 종은 Bray–Curtis 변이의 62%, 가중 UniFrac의 64%, 비가중 UniFrac의 32%를 설명했고, 채집 장소는 4~8%에 그쳤다(그림 1). 같은 습지 안에서만 비교해도 종이 설명하는 비율은 안산 68%, 창녕 77%였다. 종 효과는 오염 의심 속을 제거해도(63~66%), 모든 풀에서 나온 가장 많은 15개 속(*Acinetobacter*, *Pseudomonas* 포함)을 빼도(57%) 유지되었다.

<figure>
<img src="assets/img/blog/review_2026_WetlandMosquitoMicrobiome/fig1.jpg" alt="모기 39개 풀의 세균 군집 주좌표분석 그림으로, Bray–Curtis와 가중 UniFrac에서는 종별로, 비가중 UniFrac에서는 채집지별로 점을 색칠했다">
<figcaption><strong>그림 1.</strong> 39개 풀 시료의 베타 다양성 주좌표분석(풀당 70,000 판독으로 희박화). (a) Bray–Curtis, (b) 가중 UniFrac 거리는 숙주 종별로, (c) 비가중 UniFrac 거리는 채집지별(안산 AG, 창녕 CN, 95% 신뢰 타원)로 표시했다. 속이 찬 점은 PERMANOVA에 쓴 풀 3개 이상 7종의 32개 풀, 빈 점은 풀이 적은 4종이다. 숙주 종은 세 척도 모두에서 유의했고(p = 0.001), 풍부도 기반 척도에서 변이의 62% 이상을 설명했다(비가중 UniFrac 32%). 채집지도 명목상 유의했다(R² = 0.04~0.08). 출처: Lee et al. (2026), <em>Microb. Ecol.</em>, Fig. 3. CC BY 4.0.</figcaption>
</figure>

종의 신호 가운데 상당 부분은 *Wolbachia*였다. *Wolbachia*를 빼고 속 수준 Bray–Curtis로 다시 계산하자 종의 설명력은 30%로 줄고 장소는 11%로 늘었지만, 여전히 종이 더 컸다. 모든 세균을 동등하게 다루는 Aitchison 거리에서도 종 26~31%, 장소 7~10%였다. 종이 장소를 앞선다는 결론은 같지만, 그 격차의 크기는 우세한 세균, 무엇보다 *Wolbachia*에 얼마나 무게를 두느냐에 따라 달라졌다.

### 4. 장소의 차이는 주로 드문 세균에 있었다

종을 공변량으로 넣은 ANCOM-BC는 두 습지 사이에 차이 나는 24개 속을 찾았고, 대부분 드문 세균이었다. 창녕에서는 식물 관련 세균 *Lonsdalea*가, 안산에서는 *Providencia*, *Leuconostoc*, *Thorsellia*, 해양 관련 세균 *Alteromonas* 등이 많았다. 안산에서 많았던 몇몇은 해양 세균플랑크톤 계통이어서 연구진은 모기에 정착했다기보다 환경 DNA일 가능성이 크다고 보았다. 장소 효과는 유무 기반·로그 비율 척도에서만 일관되게 검출되었고, 풍부도 기반 척도의 장소 효과는 가장 많이 채집된 빨간집모기 풀에 의존했다.

### 5. 모두가 공유하는 *Acinetobacter*, 종마다 다른 단골 세균

*Acinetobacter*와 *Pseudomonas*는 39개 풀과 11종 모두에서 검출되었다. *Wolbachia*를 빼고 나머지를 100%로 다시 맞추자(그림 2), *Acinetobacter*는 11종 중 6종에서 가장 많은 속이었고 모든 종에서 상위 3위 안에 들었다. 그 위에 종마다 고유한 세균이 겹쳐 있었다. 큰검정들모기의 *Gibbsiella*(33.54%), 금빛숲모기의 *Serratia*(20.63%), *Cx. orientalis*의 *Asaia*(16.37%), 작은빨간집모기(32.88%)와 *Man. uniformis*(13.76%)의 *Pantoea*가 그 예다. *Gibbsiella*의 신호는 *Wolbachia*를 포함한 전체 프로필에서는 가려져 있었다.

<figure>
<img src="assets/img/blog/review_2026_WetlandMosquitoMicrobiome/fig2.jpg" alt="모기 11종의 세균 속별 평균 상대 풍부도 히트맵으로, 위는 Wolbachia를 포함한 전체 프로필, 아래는 Wolbachia를 뺀 프로필이다">
<figcaption><strong>그림 2.</strong> 숙주 종별 세균 속의 평균 상대 풍부도 히트맵. 열은 11개 숙주 종이다. (a) <em>Wolbachia</em>를 포함한 전체 프로필: <em>Wolbachia</em>가 우세한 종에서는 그 높은 비율 때문에 다른 세균의 상대 풍부도가 눌린다. (b) <em>Wolbachia</em> 판독을 빼고 나머지를 100%로 다시 맞춘 프로필: 대부분의 종에서 <em>Acinetobacter</em>가 가장 많고, 종 특이적인 속(<em>Cx. orientalis</em>와 <em>Coq. ochracea</em>의 <em>Asaia</em>, <em>Ae. vexans</em>의 <em>Serratia</em>, <em>Ar. subalbatus</em>의 <em>Gibbsiella</em> 등)이 함께 나타난다. 별표 종은 풀이 3개 미만이어서 기술적으로만 제시했다. 출처: Lee et al. (2026), <em>Microb. Ecol.</em>, Fig. 5. CC BY 4.0.</figcaption>
</figure>

---

## 연구의 의의

이 연구는 함께 사는 여러 종을 같은 조건에서 비교하는 설계로, 국내 습지 모기에서 숙주 종이 채집 장소보다 세균 군집과 더 강하게 연관된다는 것을 보였다. 연구진은 이 결과가 "이번 조사에 담긴 두 습지의 대비보다 종의 차이가 컸다"는 뜻이지, 숙주 요인이 환경 영향을 일반적으로 압도한다는 뜻은 아니라고 선을 그었다. 종 특이적으로 분포한 *Gibbsiella*, *Serratia*, *Asaia*, *Pantoea*는 숙주와 연관된 세균의 가장 유력한 후보로 꼽혔다.

방제 측면에서 이 연구는 국내 모기의 토착 *Wolbachia* 현황에 대한 풀 단위 기준점을 제시한다. 흰줄숲모기, 빨간집모기, 큰검정들모기, *Man. uniformis*, *Coq. ochracea*는 모든 풀에서 *Wolbachia*가 우세해 토착 감염이 자리 잡은 것으로 보였다. 반면 일본뇌염의 주 매개 모기인 작은빨간집모기와 얼룩날개모기류 등에서는 감염 개체가 있더라도 드물거나 밀도가 낮았다. 이 종들은 IIT나 개체군 대체를 적용할 때 토착 감염이 없거나 드문 상태에서 출발하게 된다. 다만 풀 자료로는 감염이 없는 것과 감염률이 낮은 것을 구별할 수 없어, 개체 단위 검사로 확인해야 한다.

연구진은 한계도 밝혔다. 음성·양성 대조군이 없어 오염 DNA를 직접 가려낼 수 없었고, *Acinetobacter*와 *Pseudomonas*도 시약 오염균 목록에 오르는 속이다. 오염 의심 판독이 *Wolbachia*가 적은 풀에서 더 많아 종 간 차이에 일부 기여했을 수 있다. 절대량을 재지 않았고, 풀 시료라 개체 간 변이와 감염률은 알 수 없다. 두 습지를 한 시점에만 조사하고 염분 등을 재지 않아 장소 비교는 탐색적이며, 모기의 나이와 흡혈 이력도 확인하지 않았다.

이 논문은 [국내 빨간집모기 복합종 연구](post.html?id=review_paper10_CulexWolbachia2026)에서 한 종 안의 지역 차이를 보았던 연구실의 마이크로바이옴 연구를, 한 장소에 사는 여러 종의 비교로 넓힌 것이다. 염기서열 데이터는 NCBI BioProject PRJNA1479540으로 공개되어 있다.

---

## 참고문헌

- Lee, J.-H., Lee, H.-I., & Kwon, H. W. (2026). Host Species Identity and *Wolbachia* Infection are the Dominant Correlates of Bacterial Community Structure in Co-occurring Mosquitoes from Two South Korean Wetlands. *Microbial Ecology*. https://doi.org/10.1007/s00248-026-02929-6
- Lee, J.-H., Lee, H.-I., & Kwon, H.-W. (2026). *Wolbachia* dominance and host-form-consistent geographic structuring of the *Culex pipiens* complex microbiome across the Republic of Korea. *Frontiers in Microbiology*, 17, 1984743. https://doi.org/10.3389/fmicb.2026.1984743
- Lee, J. H., Kim, H.-W., Mustafa, B., Lee, H. I., & Kwon, H. W. (2023). The relationships between microbiome diversity and epidemiology in domestic species of malaria-mediated mosquitoes of Korea. *Scientific Reports*, 13, 9081. https://doi.org/10.1038/s41598-023-35641-3
- Lee, J.-H., Lee, H.-I., & Kwon, H.-W. (2024). Geographical characteristics of *Culex tritaeniorhynchus* and *Culex orientalis* microbiomes in Korea. *Insects*, 15, 201. https://doi.org/10.3390/insects15030201
- Coon, K. L., Hegde, S., & Hughes, G. L. (2022). Interspecies microbiome transplantation recapitulates microbial acquisition in mosquitoes. *Microbiome*, 10, 58. https://doi.org/10.1186/s40168-022-01256-5
- Salter, S. J., et al. (2014). Reagent and laboratory contamination can critically impact sequence-based microbiome analyses. *BMC Biology*, 12, 87. https://doi.org/10.1186/s12915-014-0087-z
