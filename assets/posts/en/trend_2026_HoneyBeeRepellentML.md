# Finding the Smells Honey Bees Dislike by Computer: Repellents Chosen by Machine Learning Turn Away Bees in the Field

Western honey bees (*Apis mellifera*) help pollinate nearly a third of food crops. Yet over the last decade, beekeepers have reported losing more than 60% of their hives every year, with parasites such as *Varroa* mites, climate change and pesticides named as contributing factors. Workers that forage in pesticide-treated fields carry pesticide residues back to the hive, which threatens colony survival even at sublethal doses.

Researchers at the University of California, Riverside (UC Riverside) propose adding odorants that honey bees dislike to pesticides, so that bees stay away from treated crops. The obstacle is that such odorants are hard to find. Honey bees smell with more than 170 odorant receptor genes and 21 IR genes. According to the authors, in the 20 years since the insect odorant receptor families were identified, not a single new repellent odorant has been registered with the U.S. Environmental Protection Agency (EPA) for use in a new insect repellent product.

The study was published in *eLife* by co-first authors Joel Kowalewski of the Department of Molecular, Cell and Systems Biology at UC Riverside and Barbara F. Baer-Imhoof of the Centre for Integrative Bee Research (CIBER) in the university's Department of Entomology, with Anandasankar Ray of the Department of Molecular, Cell and Systems Biology as corresponding author. The team built a **machine-learning model** that predicts whether a molecule will repel honey bees from its 3D structure alone, and picked candidates through two rounds in which laboratory behavior results were fed back into training. The compounds chosen this way went beyond the laboratory and repelled even **bees flying freely in the field**.

> **Kowalewski, J., Baer-Imhoof, B. F., Guda, T., Luy, M., DePalma, P., Baer, B., & Ray, A. (2026).** Machine learning of honey bee olfactory behavior identifies repellent odorants in free-flying bees in the field. *eLife*, 14, RP104831. https://doi.org/10.7554/eLife.104831

---

## Background

Most odorants that reach a honey bee's antennae activate or inhibit several receptors at the same time. This combinatorial code lets a limited number of receptors distinguish countless odors, but it also makes modeling hard. The pathways from odor evaluation to behavioral decisions are still poorly understood, and the authors judged that learning enough about the olfactory system to build receptor-level predictive models would take years and significant funding.

The authors had previously used machine learning to predict mosquito repellents and human odor perception, but unlike for mosquitoes, far less repellent data exist for honey bees. Previously proposed bee repellent candidates, such as 2-heptanone and lavender and thyme essential oils, have shown low efficacy that makes them impractical in agricultural settings.

**Research questions**: Can repellency to honey bees be predicted from chemical structure using only a small amount of bee behavior data? Do the predicted compounds actually repel bees in the laboratory and in the field? And do they avoid repelling other insects as well?

---

## Method 1: Learning "Unpleasant Smells" from 3D Structure

The authors assembled a training set from published honey bee olfactory behavior data: 184 chemicals at first and 203 in the later round. Chemicals with a literature repellency score (maximum 5) above 1 were labeled "repellent", and neutral or attractive ones "inactive"; the data were split 90:10 into training and test partitions.

For each chemical, a 3D structure was generated with RDKit and optimized with the MMFF94 force field, and AlvaDesc computed 5,290 physicochemical features describing properties such as molecular shape. Feature importance was evaluated with recursive feature elimination and a support vector machine (SVM) with a radial basis function (RBF) kernel over 250 partitions (10-fold cross-validation repeated 25 times), and the features were re-ranked with other algorithms to select 45 features for the first model. Final predictions combined three algorithms, an SVM, a gradient boosting machine and a regularized random forest, and the average cross-validated AUC was 0.88.

With this model, the authors evaluated about 45 million molecules in the MolPort database and selected 139 structurally diverse chemicals with repellency scores of 0.9 or higher.

---

## Method 2: Feeding Test Results Back into Training

The training set included compounds such as benzaldehyde and geraniol that also repel other insects. Because a repellent to be mixed with pesticides should preferably not repel pest insects, the authors first tested some of the candidates on the fruit fly *Drosophila melanogaster* using apple cider vinegar-baited traps, and passed on to bee testing only those compounds that reduced fly trap entry by less than 50%.

The bee test was a two-choice assay in 15 cm Petri dishes. Filter papers on the two sides were treated with solvent (acetone) or a candidate compound and topped with honey water; five hungry workers of foraging age (13–19 days old) were then placed in the dish and filmed for 1 hour to record which side's honey the first bee fed from. For many of the 15 first-round candidates the bees favored the control side, but in McNemar tests only BR1 (p = 0.001) and the reference repellent DEET (p < 0.0001) were significant.

