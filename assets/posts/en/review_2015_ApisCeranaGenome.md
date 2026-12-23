# Unfolding the Blueprint of the Native Bee: Smell, Taste and Immune Genes Revealed by the Asian Honey Bee Genome

The honey bee is a model organism for studying social behavior and neural function. When the genome of the western honey bee (*Apis mellifera*) was published in 2006, honey bee research expanded greatly into the molecular level. The genome of the Asian honey bee (*Apis cerana*), kept in Asia for thousands of years, however, remained unsequenced.

*A. cerana* is a close relative of *A. mellifera* but differs from it in many ways. Its wing beats are faster and its flight path zigzags unpredictably; when hornets approach, workers gather into a ball around them in defense; and it is resistant to *Varroa* mites. In recent years, however, it has suffered heavily from disease: in Korea, more than 90% of *A. cerana* colonies were destroyed by sacbrood virus (SBV) infection. A genome was needed to understand the molecular basis of these differences and vulnerabilities.

This study sequenced the whole genome of *A. cerana* and built a gene set using transcriptome data from seven tissues. The researchers describe it as the first report of the whole genome sequence of *A. cerana*. They took particular care to identify the **chemosensory receptors** and **immune genes** that are important for honey bee social life, and showed that although *A. cerana* carries the same genes as *A. mellifera*, the two species use them differently in the antenna.

> **Park, D., Jung, J. W., Choi, B.-S., Jayakodi, M., Lee, J., Lim, J., Yu, Y., Choi, Y.-S., Lee, M.-L., Park, Y., Choi, I.-Y., Yang, T.-J., Edwards, O. R., Nah, G., & Kwon, H. W. (2015).** Uncovering the novel characteristics of Asian honey bee, *Apis cerana*, by whole genome sequencing. *BMC Genomics*, 16, 1. https://doi.org/10.1186/1471-2164-16-1

---

## Background

The genus *Apis* consists of eight Asian species and one western species. The ancestors of modern honey bees were geographically isolated in the Middle East during the late Pleistocene (about 1–2 million years ago), and from this population the ancestral lineage of *A. mellifera* spread to Africa and that of *A. cerana* throughout Europe and Asia. Having evolved in different environments, the two species show different behavioral and physiological traits today. *A. cerana* adapts to extreme weather, flies for long durations, shows effective grooming and hygienic behaviors, and defends itself as a group. When danger arises, guard bees release alarm pheromones that direct the group's behavior.

Communication through smell and taste of this kind is central to maintaining honey bee society. Yet in *A. cerana*, neither the genes responsible for it nor the immune genes that fight disease had been systematically catalogued.

**Research question**: How is the *A. cerana* genome organized? What functions are associated with genes found only in *A. cerana*? How are its chemosensory receptors and immune genes similar to, and different from, those of *A. mellifera*?

---

## Sequencing and Assembly: A Genome Read from Drones

Because honey bee males (drones) are haploid, carrying a single set of chromosomes, the researchers used drones from a single colony. Mid-gut tissue was removed before DNA extraction to avoid contamination with the genomes of gut microorganisms. Short-insert (500 bp) and long-insert (3 kb and 10 kb) libraries were sequenced on Illumina platforms to 152-fold coverage and assembled with AllPaths-LG.

The assembled genome consisted of 2,430 scaffolds totaling 228 million bases (228 Mb), covering 96% of the estimated genome size of 238 Mb. The scaffold N50 was 1,421 kb, longer than in the initial (359 kb) and improved (997 kb) *A. mellifera* assemblies. GC content was 30%, similar to that of *A. mellifera* (33%). The entire mitochondrial genome (15,915 bp) was also obtained as a single contig.

---

## Building the Gene Set

Because few expressed-sequence data were available for *A. cerana*, the researchers identified genes by combining multiple lines of evidence. They assembled RNA-seq data from brain, antenna, hypopharyngeal gland, gut, fat body, venom gland and larvae, integrated these with genome-based predictions and homology to *A. mellifera* genes using MAKER, and then refined the result manually. The resulting official gene set (OGS v1.0) contained **10,651 genes**, comparable to *A. mellifera* OGS v1.0 (10,157 genes). Of these, 6,338 genes (60%) received at least one GO term, and 1,696 enzymes were assigned to 125 metabolic pathways.

