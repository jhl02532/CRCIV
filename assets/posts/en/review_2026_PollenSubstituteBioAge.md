# Eating More Does Not Make a Better Diet: Choosing Pollen Substitutes by Gene Expression, "Predicted Biological Age," and Survival

Pollen, and the **bee bread** that forms when it is stored in the comb and fermented by microbes, is an important source of the nutrients honey bees need for development and body maintenance. Yet flowering times are shifting with climate change, and in large monoculture landscapes pollen can suddenly disappear once a short mass-flowering period is over. Beekeepers therefore feed colonies **pollen substitutes** when pollen is scarce.

The problem is that it is not easy to tell which pollen substitute is actually good. The usual yardstick is "how much did the bees eat?" But the amount that disappears from the feeder does not directly show the nutrition the bees actually absorbed and used. On top of that, summer brings heat waves. Nutritional state can affect the energy, antioxidant defense, and immunity that bees can draw on to cope with heat.

This study compared three pollen substitutes that differed in only one ingredient with two bee-bread-based reference diets. Rather than looking at consumption alone, it also considered gene expression before and after heat exposure, a **predicted biological age** calculated from immune gene expression, and 18-day survival, and used them together to pick a candidate diet for the next stage of testing.

> **Kim, H., Frunze, O., Han, S. M., Woo, S. O., Jung, J., & Kwon, H.-W. (2026).** Integrated Assessment of Pollen Substitute Diets in Honey Bees Based on Transcriptional Responses, Immune-Derived Predicted Biological Age, and Survival. *Animals*, 16, 3147. https://doi.org/10.3390/ani16193147

---

## Background

Diet quality affects nutrient sensing, endocrine regulation, antioxidant defense, and innate immunity in honey bees. Measuring the expression of related genes has therefore been used to evaluate pollen substitutes. But gene expression alone cannot tell whether individual bees actually do better.

The authors added a new indicator. Frunze et al. (2026), from the same research group, built a machine-learning model (elastic net regression) that estimates a honey bee's biological age from the expression of four age-associated immune and antioxidant genes (*relish*, *sod1*, *apid1*, and *dome*). Considered together with consumption and survival, this **immune-derived predicted biological age** could serve as an early screening tool for pollen substitutes, but its usefulness for diet evaluation had not been established.

This study used samples from the same cage-feeding and heat-exposure experiment as an earlier study (Kim et al., 2026). That earlier study compared carbohydrate-only and protein-containing diets and broadly described the responses of 11 genes, but did not formally test the interaction between diet and heat. The present study focused on the five protein-containing diets, reanalyzed those data, and newly measured the *dome* gene, bringing the total to 12. Consumption and predicted biological age are reported here for the first time, and the survival assay was run separately with a different cohort of workers.

**Research question**: Does pollen substitute composition change baseline gene expression and the response to acute heat? And when expression, predicted biological age, consumption, and survival are considered together, which diet can be named as a priority candidate?

---

## Experimental Design: Three Pollen Substitutes Differing in One Soybean Ingredient

The three pollen substitutes shared the same basal formulation, made up of yeast-derived protein, carbohydrates, lipids, micronutrients, and other components, and **differed only in a soybean-derived ingredient included at 2%**. Their analyzed crude protein contents were practically identical, at 17.76–17.77%.

- **Diet1(S)**: a commercial soybean product fermented with *Bacillus* spp. (Soytide)
- **Diet2(M)**: defatted soybean powder fermented with *Bacillus subtilis* MBLB2796, a strain isolated from the honey bee gut
- **Diet3(O)**: non-fermented defatted soybean powder

The reference diets were **Bbread**, bee bread alone, and **Cont**, bee bread and 30% sugar syrup offered in separate feeders.

Workers that emerged within 24 hours from three healthy western honey bee (*Apis mellifera*) colonies at the Incheon National University apiary were mixed and placed 30 to a cage, with three cages per diet. The bees fed freely on their diets for five days in darkness at 33 ± 2 °C. On day 5, ten bees were collected from each cage as baseline samples; the remaining bees were then exposed to **45 °C for 4 hours**, and another ten were collected. Survival was monitored separately for 18 days, without heat exposure, using a newly collected cohort of workers.

---

## Analytical Approach: From 12 Genes to an "Age"

