# Testing a Pollen-Free Spring Feed in the Hive: A Field Evaluation of Three Soybean-Based Pollen Substitutes

Early spring is when a honey bee colony grows quickly to prepare for the year ahead. Maintaining and building a colony requires adequate nutrition, but floral resources at this time of year easily run short because of the season and the weather. Beekeepers therefore place protein feed patties inside the hive during early spring colony expansion and periods of pollen scarcity.

Some patties contain pollen. But collected pollen varies in nutritional consistency and can carry pathogens such as *Nosema ceranae* and *Ascosphaera apis*. This is why **pollen substitutes**, formulated without any natural pollen, are needed. Soybean in particular is widely used as a main ingredient because it is readily available and relatively rich in protein.

The question is whether a feed that looks good in cages also works in a real hive. In this paper, the research team took three soybean-based pollen substitutes they had previously evaluated in cage experiments, fed them to 12 colonies in spring, and examined colony growth together with worker gene expression.

> **Kim, H., Frunze, O., Woo, S. O., Jung, J., & Kwon, H.-W. (2026).** Field Evaluation of Soybean-Based Pollen Substitute Diets: Honey Bee Colony Performance and Gene Expression. *Agriculture*, 16, 2729. https://doi.org/10.3390/agriculture16242729

---

## Background

Research on pollen substitutes began with Haydak's early formulations, which combined soybean flour, dried yeast and dried skim milk. Soybean flour alone, however, does not fully meet honey bee nutritional requirements, so the balance of the whole formulation matters. Fermentation may improve diet acceptance and nutrient utilization, but its benefits for colony development under field conditions have not been well characterized.

In earlier cage studies (Kim et al., 2026a, 2026b), the team evaluated soybean-based formulations using gene expression, immune-derived predicted biological age and survival. But individual-level responses do not necessarily translate into better colony-level growth.

The **immune-derived predicted biological age** used here is the output of an elastic net regression model that summarizes a worker's physiological state as a single value from the expression of four immune-related genes (*dome*, *relish*, *sod1* and *apid1*) (Frunze et al., 2026). In this study the team applied the model to workers from field colonies rather than cages, and interpreted its outputs as exploratory physiological indicators rather than chronological ages or lifespans.

**Research question**: How do three pollen substitutes that differ only in how their soybean ingredient was processed compare with a commercial pollen-containing feed in spring colony growth? And do worker molecular indicators rank the diets the same way as colony growth?

---

## Experimental Design: Same Base, Different Soybean Ingredients

The three experimental diets shared a common basal mixture (yeast-derived protein, carbohydrates, lipid sources, micronutrients and other ingredients) and differed only in **2.21% of a soybean-derived ingredient**.

- **Diet1(S)**: a commercial soybean product fermented with *Bacillus* spp. (Soytide)
- **Diet2(M)**: defatted soybean powder fermented with *Bacillus subtilis* MBLB2796, a strain isolated from the honey bee gut
- **Diet3(O)**: non-fermented defatted soybean powder
- **Control**: a commercial pollen-containing patty reported to contain 52.6% rapeseed pollen, 21.0% yeast, 26.3% concentrated fermented protein and 0.1% vitamins

The trial ran from 24 February to 16 May 2025 at an apiary in Gwangju, Gyeonggi Province, using 12 colonies in 10-frame Langstroth hives. Each treatment was assigned three independent colonies, and each colony received 600 g of feed on 24 February and again on 20 March, 1.2 kg in total. Because of low temperatures on 24 February, colony strength could not be assessed or equalized, and no pretreatment molecular samples could be collected.

Colony strength was assessed on 20 March, 18 April and 16 May from the number of bee-covered frames, the adult population (1,100 bees per fully covered comb side) and the capped brood area. Feeding ended on 18 April, when the major nectar source black locust began flowering, and whole hives were weighed on that day and on 16 May. Feed loss calculated from the remaining patty was not corrected for evaporation, so it was reported as "apparent diet mass loss" rather than actual ingestion.

---

## Analytical Approach: A Colony Growth Index and Worker Molecular Indicators

