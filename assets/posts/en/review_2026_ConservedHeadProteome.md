# The Same Path Whatever They Eat: A Conserved Module in the Head Proteome of Young Worker Bees

Beekeepers put pollen substitutes and sugar syrup into their hives whenever flowers are scarce. As climate change unsettles flowering times and floral resources, these artificial feeds are becoming more important. Yet there is no good yardstick for judging whether a given feed actually suits the bees' bodies. Colony condition is still assessed mostly by eye.

To build such a yardstick, we first need to know what a normal state looks like. Honey bees mature rapidly in the first days after emergence. The hypopharyngeal glands in the head grow and prepare to make royal jelly proteins, while the structures and storage proteins of the pupal stage are wound down. If these changes differed greatly from diet to diet, they would be hard to use as a reference for evaluating feeds; if they appeared consistently on any diet, they could themselves serve as a baseline.

This paper analyzed the head proteomes of young workers fed three compositionally different diets and identified a set of protein changes that appear together regardless of diet: a **conserved proteomic module**.

> **Frunze, O., Kim, H., Lee, J.-H., Woo, S. O., Han, S. M., & Kwon, H. W. (2026).** A Conserved Proteomic Module for Diet Evaluation in Honey Bees. *Journal of Apiculture*, 41(2), 131–144. https://doi.org/10.17519/apiculture.2026.06.41.2.131

---

## Background

Diet is one of the most basic regulators of physiology, but some molecular responses to dietary variation appear similarly regardless of nutrient type or species. In yeast, fruit flies, nematodes, mice and humans, energy metabolism, antioxidant defense and nutrient-sensing pathways have been reported to respond in common. The authors suggested that such conserved responses may help maintain physiological function when nutritional conditions fluctuate.

In honey bees, some studies have linked diet to the proteome. A representative example reported that plant-based and cyanobacteria protein diets produce comparable proteome expression patterns and equivalent levels of vitellogenin and stress-response proteins (Ricigliano et al., 2021). Major royal jelly proteins (MRJPs), made in the hypopharyngeal glands, respond to the lipid and sterol content of the diet, which makes the head proteome a good target for studying dietary effects. But how the **nutritional responses shared across diets** are organized at the proteome level has remained incompletely characterized.

**Research question**: In the day-5 head proteome of workers fed three compositionally different but freely available diets, are there protein changes that appear together regardless of diet? If so, what functions do they group into?

---

## Experimental Design: Three Diets and Five Days in Cages

The experiment used three western honey bee (*Apis mellifera ligustica*) colonies at the Incheon National University apiary in 2024. Capped brood combs were placed in an incubator (34.5 ± 2 °C, 60 ± 5% relative humidity), and workers emerging within a 12-hour window were defined as day 0. Some were frozen immediately after emergence as the **day-0 control**; the rest were placed in cages of 25 bees and kept for 5 days under the same conditions. Water was always available, and each cage received one of three diets.

- **S (carbohydrate)**: 30% sucrose solution placed in empty comb cells
- **B (protein)**: comb with natural bee bread in about one quarter of the cells
- **BS (mixed)**: comb with bee bread plus 30% sucrose solution

All diets were provided ad libitum so that the bees could regulate their own intake, and intake was not standardized between groups. After 5 days, three heads were taken from each of three independent cages per diet, and the nine heads were combined into **one pooled sample** per diet.

---

## Analysis: Reading Over Two Thousand Proteins at Once

Head proteins were digested with trypsin and analyzed by nano liquid chromatography with a high-resolution mass spectrometer (Q Exactive HF-X). Spectra were searched against the *Apis mellifera* UniProt database in Proteome Discoverer 3.1, and peptide and protein identifications were filtered at a 1% false discovery rate.

Protein abundance in each diet group was expressed as a fold change (log2 FC) relative to the day-0 control. Proteins detected in only one group, or changing less than twofold (log2 FC between −1 and 1), were excluded. The remaining proteins were annotated with KEGG pathways and Gene Ontology (GO) terms, and protein interaction networks were built with STRING 12.0. Proteins lacking functional information were assigned putative functions from conserved domains using sequence-based tools such as InterProScan.

---

## Key Findings

### 1. 2,371 proteins were detected on all three diets

The datasets contained 2,454 proteins for S, 2,424 for B and 2,420 for BS, of which **2,371** were shared by all three groups. Proteins that changed in common regardless of diet comprised 69 upregulated and 316 downregulated proteins, so decreases far outnumbered increases. These proteins mapped to 59 KEGG pathways, and the Metabolism category had the largest share in both the upregulated and downregulated sets (61.9% and 41.4%, respectively).

### 2. Strongly upregulated proteins were similar across diets

