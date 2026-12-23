# Putting a Honeybee's Tongue on a Chip: A Bioelectronic Tongue Built from the Honeybee Umami Receptor AmGr10

Beyond sweet, sour, salty and bitter, there is a fifth taste: **umami**. It is the taste of amino acids such as glutamate and of 5′-ribonucleotides such as inosinate and guanylate, and it was first recognized as a basic taste in 1908. Umami compounds are widespread in meat, fish and mushrooms, and L-monosodium glutamate (MSG), used as a seasoning, is the best-known umami tastant. Citing reports that excessive exposure to MSG can cause problems such as numbness and weakness, the authors considered it important to be able to detect MSG in food.

Umami has a distinctive property. Adding disodium 5′-inosinate (IMP) to MSG makes the taste much stronger, an effect known as **synergism**. Most existing MSG sensors, however, relied on an enzyme that breaks down glutamate, so they could only measure glutamate-based compounds and could not evaluate this hallmark of umami taste.

This study attached a **honeybee taste receptor** to the sensor instead of an enzyme. In a collaboration between the Department of Physics and Astronomy at Seoul National University and our lab, nanovesicles carrying the honeybee gustatory receptor AmGr10 were placed on a carbon nanotube transistor, and the device detected MSG down to 100 pM. The sensor distinguished MSG from non-umami substances, measured glutamate in chicken stock, and quantified the synergistic effect of IMP.

> **Lee, M., Jung, J. W., Kim, D., Ahn, Y.-J., Hong, S., & Kwon, H. W. (2015).** Discrimination of umami tastants using floating electrode-based bioelectronic tongue mimicking insect taste systems. *ACS Nano*, 9(12), 11728–11736. https://doi.org/10.1021/acsnano.5b03031

---

## Background

The honeybee is a central model insect for research on chemosensory perception and on learning and memory, and it can discriminate a range of tastes similar to that of humans. The honeybee genome project revealed 10 gustatory receptor genes, but which substances these receptors respond to had hardly been tested experimentally. At the time, the lab had reported AmGr1 as a sugar receptor (Jung et al., 2015) and held unpublished data showing that **AmGr10** is tuned to a small set of L-amino acids, including umami tastants such as glutamic acid and aspartic acid.

On the sensor side, the performance of the transducer that converts a signal into electricity strongly affects sensitivity and selectivity. Combining a **floating electrode** structure with a carbon nanotube field-effect transistor (CNT-FET) had been reported to improve transducer performance over conventional CNT-FETs, but the structure had not been applied to bioelectronic sensors that use biological receptors. Previous work, including a bioelectronic tongue that used a human taste receptor (Song et al., 2014), had relied on simple FET structures.

**Research question**: If the honeybee receptor AmGr10 is combined with a floating electrode-based CNT-FET, can umami tastants be discriminated with high sensitivity and selectivity? Does it work in real food? Can the synergism of umami taste be quantified with this sensor?

---

## Building the Sensor: A Honeybee Receptor in Human Cells, Vesicles on a Chip

The researchers extracted RNA from the antennae of western honeybee (*Apis mellifera*) workers kept at the apiary on Seoul National University's Gwanak campus, obtained the AmGr10 gene, and expressed it in human embryonic kidney cells (HEK-293T). They then treated these cells with cytochalasin B, which destabilizes the cytoskeleton, to produce small membrane sacs called **nanovesicles**. Because the process involves no cell homogenization, the orientation and function of membrane receptors were expected to be preserved.

The transducer was built by selectively adsorbing semiconducting carbon nanotubes onto a silicon oxide substrate and making metal electrodes (Pd/Au, 10/15 nm) by thermal evaporation. The nanotube channel was 3 μm wide and 170 μm long and carried five floating electrodes, each 200 μm × 10 μm. The source and drain electrodes were covered with photoresist to prevent leakage current in aqueous solution. Thiol groups were added to the nanovesicle surface so that the vesicles attached only to the gold floating electrodes (Figure 1 of the original article). Twenty-four devices could be made on a single wafer, and each data point was repeated with four or more devices.

