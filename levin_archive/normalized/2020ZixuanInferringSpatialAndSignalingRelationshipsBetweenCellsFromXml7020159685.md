---
title: "Inferring spatial and signaling relationships between cells from single cell transcriptomic data"
year: "2020"
doi: "10.1038/s41467-020-15968-5"
source_format: "xml"
source_path: "levin_archive/papers/2020ZixuanInferringSpatialAndSignalingRelationshipsBetweenCellsFrom.xml"
quality: "ok"
quality_reasons: ""
---

# Inferring spatial and signaling relationships between cells from single cell transcriptomic data

## Abstract

Single-cell RNA sequencing (scRNA-seq) provides details for individual cells; however, crucial spatial information is often lost. We present SpaOTsc, a method relying on structured optimal transport to recover spatial properties of scRNA-seq data by utilizing spatial measurements of a relatively small number of genes. A spatial metric for individual cells in scRNA-seq data is first established based on a map connecting it with the spatial measurements. The cell–cell communications are then obtained by “optimally transporting” signal senders to target signal receivers in space. Using partial information decomposition, we next compute the intercellular gene–gene information flow to estimate the spatial regulations between genes across cells. Four datasets are employed for cross-validation of spatial gene expression prediction and comparison to known cell–cell communications. SpaOTsc has broader applications, both in integrating non-spatial single-cell measurements with spatial data, and directly in spatial single-cell transcriptomics data to reconstruct spatial cellular dynamics in tissues.

## Introduction

Single-cell transcriptomics methods enable analyses of gene expression heterogeneities in individual cells to study cell fate decisions{{cite key="CR1" doi="10.1038/nprot.2017.149" pmid="29494575" label="1." text="Svensson et al., 2018"}}. Dissociation of tissues into single cells allows high-throughput genomics measurements, but spatial information of cells is often lost. While single-cell transcriptomics has mainly been used to delineate cell subpopulations and their lineage relationships, recently computational tools have also been developed to infer cell–cell communications from scRNA-seq data{{cite key="CR2" doi="10.1007/s10565-019-09470-y" pmid="30815784" label="2." text="Song et al., 2019"}},{{cite key="CR3" doi="10.1038/ncomms8866" pmid="26198319" label="3." text="Ramilowski, 2015"}}.

For example, by comparing the average enrichment of genes involved in different cell subpopulations, one might describe the signaling activities of each subpopulation{{cite key="CR4" doi="10.1016/j.cels.2016.08.010" pmid="27641957" label="4." text="Joost, 2016"}}. A probability model that correlates ligand and receptor (and the downstream genes) expression levels in different cells allows the inference of communications between individual cells{{cite key="CR5" doi="10.1093/nar/gkz204" pmid="30923815" label="5." text="Wang et al., 2019"}}. At the level of cell populations, a similar approach based on known ligand–receptor pairs was used to derive communications between cell types{{cite key="CR6" doi="10.1016/j.celrep.2017.12.072" pmid="29346760" label="6." text="Skelly, 2018"}}, which can be further refined using prior knowledge of cell types{{cite key="CR7" doi="10.1016/j.celrep.2018.10.047" pmid="30404002" label="7." text="Kumar, 2018"}}. Using cell type-specific enrichment of genes in known gene regulatory networks, one can also infer communication among cell clusters{{cite key="CR8" doi="10.1016/j.celrep.2019.01.063" pmid="30759402" label="8." text="Tyler, 2019"}}.

Despite rich details on genes contributing to cell–cell communication in scRNA-seq data, the lack of spatial information in such datasets restricts its usefulness for studying cell–cell communication in tissues with spatial structure. On the other hand, measuring gene expression in intact tissues provides spatial resolutions but the genes examined need to be selected in advance. Is it possible to better infer communications between cells located in different positions in the intact tissues using single-cell transcriptomics data with the aid of additional spatial measurements?

Several methods have been developed to pair scRNA-seq data with spatial information using spatial imaging data (e.g., in situ hybridization). For example, spatial information was obtained at cell cluster levels by identifying spatial domains with coherent gene expressions in spatial imaging data combined with scRNA-seq data{{cite key="CR9" doi="10.1038/nbt.4260" pmid="30371680" label="9." text="Zhu et al., 2018"}}. At an individual cell level, similarity measurements based on correlation coefficients{{cite key="CR10" doi="10.1126/science.aan3235" pmid="28860209" label="10." text="Karaiskos, 2017"}},{{cite key="CR11" doi="10.1038/s41592-019-0492-x" pmid="31363221" label="11." text="Bageritz, 2019"}} or correspondence scores{{cite key="CR12" doi="10.1038/nbt.3209" pmid="25867922" label="12." text="Achim, 2015"}} between commonly examined genes in both spatial imaging data and scRNA-seq data were used to reconstruct spatial gene expression or map cells in scRNA-seq data to their potential spatial origins. Posterior probability estimates were carried out on spatial data described by a mixture model{{cite key="CR13" doi="10.1038/nbt.3192" pmid="25867923" label="13." text="Satija et al., 2015"}} or simplified to one-dimensional bins{{cite key="CR14" doi="10.1038/nature21065" pmid="28166538" label="14." text="Halpern, 2017"}} to assign spatial origins to individual cells. Other general methods designed for the integration of multi-omics data can also be applied to integrate these two data types. Canonical correlation analysis was used to connect cells in scRNA-seq data to locations in spatial data{{cite key="CR15" doi="10.1038/nbt.4096" pmid="29608179" label="15." text="Butler et al., 2018"}}, facilitating the subsequent identification of anchors across the datasets for integration{{cite key="CR16" doi="10.1016/j.cell.2019.05.031" pmid="31178118" label="16." text="Stuart, 2019"}}. Non-negative matrix factorization can also be used to construct common low-dimensional spaces of multiple datasets{{cite key="CR17" doi="10.1016/j.cell.2019.05.006" pmid="31178122" label="17." text="Welch, 2019"}}. These methods connecting scRNA-seq data and spatial data are especially valuable for analyzing spatial patterns of different genes or cell types in embryos{{cite key="CR10" doi="10.1126/science.aan3235" pmid="28860209" label="10." text="Karaiskos, 2017"}},{{cite key="CR13" doi="10.1038/nbt.3192" pmid="25867923" label="13." text="Satija et al., 2015"}} and organisms with robust patterns{{cite key="CR9" doi="10.1038/nbt.4260" pmid="30371680" label="9." text="Zhu et al., 2018"}},{{cite key="CR12" doi="10.1038/nbt.3209" pmid="25867922" label="12." text="Achim, 2015"}},{{cite key="CR14" doi="10.1038/nature21065" pmid="28166538" label="14." text="Halpern, 2017"}}.

These existing approaches focus on reconstructing spatial gene expression or estimating the spatial origins of cells in scRNA-seq data. The heterogeneity in single-cell measurements might be averaged out when determining the spatial gene expression patterns since multiple cells can be mapped to a single position. There also might be multiple highly possible spatial origins for an individual cell in scRNA-seq data. This makes existing approaches difficult to incorporate with cell–cell communications. Here we utilize the optimal transport method{{cite key="CR18" label="18." text="18."}} to equip cells in scRNA-seq data with a spatial distance with single-cell resolutions by connecting with another dataset on spatial measurements of a small number of genes. Optimal transport allows natural coupling of distributions (pairing of datasets) and characterization of distances between multiple distributions (the difference between datasets or data samples represented as distributions){{cite key="CR18" label="18." text="18."}}. Recent advancements in optimal transport method development, including efficient algorithms{{cite key="CR19" label="19." text="19."}}, accessible library{{cite key="CR20" doi="10.1109/TPAMI.2016.2615921" pmid="27723579" label="20." text="20."}}, and flexible formulations{{cite key="CR21" doi="10.1090/mcom/3303" label="21." text="Chizat et al., 2018"}},{{cite key="CR22" label="22." text="22."}}, enable its broader application{{cite key="CR23" label="23." text="23."}}–{{cite key="CR25" doi="10.1088/0266-5611/32/11/115008" label="25." text="Métivier et al., 2016"}}, such as inference of developmental trajectories{{cite key="CR26" doi="10.1016/j.cell.2019.02.026" pmid="30849376" label="26." text="Schiebinger, 2019"}} and handling batch effects{{cite key="CR27" label="27." text="27."}} in scRNA-seq data.

To connect individual cells and the spatial positions in two different measurements, we first develop a map between the two datasets by spatially optimal transporting the single cells (SpaOTsc) to spatial imaging datasets. The cell–cell distance calculated from the SpaOTsc map yields a spatial metric for scRNA-seq data. We then use this metric to establish an optimal transport plan from a probability distribution of “sender cells” to “receiver cells.” Such sender cell distributions can be characterized by the expression levels of communication genes (e.g., ligands) while the receiver cells can be distinguished by the paired genes (e.g., receptors and ligand–receptor downstream genes). Our approach mimics the corresponding physical processes of ligand release by signal senders and consumption by potential receivers. After obtaining an initial cell–cell communication network, we then use a machine learning model based on ensemble of trees to estimate the spatial range of signaling for spatial cell–cell communications. While cells may communicate with each other directly through ligand–receptor interactions, a gene in one cell may affect another gene in other cells indirectly. To explore influences among genes across different cells, which may not be directly interacting in cell–cell communications, we then use partial information decomposition{{cite key="CR28" label="28." text="28."}},{{cite key="CR29" doi="10.1016/j.cels.2017.08.014" pmid="28957658" label="29." text="Chan et al., 2017"}} to quantify the unique information provided by one gene to another gene across different cells. For a given pair of genes and a prescribed spatial distance, we quantify how likely they are interacting across different cells through space, referred to as intercellular gene–gene regulatory information flows.

