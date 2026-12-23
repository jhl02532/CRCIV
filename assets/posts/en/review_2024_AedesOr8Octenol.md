# A Single Amino Acid Makes the Difference: How the Mosquito Odorant Receptor Or8 Loses Its Response to 1-Octen-3-ol

Mosquitoes find people mostly by smell. Humans and other animals release a large number of volatile compounds, and among them **1-octen-3-ol (octenol)** is a classic odorant that, together with carbon dioxide, attracts blood-feeding insects. Females of the yellow fever mosquito *Aedes aegypti*, which transmits dengue, Zika, chikungunya and yellow fever, detect this odor with **odorant receptor 8 (AaOr8)**.

In 2015 our laboratory reported that AaOr8 is found not only in the maxillary palps beside the antennae but also at the tip of the stylet that pierces the skin, and that it is needed for mosquitoes to find blood vessels under the skin quickly. So how exactly does this receptor hold an octenol molecule? And which part of the receptor would have to change for a mosquito to miss this odor?

In this study, the authors built a three-dimensional model of AaOr8 on the computer to predict where octenol binds, then changed the amino acids at that site one at a time, expressed the altered receptors in human cells and compared their responses. **Replacing a single amino acid, the glutamate at position 59, with alanine lowered the receptor's octenol response to the level of cells without Or8.**

> **Frunze, O., Lee, D., Lee, S., & Kwon, H. W. (2024).** A single mutation in the mosquito (*Aedes aegypti*) olfactory receptor 8 causes loss of function to 1-octen-3-ol. *Insect Biochemistry and Molecular Biology*, 167, 104069. https://doi.org/10.1016/j.ibmb.2023.104069

---

## Background

Insect odorant receptors (Ors) cross the membrane seven times, like mammalian odorant receptors, but they sit upside down (with the N-terminus inside the cell) and are not G protein-coupled receptors. Instead, they pair with the co-receptor **Orco** to form cation channels. When an odor molecule binds the Or, the channel opens and ions such as calcium flow into the cell.

Octenol exists as two mirror-image enantiomers with carbon 3 as the chiral center. Earlier work showed that AaOr8 selectively detects the (R)-(−) enantiomer. Or8 also detects octenol in *Toxorhynchites*, a mosquito genus that does not feed on blood, suggesting that it is a highly conserved receptor in mosquitoes. Yet the molecular rules by which AaOr8 selects its ligands remained poorly understood compared with mammalian receptors.

One obstacle is that three-dimensional structures of insect receptors are very scarce. The first cryo-electron microscopy structure of an insect Orco, from the fig wasp *Apocrypta bakeri* (PDB 6c70), has served as the main template for modeling insect receptors.

**Research question**: Which amino acids of AaOr8 make direct contact with octenol? Does changing a single one of them alter the receptor's octenol response?

---

## The Receptor in the Computer: Homology Modeling and Docking

The authors compared the amino acid sequence of AaOr8 with known structures to find the best template. The highest-scoring hit was the *A. bakeri* Orco structure (6c70), with 21.6% sequence identity. They built an AaOr8 model on this template, minimized its energy and searched for sites where ligands could fit.

Five octenol-like ligands were chosen. All carry the same functional group (a hydroxyl group, –OH) and have 6 to 8 carbon atoms, but their carbon chains differ in shape. Besides (R)-(−)-octenol, the set included a saturated ring (cyclohexanol), an aromatic ring (4-methylphenol), a linear chain (1-hexanol) and a branched chain (2-ethyl-1-hexanol), to probe the receptor's selectivity. Docking was performed with Surflex-dock in the SYBYL package, and the binding free energy and hydrogen-bond distances of the best-fitting poses were calculated.

---

## Testing in Cells: Mosquito Receptors in Human Cells

The authors extracted RNA from the stylets and heads of laboratory-reared, insecticide-susceptible *Ae. aegypti* females and cloned the *AaOr8* and *AaOrco* genes. They then made three mutants in which each of three amino acids in the first transmembrane domain (TMD1), predicted by docking, was replaced with alanine: **Arg56Ala, Glu59Ala and Asp62Ala**.

Wild-type or mutant AaOr8 was expressed together with AaOrco in human embryonic kidney cells (HEK-293), and calcium influx into the cells was recorded with the fluorescent calcium dye Fluo-4 under a confocal microscope. Octenol was applied at five concentrations from 10⁻⁶ M to 10⁻² M, and a calcium ionophore was added at the end to give each cell's maximum response as a reference. logEC50 values were obtained from the concentration–response curves and compared with the Kruskal–Wallis test.

---

## Key Findings

### 1. A binding site with two pockets

In the model, the binding site looked like a sack with a region on each side. The **small pocket** is surrounded by Arg56, Arg61, Arg144, Glu59, Glu128, Asp62 and Asn127, while the **large pocket** in front of it is surrounded by Phe320, Phe325, Phe328, Asp321 and Lys324 and is more hydrophobic than the small pocket. The authors considered the large pocket less favorable for ligands carrying hydroxyl groups.

