# A Map of Mosquitoes That Choose Humans: Predicting Human Preference in African Aedes aegypti from Genomes and the Dry Season

*Aedes aegypti* is the primary vector of the viruses that cause dengue, Zika, chikungunya and yellow fever. Its outsized role in disease transmission is due in large part to recently evolved adaptations for seeking human hosts and living alongside people. In Africa, its native range, the mosquito occurs as two forms: the ancestral generalist *Ae. aegypti formosus* (Aaf), which lives in forests and rural settlements, and the recently evolved human specialist *Ae. aegypti aegypti* (Aaa). The invasive populations that have spread across the global tropics are dominated by the latter form.

In Africa, the two forms are distinct but frequently hybridize, and the proportion of human-specialist ancestry in a population is tightly linked to how strongly that population prefers humans. Earlier work found populations with a strong preference for humans in the Sahel region of West Africa, but sampling was limited and the most extreme values came from just two populations in Senegal. Whether those findings could be extended to the whole Sahel was unclear.

A team led by James E. Fifer (first author) and Noah H. Rose (corresponding author, also affiliated with the Department of Ecology and Evolutionary Biology, Princeton University) at the Department of Ecology, Behavior, and Evolution, University of California San Diego (UCSD), USA, worked with researchers in Senegal, Burkina Faso, Mali, Nigeria and elsewhere to collect mosquitoes across the Sahel, measure their preference for humans and sequence their genomes. According to the paper, published in *Molecular Ecology* in December 2026, preference for humans was widespread across the Sahel and could be predicted from human-specialist ancestry, especially ancestry in selected regions of the genome. An ecological model built on dry-season intensity and human population density explained the distribution across Africa.

> **Fifer, J. E., Sylla, M., Ouedraogo, M., Maiga, A.-A. M., Sombié, A., Coulibaly, B., Djimde, B., Konate, S. M., Sawadogo, K., Sidibe, S., Isadibir, S., Nelson, D., Garba, Y. M., Badolo, A., Yaro, A. S., & Rose, N. H. (2026).** Ecological genomics of preference for human hosts in the native range of the dengue mosquito. *Molecular Ecology*, 35(23), e70674. https://doi.org/10.1111/mec.70674

---

## Background

The ecological model from earlier work (Rose et al., 2020) indicated that human population density and precipitation seasonality may play large roles in shaping the distribution of human preference. In the Sahel, a single short, heavy rainy season is followed by a long dry season of about nine months. Larvae need water to develop; natural breeding sites such as tree holes depend on rainfall, but containers in which people store water can hold water year-round. Reliance on human-stored water may therefore have favored an ecotype that feeds on the most abundant host near these breeding sites: humans.

**Research question**: How widespread are human-preferring populations across the Sahel? Which parts of the genome best predict preference for humans? Which environmental factors explain the distribution of human preference across Africa?

---

## Study Design: Dense Sampling of the Sahel and Measuring Host Choice

In addition to collections from 2017–2018 (Rose et al., 2020), the researchers collected eggs with ovitraps in 2020 and, in the rainy season of the same year, larvae from tyres, watering cans and similar containers. They established 22 new laboratory colonies from 12 locations across the Sahel. After four generations, in November 2021, they tested the host choice of 7- to 14-day-old females in a two-port live-host olfactometer. One chamber held a guinea pig (*Cavia porcellus*) and the other a human arm; the same volunteer was used in all human trials. The new dataset describes the choices of 8,451 females.

The probability of choosing the human host (p) was converted into a preference index (2p−1); a value of zero means that mosquitoes were equally likely to choose either host. Combining the 12 new populations with 28 from earlier studies gave preference data for a total of 40 populations.

---

## Genomic Analysis: Predicting Preference from Ancestry

