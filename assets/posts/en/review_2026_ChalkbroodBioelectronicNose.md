# A Chip That Smells Sick Larvae: A Bioelectronic Nose Built from a Honey Bee Olfactory Receptor to Diagnose Chalkbrood

When white, hard, shriveled larvae are scattered in front of a hive entrance, a beekeeper suspects chalkbrood disease. The fungus *Ascosphaera apis* infects the larvae and turns them into chalk-like "mummies." The spores are highly contagious, yet the disease is usually recognized only by seeing the mummies, or by sending samples to a laboratory for PCR or gas chromatography–mass spectrometry (GC-MS). Both approaches are labor-intensive, and diagnosis is easily delayed.

But the hive already contains excellent diagnosticians. Worker honey bees find diseased larvae by smell and pull them out of their cells, a behavior known as **hygienic behavior**. An earlier study reported that **phenethyl acetate**, a volatile compound released by chalkbrood-infected larvae, is a key compound that induces this behavior (Swanson et al., 2009).

So if we could find the olfactory receptor that honey bees use to smell this odor and place it on an electronic device, could people smell sick larvae the way bees do? In this study, carried out by Prof. Seunghun Hong's group at Seoul National University together with our center, the researchers identified a honey bee olfactory receptor that responds only to phenethyl acetate, combined it with a carbon nanotube transistor to build a **bioelectronic nose**, and used it to diagnose infected larvae directly.

> **Choi, Y., Lee, D., Lee, S., Choi, D., Lee, S.-E., Hong, S., & Kwon, H. W. (2026).** Direct Diagnosis of Chalkbrood Disease by Smelling Infected Honey Bee Larvae via Bioelectronic Noses with a Single-Carbon-Atomic Resolution. *ACS Applied Materials & Interfaces*, 18(9), 14082–14094. https://doi.org/10.1021/acsami.5c26088

---

## Background

Many disease-causing microorganisms produce specific volatile metabolites, so such odor compounds can serve as disease biomarkers. In honey bees, volatiles emitted by diseased individuals have been studied as clues to hygienic behavior, and hygienic behavior itself is known to rely heavily on olfaction.

Olfactory receptors that respond to phenethyl acetate had been functionally characterized in the fruit fly (*Drosophila melanogaster* DmOr67a and DmOr85d) and the yellow fever mosquito (*Aedes aegypti* AaOr15). In honey bees, however, the very insects that use this odor to find diseased larvae, it was unknown which receptor recognizes phenethyl acetate.

**Research question**: Which olfactory receptor of the western honey bee (*Apis mellifera*) selectively recognizes phenethyl acetate? And can a sensor built from that receptor diagnose chalkbrood-infected larvae directly?

---

## Finding the receptor: from 170 candidates to AmOr13a

The researchers first used the amino-acid sequences of three phenethyl acetate receptors from the fly and the mosquito (DmOr67a, DmOr85d, AaOr15) to search 170 honey bee olfactory receptors with BLAST, and grouped closely related receptors by phylogenetic analysis. Six candidates were selected: **AmOr13a, AmOr30a, AmOr35, AmOr63a, AmOr67a, and AmOr81**.

The candidate genes were cloned from the antennae of nurse bees that showed hygienic behavior at the Incheon National University apiary, and were expressed together with the olfactory co-receptor Orco in human embryonic kidney cells (HEK-293T). Responses to seven compounds (10 mM each) were then compared by calcium imaging. Besides phenethyl acetate, the panel included 2-nonanone and pentanoic acid (American foulbrood odorants), 9-oxo-decenoic acid (a queen pheromone component), and β-ocimene, α-pinene, and benzyl alcohol, which are common in plants and fruits.

The results split clearly. The fly receptor DmOr67a and five of the honey bee candidates responded not only to phenethyl acetate but also to other compounds. The authors noted that such broad responsiveness could cause cross-reactivity and false positives in the complex hive environment. In contrast, **AmOr13a responded only to phenethyl acetate among the seven compounds**, and its response increased with concentration from 10 μM to 10 mM. AmOr13a was therefore chosen as the recognition element of the sensor.

---

## Building the sensor: receptor-carrying nanovesicles on a carbon nanotube transistor

From cells expressing AmOr13a, the researchers produced **nanovesicles** about 100 nm in diameter. These are small sacs formed from pieces of the cell membrane that keep the receptor and calcium channels in their membrane. The sensor body is a **carbon nanotube field-effect transistor (CNT-FET)**. Semiconducting carbon nanotubes were patterned on a silicon oxide surface, and five gold-covered floating electrodes were placed between the source and drain electrodes. Nanovesicles carrying thiol groups on their surface were selectively immobilized on these gold floating electrodes.

The working principle proposed by the authors is as follows. When phenethyl acetate binds to AmOr13a, calcium ions flow into the nanovesicle. The accumulation of positive ions changes the work function of the gold electrode, lowering the Schottky barrier between the nanotubes and the electrode and increasing channel conductance. Supporting this explanation, there was almost no response in calcium-free solution, and no signal appeared with a transistor lacking nanovesicles or with buffer containing no odorant.

