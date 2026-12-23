# What a Heat Wave Leaves in a Honey Bee's Body: Metabolic Markers of Heat Stress and the Role of Diet

Every summer brings another "record-breaking heat wave." As climate warming makes heat extremes more frequent, it is not only people but also insects in the field that are increasingly likely to face sudden high temperatures. Honey bees are no exception.

A honey bee colony can regulate its own temperature. Workers fan their wings, collect water and cool the nest by evaporation, and generate heat with their bodies when needed. But this buffering capacity has limits. And if heat arrives at a time when food is scarce or nutritionally unbalanced, the bees have fewer resources to spend on coping with stress. Heat and nutrition are two pressures that can act on a managed colony at the same time.

So what exactly rises and falls inside a worker bee's body after it has been through the heat? And does that response depend on what the bee has been eating? This paper answers these questions with metabolomics and proposes candidate markers of acute heat stress.

> **Jang, H., Kim, H., Frunze, O., Kwon, H. W., Kim, B., & Jung, J. (2026).** Metabolomic Profiling Reveals Heat-Responsive Metabolic Markers in Honey Bee Workers Under Contrasting Diets. *International Journal of Molecular Sciences*, 27, 9237. https://doi.org/10.3390/ijms27209237

---

## Background

There is already ample evidence that high temperature harms honey bees. Excessive heat can break down colony thermoregulation, reduce adult survival and colony population, constrain flight, compromise queen fertility, and reduce foraging motivation. At the molecular level, studies have reported induction of heat-shock proteins, changes in immune signaling, and oxidative stress defenses. Yet these studies alone do not identify **the small-molecule (metabolite) changes that could actually serve as indicators of acute heat stress**.

Nutritional state is another important variable. Access to high-quality floral resources can reduce the effects of heat stress, and extreme heat can itself lower the nutritional quality of pollen. A previous study by the same research team (Kim et al., 2026) showed that diet quality changes the metabolic and immune transcriptional responses of honey bees during acute heat exposure.

Metabolomics measures changes in the small molecules of the body all at once. In honey bees, metabolomic responses to pollen nutrition have been described, and high-temperature/high-humidity shock has been shown to alter sugars, polyols, and free amino acids. However, studies aimed specifically at identifying acute heat-responsive metabolic markers across contrasting nutritional conditions have been limited.

**Research question**: Which metabolites change in the bodies of worker bees exposed to acute heat (45 °C for 3 hours)? And do the direction and magnitude of that response depend on diet?

---

## Experimental Design: Two Diets, Two Temperatures

The experiment began with healthy western honey bee (*Apis mellifera*) colonies at the Incheon National University experimental apiary. A frame of capped brood close to emergence was brought indoors, and only workers that emerged within the following 24 hours were kept, so that all bees were the same age. On day 3 after emergence, workers were divided into rearing cages and given one of two diets.

- **B+S diet**: bee bread (the stored pollen food of the hive) and 30% sucrose solution, supplied ad libitum from separate feeders
- **S diet**: 30% sucrose solution only

The authors made clear that this is not a simple "protein versus carbohydrate" comparison. Bee bread supplies not only protein and free amino acids but also lipids, sterols, vitamins, minerals, and plant-derived compounds.

Cages were kept in darkness at 37 °C and 75% relative humidity for 7 days. Each diet group was then split again: control cages stayed at 37 °C, while heat-exposed cages were **moved to 45 °C for 3 hours**. Each diet × temperature combination had three independent cages, and 15 surviving workers per cage were pooled into one biological replicate, for 12 samples in total (Figure 1).

<figure>
<img src="assets/img/blog/review_paper12_HeatMetabolome2026/fig1.jpg" alt="Workflow of rearing worker bees on two diets and exposing them to 37 °C or 45 °C, with PCA plots, metabolite counts and volcano plots">
<figcaption><strong>Figure 1.</strong> Experimental design and global metabolomic response of worker honey bees to acute heat exposure under two diets. (A) Newly emerged workers were conditioned for 7 d on sucrose alone (S) or bee bread plus sucrose (B+S), then kept at 37 °C or exposed to 45 °C for 3 h; thorax–abdomen tissues (heads removed) were analyzed by untargeted UPLC-QTOF/MS in positive and negative ionization modes (n = 3 cages per diet–temperature combination, 15 bees pooled per cage). (B) Principal component analysis score plots for the B+S ESI+, B+S ESI−, S ESI+ and S ESI− datasets (blue, 37 °C; terracotta, 45 °C). (C) Numbers of curated metabolites significantly lower or higher at 45 °C in each diet and ionization mode (149 in total for B+S, 123 for S). (D) Volcano plots after pooling positive- and negative-mode entities within each diet. Source: Jang et al. (2026), <em>Int. J. Mol. Sci.</em> 27, 9237, Fig. 1. CC BY 4.0.</figcaption>
</figure>