The authors focused on proteins changing more than eightfold (|log2 FC| > 3). The magnitude of change of the 20 strongly upregulated proteins did not differ significantly among the three diets. In contrast, the 27 strongly downregulated proteins differed significantly between S and B (p < 0.05). The same pattern held at the level of individual proteins: a selected set of 23 upregulated proteins kept almost the same rank order on all three diets, whereas the rankings of 31 downregulated proteins shifted more from diet to diet. Figure 3 of the original paper, showing the trajectory of each protein across the three diets, can be viewed in the [original article](https://doi.org/10.17519/apiculture.2026.06.41.2.131).

### 3. What increased: royal jelly proteins, sugar-processing enzymes and antimicrobial proteins

At the center of the strongly upregulated proteins were **seven MRJPs** (MRJP1, 2, 4, 5, 6, 7 and 9). The authors interpreted the rise of MRJP1, 2, 4 and 5, which make up most royal jelly protein, and of MRJP7, which shows a similar age pattern, as preparation for nursing. The high level of MRJP6 at day 5 was unexpected, because MRJP6 is normally low in nurses and high in foragers (Dobritzsch et al., 2019), and the authors cautioned that the rise of MRJP9 should be interpreted carefully because the whole-head analysis cannot resolve its tissue of origin. MRJP3 and MRJP8 were not detected.

Also increased on all three diets were sugar-processing enzymes such as alpha-amylase, alpha-glucosidase and glucose oxidase; pyridoxine 5′-phosphate oxidase, which produces the active form of vitamin B6; the antimicrobial peptide defensin1; and the odorant-binding proteins Obp3 and Obp20. The authors read this as a sign that newly emerged workers prepare for nursing, antimicrobial defense and odor sensing together, regardless of diet.

### 4. What decreased: winding down the pupal program

Among the downregulated proteins, cuticular proteins, the storage protein hexamerin 70a and chitinase stood out. The authors interpreted this as the termination of pupal structural and storage programs. Because this set varied more across diets, they classified it as a **developmental change** rather than a conserved nutritional response, consistent with a proteome-level ontogeny in which suppression of storage protein synthesis accompanies upregulation of task-related proteins (Chan et al., 2011).

### 5. Four interlocking functional domains

When the 47 strongly regulated proteins were analyzed as an interaction network, 18 of them formed 10 clusters, and the largest cluster was associated with arginine and proline metabolism and polyamine metabolism. On this basis, the authors organized the conserved module into four domains: (1) amino acid and protein metabolism through the arginine/proline and polyamine pathways; (2) translational control, consisting of downregulated tRNA splicing machinery and upregulated RNA-binding proteins; (3) defense readiness through Toll/Imd signaling and responses to bacteria and fungi; and (4) metabolic homeostasis involving vitamin B6-dependent cofactors and central carbon metabolism. The network linking these four domains is shown in Figure 4 of the original paper.

---

## Significance

This study identified, in the head proteomes of workers fed three compositionally different diets, a set of changes that appear together regardless of diet. In particular, the increase of 23 proteins, including MRJPs, sugar-processing enzymes and immune-related proteins, was similar in both magnitude and rank order across the three diets. The authors proposed the day-5 head proteome as a **candidate reference stage** and these proteins as **candidate markers** for assessing dietary effects and physiological state. If this module, maintained on adequate diets, is disrupted, that may signal nutritional imbalance.

The authors were also clear about the limitations. Because diets were given ad libitum and intake was not standardized, the results should be read as **shared physiological adjustments** under different nutritional contexts rather than as effects of specific diet components. The proteome was analyzed as one pooled sample per diet, without independent biological replicates, so the study focused on finding shared responses rather than on statistical comparison between treatments. With a single time point (day 5), it is unknown whether this signature persists into the nurse and forager stages, and cage experiments do not capture the complexity of colony and field environments. The tissue origin and roles of individual MRJP isoforms still need to be confirmed by tissue-specific analysis, qPCR and immunodetection.

The mass spectrometry data are available in PRIDE (PXD076284) and the analysis datasets on Zenodo. Setting molecular standards for evaluating pollen substitutes has only just begun, and this study offers a first version of the protein list that could serve as that baseline.

---

## References

- Frunze, O., Kim, H., Lee, J.-H., Woo, S. O., Han, S. M., & Kwon, H. W. (2026). A Conserved Proteomic Module for Diet Evaluation in Honey Bees. *Journal of Apiculture*, 41(2), 131–144. https://doi.org/10.17519/apiculture.2026.06.41.2.131
- Ricigliano, V. A., Dong, C., Richardson, L. T., Donnarumma, F., Williams, S. T., Solouki, T., & Murray, K. K. (2021). Honey Bee Proteome Responses to Plant and Cyanobacteria (blue-green algae) Diets. *ACS Food Science & Technology*, 1(1), 17–26. https://doi.org/10.1021/acsfoodscitech.0c00001
- Dobritzsch, D., Aumer, D., Fuszard, M., Erler, S., & Buttstedt, A. (2019). The rise and fall of major royal jelly proteins during a honeybee (*Apis mellifera*) workers' life. *Ecology and Evolution*, 9(15), 8771–8782. https://doi.org/10.1002/ece3.5429
- Chan, Q. W. T., Mutti, N. S., Foster, L. J., Kocher, S. D., Amdam, G. V., & Wolschin, F. (2011). The Worker Honeybee Fat Body Proteome Is Extensively Remodeled Preceding a Major Life-History Transition. *PLoS ONE*, 6(9), e24794. https://doi.org/10.1371/journal.pone.0024794
