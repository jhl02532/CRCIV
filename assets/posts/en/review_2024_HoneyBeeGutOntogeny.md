# From Larva to Forager: How the Gut Bacteria of Summer Honey Bees Change as They Grow

The gut of a single adult worker bee can hold as many as a billion (10⁹) bacterial cells. These bacteria help digest food, defend against pathogens, and are involved in the bee's behavior, immunity and development. In adults, eight main phylotypes make up as much as 95% of the gut bacteria, so the community is simple in composition.

But a honey bee does not live with the same gut all its life. It grows as a larva, passes through the pupal stage and becomes an adult, and even as an adult it first cares for the brood and later becomes a forager that collects food outside. What it eats, which nestmates it meets and where it spends its time all change from stage to stage, so the bacteria in its gut are bound to change too. And when the bacterial makeup changes, so do the stimuli its immune system encounters.

This paper surveyed the gut bacterial communities of western honey bees (*Apis mellifera*) at four developmental stages in summer, and used computational (in silico) analysis to predict the potential for producing endotoxin (lipopolysaccharide, LPS), which is made by Gram-negative bacteria, to compare the "immunogenic potential" of each stage.

> **Maigoro, A. Y., Lee, J.-H., Kim, H., Frunze, O., & Kwon, H.-W. (2024).** Gut Microbiota of *Apis mellifera* at Selected Ontogenetic Stages and Their Immunogenic Potential during Summer. *Pathogens*, 13, 122. https://doi.org/10.3390/pathogens13020122

---

## Background

In recent decades, colony collapse disorder (CCD), in which honey bee colonies suddenly vanish, has been reported in several seasons, including summer. Pesticides, climate change, pathogen infection and overuse of antibiotics are named as causes, and these factors also affect the gut bacteria that are closely tied to the bees. Earlier studies showed that the gut bacteria of workers change with developmental stage, but they were largely limited to adult workers.

From the standpoint of immunity, the makeup of the gut bacteria matters. Insects depend entirely on innate immunity, and LPS, a component of the Gram-negative bacterial membrane, is a strong immune stimulant that activates hemocytes. The enzymes that complete lipid A, the core part of LPS, in the final step are LpxL and LpxM. So knowing which Gram-negative bacteria are present, and how many, at each stage gives an estimate of how strongly the bee's immune system might be stimulated at that stage.

**Research question**: How do the gut bacterial communities of fifth-stage larvae, freshly emerged bees, nurse bees and foragers of the western honey bee differ in summer, and what is the predicted LPS-endotoxin production potential at each stage?

---

## Study Design: Four Developmental Stages at One Apiary in Midsummer

Samples were collected in June 2023 from three strong, healthy colonies at the Incheon National University apiary in a coastal area of Korea.

- **Fifth-stage larvae**: a section of comb containing larvae was cut out and carried to the laboratory at 33 °C (without contact with nurse bees)
- **Freshly emerged bees**: frames with pupae were kept in an incubator at 33 °C and 55% humidity, and bees that emerged within 24 hours were collected
- **Nurse bees**: bees engaged in nursing near the larvae inside the colony
- **Foragers**: bees entering the hive entrance with pollen on their legs

Nurse bees and foragers were collected on the same day so that they could be compared under the same conditions. For adults, the body surface was sterilized and the whole gut from esophagus to rectum was dissected; for larvae, the whole larva was used without separating the gut. Each replicate used three individuals.

---

## Methods: Counting Bacteria with the 16S Gene, Predicting Endotoxin from Enzymes

### 1. Gut bacterial community analysis

The V3–V4 region of the bacterial 16S rRNA gene was amplified from gut DNA, sequenced on an Illumina MiSeq, processed with QIIME2 and DADA2, and classified against the SILVA 138.1 database. Diversity was compared with the Shannon index (Kruskal–Wallis test), principal coordinate analysis (PCoA) based on weighted UniFrac distances, and PERMANOVA. The beta-diversity comparison followed the method of the lab's earlier microbiome study of malaria vector mosquitoes (Lee et al., 2023). Eleven samples went into the final analysis: two for fifth-stage larvae and three for each of the other stages.

### 2. Predicting endotoxin production potential

The detected bacteria were divided into Gram-positive and Gram-negative at the genus level, and those not classified to genus were put under "others." Then, for each Gram-negative genus, the presence of the final-step LPS enzymes LpxL and LpxM was checked in UniProt, and the proportion of endotoxin-producing bacteria was calculated for each stage. These values are estimates from bacterial composition, not measurements of actual LPS.

---

## Key Findings

### 1. Younger bees and workers had different bacterial communities

The Shannon diversity index differed between the younger groups (fifth-stage larvae, freshly emerged bees) and the workers (nurse bees, foragers). In pairwise comparisons, the difference between freshly emerged bees and nurse bees or foragers had p = 0.04, and q = 0.12 after multiple-testing correction. Fifth-stage larvae versus the worker groups had p = 0.08, and nurse bees versus foragers p = 0.82. Species richness was 20 for fifth-stage larvae, 34 for freshly emerged bees, 36 for nurse bees and 29 for foragers. In the PCoA, samples from nurse bees and foragers clustered together, while samples from the younger groups lay apart from them.

### 2. Bacteria that stay throughout, and bacteria found at only one stage

At the phylum level, Proteobacteria and Firmicutes predominated at all four stages, and Cyanobacteria were abundant in fifth-stage larvae and freshly emerged bees. At the genus level, *Lactobacillus* and *Gilliamella* appeared at all four stages (Figure 1). *Lactobacillus*, *Gilliamella* and *Frischella* predominated in nurse bees and foragers; *Frischella* and *Tyzzerella* in fifth-stage larvae; and *Gilliamella* in freshly emerged bees.