---

## Analytical Approach: A Broad Scan, Then a Closer Look at Amino Acids

### 1. Untargeted metabolomics

The heads were removed and only the **thorax and abdomen** were analyzed, to focus on the compartment that contains tissues central to energy metabolism and nutrient processing, such as flight muscle, fat body, and the digestive tract. Analysis was performed at Kyungsung University by ultra-performance liquid chromatography–quadrupole time-of-flight mass spectrometry (UPLC-QTOF/MS), using both positive (ESI+) and negative (ESI−) ionization modes to broaden coverage.

Metabolites were putatively annotated by matching accurate mass (10 ppm) and isotope patterns against the METLIN and Agilent PCDL databases. Temperature differences were selected using a fold change of at least two (|log2 FC| ≥ 1) and a multiple-testing-corrected p < 0.05. The data from the two diets were processed separately, so the temperature effect was compared **within each diet**.

### 2. Targeted re-extraction of amino acids

Many free amino acids had been lost during filtering in the untargeted workflow. The authors therefore went back to all 12 raw data files and re-extracted the 20 proteinogenic amino acids. Because this approach places all four groups in **one common feature space**, it allows the magnitude of the response to be compared directly between diets.

---

## Key Findings

### 1. Heat redistributes, rather than depletes, metabolism

After 3 hours at 45 °C, the curated heat-responsive metabolites numbered **149** under B+S (78 higher, 71 lower) and **123** under S (56 higher, 67 lower). In neither diet did metabolites simply go down or simply go up. The authors interpreted this not as a global depletion but as **redistribution among metabolic pools**. In both diets, amino acids and peptides formed the largest responsive class (23 under B+S, 20 under S).

### 2. Lipid responses differed with diet

Lipids showed clearly different patterns. Under B+S, **13 of 19** fatty acyl annotations decreased, while the 10 phospholipid annotations were evenly split between increases and decreases. Under S, by contrast, **13 of 15** phospholipid annotations decreased. Because the two datasets were processed separately, the authors stressed that this difference is a **descriptive comparison**, not a formal statistical test.

### 3. Fifteen of 16 amino acids rose; only proline fell

The targeted re-extraction recovered 16 amino acids in every sample (leucine and isoleucine were not separated and are reported together as Leu/Ile). The result was strikingly consistent: under both diets, **15 amino acids increased at 45 °C**, and **proline was the only one to decrease** (Figure 2).

Under B+S, the largest increases were in Leu/Ile (log2 FC 2.07), methionine (1.92), and threonine (1.48), while proline fell by 0.33 log2 units. Five amino acids, glycine, Leu/Ile, serine, glutamate, and phenylalanine, remained significant after multiple-testing correction. Under S, Leu/Ile also rose the most (1.83) and proline fell by 0.51 log2 units, but no amino acid was significant after correction.

<figure>
<img src="assets/img/blog/review_paper12_HeatMetabolome2026/fig2.jpg" alt="Radar plot, ranked plot and scatter plot comparing the 45 °C versus 37 °C change of 16 free amino acids under the two diets">
<figcaption><strong>Figure 2.</strong> Targeted re-extraction of free amino acids. Sixteen amino acids were recovered in every sample under both diets (leucine and isoleucine are reported together as Leu/Ile). (A) log2 fold change (45 °C versus 37 °C) under B+S (blue) and S (terracotta): 15 of 16 amino acids increased in each diet, whereas proline decreased in both. (B) The same values ranked by the B+S response; asterisks mark Benjamini–Hochberg significance under B+S, and no amino acid reached significance under S. (C) Direct comparison of response amplitudes: 14 of 16 amino acids lay above the line of equality (dashed), with a median B+S-minus-S difference of 0.52 log2 units (paired Wilcoxon p = 0.002). Source: Jang et al. (2026), <em>Int. J. Mol. Sci.</em> 27, 9237, Fig. 5. CC BY 4.0.</figcaption>
</figure>

