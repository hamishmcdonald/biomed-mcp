---
title: "chick"
year: ""
doi: ""
source_format: "latex"
source_path: "levin_archive\papers\0000UnknownChickLatex"
quality: "ok"
quality_reasons: ""
---

# chick

addressline=1 University of Arkansas, 
 city=Fayetteville,
 postcode=72701, 
 state=Arkansas,
 country=USA
 addressline=4703 US HWY 412 E, 
 city=Siloam Springs,
 postcode=72761, 
 state=Arkansas,
 country=USA
 addressline=1260 W. Maple, POSC O-114, 
 city=Fayetteville,
 postcode=72701, 
 state=Arkansas,
 country=USA

## Abstract

Chick sexing, the process of determining the gender of day-old chicks, is a critical task in the poultry industry due to the distinct roles that each gender plays in production.
While effective traditional methods achieve high accuracy, color, and wing feather sexing is exclusive to specific breeds, and vent sexing is invasive and requires trained experts. To address these challenges, we propose a novel approach inspired by facial gender classification techniques in humans: **facial chick sexing**. This new method does not require expert knowledge and aims to reduce training time while enhancing animal welfare by minimizing chick manipulation. We develop a comprehensive system for training and inference that includes data collection, facial and keypoint detection, facial alignment, and classification. We evaluate our model on two sets of images: Cropped Full Face and Cropped Middle Face, both of which maintain essential facial features of the chick for further analysis. Our experiment demonstrates the promising viability, with a final accuracy of 81.89 **Dataset**: We obtained a dataset of facial images of one-day-old chicks, consisting of a total of 5,727 images captured from 184 female and 169 male chicks. The dataset has been carefully annotated by 2 poultry experts and 2 computer vision experts.
 **Methodology**: We introduce an automated chick sexing system capable of accurately identifying the gender of day-old chicks. This system comprises of five components: chick face localization, facial chick keypoint detection, facial chick alignment, feature extraction, and gender classification. Designed as an end-to-end framework, our system provides a comprehensive solution for efficient and adequate chick sexing.

Chick Sexing, Poultry Non-invasive Computer Vision (CV) Gender Classification Deep Learning (DL)
 

## Introduction

The classification of male or female broilers, namely chick sexing, is the crucial initial step for raising sexed flocks of broilers, female-only layers, and other practices to increase efficiency and profitability in the poultry industry. For mass broiler production, male broilers are preferred due to their higher meat yield, growth rate, food intake, and uniformity in size {{cite key="weimerskirch2000sex" text="Weimerskirch et al., 2000"}} {{cite key="alin2019non" text="Alin et al., 2019"}}. Regarding higher meat quality, there is no evidence that one gender is a better choice than the other {{cite key="abdullah2010growth" text="Abdullah et al., 2010"}}. In the egg production industry, if the chicks are not gender-classified in the early stages and raised until visible cues are observable, there would be the burden of the feeding the undesired males {{cite key="he2019simple" text="He et al., 2019"}}. Therefore, several traditional methods have been devised and applied to day-old chicks to avoid this. Wing feather sexing technique is based on the growth rate and length of the primary and secondary wing feathers {{cite key="dakpogan2012effectiveness" text="Dakpogan et al., 2012"}}. Unfortunately, this can only be applied to specific chicken breeds due to its genetics {{cite key="jia2023review" text="Jia et al., 2023"}}. Vent sexing is a comprehensive technique introduced by the Japanese in the 1930s, involving examining the cloaca area to detect gender-exclusive features {{cite key="biederman1987sexing" text="Biederman et al., 1987"}}. Despite the proven high accuracy, vent sexing requires a long training period and expert knowledge to recognize subtle decisive clues between the genders. Moreover, it can hurt the chick if not carried out properly. Considering those challenges, there is a need for a new non-invasive method in this field. This need for innovation has led to the exploration and implementation of machine learning and computer vision techniques offering a transformation of the industry.

Regarding humans, many researchers have proposed to classify gender through body appearance, voice, gait, and facial features, from these, facial features have been the most prevalent. Facial features are one of the most reliable characteristics for both human beings and computer systems to carry out the task of gender recognition. In earlier approaches, the process of facial gender classification could be summarized into four main steps: face detection, image pre-processing and enhancement, facial feature extraction and classification. The last two steps played important roles in the performance of the method. Principal Component Analysis (PCA) {{cite key="buchala2005role" text="Buchala et al., 2005"}}, Gabor wavelet {{cite key="leng2008improving" text="Leng et al., 2008"}}, Scale Invariant Feature Transform (SIFT) {{cite key="zhang2011hierarchical" text="Zhang et al., 2011"}}, Local Binary Patterns (LBP) {{cite key="li2012gender" text="Li et al., 2012"}} and Histograms of Oriented Gradients (HOG) {{cite key="lee2013novel" text="Lee et al., 2013"}} were some of the popular feature extractor to obtain facial features. They were then fed to machine-learning classifiers such as Random Forest {{cite key="khan2019automatic" text="Khan et al., 2019"}}, Support Vector Machine (SVM) {{cite key="lee2010automatic" text="Lee et al., 2010"}} or Adaboost {{cite key="afifi2019afif4" text="Afifi et al., 2019"}} for the final prediction. Thanks to the rapid development of deep learning methods, Convolutional Neural Network (CNN) not only reduced the workload by merging the two mentioned tasks but also boosted the accuracy by considerable margin {{cite key="sumi2021human" text="Sumi et al., 2021"}}. With the current large quantity of training data and the advancement of deep learning models, human facial gender classification has already not been a significant issue in recent years. 

