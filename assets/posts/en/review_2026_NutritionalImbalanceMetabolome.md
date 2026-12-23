# The Chemical Fingerprint of an Unbalanced Diet: The Body Metabolome of Worker Bees Fed Only Bee Bread or Only Sugar Syrup

A worker honey bee's diet has two parts. Carbohydrates from nectar supply energy, while the proteins, lipids, sterols, and vitamins needed to build and maintain the body come almost entirely from pollen and from **bee bread**, the pollen that is stored in the comb and fermented. It has long been known that when pollen is short, workers' hypopharyngeal glands shrink, fat-body reserves are depleted, and the bees become more vulnerable to viral and microsporidian infection.

What remains poorly understood is which molecules inside the worker's body these changes run through. When bee bread is plentiful but sugar is missing, and when sugar is plentiful but bee bread is missing, does the body's metabolism break down in the same way, or does it shift in different directions?

This study answered the question by rearing newly emerged workers on three diets for seven days and measuring the metabolites of the body without the head (thorax and abdomen) all at once. The two nutritional imbalances did not leave the same "stress" signature; they left **metabolic reorganizations pointing in different directions**.

> **Kim, B., Kim, H., Frunze, O., Jang, H., Kwon, H.-W., & Jung, J. (2026).** Nutritional Imbalance Reshapes the Body Metabolome of Worker Honey Bees (*Apis mellifera*): Direction-Specific Changes in Amino-Acid and Lipid Metabolism. *Current Issues in Molecular Biology*, 48, 1188. https://doi.org/10.3390/cimb48111188

---

## Background

Among the many stressors behind honey bee colony losses, nutrition is one that people can modify, and it underpins pathogen resistance, detoxification, immunity, and longevity. Recent controlled-feeding studies have shown that pollen quality and the type of carbohydrate change worker physiology and vitellogenin expression. Yet the molecular changes that mediate these responses remain largely undefined.

Metabolomics is well suited to capturing such changes all at once. In honey bees, hemolymph responses to different pollen species, abdominal metabolism under artificial diets, and lipid changes under supplementary feeding have been reported. The authors saw three gaps. Most studies examined a single fraction, such as hemolymph or abdomen; most compared natural with artificial diets rather than against a balanced reference diet; and no map had linked the tryptophan catabolic pathway to defined dietary manipulations.

There was a reason to focus on the tryptophan pathway. Zhang et al. (2022) showed that *Lactobacillus* in the honey bee gut converts dietary tryptophan into indole derivatives that influence the bees' learning and memory. Kynurenic acid, produced from the same pathway, is known as a compound that blocks neural receptors.

**Research question**: Compared with a balanced diet, how and in which direction does the body metabolome change in workers fed only bee bread or only sugar syrup? And are five points in the tryptophan catabolic pathway reorganized depending on diet?

---

## Experimental Design: Three Diets, Seven Days

Workers that emerged within the same 24-hour window from three healthy western honey bee (*Apis mellifera*) colonies at the Incheon National University apiary were mixed, placed 15 to a cage, and given one of three diets immediately after emergence.

- **BS (reference diet)**: bee bread and 30% sucrose solution, supplied separately
- **B (bee bread only)**: bee bread and water only
- **S (sucrose only)**: 30% sucrose solution only

The authors emphasized that this is not a simple "protein versus energy" contrast. Bee bread contains not only protein and free amino acids but also lipids, sterols, vitamins, minerals, plant-derived compounds, and residual carbohydrate. The same bee bread, collected from the same colonies, was used in BS and B.

Three cages per diet (nine cages, 135 bees in total) were kept in darkness at 33 ± 2 °C for seven days. On day 7, surviving workers were collected, and the bodies of ten bees per cage were pooled into one sample (three per diet, nine in total).

---

## Analytical Approach: Measure Broadly, Then Sort by Direction

The thorax and abdomen, with heads removed, were analyzed at Kyungsung University by liquid chromatography–quadrupole time-of-flight mass spectrometry (LC-QTOF/MS). Both positive (ESI+) and negative (ESI−) ionization modes were used, and metabolites were **putatively annotated** by matching against the METLIN database.

Metabolites that changed at least twofold relative to BS (|log2 FC| ≥ 1) with an ANOVA p < 0.05 were selected, and after the two modes were combined, **534** remained. The authors sorted them into four categories according to the direction of change in the two comparisons, B versus BS and S versus BS: higher in both (Both UP), lower in both (Both DOWN), higher in S and lower in B (S↑/B↓), and the reverse (S↓/B↑).

