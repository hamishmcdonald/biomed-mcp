# cfDiffusion: diffusion-based efficient generation of high quality scRNA-seq data with classifier-free guidance

### Tianjiao Zhang

### Zhongqian Zhao

### Jixiang Ren

### Ziheng Zhang

### Hongfei Zhang

### Guohua Wang

- Author information

- Article notes

- Copyright and License information

Corresponding author. College of Computer and Control Engineering, Northeast Forestry University, No. 26, Hexing Road, Xiangfang District, Harbin 150040, China. E-mail: ghwang@nefu.edu.cn

Received 2024 Nov 17; Revised 2025 Jan 23; Accepted 2025 Feb 5; Collection date 2025 Jan.

This is an Open Access article distributed under the terms of the Creative Commons Attribution License ( https://creativecommons.org/licenses/by/4.0/ ), which permits unrestricted reuse, distribution, and reproduction in any medium, provided the original work is properly cited.

## Abstract

Single-cell RNA sequencing (scRNA-seq) technology provides a powerful means to measure gene expression at the individual cell level, thereby uncovering the intricate cellular heterogeneity that underlies various biological processes, including embryonic development, tumor metastasis, and microbial reproduction. However, the variable amounts of data generated across different cell types within tissues can compromise the accuracy of downstream analyses. Traditional approaches for generating scRNA-seq simulation data often rely on predefined data distributions, which can negatively impact the quality of the simulated data. Furthermore, these methods typically focus on simulating single-attribute cells, necessitating substantial additional data for the simulation of multi-attribute cells, which can lead to increased training times. To address these limitations, we propose cfDiffusion, a novel method grounded in diffusion models that incorporates Classifier-Free Guidance and a high-level feature caching mechanism. By leveraging Classifier-Free Guidance, cfDiffusion significantly reduces the training costs associated with model development compared to traditional Classifier Guidance methods. The integration of a caching mechanism further enhances efficiency by shortening inference times. While the inference duration of cfDiffusion remains longer than that of scDiffusion, it exhibits superior expressiveness and efficiency in generating multi-attribute single-cell data. Evaluated across datasets from multiple sequencing platforms, cfDiffusion consistently outperforms state-of-the-art models across various performance metrics. Additionally, cfDiffusion enables the simulation of single-cell data along a pseudo-time scale, facilitating advanced analyses such as tracking cell differentiation, investigating intercellular communication, and elucidating cellular heterogeneity.

Keywords: scRNA-seq, data simulation, diffusion model, autoencoder

## Introduction

Single-cell RNA sequencing (scRNA-seq) has revolutionized traditional gene expression analysis, enabling high-throughput, comprehensive characterization of individual cell transcriptomes. Research utilizing scRNA-seq data plays a crucial role in various aspects. scRNA-seq aids in identifying and characterizing different cell types within heterogeneous cell populations [ 1 , 2 ], recognizing cancer cell heterogeneity [ 3 ] and developing personalized therapies [ 4 ], understanding the complexity of immune cell populations and their responses to stimuli [ 5 ], dissecting stem cell differentiation and regulation, discovering stem cell markers, and deeply comprehending the regulatory networks controlling gene expression [ 6 ].

In downstream analyses of scRNA-seq data, sufficient high-quality scRNA-seq data aids researchers in drawing relatively accurate conclusions. However, factors such as the high cost of sequencing, low measurement accuracy of rare cell types, and data privacy concerns can affect the quantity and quality of sequencing data, potentially impacting the accuracy of subsequent analyses. To address this issue, researchers can conduct multiple experiments using different sequencing technologies to collect more samples. This approach not only increases experimental costs but also introduces batch effects when integrating data from different sequencing platforms, which can compromise data quality. Additionally, due to privacy protection and other reasons, it is often challenging for researchers to augment existing data.

In recent years, an increasing number of researchers have proposed various computational methods to generate high-quality scRNA-seq data. These methods include deep learning generative algorithms such as LSH-GAN [ 7 ], scGAN [ 8 ], sciGANs [ 9 ], and scDiffusion [ 10 ], as well as statistical frameworks like Splatter [ 11 ], which simulate single-cell samples of specific cell types or subpopulations. These approaches provide different insights into the challenge of obtaining high-dimensional, high-quality scRNA-seq data. However, most statistical methods assume that the distribution of single-cell data follows Gaussian, ZINB [ 12 ], or other distributions. This assumption lacks robustness and may overlook potential biological significance, as the distribution of single-cell data is usually unknown and assumed distributions may fail to accurately simulate the data. This could lead to biased results, especially when the assumed distribution deviates significantly from the true distribution. Deep generative models can learn the biological patterns of single-cell gene expression and build corresponding models, making it possible to generate realistic scRNA-seq data. VQVAE [ 13 ] enables efficient inference, making it suitable for large-scale data applications. The discrete latent space and vector quantization process help prevent overfitting, resulting in more generalizable models. However, VQVAE relies on a fixed set of discrete code vectors, which may limit its ability to capture complex distributions. Consequently, models like scVI [ 14 ], which use VQVAE as the network framework, are not well-suited for generating diverse single-cell gene expression data. Furthermore, scVI assumes that the data follows a Zero-Inflated Negative Binomial (ZINB) distribution; however, the actual distribution of scRNA-seq data is highly complex. Thus, imposing such distributional assumptions on the data is not reasonable. Moreover, since our objective is to enhance the raw data, this approach may introduce additional noise, which could be detrimental to downstream analyses. GANs [ 15 ] are particularly well-suited for tasks that require the generation of highly realistic and diverse samples, such as image synthesis, data augmentation, or style transfer. For example, scGAN employs deep learning models to learn the nonlinear relationships between genes from different cell samples, then generates realistic scRNA-seq data based on the learned information, achieving impressive results across many evaluation metrics. The adversarial training process involves iteratively updating both networks: the generator improves its ability to produce realistic samples to fool the discriminator, while the discriminator enhances its capability to accurately classify real and fake samples. This competition drives both networks towards convergence, ideally resulting in a generator that produces data indistinguishable from real samples when evaluated by the discriminator. Although GANs can model complex distributions, their training process is often unstable and may suffer from mode collapse, where the generator produces limited diverse data and fails to capture the full diversity of the data distribution. To mitigate this issue, careful design of the GAN network structure, hyperparameter selection, and loss function is required.

The Diffusion model [ 16 ] is capable of flexibly generating realistic images, audio, and text, and it is more expressive compared to GANs. It has been applied to large models and various applications such as Stable Diffusion [ 17 ], Grad-tts [ 18 ], Diffwave [ 19 ]. Diffusion is more stable during training and can learn complex data distributions. Single-cell data is not only high-dimensional but also exhibits different distributions across various cell types. Using Diffusion as a framework allows for the autonomous learning of single-cell gene expression data distributions without presupposing any specific probability distribution. This capability effectively generates single-cell data while preserving biological specificity. In gene expression matrices, the dependency between adjacent genes is relatively weak, whereas in images, adjacent pixels have strong dependencies. Therefore, replacing CNNs with MLPs [ 20 ] can yield better generative results. Although Diffusion shows great potential for generating higher quality images compared to GANs, its slow sampling speed hinders its widespread practical application. Strategies to accelerate model inference primarily focus on model pruning [ 21 ], model distillation [ 22 ], and model quantization [ 23 ]. Model pruning increases efficiency by removing redundant or insignificant weights to reduce model size. However, The search for the optimal pruning rate is difficult because there are risks of over-pruning or under-pruning. Model distillation involves transferring knowledge from a large, complex teacher model to a smaller, simpler student model. The performance of the student model depends heavily on the quality of the teacher model, and training student models through distillation requires high computational costs. Model quantization reduces the precision of model weights and activations to decrease memory usage. However, quantization can lead to underflow or overflow, making it inappropriate for models with very large or very small weights. To overcome these challenges, this study introduces a mechanism for caching high-level features. This ensures the generation quality of single-cell data and operational simplicity while speeding up model inference.

This study faces two major challenges: ensuring the quality of generated data while accelerating the inference process of Diffusion models without introducing additional training costs, and generating high-quality single-cell gene expression data of specific types without classifier gradient guidance. Ma, et al. [ 24 ] revealed that the high-level features between consecutive time steps in the reverse process possess similarities, and proposed to save and reuse the high-level features of a certain time step in subsequent time steps under the U-Net [ 25 ] architecture, with periodic updates of high-level features. This strategy does not incur any additional training costs and significantly improves the efficiency and speed of Diffusion inference. Furthermore, this model adopts the Classifier-free [ 26 ] principle to guide the Diffusion model to generate high-quality, high-dimensional single-cell gene expression data of specific cell types under multiple or single conditions.

## Materials and methods

### cfDiffusion framework

The cfDiffusion framework inspired by scDiffusion, consists of two components: an autoencoder (AE) and a Diffusion model, as shown in Fig. 1a . Due to the high-dimensional and sparse nature of gene expression data, we employ an AE to denoise and reduce the dimensionality of the original data. The AE comprises an encoder and a decoder. The encoder maps the input data to a low-dimensional latent representation, while the decoder reconstructs the original data from the latent features. By optimizing the reconstruction loss, the AE can effectively extract the low-dimensional key features that preserve the essential information in the original data. The trained AE encoder is then used to extract features and reduce the dimensionality of the input data. The resulting latent features not only have a lower dimensionality but also encapsulate the critical semantic information of the original data.

#### Figure 1.

The framework of the cfDiffusion model for generating single-cell gene expression data. (a) The cfDiffusion model framework consists of an encoder, a diffusion model, and a decoder. The encoder extracts important features from gene expression data, the diffusion model progressively adds noise and denoises these features, and the decoder reconstructs the final gene expression data. (b) the diffusion backbone network architecture, designed based on the UNet model, comprises modules D 1 , D 2 , U 1 , U 2 , FC 1 , FC 2 , mid , all of which employ MLP (multilayer perceptron). x t represents the feature information at a specific time step. The model accelerates the generation of single-cell gene expression data during inference when the number of skip connection is 3 and the specified caching module is U 2 . First, the feature information at time step t is cached from module U 2 . In the subsequent time steps t-1,t-2,t-3 , the cached feature information is input into module U 1 , which processes the feature information and then fuses it with the feature information from module D 1 . Throughout the feature processing process, only modules D 1 , U 1 , FC 1 , FC 2 are involved, without passing through the gray modules ( D 2 ,mid,U 2 ). The operation process of time step t-4 is the same as that of time step t , achieving an update of the cached information.

#### Algorithm 1.

Improved U-net implement, given

In the training of the diffusion model, the latent features extracted by the AE are used as input, along with the corresponding class label information. The diffusion model learns the transformation mapping from noise to the target distribution through an iterative process of adding and removing noise. During this process, the class label information is incorporated through a Classifier-Free mechanism, guiding the generation of the latent features to align more closely with the feature distribution of the target class. Finally, the trained diffusion model can transform random noise into new latent feature representations corresponding to a specified cell type, and the AE decoder can then reconstruct the corresponding gene expression data samples.

To accelerate the inference process, we introduce a caching mechanism for high-level features, as detailed in the Diffusion Inference Acceleration Section. In summary, the diffusion model is responsible for generating the latent features of the gene expression data, while the AE is responsible for reconstructing the original data from the latent features and extracting the latent features from the original data. The combination of the autoencoder and diffusion architecture enables more efficient training and inference, as well as reduced computational resource requirements. If only the diffusion model was used for data generation, it would have to handle high-dimensional and noisy gene expression data, making the data generation process more challenging and resource-intensive.

### Diffusion overview

Given a sample from the true data distribution, we gradually add Gaussian noise over continuous time steps, with the size of each time step controlled by , as shown in Equation ( 1 ):

where follows a standard normal distribution. When , approximately follows a Gaussian distribution. We parameterize the Diffusion model as , and during training, the Diffusion model learns to progressively denoise to , modeling the process as a diagonal Gaussian , where we view as , and is fixed to a known constant or learned as a parameter using a neural network. The optimization objective is , i.e., the mean squared error between the predicted noise and the true noise. In the inference stage, we cannot directly denoise the random Gaussian noise to obtain , but rather progressively denoise from to obtain the final sample, according to the process :

Where ， .

### AE training

The gene expression matrix is normalized to obtain , which is used as the input to the AE. Specifically, each cell’s total count is scaled to 10 000, and then a small offset of 1 is added, followed by taking the logarithm.

This normalization step not only helps reduce the differences in sequencing depths between cells and the impact of extreme values on analysis but also stabilizes the data's variance, transforming the original data distribution into an approximate normal distribution. This is in line with the Gaussian distribution used in the diffusion process, making it easier for the Diffusion model to learn the reverse process. The AE's Encoder consists of two MLP layers, which processes to obtain a 128-dimensional embedding :

The AE's Decoder consists of three MLP layers, which takes as input and outputs a reconstructed gene expression matrix with the same dimensions as :

The optimization goal is to reconstruct as closely as possible to :

### Classifier-free diffusion training

In the forward process of Diffusion, noise is added to the embedding at a series of random time steps. According to formula ( 1 ), the embedding at the t-th time step can be obtained:

where , and is a fusion of Gaussian distributions. When is large enough, approximately follows a Gaussian distribution. Due to the high sparsity and high dimensionality of the gene expression matrix, directly using U-Net’s convolutional operations cannot effectively capture the relationships between two genes that are far apart in the vector, or the captured relationships are weak. MLP can resolve this issue, so using fully connected networks instead of convolutional layers can improve the performance of generating single-cell data using Diffusion. An improved U-Net is shown in Fig. 1b . Time information and label information are incorporated into each chunk, and the first chunk is used as an example, as shown in formula ( 8 ):

where is the matrix dot product operation. Each chunk updates . In the improved U-Net, the number of chunks is set to , and is an odd number. The information from the first chunks is passed through skip connections, directly connecting the low-level information to the last chunks, as shown in formula ( 9 ):

where , is the last chunks, is the first chunks, and the -th chunk is equivalent to the intermediate layer of the U-Net network. The entire process of , , and passing through the improved U-Net is shown in pseudo-code Algorithm 1.

Training the Diffusion model to learn the reverse process of denoising from to , which can be represented as . The Diffusion model is parameterized as , and label information is incorporated during training. Assuming follows a standard normal distribution, according to formula ( 7 ), we can obtain:

In fact, the noise learned by Diffusion is approximately normally distributed. Using the Tweedie Estimator, we can further derive formula ( 11 ):

Then, using the Bayes’ formula and taking the logarithm, we can obtain:

Introducing a hyperparameter , we can get:

The hyperparameter controls the trade-off between fidelity and diversity of the generated data, with a value range from 1 to 2.

### Diffusion inference acceleration

Not In the reverse diffusion process, the features and its neighboring features , , etc. are similar. In continuous time steps, we can skip redundant computations by jumping over certain U-Net layers. To better understand the entire accelerated inference process, we set the number of jumps to 3 (as shown in Fig. 1b ). Each jump goes to the , which is the upsampling layer . The features on are called high-level features, and the features on are called low-level features. A certain high-level feature will be saved for jump calculation. As shown in Fig. 1b , we can observe that at the -th time step, the feature on is saved as , and goes through the entire U-Net and denoising to get the embedding . At the -th time step, does not go through , , layers, but directly goes through and , and calculates as shown in formula ( 14 ):

Finally, we get by further denoising:

In the -th and -th time steps, we can get , using the same jump calculation method, and so on. In the -th time step, needs to go through the entire U-Net to update , and then uses the same jump calculation method to get , , . And so on, until we get .

Now, we generalize all conditions. First, we define a sequence that updates at certain time steps, where , . If the jump step is fixed, then , where is a constant. If the jump step is dynamically changing, then , where represents the probability of an event. To specify the jump to an arbitrary , where represents the index, we note that the U-Net structure is symmetric, meaning corresponds to chunk . The update of and the jump process are illustrated in Equation ( 16 ):

where represents the high-level feature at time step with index .

### Datasets and preprocessing

We summarize the datasets in Table 1 . Each dataset is described in more detail in Supplementary Dataset.

#### Table 1.

The scRNA-seq dataset used in this paper

a (5, 6) * indicates 6 cell types in 5 tissues and (2, 2) * indicates 2 cell types in 2 tissues.

### Evaluation metrics

Note: To quantify the similarity between generated cells and real cells, we employed both numerical and non-numerical metrics. Numerical metrics used in this study include Pearson Correlation Coefficient (PCC), Maximum Mean Discrepancy (MMD), Local Inverse Simpson Index (ILISI), Spearman Correlation Coefficient (SCC), and Quantile-Quantile Plot (QQ-plot). Non-numerical metrics include Uniform Manifold Approximation and Projection (UMAP) visualization and random forest classification of single-cell real and fake data.

Spearman Correlation Coefficient: The SCC is used to measure the correlation between the gene expression levels of generated data and real data . The mean expression levels of each gene in both samples are calculated as:

where represents the number of cells, represents the number of genes. We calculate SCC as:

where and are the ranks of and , respectively. The SCC ranges from −1 to 1, where close to −1 indicates strong negative correlation, and close to 1 indicates strong positive correlation. In all experiments, the SCC was greater than 0.9, indicating a strong positive correlation between the average gene expression levels of generated data and real data.

Pearson Correlation Coefficient: The PCC evaluates the linear correlation between the average gene expression levels in generated data and real data. The calculation formula is:

where ， . The PCC close to 1 indicates that the gene expression patterns of generated single-cell data are similar to those of real single-cell data.

Maximum Mean Discrepancy: MMD is used to highlight the differences between the distributions of two samples. It exists a well-behaved function that computes the maximum mean discrepancy between the two samples:

where , . We used principal component analysis to reduce the dimensionality of the real data and generated data, which helps alleviate the computational burden.

Local Inverse Simpson Index: The ILISI is a metric used to evaluate the diversity of single-cell datasets. It is based on the Simpson Index, which is a measure of diversity in ecology. In single-cell analysis, ILISI assesses the inverse probability of two cells originating from the same cell type. A higher ILISI value (> 0.5) indicates a more diverse dataset, suggesting high-quality data that are well-integrated with the real data. The calculation is implemented using the `scib.me.ilisi_graph` function in Python.

Quantile-Quantile Plot: The QQ-plot is a widely applicable graphical method for comparing the distributions of two samples by plotting their quantiles against each other. If the generated data and real data are similar, the QQ-plot tends to fall along the line.

Uniform Manifold Approximation and Projection: UMAP is a nonlinear dimensionality reduction and visualization algorithm. It constructs a graph of neighboring relationships between data points and utilizes the graph’s topological structure to approximate and optimize the manifold, enabling the visualization of high-dimensional data. By reducing the data to 2 dimensions using UMAP, we can observe the distribution of the generated data and real data.

Random Forest: To evaluate the similarity between real and generated data, we label the real data as true and the generated data as fake. We then mix the two samples randomly to create a larger dataset, which is divided into 5 folds. Four folds are used to train a random forest model, and the remaining fold is used for model inference. The evaluation metric is Accuracy:

A higher Accuracy value approaching 0.5 indicates that the random forest model struggles to distinguish between real and generated data, reflecting the effectiveness of the diffusion model in learning the data's features.

K-Nearest Neighbors: In addition to utilizing the random forest method to assess the quality of simulated data, we also employed the K-Nearest Neighbors (KNN) algorithm for evaluation. In this process, we set the ratio of training data to testing data at 7:3. The closer the prediction accuracy of the KNN algorithm is to 0.5, the higher the quality of the simulated data. Furthermore, we calculated the Receiver Operating Characteristic (ROC) curve and its corresponding Area Under the Curve (AUC) score to provide a more comprehensive assessment of the quality of simulated data.

The Adjusted Rand Index (ARI) is a measure used to evaluate the consistency of clustering results by comparing the similarity between the clustering outcome and true labels. The value of ARI ranges from −1 to 1, where higher values indicate greater agreement between the clustering result and the true labels. The adjustment mechanism accounts for the total number of sample pairs, thus mitigating accidental agreements in random clustering.

Normalized Mutual Information (NMI) measures the shared information between clustering results and true labels. The value of NMI ranges from 0 to 1, where 0 signifies no mutual information and 1 signifies perfect alignment between clustering results and true labels. NMI integrates the concepts of mutual information and entropy to effectively evaluate the performance of clustering.

is the mutual information between clustering result and true labels . and are the entropy of the clustering result and the true labels, respectively.

In an ideal scenario, we anticipate that a decrease in MMD and Wasserstein distances, coupled with an increase in ILISI, would result in the visualization of simulated data distributions being more aligned with real data in the UMAP plot. This relationship is also expected to correlate with higher PCC and SCC values.

Our experimental results generally corroborate this expectation. For instance, in the datasets muris_T_B, Baron_Human, Marshall, sapiens, and Human_PF_Lung, cfDiffusion exhibited the smallest MMD and Wasserstein distances alongside the highest ILISI value, indicating that the distribution of cfDiffusion's simulated data is the closest to that of the real data in the UMAP visualizations. In some cases, such as in the WOT and Alles datasets, cfDiffusion performed optimally in terms of ILISI and MMD, while its Wasserstein distance was only approximately 0.01 lower than that of the top-ranking method. Notably, across all datasets, both SCC and PCC values for cfDiffusion consistently exceeded 0.9.

## Results

### Accelerating inference with skipping

During the inference stage of the model, using a classifier-free guided generation approach to generate specific types of single-cell gene expression data can be computationally expensive. To accelerate the inference speed, we adopted a skipping strategy. However, if the skipping interval is too small, the comparison of experimental results may not be evident. Therefore, we set the skipping interval to start from 5. As shown in Fig. 2 , Supplementary Table 1 and Supplementary Fig. 5 , the quality of generated single-cell gene expression data changes as the skipping interval increases. The most prominent trend is that the time cost decreases gradually, as shown in Supplementary Table 2 . According to Supplemental Table 1 , when the skipping interval increases from 5 to 20, the quality of generated single-cell expression data decreases slightly, indicating that the features between adjacent time steps are similar and there is some redundancy. When the skipping interval is 50, the quality of generated single-cell expression data degrades significantly, suggesting that some important features are deleted. Although the data quality decreases within the skipping interval of 5–20 steps, the overall performance of cfDiffusion is not inferior to scDiffusion from the perspective of evaluation metrics. For example, in the experiment on the WOT dataset, the random forest model finds it harder to distinguish cfDiffusion-generated data, and the increased ILISI index also indicates better integration of cfDiffusion-generated data with the original data.

#### Figure 2.

UMAP visualization of real data and generated data in Muris datasets on a 2D space, showing changes in generated data quality when the model skipping step size is 5, 10, 20, and 50.

We also explored the correlation of gene expression between generated cells and real cells in the pbmc68k and Muris datasets, visualized by QQ-plots ( Supplemental Figs. 1 , 2 ). In the Muris dataset, we selected transcription factors with the highest average Gini index (Cnbp, Hnrnpk, Klf13, Ybx1) referenced scDiffusion. In the PBMC68k dataset, we selected two marker genes (CD3D, NKG7). We z-scored the entire gene expression matrix and plotted the curves. The closer the curves of different colors are to the middle dashed line, the more similar the gene expression distributions are between generated cells and real cells.

### Comparison of the quality of scRNA-seq data generation on the same cell type dataset from different tissues

Traditional multi-attribute data generation techniques often rely on supervised classifiers to condition the generative model based on known attributes. This reliance may require extensive labeled datasets for effective training. The training data consists of original data, data generated by adding noise to the original data at each time step, and corresponding data labels. Each attribute of the data corresponds to a classifier, and for data with multiple attributes, a substantial amount of additional data is required to train multiple classifiers, significantly increasing training costs. During the inference phase, classifiers guide the diffusion model to generate specified types of data through gradients. Importantly, the performance of the classifiers affects the quality of the generated data, especially when the classifiers are not well-trained. However, Classifier-Free guidance does not have this limitation. Due to the integration of label information directly into the diffusion process through Classifier-Free Guidance, the model is able to effectively capture the latent distribution of specific types of data and dynamically adapt to multi-attribute scenarios.

The muris_mam_spl_T_B dataset consists of single-cell data with two attributes: organ type (mammary gland or spleen) and cell type (T cell or B cell). The dataset is composed of mammary T cells, mammary B cells, spleen T cells, and spleen B cells. During the training of cfDiffusion, we used both organ type and cell type as paired labels to train the Diffusion model. In the inference stage, we set the skipping step size of cfDiffusion to 5 and generated specific single-cell gene expression data by guiding the Diffusion model with label information. We combined the organ type and cell type labels to generate data for four specific labels: mammary T cells, mammary B cells, spleen T cells, and spleen B cells. The UMAP visualization ( Fig. 3a, b ) shows that most of the generated data covers the real data, with some generated data scattered around the real data. This indicates that the model has learned the attribute features of organ type and cell type. We selected the marker gene Cd74 for mammary B cells and plotted the expression distribution of Cd74 in real cells (excluding mammary B cells), real mammary B cells, and generated mammary B cells referenced scDiffusion. The Wilcoxon rank-sum test yielded a p-value of 0.07618 for the comparison between the generated mammary B cell data and the real mammary B cell data, indicating no significant difference between the two distributions. In contrast, the p-value for the comparison between the scDiffusion-generated mammary B cell data and the real mammary B cell data was 0.00017, indicating a significant difference between the two distributions. Unlike scDiffusion, which requires training two classifiers for organ type and cell type, respectively, cfDiffusion does not require training any classifiers, resulting in significant savings in training costs. As shown in Fig. 3b and Supplementary Table 3 , the distribution of single-cell data generated by scDiffusion deviates more significantly from the real data distribution, indicating that scDiffusion performs less well than cfDiffusion in multiple conditions. In this experiment, the performance of scDiffusion in generating multi-attribute single-cell data was significantly lower than that observed in Experiment 3.1, where single-attribute single-cell data was generated. This indicates that the two classifiers were unable to effectively guide the diffusion process during the inference stage.

#### Figure 3.

The quality assessment of simulated data by cfDiffusion and scDiffusion under multiple conditions is compared. (a) and (b) present UMAP visualizations of the simulated data for mammary T cells, mammary B cells, splenic T cells, and splenic B cells using the two methods. (c) and (d) depict box plots illustrating the distribution of Cd74 marker gene expression in simulated mammary B cell data. In these plots, ‘gen mammary_B’ represents the simulated gene expression data for mammary B cells generated by the models, ‘mammary_B’ denotes the real gene expression data for mammary B cells, and ‘other cell’ refers to the real gene expression data for mammary T cells, splenic T cells, and splenic B cells. Outliers in the distribution are indicated by circles. Finally, the Wilcoxon rank-sum test is employed to calculate the p-values between each pair of data groups.

In the Sapiens dataset, single-cell data possesses two attributes, differing from the muris_mam_spl_T_B dataset in that the organ type and cell type do not always correspond one-to-one. Therefore, we combined multiple conditions, such as organ type ‘Bladder’ and cell type ‘fibroblast’, into a single condition, denoted as ‘fibroblast_Bladder’. We trained both cfDiffusion and scDiffusion separately using this approach and visualized the simulated data. As shown in Fig. 4a , the distributions of the simulated data and real data generated by both methods are roughly similar. The QQ-plot ( Fig. 4b ) illustrates that the trends of the five colored lines, representing the expression distribution of the AKIRIN2 gene in five organs (Bladder, Blood, Spleen, Thymus, and Vasculate), are generally close to the reference line (dashed line), indicating that both methods simulate data with expression distributions similar to the real data. The simulation data generated by cfDiffusion under 16 labels are shown in Supplementary Fig. 4 . The quality of the simulated data generated by cfDiffusion and scDiffusion is evaluated in Supplementary Table 4 and Table 5 , respectively. Under various evaluation metrics, cfDiffusion outperforms scDiffusion almost entirely. The experiment demonstrates that cfDiffusion exhibits good stability in performance across datasets of the same cell type from different tissues.

#### Figure 4.

Quality assessment of cfDiffusion and scDiffusion simulated data under combined conditions. (a) UMAP visualization of simulated sapiens data generated by the two methods. (b) QQ-plot comparing the expression of the AKIRIN2 gene in five organs (bladder, blood, spleen, thymus, and Vasculate) between simulated and real data, with five colors corresponding to the expression in each organ, and the dashed line y = x serving as a reference line, where the trend of the lines should approximately follow the reference line if the two datasets have identical distributions.

### Comparison of scRNA-seq data generation quality across multiple platforms

We compared cfDiffusion (using a jump step of 5 during inference) with four existing generative models, scDiffusion, cscGAN, LSH-GAN, and sciGAN, using SCC, PCC, Wasserstein, MMD, and ILISI metrics to evaluate the quality of the single-cell gene expression data generated by these models. We also employed UMAP visualization to depict the single-cell gene expression data. For this experiment, we selected the Alles, Baron_Human, Marshall, and Mizrak datasets. Alles and Mizrak were generated using Drop-seq sequencing technology, Baron_Human was generated using InDrop sequencing technology, and Marshall was generated using 10X sequencing technology. These are all mainstream technologies or platforms in the field of RNA sequencing, and they have their own applications in different scenarios. We selected RNA datasets under different sequencing technologies to demonstrate that cfDiffusion can simulate single-cell data under various sequencing technologies and has certain generalization capabilities. The four datasets encompass different cell types, allowing us to assess each model's robustness in generating single-cell gene expression data across various scenarios.

Supplementary Table 6 , Supplementary Table 7 , Supplementary Table 8 , and Supplementary Table 9 present the performance of the five models across the five evaluation metrics. Our method, cfDiffusion, outperformed the others on the Baron_Human, Marshall, and Mizrak datasets, and achieved the highest ILISI score on the Alles dataset. The scores for the remaining metrics were comparable to those of scDiffusion, with only minor differences. Notably, the MMD and ILISI metrics indicated that the single-cell gene expression data generated by cfDiffusion had a smaller distribution difference and higher integration with the real single-cell gene expression data.

Furthermore, we used UMAP visualization to depict the high-variance genes, as shown in Supplementary Fig. 6 , Supplementary Fig. 7 , Supplementary Fig. 8 and Fig. 5 (combined with performance metrics Supplementary Table 6 , Supplementary Table 7 , Supplementary Table 8 , and Supplementary Table 9 , respectively). The distributions of the single-cell gene expression data generated by cfDiffusion and scDiffusion were closer to those of the real single-cell gene expression data, while the distributions of the data generated by the other methods deviated more significantly from the real single-cell gene expression data distributions.

#### Figure 5.

UMAP visualization of the distribution of simulated Mizrak dataset generated by five methods. The ‘gen_cell’ designation represents the distribution of the simulated data, while ‘true_cell’ indicates the distribution of the real data; a closer alignment between gen_cell and true_cell is preferable.

### Simulating pseudo-time data

Cell trajectory analysis typically employs dimensionality reduction and clustering techniques to identify cellular heterogeneity and reconstruct potential developmental paths. By elucidating how cells transition between developmental stages, cell trajectory analysis provides insights into normal biological processes and pathological conditions. We applied it to Wadding-OT dataset.

The Wadding-OT dataset captures the differentiation states of induced pluripotent stem cells (iPSCs) over 18 days, with a sampling interval of 0.5 days, totaling 254,197 cells, and retaining 19,423 genes. Due to the massive size of the dataset, we selected 15 time points, including Day 0, Day 0.5, Day 1, Day 1.5, Day 2, Day 2.5, Day 3, Day 4.5, Day 5, Day 5.5, Day 6, Day 6.5, Day 7, Day 7.5, and Day 8, resulting in 82,920 cells. We used these time points as labels for the gene expression data and trained cfDiffusion with paired gene expression data and labels. During the inference phase, we set the jump step of cfDiffusion to 5. For each time point, we generated 5600 cell states and evaluated the generated data using various metrics, as shown in Supplementary Tables 10 and 11 .

In the UMAP dimensionality reduction and visualization (as shown in Fig. 6 ), we observed that the generated data and real data distributions were largely similar, with SCC and PCC values exceeding 0.99, indicating that the gene expression patterns of the generated single-cell data were extremely similar to those of the real single-cell data. The ILISI value of 0.8198 represents that the generated single-cell data is essentially homogeneously mixed with the real single-cell data. Additionally, the random forest model showed no overfitting during training, testing, and AUC evaluation (as shown in Fig. 6 and Supplementary Fig. 3 ), suggesting that the generated data were highly similar to the real data, making it difficult to distinguish between them. We trained K-nearest neighbors classifiers using the real data and model-generated data at different time points, and the average prediction accuracy was approximately 0.5, further highlighting the high quality of the single-cell data generated by cfDiffusion at each time point.

#### Figure 6.

UMAP visualization of WOT data distributions simulated by two methods and random forest ROC curves. (a) Represents the results using the cfDiffusion method, and (b) represents the results using the scDiffusion method.

Comparing cfDiffusion and scDiffusion across various evaluation metrics, we observed that cfDiffusion outperformed scDiffusion in terms of MMD, ILISI, and random forest evaluation results, while the other metrics showed only minor differences or equivalency. This suggests that cfDiffusion performs better than scDiffusion to a certain extent.

We applied the Leiden algorithm to cluster the data generated by cfDiffusion, scDiffusion, and the original data, with the clustering results shown in Supplementary Fig. 11 . Based on three clustering metrics (ACC, ARI, NMI), the performance of cfDiffusion simulated data was the best, indicating that cfDiffusion effectively learns the feature distributions of different cell types, making the generated data more amenable to clustering. Additionally, after dimensionality reduction using UMAP, cfDiffusion retained the biological topological structure of the original data (as shown in Supplementary Fig. 9 ).

To further explore the application of cfDiffusion-generated data in downstream analysis tasks at the single-cell level, we focused on pseudotime analysis. Pseudotime is a crucial tool for reconstructing cellular dynamics, encompassing differentiation pathways, developmental timelines, and disease trajectories. In this experiment, we used the Slingshot [ 34 ] algorithm to analyze the reprogramming process of fibroblasts to iPSCs. Slingshot can construct cellular differentiation lineages and infer pseudotime from single-cell RNA-seq data, utilizing cell clustering and spatial dimensionality reduction information to learn the relationships between cell clusters in an unsupervised or semi-supervised manner, revealing the global structure between cell clusters and converting this structure into a smooth lineage represented by a one-dimensional variable, referred to as ‘pseudotime.’

We selected single cells from the WOT dataset that underwent differentiation over an 8-day period and generated these single-cell data using both cfDiffusion and scDiffusion methods. The states of cell differentiation from Day 0 to Day 8 are represented as D0 to D8. We employed the Slingshot algorithm to calculate the differentiation trends of the simulated data. In Supplementary Fig. 9 , the shading indicates the duration of differentiation, with the lightest color representing D0 and the darkest color representing D8. From Supplementary Fig. 9 , we can observe that the pseudo-time inference for the cfDiffusion simulated single-cell data is approximately: D0 - > D0.5 - > (D2, D2.5, D3) - > (D4.5, D5, D5.5) - > D8 - > (D6, D6.5, D7.5), and D0 - > D0.5 - > (D1, D1.5). The true pseudo-time inference is: D0 - > D0.5 - > D1 - > D1.5 - > D2 - > D2.5 - > D3 - > D4.5 - > D5 - > D6 - > D6.5 - > D7 - > D7.5 - > D8. Aside from some discrepancies at the ‘D8’ time point compared to the true differentiation trajectory, the movement trajectories of the other cells are similar to the actual trajectories. In contrast, the pseudo-time inference from the scDiffusion simulated data shows minimal alignment with the true differentiation trajectory (see Supplementary Fig. 10 ). This experiment demonstrates that cfDiffusion simulated data possesses a degree of reliability in complex biological explorations, such as cell trajectory and differentiation analysis.

Furthermore, to simulate varying degrees of noise, we randomly set 20%, 40%, and 60% of the gene expression values of each cell in the Wadding-OT data to zero (a process referred to as ‘dropout’) to test the robustness of the cfDiffusion model. The experimental results are presented in Supplementary Figs. 12 and 13 , indicating that cfDiffusion can tolerate dropout rates of up to 20%. However, as the sparsity of the data increases, the loss of cell type features becomes more pronounced, resulting in the model's inability to effectively learn the features.

## Discussion

scDiffusion is a Classifier Guidance-based model designed for generating single-cell data of specified types. At each inference timestep, the model requires the computation of classifier gradients to guide the diffusion process. However, training the classifier requires a large amount of noisy data. When single-cell data exhibit multiple attributes, an equivalent number of classifiers must be trained, which significantly increases the model's training cost. Moreover, the increased gradient computation during inference impacts the model's efficiency. Additionally, the quality of the classifier directly affects the generated results according to specific categories, as demonstrated in the experimental results of Section 3.2. Therefore, Classifier Guidance methods are less suitable for applications involving data with multiple attributes. However, they are suitable for scenarios where data attributes change or the number of categories is uncertain. In such cases, only the classifier needs to be retrained, without the need to retrain the entire diffusion model. In contrast to Classifier Guidance, Classifier-Free Guidance does not require a classifier for guidance, yet is still capable of generating data of specified types. It is particularly suitable for data with multiple attributes and in situations where hardware resources are limited.

To address the limitations of scDiffusion, we propose an improved scRNA-seq data generation model based on the denoising diffusion probabilistic model structure, named cfDiffusion. This model employs a Classifier-Free approach to generate multi-condition single-cell data without the need for classifier-guided gradients, significantly reducing training costs and simplifying the training procedure compared to scDiffusion. During the inference phase, we introduce a mechanism for caching high-level features, which enables the model to rapidly generate single-cell gene expression data while ensuring data quality by setting different jump step sizes. We benchmark cfDiffusion against other generative models: cscGAN, LSH-GAN, sciGAN, and scDiffusion. The primary goal of these four methods is to generate high-quality data, with cscGAN and sciGAN capable of generating gene expression data under single conditions only, while LSH-GAN can only generate unconditional gene expression data. Although scDiffusion can generate gene expression data with multiple attributes, it requires the additional training of multiple classifiers, and the performance of these classifiers can impact the quality of the generated data, as validated on the muris_mam_spl_T_B dataset. In comparison to these four methods, cfDiffusion can generate gene expression data with multiple attributes without requiring gradient guidance from classifiers. Furthermore, cfDiffusion demonstrates relatively stable performance, achieving the highest overall data quality across various benchmark tests. Experimental results also demonstrate that cfDiffusion can simulate single-cell data from various sequencing platforms, outperforming other methods in terms of data quality and exhibiting superior performance across multiple evaluation metrics. In experiments inducing stem cell differentiation into mouse embryonic fibroblasts, the simulated single-cell data at different time points closely resembled the distribution of real single-cell data. we have included the sparsity rates (i.e., the proportion of zeros in the gene expression matrix) for each dataset in Table 1 . As detailed in Supplementary Tables 1 – 11 , cfDiffusion consistently outperforms other methods across datasets of varying sizes and sparsity levels. Specifically, it demonstrates slightly better performance in datasets with lower sparsity rates (WOT, Baron) and larger dataset sizes (WOT). Importantly, even in datasets characterized by higher sparsity rates (Mizrak at 97.40% and PBMC68k at 96.94%) and smaller dataset sizes (Alles, Marshall, Baron), the performance of cfDiffusion remains relatively unaffected. Therefore, in future research, researchers can use cfDiffusion to simulate data reflecting different developmental stages or cell types [ 35 ], infer cell trajectories and lineage relationships between different cell types, explore complex biological systems [ 36 ], test hypotheses, and develop personalized therapeutic strategies. Theoretically, cfDiffusion can simulate any omics data, including but not limited to spatial transcriptomics, scATAC, proteomics, and DNA methylation data. We believe that with continuous iterations of Diffusion, it can be applied to other generative tasks, holding broader biological prospects and practical significance.

### Key Points

- Integration of Classifier-Free Guidance Mechanism. The model innovatively incorporates a Classifier-Free Guidance approach in the diffusion framework for single-cell RNA sequencing data generation. This novel integration significantly reduces computational overhead during model training compared to traditional Classifier Guidance methods, while maintaining high fidelity in multi-attribute cellular data synthesis.

Integration of Classifier-Free Guidance Mechanism. The model innovatively incorporates a Classifier-Free Guidance approach in the diffusion framework for single-cell RNA sequencing data generation. This novel integration significantly reduces computational overhead during model training compared to traditional Classifier Guidance methods, while maintaining high fidelity in multi-attribute cellular data synthesis.

- Integration of High-Level Feature Caching Mechanism. This optimization strategy diminishes inference latency without compromising the model’s generative capabilities within small steps, thereby enhancing the practical applicability of the system in computational biology workflows.

Integration of High-Level Feature Caching Mechanism. This optimization strategy diminishes inference latency without compromising the model’s generative capabilities within small steps, thereby enhancing the practical applicability of the system in computational biology workflows.

- Compared to other methods, cfDiffusion demonstrates relatively stable performance in generating data from various sequencing platforms.

Compared to other methods, cfDiffusion demonstrates relatively stable performance in generating data from various sequencing platforms.

## Supplementary Material

## Acknowledgements

The authors thank the anonymous reviewers for their constructive suggestions.

## Contributor Information

Tianjiao Zhang, 
College of Computer and Control Engineering, Northeast Forestry University, No. 26, Hexing Road, Xiangfang District, Harbin 150040, China.

Zhongqian Zhao, 
College of Computer and Control Engineering, Northeast Forestry University, No. 26, Hexing Road, Xiangfang District, Harbin 150040, China.

Jixiang Ren, 
College of Computer and Control Engineering, Northeast Forestry University, No. 26, Hexing Road, Xiangfang District, Harbin 150040, China.

Ziheng Zhang, 
College of Computer and Control Engineering, Northeast Forestry University, No. 26, Hexing Road, Xiangfang District, Harbin 150040, China.

Hongfei Zhang, 
College of Computer and Control Engineering, Northeast Forestry University, No. 26, Hexing Road, Xiangfang District, Harbin 150040, China.

Guohua Wang, 
College of Computer and Control Engineering, Northeast Forestry University, No. 26, Hexing Road, Xiangfang District, Harbin 150040, China; 
Faculty of Computing, Harbin Institute of Technology, No. 92 Xidazhi Street, Nangang District, Harbin 150001, China.

## Author contributions

ZQ.Z. and T.Z. initiated the research concept. ZQ.Z. and T.Z. developed and executed the algorithm, conducting the analyses. ZQ.Z., T.Z., J.R., ZH.Z. and H.Z. interpreted the findings. T.Z. and G.W. supervised the research. ZQ.Z., T.Z., and G.W. collaborated on drafting the manuscript, incorporating input from all co-authors. All authors reviewed and endorsed the final manuscript.

## Conflict of interest

The authors declare that they have no conflict of interest.

## Funding

This work was supported by the National Natural Science Foundation of China [62473094, 62172087], the Natural Science Foundation of Heilongjiang Province, China [LH2024F003] and the National Science Foundation for Distinguished Young Scholars of China [62225109].

## Data availability

Tabular Muris, PBMC68k, Waddington-OT, Homo Sapiens , Human_PF_Lung, muris_mam_spl_T_B are available in figshare Dataset at ( https://doi.org/10.6084/m9.figshare.25335436.v2 ). Alles, Baron, Marshall, Mizrak are accessible from Gene Expression Omnibus (Accession number: GSE89164 , GSE84133 , GSE109447 , GSE158002 ). Source codes for the cfDiffusion python packages and the related scripts are available at ( https://github.com/SuperheroBetter/cfDiffusion ).

## References

- 1. Du  Z-H, Hu  W-L, Li  J-Q, et al.   scPML: pathway-based multi-view learning for cell type annotation from single-cell RNA-seq data. Commun Biol  2023;6:1268. 10.1038/s42003-023-05634-z. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 2. Cao  X, Huang  Y-A, You  Z-H, et al.   scPriorGraph: constructing biosemantic cell–cell graphs with prior gene set selection for cell type identification from scRNA-seq data. Genome Biol  2024;25:207. 10.1186/s13059-024-03357-w. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 3. Wang  X-F, Huang  L, Wang  Y, et al.   A multichannel graph neural network based on multisimilarity modality hypergraph contrastive learning for predicting unknown types of cancer biomarkers. Brief Bioinform  2024;25:bbae575. 10.1093/bib/bbae575. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 4. Tirosh  I, Izar  B, Prakadan  SM, et al.   Dissecting the multicellular ecosystem of metastatic melanoma by single-cell RNA-seq. Science  2016;352:189–96. 10.1126/science.aad0501. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 5. Zheng  GXY, Terry  JM, Belgrader  P, et al.   Massively parallel digital transcriptional profiling of single cells. Nat Commun  2017;8:14049. 10.1038/ncomms14049. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 6. Hashimshony  T, Senderovich  N, Avital  G, et al.   CEL-Seq2: sensitive highly-multiplexed single-cell RNA-Seq. Genome Biol  2016;17:77. 10.1186/s13059-016-0938-8. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 7. Lall  S, Ray  S, Bandyopadhyay  S. LSH-GAN enables in-silico generation of cells for small sample high dimensional scRNA-seq data. Commun Biol  2022;5:577. 10.1038/s42003-022-03473-y. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 8. Marouf  M, Machart  P, Bansal  V, et al.   Realistic in silico generation and augmentation of single-cell RNA-seq data using generative adversarial networks. Nat Commun  2020;11:166. 10.1038/s41467-019-14018-z. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 9. Xu  YG, Zhang  ZG, You  L, et al.   scIGANs: single-cell RNA-seq imputation using generative adversarial networks. Nucleic Acids Res  2020;48:e85. 10.1093/nar/gkaa506. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 10. Luo E, Hao M, Wei L, Zhang X. scDiffusion: conditional generation of high-quality single-cell data using diffusion model. Bioinformatics 2024;40:btae518. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 11. Zappia  L, Phipson  B, Oshlack  A. Splatter: simulation of single-cell RNA sequencing data. Genome Biol  2017;18:174. 10.1186/s13059-017-1305-0. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 12. Greene  W. Accounting for Excess Zeros and Sample Selection in Poisson and Negative Binomial Regression Models. New York University, Leonard N. Stern School of Business, Department of Economics, 1994. http://hdl.handle.net/2451/26263 . [ Google Scholar ]

- 13. Van Den Oord  A, Vinyals  O. Neural discrete representation learning. Advances in neural information processing systems  2017;30:6309–18. 10.48550/arXiv.1711.00937. [ DOI ] [ Google Scholar ]

- 14. Lopez  R, Regier  J, Cole  MB, et al.   Deep generative modeling for single-cell transcriptomics. Nat Methods  2018;15:1053–8. 10.1038/s41592-018-0229-2. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 15. Goodfellow  I, Pouget-Abadie  J, Mirza  M, et al.   Generative adversarial networks. Communications of the ACM  2020;63:139–44. 10.1145/3422622. [ DOI ] [ Google Scholar ]

- 16. Ho  J, Jain  A, Abbeel  P. Denoising diffusion probabilistic models. Advances in neural information processing systems  2020;33:6840–51. [ Google Scholar ]

- 17. Rombach  R, Blattmann  A, Lorenz  D, et al.  High-resolution image synthesis with latent diffusion models. Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition, 2022, Piscataway, NJ: IEEE,10684–95. 10.48550/arXiv.2112.10752. [ DOI ]

- 18. Popov  V, Vovk  I, Gogoryan  V, et al.  Grad-tts: A diffusion probabilistic model for text-to-speech. International Conference on Machine Learning. Proceedings of Machine Learning Research, 2021, 8599–608. https://proceedings.mlr.press/v139/popov21a/popov21a.pdf . [ Google Scholar ]

- 19. Kong  Z, Ping  W, Huang  J. et al.   Diffwave: a versatile diffusion model for audio synthesis. 2020. arXiv preprint arXiv: 2009.09761. 10.48550/arXiv.2009.09761. [ DOI ]

- 20. Allan  P. Approximation theory of the MLP model in neural networks. Acta Numerica  1999;8:143–95. 10.1017/S0962492900002919. [ DOI ] [ Google Scholar ]

- 21. Vadera  S, Ameen  S. Methods for pruning deep neural networks. Ieee Access  2022;10:63280–300. 10.1109/ACCESS.2022.3182659. [ DOI ] [ Google Scholar ]

- 22. Hinton  G, Vinyals  O, Dean  J. Distilling the knowledge in a neural network. Computer Science  2015;14:38–9. [ Google Scholar ]

- 23. Nagel  M, Fournarakis  M, Amjad  RA. et al.   A white paper on neural network quantization. arXiv preprint arXiv:2106.08295, 2021. 10.48550/arXiv.2106.08295. [ DOI ]

- 24. Ma  X, Fang  G, Wang  X. Deepcache: Accelerating diffusion models for free. Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition, 2024, IEEE Computer Society, Piscataway, NJ, 15762–72. 10.1109/CVPR52733.2024.01492. [ DOI ]

- 25. Ronneberger  O, Fischer  P, Brox  T. U-Net: Convolutional Networks for Biomedical Image Segmentation. International Conference on Medical Image Computing and Computer-Assisted Intervention, 2015, Springer, Berlin, German. 10.48550/arXiv.1505.04597. [ DOI ]

- 26. Ho  J, Salimans  T. Classifier-free diffusion guidance. 2022. arXiv preprint arXiv:2207.12598. 10.48550/arXiv.2207.12598. [ DOI ]

- 27. Schaum  N, Karkanias  J, Neff  NF, et al.   Single-cell transcriptomics of 20 mouse organs creates a. Nature  2018;562:367–72. 10.1038/s41586-018-0590-4. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 28. Derbois  C, Palomares  MA, Deleuze  JF, et al.   Single cell transcriptome sequencing of stimulated and frozen human peripheral blood mononuclear cells. Scientific Data  2023;10:433. 10.1038/s41597-023-02348-z. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 29. Schiebinger  G, Shu  J, Tabaka  M, et al.   Optimal-transport analysis of single-cell gene expression identifies developmental trajectories in reprogramming. Cell  2019;176:e922. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 30. Alles  J, Karaiskos  N, Praktiknjo  SD, et al.   Cell fixation and preservation for droplet-based single-cell transcriptomics. BMC Biol  2017;15:44. 10.1186/s12915-017-0383-5. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 31. Baron  M, Veres  A, Wolock  SL, et al.   A single-cell transcriptomic map of the human and mouse pancreas reveals inter- and intra-cell population structure. Cell Syst  2016;3:346–360.e4. 10.1016/j.cels.2016.08.011. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 32. Marshall  JL, Doughty  BR, Subramanian  V, et al.   HyPR-seq: single-cell quantification of chosen RNAs via hybridization and sequencing of DNA probes. Proc Natl Acad Sci  2020;117:33404–13. 10.1073/pnas.2010738117. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 33. Mizrak  D, Levitin  HM, Delgado  AC, et al.   Single-cell analysis of regional differences in adult V-SVZ neural stem cell lineages. Cell Rep  2019;26:394–406.e5. 10.1016/j.celrep.2018.12.044. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 34. Street  K, Risso  D, Fletcher  RB, et al.   Slingshot: cell lineage and pseudotime inference for single-cell transcriptomics. BMC Genomics  2018;19:1–16. 10.1186/s12864-018-4772-0. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 35. Zhang  T, Wu  Z, Li  L, et al.   CPPLS-MLP: a method for constructing cell–cell communication networks and identifying related highly variable genes based on single-cell sequencing and spatial transcriptomics data. Brief Bioinform  2024;25:bbae198. 10.1093/bib/bbae198. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 36. Zhang  T, Ren  J, Li  L, et al.   scZAG: integrating ZINB-based autoencoder with adaptive data augmentation graph contrastive learning for scRNA-seq clustering. Int J Mol Sci  2024;25:5976. 10.3390/ijms25115976. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

## Associated Data

This section collects any data citations, data availability statements, or supplementary materials included in this article.

### Supplementary Materials

### Data Availability Statement

Tabular Muris, PBMC68k, Waddington-OT, Homo Sapiens , Human_PF_Lung, muris_mam_spl_T_B are available in figshare Dataset at ( https://doi.org/10.6084/m9.figshare.25335436.v2 ). Alles, Baron, Marshall, Mizrak are accessible from Gene Expression Omnibus (Accession number: GSE89164 , GSE84133 , GSE109447 , GSE158002 ). Source codes for the cfDiffusion python packages and the related scripts are available at ( https://github.com/SuperheroBetter/cfDiffusion ).