# Same 14 Days, Different Ages: Measuring a Worker Bee's Biological Age with Five Genes

A worker honey bee's job changes with age. A newly emerged bee cleans brood cells; a few days later it becomes a nurse that feeds larvae and the queen; next it maintains the hive; and from about three weeks of age it flies out as a forager collecting nectar and pollen. This age-based division of labor is called **age polyethism**.

But the schedule is not fixed. Stresses such as heat, food shortage and pathogens can turn workers into foragers earlier than planned. Two bees with the same calendar age may differ in how "old" their bodies are. The time elapsed since emergence is the **chronological age**; the age indicated by the body's physiological state is the **biological age**.

Can a worker's biological age be put into numbers? This study built a mathematical model that predicts biological age from gene expression measured in workers of precisely known age, and showed that the predicted age of 14-day-old workers differs sharply between seasons.

> **Yun, Y., Frunze, O., Kim, N., & Kwon, H.-W. (2025).** Modeling biological age to assess maturation and ageing (*Apis mellifera*). *Journal of Insect Physiology*, 165, 104857. https://doi.org/10.1016/j.jinsphys.2025.104857

---

## Background

Climate change increases fluctuations in temperature and humidity, and honey bees are sensitive to these climatic factors. Workers spend considerable energy keeping the temperature and humidity of the nest stable, and high temperatures during the pupal stage are known to accelerate development and trigger precocious foraging. The authors therefore saw the rate at which workers shift from nursing to foraging as a possible indirect indicator of colony health.

Biological age is estimated from biomarkers tied to worker tasks. The **hypopharyngeal glands**, which produce royal jelly, and the **abdominal fat body**, which stores lipids, grow during the nurse phase and regress in foragers. At the molecular level, the amino-acid taste receptor *AmGr10* (Lim et al., 2019), the yolk protein *Vg* and the nutrition-related *ilp2* are higher in nurses, whereas the insulin-like peptide *ilp1*, the nutrient-signaling gene *TOR1* (Ament et al., 2008) and the juvenile hormone (JH) biosynthetic enzyme *JHAMT* are higher in foragers. Because JH is hard to measure directly, *JHAMT* expression is used as a proxy.

IoT- and AI-based predictive models are entering beekeeping, but robust models built on biological data are still lacking. After an early attempt to measure the biological age of honey bees (Alaux et al., 2018), follow-up studies have been scarce.

**Research question**: Can physiological and gene-expression markers from workers of known age be used to build a model that predicts biological age? And can that model show whether seasonal stress accelerates worker ageing?

---

## Producing Workers of Known Age

The experiment used three western honey bee (*Apis mellifera ligustica*) colonies at the Incheon National University apiary in 2024. Combs containing eggs were marked, removed 18 days later, and incubated in the laboratory at 34.5 °C and 60% relative humidity until emergence. Bees emerging within 12 hours were taken as "day 0"; the rest were marked on the thorax with a pen of a different color each day and returned to their colonies.

These marked workers were collected during the **flowering period** (May–June) at 3, 6, 8, 10, 12, 14, 16, 18, 21 and 25 days of age, giving 11 age groups including day 0. For model validation, 14-day-old workers were collected separately during the **dearth period** (August) and the **early overwintering period** (November). Each age group comprised 25 bees per colony. Sensors inside and outside the hives recorded temperature, humidity and CO₂ about every 10 minutes.

The markers measured were:

- **Physiological markers**: hypopharyngeal gland acini area (15 bees per group, 10 acini per bee) and abdominal fat body lipid mass (weight loss after diethyl ether extraction; following methods including Frunze et al., 2024)
- **Gene markers**: *ilp1*, *ilp2*, *TOR1* and *JHAMT* in the brain, *AmGr10* in the hypopharyngeal glands and *Vg* in the abdomen (5 bees pooled per colony, 15 bees per group; quantitative PCR). For the seasonal comparison, the whole-body heat-stress marker *hsp70* and deformed wing virus (DWV) were also measured.

---

## How the Body Changes with Age

The acini area of the hypopharyngeal glands grew 2.54-fold from day 0 to day 12 and then declined from day 14 to day 25. Fat body lipid mass increased 3.45-fold from day 0 to day 6, stayed stable until day 18, and then fell to 0.67 times its peak.

