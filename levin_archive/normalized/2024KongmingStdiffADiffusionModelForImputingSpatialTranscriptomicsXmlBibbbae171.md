---
title: "stDiff: a diffusion model for imputing spatial transcriptomics through single-cell transcriptomics"
year: "2024"
doi: "10.1093/bib/bbae171"
source_format: "xml"
source_path: "levin_archive/papers/2024KongmingStdiffADiffusionModelForImputingSpatialTranscriptomics.xml"
quality: "ok"
quality_reasons: ""
---

# stDiff: a diffusion model for imputing spatial transcriptomics through single-cell transcriptomics

## Abstract

Spatial transcriptomics (ST) has become a powerful tool for exploring the spatial organization of gene expression in tissues. Imaging-based methods, though offering superior spatial resolutions at the single-cell level, are limited in either the number of imaged genes or the sensitivity of gene detection. Existing approaches for enhancing ST rely on the similarity between ST cells and reference single-cell RNA sequencing (scRNA-seq) cells. In contrast, we introduce stDiff, which leverages relationships between gene expression abundance in scRNA-seq data to enhance ST. stDiff employs a conditional diffusion model, capturing gene expression abundance relationships in scRNA-seq data through two Markov processes: one introducing noise to transcriptomics data and the other denoising to recover them. The missing portion of ST is predicted by incorporating the original ST data into the denoising process. In our comprehensive performance evaluation across 16 datasets, utilizing multiple clustering and similarity metrics, stDiff stands out for its exceptional ability to preserve topological structures among cells, positioning itself as a robust solution for cell population identification. Moreover, stDiff’s enhancement outcomes closely mirror the actual ST data within the batch space. Across diverse spatial expression patterns, our model accurately reconstructs them, delineating distinct spatial boundaries. This highlights stDiff’s capability to unify the observed and predicted segments of ST data for subsequent analysis. We anticipate that stDiff, with its innovative approach, will contribute to advancing ST imputation methodologies.

## INTRODUCTION

Single-cell RNA sequencing (scRNA-seq) is a high-throughput technique utilized to assess gene expression at the individual cell level, affording researchers a profound understanding of cellular heterogeneity. However, scRNA-seq involves a cell dissociation step, resulting in the loss of spatial context. Because of the importance of spatial information in comprehending intricate physiological processes and enhancing our understanding of disease pathology, spatial transcriptomics (ST) emerges as an advanced method for measuring gene expression in tissue or cell samples while retaining spatial location information. This technology empowers researchers to unravel the spatial distribution of gene expression in tissues, contributing to insights into cell types, functions, interactions, and critical details in developmental, disease, and biological processes.

Currently, ST technologies can be broadly classified into two main categories. The first category encompasses imaging-based technologies such as MERFISH [{{cite key="ref1" doi="10.1126/science.aau5324" pmid="30385464" label="1." text="1."}}], osmFISH [{{cite key="ref2" doi="10.1038/s41592-018-0175-z" pmid="30377364" label="2." text="2."}}] and seqFISH+ [{{cite key="ref3" doi="10.1038/s41586-019-1049-y" pmid="30911168" label="3." text="3."}}]. While excelling in single-cell resolution, this technology is typically limited to hundreds of preselected genes. The second category involves sequencing-based technologies using spatial barcoding, including methods like Slide-seq [{{cite key="ref4" doi="10.1126/science.aaw1219" pmid="30923225" label="4." text="4."}}], 10x Visium and Stereo-seq [{{cite key="ref5" doi="10.1126/science.aaf2403" pmid="27365449" label="5." text="5."}}]. Although this category can detect transcriptome-wide gene expression, it operates at a spatial resolution larger than a single cell and has a limited capture rate. Researchers are currently utilizing scRNA-seq data to enhance ST data to transcriptome-wide, or deconvolve ST data to infer the cell-type composition in a spatial spot.

In recent years, various models have been proposed to impute ST data based on reference scRNA-seq data. These models, including Tangram [{{cite key="ref6" doi="10.1038/s41592-021-01264-7" pmid="34711971" label="6." text="6."}}], gimVI [{{cite key="ref7" label="7." text="7."}}], stPlus [{{cite key="ref8" doi="10.1093/bioinformatics/btab298" pmid="34252941" label="8." text="8."}}], SpaGE [{{cite key="ref9" doi="10.1093/nar/gkaa740" pmid="32955565" label="9." text="9."}}], uniPort [{{cite key="ref10" doi="10.1038/s41467-022-35094-8" pmid="36456571" label="10." text="10."}}] and SpatialScope [{{cite key="ref11" doi="10.1038/s41467-023-43629-w" pmid="38030617" label="11." text="11."}}], assume that scRNA-seq data and ST data share similar gene expression distributions. They identify similarities between scRNA-seq cells and ST cells by examining the expression patterns of shared genes. Then, these methods use referencing similar scRNA-seq cells to complete unmeasured portions in the ST data. Consequently, the accuracy of aligning cells from the two different -omics significantly influences imputation results.

Due to the sparsity of both scRNA-seq and ST data and the reliance on a limited number of shared gene expression abundances for calculating similarity between scRNA-seq cells and ST cells, finding precise alignments is often challenging. Moreover, batch effect between scRNA-seq data and ST data poses an additional challenge in establishing accurate alignments between cells of the two -omics through shared genes.

Furthermore, when using scRNA-seq cells as a reference for imputation, either through reconstruction via a decoder [{{cite key="ref7" label="7." text="7."}}] or averaging over the top K similar scRNA-seq cells [{{cite key="ref8" doi="10.1093/bioinformatics/btab298" pmid="34252941" label="8." text="8."}}, {{cite key="ref9" doi="10.1093/nar/gkaa740" pmid="32955565" label="9." text="9."}}], it is difficult to avoid introducing batch bias from scRNA-seq. As a result, the measured gene expression in ST and the predicted gene expression exist in different batch spaces, thereby increasing the complexity of downstream analysis tasks.