However, whether the human face detection and gender classification technique could be transferred to young chickens is still an open question. The human face and the chicken face do not share similar structures. While adult chickens can be discerned by the comb, day-old chicks seemingly look alike without noticeable visual clues. Motivated by this issue, our work aims to explore and evaluate the adaptation of the human-based method on the faces of day-old chicks and evaluate if this is a viable approach for chick gender identification. Building on this, the application of facial chick sexing introduces several advancements. Contrasting with traditional methods, this new approach is non-invasive, does not require expert knowledge, and reduces stress on the chicks, thereby enhancing animal welfare. 

Our contributions are summarized as follows:

 
 
 
 **Dataset**: A dataset containing a total of 5,727 images of one-day-old face chicks from 184 female and 169 male chicks. The dataset was carefully annotated by two computer vision experts and two poultry experts. Both chick face location, facial keypoints, and gender were annotated.
 **Methodology**: We introduce an automated chick sexing system capable of accurately identifying the gender of day-old chicks. This system comprises five components: chick face localization, facial chick keypoint detection, facial chick alignment, feature extraction, and gender classification. Designed as an end-to-end framework, our system provides a comprehensive solution for efficient and precise chick sexing.
 

To the best of our knowledge, this work represents the pioneering effort to explore the automated recognition of chick sexing through computer vision technologies, leveraging facial analysis to discern the gender of day-old chicks based on their facial features.

## Related work

This section reviews the progress from conventional sexing techniques, including vent and wing feather sexing, to the application of deep learning models for the automation of the existing manual works. It then transitions to a review of the human gender recognition methods. The discussion concludes with our proposed method inspired by these advancements in human gender recognition, tailored to develop a new approach for chick sexing.

### Chick Sexing

#### Feather Sexing

Wing feather sexing is an easier and simplified method to classify day-old chicks by gender. This method consists of analyzing the length of the primary and secondary wing feathers. If they have a gene for fast feathering, meaning that the primary feather is longer and thicker than the covert feather, it is determined to be female. On the contrary, if they have a gene for slow feathering, meaning that the primary and covert feather have the same length meaning, it is determined to be male {{cite key="england2023influence" text="England et al., 2023"}}. The K gene, located in the Z chromosome, determines the growth feather rate in chicks. Some of the advantages of implementing this method are that it does not require trained experts to reproduce this classification, it is less invasive for the chick, it is also safer and reasonably fast. On average, a trained person can sex between 2,000-2,500 chicks per hour {{cite key="nandi2003sex" text="Nandi et al., 2003"}}. This process acquires between 80 Initial investigations, such as {{cite key="jones1991edge" text="Jones et al., 1991"}}, explored machine vision techniques for feather sexing, using edge detection algorithms to automate the gender identification process. While these initial methods showed promise, they achieved lower accuracies ranging from 50 #### Vent Sexing

The technique widely used in large-scale hatcheries for gender determination is vent sexing. This technique compared to wing feather can be applied to any type of chicks. It consists of turning the chick up side down and gently exposing the cloacal area. Before the exposure, it is necessary to expel any fecal debris from the vent that may interfere with the observation {{cite key="kalejaiye2021poultry" text="Kalejaiye--Matti et al., 2021"}}. To identify the sex of the chick, we focus on the lower cloacal area. If we find a white small genital bump, it will be determined as male. Otherwise, it will be determined as female. Improper exposure of the chick's genital organs can cause minor or major injuries, or transmission of viruses causing early death {{cite key="phelps2003automated" text="Phelps et al., 2003"}} {{cite key="iswati2020sexing" text="Iswati et al., 2020"}} {{cite key="england2021sexing" text="England et al., 2021"}}. In addition, the complexity of this technique requires a high level of precision to detect the unique characteristics of each gender. Therefore, this complex technique needs to be performed by expert trainers, requiring approximately 18 months of training. On average, a trainer can sex between 800-1,000 chicks per hour {{cite key="nandi2003sex" text="Nandi et al., 2003"}}. Despite the drawbacks, it presents one of the better accuracies among other techniques, achieving a high accuracy of 97 In 2023, {{cite key="xiashu2024automatic" text="Technology}, 2024"}} revolutionized the field of chick sexing identification by developing and producing the world's first commercial chick sexing machine. This innovative machine leverages AI algorithms that uses millions of images from almost 30 different species to determine the gender of the chicks, including white-feathered broilers, layers, yellow feathered broilers, and variegated broilers. With only 5 days of training, operators learn to expose the vent towards the detection region of the camera, leaving the machine to automatically scan and capture images for automatic gender identification, reducing the entire process into 3 seconds per chick with an accuracy of 98.5 The integration of state-of-the-art CNN methods into the chick sexing process represents a significant advance in this field, setting the stage for more accurate, less need for experts and less invasive classification techniques in the future.

### Human Facial Gender Classification

Human facial gender recognition has been a significant topic in the research world for years. This interest has been driven by the advancements in deep learning techniques and the increasing availability of large-scale datasets. Initial efforts were based on traditional machine learning methods, utilizing feature extraction techniques such as PCA {{cite key="buchala2005role" text="Buchala et al., 2005"}}, Gabor wavelets {{cite key="leng2008improving" text="Leng et al., 2008"}} and LBP {{cite key="li2012gender" text="Li et al., 2012"}} combined with SVM {{cite key="lee2010automatic" text="Lee et al., 2010"}}, Random Forest {{cite key="khan2019automatic" text="Khan et al., 2019"}} and Adaboost {{cite key="afifi2019afif4" text="Afifi et al., 2019"}} classifiers.

Recent advancements have seen a shift from traditional machine learning methods towards deep learning models {{cite key="gupta2023single" text="Gupta et al., 2023"}}, particularly Convolutional Neural Networks (CNNs). Initially, {{cite key="antipov2016minimalistic" text="Antipov et al., 2016"}} utilized simplified CNN architectures, modifying their depth and showing that shallower CNNs still achieve high accuracy on large dataset without relevant performance loss. Furthermore, {{cite key="jia2016gender" text="Jia et al., 2016"}} demonstrated that deeper CNNs outperform methods like SVMs with LBP features when trained on large and noisy datasets. They also include more contextual information about the face region improving accuracy, achieving 98.90 Different from the existing chick sexing methods, we propose a new technique that focuses on the face of the chicks, leveraging human gender recognition processes. This novel approach aims to explore a non-invasive and semi-automated solution for the poultry industry. 

