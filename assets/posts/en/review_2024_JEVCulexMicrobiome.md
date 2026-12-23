# A Bacterial Map of Two Japanese Encephalitis Mosquitoes: Collection Site Mattered More Than Species

***Culex tritaeniorhynchus*** is the primary vector of Japanese encephalitis virus (JEV) and is widespread across Asia, Africa, the Middle East and southern Europe. In Korea, however, JEV has also been detected in another *Culex* mosquito, *Culex orientalis*. How much this species contributes to Japanese encephalitis transmission is still not well understood.

Countless bacteria live inside mosquitoes. This bacterial community, the **microbiome**, can influence a mosquito's development, immunity and ability to transmit pathogens. If the community changes with where a mosquito lives, the bacteria inside it could even serve as a marker of where it grew up. Yet the microbiomes of Japanese encephalitis vectors in Korea were almost unknown.

This study compared the bacterial communities of the two species collected at migratory bird habitats across the country. The two species' communities were so similar that they could not be distinguished statistically, and what separated the communities was **the collection site rather than the species**.

> **Lee, J.-H., Lee, H.-I., & Kwon, H.-W. (2024).** Geographical Characteristics of *Culex tritaeniorhynchus* and *Culex orientalis* Microbiomes in Korea. *Insects*, 15, 201. https://doi.org/10.3390/insects15030201

---

## Background

Mosquitoes acquire many bacteria as they feed on plant nectar and on animal blood. The mosquito microbiome can be divided into a core community needed for basic survival and an environmental community acquired only in particular habitats, and studies in several countries have reported that communities differ by region. Bacteria such as *Wolbachia*, *Serratia*, *Asaia*, *Pantoea* and *Chromobacterium* have been shown to be involved in the transmission of Zika, dengue, malaria and other diseases, and releases of *Aedes aegypti* carrying the wMel strain of *Wolbachia* have reduced dengue.

Microbe-based control strategies require knowing first which bacteria the local mosquitoes carry. Yet the microbiomes of Japanese encephalitis vectors in Korea had hardly been studied.

**Research question**: What bacterial communities do *Cx. tritaeniorhynchus* and *Cx. orientalis* carry in Korea? Do the communities differ by species or by collection area? Can region-specific bacteria serve as markers for tracing mosquito habitats?

---

## Study Design: Summer Mosquitoes from 12 Migratory Bird Habitats

The samples were collected between 1 and 15 August 2021 at migratory bird habitats in 12 rural areas across Korea, with the support of the Regional Center for Vector Surveillance against Climate Change of the Korea Disease Control and Prevention Agency. At each site, two CDC black-light traps and one BG-Sentinel trap were set with dry ice as bait. Morphological identification of the females yielded 617 *Cx. tritaeniorhynchus* and 54 *Cx. orientalis*, and both species were found at nine sites. *Cx. tritaeniorhynchus* was caught mostly in the south, and *Cx. orientalis* mostly in the north.

DNA was extracted from pools of up to 10 mosquitoes, the V3–V4 region of the 16S rRNA gene was sequenced on an Illumina MiSeq, and 536,574 valid reads were obtained. Analyses were performed with QIIME 2 and EzBioCloud.

---

## Analysis Strategy: The Two Species Side by Side from the Same Sites

To separate species differences from regional differences, it helps to compare the two species caught at the same site. The researchers selected only sites where both species were collected and, by a quality criterion, excluded three samples in which bacteria below 1% abundance together made up more than 30% of the reads. This left **both species from six sites (Sites 4, 5, 6, 9, 10 and 11), 12 pools in total**, for comparison.

Diversity was compared with the Shannon index, and distances between communities with principal coordinates analysis (PCoA) of Bray–Curtis distances and PERMANOVA. Candidate regional markers were selected by comparing site-wise relative abundances with the Kruskal–Wallis test.

---

## Key Findings

### 1. The two species' bacterial communities could not be distinguished