Quantitative PCR was used to measure *ilp1*, *ilp2*, *tor*, *jhamt*, *hsp70*, and *AmGr10* in heads, and *vg*, *relish*, *defensin2*, *apid1*, *sod1*, and *dome* in whole bodies. This set spans nutrient sensing and endocrine regulation, immunity, oxidative stress, and cellular stress responses. Diet × heat interactions were tested with a linear mixed-effects model that included cage as a random effect, with false discovery rate (FDR) correction across the 12 genes.

Predicted biological age was calculated for each cage by entering the expression values of *dome*, *relish*, *sod1*, and *apid1* unchanged into the trained model of Frunze et al. The authors stressed that this value is not the bees' actual age but **a relative, model-derived indicator of immune-associated physiological condition**. Consumption was measured from the change in feeder weight, and survival was compared using restricted mean survival time (RMST) through day 18.

---

## Key Findings

### 1. The three pollen substitutes were eaten in equal amounts

Over five days, Bbread consumption was 1.765 g per cage, significantly more than any of the three pollen substitutes (1.069–1.307 g), which did not differ from one another. Numerically, Diet2(M) was eaten the least (1.069 g). The differences between diets described below therefore cannot be explained by bees simply eating more.

### 2. At baseline, Diet2(M) resembled the reference diet

In a principal component analysis of baseline expression after five days of feeding, the first two axes explained 83.38% of the variation. Cont and Diet2(M) lay toward nutrient-sensing and metabolic genes such as *tor*, *ilp1*, *ilp2*, *hsp70*, and *AmGr10*, whereas Diet1(S) and Diet3(O) lay toward immune and antioxidant genes such as *sod1*, *apid1*, and *relish*; hierarchical clustering also paired Cont with Diet2(M). The authors added, however, that higher expression of immune genes cannot by itself be taken to indicate a better or worse state.

### 3. The heat response depended on diet

No bees died during the 4 hours at 45 °C. **Ten of the 12 genes showed a diet × heat interaction** that remained significant after multiple-testing correction; only *tor* and *dome* did not. The heat-shock protein gene *hsp70* rose under every diet, but by different amounts, while *dome* rose under every diet with no evidence that the size of the increase differed. *relish* rose under the two reference diets and fell under all three pollen substitutes. After heat, the two reference diets (Cont and Bbread) and the three pollen substitutes separated into different clusters.

### 4. Predicted biological age: Diet1(S) looked "oldest"

At baseline, predicted biological age was highest for Diet1(S), at 66.13 ± 10.72 days, followed by Diet3(O) at 41.50 ± 6.63 days. Cont (12.78 days), Bbread (17.59 days), and Diet2(M) (21.08 days) did not differ from one another (Figure 1). Among the pollen substitutes, Diet2(M) therefore had the lowest value. After heat exposure the differences narrowed: only Bbread, at 22.57 days, was lower than all other diets, and the remaining four (31.92–38.52 days) could not be distinguished. The authors said the post-heat values should not be read as evidence of accelerated or reversed aging, but as model outputs that reflect stress-induced changes in expression.

