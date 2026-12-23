# From 2,431 Fragments to 16 Chromosomes: A Chromosome-Level Genome of the Korean Native Honey Bee, *Apis cerana koreana*

A genome map is never finished the moment it is made. In 2015 the lab published the first genome of the Eastern honey bee, *Apis cerana*. It became a starting point for Asian honey bee research, but the limits of stitching together short sequence fragments were clear. The genome was scattered across 2,431 scaffolds, with more than 22 million unknown bases (Ns) between them. Some genes were missing or duplicated, and repeat families were incomplete.

Sequencing technology has changed since then. Nanopore long reads can span repetitive stretches that are hard to bridge with short reads. This paper reassembled the genome of the Korean native honey bee, *A. cerana koreana*, from scratch using a **hybrid assembly** that combines nanopore long reads with Illumina short reads. The result, **AcerK1.0**, contains 16 chromosomes and the complete mitochondrial genome, with only 12 gaps totaling 503 bases left.

The Eastern honey bee has workers that consume less honey per day and live longer, and it tolerates low temperatures and parasitic mites better. Yet its populations are declining worldwide because of excessive pesticide use, climate change and infectious disease, with sacbrood virus and colony collapse making the damage worse. That is why a precise reference genome is needed as a foundation for conservation, breeding and research on social behavior.

> **Lee, J.-H., Kim, B.-J., Han, G., Frunze, O., Nah, G., & Kwon, H. W. (2025).** Chromosome level de novo hybrid assembly of Asian honeybee, *Apis cerana koreana*. *Scientific Reports*, 15, 26912. https://doi.org/10.1038/s41598-025-12338-3

---

## Background

The 2015 genome (AcSNU-2.0) was built with second-generation short reads. Short reads are accurate but short, so in regions where the same sequence repeats, it is unclear how the pieces should be joined. The genome therefore breaks into thousands of fragments with gaps between them. Hybrid assembly, which builds the backbone from long reads and corrects errors with short reads, is currently the best-known solution to this problem.

Statistics such as N50 or BUSCO are not enough to judge how complete an assembly is. The researchers focused on **centromeres and telomeres**. Both are made of repetitive sequence, and whether they are present on the chromosomes, and how they are distributed, indicates the structural completeness of the assembly. In the Western honey bee, the *AvaI* repeat has been reported as a marker near the centromere and the *AluI* repeat as a marker of the short-arm telomere, while the long-arm telomere ends carry short repeat motifs such as (TTAGG)n, considered ancestral in insects.

**Research question**: Can nanopore long reads and Illumina short reads be combined to complete a chromosome-level genome of the Korean native honey bee? And is that genome complete enough to reveal centromeric and telomeric repeats, and differences in chromosome structure from the Western honey bee?

---

## Samples and Sequencing Data

The sample was a **drone** collected from an apiary in Icheon, Gyeonggi Province, in 2019. Drones are haploid, so two sets of alleles do not mix, which simplifies assembly. Gut tissue was removed before DNA extraction to keep gut microbial sequences out.

One PromethION flow cell sequenced for 23 hours yielded, after adapter trimming, **4.53 million reads and 19.58 billion bases**. The mean read length was 4,324 bp, the read N50 was 15,127 bp, and coverage was **87.78×**. Public Illumina paired-end reads (134.64×) were used for error correction, and RNA-seq data, including the lab's earlier transcriptomes, were used for gene prediction and validation.

---

## Assembly: From Four Assemblers to One Chromosome Map

The researchers assembled the same long reads separately with four assemblers, NextDenovo, Flye, Canu and Ra, and compared them. **NextDenovo** was the most contiguous, with 51 contigs and a contig N50 of 12.26 Mb (Flye: 184 contigs, 11.84 Mb; Canu: 224, 6.72 Mb; Ra: 119, 3.40 Mb).

Long reads are long but error-prone. After correction with NextPolish using long reads and then short reads, Hymenoptera BUSCO completeness rose **from 86.7% to 97.8%**. Next, a BLAST search checked for contamination. Despite gut removal, one contig contained perilla (*Perilla frutescens*) genes, and 16 contigs contained mitochondrial fragments. These 17 were excluded from chromosome building.

The contigs were placed onto chromosomes with RaGOO, using the Western honey bee's chromosome-level genome Amel_HAv3.1 as a guide. Of the 16 chromosomes, **11 were reconstructed whole from a single contig**, and the rest were joined from 2–5 contigs. Finally, gaps were filled with corrected long reads, reducing 102 gaps (3,324 bases) to **12 gaps (503 bases)**.

