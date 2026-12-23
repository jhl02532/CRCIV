# Filling the Blanks in the Honey Bee Genome Map: Patching the Western Honey Bee Reference with Other Assemblies

Everyone who studies honey bee genes works from the same map: the **reference genome**. Where a newly read sequence belongs, and which gene a variant falls in, are all decided against this map. Wherever the map has a blank, the information that should sit there has nowhere to go.

The reference genome of the western honey bee (*Apis mellifera*) was first released in 2006 and has been refined several times since; in 2019 came Amel_HAv_3.1, assembled at the level of its 16 chromosomes. Yet this map still had blanks. Only two chromosomes were continuous without gaps. The rest held **51 gaps** filled with Ns instead of bases, 160 scaffolds not assigned to any chromosome position, and two missing telomeres at chromosome ends.

This study corrected Amel_HAv_3.1 by finding sequences for those blanks in fresh re-assemblies of the same raw data and in genome assemblies of other subspecies, much like mending a torn map with other copies. In this way the authors closed 13 gaps, found places for five scaffolds and restored two telomeres, adding 848,747 bp of sequence in all.

> **Kaskinova, M., Yunusbayev, B., Altinbaev, R., Raffiudin, R., Carpenter, M. H., Kwon, H. W., Nikolenko, A., Harpur, B. A., & Yunusbaev, U. (2021).** Improved *Apis mellifera* reference genome based on the alternative long-read-based assemblies. *G3: Genes|Genomes|Genetics*, 11, jkab223. https://doi.org/10.1093/g3journal/jkab223

---

## Background

The western honey bee is a major crop pollinator, the mainstay of beekeeping, and a model organism for studies of social behavior. The first reference genome, released in 2006, was a boon to genomics in insects and social species, and Amel_HAv_3.1, built by Wallberg and colleagues in 2019 from PacBio long reads, was far more contiguous and complete than earlier versions.

Problems remained, however. Of the 51 gaps, 17 were of unknown length and marked arbitrarily as 25 or 200 bp; the rest ranged from 393 to 345,148 bp. **Fourteen lay inside genes.** The distal telomeres of chromosomes 5 and 11 had not been assembled, and chromosomes 3, 6, 7, 10 and 11 contained questionable regions where read coverage fluctuated strongly.

Gaps usually arise where long stretches of repeats make assembly hard. In the human reference genome, newly closed gaps turned out to be rich in repeats and to contain functional elements; one approach used there is the **assembly-to-assembly** method, which fills blanks by lining different assemblies up against each other. No such correction had yet been made for the honey bee reference.

**Research question**: Can re-assemblies of the same raw data and assemblies of other subspecies be used to close the gaps of Amel_HAv_3.1, place its unplaced scaffolds and restore its missing telomeres? And is the corrected genome accurate?

---

## Materials: Five Assemblies

The authors prepared two kinds of assemblies. The first were **re-assemblies**: the PacBio raw reads used to build Amel_HAv_3.1 were assembled again from scratch with two programs (Flye v2.8 and NextDenovo v2.3.1), ordered and oriented against the reference with RaGOO, and polished with PacBio and Illumina reads.

The second were three **alternative assemblies** built from PacBio reads of other subspecies: the dark bee *A. m. mellifera* (INRA_AMelMel_1.0), the Carniolan bee *A. m. carnica* (ASM1384124v1) and the Caucasian bee *A. m. caucasica* (ASM1384120v1). Only assemblies with read coverage above 100x were used.

---

## Method: Genes Beside the Gap as Landmarks

The key idea is to use the genes on either side of a gap as landmarks (Figure 1). First, Liftoff transferred the reference genes onto the other assemblies, and gene order and orientation were compared. The sequence between the same two genes in another assembly, the **gap-closing sequence (GCS)**, was then cut out and swapped into the corresponding stretch of the reference. When a gap lay inside a gene, the whole gene was taken from an assembly that contained it intact.

