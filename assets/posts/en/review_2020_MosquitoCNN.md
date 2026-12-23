# Where Does Deep Learning Look on a Mosquito? A Neural Network for Vector Mosquito Classification and the Experts' Morphological Keys

Mosquito surveillance begins with working out which species ended up in a trap. Malaria is carried by *Anopheles* mosquitoes, Japanese encephalitis by *Culex tritaeniorhynchus*, and dengue and Zika by *Aedes albopictus*, so which species were caught, and how many, is itself a risk signal for an area. Yet this identification is still manual work in which trained researchers check morphological features one by one under a microscope, and the number of taxonomic experts has declined sharply.

Attempts to identify species from images alone go back a long way. But earlier methods needed images that are hard to obtain, such as photographs of wings laid flat, and their accuracy fell short of experts'. Mosquitoes caught in the field come in all postures, and many have lost legs or have bodies that are dried and distorted.

This study trained deep convolutional neural networks (DCNNs) on about 3,600 photographs of such field-style specimens, taken as they were, and reached **more than 97% classification accuracy**. By drawing heatmaps of the body regions the networks used for their decisions, it also showed that these regions **overlap substantially with the morphological keys used by taxonomic experts**.

> **Park, J., Kim, D. I., Choi, B., Kang, W., & Kwon, H. W. (2020).** Classification and morphological analysis of vector mosquitoes using deep convolutional neural networks. *Scientific Reports*, 10, 1012. https://doi.org/10.1038/s41598-020-57875-1

---

## Background

Image-based insect classification developed by extracting human-designed features, such as color, texture, geometric features like area and perimeter, and the shape of wing venation, and feeding them to a classifier. Designing such features requires domain expertise, and they are easily disturbed by the specimen's pose, scale and lighting. Existing mosquito datasets usually held no more than a few dozen wing images per species, which are also hard for non-experts to produce.

Since 2012, DCNNs have delivered state-of-the-art performance in many image recognition tasks and have begun to be applied to insect classification. However, earlier studies dealt with insects from different families with clear differences in appearance. It had not been shown whether DCNNs can overcome the problem within the mosquito family, where species resemble each other while individuals of the same species look very different, nor whether the features a network learns on its own resemble human classification criteria.

**Research question**: How accurately can state-of-the-art DCNNs classify photographs of field-captured mosquitoes with high inter-species similarity and large intra-species variation? And which parts of the mosquito does the network use to tell species apart?

---

## Dataset: Photographing Specimens as They Are

The researchers chose five major Korean vector mosquitoes as target species: *Aedes albopictus* (Zika, dengue), *Ae. vexans* (Zika, West Nile), *Anopheles* spp. (malaria), *Culex pipiens* (West Nile) and *Cx. tritaeniorhynchus* (Japanese encephalitis). *Ae. dorsalis*, *Ae. koreicus* and *Cx. inatomii*, which are often confused with these, were grouped into a single "less-potential" vector class, giving **six classes** in total. *Anopheles* was kept as one class because its species are hard to separate by morphology.

*Ae. albopictus* and *Cx. pipiens* came from colonies reared in the Incheon National University insectary, and the others were collected in Tanhyeon, Paju (Gyeonggi Province). With a digital microscope, 3–5 images were taken of each specimen while varying posture, angle and light intensity, yielding about 600 images per target species (about 3,000) plus 600 images of the three less-potential species. The original images (2952×1944 pixels) were reduced to 420×314 pixels to mimic typical off-the-shelf cameras.

---

## Models and Training: Augmentation and Fine-Tuning

Three contrasting models were compared: **VGG-16**, relatively shallow but with 138 million parameters; **ResNet-50**, 50 layers deep but with 25.6 million parameters; and **SqueezeNet**, a light-weight model for mobile and embedded devices (1.23 million). All three were **fine-tuned**: weights pre-trained on ImageNet were loaded and then retrained on mosquito images (Figure 1).

Eighty percent of the data was used for training (with 5-fold cross-validation), and 20% was held out for testing. To make up for the limited data, **dynamic data augmentation** was applied to both training and test images: random rotation (0–360°), scaling ±15%, brightness ±10%, hue ±10%, and contrast and saturation ±20%.