---

## Key Findings

### 1. 2,182 genes found only in *A. cerana*

The researchers compared proteins with those of *A. mellifera*, the parasitoid wasp *Nasonia vitripennis* and the fruit fly (*Drosophila melanogaster*) to group orthologs (Figure 1). The 2,182 genes unique to *A. cerana* were significantly enriched for functions such as neuromuscular junction, muscle organ development and muscle cell differentiation. The researchers suggested that this may relate to the faster wing beat of *A. cerana* (306 beats/s vs. 235 in *A. mellifera*) and its distinctive flight pattern, while noting that future studies should test this. The 1,061 genes shared only by the two honey bees were enriched for "sensory perception of smell" and "sensory perception of chemical stimulus."

<figure>
<img src="assets/img/blog/review_2015_ApisCeranaGenome/fig1.jpg" alt="Four-set Venn diagram comparing orthologous protein groups of Apis cerana, Apis mellifera, Nasonia vitripennis and Drosophila melanogaster">
<figcaption><strong>Figure 1.</strong> Comparison of orthologous protein groups among four insect genomes. <em>A. cerana</em> (orange) was compared with three well-known insect models, <em>D. melanogaster</em> (blue), <em>N. vitripennis</em> (purple) and <em>A. mellifera</em> (red). <em>D. melanogaster</em> and <em>N. vitripennis</em> are non-social, and the two honey bees are social insects. There are 2,182 proteins found only in <em>A. cerana</em>. Source: Park et al. (2015), <em>BMC Genomics</em> 16, 1, Fig. 2. CC BY 4.0.</figcaption>
</figure>

### 2. 119 odorant receptors: the same genes, different expression

The researchers identified 10 gustatory receptors (Grs), 119 odorant receptors (Ors) and 10 ionotropic receptors (Irs). The odorant receptors were not spread evenly but clustered in a few places: 37 on scaffold 3, 15 on scaffold 103 and 17 on scaffold 139, with gene order conserved relative to the odorant receptor cluster on *A. mellifera* chromosome 2 (Figure 2C). AcOr5 was orthologous to the insect co-receptor Orco, and AcOr30, which corresponds 1:1 to AmOr11, the *A. mellifera* receptor for the queen pheromone 9-ODA, shared 98.7% sequence identity with it, suggesting that queen pheromone components may be conserved between the two species.

The differences lay in expression. Comparing the antennal transcriptomes of the two species, 44 odorant receptors were more highly expressed in *A. mellifera* and 56 in *A. cerana*, and seven (AcOr21, 38, 40, 45, 56, 58 and 116) were expressed only in *A. cerana* (Figure 2B). The researchers interpreted this as meaning that the two species may perceive different ranges of odors.

<figure>
<img src="assets/img/blog/review_2015_ApisCeranaGenome/fig2.jpg" alt="Three-panel figure showing a phylogenetic tree of Apis cerana and Apis mellifera odorant receptors, an antennal expression heat map and conserved gene order">
<figcaption><strong>Figure 2.</strong> The odorant receptor (Or) family. (A) Phylogenetic tree constructed from <em>A. cerana</em> (red), <em>A. mellifera</em> (blue) and <em>D. melanogaster</em> odorant receptor proteins. (B) Relative Or expression based on RPKM values in the two species (left, <em>A. cerana</em>; right, <em>A. mellifera</em>); red indicates relatively high expression. (C) Microsynteny between <em>A. cerana</em> and <em>A. mellifera</em> Or genes. <em>A. cerana</em> scaffold numbers are on the left and <em>A. mellifera</em> chromosome numbers on the right. Source: Park et al. (2015), <em>BMC Genomics</em> 16, 1, Fig. 4. CC BY 4.0.</figcaption>
</figure>

### 3. Taste and ionotropic receptors