Measurements were made by applying a bias voltage of 0.1 V, adding samples to a 9 μL droplet of buffer on the device, and recording the change in conductance (ΔG/G₀) in real time.

---

## Checking That the Receptor Was Really on Board

In electron micrographs, the nanovesicles were evenly attached to the gold surface. On Western blots, a 42 kDa band corresponding to the molecular weight of AmGr10 appeared only in AmGr10-expressing cells and the nanovesicles made from them, not in control cells or control vesicles.

Receptor function was confirmed with a calcium fluorescent dye (Fluo-4). AmGr10-expressing cells showed dose-dependent calcium responses to MSG above 30 mM but did not respond to sweeteners. When 10 mM MSG was applied to nanovesicles, fluorescence rose immediately compared with control vesicles lacking the receptor. In nanovesicles the signal did not return to baseline, which the researchers attributed to the likely absence of the ion pumps and calmodulin needed to restore calcium levels.

---

## Key Findings

### 1. MSG was detected down to 100 pM

Adding MSG increased the conductance of the transistor channel in a dose-dependent manner. The sensor began responding at **100 pM**, and at this concentration and above the normalized signal exceeded the error bars, so the researchers set the detection limit at 100 pM. The signal saturated at about 10 μM. Fitting the dose-response curve with the Hill equation gave an equilibrium constant between AmGr10 and MSG of 1.77 × 10⁸ M⁻¹.

The researchers proposed the following mechanism: when MSG binds AmGr10, calcium flows into the nanovesicle, and the higher calcium concentration modulates the Schottky barrier between the nanotubes and the floating electrodes, raising the conductance.

### 2. Umami was distinguished from other tastes

Sucrose (sweet) and phenylthiocarbamide (PTC, bitter) barely changed the conductance even at a relatively high concentration of 100 nM. Another sweetener, glucose (100 nM), also caused no response. By contrast, MSG at a lower concentration raised the conductance sharply.

### 3. Glutamate in chicken stock was measured

