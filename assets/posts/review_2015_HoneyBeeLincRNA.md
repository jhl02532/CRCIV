# 단백질을 만들지 않는 유전자: 두 꿀벌 유전체에서 찾은 긴 비암호화 RNA와 바이러스 감염의 단서

유전자라고 하면 흔히 단백질을 만드는 설계도를 떠올린다. 그러나 유전체를 읽어 보면 DNA의 많은 부분이 RNA로 옮겨 적히는데도, 그중 단백질을 만드는 부분은 일부에 지나지 않는다. 사람 유전체에서 진화적으로 보존된 단백질 암호 서열은 2%도 안 된다. 나머지 RNA 가운데 길이가 200 뉴클레오타이드를 넘는 것을 **긴 비암호화 RNA(lncRNA)**라고 부른다.

lncRNA는 한때 의미 없는 잡음으로 여겨졌지만, 지금은 염색질과 히스톤을 조절하고, 전사와 그 뒤의 가공 과정에 관여하며, 암과 알츠하이머병, 에이즈 같은 질병과도 관련된다는 것이 알려졌다. 특정 조직이나 발달 단계에서만 나타나는 경우가 많다는 것도 특징이다.

꿀벌은 사회 행동, 질병 전파, 발달을 연구하는 중요한 모델이다. 그러나 저자들에 따르면 당시 서양종꿀벌(*Apis mellifera*)에서 특성이 밝혀진 lncRNA는 네 개뿐이었고, 꿀벌 lncRNA를 유전체 수준에서 조사한 연구는 없었다. 이 연구는 동양종꿀벌(*Apis cerana*)과 서양종꿀벌의 RNA 시퀀싱 데이터에서 유전자 사이에 놓인 **lincRNA**를 체계적으로 찾고, 그중 바이러스 감염 때 발현이 달라지는 후보를 골라냈다.

> **Jayakodi, M., Jung, J. W., Park, D., Ahn, Y.-J., Lee, S.-C., Shin, S.-Y., Shin, C., Yang, T.-J., & Kwon, H. W. (2015).** Genome-wide characterization of long intergenic non-coding RNAs (lincRNAs) provides new insight into viral diseases in honey bees *Apis cerana* and *Apis mellifera*. *BMC Genomics*, 16, 680. https://doi.org/10.1186/s12864-015-1868-7

---

## 연구 배경

lncRNA는 유전체에서의 위치에 따라 나뉜다. 단백질 유전자의 반대 가닥에서 만들어지는 것, 유전자의 인트론 안에 있는 것, 그리고 두 유전자 사이의 빈 공간에서 만들어지는 **유전자 간 lncRNA(lincRNA)**가 있다. 사람, 생쥐, 제브라피시, 초파리, 예쁜꼬마선충, 효모 등에서는 유전체 수준의 lncRNA 조사가 이루어졌고, 포유류에서는 많은 lncRNA가 낮은 수준으로, 조직에 따라 다르게 발현되었다.

꿀벌에서 앞서 보고된 lncRNA 네 개(성충 뇌 2개, 유충 난소 2개)는 모두 인트론형과 역방향 전사체였다. 서양종꿀벌 유전체는 2006년에, 동양종꿀벌 유전체는 연구실이 참여한 유전체 해독으로 최근에 공개되어(Park et al., 2015), 두 자매종을 함께 비교할 바탕이 마련되었다.

**연구 질문**: 두 꿀벌 유전체에는 lincRNA가 얼마나 있고, 어떤 특징을 지니는가? 조직마다 어떻게 발현되는가? 바이러스 감염과 관련된 lincRNA가 있는가?

---

## 데이터: 두 꿀벌, 서로 다른 출발점

동양종꿀벌에서는 유전체 해독 때 만든 여섯 조직(더듬이, 뇌, 하인두선, 장, 지방체, 독샘)의 Illumina RNA 시퀀싱 데이터에, 새로 만든 유충, 낭충봉아부패병 바이러스(SBV)에 감염된 꿀벌과 감염되지 않은 꿀벌의 데이터를 더했다. 모두 약 6억 9,400만 개의 판독이다. 서양종꿀벌에서는 일곱 조직(정소, 더듬이, 배아, 뇌·난소, 유충, 배, 난소)별로 따로 조립된 전사체 11만 9,959개를 공개 데이터베이스에서 받아 썼다.

---

## 분석 방법: 단계별로 걸러 내기

연구진은 기존 연구들의 방법을 고쳐 lincRNA 예측 파이프라인을 만들었다(그림 1). 동양종꿀벌에서는 참조 유전체에 판독을 맞춰 조립한 전사체 2만 4,529개에서 출발했다.

