# What a Honey Bee "Immune-Age" Index Does Not Tell Us: Molecular Responses Shaped by Diet and Heat

There are two kinds of age. Chronological age is the time elapsed since birth; biological age reflects how much the body has actually changed. Biological age is influenced by the environment, which is why "molecular clocks" that estimate biological age from molecular changes in the body are attracting attention as tools for reading the burden that stress leaves behind.

The same idea is being pursued in honey bee research. This team previously built a model that estimates worker biological age from gene expression and showed that 14-day-old workers had predicted ages of 12.14 days in the flowering period, 14.64 days in the dearth period and 28.17 days in early overwintering (Yun et al., 2025). They then built a model that estimates a worker's "immune age" as a single number from the expression of four immune-related genes, and have used it to assess bees exposed to stresses such as diet and heat. A single number that summarizes a bee's state would be convenient in practice.

But when that number is the same, has the same thing happened inside the body? This paper exposed workers fed different diets to acute heat and examined how the immune-age index moved, and which molecular responses the index misses.

> **Frunze, O., Kim, H., Lee, J.-H., Woo, S.-O., Choi, H., Im, P., & Kwon, H.-W. (2026).** Diet and Heat Stress Reveal Molecular Responses Beyond a Four-Gene Immune-Age Index in Honey Bees. *Journal of Apiculture*, 41(4), 481–493. https://doi.org/10.17519/apiculture.2026.11.41.4.481

---

## Background

Molecular biomarkers trained on age may also respond to environmental stress, but the biological meaning of these responses remains uncertain. Because a model learns the relationship between age and gene expression under particular conditions, the question is how to read the values it produces outside those training conditions.

The subject of this study is the team's previously developed **four-gene immune-age model**. It combines the expression of the immune- and antioxidant-related genes *Dome*, *Relish*, *SOD1* and *Apid1* in an elastic net regression to calculate a predicted biological age (Frunze et al., 2026; Kim et al., 2026a). When the team applied this model to the evaluation of pollen substitutes, they noted that values beyond the age range used to train the model are extrapolations and should be interpreted as exploratory physiological indicators rather than actual ages or lifespans (Kim et al., 2026a).

Diet and heat are two stresses that honey bees can face together. In the team's pollen substitute study, workers were also fed for five days and then exposed to 45 °C for 4 hours, with predicted biological age estimated before and after heat exposure (Kim et al., 2026b). How sensitively the index responds when the two stresses combine, and whether its value adequately represents the underlying molecular response, are the focus of this study.

**Research question**: How does the four-gene immune-age index change when workers on different diets are exposed to acute heat? And does that single value fully capture the actual responses at the transcript and protein levels?

---

## Experimental Design: Three Diets and Acute Heat

The team reared newly emerged western honey bee (*Apis mellifera*) workers on one of three diets for five days.

- **S diet**: sugar syrup
- **B diet**: bee bread
- **BS diet**: bee bread plus sugar

After five days, workers were exposed to **45 °C for 4 hours**. Expression of the four genes (*Dome*, *SOD1*, *Apid1* and *Relish*) was analyzed using paired cage-level observations, with three biological cages per diet.

---

## Analytical Approach: One Index and Many Dimensions of Response

### 1. Calculating the index with a frozen model

The team applied the existing immune-age model as a frozen model, without retraining it, to obtain predictions, and compared how far heat exposure moved the index (index displacement) among diets.

### 2. Multidimensional transcriptional analysis and exploratory proteomics

Beyond the single index, they added an analysis that looks at the responses of the four genes together in multiple dimensions. They also carried out exploratory LC-MS/MS proteomics to look at the gene expression results at the protein level as well.

---

## Key Findings

### 1. The heat-induced rise in the immune-age index differed with diet

The heat-induced change in the predicted immune-age index differed significantly among diets (F(2,6) = 27.00, p = 0.0010). Mean increases were **16.35** under S, **4.98** under B and **19.14** under BS, in "day-equivalent units." These values express the index converted into days; they do not mean the bees actually aged by that many days. On average, the index rose least in workers fed bee bread alone, and more under S and BS.

### 2. Transcriptional change that a single number cannot hold

When the responses of the four genes were analyzed together in multiple dimensions, transcriptional changes emerged that were not fully represented by the single index value. Because the index summarizes the expression of four genes as one value, that value alone cannot tell you how each gene moved.

### 3. Same index, different proteins

S and BS produced relatively similar index responses. Exploratory proteomics, however, indicated different protein-abundance patterns between these two diets, including variation in defense- and metabolism-associated proteins. The authors stated that these protein-level observations require confirmation with independent biological replication.

Figures of the index changes by diet and of the proteomic results can be seen in the [original article](https://doi.org/10.17519/apiculture.2026.11.41.4.481).

---

## Significance

The study reaches two conclusions. First, the age-trained immune signature is **sensitive** to nutritional and thermal perturbations. Second, the single value it produces **does not uniquely describe** the underlying molecular response. Different transcript and protein responses can lie behind the same index value.

The authors emphasized that this distinction matters when interpreting and validating molecular-age biomarkers beyond their original training conditions.

There are limitations as well. The experiment used three cages per diet, and the authors stated that the proteomic analysis was exploratory and needs to be confirmed with independent biological replication. This review is based on the paper's abstract, so the detailed methods and individual gene and protein results should be checked in the original article.

Tools that read a honey bee's state as a single number are convenient. This study shows that when using such a number, it is worth also looking at the molecular responses that produced it.

---

## References

- Frunze, O., Kim, H., Lee, J.-H., Woo, S.-O., Choi, H., Im, P., & Kwon, H.-W. (2026). Diet and Heat Stress Reveal Molecular Responses Beyond a Four-Gene Immune-Age Index in Honey Bees. *Journal of Apiculture*, 41(4), 481–493. https://doi.org/10.17519/apiculture.2026.11.41.4.481
- Frunze, O., Kim, H., Yun, Y., Woo, S. O., Lee, S.-J., Bae, Y.-S., & Kwon, H.-W. (2026). Immune-derived biological age as a machine learning predictor of health in the honey bee model. *Ecological Informatics*, 96, 103797. https://doi.org/10.1016/j.ecoinf.2026.103797
- Kim, H., Frunze, O., Woo, S. O., Jung, J., & Kwon, H.-W. (2026a). Field Evaluation of Soybean-Based Pollen Substitute Diets: Honey Bee Colony Performance and Gene Expression. *Agriculture*, 16, 2729. https://doi.org/10.3390/agriculture16242729
- Kim, H., Frunze, O., Han, S. M., Woo, S. O., Jung, J., & Kwon, H.-W. (2026b). Integrated Assessment of Pollen Substitute Diets in Honey Bees Based on Transcriptional Responses, Immune-Derived Predicted Biological Age, and Survival. *Animals*, 16, 3147. https://doi.org/10.3390/ani16193147
- Yun, Y., Frunze, O., Kim, N., & Kwon, H.-W. (2025). Modeling biological age to assess maturation and ageing (*Apis mellifera*). *Journal of Insect Physiology*, 165, 104857. https://doi.org/10.1016/j.jinsphys.2025.104857
