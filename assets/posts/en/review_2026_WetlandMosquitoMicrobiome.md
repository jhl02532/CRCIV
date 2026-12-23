# Same Swamp, Different Bacteria: Host Species and Wolbachia Shape the Microbiomes of 11 Co-occurring Wetland Mosquitoes

The bacterial community living inside a mosquito, the **microbiome**, is involved in digesting blood meals, larval development and immunity, and also affects the ability to transmit pathogens. So what determines this community? Is it which species the mosquito is, or where it grew up?

Answering this with field surveys is harder than it sounds. Species differ in where they live and when they are active, so comparing different species usually means comparing different places and seasons as well.

To get around this, the study collected **several species that live together in one place** at the same time. When the bacterial communities of 11 mosquito species from two Korean wetlands were compared, **different species carried clearly different bacterial communities even though they shared the same environment**, and much of that difference was tied to infection with ***Wolbachia***, an endosymbiont passed from mother to offspring.

> **Lee, J.-H., Lee, H.-I., & Kwon, H. W. (2026).** Host Species Identity and *Wolbachia* Infection are the Dominant Correlates of Bacterial Community Structure in Co-occurring Mosquitoes from Two South Korean Wetlands. *Microbial Ecology*. https://doi.org/10.1007/s00248-026-02929-6

---

## Background

*Wolbachia* is the most advanced example of microbiome-based vector control. The bacterium spreads through host populations by inducing cytoplasmic incompatibility and suppresses the replication of arboviruses such as dengue virus in infected mosquitoes. Two interventions built on these properties have reached the field: **population replacement**, in which infected mosquitoes are released so that wild populations become refractory to transmission, and the **incompatible insect technique (IIT)**, in which mass-released infected males render wild females infertile. Which approach fits depends on whether the target mosquito already carries *Wolbachia*, so surveys of native infection status in local mosquitoes are a practical prerequisite for control.

The rest of the bacterial community is thought to be assembled from bacteria acquired from the larval habitat water and from "host filtering", in which the host's gut environment determines which bacteria persist. Studies have disagreed on which of the two forces is larger.

Korea is home to medically important mosquitoes, including malaria-transmitting *Anopheles* and Japanese encephalitis vectors, but domestic 16S-based studies have covered only one to three species at a time. To the authors' knowledge, the bacterial communities of *Cx. bitaeniorhynchus*, *Ae. lineatopennis*, *Mansonia uniformis* and *Coquillettidia ochracea*, all common in Korean wetlands, had not been described.

**Research question**: Do mosquitoes living together in the same wetland carry different bacterial communities? Which is larger, the difference between species or between sites? And what is the native *Wolbachia* status of Korean mosquito species?

---

## Study Design: Two Wetlands, the Same Nights, 11 Species

Mosquitoes were collected in September 2022 at two wetlands about 240 km apart: **Ansan Reed Marsh Park (AG)**, a constructed wetland on reclaimed coastal land, and **Changnyeong Palrak Swamp (CN)**, an inland natural freshwater swamp. BG-Sentinel traps, which favor day-active mosquitoes, and CDC light traps, which favor night-active ones, were run together at each site on the same nights (17:00 to 09:00).

After morphological identification and exclusion of blood-fed females, mosquitoes were pooled by species and site (up to 10 per pool), giving **40 pools** of 11 species in six genera (*Aedes*, *Anopheles*, *Culex*, *Mansonia*, *Armigeres* and *Coquillettidia*). Eight species were collected at both wetlands.

The V3–V4 region of the 16S rRNA gene was sequenced from surface-sterilized whole bodies on an Illumina MiSeq. One pool in which a single bacterium (*Haematospirillum*) made up about 98% of reads was excluded as a technical outlier, leaving **39 pools of 11 species** for analysis.

---

## Analytical Strategy: Several Yardsticks, and a Second Look Without *Wolbachia*

Statistical comparisons used the seven species with at least three pools (32 pools); the four species with fewer pools are presented descriptively. Community differences were measured with abundance-weighted Bray–Curtis and Weighted UniFrac distances, presence/absence-based Unweighted UniFrac, and log-ratio-based Aitchison distances, which weight all taxa equally, and PERMANOVA with species and site partitioned the variance explained by each.

When one bacterium takes up many reads, the proportions and detected numbers of the others shrink automatically. The authors therefore removed *Wolbachia* reads, rarefied every pool to the same depth (18,000 reads) and compared again. Because no negative or positive controls were sequenced, they repeated the main analyses after removing genera on reagent-contaminant lists and sequences flagged by decontam.

---

## Key Findings

### 1. *Wolbachia* split the species into two non-overlapping groups

