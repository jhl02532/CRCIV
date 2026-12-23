# A Royal Jelly Factory Shaken by Temperature: Temperature Stress in the Honey Bee Hypopharyngeal Gland, Seen Through the Transcriptome

The future of a honey bee colony depends on what its larvae eat. Royal jelly, the main larval food, is made by two glands in the heads of young workers, the nurse bees. One of them is the **hypopharyngeal gland**. It is most developed in young workers 6–13 days after emergence and degenerates once a worker starts foraging.

Climate change can affect the work of such glands too. Sudden rises and falls in temperature, "temperature stress," change the expression of genes involved in protein synthesis and metabolic regulation in insects. That these changes go together with impaired gland function has been confirmed in the mandibular gland, the other gland that makes royal jelly, but not yet in the hypopharyngeal gland.

This study used RNA sequencing to compare the hypopharyngeal gland transcriptomes of nurse bees reared at different ambient temperatures. The expression of 1,465 genes differed with temperature, and the genes found only between the low and high temperatures shifted toward lowering a protein-processing pathway and raising extracellular matrix–receptor interaction and fatty acid metabolism pathways.

> **Maigoro, A. Y., Lee, J. H., Yun, Y., Lee, S., & Kwon, H. W. (2025).** In the battle of survival: transcriptome analysis of hypopharyngeal gland of the *Apis mellifera* under temperature-stress. *BMC Genomics*, 26, 151. https://doi.org/10.1186/s12864-025-11322-5

---

## Background

Honey bee development is influenced by abiotic factors such as ambient temperature. Climate change is considered one of the possible contributors to pollinator decline, and interest is growing in its effects on honey bee mortality and on social behaviors such as nursing and foraging.

The hypopharyngeal gland is a paired gland of small oval acini connected to secretory ducts. In young nurse bees it produces the major royal jelly proteins (MRJPs), and in foragers it produces carbohydrate-metabolizing enzymes such as α-glucosidase. The gland is vulnerable to stresses such as mite infestation and heat, which can shrink it and cause it to degenerate. Summer foragers exposed to extreme heat show less hypopharyngeal gland activity than nurses not exposed to the same stress.

A stressed body increases protective substances to keep its proteins from damage. The best known are **heat shock proteins (HSP70, HSP90 and others)**, molecular chaperones that help proteins fold. The gustatory receptor **GR10**, like hypopharyngeal gland size, is known to be related to nursing behavior, so its expression under temperature stress may indicate how the gland performs in nursing. Yet little research had addressed the relationship between climate change and the genetic functions of the hypopharyngeal gland.

**Research question**: Which genes and pathways change in the hypopharyngeal glands of nurse bees reared at low, regular and high temperatures? What clues do these changes give about royal jelly production and nutritional function?

---

## Experimental Design: 23, 26 and 29 °C

The experiment was carried out in June 2019 with western honey bees (*Apis mellifera*) in a temperature-controlled space at the Incheon National University apiary. The ambient temperature of the space was regulated at the monthly average temperature ± 3 °C, and temperature, humidity and CO<sub>2</sub> sensors were installed inside and around the colonies.

Bees were reared from egg to adult in an incubator at 33 ± 1 °C and 55% humidity, surrounded by one of three ambient temperatures: **low (23 °C), regular (26 °C) and high (29 °C)**. Thirty newly emerged workers at a time were transferred to wooden frame cages and fed 50% sugar solution and pollen rice cake to examine survival. Hypopharyngeal gland acinus size was measured in three repeated experiments, in June, July and September 2019.

For each condition, the hypopharyngeal glands of three nurse bees were dissected for RNA extraction, sequenced on an Illumina NovaSeq 6000 and mapped to the western honey bee reference genome (Amel_HAv3.1). Differentially expressed genes (DEGs) were identified by pairwise comparisons of the three conditions (low vs high, regular vs high, regular vs low). Gene Ontology (GO) and KEGG pathway analyses and a protein–protein interaction (PPI) network analysis followed.