The genomic data combined 390 individuals from 32 African populations in the 1206 *Ae. aegypti* genomes project with low-coverage (~1×) data from 109 individuals from 12 Sahelian populations and 55 larvae from 18 Senegalese populations, among other datasets, for a total of 65 populations. The researchers described each population in terms of three ancestries: a generalist component from west of the Rift Valley (AafW), a generalist component from east of the Rift Valley (AafE), and human-specialist ancestry (Aaa).

The analysis had three strands. First, for the 37 populations with both preference and genomic data, they built a generalized additive model (GAM) predicting preference from genome-wide ancestry. Second, they estimated local ancestry with f4-ratio tests in windows ranging from 10 Mb to 100 kb and searched for the combination of windows that best predicted preference. Third, they used partial redundancy analysis (pRDA) to find SNPs associated with preference independently of ancestry. Finally, they built an ecological GAM with 60 candidate predictors: 58 environmental variables, the share of agropastoral farming and human population density.

---

## Key Findings

### 1. Preference for humans is found throughout the Sahel

Human-preferring populations were identified in Mali, Burkina Faso and Niger (Figure 1). The strongest preference was still found in Senegal, where the newly characterized Saint-Louis (STL) population showed a preference similar to that of Ngoye (NGO), the most human-preferring population in earlier work. Among the new Sahelian populations, Sévaré, Mali (SEV) and Zinder, Niger (ZDR) showed no strong preference for either host, and Kadiolo, Mali (KAD) preferred the animal.

### 2. Genome-wide ancestry predicts preference

The proportion of human-specialist ancestry predicted preference (R² = 0.75; leave-one-population-out cross-validation, LOOCV R² = 0.69). The relationship was non-linear: the effect of additional human-specialist ancestry diminished at higher levels but remained meaningful.

<figure>
<img src="assets/img/blog/trend_2026_AedesHumanPreferenceGenomics/fig1.jpg" alt="Map of human preference indices for 40 African Aedes aegypti populations, preference indices by country, the relationship between human-specialist ancestry and preference, and cross-validated predicted versus observed preference">
<figcaption><strong>Figure 1.</strong> Human-specialist genome-wide ancestry predicts host preference. (A) Map of all <em>Ae. aegypti</em> populations with host-preference behavioral data. Populations are colored by preference index, from −1 (animal preferring, blue) to 1 (human preferring, red). (B) Preference indices by country. Vertical lines show 95% confidence intervals. (C) Relationship between genome-wide ancestry and preference index, with the GAM's best-fit line (dotted) and 95% confidence interval (gray). (D) Predictive power of genome-wide ancestry assessed by leave-one-population-out cross-validation (LOOCV). Circles: previously published preference data (Rose et al., 2020 or 2022); triangles: new preference data. Source: Fifer et al. (2026), <em>Mol. Ecol.</em> 35, e70674, Fig. 1. CC BY 4.0.</figcaption>
</figure>

### 3. Forty-two genomic intervals predict preference even better

With the best-performing 100 kb window size, 42 discrete genomic intervals maximized predictive power (Figure 2A). Average ancestry across these intervals alone explained 93% of the variation in preference (R² = 0.93, LOOCV R² = 0.79), outperforming the genome-wide ancestry model. Predictive power was also significantly higher than a null distribution built from 1,000 permutations, showing that the association was not a product of overfitting from the iterative selection. The researchers simplified the relationship into a quadratic equation (R² = 0.88) as a low-cost way to estimate preference, while noting that the equation applies only to the native range and would likely underestimate human preference in invasive populations.

The predictive intervals contained sensory genes: the odorant receptor *Or4*, previously linked to preference for humans (McBride et al., 2014); the ionotropic receptor *Ir21a*, involved in responses to heat; and a cluster of five odorant binding protein (OBP) genes on chromosome 3. In the ancestry-agnostic pRDA, the largest peak also overlapped the chromosome 1 interval containing *Or4*, although the locus at the top of the peak was an uncharacterized protein gene about 6 Mb from *Or4*. The pRDA also yielded new candidates such as the gustatory sugar receptor *Gr4*, but its predictive power was no better than that of the genome-wide ancestry model (R² = 0.75). The researchers stressed that these regions should be read as predictive candidates rather than confirmed causal loci, and saw their scattering across the genome as evidence that the trait is highly polygenic.