We first test SpaOTsc through cross-validation of spatial gene expression predictions as well as spatial mapping of single cells with known origins in four pairs of single-cell RNA-seq and spatial gene expression measurements. We then infer cell–cell communications and intercellular gene–gene regulatory information flows for three systems.

## Results

## Overview of SpaOTsc method

SpaOTsc method consists of two major components: (a) constructing a spatial metric for cells in scRNA-seq data and (b) reconstructing cell–cell communication networks and identifying intercellular regulatory relationships between genes (Fig. 1). A spatial metric for the cells in scRNA-seq data is first constructed using a mapping to spatial data. Using this spatial metric, we generate spatial visualization and clustering of cells and genes for scRNA-seq data. Cell–cell communication networks are then reconstructed for particular signalings. Finally, by feeding the spatial metric and scRNA-seq data to machine learning models and partial information decomposition, we infer the spatial ranges of particular signalings and quantify intercellular gene–gene regulatory information flows between genes. See more details in Methods and Supplementary Methods.Fig. 1Overview of SpaOTsc.**a** The unbalanced transport relaxes the mass conservation constraint (e.g. lines between circles), and the structured transport utilizes additional information (e.g. dotted links) to refine the mapping (e.g. blue hexagon). **b** Cell–cell distance is inferred by computing optimal transport distance of the spatial probability distributions of cells (rows of **γ** in **a**). **c** Calculated cell–cell distance, along with partial information decomposition and random forest models, is used to infer spatial distance of signaling and then construct space-constrained cell–cell communications and identify potential intercellular regulation between genes.

To construct a spatial metric for scRNA-seq data, we integrate it with the spatial data using optimal transport{{cite key="CR21" doi="10.1090/mcom/3303" label="21." text="Chizat et al., 2018"}} (SpaOTsc). We treat the two datasets as two distributions and generate a transport cost based on the expression profile dissimilarity of shared genes across the two datasets. The dissimilarity measurements within each dataset are used to refine the mapping between these two distributions through the structured optimal transport{{cite key="CR22" label="22." text="22."}}. The resulting optimal mapping depicts the probability distributions of individual cells over space.

Specifically, given the spatial data (*m* positions) and the scRNA-seq data (*n* cells), we generate three dissimilarity/distance matrices: \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathbf{M}} \in {\Bbb R}^{n \times m}M∈Rn×m measuring gene expression dissimilarity between cells and positions using the common genes from the two datasets, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathbf{D}}_{{\mathrm{sc}}} \in {\Bbb R}^{n \times n}Dsc∈Rn×n measuring gene expression dissimilarity among individual cells using all genes in scRNA-seq data, and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathbf{D}}_{{\mathrm{spa}}} \in {\Bbb R}^{m \times m}Dspa∈Rm×m measuring the spatial distance between positions in spatial data. These matrices are fed to an unbalanced{{cite key="CR21" doi="10.1090/mcom/3303" label="21." text="Chizat et al., 2018"}} and structured{{cite key="CR22" label="22." text="22."}} optimal transport algorithm (Eq. (1) in Methods), which returns an optimal transport plan \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\boldsymbol{\gamma }}^ \ast \in {\Bbb R}^{n \times m}γ*∈Rn×m connecting the two datasets (Fig. 1a) for the related subsequent analyses (Fig. 1b,c).

We then annotate the scRNA-seq data with a spatial metric in addition to determining a mapping between spatial positions and cells in scRNA-seq data. To this end, we infer the spatial distance between every pair of cells by computing the optimal transport distance (Eq. (2) in Methods) between their probability distributions over space (rows of **γ***). The spatial distance among positions (**D**spa) is used as the transport cost. We refer to this as the cell–cell distance \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \widehat {\mathbf{D}}_{{\mathrm{sc}}} \in {\Bbb R}^{n \times n}D^sc∈Rn×n (Fig. 1b). Additionally, the sparsity of the resulting optimal transport plan depicts the confidence of the estimated cell–cell distance.

This cell–cell distance immediately provides spatial insights when paired with conventional analysis pipelines. Visualizations on spatial arrangements of scRNA-seq can be constructed by feeding the cell–cell distance to dimension reduction methods such as t-SNE{{cite key="CR30" label="30." text="Lvd et al., 2008"}} and UMAP{{cite key="CR31" doi="10.21105/joss.00861" label="31." text="McInnes et al., 2018"}},{{cite key="CR32" doi="10.1038/nbt.4314" pmid="30531897" label="32." text="Becht, 2019"}}. Spatially localized subclusters can be classified by the cell–cell distance using clustering algorithms such as Louvain method{{cite key="CR33" doi="10.1088/1742-5468/2008/10/P10008" label="33." text="Blondel et al., 2008"}}. Moreover, the genes in scRNA-seq data can be viewed as distributions on a metric space (cells equipped with the cell–cell distance). By computing the optimal transport distance between these distributions, we then derive a metric for the *n*g genes represented by a distance matrix \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \widehat {\mathbf{D}}_{\mathrm{g}} \in {\Bbb R}^{n_{\mathrm{g}} \times n_{\mathrm{g}}}D^g∈Rng×ng assembling a gene spatial atlas.

Next, we infer cell–cell communication and intercellular gene–gene regulatory information flow over the scRNA-seq data annotated by the spatial cell–cell distance. To identify possible communications among cells mediated by ligand–receptor interactions, we formulate an optimal transport problem that transports a source probability distribution of signal sender cells to a target probability distribution of receiver cells (Eq. (4) in Methods). The expression of ligand, receptor, and downstream genes are used to estimate these sender and receiver distributions. The cell–cell distance is used as the transport cost to spatially constrain the signaling network, and the corresponding optimal transport plan \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\boldsymbol{\gamma }}_{\mathrm{S}}^ \ast \in {\Bbb R}^{n \times n}γS*∈Rn×n represents the likelihoods of cell–cell communications (Fig. 1c).

Knowing the spatial range of particular signaling can help further confine the inference of cell–cell communication. To infer this spatial range, we analyze a collection of trained random forest models with the downstream genes as outputs and the receptors as sample weights. The genes that highly correlate to the downstream genes and the ligands from cells located within a spatial range are the input features. The ligand feature importance in the trained model indicates how helpful knowing the ligand expression level within the corresponding spatial range is to the prediction of downstream gene expressions. A series of spatial distances are examined, and the one with the highest ligand feature importance serves as an approximation of the spatial range for this signaling (Fig. 1c).

To interrogate whether two genes affect each other across cells through space, we utilize partial information decomposition{{cite key="CR28" label="28." text="28."}},{{cite key="CR29" doi="10.1016/j.cels.2017.08.014" pmid="28957658" label="29." text="Chan et al., 2017"}},{{cite key="CR34" doi="10.21105/joss.00738" label="34." text="James et al., 2018"}} to compute the intercellular gene–gene regulatory information flow (Fig. 1c). Specifically, we estimate the unique information about a gene in a cell provided by another gene expressed in its neighboring cells within a predefined spatial distance, taking into account the information given by a collection of other genes in this cell. The gene expression in the spatial neighborhood of each cell is estimated by a weighted average based on the spatial metric of cells in scRNA-seq data. Both cellular gene expression and spatial neighborhood gene expression are summarized into histograms using Bayesian blocks{{cite key="CR35" doi="10.1088/0004-637X/764/2/167" label="35." text="Scargle et al., 2013"}}. These histograms are fed to discrete partial information decomposition algorithms{{cite key="CR28" label="28." text="28."}},{{cite key="CR34" doi="10.21105/joss.00738" label="34." text="James et al., 2018"}} (Eq. (3) in Methods). By iterating over different spatial distances, this approach yields a directed network of genes annotating possible interactions between genes across cells under different spatial distances.

## Accuracy of SpaOTsc mapping and comparison to other methods

The mapping between scRNA-seq data and spatial data obtained by SpaOTsc is the foundation of the subsequent analyses. To evaluate this mapping, we utilized four scRNA-seq datasets paired with spatial data from zebrafish embryo, *Drosophila* embryo, and mouse visual cortex. Two different scRNA-seq datasets on measurements of 6hpf zebrafish embryo were used. The first dataset{{cite key="CR13" doi="10.1038/nbt.3192" pmid="25867923" label="13." text="Satija et al., 2015"}} has 851 cells and 10495 genes, and it has been previously used for analyzing spatial data{{cite key="CR13" doi="10.1038/nbt.3192" pmid="25867923" label="13." text="Satija et al., 2015"}}. The second dataset{{cite key="CR36" doi="10.1126/science.aar4362" pmid="29700229" label="36." text="Wagner, 2018"}} has 5693 cells and 30677 genes, and it can be used to test our method in handling unbalanced datasets since the number of cells in scRNA-seq data is ~90 folds more than positions in spatial data. The spatial reference dataset{{cite key="CR13" doi="10.1038/nbt.3192" pmid="25867923" label="13." text="Satija et al., 2015"}} consisting of 64 spatial positions and 47 genes was used for both single-cell datasets. For the *Drosophila* embryo, the scRNA-seq data{{cite key="CR10" doi="10.1126/science.aan3235" pmid="28860209" label="10." text="Karaiskos, 2017"}} has 1297 cells and 8925 genes, and the spatial data{{cite key="CR10" doi="10.1126/science.aan3235" pmid="28860209" label="10." text="Karaiskos, 2017"}} has 3039 spatial positions and 84 genes. The mouse visual cortex scRNA-seq dataset{{cite key="CR37" doi="10.1038/s41586-018-0654-5" pmid="30382198" label="37." text="Tasic, 2018"}} has 15413 cells and 45768 genes, and the corresponding spatial dataset{{cite key="CR38" doi="10.1126/science.aat5691" pmid="29930089" label="38." text="Wang, 2018"}} has 1549 spatial positions and 1020 genes. The details on data acquisition and preprocessing can be found in Datasets and processing in Methods.

