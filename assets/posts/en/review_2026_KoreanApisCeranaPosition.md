# The Label Does Not Tell the Genome: Where Managed Korean Native Honeybee Colonies Stand

The Eastern honeybee *Apis cerana*, kept in Korea for centuries as the **tojong bee** (native bee), was devastated in 2009–2010 by sacbrood virus (SBV). The disease was first recorded in Korean apiaries in 2009 and has since been associated with the loss of more than 90% of colonies nationwide. The surviving stock has therefore likely passed through a recent bottleneck and been reassembled from a limited number of sources.

Recovery has been led by national breeding programmes. The Rural Development Administration selected the SBV-resistant line **Hallabeol** and crossed it with a second line to produce **Baekdubeol**. Lines distributed this way are now kept on farms under names such as "tojong" or "Hallabeol". But how well do those names match the actual genome? And where does Korean *A. cerana* stand genetically among Chinese and Japanese Eastern honeybees?

This study analysed 19 tojong bee colonies from farm and university apiaries with PacBio HiFi long reads and compared them with public Chinese and Japanese data. **The colonies shared a northeast Asian background and were spread along a continuum running towards Chinese mainland lineages**, and neither the strain name declared by the beekeeper nor the apiary told where a colony lay on that line.

> **Lee, J.-H., Kim, H., Frunze, O., Nah, G., & Kwon, H.-W. (2026).** Genomic Position of Managed Korean *Apis cerana* Relative to Chinese and Japanese Lineages. *Journal of Apiculture*, 41(4), 407–426. https://doi.org/10.17519/apiculture.2026.11.41.4.407

---

## Background

The Korean Peninsula occupies a particular place in the range of the Eastern honeybee. Mitochondrial genomes from the peninsula are about equally distant from continental *A. c. cerana* and Japanese *A. c. japonica*, and genome-wide data have shown Korean individuals appearing as hybrids between Chinese and Japanese samples. The continent, however, is not a single unit. Northeastern China adjoins the peninsula, whereas most Chinese populations lie far to the south and west. Whether the Korean background is shared mainly with adjacent northeast Asia or with the wider Chinese mainland had not been examined.

Hybridization has two faces. Admixture between lineages is a source of adaptive variation and can broaden the genetic diversity of managed bees, but it can also dissolve locally adapted trait combinations. Honeybee reproduction adds another factor. Queens generally mate with at least 10 drones at drone congregation areas, so a line released to farms and allowed to mate openly exchanges genes with the surrounding population every generation. Breeding programmes maintain purity at the source by instrumental insemination and geographic isolation, but whether farm colonies retain that purity has to be checked separately. The authors predicted that if distributed lines remain distinct, colonies sharing a name should be more similar to one another and occupy a narrower part of the ancestry range.

**Research question**: Where do managed Korean colonies lie relative to northeast Asian, Chinese mainland and Japanese lineages, and do they form discrete lineages or a continuum? Does a declared strain name or apiary predict a colony's position? Do the colonies differ in gene content, or only in allele frequencies?

---

## Study Design: 19 Colonies, One Worker per Colony

The samples were **19 colonies** from 10 apiaries: nine farm apiaries in Gangwon-do (Cheorwon, Wonju) and Gyeonggi-do (Gapyeong, Yangpyeong, Icheon) and the Incheon National University apiary. They were collected in August 2025 and April 2026. The strain names declared by beekeepers were tojong (14 colonies), Hallabeol (3), Cherry (1) and Cherry×tojong (1). These names were not used to define genomic structure; they served only as grouping variables when the labels were tested.

From each colony, one nurse bee aged about 3–7 days after eclosion was taken from the brood area, high-molecular-weight DNA was extracted, and HiFi reads were produced on a PacBio Revio. Reads were aligned to the lab's Korean *A. cerana* reference genome [AcerK_1.0](post.html?id=review_paper11_ApisCeranaGenome2025), with mean depths of 24.9–73.8× per colony and genome coverage of 99.65–99.77%.

---

## Analytical Strategy: Three Data Sets, One Axis

The authors read the colonies' positions from three independent data sets.

- **Structural variants**: 12,219 variants of at least 50 bp that were polymorphic among the colonies
- **Genome-wide SNPs**: 97,609 SNPs thinned by distance from about 4.97 million
- **Ancestry index**: at diagnostic sites where four public chromosome-level assemblies from southern, southwestern, central and northwestern China (Hainan, Sichuan, Hubei, Qinghai) all carried the same non-reference allele, the fraction of those alleles carried by each colony (35,825 sites retained). No assembly from the northeast was included.

The ancestry index is a **relative position** running from the Korean reference genome towards the Chinese mainland assemblies. A higher value means more alleles shared with those assemblies, but the index has no natural zero and is not the proportion of the genome derived from any lineage (an admixture proportion). For comparison, public short-read data from 18 Chinese individuals (including four from Jilin and Liaoning in the northeast) and 18 Japanese individuals (12 from Honshu-Shikoku, 6 from Kyushu) were genotyped at the same sites, and to remove platform and depth differences one read was drawn at random per site for principal component analysis.

---

## Key Findings

### 1. The colonies run from a northeast Asian background towards the Chinese mainland