## Data Acquisition & Labeling

### Overview

As illustrated in Figure , we build a recording system that captures the chick from three distinct angles. Because we have three views within a frame, we only need to select the frames with one high-quality frontal or near-frontal view of the chick's face. Following methods used in human facial gender classification, we require only the chick's face for further analysis. Consequently, given the variability in the chick's head position, we determine several keypoints to align the face straightforwardly. 

### Multi-view Data Collection

The data for this project was supported by one of the Cobb-Vantress facilities, where we were provided with 400 pre-sexed chicks, of which 200 were males and 200 were females. Since the chick's gaze is not always directed toward the camera and it is difficult to adjust its head position to fully face the front camera view, we developed 
a video recording system to increase the likelihood of capturing the chick's frontal facial features. As shown in Figure , our system consists of three Logitech c920 cameras placed at the center and two corners. To minimize the negative impact of the background during the recording process, the cameras are set up inside a box with sides covered in black and LED lights on the roof. This design reduces unwanted illumination reflections, shadows, and distracted objects. Each video is approximately 10 seconds in length, recorded at 30 frames per second in 2K resolution. The three camera views are stacked vertically in every frame. During recording, we rotated the chick to capture more frontal or near-frontal views of its head. 

### Quality Frame Selection

Since we only need the frontal or near-frontal views of the chick's head, only the view per frame that satisfies the requirement is selected. Additionally, even if the view is frontal or near-frontal, we skip the blurry or off-angle images, retaining only those that are clear and of high quality, as depicted in Figure . 

Due to these criteria, 47 chick videos that did not meet the standards were discarded from the study, of which 31 were males and 16 were females. After filtering the initial dataset, a total of 5,727 sequences of images were selected, comprising 2,440 images of 169 male chicks and 3,287 images of 184 female chicks, which constitute the test set for further analysis. The data is structured as outlined in Table .

### Semi-Automatic Data Annotation

As mentioned in section 3.1, we only need the aligned and cropped chick faces to train the gender classification model. However, the original images consistently include redundant background, and the chick's face is not always positioned straightforwardly within the frame. Currently, there is no existing tool to correctly detect and align the chick's face. Therefore, we initially built a small dataset with bounding boxes around the chick faces and crucial keypoints on their faces using the image annotation tool LabelMe {{cite key="labelme2016" text="Wada, 2016"}}. The bounding box locates the chick's face in the image and the keypoints are used for further chick head alignment. These keypoints include the upper nose, middle nose, right eye, right beak, middle beak, left beak and left eye, as shown in Figure . Given the large amount of data, as detailed in Table , we opted for a semi-automatic data annotation procedure. The annotation process is a cycle, in which we initially manually annotate a smaller part of the data (2,315 images) without distinguishing by gender or chick ID. Subsequently, we feed this data into the model for training and allow the model to make predictions on unlabeled images. The predicted information is then revised and corrected, making them the ground truth data. The model is updated with both the old and revised data and used to predict on new data again. This process is repeated until the entire dataset is annotated. By using this technique, we reduce the time and manual effort required for annotation. 

## Chick Face Recognition

Following the four stages of the human facial gender recognition process, we leverage this framework to our facial chick sexing procedure, as shown in Figure :

### Chick Face Localization

To accurately localize and create the bounding boxes around the chick's face, we utilized the pre-trained open-source You Only Look Once (YOLOv5) {{cite key="jocher2022ultralytics" text="Jocher et al., 2022"}} object detection model. This model, originally trained on the COCO dataset {{cite key="lin2014microsoft" text="Lin et al., 2014"}}, was chosen because of its high object detection accuracy. It was further trained on manually annotated bounding boxes and performed inference on a new set of images. The model was configured with an input image size of 640 pixels, a high confidence threshold of 0.8 for object detection, and an intersection over union (IoU) threshold of 0.5 to be considered a true positive detection. Non-maximum suppression was applied as the last step, refining multiple bounding box predictions to the best one, ensuring one detection per object. The application of this model resulted in a performance of 99 ### Keypoints Detection

Based on the resulting cropped chick face according to the predicted bounding box, we adapted and trained the High-Resolution Network (HRNet) {{cite key="wang2020deep" text="Wang et al., 2020"}} model to predict facial landmarks. These facial landmarks were determined using the manual key-points annotations from LabelMe {{cite key="labelme2016" text="Wada, 2016"}}. Although HRNet is widely known for object detection and human pose estimation, we utilized this network for our facial keypoint detection, as human pose estimation similarly requires the localization of human body joint keypoints such as shoulders and knees. Additionally, the preservation of high-resolution representations of the image throughout the entire network allows for precise keypoint detection. This model was originally trained on the large-scale COCO human pose detection {{cite key="lin2014microsoft" text="Lin et al., 2014"}} and keypoint detection train2017 benchmark {{cite key="wang2020deep" text="Wang et al., 2020"}}. 
We utilized a pre-trained model on human data and then trained the model specifically for the chick face framework to enhance the accuracy of our predictions. To achieve this, we customized the weights and modified the final layer of the HRNet model to output the seven specific facial keypoints desired from the input image. 
The application of this model resulted in highly accurate keypoint predictions on the eyes, upper nose, and middle beak. However, after supervision, we observed less accurate results on the left and right sides of the beak, which require further manual fine-tuning in those keypoints. Despite the lower localization accuracy on some keypoints, the model's predictions significantly reduced the time needed for annotating these keypoints compared to manual annotations. 

 