For the zebrafish embryo and *Drosophila* embryo, we carried out leave-one-out cross-validation of spatial expression prediction for each gene in spatial data using the scRNA-seq data. When predicting the spatial expression for each gene, we excluded the gene for prediction in the spatial data. The quality of the reconstructed spatial gene expressions was evaluated by Spearman’s correlation coefficient, the area under the receiver operating characteristic curve (AUC), and root-mean-square error (RMSE). When comparing to binary spatial data, AUC is used to evaluate this classification problem. RMSE is used when the spatial data is continuous. Three other established methods for spatial gene expression prediction DistMap{{cite key="CR10" doi="10.1126/science.aan3235" pmid="28860209" label="10." text="Karaiskos, 2017"}}, Achim, et al.{{cite key="CR12" doi="10.1038/nbt.3209" pmid="25867922" label="12." text="Achim, 2015"}}, and Seurat v1{{cite key="CR13" doi="10.1038/nbt.3192" pmid="25867923" label="13." text="Satija et al., 2015"}} were used for comparison. All three methods provide mapping matrices between scRNA-seq data and spatial data, which were used to reconstruct spatial gene expression via a weighted average. Our method has shown high accuracy in the three pairs of datasets tested (Fig. 2a-d, Supplementary Figs. 1–4), achieving an AUC of 0.88 in *D**rosophila* dataset and 0.95/0.94 for the first/second pairs of zebrafish datasets (Table 1). The performance on the second much larger scRNA-seq dataset of zebrafish embryo is only slightly inferior to that on the first smaller dataset (Table 1). This indicates the capability of SpaOTsc at handling unbalanced data size while combining scRNA-seq data and spatial data. SpaOTsc exhibits a more noticeable improvement in terms of evaluation metrics upon other methods on the *D**rosophila* embryo datasets, which contain more detailed spatial data compared to the zebrafish embryo datasets (Table 1). This implies that our method is potentially more robust and effective for spatial data with higher spatial resolution. We also investigated the prediction accuracy of our method using three other data normalization procedures, and found consistent results (Supplementary Fig. 5). The observed robustness in the prediction under different preprocessing procedure is partly due to the usage of ranking based correlation coefficients for similarity measurements.Fig. 2Validation of SpaOTsc using three systems.**a** Predicted spatial expressions for the zebrafish embryo (both data from ref. {{cite key="CR13" doi="10.1038/nbt.3192" pmid="25867923" label="13." text="Satija et al., 2015"}}). **b** The receiver operating characteristics (ROC) curves of leave-one-out cross-validation (LOO CV) of the spatial expression prediction for the zebrafish embryo data. **c** Predicted spatial expressions for the *D**rosophila* embryo (both data from ref. {{cite key="CR10" doi="10.1126/science.aan3235" pmid="28860209" label="10." text="Karaiskos, 2017"}}). **d** The ROC curves of LOO CV of the spatial expression prediction for the *D**rosophila* embryo spatial data. **e** Assignment of spatial positions to the scRNA-seq data for the mouse visual cortex (spatial data from ref. {{cite key="CR38" doi="10.1126/science.aat5691" pmid="29930089" label="38." text="Wang, 2018"}}; scRNA-seq data from ref. {{cite key="CR37" doi="10.1038/s41586-018-0654-5" pmid="30382198" label="37." text="Tasic, 2018"}}). Each column depicts all cells from the spatial data in the visual cortex. For example, in column one, the color of cells represents the average probability of the spatial origin of the 890 cells in scRNA-seq data labeled with spatial origin L1. **f** Violin plots along L1-L6 axis of the mapped spatial origins for single cells from each subregion. Inside the violin plots are standard boxplots (median, 25th perceltile, 75th percentile, the bigger of minimum value and 25th percentile – 1.5 interquartile range, and smaller of maximum value and 75th percentile + 1.5 interquartile range). The numbers of data points for the violin plots from left to right are 890, 1979, 1594, 3040, 2899, respectively.Table 1Performance comparison by leave-one-out cross-validation of spatial gene expression prediction.SpaOTscDistMapAchimSeurat (v1)D. Em. AUC (b.)0.8760.8180.847–D. Em. RS (b.)0.4950.4090.451–D. Em. RMSE (c.)0.2250.3030.278–D. Em. RS (c.)0.4240.3390.379–Z. Em. 1 AUC (b.)0.9520.9390.9290.942Z. Em. 1 RS (b.)0.6810.6630.6450.667Z. Em. 2 AUC (b.)0.9360.9260.8870.911Z. Em. 2 RS (b.)0.6570.6420.5790.619For each gene in spatial data, the other genes in spatial data and the entire scRNA-seq data are used to predict the spatial expression of this gene. The accuracy of gene expression prediction is evaluated by Spearman’s correlation to continuous (c.) and binarized (b.) spatial expression data. A root-mean-square-error is used to assess the difference between prediction and ground truth that are both linearly mapped to an interval from 0 to 1. The area under the receiver operating characteristics curve (AUC) is used to assess the accuracy by considering the problem as a binary (on/off) classification. Three other recognized methods are evaluated which are DistMap (ref. {{cite key="CR10" doi="10.1126/science.aan3235" pmid="28860209" label="10." text="Karaiskos, 2017"}}), Achim (ref. {{cite key="CR12" doi="10.1038/nbt.3209" pmid="25867922" label="12." text="Achim, 2015"}}), and Seurat v1 (ref. {{cite key="CR13" doi="10.1038/nbt.3192" pmid="25867923" label="13." text="Satija et al., 2015"}}). Both zebrafish examples use the spatial data from ref. {{cite key="CR13" doi="10.1038/nbt.3192" pmid="25867923" label="13." text="Satija et al., 2015"}}. The two zebrafish examples use scRNA-seq data from ref. {{cite key="CR13" doi="10.1038/nbt.3192" pmid="25867923" label="13." text="Satija et al., 2015"}} (Z. Em. 1) and ref. {{cite key="CR36" doi="10.1126/science.aar4362" pmid="29700229" label="36." text="Wagner, 2018"}} (Z. Em. 2), respectively. The *D**rosophila* example (D. Em.) uses data both from ref. {{cite key="CR10" doi="10.1126/science.aan3235" pmid="28860209" label="10." text="Karaiskos, 2017"}}. The application of Seurat (v1) to the *D**rosophila* dataset failed.

In the original mouse visual cortex datasets, the cells were annotated with their original layer in the intact tissue. The problem of predicting the original spatial region for scRNA-seq data is used to evaluate our method in a multiclass classification problem (Fig. 2e,f). A micro F1 score (harmonic mean of precision and recall) of 0.48 was achieved (compared to 0.09 for a baseline model that always predicts the label of the majority population). We also evaluated the importance of using unbalanced optimal transport and the benefit of incorporating the information of all genes in scRNA-seq data through structured optimal transport. This was done by altering the parameters on the weights for the unbalanced and structure terms (see Eq. (1) in Methods). Both unbalanced and structured optimal transport yield improved performance upon balanced and unstructured configurations in all tested cases (Supplementary Fig. 1).

## Space-constrained visualization and clustering

We applied SpaOTsc to analyze the spatial aspect of scRNA-seq datasets. Visualizations of scRNA-seq data with spatial details were produced by feeding the cell–cell distance to commonly used dimension reduction algorithms (Fig. 3a,b, Supplementary Figs. 6–11). Gene–gene “distances” that are used to depict the difference in spatial expression patterns can also be generated using the cell–cell distance. Such gene–gene difference provides a gene spatial atlas, in which networks of genes with edges indicating similarity in spatial expression patterns are obtained when the scRNA-seq data is equipped with a cell–cell spatial distance (Fig. 3c,d, Supplementary Figs. 12, 13).Fig. 3Metric spaces and spatial gene atlases for scRNA-seq data.**a** A low-dimensional spatial visualization (UMAP) of mouse visual cortex scRNA-seq data (ref. {{cite key="CR37" doi="10.1038/s41586-018-0654-5" pmid="30382198" label="37." text="Tasic, 2018"}}) using the cell–cell distance inferred by SpaOTsc with the spatial data (ref. {{cite key="CR38" doi="10.1126/science.aat5691" pmid="29930089" label="38." text="Wang, 2018"}}). The cell labels are taken from ref. {{cite key="CR37" doi="10.1038/s41586-018-0654-5" pmid="30382198" label="37." text="Tasic, 2018"}}. **b** Similar to (a) but for *Drosophila* embryo data (ref. {{cite key="CR10" doi="10.1126/science.aan3235" pmid="28860209" label="10." text="Karaiskos, 2017"}}). **c, d** The gene spatial atlases for mouse visual cortex data (**c**) and *Drosophila* embryo data (**d**) consisted of collections of highly variable genes where nodes represent genes and edges indicate similarity in spatial pattern.

For the mouse visual cortex, a spatial axis from layer L2/3 through L6 was reconstructed for the scRNA-seq data (Fig. 3a). The spatial visualization of scRNA-seq data shows a consistent spatial colocalization of different cell types. For example, somatostatin (Sst) expressing cells are relatively abundant across space and are colocalized with vasoactive intestinal peptide (Vip) and Parvalbumin (Pvalb) cells (Fig. 3a). Direct interactions between Sst and Pvalb neurons, and Vip and Sst neurons are known to regulate neuron activity{{cite key="CR37" doi="10.1038/s41586-018-0654-5" pmid="30382198" label="37." text="Tasic, 2018"}},{{cite key="CR39" doi="10.1016/j.neuron.2018.03.037" pmid="29656873" label="39." text="Dipoppa, 2018"}}. The spatial visualization suggests that Sst neurons are preferentially placed in the middle of Vip and Pvalb neurons in space, indicating the indirect interaction between Vip and Pvalb neurons through Sst neurons. In contrast, the low-dimensional visualization based only on scRNA-seq data does not show such spatial arrangements (Supplementary Fig. 11).

