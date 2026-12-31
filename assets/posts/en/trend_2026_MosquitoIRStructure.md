# How an Acid Odor Opens the Channel: Cryo-EM Structures of the Malaria Mosquito Ionotropic Receptor IR8a–IR75k

One of the odor cues mosquitoes use to find people is the acids released from skin. Human and animal body odor contains many carboxylic acids of different molecular weights, and mosquitoes detect them with olfactory neurons on their antennae. The receptors that catch these acids are not the familiar odorant receptors (ORs) but a different family, the **ionotropic receptors (IRs)**.

IRs detect carboxylic acids and amines as well as moisture and temperature cues, and they drive critical behaviours such as mosquito host seeking. Yet how these receptors pick out particular odor molecules, and how the channel opens once an odor has bound, had not been clear at the structural level.

A team led by Li Xu (first author; co-first authors Xin Wang and Xuebo Quan) and Xiaojing Pan at the Institute of Bio-Architecture and Bio-Interactions (IBABI), Shenzhen Medical Academy of Research and Translation (SMART), China, together with Feng Liu and Kai Huang at Shenzhen Bay Laboratory (the three corresponding authors), solved cryo-electron microscopy (cryo-EM) structures of **IR8a–IR75k**, a carboxylic acid-sensing receptor complex from the malaria mosquito *Anopheles stephensi*, in four states. Researchers from Westlake University also took part. According to the paper, published online in *Nature* in October 2026, when an odor molecule closes the binding domain of IR75k, the movement is relayed like a lever to the transmembrane domain and the channel widens.

> **Xu, L., Wang, X., Quan, X., Ferguson, S. T., Liu, D., Chen, J., Wang, S., Liang, S., Huang, G., Huang, K., Liu, F., & Pan, X. (2026).** Structural basis of ligand recognition and gating in mosquito IRs. *Nature*, 659, 1165–1173. https://doi.org/10.1038/s41586-026-11239-3

---

## Background

Insect IRs are a receptor family that branched off from the same lineage as vertebrate ionotropic glutamate receptors (iGluRs), and they were reported as chemosensory receptors in *Drosophila* (Benton et al., 2009). They work as complexes in which an odor-tuning, ligand-specific IR pairs with a coreceptor such as IR8a or IR25a. In mosquitoes, *Aedes aegypti* has been reported to detect acidic volatiles in human odor through the IR8a pathway (Raji et al., 2019).

The complex the researchers chose, IR8a–IR75k, is a carboxylic acid detector in *An. stephensi*. The authors noted that although IRs are essential for insect olfaction, the structural mechanisms underlying ligand specificity and channel activation remained unclear.

**Research question**: How do mosquito IRs discriminate and bind odor molecules? Once an odor binds, how is that signal turned into the opening of the ion channel?

---

## Study Design: Structures in Four States

The researchers expressed the IR8a–IR75k complex in human cells (HEK293F), purified it, and captured four states by cryo-EM: the ligand-free full-length closed state (apo), the nonanoic acid-bound full-length open state, and the extracellular domains (ECDs) bound to nonanoic acid and to octanoic acid. According to the Extended Data figure legends, the final maps reached resolutions of 3.16 Å (apo), 2.36 Å (nonanoic acid-bound), 2.55 Å (octanoic acid-bound) and 3.33 Å (nonanoic acid-bound full-length open state).

---

## Functional Validation: Cell Currents, Molecular Dynamics and Antennal Transcriptomes

The gating mechanism inferred from the structures was corroborated by molecular dynamics simulations and electrophysiology. The researchers transiently expressed IR8a–IR75k in human cells (HEK293T) and recorded currents elicited by nonanoic and octanoic acid using whole-cell patch clamp. At concentrations above 300 µM, the acids disrupted membrane integrity and prevented stable recordings.

They also identified nuclei coexpressing *IR8a* and *IR75k* in single-nucleus RNA sequencing data from *An. stephensi* antennae.

---

## Key Findings

### 1. A tetrameric arrangement unlike vertebrate iGluRs

IR8a–IR75k was a heterotetramer made of two IR8a and two IR75k subunits. The researchers reported that this arrangement differs from the structures of canonical vertebrate iGluRs (GluK2, GluA3–A2 and GluN1–N2A–N2B). In the extracellular region, the two IR8a subunits interlock with each other, and IR75k contacts the surrounding IR8a subunits. Mutations that disrupted the IR8a–IR8a interface impaired binding of IR75k, and mutations on the IR8a surface facing IR75k abolished binding altogether.

### 2. A pocket that discriminates by chain length and carboxylate geometry

The ligand-binding pocket of IR75k was not a fixed cavity but a dynamic structure. The researchers showed that this pocket determines specificity through the alkyl chain length and the carboxylate geometry of the ligand. In the ECD structure, each tetramer bound two nonanoic acid molecules, and the octanoic acid-bound structure also held two molecules. The ECD structures bound to the two ligands were almost identical.

### 3. A binding domain that closes like a clamshell, and a lever