Finally, to increase the temperature stress, the expression of four marker genes (*HSP70*, *HSP90*, *SOD1* and *GR10*) was checked by quantitative PCR in the hypopharyngeal glands of bees reared at **25 °C and 35 °C**. A sample not exposed to temperature stress served as the control.

---

## Key Findings

### 1. Survival was highest at the regular temperature

Survival was high at the regular temperature (26 °C) and significantly lower at the low and high temperatures. Acinus development also differed with temperature, and the authors concluded that both low and high temperatures affect honey bee development and survival.

### 2. 1,465 differentially expressed genes

Of the 12,332 genes registered in the genome, 10,612 were analyzed, yielding **1,465** DEGs in total (Figure 1). In the regular vs low comparison, down-regulated genes (614) outnumbered up-regulated ones (308), and in the regular vs high comparison down-regulated genes (128) also outnumbered up-regulated ones (91). In contrast, the low vs high comparison had more up-regulated (655) than down-regulated (290) genes. Eight genes were shared by all three comparisons, and 415 (28.3%) appeared only in the low vs high comparison.

<figure>
<img src="assets/img/blog/review_2025_HypopharyngealGlandTranscriptome/fig1.jpg" alt="Three volcano plots of the temperature comparisons and a Venn diagram of differentially expressed genes shared between comparisons">
<figcaption><strong>Figure 1.</strong> Differentially expressed genes between temperature conditions. Volcano plots for (A) low vs high temperature, (B) regular vs high temperature and (C) regular vs low temperature. Green dots meet the log<sub>2</sub> fold change criterion, blue dots the p-value criterion and pink (red) dots both; positive log<sub>2</sub> fold change indicates up-regulation and negative down-regulation. (D) Venn diagram of genes shared between comparisons (fold change > 1, p < 0.05), with the numbers of up- and down-regulated genes in each comparison. Source: Maigoro et al. (2025), <em>BMC Genomics</em> 26, 151, Fig. 1. CC BY-NC-ND 4.0 (unmodified, resized only).</figcaption>
</figure>

The authors classified the DEGs into 14 functional categories based on the literature. In the low vs high comparison, neuron-, MRJP- and gustatory receptor-related genes were down-regulated, while honey-, zinc finger protein- and immune-related genes were up-regulated. In the regular vs high comparison, stress-, HSP- and gustatory receptor-related genes were down-regulated. The authors read the reduced MRJP expression as an effect of temperature stress on royal jelly production, and noted that ribosomal protein genes, the machinery of protein synthesis, showed exactly the same expression pattern as the MRJPs in all three conditions.

### 3. Eight shared genes and heat shock protein hubs

The eight genes shared by all three comparisons included the antimicrobial peptide apidermin 1 (*APD-1*), a cytochrome P450 4aa1-like gene, an excitatory amino acid transporter and the odorant binding protein *OBP18*. All eight were up-regulated in the low vs high comparison, and *LOC113218757* was up-regulated in all three comparisons. The authors proposed cytochrome P450, which acts in detoxification, as a candidate indicator of temperature stress.

Genes found in at least two comparisons were enriched in GO terms such as mitochondrial translation, translation elongation factor activity and lipid transporter activity, and KEGG analysis yielded six pathways, including the longevity regulating pathway and protein processing in the endoplasmic reticulum. Of the 10 hub genes identified in the PPI network (450 nodes, 489 edges), five belonged to the **heat shock protein family** (*HSC70-4*, *HSC70-5*, *HSP90* and others).

### 4. Between low and high temperatures: protein processing down, extracellular matrix pathways up

The authors separately analyzed the 415 genes found only in the low vs high comparison: 286 were up-regulated and 129 down-regulated (Figure 2). Down-regulated genes were enriched in biological processes such as protein folding, peptide metabolism and protein processing and in the endoplasmic reticulum and signal peptidase complex, and in KEGG they converged on **protein processing in the endoplasmic reticulum**. Up-regulated genes were enriched in cell adhesion and neurogenesis, and in KEGG **extracellular matrix (ECM)–receptor interaction** was the most significant pathway, followed by fatty acid metabolism and glycine, serine and threonine metabolism.