Cells serve as the fundamental units that collectively form the intricate structure of biological tissues. Within multicellular organisms, cell types differentiate through the synthesis and accumulation of distinct sets of RNA molecules. The specific combination and regulation of expressed genes within a cell contribute to its unique cell type. Gene expression patterns play a crucial role in defining and maintaining cell identity, and the coordinated regulation of genes is fundamental to establishing and preserving various cell types in biological organisms. In essence, a sophisticated control logic is embedded in the gene expression profile. ScRNA-seq data reveal the expression pattern in a cell, providing an opportunity to uncover the regulatory relationships that govern the gene expression profile. Since scRNA-seq data and ST data share the same gene expression distributions, the control rules learned from scRNA-seq data can be employed to impute the unmeasured portions in the ST data. Considering that the control rules for expression vary among different cell types, the appropriate set of rules is selected based on the measured gene of an ST cell. In summary, our enhancement strategy does not seek similarity between scRNA-seq cells and ST cells; instead, it involves learning the regulatory rules hidden in scRNA-seq data and utilizing them to impute ST data, guided by the ST cell itself. This process is analogous to treating each scRNA-seq cell as a complete image, with the ST data seen as a masked and perturbed version of that image. The imputation task for ST data is comparable to completing the masked image.

In this paper, we introduce a novel method named stDiff that employs a diffusion model to comprehend the gene expression relationships within scRNA-seq data. Its objective is to impute missing gene expressions in ST data by leveraging the learned gene expression relationships. While diffusion models [{{cite key="ref12" label="12." text="12."}}, {{cite key="ref13" label="13." text="13."}}] have achieved notable success in the field of image processing and demonstrated excellence in protein generation [{{cite key="ref14" label="14." text="14."}}], their application in genomics remains relatively limited.

We have conducted comparative experiments on 16 data sets, evaluating our model against several representative methods. The results indicate that our model yields the best clustering results and exhibits strong competitiveness in terms of the correlation between predicted and real data. This suggests that stDiff effectively preserves the global topological relationships among cells when enhancing missing gene expressions in ST data, showcasing strong capabilities in identifying cell populations. Furthermore, the enhancement results of our model closely resemble real ST data in batch space, and for various spatial expression patterns, our model accurately reconstructs them with clear spatial boundaries. This underscores that stDiff enables the integration of the measured and predicted portions of ST data for downstream analysis.

## MATERIALS AND METHODS

## Methods

ST data and reference scRNA-seq data, derived from the same biological tissue or organ, exhibit similar gene expression regulation relationships and profiles across identical cell types. However, the two -omics data types originate from distinct experimental platforms, introducing specific technical noise to the actual gene expression data. In light of this, we propose stDiff, a model designed to discern the relationships between genes within scRNA-seq data. Subsequently, we leverage this model to impute ST data, guided by the existing measured ST data.

stDiff is a denoising diffusion probability model (DDPM) composed of two interconnected Markov chains [{{cite key="ref12" label="12." text="12."}}]: forward diffusion and reverse diffusion. Illustrated in Figure 1(A), the forward diffusion process of stDiff gradually introduces random noise to the initial RNA data , utilizing a known conditional distribution . This process continues incrementally until the data distribution converges to the prior distribution (Gaussian noise), where denotes the time step for the gradual addition of noise. In contrast, the reverse diffusion process employs the learned denoising conditional distribution to progressively recover the original data from the given prior. Specifically, starting with a noise matrix , it denoises step by step to ultimately generate a target two-dimensional matrix , where represents the number of cells and represents the number of genes.

The training phase of stDiff, as shown in Figure 1(B), involves learning the complex functional relationship between gene expression abundance during noise introduction and denoising in scRNA-seq data. To enhance the robustness of stDiff, we commence by applying perturbation to the scRNA-seq data. Considering that batch effects introduce variations in noise between ST data and reference scRNA-seq data, random noise is introduced into the scRNA-seq data (represented as ). This step aims to diversify the training data while preserving gene relationships. The goal is to prevent the model from excessively focusing on the absolute values of gene expression in scRNA-seq data and instead emphasize the interrelationships between gene expressions. The augmented scRNA-seq data, denoted as , subsequently serves as the training dataset.

During each training iteration, a time step is randomly sampled from a uniform distribution . Following Equation (2), Gaussian noise is added to the scRNA-seq data at the corresponding time step , resulting in :

(1)(2)where , and the hyperparameters are determined by the cosine function in Equation (3), ensuring .

(3)These parameters control the mean and variance of the noise added at each iteration.

Subsequently, the unique gene part of and the shared gene part of are selectively extracted and combined to form the input . The term unique gene part’ refers to genes specific to scRNA-seq data, while shared gene part’ denotes genes measured in both scRNA-seq data and ST data. The outcome achieved by masking out the unique gene part of is represented as the condition . and the condition are then fed into the denoising network to predict the added noise :

(4)(5)(6)where , the shared gene part of is set to 1, and the unique gene part is set to 0. The symbol * denotes element-wise matrix multiplication.

The backbone network of stDiff is built upon the Diffusion Transformer (DiT) [{{cite key="ref15" label="15." text="15."}}]. As illustrated in Figure 1(B), the DiT block primarily comprises the multi-head self-attention mechanism, the feed-forward linear layer (FF) and AdaLN-zero. The attention mechanism enhances the understanding of the relationship between known and unknown segments, surpassing traditional multi-layer neural networks. AdaLN-zero is employed to incorporate the condition . The denoising network is responsible for predicting the noise .

During the training process, the loss function exclusively focuses on the noise component of the unique genes that has been masked:

(7)The inference phase of stDiff, as depicted in Figure 1(C), utilizes the learned functional relationship from the training phase to impute missing values in the ST data. First, the ST data is expanded to condition , in which the unique gene part is filled with zeros. A random noise is sampled at time . The shared gene part of condition (serving as condition guidance for the reverse diffusion process) and the unique gene part of , are concatenated to form the input , as shown in Equation (8). Subsequently, and the condition are fed into the pre-trained denoising network to predict the noise at time , which is then used to further produce at time , following Equation (9). This iterative process is repeated for steps until the final prediction is obtained when :

(8)(9)where .

## Validation data sets

We have selected 16 pairs of ST and scRNA-seq datasets for validation. These ST datasets represent a diverse range of experimental protocols, encompassing various tissue and organ types, and exhibiting significant variations in both gene and cell numbers. A detailed overview of these comprehensive datasets is presented in Table 1. Notably, the first data-set, ST cell, comes with known cell type labels, while the remaining ST data sets lack this information.

## Baselines

We compared the performance of stDiff with six baseline methods, including Tangram [{{cite key="ref6" doi="10.1038/s41592-021-01264-7" pmid="34711971" label="6." text="6."}}], gimVI [{{cite key="ref7" label="7." text="7."}}], stPlus [{{cite key="ref8" doi="10.1093/bioinformatics/btab298" pmid="34252941" label="8." text="8."}}], SpaGE [{{cite key="ref9" doi="10.1093/nar/gkaa740" pmid="32955565" label="9." text="9."}}], uniPort [{{cite key="ref10" doi="10.1038/s41467-022-35094-8" pmid="36456571" label="10." text="10."}}], SpatialScope [{{cite key="ref11" doi="10.1038/s41467-023-43629-w" pmid="38030617" label="11." text="11."}}]. Data processing procedures, such as normalization and scaling, were performed following the source code of each method.

Tangram. We followed the guidelines on the Tangram GitHub repository: https://github.com/broadinstitute/Tangram. We set the parameters as modes = `clusters’, density = `rna_count_based’.

gimVI. We followed the guidelines on the gimVI’s introduction website: https://docs.scvi-tools.org/en/0.8.0/user_guide/notebooks/gimvi_tutorial.html. The spatial distribution of genes was obtained using the model.get_imputed_values function with parameter normalized = False.

SpaGE. We followed the instructions on the GitHub repository of SpaGE: https://github.com/tabdelaal/SpaGE/blob/master/SpaGE_Tutorial.ipynb. We set the parameter n_pv = gene_num / 2.

stPlus. We followed the guidelines on the stPlus GitHub repository: http://github.com/xy-chen16/stPlus. We set tmin = 5, neighbor = 50.

uniPort. We followed the instructions of official example on its website: https://uniport.readthedocs.io/en/latest/examples/MERFISH/MERFISH_impute.html.

SpatialScope. We followed the instructions on the SpatialScope GitHub repository: https://github.com/YangLabHKUST/SpatialScope. We set epoch = 5000, batch_size = 512, replicates = 5.

## Evaluation metrics

We conducted a quantitative evaluation of various imputation algorithms, considering both cellular and gene perspectives. From the cellular perspective, we assessed the ability of imputed ST data to identify cell populations or maintain the consistency in the intercellular similarity relationships between the real measurement and imputed ST data. Four clustering-related metrics [{{cite key="ref31" label="31." text="31."}}]—Adjusted Rand Index (ARI), Adjusted Mutual Information (AMI), Normalized Mutual Information (NMI) and Homogeneity(Homo) were employed to evaluate these aspects. From the gene perspective, we utilized a cross-validation approach to assess the similarity between imputed data and the real ST data at the gene level. This evaluation employed four metrics: Spearman Rank Correlation Coefficient (SPCC), Structural Similarity Index (SSIM), Root Mean Square Error (RMSE) and Jensen–Shannon Divergence (JS).

The formulas for ARI, AMI, NMI, Homo are as follows.

(10)where is the total number of samples, is the number of samples assigned to both class and class , is the number of samples assigned to class , and is the number of samples assigned to class :

(11)(12)(13)where represents the mutual information between and , and represent the entropy of and , respectively, and represents the mutual information expectation under the stochastic model:

(14)where represents the set of true cell categories, and represents the set of predicted cell categories.

For SSIM, RMSE, and JS, we followed the definitions outlined in [{{cite key="ref21" doi="10.1038/s41592-022-01480-9" pmid="35577954" label="21." text="21."}}]. In the case of these four metrics, high SPCC/SSIM values or low RMSE/JS values indicate better prediction accuracy:

(15)(16)where represents the th gene, represents the th cell and represents the total number of cells. is the expression value of the th gene for the th cell in the ground truth, while is the predicted one.

Before calculating SSIM, normalization is performed:

(17)where represents the expression value of the th gene in the th cell. SSIM is calculated after normalizing both the true and predicted values:

(18)where and , respectively, represent the vector corresponding to the th gene in the predicted values and in the ground truth. , denotes the mean of , . denotes the process of calculating the standard deviation. and are set to 0.01 and 0.03, respectively.

Before calculating RMSE, it is necessary to compute the z-score for gene across all cells. Use to denote the z-score for the predicted values and for the z-score of the ground truth:

(19)(20)(21)(22)where computes the spatial distribution probability of gene across all cells in , and calculates the KL divergence between the true gene expression values and the predicted values.

We utilized multiple metrics to evaluate the performance across various data sets. The effectiveness of each method may vary across different data sets. To present a comprehensive and consistent ranking, we employed an Accuracy Score (AS) [{{cite key="ref21" doi="10.1038/s41592-022-01480-9" pmid="35577954" label="21." text="21."}}]. For each evaluation metric on a data set, we ranked the performance of each method in ascending order and assigned a rank accordingly. The AS is the average rank across all evaluation metrics and datasets. A higher AS value indicates superior overall performance.

## RESULTS

## stDiff excels in bringing the imputed data close to the real ST data

