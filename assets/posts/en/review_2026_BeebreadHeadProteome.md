# Molecular Traces of Five Days of Diet: Head Proteins and Gene Expression in Young Workers Fed Sugar Syrup and Bee Bread

In the apiary, a colony's nutritional state is often judged from its food stores and appearance: how much honey and pollen is stored in the comb, and how the bees look. But even with the same amount of stored food, what that food does inside a worker's body is hard to tell from the outside. On top of this, the physiological effects of pollen substitutes and supplemental diets can vary with formulation, nutrient composition, colony condition, and environment.

Researchers are therefore looking to molecular measurements as a complement. Knowing how proteins and gene expression in a worker change when its diet changes could offer clues to nutritional responses that cannot be seen.

In this study, newly emerged workers were fed sugar syrup, bee bread, or both for five days. The protein composition of their heads was compared in an exploratory way, and the expression of two candidate genes was then measured by quantitative PCR.

> **Frunze, O., Kim, H., Lee, J.-H., Woo, S. O., & Kwon, H.-W. (2026).** Molecular Responses of Honey Bees to Contrasting Sugar and Beebread Diets: Exploratory Proteomics and Targeted Gene Expression Analysis. *Agriculture*, 16(22), 2526. https://doi.org/10.3390/agriculture16222526

---

## Background

Adult workers get carbohydrates mainly from nectar and honey, and protein and other essential nutrients from pollen and bee bread (pollen stored in the comb). Dietary sucrose is broken down by invertase into glucose and fructose, and nutrient-sensing pathways such as insulin/insulin-like signaling (IIS) and TOR integrate sugar and amino-acid availability with vitellogenin and juvenile hormone signaling to regulate behavioral maturation, immunity, and longevity. Amino acids from pollen are used to build storage proteins and vitellogenin, and vitellogenin is a major source of the royal jelly secreted by nurse bees.

Many studies show that diet affects hypopharyngeal gland development and protein use, but such physiological measurements do not fully capture the molecular responses underneath. In an earlier study (Frunze et al., 2026), the authors used the same proteomic dataset to report protein-abundance patterns shared across three diet conditions. What remained insufficiently characterized were the **differences between** the diet conditions and how they correspond to targeted gene-expression measurements.

**Research question**: How does the head protein composition differ among young workers fed sugar syrup (S), bee bread (B), or bee bread plus sugar syrup (BS) for five days? And does the expression of candidate genes chosen from those differences vary with diet?

---

## Experimental Design: Three Colonies, Three Diets, Nine Cages

In May 2024, sealed brood combs were taken from three Italian honey bee (*Apis mellifera ligustica*) colonies at the Incheon National University apiary and incubated at 34.5 °C (±2 °C) and 60% (±5%) relative humidity until emergence. Bees emerging within a 12-hour window were designated "age 0"; some were stored at −80 °C right away (reference Dataset 0), and the rest were placed in cages of 25. Each colony contributed one cage to each diet, giving a balanced design of 3 colonies × 3 diets = 9 cages (Figure 1).

- **S**: 30% sugar syrup (about 10 mL) syringed into empty comb cells
- **B**: a comb with a quarter of its cells filled with natural bee bread
- **BS**: a comb with both bee bread cells and cells filled with 30% sugar syrup

All cages received water separately. No bees died during the five days, and cage positions were rotated daily. On day 5, ten bees were collected from each cage for analysis. The authors noted that the chemical composition of the bee bread was not measured and that the diets were defined by the food materials supplied, not by standardized nutrient concentrations.