The decrease in proline stands out because proline is known as a stress-protective compound in insects. The authors suggested that the decrease does not necessarily contradict that protective role but may reflect use during stress, redistribution between tissues, incorporation into protein, or other possibilities. Determining the actual fate of proline will require follow-up work such as isotope tracing.

### 4. Same direction, larger magnitude with bee bread

The ranks of the amino-acid responses agreed strongly between diets (Pearson r = 0.739, Spearman ρ = 0.718). However, **14 of the 16 amino acids changed more under B+S**, with a median difference of +0.52 log2 units (paired Wilcoxon p = 0.002; Figure 2C). In other words, bees fed bee bread responded in the same direction but more strongly. The authors suggested a larger mobilizable amino-acid/protein reserve, different rates of turnover or use, or broader differences in metabolic state as possible explanations, and noted that the effect cannot be attributed to protein alone.

### 5. Three lines of evidence converge on phenylalanine metabolism

The strongest point of convergence was **phenylalanine**. In the targeted analysis, free phenylalanine increased under both diets and was significant under B+S. In the untargeted analysis, the related metabolite phenylpyruvate increased under B+S. And in the KEGG pathway analysis, the only pathway that remained significant after multiple-testing correction was **phenylalanine, tyrosine and tryptophan biosynthesis** among metabolites that increased under B+S (FDR = 0.0326). The authors noted that this does not prove activation of phenylalanine synthesis, but it marks this branch as a priority for validation.

Other observations included increased sorbitol under B+S, an increase in a candidate oxidative-damage marker (8-hydroxyguanosine), decreases in melatonin and kynurenine under S, hormone-related candidate signals, and compounds with a possible microbial origin. The authors classified these as **hypothesis-generating signals** that need direct confirmation.

---

## Significance

This study systematically maps the metabolic changes in the bodies of worker bees exposed to acute heat across two nutritional conditions. The most reproducible response was an **expansion of the free-amino-acid pool**, which the authors propose as a priority axis for developing heat-stress markers. Lipid remodeling and oxidative-load chemistry were nominated for targeted follow-up.

The conclusion about diet is also meaningful. Bee bread **did not change the direction of the heat response but increased its magnitude.** The authors interpreted this as bee-bread feeding possibly changing the metabolic capacity or reserves that can be mobilized during acute heat. The result connects with the study's starting point, which treats heat and nutrition as two stress axes that act together on managed colonies.

The authors were also clear about the limitations. Metabolite identities are putative annotations that were not confirmed with authentic standards or MS/MS, and the between-diet comparison of untargeted data is not a formal interaction test. There were three replicates per group, between-colony variation was not estimated, and survival, behavior, reactive oxygen species, and recovery were not measured. Head tissue was also excluded from the analysis. Before these signals can be used as field-diagnostic markers, validation with authentic standards, experiments across multiple temperatures and time points, and an integrated factorial analysis of all four groups are needed.

As heat waves become part of everyday life, reading how a honey bee's body records heat is the starting point for building markers of heat stress. This study opens the first page of that map.

---

## References

- Jang, H., Kim, H., Frunze, O., Kwon, H. W., Kim, B., & Jung, J. (2026). Metabolomic Profiling Reveals Heat-Responsive Metabolic Markers in Honey Bee Workers Under Contrasting Diets. *International Journal of Molecular Sciences*, 27, 9237. https://doi.org/10.3390/ijms27209237
- Kim, H., Frunze, O., Han, S. M., Woo, S. O., Jung, J., & Kwon, H. W. (2026). Diet Quality Shapes Metabolic and Immune Transcriptional Responses of Honey Bees Under Acute Heat Stress. *Insects*, 17, 780. https://doi.org/10.3390/insects17080780
- Li, X., Ma, W., & Jiang, Y. (2023). Honeybees (Hymenoptera: Apidae) Adapt to the Shock of High Temperature and High Humidity Through Changes in Sugars and Polyols and Free Amino Acids. *Journal of Insect Science*, 23, 4. https://doi.org/10.1093/jisesa/iead002
- Vanderplanck, M., Martinet, B., Carvalheiro, L. G., Rasmont, P., Barraud, A., Renaudeau, C., & Michez, D. (2019). Ensuring access to high-quality resources reduces the impacts of heat stress on bees. *Scientific Reports*, 9, 12596. https://doi.org/10.1038/s41598-019-49025-z