### 1. Field performance index (FPI)

The team standardized (as z-scores across all 12 colonies) the gains in adult population, capped brood area and colony weight between 18 April and 16 May, and averaged them with equal weights to obtain a **field performance index (FPI)**. They stated that this index is a study-specific, complementary summary of growth rather than a validated measure of overall colony health.

### 2. Worker gene expression and viruses

On 20 March, workers feeding on the patties were collected from each colony. Heads of three workers were pooled to measure *jhamt*, *tor*, *ilp1*, *ilp2* and *AmGr10*, and two whole workers were pooled to measure *vg*, *dome*, *relish*, *defensin2*, *apid1* and *sod1*, along with sacbrood virus (SBV) and deformed wing virus (DWV) RNA, by qRT-PCR. Immune-derived predicted biological age was calculated with the published model's coefficients unchanged.

---

## Key Findings

### 1. Diet3(O) and Control colonies grew the most

All colonies grew over the observation period, but differences emerged at the final assessment (Figure 1). On 16 May, adult populations were significantly larger in Diet3(O) and Control than in Diet1(S) and Diet2(M). Capped brood area was larger in Diet2(M), Diet3(O) and Control than in Diet1(S), with no differences among those three. Colony weight, and weight gain after 18 April, were greater in Diet3(O) and Control than in Diet1(S) and Diet2(M). Control had the highest mean apparent diet mass loss, but no pairwise differences among treatments were significant.

<figure>
<img src="assets/img/blog/review_2026_SoybeanDietField/fig1.jpg" alt="Graphs comparing frames, adult bees, capped brood area, colony weight, apparent diet mass loss and weight gain in colonies fed four diets">
<figcaption><strong>Figure 1.</strong> Effects of dietary treatments on colony development, apparent diet mass loss and colony weight gain under field conditions. (a) Number of bee-covered frames; (b) estimated adult population; (c) capped brood area; (d) colony weight; (e) apparent diet mass loss; (f) colony weight gain from 18 April to 16 May. Values are means ± SE (n = 3 independent colonies per treatment); different uppercase letters indicate significant differences (p < 0.05), NS a non-significant overall test, and NS (post hoc) no significant pairwise differences. Source: Kim et al. (2026), <em>Agriculture</em> 16, 2729, Fig. 2. CC BY 4.0.</figcaption>
</figure>

The effect of not equalizing colonies at the start, however, remains. With 18 April values as a covariate, the treatment effect on adult population was significant (p = 0.0103), but with 20 March values it was not (p = 0.0812). For capped brood area, the treatment effect was not significant with either covariate.

### 2. Field performance index: Diet3(O) 0.63, Control 0.46

FPI differed significantly among treatments (F3,8 = 10.80, p = 0.0035; Figure 2). Means were −0.99 for Diet1(S), −0.09 for Diet2(M), 0.63 for Diet3(O) and 0.46 for Control, with Diet3(O) and Control higher than Diet1(S). Diet2(M) did not differ from any other treatment.

