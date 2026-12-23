# A Spring Menu for Overwintered Honey Bees: Reading the Effects of Artificial Diets Through Marker Genes

A hive in early spring is hungry. Workers that survived the winter must start raising brood again, but there are still few flowers in the fields. Honey bees get their protein from pollen, and when pollen runs out they first use up the bee bread stored in the hive and then draw down their own body reserves. If this goes on, no more brood can be raised.

Beekeepers therefore feed **pollen substitute diets** during early spring, dry summers and cold autumns, when pollen is scarce. Yet there is little robust research that consistently supports the benefits of the many substitute diets, and real pollen is expensive and can spread disease. Above all, there is no standard molecular indicator for judging whether a diet is "good" for honey bees.

In this study, the authors fed four artificial diets to overwintered western honey bee colonies and measured, together, how much dietary protein was transferred into the bees' bodies and how viruses and immune and developmental genes changed. Using statistics and machine learning, they then selected **six marker genes** that respond to diet and compared which artificial diet came closest to bee bread, the bees' natural food.

> **Frunze, O., Kim, H., Lee, J.-H., & Kwon, H.-W. (2024).** The Effects of Artificial Diets on the Expression of Molecular Marker Genes Related to Honey Bee Health. *International Journal of Molecular Sciences*, 25, 4271. https://doi.org/10.3390/ijms25084271

---

## Background

In honey bees, protein is used for fat body development, energy storage and the production of the yolk protein vitellogenin and antimicrobial peptides. Nurse bees must eat pollen for the hypopharyngeal glands in their heads to develop, and in hives cut off from pollen, workers even cannibalize young larvae. For these reasons the authors considered honey bees a good model for studying protein deficiency.

The link between nutrition and immunity also matters. In another insect, dietary manipulation was reported to affect immune genes (Toll and Imd pathways) more strongly than non-immune genes. Despite strong interest in the relationship between dietary protein and immunity, however, standard molecular effects and nutritional markers for identifying the best diet have not been established.

**Research question**: How much do artificial diets differ in protein content, digestibility and transformation into body protein? How do diets change spring virus levels and the expression of immune and developmental genes? Which genes can serve as markers of nutritional status, and which artificial diet comes closest to bee bread?

---

## Experimental Design: Fifteen Colonies at a Gangneung Apiary

The experiment was carried out in 2023 on 15 western honey bee (*Apis mellifera ligustica*) colonies at an apiary in Gangneung, Republic of Korea, in early spring when natural pollen and nectar are scarce. Three colonies were assigned to each of five groups.

- **Diet 1 and Diet 2**: experimental pollen substitute diets based on brewer's yeast, sugar, egg yolk and other ingredients. Both contained a soy protein ingredient (Soytide); Diet 1 contained more tangerine juice, while Diet 2 contained less tangerine juice and added apple juice and chlorella powder.
- **Megabee**: a commercial US diet made of blended plant proteins without pollen
- **Control-P**: a positive control that received only combs with natural honey and bee bread
- **Control-N**: colonies that received a substitute diet but developed chalkbrood symptoms from the end of March and collapsed at the end of May. The authors classified them as "not normal" colonies, not as a starved negative control.

Overwintered bees were sampled on 16 February, before feeding, and on 8 March, after 20 days of feeding. Newly emerged bees were sampled at the end of March, and on 20 April, about a month after feeding ended, nurse bees and foragers returning with pollen loads were sampled to look at long-term effects.

---

## Measurements and Analysis: Protein, Genes and Machine Learning

Water-soluble protein was measured separately in the diets and in the bees' heads, thoraxes, abdomens (with the digestive tract removed) and hindguts using the BCA method. Digestibility was calculated by comparing the protein in the diet with the protein remaining in the hindgut.

Thirteen genes were measured by quantitative PCR: reactive oxygen species enzymes (*SOD1*, *SOD2*, *Trxr1*), innate immune pathways (Toll: *spz*, *dorsal 1*; Imd: *PGRP-LC*, *relish*; JAK/STAT: *domeless*), antimicrobial peptides (*defensin 2*, *apid 1*) and nutrition- and development-related genes (*vg*, *JHAMT*, *TOR1*). Deformed wing virus (DWV) and sacbrood virus (SBV) were also measured.