<figure>
<img src="assets/img/blog/review_2021_HoneyBeeReferenceGenome/fig1.jpg" alt="Workflow for finding and validating gap-closing sequences from five assemblies and the reference, with a schematic of gap closing">
<figcaption><strong>Figure 1.</strong> How gap-closing sequences (GCSs) were found and validated. (A) Gene and gap coordinates are obtained from five new assemblies and Amel_HAv_3.1, GCSs are extracted and the best-aligning ones selected, and gap filling, telomere resolving, unplaced-scaffold positioning and redundancy removal produce the corrected genome (corrected_Amel_HAv_3.1). PacBio raw reads are mapped to the genome before and after correction for comparison. (B) Using the two genes flanking a gap (gene1, gene2) as markers, a GCS is found in an alternative assembly and swapped in, and 100 bp segments at each end are used to check the joins. Source: Kaskinova et al. (2021), <em>G3</em> 11, jkab223, Fig. 2. CC BY 4.0.</figcaption>
</figure>

Validation was twofold. The end segments of each inserted sequence were aligned back to the reference to check that the joins matched, and PacBio raw reads were mapped to the corrected genome to confirm that the region was properly covered by reads. Candidates that were not properly covered were discarded, and every gap was curated manually. When there were several candidates, re-assemblies were preferred over alternative assemblies, and among alternative assemblies the one with better read coverage was chosen.

---

## Key Findings

### 1. Thirteen of the 51 gaps were closed

Nine gaps were closed with the re-assemblies and two with alternative assemblies, and two newly positioned scaffolds closed one gap each on chromosomes 8 and 10: 13 gaps and 327,337 bp in all. Six of the closed gaps lay inside genes, among them the acetylcholinesterase gene *AChE-2*. One gap on chromosome 1 was found to have arisen from low sequencing coverage in that region. The gap regions were rich in repeats, and the authors suggested that these repeats had hindered earlier assemblies and left the gaps.

Figure 2 shows a 25 bp gap inside the *LOC410785* gene on chromosome 1 closed with sequence from a re-assembly. Before correction, reads broke off and coverage dropped around the gap; after correction, long reads covered the whole stretch evenly and the gene's exon–intron structure was corrected.

<figure>
<img src="assets/img/blog/review_2021_HoneyBeeReferenceGenome/fig2.jpg" alt="Gene structure and PacBio read alignments of LOC410785 before and after closing the gap inside it">
<figcaption><strong>Figure 2.</strong> Gap 9 (N25) of chromosome 1 closed with a gap-closing sequence from the re-assembled Amel_HAv3_1. The <em>LOC410785</em> gene is shown before (top) and after (bottom) correction. Exons are dark gray, and the red line N25 marks the gap. The black curve under the chromosome is PacBio read coverage, and the red–green hatching in the enlarged region shows alignments of long PacBio reads. Source: Kaskinova et al. (2021), <em>G3</em> 11, jkab223, Fig. 3. CC BY 4.0.</figcaption>
</figure>

Choosing among alternative assemblies took more care. For one gap on chromosome 1, gap-closing sequences were found in all three alternative assemblies, and those from the *A. m. caucasica* and *A. m. carnica* assemblies had the same repeat patterns with only minor sequence differences. The authors built two corrected versions with the sequences from the dark bee and Carniolan assemblies, mapped PacBio reads to each, and chose the Carniolan sequence, which gave higher coverage.

### 2. Unplaced scaffolds were positioned and chromosome ends restored

Forty-three unplaced scaffolds carried genes. The authors accepted a position as true when the location, order and orientation of a scaffold's genes agreed in more than two assemblies, and in this way assigned chromosome positions to four scaffolds. One of them, 311,923 bp long, was used together with sequence from another assembly to recover the proximal end of chromosome 16. Five scaffolds, 474,054 bp in total, were fixed in this process.

