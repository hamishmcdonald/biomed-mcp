---
title: "Efficient Image Gallery Representations at Scale Through Multi-Task Learning"
year: ""
doi: ""
source_format: "latex"
source_path: "levin_archive\papers\0000UnknownImageGalleryLatex"
quality: "ok"
quality_reasons: ""
---

# Efficient Image Gallery Representations at Scale Through Multi-Task Learning

Gutelman and Levin
[1]** X**

## Abstract

Image galleries provide a rich source of diverse information about a product which can be leveraged across many recommendation and retrieval applications. We study the problem of building a universal image gallery encoder through multi-task learning (MTL) approach and demonstrate that it is indeed a practical way to achieve generalizability of learned representations to new downstream tasks. Additionally, we analyze the relative predictive performance of MTL-trained solutions against optimal and substantially more expensive solutions, and find signals that MTL can be a useful mechanism to address sparsity in low-resource binary tasks.

<ccs2012>
 <concept>
 <concept_id>10010147.10010257.10010258.10010262</concept_id>
 <concept_desc>Computing methodologies Multi-task learning</concept_desc>
 <concept_significance>500</concept_significance>
 </concept>
 <concept>
 <concept_id>10010147.10010178.10010224.10010240.10010241</concept_id>
 <concept_desc>Computing methodologies Image representations</concept_desc>
 <concept_significance>300</concept_significance>
 </concept>
 <concept>
 <concept_id>10010147.10010257.10010293.10010294</concept_id>
 <concept_desc>Computing methodologies Neural networks</concept_desc>
 <concept_significance>500</concept_significance>
 </concept>
 </ccs2012>

## Introduction

Today's web experience is becoming increasingly more visual. A product description in a typical e-commerce marketplace is usually accompanied by a related image gallery. Whether those images are uploaded by the sellers themselves, or sourced by the e-commerce platform, they tend to considerably enrich user experience and provide customers with a valuable informational resource at various stages of their decision-making process {{cite key="di2014picture" text="Di et al., 2014"}} {{cite key="ma2019understanding" text="Ma et al., 2019"}}.

A person looking through such a gallery can usually infer a great deal about the product, often even more than they can from textual descriptions or formatted specifications. For instance, in travel domain accommodation features like the quality of a swimming pool (Figure ), or of the room view can be subjective and difficult to represent directly in a generalizable way. The problem of finding a meaningful representation for the entire photo gallery clearly becomes even more complex.

This work describes a deep learning-based solution to the problem of finding meaningful representations of image galleries in a large-scale e-commerce setting. The solution is designed to satisfy three important constraints: (i) invariance of the representations under gallery re-orderings, (ii) their universality and flexibility to new downstream tasks, (iii) feasibility to deploy the solution in a large-scale e-commerce setting. The first requirement is essentially a consistency requirement which says that the information we obtain from a set of images is independent of the order in which we process these images. We enforce this by explicitly designing the gallery encoder as a symmetric function. The second constraint is addressed by training the gallery encoder on multiple independent tasks through a multi-task learning approach. The third requirement reflects the fact that this research problem emerged from real-world information retrieval and recommendation needs, and it constrains us to favour faster and more scalable architectures.

## Background

### Image representations

Recent advances in deep learning, particularly convolutional neural networks (CNN) enabled impressive performance gains in a number of challenging visual recognition tasks {{cite key="krizhevsky2012imagenet" text="krizhevsky2012imagenet"}} {{cite key="szegedy2015going" text="Szegedy et al., 2015"}} {{cite key="he2016deep" text="He et al., 2016"}}. These successes led to a widespread industrial adoption. While the most direct application of a CNN classification model is to use its output to categorize or label photos, we can also use its intermediate layer activations to represent images in a semantically meaningful way. These representations are commonly referred to as *image embeddings*. Intuitively, a deep neural classifier loads raw pixel intensities and then extracts increasingly abstract representations through its layers, which eventually lead to a classification attempt in the space of high-level concepts. Therefore, it is forced to learn meaningful features without any direct supervision on what those features should be, and it is reasonable to expect them to be useful for related tasks.

