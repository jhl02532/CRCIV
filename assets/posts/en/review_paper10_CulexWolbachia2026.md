# A Map Hidden in Wolbachia's Shadow: The Bacterial Communities That Set Jeju Apart from the Mainland in House Mosquitoes

On summer nights, the mosquitoes we most often meet near our homes belong to the *Culex pipiens* group. These mosquitoes carry West Nile virus, avian malaria and filarial worms, among others, and in Korea they are considered a secondary vector of Japanese encephalitis virus. Countless bacteria live inside them, and this bacterial community, the **microbiome**, can influence how well a mosquito transmits pathogens and even how long it lives.

The problem is that when we try to look at this community, one bacterium blocks the view. The endosymbiont ***Wolbachia***, passed from mother to offspring, makes up nearly half of the sequence data. When a single bacterium is this dominant, abundance-weighted analyses largely reflect how much *Wolbachia* there is, and regional differences among the other bacteria beneath it are easily buried.

This study is the first nationwide survey of the *Culex pipiens* complex microbiome in Korea. Once *Wolbachia*'s shadow was lifted, it revealed that **mosquitoes from Jeju Island and from the mainland carry distinct bacterial communities**. By contrast, the communities of two host forms with clearly different habits were barely distinguishable.

> **Lee, J.-H., Lee, H.-I., & Kwon, H.-W. (2026).** *Wolbachia* dominance and host-form-consistent geographic structuring of the *Culex pipiens* complex microbiome across the Republic of Korea. *Frontiers in Microbiology*, 17, 1984743. https://doi.org/10.3389/fmicb.2026.1984743

---

## Background

The mosquito microbiome influences development, immunity, behavior and vector competence. Among its members, *Wolbachia* has attracted attention as a control tool because it can suppress mosquito populations through cytoplasmic incompatibility or block arbovirus transmission. Large-scale releases of *Aedes aegypti* carrying the wMel strain have reduced dengue incidence and hospitalizations.

The *Culex pipiens* complex consists of taxa that look alike but differ in blood-host preference (birds vs. mammals), autogeny and diapause. In Korea, ***Cx. pipiens pallens* (cpp)** and ***Cx. pipiens* form *molestus* (cpm)** co-occur and cannot be separated by morphology, so molecular identification is required. Insecticide-resistance mutations are widespread in Korean populations, which has increased interest in biological control based on *Wolbachia* or the microbiome.

Yet Korean studies so far had either covered many mosquito species together or been limited to two areas. It was unknown how much of the apparent community structure reflects *Wolbachia* itself rather than differences in the other bacteria when one symbiont dominates the analysis, and whether the two host forms differ in their communities.

**Research question**: How dominant is *Wolbachia* in the Korean *Cx. pipiens* complex? Do the two host forms (cpm vs. cpp) differ in their bacterial communities? Does geographic structure emerge once *Wolbachia*'s effect is accounted for?

---

## Study Design: 22 Regions Nationwide, Two Weeks of Sampling

The samples were adult females collected between 1 and 15 August 2022 from 22 surveillance regions across Korea through the Regional Center for Vector Surveillance against Climate Change of the Korea Disease Control and Prevention Agency. The two host forms were distinguished by form-specific PCR of the *ace-2* gene, and specimens were pooled by region and form to create **29 pooled samples** (16 cpm, 13 cpp) from 23 collection points. Each pool contained 2–10 females. Both forms were collected in seven regions.

DNA was extracted from surface-sterilized mosquitoes, the V3–V4 region of the 16S rRNA gene was sequenced on an Illumina MiSeq, and processing with QIIME 2 and DADA2 yielded 3,902,558 reads.

---

## Analysis Strategy: Setting *Wolbachia* Aside and Looking Again

The researchers compared communities using **five distance metrics** of different character. Bray–Curtis and weighted UniFrac reflect abundance, whereas Jaccard and unweighted UniFrac consider only the presence or absence of bacteria. The fifth, the Aitchison distance, was computed on the log-ratio-transformed community remaining after *Wolbachia* was removed, the **resident community**. Log-ratios between the remaining bacteria are unaffected by removing *Wolbachia*, and the researchers also repeated the analysis with *Wolbachia* left in.

