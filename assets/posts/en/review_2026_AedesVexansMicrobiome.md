# A Mosquito Almost Without Wolbachia: How the Bacterial Community of Aedes vexans Shifts with Region and Season

*Aedes vexans* is a mosquito that turns up in large numbers, especially near water, and bites humans, wild animals and livestock alike, aggressively. *Culex* mosquitoes are the main vectors of West Nile virus (WNV), but *Ae. vexans* is considered a secondary vector that can also transmit it. In Korea, its population has been reported to have increased 3.0- to 7.8-fold since 2011, and Panmunjeom flavivirus has been identified in *Ae. vexans nipponii* near the Demilitarized Zone.

Countless bacteria live inside a mosquito. This bacterial community, the **microbiome**, can regulate the mosquito's immunity and interact directly with pathogens, and so can influence how well the mosquito transmits viruses. How, then, does the bacterial community of *Ae. vexans* change with where it lives and with the season?

This study analyzed the microbiome of *Ae. vexans* collected at 16 sites across Korea on three occasions from early summer to early autumn. ***Dickeya***, a genus known as a plant pathogen, made up a large share of the community, while ***Wolbachia***, a symbiont common in many mosquitoes, was detected in only three samples and in small amounts.

> **Maigoro, A. Y., Lee, J. H., Heo, D.-R., Yun, B.-R., Lee, H. I., & Kwon, H.-W. (2026).** Spatiotemporal variation in the microbiome of *Aedes vexans* from Korea reveals regional markers linked to environmental risk factors. *Microbiology Spectrum*, 14(5), e02587-25. https://doi.org/10.1128/spectrum.02587-25

---

## Background

Pathogen transmission by mosquitoes is shaped by complex interactions among the mosquito, the pathogen and the vertebrate host. After a blood meal or nectar feeding, the pathogen enters the midgut, replicates, and passes through the fat body and nerve tissue to the salivary glands. At the center of this process lies the midgut microbiome.

The most studied member of the microbiome is *Wolbachia*, which is passed from mother to offspring. *Wolbachia* suppresses dengue virus in *Aedes aegypti* and *Ae. albopictus*, and control programs have released artificially infected mosquitoes to exploit this property. Depending on the host–virus combination, however, it has also been reported to enhance viral replication.

A mosquito's bacterial community depends on the water environment of the larval stage and on geography, diet and climate in adulthood. The lab had earlier studied the microbiome of malaria-vector mosquitoes at 12 northern sites (Lee et al., 2023), but no study had tracked the bacterial community of *Ae. vexans* at a nationwide scale that includes an island and across several seasons.

**Research question**: How does the microbiome of Korean *Ae. vexans* vary with region and season? Are there bacterial markers that can tell regions apart? And how much *Wolbachia* is there?

---

## Study Design: 16 Sites, Three Seasons

Samples were collected jointly by the Vector Analysis Division of the Korea Disease Control and Prevention Agency and 16 regional vector surveillance centers using BG-Sentinel traps and black light traps (Figure 1A). Collections took place in three periods, June (early summer), August (peak summer) and September (early autumn), and only adults identified to species with morphological keys were analyzed. Only mosquitoes caught in ecologically comparable environments were included.

A total of **1,861** *Ae. vexans* were collected: 1,088 in June, 599 in August and 174 in September. Up to 10 mosquitoes were pooled per sample, giving **36 samples**. Jeju (JJ) was sampled only in September.

DNA was extracted from whole mosquitoes, and the V3–V4 region of the 16S rRNA gene was sequenced on an Illumina MiSeq (2 × 300 bp). The runs yielded 1,988,731 reads in June, 1,031,419 in August and 913,364 in September. Errors were corrected and chimeras removed with QIIME 2 and DADA2, and taxonomy was assigned only from phylum to genus, because 16S analysis lacks the resolution to separate species.

---

## Analysis: Diversity, Unique Bacteria, Networks and an Overseas Comparison

Diversity within a community was measured with the Shannon index, and differences between communities with Jaccard and Bray–Curtis distances. Tests used Kruskal–Wallis and PERMANOVA (999 permutations), with Benjamini–Hochberg correction for multiple testing.

