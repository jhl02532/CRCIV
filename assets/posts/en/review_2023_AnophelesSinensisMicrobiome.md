# Same Mosquito, Different Bacteria: The Microbiome of *Anopheles sinensis* in Malaria-Hyperendemic and Hypoendemic Areas of Korea

*Plasmodium vivax* malaria in Korea was officially declared eradicated by the World Health Organization (WHO) in 1979. It re-emerged in 1993, however, in a region on the border with North Korea, and 300–500 cases have been reported every year since. The cases are not spread evenly across the country but are concentrated in the northern border areas.

Malaria parasites (*Plasmodium*) reach people through the bites of anopheline mosquitoes. And countless bacteria live inside those mosquitoes. This bacterial community, the **microbiome**, influences mosquito nutrition, development, immunity and behavior, and some bacteria even change how readily a mosquito becomes infected with pathogens. Many reports also show that the bacterial makeup of field-collected mosquitoes varies greatly with where they live and their ecology.

So do mosquitoes from areas with many malaria cases carry different bacteria from mosquitoes in areas with almost none? The relationship between regional malaria incidence and the mosquito microbiome had not yet been thoroughly investigated. This study collected ***Anopheles sinensis***, the main malaria vector in Korea, from 12 areas across the country and compared the microbiomes of mosquitoes from malaria-hyperendemic and hypoendemic areas. The result: **mosquitoes from hypoendemic areas carried similar communities dominated by *Pseudomonas***, while **mosquitoes from hyperendemic areas carried diverse communities that differed from area to area**.

> **Lee, J. H., Kim, H.-W., Mustafa, B., Lee, H. I., & Kwon, H. W. (2023).** The relationships between microbiome diversity and epidemiology in domestic species of malaria-mediated mosquitoes of Korea. *Scientific Reports*, 13, 9081. https://doi.org/10.1038/s41598-023-35641-3

---

## Background

Most malaria interventions have focused on reducing mosquito populations with chemical insecticides. Overuse of insecticides, however, has produced resistance in mosquito populations, creating a need for alternatives, including manipulation of the mosquito microbiome. Indeed, introducing the wMel strain of the endosymbiont *Wolbachia pipientis* into *Aedes aegypti* populations reduced dengue incidence and hospitalizations.

There is reason to apply this perspective to malaria in Korea. It is still unclear whether malaria in the border areas stems from particular natural habitats or from mosquitoes arriving from hyperendemic areas to the north. The authors argued that, although eradicating malaria in border regions will be difficult, improved surveillance is the key to finding the source of new imports, and that this requires comparing microbiome patterns of mosquitoes across regions.

**Research question**: Do *An. sinensis* mosquitoes from malaria-hyperendemic areas and from hypoendemic (or malaria-free) areas carry different microbiomes? Are there bacteria specific to particular areas?

---

## Study Design: 12 Areas, Midguts and Salivary Glands

Mosquitoes were collected from 22 to 26 June 2020 in 12 rural areas across Korea with the help of the Regional Centers for Vector Surveillance against Climate Change supported by the Korea Disease Control and Prevention Agency. Areas with more than one malaria case per 100,000 people were classed as **hyperendemic**, and the rest as **hypoendemic**. The eight hyperendemic areas were Cheorwon, Yanggu, Yeoncheon, Paju (two sites), Ganghwa (two sites) and Gimpo; the four hypoendemic areas were Cheongna (Incheon), Yeoju, Sangju and Suncheon (Figure 1). Hypoendemic areas 1 and 2 were chosen from malaria-free places near the hyperendemic area, so as to assess the effect of epidemiology rather than geography.

<figure>
<img src="assets/img/blog/review_2023_AnophelesSinensisMicrobiome/fig1.jpg" alt="Map of South Korea marking eight malaria-hyperendemic collection sites along the northern border and four hypoendemic sites farther south">
<figcaption><strong>Figure 1.</strong> Mosquito collection sites. Eight hyperendemic (HyperE, red) and four hypoendemic (HypoE, purple) areas were defined by the number of malaria patients per 100,000 people. Hypoendemic areas 1 and 2 were chosen from malaria-free places near the hyperendemic area. The ecology of each area was not analyzed separately. Source: Lee et al. (2023), <em>Sci. Rep.</em> 13, 9081, Fig. 1. CC BY 4.0.</figcaption>
</figure>