Gene expression also matched age polyethism. *Vg* peaked at day 3, dropped quickly and stayed low from day 16 on. *AmGr10* rose until day 10 and declined after day 12. In contrast, *ilp1* remained low until day 14 and rose sharply after day 16. *TOR1* and *JHAMT* showed an early peak at day 3, a decline at day 8 and a gradual increase thereafter. Age-related expression changes can be seen in Figure 6 of the [original article](https://doi.org/10.1016/j.jinsphys.2025.104857).

---

## Building the Model: Removing Overlapping Information, Then Regression

The authors built the model in three steps. First, principal component analysis (PCA) and hierarchical clustering showed how workers separate by age. The two principal components explained 48.72% and 32.91% of the variance, and clustering divided the bees into three groups: day 0 (C1), days 3–18 (C2) and days 21–25 (C3) (silhouette index 0.415). Eighteen-day-old bees occupied an intermediate position between nurses and foragers.

Next, correlations among variables were checked to remove overlapping information. Four variables, *ilp1*, *TOR1*, *JHAMT* and *AmGr10* (correlation coefficients below 0.8), were selected, and a five-variable alternative model was set up by adding *ilp2* (correlation below 0.5). The hypopharyngeal glands and fat body were left out of the model because their measurement is laborious or because they were too highly correlated with other variables.

Finally, an equation predicting age was fitted by **elastic net regression**, with 5-fold cross-validation. The two models performed similarly; the authors chose the five-variable model because *ilp2*, which regulates carbohydrate, protein and lipid metabolism during starvation, may help detect nutritional imbalances.

---

## Key Findings

### 1. An equation for biological age

In the five-variable model, variable importance ranked *ilp1* > *JHAMT* > *TOR1* > *ilp2* > *AmGr10*. Residuals were mostly within ±1 day, with somewhat larger values at day 14 (1.86) and day 18 (−1.18). The final equation is (expression values are sign-inverted dCt values):

Age = 59.308 + 11.227 × *ilp1* − 1.463 × *ilp2* + 5.494 × *TOR1* − 5.613 × *JHAMT* + 0.761 × *AmGr10*

The agreement between predicted and observed age, variable importance and residuals can be seen in Figure 10 of the [original article](https://doi.org/10.1016/j.jinsphys.2025.104857).

### 2. Same 14 days, different ages by season

When gene expression from 14-day-old workers of each season was entered into the model, the predicted ages were **12.14 days in the flowering period, 14.64 days in the dearth period and 28.17 days in the early overwintering period**. The early-overwintering workers had aged about twice as fast as their chronological age. The colonies from which they were collected had not survived the winter when checked the following January. The authors noted a possible link between accelerated biological ageing and colony mortality, but stated that further research is needed to establish a causal relationship.

### 3. Traces of seasonal stress

Mean outside temperatures were 24.18 °C in the flowering period, 33.02 °C in the dearth period and 14.55 °C in the early overwintering period. Relative to the 22–25 °C considered optimal for honey bee activity, the bees faced heat stress in the dearth period and cold stress in early overwintering. Inside the hive, the temperature during the dearth period (34.95 °C) was kept close to that of the flowering period (34.14 °C), but in early overwintering it shifted to 21.64 °C.

In 14-day-old workers, the hypopharyngeal glands and fat body were largest in the flowering period, followed by the dearth and early overwintering periods. Among the genes, significant seasonal differences were found for *ilp1* (flowering versus early overwintering) and *hsp70* (higher in the dearth period than in the other two). DWV was detected most in the early overwintering period. The authors attributed the high predicted age of early-overwintering workers to *ilp1*, the most important variable in the model and one that differed significantly between seasons.

### 4. *ilp2* behaved differently from the literature

*ilp2* is usually reported to be higher in nurses, but in this study it increased sharply at 18–25 days, during the transition to foraging. The authors suggested this might relate to **partial rejuvenation**, in which foragers revert to a nurse-like state under colony stress.

---

## Significance

This study built a mathematical model that predicts biological age from workers of precisely known age and validated it with independently collected workers from different seasons. Even at 14 days old, early-overwintering workers had a predicted age beyond 25 days, which the model treats as a forager state, and this agreed with reductions in the hypopharyngeal glands, fat body and *Vg*. The authors see the model as a tool that can put stress-induced ageing into numbers and help monitor colony health and resilience.

The authors were also clear about the limitations. The model's prediction range is 0–25 days of age, and predictions above 25 days should be read as indicating a forager state. Long-lived winter bees are expected to be old in chronological age but biologically young; because the overwintering colonies did not survive, this could not be tested. The observed correlations also do not establish mechanisms, and the functions of each marker remain to be clarified in future work.

As the climate changes, the heat, cold and food shortages that honey bees face will become more frequent. Reading in numbers how fast a worker's body is ageing could be a starting point for noticing the warning signs before a colony collapses.

---

## References

- Yun, Y., Frunze, O., Kim, N., & Kwon, H.-W. (2025). Modeling biological age to assess maturation and ageing (*Apis mellifera*). *Journal of Insect Physiology*, 165, 104857. https://doi.org/10.1016/j.jinsphys.2025.104857
- Alaux, C., Soubeyrand, S., Prado, A., Peruzzi, M., Maisonnasse, A., Vallon, J., Hernandez, J., Jourdan, P., & Le Conte, Y. (2018). Measuring biological age to assess colony demographics in honeybees. *PLOS ONE*, 13, e0209192. https://doi.org/10.1371/journal.pone.0209192
- Ament, S. A., Corona, M., Pollock, H. S., & Robinson, G. E. (2008). Insulin signaling is involved in the regulation of worker division of labor in honey bee colonies. *Proceedings of the National Academy of Sciences*, 105, 4226–4231. https://doi.org/10.1073/pnas.0800630105
- Frunze, O., Yun, Y., Kim, H., Garafutdinov, R. R., Na, Y.-E., & Kwon, H.-W. (2024). The effect of seasonal temperatures on the physiology of the overwintered honey bee. *PLOS ONE*, 19, e0315062. https://doi.org/10.1371/journal.pone.0315062
- Lim, S., Jung, J., Yunusbaev, U., Ilyasov, R., & Kwon, H. W. (2019). Characterization and its implication of a novel taste receptor detecting nutrients in the honey bee, *Apis mellifera*. *Scientific Reports*, 9, 11620. https://doi.org/10.1038/s41598-019-46738-z