1. 길이가 200 bp 이상이고 열린 읽기 틀(ORF)이 100 아미노산 이하인 전사체만 남겼다(1만 9,916개).
2. 알려진 단백질 서열과 비슷한 전사체를 뺐다(9,373개).
3. 단백질 암호 가능성을 계산하는 프로그램(CPC)으로 암호 가능성이 있는 것을 걸러 냈다.
4. tRNA, rRNA 같은 기본 RNA와 미토콘드리아 유래 전사체를 뺐다(7,969개).
5. 유전체 주석에서 두 유전자 사이에 놓인 것만 lincRNA로 골랐다.

<figure>
<img src="assets/img/blog/review_2015_HoneyBeeLincRNA/fig1.jpg" alt="서양종꿀벌과 동양종꿀벌 전사체에서 단계별 필터를 거쳐 lincRNA를 고르는 파이프라인 모식도">
<figcaption><strong>그림 1.</strong> lincRNA 예측을 위한 생물정보학 파이프라인 모식도. <em>A. mellifera</em>(왼쪽)와 <em>A. cerana</em>(오른쪽) 전사체가 단계별 <em>in silico</em> 필터(ORF·길이, 단백질 암호 서열, 암호 가능성, 기본 RNA, 미토콘드리아 유래 전사체)를 거치며 줄어드는 과정을 보여 준다. 최종적으로 <em>A. mellifera</em>에서 1,514개, <em>A. cerana</em>에서 2,470개의 lincRNA가 남았다. 출처: Jayakodi et al. (2015), <em>BMC Genomics</em> 16, 680, Fig. 1. CC BY 4.0.</figcaption>
</figure>

서양종꿀벌 데이터는 조직마다 따로 조립되어 있어 같은 lincRNA가 여러 조직에서 중복될 수 있었다. 연구진은 후보 1만 3,775개를 유전체에 맞춰 같은 위치에 모인 것을 하나로 묶었다. 동양종꿀벌에서는 lincRNA 22개를 골라 여섯 조직에서 RT-PCR로 확인했고, 결과는 RNA 시퀀싱 데이터와 대체로 일치했다.

---

## 주요 발견

### 1. 동양종꿀벌 2,470개, 서양종꿀벌 1,514개

동양종꿀벌에서는 2,376개 위치에서 만들어지는 lincRNA **2,470개**(평균 길이 1,011 bp), 서양종꿀벌에서는 **1,514개**(평균 790 bp)를 찾았다. 대부분은 엑손 하나로 이루어졌고(동양종 84%, 서양종 77%), 동양종꿀벌 lincRNA의 85% 이상은 2 kb보다 짧았다. 반복 서열은 적었고, 그중에서는 단순 반복이 많았다.

### 2. 다른 생물과는 닮지 않았지만 두 꿀벌끼리는 닮았다

동양종꿀벌 lincRNA 가운데 초파리, 예쁜꼬마선충, 닭, 소, 사람의 lncRNA와 서열이 비슷한 것은 각각 2.6~8.7%에 그쳤고, 서양종꿀벌 lincRNA는 2% 미만이었다. 반면 두 꿀벌끼리는 달랐다. 동양종꿀벌 lincRNA의 95%(2,360개)가 서양종꿀벌 유전체에, 서양종꿀벌 lincRNA의 95%(1,453개)가 동양종꿀벌 유전체에 정렬되었다. 정렬되지 않은 5%는 각 종에 고유할 수 있다. 엑손은 인트론보다 더 잘 보존되었다.

### 3. mRNA보다 훨씬 조직 특이적이다

동양종꿀벌의 일곱 조직에서 lincRNA 발현을 비교하자, 일곱 조직 모두에서 발현된 것은 4.6%뿐이었고 **464개**가 조직 특이적으로 발현되었다. 특히 지방체와 더듬이에서 많았다. 반면 mRNA는 2.3%만 조직 특이적이었고 54% 이상이 일곱 조직 모두에서 발현되었다. 서양종꿀벌에서는 **863개(57%)**가 한 조직에서만 확인되었고, 그중 45%가 난소, 20%가 뇌·난소 조립 데이터에서 나왔다. 연구진은 지방체가 에너지 대사와 호르몬 신호의 중심이라는 점에서 이곳의 lincRNA가 대사 경로에 관여할 수 있다고 추측했다.

### 4. 바이러스에 감염되면 달라지는 lincRNA

연구진은 SBV에 감염된 동양종꿀벌과 감염되지 않은 꿀벌의 데이터를 비교해 발현이 유의하게 다른 lincRNA 15개를 찾았다. 성충과 유충에서 정량 PCR로 확인하자 **11개**가 시퀀싱 결과와 일치했다. 그중 하나(AC_lincRNA.3472.1)는 감염 꿀벌에서 줄었고, 나머지는 늘었다.

이것이 SBV에만 해당하는지 보기 위해, 연구진은 같은 11개를 날개불구바이러스(DWV)에 감염된 서양종꿀벌에서도 측정했다. **10개**가 비슷한 발현 양상을 보였고, 줄어든 AC_lincRNA.3472.1도 여기에 포함되었다(그림 2). 연구진은 이 10개를 바이러스 특이 lincRNA로 보고 GenBank에 등록했다.

