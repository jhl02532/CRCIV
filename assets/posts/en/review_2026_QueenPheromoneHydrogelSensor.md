# How to Tell Quickly That a Queen Is Gone: A Hydrogel Biosensor That Smells the Queen Pheromone in Real Time

A honey bee colony is home to thousands of workers, but only one queen is responsible for reproduction. Checking whether a queen is present in the hive is therefore essential for keeping colonies healthy. For beekeepers, "Is there a queen in this hive?" is a basic question they ask whenever they tend their colonies.

Yet the way this question is answered still relies mostly on human hands and eyes: the beekeeper inspects the hive directly. As the authors point out, such manual and visual inspection is **not suitable for detecting queen loss early**.

A queen gives off a distinctive chemical signal. This study built a biosensor that recognizes the key component of that signal using the honey bee's own odorant receptor, and succeeded in measuring it in real time both in water and in air, including the signal released by a live queen. The work was carried out jointly by researchers in the Department of Physics and Astronomy at Seoul National University and at Incheon National University.

> **Lee, S.-E., Lee, D., Choi, Y., Hong, S., & Kwon, H. W. (2026).** Functional Nanovesicle-Embedded Hydrogel Biosensors for the Real-Time Monitoring of Queen Mandibular Pheromone in Both Aqueous and Gaseous Environments. *ACS Applied Materials & Interfaces*, 18(18), 25791–25805. https://doi.org/10.1021/acsami.5c20450

---

## Background

The queen mandibular pheromone (QMP), released from the queen's mandibular glands, is the chemical signal that maintains the queen's status in the colony. Its main component is **9-oxo-2-decenoic acid (9-ODA)**. As summarized by Wanner et al. (2007), 9-ODA attracts workers to the queen, physiologically inhibits the development of workers' ovaries, and also acts as a sex pheromone that attracts drones during mating flights.

The honey bee odorant receptor that recognizes this molecule is also known. In experiments expressing receptors in frog oocytes, Wanner et al. showed that the western honey bee (*Apis mellifera*) odorant receptor **AmOr11** responds specifically to 9-ODA and not to the other seven components of the queen substance, other social pheromones, or floral odors.

Biosensors that couple honey bee odorant receptors to electronic devices are also an ongoing research theme of this team. The same team previously reported a bioelectronic nose that diagnoses chalkbrood disease from the smell of infected larvae, built by coupling AmOr13a, a honey bee receptor that recognizes a chalkbrood odorant, to a carbon nanotube transistor (Choi et al., 2026).

**Research question**: Can the 9-ODA receptor AmOr11 be used to build a sensor that measures 9-ODA directly and in real time in both water and air, and that can even read the signal of a live queen?

---

## Sensor Design: Receptor, Transistor, Hydrogel

The sensor has three components.

- **Sensing element**: **nanovesicles** containing AmOr11, the honey bee odorant receptor that recognizes 9-ODA
- **Transducer**: a **black phosphorus-based field-effect transistor (BP-FET)**. The nanovesicles are hybridized with this transistor so that the receptor's response is read as an electrical signal.
- **Protective layer**: a **polyacrylamide hydrogel** layer coated on the channel region of the transistor

The authors describe two roles for the hydrogel layer. One is to prevent macromolecules from adsorbing nonspecifically onto the sensor surface; the other is to provide a physiological environment in which the receptors can maintain their function. The resulting "nanovesicle-embedded hydrogel biosensor" was tested in both liquid and gas environments.

This review is based on the paper's abstract. Details such as how the nanovesicles were prepared, device fabrication conditions, the concentration ranges tested, and sample numbers can be found in the original paper, and the figures showing the sensor structure and measurement results can be viewed in the [original article](https://doi.org/10.1021/acsami.5c20450).

---

## Key Findings

### 1. Down to 1 aM in water and 8.16 ppt in air

The sensor detected 9-ODA in real time. The detection limit was **1 aM** (attomolar, 10^−18 M) in aqueous solution and **8.16 ppt** (parts per trillion) in the gas phase. This shows that the same receptor-based sensor can measure in both liquid and gas environments.

### 2. It distinguished 9-ODA from similar pheromone-related odorants

In both liquid and gas environments, the sensor **discriminated 9-ODA from other pheromone-related odorants with high selectivity**.

### 3. It worked even in complex samples such as propolis

The sensor could detect 9-ODA even in compositionally complex environments such as **propolis and Apimil samples**.

### 4. It read the signal of a live queen in real time

The most striking result is that the sensor could **sensitively monitor, in real time, the 9-ODA secreted by a live queen bee**. Beyond 9-ODA solutions or vapor prepared in the lab, the sensor read the signal released by an actual queen.

---

## Significance

This study built a sensor that recognizes 9-ODA, the main component of the queen substance, with the honey bee's own odorant receptor AmOr11, and wrapped it in a hydrogel so that it could measure in real time both in water and in air. By detecting 9-ODA in complex samples and from a live queen, it showed the possibility of using a sensor to check for the presence of a queen, a task that has so far depended on the beekeeper's eyes. The authors anticipate that the platform could become a tool for on-site assessment of queen presence and find various practical applications in agriculture.

In the context of the lab's work, biosensor research that couples honey bee odorant receptors with electronic devices has now moved from the smell of a disease (chalkbrood) to a social signal of the colony (the queen pheromone).

Questions remain. The abstract on which this review is based does not report long-term measurements with the sensor installed inside a real hive, or tests that identified queenless colonies early. The authors themselves describe on-site assessment as a possibility for a "promising platform." Details such as measurement conditions, numbers of replicates, and the list of odorants used in the selectivity tests should be checked in the original paper.

---

## References

- Lee, S.-E., Lee, D., Choi, Y., Hong, S., & Kwon, H. W. (2026). Functional Nanovesicle-Embedded Hydrogel Biosensors for the Real-Time Monitoring of Queen Mandibular Pheromone in Both Aqueous and Gaseous Environments. *ACS Applied Materials & Interfaces*, 18(18), 25791–25805. https://doi.org/10.1021/acsami.5c20450
- Wanner, K. W., Nichols, A. S., Walden, K. K. O., Brockmann, A., Luetje, C. W., & Robertson, H. M. (2007). A honey bee odorant receptor for the queen substance 9-oxo-2-decenoic acid. *Proceedings of the National Academy of Sciences*, 104, 14383–14388. https://doi.org/10.1073/pnas.0705459104
- Choi, Y., Lee, D., Lee, S., Choi, D., Lee, S.-E., Hong, S., & Kwon, H. W. (2026). Direct Diagnosis of Chalkbrood Disease by Smelling Infected Honey Bee Larvae via Bioelectronic Noses with a Single-Carbon-Atomic Resolution. *ACS Applied Materials & Interfaces*, 18, 14082–14094. https://doi.org/10.1021/acsami.5c26088