All 10 gustatory receptors showed simple orthologous relationships with *A. mellifera* receptors. AcGr1 and AcGr2 fell in the lineage of *Drosophila* sugar receptors, and AcGr3 grouped with the *Drosophila* fructose receptor DmGr43a. Bitter taste receptors appeared to have been lost, and, as in *A. mellifera*, orthologs of the *Drosophila* carbon dioxide receptors were absent. In the antennal transcriptome, the candidate sugar receptors Gr1 and Gr2 were more highly expressed in *A. cerana*, leading the researchers to suggest that *A. cerana* may sense sugars better. Among the 10 ionotropic receptors were orthologs of six Irs conserved in insect antennae, including Ir8a and Ir25a, and their expression patterns differed between the two species.

### 4. Immune genes and repetitive sequences

The researchers identified 160 immune gene orthologs and found 11 more by manual annotation. All major components of the Toll, Imd, Jak/Stat and JNK pathways were present, but FADD, Dredd and Kenny of the Imd pathway and Pelle of the Toll pathway were not detected. Repetitive sequences made up 6.48% of the genome, with strikingly fewer transposable elements than in *A. mellifera*. DNA transposons accounted for 0.11% (0.57% in *A. mellifera*), LINEs and SINEs were not detected, and only LTR elements were more abundant than in *A. mellifera* (0.1% vs. 0.02%).

---

## Significance

By releasing the genome and gene set of *A. cerana*, this study provides a resource for comparing communication and behavior across social insect species. The researchers concluded that *A. cerana* has unique features in muscle movement and neural signaling, and that its chemosensory receptor families are similar in size to those of *A. mellifera* but differ markedly in expression, which may reflect different capabilities for odor perception. The catalogue of immune genes offers a starting point for studying the defense mechanisms of a species that is suffering from disease.

The researchers also note limitations. Because 9.79% of the assembly consists of undetermined bases (N), repetitive sequences may be underestimated. The link between *A. cerana*-specific genes and its flight pattern, the functions and ligands of the receptors, and the roles of the immune genes all remain tasks for future functional studies. The receptor expression comparisons are based on antennal transcriptomes.

Following the lab's 2014 comparative study showing that *A. cerana* antennae carry more olfactory sensilla and express more Orco protein, this paper extends the comparison of olfaction in the two honey bees to the level of genes. The genome data are available as NCBI BioProject PRJNA235974.

---

## References

- Park, D., Jung, J. W., Choi, B.-S., Jayakodi, M., Lee, J., Lim, J., Yu, Y., Choi, Y.-S., Lee, M.-L., Park, Y., Choi, I.-Y., Yang, T.-J., Edwards, O. R., Nah, G., & Kwon, H. W. (2015). Uncovering the novel characteristics of Asian honey bee, *Apis cerana*, by whole genome sequencing. *BMC Genomics*, 16, 1. https://doi.org/10.1186/1471-2164-16-1
- Jung, J. W., Park, K. W., Oh, H.-W., & Kwon, H. W. (2014). Structural and functional differences in the antennal olfactory system of worker honey bees of *Apis mellifera* and *Apis cerana*. *Journal of Asia-Pacific Entomology*, 17(3), 639–646. https://doi.org/10.1016/j.aspen.2014.01.012
- Honeybee Genome Sequencing Consortium. (2006). Insights into social insects from the genome of the honeybee *Apis mellifera*. *Nature*, 443, 931–949. https://doi.org/10.1038/nature05260
- Elsik, C. G., Worley, K. C., Bennett, A. K., Beye, M., Camara, F., Childers, C. P., et al. (2014). Finding the missing honey bee genes: lessons learned from a genome upgrade. *BMC Genomics*, 15, 86. https://doi.org/10.1186/1471-2164-15-86
- Robertson, H. M., & Wanner, K. W. (2006). The chemoreceptor superfamily in the honey bee, *Apis mellifera*: expansion of the odorant, but not gustatory, receptor family. *Genome Research*, 16, 1395–1403. https://doi.org/10.1101/gr.5057506
- Wanner, K. W., Nichols, A. S., Walden, K. K. O., Brockmann, A., Luetje, C. W., & Robertson, H. M. (2007). A honey bee odorant receptor for the queen substance 9-oxo-2-decenoic acid. *Proceedings of the National Academy of Sciences USA*, 104, 14383–14388. https://doi.org/10.1073/pnas.0705459104