Three further analyses were added. The researchers counted the bacterial genera found only in each region, and drew a correlation network based on a Bayesian model (thresholds r = 0.5, P < 0.05) to show community similarity among collection sites. They also compared their data with a public microbiome data set from Canadian *Ae. vexans* (Novakova et al., 2017) to find bacteria present only in Korean mosquitoes.

---

## Key Findings

### 1. Proteobacteria dominate, and within them *Dickeya* and *Spiroplasma*

At the phylum level, Proteobacteria were the most abundant and widespread, followed by Firmicutes, Bacteroidota and Actinobacteria (Figure 1D). At the genus level, *Dickeya*, *Spiroplasma* and Enterobacterales were the most abundant, and *Dickeya* ranked first in the average across the three periods (Figure 1E). Diversity was highest in samples from Gangwon (GW2), followed by Jeju, and lowest in samples from Gyeonggi (GG). In the principal coordinate analysis, some sites always clustered together regardless of the collection period (CC2, CC3, GN1, GW2), while others shifted with the period (GB1, SD2).

<figure>
<img src="assets/img/blog/review_2026_AedesVexansMicrobiome/fig1.jpg" alt="Map of Aedes vexans collection sites with rarefaction curves, principal coordinate analysis, phylum-level composition and the proportions of major genera by month">
<figcaption><strong>Figure 1.</strong> Collection sites and an overview of the <em>Aedes vexans</em> microbiome. (A) The 16 collection sites, selected on the basis of reported malaria cases and the area of water bodies prone to West Nile virus infection. (B) Rarefaction curves by number of reads after denoising. (C) Principal coordinate analysis of genus-level bacterial communities. (D) Phylum-level composition by collection site; Proteobacteria, Firmicutes and Bacteroidota dominate. (E) Proportions of the major genera in June, August and September and on average. Source: Maigoro et al. (2026), <em>Microbiol. Spectr.</em> 14, e02587-25, Fig. 1. CC BY 4.0.</figcaption>
</figure>

### 2. A community that reorganizes with the season

In PERMANOVA, beta diversity differed significantly by both region and season (P < 0.05). June samples were diverse, with a large contribution from Bacteroidota; in August, Proteobacteria became strongly dominant and diversity fell. In September, Bacteroidota and Actinobacteriota spread across several regions and diversity was broadest. In peak-summer August, when temperature and precipitation rise, *Dickeya* became overwhelmingly abundant; the researchers reported that its relative abundance more than doubled.

Changes within regions were also large. In Gyeonggi (GG), the number of mosquitoes caught hardly changed between periods, yet a June community centered on *Spiroplasma* and *Dickeya* became a more diverse community in August that also included *Asaia* and *Pseudomonas*. In regions where fewer mosquitoes were caught, Enterobacterales tended to decrease and *Asaia* to increase.

### 3. Each region has its own unique bacteria

Chungcheong (CC) had the most genera found only in that region, about 21, followed by Gangwon (GW) with 17 and Jeollabuk (JB) with 2. Jeju mosquitoes, collected only in September, had a composition entirely different from other regions, rich in taxa mainly associated with mammalian hosts, such as Muribaculaceae, Lachnospiraceae and *Bacteroides*. In the correlation network, Jeju was significantly linked with the SD2 site in the capital area, and the researchers noted that both locations are classed as islands.

### 4. *Dickeya*, found only in Korean mosquitoes

In the comparison with Canadian data, *Dickeya*, *Lactococcus* and Acetobacteraceae were found only in Korean samples. Of these, *Dickeya* appeared consistently at multiple Korean sites and was absent from the overseas data, so the researchers proposed it as a candidate regional marker for identifying Korean mosquitoes. By contrast, six taxa were shared by both countries: *Spiroplasma*, Enterobacterales, *Asaia*, *Pseudomonas*, *Acinetobacter* and *Microbacterium*. Because *Dickeya* includes many crop pathogens, the researchers suggested that mosquitoes may acquire it while feeding on nectar from infected crops.

### 5. *Wolbachia* in only three samples

