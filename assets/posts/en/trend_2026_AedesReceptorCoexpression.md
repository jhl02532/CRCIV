# Many Receptors in One Neuron: An Odorant Receptor Map of the Dengue Mosquito Redrawn from 46,000 Antennal Neurons

*Aedes aegypti* is a tropical mosquito that specializes in biting humans and is the primary vector of dengue, Zika, chikungunya and yellow fever viruses. Biting females rely heavily on their sense of smell to find humans. Odors are captured by receptors on **olfactory sensory neurons (OSNs)** scattered across the antennae and other organs.

The principle established in vinegar flies and mice is "one odor-tuning receptor per neuron." Neurons that express the same receptor converge on the same glomerulus in the brain. But recent reports of neurons in *Ae. aegypti* that coexpress several receptors left open the question of how far, and in what way, the mosquito departs from this rule.

A team led by Elisha David (first author) and Carolyn S. McBride (both corresponding authors) at the Princeton Neuroscience Institute and Department of Molecular Biology, Princeton University, USA, answered this question by sequencing the transcriptomes of **46,073** nuclei from female antennal neurons. According to the paper, published in *Nature Communications* in August 2026, half of all olfactory neuron subtypes coexpressed multiple receptors, but almost exclusively receptors from the same family. The team also documented **multi-expression**, in which one receptor appears in multiple neuron subtypes.

> **David, E., dos Anjos, V. L., Kotb, S. M., Edwards, M., Metz, H. C., Tian, D., Zhao, Z., Zung, J. L., Rose, N. H., & McBride, C. S. (2026).** Odorant receptor coexpression and multi-expression in the dengue mosquito. *Nature Communications*, 17, 9828. https://doi.org/10.1038/s41467-026-76682-2

---

## Background

Insect olfactory neurons mainly use two receptor families. **Odorant receptors (ORs)** form complexes with the coreceptor Orco, and **ionotropic receptors (IRs)** with one or more of the coreceptors Ir25a, Ir8a and Ir76b. The olfactory system of *Ae. aegypti* is thought to include 60–80 neuron subtypes, most of them housed on the antenna.

Previously published single-nucleus RNA sequencing data from olfactory tissues (Herre et al., 2022) suggested that many of these subtypes coexpress multiple receptors, both within and across families. Cross-family coexpression was confirmed by RNA in situ hybridization in two cell types on the maxillary palp. On the antenna, however, where most subtypes are housed, separating individual subtypes is much harder, so it remained unclear how common coexpression is.

**Research question**: Which receptors does each olfactory neuron subtype on the female antenna express? How common is coexpression, and does it occur within or across families? How did it arise?

---

## Study Design: An Antennal Map Read from Neuronal Nuclei Alone

The researchers built genetic tools that label the nuclear envelope of all neurons with GFP, sorted neuronal nuclei by fluorescence-activated sorting (FACS), and performed single-nucleus RNA sequencing (10x Genomics). The samples were antennal flagella of non-blood-fed females 5–7 days after eclosion. After filtering, 46,073 nuclei remained, equivalent to 23-fold coverage of the ~2,000 neurons on a single antenna.

Receptor expression was called using a threshold on between-cluster expression differences (log2FC′), and coexpression was further confirmed by correlated expression at the level of single neurons.

---

## Validation: Genetic Labeling and RNA In Situ Hybridization

Using CRISPR/Cas9, the researchers generated lines in which the transcription factor QF2 was inserted into the *Or4* and *Or103* loci, labeled the neurons with GFP and counted the labeled glomeruli in the brain's antennal lobe. They also carried out three multiplex RNA in situ hybridization experiments on antennae of 12-day-old females, with images scored by a researcher blind to the expected outcome.

---

## Key Findings

### 1. ORs and IRs rarely mix

Of the 52 major clusters in the full dataset, 47 were olfactory neurons. The coreceptor *Ir25a* was expressed in 21 of 31 orco+ clusters and in all orco− clusters.

Yet only 1 of the 21 orco+/Ir25a+ clusters expressed ligand-specific receptors from both the OR and IR families at appreciable levels (Figure 1, cluster 46). In the remaining 20, IR transcripts were at background levels. While not ruling out that very low IR expression might be functional, the researchers proposed that in most orco+ neurons *Ir25a* has a function other than odor tuning.