It is important to note, that these representations are always limited to the domain in which the original model was trained. For example, representations obtained from a model trained on general domain ImageNet {{cite key="imagenet_cvpr09" text="Krizhevsky et al., 2012"}} data alone, would not be perfectly suitable to travel-related queries (e.g. price, location, ``family-friendliness", distance from landmarks, etc). To address such issues we often need to adapt, or fine-tune, the original model to be more suitable to the target domain. A common way to address such domain adaptation problem is by freezing part of the model parameters (usually lower-level layers), and allowing the rest of the network to be trained on in-domain data. That way we do not need to re-learn many of the lower-level features (which may stand for edges, gradients, basic shapes, etc.), but instead focus on learning relevant higher-level abstractions {{cite key="oquab2014learning" text="Oquab et al., 2014"}}.

### Representing sets

Since image collections are just sets of individual images, any function processing them is by definition a set function. In practical terms, we want such encoding function to be permutation invariant, i.e. different re-orderings of the same set of input images should produce the same output.

Recently there has been a surge of work related to machine learning on set-valued inputs. Despite a significant portion of that work being motivated by specific applications, such as point cloud data, many of the theoretical results and proposed architectures are of general scope. The theory behind learning set representations is closely related to statistical theory of exchangeability {{cite key="korshunova2018bruno" text="Korshunova et al., 2018"}} {{cite key="zaheer2017deep" text="Zaheer et al., 2017"}}. Attention-based architectures have also been extended to accommodate set learning setting {{cite key="vinyals2015order" text="Vinyals et al., 2015"}} {{cite key="lee2019set" text="Lee et al., 2019"}}. It is worth noting that although attention-based architectures have already proven very powerful in several domains (particularly NLP {{cite key="Vaswani2017AttentionIA" text="Vaswani et al., 2017"}} {{cite key="devlin2018bert" text="Devlin et al., 2018"}}), we leave them outside the scope of this work mainly due to the practical requirement of fast model retraining and online retrieval times. Additionally, Zaheer et al. {{cite key="zaheer2017deep" text="Zaheer et al., 2017"}} provide some theoretical reassurance that conceptually simpler approaches can in principle provide sufficient expressive power.

### Multi-task learning

Multi-task learning (MTL; {{cite key="caruana1997multitask" text="Caruana et al., 1997"}} {{cite key="zhang2018overview" text="Zhang et al., 2018"}}) refers to an umbrella of machine learning strategies which incorporate training signals from multiple feedback sources. MTL is attractive in many practical settings because of its inductive bias to generalize to new tasks. This in turn boosts computational---and often statistical---efficiency of machine learning solutions. MTL methods in deep learning setting vary according to how they share learned knowledge between tasks, and can be roughly split into two broad categories: soft and hard parameter sharing models {{cite key="ruder2017overview" text="Ruder et al., 2017"}}. Soft parameter sharing approaches keep separate models for each tasks, but regularize models to be similar to one another in some sense (e.g. by adding an $L^2$ distance between corresponding parameters of different models to the overall loss function {{cite key="duong-etal-2015-low" doi="10.3115/v1/P15-2139" text="Duong et al., 2015"}}). Alternatively, hard parameter sharing techniques directly reuse the same model parameters for different tasks. Because our goal is to build a single universal encoder, soft parameter sharing techniques are not directly applicable in our setting, and we focus on hard parameter sharing approaches instead. Within the hard parameter sharing approaches we also must limit ourselves to the architectures which naturally support a single encoder, thus some of the newer interesting techniques which leverage several encoders {{cite key="standley2019tasks" text="Standley et al., 2019"}} are also not relevant for us. This work will focus exclusively on an architecture with a single encoder with multiple decoders/heads.

In order to train an MTL system, the overall loss function needs to combine individual tasks' losses. The way it is typically achieved is by defining the overall loss as a weighted average of individual losses {{cite key="gong2019comparison" text="Gong et al., 2019"}}. Weighting individual losses is a difficult and largely unsolved problem in the industry {{cite key="karpathy" text="Karpathy et al."}}. One promising direction is to use adaptive weighting scheme according to each task's homoscedastic uncertainty {{cite key="kendall2018multi" text="Kendall et al., 2018"}}, a strategy which we empirically evaluate in this paper.

### Related work

There have been a number of applications involving symmetric gallery encoders in recent years. Permutation-invariant encoders using memory networks {{cite key="weston2014memory" text="Weston et al., 2014"}} have recently been successfully applied in medical imaging domain, classyfying cancer types from collections of histopathology images {{cite key="kalra2019learning" text="Kalra et al., 2019"}}. Zaheer et al. {{cite key="zaheer2017deep" text="Zaheer et al., 2017"}} applied their sum-decomposition method to several applications involving collections of images: vision-based arithmetics and outlier detection.

Multi-task learning has also been used extensively in computer vision applications. For example, R-CNN models {{cite key="ren2015faster" text="Ren et al., 2015"}} use multi-task learning to jointly predict object classes and locations of the bounding bosses, thus mixing both classification and regression losses. Kendall et al. {{cite key="kendall2018multi" text="Kendall et al., 2018"}} introduced uncertainty-based loss weighting strategy which was used to jointly learn semantic and instance segmentation as well as per-pixel depth, thus also successfully combining different types of losses. For more examples of MTL applications in computer vision domain see {{cite key="teichmann2018multinet" text="Teichmann et al., 2018"}} {{cite key="eigen2015predicting" text="Eigen et al., 2015"}} {{cite key="kokkinos2017ubernet" text="Kokkinos et al., 2017"}} {{cite key="misra2016cross" text="Misra et al., 2016"}} {{cite key="zhang2018overview" text="Zhang et al., 2018"}}.

To the best of our knowledge there is no prior work which applies multi-task learning to obtain generalizable representations of sets of images.

## Methodology

This section describes our data, model specifications, and our training procedure. On the high level, in order to encode an image gallery we first turn each image into a vector using an image encoder (shared across all input images). Then the set of image representation vectors is passed into a permutation-invariant function computing the overall gallery representation. Gallery representations are then fed into task-specific ``heads" defined by shallow models with associated loss functions. Finally, we train the entire structure jointly in a multi-task setting (see Figure ).

### Dataset

In our work we use a proprietary dataset of 520,000 accommodations sampled from Booking.com listings, randomly split into train and development sets (9:1 split). Each accommodation comes with a photo gallery and 31 additional features which we use as training signals in our multi-task learning. Table summarizes accommodation features which we use as outputs for model training.

The lengths of accommodations' photo galleries range between 5 and 44, depending on the number of available images. The additional features, which we use as training tasks, are a mix of 17 binary classifications, 7 non-binary classifications (number of classes range between 6 and 1981) and 7 regression tasks with scales spanning distances in km, prices in euros, and values of review scores.

### Model architecture

The overall model consists of shared and task-specific components. The shared part is a VGG16 encoder {{cite key="simonyan2014very" text="Simonyan et al., 2014"}} for individual images followed by the mean pooling function applied across all the image embeddings. Given an input gallery of $N$ images (decoded to their RGB representations and resized using bilinear interpolation to $224 224 3$ dimension), the VGG16 encoder produces $N$ vectors of size $512$ which are reduced to an averaged vector via mean pooling. Note that symmetry under gallery re-orderings can be preserved using much more sophisticated mechanisms than just average pooling (see e.g. {{cite key="kalra2019learning" text="Kalra et al., 2019"}} {{cite key="zaheer2017deep" text="Zaheer et al., 2017"}} {{cite key="vinyals2015order" text="Vinyals et al., 2015"}}), however those encoders come at a significant computational cost in a large-scale industrial system. We leave the detailed study of the relative benefits of using more advanced permutation-invariant encoders for future research.

The non-shared part of the model is a collection of task-specific learners. Each learner is a shallow neural network which takes 512 inputs from the gallery encoder described above, passes them through a single fully-connected layer with ReLU activation, followed by an output layer with appropriate activation (sigmoid, softmax or linear, for binary, multiclass or regression tasks respectively).

The overall model contains $12.8$M trainable parameters: $7.1$M belong to VGG16 image encoder and $5.7$M to individual task learners. Note that VGG16 encoder consists of five VGG-blocks of convolutional layers, which have $14.7$M parameters in total, however we freeze the first four blocks (roughly half of the weights) and only leave the last block as trainable, which is the reason for $7.1$M trainable parameters in the image encoder component.

### Loss function

As we are in a multi-task setting, we need to take special care of the loss function. Given $n$ distinct tasks, the joint loss can be written as a vector:

 ( , , ,, , ) = [_1(_1 (_shared,_1),_1),,_n(_n (_shared,_n),_n) ]

The overall loss vector contains $n$ components, each corresponding to a task. $_i$ is either a categorical cross-entropy or mean squared error (MSE) function depending on the nature of the task. For any given data point $$ denotes the predicted value of task $i$ under model parameters $(_shared, )$, while $$ is the ground truth. In order to find optimal model parameters $ = (_shared,, , )$, we reduce the loss vector to a scalar-valued loss function using one of the two weighting procedures described below.

Our first method is based on a common uniform scaling heuristic which assigns equal weight to each task's loss. While we assign equal weights of $1$ to each classification loss, we modify the heuristic to add a constant scaling factor to the regression MSE losses as a simple way to adjust for the different scales of variation. This factor is chosen to be the inverse of the sample variance of the given regression variable in the training dataset. The minimization objective under this method (which we refer to as pseudo-uniform scaling) is the following:

_tot&= _i , , cat,bin _i + _j , , reg_j^2_j &= -_i , , cat y_i_i -_j , , bin y_j_j
+( 1-y_j )(1-_j ) &
+_k , , reg_k^-2_k-y_k ^2

where $_k^2$ is the sample variance of a regression label $k$, and $bin$, $cat$, $reg$ denote the sets of binary, multiclass and regression tasks respectively.

The second approach follows Kendall et al. {{cite key="kendall2018multi" text="Kendall et al., 2018"}} and uses homoscedastic uncertainty to assign relative weights to each output. In this method the scaling factors are dynamic, and are learned jointly with the model parameters:

 _tot &= _i , , cat,bin 1_i^2_i + _j , , reg2_j^2_j+_k , , cat,bin,reg_k &= -_i , , cat _i^-2y_i_i -_j , , bin _j^-2 +2_k , , reg_k^-2y_k-y_k ^2 &
 + _l , , cat,bin,reg_l

Unlike in the pseudo-uniform scaling case, each $_k^2$ is not directly calculated from data, but is instead a learned parameter.

### Model training

The training pipeline is implemented with Tensorflow v1.12.0 {{cite key="tensorflow2015-whitepaper" text="Xiaoqiang~Zheng, 2015"}} and executed on 32 vCPU's and a single NVIDIA P100 GPU. The vCPU's are used in parallel to load and preprocess the binary image data stored in TFRecords format, while the GPU is used to execute machine learning training passes over the transformed data batches. We use Adam optimizer {{cite key="kingma2014method" text="{Kingma} et al., 2014"}} with $_1=0.9$, $_2=0.999$ and learning rate $1.0 10^-4$ for model training, which is run until the total loss in our validation set stops decreasing. This took roughly four epochs ($1.6 10^6$ iterations) for both versions of the total loss functions as described in Section . Each data point may include up to 44 images, which limited us to the maximum batch size of 4.

## Evaluation

Our work is motivated by many real-world recommendation and retrieval tasks which require some form of product representation. We hypothesize that image gallery alone provides a rich source of information, and that we can use MTL to learn how to compress visual gallery into useful features for downstream tasks. As such, our main evaluation criterion is how well our gallery encoding approach can extract features useful to *new* downstream tasks. To evaluate this we look at the gains in computational and statistical efficiency in a ``hold out" task of predicting property star rating from image gallery (Section ). Section analyses relative performance of the two MTL approaches.

Figure and Figure provide limited qualitative evaluation of the embeddings. The former is a visualization of two examples of embeddings-based accommodation retrieval based on a collection of ``seed" photos. The fast similarity search was performed using bucketed random projections version of the locality-sensitive hashing {{cite key="indyk1998approximate" text="Indyk et al., 1998"}}. Figure offers a 2D mapping of representations {{cite key="mcinnes2018umap" text="McInnes et al., 2018"}} learned by the gallery encoder on a random sample of accommodations.

### New task: star rating prediction

We judge the quality of learned gallery embeddings by how generalizable they are to new downstream tasks. To evaluate this, we consider a ``hold out" task of predicting star ratings of accommodations. The star rating feature was present in $250$k properties in our dataset, but we did not use it in any way when training the overall MTL model. Table compares the accuracy of our model against two baselines. The first baseline (``Imagenet transfer") , substitutes the representations from our gallery encoder with averaged photo embeddings, where photo embeddings are obtained from a VGG16 model fully pretrained on ImageNet {{cite key="imagenet_cvpr09" text="Krizhevsky et al., 2012"}} data. The second baseline (``End-to-end model") is a model of the same configuration as described in Section , but trained end-to-end on one specific objective of classifying property star rating.

As we can see in Table , our solution consistently outperforms both alternative approaches, even on relatively small data sets. The somewhat surprising fact that even end-to-end solution lags behind MTL embeddings shows that MTL helps with learning relevant features which generalize beyond just the training tasks. Figure can provide some intuition as to why ImageNet transfer does not perform as well on our task: if the original model's objective is only concerned with object classification, then it will ignore many of the characteristics which are relevant to describing the object's quality.

In terms of statistical efficiency, the end-to-end model only catches up to MTL embeddings-based model trained on 50k data points when it has 3 times as much data (150k). In terms of computational efficiency, the end-to-end model trained on NVIDIA P100 GPU and took 10 times more time per iteration then the MTL transfer model trained on CPU.

### Performance on individual tasks

Even though the main purpose of training multiple tasks simultaneously is to enrich our universal gallery representations to improve their potential for generalization, it is still interesting to compare the performance of each of the individual tasks against the optimal task-specific models. Figure
 summarizes the results. We look at two MTL approaches (pseudo-uniform scaling, and Kendall et al. loss {{cite key="kendall2018multi" text="Kendall et al., 2018"}}) and their predictive performance relative to optimal models individually trained end-to-end for each of the tasks.

While most tasks understandably show inferior predictive performance relative to the very strong baseline of optimal task-specific models, some tasks actually seem to benefit from MTL set up. Specifically C1, a classification task with the highest label cardinality, exhibits roughly the same performance as the optimal model under pseudo-uniform scaling set up. Additionally, tasks B1, B3 and B11 perform better than the optimal models for both MTL total loss types. None of the regression tasks show better performance under MTL training. In general, we see pseudo-uniform scaling to do better than Kendall et al. {{cite key="kendall2018multi" text="Kendall et al., 2018"}} method in 22 out of 31 tasks (71 As most of our tasks are binary classification tasks, we zoom in on how MTL compares to task-specific models as a function of class balance, which we define as the fraction of the minority class labels in the feature (e.g. a perfectly balanced variable will be at $0.5$, while tasks with significant class imbalance will be closer to $0$). Figure shows a clear trend for both types of MTL strategies that we tried. In terms of statistical performance, MTL seems to bring the most value to tasks with the highest class imbalance. We hypothesise that this is happening because more skewed tasks benefit more from additional learning signals, since the data for their underrepresented classes are more sparse.

It is important to note that in a real-world setting developing 31 task-specific models is obviously significantly more expensive, both in terms of training and deployment. In many practical situations we would still favour a more computationally economical solution even if the alternative has a marginal quality improvement. Another important comment is that even though MTL ``as is" performance on the tasks is on average lower than the optimally tuned models, they still significantly outperform basic benchmarks (majority class prediction for classifications and mean value for regressions) across every single task.

## Conclusion

This work proposes a scalable deep learning solution to the problem of finding product representations based on the products' image galleries. We use multi-task learning as the main mechanism to enforce the inductive bias in favour of learning generalizable representations. We demonstrate how our method outperforms two strong baselines on a new downstream task. In addition we analyze comparative performance of the two MTL approaches which we test on the training tasks, and show that in case of binary classification tasks there is a strong relationship between label distribution skew and relative performance of the MTL against task-specific models. This finding suggests that MTL can be a useful tool for dealing with sparsity for low-resource tasks. To the best of our knowledge, this work offers the first assessment of MTL approach to building gallery-based product representations in a large-scale industrial setting.

The authors wish to thank Shlomi Haver, Stas Girkin and Ivana Rebic for their help, as well as Ron Rostovsky, Ron Reish, Rubens Sonntag, Noa Barbiro and Nitzan Mekel-Bobrov for their support and insightful discussions.

## Bibliography

- {{cite key="di2014picture" text="Di et al., 2014"}}
- {{cite key="ma2019understanding" text="Ma et al., 2019"}}
- {{cite key="krizhevsky2012imagenet" text="krizhevsky2012imagenet"}}
- {{cite key="szegedy2015going" text="Szegedy et al., 2015"}}
- {{cite key="he2016deep" text="He et al., 2016"}}
- {{cite key="imagenet_cvpr09" text="Krizhevsky et al., 2012"}}
- {{cite key="oquab2014learning" text="Oquab et al., 2014"}}
- {{cite key="korshunova2018bruno" text="Korshunova et al., 2018"}}
- {{cite key="zaheer2017deep" text="Zaheer et al., 2017"}}
- {{cite key="vinyals2015order" text="Vinyals et al., 2015"}}
- {{cite key="lee2019set" text="Lee et al., 2019"}}
- {{cite key="Vaswani2017AttentionIA" text="Vaswani et al., 2017"}}
- {{cite key="devlin2018bert" text="Devlin et al., 2018"}}
- {{cite key="caruana1997multitask" text="Caruana et al., 1997"}}
- {{cite key="zhang2018overview" text="Zhang et al., 2018"}}
- {{cite key="ruder2017overview" text="Ruder et al., 2017"}}
- {{cite key="duong-etal-2015-low" doi="10.3115/v1/P15-2139" text="Duong et al., 2015"}}
- {{cite key="standley2019tasks" text="Standley et al., 2019"}}
- {{cite key="gong2019comparison" text="Gong et al., 2019"}}
- {{cite key="karpathy" text="Karpathy et al."}}
- {{cite key="kendall2018multi" text="Kendall et al., 2018"}}
- {{cite key="weston2014memory" text="Weston et al., 2014"}}
- {{cite key="kalra2019learning" text="Kalra et al., 2019"}}
- {{cite key="ren2015faster" text="Ren et al., 2015"}}
- {{cite key="teichmann2018multinet" text="Teichmann et al., 2018"}}
- {{cite key="eigen2015predicting" text="Eigen et al., 2015"}}
- {{cite key="kokkinos2017ubernet" text="Kokkinos et al., 2017"}}
- {{cite key="misra2016cross" text="Misra et al., 2016"}}
- {{cite key="simonyan2014very" text="Simonyan et al., 2014"}}
- {{cite key="tensorflow2015-whitepaper" text="Xiaoqiang~Zheng, 2015"}}
- {{cite key="indyk1998approximate" text="Indyk et al., 1998"}}
- {{cite key="mcinnes2018umap" text="McInnes et al., 2018"}}
- {{cite key="sener2018multi" text="Sener et al., 2018"}}