To visually illustrate the proximity between the predicted and real data, we employed a 5-fold cross-validation method with UMAP plots. Genes in the ST data were divided into five parts. Beginning with four of these parts, we predicted the expression of the remaining set of genes, repeating this process for all genes in ST cells to generate the imputed data. UMAP plots were generated for scRNA-seq data, real ST data and imputed ST data, as depicted in Figure 2.

The results demonstrate that stDiff’s predictions (in orange) closely match with the real ST data (in green), while predictions from Tangram, gimVI, stPlus, SpaGE, uniPort and SpatialScope methods distinctly deviate from the real ST data. In the case of Dataset2_osmFISH shown in Figure 2(A), an interesting observation is that predictions made by Tangram, gimVI, SpaGE and stPlus methods appear to be closer to scRNA-seq data than to real ST data. It indicates that batch noises from scRNA-seq are kept in the predicted ST data. In the case of Dataset3_ExSeq shown in Figure 2(B), with only 1154 ST cells compared to 14 249 scRNA-seq cells, where the scRNA-seq cell population is more abundant, stDiff consistently and accurately predicts ST data, while predictions from other methods are significantly distant from real ST data. In comparison, stDiff demonstrates a more accurate alignment between predicted results and real data.

The imputation strategy of stDiff differs from other methods. stDiff learns mutual relationships between gene expression abundance from scRNA-seq data, effectively functioning as a predictive model. This function is then used to enhance the gene expression in ST data with the input of the real ST data. Consequently, the predicted data aligns more easily with real data in a batch space. In contrast, other methods calculate the similarity between scRNA-seq cells and ST cells based on shared gene expression levels. They employ one of the following imputation approaches: averaging the top K most similar scRNA-seq cells, reconstructing ST data using a decoder trained on scRNA-seq data, or sampling from the scRNA-seq distribution using batch-effect-removed ST data. In summary, these methods map ST data to the batch space of scRNA-seq data and enhance ST data based on the scRNA-seq data space, posing a challenge for the predicted data to align well with the correct batch space of the ST data since usually ST data resides in different batch space from scRNA-seq data.

## stDiff exhibits the most significant improvement in identification of cell population

In this evaluation, we utilized the ST data set with known cell type labels, specifically Dataset1_MERFISH in Table 1. Each method was employed to enhance ST data to the whole-genome level. The imputed results encompass both the gene expression levels measured in the authentic ST data and the predicted expression levels for other genes by each method. Subsequently, Leiden clustering [{{cite key="ref32" doi="10.1038/s41598-019-41695-z" pmid="30914743" label="32." text="32."}}] was applied to the imputed ST data at the whole-genome level. The known cell types served as the ground truth for clustering, and four clustering metrics (AMI, ARI, Homogeneity, NMI) were employed to evaluate the predictive performance of each method. The clustering results obtained from the authentic ST data were used as the baseline for comparison.

As presented in Table 2, Tangram, gimVI, uniPort and SpatialScope do not exhibit superiority in imputed results when compared to the authentic ST data. In contrast, SpaGE, stPlus and stDiff show improvements in clustering metrics, with stDiff achieving the most favorable outcome. This suggests that stDiff stands out as the top-performing method, enhancing the capability to discover cell populations.

## stDiff’s imputed results best preserve the topological structure among cells

For most ST datasets lacking cell type annotations, we conducted an evaluation of the similarity in topological structure among cells between authentic and imputed datasets using a 5-fold cross-validation approach. Employing the Leiden clustering method and four clustering metrics (AMI, ARI, Homogeneity, NMI), with authentic ST data clustering results as the ground truth, this evaluation aimed to quantify the consistency between predicted and authentic data in terms of clustering outcomes, providing insights into the similarity in topological structure among cells.

For each experimental platform of the ST data, we individually selected representative datasets, and the outcomes are illustrated in Figure 3. Numeric results for all 15 datasets without cell type labels can be referenced in Supplementary Table 1.

As shown in Figure 3, stDiff consistently outperforms other methods across the four clustering metrics, exhibiting the highest similarity to authentic ST data in terms of topological structure among cells. It demonstrates that stDiff’s imputed results are most conducive to discovering cell populations. In contrast, Tangram shows the poorest clustering results, while gimVI, SpaGE, stPlus, uniPort and SpatialScope demonstrate unstable performance across different datasets. Notably, stDiff’s clustering metrics often significantly surpasses other methods’ (Supplementary Table 1), highlighting stDiff’s superiority in preserving the similarity relationships among cells within authentic ST data.

## From gene perspective, stDiff’s imputed data demonstrates competitive similarity to authentic data

The preceding experimental results focused on assessing prediction outcomes from the cellular perspective. In this section, we evaluated imputed results from the gene standpoint using four metrics (SPCC, SSIM, RMSE, JS) after 5-fold cross-validation. Partial results are depicted in Figure 4, with complete dataset results available in Supplementary Table 2.

Across the four datasets in Figure 4, stDiff’s imputed data exhibits the highest similarity to authentic data. However, overall, the correlation coefficients between imputed and authentic data are relatively low, indicating room for improvement in all methods.

## stDiff accurately reconstructs gene expression abundance with clear spatial patterns

In addition to quantitative assessments of gene expression similarity between authentic and predicted ST data, we visually showcased the concordance in spatial patterns in Figure 5.

Four genes with clear spatial patterns were chosen from Dataset8_FISH embryo tissue for this illustration. The *Sna* gene, expressed in the lower-half region with a horizontal spatial pattern, is accurately predicted by stDiff, SpaGE, stPlus and uniPort. These methods precisely capture the lower-half region, and, notably, stDiff provides more accurate predictions on the left and right sides. In contrast, predictions from Tangram, gimVI appear somewhat messy between regions of high and low expression, and SpatialScope narrows down the highly expressed regions.

For the gene *Trn* with a vertical pattern, stDiff predictions exhibit clear vertical boundaries, accurately recovering each vertical contour. In contrast, predictions from other methods show less distinct spatial contours. stPlus, SpaGE and uniPort tend to favor higher expression abundance across the entire space, while predictions from Tangram, gimVI and SpatialScope lean towards an overall lower expression.