Eighteen variables combining protein measures and gene expression were analyzed by agglomerative hierarchical clustering (AHC) and principal component analysis (PCA), and elastic net regression was used to select the genes that best predicted diet and body-part protein.

---

## Key Findings

### 1. Bee bread and Diet 2 were the richest and most digestible

Bee bread had a protein content of **20.59%**, of which **73.56%** was digested. Among the artificial diets, Diet 2 ranked highest, with 8.81% water-soluble protein and 43.54% digestibility (Figure 1). Dietary protein content and digestibility were very strongly correlated (r = 0.974). Digestibility divided by protein content mostly ranged from 3.05 to 3.57, but Diet 2 reached 4.9. After 20 days of feeding, bee bread raised protein more in the head and thorax, whereas Diet 2 raised protein more in the abdomen, where the fat body is located.

<figure>
<img src="assets/img/blog/review_2024_ArtificialDietMarkers/fig1.jpg" alt="Bar charts comparing dietary protein content and digestibility across five diet groups, and protein concentration and its change in the head, thorax and abdomen of honey bees">
<figcaption><strong>Figure 1.</strong> Protein content in diets and its transformation into the honey bee body in overwintered bees after feeding in early spring (sampled 8 March 2023). (A) Percentage of protein in each diet and its digestibility by honey bees. (B) Protein concentration in the head, thorax and abdomen (gut removed). (C) Change in protein concentration during experimental feeding (transformation of dietary protein into body protein; gut removed from the abdomen). Letters above the bars indicate significant differences by one-way ANOVA with Duncan's post hoc test (p &lt; 0.05). Source: Frunze et al. (2024), <em>Int. J. Mol. Sci.</em> 25, 4271, Fig. 1. CC BY 4.0.</figcaption>
</figure>

### 2. Viruses: lower with substitute diets in early spring, but not for long

SBV was not detected. DWV was lower in bees from substitute-diet colonies than in Control-P bees, which ate overwintered bee bread, both before and after feeding (16 February and 8 March). By the end of March, however, when natural pollen appeared and flight activity increased, only Diet 2 colonies kept DWV low. On 20 April, DWV was low in nurse bees from all colonies, but foragers showed high or low loads depending on the colony; the authors suggested a task-related difference and concluded that the substitute diets had negligible or undeterminable long-term effects.

### 3. Six marker genes selected by machine learning

In both AHC and PCA, bees from Diet 2 and Control-P clustered close together. The first principal component explained 49.34% of the variance, and the top five loadings were *SOD2*, *SOD1*, *dorsal 1*, *JHAMT* and *TOR1*. Among four elastic net models, the dietary protein model (Model 1) had the lowest mean squared error (1.983), and Models 1 and 2 had R² values of 0.935 and 0.915. In all models *TOR1*, *SOD1* and *defensin 2* were the dominant variables; *vg* was associated with body-part proteins, and *JHAMT* and *Trxr1* with diet and abdomen proteins. The resulting markers were **SOD1, Trxr1, defensin 2, JHAMT, TOR1 and vg**.

In bees fed Diet 2, *defensin 2* increased, while the other markers tended to decrease after feeding, approaching Control-P (Figure 2). *JHAMT* did not differ significantly from Control-P, *TOR1*, *SOD1* and *Trxr1* overlapped, and *vg* was lower than in Control-P. The authors judged the effect of Diet 2 to be comparable to that of bee bread.

