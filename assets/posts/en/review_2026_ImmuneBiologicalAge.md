# Reading a Honey Bee's Body Age from Four Immune Genes: A Machine Learning Tool That Measures Health Through Biological Age

People of the same age are not all in the same physical condition. The age counted by the calendar can differ from how much the body has actually aged, and the concept that measures this is **biological age**. The same holds for honey bees. Worker bees change jobs as they age, from cleaning cells and tending brood to building comb, guarding and foraging, and even bees that emerged on the same day may age faster in body if they suffer disease or seasonal stress.

The lab earlier built a model that predicts a worker's biological age from five genes related to nutrition and development, and showed that 14-day-old workers were predicted to be 28.17 days old in early overwintering (Yun et al., 2025). This study asked the same question from the side of **immunity**. Can the expression of genes that make up the honey bee's defense system predict biological age, and can that value tell apart states of health?

The researchers built a model that predicts biological age from the expression of four immune-related genes (*Dome*, *Relish*, *SOD1*, *Apid1*). The model detected elevated biological age in diseased bees and the ageing patterns of long-lived overwintered bees, and the whole procedure was implemented as an R-based analysis tool.

> **Frunze, O., Kim, H., Yun, Y., Woo, S. O., Lee, S.-J., Bae, Y.-S., & Kwon, H.-W. (2026).** Immune-derived biological age as a machine learning predictor of health in the honey bee model. *Ecological Informatics*, 96, 103797. https://doi.org/10.1016/j.ecoinf.2026.103797

---

## Background

Because biological age reflects physiological rather than calendar time, it can serve as a sensitive measure of health and ageing in honey bees. Depending on the season, a colony has short-lived summer bees or long-lived winter bees, and workers divide labor by age (age polyethism). According to the study overview figure (Figure 1C), workers roughly clean cells at 1–10 days old, tend brood at 5–15 days, guard at 12–28 days, and begin foraging from about 18 days. Such workers live about 25–35 days. How this ageing process is regulated, and how stress changes maturation, matters for colony survival.

Immunity is a good starting point for this question. The insect defense system consists of enzymes that handle reactive oxygen species, the Toll, Imd and JAK/STAT signaling pathways, and antimicrobial peptides (AMPs). This study set out to find an age signal in the expression of genes in these pathways and to use it to judge health.

**Research question**: Can the expression of immune-related genes predict a honey bee's biological age? Can a model trained on healthy bees detect differences in the state of diseased bees and overwintered bees?

---

## Study Design: Train on Bees of Known Age, Test on Other Bees

The subjects were Italian honey bees (*Apis mellifera ligustica*). According to the study overview figure (Figure 1D), the training data came from age-marked workers collected during the May 2024 harvest period at 0, 3, 6, 8, 10, 12, 14, 16, 18, 21 and 25 days old. All of these were **healthy, short-lived summer bees** 0–25 days after emergence. The disease of interest was deformed wing virus (DWV).

The candidate genes were drawn from five branches of the defense system, ten in all: ROS-handling enzymes (*SOD1*, *SOD2*, *Trxr1*), the Toll pathway (*spz*, *Dorsal*), the Imd pathway (*PGRP-LC*, *Relish*), the JAK/STAT pathway (*Dome*) and antimicrobial peptides (*Apid-1*, *Def-2*). Of these, four were finally selected for the model: **SOD1, Relish, Dome and Apid1**.

The model was tested on several data sets outside the training data. Biological validity was checked with other age-marked bees from May 2024, groups of newly emerged bees, nurses and foragers from May 2025, and bees aged 3, 6, 14 and 21 days from August 2024. The model was then applied to predict the age of healthy and diseased overwintered bees sampled in February–March 2023, healthy or diseased nurses and foragers from April 2023, and swarm bees from May 2023.