<figure>
<img src="assets/img/blog/review_2020_MosquitoCNN/fig1.jpg" alt="Schematic of the VGG-16 network extracting features from a mosquito image, classifying it into six classes, and overlaying gradient-weighted feature maps on the original image as a heatmap">
<figcaption><strong>Figure 1.</strong> The flow of classification and visualization in the VGG-16 model. The species of a mosquito image is predicted in two steps: (1) extracting hierarchical features and (2) classifying these features. The feature extractor shows the feature maps generated by the filters of each convolution layer; for visualization, these feature maps are weighted by channel-wise averaged gradients. Source: Park et al. (2020), <em>Sci. Rep.</em> 10, 1012, Fig. 1. CC BY 4.0.</figcaption>
</figure>

Where the network looks was examined with a gradient-based visualization (of the Grad-CAM type). The contribution of each feature map to the score of a given species was computed from gradients, the weighted maps were summed, and the result was overlaid on the original photograph as a heatmap. Shallow layers reveal fine-grained features in small regions, deep layers features over broader regions.

---

## Key Findings

### 1. Data augmentation gave the largest gain in accuracy

With both augmentation and fine-tuning, **VGG-16 reached the highest test accuracy, 97.19%**, followed by ResNet-50 at 96.86% and SqueezeNet at 90.71%. VGG-16 with neither reached only 38.96%. Augmentation was decisive for all three models, raising the test accuracy of VGG-16, ResNet-50 and SqueezeNet by up to 52.2, 35.9 and 31.1 percentage points, respectively. The effect of fine-tuning differed by model: up to 17.8 points for VGG-16, but 3.4 points for ResNet-50 when combined with augmentation. The authors attributed this to the larger benefit of pre-trained initialization for VGG-16, which has more parameters.

Validation accuracy approached 100%, but test accuracy was much lower for most models and settings. The authors read this as a sign of overfitting and presented the test accuracy, measured on data never used in training, as the true baseline performance.

### 2. Generic shallow features can be reused as they are

The researchers varied how much of VGG-16 was retrained. Retraining only the fully connected layers gave 76.05%, lower even than a model trained from scratch without pre-training (91.15%). Accuracy rose to 87.26%, 88.51% and 93.11% as more convolution blocks were retrained, and was highest, 97.19%, when all layers were retrained. The first-layer filters remained generic patterns such as edges, arcs and colors after training. The conclusion is that shallow features learned from generic images can be reused, but capturing mosquito-specific features requires fine-tuning the whole network.

### 3. Like experts, the network mostly looks at the body

The researchers took two or three morphological keys per species from the Korean mosquito identification keys and compared them with the heatmaps (Figure 2). In *Ae. albopictus*, the dark body and the white patches on the abdominal terga were strongly highlighted, while the pale bands on the legs appeared only weakly in shallow layers. In *Ae. vexans*, whose specimens often had dried and contracted abdomens, the yellowish-brown body and scutum were still strong discriminators. For *Anopheles* spp., the network, like experts, used the **spotted wings** but hardly used the long palpus. *Cx. pipiens* was distinguished by body color and abdominal bands, and its wings were hardly used even though they were in good condition. In *Cx. tritaeniorhynchus*, many specimens had damaged legs and proboscis, so the pale band on the proboscis was hardly used, yet the species was classified with **99.8%** accuracy on the basis of the body and wing veins.