For the complex spatial pattern of the *Tkv* gene, stDiff predictions best match this intricate pattern. Moreover, only stDiff clearly recovers the high-expression area in the upper-left corner.

The *Antp* gene expression, concentrated in a narrow central region, sees stDiff’s predictions closely resembling the real scenario, while other methods except SpatialScope significantly expand the spatial expression range of this gene. The spatial boundary of SpatialScope’s predictions is not as clear as the real pattern, and for all these four genes, SpatialScope seems to underestimate the expression abundance of the marker gene.

## stDiff demonstrates superior overall performance across multiple datasets.

Our evaluation spanned 15 datasets, utilizing four clustering metrics and four similarity evaluation metrics. Each method displayed varying performance across datasets. To provide a comprehensive evaluation, we employed the AS index, as shown in Figure 6.

Cluster results reflect the consistency between the predicted and authentic data in terms of cellular topological relationships. Figure 6(A) illustrates that stDiff achieves the best clustering results, far exceeding other methods. stDiff’s median value on the AS composite index surpasses the upper quartile values of other methods. gimVI, SpaGE and stPlus are in the second tier, with stPlus exhibiting relatively more stable performance. Surprisingly, Tangram’s clustering results lag far behind other methods, consistently ranking at the bottom in most cases.

Figure 6(B) demonstrates the similarity between predicted and authentic results at the gene level. Overall, Tangram performs the best, and stDiff, gimVI and SpaGE achieve the second position on the AS median value and shows good stability. In contrast, Tangram and SpatialScope demonstrate less stability across different datasets in terms of gene similarity.

It is important to note that this evaluation calculates the similarity between authentic and imputed data for each gene across all cells. Due to the high dimensionality caused by a large number of cells, metrics like SPCC face challenges in accurately reflecting the real similarity between imputed and authentic data.

Finally, the combined results from both cell clustering and gene similarity across 15 datasets are shown in Figure 6(C). stDiff stands out as the best-performing method, displaying the most stable outcomes. Overall, stDiff significantly outperforms other methods in maintaining cellular topological similarity and ranks in second place in gene similarity. Tangram excels in gene similarity, though all methods struggle to predict gene similarity accurately. However, Tangram’s predictions at the cell level fall far behind other methods, suggesting potential loss of original cellular similarity and limited applicability for cell population discovery. gimVI, SpaGE and stPlus perform relatively similarly. On closer inspection, stPlus shows slightly better performance in cell clustering and slightly worse performance in gene similarity, while gimVI and SpaGE exhibit better gene similarity but less stable cell clustering performance.

## Time cost

To investigate the time complexity of the methods in the experimental comparison, we have selected Dataset2_osmFISH as an example and documented the time cost for each method, as presented in Table 3. Our time cost experiment is conducted on an Ubuntu server with an AMD Ryzen 9 5950X 16-Core Processor, NVIDIA GeForce RTX 3090 GPU and 125GB of memory.

From Table 3, it is evident that stDiff’s time cost is in a moderate position among all methods, with SpaGE being the fastest.

## Model details of stDiff

The backbone of stDiff utilizes DiT [{{cite key="ref15" label="15." text="15."}}], consisting mainly of three components: AdaLN-zero, multi-head self-attention mechanism and multi-layer perceptron (MLP). In AdaLN-zero, the guidance condition is projected to 6 times the feature dimension through the SiLU activation function and a linear layer. Subsequently, it is split into six parameters used for combining the guidance condition and input. The multi-head self-attention mechanism allows the module to focus on information from different positions in the input sequence, with num_heads’ in Table 4 meaning the number of attention heads. The MLP employs the GELU activation function to nonlinearly transform the input, enhancing the module’s ability to model complex patterns.

The hyperparameters of stDiff are listed in Table 4, applicable to all datasets used in this study.

Since stDiff is a diffusion model, we investigated the impact of diffusion steps by varying the values of sample_timestep and train_step. The performances of stDiff are depicted in Supplementary Figure 1 and 2. Overall, stDiff exhibits robustness, although optimal hyperparameter settings may slightly differ for tasks such as cell population discovery and gene similarity across cells.

## DISCUSSION

In this paper, we introduced stDiff, a novel method for imputing ST data. Methodologically, stDiff differs from existing approaches. While existing methods enhance ST cells based on the similarity between ST cells and reference scRNA-seq cells, stDiff takes a distinct approach by considering the gene expression profile as the determinant of cell populations. It enhances ST data by leveraging the correlations between gene expression abundances within a cell.

StDiff is a conditional diffusion model, where the processes of adding noise and denoising learn the relationships between gene expression abundances from scRNA-seq data. During the inference stage, the original ST data are conditionally introduced into the denoising process, facilitating the imputation of ST data. Currently, the application of diffusion models in genomics and transcriptomics data is underexplored. This paper provides valuable exploration in this field.

We conducted a comprehensive evaluation of stDiff across 16 datasets, employing multiple clustering and similarity metrics. The stDiff algorithm exhibits superior performance in preserving topological structures among cells and demonstrates competitiveness in similarity between predicted data and authentic data at the gene level, highlighting its potential for cell population discovery. Moreover, stDiff’s predictions closely match the authentic ST data in batch space, indicating that stDiff facilitates the integrated analysis of both measured and predicted segments of ST data. These findings contribute to the advancement of ST analysis and data imputation methodologies.

In the future, we could explore the possibility of integrating both methodologies, simultaneously considering the relationships between gene expression levels and the similarity between ST cells and scRNA-seq cells. This approach has the potential to significantly improve the performance of ST data imputation, potentially opening new avenues for advancements in this field.