<figure>
<img src="assets/img/blog/review_2024_HoneyBeeGutOntogeny/fig1.jpg" alt="Stacked bar chart of genus-level relative abundance of gut bacteria in fifth-stage larvae, freshly emerged bees, nurse bees and foragers">
<figcaption><strong>Figure 1.</strong> Gut bacterial composition (genus level) at four developmental stages (fifth-stage larva, freshly emerged bee, nurse bee, forager bee). Genera with relative abundance above 1% were rescaled to 100%, and those below 1% were grouped as ETC. Source: Maigoro et al. (2024), <em>Pathogens</em> 13, 122, Fig. 5. CC BY 4.0.</figcaption>
</figure>

Fifth-stage larvae carried four genera not seen at other stages: *Tyzzerella*, *Fructobacillus*, *Escherichia-Shigella* and *Bombella*. The authors suggested that the larval gut, which is not continuous from front to back before pupation, may be one reason for the community differing from that of adults. Conversely, *Bifidobacterium* appeared only in workers, at about 2% in both nurse bees and foragers. Rhizobiaceae was also detected only in nurse bees and foragers.

From nurse bees to foragers, *Lactobacillus* fell from 59% to 41% and *Gilliamella* rose from 19% to 23%. The authors noted that this matches earlier reports that *Gilliamella* increases with age.

### 3. Endotoxin production potential was highest in fifth-stage larvae and foragers

Gram-negative bacteria made up a high share in fifth-stage larvae (58%) and foragers (54%), while Gram-positive bacteria dominated in nurse bees (61%; Gram-negative 36%). Freshly emerged bees had 43% Gram-negative bacteria, but a large share of "others" not classified to genus. The endotoxin production potential calculated from the presence of LpxL and LpxM was higher in fifth-stage larvae and foragers than in the other two stages (Figure 2). *Escherichia-Shigella*, the genus that includes *E. coli*, the model organism of LPS research, was found only in fifth-stage larvae.

<figure>
<img src="assets/img/blog/review_2024_HoneyBeeGutOntogeny/fig2.jpg" alt="Diagram of lipid A synthesis, Gram-positive and Gram-negative proportions by stage, predicted endotoxin production potential, and list of endotoxin-producing bacteria">
<figcaption><strong>Figure 2.</strong> Predicted endotoxin production potential by developmental stage. (A) Schematic of LpxL and LpxM, the final-step enzymes that produce lipid A endotoxin, the inner part of LPS. (B) Gram-positive and Gram-negative composition of the gut bacteria at the four stages. (C) Predicted distribution of LPS end products calculated at the genus level and their relative abundance at each stage. (D) List of LPS-endotoxin-producing bacteria and their production rates at each stage. The red box marks <em>Escherichia-Shigella</em>, the genus of <em>E. coli</em>, used as a model for LPS activity. Source: Maigoro et al. (2024), <em>Pathogens</em> 13, 122, Fig. 7. CC BY 4.0.</figcaption>
</figure>

---

## Significance

This study extended surveys of honey bee gut bacteria, which had focused on adult workers, to fifth-stage larvae, and compared the bacterial communities of four developmental stages side by side at one apiary in summer. Because *Lactobacillus* and *Gilliamella* persisted at every stage from larva to forager, the authors considered these two genera evolutionarily important for honey bee development. By applying a method that predicts endotoxin production potential from bacterial composition to honey bees, they also put forward the hypothesis that the immune stimulation bees receive may differ from stage to stage.

The authors also offered a practical suggestion. Because nurse bees showed the lowest immunogenic potential among workers, and given the role nurse bees play in colony survival, beekeepers should pay more attention to them. They added that *Lactobacillus*, conserved across all stages, reaffirms its potential as a probiotic or fecal microbiota transplantation agent for restoring microbial balance.

The limitations are clear. Sample sizes were small, with only two samples for fifth-stage larvae, and the endotoxin potential is an in silico prediction rather than a measurement. The authors recommended experimental measurement of LPS levels by developmental stage across honey bee species and seasons, and called for clarifying, stage by stage, the role of *Gilliamella* against the opportunistic pathogen *Serratia marcescens* and viruses. The sequence data are publicly available at NCBI BioProject (PRJNA1068260).

A honey bee's gut changes tenants as the bee grows. Knowing who stays and who leaves is a starting point for asking how well bees at each stage can stand up to pathogens.

---

## References

- Maigoro, A. Y., Lee, J.-H., Kim, H., Frunze, O., & Kwon, H.-W. (2024). Gut Microbiota of *Apis mellifera* at Selected Ontogenetic Stages and Their Immunogenic Potential during Summer. *Pathogens*, 13, 122. https://doi.org/10.3390/pathogens13020122
- Lee, J. H., Kim, H.-W., Mustafa, B., Lee, H. I., & Kwon, H. W. (2023). The relationships between microbiome diversity and epidemiology in domestic species of malaria-mediated mosquitoes of Korea. *Scientific Reports*, 13, 9081. https://doi.org/10.1038/s41598-023-35641-3
- Martinson, V. G., Moy, J., & Moran, N. A. (2012). Establishment of Characteristic Gut Bacteria during Development of the Honeybee Worker. *Applied and Environmental Microbiology*, 78, 2830–2840. https://doi.org/10.1128/AEM.07810-11
- Copeland, D. C., Maes, P. W., Mott, B. M., & Anderson, K. E. (2022). Changes in gut microbiota and metabolism associated with phenotypic plasticity in the honey bee *Apis mellifera*. *Frontiers in Microbiology*, 13, 1059001. https://doi.org/10.3389/fmicb.2022.1059001