<figure>
<img src="assets/img/blog/review_2020_MosquitoCNN/fig2.jpg" alt="Original photographs of two specimens of each of the five target vector mosquitoes shown next to heatmaps from shallow, middle and deep convolution layers">
<figcaption><strong>Figure 2.</strong> Visualization of discriminative regions for the five target vector mosquito species. For two specimens (sample #1, #2) of each species, the original photograph is followed by heatmaps of the discriminative regions captured by the DCNN at shallow (4th), middle (8th or 9th) and deep (12th) convolution layers (redder means more important). (a, b) <em>Aedes albopictus</em>, (c, d) <em>Ae. vexans</em>, (e, f) <em>Anopheles</em> spp., (g, h) <em>Culex pipiens</em>, (i, j) <em>Cx. tritaeniorhynchus</em>. Source: Park et al. (2020), <em>Sci. Rep.</em> 10, 1012, Fig. 6. CC BY 4.0.</figcaption>
</figure>

Overall, for most species the network relied mainly on **the color, size and shape of the body**. Wing patterns were used only for *Anopheles* spp. and *Cx. tritaeniorhynchus*, and legs, proboscis and palpi did not serve as dominant cues. The authors attributed this to damage in field specimens and the low image resolution.

### 4. Misclassifications came from damage and lighting

In the confusion matrix of VGG-16, all five target vector species were classified with at least 96.6% accuracy (*Ae. albopictus* and *Cx. tritaeniorhynchus* 99.8%, *Anopheles* spp. 99.4%, *Cx. pipiens* 99.15%, *Ae. vexans* 96.6%). The less-potential class, which combined three species, was lowest at 92.53%; the authors suggested that mixing three species in one class made it hard to capture representative features. The main misclassifications were *Ae. vexans* labeled as *Cx. tritaeniorhynchus* (2.2%) and less-potential mosquitoes labeled as *Ae. vexans* (6.26%). There were two causes: severely damaged specimens with few legs and distorted, discolored bodies, and lighting that was too dark or too bright to make out body color.

---

## Significance

This study showed that vector mosquitoes of similar appearance can be told apart with more than 97% accuracy from photographs of field-style specimens alone, without preparing the wings. It also quantified that, when data are scarce, combining dynamic augmentation with fine-tuning of pre-trained features is the key. The heatmap analysis showed that the network makes similar use of the experts' morphological keys, particularly those of the body, offering a partial look inside the "black box" decision. The dataset and code were made public in the first author's GitHub repository.

The paper also holds a lead toward field devices. Inference time per image, measured on an embedded board (Nvidia Jetson TX2), was 98.63 ms for VGG-16, 40.18 ms for ResNet-50 and 13.26 ms for SqueezeNet, and SqueezeNet also used the least energy.

The tasks the authors identified are equally clear. *Anopheles* was not separated to species level, and the three less-potential species were merged into one class. Because of specimen damage and resolution, fine keys such as legs and proboscis were hardly used, and lighting conditions caused misclassifications. As next steps, the authors proposed expanding the dataset to cover geographic distribution, life stages and blood-fed state so that more similar cryptic species can be distinguished, and applying the algorithm to in-field devices that monitor and classify mosquito species in real time.

---

## References

- Park, J., Kim, D. I., Choi, B., Kang, W., & Kwon, H. W. (2020). Classification and morphological analysis of vector mosquitoes using deep convolutional neural networks. *Scientific Reports*, 10, 1012. https://doi.org/10.1038/s41598-020-57875-1
- Martineau, C., Conte, D., Raveaux, R., Arnault, I., Munier, D., & Venturini, G. (2017). A survey on image-based insect classification. *Pattern Recognition*, 65, 273–284. https://doi.org/10.1016/j.patcog.2016.12.020
- Selvaraju, R. R., Cogswell, M., Das, A., Vedantam, R., Parikh, D., & Batra, D. (2017). Grad-CAM: Visual explanations from deep networks via gradient-based localization. *2017 IEEE International Conference on Computer Vision (ICCV)*, 618–626. https://doi.org/10.1109/ICCV.2017.74
- Simonyan, K., & Zisserman, A. (2015). Very deep convolutional networks for large-scale image recognition. *3rd International Conference on Learning Representations (ICLR 2015)*. https://arxiv.org/abs/1409.1556
- Iandola, F. N., Han, S., Moskewicz, M. W., Ashraf, K., Dally, W. J., & Keutzer, K. (2016). SqueezeNet: AlexNet-level accuracy with 50x fewer parameters and <0.5MB model size. *arXiv*, 1602.07360. https://arxiv.org/abs/1602.07360