### Face Alignment

 

To adapt the methodology from human facial analysis to day-old chicks, we developed a face alignment algorithm based on manual calculations of the geometry of specific landmarks. Initially, we calculate the midpoint between the left and right eye keypoints using the midpoint formula.

M_1(x_3, y_3) = ( 2, 2 )

However, since the midpoint is calculated in the world image coordinate system, which represents positions in the image relative to real-world dimensions and geometry rather than just pixel positions, we further adjust it relative to the bounding box of the chick's face. This serves as the pivot point for subsequent transformations, ensuring that rotation and scaling are centered on the chick's face. The adjusted midpoint is calculated as follows, where *X* and *Y* represents the top left coordinates of the bounding box. 

M_2(x_a, y_a) = ( M_1 - X, M_1 - Y )

This geometric calculation is critical for determining the angle of rotation $$, derived from the vertical $( y)$ and horizontal $( x)$ differences between the eyes, to align the chick's face frontally, where $ y = y_2 - y_1$ and $ x = x_2 - x_1$. 

 & = & degrees(arctan2( y, x))

Using this calculated angle, we construct a transformation matrix, which allows us to rotate and scale the image around the adjusted midpoint, where $ = scale * cos()$ and $ = scale * sin()$, with 1 as the scaling factor. 

 - M_2[1] & & M_2[0] + (1-) M_2[1] 
 
] 
 
Post-rotation, we transform the bounding box coordinates to fit the newly aligned face, overlaying the transformed bounding box onto the aligned image. Subsequently, we adjust the bounding box containing the chick's face to minimize the content of the natural background within the bounding box area. This process ensures that all chicks are presented in a uniformly frontal or near-frontal position prior to classification.

In addition to geometric alignment, we consider facial pose estimation, focusing particularly on the three cases of picth, yaw, and roll. However, we primarily consider roll and pitch cases, and some cases of yaw, as shown in Figure . During the manual annotation process, we exclude yaw cases where the right and left beak, and right and left eye features are not visible within the frame to the camera. This ensures that the alignment process is robust and that the facial features are optimally positioned for further analysis.

### Data Preparation

Two different sets of input images of the chick's face are investigated and examined in this work: Cropped Full Face images and Cropped Middle Face images. These types were chosen to understand the effect of different facial regions on our analysis.

**i. Cropped Full Face**

The first set of imagery inputs centers around the entire chick face area within the bounding box. This set consists of the resulting images obtained after the facial alignment procedure. 

**ii. Cropped Middle Face**

The second imagery input set aims to exclude more undesired background information and specifically put more weights on the center area of the chick's face. We utilize the Cropped Full Face images derived from the face alignment to further refine the area of interest. This refinement is achieved by employing image binarization thresholding to the grayscale image. The left and right eye key-points are then used to define a mask area, focusing the threshold to isolate the eyes region from the rest of the image {{cite key="kukreja2022segmentation" text="Kukreja et al., 2022"}}. The goal is to detect the leftmost pixel of the left eye and the rightmost pixel of the right eye, assuming these points define the new vertical (left and right) boundaries. The upper beak key-point is used as the horizontal top boundary. To determine the horizontal bottom boundary we identified the lowest key-point among the middle, left and right beak key-points, as it varies for each image depending on the chick's head position. With these new boundaries, we create the new bounding box. 

However, to avoid losing any features with that new bounding box, we add a margin dynamically adjusted based on the distance between the left and right boundaries. To obtain this margin, we first determine the eye distance using the Euclidean distance formula. Then, we examine the space from the leftmost eye pixel to the left boundary of the Cropped Full Face image and from the rightmost eye pixel to the right boundary of the Cropped Full Face image. The eye distance is divided by half the sum of these distances and refined using a scaling factor, ensuring the margin is both proportional and symmetric around the facial features. This process, illustrated in Figure , culminates in defining a new bounding box that guarantees the conservation of the main informative facial features, which forms the Cropped Middle Face .

By using these two sets of input images, we aim to compare the results and determine which facial region provides more accurate and reliable data.

### Feature Extraction

 
In our pursuit to perform chick gender classification, we aim to extract facial features from the chicks. These characteristics are necessary to later determine the gender of the chick. To achieve this, we have selected several deep learning architectures known for their high performance in image classification tasks. The selected backbone networks include AlexNet {{cite key="alom2018history" text="Alom et al., 2018"}}, EfficientNet (i.e., EfficientNet-B0) {{cite key="tan2019efficientnet" text="Tan et al., 2019"}}, Inception (i.e., Inception-V3) {{cite key="szegedy2015going" text="Szegedy et al., 2015"}}, two versions of ResNet (i.e., ResNet-50, 101) {{cite key="he2016deep" text="He et al., 2016"}}, and VGG (i.e., VGG-16) {{cite key="simonyan2014very" text="Simonyan et al., 2014"}}. Each of these networks requires input images $I$ with dimensions of shape $3 H W$ ( (I ^3 H W )), representing RGB images with 3 channels. The initial layers of each backbone network extract the edges and basic features. As the network processes the image through deeper layers, it learns more abstract and complex features, outputting multi-scale feature maps. By leveraging these architectures, we aim to differentiate the gender of the chicks based on their facial features.

### Gender Classification 

 
 

After extracting the features using various CNNs, as shown in Figure , the feature maps are pooled into a feature vector (F_I ^N ). This vector, denoted as (F_I = f_b(I) ), where (f_b ) represents the feature extraction process applied to the input image (I ), is then passed through a binary classifier. We utilize these models, which are pretrained on the ImageNet dataset {{cite key="deng2009imagenet" text="Deng et al., 2009"}}, and modify the original last fully connected layer of each model with a sequence of three fully connected layers, followed by a sigmoid function. 
The pooled feature vector (F_I ) is transformed by the fully connected layers, denoted as (logits = f_l(F_I) ), where (f_l ) represents the sequence of fully connected layers. The output of these fully connected layers, referred to as logits, is then passed through the sigmoid function to produce a probability score *p*. 

 p = (logits) = 1 + e^-logits

