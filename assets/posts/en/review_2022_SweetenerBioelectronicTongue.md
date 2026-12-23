# Telling Real Sweetness Apart with a Honey Bee's Tongue: A Bioelectronic Tongue Built on the Sugar Receptor AmGr1

Sweetness is one of the five basic tastes, the one that guides animals toward foods that supply energy and nutrients. Because it also gives pleasure, consumption of added sugars has risen steadily worldwide. Yet eating too much sugar can lead to chronic diseases such as cardiovascular disease and diabetes, and even small amounts can be harmful to patients with high blood sugar. The production and use of noncaloric artificial sweeteners have therefore grown remarkably, but artificial sweeteners, too, have reported side effects such as sugar craving and mood disorders. This is why quantifying natural and artificial sweeteners separately in foods and beverages matters.

Interestingly, honey bees make this distinction on their own. Honey bees are known to respond only to seven naturally occurring sugars, including sucrose, glucose, and fructose, and not to be fooled by artificial sweeteners (de Brito Sanchez, 2011). So if a honey bee sugar receptor were placed on a sensor, could it distinguish natural from artificial sweeteners, something human sweet receptors cannot do?

In this study, a collaboration between the Department of Physics and Astronomy at Seoul National University and the lab, the authors built a **bioelectronic tongue** by placing nanovesicles carrying the honey bee sugar receptor **AmGr1** on a carbon nanotube transistor. The sensor detected glucose in real time down to 100 fM and, even in decaffeinated coffee, distinguished a natural sweetener (glucose) from an artificial one (sucralose) from 10 pM.

> **Choi, Y., Lee, S., Lee, S., Hong, S., & Kwon, H. W. (2022).** Bioelectronic tongues mimicking insect taste systems for real-time discrimination between natural and artificial sweeteners. *ACS Sensors*, 7(12), 3682–3691. https://doi.org/10.1021/acssensors.2c01254

---

## Background

Conventional methods for analyzing sweeteners include ion chromatography, high-performance liquid chromatography (HPLC), potentiometry, and fluorescence detection. These methods can distinguish natural from artificial sweeteners, but they require cumbersome protocols and expensive equipment and are slow.

As an alternative, **bioelectronic tongues (B-ETs)** that mimic biological taste systems have been developed. B-ETs based on human sweet taste receptors in particular had the advantage of humanlike performance (Song et al., 2014). However, the mammalian sweet receptor is a large, complex heterodimer made of two proteins, hTAS1R2 and hTAS1R3, which is difficult to express; as a result, protein yields and sensor sensitivity were low. Moreover, because the human sweet receptor responds not only to natural sweeteners but also to artificial sweeteners and even sweet amino acids, it could not be used to tell the two kinds of sweetener apart.

The lab had earlier reported that AmGr1, a gustatory receptor of the honey bee antenna, is a sugar receptor that responds to sucrose, glucose, maltose, and trehalose (Jung et al., 2015), and had developed a bioelectronic tongue combining the honey bee umami receptor AmGr10 with a floating-electrode carbon nanotube transistor (Lee et al., 2015). Whether AmGr1 recognizes artificial sweeteners, however, had not been determined.

**Research question**: Can a carbon nanotube transistor combined with the honey bee sugar receptor AmGr1 detect glucose sensitively in real time? And can it distinguish natural from artificial sweeteners even in a real beverage?

---

## Building the Sensor: Receptor-Carrying Nanovesicles and a Floating-Electrode Transistor

The AmGr1 gene was cloned from the antennae of honey bees from the Incheon National University apiary. The gene was introduced into human embryonic kidney cells (HEK-293T) to establish a cell line stably expressing AmGr1, and the cells were treated with cytochalasin B to produce **nanovesicles** enclosed by cell membrane. According to previous studies, such nanovesicles retain the membrane proteins and cytoplasmic components of the parent cells and maintain their biological activity.

The transducer is a carbon nanotube field-effect transistor (CNT-FET) with **floating electrodes**. Five gold floating electrodes were placed along a carbon nanotube channel 3 μm wide and 170 μm long, and nanovesicles with thiol groups attached to their surface were immobilized on these gold electrodes. According to the authors, because the device can be made with conventional photolithography alone, it can be mass-produced reproducibly at wafer scale.