For gas measurements, the sensor and buffer were placed in a 3D-printed case covered with a gas-permeable membrane with 0.2 μm pores. Odor molecules pass through the membrane and buffer to reach the nanovesicles. The schematic of the sensor structure can be seen in Figure 1 of the original article, and the setup and results of the infected-larva diagnosis in its Figure 6 (https://doi.org/10.1021/acsami.5c26088).

---

## Key Findings

### 1. Responses from 1 fM in solution

In solution, the bioelectronic nose began to show increased conductance from **1 fM (femtomolar)** phenethyl acetate, approaching saturation at about 10 μM. This is a far lower concentration range than that of the cell-based calcium assay (10 μM–10 mM). The authors suggested that because the nanovesicles are small, even a small ion influx could strongly amplify the gating effect on the transistor. In selectivity tests, the sensor barely responded to the other disease-related odorants 2-nonanone and benzyl alcohol (1 μM each), but its conductance rose sharply with phenethyl acetate at a lower concentration of 1 nM. Benzyl alcohol is found in chalkbrood-infected larvae but does not induce hygienic behavior.

### 2. Distinguishing a single-carbon difference

Phenethyl acetate (C₁₀H₁₂O₂) and phenethyl propionate (C₁₁H₁₄O₂) differ by only one carbon and two hydrogens, a single unit of the alkane chain. In cell assays at the same 10 mM, AmOr13a gave a much larger fluorescence response to phenethyl acetate. In the bioelectronic nose, too, phenethyl propionate caused only small changes in conductance, and **above 100 nM the phenethyl acetate signal was about twice as large**. The authors reported this as discrimination with single-carbon-atomic resolution.

### 3. Gas-phase detection from 31.6 ppb

For gas-phase phenethyl acetate generated by bubbling nitrogen through a solution (31.6–158 ppb), the sensor responded in a concentration-dependent manner **from 31.6 ppb**. Gas concentrations were calculated from vapor pressure and flow rates, and trace presence was confirmed by GC-MS, but the authors stated that further verification is needed to estimate the exact concentration. The sensor barely responded to 2-nonanone (1490 ppb) or benzyl alcohol (237 ppb) gas, and responses to an artificial hive odor mixture of α-pinene, β-ocimene, 2-nonanone, pentanoic acid, and 9-oxo-decenoic acid were negligible. After 7 days of unfrozen storage at 4 °C, **about 64.4%** of the signal was retained. The authors suggested this may be because insect receptors (AmOr13a and Orco) were used instead of human olfactory receptors.

### 4. Diagnosing infected larvae by smell

In a proof-of-concept experiment, 100 healthy honey bees and 100 mummies of infected larvae were placed in separate glass bottles connected to the top of the gas chamber, with no pretreatment. Healthy bee samples caused almost no change in conductance, whereas **infected larva samples raised the relative conductance by 4.28%** (repeated with five sensors). Based on the gas-phase results, the authors estimated the phenethyl acetate concentration emitted by 100 mummies at about 31.6 ppb, comparable to the estimate of an earlier study measured by ion mass spectrometry.

---

## Significance

This study links the odor that triggers honey bee hygienic behavior with AmOr13a, a honey bee olfactory receptor that selectively recognizes it. The finding that AmOr13a alone responded to phenethyl acetate, while the other five candidates responded broadly to several odors, is basic data for honey bee olfaction research and a basis for designing highly selective sensors. By combining this receptor with nanovesicles and a carbon nanotube transistor, the bioelectronic nose distinguished chalkbrood infection from the smell of infected larvae alone, showing the potential of an on-site diagnostic tool that could reduce the complicated procedures and diagnostic delays of conventional methods.

The authors also stated the limitations. Humidity and temperature in real apiaries may affect the function and stability of the nanovesicles, so a protective layer is needed. Long-term stability and reusability are still insufficient and call for improvements such as protective materials, preservatives, the use of magnetic particles, and optimized nanovesicle fabrication. Selectivity in the hive environment was also confirmed only at the proof-of-concept stage, using an artificial hive odor.

The work is an attempt to understand at the molecular level how honey bees find sick nestmates by smell, and to move that ability onto a chip and into beekeepers' hands. Validation under field conditions remains the next step toward a diagnostic device that can be used right beside the hive.

---

## References

- Choi, Y., Lee, D., Lee, S., Choi, D., Lee, S.-E., Hong, S., & Kwon, H. W. (2026). Direct Diagnosis of Chalkbrood Disease by Smelling Infected Honey Bee Larvae via Bioelectronic Noses with a Single-Carbon-Atomic Resolution. *ACS Applied Materials & Interfaces*, 18(9), 14082–14094. https://doi.org/10.1021/acsami.5c26088
- Swanson, J. A. I., Torto, B., Kells, S. A., Mesce, K. A., Tumlinson, J. H., & Spivak, M. (2009). Odorants that Induce Hygienic Behavior in Honeybees: Identification of Volatile Compounds in Chalkbrood-Infected Honeybee Larvae. *Journal of Chemical Ecology*, 35, 1108–1116. https://doi.org/10.1007/s10886-009-9683-8
- Lee, S., Lim, S., Choi, Y.-S., Lee, M.-L., & Kwon, H. W. (2020). Volatile disease markers of American foulbrood-infected larvae in *Apis mellifera*. *Journal of Insect Physiology*, 122, 104040. https://doi.org/10.1016/j.jinsphys.2020.104040
- Kim, B., Lee, J., Namgung, S., Kim, J., Park, J. Y., Lee, M.-S., & Hong, S. (2012). DNA sensors based on CNT-FET with floating electrodes. *Sensors and Actuators B: Chemical*, 169, 182–187. https://doi.org/10.1016/j.snb.2012.04.063