For the *D**rosophila* embryo, the spatial visualization of scRNA-seq data successfully reconstructs the dorsal-ventral and posterior-anterior axes (Fig. 3b). Spatially localized subclusters of the same cell type were also identified, further revealing the relationship between cell heterogeneity and spatial arrangement.

Gene spatial atlases were constructed to classify spatial gene expression patterns (Fig. 3c,d). For the mouse visual cortex, we identified genes that are enriched in certain spatial regions such as the clusters of genes expressed at L2/3, L4-L5, and L6 (Fig. 3c) as well as genes that have no apparent spatial localization behavior (Supplementary Fig. 13). For the *D**rosophila* embryo, we identified gene clusters that are highly expressed in the dorsal or ventral side, and a gene cluster that exhibits a smooth dorsal-to-ventral gradient which may contribute to dorsal-ventral patterning (Fig. 3d).

## Reconstruction of cell–cell communication in space

We first constructed a cell–cell distance for the scRNA-seq data of zebrafish embryo{{cite key="CR13" doi="10.1038/nbt.3192" pmid="25867923" label="13." text="Satija et al., 2015"}},{{cite key="CR36" doi="10.1126/science.aar4362" pmid="29700229" label="36." text="Wagner, 2018"}} at 6hpf using the spatial data{{cite key="CR13" doi="10.1038/nbt.3192" pmid="25867923" label="13." text="Satija et al., 2015"}} of the same developmental stage. We inferred cell–cell communication in scRNA-seq data through Wnt signaling and bone morphogenetic protein (BMP) signaling (Fig. 4a,b) using known ligand, receptor, and downstream genes. The cell–cell communication was mapped to space by constructing a position to position communication flow using the SpaOTsc mapping matrix between scRNA-seq data and spatial data. Based on the position to position communication, we approximated the direction of signal flow from the signal sending positions (Fig. 4a). The cell–cell communication was also summarized into a cluster–cluster communication matrix revealing the communication between cell types (Fig. 4b). The genes used in signaling analysis are listed in Section 3 of Supplementary Methods.Fig. 4Reconstruction of cell–cell communications in space.**a** (zebrafish embryo) Wnt and BMP signalings interpolated from the SpaOTsc cell–cell communication matrix and mapped to space using the mapping between cells and positions. The arrow lengths indicate the signal sending probability of the position and the color shows the estimated signal receiver probability distribution over space. The scRNA-seq data from ref. {{cite key="CR36" doi="10.1126/science.aar4362" pmid="29700229" label="36." text="Wagner, 2018"}} and spatial data from ref. {{cite key="CR13" doi="10.1038/nbt.3192" pmid="25867923" label="13." text="Satija et al., 2015"}} were used. **b** (zebrafish embryo) Wnt and BMP signaling summarized into cell clusters. **c, d** (*Drosophila* embryo) Spatial ranges of Wg and Dpp signaling inferred using a series of sets of random forest models. The gray band represents the 95% confidence interval. The experiment was repeated three time with similar results. **e** (*D**rosophila* embryo) Left: cell–cell communications of Wg signaling at the single-cell level using a visualization (UMAP) constrained by cell–cell distance. The color of the link is marked by the color of the sending cells, based on the clustering using only scRNA-seq data. Right: cluster–cluster communications of Wg signaling based on SpaOTsc spatial subclustering (subcluster the previously determined clusters based only on scRNA-seq data using the cell–cell distance). **f** (*Drosophila* embryo) Dpp signaling in space plotted similar to (**e**).

We found significant Wnt signaling, an important development regulator, from the ventral side to the dorsal side along the margin, which may contribute to axis specification{{cite key="CR40" doi="10.1101/cshperspect.a007955" pmid="22914799" label="40." text="Hikasa et al., 2013"}}. Most Wnt signaling activity was identified to take place within the mesoderm. A significant group of Wnt ligand sending cells was identified at the ventrolateral margin (depicted by arrow length in Fig. 4a) indicating the regulation of the later formation of posterior mesoderm through Wnt signaling{{cite key="CR41" doi="10.1242/dev.01236" pmid="15240553" label="41." text="Szeto et al., 2004"}}. Interestingly, a subgroup of ectodermal cells was found near the dorsal margin sending signals to a subgroup of mesodermal cells (cluster 10 to cluster 9 in Fig. 4b).

Significant BMP signaling, an essential regulator on development growth, was identified at the ventral side, which is consistent with the established BMP signaling gradient along the ventral-dorsal axis{{cite key="CR42" doi="10.1016/j.ydbio.2013.03.003" pmid="23499658" label="42." text="Ramel et al., 2013"}}. While Wnt signaling was mainly identified in the mesoderm, BMP signaling was found to be enriched across endoderm, mesoderm, and ectoderm at the ventral side. Furthermore, we found a secondary hotspot of BMP signaling receivers colocalized with Wnt signaling receivers at the dorsal side (cluster 9 in Fig. 4b) which supports the suggested interaction between Wnt and BMP signaling in early embryo development{{cite key="CR43" doi="10.1371/journal.pgen.1004479" pmid="25058015" label="43." text="Alexander et al., 2014"}}. This subgroup of both Wnt and BMP receivers is located in the mesoderm, indicating possible crosstalks between Wnt and BMP signaling through the mesodermal layer.

Next we performed a similar analysis for fibroblast growth factor (FGF) signaling (Supplementary Fig. 14). While the identified BMP signaling activity was found to be strong on the ventral side, the inferred FGF signaling was found to be more active on the dorsal side. This observation is consistent with a prior study, suggesting a down-regulation mechanism on BMP by FGF signaling{{cite key="CR44" doi="10.1242/dev.01156" pmid="15151985" label="44." text="Fürthauer et al., 2004"}}.

For the *D**rosophila* embryo{{cite key="CR10" doi="10.1126/science.aan3235" pmid="28860209" label="10." text="Karaiskos, 2017"}}, we used SpaOTsc to analyze cell–cell communications with a focus on wingless (Wg) and decapentaplegic (Dpp) signaling (Fig. 4c–f). To fully utilize the fine resolution of this spatial data, we first estimated the spatial ranges of the signalings to restrict the cell–cell communication networks in space.

Wg, an invertebrate analog of Wnt that plays an essential role in growth, polarity and patterning, was previously shown to act in a range of 50–100 µm{{cite key="CR45" doi="10.3390/genes9030127" pmid="29495453" label="45." text="45."}}. The spatial range of Wg signaling inferred using SpaOTsc was about 100 µm (Fig. 4c, Supplementary Fig. 15). After estimating the probability of signaling between each pair of cells constrained by the spatial distance, the cell–cell communications could be summarized into cell subclusters (Fig. 4e). Interestingly, a thin strip of cells located near the lateral-ventral part of the embryo was found to be both sources and targets of Wg signaling. Moreover, Wg signaling was abundant at the lateral side of the embryo with the direction biased toward the posterior. This finding explains a previous observation that Wg signaling is crucial to the growth of the posterior{{cite key="CR46" doi="10.1016/j.cub.2009.01.052" pmid="19278640" label="46." text="Martin et al., 2009"}}, and further predicts a subpopulation of cells at the posterior-ventral domain that receives Wg signaling from their neighbors. In addition, one can prioritize the most significant cell–cell connections by adjusting a scaling parameter (η in Supplementary Methods Eq. 34), which determines whether a gene is sufficiently expressed to be included in the cell–cell communication analysis (Supplementary Fig. 16).

Dpp, the *D**rosophila* homolog of BMP which is an essential morphogen regulating the patterning in early *D**rosophila* embryo development, was found to have a longer signaling spatial range of 125 µm (Fig. 4d, Supplementary Fig. 17). The most active Dpp signaling was predicted to occur at the lateral side where short gastrulation (Sog) expression is predicted to be abundant, supporting a prior result that Dpp signaling undergoes a long-range transport facilitated by Sog during dorsal-ventral patterning{{cite key="CR47" doi="10.1038/nature03318" pmid="15759004" label="47." text="Wang et al., 2005"}} (Fig. 4f). Interestingly, the strong Wg source located near the ventral side was also identified as a significant target of Dpp signals from the dorsal side. When we compared Wg and Dpp based cell–cell communications inferred by SpaOTsc with another inference method{{cite key="CR5" doi="10.1093/nar/gkz204" pmid="30923815" label="5." text="Wang et al., 2019"}} which does not include spatial information, we found that SpaOTsc makes predictions that are more biologically feasible and more consistent with the prior knowledge (Supplementary Figs. 18–22).

Epidermal growth factor (EGF) signaling, another key regulator of dorsal-ventral patterning{{cite key="CR48" doi="10.3390/cancers9020016" pmid="28178204" label="48." text="Lusk et al., 2017"}} was also inferred (Supplementary Fig. 23). Similar to Dpp that regulates dorsal-ventral patterning, EGF signaling was found to be strong along the dorsal-ventral axis. The inferred EGF signaling is more active in the posterior in contrast to Dpp signaling that is stronger in the anterior.

## Identification of intercellular gene–gene information flows

In the previous section, we inferred relationships between cells (the cell–cell communication network) based on known genes involved in signaling. Here we attempt to identify the spatial influence of one gene on another gene by computing the intercellular gene–gene regulatory information flow.