<figure>
<img src="assets/img/blog/review_2026_PollenSubstituteBioAge/fig1.jpg" alt="Dot plots comparing the immune-derived predicted biological age of workers fed five diets at baseline and after exposure to 45 °C">
<figcaption><strong>Figure 1.</strong> Immune-derived predicted biological age of worker honey bees under baseline and acute heat-stress conditions. (a) After five days of feeding under baseline conditions; (b) after exposure to 45 °C for 4 h. Values are model-derived estimates expressed in days, not chronological age. Dots are biological replicates (three cages per diet) and horizontal lines are group means; different lowercase letters indicate significant differences among diets within each condition (Tukey's HSD, p &lt; 0.05). Source: Kim et al. (2026), <em>Animals</em> 16, 3147, Fig. 7. CC BY 4.0.</figcaption>
</figure>

### 5. Survival: Diet2(M) and Diet3(O) outlived Diet1(S)

In the 18-day survival assay without heat, cage-level RMST was longest for Cont, at 16.97 days, which differed from every other diet. Diet2(M) (10.58 days) and Diet3(O) (10.71 days) were similar to each other, and both were significantly longer than Diet1(S) (4.56 days). Bbread (7.49 days) fell in between and could not be statistically distinguished from any of the three pollen substitutes (Figure 2).

<figure>
<img src="assets/img/blog/review_2026_PollenSubstituteBioAge/fig2.jpg" alt="Eighteen-day survival curves of worker bees fed five diets">
<figcaption><strong>Figure 2.</strong> Kaplan–Meier survival curves of worker honey bees on different diets, monitored for 18 days under laboratory conditions without heat exposure (three cages per treatment, 30 workers per cage). The curves pool individual observations by treatment, whereas statistical comparisons used restricted mean survival time (RMST) truncated at day 18 and calculated for each cage, analyzed by one-way ANOVA and Tukey's HSD. Treatments not sharing a lowercase letter differed significantly (p &lt; 0.05). The plus sign marks a right-censored observation. Source: Kim et al. (2026), <em>Animals</em> 16, 3147, Fig. 8. CC BY 4.0.</figcaption>
</figure>

Diet1(S), which had the highest predicted age, also had the shortest survival, while Diet2(M), with a low predicted age, outlived Diet1(S). The authors suggested that the two indicators may capture partly overlapping aspects of diet performance, but made clear that no formal association between them was tested and that the pattern was not consistent across all diets.

---

## Significance

This study shows that consumption alone is not enough to evaluate a pollen substitute. The three substitutes were eaten in equal amounts, yet their gene expression, predicted biological age, and survival differed. The authors named **Diet2(M) as a priority candidate for colony-level evaluation**: its baseline expression resembled the reference diet, its predicted age was low, and it outlived Diet1(S). A Korean patent application has also been filed in connection with the diet formulations evaluated in this study.

The authors stressed that the results call for caution. Diet1(S) also contained Bacillus-fermented soybean, so the performance of Diet2(M) cannot be attributed to fermentation alone, and because the viability of the bacteria in the diet and their persistence in the gut were not examined, no probiotic effect has been demonstrated. Above all, no bees died during heat exposure, recovery and survival after exposure were not followed, and the survival assay did not include heat, so **it cannot be concluded that Diet2(M) makes bees more tolerant of heat**.

There are other limitations as well. There were three cages per diet, and cage experiments cannot reproduce the social organization or thermoregulation of a colony. Consumption is an apparent value that could not separate evaporation and spillage, and expression was normalized to a single reference gene, *β-actin*, whose stability was not independently validated. The predicted-biological-age model needs further validation across other diets, ages, stressors, and colony conditions. The authors identified measuring nutrient intake, molecular responses at multiple time points, tracking of recovery and survival, and field colony evaluation as the next steps.

Finding good supplemental feeds for a world with scarcer pollen and more frequent heat means looking not only at how much bees eat, but at what that food changes in their bodies. This study offers a way to choose diets by placing molecular indicators, a model-estimated age, and survival in a single framework.

---

## References

- Kim, H., Frunze, O., Han, S. M., Woo, S. O., Jung, J., & Kwon, H.-W. (2026). Integrated Assessment of Pollen Substitute Diets in Honey Bees Based on Transcriptional Responses, Immune-Derived Predicted Biological Age, and Survival. *Animals*, 16, 3147. https://doi.org/10.3390/ani16193147
- Kim, H., Frunze, O., Han, S. M., Woo, S. O., Jung, J., & Kwon, H. W. (2026). Diet Quality Shapes Metabolic and Immune Transcriptional Responses of Honey Bees Under Acute Heat Stress. *Insects*, 17, 780. https://doi.org/10.3390/insects17080780
- Frunze, O., Kim, H., Yun, Y., Woo, S. O., Lee, S.-J., Bae, Y., & Kwon, H.-W. (2026). Immune-derived biological age as a machine learning predictor of health in the honey bee model. *Ecological Informatics*, 96, 103797. https://doi.org/10.1016/j.ecoinf.2026.103797
- Hwang, C. Y., Cho, E.-S., Lim, H. J., & Seo, M.-J. (2026). In vitro evaluation of *Bacillus subtilis* isolated from *Apis mellifera* for potential use as a probiotic feed additive in honeybees. *Scientific Reports*, 16, 3708. https://doi.org/10.1038/s41598-025-33832-8