<figure>
<img src="assets/img/blog/trend_2026_AedesHumanPreferenceGenomics/fig2.jpg" alt="Manhattan plot of the predictive power of local ancestry in windows across three chromosomes, f4-ratio trees, a plot of pRDA-associated SNPs, and preference predicted from ancestry in the predictive intervals versus observed preference">
<figcaption><strong>Figure 2.</strong> Human-specialist ancestry has an outsized impact on host-preference variation in selected regions of the genome. (A) Manhattan plot across all three chromosomes showing the R² of a GAM run in each window; red marks windows that crossed the percentile (0.992) that maximized predictive power. Right: f4-ratio tree topologies for query populations (X) with generalist admixture from AafW only or from AafE; human-specialist ancestry (red) comes from Bangkok (BKK). (B) RDA associations for genome-wide SNPs. SNPs with RDA scores more than 4 SD above the mean are shown in red; gray boxes highlight the outlier regions identified in (A). (C) Preference predicted from human-specialist ancestry in the most predictive regions (red windows in A) versus observed preference. Light blue: admixture with AafW; dark blue: admixture with AafE; circles: previously published preference data; triangles: new preference data. Source: Fifer et al. (2026), <em>Mol. Ecol.</em> 35, e70674, Fig. 2. CC BY 4.0.</figcaption>
</figure>

### 4. Dry-season intensity and human population density explain the distribution