The most abundant genus overall was *Wolbachia* (mean 29.10%), followed by *Acinetobacter* (15.97%). *Wolbachia* was detected in 38 of the 39 pools, but its share fell into two non-overlapping ranges depending on species. It made up 18.6–83.2% in every pool of *Ae. albopictus*, *Cx. pipiens*, *Ar. subalbatus*, *Man. uniformis* and *Coq. ochracea*, and less than 1.3% in every pool of *Cx. tritaeniorhynchus*, *Anopheles* spp., *Ae. vexans*, *Cx. bitaeniorhynchus* and *Ae. lineatopennis*. *Cx. orientalis* had 0.4–6.0%.

### 2. *Wolbachia*-dominated species also carried fewer other bacteria

Across all 39 pools, Shannon diversity fell as *Wolbachia* increased (Spearman ρ = −0.79). This relationship held between species even after *Wolbachia* reads were removed and pools were rarefied to equal depth (ρ = −0.66): *Wolbachia*-dominated species carried fewer kinds of accompanying bacteria. Within *Cx. pipiens*, by contrast, the diversity of the remaining community did not decline with the *Wolbachia* share (ρ = 0.50, p = 0.10). Differences among pools of one species mainly reflected the *Wolbachia* share itself.

### 3. Host species outweighed site under every yardstick

Host species explained 62% of Bray–Curtis variance, 64% of Weighted UniFrac and 32% of Unweighted UniFrac, whereas collection site explained only 4–8% (Figure 1). Within each wetland alone, species explained 68% at Ansan and 77% at Changnyeong. The species effect held after removing suspected contaminant genera (63–66%) and after removing the 15 most abundant genera found in every pool, including *Acinetobacter* and *Pseudomonas* (57%).

<figure>
<img src="assets/img/blog/review_2026_WetlandMosquitoMicrobiome/fig1.jpg" alt="Principal coordinate plots of the bacterial communities of 39 mosquito pools, colored by host species for Bray–Curtis and Weighted UniFrac and by collection site for Unweighted UniFrac">
<figcaption><strong>Figure 1.</strong> Principal coordinate analysis of beta diversity across the 39 pools (rarefied to 70,000 reads per pool). (a) Bray–Curtis and (b) Weighted UniFrac distances are colored by host species, and (c) Unweighted UniFrac distance by collection site (Ansan AG, Changnyeong CN; 95% confidence ellipses). Filled symbols are the 32 pools of the seven species with at least three pools used for PERMANOVA; open symbols are the four low-replication species. Host species was significant for all three metrics (p = 0.001) and explained at least 62% of the variance in the abundance-weighted metrics (32% for Unweighted UniFrac); site was also nominally significant (R² = 0.04–0.08). Source: Lee et al. (2026), <em>Microb. Ecol.</em>, Fig. 3. CC BY 4.0.</figcaption>
</figure>

Much of the species signal was *Wolbachia*. Recomputed at genus level without *Wolbachia*, species explained 30% of Bray–Curtis variance and site 11%, but species was still larger. On Aitchison distances, which weight all taxa equally, species explained 26–31% and site 7–10%. The conclusion that species outweighs site did not change, but the size of the gap depended on how much weight dominant bacteria, above all *Wolbachia*, were given.

### 4. Site differences lay mostly in rare bacteria

ANCOM-BC with species as a covariate identified 24 genera, most of them rare, that differed between the two wetlands. The plant-associated *Lonsdalea* was enriched at Changnyeong, whereas *Providencia*, *Leuconostoc*, *Thorsellia* and the marine-associated *Alteromonas* were enriched at Ansan. Several Ansan-enriched taxa were marine bacterioplankton lineages, which the authors considered more likely to be environmental DNA than bacteria colonizing the mosquito. The site effect was detected consistently only with presence/absence-based and log-ratio distances; in the abundance-weighted metrics it depended on the most heavily sampled species, *Cx. pipiens*.

### 5. A shared *Acinetobacter* core, overlain by species-specific bacteria

*Acinetobacter* and *Pseudomonas* were detected in all 39 pools and all 11 species. When *Wolbachia* was removed and the rest renormalized to 100% (Figure 2), *Acinetobacter* was the most abundant genus in six of the 11 species and among the top three in all of them. Overlying it were bacteria particular to each species: *Gibbsiella* in *Ar. subalbatus* (33.54%), *Serratia* in *Ae. vexans* (20.63%), *Asaia* in *Cx. orientalis* (16.37%), and *Pantoea* in *Cx. tritaeniorhynchus* (32.88%) and *Man. uniformis* (13.76%). The *Gibbsiella* signal had been hidden in the total profile that included *Wolbachia*.

