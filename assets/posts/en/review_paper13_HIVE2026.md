# Teaching AI Taxonomy with 2.1 Million Insect Photos: HIVE, a 19-Level Hierarchical Pest Dataset

When a farmer spots an unfamiliar bug in the field, the first question is always "What is this?" Whether it is a crop-damaging pest or a harmless passer-by, and which species it is, determines whether to control it, and when and how. Recognizing pests accurately and quickly is **the starting point of precision agriculture and sustainable pest management**.

The problem is that insects are the most species-rich group of animals on Earth. Countless species look alike, and telling them apart takes taxonomists with years of training. Deep learning–based pest recognition has recently attracted a great deal of research, but AI only knows what it has seen. Existing pest datasets used for training have lacked species diversity and image numbers, and above all they have lacked the **detailed taxonomic-level information** needed for effective training.

In 2020, this lab showed that deep learning could distinguish mosquitoes at an expert level using about 3,600 photos of eight disease-vector species. Six years later, the same lab's answer is on a completely different scale: **13,434 categories, 2,106,735 pest images, and 19 levels of taxonomic annotation for every image.** Its name is HIVE—Hierarchical Identification in Visual Entomology.

The key contribution of this paper is not a single new model but **the foundation itself** on which AI can learn insects the way a taxonomist does.

> **Kim, M., Choi, J. H., Park, J., Frunze, O., Kahng, S., Choi, B., Kang, W., & Kwon, H. W. (2026).** HIVE: Hierarchical identification in visual entomology for pest recognition. *Ecological Informatics*, 97, 103911. https://doi.org/10.1016/j.ecoinf.2026.103911

---

## Background

The performance of a deep learning model is ultimately determined by its data. General object recognition advanced quickly in part because large datasets with many categories and images were available. Pest recognition is no different. The authors point out three limitations of existing pest datasets.

First, **insufficient species diversity.** The pests encountered in the field are extremely diverse, and a model trained on a dataset that covers few species is helpless when it meets species it has never learned. Second, **limited samples.** Distinguishing look-alike species requires enough photos of each species, taken from varied angles and in varied conditions. Third, **no detailed taxonomic levels.** Biological classification is hierarchical by nature: species belong to genera, genera to families, families to orders. Yet existing datasets did not contain this hierarchical information to the extent needed for effective training.

What was needed, then, was a dataset that is broad (many species), deep (many images) and structured (hierarchical information).

**Research question**: If a large-scale pest image dataset is built that combines species diversity, image volume and hierarchical taxonomic information, can AI accurately identify pests across multiple taxonomic levels and perform better on existing pest datasets?

---

## The HIVE Dataset: Scale in Numbers

HIVE is a large-scale benchmark dataset of **2,106,735** insect pest images spanning **13,434 categories**. Each image is annotated across **19 taxonomic levels**.

The size of these numbers becomes clear in comparison with the lab's 2020 mosquito classification study, whose dataset contained eight species and about 3,600 images. HIVE is roughly 580 times larger in images and more than 1,600 times larger in categories. The work has moved from a single lab collecting data on one group of insects to building a benchmark that covers a vast range of pests.

The number 19 also matters. The main ranks of biological classification taught in school are seven: kingdom, phylum, class, order, family, genus and species. HIVE records each image's taxonomic position at a much finer 19 levels. In other words, a single photo carries not just one answer to "What species is this insect?" but 19 answers spanning multiple layers of the classification system.

The authors explain that the dataset provides **fine-grained morphological cues** across diverse species—enough species and images for a model to learn the subtle differences in form needed to tell similar species apart.

---

## Hierarchical Classification: One Photo, Answers at Many Levels

The first word in HIVE's name is "Hierarchical." Consider how a taxonomist identifies an unfamiliar insect and the importance of this idea becomes clear. Experts usually do not guess the species name from the outset. They first narrow down the order, then the family, and finally arrive at the species.

HIVE builds this taxonomic structure directly into the data. As a result, models trained on HIVE can classify pests accurately **across multiple hierarchical taxonomic levels**, rather than at a single level. Being able to give answers not only at the species level but at several ranks above it is the decisive difference from single-label datasets.

---

## Key Findings

### 1. Accurate pest recognition across multiple taxonomic levels

By providing fine-grained morphological information across diverse species, HIVE strengthened pest recognition and enabled accurate classification across multiple hierarchical taxonomic levels. The result shows that when data breadth, depth and hierarchical structure come together, AI can understand insects within the framework of taxonomy.

### 2. Stronger on other pest datasets too

The real value of a large dataset shows up outside that dataset. In deep learning, a common approach is to first train a model on a large dataset (pretraining) and then use it as a starting point, retraining it for a new task. The 2020 mosquito study, too, used weights pretrained on ImageNet, a general image dataset.

The authors applied models pretrained on HIVE to other existing pest datasets. The HIVE-based models achieved downstream performance that **consistently surpassed models pretrained on widely used benchmarks**. This means a model that has learned insects at scale and hierarchically is a better starting point for pest recognition.

### 3. Finding look-alike species from photos of unseen pests

HIVE also supports **retrieving morphologically similar species** when given an image of a pest not seen during training. From a single photo, it can propose candidates: "these are the species that look like this insect." The authors emphasize that this capability can provide practical support to non-expert users without specialized taxonomic knowledge—a way for people who have never studied taxonomy to obtain a lead in identifying a pest.

---

## Significance

The paper's greatest significance is that it tackles head-on the **data problem** that has been the bottleneck of AI pest recognition. With 13,434 categories, more than 2.1 million images and annotations at 19 taxonomic levels, HIVE targets all three limitations of existing datasets at once: species diversity, sample numbers and taxonomic-level information. And the finding that models trained on HIVE consistently outperformed existing pretrained models on other pest datasets shows that this dataset can serve as a starting point for pest recognition research as a whole.

Within the lab's trajectory, this study is an extension of the 2020 *Scientific Reports* paper. If the question then was "Can deep learning distinguish eight look-alike mosquito species like an expert?", the question now has widened to "Can AI understand a vast range of pests within the hierarchical structure of taxonomy?" Image-based insect identification research that began with a few disease-vector mosquito species has now expanded into a general-purpose foundation covering more than ten thousand categories.

It matters in practical terms as well. Retrieving look-alike species from a photo of an unseen pest can offer real support in the field, where help from taxonomists is hard to come by. Accurate identification is a prerequisite for precision agriculture, which aims at higher crop yields and sustainable pest management. Details of the model architectures and per-level performance figures can be found in the original paper.

---

## References

- Kim, M., Choi, J. H., Park, J., Frunze, O., Kahng, S., Choi, B., Kang, W., & Kwon, H. W. (2026). HIVE: Hierarchical identification in visual entomology for pest recognition. *Ecological Informatics*, 97, 103911. https://doi.org/10.1016/j.ecoinf.2026.103911
- Park, J., Kim, D. I., Choi, B., Kang, W., & Kwon, H. W. (2020). Classification and Morphological Analysis of Vector Mosquitoes using Deep Convolutional Neural Networks. *Scientific Reports*, 10, 1012. https://doi.org/10.1038/s41598-020-57875-1