For the drosophila embryo, we inferred such a flow for a set of most variable genes under different spatial ranges to predict which gene in one cell may affect another gene in a different cell located within an estimated maximal distance (Fig. 5a). For example, gene Twist is connected to gene Snail at a spatial distance of 25 µm (red curve in Fig. 5a), suggesting that Snail is directly or indirectly affected by Twist in neighbor cells within the spatial distance. These two genes are known to be important during mesoderm formation{{cite key="CR49" doi="10.1093/emboj/18.12.3187" pmid="10369659" label="49." text="Leptin, 1999"}}.Fig. 5Intercellular gene–gene regulatory information flows.**a** (*D**rosophila* embryo) The intercellular gene–gene regulatory information flow for the top 20 variable genes in *D**rosophila* embryo scRNA-seq data. For example, gene Twist in the 25 μm shell is connected with gene Snail (red curve), suggesting Snail is directly or indirectly affected by Twist in neighbor cells within a spatial distance of 25 μm. **b** (zebrafish embryo) The intercellular gene–gene regulatory information flow for the variable genes involved in Wnt signaling or BMP signaling. Relative distances are considered where short, medium and long range corresponds to 1/8, 1/4 and 1/2 of the embryo radius. **c** Heatmaps of the information flows at different spatial scales showing the intercellular regulation within and across the two signaling modules.

For the zebrafish embryo, we analyzed genes that may have links between Wnt and BMP to study crosstalk between these two signalings (Fig. 5b, c). A subset of variable genes was used to infer the information flow, confirming the intercellular regulatory relationships within Wnt signaling or BMP signaling (solid curves in Fig. 5b). We also found several significant connections between genes from Wnt signaling and BMP signaling (dashed curves in Fig. 5b), suggesting potential interactions between Wnt and BMP signaling. Moreover, significant connections between a downstream gene of BMP signaling *id1* (inhibitor of DNA binding 1) and the Wnt ligand genes were identified. This finding is consistent with a previous suggestion that *id1* is a mediator for the crosstalk between Wnt signaling and BMP signaling{{cite key="CR50" doi="10.1074/jbc.M504612200" pmid="16150699" label="50." text="Nakashima et al., 2005"}}.

To investigate whether the number of background genes affects the inference of gene–gene regulatory information flows, we systematically increased the number of background genes from 1 gene to 300 genes for the background genes. Consistent results were obtained once more than 50 genes were used as the background genes for the inference (Supplementary Figs. 24–29).

## Applications to spatial transcriptomics datasets

To investigate if SpaOTsc is applicable to the inference of cell–cell communications using spatial transcriptomics data, we used two different datasets for mouse olfactory bulb: a Slide-seq dataset{{cite key="CR51" doi="10.1126/science.aaw1219" pmid="30923225" label="51." text="Rodriques, 2019"}} containing 26316 cells with 18838 genes and an RNA seqFISH+ dataset{{cite key="CR52" doi="10.1038/s41586-019-1049-y" pmid="30911168" label="52." text="Eng, 2019"}} containing 2050 cells with 10000 genes. In addition, we utilized one scRNA-seq dataset{{cite key="CR53" doi="10.1016/j.celrep.2018.11.034" pmid="30517858" label="53." text="Tepe, 2018"}} containing 51426 cells with 18560 genes. The scRNA-seq dataset consists of six samples from three physiological conditions: wild type (WT), olfactory trained (TR), and naris occluded (OC). By selecting secreted ligands in a database of more than a thousand ligand–receptor pairs{{cite key="CR3" doi="10.1038/ncomms8866" pmid="26198319" label="3." text="Ramilowski, 2015"}}, we identified a list of 1157, 989, and 758 pairs in the scRNA-seq, Slide-seq, and RNA seqFISH+ datasets, respectively.

We first inferred cell–cell communications in the spatial transcriptomics datasets without using the scRNA-seq dataset. A spatial transcriptomics dataset annotated with spatial distances between cells directly computed from the spatial coordinates in the data does not require the usage of the first part of SpaOTsc, the part to integrate spatial data and scRNA-seq data, denoted as SpaOTsc-integration (Fig. 1a,b). The second part of our method, denoted as SpaOTsc-communications (Fig. 1c), was used to analyze the spatial transcriptomics datasets. We found in both spatial datasets that the signal sender cells exhibit more spatial localization pattern, and the signal receivers are more scattered over the space (Fig. 6a, b, Supplementary Figs. 30,31). For example, a strip of cells in the middle of the Slide-seq data (Fig. 6b) and the top portion of the RNA seqFISH+ data (Fig. 6a) are the signal senders. Individual ligands such as *Apoe* and *Ptn* are abundant across the whole sample and *Trf* is sparse and located in the left and right side of the domain (Fig. 6c). The intercellular gene–gene regulatory information flow for the top variable genes in the Slide-seq dataset shows abundant connections for the gene *Pcp4* (Fig. 6d), a gene suggested to be expressed in neuronal origins{{cite key="CR54" doi="10.1016/j.acthis.2014.04.012" pmid="24954028" label="54." text="Renelt et al., 2014"}}.Fig. 6Application of SpaOTsc to spatial transcriptomic data and their integrations with scRNA-seq datasets.The Slide-seq data, the RNA seqFISH+ data, and the scRNA-seq data for mouse olfactory bulb were taken from ref. {{cite key="CR51" doi="10.1126/science.aaw1219" pmid="30923225" label="51." text="Rodriques, 2019"}}, ref. {{cite key="CR52" doi="10.1038/s41586-019-1049-y" pmid="30911168" label="52." text="Eng, 2019"}}, and ref. {{cite key="CR53" doi="10.1016/j.celrep.2018.11.034" pmid="30517858" label="53." text="Tepe, 2018"}}, respectively. **a, b** Spatial distributions of signal senders and receivers with the color showing the likelihood of being a sender or receiver. Top row: inference using only spatial transcriptomics data. Bottom row: the inferred signaling in scRNA-seq data (sample WT1) visualized by mapping the single cells to space using spatial transcriptomic data. **c** Signaling for four individual marked ligands in the Slide-seq data. **d** The intercellular gene–gene regulatory information flow of the top 20 variable genes in the Slide-seq data. **e** Similarities on cluster–cluster communication between the six samples of the scRNA-seq data integrated with the RNA seqFISH+ data measured by Pearson’s correlation coefficient.

We next integrated the scRNA-seq dataset with the two spatial transcriptomics datasets, respectively, using SpaOTsc-integration. As a result, cells in scRNA-seq data were mapped into space after using SpaOTsc-communications (Fig. 6a,b, Supplementary Figs. 32, 33). To study the similarities between the three different physiological conditions, only available in the scRNA-seq data, we carried out a clustering on the scRNA-seq data with all cells from different conditions and samples (Supplementary Fig. 34) to compare the average cell–cell communications between different clusters. Overall the six samples have a similar cell–cell communication profile, however the OC samples are a bit more different from the TR and WT samples (Fig. 6e). A similar result was obtained when integrating with the Slide-seq dataset (Supplementary Fig. 35).

## Discussion

Overall, we have shown the capabilities of SpaOTsc to (1) map between scRNA-seq data and spatial data, (2) infer spatial distances between single cells, (3) quantitatively compare spatial gene expression patterns, (4) reconstruct spatial cell–cell communications, (5) estimate the spatial range of particular types of intercellular signaling, and (6) identify gene pairs that potentially intercellularly regulate each other.

The mapping accuracy of SpaOTsc has been demonstrated by gene expression reconstruction validation on zebrafish embryo and *D**rosophila* embryo datasets, along with spatial origin assignments to the scRNA-seq data of mouse visual cortex. Unlike previous mapping methods, the mapping of a cell–position pair depends on not only the gene expression profile similarity between this pair but also the mapping of all other pairs. The structured nature of our optimal transport method allows us to fully utilize the scRNA-seq data, which is especially useful when the spatial data only partially represents the cell types in scRNA-seq data.

The spatial metric for cells in scRNA-seq obtained using SpaOTsc allows one to carry out spatial analyses of all genes at a single-cell resolution. Inferring the spatial distance between two cells by comparing their estimated spatial probability distributions provides a useful coupling between these two cells, quantifying the confidence of the estimated cell–cell distance. In addition, this spatial metric annotated scRNA-seq data can be fed to different spatial transcriptomics analysis pipelines such as Giotto{{cite key="CR55" label="55." text="55."}}. Beyond application to data analysis, the spatial metric for scRNA-seq data can also be used for modeling approaches. For example, ordinary (or partial) differential equations on graphs might be introduced using this metric to study the dynamics of intracellular and intercellular gene regulation.

Computationally, the cell–cell distance inference requires an iterative calculation of optimal transport over all pairs of cells. Although effective approximation was made by only using a small number of landmark positions, the computation can become intractable when the dataset is excessively large. Improvement can be made by first constructing a graph partially representing the distances between cells, and approximating the full cell–cell distance matrix using the methods to estimate pairwise distances designed for large graphs{{cite key="CR56" label="56." text="56."}}.

Adding spatial constraints in cell–cell communication inference is critical to spatial analysis of gene–gene regulations across cells. However, our approach does not consider the time delay that may take place in cell–cell communication. Such delay may include the diffusion time of ligand or the reacting time of the intracellular cascades. It is potentially beneficial to include this effect in studying spatially regulated cell–cell communication, and dynamical systems models or more sophisticated probability models might be needed for more accurate inference.

Other than inferring cell–cell communications based on known genes involved in specific signaling, the estimation of the spatial range of signalings and identification of new gene pairs that might affect each others’ expression across cells are potentially instrumental in spatial analysis of gene expression data. Further incorporation of gene–gene regulatory networks in our spatial analysis tools can be very fruitful in studying spatial gene regulations. Finally, SpaOTsc is generally applicable to datasets where reasonable similarity measurement between single cells and spatial positions are obtainable. Since single-cell spatial transcriptomics data{{cite key="CR52" doi="10.1038/s41586-019-1049-y" pmid="30911168" label="52." text="Eng, 2019"}},{{cite key="CR57" doi="10.1038/nmeth.4500" pmid="29131163" label="57." text="Eng et al., 2017"}} naturally resembles a (spatial) metric space of a collection of individual cells, SpaOTsc is also directly applicable to the high-throughput spatial data. The SpaOTsc-integration utility provides a useful tool for the integration of scRNA-seq data with the spatial transcriptomics data to fully utilize more easily available scRNA-seq datasets under various biological conditions.