Pool size, *Wolbachia* abundance, and latitude and longitude were included as covariates. Because no negative controls were sequenced, the main analyses were repeated after removing genera on reagent-contaminant or vertebrate-associated lists (79 genera; 114 in an extended list).

---

## Key Findings

### 1. Nearly half of the community was *Wolbachia*

*Wolbachia* accounted for an average of **45.1%** of the bacterial community, ranging from 2.4% to 94.7% among pools (Figure 1). It was the most abundant genus in 18 of the 29 pools; in the remaining pools a single other bacterium dominated instead. This dominance directly governed the abundance-weighted analyses. The first axis of the Bray–Curtis principal coordinates analysis was almost perfectly correlated with *Wolbachia* abundance (rho = −0.99), and *Wolbachia* abundance explained 43.4% of the variation in weighted UniFrac.

<figure>
<img src="assets/img/blog/review_paper10_CulexWolbachia2026/fig1.jpg" alt="Stacked bar chart of genus-level bacterial composition in 29 Culex pipiens complex pools, ordered by Wolbachia abundance">
<figcaption><strong>Figure 1.</strong> Genus-level community composition of the 29 pooled samples. Bars show the relative abundance (%) of reads in each pool, ordered by decreasing <em>Wolbachia</em> relative abundance. The 12 most abundant genus-level lineages are shown (lineages unclassified at genus level are labeled by family) and all remaining taxa are pooled as “Other.” Sample labels are colored by host form (blue, cpm; red, cpp). Source: Lee et al. (2026), <em>Front. Microbiol.</em> 17, 1984743, Fig. 2. CC BY 4.0.</figcaption>
</figure>

### 2. *Wolbachia* did not crowd out the other bacteria

In the raw data, Shannon diversity was lower when *Wolbachia* was more abundant (r = −0.60), but observed ASV counts were essentially uncorrelated with it (r = −0.05). When diversity was recalculated without *Wolbachia*, the correlation for genus-level Shannon diversity reversed from r = −0.52 to **+0.40**. *Wolbachia* lowered the evenness of the community without reducing the variety of the other bacteria.

### 3. Mosquitoes from Jeju and from the mainland carry different bacteria

Because most regions were represented by a single sample, region-level tests lacked power. Grouping the samples into two zones, Jeju and the mainland, revealed the structure. The two zones separated clearly in the Aitchison distance of the resident community (R² = 0.093, p = 0.001; Figure 2), and the result was identical with *Wolbachia* left in. After correction for multiple testing, unweighted UniFrac, Jaccard and Aitchison distances remained significant.

<figure>
<img src="assets/img/blog/review_paper10_CulexWolbachia2026/fig2.jpg" alt="Principal coordinates plot of the resident community with Wolbachia removed, in which Jeju and mainland pools form separate groups">
<figcaption><strong>Figure 2.</strong> Principal coordinates analysis of the Aitchison distance of the CLR-transformed resident community (29 pools × 953 genera, <em>Wolbachia</em> removed). Each point is one pool. (A) Pools colored by zone (Jeju, n = 11; mainland, n = 18): PERMANOVA R² = 0.093, p = 0.001. (B) Pools colored by province (nine provinces): the province term was significant overall (p = 0.012) but was no longer detectable among mainland samples alone (p = 0.624), indicating that it is not independent of the island–mainland contrast. Source: Lee et al. (2026), <em>Front. Microbiol.</em> 17, 1984743, Fig. 6. CC BY 4.0.</figcaption>
</figure>

In the abundance-weighted metrics, *Wolbachia* was in fact masking the geographic signal. With *Wolbachia* abundance as a covariate, the zone effect in weighted UniFrac strengthened from p = 0.039 to 0.006. The contrast appeared within each host form and held after adjustment for pool size, in urban sites alone, and after removal of the 114 genera. Jeju communities were more even than mainland communities (Pielou's evenness 0.420 vs. 0.297) but had lower phylogenetic diversity (Faith's PD 31.5 vs. 52.0).