<figure>
<img src="assets/img/blog/review_2026_BeebreadHeadProteome/fig1.jpg" alt="Experimental design assigning workers from three colonies to cages on three diets, the proteomics and qPCR workflow, a Venn diagram of protein detection overlap, and scatter plots of protein abundance relative to the baseline">
<figcaption><strong>Figure 1.</strong> Experimental design and analytical workflow. (A) Each of three source colonies contributed one cage (25 bees per cage) to each diet (S, sugar syrup; B, beebread; BS, beebread–sugar), for nine cages in total. (B–D) Cage incubation, diet preparation, and experimental incubation. (E) For proteomics, three heads from each cage were pooled across three cages into one composite sample per treatment (9 heads; n = 1), so proteomic comparisons were descriptive; RT-qPCR retained three independent cage replicates per treatment (n = 3). (F) Overlap of proteins identified in newly emerged workers (Dataset 0) and the three diet groups. (G) Overlap among proteins showing abundance differences across diet groups. (H–J) Protein-abundance differences in S, B, and BS relative to Dataset 0. Source: Frunze et al. (2026), <em>Agriculture</em> 16, 2526, Fig. 1. CC BY 4.0.</figcaption>
</figure>

---

## Analytical Approach: A Broad Exploratory Scan, Then Replicated Measurements of Two Genes

### 1. Exploratory head proteomics

For each treatment, three heads from each of the three cages were pooled into one composite sample of nine heads. Tryptic peptides were analyzed on a Q Exactive HF-X mass spectrometer, searched against the *A. mellifera* UniProt database, and quantified label-free. The raw data are public in PRIDE (PXD076284).

With only one sample per treatment, the authors did no statistical testing and compared profiles **descriptively** using a twofold threshold (|log2 FC| ≥ 1). They made direct comparisons among the same-age (day 5) diet groups and comparisons against Dataset 0 as a common reference, noting that the latter mix five days of maturation with diet effects. Proteins appearing only in one diet group were functionally classified with several databases, including GO, KEGG, and STRING.

### 2. Quantitative PCR of candidate genes

From the proteomic results, weighing abundance differences, fold-change size, and biological relevance, the authors chose **alpha-glucosidase** and the honey bee ortholog of cartilage oligomeric matrix protein (COMP). Five heads per cage were pooled to give three independent replicates per treatment (45 bees in total), with β-actin as the reference gene. The analysis used a linear model with diet and source colony as factors.

---

## Key Findings

### 1. The two bee-bread diets shifted in a similar direction

The day-5 diet groups could be compared directly on 2,356 proteins. B had 44 proteins at least twofold higher and 114 at least twofold lower than S; BS had 43 and 90, respectively. Between BS and B there were 67 and 43. The median log2 abundance ratios were −0.314 for B/S, −0.260 for BS/S, and 0.045 for BS/B. The two bee-bread-containing groups generally sat slightly lower in protein abundance than the sugar-only group, and differed little from each other.

### 2. Different functional groups of proteins stood out with each diet

Compared with Dataset 0, the number of proteins at least twofold lower was 462 in S, 815 in B, and 734 in BS, more in the two bee-bread groups. The functions of proteins unique to each diet group differed.

- **B** (200 proteins, 93% lower): many fell in categories related to protein turnover and biosynthesis, such as the proteasome, ribosome, RNA degradation, and mTOR-related functions. The seven with the largest decreases were linked to mRNA surveillance, lysosomal/autophagy-related pathways, and Hippo signaling.
- **S** (89 proteins, 36 higher and 53 lower): many fell in carbohydrate metabolism, nucleotide metabolism, proteostasis, and lipid-related categories. The three with the largest changes were linked to galactose metabolism, starch/sucrose metabolism, and glycolysis, and a cluster related to alpha-glucosidase activity appeared.
- **BS** (121 proteins, 114 lower): many fell in energy metabolism, protein synthesis and turnover, and cellular quality control. The ten with large decreases were linked to lysosomes, lysine degradation, and ECM–receptor interaction, and a cluster of odorant- and pheromone-binding proteins appeared.

The authors stressed repeatedly that these functional classifications do not indicate pathway activation or suppression and are hypotheses to be tested in replicated experiments.

### 3. COMP ortholog expression differed with diet