<figure>
<img src="assets/img/blog/trend_2026_AedesReceptorCoexpression/fig1.jpg" alt="Models of receptor expression in mosquito olfactory neurons, the nuclear GFP labeling strategy, a UMAP of 46,073 antennal neuron nuclei, and bar plots of the most highly expressed OR and IR in each cluster">
<figcaption><strong>Figure 1.</strong> Segregation of ligand-specific ORs and IRs across female antennal neurons. (A) Three models of receptor expression in mosquito olfactory sensory neurons (OSNs): canonical expression of one receptor per neuron (left), within-family coexpression (middle), and cross-family coexpression (right). Orco and Irco are the conserved coreceptors of the OR and IR families. (B) Transgenic strategy used to express nuclear membrane-bound GFP in neurons for targeted single-nucleus RNA sequencing, and a confocal image of a labeled nucleus (scale bar, 1 μm). (C) Annotated UMAP of 46,073 nuclei from female antennal neurons (52 major clusters). OSN cluster colors reflect on/off expression of <em>orco</em>, <em>Ir8a</em> and <em>Ir76b</em>. (D) The most highly expressed ligand-specific OR (top) or IR (bottom) in each OSN cluster. Only cluster 46 (purple) expresses substantial levels of both an OR and an IR. Cluster 20 (gray) expresses neither ORs nor IRs, but an ammonium transporter. The dashed line shows the mean for mechanosensory neurons. Source: David et al. (2026), <em>Nat. Commun.</em> 17, 9828, Fig. 1. CC BY-NC-ND 4.0.</figcaption>
</figure>

### 2. Even heat and humidity sensors numbering 1–3 per antenna were resolved

Reclustering 589 nuclei expressing *Ir93a* revealed 12 candidate subtypes of thermo- and hygrosensory neurons. In all but one of these 12 clusters, the number of nuclei ranged from 25 to 75, consistent with cell types comprising just 1–3 cells per antenna.

### 3. Half of orco− neurons express multiple IRs

Reanalysis of the orco− clusters yielded 20 subtypes, a number that agreed well with recently reported counts of antennal lobe glomeruli. Nine subtypes expressed a single ligand-specific IR and 10 expressed two or more. The remaining subtype expressed the ammonium transporter *Amt* instead of an IR. The researchers highlighted these neurons because ammonia is a key host odorant that, together with lactic acid and carbon dioxide, attracts biting females.

### 4. orco+ neurons: coexpression and multi-expression

On the orco+ side, 40 clusters emerged, which the researchers treated as 37 subtypes after merging pairs that expressed the same receptors. Almost all subtypes expressed at least one OR, and about half expressed several.

There was also multi-expression, in which the same receptor appears in multiple subtypes. *Or103*, for example, was expressed in three subtypes: alone in cluster 34, with *Or125* in cluster 33, and with *Or108*, *Or114* and *Or115* in cluster 16. In total, 8 of 63 antennal ORs were multi-expressed, and 13 of the 37 orco+ subtypes carried at least one such receptor, meaning that about one third of orco+ olfactory neurons were affected.

If the sequencing results were right, *Or4* neurons should project to 1 glomerulus and *Or103* neurons to 3, and this is what was observed (Figure 2E, F). In situ hybridization likewise revealed cells expressing all of *Or4*, *Or71* and *Or47*, and cells expressing *Or71* or *Or47* without *Or4*, in the proportions expected from the sequencing data.

<figure>
<img src="assets/img/blog/trend_2026_AedesReceptorCoexpression/fig2.jpg" alt="UMAP of orco+ olfactory neuron clusters, a heatmap of receptor expression by cluster, a schematic of coexpression and multi-expression, and GFP staining of antennal lobe glomeruli targeted by Or4 and Or103 neurons">
<figcaption><strong>Figure 2.</strong> OR coexpression and multi-expression across orco+ olfactory neurons. (A) Annotated UMAP showing reclustering of 28,807 nuclei from orco+ clusters. (B) Differential expression of ligand-specific receptors across 37 major clusters. All ORs, IRs and GRs with log2FC′ > 0.3 in any cluster are shown; pink names/boxes highlight multi-expressed ORs. Clusters 15 + 37, 21a + 21b and 24 + 21c were merged because they express the same receptors. (C) Complex pattern of coexpression and multi-expression across four example OSN subtypes. (D) OSNs project axons to antennal lobe glomeruli according to subtype. Data in (B) indicate that <em>Or4</em> and <em>Or103</em> are expressed in 1 and 3 OSN subtypes, respectively. (E, F) Antibody stainings of the GFP-expressing axons of <em>Or4</em> (E) and <em>Or103</em> (F) neurons in the adult female antennal lobe. Yellow arrowheads mark target glomeruli. All five animals examined for each construct showed bright labeling in 1 (<em>Or4</em>) or 3 (<em>Or103</em>) glomeruli; one <em>Or103</em>>cd8GFP female showed faint labeling of a fourth glomerulus. Source: David et al. (2026), <em>Nat. Commun.</em> 17, 9828, Fig. 4. CC BY-NC-ND 4.0.</figcaption>
</figure>

### 5. Coexpression by descent and coexpression by co-option

All 20 coexpressed IRs were closely related and located in the same genomic cluster. The researchers identified recent tandem gene duplication, in which new copies inherit the same regulatory elements, as the major driver, and called this coexpression "by descent."

