# Genes That Make No Protein: Long Non-Coding RNAs in Two Honey Bee Genomes and Clues to Viral Infection

When we think of genes, we usually picture blueprints for proteins. Yet when genomes are read, much of the DNA turns out to be transcribed into RNA, and only a small part of it codes for proteins. In the human genome, evolutionarily conserved protein-coding sequence makes up less than 2%. Among the remaining RNAs, those longer than 200 nucleotides are called **long non-coding RNAs (lncRNAs)**.

LncRNAs were once regarded as meaningless noise, but they are now known to regulate chromatin and histones, take part in transcription and later processing steps, and be associated with diseases such as cancer, Alzheimer's disease and AIDS. They are also often expressed only in particular tissues or developmental stages.

The honey bee is an important model for studying social behavior, disease transmission and development. According to the authors, however, only four lncRNAs had been characterized in the western honey bee (*Apis mellifera*) at the time, and no study had surveyed honey bee lncRNAs at the genome level. This study systematically identified **lincRNAs**, which lie between genes, from RNA-sequencing data of the Asian honey bee (*Apis cerana*) and the western honey bee, and singled out candidates whose expression changes during viral infection.

> **Jayakodi, M., Jung, J. W., Park, D., Ahn, Y.-J., Lee, S.-C., Shin, S.-Y., Shin, C., Yang, T.-J., & Kwon, H. W. (2015).** Genome-wide characterization of long intergenic non-coding RNAs (lincRNAs) provides new insight into viral diseases in honey bees *Apis cerana* and *Apis mellifera*. *BMC Genomics*, 16, 680. https://doi.org/10.1186/s12864-015-1868-7

---

## Background

LncRNAs are classified by their position in the genome: those transcribed from the opposite strand of a protein-coding gene, those lying within a gene's introns, and **long intergenic non-coding RNAs (lincRNAs)**, which arise from the space between two genes. Genome-wide lncRNA surveys had been carried out in human, mouse, zebrafish, fruit fly, nematode and yeast, among others, and in mammals many lncRNAs were expressed at low levels and in a tissue-dependent manner.

The four lncRNAs previously reported in honey bees (two from the adult brain and two from larval ovaries) were all intronic and natural antisense types. The genome of the western honey bee was published in 2006, and that of the Asian honey bee was released recently through a genome project in which the lab took part (Park et al., 2015), providing a basis for comparing the two sister species.

**Research question**: How many lincRNAs do the two honey bee genomes contain, and what are their features? How are they expressed across tissues? Are any lincRNAs associated with viral infection?

---

## Data: Two Honey Bees, Different Starting Points

For the Asian honey bee, the researchers used Illumina RNA-sequencing data from six tissues (antenna, brain, hypopharyngeal gland, gut, fat body and venom gland) generated for the genome project, and added newly generated data from larvae and from bees infected or not infected with Sacbrood virus (SBV), about 694 million reads in total. For the western honey bee, they retrieved 119,959 transcripts from a public database, assembled separately for each of seven tissues (testes, antennae, embryo, brain and ovary, larvae, abdomen and ovary).

---

## Methods: Filtering Step by Step

The researchers built a lincRNA prediction pipeline by modifying protocols from earlier studies (Figure 1). For the Asian honey bee, they started from 24,529 transcripts assembled by aligning reads to the reference genome.

1. They kept only transcripts at least 200 bp long with open reading frames (ORFs) of no more than 100 amino acids (19,916 transcripts).
2. They removed transcripts similar to known protein sequences (9,373 transcripts).
3. They filtered out transcripts with coding potential using the Coding Potential Calculator (CPC).
4. They removed housekeeping RNAs such as tRNAs and rRNAs, and transcripts derived from mitochondria (7,969 transcripts).
5. Using the genome annotation, they selected only those located between two genes as lincRNAs.

<figure>
<img src="assets/img/blog/review_2015_HoneyBeeLincRNA/fig1.jpg" alt="Diagram of the pipeline that filters western and Asian honey bee transcripts step by step to select lincRNAs">
<figcaption><strong>Figure 1.</strong> Schematic diagram of the bioinformatics pipeline for lincRNA prediction. Transcripts of <em>A. mellifera</em> (left) and <em>A. cerana</em> (right) are reduced through step-wise <em>in silico</em> filters (ORF and length, protein-coding sequences, coding potential, housekeeping RNAs and mitochondrion-derived transcripts). In the end, 1,514 lincRNAs remained in <em>A. mellifera</em> and 2,470 in <em>A. cerana</em>. Source: Jayakodi et al. (2015), <em>BMC Genomics</em> 16, 680, Fig. 1. CC BY 4.0.</figcaption>
</figure>

Because the western honey bee data had been assembled separately for each tissue, the same lincRNA could appear in several tissues. The researchers mapped 13,775 candidates to the genome and merged those clustered at the same locus. In the Asian honey bee, they selected 22 lincRNAs and checked them by RT-PCR in six tissues; the results were largely consistent with the RNA-sequencing data.

---

## Key Findings

### 1. 2,470 lincRNAs in the Asian honey bee, 1,514 in the western honey bee

The researchers identified **2,470 lincRNAs** from 2,376 loci in the Asian honey bee (average length 1,011 bp) and **1,514** in the western honey bee (average 790 bp). Most consisted of a single exon (84% in *A. cerana*, 77% in *A. mellifera*), and more than 85% of *A. cerana* lincRNAs were shorter than 2 kb. Repeat content was low, and simple repeats dominated what repeats there were.

### 2. Unlike those of other organisms, but alike between the two honey bees