The authors added the quantitative data for these 15 compounds to the training set, rebuilt the model and screened about 10 million compounds anew. Because evaporation rate may affect how long a repellent stays effective in the field, they also built a vapor pressure prediction model from 1,931 compounds. They then selected 28 compounds with high predicted repellency that fell into three vapor pressure categories (very low VP solids and liquids, and low VP liquids). In the second round, using 70 μL of pure honey instead of honey water raised participation from 68% to 81% and also allowed honey consumption on each side to be assessed after 1 hour.

---

## Key Findings

### 1. Most second-round candidates repelled bees in the laboratory

For most second-round candidates, the first bee chose the honey on the control side (Figure 1B). Thirteen of the 28 compounds are marked as significant in the figure, and the repellent effects were reproduced across three or more different colonies. For 15 of the 28, bees drank significantly less honey on the treated side than on the control side (Figure 1C).

<figure>
<img src="assets/img/blog/trend_2026_HoneyBeeRepellentML/fig1.jpg" alt="Figure showing the two-round machine learning pipeline, honey bee first choices and honey consumption for 28 second-round candidates, and fly trap entry for the top seven compounds">
<figcaption><strong>Figure 1.</strong> Reiterative training of machine learning models and testing of predicted honey bee repellents. (A) The overall two-round computational-behavior pipeline. (B) Percentage of two-choice plate assays in which the first bee chose the repellent-treated side or the control side; 70 μl of pure honey was placed in both containers. (C) Average honey consumption from containers on each side in the two-choice plate assays (N = 460 plates). (D) Mean percentage of fruit flies caught in traps treated with predicted repellents at the rate used in field tests (0.1 mg/cm²) and baited with 10% apple cider vinegar (N = 10–14 trials, ~20 flies per trial). Source: Kowalewski et al. (2026), <em>eLife</em> 14, RP104831, Fig. 3. CC BY 4.0.</figcaption>
</figure>

### 2. Compounds that repelled bees did not repel fruit flies

When the seven compounds with the strongest repellency in bees, ethyl m-tolylacetate (BR3.15), N-(3-ethoxypropyl)(2-iodophenyl)carboxamide (BR3.30), ethyl 2-(2,3-dihydro-1H-inden-1-yl)acetate (BR3.3A), 3-bromo-N-ethylbenzamide (BR3.47), ethyl 2-iodobenzoate (BR3.81), 2-isopropoxy-1,2-diphenylethanone (BR4.5) and hexanophenone (BR3.5), were tested at the field application rate (~0.1 mg/cm²), the flies avoided none of them relative to the control (Figure 1D). The authors took this to suggest that the new repellents do not repel other insects such as fruit flies.

### 3. Bees in the field also avoided treated food

The final test made use of robbing, the behavior in which foraging bees steal unguarded honey. The authors treated three wax foundations, sprayed with honey diluted 50% in water, with solvent (acetone), a candidate compound or DEET at the same rate (~0.1 mg/cm²), and set them up 5 m in front of a row of hives. The positions of the foundations were randomly shifted, and bees were counted every 5 minutes up to 25 minutes, when the control no longer attracted bees.

<figure>
<img src="assets/img/blog/trend_2026_HoneyBeeRepellentML/fig2.jpg" alt="Photo of the field robbing assay, time course of honey bee visits to each wax foundation, and bar charts of cumulative visits">
<figcaption><strong>Figure 2.</strong> Field testing of top repellents using robbing assays. (A) A robbing assay. (B) Time course of the mean number of foraging honey bees visiting foundations treated with each compound (0.1 mg/cm²). DEET was the positive control and acetone the negative control in each assay (N = 6–18). (C) Mean number of bees for each compound summed over the time points in B. (D) Mean cumulative visits for two compounds tested at the regular dose (0.1 mg/cm²) and half dose (0.05 mg/cm²) (N = 4). Kruskal–Wallis tests were used for pairwise comparisons. Source: Kowalewski et al. (2026), <em>eLife</em> 14, RP104831, Fig. 4. CC BY 4.0.</figcaption>
</figure>

According to the text, all seven compounds showed repellency, and three of them repelled bees until the end of the assay (Figure 2B). In Figure 2C, significantly fewer cumulative visits than the acetone control are marked for six compounds, all except hexanophenone (BR3.5). BR3.5 had few visits in the first 5 minutes, but from 15 minutes onward it drew as many bees as the control or more. The two top-scoring compounds, BR4.5 and BR3.81, still showed significant repellency at half the concentration (0.05 mg/cm²) (Figure 2D), although the authors stated in their published response to reviewers that repellency was reduced at the half dose.