In a joint principal component analysis of the 19 colonies and 36 reference individuals, the second component (3.2% of variation) placed all 19 colonies on its positive side. On the same side were three of the four northeastern Chinese individuals and five of the six Kyushu individuals, whereas all Chinese individuals from outside the northeast and all Honshu-Shikoku individuals were negative. The authors called this shared background the **northeast Asian background**. The first component (15.1%) separated Japanese from Chinese mainland individuals, and the colonies were spread continuously between them. This arrangement can be seen in Fig. 3 of the original article (https://doi.org/10.17519/apiculture.2026.11.41.4.407).

The ancestry index ranged from **0.501 to 0.795** among colonies and ordered them almost exactly as the first component did (ρ = 0.996). Chinese mainland individuals lay above even the highest colony (median of the 18 Chinese individuals 0.885), whereas the Japanese individuals (median 0.499) and three northeastern Chinese individuals lay below or within the lower half of the colony range. Structural variants, which share neither calling algorithm nor sites with the SNPs (ρ = 0.965), and SNPs among the colonies alone (ρ = 0.963) recovered the same ordering.

### 2. No discrete lineages

Neither data set supported a division of the colonies into groups. Silhouette values, which measure how distinct clusters are, stayed below 0.10. When the colonies were lined up along the axis, the largest gap between neighbours (28.1% of the range; 24.9% for SNPs) was within what 19 values drawn from a continuous distribution can produce. The colonies formed a single ramp rather than two plateaus.

### 3. Neither strain names nor apiaries located colonies

The 14 colonies declared tojong spanned 0.501–0.766, **90.0% of the entire range**. Both ends of that span were two colonies from a single Cheorwon apiary kept by one beekeeper. The three Hallabeol colonies (0.602–0.708) lay inside the tojong distribution, the colony declared Cherry had the highest value (0.795) and the Cherry×tojong colony 0.737. Yet tojong colonies did not differ significantly from the five colonies with other names (p = 0.056) or from Hallabeol (p = 0.36). At these sample sizes, the minimum difference detectable at 80% power was about 0.17 index units.

When the labels were shuffled at random, a span as wide as the tojong group's arose in 69% of draws, and the widest single-apiary span was reproduced in 17%. All variation in genomic distance lay among colonies of the same apiary, with no detectable among-apiary component. Strain names nominally explained distance variation beyond the ancestry index (18.1% for SNPs, p = 0.030), but this disappeared when region was fitted as a covariate (p = 0.186), indicating confounding with location. The three Hallabeol colonies were no more similar to one another than random ancestry-matched triples. The ranking and labels are summarized in Fig. 4 of the original article.

### 4. Gene content was nearly identical

Of the 9,884 protein-coding genes on the reference chromosomes, 9,875 (99.9%) were present in all 19 colonies, and each colony lacked a median of one gene (range 0–5). None of the 127 chemosensory genes, including odorant and gustatory receptors and odorant-binding proteins, was absent from any colony. The colonies differ in **allele frequencies** within an almost identical gene set.

---

## Significance

The study suggests that the earlier observation of Korean bees as "intermediate" between China and Japan can be resolved into two components. The background of farm colonies is shared chiefly with the adjacent northeastern part of the continent and only partly with Kyushu, the nearest Japanese islands, and the variation among colonies lies on an axis running towards the rest of China. Whether this variation comes from recent introduction or older gene flow, however, cannot be distinguished with this design.

The message for the field is clear: **a declared name cannot be used to infer an individual colony's genetic position.** The authors stressed that this does not show the named lines to be genetically alike, and that because the ancestry index does not measure nativeness, Hallabeol's position should not be read as evidence about native status. Selection on performance can leave little genome-wide trace, so the practical question is not whether a colony is hybrid but which combinations perform well. The authors called for phenotype–genotype studies that measure overwintering, disease resistance and productivity on genotyped colonies.

The authors also stated the limitations. The ancestry index is a relative axis, and residual effects of the different platforms used for the reference individuals (short reads) and colonies (HiFi) cannot be excluded. Four northeastern Chinese and six Kyushu individuals are too few to represent those regions. Each colony was represented by one worker, so a position should be read as that of the sampled worker rather than the colony. Samples came only from Gangwon, Gyeonggi and Incheon, the label groups were small and confounded with apiary, region and collection year, the gap test supporting continuity is not strong, and no phenotype was measured. The analysis scripts are available on GitHub.

---

## References

- Lee, J.-H., Kim, H., Frunze, O., Nah, G., & Kwon, H.-W. (2026). Genomic Position of Managed Korean *Apis cerana* Relative to Chinese and Japanese Lineages. *Journal of Apiculture*, 41(4), 407–426. https://doi.org/10.17519/apiculture.2026.11.41.4.407
- Lee, J. H., Kim, B. J., Han, G., Frunze, O., Nah, G., & Kwon, H. W. (2025). Chromosome level de novo hybrid assembly of Asian honeybee, *Apis cerana koreana*. *Scientific Reports*, 15, 26912. https://doi.org/10.1038/s41598-025-12338-3
- Ilyasov, R. A., Park, J., Takahashi, J., & Kwon, H. W. (2018). Phylogenetic uniqueness of honeybee *Apis cerana* from the Korean Peninsula inferred from the mitochondrial, nuclear, and morphological data. *Journal of Apicultural Science*, 62, 189–214. https://doi.org/10.2478/jas-2018-0018
- Wakamiya, T., et al. (2023). Genetic differentiation and local adaptation of the Japanese honeybee, *Apis cerana japonica*. *Ecology and Evolution*, 13, e10573. https://doi.org/10.1002/ece3.10573
- Choi, Y. S., Kang, E. J., Park, H. G., & Frunze, O. (2020). Morphological and behavioral characteristics of Hallabeol (*Apis cerana* F. var. Hallabeol) (Hymenoptera: Apidae) resistant to sacbrood virus disease. *Journal of Apiculture*, 35, 1–8. https://doi.org/10.17519/apiculture.2020.04.35.1.1
- Vung, N. N., Choi, Y. S., & Kim, I. (2020). High resistance to sacbrood virus disease in *Apis cerana* (Hymenoptera: Apidae) colonies selected for superior brood viability and hygienic behavior. *Apidologie*, 51, 61–74. https://doi.org/10.1007/s13592-019-00708-6