This function performs binary classification, determininig the chick's gender as either male or female by applying a classification threshold of 0.5 to the probability score *p*, where (p > 0.5 ) indicates male and (p 0.5 ) indicates female.

 [
 =
 
 & p > 0.5 & p 0.5

 ]

 

## Experiments

### Implementation Details

For benchmarking model performance, we implemented $$-fold cross-validation with $$ set to 5. We divided and iterated both sets of input images, Cropped Full Face and Cropped Middle Face images, into four folds for training and one fold for validation, organized by the individual chick's ID.

As shown in Table , the division across folds is balanced, not by the sheer volume of images, but by ensuring equitable distributions of gender IDs for training and validation purposes. Within each validation fold, we retrieved the best accuracy parameter over 50 epochs, facilitated by the multilayer perceptron (MLP), and averaged all accuracies obtained in each fold to determine the final performance accuracy. The models were trained using binary cross-entropy loss, Adam optimizer {{cite key="zhang2018improved" text="Zhang et al., 2018"}}, and a learning rate of $1 10^-5$.

Note: In each cycle of a 5-fold cross-validation, 4 folds are used for training and the remainder one is used for evaluation.

### Evaluation Metrics

To evaluate the efficiency and performance of our facial chick sexing classification model, we emphasize the use of metric scores suitable for balanced datasets: Accuracy, Precision, Recall, F1-score, and Area Under the Receiver Operating Characteristic (ROC) Curve (AUC). These criteria permits understanding the percentage of correctly classified predictions in consideration of the True Positive (TP), True Negative (TN), False Positive (FP), and False Negative (FN) values, which are obtained from the confusion matrix, represented as follows:

These values are used to calculate the following metrics:

 Accuracy & = & TP + TN + FP + FN 

 Precision & = & TP + FP

 Recall & = & TP + FN

 F1-Score & = & TP + 0.5 * (FP + FN)

The AUC is a performance metric for classification models that measures the two-dimensional area under the ROC curve {{cite key="google2024rocauc" text="Developers}, 2024"}}. This curve represents the true positive rate (TPR), also known as recall, against the false positive rate (FPR) at various classification thresholds. This metric ranges from 0 to 1, indicating completely wrong predictions and 100 ### Quantitative Results

This section presents a performance comparison between six different backbone networks for chick sexing based on facial images, aiming to assess the viability of this technique. As this is a pioneer study, we do not have other works for direct comparison. Therefore, we compare the results across several backbone networks: AlexNet, EfficientNet-B0, Inception-V3, ResNet-50, ResNet-101, and VGG-16. The performance of these models was tested on two types of image crops: Cropped Full Face and Cropped Middle Face.

The performance of these models was evaluated using the metrics outlined in section 5.2, and the results are detailed in the following two tables. Table provides a comprehensive breakdown of the results for each metric across all folds in the 5-fold cross-validation process. Table summarizes these results by presenting the average performance of each backbone across all metrics.

 

The consistent performance across 5-fold accuracies confirms the reliability and robustness of the models, particularly ResNet-50. 

From the averaged results in Table , ResNet-50 consistently outperforms the other models across both image crops. For the Cropped Full Face dataset, ResNet-50 registered the highest accuracy of 81.98 For the Cropped Middle Face dataset, ResNet-50 again leads with an accuracy of 80.46 These quantitative results suggest that more complex models, such as ResNet-50 and ResNet-101, are better suited for chick sexing tasks, offering higher accuracy and reliability, while simpler models like VGG-16 may not capture the necessary features. The performance gap between the Cropped Full Face and Cropped Middle Face datasets also indicates that cropping the image may cause the model to lose attention on key areas, resulting in reduced accuracy.

In addition to the quantitative metrics, we also evaluate the confusion matrices for all backbone networks and both datasets to gain more insight into model performance. As shown in Figure , ResNet-50 backbone reveals a more balanced distribution of incorrect classifications between males and females. This balance indicated that the model does not disproportionately favor one class over the other, ensuring fairness and reliability for chick sexing tasks. In contrast the other backbones tend to missclasify one gender more frequently than the other, resulting in worse results in the evaluated metrics. This discrepancy may also be influenced by our dataset, as it contains more female images than male images.

### Qualitative Results

In this section, we provide a visual analysis into the decisions made by the deep learning model. To achieve this, we utilize the Grad-CAM ++ (Gradient weighted Class Activation Mapping plus plus) technique {{cite key="chattopadhay2018grad" text="Chattopadhay et al., 2018"}}, an improved extension version of the original Grad-CAM technique {{cite key="selvaraju2017grad" text="Selvaraju et al., 2017"}}. This method generates visualizations of the model results highlight the important regions within the input image, coloring them based on where the model pays attention on. This technique calculates the gradients of the classification score related to the last convolutional layer of the model to create an importance map. This is then overlaid on top of the original image to create a feature map. These feature maps help visualize the CNN model's predictions, with warmer colors indicating areas of greater attention or importance, and cooler colors representing less influential regions on the model's output. 

This section focuses on feature maps produced by the ResNet-50 backbone, which achieved better quantitative results than the other models. Figure illustrates the impact of this technique on the classification score made by the ResNet-50 network, explaining how certain areas of the Cropped Full Face input image influence the model's output. The generated feature maps reveal that the model pays most attention to regions around the chick's beak, specifically around the middle nose key-point and the comb in warm colors (yellow and red). In contrast, areas with cooler colors, such as the upper beak region, result in less activation of the deeper layers, making them less informative to the model's decision-making process. This consistent attention aligns with the promising quantitative results obtained, ensuring that the Cropped Full Face images in Figure are correctly classified with high confidence. 