It should be noted that when the ST data lacks marker signals, indicating that the measured gene expressions are unable to discern a cell’s identity, the effectiveness of current imputation methods, including stDiff, might be compromised. This limitation arises from the inadequacy of measured ST data to identify clear cell-type neighbors in scRNA-seq cells and to determine the underlying whole transcriptome pattern necessary for guiding the imputation process.

## Supplementary Material

Supplementary_Figure_1_bbae171Supplementary_Figure_2_bbae171Supplementary_Table_1_bbae171Supplementary_Table_2_bbae171

## ACKNOWLEDGEMENTS

The authors thank the anonymous reviewers for their valuable suggestions.

## Author Biographies

**Li Kongming** is currently a master candidate at the School of Computer Science and Technology, Fudan University, China. His interests are machine learning and bioinformatics.

**Li Jiahao** is currently pursuing a master’s degree at the School of Computer Science and Technology, Fudan University. His research focuses on bioinformatics, deep learning and artificial intelligent generated content.

**Tao Yuhao** is currently a PhD candidate at the School of Computer Science and Technology, Fudan University, China. His research interests include deep learning, bioinformatics and computational biology.

**Wang Fei** is an associate Professor of Fudan University. Her research intertests include biological data analysis, systems biology and artificial intelligence.

## Contributor Information

Kongming Li, 
Shanghai Key Lab of Intelligent Information Processing, Handan Street, 200433 Shanghai, China; 
School of Computer Science and Technology, Fudan University, Handan Street, 200433 Shanghai, China.

Jiahao Li, 
Shanghai Key Lab of Intelligent Information Processing, Handan Street, 200433 Shanghai, China; 
School of Computer Science and Technology, Fudan University, Handan Street, 200433 Shanghai, China.

Yuhao Tao, 
Shanghai Key Lab of Intelligent Information Processing, Handan Street, 200433 Shanghai, China; 
School of Computer Science and Technology, Fudan University, Handan Street, 200433 Shanghai, China.

Fei Wang, 
Shanghai Key Lab of Intelligent Information Processing, Handan Street, 200433 Shanghai, China; 
School of Computer Science and Technology, Fudan University, Handan Street, 200433 Shanghai, China.

## FUNDING

This work is supported in part by funds from the National Natural Science Foundation of China (NSFC 61472086).

## CODE AVAILABILITY

The implementation of stDiff is accessible through the GitHub repository at https://github.com/fdu-wangfeilab/stDiff.

## References

Moffitt JR, Bambah-Mukku D, Eichhorn SW, et al.. 
Molecular, spatial, and functional single-cell profiling of the hypothalamic preoptic region. Science 2018;362.2.Codeluppi S, Borm LE, Zeisel A, et al.. 
Spatial organization of the somatosensory cortex revealed by osmFISH. Nat Methods 2018;15(11):932–5.3.Eng C-HL, Lawson M, Zhu Q, et al.. 
Transcriptome-scale super-resolved imaging in tissues by RNA seqFISH+. Nature 2019;568(7751):235–9.4.Rodriques SG, Stickels RR, Goeva A, et al.. 
Slide-seq: a scalable technology for measuring genome-wide expression at high spatial resolution. Science 2019;363(6434):1463–7.5.Ståhl PL, Salmén F, Vickovic S, et al.. 
Visualization and analysis of gene expression in tissue sections by spatial transcriptomics. Science 2016;353(6294):78–82.6.Biancalani T, Scalia G, Buffoni L, et al.. 
Deep learning and alignment of spatially resolved single-cell transcriptomes with tangram. Nat Methods 2021;18(11):1352–62.7.ICML Workshop on Computational Biology8.Shengquan C, Boheng Z, Xiaoyang C, et al.. 
Stplus: a reference-based method for the accurate enhancement of spatial transcriptomics. Bioinformatics 2021;37(Supplement_1):i299–307.9.Abdelaal T, Mourragui S, Mahfouz A, Reinders MJT. SpaGE: spatial gene enhancement using scRNA-seq. Nucleic Acids Res 2020;48(18):e107–7.10.Cao K, Gong Q, Hong Y, Wan L. A unified computational framework for single-cell data integration with optimal transport. Nat Commun 2022;13(1):7419.11.Wan X, Xiao J, Tam SST, et al.. 
Integrating spatial and single-cell transcriptomics data using deep generative models with spatialscope. Nat Commun 2023;14.12.Ho J, Jain A, Abbeel P. Denoising diffusion probabilistic models. Adv Neural Inf Process Syst 2020;33:6840–51.13.3414.arXiv preprint arXiv:2205.1501915.Peebles W, Xie S. Scalable diffusion models with transformers. Proceedings of the IEEE/CVF International Conference on Computer Vision 2023;4195–205.16.Zhang M, Eichhorn SW, Zingg B, et al.. 
Spatially resolved cell atlas of the mouse primary motor cortex by merfish. Nature 2021;598(7879):137–43.17.Tasic B, Yao Z, Graybuck LT, et al.. 
Shared and distinct transcriptomic cell types across neocortical areas. Nature 2018;563(7729):72–8.18.Alon S, Goodwin DR, Sinha A, et al.. 
Expansion sequencing: spatially precise in situ transcriptomics in intact biological systems. Science 2021;371(6528):eaax2656.19.Xia C, Fan J, Emanuel G, et al.. 
Spatial transcriptome profiling by merfish reveals subcellular RNA compartmentalization and cell cycle-dependent gene expression. Proc Natl Acad Sci 2019;116(39):19490–9.20.Zhou Y, Yang D, Yang Q, et al.. 
Single-cell rna landscape of intratumoral heterogeneity and immunosuppressive microenvironment in advanced osteosarcoma. Nat Commun 2020;11(1):6322.21.Li B, Zhang W, Guo C, et al.. 
Benchmarking spatial and single-cell transcriptomics integration methods for transcript distribution prediction and cell type deconvolution. Nat Methods 2022;19(6):662–70.22.Karaiskos N, Wahle P, Alles J, et al.. 
The drosophila embryo at single-cell transcriptome resolution. Science 2017;358(6360):194–9.23.Chen X, Sun Y-C, Church GM, et al.. 
Efficient in situ barcode sequencing using padlock probe-based BaristaSeq. Nucleic Acids Res 2018;46(4):e22–2.24.Takei Y, Yun J, Zheng S, et al.. 
Integrated spatial genomics reveals global architecture of single nuclei. Nature 2021;590(7845):344–50.25.Han X, Wang R, Zhou Y, et al.. 
Mapping the mouse cell atlas by Microwell-Seq. Cell 2018;172(5):1091–1107.e17.26.Lohoff T, Ghazanfar S, Missarova A, et al.. 
Integration of spatial and single-cell transcriptomic data elucidates mouse organogenesis. Nat Biotechnol 2022;40(1):74–85.27.Brann DH, Tsukahara T, Weinreb C, et al.. 
Non-neuronal expression of SARS-CoV-2 entry genes in the olfactory system suggests mechanisms underlying Covid-19-associated anosmia. Sci Adv 2020;6(31):eabc5801.28.Wang X, Allen WE, Wright MA, et al.. 
Three-dimensional intact-tissue sequencing of single-cell transcriptional states. Science 2018;361.29.Joglekar A, Prjibelski A, Mahfouz A, et al.. 
A spatially resolved brain region-and cell type-specific isoform atlas of the postnatal mouse brain. Nat Commun 2021;12.30.Hodge RD, Bakken TE, Miller JA, et al.. 
Conserved cell types with divergent features in human versus mouse cortex. Nature 2019;573(7772):61–8.31.Romano S, Vinh NX, Bailey J, Verspoor K. Adjusting for chance clustering comparison measures. J Mach Learn Res 2016;17(1):4635–66.32.Traag VA, Waltman L, van Eck NJ. From louvain to Leiden: guaranteeing well-connected communities. Sci Rep 2019;9(1):5233.