Telomeres were restored as well. On chromosome 5 the distance from the last gene to the chromosome end was 7,405 bp in Amel_HAv_3.1 but 19,481 bp in INRA_AMelMel_1.0; on chromosome 11 it was 5,871 bp versus 21,258 bp. The authors used the telomeres of INRA_AMelMel_1.0 to complete both chromosome ends, adding 47,356 bp. As a result, the work produced three gapless chromosomes in the corrected genome.

### 3. Evidence that the corrected genome is more accurate

Because the five positioned scaffolds now overlapped the corrected chromosome sequence, their separate copies were judged redundant and removed. On chromosomes whose gaps were closed, PacBio read coverage mostly increased. For example, mean coverage of chromosome 10 rose from 35.97 to 36.49, and reads mapped to chromosome 16 rose from 43,400 to 45,829. Coverage did not rise on chromosomes that gained telomeres, which the authors explained by the chromosomes becoming longer relative to the number of reads.

The gene content was checked too. In the BUSCO assessment, complete single-copy genes increased by 0.4%, and Liftoff transferred all reference genes except three. Those three could still be found in the genome with Minimap2 and turned out to be duplicate genes.

### 4. Several assemblies got stuck in the same places

Comparing the assemblies showed that the PacBio-based honey bee genomes had **failed together in the same repetitive regions**, especially on chromosome 10. Because copies made with the same technology were torn in the same places, some blanks could not be filled just by lining copies up against each other.

---

## Significance

This study produced a more complete corrected version of the western honey bee reference by filling its gaps and missing pieces with other assemblies. The authors expect it to make the steps that start much honey bee genomics, such as reference-guided scaffolding and the mapping of genetic markers and sequences, more accurate. That the inserted sequences were validated by both reads and gene annotation, and that the corrected genome is publicly available on Figshare (https://doi.org/10.6084/m9.figshare.13897916), add to its usefulness.

The limitations are also clear. Thirty-eight of the 51 gaps remain, and they lie in the long repetitive regions where several PacBio assemblies failed alike. The authors state that fully resolving these regions will require further work with ultra-long Nanopore reads.

The study was carried out by researchers in Russia, Estonia, Indonesia, the United States and Korea. Prof. Hyung Wook Kwon of our center provided resources and laboratory space, and the Incheon National University Research Assistance Program (2019) supported part of the work.

---

## References

- Kaskinova, M., Yunusbayev, B., Altinbaev, R., Raffiudin, R., Carpenter, M. H., Kwon, H. W., Nikolenko, A., Harpur, B. A., & Yunusbaev, U. (2021). Improved *Apis mellifera* reference genome based on the alternative long-read-based assemblies. *G3: Genes|Genomes|Genetics*, 11, jkab223. https://doi.org/10.1093/g3journal/jkab223
- Wallberg, A., Bunikis, I., Pettersson, O. V., Mosbech, M.-B., Childers, A. K., et al. (2019). A hybrid de novo genome assembly of the honeybee, *Apis mellifera*, with chromosome-length scaffolds. *BMC Genomics*, 20, 275. https://doi.org/10.1186/s12864-019-5642-0
- Honeybee Genome Sequencing Consortium (2006). Insights into social insects from the genome of the honeybee *Apis mellifera*. *Nature*, 443, 931–949. https://doi.org/10.1038/nature05260
- Elsik, C. G., Worley, K. C., Bennett, A. K., Beye, M., Camara, F., et al. (2014). Finding the missing honey bee genes: lessons learned from a genome upgrade. *BMC Genomics*, 15, 86. https://doi.org/10.1186/1471-2164-15-86
- Zhao, T., Duan, Z., Genchev, G. Z., & Lu, H. (2020). Closing human reference genome gaps: identifying and characterizing gap-closing sequences. *G3: Genes|Genomes|Genetics*, 10, 2801–2809. https://doi.org/10.1534/g3.120.401280