---

## Key Findings

### 1. The most contiguous Eastern honey bee genome to date

AcerK1.0 totals about 223 Mbp: **16 chromosomes (217 Mbp)**, four scaffolds not placed on chromosomes (6 Mbp), and a 15,890 bp mitochondrial genome. Chromosomes range from 7.11 Mb to 27.13 Mb (Figure 1).

<figure>
<img src="assets/img/blog/review_paper11_ApisCeranaGenome2025/fig1.jpg" alt="The 16 chromosomes (LG1 to LG16) of the AcerK1.0 assembly with gaps, centromeres, AvaI and AluI sequences, GC content and sequencing depth marked">
<figcaption><strong>Figure 1.</strong> The chromosome-level assembly of <em>Apis cerana</em> (AcerK1.0), LG1 to LG16. Gaps are shown as black lines, centromeres as blue lines, <em>AvaI</em> sequences as green lines and <em>AluI</em> sequences as red triangles; regions with low GC content and Oxford Nanopore (ONT) sequencing depth (maximum depth = 100) are also shown. Source: Lee et al. (2025), <em>Sci. Rep.</em> 15, 26912, Fig. 3. CC BY-NC-ND 4.0.</figcaption>
</figure>

Compared with the four other Eastern honey bee genomes available in NCBI, the differences are clear. Its N50 of **13.39 Mbp** was the longest, and it had the fewest gaps (12 gaps, 503 bases). Next to the 2015 genome (2,431 scaffolds, N50 1.42 Mb, 12,639 gaps), the contrast is stark. Of 5,991 conserved Hymenoptera genes, 5,863 were found complete, for a BUSCO completeness of **97.9%**, just behind the chromosome-level *A. c. cerana* genome FLSBL-2018 published in 2020 (98.0%). The median rate at which RNA-seq reads mapped to the genome was **99.2%**, much higher than the previous genome (94.35%) and slightly higher than FLSBL-2018 (99.15%).

### 2. Centromeres and telomeres come into view

A BLAST search found 627 *AvaI*-like and 842 *AluI*-like sequences. *AvaI* was concentrated mainly on nine chromosomes, and **fluorescence in situ hybridization (FISH)** with an *AvaI* probe on chromosomes from worker eggs showed nine signals matching the prediction (Figure 2), an experimental confirmation of the computed locations. Another difference emerged: the Western honey bee has 26 *AvaI* copies on LG1, while the Eastern honey bee has none there.

<figure>
<img src="assets/img/blog/review_paper11_ApisCeranaGenome2025/fig2.jpg" alt="BLAST hits of AvaI and AluI repeats, a fluorescence in situ hybridization image with an AvaI probe, and the sequence composition of the longest AluI and AvaI arrays">
<figcaption><strong>Figure 2.</strong> Computational and experimental assessment of <em>AvaI</em> and <em>AluI</em>. (a) BLAST search of <em>AvaI</em> and <em>AluI</em> on the AcerK1.0 genome (627 <em>AvaI</em> and 842 <em>AluI</em> after filtering). (b) Fluorescence in situ hybridization (FISH) of the <em>AvaI</em> sequence. (c, d) Sequence composition around the longest <em>AluI</em> (LG2) and <em>AvaI</em> (LG11) arrays; the black line indicates GC%. Source: Lee et al. (2025), <em>Sci. Rep.</em> 15, 26912, Fig. 6. CC BY-NC-ND 4.0.</figcaption>
</figure>

*AluI* was far more conserved, with a single sequence accounting for 69.24% of all copies. The longest *AluI* cluster lay on the short arm of LG2, 44 kb long, and 97.5% of all copies were placed on seven chromosomes. The proportion placed on chromosomes was 11% for Amel_HAv3.1 and 85% for FLSBL-2018.

Long-arm telomeric repeats were found on **14 of the 16 chromosomes**, the same number as Amel_HAv3.1 and 1.8 times FLSBL-2018 (8). The longest was 61.1 kb on LG8. Interestingly, there was not just one telomere motif. **Four types** appeared: chromosomes with TTAGG (often together with TTGGG), chromosomes dominated by CCAGG, which differs by one base, LG16 with a mix of the two, and LG12 with a run of the 17-base repeat (TCAGGTGGGTTCAGGGG)n. This differs from the telomere model proposed for the Western honey bee.

### 3. 94% the same order as the Western honey bee, but 30 inversions