## Associated Data

## Supplementary Materials

Supplementary_Figure_1_bbae171Supplementary_Figure_2_bbae171Supplementary_Table_1_bbae171Supplementary_Table_2_bbae171

## Bibliography

- {{cite key="ref1" doi="10.1126/science.aau5324" pmid="30385464" label="1." text="1."}}  (2018). Moffitt JR, Bambah-Mukku D, Eichhorn SW, et al.. 
Molecular, spatial, and functional single-cell profiling of the hypothalamic preoptic region. Science 2018;362.
- {{cite key="ref2" doi="10.1038/s41592-018-0175-z" pmid="30377364" label="2." text="2."}}  (2018). Codeluppi S, Borm LE, Zeisel A, et al.. 
Spatial organization of the somatosensory cortex revealed by osmFISH. Nat Methods 2018;15(11):932–5.
- {{cite key="ref3" doi="10.1038/s41586-019-1049-y" pmid="30911168" label="3." text="3."}}  (2019). Eng C-HL, Lawson M, Zhu Q, et al.. 
Transcriptome-scale super-resolved imaging in tissues by RNA seqFISH+. Nature 2019;568(7751):235–9.
- {{cite key="ref4" doi="10.1126/science.aaw1219" pmid="30923225" label="4." text="4."}}  (2019). Rodriques SG, Stickels RR, Goeva A, et al.. 
Slide-seq: a scalable technology for measuring genome-wide expression at high spatial resolution. Science 2019;363(6434):1463–7.
- {{cite key="ref5" doi="10.1126/science.aaf2403" pmid="27365449" label="5." text="5."}}  (2016). Ståhl PL, Salmén F, Vickovic S, et al.. 
Visualization and analysis of gene expression in tissue sections by spatial transcriptomics. Science 2016;353(6294):78–82.
- {{cite key="ref6" doi="10.1038/s41592-021-01264-7" pmid="34711971" label="6." text="6."}}  (2021). Biancalani T, Scalia G, Buffoni L, et al.. 
Deep learning and alignment of spatially resolved single-cell transcriptomes with tangram. Nat Methods 2021;18(11):1352–62.
- {{cite key="ref7" label="7." text="7."}}  (2019). Lopez R, Nazaret A, Langevin M, et al.. 
A joint model of unpaired data from scRNA-seq and spatial transcriptomics for imputing missing gene expression measurements. ICML Workshop on Computational Biology, 2019.
- {{cite key="ref8" doi="10.1093/bioinformatics/btab298" pmid="34252941" label="8." text="8."}}  (2021). Shengquan C, Boheng Z, Xiaoyang C, et al.. 
Stplus: a reference-based method for the accurate enhancement of spatial transcriptomics. Bioinformatics 2021;37(Supplement_1):i299–307.
- {{cite key="ref9" doi="10.1093/nar/gkaa740" pmid="32955565" label="9." text="9."}}  (2020). Abdelaal T, Mourragui S, Mahfouz A, Reinders MJT. SpaGE: spatial gene enhancement using scRNA-seq. Nucleic Acids Res 2020;48(18):e107–7.
- {{cite key="ref10" doi="10.1038/s41467-022-35094-8" pmid="36456571" label="10." text="10."}}  (2022). Cao K, Gong Q, Hong Y, Wan L. A unified computational framework for single-cell data integration with optimal transport. Nat Commun 2022;13(1):7419.
- {{cite key="ref11" doi="10.1038/s41467-023-43629-w" pmid="38030617" label="11." text="11."}}  (2023). Wan X, Xiao J, Tam SST, et al.. 
Integrating spatial and single-cell transcriptomics data using deep generative models with spatialscope. Nat Commun 2023;14.
- {{cite key="ref12" label="12." text="12."}}  (2020). Ho J, Jain A, Abbeel P. Denoising diffusion probabilistic models. Adv Neural Inf Process Syst 2020;33:6840–51.
- {{cite key="ref13" label="13." text="13."}}  (2021). Dhariwal P, Nichol A. Diffusion models beat GANs on image synthesis. Advances in Neural Information Processing Systems 2021;34:8780–94.
- {{cite key="ref14" label="14." text="14."}}  (2022). Anand N, Achim T. Protein structure and sequence generation with equivariant denoising diffusion probabilistic models. arXiv preprint arXiv:2205.15019. 2022.
- {{cite key="ref15" label="15." text="15."}}  (2023). Peebles W, Xie S. Scalable diffusion models with transformers. Proceedings of the IEEE/CVF International Conference on Computer Vision 2023;4195–205.
- {{cite key="ref16" doi="10.1038/s41586-021-03705-x" pmid="34616063" label="16." text="16."}}  (2021). Zhang M, Eichhorn SW, Zingg B, et al.. 
Spatially resolved cell atlas of the mouse primary motor cortex by merfish. Nature 2021;598(7879):137–43.
- {{cite key="ref17" doi="10.1038/s41586-018-0654-5" pmid="30382198" label="17." text="17."}}  (2018). Tasic B, Yao Z, Graybuck LT, et al.. 
Shared and distinct transcriptomic cell types across neocortical areas. Nature 2018;563(7729):72–8.
- {{cite key="ref18" doi="10.1126/science.aax2656" pmid="33509999" label="18." text="18."}}  (2021). Alon S, Goodwin DR, Sinha A, et al.. 
Expansion sequencing: spatially precise in situ transcriptomics in intact biological systems. Science 2021;371(6528):eaax2656.
- {{cite key="ref19" doi="10.1073/pnas.1912459116" pmid="31501331" label="19." text="19."}}  (2019). Xia C, Fan J, Emanuel G, et al.. 
Spatial transcriptome profiling by merfish reveals subcellular RNA compartmentalization and cell cycle-dependent gene expression. Proc Natl Acad Sci 2019;116(39):19490–9.
- {{cite key="ref20" doi="10.1038/s41467-020-20059-6" pmid="33303760" label="20." text="20."}}  (2020). Zhou Y, Yang D, Yang Q, et al.. 
Single-cell rna landscape of intratumoral heterogeneity and immunosuppressive microenvironment in advanced osteosarcoma. Nat Commun 2020;11(1):6322.
- {{cite key="ref21" doi="10.1038/s41592-022-01480-9" pmid="35577954" label="21." text="21."}}  (2022). Li B, Zhang W, Guo C, et al.. 
Benchmarking spatial and single-cell transcriptomics integration methods for transcript distribution prediction and cell type deconvolution. Nat Methods 2022;19(6):662–70.
- {{cite key="ref22" doi="10.1126/science.aan3235" pmid="28860209" label="22." text="22."}}  (2017). Karaiskos N, Wahle P, Alles J, et al.. 
The drosophila embryo at single-cell transcriptome resolution. Science 2017;358(6360):194–9.
- {{cite key="ref23" doi="10.1093/nar/gkx1206" pmid="29190363" label="23." text="23."}}  (2018). Chen X, Sun Y-C, Church GM, et al.. 
Efficient in situ barcode sequencing using padlock probe-based BaristaSeq. Nucleic Acids Res 2018;46(4):e22–2.
- {{cite key="ref24" doi="10.1038/s41586-020-03126-2" pmid="33505024" label="24." text="24."}}  (2021). Takei Y, Yun J, Zheng S, et al.. 
Integrated spatial genomics reveals global architecture of single nuclei. Nature 2021;590(7845):344–50.
- {{cite key="ref25" doi="10.1016/j.cell.2018.02.001" pmid="29474909" label="25." text="25."}}  (2018). Han X, Wang R, Zhou Y, et al.. 
Mapping the mouse cell atlas by Microwell-Seq. Cell 2018;172(5):1091–1107.e17.
- {{cite key="ref26" doi="10.1038/s41587-021-01006-2" pmid="34489600" label="26." text="26."}}  (2022). Lohoff T, Ghazanfar S, Missarova A, et al.. 
Integration of spatial and single-cell transcriptomic data elucidates mouse organogenesis. Nat Biotechnol 2022;40(1):74–85.
- {{cite key="ref27" doi="10.1126/sciadv.abc5801" pmid="32937591" label="27." text="27."}}  (2020). Brann DH, Tsukahara T, Weinreb C, et al.. 
Non-neuronal expression of SARS-CoV-2 entry genes in the olfactory system suggests mechanisms underlying Covid-19-associated anosmia. Sci Adv 2020;6(31):eabc5801.
- {{cite key="ref28" doi="10.1126/science.aat5691" pmid="29930089" label="28." text="28."}}  (2018). Wang X, Allen WE, Wright MA, et al.. 
Three-dimensional intact-tissue sequencing of single-cell transcriptional states. Science 2018;361.
- {{cite key="ref29" doi="10.1038/s41467-020-20343-5" pmid="33469025" label="29." text="29."}}  (2021). Joglekar A, Prjibelski A, Mahfouz A, et al.. 
A spatially resolved brain region-and cell type-specific isoform atlas of the postnatal mouse brain. Nat Commun 2021;12.
- {{cite key="ref30" doi="10.1038/s41586-019-1506-7" pmid="31435019" label="30." text="30."}}  (2019). Hodge RD, Bakken TE, Miller JA, et al.. 
Conserved cell types with divergent features in human versus mouse cortex. Nature 2019;573(7772):61–8.
- {{cite key="ref31" label="31." text="31."}}  (2016). Romano S, Vinh NX, Bailey J, Verspoor K. Adjusting for chance clustering comparison measures. J Mach Learn Res 2016;17(1):4635–66.
- {{cite key="ref32" doi="10.1038/s41598-019-41695-z" pmid="30914743" label="32." text="32."}}  (2019). Traag VA, Waltman L, van Eck NJ. From louvain to Leiden: guaranteeing well-connected communities. Sci Rep 2019;9(1):5233.