## Methods

Full details of the theoretical background and implementation of SpaOTsc can be found in Supplementary Methods.

## SpaOTsc model

SpaOTsc constructs a mapping between the *n* cells in scRNA-seq data and the *m* positions in spatial data by solving an optimal transport problem{{cite key="CR20" doi="10.1109/TPAMI.2016.2615921" pmid="27723579" label="20." text="20."}} given three dissimilarity/distance matrices, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathbf{M}} \in {\Bbb R}^{n \times m}M∈Rn×m for the gene expression dissimilarity between cells and locations, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathbf{D}}_{{\mathrm{sc}}} \in {\Bbb R}^{n \times n}Dsc∈Rn×n for the gene expression dissimilarity among cells, and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathbf{D}}_{{\mathrm{spa}}} \in {\Bbb R}^{m \times m}Dspa∈Rm×m for the distances among spatial locations. The optimal transport plan **γ*** is obtained by solving1\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \mathop{{\mathrm{arg}}{\mathrm{min}}}\limits_{{\boldsymbol{\gamma}} \in {\Bbb R}_{+}^{n \times m}} \left[\left(1 - \alpha \right) \,{<} \,{\boldsymbol{\gamma}}, {\mathbf{M}} {> }_{\mathrm{F}} \right.\\ \qquad \qquad +\, \rho \left({\mathrm{KL}}\left({\boldsymbol{\gamma}} {\mathbf{1}}^{m} | {\mathbf{\omega}}_{1}\right) + {\mathrm{KL}}\left({\boldsymbol{\gamma}}^{T} {\mathbf{1}}^{n} | {\mathbf{\omega}}_{2}\right)\right) \\ \qquad\qquad +\, \alpha \sum_{i,j,k,l}\left. L({\mathbf{D}}_{{\mathrm{sc}}}\left(i,k\right),{\mathbf{D}}_{{\mathrm{spa}}}\left(j,l\right)){\boldsymbol{\gamma}}_{i,j}{\boldsymbol{\gamma}}_{k,l}\right]argminγ∈R+n×m1−α<γ,M>F+ρKLγ1m∣ω1+KLγT1n∣ω2+α∑i,j,k,lL(Dsci,k,Dspaj,l)γi,jγk,lwhere **ω**1,**ω**2 are weight vectors and *L* measures the difference between scaled dissimilarities/distances. The first term quantifies the major transport cost, the second penalty term promotes weight conservation (unbalanced transport){{cite key="CR21" doi="10.1090/mcom/3303" label="21." text="Chizat et al., 2018"}}, and the last term preserves the distance within datasets through the mapping (structured transport){{cite key="CR22" label="22." text="22."}}. The spatial cell–cell distance \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \widehat {\mathbf{D}}_{{\mathrm{sc}}}D^sc is then computed based on **γ*** using the optimal transport distance:2\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \begin{array}{*{20}{c}} {\widehat {\mathbf{D}}_{{\mathrm{sc}}}(i,j) = \mathop {\mathrm{min }}\limits_{{\boldsymbol{\gamma}} \in \Gamma } < {\boldsymbol{\gamma}},{\mathbf{D}}_{{\mathrm{spa}}} > _{\mathrm{F}},} \\ {\Gamma = \{ {\boldsymbol{\gamma }} \in {\Bbb R}_ + ^{m \times m}:{\boldsymbol{\gamma }}{\mathbf{1}}^m = {\boldsymbol{\gamma }}_i^ \ast /\mathop {\sum}\limits_k {{\boldsymbol{\gamma }}_{i,k}^ \ast } ,{\boldsymbol{\gamma }}^T{\mathbf{1}}^m = {\boldsymbol{\gamma }}_j^ \ast /\mathop {\sum}\limits_k {{\boldsymbol{\gamma }}_{j,k}^ \ast } \} .} \end{array}D^sc(i,j)=minγ∈Γ<γ,Dspa>F,Γ={γ∈R+m×m:γ1m=γi*/∑kγi,k*,γT1m=γj*/∑kγj,k*}.One can carry out three major tasks immediately after obtaining **γ*** and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \widehat {\mathbf{D}}_{{\mathrm{sc}}}D^sc: (1) prediction of spatial gene expression at the *i*th position by \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \mathop {\sum}\limits_j {{\boldsymbol{\gamma }}_{j,i}^ \ast } {\mathbf{g}}_j/\mathop {\sum}\limits_j {{\boldsymbol{\gamma }}_{j,i}^ \ast }∑jγj,i*gj/∑jγj,i* where \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathbf{g}} \in {\Bbb R}^ng∈Rn is the expression vector for a gene in scRNA-seq data; (2) identification of spatially localized cell subclusters by distance-based clustering using \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \widehat {\mathbf{D}}_{{\mathrm{sc}}}D^sc within each previously identified cluster; and (3) visualization of scRNA-seq data constrained by cell–cell distances using the distance matrix \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \widehat {\mathbf{D}}_{{\mathrm{sc}}}D^sc.

The intercellular gene–gene regulatory information flow is inferred by using partial information decomposition{{cite key="CR28" label="28." text="28."}},{{cite key="CR29" doi="10.1016/j.cels.2017.08.014" pmid="28957658" label="29." text="Chan et al., 2017"}},{{cite key="CR34" doi="10.21105/joss.00738" label="34." text="James et al., 2018"}}. We estimate how much unique information about a gene (target gene) can be provided by another gene (source gene) in its spatial neighborhood through the calculation of the accumulated unique information:3\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 u(G_{{\mathrm{src}}},G_{{\mathrm{tar}}},\eta ) = \mathop {\sum}\limits_{G \in {{{\cal{G}}}}} {{\mathrm{Unq}}_G} (G_{{\mathrm{tar}}};\tilde G_{{\mathrm{src}}})u(Gsrc,Gtar,η)=∑G∈GUnqG(Gtar;G~src)where *G*tar is the variable for target gene expression in the cells, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \tilde G_{{\mathrm{src}}}G~src is the variable for source gene expression in *η*-neighborhoods of cells whose observation is estimated using \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \widehat {\mathbf{D}}_{{\mathrm{sc}}}D^sc, and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{\cal{G}}}}G is a collection of genes with high intracellular correlation with the target gene. The unique information Unq*X*(*Z*;*Y*) measures how much unique information *Y* provides about *Z* in addition to *X*.

For the case of intercellular signaling with known ligands, receptors, and their downstream genes, we use random forest models{{cite key="CR58" label="58." text="Liaw et al., 2002"}},{{cite key="CR59" label="59." text="Pedregosa, 2011"}} to infer the spatial distance of signaling. The ligand expressions of cells in a neighborhood of distance of *η*, denoted as \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\tilde{L}} \left(\eta \right)L~η, together with other genes highly correlated to a downstream target gene of the ligand–receptor interaction are used as features to fit a random forest model outputting the target gene. The receptor expressions are used as sample weights. The *η* under which \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\tilde{L}} \left(\eta\right)L~η has the highest feature importance is considered to be the spatial distance of this signaling.

Knowing the ligands, receptors and downstream genes involved in intercellular signaling and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\widehat{\mathbf{D}}}_{{\mathrm{sc}}}D^sc, we then infer cell–cell communication by solving another optimal transport problem. First, the source distribution over the cells **ω**L is constructed to be proportional to the expression of ligand gene. Next a destination distribution **ω**D is constructed based on the expression of receptors and downstream genes to represent the probability of a cell to receive the signal. A cell highly expressing receptors with downstream genes consistent with the up-/down-regulation relationships (low expression of down-regulated genes and high expression of up-regulated genes) is assigned with a high probability. With this information we solve the following optimal transport problem4\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \mathop{{{\mathrm{arg}}{\mathrm{min}}}}\limits_{{\boldsymbol{\gamma}} \in {\Bbb R}_{+} ^{n \times n}} < \, {\boldsymbol{\gamma}},{\widehat {\mathbf{D}}}_{{\mathrm{sc}}} {> }_{\mathrm{F}} + \rho \left({\mathrm{KL}}\left({\boldsymbol{\gamma}} {\mathbf{1}}^{n} | {\boldsymbol{\omega}}_{\mathrm{L}}\right) + {\mathrm{KL}}\left({\boldsymbol{\gamma}}^{T} {\mathbf{1}}^{n} | {\boldsymbol{\omega}}_{\mathrm{D}}\right)\right).argminγ∈R+n×n<γ,D^sc>F+ρKLγ1n∣ωL+KLγT1n∣ωD.The optimal transport plan **γ**\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\!\,}_{\mathrm{S}}^{\ast}S* is interpreted as likelihood of cell–cell communications, e.g. its *ij*th element describes how likely cell *j* receives signal from cell *i*. When spatial distances for signaling are available, we can simply adjust the cost matrix \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\widehat{\mathbf{D}}}_{{\mathrm{sc}}}D^sc by setting entries greater than this distance to a large number to enforce a spatial constraint on communications identification. When a spatial constraint is applied, long-distance connections will be eliminated and new short connections may emerge (Supplementary Figs. 21,22).

## Datasets and processing