There was one caveat. Many compounds sat at the software's detection floor in one diet, so values of |log2 FC| of 15 or more should be read not as exact fold changes but as something close to presence/absence contrasts. The pathway analyses were therefore repeated with all such compounds removed.

---

## Key Findings

### 1. The two imbalances were furthest from each other

In principal component analysis, the three diets separated clearly (Figure 1). In positive mode, the first axis (63.89%) separated BS from B and S, and the second axis (31.80%) placed B and S at opposite ends. Correlations between replicates within the same diet all exceeded 0.95, while correlations between diets dropped most sharply between S and B. The two unbalanced diets thus produced **metabolic states more different from each other** than either was from the reference diet. The 534 metabolites were divided almost evenly among the four categories (Both UP 134, Both DOWN 122, S↑/B↓ 133, S↓/B↑ 145).

<figure>
<img src="assets/img/blog/review_2026_NutritionalImbalanceMetabolome/fig1.jpg" alt="PCA plots, hierarchical clustering heatmaps, and Venn diagrams of direction-specific metabolite counts for the body metabolome of workers on three diets">
<figcaption><strong>Figure 1.</strong> Global structure of the diet-responsive worker body metabolome. (A) Principal component analysis score plots for positive (top) and negative (bottom) ionization modes (green, BS bee bread + sucrose; blue, B bee bread only; orange, S sucrose only). Each point is a pooled sample of ten bees, with three per diet. (B) Hierarchical clustering heatmaps for both modes: the three replicates of each diet cluster into the same branch. (C) Venn diagrams partitioning ANOVA-significant metabolites by direction of change relative to BS (top, higher; bottom, lower), 534 in total. Source: Kim et al. (2026), <em>Curr. Issues Mol. Biol.</em> 48, 1188, Fig. 1. CC BY 4.0.</figcaption>
</figure>

### 2. The tryptophan pathway moved differently branch by branch

The central result of the study concerned tryptophan catabolism. Its five points were scattered across three categories. In the **kynurenine branch**, kynurenine (log2 FC 2.80 under S), kynurenic acid (3.20), and anthranilate (1.85) fell in Both UP, but their changes under B were only 0.08–0.20, so they effectively accumulated in workers fed only sugar syrup. Tryptophan itself, by contrast, decreased under S (−2.50), and indole-3-acetic acid (IAA), the end point of the indole branch, decreased under both imbalances. Serotonin also fell sharply under S, although this value is a presence/absence-like contrast at the detection floor.

The authors suggested that, when protein supply is limited, tryptophan may be mobilized through the breakdown of tissue protein, or freed for catabolism by reduced anabolic demand. Because kynurenic acid blocks neural receptors, they also proposed the **testable hypothesis** that this change in sucrose-only workers could influence neurobehavioral physiology. Since only the body was analyzed in this dataset, however, confirming it will require head metabolomics and behavioral experiments.

### 3. Lipids changed in both directions, species by species

The lipid response was not one-sided. PE(21:0/0:0), PE(22:5/24:0), PI(18:0/0:0), the ceramide Cer(d18:1/18:0), two LysoPE species, and PS(17:0/0:0) were abundant in bee-bread-fed workers and scarce in sucrose-only workers (S↓/B↑). Conversely, some ether-linked lipids and neutral lipids (TG and DG) were higher under S (S↑/B↓). The authors considered the simplest explanation to be that bee bread supplies phospholipid precursors that workers cannot make themselves (choline, ethanolamine, essential fatty acids, and phytosterols), so that on the S diet the raw materials for membrane-lipid synthesis run short.

### 4. What both imbalances depleted

Under both unbalanced diets, TCA-cycle intermediates such as citric acid, aconitic acid, and 3-ethylmalate decreased, as did glycan precursors such as sialic acid (N-acetylneuraminic acid) and N-glycosyl-L-asparagine. At the pathway level, **ascorbate and aldarate metabolism** was the most reproducible signal. In the analysis with detection-floor compounds removed, it ranked first among pathways lowered under B (FDR = 0.263) and tied for first with tryptophan metabolism among pathways lowered under S (FDR = 0.317; Figure 2D). However, no pathway individually reached FDR < 0.05, so these results should be read not as significant pathways but as **themes that repeatedly ranked at the top**.

In the pathway analysis for workers fed only sugar syrup, pyrimidine, tryptophan, and purine metabolism, among others, reached nominal p < 0.05 on the increased side, while tryptophan metabolism and ascorbate and aldarate metabolism topped the decreased side (Figure 2). The authors grouped these results into four modules: purine metabolism, tryptophan metabolism, lipids, and TCA, glycan and ascorbate metabolism.