---

## Significance

The authors conclude that these results show that honey bee aversive responses can be modeled from chemical structure alone and that strong repellents can be efficiently screened from millions of compounds. The field assays suggest that repellent odors could reduce bee activity in treated areas and lower the risk of pesticide exposure, and the authors see the approach as extendable to other species.

There are limitations. The first-round training data were a small set compiled from older studies with differing assays and concentrations. A reviewer noted a lack of quantitative evidence for improvement in the second round of training, and the authors replied that the success rate in behavior assays rose from about 20% in round 1 to over 50% in round 2. Fruit flies are not true agricultural pests, and testing real pest species was outside the scope of this study. The field assays were also done on wax foundations in front of hives rather than on pesticide-treated crops, and a half dose was additionally tested for only two compounds. The authors say further work is needed to optimize effectiveness, assess long-term effects on bee behavior and colony health, and develop application strategies for integration into pest management. Because patent applications are pending, the code is available on request for non-commercial use only, and some authors are inventors on a related patent application.

---

## Connections to Our Research

Our institute has compared the antennal olfactory systems of the Western honey bee (*Apis mellifera*) and the Eastern honey bee (*Apis cerana*), and has reported that the miticide fluvalinate and the herbicide 2,4-D impair honey bee olfactory responses and learning and memory even at sublethal exposure. This study addresses the same problem from the side of reducing pesticide exposure itself. However, the repellents were tested only in *A. mellifera*, so this paper does not tell us how they would act in *A. cerana*.

The institute has also tested mosquito repellents that combine plant essential oils with vanillin in the laboratory and in the field, and carries out research combining biosensors with artificial intelligence. This study's approach of predicting insect behavior from odorant structure is worth noting as one way of using artificial intelligence in the search for repellents.

---

## References

- Kowalewski, J., Baer-Imhoof, B. F., Guda, T., Luy, M., DePalma, P., Baer, B., & Ray, A. (2026). Machine learning of honey bee olfactory behavior identifies repellent odorants in free-flying bees in the field. *eLife*, 14, RP104831. https://doi.org/10.7554/eLife.104831
- Robertson, H. M., & Wanner, K. W. (2006). The chemoreceptor superfamily in the honey bee, *Apis mellifera*: expansion of the odorant, but not gustatory, receptor family. *Genome Research*, 16, 1395–1403. https://doi.org/10.1101/gr.5057506
- Paoli, M., & Galizia, C. G. (2021). Olfactory coding in honeybees. *Cell and Tissue Research*, 383, 35–58. https://doi.org/10.1007/s00441-020-03385-5
- Rieth, J. P., Wilson, W. T., & Levin, M. D. (1986). Repelling honeybees from insecticide-treated flowers with 2-heptanone. *Journal of Apicultural Research*, 25, 78–84. https://doi.org/10.1080/00218839.1986.11100697
- Jung, J. W., Park, K. W., Oh, H.-W., & Kwon, H. W. (2014). Structural and functional differences in the antennal olfactory system of worker honey bees of *Apis mellifera* and *Apis cerana*. *Journal of Asia-Pacific Entomology*, 17(3), 639–646. https://doi.org/10.1016/j.aspen.2014.01.012
- Lim, S., Yunusbaev, U., Ilyasov, R., Lee, H. S., & Kwon, H. W. (2020). Abdominal contact of fluvalinate induces olfactory deficit in *Apis mellifera*. *Pesticide Biochemistry and Physiology*, 164, 221–227. https://doi.org/10.1016/j.pestbp.2020.02.005
- Yun, Y., Kim, H. J., Lim, S.-H., Lee, J.-H., & Kwon, H. W. (2023). Cognitive impairment caused by abdominal exposure with fluvalinate in the Western honey bee, *Apis mellifera*. *Apidologie*, 54, 48. https://doi.org/10.1007/s13592-023-01026-8
- Kim, H., Frunze, O., Kim, K.-H., & Kwon, H.-W. (2025). Sub-lethal exposure to 2,4-Dichlorophenoxyacetic acid disrupts nursing and foraging behaviors in honey bees. *Environmental Pollution*, 368, 125812. https://doi.org/10.1016/j.envpol.2025.125812
- Kwon, H. W., Kim, S.-I., Chang, K.-S., Clark, J. M., & Ahn, Y.-J. (2011). Enhanced repellency of binary mixtures of *Zanthoxylum armatum* seed oil, vanillin, and their aerosols to mosquitoes under laboratory and field conditions. *Journal of Medical Entomology*, 48(1), 61–66. https://doi.org/10.1603/ME10042