The working principle is as follows. When a sweet tastant binds AmGr1 on the nanovesicle surface, calcium ions (Ca²⁺) flow into the nanovesicle. The rise in positive ion concentration exerts a gating effect on the transistor underneath, increasing channel conductance, and this change becomes the real-time sensor signal (the structure is shown in Figure 1 of the [original article](https://doi.org/10.1021/acssensors.2c01254)).

---

## First, Checking That the Receptor Works

Before building the sensor, the authors verified AmGr1 at the cellular level. In western blots, a 50 kDa band corresponding to the molecular weight of AmGr1 appeared only in cells transfected with AmGr1, and in immunostaining, fluorescence was observed only in those cells. In calcium imaging, 200 mM glucose increased fluorescence only in AmGr1-expressing cells, and the response grew with concentration over 50–300 mM. Nanovesicles, too, showed calcium influx in response to 100 mM glucose, confirming that the receptor and its signaling pathway remained functional in the nanovesicles.

---

## Key Findings

### 1. Glucose was detected in real time from 100 fM

The nanovesicles immobilized on the gold electrode appeared as round structures about 100 nm in diameter. When glucose solutions were added to the sensor, channel conductance rose; the signal appeared from **100 fM** and was almost saturated around 1 mM. Repeated measurements on three devices gave narrow error bars. Analysis with the Hill equation estimated the equilibrium constant between glucose and AmGr1 at 2.85 × 10¹¹ M⁻¹. The authors attributed the large difference between this value and those from the cell-based fluorescence assay and a previous study to the small size of the nanovesicles, in which even a small Ca²⁺ influx can change the potential substantially and strengthen the gating effect.

According to the authors, this detection limit is about 10⁴ times lower than those of previously reported glucose sensors and far more sensitive than human receptor-based sensors, which reached only micromolar levels. Compared with HPLC or ion chromatography, the detection limit was more than 10⁷ times lower and detection was more than 10 times faster.

Control experiments showed that the signal came from AmGr1. There was no response when buffer alone was added, when glucose was added to a CNT-FET without nanovesicles, or when glucose was added to a device made with cells lacking AmGr1.

### 2. No response to nonsweet tastants

Adding the umami tastant MSG and the bitter tastant PTC at 1 μM each caused almost no change in conductance, whereas glucose at a much lower 1 nM produced a clear response.

### 3. Glucose in dextrose tablets was also quantified

When a commercial dextrose tablet containing 97% D-glucose with mango flavor, citric acid, and magnesium stearate was dissolved and diluted, the sensor responded from the concentration corresponding to 100 fM glucose, and the signal grew with concentration. A device without nanovesicles did not respond.

### 4. Glucose and sucralose were distinguished

In AmGr1-expressing cells, 100 mM glucose caused a large increase in fluorescence, but the same concentration of the artificial sweetener sucralose caused only a slight increase. In computational protein modeling, glucose formed hydrogen bonds with three AmGr1 residues (Thr146, Gln241, and Tyr371), whereas sucralose bound only to Gln241. The binding scores were 5.85 kcal/mol for glucose and 3.48 kcal/mol for sucralose, which the authors classified as a moderate and a weak hydrogen bond, respectively.

In the bioelectronic tongue, too, glucose increased the signal with concentration, while sucralose caused almost no change. In both the sensor and the cell assay, the glucose signal was more than five times larger than that of sucralose. According to receiver operating characteristic (ROC) curve analysis, the sensor distinguished the two sweeteners from **10 pM**. The graphs distinguishing the two sweeteners are shown in Figure 4 of the original article.

### 5. Discrimination worked in decaffeinated coffee

The authors also tested a real beverage. Decaffeinated coffee was diluted with buffer to neutralize its pH, and glucose and sucralose were then dissolved in it. The results followed the same trend as in buffer: glucose increased conductance with concentration, sucralose had almost no effect, and ROC analysis again showed discrimination from 10 pM. There was no response to the coffee solution alone or in a device without nanovesicles.

---

## Significance

This study presented a bioelectronic tongue that uses a honey bee sugar receptor to distinguish natural from artificial sweeteners in real time. The authors pointed to the fact that insect taste receptors usually function as monomers or homodimers, making them easier to express and to keep working on a sensor surface than the complex heterodimeric human sweet receptor, as the background to the high sensitivity. They also stressed that the device achieved a discrimination between natural and artificial sweeteners that was not possible with human receptor-based bioelectronic tongues. The authors suggested that the platform could be used for a range of applications in the food industry and for basic research on the responses of honey bee sugar receptors.

There are also points to keep in mind when reading the results. The sweeteners compared here were a single pair: the natural sweetener glucose and the artificial sweetener sucralose. AmGr1-expressing cells did respond slightly to sucralose, and the authors reported that this response was much smaller than that to glucose. The decaffeinated coffee experiment was a proof of concept performed with samples made by dissolving the two sweeteners in coffee.

This paper builds on the 2015 study that characterized the function of AmGr1 and on the bioelectronic tongue that distinguished umami tastants with AmGr10. A receptor found in the honey bee antenna has become a sensor that sorts sweeteners on a chip.

---

## References

- Choi, Y., Lee, S., Lee, S., Hong, S., & Kwon, H. W. (2022). Bioelectronic tongues mimicking insect taste systems for real-time discrimination between natural and artificial sweeteners. *ACS Sensors*, 7(12), 3682–3691. https://doi.org/10.1021/acssensors.2c01254
- Jung, J. W., Park, K. W., Ahn, Y.-J., & Kwon, H. W. (2015). Functional characterization of sugar receptors in the western honeybee, *Apis mellifera*. *Journal of Asia-Pacific Entomology*, 18(1), 19–26. https://doi.org/10.1016/j.aspen.2014.10.011
- Lee, M., Jung, J. W., Kim, D., Ahn, Y.-J., Hong, S., & Kwon, H. W. (2015). Discrimination of umami tastants using floating electrode-based bioelectronic tongue mimicking insect taste systems. *ACS Nano*, 9(12), 11728–11736. https://doi.org/10.1021/acsnano.5b03031
- Song, H. S., Jin, H. J., Ahn, S. R., Kim, D., Lee, S. H., Kim, U.-K., Simons, C. T., Hong, S., & Park, T. H. (2014). Bioelectronic tongue using heterodimeric human taste receptor for the discrimination of sweeteners with human-like performance. *ACS Nano*, 8(10), 9781–9789. https://doi.org/10.1021/nn502926x
- de Brito Sanchez, M. G. (2011). Taste perception in honey bees. *Chemical Senses*, 36(8), 675–692. https://doi.org/10.1093/chemse/bjr040