Shannon diversity did not differ between the species (Kruskal–Wallis H = 0.10, p = 0.74), and PERMANOVA likewise found no significant difference between the two species' communities. By site, diversity in *Cx. orientalis* differed significantly among regions (highest at Site 9), whereas in *Cx. tritaeniorhynchus* it was highest at Site 6 but did not differ significantly across sites.

Of the 43 genera detected, 26 were found in *Cx. tritaeniorhynchus* and 31 in *Cx. orientalis*, and **14 genera (32.6%) were shared by both species**. *Pantoea*, AF166259_g, *Asaia*, *Erwinia* and *Serratia* were the shared genera that dominated in both species. Enterobacterales_uc and *Diplorickettsia* were found only in *Cx. orientalis*.

### 2. Different bacteria dominated at different sites

The bacteria fell into seven phyla, with Proteobacteria, Spirochaetes, Actinobacteria and Firmicutes together making up more than 95% of the total (Figure 1A, B). Proteobacteria generally dominated, but their share varied greatly by site. They exceeded 90% in *Cx. tritaeniorhynchus* from Sites 4 and 6 and *Cx. orientalis* from Sites 9 and 11, whereas at Site 10 Spirochaetes exceeded 50% in both species, and at Site 5 Actinobacteria were more abundant than at other sites.

At the family level, 32 families were classified, and the top 10 families accounted for more than 70% (Figure 1C, D). The most abundant family was *Erwiniaceae*, followed by *Spirochaetaceae*, which was most abundant in both species at Site 10. At Site 9, *Acetobacteraceae* were abundant in both species.

<figure>
<img src="assets/img/blog/review_2024_JEVCulexMicrobiome/fig1.jpg" alt="Bar charts of phylum- and family-level bacterial composition for each species' pooled sample at six sites, with overall averages">
<figcaption><strong>Figure 1.</strong> Bacterial community composition of adult female <em>Culex tritaeniorhynchus</em> (Ct) and <em>Culex orientalis</em> (Co) collected at six sites. Each bar is one pooled sample of one species. (A) Phylum-level and (C) family-level composition. (B, D) Averages across all sites (phylum and family level, respectively). Source: Lee et al. (2024), <em>Insects</em> 15, 201, Fig. 4. CC BY 4.0.</figcaption>
</figure>

### 3. Communities grouped by collection site, not by species

In the PCoA of Bray–Curtis distances, **the two species grouped together by site at Sites 5, 6, 9 and 10** (Figure 2). In particular, mosquitoes of both species from Sites 4 and 10 lay far from those of the other sites. On this basis, the researchers concluded that variation in community composition arose mainly from the collection site. At Site 5, however, the two species' communities differed clearly even though they were caught at the same place.

<figure>
<img src="assets/img/blog/review_2024_JEVCulexMicrobiome/fig2.jpg" alt="Bray–Curtis principal coordinates plot of the two mosquito species' bacterial communities, colored by collection site">
<figcaption><strong>Figure 2.</strong> Principal coordinates analysis (PCoA) of Bray–Curtis distances of the microbiomes of adult female <em>Culex tritaeniorhynchus</em> (squares) and <em>Culex orientalis</em> (stars) by collection site. Colors indicate collection sites (Sites 4, 5, 6, 9, 10 and 11). Source: Lee et al. (2024), <em>Insects</em> 15, 201, Fig. 3. CC BY 4.0.</figcaption>
</figure>

### 4. Candidate regional markers

The researchers selected site-specific bacteria at four sites. The leading candidates were the *Pantoea* JTJJ_s group at Site 4 (relative abundance 38.7%), *Micrococcales* at Site 5, *Gibbsiella quercinecans* and the *Serratia ficaria* group at Site 6, and the spirochete *Entomospira* at Site 10 (59.8%). These candidates were chosen at an uncorrected threshold of p &lt; 0.05; the FDR-adjusted p-values reported in the same table were about 0.77.

---

## Significance