The confidence scores derived from the sigmoid function in the ResNet-50 model show high confidence in correct predictions. However, the model also shows high confidence in certain misclassifications. As shown in Figure , some of these misclassifications, despite having high confidence scores, reveal that the model attends on more dispersed areas across the image, which likely contributes to the incorrect gender classifications. Nevertheless, there is still some attention on the regions around the beak and comb, even when the gender classifications are incorrect. 

Similarly, Figure , shows the impact of this technique on the Cropped Middle Face images. In this figure, we observe the correct gender classification feature maps using the ResNet-50 backbone. The model is paying more attention on biased features, with a stronger emphasis on the beak area. 

In contrast, Figure shows the feature maps for incorrect classifications using the Cropped Middle Face images. In these cases, the model's attention is more dispersed, with each feature map highlighting different areas, often with cooler colors, indicating weaker confidence. These results are also reflected in the lower quantitative results obtained from the Cropped Middle Face dataset compared to the Cropped Full Face. This suggests that this cropping may lead the model to lose some key gender-differentiating feature characteristics from the chicks. 

## Discussion

In this discussion, we revisit the initial question of our study regarding the feasibility of adapting human facial recognition techniques for one-day-old chick sexing. Our findings indicate that this approach is not only viable but also holds substantial potential for industrial application in the field of chick sexing. The performance of our system is promising and suggests the possibility of opening a new market in the poultry science industry. One practical way to integrate this system for future applications is by capturing the frontal faces of the chicks during the vaccination process. Given that vaccination machines already position the chicks by holding them by the head, leaving them in a completely frontal position, installing a camera system within this machinery could enable simultaneous vaccination and facial chick sexing processes, streamlining operations and enhancing efficiency.

Despite the promising results, several limitations were encountered. The dataset used for training and validation was not extensive. A larger dataset, along with more diverse samples, could improve the robustness of the model. Additionally, the losses derived from the model's performance may require further tuning of hyperparameters. Variations in lightning, background factors, and chick stillness can influence the accuracy of facial recognition techniques. While the proposed discussion regarding the integration with vaccination and imaging processes, image quality in a high-speed machine, as well as real-time processing capabilities, need to be addressed to ensure smooth and efficient processes. By addressing these limitations, future research can further enhance the effectiveness and portability of facial chick sexing procedures benefiting animal welfare.

## Conclusion

In conclusion, in this research we explored the application of human facial recognition technologies adapted for chick sexing, highlighting the potential of computer vision techniques. The development of a multi-view recording system and a semi-automated annotation process has enabled efficient handling of variations in chick frontal or near frontal cases, contributing significantly to the accuracy of gender classification. The exploration of human facial recognition technologies adapted to chicks has shown promising results, especially with the application of deep learning models using ResNet-50. Additionally, qualitative insights from Grad-CAM++ visualizations confirm that the model consistently retrieves on key anatomical features, such as the chick's beak and comb, ensuring the reliability of its predictions. However, visual analysis also suggests that our cropping strategy may lead to information loss or incorrect attention, affecting performance. This approach not only offers a non-invasive alternative to traditional methods but also aligns with the need for innovative solutions in the poultry science industry, reducing labor and improving animal welfare.

## Acknowledgments

This material is based upon work supported by Cobb Vantress Inc.

## Bibliography