In qPCR, the overall diet effect on the COMP ortholog was significant (p = 0.0154). Relative to sugar syrup (set to 1), it was 2.783-fold in B and 0.333-fold in BS, and about 88% lower in BS than in B (Holm-adjusted p = 0.0182). The B vs. S and BS vs. S differences were not significant after adjustment. Alpha-glucosidase was 2.153-fold in B and 0.735-fold in BS, but the diet effect was not significant (p = 0.1384; Figure 2). Source colony had no significant effect on either gene.

<figure>
<img src="assets/img/blog/review_2026_BeebreadHeadProteome/fig2.jpg" alt="Cage-level relative expression of alpha-glucosidase and the COMP ortholog in workers fed three diets">
<figcaption><strong>Figure 2.</strong> Colony-adjusted RT-qPCR analysis of candidate gene expression. (A) Alpha-glucosidase and (B) COMP ortholog transcript expression in workers fed sugar syrup (S), beebread (B), or beebread–sugar (BS) for five days. Each symbol is one independent cage (three per treatment); circles, squares, and diamonds mark source Colonies 1, 2, and 3. Relative expression is 2^(−ΔΔCt) with the mean of S as the calibrator (1×); horizontal bars are geometric means and the y-axis is logarithmic. The overall diet effect was significant for COMP (p = 0.0154), with significantly lower expression in BS than in B (Holm-adjusted p = 0.0182), but not for alpha-glucosidase (p = 0.1384). Source: Frunze et al. (2026), <em>Agriculture</em> 16, 2526, Fig. 8. CC BY 4.0.</figcaption>
</figure>

The name COMP comes from a vertebrate "cartilage" protein, but insects have no cartilage. In this dataset the honey bee ortholog was annotated as a calcium-binding extracellular-matrix-associated protein related to cell differentiation. The authors stated that its physiological relationship to honey bee nutrition remains unresolved. Alpha-glucosidase is expressed in the hypopharyngeal glands and contributes to carbohydrate processing associated with nectar processing and honey production.

---

## Significance

This study gives an exploratory picture of head protein composition in young workers fed sugar syrup, bee bread, or both, and shows that one candidate, the COMP ortholog, also varied with diet at the transcript level in replicated measurements. The public proteomic data offer an exploratory resource for honey bee nutrition research, and the two genes are candidates for follow-up validation.

The authors were clear about the scope of the results. The proteomics used one pooled sample per treatment, so between-cage variation could not be estimated and no statistical inference about diet effects was possible. The qPCR samples came from the same feeding experiment and are not independent validation; with only three colony blocks, statistical power was limited and colony × diet interactions could not be estimated. Because only one reference gene was used, β-actin stability could not be established either. Whole heads were analyzed, so tissue-specific responses are unknown, and bee bread composition and food intake were not measured. In particular, the B diet received no separate sugar syrup, so the differences should be read as the product of carbohydrate and energy supply and the overall diet conditions, not as effects of bee bread alone.

For these reasons the authors did not present the two genes as diagnostic markers of nutritional status. They called first for proteomic analyses that keep independent replicates throughout, and for validation across colonies, ages, behavioral groups, and tissues, especially the hypopharyngeal glands and fat body. As a first exploratory map in the effort to read invisible nutritional responses through molecules, the study sets out concretely what needs to be checked next.

---

## References

- Frunze, O., Kim, H., Lee, J.-H., Woo, S. O., & Kwon, H.-W. (2026). Molecular Responses of Honey Bees to Contrasting Sugar and Beebread Diets: Exploratory Proteomics and Targeted Gene Expression Analysis. *Agriculture*, 16(22), 2526. https://doi.org/10.3390/agriculture16222526
- Frunze, O., Kim, H., Lee, J.-H., Woo, S.-O., Han, S.-M., & Kwon, H.-W. (2026). A Conserved Proteomic Module for Diet Evaluation in Honey Bees. *Journal of Apiculture*, 41(2), 131–144. https://doi.org/10.17519/apiculture.2026.06.41.2.131