For zebrafish embryo, we downloaded the accompanying data files (https://www.dropbox.com/s/ev78jelev0jgu5s/seurat_files_zfin.zip?dl=1) for the Seurat tutorial (https://satijalab.org/seurat/seurat_spatial_tutorial_part1.html). The scRNA-seq data is stored in the file “zdata.matrix.txt” and the spatial data (in situ hybridization) is stored in “Spatial_ReferenceMap.xlsx”{{cite key="CR13" doi="10.1038/nbt.3192" pmid="25867923" label="13." text="Satija et al., 2015"}}. The scRNA-seq data is also available through the accession code GEO: GSE66688. We binarized the scRNA-seq data and selected a set of highly variable genes following the same tutorial. For the scRNA-seq data matrix **X**, a log transformation was performed elementwise log(1 + **X**) for the analyses. Another more recent scRNA-seq data{{cite key="CR36" doi="10.1126/science.aar4362" pmid="29700229" label="36." text="Wagner, 2018"}} (accession number: GSE112294) is used for the analysis of cell–cell communication. The cells for 6hpf are extracted followed by normalization to 10000 total counts per cell and a logp1 transform. Genes used for signaling analysis are listed in Supplementary Methods section 3.2.

For *D**rosophila* embryo, the scRNA-seq data and the spatial data (in situ hybridization) were downloaded from the Dream Single cell Transcriptomics Challenge through Synapse ID (syn15665609){{cite key="CR10" doi="10.1126/science.aan3235" pmid="28860209" label="10." text="Karaiskos, 2017"}}. The files “bdtnp.txt” and “binarized_bdtnp.csv” were used for numerical and binary spatial data, respectively. The files “dge_normalized.txt” and “dge_binarized_distMap.csv” were used for the numerical and binary scRNA-seq data. The coordinate of each cell in the spatial data is assigned according to the file “geometry.txt”. We used Scanpy{{cite key="CR60" doi="10.1186/s13059-017-1382-0" pmid="29409532" label="60." text="Wolf et al., 2018"}} to select highly variable genes for downstream analysis (the script used is included in SpaOTsc tutorial files). Genes used for signaling analysis are listed in Supplementary Methods section 3.1.

For mouse visual cortex, the spatial data (Spatially-resolved Transcript Amplicon Readout mapping) was downloaded from STARmap Resources (https://www.dropbox.com/sh/f7ebheru1lbz91s/AABYSSjSTppBmVmWl2H4s_K-a?dl=0){{cite key="CR38" doi="10.1126/science.aat5691" pmid="29930089" label="38." text="Wang, 2018"}}. We used the data named “20180505_BY3_1kgenes” from the folder “visual_1020”. The scRNA-seq data was downloaded from Allen Brain Atlas{{cite key="CR37" doi="10.1038/s41586-018-0654-5" pmid="30382198" label="37." text="Tasic, 2018"}},{{cite key="CR61" doi="10.1038/nn.4216" pmid="26727548" label="61." text="Tasic, 2016"}} (http://celltypes.brain-map.org/api/v2/well_known_file_download/694413985), and specifically the file “mouse_VISp_2018-06-14_exon-matrix.csv” was used. The spatial data contains 1020 genes and quantifying similarity by directly computing correlation coefficients might include too much noise and inconsistency across datasets. Therefore, we used the “cca” utility in Seurat{{cite key="CR15" doi="10.1038/nbt.4096" pmid="29608179" label="15." text="Butler et al., 2018"}} which determines a low-dimensional common space for the two datasets and the script for processing is included in SpaOTsc tutorial files.

For mouse olfactory bulb, the spatial data by Slide-seq was downloaded from the Broad Institute Single Cell Portal (https://singlecell.broadinstitute.org/single_cell/study/SCP354/slide-seq-study){{cite key="CR51" doi="10.1126/science.aaw1219" pmid="30923225" label="51." text="Rodriques, 2019"}} with file ID: 180430_3. The spatial data by RNA seqFISH+ was downloaded from the Github repository (https://github.com/CaiGroup/seqFISH-PLUS){{cite key="CR52" doi="10.1038/s41586-019-1049-y" pmid="30911168" label="52." text="Eng, 2019"}}. The scRNA-seq data were downloaded from the supplementary of the associated publication{{cite key="CR53" doi="10.1016/j.celrep.2018.11.034" pmid="30517858" label="53." text="Tepe, 2018"}}. The same procedure as for the mouse visual cortex data was used to measure similarities between cells of these two datasets. For the RNA seqFISH+ data with several fields, an initial mapping was done for each sample of the scRNA-seq data and the whole spatial data (all seven fields). The single cells were then assigned to the fields based on this initial mapping and separate mapping was carried out for each field. The 39 clusters of the scRNA-seq data were identified using the Scanpy package (PCA + Louvain){{cite key="CR60" doi="10.1186/s13059-017-1382-0" pmid="29409532" label="60." text="Wolf et al., 2018"}}. The ligand–receptor pairs were chosen from a ligand–receptor database{{cite key="CR3" doi="10.1038/ncomms8866" pmid="26198319" label="3." text="Ramilowski, 2015"}} by using only secreted ligands according to the Human Protein Atlas{{cite key="CR62" doi="10.1126/science.aal3321" pmid="28495876" label="62." text="Thul, 2017"}}. The gene symbols were converted from human to mouse using the Mouse Genome Database{{cite key="CR63" doi="10.1093/nar/gky1056" pmid="30407599" label="63." text="Bult et al., 2018"}}.

## Reporting summary

Further information on research design is available in the Nature Research Reporting Summary linked to this article.

## Supplementary information

Supplementary Information
Peer Review File
Reporting Summary

## Bibliography

- {{cite key="CR1" doi="10.1038/nprot.2017.149" pmid="29494575" label="1." text="Svensson et al., 2018"}} Svensson, Vento-Tormo, Teichmann (2018). Exponential scaling of single-cell RNA-seq in the past decade Nat. Protoc.
- {{cite key="CR2" doi="10.1007/s10565-019-09470-y" pmid="30815784" label="2." text="Song et al., 2019"}} Song, Yang, Powell et al. (2019). Cell–cell communication: old mystery and new opportunity Cell Biol.Toxicol.
- {{cite key="CR3" doi="10.1038/ncomms8866" pmid="26198319" label="3." text="Ramilowski et al., 2015"}} Ramilowski (2015). A draft network of ligand–receptor-mediated multicellular signalling in human Nat. Commun.
- {{cite key="CR4" doi="10.1016/j.cels.2016.08.010" pmid="27641957" label="4." text="Joost et al., 2016"}} Joost (2016). Single-cell transcriptomics reveals that differentiation and spatial signatures shape epidermal and hair follicle heterogeneity Cell Syst.
- {{cite key="CR5" doi="10.1093/nar/gkz204" pmid="30923815" label="5." text="Wang et al., 2019"}} Wang, Karikomi, MacLean et al. (2019). Cell lineage and communication network inference via optimization for single-cell transcriptomics Nucleic Acids Res.
- {{cite key="CR6" doi="10.1016/j.celrep.2017.12.072" pmid="29346760" label="6." text="Skelly et al., 2018"}} Skelly (2018). Single-cell transcriptional profiling reveals cellular diversity and intercommunication in the mouse heart Cell Rep.
- {{cite key="CR7" doi="10.1016/j.celrep.2018.10.047" pmid="30404002" label="7." text="Kumar et al., 2018"}} Kumar (2018). Analysis of single-cell RNA-Seq identifies cell-cell communication associated with tumor characteristics Cell Rep.
- {{cite key="CR8" doi="10.1016/j.celrep.2019.01.063" pmid="30759402" label="8." text="Tyler et al., 2019"}} Tyler (2019). PyMINEr finds gene and autocrine-paracrine networks from human islet scRNA-Seq Cell Rep.
- {{cite key="CR9" doi="10.1038/nbt.4260" pmid="30371680" label="9." text="Zhu et al., 2018"}} Zhu, Shah, Dries et al. (2018). Identification of spatially associated subpopulations by combining scRNAseq and sequential fluorescence in situ hybridization data Nat Biotechnol.
- {{cite key="CR10" doi="10.1126/science.aan3235" pmid="28860209" label="10." text="Karaiskos et al., 2017"}} Karaiskos (2017). The Drosophila embryo at single-cell transcriptome resolution Science
- {{cite key="CR11" doi="10.1038/s41592-019-0492-x" pmid="31363221" label="11." text="Bageritz et al., 2019"}} Bageritz (2019). Gene expression atlas of a developing tissue by single cell expression correlation analysis Nat. Methods
- {{cite key="CR12" doi="10.1038/nbt.3209" pmid="25867922" label="12." text="Achim et al., 2015"}} Achim (2015). High-throughput spatial mapping of single-cell RNA-seq data to tissue of origin Nat. Biotechnol.
- {{cite key="CR13" doi="10.1038/nbt.3192" pmid="25867923" label="13." text="Satija et al., 2015"}} Satija, Farrell, Gennert et al. (2015). Spatial reconstruction of single-cell gene expression data Nat. Biotechnol.
- {{cite key="CR14" doi="10.1038/nature21065" pmid="28166538" label="14." text="Halpern et al., 2017"}} Halpern (2017). Single-cell spatial reconstruction reveals global division of labour in the mammalian liver Nature
- {{cite key="CR15" doi="10.1038/nbt.4096" pmid="29608179" label="15." text="Butler et al., 2018"}} Butler, Hoffman, Smibert et al. (2018). Integrating single-cell transcriptomic data across different conditions, technologies, and species Nat. Biotechnol.
- {{cite key="CR16" doi="10.1016/j.cell.2019.05.031" pmid="31178118" label="16." text="Stuart et al., 2019"}} Stuart (2019). Comprehensive integration of single-cell data Cell
- {{cite key="CR17" doi="10.1016/j.cell.2019.05.006" pmid="31178122" label="17." text="Welch et al., 2019"}} Welch (2019). Single-cell multi-omic integration compares and contrasts features of brain cell identity Cell
- {{cite key="CR18" label="18." text="18."}}  ().
- {{cite key="CR19" label="19." text="19."}}  ().
- {{cite key="CR20" doi="10.1109/TPAMI.2016.2615921" pmid="27723579" label="20." text="20."}}  ().
- {{cite key="CR21" doi="10.1090/mcom/3303" label="21." text="Chizat et al., 2018"}} Chizat, Peyre, Schmitzer et al. (2018). Scaling algorithms for unbalanced optimal transport problems Math. Comput.
- {{cite key="CR22" label="22." text="22."}}  ().
- {{cite key="CR23" label="23." text="23."}}  ().
- {{cite key="CR24" doi="10.1109/MSP.2017.2695801" pmid="29962824" label="24." text="Kolouri et al., 2017"}} Kolouri, Park, Thorpe et al. (2017). Optimal mass transport: signal processing and machine-learning applications IEEE Signal Process. Mag.
- {{cite key="CR25" doi="10.1088/0266-5611/32/11/115008" label="25." text="Métivier et al., 2016"}} Métivier, Brossier, Merigot et al. (2016). An optimal transport approach for seismic tomography: application to 3D full waveform inversion Inverse Problems
- {{cite key="CR26" doi="10.1016/j.cell.2019.02.026" pmid="30849376" label="26." text="Schiebinger et al., 2019"}} Schiebinger (2019). Optimal-transport analysis of single-cell gene expression identifies developmental trajectories in reprogramming Cell
- {{cite key="CR27" label="27." text="27."}}  ().
- {{cite key="CR28" label="28." text="28."}}  ().
- {{cite key="CR29" doi="10.1016/j.cels.2017.08.014" pmid="28957658" label="29." text="Chan et al., 2017"}} Chan, Stumpf, Babtie (2017). Gene regulatory network inference from single-cell data using multivariate information measures Cell Syst.
- {{cite key="CR30" label="30." text="Lvd et al., 2008"}} Lvd, Hinton (2008). Visualizing data using t-SNE J. Mach. Learning Res.
- {{cite key="CR31" doi="10.21105/joss.00861" label="31." text="McInnes et al., 2018"}} McInnes, Healy, Saul et al. (2018). UMAP: uniform manifold approximation and projection J. Open Source Softw.
- {{cite key="CR32" doi="10.1038/nbt.4314" pmid="30531897" label="32." text="Becht et al., 2019"}} Becht (2019). Dimensionality reduction for visualizing single-cell data using UMAP Nat. Botechnol.
- {{cite key="CR33" doi="10.1088/1742-5468/2008/10/P10008" label="33." text="Blondel et al., 2008"}} Blondel, Guillaume, Lambiotte et al. (2008). Fast unfolding of communities in large networks J. Stat. Mech.: Theory Exp.
- {{cite key="CR34" doi="10.21105/joss.00738" label="34." text="James et al., 2018"}} James, Ellison, Crutchfield (2018). dit: a Python package for discrete information theory J. Open Source Softw.
- {{cite key="CR35" doi="10.1088/0004-637X/764/2/167" label="35." text="Scargle et al., 2013"}} Scargle, Norris, Jackson et al. (2013). Studies in astronomical time series analysis. VI. Bayesian block representations Astrophysical J.
- {{cite key="CR36" doi="10.1126/science.aar4362" pmid="29700229" label="36." text="Wagner et al., 2018"}} Wagner (2018). Single-cell mapping of gene expression landscapes and lineage in the zebrafish embryo Science
- {{cite key="CR37" doi="10.1038/s41586-018-0654-5" pmid="30382198" label="37." text="Tasic et al., 2018"}} Tasic (2018). Shared and distinct transcriptomic cell types across neocortical areas Nature
- {{cite key="CR38" doi="10.1126/science.aat5691" pmid="29930089" label="38." text="Wang et al., 2018"}} Wang (2018). Three-dimensional intact-tissue sequencing of single-cell transcriptional states Science
- {{cite key="CR39" doi="10.1016/j.neuron.2018.03.037" pmid="29656873" label="39." text="Dipoppa et al., 2018"}} Dipoppa (2018). Vision and locomotion shape the interactions between neuron types in mouse visual cortex Neuron
- {{cite key="CR40" doi="10.1101/cshperspect.a007955" pmid="22914799" label="40." text="Hikasa et al., 2013"}} Hikasa, Sokol (2013). Wnt signaling in vertebrate axis specification Cold Spring Harbor Perspectives Biol.
- {{cite key="CR41" doi="10.1242/dev.01236" pmid="15240553" label="41." text="Szeto et al., 2004"}} Szeto, Kimelman (2004). Combinatorial gene regulation by Bmp and Wnt in zebrafish posterior mesoderm formation Development
- {{cite key="CR42" doi="10.1016/j.ydbio.2013.03.003" pmid="23499658" label="42." text="Ramel et al., 2013"}} Ramel, Hill (2013). The ventral to dorsal BMP activity gradient in the early zebrafish embryo is determined by graded expression of BMP ligands Dev. Biol.
- {{cite key="CR43" doi="10.1371/journal.pgen.1004479" pmid="25058015" label="43." text="Alexander et al., 2014"}} Alexander, Piloto, Le Pabic et al. (2014). Wnt signaling interacts with bmp and edn1 to regulate dorsal-ventral patterning and growth of the craniofacial skeleton PLoS Genetics
- {{cite key="CR44" doi="10.1242/dev.01156" pmid="15151985" label="44." text="Fürthauer et al., 2004"}} Fürthauer, Van Celst, Thisse et al. (2004). Fgf signalling controls the dorsoventral patterning of the zebrafish embryo Development
- {{cite key="CR45" doi="10.3390/genes9030127" pmid="29495453" label="45." text="45."}}  ().
- {{cite key="CR46" doi="10.1016/j.cub.2009.01.052" pmid="19278640" label="46." text="Martin et al., 2009"}} Martin, Kimelman (2009). Wnt signaling and the evolution of embryonic posterior development Curr. Biol.
- {{cite key="CR47" doi="10.1038/nature03318" pmid="15759004" label="47." text="Wang et al., 2005"}} Wang, Ferguson (2005). Spatial bistability of Dpp-receptor interactions during Drosophila dorsal-ventral patterning Nature
- {{cite key="CR48" doi="10.3390/cancers9020016" pmid="28178204" label="48." text="Lusk et al., 2017"}} Lusk, Lam, Tolwinski (2017). Epidermal growth factor pathway signaling in Drosophila embryogenesis: tools for understanding cancer Cancers
- {{cite key="CR49" doi="10.1093/emboj/18.12.3187" pmid="10369659" label="49." text="Leptin et al., 1999"}} Leptin (1999). Gastrulation in Drosophila: the logic and the cellular mechanisms EMBO J.
- {{cite key="CR50" doi="10.1074/jbc.M504612200" pmid="16150699" label="50." text="Nakashima et al., 2005"}} Nakashima, Katagiri, Tamura (2005). Cross-talk between Wnt and bone morphogenetic protein 2 (BMP-2) signaling in differentiation pathway of C2C12 myoblasts J. Biol. Chem.
- {{cite key="CR51" doi="10.1126/science.aaw1219" pmid="30923225" label="51." text="Rodriques et al., 2019"}} Rodriques (2019). Slide-seq: a scalable technology for measuring genome-wide expression at high spatial resolution Science
- {{cite key="CR52" doi="10.1038/s41586-019-1049-y" pmid="30911168" label="52." text="Eng et al., 2019"}} Eng (2019). Transcriptome-scale super-resolved imaging in tissues by RNA seqFISH+ Nature
- {{cite key="CR53" doi="10.1016/j.celrep.2018.11.034" pmid="30517858" label="53." text="Tepe et al., 2018"}} Tepe (2018). Single-cell RNA-seq of mouse olfactory bulb reveals cellular heterogeneity and activity-dependent molecular census of adult-born neurons Cell Rep.
- {{cite key="CR54" doi="10.1016/j.acthis.2014.04.012" pmid="24954028" label="54." text="Renelt et al., 2014"}} Renelt, und Halbach, und Halbach (2014). Distribution of PCP4 protein in the forebrain of adult mice Acta Histochem.
- {{cite key="CR55" label="55." text="55."}}  ().
- {{cite key="CR56" label="56." text="56."}}  ().
- {{cite key="CR57" doi="10.1038/nmeth.4500" pmid="29131163" label="57." text="Eng et al., 2017"}} Eng, Shah, Thomassie et al. (2017). Profiling the transcriptome with RNA SPOTs Nat. Methods
- {{cite key="CR58" label="58." text="Liaw et al., 2002"}} Liaw, Wiener (2002). Classification and regression by randomForest R News
- {{cite key="CR59" label="59." text="Pedregosa et al., 2011"}} Pedregosa (2011). Scikit-learn: machine learning in Python J. Mach. Learning Res.
- {{cite key="CR60" doi="10.1186/s13059-017-1382-0" pmid="29409532" label="60." text="Wolf et al., 2018"}} Wolf, Angerer, Theis (2018). SCANPY: large-scale single-cell gene expression data analysis Genome biology
- {{cite key="CR61" doi="10.1038/nn.4216" pmid="26727548" label="61." text="Tasic et al., 2016"}} Tasic (2016). Adult mouse cortical cell taxonomy revealed by single cell transcriptomics Nat. Neurosci.
- {{cite key="CR62" doi="10.1126/science.aal3321" pmid="28495876" label="62." text="Thul et al., 2017"}} Thul (2017). A subcellular map of the human proteome Science
- {{cite key="CR63" doi="10.1093/nar/gky1056" pmid="30407599" label="63." text="Bult et al., 2018"}} Bult, Blake, Smith et al. (2018). Group tMGD. Mouse Genome Database (MGD) 2019 Nucleic Acids Res.