To test practical use, the researchers examined a commercial chicken stock. Glutamic acid measured by high-performance liquid chromatography (HPLC) was 7.1 × 10⁻⁶ M in stock diluted to 1% (v/v). From this, the glutamic acid concentrations of the stock diluted 10⁶-fold and 10⁵-fold were calculated as 7.1 × 10⁻¹⁰ M and 7.1 × 10⁻⁹ M, respectively. Fitting the sensor responses to the Hill curve obtained in buffer gave 6.2 × 10⁻¹⁰ M and 4.9 × 10⁻⁹ M, which the researchers reported as close to the HPLC estimates within the error bars. Real-time recordings for the selectivity and chicken stock experiments can be viewed in Figure 3 of the [original article](https://doi.org/10.1021/acsnano.5b03031).

### 4. In cells, IMP made the MSG response 45 times more sensitive

Synergism was first tested in cells. When AmGr10-expressing cells were given 2.5 mM IMP (98 mg/100 g, within the 0–474 mg/100 g range that can occur in foods) together with MSG, the MSG response became much larger. IMP alone did not activate AmGr10. The half-maximal effective concentration (EC₅₀) of MSG fell from 78.76 mM without IMP to 1.73 mM with IMP, a **45-fold** shift.

Citing earlier work showing that glutamate and IMP bind adjacent sites in the extracellular domain of the human umami receptor (T1R1/T1R3) (Zhang et al., 2008), the researchers suggested that IMP may act similarly in the extracellular domain of AmGr10. This is a proposal, not a result confirmed by structural data.

### 5. The sensor showed the same synergism

On the sensor, IMP was fixed at 2.5 nM while MSG was varied from 10⁻¹¹ to 5 × 10⁻⁸ M. The dose-response curve shifted toward lower concentrations, and the equilibrium constant reflecting synergism was 2.30 × 10⁹ M⁻¹, larger than for MSG alone (1.77 × 10⁸ M⁻¹). The sensor responded at much lower concentrations than the cell assay. The researchers explained that as a vesicle gets smaller, its volume (proportional to the cube of the radius) shrinks faster than the surface area that holds the ion channels (proportional to the square of the radius), so small nanovesicles fill up more easily with fewer calcium ions. The comparison of synergism in cells and on the sensor is shown in Figure 4 of the original article.

---

## Significance

This study reported a bioelectronic tongue that combines a honeybee umami receptor with a floating electrode-based carbon nanotube transistor, detecting MSG down to 100 pM and distinguishing it from non-umami substances. The researchers emphasized two advantages: because it uses a receptor instead of an enzyme, it is not limited to glutamate-based compounds and can measure a broad range of umami tastants, and the floating electrode structure improves the sensitivity of earlier CNT sensors. Above all, because it quantified IMP synergism, the hallmark of umami, they suggested it could serve both applications such as food screening and research on insect taste.

Some points should be kept in mind. Devices made under the same conditions still differed somewhat in their characteristics, so responses varied slightly; the researchers confirmed reproducibility with repeated measurements on four or more devices. In nanovesicles, the calcium signal did not return to baseline. AmGr10's amino acid tuning rested on unpublished data at the time of this paper, and the substances actually tested were MSG, IMP, sucrose, glucose and PTC.

The properties of AmGr10 were followed up in the lab's later functional work. In 2019 the lab reported that AmGr10 is a broadly tuned amino acid receptor responding to glutamate, aspartate, asparagine, arginine, lysine and glutamine, and that these responses are dramatically enhanced by purine ribonucleotides such as IMP (Lim et al., 2019). The approach of using insect taste receptors in sensors also led, in 2022, to a bioelectronic tongue that discriminates natural and artificial sweeteners in real time (Choi et al., 2022).

---

## References

- Lee, M., Jung, J. W., Kim, D., Ahn, Y.-J., Hong, S., & Kwon, H. W. (2015). Discrimination of umami tastants using floating electrode-based bioelectronic tongue mimicking insect taste systems. *ACS Nano*, 9(12), 11728–11736. https://doi.org/10.1021/acsnano.5b03031
- Jung, J. W., Park, K. W., Ahn, Y.-J., & Kwon, H. W. (2015). Functional characterization of sugar receptors in the western honeybee, *Apis mellifera*. *Journal of Asia-Pacific Entomology*, 18(1), 19–26. https://doi.org/10.1016/j.aspen.2014.10.011
- Song, H. S., Jin, H. J., Ahn, S. R., Kim, D., Lee, S. H., Kim, U.-K., Simons, C. T., Hong, S., & Park, T. H. (2014). Bioelectronic tongue using heterodimeric human taste receptor for the discrimination of sweeteners with human-like performance. *ACS Nano*, 8(10), 9781–9789. https://doi.org/10.1021/nn502926x
- Zhang, F., Klebansky, B., Fine, R. M., Xu, H., Pronin, A., Liu, H., Tachdjian, C., & Li, X. (2008). Molecular mechanism for the umami taste synergism. *Proceedings of the National Academy of Sciences of the USA*, 105(52), 20930–20934. https://doi.org/10.1073/pnas.0810174106
- Lim, S., Jung, J., Yunusbaev, U., Ilyasov, R., & Kwon, H. W. (2019). Characterization and its implication of a novel taste receptor detecting nutrients in the honey bee, *Apis mellifera*. *Scientific Reports*, 9, 11620. https://doi.org/10.1038/s41598-019-46738-z
- Choi, Y., Lee, S., Lee, S., Hong, S., & Kwon, H. W. (2022). Bioelectronic tongues mimicking insect taste systems for real-time discrimination between natural and artificial sweeteners. *ACS Sensors*, 7(12), 3682–3691. https://doi.org/10.1021/acssensors.2c01254