### 2. All five ligands dropped "anchor" on the same three amino acids

In docking, all five ligands sat in the same position in the same way. The hydroxyl head settled in the small pocket like an anchor and formed two or three hydrogen bonds with **Arg56, Glu59 and Asp62**. These hydrogen bonds kept the hydrocarbon tail from reaching deep into the large pocket. Binding free energies were −34.31 kcal/mol for (R)-(−)-octenol, −34.34 for 2-ethyl-1-hexanol, −31.10 for cyclohexanol, −31.07 for 4-methylphenol and −28.96 for 1-hexanol. In the model with Glu59 changed to alanine, octenol could not form a hydrogen bond in the small pocket and failed to dock.

### 3. The wild-type receptor responded to octenol in a concentration-dependent manner

HEK-293 cells without AaOr8 responded to none of the buffer, the Orco agonist VUAA1 or octenol. Cells expressing AaOr8 together with AaOrco did not respond to the buffer but did respond to VUAA1 and octenol. The octenol response increased with concentration between 10⁻⁵ M and 10⁻³ M, with a logEC50 of **−4.215 M**.

### 4. One amino acid brought the response down to the level of Orco alone

All three mutants responded more weakly than the wild type, and their logEC50 values shifted significantly toward higher concentrations (Kruskal–Wallis p < 0.05): −3.25 M for Arg56Ala and −2.93 M for Asp62Ala. The largest change was in **Glu59Ala**, whose logEC50 moved from −4.215 to **−2.351 M**, close to that of cells expressing Orco alone (−2.418 M). All three amino acids contribute to the octenol response, but substituting Glu59 alone caused the clearest loss of response.

This paper is under publisher copyright, so no figures are reproduced here. The docking poses of the five ligands and the Glu59Ala model can be seen in [Figure 4 of the original article](https://doi.org/10.1016/j.ibmb.2023.104069), and the concentration–response curves for the wild type and the three mutants in [Figure 6 of the original article](https://doi.org/10.1016/j.ibmb.2023.104069).

---

## Significance

By linking a computer model with cell experiments, this study showed that Arg56, Glu59 and Asp62 in the first transmembrane domain of AaOr8 are important for the octenol response. In particular, changing Glu59 alone left the receptor barely responsive to octenol. The authors speculated that the Glu59Ala substitution may alter the protein's fold and lock the receptor into a closed configuration. They also proposed that genetic disruption, including targeted modification of odorant receptor genes, could be used to reduce mosquito bites.

The authors were clear about the limitations. Point-mutation experiments alone cannot reveal the exact mechanism, because it is hard to tell whether a lost response comes from a change in the binding site itself or from a change in the protein's fold. Current software cannot handle simultaneous binding of agonists and allosteric modulators in the Or–Orco complex, so only monomeric AaOr8 was modeled; the authors noted that this could explain differences between calculated binding energies and the cell experiments. Above all, because insect receptor structures are scarce, the model had to be built on a template of low sequence identity (6c70), and the authors stressed the need for caution against errors in in silico experiments that rely on predicted models.

The authors expect that extending this molecular understanding to the pharmacological, physiological and behavioral levels could lead to next-generation chemicals that modify mosquitoes' neurosensory activity and interfere with odor-driven behavior. This paper carries our laboratory's 2015 finding that the stylet AaOr8 is needed for blood feeding down to the level of the amino acids with which the receptor holds an odor molecule.

---

## References

- Frunze, O., Lee, D., Lee, S., & Kwon, H. W. (2024). A single mutation in the mosquito (*Aedes aegypti*) olfactory receptor 8 causes loss of function to 1-octen-3-ol. *Insect Biochemistry and Molecular Biology*, 167, 104069. https://doi.org/10.1016/j.ibmb.2023.104069
- Jung, J. W., Baeck, S.-J., Perumalsamy, H., Hansson, B. S., Ahn, Y.-J., & Kwon, H. W. (2015). A novel olfactory pathway is essential for fast and efficient blood-feeding in mosquitoes. *Scientific Reports*, 5, 13444. https://doi.org/10.1038/srep13444
- Bohbot, J. D., & Dickens, J. C. (2009). Characterization of an enantioselective odorant receptor in the yellow fever mosquito *Aedes aegypti*. *PLoS ONE*, 4, e7032. https://doi.org/10.1371/journal.pone.0007032
- Bohbot, J., Pitts, R. J., Kwon, H.-W., Rützler, M., Robertson, H. M., & Zwiebel, L. J. (2007). Molecular characterization of the *Aedes aegypti* odorant receptor gene family. *Insect Molecular Biology*, 16, 525–537. https://doi.org/10.1111/j.1365-2583.2007.00748.x
- Butterwick, J. A., del Mármol, J., Kim, K. H., Kahlson, M. A., Rogow, J. A., Walz, T., & Ruta, V. (2018). Cryo-EM structure of the insect olfactory receptor Orco. *Nature*, 560, 447–452. https://doi.org/10.1038/s41586-018-0420-8