<figure>
<img src="assets/img/blog/review_2025_HypopharyngealGlandTranscriptome/fig2.jpg" alt="Pie chart of up- and down-regulated genes found only in the low vs high comparison, KEGG pathway bar chart, and GO term bubble charts for down- and up-regulated genes">
<figcaption><strong>Figure 2.</strong> Functional analysis of genes found exclusively in the low vs high temperature comparison. (A) Numbers of up-regulated (286) and down-regulated (129) genes. (B) KEGG pathway analysis: blue, pathways enriched among down-regulated genes; brown, pathways enriched among up-regulated genes. GO terms (BP, biological process; CC, cellular component; MF, molecular function) for (C) down-regulated and (D) up-regulated genes. Significance was based on enrichment values and p-values. Source: Maigoro et al. (2025), <em>BMC Genomics</em> 26, 151, Fig. 8. CC BY-NC-ND 4.0 (unmodified, resized only).</figcaption>
</figure>

The authors interpreted the changes in down-regulated genes as possibly reflecting reduced protein production in the endoplasmic reticulum, and thus reduced royal jelly production by the gland. Because the up-regulated ECM–receptor pathway included integrin-family genes, they suggested that integrins may be important receptors in the gland's response to temperature stress.

### 5. Quantitative PCR check of marker genes

In quantitative PCR on bees reared at 25 °C and 35 °C, *HSP70* showed no significant difference with temperature. *HSP90* and *SOD1* responded, but not significantly. In contrast, **GR10** differed significantly between 25 °C and 35 °C, responding most clearly to temperature of the four genes.

---

## Significance

By comparing hypopharyngeal gland transcriptomes under temperature stress, this study showed that temperature conditions only 6 °C apart significantly alter the expression of the gland's nutrition and stress marker genes. The authors concluded that temperature stress lowers protein synthesis while increasing cell proliferation, adhesion, migration and metabolism. Heat shock proteins emerged as hub genes, and cytochrome P450 and GR10 were proposed as candidate indicators of temperature stress and of gland function, respectively.

GR10 in particular showed low expression in the low vs high condition in RNA sequencing and responded most strongly to temperature in quantitative PCR. The authors suggested that silencing *GR10* in the hypopharyngeal gland could help reveal its role in nutritional performance and survival.

The authors also stated the limitations. The results are at the transcriptome level, and proteomic and metabolomic analyses, as well as physiological assessment to validate the function of the DEGs, are still needed. RNA sequencing used three bees per condition over a relatively narrow range of 23–29 °C, and the authors stressed that experiments over a broader temperature range would allow more definitive conclusions. The transcriptome data are publicly available in NCBI SRA (PRJNA1150281).

As the climate changes, honey bees are tested not only in finding food but also in feeding their larvae. This study offers a starting point for looking at how that test plays out as gene changes inside the small gland that makes royal jelly.

---

## References

- Maigoro, A. Y., Lee, J. H., Yun, Y., Lee, S., & Kwon, H. W. (2025). In the battle of survival: transcriptome analysis of hypopharyngeal gland of the *Apis mellifera* under temperature-stress. *BMC Genomics*, 26, 151. https://doi.org/10.1186/s12864-025-11322-5
- Feng, M., Fang, Y., & Li, J. (2009). Proteomic analysis of honeybee worker (*Apis mellifera*) hypopharyngeal gland development. *BMC Genomics*, 10, 645. https://doi.org/10.1186/1471-2164-10-645
- Paerhati, Y., Ishiguro, S., Ueda-Matsuo, R., Yang, P., Yamashita, T., Ito, K., et al. (2015). Expression of AmGR10 of the gustatory receptor family in honey bee is correlated with nursing behavior. *PLOS ONE*, 10(11), e0142917. https://doi.org/10.1371/journal.pone.0142917
- Shih, S. R., Bach, D. M., Rondeau, N. C., Sam, J., Lovinger, N. L., Lopatkin, A. J., & Snow, J. W. (2021). Honey bee sHSP are responsive to diverse proteostatic stresses and potentially promising biomarkers of honey bee stress. *Scientific Reports*, 11, 22087. https://doi.org/10.1038/s41598-021-01547-1