Five adult females were used per area, 60 in total. Species identity was confirmed with a diagnostic PCR based on DNA barcodes. The **midgut** and **salivary glands** were dissected from surface-sterilized mosquitoes and pooled by area and organ, five mosquitoes per pool, to make 24 samples. The midgut is where the parasite grows, and the salivary glands are where it waits just before passing to a human.

The V3–V4 region of the 16S rRNA gene was sequenced on an Illumina MiSeq, yielding 1,936,902 sequences in total (an average of 80,704 per sample). Reads were processed with QIIME 2 and DADA2 and clustered into OTUs at 97% similarity, and the EzBioCloud 16S database was used for species-level identification.

---

## Analysis

Alpha diversity was compared with the Shannon index, and beta diversity with Jaccard and Bray–Curtis distances. Jaccard reflects the presence or absence of bacteria, and Bray–Curtis their relative abundance. To find bacteria that appear only in particular areas, the samples of each area were compared with the average of all samples using the Kruskal–Wallis test, and the two or three most abundant of the significant bacteria were selected as **species biomarkers**.

---

## Key Findings

### 1. The overall community: *Pseudomonas* was the most abundant

At the phylum level, Proteobacteria (74.52%) led, followed by Firmicutes (14.67%), Actinobacteria (5.65%) and Bacteroidetes (2.57%); these four accounted for 96–99% of OTUs in most samples. At the genus level, 51 genera were found in total, and the most abundant were *Pseudomonas* (29.22%), *Staphylococcus* (10.5%), *Erwinia* (9.37%), *Serratia* (6.91%) and *Acinetobacter* (6.7%). At the species level, ***Pseudomonas synxantha* (24.54%)** was the most abundant.

### 2. Hypoendemic areas looked alike; hyperendemic areas each looked different

The two groups of areas differed significantly in alpha diversity (Kruskal–Wallis H = 10.53, p = 0.001). For beta diversity, Jaccard distance showed a significant difference (PERMANOVA p = 0.017), but Bray–Curtis distance did not.

The two groups shared 11 genera (Figure 2A). In hypoendemic areas, ***Pseudomonas* dominated the community at 66.73%**. In hyperendemic areas, *Staphylococcus* (15.56%), *Erwinia* (14.05%), *Pseudomonas* (10.46%), *Serratia* (10.25%) and *Acinetobacter* (9.48%) were mixed together. The genera that differed significantly between the two groups were *Pseudomonas* and *Pantoea*, and *Pantoea* was observed only in hyperendemic areas (Figure 2).

<figure>
<img src="assets/img/blog/review_2023_AnophelesSinensisMicrobiome/fig2.jpg" alt="Venn diagram of bacterial genera shared by mosquitoes from hyperendemic and hypoendemic areas, with bar charts of the average genus composition of each group">
<figcaption><strong>Figure 2.</strong> Bacterial genera compared by epidemiology. (A) Venn diagram of genera shared by hyperendemic and hypoendemic areas (11) and unique to each group (17 hyperendemic, 23 hypoendemic). (B) Average genus composition of hypoendemic areas (blue) and (C) hyperendemic areas (orange). <em>Pseudomonas</em> occurs in both groups but is far more prevalent in hypoendemic areas, while <em>Staphylococcus</em> was the most prevalent in hyperendemic areas. Asterisks mark <em>Pseudomonas</em> and <em>Pantoea</em>, which differed significantly between the two groups. Source: Lee et al. (2023), <em>Sci. Rep.</em> 13, 9081, Fig. 5. CC BY 4.0.</figcaption>
</figure>

Principal coordinates analysis showed the same pattern. Samples from hypoendemic areas clustered together regardless of area, whereas samples from hyperendemic areas were spread more widely and fell into three groups by area. The authors noted that community heterogeneity was higher in the hyperendemic areas even though those areas lie closer to one another.

### 3. A different "signature bacterium" for each hyperendemic area

Communities also differed among the hyperendemic areas. In hyperendemic area 1 (Cheorwon), nearest the northern border, *Staphylococcus* made up 88.32% of the midgut community; in hyperendemic area 6, *Serratia* dominated both the midgut and the salivary glands. In the salivary glands of hyperendemic area 8, *Arcobacter* made up 95.7%. On the other hand, the midgut samples of hyperendemic areas 2 and 8 had communities similar to those of hypoendemic areas.