Aligning the two honey bee genomes showed that **94.4% (about 204 Mbp)** of the chromosomal sequence lies in the same order. Within it, **30 inversions** were found; the largest was 1,788 kb on LG7, followed by LG10 (918 kb), LG12 (539 kb) and LG6 (479 kb).

The researchers used PCR to check that these inversions were not assembly errors. Primers targeting inversion boundaries amplified Eastern honey bee DNA but not Western honey bee DNA. For example, a 480 kb inversion on the short arm of LG3 contains 57 genes, including a lysozyme. Compared with the *A. c. cerana* genome FLSBL-2018, differences appeared in large translocations on LG7 and LG12 and in an inversion on LG8, among others.

### 4. Updated repeats and gene catalog

Repetitive sequence made up 11.98% of the genome (26.24 Mb); on chromosomes alone it was 10.64%, higher than reported for the Western honey bee genome (7.50%). The most abundant transposable elements were the Tc1/Mariner family, and 4 kb of SINE elements, not previously reported in Eastern honey bee genomes, were also found. The unplaced scaffolds, by contrast, were 61.02% repeats, so the researchers considered them likely to have arisen from misassembly of unresolved repeats.

Genes were annotated anew. Protein-coding genes increased from 10,719 to **12,645**, and rRNAs from 15 to 331. Of the previous genome's genes, 97.29% were transferred onto the new genome; of the 292 that were not, 70.5% were uncharacterized or low-confidence predicted genes. Functional information was assigned to 91.09% of all genes.

### 5. The lineage of the Korean native honey bee seen through its mitochondrial genome

The mitochondrial genome extracted from the contaminated scaffold is 15,890 bp, contains all 13 protein-coding genes, 22 tRNAs and 2 rRNAs, and is 99.11% identical to the existing reference sequence. In the phylogenetic analysis, Chinese *A. c. cerana* and the Far East populations differentiated independently, and the Far East group split further into Russia (*ussuriensis*), Korea (*koreana*) and Japan (*japonica*). Together with earlier studies, the researchers interpreted this as evidence supporting the genetic independence of *A. c. koreana*.

---

## Significance

If the 2015 genome first provided the Eastern honey bee's gene catalog, AcerK1.0 shows **the structure of the chromosomes** on which those genes sit. A genome joined at the chromosome level is needed to find large structural variants such as inversions and to examine the repetitive structure of centromeres and telomeres. Noting that BUSCO can mistake genuine gene loss during evolution for a quality problem, the researchers proposed the proportion of telomere motifs at chromosome ends as a new metric for assessing genome completeness.

The authors were also clear about the limitations. Some repetitive regions and structural ambiguities remain, requiring further experimental validation or improved long-read technology. Because chromosome placement was guided by the Western honey bee genome, they noted that among the regions differing from FLSBL-2018, parts made of independent contigs, such as the inversion on LG11 and the translocation on LG12, are open to doubt. They also suggested that structural variants and repeats may have contributed to regional adaptation or speciation, but wrote that this remains speculative and must be tested by follow-up studies such as Hi-C, ChIP-seq and RNA-seq.

Even so, AcerK1.0 is a reference point for studying genetic diversity in Korean native honey bee populations, social traits, and structural variants linked to pathogen resistance and overwintering capacity. The raw sequences and the assembled genome are public in NCBI (GCA_029169275.1) for anyone to use.

---

## References

- Lee, J.-H., Kim, B.-J., Han, G., Frunze, O., Nah, G., & Kwon, H. W. (2025). Chromosome level de novo hybrid assembly of Asian honeybee, *Apis cerana koreana*. *Scientific Reports*, 15, 26912. https://doi.org/10.1038/s41598-025-12338-3
- Park, D., Jung, J. W., Choi, B.-S., Jayakodi, M., Lee, J., Lim, J., ... & Kwon, H. W. (2015). Uncovering the novel characteristics of Asian honey bee, *Apis cerana*, by whole genome sequencing. *BMC Genomics*, 16, 1. https://doi.org/10.1186/s12864-014-1206-5
- Wallberg, A., Bunikis, I., Pettersson, O. V., et al. (2019). A hybrid de novo genome assembly of the honeybee, *Apis mellifera*, with chromosome-length scaffolds. *BMC Genomics*, 20, 275. https://doi.org/10.1186/s12864-019-5642-0
- Wang, Z. L., Zhu, Y. Q., Yan, Q., et al. (2020). A chromosome-scale assembly of the Asian honeybee *Apis cerana* genome. *Frontiers in Genetics*, 11, 279. https://doi.org/10.3389/fgene.2020.00279