ORs were more complicated. ORs expressed in only one subtype were usually close relatives and physical neighbors. Multi-expressed ORs, by contrast, were rarely located in the same genomic cluster as their partners, and their phylogenetic distances to partners were bimodal, either close or distant. The researchers proposed that when a preexisting receptor is recruited into another neuron subtype, through the evolution of regulatory elements or the birth of a new cell type, multi-expression and coexpression between distant relatives arise together, and they called this coexpression "by co-option."

---

## Significance

Across all ~60 olfactory neuron subtypes on the antenna, cross-family OR+IR coexpression was an exception rather than a new rule. It occurred in just one antennal subtype, plus the two cells previously documented on the maxillary palp, and the vinegar fly antenna likewise houses a single subtype with both ORs and IRs. Within-family coexpression, by contrast, occurred in about half of all subtypes.

Noting that the few cases of coexpression in *Drosophila* show the same two signatures, the researchers proposed that the two species lie at different positions along a continuum likely to encompass most insects. They argued that coexpression by descent involves receptors with similar tuning and, in light of modeling work, is broadly compatible with efficient odor coding. Coexpression between distant relatives, in contrast, may serve robust detection of stereotyped odor blends of biological importance against background noise. They left these ideas to be tested in future work.

The researchers also stated the limitations clearly. Only some calls were confirmed by genetic labeling and in situ hybridization; the remaining calls are based on single-nucleus data alone. Transcripts detected in nuclei might not be translated, and transcriptional readthrough of the kind reported in *Drosophila* and ants can produce spurious coexpression among tandem receptors. No signatures of this were seen in these data, but some uncertainty remains. Three-prime sequencing misses genes carried on a single transcript, as can occur in *Anopheles* mosquitoes. The researchers noted that calls involving receptors in the same tandem array need further confirmation. Whether coexpressed receptors are functional, and how they interact to define a neuron's odor tuning, also remain to be determined. The raw data (NCBI SRA PRJNA1138769) and analysis code are publicly available.

---

## Connection to Our Research

The lab has studied *Ae. aegypti* odorant receptors at the level of the genome and of whole organs. Bohbot et al. (2007), co-authored by Prof. Hyung Wook Kwon, identified 131 candidate receptors in the genome and used RT–PCR to examine their expression in adult antennae, proboscis and maxillary palps and in larval antennae. The present study resolves receptor expression on the antenna of the same species to the level of neuron subtypes, providing a reference for checking which receptors are expressed in which neurons, and alongside which other receptors.

The lab has also studied the function of AaOr8 and AaOr49, which are expressed in the stylet and maxillary palp, by expressing each receptor together with Orco in cells (Jung et al., 2015; Frunze et al., 2024). The new map covers only the antenna and does not include these organs. As the researchers point out, however, how coexpressed receptors interact is still unknown, so when responses measured one receptor at a time are related to odor detection by neurons, receptors coexpressed in the same neuron need to be kept in mind.

---

## References

- David, E., dos Anjos, V. L., Kotb, S. M., Edwards, M., Metz, H. C., Tian, D., Zhao, Z., Zung, J. L., Rose, N. H., & McBride, C. S. (2026). Odorant receptor coexpression and multi-expression in the dengue mosquito. *Nature Communications*, 17, 9828. https://doi.org/10.1038/s41467-026-76682-2
- Herre, M., et al. (2022). Non-canonical odor coding in the mosquito. *Cell*, 185, 3104–3123.e28. https://doi.org/10.1016/j.cell.2022.07.024
- Benton, R., et al. (2025). An integrated anatomical, functional and evolutionary view of the *Drosophila* olfactory system. *EMBO Reports*, 26, 3204–3225. https://doi.org/10.1038/s44319-025-00476-8
- Lienkaemper, C., Younger, M. A., & Ocker, G. K. (2025). When noncanonical olfaction is optimal. *Proceedings of the National Academy of Sciences of the USA*, 122, e2508439122. https://doi.org/10.1073/pnas.2508439122
- Bohbot, J., Pitts, R. J., Kwon, H.-W., Rützler, M., Robertson, H. M., & Zwiebel, L. J. (2007). Molecular characterization of the *Aedes aegypti* odorant receptor gene family. *Insect Molecular Biology*, 16(5), 525–537. https://doi.org/10.1111/j.1365-2583.2007.00748.x
- Jung, J. W., Baeck, S.-J., Perumalsamy, H., Hansson, B. S., Ahn, Y.-J., & Kwon, H. W. (2015). A novel olfactory pathway is essential for fast and efficient blood-feeding in mosquitoes. *Scientific Reports*, 5, 13444. https://doi.org/10.1038/srep13444
- Frunze, O., Lee, D., Lee, S., & Kwon, H. W. (2024). A single mutation in the mosquito (*Aedes aegypti*) olfactory receptor 8 causes loss of function to 1-octen-3-ol. *Insect Biochemistry and Molecular Biology*, 167, 104069. https://doi.org/10.1016/j.ibmb.2023.104069