<figure>
<img src="assets/img/blog/review_2024_ArtificialDietMarkers/fig2.jpg" alt="Circular plot of six marker gene expressions and a heat map of 13 gene expressions across five honey bee groups">
<figcaption><strong>Figure 2.</strong> Expression of the top molecular marker genes selected in relation to nutrition and head/thorax/abdomen proteins (sampled 8 March 2023). (A) Circular plot of the expression of six marker genes. (B) Heat map clustered by honey bee group (horizontal) and 13 genes (vertical), with marker genes highlighted by blue dotted boxes. Boxes marked A represent significant upregulation and those marked B–D downregulation in response to nutrition (p &lt; 0.05, one-way ANOVA with Duncan's post hoc test). Source: Frunze et al. (2024), <em>Int. J. Mol. Sci.</em> 25, 4271, Fig. 5. CC BY 4.0.</figcaption>
</figure>

### 4. Immune genes moved before disease appeared

After feeding, most bees showed lower *SOD1* and higher *SOD2*, and *dorsal 1*, *relish* and *defensin 2* generally increased (*defensin 2* in Diet 1 went the opposite way). Control-N stands out. On 8 March, only bees from these colonies showed significant increases in recognition-step genes of the three immune pathways (*spz*, *PGRP-LC*, *domeless*) and in the antimicrobial peptide *apid 1*, while chalkbrood symptoms appeared later, at the end of March. The authors proposed recognition-step genes as candidates for future research on detecting health problems such as chalkbrood.

### 5. From diapause to development: a molecular switch turned on by nutrition

*TOR1* generally decreased after feeding. In Control-N and Diet 1, *vg* decreased and *JHAMT* increased, which the authors regarded as changes corresponding to honey bee aging. On this basis they proposed a molecular model in which, as overwintered bees move from diapause to development, nutritional stimulation is associated with an increase in *JHAMT* and decreases in *TOR1* and *vg*.

---

## Significance

This study broadened the criteria for choosing artificial diets to include protein content and digestibility, transformation into body protein, and marker genes. By these criteria, Diet 2 showed the characteristics most similar to bee bread, the natural food. It also showed that bees in poor health responded differently to the same diet than healthy bees, and that immune recognition genes moved before symptoms appeared.

The authors were clear about the limitations. To avoid early colony collapse that would have ended the field experiment prematurely, no starved negative control was used, so they did not judge whether increases or decreases in marker genes were good or bad for health. Hyper-, normal and hypo-levels of gene expression have not yet been standardized. The effect of substitute diets on DWV could not be described as stable, and the long-term effect of early-spring feeding could not be determined.

Together with our laboratory's comparative study of pollen substitute diets in early spring published the same year (Kim et al., 2024), this paper continues the laboratory's work on choosing, with molecular indicators, diets that can ease seasonal malnutrition in a changing climate.

---

## References

- Frunze, O., Kim, H., Lee, J.-H., & Kwon, H.-W. (2024). The Effects of Artificial Diets on the Expression of Molecular Marker Genes Related to Honey Bee Health. *International Journal of Molecular Sciences*, 25, 4271. https://doi.org/10.3390/ijms25084271
- Kim, H., Frunze, O., Maigoro, A. Y., Lee, M.-L., Lee, J.-H., & Kwon, H.-W. (2024). Comparative Study of the Effect of Pollen Substitute Diets on Honey Bees during Early Spring. *Insects*, 15, 101. https://doi.org/10.3390/insects15020101
- Brodschneider, R., & Crailsheim, K. (2010). Nutrition and health in honey bees. *Apidologie*, 41, 278–294. https://doi.org/10.1051/apido/2010012
- Noordyke, E. R., & Ellis, J. D. (2021). Reviewing the efficacy of pollen substitutes as a management tool for improving the health and productivity of western honey bee (*Apis mellifera*) colonies. *Frontiers in Sustainable Food Systems*, 5, 772897. https://doi.org/10.3389/fsufs.2021.772897
- DeGrandi-Hoffman, G., Chen, Y., Rivera, R., Carroll, M., Chambers, M., Hidalgo, G., & Watkins de Jong, E. (2016). Honey bee colonies provided with natural forage have lower pathogen loads and higher overwinter survival than those fed protein supplements. *Apidologie*, 47, 186–196. https://doi.org/10.1007/s13592-015-0386-6