Only 2.6–8.7% of *A. cerana* lincRNAs showed sequence similarity to lncRNAs of fruit fly, nematode, chicken, cow or human, and fewer than 2% of *A. mellifera* lincRNAs did. Between the two honey bees, the picture was different. Ninety-five percent of *A. cerana* lincRNAs (2,360) aligned to the *A. mellifera* genome, and 95% of *A. mellifera* lincRNAs (1,453) aligned to the *A. cerana* genome. The remaining 5% that did not align may be specific to each species. Exons were more conserved than introns.

### 3. Far more tissue-specific than mRNAs

When lincRNA expression was compared across seven tissues of the Asian honey bee, only 4.6% were expressed in all seven tissues, and **464** were tissue-specific, especially in the fat body and antenna. By contrast, only 2.3% of mRNAs were tissue-specific, and more than 54% were expressed in all seven tissues. In the western honey bee, **863 lincRNAs (57%)** were found in only one tissue; of these, 45% came from the ovary assembly and 20% from the brain and ovary assembly. Because the fat body is a center of energy metabolism and hormone signaling, the researchers speculated that lincRNAs there may be involved in metabolic pathways.

### 4. LincRNAs that change upon viral infection

Comparing data from SBV-infected and uninfected Asian honey bees, the researchers found 15 lincRNAs with significantly different expression. When these were checked by quantitative PCR in adults and larvae, **11** agreed with the sequencing results. One of them (AC_lincRNA.3472.1) was reduced in infected bees, and the rest were increased.

To see whether this was specific to SBV, the researchers also measured the same 11 lincRNAs in western honey bees infected with deformed wing virus (DWV). **Ten** showed a similar expression pattern, including the down-regulated AC_lincRNA.3472.1 (Figure 2). The researchers regarded these 10 as virus-specific lincRNAs and deposited them in GenBank.

<figure>
<img src="assets/img/blog/review_2015_HoneyBeeLincRNA/fig2.jpg" alt="Bar graphs of the relative expression of 10 virus-specific lincRNAs in SBV-infected adults, SBV-infected larvae and DWV-infected adults">
<figcaption><strong>Figure 2.</strong> Differential expression of virus-specific lincRNAs. Relative expression of lincRNAs in SBV- and DWV-infected bees compared with uninfected controls. Quantification was carried out with StepOne Plus software, and results were normalized to the validated control gene actin using the ΔΔCt method. SBV-infected samples were collected from <em>A. cerana</em> and DWV-infected samples from <em>A. mellifera</em>. Source: Jayakodi et al. (2015), <em>BMC Genomics</em> 16, 680, Fig. 5. CC BY 4.0.</figcaption>
</figure>

These lincRNAs were 322–813 bp long. Although they were found in the Asian honey bee, they were also present in the western honey bee genome with 91–96% identity. Yet they were not found in any tissue transcriptome of healthy western honey bees. The researchers saw this as supporting the idea that these lincRNAs are expressed only upon viral infection in both honey bee species.

---

## Significance

This study built genome-wide catalogs of lincRNAs for two sister species of honey bee and made their sequences and annotations available in a public database and GenBank. The researchers expected these catalogs to serve as a starting point for finding lincRNAs related to development, hormone signaling and disease resistance. The 10 lincRNAs that responded to two different viruses across two species are a clue that a subset of lncRNAs may play important roles in viral infection in general.

The researchers also stated the limitations. Because the data came from poly-A-based, non-strand-specific sequencing, they do not include non-polyadenylated, antisense or intronic lncRNAs. Because UTR annotation in the honey bee genomes is limited, some lincRNAs may span the UTRs of neighboring genes. Expression levels could not be calculated for the western honey bee because its data were produced with long-read technology, and the larger number of tissue-specific lincRNAs in the western honey bee may reflect unequal sequencing depth and assembly across tissues. Above all, what specific roles lincRNAs play in virus–host interactions remains for future research.

This paper came shortly after the lab sequenced the Asian honey bee genome, and used that genome to compare the two honey bees beyond their protein-coding genes. The new Asian honey bee RNA-sequencing data (NCBI SRA SRR1653580, SRR1653592, SRR1653605) and the lincRNA catalogs are publicly available.

---

## References

- Jayakodi, M., Jung, J. W., Park, D., Ahn, Y.-J., Lee, S.-C., Shin, S.-Y., Shin, C., Yang, T.-J., & Kwon, H. W. (2015). Genome-wide characterization of long intergenic non-coding RNAs (lincRNAs) provides new insight into viral diseases in honey bees *Apis cerana* and *Apis mellifera*. *BMC Genomics*, 16, 680. https://doi.org/10.1186/s12864-015-1868-7
- Park, D., Jung, J. W., Choi, B.-S., Jayakodi, M., Lee, J., Lim, J., et al. (2015). Uncovering the novel characteristics of Asian honey bee, *Apis cerana*, by whole genome sequencing. *BMC Genomics*, 16, 1. https://doi.org/10.1186/1471-2164-16-1
- Honeybee Genome Sequencing Consortium (2006). Insights into social insects from the genome of the honeybee *Apis mellifera*. *Nature*, 443, 931–949. https://doi.org/10.1038/nature05260
- Elsik, C. G., Worley, K. C., Bennett, A. K., Beye, M., Camara, F., Childers, C. P., et al. (2014). Finding the missing honey bee genes: lessons learned from a genome upgrade. *BMC Genomics*, 15, 86. https://doi.org/10.1186/1471-2164-15-86
- Humann, F. C., Tiberio, G. J., & Hartfelder, K. (2013). Sequence and expression characteristics of long noncoding RNAs in honey bee caste development – potential novel regulators for transgressive ovary size. *PLoS ONE*, 8(10), e78915. https://doi.org/10.1371/journal.pone.0078915