- {{cite key="weimerskirch2000sex" text="Weimerskirch et al., 2000"}} Weimerskirch, Henri and Barbraud, Christophe and Lys, Patrice (2000). Sex differences in parental investment and chick growth in wandering albatrosses: fitness consequences Ecology
- {{cite key="alin2019non" text="Alin et al., 2019"}} Alin, Khaliduzzaman and Fujitani, Shinichi and Kashimori, Ayuko and Suzuki, Tetsuhito and Ogawa, Yuichi and Kondo, Naoshi (2019). Non-invasive broiler chick embryo sexing based on opacity value of incubated eggs Computers and electronics in agriculture
- {{cite key="abdullah2010growth" text="Abdullah et al., 2010"}} Abdullah, Abdullah Y and Al-Beitawi, Nafez A and Rjoup, Murad MS and Qudsieh, Rasha I and Ishmais, Majdi AA (2010). Growth performance, carcass and meat quality characteristics of different commercial crosses of broiler strains of chicken The journal of poultry science
- {{cite key="he2019simple" text="He et al., 2019"}} He, Liyan and Martins, Priscila and Huguenin, Joris and Van, Thi-Nhu-Ngoc and Manso, Taciana and Galindo, Therese and Gregoire, Flavien and Catherinot, Lise and Molina, Franck and Espeut, Julien (2019). Simple, sensitive and robust chicken specific sexing assays, compliant with large scale analysis PLoS One
- {{cite key="dakpogan2012effectiveness" text="Dakpogan et al., 2012"}} Dakpogan, Herv{\'e} Brice and Salifou, Sahidou and Aboh, Andr{\'e} and Chrysostome, Christophe (2012). Effectiveness of a sexing technique on free-range day-old chick. Journal of Animal and Plant Sciences (JAPS)
- {{cite key="jia2023review" text="Jia et al., 2023"}} Jia, Nan and Li, Bin and Zhu, Jun and Wang, Haifeng and Zhao, Yuliang and Zhao, Wenwen (2023). A review of key techniques for in ovo sexing of chicken eggs Agriculture
- {{cite key="biederman1987sexing" text="Biederman et al., 1987"}} Biederman, Irving and Shiffrar, Margaret M (1987). Sexing day-old chicks: A case study and expert systems analysis of a difficult perceptual-learning task. Journal of Experimental Psychology: Learning, memory, and cognition
- {{cite key="buchala2005role" text="Buchala et al., 2005"}} Buchala, Samarasena and Davey, Neil and Frank, Ray J and Loomes, Martin and Gale, Tim M (2005). The role of global and feature based information in gender classification of faces: a comparison of human performance and computational models International Journal of Neural Systems
- {{cite key="leng2008improving" text="Leng et al., 2008"}} Leng, XueMing and Wang, YiDing (2008). Improving generalization for gender classification 2008 15th IEEE International Conference on Image Processing
- {{cite key="zhang2011hierarchical" text="Zhang et al., 2011"}} Zhang, Guangpeng and Wang, Yunhong (2011). Hierarchical and discriminative bag of features for face profile and ear based gender classification 2011 International joint conference on biometrics (IJCB)
- {{cite key="li2012gender" text="Li et al., 2012"}} Li, Bing and Lian, Xiao-Chen and Lu, Bao-Liang (2012). Gender classification by combining clothing, hair and facial component classifiers Neurocomputing
- {{cite key="lee2013novel" text="Lee et al., 2013"}} Lee, Jiann-Der and Lin, Chun-Yi and Huang, Chung-Hsien (2013). Novel features selection for gender classification 2013 IEEE International Conference on Mechatronics and Automation
- {{cite key="khan2019automatic" text="Khan et al., 2019"}} Khan, Khalil and Attique, Muhammad and Syed, Ikram and Gul, Asma (2019). Automatic gender classification through face segmentation Symmetry
- {{cite key="lee2010automatic" text="Lee et al., 2010"}} Lee, Ping-Han and Hung, Jui-Yu and Hung, Yi-Ping (2010). Automatic gender recognition using fusion of facial strips 2010 20th International Conference on Pattern Recognition
- {{cite key="afifi2019afif4" text="Afifi et al., 2019"}} Afifi, Mahmoud and Abdelhamed, Abdelrahman (2019). Afif4: Deep gender classification based on adaboost-based fusion of isolated facial features and foggy faces Journal of Visual Communication and Image Representation
- {{cite key="sumi2021human" text="Sumi et al., 2021"}} Sumi, Tahmina Akter and Hossain, Mohammad Shahadat and Islam, Raihan Ul and Andersson, Karl (2021). Human gender detection from facial images using convolution neural network Applied Intelligence and Informatics: First International Conference, AII 2021, Nottingham, UK, July 30--31, 2021, Proceedings 1
- {{cite key="1" text="1"}}  ().
- {{cite key="2" text="2"}}  ().
- {{cite key="3" text="3"}}  ().
- {{cite key="4" text="4"}}  ().
- {{cite key="5" text="5"}}  ().
- {{cite key="6" text="6"}}  ().
- {{cite key="england2023influence" text="England et al., 2023"}} England, Ashley and Gharib-Naseri, Kosar and Kheravii, Sarbast K and Wu, Shu-Biao (2023). Influence of sex and rearing method on performance and flock uniformity in broilers—implications for research settings Animal Nutrition
- {{cite key="nandi2003sex" text="Nandi et al., 2003"}} Nandi, S and McBride, D and Blanco, R and Clinton, M (2003). Sex diagnosis and sex determination World's Poultry Science Journal
- {{cite key="jones1991edge" text="Jones et al., 1991"}} Jones, PT and Shearer, SA and Gates, RS (1991). Edge extraction algorithm for feather sexing poultry chicks Transactions of the ASAE
- {{cite key="soliman2023day" text="Soliman-Cuevas et al., 2023"}} Soliman-Cuevas, Heidee L and Linsangan, Noel B (2023). Day-Old Chick Sexing Using Convolutional Neural Network (CNN) and Computer Vision 2023 IEEE International Conference on Artificial Intelligence in Engineering and Technology (IICAIET)
- {{cite key="kalejaiye2021poultry" text="Kalejaiye--Matti et al., 2021"}} Kalejaiye--Matti, RB (2021). Poultry Production Agricultural Technology for Colleges
- {{cite key="phelps2003automated" text="Phelps et al., 2003"}} Phelps, P and Bhutada, A and Bryan, S and Chalker, A and Ferrell, B and Neuman, S and Ricks, C and Tran, H and Butt, T (2003). Automated identification of male layer chicks prior to hatch Worlds Poult Sci J
- {{cite key="iswati2020sexing" text="Iswati et al., 2020"}} Iswati and Natsir, Muhammad Halim and Ciptadi, Gatot and Susilawati, Trinil (2020). Sexing on a day-old chick of gold Arabic chicken (Gallus turcicus) using feather sexing method. Journal of Animal and Plant Sciences (JAPS)
- {{cite key="england2021sexing" text="England et al., 2021"}} England, AD and Kheravii, SK and Musigwa, S and Kumar, A and Daneshmand, A and Sharma, NK and Gharib-Naseri, Kosar and Wu, SB (2021). Sexing chickens (Gallus gallus domesticus) with high-resolution melting analysis using feather crude DNA Poultry Science
- {{cite key="16" text="16"}}  ().
- {{cite key="xiashu2024automatic" text="Technology}, 2024"}} {Xiashu Technology} (2024). Automatic chicken sexing system
- {{cite key="gupta2023single" text="Gupta et al., 2023"}} Gupta, Sandeep Kumar and Nain, Neeta (2023). Single attribute and multi attribute facial gender and age estimation Multimedia Tools and Applications
- {{cite key="antipov2016minimalistic" text="Antipov et al., 2016"}} Antipov, Grigory and Berrani, Sid-Ahmed and Dugelay, Jean-Luc (2016). Minimalistic CNN-based ensemble model for gender prediction from face images Pattern recognition letters
- {{cite key="jia2016gender" text="Jia et al., 2016"}} Jia, Sen and Lansdall-Welfare, Thomas and Cristianini, Nello (2016). Gender classification by deep learning on millions of weakly labelled images 2016 IEEE 16th International Conference on Data Mining Workshops (ICDMW)
- {{cite key="simanjuntak2020fusion" text="Simanjuntak et al., 2020"}} Simanjuntak, Frans and Azzopardi, George (2020). Fusion of cnn-and cosfire-based features with application to gender recognition from face images Advances in Computer Vision: Proceedings of the 2019 Computer Vision Conference (CVC), Volume 1 1
- {{cite key="d2019gender" text="D’Amelio et al., 2019"}} D’Amelio, Alessandro and Cuculo, Vittorio and Bursic, Sathya (2019). Gender Recognition in the Wild with Small Sample Size-A Dictionary Learning Approach International Symposium on Formal Methods
- {{cite key="17" text="17"}}  ().
- {{cite key="18" text="18"}}  ().
- {{cite key="labelme2016" text="Wada, 2016"}} Kentaro Wada (2016). {labelme: Image Polygonal Annotation with Python}
- {{cite key="jocher2022ultralytics" text="Jocher et al., 2022"}} Jocher, Glenn and Chaurasia, Ayush and Stoken, Alex and Borovec, Jirka and Kwon, Yonghye and Michael, Kalen and Fang, Jiacong and Yifu, Zeng and Wong, Colin and Montes, Diego and others (2022). ultralytics/yolov5: v7. 0-yolov5 sota realtime instance segmentation Zenodo
- {{cite key="lin2014microsoft" text="Lin et al., 2014"}} Lin, Tsung-Yi and Maire, Michael and Belongie, Serge and Hays, James and Perona, Pietro and Ramanan, Deva and Doll{\'a}r, Piotr and Zitnick, C Lawrence (2014). Microsoft coco: Common objects in context Computer Vision--ECCV 2014: 13th European Conference, Zurich, Switzerland, September 6-12, 2014, Proceedings, Part V 13
- {{cite key="20" text="20"}}  ().
- {{cite key="wang2020deep" text="Wang et al., 2020"}} Wang, Jingdong and Sun, Ke and Cheng, Tianheng and Jiang, Borui and Deng, Chaorui and Zhao, Yang and Liu, Dong and Mu, Yadong and Tan, Mingkui and Wang, Xinggang and others (2020). Deep high-resolution representation learning for visual recognition IEEE transactions on pattern analysis and machine intelligence
- {{cite key="19" text="19"}}  ().
- {{cite key="21" text="21"}}  ().
- {{cite key="22" text="22"}}  ().
- {{cite key="kukreja2022segmentation" text="Kukreja et al., 2022"}} Kukreja, Vinay and others (2022). Segmentation and Contour Detection for handwritten mathematical expressions using OpenCV 2022 international conference on decision aid sciences and applications (DASA)
- {{cite key="alom2018history" text="Alom et al., 2018"}} Alom, Md Zahangir and Taha, Tarek M and Yakopcic, Christopher and Westberg, Stefan and Sidike, Paheding and Nasrin, Mst Shamima and Van Esesn, Brian C and Awwal, Abdul A S and Asari, Vijayan K (2018). The history began from alexnet: A comprehensive survey on deep learning approaches arXiv preprint arXiv:1803.01164
- {{cite key="patel2023efficientnetb0" text="patel2023efficientnetb0"}}  ().
- {{cite key="szegedy2015going" text="Szegedy et al., 2015"}} Szegedy, Christian and Liu, Wei and Jia, Yangqing and Sermanet, Pierre and Reed, Scott and Anguelov, Dragomir and Erhan, Dumitru and Vanhoucke, Vincent and Rabinovich, Andrew (2015). Going deeper with convolutions Proceedings of the IEEE conference on computer vision and pattern recognition
- {{cite key="he2016deep" text="He et al., 2016"}} He, Kaiming and Zhang, Xiangyu and Ren, Shaoqing and Sun, Jian (2016). Deep residual learning for image recognition Proceedings of the IEEE conference on computer vision and pattern recognition
- {{cite key="simonyan2014very" text="Simonyan et al., 2014"}} Simonyan, Karen and Zisserman, Andrew (2014). Very deep convolutional networks for large-scale image recognition arXiv preprint arXiv:1409.1556
- {{cite key="tan2019efficientnet" text="Tan et al., 2019"}} Tan, Mingxing and Le, Quoc (2019). Efficientnet: Rethinking model scaling for convolutional neural networks International conference on machine learning
- {{cite key="deng2009imagenet" text="Deng et al., 2009"}} Deng, Jia and Dong, Wei and Socher, Richard and Li, Li-Jia and Li, Kai and Fei-Fei, Li (2009). Imagenet: A large-scale hierarchical image database 2009 IEEE conference on computer vision and pattern recognition
- {{cite key="zhang2018improved" text="Zhang et al., 2018"}} Zhang, Zijun (2018). Improved adam optimizer for deep neural networks 2018 IEEE/ACM 26th international symposium on quality of service (IWQoS)
- {{cite key="google2024rocauc" text="Developers}, 2024"}} {Google Developers} (2024). ROC and AUC
- {{cite key="chattopadhay2018grad" text="Chattopadhay et al., 2018"}} Chattopadhay, Aditya and Sarkar, Anirban and Howlader, Prantik and Balasubramanian, Vineeth N (2018). Grad-cam++: Generalized gradient-based visual explanations for deep convolutional networks 2018 IEEE winter conference on applications of computer vision (WACV)
- {{cite key="selvaraju2017grad" text="Selvaraju et al., 2017"}} Selvaraju, Ramprasaath R and Cogswell, Michael and Das, Abhishek and Vedantam, Ramakrishna and Parikh, Devi and Batra, Dhruv (2017). Grad-cam: Visual explanations from deep networks via gradient-based localization Proceedings of the IEEE international conference on computer vision