<figure>
<img src="assets/img/blog/review_2026_ImmuneBiologicalAge/fig1.jpg" alt="Study overview figure showing the distribution of Italian honey bees, seasonal caste composition, age-based roles, a study design table, sampling photos, an analysis flowchart and random forest variable importance">
<figcaption><strong>Figure 1.</strong> Study overview. (A) Worldwide distribution of <em>Apis mellifera ligustica</em>. (B) Seasonal presence of queens, drones, summer workers and winter workers. (C) Age-based roles of workers and the life history of queens and drones. (D) Study objective, experimental design, candidate genes (genes selected for the model in bold), validation and prediction data sets, and the R workflow. (E) Sampling photos. (F) Statistical and machine learning analysis flow and conclusions. (G, H) Variable importance of each gene assessed by random forest. Summarized from the panel titles. Source: Frunze et al. (2026), <em>Ecol. Inform.</em> 96, 103797, Fig. 1. CC BY 4.0.</figcaption>
</figure>

---

## Analysis: From Several Statistical Tools to One Prediction Model

Gene expression was obtained by normalizing quantitative PCR Ct values to a housekeeping gene and to 0-day-old bees. The analysis flow (Figure 1F) used different tools at each step. PLS regression and PLS-DA evaluated whether the candidate genes had model-building potential, and random forest assessed the selected genes. Principal component analysis and hierarchical clustering visualized gene patterns, and correlations between genes and differences between groups were tested with Pearson correlation and one-way ANOVA. The final prediction model was built and validated with ENR, a machine learning method.

---

## Key Findings

### 1. A biological age model built from four immune genes

Of the ten candidates, four genes were selected for the model: *Dome*, *Relish*, *SOD1* and *Apid1*. In effect, one gene each came from the JAK/STAT pathway, the Imd pathway, the ROS-handling enzymes and the antimicrobial peptides. From the expression of these four genes, the model predicts a bee's age as a **day-equivalent value**.

### 2. Diseased bees looked older

Although trained only on healthy short-lived bees, the model sensitively detected **elevated biological age** in diseased individuals. On the basis of this sensitivity, the researchers proposed biological age as an indicator for stress detection and health monitoring.

### 3. Ageing patterns of long-lived overwintered bees

Long-lived overwintered bees were not in the training data, yet the model also identified their ageing patterns. In the study overview figure, the researchers presented the conclusion that immune development in honey bees is **associated more with caste roles** than with calendar age (Figure 1F).

### 4. An analysis tool built with R and Shiny

The whole procedure, from Ct normalization and model training to prediction in day-equivalents, was implemented in a reproducible R script with a Shiny interface. Results are drawn as plots and can be downloaded as Excel files.

Figure 2 of the original article shows gene expression distributions by age group, comparisons between data sets, and the correlation analysis between DWV and immune genes (https://doi.org/10.1016/j.ecoinf.2026.103797).

---

## Significance

This study is the lab's second biological age measure for honey bees. Where the earlier model relied on genes for insulin-like peptides, TOR, a juvenile hormone synthesis enzyme and a gustatory receptor, this model reads age from immune genes. Only four genes need to be measured, and a single R workflow handles everything from Ct normalization to age prediction.

The researchers suggested that this molecular tool can be used for stress detection, health monitoring and the assessment of interventions, and that it can be applied across diverse ecological and pathological contexts.

---

## References

- Frunze, O., Kim, H., Yun, Y., Woo, S. O., Lee, S.-J., Bae, Y.-S., & Kwon, H.-W. (2026). Immune-derived biological age as a machine learning predictor of health in the honey bee model. *Ecological Informatics*, 96, 103797. https://doi.org/10.1016/j.ecoinf.2026.103797
- Yun, Y., Frunze, O., Kim, N., & Kwon, H.-W. (2025). Modeling biological age to assess maturation and ageing (*Apis mellifera*). *Journal of Insect Physiology*, 165, 104857. https://doi.org/10.1016/j.jinsphys.2025.104857