<figure>
<img src="assets/img/blog/review_2015_HoneyBeeLincRNA/fig2.jpg" alt="바이러스 특이 lincRNA 10개의 상대 발현량을 SBV 감염 성충, SBV 감염 유충, DWV 감염 성충별로 나타낸 막대그래프">
<figcaption><strong>그림 2.</strong> 바이러스 특이 lincRNA의 발현 차이. 감염되지 않은 대조군에 대한 SBV·DWV 감염 꿀벌의 lincRNA 상대 발현량이다. StepOne Plus 소프트웨어로 정량했고, 검증된 대조 유전자 actin으로 정규화해 ΔΔCt 방법으로 계산했다. SBV 감염 시료는 <em>A. cerana</em>, DWV 감염 시료는 <em>A. mellifera</em>에서 얻었다. 출처: Jayakodi et al. (2015), <em>BMC Genomics</em> 16, 680, Fig. 5. CC BY 4.0.</figcaption>
</figure>

이 lincRNA들은 322~813 bp 길이였다. 동양종꿀벌에서 찾은 것이지만 서양종꿀벌 유전체에도 91~96%의 일치도로 존재했다. 그런데 건강한 서양종꿀벌의 어느 조직 전사체에서도 발견되지 않았다. 연구진은 이를 이 lincRNA들이 두 꿀벌 모두에서 바이러스에 감염되었을 때만 발현된다는 생각을 뒷받침하는 결과로 보았다.

---

## 연구의 의의

이 연구는 두 꿀벌 자매종의 lincRNA 목록을 유전체 수준에서 만들고, 그 서열과 주석을 공개 데이터베이스와 GenBank에 올렸다. 연구진은 이 목록이 발달, 호르몬 신호, 질병 저항성과 관련된 lincRNA를 찾는 출발점이 될 것으로 보았다. 두 종에 걸쳐 서로 다른 두 바이러스에 반응한 10개의 lincRNA는, lncRNA의 일부가 바이러스 감염 전반에서 중요한 역할을 할 수 있다는 단서다.

연구진은 한계도 함께 밝혔다. 이 데이터는 poly-A 기반의 가닥 비특이적 시퀀싱이어서 폴리아데닐화되지 않은 lncRNA, 역방향 lncRNA, 인트론형 lncRNA는 포함하지 않는다. 꿀벌 유전체의 UTR 주석이 부족해 일부 lincRNA는 이웃 유전자의 UTR에 걸쳐 있을 수 있다. 서양종꿀벌은 긴 판독 기술로 만든 데이터라 발현량을 계산할 수 없었고, 서양종꿀벌에서 조직 특이적 lincRNA가 더 많이 나온 것은 조직별 시퀀싱 깊이와 조립의 차이 때문일 수 있다. 무엇보다 lincRNA가 바이러스와 숙주의 상호작용에서 구체적으로 어떤 일을 하는지는 앞으로의 연구 과제로 남았다.

이 논문은 연구실이 동양종꿀벌 유전체를 해독한 직후, 그 유전체를 바탕으로 단백질 유전자 바깥의 영역까지 두 꿀벌을 비교한 연구다. 동양종꿀벌의 새 RNA 시퀀싱 데이터(NCBI SRA SRR1653580, SRR1653592, SRR1653605)와 lincRNA 목록은 모두 공개되어 있다.

---

## 참고문헌

- Jayakodi, M., Jung, J. W., Park, D., Ahn, Y.-J., Lee, S.-C., Shin, S.-Y., Shin, C., Yang, T.-J., & Kwon, H. W. (2015). Genome-wide characterization of long intergenic non-coding RNAs (lincRNAs) provides new insight into viral diseases in honey bees *Apis cerana* and *Apis mellifera*. *BMC Genomics*, 16, 680. https://doi.org/10.1186/s12864-015-1868-7
- Park, D., Jung, J. W., Choi, B.-S., Jayakodi, M., Lee, J., Lim, J., et al. (2015). Uncovering the novel characteristics of Asian honey bee, *Apis cerana*, by whole genome sequencing. *BMC Genomics*, 16, 1. https://doi.org/10.1186/1471-2164-16-1
- Honeybee Genome Sequencing Consortium (2006). Insights into social insects from the genome of the honeybee *Apis mellifera*. *Nature*, 443, 931–949. https://doi.org/10.1038/nature05260
- Elsik, C. G., Worley, K. C., Bennett, A. K., Beye, M., Camara, F., Childers, C. P., et al. (2014). Finding the missing honey bee genes: lessons learned from a genome upgrade. *BMC Genomics*, 15, 86. https://doi.org/10.1186/1471-2164-15-86
- Humann, F. C., Tiberio, G. J., & Hartfelder, K. (2013). Sequence and expression characteristics of long noncoding RNAs in honey bee caste development – potential novel regulators for transgressive ovary size. *PLoS ONE*, 8(10), e78915. https://doi.org/10.1371/journal.pone.0078915