For the 38 populations with observed preference, the best-fitting ecological model comprised mean temperature and precipitation of the driest quarter, precipitation seasonality, precipitation of the coldest quarter, net primary productivity, maximum potential evapotranspiration and human population density within a 20 km radius (R² = 0.84). There was no spatial autocorrelation (Moran's I, p = 0.39), and precipitation seasonality was the most important term. A model with only precipitation seasonality and human population density still gave R² = 0.74.

Without accounting for climate, there was no simple linear relationship between human population density and preference. This was driven in part by Sahelian populations with low human population density but strong preference for humans; when climate variables describing dry-season intensity were included, human population density emerged as a significant term.

### 5. Genomes alone extend the map

The researchers used the 42 intervals to predict preference for 28 populations with only genomic data. Among the populations predicted to prefer humans more strongly than any population with observed data, the only one with existing behavioral data, Rabai, Kenya (RABDOM), agreed with an earlier measurement (McBride et al., 2014). With the predicted populations added, the same ecological model again fit best across 63 populations (R² = 0.75).

---

## Significance

The study shows that the host preference of mosquito populations can be predicted from genotype alone, and even from environmental data alone, substantially reducing the burden of behavioral experiments. The researchers suggested that this framework can help fill data gaps for disease vectors and identify regions at risk under current and future environmental conditions. Despite a large expansion of sampling in the Sahel, the same two factors identified in earlier work, dry-season intensity and human population density, emerged again.

The researchers noted that the Sahelian climate has been largely consistent for the last 5,000 years, following the environmental transition that dried the Sahara, and that this transition coincides with the divergence time of human-specialist ancestry. They saw this as supporting a Sahelian origin of human specialization, but left explicit comparison with alternative hypotheses, such as an Angolan origin, for future work.

The researchers also stated limitations. Niger populations did not show strong preference for humans despite high precipitation seasonality, which was surprising in light of earlier models. The researchers suggested that differences in water storage linked to pastoral versus agropastoral practices might explain this, but noted that testing the idea requires higher-resolution data on water use and additional sampling. The olfactometer assays were done under laboratory conditions, and behavior in the field reflects both host preference and host availability, so actual patterns of host use could be more complex. The raw data (NCBI SRA PRJNA1472280) and analysis code are publicly available.

---

## Connection to Our Research

The lab has studied *Ae. aegypti* odorant receptors at the level of the genome and of receptor function. Bohbot et al. (2007), co-authored by Prof. Hyung Wook Kwon, identified 131 candidate odorant receptors in the genome of this species and examined their expression across sensory organs. The lab also showed that AaOr8 and AaOr49 in the stylet are important for blood-feeding behavior (Jung et al., 2015), and expressed AaOr8 in human cells to identify an amino acid needed for its response to octenol (Frunze et al., 2024). As the researchers emphasize, candidates from the new study such as *Or4*, *Ir21a* and *Gr4* have not been confirmed as causal, and receptor-level functional analysis of this kind is one way to test whether candidate receptors are actually involved.

The lab has also analyzed the genomic position of Korean *Apis cerana* colonies along an ancestry axis (Lee et al., 2026). That study acknowledged that it did not measure phenotypes and called for traits such as overwintering and disease resistance to be measured in genotyped colonies. The present study offers a useful reference as an example of linking ancestry with a behavioral trait that was actually measured.

---

## References

- Fifer, J. E., Sylla, M., Ouedraogo, M., Maiga, A.-A. M., Sombié, A., Coulibaly, B., Djimde, B., Konate, S. M., Sawadogo, K., Sidibe, S., Isadibir, S., Nelson, D., Garba, Y. M., Badolo, A., Yaro, A. S., & Rose, N. H. (2026). Ecological genomics of preference for human hosts in the native range of the dengue mosquito. *Molecular Ecology*, 35(23), e70674. https://doi.org/10.1111/mec.70674
- Rose, N. H., Sylla, M., Badolo, A., et al. (2020). Climate and urbanization drive mosquito preference for humans. *Current Biology*, 30(18), 3570–3579.e6. https://doi.org/10.1016/j.cub.2020.06.092
- Rose, N. H., Badolo, A., Sylla, M., et al. (2023). Dating the origin and spread of specialization on human hosts in *Aedes aegypti* mosquitoes. *eLife*, 12, e83524. https://doi.org/10.7554/eLife.83524
- McBride, C. S., Baier, F., Omondi, A. B., et al. (2014). Evolution of mosquito preference for humans linked to an odorant receptor. *Nature*, 515(7526), 222–227. https://doi.org/10.1038/nature13964
- Crawford, J. E., Balcazar, D., Redmond, S., et al. (2025). 1206 genomes reveal origin and movement of *Aedes aegypti* driving increased dengue risk. *Science*, 389(6766), eads3732. https://doi.org/10.1126/science.ads3732
- Bohbot, J., Pitts, R. J., Kwon, H.-W., Rützler, M., Robertson, H. M., & Zwiebel, L. J. (2007). Molecular characterization of the *Aedes aegypti* odorant receptor gene family. *Insect Molecular Biology*, 16(5), 525–537. https://doi.org/10.1111/j.1365-2583.2007.00748.x
- Jung, J. W., Baeck, S.-J., Perumalsamy, H., Hansson, B. S., Ahn, Y.-J., & Kwon, H. W. (2015). A novel olfactory pathway is essential for fast and efficient blood-feeding in mosquitoes. *Scientific Reports*, 5, 13444. https://doi.org/10.1038/srep13444
- Frunze, O., Lee, D., Lee, S., & Kwon, H. W. (2024). A single mutation in the mosquito (*Aedes aegypti*) olfactory receptor 8 causes loss of function to 1-octen-3-ol. *Insect Biochemistry and Molecular Biology*, 167, 104069. https://doi.org/10.1016/j.ibmb.2023.104069
- Lee, J.-H., Kim, H., Frunze, O., Nah, G., & Kwon, H.-W. (2026). Genomic position of managed Korean *Apis cerana* relative to Chinese and Japanese lineages. *Journal of Apiculture*, 41(4), 407–426. https://doi.org/10.17519/apiculture.2026.11.41.4.407