*Wolbachia* appeared in small amounts in only three samples out of the 16 sites, Chungcheong (CC2) and Jeollanam (JN1) in August and the capital area (SD2) in June, and was not detected in September (Figure 2). This contrasts with *Spiroplasma*, another symbiont, which was widespread in all three periods and most abundant in June. The researchers concluded that *Wolbachia* is not stably maintained in these populations. Drawing on earlier work showing that *Wolbachia* suppresses viral replication, they also proposed the hypothesis that its absence could increase susceptibility to West Nile virus.

<figure>
<img src="assets/img/blog/review_2026_AedesVexansMicrobiome/fig2.jpg" alt="Bar charts comparing the abundance of Spiroplasma and Wolbachia by collection period and by site">
<figcaption><strong>Figure 2.</strong> Distribution of <em>Spiroplasma</em> and <em>Wolbachia</em>. (A) <em>Spiroplasma</em> abundance by period: highest in June, declining in August and partly recovering in September. (B) <em>Wolbachia</em> abundance by period: detected only in June and August. (C) <em>Spiroplasma</em> abundance by collection site and period. (D) The three samples in which <em>Wolbachia</em> was detected (CC2 in August, JN1 in August, SD2 in June). Source: Maigoro et al. (2026), <em>Microbiol. Spectr.</em> 14, e02587-25, Fig. 8. CC BY 4.0.</figcaption>
</figure>

---

## Significance

This study mapped the bacterial community of Korean *Ae. vexans* across 16 sites, including an island, and three seasons. The community was not fixed but reorganized with region and season; *Dickeya*, which appeared only in Korean mosquitoes, was proposed as a candidate regional marker, and *Asaia* and Enterobacterales as bacteria that change along with the number of mosquitoes caught. The researchers suggested that such native bacterial signatures could form a basis for microbiome-based vector surveillance.

Placed alongside the lab's other surveillance-based studies, the contrast is clear. In the *Culex pipiens* complex, surveyed through the same nationwide surveillance network, *Wolbachia* made up nearly half of the community (Lee et al., 2026), whereas in *Ae. vexans* it was barely found.

The researchers also stated the limitations. The relationship of temperature, humidity and precipitation with the bacterial community was not tested directly against meteorological data from the same period, so the influence of environmental factors remains a hypothesis. Whether *Dickeya* is a vertically transmitted symbiont or a bacterium acquired transiently from the environment is also unknown. The overseas comparison was with a Canadian population where WNV transmission risk is low, so a direct comparison with *Ae. vexans* from WNV-endemic regions is needed to confirm its value as a marker. The link between the absence of *Wolbachia* and viral susceptibility is likewise a hypothesis that this study did not test.

---

## References

- Maigoro, A. Y., Lee, J. H., Heo, D.-R., Yun, B.-R., Lee, H. I., & Kwon, H.-W. (2026). Spatiotemporal variation in the microbiome of *Aedes vexans* from Korea reveals regional markers linked to environmental risk factors. *Microbiology Spectrum*, 14(5), e02587-25. https://doi.org/10.1128/spectrum.02587-25
- Lee, J. H., Kim, H.-W., Mustafa, B., Lee, H. I., & Kwon, H. W. (2023). The relationships between microbiome diversity and epidemiology in domestic species of malaria-mediated mosquitoes of Korea. *Scientific Reports*, 13, 9081. https://doi.org/10.1038/s41598-023-35641-3
- Lee, J.-H., Lee, H.-I., & Kwon, H.-W. (2026). *Wolbachia* dominance and host-form-consistent geographic structuring of the *Culex pipiens* complex microbiome across the Republic of Korea. *Frontiers in Microbiology*, 17, 1984743. https://doi.org/10.3389/fmicb.2026.1984743
- Novakova, E., Woodhams, D. C., Rodríguez-Ruano, S. M., Brucker, R. M., Leff, J. W., Maharaj, A., Amir, A., Knight, R., & Scott, J. (2017). Mosquito microbiome dynamics, a background for prevalence and seasonality of West Nile virus. *Frontiers in Microbiology*, 8, 526. https://doi.org/10.3389/fmicb.2017.00526