The ligand-binding domain (LBD) of IR75k has two lobes. When a ligand binds, the two lobes close, and the movement is transmitted through conserved mechanical linkers to the transmembrane domain (TMD). The researchers described this as a molecular lever that opens the channel. According to the Extended Data, IR8a and IR75k are stuck together for the most part, only the C-lobe of the IR75k LBD moves freely, and this C-lobe keeps its shape and moves as a rigid body.

### 4. Transmembrane helices pushed outwards

Without ligand, the channel pore was asymmetrically closed. When a ligand bound, the transmembrane helices were displaced outwards and the pore widened, and this open state was also asymmetric. The researchers tested, by patch clamp, mutants of residues they identified as the gate and the selectivity filter of the pore. In molecular dynamics simulations with an external electric field applied across the membrane, a sodium ion passed through the channel in a partially dehydrated state in the nonanoic acid-bound structure, whereas no ion permeation was observed in the ligand-free structure.

### 5. An activation mechanism different from ORs

The researchers separately compared the activation mechanisms of IRs and ORs. In the previously reported OR5–Orco structures used for comparison, ligand binding causes large movements of the S7b helix of OR5, which opens the central pore.

Because this paper is under publisher copyright, its figures are not reproduced here. The overall structure of the closed state can be seen in [original Figure 1](https://doi.org/10.1038/s41586-026-11239-3), the open state and its functional characterization in [original Figure 2](https://doi.org/10.1038/s41586-026-11239-3), the molecular basis of ligand recognition in [original Figure 3](https://doi.org/10.1038/s41586-026-11239-3), the gating mechanism in [original Figure 4](https://doi.org/10.1038/s41586-026-11239-3), and the comparison of IR and OR activation in [original Figure 5](https://doi.org/10.1038/s41586-026-11239-3).

---

## Significance

The researchers stated that these results provide an atomic-resolution view of IR-mediated host detection in mosquitoes and establish a foundation for the rational design of next-generation mosquito control strategies targeting host-seeking behaviour. The structure coordinates and electron microscopy maps are available in the PDB and EMDB, the simulation input files on Zenodo, and the code used to analyse the single-nucleus data on Figshare.

This post was written without access to the main text, using only the abstract and the figure titles, Extended Data figure legends and data availability information shown on the paper's page. It therefore does not cover the specific residues of the ligand pocket, how much the mutations changed the currents, or the limitations stated by the authors. Within what we could check, the experiments used receptors expressed in human cells together with simulations, and control strategies based on the structure are the authors' outlook.

---

## Connection to Our Research

The lab has studied the site where the *Ae. aegypti* odorant receptor AaOr8 binds 1-octen-3-ol (Frunze et al., 2024). Because insect receptor structures were scarce, the lab built a homology model using the fig wasp Orco structure as a template and tested receptors carrying amino acid substitutions predicted by docking in human cells by calcium imaging. The present study, in a different receptor family, the IRs, shows the ligand-binding pocket and channel gating in experimentally determined structures and checks mutations by cell currents. As the researchers' separate comparison shows, IRs and ORs differ in how they are activated, so the results cannot be transferred directly; still, the study is useful to read alongside work on ligand recognition by mosquito receptors.

The lab has also identified TRPV channels in the grooved peg sensilla of the *Ae. aegypti* antenna and, noting that Orco is not expressed in these sensilla, which have been reported to respond to acetic acid vapor and lactic acid, suggested that other receptors or ion channels may be present (Na et al., 2016). The present study involves a different species and receptor and does not address sensillum types, but it shows in structural terms the molecular mechanism of an IR pathway through which mosquitoes detect acidic odors.

---

## References

- Xu, L., Wang, X., Quan, X., Ferguson, S. T., Liu, D., Chen, J., Wang, S., Liang, S., Huang, G., Huang, K., Liu, F., & Pan, X. (2026). Structural basis of ligand recognition and gating in mosquito IRs. *Nature*, 659, 1165–1173. https://doi.org/10.1038/s41586-026-11239-3
- Benton, R., Vannice, K. S., Gomez-Diaz, C., & Vosshall, L. B. (2009). Variant ionotropic glutamate receptors as chemosensory receptors in *Drosophila*. *Cell*, 136, 149–162. https://doi.org/10.1016/j.cell.2008.12.001
- Raji, J. I., et al. (2019). *Aedes aegypti* mosquitoes detect acidic volatiles found in human odor using the IR8a pathway. *Current Biology*, 29, 1253–1262.e7. https://doi.org/10.1016/j.cub.2019.02.045
- Frunze, O., Lee, D., Lee, S., & Kwon, H. W. (2024). A single mutation in the mosquito (*Aedes aegypti*) olfactory receptor 8 causes loss of function to 1-octen-3-ol. *Insect Biochemistry and Molecular Biology*, 167, 104069. https://doi.org/10.1016/j.ibmb.2023.104069
- Na, Y.-E., Jung, J. W., & Kwon, H. W. (2016). Identification and expression patterns of two TRPV channel genes in antennae and Johnston's organ of the dengue and Zika virus vector mosquito, *Aedes aegypti*. *Journal of Asia-Pacific Entomology*, 19(3), 563–569. https://doi.org/10.1016/j.aspen.2016.06.009