<figure>
<img src="assets/img/blog/review_2026_NutritionalImbalanceMetabolome/fig2.jpg" alt="Bar charts, dot plots and tables of metabolite set enrichment and pathway analyses for metabolites that rose or fell in workers fed only sugar syrup">
<figcaption><strong>Figure 2.</strong> Pathway analysis of the sucrose-only (S) versus reference (BS) contrast. (A) Metabolite set enrichment analysis (MSEA) of metabolites elevated under S (|log2 FC| ≥ 0.5): enrichment overview ranked by enrichment ratio (left) and dot plot (right), colored by enrichment p-value; mannose-type O-glycan biosynthesis is the top hit by enrichment ratio. (B) MSEA of metabolites depleted under S; histidine metabolism is the top hit by enrichment ratio. (C) Topology-based pathway analysis for the S-up direction after excluding features with |log2 FC| ≥ 15 in any contrast to limit detection-floor effects (−log10 p versus pathway impact, with FDR table): pyrimidine, pantothenate and CoA, alanine/aspartate/glutamate, tryptophan, purine, and glycerophospholipid metabolism reach nominal p &lt; 0.05, but none remains significant after correction (all FDR = 1). (D) The same analysis for the S-down direction: tryptophan metabolism and ascorbate and aldarate metabolism are the two top-ranked pathways (FDR = 0.317), and no pathway reaches FDR &lt; 0.05. Source: Kim et al. (2026), <em>Curr. Issues Mol. Biol.</em> 48, 1188, Fig. 2. CC BY 4.0.</figcaption>
</figure>

---

## Significance

This study shows that nutritional imbalance does not produce a single, uniform stress response but **reorganizes multiple metabolic modules differently depending on the nutritional context**. Workers fed only sugar syrup showed accumulation in the kynurenine branch together with decreases in tryptophan, serotonin, and IAA; workers fed only bee bread showed a different lipid composition; and both imbalances shared decreases in TCA-, glycan-, and ascorbate-related signals. The authors proposed these direction-specific blocks of metabolites as candidate markers of nutritional imbalance.

The limitations are also clear. The body that was analyzed includes gut contents, gut microbes, and residual food, so changes in host tissue cannot be separated from microbial and dietary contributions. The B diet also lacked sugar syrup and may therefore include a mild energy restriction. Indeed, in a separate cage-feeding experiment by the same group, workers fed only bee bread had an 18-day restricted mean survival time of about 7.5 days, much shorter than workers that also received sugar syrup (about 17.0 days) (Kim et al., 2026). There was a single time point (day 7) with three pooled samples per diet, and food intake and survival were not recorded. Metabolites are putative annotations not confirmed with authentic standards or MS/MS, and the five tryptophan-pathway compounds were re-examined only qualitatively in the raw data. The four direction categories are a descriptive classification, not post hoc pairwise tests.

As next steps, the authors described plans for a time-course experiment, head metabolomics, quantification of the tryptophan pathway with authentic standards, behavioral, immune, and lifespan experiments, and an experiment crossing diet with deformed wing virus infection.

What a honey bee did not get to eat leaves directional traces in the molecules of its body. This study draws a map for reading those traces.

---

## References

- Kim, B., Kim, H., Frunze, O., Jang, H., Kwon, H.-W., & Jung, J. (2026). Nutritional Imbalance Reshapes the Body Metabolome of Worker Honey Bees (*Apis mellifera*): Direction-Specific Changes in Amino-Acid and Lipid Metabolism. *Current Issues in Molecular Biology*, 48, 1188. https://doi.org/10.3390/cimb48111188
- Kim, H., Frunze, O., Han, S. M., Woo, S. O., Jung, J., & Kwon, H.-W. (2026). Integrated Assessment of Pollen Substitute Diets in Honey Bees Based on Transcriptional Responses, Immune-Derived Predicted Biological Age, and Survival. *Animals*, 16, 3147. https://doi.org/10.3390/ani16193147
- Zhang, Z., Mu, X., Cao, Q., Shi, Y., Hu, X., & Zheng, H. (2022). Honeybee gut *Lactobacillus* modulates host learning and memory behaviors via regulating tryptophan metabolism. *Nature Communications*, 13, 2037. https://doi.org/10.1038/s41467-022-29760-0
- Castaños, C. E., Boyce, M. C., Bates, T., Millar, A. H., Flematti, G., Lawler, N. G., & Grassl, J. (2023). Lipidomic features of honey bee and colony health during limited supplementary feeding. *Insect Molecular Biology*, 32, 658–675. https://doi.org/10.1111/imb.12864