Within the mainland, by contrast, provincial differences were not detected for most metrics. Geographic structure was therefore demonstrated only between Jeju and the mainland.

### 4. Two forms with different habits, similar bacterial communities

*Cx. pipiens* form *molestus* and *Cx. pipiens pallens* differ in blood hosts, reproduction and diapause, yet their microbiomes were similar. Alpha diversity and *Wolbachia* abundance did not differ by form, and four of the five metrics showed no difference. Only unweighted UniFrac showed a nominal difference (p = 0.012), which was not significant after correction. The researchers interpret any difference between the forms as, at most, a modest difference in which bacterial lineages are present.

### 5. Results left without interpretation

Twenty-two genera were less abundant on Jeju, but 16 of them were on the lists of doubtful origin, so the researchers did not interpret them biologically. For the same reason, the 13 genera detected in all 29 pools (including *Acinetobacter* and *Pseudomonas*) were not called a core microbiome.

---

## Significance

The first lesson is methodological. In vectors whose sequence data are dominated by a single symbiont, abundance-weighted analyses can obscure geographic structure, and log-ratio, presence/absence and covariate-adjusted analyses used together can recover it.

Second, the study establishes a mid-summer reference point for the *Cx. pipiens* complex microbiome in Korea. For vector control, the researchers distinguish two approaches. wMel-style virus blocking uses a foreign strain, whereas Korean *Cx. pipiens* already carries native *Wolbachia* (wPip), which makes it relevant to suppression based on incompatibility. Because these data resolve *Wolbachia* only to genus, strain typing must come first.

The researchers also state the limitations clearly. In 15 regions only one form was collected, so form and region are partly confounded, and without negative controls the form comparison and the status of low-abundance bacteria remain provisional. The Jeju–mainland contrast, however, does not depend on either. All samples were collected within two weeks in mid-summer, so whether the pattern holds in other seasons is untested. The explanation that differences in larval water sources on Jeju, which has no perennial streams, together with climate and vegetation, separate the communities also remains a hypothesis, because no environmental measurements were made at the collection sites.

This paper extends the lab's surveillance-based nationwide microbiome studies, following those of malaria vector mosquitoes (2023) and of *Cx. tritaeniorhynchus* and *Cx. orientalis* (2024), to the *Cx. pipiens* complex. The sequence data (NCBI BioProject PRJNA1479552) and analysis code are publicly available.

---

## References

- Lee, J.-H., Lee, H.-I., & Kwon, H.-W. (2026). *Wolbachia* dominance and host-form-consistent geographic structuring of the *Culex pipiens* complex microbiome across the Republic of Korea. *Frontiers in Microbiology*, 17, 1984743. https://doi.org/10.3389/fmicb.2026.1984743
- Lee, J. H., Kim, H.-W., Mustafa, B., Lee, H. I., & Kwon, H. W. (2023). The relationships between microbiome diversity and epidemiology in domestic species of malaria-mediated mosquitoes of Korea. *Scientific Reports*, 13, 9081. https://doi.org/10.1038/s41598-023-35641-3
- Lee, J.-H., Lee, H.-I., & Kwon, H.-W. (2024). Geographical characteristics of *Culex tritaeniorhynchus* and *Culex orientalis* microbiomes in Korea. *Insects*, 15, 201. https://doi.org/10.3390/insects15030201
- Utarini, A., et al. (2021). Efficacy of *Wolbachia*-infected mosquito deployments for the control of dengue. *New England Journal of Medicine*, 384, 2177–2186. https://doi.org/10.1056/NEJMoa2030243
- Schrieke, H., et al. (2022). The mosquito microbiome includes habitat-specific but rare symbionts. *Computational and Structural Biotechnology Journal*, 20, 410–420. https://doi.org/10.1016/j.csbj.2021.12.019
- Salter, S. J., et al. (2014). Reagent and laboratory contamination can critically impact sequence-based microbiome analyses. *BMC Biology*, 12, 87. https://doi.org/10.1186/s12915-014-0087-z