The species-biomarker analysis found area-specific species in hyperendemic areas 1, 3, 4, 6, 7 and 8, such as *Staphylococcus aureus*, *Erwinia persicina*, *Serratia ficaria* and *Arcobacter butzleri*. These biomarkers, however, were selected at an uncorrected p < 0.05, and the FDR-corrected p-values reported alongside them in the paper's table were 0.33 or higher.

### 4. Midgut and salivary glands

The midgut and salivary glands shared 21 genera, with 20 genera found only in the midgut and 10 only in the salivary glands. *Acinetobacter* was the only genus that differed significantly between the two organs. The dominant bacterium was the same in both organs in all hypoendemic areas and in hyperendemic area 6, but differed in the other hyperendemic areas.

---

## Significance

This study showed that *An. sinensis* mosquitoes from Korean areas with different levels of malaria incidence carry different microbiome patterns. The authors highlighted the dominance of *Pseudomonas* in hypoendemic areas. Earlier studies reported *Pseudomonas* as the most prevalent bacterium in *Plasmodium*-negative mosquito groups and showed that it protects mosquitoes against parasite invasion. The authors suggested that the low proportion of this bacterium in hyperendemic areas might reflect factors, such as malaria parasites, that disturb the bacterial balance, although little is known about the role of *P. synxantha* in mosquitoes. Area-specific bacteria in the hyperendemic areas, such as *Serratia* and *Acinetobacter*, may also interact with malaria parasites, and the authors left their roles as a question for future work.

The authors suggested that malaria incidence in Korea may be related to malaria-rich areas to the north, such as North Korea. Because human movement is restricted in the border areas, infected mosquitoes migrating from North Korea may be one of the major factors behind malaria incidence in Korea. To test this, they proposed tracing the origin of the mosquitoes and their microbiomes, for example by collecting mosquitoes migrating at high altitudes north of the DMZ.

The authors were also clear about the limitations. Collection sites were chosen from patient statistics alone and the ecology of each area was not analyzed, so the effects of habitat or ecology may not have been properly accounted for. The midgut sample from hyperendemic area 2 resembled hypoendemic samples, and the three groups in the hyperendemic areas were not clearly related to the distances between areas. Whether the mosquitoes were infected with *Plasmodium* was not measured either. Because these results are a snapshot of a single period, environmental information such as larval habitats and blood sources, the parasite load inside the mosquitoes, and repeated seasonal and regional surveys matched to malaria incidence are needed.

The sequence data are available under NCBI BioProject PRJNA844511. The lab went on to extend its study of Korean mosquito microbiomes to *Culex tritaeniorhynchus* and *Cx. orientalis* (2024) and to the *Culex pipiens* complex (2026).

---

## References

- Lee, J. H., Kim, H.-W., Mustafa, B., Lee, H. I., & Kwon, H. W. (2023). The relationships between microbiome diversity and epidemiology in domestic species of malaria-mediated mosquitoes of Korea. *Scientific Reports*, 13, 9081. https://doi.org/10.1038/s41598-023-35641-3
- Utarini, A., et al. (2021). Efficacy of *Wolbachia*-infected mosquito deployments for the control of dengue. *New England Journal of Medicine*, 384, 2177–2186. https://doi.org/10.1056/NEJMoa2030243
- Oliveira, T. M. P., Sanabani, S. S., & Sallum, M. A. M. (2020). Bacterial diversity associated with the abdomens of naturally *Plasmodium*-infected and non-infected *Nyssorhynchus darlingi*. *BMC Microbiology*, 20, 180. https://doi.org/10.1186/s12866-020-01861-0
- Feng, Y., et al. (2022). Anopheline mosquitoes are protected against parasite infection by tryptophan catabolism in gut microbiota. *Nature Microbiology*, 7, 707–715. https://doi.org/10.1038/s41564-022-01099-8
- Lee, J.-H., Lee, H.-I., & Kwon, H.-W. (2024). Geographical characteristics of *Culex tritaeniorhynchus* and *Culex orientalis* microbiomes in Korea. *Insects*, 15, 201. https://doi.org/10.3390/insects15030201
- Lee, J.-H., Lee, H.-I., & Kwon, H.-W. (2026). *Wolbachia* dominance and host-form-consistent geographic structuring of the *Culex pipiens* complex microbiome across the Republic of Korea. *Frontiers in Microbiology*, 17, 1984743. https://doi.org/10.3389/fmicb.2026.1984743