<figure>
<img src="assets/img/blog/review_2026_WetlandMosquitoMicrobiome/fig2.jpg" alt="Heatmaps of mean relative abundance of bacterial genera in 11 mosquito species, with the total profile including Wolbachia above and the Wolbachia-excluded profile below">
<figcaption><strong>Figure 2.</strong> Heatmap of mean relative abundance of bacterial genera by host species; columns are the 11 host species. (a) Total profile including <em>Wolbachia</em>: in <em>Wolbachia</em>-dominated species, its high share compresses the relative abundances of other taxa. (b) <em>Wolbachia</em>-excluded profile, after removing <em>Wolbachia</em> reads and renormalizing the remaining counts to 100%: <em>Acinetobacter</em> is the most abundant genus in most species, together with host-specific genera (e.g., <em>Asaia</em> in <em>Cx. orientalis</em> and <em>Coq. ochracea</em>, <em>Serratia</em> in <em>Ae. vexans</em> and <em>Gibbsiella</em> in <em>Ar. subalbatus</em>). Species marked with an asterisk have fewer than three pools and are shown descriptively. Source: Lee et al. (2026), <em>Microb. Ecol.</em>, Fig. 5. CC BY 4.0.</figcaption>
</figure>

---

## Significance

Using a design that compares several co-occurring species under the same conditions, this study showed that in Korean wetland mosquitoes host species is more strongly associated with the bacterial community than collection site. The authors drew a clear line: the result means that species differences outweighed the contrast between the two wetlands sampled here, not that host factors generally override environmental influences. The host-structured genera *Gibbsiella*, *Serratia*, *Asaia* and *Pantoea* were named the strongest candidates for host-associated bacteria.

For vector control, the study provides a pool-level baseline of native *Wolbachia* status in Korean mosquitoes. *Ae. albopictus*, *Cx. pipiens*, *Ar. subalbatus*, *Man. uniformis* and *Coq. ochracea* were *Wolbachia*-dominated in every pool, indicating established native infections. In *Cx. tritaeniorhynchus*, the principal Japanese encephalitis vector, *Anopheles* spp. and others, infected individuals, if present, were rare or carried low densities. In these species, IIT or population replacement would start from a background of absent or low-prevalence native infection. Pooled data, however, cannot distinguish absence of infection from low prevalence, so individual-level screening is needed to confirm this.

The authors also stated the limitations. Without negative or positive controls, contaminant DNA could not be identified directly, and *Acinetobacter* and *Pseudomonas* also appear on reagent-contaminant lists. Contaminant-prone reads were more abundant in *Wolbachia*-poor pools and could have contributed to differences among species. Absolute quantities were not measured, and pooling means that variation among individuals and infection prevalence are unknown. Only two wetlands were sampled at one time point without measuring variables such as salinity, so the site comparison is exploratory, and mosquito age and blood-feeding history were not determined.

This paper extends the lab's microbiome work from [the study of the *Culex pipiens* complex in Korea](post.html?id=review_paper10_CulexWolbachia2026), which examined regional differences within one species group, to a comparison of many species living in one place. The sequence data are available under NCBI BioProject PRJNA1479540.

---

## References

- Lee, J.-H., Lee, H.-I., & Kwon, H. W. (2026). Host Species Identity and *Wolbachia* Infection are the Dominant Correlates of Bacterial Community Structure in Co-occurring Mosquitoes from Two South Korean Wetlands. *Microbial Ecology*. https://doi.org/10.1007/s00248-026-02929-6
- Lee, J.-H., Lee, H.-I., & Kwon, H.-W. (2026). *Wolbachia* dominance and host-form-consistent geographic structuring of the *Culex pipiens* complex microbiome across the Republic of Korea. *Frontiers in Microbiology*, 17, 1984743. https://doi.org/10.3389/fmicb.2026.1984743
- Lee, J. H., Kim, H.-W., Mustafa, B., Lee, H. I., & Kwon, H. W. (2023). The relationships between microbiome diversity and epidemiology in domestic species of malaria-mediated mosquitoes of Korea. *Scientific Reports*, 13, 9081. https://doi.org/10.1038/s41598-023-35641-3
- Lee, J.-H., Lee, H.-I., & Kwon, H.-W. (2024). Geographical characteristics of *Culex tritaeniorhynchus* and *Culex orientalis* microbiomes in Korea. *Insects*, 15, 201. https://doi.org/10.3390/insects15030201
- Coon, K. L., Hegde, S., & Hughes, G. L. (2022). Interspecies microbiome transplantation recapitulates microbial acquisition in mosquitoes. *Microbiome*, 10, 58. https://doi.org/10.1186/s40168-022-01256-5
- Salter, S. J., et al. (2014). Reagent and laboratory contamination can critically impact sequence-based microbiome analyses. *BMC Biology*, 12, 87. https://doi.org/10.1186/s12915-014-0087-z