<figure>
<img src="assets/img/blog/review_2026_SoybeanDietField/fig2.jpg" alt="Bar graph with colony-level points showing the field performance index for four dietary treatments">
<figcaption><strong>Figure 2.</strong> Field performance index (FPI) by dietary treatment. FPI is the equally weighted mean of the gains in adult population, capped brood area and colony weight from 18 April to 16 May, each standardized with the mean and standard deviation of all 12 colonies. Bars are treatment means ± SE, points are colony-level values (n = 3 per treatment), and numbers are treatment means. Different uppercase letters indicate significant differences (one-way ANOVA followed by Tukey's HSD, adjusted p < 0.05). Negative values indicate performance below the pooled experimental average, not an absolute decline in colony size or weight. Source: Kim et al. (2026), <em>Agriculture</em> 16, 2729, Fig. 3. CC BY 4.0.</figcaption>
</figure>

The three experimental diets had nearly identical crude protein (17.76–17.77%) and crude fat (4.89–4.98%) contents. Even so, the best performer was Diet3(O), with non-fermented soybean, and the two diets containing fermented soybean showed no clear additional benefit under these field conditions.

### 3. Gene expression differed selectively

In a principal component analysis of treatment-mean expression profiles, the first two axes explained 96.85% of the variance (F1 80.73%, F2 16.12%), and hierarchical clustering grouped Control with Diet3(O) and Diet1(S) with Diet2(M). This analysis is descriptive, based on only four treatment means.

For individual genes, *tor* and *defensin2* were higher in Diet1(S) and Diet2(M) than in Diet3(O), and *relish* was higher in Diet1(S) and Diet2(M) than in Control and Diet3(O). *vg* was higher in Diet2(M) than in Control and Diet3(O), but this did not translate into the highest FPI. No pairwise differences were found for *ilp1*, *ilp2*, *AmGr10*, *sod1*, *dome* or *apid1*. The authors stressed that higher transcript abundance does not by itself mean better health.

SBV RNA was more abundant in Diet1(S) and Diet2(M), and DWV RNA in Diet1(S), than in Control and Diet3(O). But viral RNA was measured at a single time point and initial infection levels were unknown, so these differences cannot be attributed to diet alone.

### 4. Predicted biological age was low in Diet3(O) and Control

Immune-derived predicted biological age differed among treatments (F(3,8) = 9.56, p = 0.0051). Means were 565 days for Diet1(S), 873 for Diet2(M), 138 for Diet3(O) and 140 for Control, with Diet2(M) higher than Diet3(O) and Control. The authors noted that values beyond the age range used to train the model are extrapolations and should not be read as actual ages or lifespans. In the cage study, Diet2(M) had relatively favorable predictions, but in the field the ranking differed.

---

## Significance

This study moves pollen substitutes evaluated in cages into real hives and assesses colony growth and worker physiology together. Diet3(O), which contains no pollen, did not differ significantly from the commercial pollen-containing feed in FPI, and the two clustered together in molecular profiles. On this basis the authors consider Diet3(O) worth further evaluation as a pollen-free spring supplement. However, because neither equivalence nor non-inferiority testing was performed, nutritional equivalence cannot be concluded.

A second lesson is that different indicators do not always rank diets the same way. Individual gene responses did not consistently parallel colony growth, and the authors recommend using field measurements and physiological indicators together.

The authors were clear about the limitations. The results come from one apiary, one spring and three colonies per treatment, and initial colony strength and pretreatment molecular status are unknown. Natural forage collection was not quantified, and colony assessments were not blinded. A single reference gene was used, and the age and role of sampled workers were not controlled. Because every treatment received protein feed, the effect of protein supplementation itself cannot be determined, and the results cannot be applied directly to the summer dearth or overwintering. Larger trials across multiple apiaries and seasons, including a control without supplemental protein, are the next step.

---

## References

- Kim, H., Frunze, O., Woo, S. O., Jung, J., & Kwon, H.-W. (2026). Field Evaluation of Soybean-Based Pollen Substitute Diets: Honey Bee Colony Performance and Gene Expression. *Agriculture*, 16, 2729. https://doi.org/10.3390/agriculture16242729
- Kim, H., Frunze, O., Han, S. M., Woo, S. O., Jung, J., & Kwon, H.-W. (2026a). Diet Quality Shapes Metabolic and Immune Transcriptional Responses of Honey Bees Under Acute Heat Stress. *Insects*, 17, 780. https://doi.org/10.3390/insects17080780
- Kim, H., Frunze, O., Han, S. M., Woo, S. O., Jung, J., & Kwon, H.-W. (2026b). Integrated Assessment of Pollen Substitute Diets in Honey Bees Based on Transcriptional Responses, Immune-Derived Predicted Biological Age, and Survival. *Animals*, 16, 3147. https://doi.org/10.3390/ani16193147
- Frunze, O., Kim, H., Yun, Y., Woo, S. O., Lee, S.-J., Bae, Y.-S., & Kwon, H.-W. (2026). Immune-derived biological age as a machine learning predictor of health in the honey bee model. *Ecological Informatics*, 96, 103797. https://doi.org/10.1016/j.ecoinf.2026.103797