This study provides baseline data comparing the microbiomes of two Japanese encephalitis vectors at multiple sites across Korea. When living in the same place, the two species shared 32.6% of genera and showed no differences in diversity or differential abundance, which the researchers interpreted as indicating that they may occupy similar ecological niches. This led to their argument that the potential for *Cx. orientalis* to transmit JEV deserves intensive study, and they recommended including *Cx. orientalis* in future Japanese encephalitis surveillance.

From a control perspective, the co-occurrence of *Pantoea agglomerans* and *Asaia bogorensis* in both species drew attention. *P. agglomerans* has been used to produce and secrete anti-*Plasmodium* effector proteins in the midgut of anopheline mosquitoes, and *Asaia* can be acquired through feeding by both larvae and adults as well as inherited from mother to offspring. The researchers regarded the two bacteria as promising candidates for developing **paratransgenic** mosquitoes with altered vector competence, and stated that whether *Pantoea* contributes to protection against JEV in these mosquitoes needs to be investigated. Moreover, unlike other *Culex* studies in which *Wolbachia* dominated, other bacteria such as *Erwiniaceae* predominated in these two species.

The scope of interpretation is also clear. Samples were collected once, over two weeks in August 2021, and each site contributed a single pool per species. The researchers noted that the ecosystems of the coastal Sites 5, 10 and 11 may differ, and wrote that environmental factors such as larval aquatic habitats and adult diet and blood-feeding shape the community, but these factors were not surveyed in this study. They therefore proposed, as the next step, building a database by collecting mosquito and environmental data together and extending the work to surveys across time and space. Such repeated surveys are needed before regional markers can be used to trace mosquito movement or imported mosquitoes.

This paper extends the lab's 2023 microbiome study of malaria vectors to Japanese encephalitis vectors, and it was later followed by the study of the *Culex pipiens* complex (2026). The sequence data are available under NCBI BioProject PRJNA847343.

---

## References

- Lee, J.-H., Lee, H.-I., & Kwon, H.-W. (2024). Geographical Characteristics of *Culex tritaeniorhynchus* and *Culex orientalis* Microbiomes in Korea. *Insects*, 15, 201. https://doi.org/10.3390/insects15030201
- Lee, J. H., Kim, H.-W., Mustafa, B., Lee, H. I., & Kwon, H. W. (2023). The relationships between microbiome diversity and epidemiology in domestic species of malaria-mediated mosquitoes of Korea. *Scientific Reports*, 13, 9081. https://doi.org/10.1038/s41598-023-35641-3
- Kim, H., Cha, G.-W., Jeong, Y. E., Lee, W.-G., Chang, K. S., Roh, J. Y., Yang, S. C., Park, M. Y., Park, C., & Shin, E.-H. (2015). Detection of Japanese Encephalitis Virus Genotype V in *Culex orientalis* and *Culex pipiens* (Diptera: Culicidae) in Korea. *PLoS ONE*, 10, e0116547. https://doi.org/10.1371/journal.pone.0116547
- Wang, S., Ghosh, A. K., Bongio, N., Stebbings, K. A., Lampe, D. J., & Jacobs-Lorena, M. (2012). Fighting malaria with engineered symbiotic bacteria from vector mosquitoes. *Proceedings of the National Academy of Sciences USA*, 109, 12734–12739. https://doi.org/10.1073/pnas.1204158109
- Utarini, A., et al. (2021). Efficacy of *Wolbachia*-infected mosquito deployments for the control of dengue. *New England Journal of Medicine*, 384, 2177–2186. https://doi.org/10.1056/NEJMoa2030243
- Lee, J.-H., Lee, H.-I., & Kwon, H.-W. (2026). *Wolbachia* dominance and host-form-consistent geographic structuring of the *Culex pipiens* complex microbiome across the Republic of Korea. *Frontiers in Microbiology*, 17, 1984743. https://doi.org/10.3389/fmicb.2026.1984743
