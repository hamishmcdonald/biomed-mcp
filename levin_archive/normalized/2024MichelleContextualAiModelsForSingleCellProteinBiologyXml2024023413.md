---
title: "Contextual AI models for single-cell protein biology"
year: "2024"
doi: "10.1038/s41592-024-02341-3"
source_format: "xml"
source_path: "levin_archive/papers/2024MichelleContextualAiModelsForSingleCellProteinBiology.xml"
quality: "ok"
quality_reasons: ""
---

# Contextual AI models for single-cell protein biology

## Abstract

Understanding protein function and developing molecular therapies require deciphering the cell types in which proteins act as well as the interactions between proteins. However, modeling protein interactions across biological contexts remains challenging for existing algorithms. Here we introduce PINNACLE, a geometric deep learning approach that generates context-aware protein representations. Leveraging a multiorgan single-cell atlas, PINNACLE learns on contextualized protein interaction networks to produce 394,760 protein representations from 156 cell type contexts across 24 tissues. PINNACLE’s embedding space reflects cellular and tissue organization, enabling zero-shot retrieval of the tissue hierarchy. Pretrained protein representations can be adapted for downstream tasks: enhancing 3D structure-based representations for resolving immuno-oncological protein interactions, and investigating drugs’ effects across cell types. PINNACLE outperforms state-of-the-art models in nominating therapeutic targets for rheumatoid arthritis and inflammatory bowel diseases and pinpoints cell type contexts with higher predictive capability than context-free models. PINNACLE’s ability to adjust its outputs on the basis of the context in which it operates paves the way for large-scale context-specific predictions in biology.

## Main

Proteins are the functional units of cells, and their interactions enable different biological functions. The development of high-throughput methods has facilitated the characterization of large maps of protein interactions. Leveraging these protein interaction networks, computational methods{{cite key="CR1" doi="10.1038/s41592-021-01202-7" pmid="34211189" label="1." text="Lund-Johansen et al., 2021"}},{{cite key="CR2" doi="10.1038/s41592-022-01454-x" pmid="35534633" label="2." text="Kustatscher, 2022"}} have been developed to improve the understanding of protein structure{{cite key="CR3" doi="10.1038/s41592-019-0666-6" pmid="31819266" label="3." text="Gainza, 2019"}}, accurately predict functional annotations{{cite key="CR4" doi="10.1038/nrg2918" pmid="21164525" label="4." text="Barabási et al., 2010"}},{{cite key="CR5" doi="10.1126/science.abn2100" pmid="35862514" label="5." text="Wang, 2022"}} and inform the design of therapeutic targets{{cite key="CR6" doi="10.1073/pnas.2025581118" pmid="33906951" label="6." text="6."}},{{cite key="CR7" doi="10.1096/fj.202201683R" pmid="36468661" label="7." text="7."}}. Among them, representation learning methods have emerged as a leading strategy to model proteins{{cite key="CR8" label="8." text="8."}}–{{cite key="CR10" doi="10.1073/pnas.2016239118" pmid="33876751" label="10." text="Rives, 2021"}}. These approaches can resolve protein interaction networks across tissues{{cite key="CR11" doi="10.1038/ng.3259" pmid="25915600" label="11." text="Greene, 2015"}}–{{cite key="CR13" doi="10.1016/j.jmb.2022.167532" pmid="35662455" label="13." text="13."}} and cell types by integrating molecular cell atlases{{cite key="CR14" doi="10.1016/j.cels.2019.10.007" pmid="31786210" label="14." text="Mohammadi et al., 2019"}} and extending our understanding of the relationship between protein and function{{cite key="CR15" doi="10.1038/s41592-022-01616-x" pmid="36192463" label="15." text="15."}}. Protein representation learning methods can predict multicellular functions across human tissues{{cite key="CR12" doi="10.1093/bioinformatics/btx252" pmid="28881986" label="12." text="Zitnik et al., 2017"}}, design target-binding proteins{{cite key="CR16" label="16." text="16."}} and novel protein interactions{{cite key="CR17" doi="10.1038/s41586-023-05993-x" pmid="37100904" label="17." text="Gainza, 2023"}}, and predict interactions between transcription factors and genes{{cite key="CR15" doi="10.1038/s41592-022-01616-x" pmid="36192463" label="15." text="15."}}.

Proteins can have distinct roles in different biological contexts{{cite key="CR18" doi="10.1002/humu.23155" pmid="27957775" label="18." text="18."}},{{cite key="CR19" doi="10.1016/j.cels.2021.12.005" pmid="35085500" label="19." text="Pan, 2022"}}. While nearly every cell contains the same genome, the expression of genes and the function of proteins encoded by these genes depend on cellular and tissue contexts{{cite key="CR11" doi="10.1038/ng.3259" pmid="25915600" label="11." text="Greene, 2015"}},{{cite key="CR20" doi="10.1126/science.abl4896" pmid="35549404" label="20." text="20."}},{{cite key="CR21" doi="10.1126/sciadv.aba2083" pmid="32917697" label="21." text="21."}}. Gene expression and the function of proteins can also differ significantly between healthy and disease states{{cite key="CR21" doi="10.1126/sciadv.aba2083" pmid="32917697" label="21." text="21."}},{{cite key="CR22" doi="10.1038/s41576-019-0200-9" pmid="31913361" label="22." text="Hekselman et al., 2020"}}. Methods incorporating biological contexts can improve the characterization of proteins and provide precise, context-specific insights. However, deep learning methods produce protein representations (or embeddings) that are context-free: each protein has only one representation learned from either a single context or an integrated view across many contexts{{cite key="CR15" doi="10.1038/s41592-022-01616-x" pmid="36192463" label="15." text="15."}},{{cite key="CR23" doi="10.1038/s41592-021-01336-8" pmid="34949812" label="23." text="Luecken, 2022"}}. These methods generate one representation for each protein, providing an integrated summary. Context-free protein representations are not tailored to specific biological contexts, such as cell types and disease states. These representations cannot identify protein functions that vary across different cell types, which in turn hamper the prediction of pleiotropy and protein roles in a cell type-specific manner.

Sequencing technologies that measure gene expression with single-cell resolution pave the way toward addressing this challenge. Single-cell transcriptomic atlases{{cite key="CR20" doi="10.1126/science.abl4896" pmid="35549404" label="20." text="20."}},{{cite key="CR24" doi="10.1016/j.celrep.2019.07.091" pmid="31461658" label="24." text="Lewis, 2019"}}–{{cite key="CR27" doi="10.1016/j.immuni.2023.01.002" pmid="36720220" label="27." text="27."}} measure activated genes across many cellular contexts. Through attention-based deep learning{{cite key="CR28" label="28." text="28."}},{{cite key="CR29" doi="10.1038/s42256-023-00624-6" pmid="38076673" label="29." text="Ektefaie et al., 2023"}}, which specifies models that can pay attention to large inputs and learn the most important elements to focus on in each context, single-cell atlases can be leveraged to boost the mapping of gene regulatory networks that drive disease progression and reveal treatment targets{{cite key="CR30" doi="10.1038/s41586-023-06139-9" pmid="37258680" label="30." text="Theodoris, 2023"}}. However, incorporating the expression of protein-coding genes into protein interaction networks remains a challenge. Existing algorithms, including protein representation learning, cannot contextualize protein representations.

We introduce PINNACLE (Protein Network-based Algorithm for Contextual Learning), a context-specific model for comprehensive protein understanding. PINNACLE is a geometric deep learning model adept at generating protein representations through the analysis of protein interactions within various cellular contexts. Leveraging single-cell transcriptomics combined with networks of protein–protein interactions (PPIs), cell type-to-cell type interactions and a tissue hierarchy, PINNACLE generates high-resolution protein representations tailored to each cell type. In contrast to existing methods that provide a single representation for each protein, PINNACLE generates a distinct representation for each cell type in which a protein-coding gene is activated. With 394,760 contextualized protein representations produced by PINNACLE, where each protein representation is imbued with cell type specificity, we demonstrate PINNACLE’s capability to integrate protein interactions with the underlying protein-coding gene transcriptomes of 156 cell type contexts. PINNACLE models support a broad array of tasks; they can enhance three-dimensional (3D) structural protein representations, analyze the effects of drugs across cell type contexts, nominate therapeutic targets in a cell type-specific manner, retrieve tissue hierarchy in a zero-shot manner and perform context-specific transfer learning. PINNACLE models dynamically adjust their outputs on the basis of the context in which they operate and can pave the way for the broad use of foundation models tailored to diverse biological contexts.

## Results

## Constructing context-specific networks

Generating protein representations embedded with cell type context calls for protein interaction networks that consider the same context. We assembled a dataset of context-sensitive protein interactomes, beginning with a multiorgan single-cell transcriptomic atlas{{cite key="CR20" doi="10.1126/science.abl4896" pmid="35549404" label="20." text="20."}} that encompasses 24 tissue and organ samples sourced from 15 human donors (Fig. 1a). We compile activated genes for every expert-annotated cell type in this dataset by evaluating the average gene expression in cells from that cell type relative to a designated reference set of cells (Fig. 1a and ‘Construction of multiscale networks’ section in Methods). Here, ‘activated genes’ are defined as those demonstrating a higher average expression in cells annotated as a particular type than the remaining cells documented in the dataset. Based on these activated gene lists, we extracted the corresponding proteins from the comprehensive reference protein interaction network and retained the largest connected component (Fig. 1a). As a result, we have 156 context-aware protein interaction networks, each with 2,530 ± 677 proteins, that are maximally similar to the global reference protein interaction network and still highly cell type specific (Extended Data Figs. 1 and 2). Our context-aware protein interaction networks from 156 cell type contexts span 62 tissues of varying biological scales.Fig. 1Overview of PINNACLE.**a**, Cell type-specific protein interaction networks and metagraph of cell type and tissue organization are constructed from a multiorgan single-cell transcriptomic atlas of humans, a human reference protein interaction network and a tissue ontology. **b**, PINNACLE has protein-, cell type- and tissue-level attention mechanisms that enable the algorithm to generate contextualized representations of proteins, cell types and tissues in a single unified embedding space. **c**, PINNACLE is designed such that the nodes (that is, proteins, cell types and tissues) that share an edge are embedded closer (decreased embedding distance) to each other than nodes that do not share an edge (increased embedding distance); proteins activated in the same cell type are embedded more closely (decreased embedding distance) than proteins activated in different cell types (increased embedding distance), and cell types are embedded closer to their activated proteins (decreased embedding distance) than other proteins (increased embedding distance). **d**, As a result, PINNACLE generates protein representations injected with cell type and tissue context; a unique representation is produced for each protein activated in each cell type. PINNACLE simultaneously generates representations for cell types and tissues. **e**, Existing methods, however, are context-free. They generate a single embedding per protein, representing only one condition or context for each protein, without any notion of cell type or tissue context. **f**–**h**, The PINNACLE algorithm and its outputs enable multimodal deep learning (for example, single-cell transcriptomic data with interactomes) (**f**), context-specific transfer learning (for example, between proteins, cell types and tissues) (**g**) and contextualized predictions (for example, efficacy and safety of therapeutics) (**h**).

Further, we constructed a network of cell types and tissues (metagraph) to model cellular interactions and the tissue hierarchy (‘Construction of multiscale networks’ section in Methods). Given the cell type annotations designated by the multiorgan transcriptomic atlas{{cite key="CR20" doi="10.1126/science.abl4896" pmid="35549404" label="20." text="20."}}, the network consists of 156 cell type nodes. We incorporated edges between pairs of cell types based on the existence of significant ligand–receptor (LR) interactions and validated that the proteins correlating to these interactions are enriched in the context-aware protein interaction networks in comparison to a null distribution (‘Construction of multiscale networks’ section in Methods and Extended Data Fig. 1c,d). Leveraging information on tissues in which the cell types were measured, we began with 24 tissue nodes and established edges between cell type nodes and tissue nodes if the cell type was derived from the corresponding tissue. We then identified all ancestor nodes, including the root, of the 24 tissue nodes within the tissue hierarchy (‘Construction of multiscale networks’ section in Methods) to feature 62 tissue nodes interconnected by parent–child relationships. Our dataset thus comprises 156 context-aware protein interaction networks and a metagraph reflecting cell type and tissue organization.

## Overview of PINNACLE model

PINNACLE is a geometric deep learning model capable of generating protein representations predicated on protein interactions within a spectrum of cell type contexts. Trained on an integrated set of context-aware protein interaction networks, complemented by a network capturing cellular interactions and tissue hierarchy (Fig. 1b,c), PINNACLE generates contextualized protein representations that are tailored to cell types in which protein-coding genes are activated (Fig. 1d). Unlike context-free models, PINNACLE produces multiple representations for every protein, each contingent on its specific cell type context. Additionally, PINNACLE produces representations of the cell type contexts and representations of the tissue hierarchy (Fig. 1d,e). This approach ensures a multifaceted understanding of protein interaction networks, taking into account the myriad of contexts in which proteins act.

Given multiscale model inputs, PINNACLE learns the topology of proteins, cell types and tissues by optimizing a unified latent representation space. PINNACLE integrates different context-specific data into one context-aware model (Fig. 1f) and transfers knowledge between protein-, cell type- and tissue-level data to contextualize representations (Fig. 1g). To infuse cellular and tissue organization into this embedding space, PINNACLE employs protein-, cell type- and tissue-level attention along with respective objective functions (Fig. 1b,c and ‘Multiscale graph neural network’ section in Methods). Conceptually, pairs of proteins that physically interact (that is, are connected by edges in input networks) are closely embedded. Similarly, proteins are embedded near their respective cell type contexts while maintaining a substantial distance from unrelated ones. This ensures that interacting proteins within the same cell type context are situated proximally within the embedding space yet are separated from proteins from other cell type contexts. This approach yields an embedding space that accurately represents the intricacies of relationships between proteins, cell types and tissues.

PINNACLE disseminates graph neural network messages between proteins, cell types and tissues using a series of attention mechanisms tailored to each specific node and edge type (‘Multiscale graph neural network’ section in Methods). The protein-level pretraining tasks consider self-supervised link prediction on protein interactions and cell type classification on protein nodes. These tasks enable PINNACLE to sculpt an embedding space that encapsulates the topology of the context-aware protein interaction networks and the cell type identity of the proteins. PINNACLE’s cell type- and tissue-specific pretraining tasks rely exclusively on self-supervised link prediction, facilitating the learning of cellular and tissue organization. The topology of cell types and tissues is imparted to the protein representations through an attention bridge mechanism, effectively enforcing tissue and cellular organization onto the protein representations. PINNACLE’s contextualized protein representations capture the structure of context-aware protein interaction networks. The regional arrangement of these contextualized protein representations in the latent space reflects the cellular and tissue organization represented by the metagraph. This leads to a comprehensive and context-specific representation of proteins within a unified cell type- and tissue-specific framework.

## PINNACLE captures cellular and tissue organization

PINNACLE generates protein representations for each of the 156 cell type contexts spanning 62 tissues of varying hierarchical scales. In total, PINNACLE’s unified multiscale embedding space comprises 394,760 protein representations, 156 cell type representations and 62 tissue representations (Fig. 1a). We show that PINNACLE learns an embedding space where proteins are positioned based on cell type context. We first quantify the spatial enrichment of PINNACLE’s protein embedding regions using a systematic method, SAFE{{cite key="CR31" doi="10.1016/j.cels.2016.04.014" pmid="27237738" label="31." text="Baryshnikova, 2016"}} (‘Spatial enrichment analysis of PINNACLE’s protein embeddings’ section in Methods). PINNACLE’s contextualized protein representations self-organize in PINNACLE’s embedding space as evidenced by the enrichment of spatial embedding regions for protein representations that originate from the same cell type context (significance cutoff *α* = 0.05; Fig. 2 and Extended Data Figs. 3 and 4).Fig. 2Enrichment of PINNACLE’s protein embedding regions.**a**–**f**, Two-dimensional UMAP plots of contextualized protein representations generated by PINNACLE from six different cell type contexts: medullary thymic epithelial cell (**a**), bronchial vessel endothelial cell (**b**), mesenchymal stem cell (**c**), lung microvascular endothelial cell (**d**), kidney epithelial cell (**e**) and fibroblast of breast (**f**). Each dot is a protein representation. Colored dots indicate cell type context regions, and gray dots represent proteins from other cell types. Each protein embedding region is expected to be enriched neighborhoods that are spatially localized according to cell type context. To quantify this, we compute spatial enrichment of each protein embedding region using SAFE{{cite key="CR31" doi="10.1016/j.cels.2016.04.014" pmid="27237738" label="31." text="Baryshnikova, 2016"}} and provide the mean and max neighborhood enrichment scores (NES) and the number of enriched neighborhoods output by the tool (‘Metrics and statistical analyses’ section in Methods and Extended Data Figs. 3 and 4). **g**,**h**, Distribution of the maximum SAFE NES (**g**) and the number of enriched neighborhoods (**h****)** for 156 cell type contexts (each context has a *P* value <0.05; hypergeometric test, adjusted using the Benjamini–Hochberg false discovery rate correction with significance cutoff *α* = 0.05). Ten randomly sampled cell type contexts are annotated, with their maximum SAFE NES or number of enriched neighborhoods in parentheses.

Next, we evaluate embedding regions to confirm that they are separated by cell type and tissue identity by calculating the similarities between protein representations across cell type contexts. Protein representations from the same cell type are more similar than those from different cell types (Fig. 3a). In contrast, a model without cellular or tissue context fails to capture any differences between protein representations across cell type contexts (Fig. 3b). Further, we expect the representations of proteins that act on multiple cell types to be highly dissimilar, reflecting specialized cell type-specific protein functions (Supplementary Note 1). We calculate the similarities of protein representations (that is, cosine similarities of a protein’s representations across cell type contexts) based on the number of cell types in which the protein is active (Extended Data Fig. 5a,b). Representational similarities of proteins negatively correlate with the number of cell types in which they act (Spearman’s *ρ* = −0.9798; *P* < 0.001), and the correlation is weaker in the ablated model with cellular and tissue metagraph turned off (Spearman’s *ρ* = − 0.6334; *P* < 0.001).Fig. 3Evaluation of PINNACLE’s contextual representations.**a**,**b**, Gap between embedding similarities using PINNACLE’s protein representations (**a**) and a noncontextualized model’s protein representations (**b**) on *n* = 394,760 samples (that is, cell type-specific protein representations). Similarities are calculated between pairs of proteins in the same cell type (dark shade of color) or different cell types (light shade of color), and stratified by the compartment from which the cell types are derived. We use the two-sided two-sample Kolmogorov–Smirnov test for goodness of fit. Annotations indicate median values. The noncontextualized model is an ablated version of PINNACLE without any notion of tissue or cell type organization (that is, remove cell type and tissue network and all cell type- and tissue-related components of PINNACLE’s architecture and objective function). The bounds of the box show the quartiles of the data, the center indicates the median value of the data and the whiskers represent the farthest data point within 1.5 × interquartile range. **c**, Embedding distance of PINNACLE’s 62 tissue representations as a function of tissue ontology distance. The gray bars indicate a null distribution (refer to ‘Metrics and statistical analyses’ section in Methods for more details). Both the Spearman correlation (*P* = 1.85 × 10−119) and Kolmogorov–Smirnov (*P* < 0.001) statistical tests are two-sided. The data are represented as mean values with error bars indicating a 95% confidence interval. **d**, Prediction task in which protein representations are optimized to maximize the gap between binding and nonbinding proteins. **e**, Cell type context (provided by PINNACLE) is injected into context-free structure-based protein representations (provided by MaSIF{{cite key="CR3" doi="10.1038/s41592-019-0666-6" pmid="31819266" label="3." text="Gainza, 2019"}}, which learns a protein representation from the protein’s 3D structure) via concatenation to generate contextualized protein representations. Lack of cell type context is defined by an average of PINNACLE’s protein representations. **f**, Comparison of context-free and contextualized representations in differentiating between binding and nonbinding proteins. The scores are computed using cosine similarity on *n* = 22 unique protein pairs (2 binding and 20 nonbinding); since PINNACLE generates multiple representations per protein based on context, there are *n* = 7,956 pairwise computations (180 binding and 7,776 nonbinding) for the contextualized representations. The binding proteins evaluated are PD-1/PD-L1 and B7-1/CTLA-4. Pairwise scores also are calculated for each of these four proteins and proteins that they do not bind with (that is, RalB, RalBP1, EPO, EPOR, C3 and CFH). The gap between the average scores of binding and nonbinding proteins is annotated for context-free and contextualized representations. The significance of the score gaps between binding and nonbinding proteins is measured using a one-sided nonparametric permutation test. The data are represented as mean values with error bars indicating a 95% confidence interval.

We additionally examine whether protein embedding regions are organized by the tissue hierarchy. We leverage PINNACLE’s tissue representations to perform zero-shot retrieval of the tissue hierarchy and then compare tissue ontology distance to tissue embedding distance. Tissue ontology distance is defined as the sum of the shortest path lengths from two tissue nodes to the lowest common ancestor node in the tissue hierarchy, and tissue embedding distance is the cosine distance between the corresponding tissue representations. We expect a positive correlation: the farther apart the nodes are according to the tissue hierarchy, the more dissimilar the tissue representations are. As hypothesized, embedding distances in the latent space and the corresponding distances in the tissue ontology of the same tissues are positively correlated (Spearman’s *ρ* = 0.36; *P* = 1.85 × 10−119; Fig. 3c), and the distribution of tissue embedding distances cannot be attributed to random effects (Kolmogorov–Smirnov two-sided test 0.50; *P* < 0.001). When the tissue ontology is randomly shuffled, the correlation with distances in the embedding space diminishes significantly (Spearman’s *ρ* = 0.005; *P* = 0.349; Fig. 3c). Since PINNACLE uses the metagraph to systematically integrate tissue organization into both cell type and protein representations, it follows that all of PINNACLE’s representations inherently reflect this tissue organization (‘Multiscale graph neural network’ section in Methods and Extended Data Fig. 6).

## PINNACLE enhances 3D structural representations of PPIs

Protein–protein interactions (PPIs) depend on both 3D structure conformations of the proteins{{cite key="CR32" doi="10.1038/s41598-017-07351-0" pmid="28775330" label="32." text="Halakou et al., 2017"}},{{cite key="CR33" doi="10.1016/j.celrep.2015.12.010" pmid="26725117" label="33." text="Chakrabarti, 2016"}} and cell type contexts within which the proteins act{{cite key="CR34" doi="10.1016/j.patter.2020.100153" pmid="33511361" label="34." text="Federico et al., 2021"}}. However, protein representations produced by existing artificial intelligence (AI) models based on 3D molecular structures lack cell type context information. We hypothesize that incorporating cellular context information can better differentiate binding from nonbinding proteins (Fig. 3d). Because 3D structures of molecules (containing precise atom or residue level contact information) provide complementary knowledge to PPI networks (summarizing binary interactions between proteins), we expect that context-aware protein interaction networks can improve the ability to differentiate between binding and nonbinding proteins across different cell types{{cite key="CR35" doi="10.1038/s41576-021-00441-w" pmid="35013567" label="35." text="Braberg et al., 2022"}}. As no large-scale dataset with matched structural biology and genomic readouts currently exists to perform systematic analyses, we focus on PD-1/PD-L1 and B7-1/CTLA-4 interacting proteins, important immune checkpoint protein interactors involved in cancer immunotherapies{{cite key="CR36" doi="10.1038/s41467-020-17670-y" pmid="32732879" label="36." text="Robert, 2020"}}.

We compare contextualized and context-free protein representations for binding proteins (that is, PD-1/PD-L1 and B7-1/CTLA-4) and nonbinding proteins (that is, one of the four binding proteins paired with RalB, RalBP1, EPO, EPOR, C3 or CFH). Cell type context is incorporated into 3D structure-based protein representations{{cite key="CR3" doi="10.1038/s41592-019-0666-6" pmid="31819266" label="3." text="Gainza, 2019"}},{{cite key="CR17" doi="10.1038/s41586-023-05993-x" pmid="37100904" label="17." text="Gainza, 2023"}} by concatenating them with PINNACLE’s protein representation (Fig. 3e and ‘Generating contextualized 3D protein representations’ section in Methods). Context-free protein representations are generated by concatenating 3D structure-based representations{{cite key="CR3" doi="10.1038/s41592-019-0666-6" pmid="31819266" label="3." text="Gainza, 2019"}},{{cite key="CR17" doi="10.1038/s41586-023-05993-x" pmid="37100904" label="17." text="Gainza, 2023"}} with an average of PINNACLE’s protein representations across all cell type contexts (‘Generating contextualized 3D protein representations’ section in Methods). Contextualized representations, resulting from a combination of protein representations based on 3D structure and context-aware PPI networks, give scores (via cosine similarity) for binding and nonbinding proteins of 0.9690 ± 0.0049 and 0.9571 ± 0.0127, respectively. Using PINNACLE’s context-specific protein representations, which have no 3D structure information, binding and nonbinding proteins are scored 0.0385 ± 0.1531 and 0.0218 ± 0.1081, respectively. In contrast, using context-free representations, binding and nonbinding proteins are scored at 0.9789 ± 0.0004 and 0.9742 ± 0.0078, respectively. Further, comparative analysis of the gap in scores between interacting versus noninteracting proteins yields gaps of 0.011 (PD-1/PD-L1) and 0.015 (B7-1/CTLA-4) for PINNACLE’s contextualized representations (*P* = 0.0299; Extended Data Fig. 7), yet only 0.003 (PD-1/PD-L1) and 0.006 (B7-1/CTLA-4) for context-free representations (Fig. 3f and Extended Data Fig. 7). Incorporating information about biological contexts can help better distinguish protein interactions from noninteracting proteins in specific cell types, suggesting that PINNACLE’s contextualized representations can enhance protein representations derived from 3D protein structure modality. Modeling context-dependent interactions involving immune checkpoint proteins can deepen our understanding of how these proteins are used in cancer immunotherapies. Our benchmarking results further suggest that incorporating context can improve 3D structure prediction of protein interactions (Supplementary Note 2).

## Contextual models outperform context-free target prediction

With the representations from PINNACLE infused with cellular and tissue context, we can fine-tune them for downstream tasks (Fig. 1f–h). We hypothesize that PINNACLE’s contextualized latent space can better differentiate between therapeutic targets and proteins with no therapeutic potential than a context-free latent space. Here, we focus on modeling the therapeutic potential of proteins across cell types for therapeutic areas with cell type-specific mechanisms of action (MoA) (Fig. 4). Certain cell types are known to play crucial and distinct roles in the disease pathogenesis of rheumatoid arthritis (RA) and inflammatory bowel disease (IBD) therapeutic areas{{cite key="CR24" doi="10.1016/j.celrep.2019.07.091" pmid="31461658" label="24." text="Lewis, 2019"}},{{cite key="CR37" doi="10.3390/cells7100161" pmid="30304822" label="37." text="Yap, 2018"}}–{{cite key="CR40" doi="10.1056/NEJMra2002697" pmid="33382932" label="40." text="Chang, 2020"}}. There is currently no cure for either type of condition, and the medications prescribed to mitigate the symptoms can lead to undesired side effects{{cite key="CR41" doi="10.1002/jcp.27860" pmid="30536757" label="41." text="Abbasi, 2018"}}. The new generation of therapeutics in development for RA and IBD conditions is designed to target specific cell types so that the drugs maximize efficacy and minimize adverse events (for example, by directly impacting the affected/responsible cells and avoiding off-target effects on other cells){{cite key="CR41" doi="10.1002/jcp.27860" pmid="30536757" label="41." text="Abbasi, 2018"}},{{cite key="CR42" doi="10.1056/NEJMoa2004114" pmid="32668112" label="42." text="42."}}. We adopt PINNACLE models to predict the therapeutic potential of proteins in a cell type-specific manner.Fig. 4Fine-tuning contextualized protein representations for therapeutic target prioritization.**a**, Workflow to curate positive training examples for RA (left) and IBD (right) therapeutic areas. **b**, We construct positive examples by selecting proteins from our protein–protein interaction network (PPIN) that are targeted by compounds that have at least completed phase 2 for treating the therapeutic area of interest. These proteins are deemed safe and potentially efficacious for humans with the disease. We construct negative examples by selecting proteins from our PPIN that do not have associations with the therapeutic area yet have been targeted by at least one existing drug/compound. **c**, Cell type-specific protein interaction networks are embedded by PINNACLE, and fine-tuned for a downstream task. Here, the predictor module (that is, MLP) fine-tunes the (pretrained) contextualized protein representations for predicting whether a given protein is a strong candidate for the therapeutic area of interest. Additional insights of our setup include hypothesizing highly predictive cell types for examining candidate therapeutic targets. **d**,**e**, Benchmarking of context-aware and context-free approaches for RA (**d**) and IBD (**e**) therapeutic areas. Each dot is the performance (averaged across ten random seeds) of protein representations from a given context (that is, cell type context for PINNACLE, context-free global reference protein interaction network for GAT and random walk, and context-free multimodal protein interaction network for BIONIC).

We fine-tune PINNACLE to predict therapeutic targets for RA and IBD diseases. Specifically, we perform binary classification on each contextualized protein representation, where *y* = 1 indicates that the protein is a therapeutic candidate for the given therapeutic area and *y* = 0 otherwise. The ground truth positive examples (where *y* = 1) are proteins targeted by drugs that have at least completed one clinical trial of phase 2 or higher for indications under the therapeutic area of interest, indicating that the drugs are safe and potentially efficacious in an initial cohort of humans (Fig. 4a,b). The negative examples (where *y* = 0) are druggable proteins that have not been studied for the therapeutic area (Fig. 4b and ‘Fine-tuning PINNACLE for context-specific target prioritization’ section in Methods). The binary classification model can be of any architecture; our results for nominating RA and IBD therapeutic targets are generated by a multilayer perceptron (MLP) trained for each therapeutic area (Fig. 4c).

To evaluate PINNACLE’s contextualized protein representations, we compare PINNACLE’s fine-tuned models against three context-free models. We apply a random walk algorithm{{cite key="CR43" pmid="29218874" label="43." text="Agrawal et al., 2018"}} and a graph attention network (GAT){{cite key="CR44" label="44." text="44."}} on the context-free reference protein interaction network. The BIONIC model is a graph convolutional neural network designed for (context-free) multimodal network integration{{cite key="CR15" doi="10.1038/s41592-022-01616-x" pmid="36192463" label="15." text="15."}}.

We find that PINNACLE’s protein representations for all cell type contexts outperform the random walk model for both RA (Fig. 4d) and IBD (Fig. 4e) diseases. Protein representations from 44.9% (70 out of 156) and 37.5% (57 out of 152) cell types outperform the GAT model for RA (Fig. 4d) and IBD (Fig. 4e) diseases, respectively. Although both PINNACLE and BIONIC can integrate the 156 cell type-specific protein interaction networks, PINNACLE’s protein representations outperform BIONIC{{cite key="CR15" doi="10.1038/s41592-022-01616-x" pmid="36192463" label="15." text="15."}} in 18.6% of cell types (29 out of 156) and 8.6% of cell types (13 out of 152) for RA (Fig. 4d) and IBD diseases (Fig. 4e), respectively, highlighting the utility of contextualizing protein representations. PINNACLE outperforms these three context-free models via other metrics for both RA and IBD therapeutic areas (Extended Data Fig. 8). We have confirmed no significant correlation between the node degree of proteins in cell type-specific PPI networks and performance in RA and IBD models (Extended Data Fig. 9a). Additionally, there is only a moderate correlation between PINNACLE’s performance and the enrichment of positive targets in these cell type-specific PPI networks (Extended Data Fig. 9b,c). These findings underscore that PINNACLE’s predictions cannot be solely ascribed to the characteristics of the cell type-specific PPI networks. Benchmarking results indicate combining global reference networks with advanced deep graph representation learning techniques, such as GAT, can yield better predictors than network-based random walk methods alone. Integrative approaches, exemplified by methods such as BIONIC, enhance performance, a finding consistent with the established benefits of data integration. Contextualized learning approaches, such as PINNACLE, have the potential to enhance model performance and enable predictions tailored to specific contexts.

## PINNACLE can nominate targets across cell type contexts

There is existing evidence that drug effects vary with cell type depending on where therapeutic targets are expressed and where proteins act{{cite key="CR45" doi="10.1073/pnas.0502854102" pmid="15939878" label="45." text="Evans, 2005"}}–{{cite key="CR49" doi="10.1186/s40779-022-00393-0" pmid="35729676" label="49." text="49."}}. For instance, CD19-targeting chimeric antigen receptor T cell therapy has been highly effective in treating B cell malignancies yet causes a high incidence of neurotoxicity{{cite key="CR47" doi="10.1016/j.cell.2020.08.022" pmid="32961131" label="47." text="Parker, 2020"}}. A recent study shows that chimeric antigen receptor T cells induce off-target effects by targeting the CD19 expressed in brain mural cells, probably causing the brain barrier leakiness responsible for neurotoxicity{{cite key="CR47" doi="10.1016/j.cell.2020.08.022" pmid="32961131" label="47." text="Parker, 2020"}}. We hypothesize that the predicted protein druggability varies across cell types, and such variations can provide insights into the cell types’ relevance for a therapeutic area.

Among the 156 biological contexts modeled by PINNACLE’s protein representations, we examine the most predictive cell type contexts for nominating therapeutic targets of RA. We find that the most predictive contexts consist of CD4+ helper T cells, CD4+ αβ memory T cells, CD1c+ myeloid dendritic cells, gut endothelial cells and pancreatic acinar cells (Fig. 5a). Immune cells play a significant role in the disease pathogenesis of RA{{cite key="CR37" doi="10.3390/cells7100161" pmid="30304822" label="37." text="Yap, 2018"}},{{cite key="CR38" doi="10.1016/j.celrep.2021.109902" pmid="34706228" label="38." text="38."}}. Since CD4+ helper T cells (PINNACLE-predicted rank 1), CD4+ αβ memory T cells (PINNACLE-predicted rank 2) and CD1c+ myeloid dendritic cells (PINNACLE-predicted rank 3) are immune cells, it is expected that PINNACLE’s protein representations in these contexts achieve high performance in our prediction task. Also, patients with RA often have gastrointestinal (GI) manifestations, whether concomitant GI autoimmune diseases or GI side effects of RA treatment{{cite key="CR50" doi="10.1016/j.rdc.2017.09.005" pmid="29149929" label="50." text="Craig et al., 2018"}}. Pancreatic acinar cells (PINNACLE-predicted rank 5) can behave like inflammatory cells during acute pancreatitis{{cite key="CR51" doi="10.4292/wjgpt.v1.i1.15" pmid="21577290" label="51." text="Dios, 2010"}}, one of the accompanying GI manifestations of RA{{cite key="CR50" doi="10.1016/j.rdc.2017.09.005" pmid="29149929" label="50." text="Craig et al., 2018"}}. In addition to GI manifestations, endothelial dysfunction is commonly detected in patients with RA{{cite key="CR52" doi="10.1155/2016/6813016" pmid="27122657" label="52." text="52."}}. While rare, rheumatoid vasculitis, which affects endothelial cells and is a serious complication of RA, has been found to manifest in the large and small intestines (gut endothelial cell context has PINNACLE-predicted rank 4), liver and gallbladder{{cite key="CR50" doi="10.1016/j.rdc.2017.09.005" pmid="29149929" label="50." text="Craig et al., 2018"}},{{cite key="CR53" doi="10.1093/rheumatology/kem237" pmid="17908700" label="53." text="Parker et al., 2007"}}. Further, many of the implicated cell types for patients with RA (for example, T cells, B cells, natural killer cells, monocytes, myeloid cells and dendritic cells) are highly ranked by PINNACLE{{cite key="CR24" doi="10.1016/j.celrep.2019.07.091" pmid="31461658" label="24." text="Lewis, 2019"}},{{cite key="CR25" doi="10.1038/s41586-023-06708-y" pmid="37938773" label="25." text="Zhang, 2023"}},{{cite key="CR39" doi="10.1038/s42003-022-03050-3" pmid="35149753" label="39." text="39."}} (Supplementary Table 1). Our results suggest that injecting cell type context to protein representations can significantly improve performance in nominating therapeutic targets for RA diseases while potentially revealing the cell types underlying disease processes.Fig. 5Performance of contextualized target prioritization for RA and IBD therapeutic areas.**a**,**d**, Model performance (measured by APR@5) for RA (**a**) and IBD (**d**) therapeutic areas, respectively. APR@K (or Average Precision and Recall at K) is a combination of Precision@K and Recall@K (refer to ‘Metrics and statistical analyses’ section in Methods for more details). Each dot is the performance (averaged across ten random seeds) of PINNACLE’s protein representations from a specific cell type context. The gray and dark-orange lines are the performance of the GAT and BIONIC models, respectively. For each therapeutic area, 22 cell types are annotated and colored by their compartment category. Extended Data Fig. 8 contains model performance measured by APR@10, APR@15 and APR@20 for RA and IBD therapeutic areas. **b**,**c**,**e**,**f**, Selected proteins for RA and IBD therapeutic areas, where the horizontal solid line separates the top and bottom five cell types: two selected proteins, JAK3 (**b**) and IL6R (**c**), that are targeted by drugs that have completed phase IV of clinical trials for treating RA therapeutic area; two selected proteins, ITGA4 (**e**) and PPARG (**f**), that are targeted by drugs that have completed phase IV for treating IBD therapeutic area.

The most predictive cell type contexts for nominating therapeutic targets of IBD are CD4+ αβ memory T cells, enterocytes of epithelium of large intestine, T follicular helper cells, plasmablasts and myeloid dendritic cells (Fig. 5d). The intestinal barrier comprises a thick mucus layer with antimicrobial products, a layer of intestinal epithelial cells and a layer of mesenchymal cells, dendritic cells, lymphocytes and macrophages{{cite key="CR54" doi="10.3748/wjg.v16.i34.4264" pmid="20818809" label="54." text="Roda, 2010"}}. As such, these five cell types are expected to yield high predictive ability. Moreover, many of the implicated cell types for IBD (for example, T cells, fibroblasts, goblet cells, enterocytes, monocytes, natural killer cells, B cells and glial cells) are highly ranked by PINNACLE{{cite key="CR26" doi="10.1016/j.cell.2019.06.029" pmid="31348891" label="26." text="Smillie, 2019"}},{{cite key="CR27" doi="10.1016/j.immuni.2023.01.002" pmid="36720220" label="27." text="27."}},{{cite key="CR55" doi="10.1038/s41591-022-01680-y" pmid="35190725" label="55." text="Uzzan, 2022"}} (Supplementary Table 2). For example, CD4+ T cells are known to be the main drivers of IBD{{cite key="CR56" doi="10.3389/fimmu.2018.01212" pmid="29910812" label="56." text="Imam et al., 2018"}}. They have been found in the peripheral blood and intestinal mucosa of adult and pediatric patients with IBD{{cite key="CR57" doi="10.3389/fimmu.2021.738762" pmid="34707610" label="57." text="Casalegno Garduño et al., 2021"}}. Patients with IBD tend to develop uncontrolled inflammatory CD4+ T cell responses, resulting in tissue damage and chronic intestinal inflammation{{cite key="CR58" doi="10.3390/cells9010110" pmid="31906479" label="58." text="Tindemans et al., 2020"}},{{cite key="CR59" doi="10.1073/pnas.2204269120" pmid="36574662" label="59." text="Yokoi, 2023"}}. Due to the heterogeneity of CD4+ T cells in patients, treatment efficacy can depend on the patient’s subtype of CD4+ T cells{{cite key="CR58" doi="10.3390/cells9010110" pmid="31906479" label="58." text="Tindemans et al., 2020"}},{{cite key="CR59" doi="10.1073/pnas.2204269120" pmid="36574662" label="59." text="Yokoi, 2023"}}. Thus, the highly predictive cell type contexts according to PINNACLE should be further investigated to design safe and efficacious therapies for RA and IBD diseases.

Conversely, we hypothesize that the cell type contexts of protein representations that yield worse performance than the cell type-agnostic protein representations may not have the predictive power (given the current list of targets from drugs that have at least completed phase 2 of clinical trials) for studying the therapeutic effects of candidate targets for RA and IBD therapeutic areas.

In the context-aware model trained to nominate therapeutic targets for RA diseases, the protein representations of duodenum glandular cells, endothelial cells of hepatic sinusoid, myometrial cells and hepatocytes perform worse than the cell type-agnostic protein representations (Fig. 5a). The RA therapeutic area is a group of inflammatory diseases in which immune cells attack the synovial lining cells of joints{{cite key="CR37" doi="10.3390/cells7100161" pmid="30304822" label="37." text="Yap, 2018"}}. Since duodenum glandular cells (PINNACLE-predicted rank 153), endothelial cells of hepatic sinusoid (PINNACLE-predicted rank 126), myometrial cells (PINNACLE-predicted rank 119) and hepatocytes (PINNACLE-predicted rank 116) are neither immune cells nor found in the synovium, these cell type contexts’ protein representations expectedly perform poorly. For IBD diseases, the protein representations of the limbal stem cells, melanocytes, fibroblasts of cardiac tissue, and radial glial cells have worse performance than the cell type-agnostic protein representations (Fig. 5d). The IBD therapeutic area is a group of inflammatory diseases in which immune cells attack tissues in the digestive tract{{cite key="CR40" doi="10.1056/NEJMra2002697" pmid="33382932" label="40." text="Chang, 2020"}}. As limbal stem cells (PINNACLE-predicted rank 152), melanocytes (PINNACLE-predicted rank 147), fibroblasts of cardiac tissue (PINNACLE-predicted rank 135) and radial glial cells (PINNACLE-predicted rank 107) are neither immune cells nor found in the digestive tract, these cell type contexts’ protein representations should also perform worse than context-free representations.

The least predictive cellular contexts in PINNACLE’s models for RA and IBD have no known role in disease, indicating that protein representations from these cell type contexts are poor predictors of RA and IBD therapeutic targets. PINNACLE’s overall improved predictive ability compared to context-free models indicates the importance of understanding cell type contexts where therapeutic targets are expressed and act.

## Predictive cell type contexts reflect MoAs in RA therapies

Recognizing and leveraging the most predictive cell type context for examining a therapeutic area can be beneficial for predicting candidate therapeutic targets{{cite key="CR45" doi="10.1073/pnas.0502854102" pmid="15939878" label="45." text="Evans, 2005"}}–{{cite key="CR49" doi="10.1186/s40779-022-00393-0" pmid="35729676" label="49." text="49."}}. We find that considering only the most predictive cell type contexts can yield significant performance improvements compared to context-free models (Extended Data Fig. 10). We examine cell type contexts selected by PINNACLE as the most predictive for JAK3 and IL6R, two protein targets of RA drugs.

Disease-modifying antirheumatic drugs, such as Janus kinase (JAK) inhibitors (that is, tofacitinib, upadacitinib and baricitinib), are commonly prescribed to patients with RA{{cite key="CR60" doi="10.2147/JIR.S219586" pmid="32982367" label="60." text="60."}},{{cite key="CR61" doi="10.1093/nar/gkaa1027" pmid="33196847" label="61." text="Ochoa, 2020"}}. For JAK3, PINNACLE’s five most predictive cell type contexts are T follicular helper cells, microglial cells, DN3 thymocytes, CD4+ αβ memory T cells and hematopoietic stem cells (Fig. 5b). Since the expression of JAK3 is limited to hematopoietic cells, mutations or deletions in JAK3 tend to cause defects in T cells, B cells and natural killer cells{{cite key="CR62" doi="10.1093/rheumatology/ket466" pmid="24441153" label="62." text="Sonomoto, 2014"}}–{{cite key="CR65" doi="10.3389/fimmu.2022.947636" pmid="36016949" label="65." text="Kotschenreuther et al., 2022"}}. For instance, patients with JAK3 mutations tend to be depleted of T cells{{cite key="CR63" doi="10.3389/fimmu.2019.02590" pmid="31781102" label="63." text="63."}}, and the abundance of T follicular helper cells is highly correlated with RA severity and progression{{cite key="CR66" doi="10.1302/2046-3758.117.BJR-2021-0594.R1" pmid="35775145" label="66." text="Luo, 2022"}}. JAK3 is also highly expressed in double negative (DN) T cells (early stage of thymocyte differentiation){{cite key="CR67" doi="10.1046/j.1365-2249.1997.4001304.x" pmid="9182906" label="67." text="Sharfe et al., 1997"}}, and the levels of DN T cells are higher in synovial fluid than peripheral blood, suggesting a possible role of DN T cell subsets in RA pathogenesis{{cite key="CR68" doi="10.1007/s100670050089" pmid="11206348" label="68." text="Liu, 1999"}}. Lastly, dysregulation of the JAK/STAT pathway, which JAK3 participates in, has pathological implications for neuroinflammatory diseases, a significant component of disease pathophysiology in RA{{cite key="CR69" doi="10.3389/fnins.2014.00357" pmid="25414636" label="69." text="69."}},{{cite key="CR70" doi="10.1177/09727531211070532" pmid="35341232" label="70." text="70."}}.

Tocilizumab and sarilumab are approved by the Food and Drug Administration for treating RA, and target the interleukin six receptor, IL6R{{cite key="CR61" doi="10.1093/nar/gkaa1027" pmid="33196847" label="61." text="Ochoa, 2020"}}. For IL6R, PINNACLE’s five most predictive cellular contexts are classical monocytes, NAMPT neutrophils, intermediate monocytes, mesenchymal stem cells and regulatory T cells (Fig. 5c). IL6R is predominantly expressed on neutrophils, monocytes, hepatocytes, macrophages and some lymphocytes{{cite key="CR71" doi="10.1093/rheumatology/kep329" pmid="19854855" label="71." text="Dayer et al., 2009"}}. IL6R simulates the movement of T cells and other immune cells to the site of infection or inflammation{{cite key="CR72" doi="10.1002/JLB.3MR0621-616RR" pmid="34405445" label="72." text="Xu et al., 2021"}} and affects T cell and B cell differentiation{{cite key="CR71" doi="10.1093/rheumatology/kep329" pmid="19854855" label="71." text="Dayer et al., 2009"}},{{cite key="CR73" doi="10.1038/s41584-020-0419-z" pmid="32327746" label="73." text="Choy, 2020"}}. IL6 acts directly on neutrophils, essential mediators of inflammation and joint destruction in RA, through membrane-bound IL6R{{cite key="CR71" doi="10.1093/rheumatology/kep329" pmid="19854855" label="71." text="Dayer et al., 2009"}}. Experiments on fibroblasts isolated from the synovium of patients with RA show that anti-IL6 antibodies prevented neutrophil adhesion, indicating a promising therapeutic direction for IL6R on neutrophils{{cite key="CR71" doi="10.1093/rheumatology/kep329" pmid="19854855" label="71." text="Dayer et al., 2009"}}. Lastly, mice studies have shown that pretreatment of mesenchymal stem/stromal cells with soluble IL6R can enhance the therapeutic effects of mesenchymal stem/stromal cells in arthritis inflammation{{cite key="CR74" doi="10.1016/j.ebiom.2021.103427" pmid="34161884" label="74." text="Lopez-Santalla et al., 2021"}}.

PINNACLE’s hypotheses to examine JAK3 and IL6R in the highly predictive cell type contexts, according to PINNACLE, to maximize therapeutic efficacy seem to be consistent with their roles in the cell types. It seems that targeting these proteins may directly impact the pathways contributing to the pathophysiology of RA therapeutic areas. Further, our results for IL6R suggest that PINNACLE’s contextualized representations could be leveraged to evaluate potential enhancement in efficacy (for example, targeting multiple points in a pathway of interest).

## Predictive cell type contexts elucidate MoAs in IBD therapies

Like RA, we must understand the cells in which therapeutic targets are expressed and act to maximize the efficacy of targeted IBD therapies{{cite key="CR75" doi="10.1038/s41591-022-02104-7" pmid="36482102" label="75." text="Rood et al., 2022"}}. To support our hypothesis, we evaluate PINNACLE’s predictions for two protein targets of commonly prescribed treatments for IBD diseases: ITGA4 and PPARG.

Vedolizumab and natalizumab target the integrin subunit alpha 4, ITGA4, to treat the symptoms of IBD therapeutic area{{cite key="CR61" doi="10.1093/nar/gkaa1027" pmid="33196847" label="61." text="Ochoa, 2020"}}. PINNACLE’s five most predictive cell type contexts for ITGA4 are regulatory T cells, dendritic cells, myeloid dendritic cells, granulocytes and CD8+ αβ cytotoxic T cells (Fig. 5e). Integrins mediate the trafficking and retention of immune cells to the GI tract; immune activation of integrin genes increases the risk of IBD{{cite key="CR76" doi="10.2147/CEG.S293272" pmid="34466013" label="76." text="Gubatan, 2021"}}. For instance, ITGA4 is involved in homing memory and effector T cells to inflamed tissues, including intestinal and nonintestinal tissues, and imbalances in regulatory and effector T cells may lead to inflammation{{cite key="CR77" doi="10.1002/med.21601" pmid="31215680" label="77." text="Dotan, 2019"}}. Circulating dendritic cells express the gut homing marker encoded by ITGA4; the migration of blood dendritic cells to the intestine allows these dendritic cells to become mature, which leads to gut inflammation and tissue damage, indicating that future studies are warranted to elucidate the functional properties of blood dendritic cells in IBD{{cite key="CR78" doi="10.1136/gut.2004.040360" pmid="15647187" label="78." text="Baumgart, 2005"}}.

Balsalazide and mesalamine are aminosalicylate drugs (disease-modifying antirheumatic drugs) commonly used to treat ulcerative colitis by targeting peroxisome proliferator-activated receptor gamma (PPARG){{cite key="CR61" doi="10.1093/nar/gkaa1027" pmid="33196847" label="61." text="Ochoa, 2020"}},{{cite key="CR79" doi="10.1093/nar/gkx1037" pmid="29126136" label="79." text="79."}}. PINNACLE’s five most predictive cell types for PPARG are paneth cells of the epithelium of large intestines, endothelial cells of the vascular tree, classic monocytes, goblet cells of small intestines and serous cells of epithelium of bronchus (Fig. 5f). PPARG is highly expressed in the GI tract, higher in the large intestine (for example, colonic epithelial cells) than the small intestine{{cite key="CR80" doi="10.1155/2012/620839" pmid="22997506" label="80." text="80."}}–{{cite key="CR82" doi="10.1016/j.dld.2018.04.016" pmid="29891333" label="82." text="Zhao et al., 2018"}}. In patients with ulcerative colitis, PPARG is often substantially downregulated in their colonic epithelial cells{{cite key="CR82" doi="10.1016/j.dld.2018.04.016" pmid="29891333" label="82." text="Zhao et al., 2018"}}. PPARG promotes enterocyte development{{cite key="CR83" doi="10.3389/fimmu.2019.01070" pmid="31139192" label="83." text="83."}} and intestinal mucus integrity by increasing the abundance of goblet cells{{cite key="CR82" doi="10.1016/j.dld.2018.04.016" pmid="29891333" label="82." text="Zhao et al., 2018"}}. Further, PPARG activation can inhibit endothelial inflammation in vascular endothelial cells{{cite key="CR84" doi="10.1161/CIRCRESAHA.107.164384" pmid="18276926" label="84." text="Duan et al., 2008"}},{{cite key="CR85" doi="10.1155/2016/8492353" pmid="28053991" label="85." text="85."}}, which is significant due to the importance of vascular involvement in IBD{{cite key="CR86" doi="10.1155/2015/970890" pmid="26839731" label="86." text="86."}}. Additionally, PPARG agonists have been shown to act as negative regulators of monocytes and macrophages, which can inhibit the production of proinflammatory cytokines{{cite key="CR87" doi="10.3389/fphar.2023.1254317" pmid="37701041" label="87." text="87."}}. Intestinal mononuclear phagocytes, such as monocytes, play a major role in maintaining epithelial barrier integrity and fine-tuning mucosal immune system responsiveness{{cite key="CR88" doi="10.3389/fimmu.2020.00410" pmid="32256490" label="88." text="Caër et al., 2020"}}. Studies show that newly recruited monocytes in inflamed intestinal mucosa drive the immunopathogenesis of IBD, suggesting that blocking monocyte recruitment to the intestine could be one avenue for therapeutic development{{cite key="CR88" doi="10.3389/fimmu.2020.00410" pmid="32256490" label="88." text="Caër et al., 2020"}}. Lastly, PPARG is found to regulate mucin and inflammatory factors in bronchial epithelial cells{{cite key="CR89" doi="10.4049/jimmunol.1800649" pmid="30061200" label="89." text="Lakshmi et al., 2018"}}. Given the pulmonary complications of IBD, PPARG could be a promising target to investigate for treating IBD and pulmonary symptoms{{cite key="CR90" doi="10.1016/j.chpulm.2023.100018" pmid="42548539" label="90." text="Ghosh, 2023"}}. The predictive power of cell type contexts to examine ITGA4 and PPARG, according to PINNACLE, for IBD therapeutic development is thus well supported.

## Discussion

PINNACLE is a flexible geometric deep learning approach for contextualized prediction in user-defined biological contexts. Integrating single-cell transcriptomic atlases with the protein interactome, cell type interactions, and tissue hierarchy, PINNACLE produces latent protein representations specialized to biological contexts. PINNACLE’s protein representations capture cellular and tissue organization spanning 156 cell types and 62 tissues of varying hierarchical scales. In addition to multimodal data integration, a pretrained PINNACLE model generates protein representations that can be used for downstream prediction on tasks where cell type dependencies and cell type-specific mechanisms are relevant.

One limitation of the study is the use of the human protein interactome, which is not measured in a cell type-specific manner{{cite key="CR91" doi="10.1038/s41586-020-2188-x" pmid="32296183" label="91." text="Luck, 2020"}}. No systematic measurements of protein interactions across cell types exist. We create cell type-specific protein interaction networks by overlaying single-cell measurements on the protein interaction network, leveraging previously validated techniques for the reconstruction of cell type-specific interactomes at single-cell resolution{{cite key="CR14" doi="10.1016/j.cels.2019.10.007" pmid="31786210" label="14." text="Mohammadi et al., 2019"}} and conducting sensitivity network analyses to confirm the validity of the networks used to train PINNACLE models (Extended Data Figs. 2 and 3). This approach enriches networks for cell type-relevant proteins (Extended Data Fig. 2). The resulting networks may contain false-positive protein interactions (for example, proteins that interact in the reference protein interaction network but do not interact in a specific cell type) and false-negative protein interactions (for example, proteins that interact only within a particular cell type context that has not yet been measured). PINNACLE does not currently model proteins that may play a role in the cell type yet are unaffected by cell type specificity. Nevertheless, strong performance gains of PINNACLE over context-free models indicate the importance of contextualized prediction and suggest a direction to enhance existing analyses on protein interaction networks{{cite key="CR4" doi="10.1038/nrg2918" pmid="21164525" label="4." text="Barabási et al., 2010"}},{{cite key="CR6" doi="10.1073/pnas.2025581118" pmid="33906951" label="6." text="6."}},{{cite key="CR7" doi="10.1096/fj.202201683R" pmid="36468661" label="7." text="7."}}.

We can leverage and extend PINNACLE in many ways. PINNACLE can accommodate and supplement diverse data modalities. We developed PINNACLE models using Tabula Sapiens{{cite key="CR20" doi="10.1126/science.abl4896" pmid="35549404" label="20." text="20."}}, a molecular reference atlas comprising almost 500,000 cells from 24 distinct tissues and organs. However, since the tissues and cell types associated with specific diseases may not be entirely represented in the atlas of healthy human subjects, we anticipate that our predictive power may be limited. Tabula Sapiens does not include synovial tissues associated with RA disease progression{{cite key="CR25" doi="10.1038/s41586-023-06708-y" pmid="37938773" label="25." text="Zhang, 2023"}},{{cite key="CR39" doi="10.1038/s42003-022-03050-3" pmid="35149753" label="39." text="39."}}, but these can be found in synovial RA atlases{{cite key="CR92" label="92." text="92."}} and stromal cells obtained from individuals with chronic inflammatory diseases{{cite key="CR93" doi="10.1016/j.medj.2022.05.002" pmid="35649411" label="93." text="93."}}. To enhance the predictive ability of PINNACLE models, they can be trained on disease-specific or perturbation-specific networks. In this study, PINNACLE representations capture physical interactions between proteins at the cell type level (Supplementary Note 3); PINNACLE can also be applied to cell type-specific protein networks created from other modalities, such as cell type-specific gene expression networks{{cite key="CR94" doi="10.1073/pnas.2115601119" pmid="34930827" label="94." text="94."}}. We show that PINNACLE’s representations can supplement protein representations generated from other data modalities, including protein 3D structure surfaces{{cite key="CR3" doi="10.1038/s41592-019-0666-6" pmid="31819266" label="3." text="Gainza, 2019"}},{{cite key="CR17" doi="10.1038/s41586-023-05993-x" pmid="37100904" label="17." text="Gainza, 2023"}}. While this study focuses on protein-coding genes, information on protein isoforms and differential information, such as alternative splicing or allosteric changes, can be used with PINNACLE when such data are broadly available. In addition to prioritizing candidate therapeutic targets, PINNACLE’s representations can be fine-tuned to identify populations of cells with specific characteristics, such as drug resistance{{cite key="CR95" doi="10.1158/0008-5472.CAN-19-0122" pmid="31289135" label="95." text="Prieto-Vila, 2019"}}, adverse drug events{{cite key="CR96" doi="10.1093/nar/gkab897" pmid="34634794" label="96." text="96."}} or disease progression biomarkers{{cite key="CR97" doi="10.1038/s41467-023-35832-6" pmid="36720863" label="97." text="97."}}. Lastly, to move toward a ‘lab-in-the-loop’ framework, where computational and experimental scientists can iteratively refine the machine learning model and validate hypotheses via experiments, recent techniques on conformal prediction{{cite key="CR98" label="98." text="98."}} and evidential layers can be integrated with PINNACLE to quantify the uncertainty of model outputs.

Protein representation learning models are context-free and are limited in analyzing protein phenotypes that are resolved by contexts and vary with cell types and tissues. To address this limitation, we introduce PINNACLE that produces protein representations tailored to cell type contexts. We demonstrate that contextual learning can provide a more comprehensive understanding of protein roles across cell type contexts{{cite key="CR99" doi="10.1038/s41551-022-00997-w" pmid="36564627" label="99." text="99."}}. As experimental technologies advance, it is becoming feasible to generate adaptive protein representations across cell type contexts and leverage contextualized representations to predict cell type-specific protein functions and nominate therapeutic candidates at the cell type level. Looking to the future, understanding protein functions and developing molecular therapies will require a comprehensive understanding of the roles that proteins have in different cell types and the interactions between proteins across diverse cell type contexts{{cite key="CR100" doi="10.3389/fimmu.2021.702636" pmid="34322133" label="100." text="100."}}. Approaches like PINNACLE can help realize this potential by generating contextualized protein representations, which can then be used to predict cell type-specific protein functions and identify therapeutic targets at the cellular level.

## Methods

The Methods describe (1) the curation of datasets, (2) the construction and representation of multiscale single-cell networks, (3) PINNACLE multiscale graph neural network, (4) the fine-tuning of PINNACLE for target prioritization and (5) the metrics and statistical analyses used.

## Datasets

## Reference human physical protein interaction network

Our reference PPI network is the union of physical multivalidated interactions from BioGRID{{cite key="CR101" doi="10.1093/nar/gky1079" pmid="30476227" label="101." text="101."}},{{cite key="CR102" doi="10.1093/nar/gkj109" pmid="16381927" label="102." text="102."}}, the Human Reference Interactome (HuRI){{cite key="CR91" doi="10.1038/s41586-020-2188-x" pmid="32296183" label="91." text="Luck, 2020"}} and Menche et al.{{cite key="CR103" doi="10.1126/science.1257601" pmid="25700523" label="103." text="Menche, 2015"}} with 15,461 nodes and 207,641 edges. Different sources of PPI have their own methods of curating and validating physical interactions between proteins. BioGRID, HuRI and Menche et al. are PPI networks from three well-cited publications and databases regarding human protein interactions. By joining the three networks, we construct a comprehensive global PPI network for our analysis.

## Multiorgan, single-cell transcriptomic atlas of humans

We leverage Tabula Sapiens{{cite key="CR20" doi="10.1126/science.abl4896" pmid="35549404" label="20." text="20."}} data source as our multiorgan, single-cell transcriptomic atlas of humans. The data consists of 15 donors, with 59 specimens total. There are 483,152 cells after quality control, of which 264,824 are immune cells, 104,148 are epithelial cells, 31,691 are endothelial cells and 82,478 are stromal cells. The cells correspond to 177 unique cell ontology classes.

## Construction of multiscale networks

Our multiscale networks comprises protein–protein physical interactions, cell type-to-cell type communication, cell type-to-tissue relationships and tissue–tissue hierarchy.

## Cell type-specific protein interaction networks

For each cell type, we create a cell type-specific network that represents the physical interactions between proteins (or genes) that are probably expressed in the cell type. Intuitively, our approach identifies genes significantly expressed in a given cell type with respect to the rest of the cells in the dataset. Concretely, we use the processed Tabula Sapiens count matrix to calculate the average expression of each gene in a cell type of interest and the average expression of the corresponding gene in all other cells. Then, we use the Wilcoxon rank-sum test on the two sets of average gene expression. From the resulting ranked list of genes based on activation, we filter for the top *K* most activated genes. We repeat these two steps *N* times and filter for genes that appear in at least 90% of iterations. Finally, we extract these genes’ corresponding proteins from the global protein interaction network and take only the largest connected component. To ensure high-quality representations of cell types in our networks, we keep networks with at least 1,000 proteins. We do not perform subsampling of cells (that is, sample the same number of cells per cell type) to minimize information loss for constructing protein interaction networks (Extended Data Fig. 2). Limitations are described in Discussion.

## Cell type and tissue relationships in the metagraph

We identify interactions between cell types based on LR expression using the CellPhoneDB{{cite key="CR104" doi="10.1038/s41596-020-0292-x" pmid="32103204" label="104." text="104."}} tool and database. An edge between a pair of cell types indicates that CellphoneDB predicts at least one significantly expressed LR pair (with a *P* value less than 0.001) between them. As recommended by CellPhoneDB, cells are subsampled before running the algorithm, which uses geometric sketching{{cite key="CR105" doi="10.1016/j.cels.2019.05.003" pmid="31176620" label="105." text="105."}} to efficiently sample a small representative subset of cells from massive datasets while preserving biological complexity. We choose to subsample 25% of cells and run CellPhoneDB for 100 iterations. We determine cell type–tissue relationships and extract tissue–tissue relationships using Tabula Sapiens meta-data. For relationships between cell types and tissues, we draw edges between cell types and the tissue that the cells were taken from. For tissue–tissue relationships, we select the nodes corresponding to the tissues where samples were taken from and all parent nodes up to the root of the BRENDA tissue ontology{{cite key="CR106" doi="10.1093/nar/gkq968" pmid="21030441" label="106." text="106."}}. We perform sensitivity and ablation analyses on different components of the metagraph (Supplementary Tables 3–5).

## Final dataset

We have 156 cell type-specific protein interaction networks, which have, on average, 2,530 ± 677 proteins per network. The number of unique proteins across all cell type-specific protein interaction networks is 13,643 of the 15,461 proteins in the global reference protein interaction network. In the metagraph, we have 62 tissues (nodes), and 24 are directly connected to cell types. There are 3,567 cell–cell interactions, 372 cell–tissue edges and 79 tissue–tissue edges.

## Multiscale graph neural network

## Overview

PINNACLE performs biologically informed message passing through proteins, cell types and tissues to learn cell type-specific protein representations, cell type representations and tissue representations in a unified multiscale embedding space. Specifically, PINNACLE traverses through protein–protein physical interactions in each cell type-specific PPI network, cell type–cell type communication, cell type–tissue relationships and tissue–tissue hierarchy with an attention mechanism over individual nodes and edge types. Its objective function is designed and optimized for learning the topology across biological scales, from proteins to cell types to tissues. The resulting embeddings from PINNACLE can be visualized and manipulated for hypothesis-driven interrogation and fine-tuned for diverse downstream biomedical prediction tasks.

## Problem formulation

Let \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{\mathcal{G}}}}=\{{G}_{1},\ldots ,{G}_{| {{{\mathcal{C}}}}| }\}G={G1,…,G∣C∣} be a set of cell type-specific PPI networks, where \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{\mathcal{C}}}}C is a set of unique cell types. Each \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {G}_{{c}_{i}}=({V}_{{c}_{i}},{E}_{{c}_{i}})Gci=(Vci,Eci) consists of a set of nodes \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {V}_{{c}_{i}}Vci and edges \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {E}_{{c}_{i}}Eci for a given cell type \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {c}_{i}\in {{{\mathcal{C}}}}ci∈C specific PPI network. Their nodes \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 u,v\in {V}_{{c}_{i}}u,v∈Vci are proteins, and edges \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {e}_{u,v}^{{{{\rm{PP}}}}}\in {E}_{{c}_{i}}eu,vPP∈Eci are physical PPIs (denoted with PP in superscript). Cell types and tissues form a network, referred to as a metagraph. The metagraph’s set of nodes comprises cell types \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {c}_{i}\in {{{\mathcal{C}}}}ci∈C and tissues \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {t}_{i}\in {{{\mathcal{T}}}}ti∈T. The types of edges are cell type-cell type interactions (denoted with CC in superscript) \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {e}_{{c}_{i},{c}_{j}}^{{{{\rm{CC}}}}}eci,cjCC between any pair of cell types \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {c}_{i},{c}_{j}\in {{{\mathcal{C}}}}ci,cj∈C; cell type-tissue associations (denoted with CT in superscript) \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {e}_{{c}_{i},{t}_{i}}^{{{{\rm{CT}}}}}eci,tiCT between any pair of cell type \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {c}_{i}\in {{{\mathcal{C}}}}ci∈C and tissue \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {t}_{i}\in {{{\mathcal{T}}}}ti∈T; and tissue–tissue relationships (denoted with TT in superscript) \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {e}_{{t}_{i},{t}_{j}}^{{{{\rm{TT}}}}}eti,tjTT between any pair of tissues \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {t}_{i},{t}_{j}\in {{{\mathcal{T}}}}ti,tj∈T.

## Protein-level attention with cell type specificity

For each cell type-specific PPI network \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\mathcal{G}}}}}_{{c}_{i}}Gci, we leverage protein-level attention to learn cell type-specific embeddings of proteins. Intuitively, protein-level attention learns which neighboring nodes are probably most important for characterizing a particular cell type’s protein. As such, each cell type-specific protein interaction network has its own cell type-specific set of learnable parameters. Concretely, at each layer-wise update of layer *l*, the node-level attention learns the importance *α**u*,*v* of protein *u* to its neighboring protein *v* in a given cell type \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {c}_{i}\in {{{\mathcal{C}}}}ci∈C:1\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\bf{h}}}}}_{u}^{{{{\rm{PP}}}}}\leftarrow {{{\rm{AGG}}}}\left(\sigma \left(\sum_{v\in {{{{\mathcal{N}}}}}_{u}}{\alpha }_{u,v}{{{{W}}}}^{{{{\rm{PP}}}}}{{{{\bf{h}}}}}_{v}^{{{{\rm{PP}}}}}\right)\right)huPP←AGGσ∑v∈Nuαu,vWPPhvPPwhere AGG is an aggregation function (that is, concatenation across *K* attention heads), *σ* is the nonlinear activation function (that is, ReLU), \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\mathcal{N}}}}}_{u}Nu is the set of neighbors for *u* (including itself via self-attention), *α**u*,*v* is an attention mechanism defined as \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\alpha }_{u,v}=\frac{\exp (\sigma ({{{{\bf{a}}}}}^{T}\cdot [{{{{\bf{h}}}}}_{u}\parallel {{{{\bf{h}}}}}_{v}]))}{{\sum }_{v\in {{{{\mathcal{N}}}}}_{u}}\exp (\sigma ({{{{\bf{a}}}}}^{T}\cdot [{{{{\bf{h}}}}}_{u}\parallel {{{{\bf{h}}}}}_{v}]))}αu,v=exp(σ(aT⋅[hu∥hv]))∑v∈Nuexp(σ(aT⋅[hu∥hv])) between a pair of interacting proteins from a specific cell type, *W*PP is a PP-specific transformation matrix to project the features of protein *u* in its cell type-specific protein interaction network, and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\bf{h}}}}}_{v}^{{{{\rm{PP}}}}}hvPP is the previous layer’s cell type-specific embedding for protein *v*. Practically, we leverage the attention function in graph attention neural networks (that is, GATv2){{cite key="CR44" label="44." text="44."}}. Proteins of the same identity are initialized with the same random Gaussian vector to maintain their identity during training.

## Metagraph-level attention on cellular interactions and tissue hierarchy

For the metagraph, we use node-level and edge-level attention to learn which neighboring nodes and edge types are probably most important for characterizing the target node (that is, the node of interest). Intuitively, to learn an embedding for a specific cell type or tissue, we evaluate the informativeness of each direct cell type or tissue neighbor, as well as the relationship type between the cell type or tissue and their neighbors (for example, parent–child tissue relationship, tissue from which a cell type is found, and cell type with which the cell type of interest communicates with).

Concretely, at each layer *l* of PINNACLE, the embeddings of a cell type \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {c}_{i}\in {{{\mathcal{C}}}}ci∈C are the result of aggregating (via function AGG) the embeddings (\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\bf{h}}}}}_{c}^{{{{\rm{CC}}}}}hcCC and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\bf{h}}}}}_{t}^{{{{\rm{CT}}}}}htCT) of its direct cell type neighbor *c* and tissue neighbor *t* that are projected via edge-type-specific transformation matrices (*W*CC and *W*CT) and weighted by learned attention weights (\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\alpha }_{{c}_{i},c}αci,c and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\alpha }_{{c}_{i},t}αci,t respectively):2\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\bf{h}}}}}_{{c}_{i}}^{{{{\rm{CC}}}}}\leftarrow {{{\rm{AGG}}}}\left(\sigma \left(\sum_{c\in {{{{\mathcal{N}}}}}_{{c}_{i}}}{\alpha }_{{c}_{i},c}{{{{W}}}}^{{{{\rm{CC}}}}}{{{{\bf{h}}}}}_{c}^{{{{\rm{CC}}}}}\right)\right)hciCC←AGG(σ(∑c∈Nciαci,cWCChcCC))3\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\bf{h}}}}}_{{c}_{i}}^{{{{\rm{CT}}}}}\leftarrow {{{\rm{AGG}}}}\left(\sigma \left(\sum_{t\in {{{{\mathcal{N}}}}}_{{c}_{i}}}{\alpha }_{{c}_{i},t}{{{{W}}}}^{{{{\rm{CT}}}}}{{{{\bf{h}}}}}_{t}^{{{{\rm{CT}}}}}\right)\right)hciCT←AGG(σ(∑t∈Nciαci,tWCThtCT))The embeddings generated from separately propagating messages through cell type–cell type edges or cell type–tissue edges are combined using learned attention weights *β*CC and *β*CT, respectively.4\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\bf{h}}}}}_{{c}_{i}}={\beta }^{{{{\rm{CC}}}}}{{{{\bf{h}}}}}_{{c}_{i}}^{{{{\rm{CC}}}}}+{\beta }^{{{{\rm{CT}}}}}{{{{\bf{h}}}}}_{{c}_{i}}^{{{{\rm{CT}}}}}hci=βCChciCC+βCThciCT

Similarly, the embeddings of a tissue \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {t}_{i}\in {{{\mathcal{T}}}}ti∈T are the result of aggregating (via function AGG) the embeddings (\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\bf{h}}}}}_{t}^{{{{\rm{TT}}}}}htTT and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\bf{h}}}}}_{c}^{{{{\rm{TC}}}}}hcTC) of its direct tissue neighbor *t* and cell type neighbor *c* that are projected via edge-type-specific transformation matrices (*W*TT and *W*TC) and weighted by learned attention weights (\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\alpha }_{{t}_{i},t}αti,t and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\alpha }_{{t}_{i},c}αti,c respectively).5\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\bf{h}}}}}_{{t}_{i}}^{{{{\rm{TT}}}}}\leftarrow {{{\rm{AGG}}}}\left(\sigma \left(\sum_{t\in {{{{\mathcal{N}}}}}_{{t}_{i}}}{\alpha }_{{t}_{i},t}{{{{W}}}}^{{{{\rm{TT}}}}}{{{{\bf{h}}}}}_{t}^{{{{\rm{TT}}}}}\right)\right)htiTT←AGG(σ(∑t∈Ntiαti,tWTThtTT))6\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\bf{h}}}}}_{{t}_{i}}^{{{{\rm{TC}}}}}\leftarrow {{{\rm{AGG}}}}\left(\sigma \left(\sum_{c\in {{{{\mathcal{N}}}}}_{{t}_{i}}}{\alpha }_{{t}_{i},c}{{{{W}}}}^{{{{\rm{TC}}}}}{{{{\bf{h}}}}}_{c}^{{{{\rm{TC}}}}}\right)\right)htiTC←AGG(σ(∑c∈Ntiαti,cWTChcTC))The embeddings generated from separately propagating messages through tissue–tissue edges or tissue–cell type edges are combined using learned attention weights *β*TT and *β*TC, respectively.7\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\bf{h}}}}}_{{t}_{i}}={\beta }^{{{{\rm{TT}}}}}{{{{\bf{h}}}}}_{{t}_{i}}^{{{{\rm{TT}}}}}+{\beta }^{{{{\rm{TC}}}}}{{{{\bf{h}}}}}_{{t}_{i}}^{{{{\rm{TC}}}}}hti=βTThtiTT+βTChtiTCFor the node-level attention mechanisms (equations (2), (3), (5) and (6)), AGG is an aggregation function (that is, concatenation across *K* attention heads), *σ* is the nonlinear activation function (that is, ReLU), \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\mathcal{N}}}}}_{{c}_{i}}Nci and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\mathcal{N}}}}}_{{t}_{i}}Nti are the sets of neighbors for *c**i* and *t**i* respectively (includes itself via self-attention), *W*CC, *W*CT, *W*TC and *W*TT are edge-type-specific transformation matrices to project the features of a given target node, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\bf{h}}}}}_{c}^{{{{\rm{CC}}}}}hcCC, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\bf{h}}}}}_{t}^{{{{\rm{CT}}}}}htCT, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\bf{h}}}}}_{t}^{{{{\rm{TT}}}}}htTT and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\bf{h}}}}}_{c}^{{{{\rm{TC}}}}}hcTC are the previous layer’s embedding for *c* given the edge type CC, *t* given the edge type CT, *t* given the edge type TT, and *c* given the edge type TC, respectively. Practically, we leverage the attention function in graph attention neural networks (that is, GATv2){{cite key="CR44" label="44." text="44."}}. Finally, the node-level attention mechanism for a given source node *u* and edge type *r* is \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\alpha }_{u,v}^{r}=\frac{\exp (\sigma ({{{{\bf{a}}}}}_{r}^{T}\cdot [{{{{\bf{h}}}}}_{u}\parallel {{{{\bf{h}}}}}_{v}]))}{{\sum }_{v\in {{{{\mathcal{N}}}}}_{u}}\exp (\sigma ({{{{\bf{a}}}}}_{r}^{T}\cdot [{{{{\bf{h}}}}}_{u}\parallel {{{{\bf{h}}}}}_{v}]))}αu,vr=exp(σ(arT⋅[hu∥hv]))∑v∈Nuexp(σ(arT⋅[hu∥hv])). For the attention mechanisms over edge types (equations (4) and (7)), \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\beta }^{r}=\frac{\exp ({m}_{r})}{{\sum }_{r\in R}\exp ({m}_{r})}βr=exp(mr)∑r∈Rexp(mr) such that \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {m}_{r}={\sum }_{u\in {V}_{q}}{{{{\bf{s}}}}}^{T}\cdot \tanh ({{{M}}}\cdot {\bf{h}}_{u}^{r}+{{{\bf{b}}}})mr=∑u∈VqsT⋅tanh(M⋅hur+b) where *V**q* is the set of nodes in the metagraph, **s** is the attention vector, *M* is the weight matrix and **b** is the bias vector. These parameters are shared for all edge types in the metagraph.

## Bridge between protein and cell type embeddings

Using a pooling mechanism, we bridge cell type-specific protein embeddings with their corresponding cell type embeddings. We initialize cell type embeddings by taking the average of their proteins’ embeddings: \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\bf{h}}}}}_{{c}_{i}}=\frac{1}{| {V}_{{c}_{i}}| }{\sum }_{u\in {V}_{{c}_{i}}}{{{{\bf{h}}}}}_{u}hci=1∣Vci∣∑u∈Vcihu, where **h***u* is the embedding of protein node \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 u\in {V}_{{c}_{i}}u∈Vci in the PPI subnetwork for cell type *c**i*. Similarly, we initialize tissue embeddings by taking the average of their neighbors: \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\bf{h}}}}}_{{t}_{i}}=hti=\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \frac{1}{| {{{{\mathcal{N}}}}}_{{t}_{i}}| }\left({\sum }_{t\in {{{{\mathcal{N}}}}}_{{t}_{i}}}{{{{\bf{h}}}}}_{t}+{\sum }_{c\in {{{{\mathcal{N}}}}}_{{t}_{i}}}{{{{\bf{h}}}}}_{c}\right)1∣Nti∣∑t∈Ntiht+∑c∈Ntihc, where **h***t* and **h***c* are the embeddings of tissue node *t* and cell type node *c*, respectively, in the immediate neighborhood of source tissue node *t**i*. At each layer *l* > 0, we learn the importance \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\gamma }_{{c}_{i},u}γci,u of node \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 u\in {V}_{{c}_{i}}u∈Vci to cell type *c**i* such that8\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\bf{h}}}}}_{{c}_{i}}\leftarrow {{{{\bf{h}}}}}_{{c}_{i}}+{{{\rm{AGG}}}}\left(\sigma \left(\sum_{u\in {V}_{{c}_{i}}}{\gamma }_{{c}_{i},u}{{{{\bf{h}}}}}_{u}\right)\right).hci←hci+AGGσ∑u∈Vciγci,uhu.After propagating cell type and tissue information in the metagraph (namely equations (2)–(6)), we apply \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\gamma }_{{c}_{i},u}γci,u to the cell type embedding of *c**i* such that9\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\bf{h}}}}}_{u}\leftarrow {{{{\bf{h}}}}}_{u}+{\gamma }_{{c}_{i},u}{{{{\bf{h}}}}}_{{c}_{i}}.hu←hu+γci,uhci.Intuitively, we are imposing the structure of the metagraph onto the PPI subnetworks based on a protein’s importance to its corresponding cell type’s identity.

## Overall objective function of PINNACLE

PINNACLE is optimized for three biological scales: protein, cell type and tissue level. Concretely, the loss function \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{\mathcal{L}}}}L has three components corresponding to each biological scale:10\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{\mathcal{L}}}}={{{{\mathcal{L}}}}}_{{\mathrm{protein}}}+(1-\theta )({{{{\mathcal{L}}}}}_{{\mathrm{celltype}}}+{{{{\mathcal{L}}}}}_{{\mathrm{tissue}}}),L=Lprotein+(1−θ)(Lcelltype+Ltissue),where \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\mathcal{L}}}}}_{{\mathrm{protein}}}Lprotein, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\mathcal{L}}}}}_{{\mathrm{celltype}}}Lcelltype and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\mathcal{L}}}}}_{{\mathrm{tissue}}}Ltissue minimize the loss from protein-level predictions, cell type-level predictions and tissue-level predictions, respectively. *θ* is a tunable parameter with a range of 0 and 1 that scales the contribution of the link prediction loss of the metagraph relative to that of the PPIs. At the protein level, we consider two aspects: prediction of PPIs at each cell type-specific PPI network (\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\mathcal{L}}}}}_{{\mathrm{ppi}}}Lppi) and prediction of cell type identity of each protein (\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\mathcal{L}}}}}_{{\mathrm{celltypeid}}}Lcelltypeid). The contribution of the latter is scaled by *λ*, which is a tunable parameter with a range of 0 and 1.11\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\mathcal{L}}}}}_{{\mathrm{protein}}}=\theta {{{{\mathcal{L}}}}}_{{\mathrm{ppi}}}+\lambda\, {{{{\mathcal{L}}}}}_{{\mathrm{celltypeid}}}Lprotein=θLppi+λLcelltypeidIntuitively, we aim to simultaneously learn the topology of each cell type-specific PPI network (that is, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\mathcal{L}}}}}_{{\mathrm{ppi}}}Lppi) and the nuanced differences between proteins activated in different cell types. Specifically, we use binary cross-entropy to minimize the error of predicting positive and negative PPIs in each cell type-specific PPI network12\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\mathcal{L}}}}}_{{\mathrm{ppi}}}=\sum_{{c}_{i}\in {{{\mathcal{C}}}}}\sum_{u,v\in {V}_{{c}_{i}}}{y}_{u,v}\log (\;{\hat{y}}_{u,v})+(1-{y}_{u,v})\log (1-{\hat{y}}_{u,v})Lppi=∑ci∈C∑u,v∈Vciyu,vlog(y^u,v)+(1−yu,v)log(1−y^u,v)and center loss{{cite key="CR107" label="107." text="107."}} for discriminating between protein embeddings **z***u* from different cell types, represented by embeddings denoted as \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\bf{z}}}}}_{{c}_{i}}zci.13\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\mathcal{L}}}}}_{{\mathrm{celltypeid}}}=\sum_{{c}_{i}\in {{{\mathcal{C}}}}}\sum_{u\in {V}_{{c}_{i}}}| | {{{{\bf{z}}}}}_{u}-{{{{\bf{z}}}}}_{{c}_{i}}| {| }_{2}^{2}Lcelltypeid=∑ci∈C∑u∈Vci∣∣zu−zci∣∣22At the cell type level, we use binary cross-entropy to minimize the error of predicting cell type–cell type interactions and cell type–tissue relationships:14\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\mathcal{L}}}}}_{{\mathrm{celltype}}}={{{{\mathcal{L}}}}}_{{\mathrm{celltype}}}^{{{{\rm{CC}}}}}+{{{{\mathcal{L}}}}}_{{\mathrm{celltype}}}^{{{{\rm{CT}}}}}Lcelltype=LcelltypeCC+LcelltypeCTsuch that15\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\mathcal{L}}}}}_{{\mathrm{celltype}}}^{{{{\rm{CC}}}}}=\sum_{{c}_{i},{c}_{j}\in {{{\mathcal{C}}}}}\;{y}_{{c}_{i},{c}_{\!j}}\log (\;{\hat{y}}_{{c}_{i},{c}_{\!j}})+(1-{y}_{{c}_{i},{c}_{\!j}})\log (1-{\hat{y}}_{{c}_{i},{c}_{\!j}})LcelltypeCC=∑ci,cj∈Cyci,cjlog(y^ci,cj)+(1−yci,cj)log(1−y^ci,cj)16\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\mathcal{L}}}}}_{{\mathrm{celltype}}}^{{{{\rm{CT}}}}}=\sum_{{c}_{i}\in {{{\mathcal{C}}}}}\sum_{{t}_{k}\in {{{\mathcal{T}}}}}\;{y}_{{c}_{i},{t}_{k}}\log (\;{\hat{y}}_{{c}_{i},{t}_{k}})+(1-{y}_{{c}_{i},{t}_{k}})\log (1-{\hat{y}}_{{c}_{i},{t}_{k}}).LcelltypeCT=∑ci∈C∑tk∈Tyci,tklog(y^ci,tk)+(1−yci,tk)log(1−y^ci,tk).Similarly, at the tissue level, we use binary cross-entropy to minimize the error of predicting tissue–tissue and tissue–cell type relationships:17\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\mathcal{L}}}}}_{{\mathrm{tissue}}}={{{{\mathcal{L}}}}}_{{\mathrm{tissue}}}^{{{{\rm{TT}}}}}+{{{{\mathcal{L}}}}}_{{\mathrm{tissue}}}^{{{{\rm{TC}}}}}Ltissue=LtissueTT+LtissueTCsuch that18\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\mathcal{L}}}}}_{{\mathrm{tissue}}}^{{{{\rm{TT}}}}}=\mathop{\sum}\limits_{{t}_{k},{t}_{q}\in {{{\mathcal{T}}}}}{\,y}_{{t}_{k},{t}_{q}}\log (\;{\hat{y}}_{{t}_{k},{t}_{q}})+(1-{y}_{{t}_{k},{t}_{q}})\log (1-{\hat{y}}_{{t}_{k},{t}_{q}})LtissueTT=∑tk,tq∈Tytk,tqlog(y^tk,tq)+(1−ytk,tq)log(1−y^tk,tq)19\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\mathcal{L}}}}}_{{\mathrm{tissue}}}^{{{{\rm{TC}}}}}=\mathop{\sum}\limits_{{t}_{k}\in {{{\mathcal{T}}}}}\mathop{\sum}\limits_{{c}_{i}\in {{{\mathcal{C}}}}}{\,y}_{{t}_{k},{c}_{i}}\log (\;{\hat{y}}_{{t}_{k},{c}_{i}})+(1-{y}_{{t}_{k},{c}_{i}})\log (1-{\hat{y}}_{{t}_{k},{c}_{i}}).LtissueTC=∑tk∈T∑ci∈Cytk,cilog(y^tk,ci)+(1−ytk,ci)log(1−y^tk,ci).The probability of an edge of type *i* between nodes *u* and *v* is calculated using a bilinear decoder:20\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {y}_{u,v}={{{{\bf{z}}}}}_{u}\cdot {{{{\bf{r}}}}}_{i}\cdot {{{{\bf{z}}}}}_{v},yu,v=zu⋅ri⋅zv,where **z***u* and **z***v* are embeddings of nodes *u* and *v*, and **r***i* is the embedding for edge type *i*. Note that any decoder can be used for link prediction in PINNACLE.

## Training details for PINNACLE

## Overview

PINNACLE is trained using the cell type identity of the protein interaction networks and the graph connectivity of the cell type-specific protein interaction networks and metagraph. To learn cell type identity, PINNACLE predicts the cell type(s) that the node(s) corresponding to each protein are activated in. For capturing graph connectivity, PINNACLE performs self-supervised link prediction; it predicts whether an edge (and its type) exists between a pair of nodes. For link prediction, a randomly selected subset of edges is masked (or hidden) from the model, and the model must be able to predict that such edges exist (and that the randomly generated false edges do not exist). Practically, this means that the graphs being fed as input into PINNACLE during train, validation, or test do not contain the masked edges.

## Data split

Protein–protein edges are randomly split into train (80%), validation (10%) and test (10%) sets. The metagraph edges are not split into train, validation and test sets because there are relatively few of them, and they are all critical for injecting cell type and tissue organization to the model. The proteins involved in the train edges are considered in the cell type identification term of the loss function (\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\mathcal{L}}}}}_{{\mathrm{celltypeid}}}Lcelltypeid).

## Sampling negative edges

For link prediction, false (or negative) edges have the label of 0 and are randomly generated (via structured_negative_sampling function in Pytorch Geometric). The ratio of positive to negative edges is 1:1.

## Hyperparameter tuning

We leverage Weights and Biases{{cite key="CR108" label="108." text="108."}} to select optimal hyperparameters via a random search over the hyperparameter space. The best-performing hyperparameters for PINNACLE are selected by optimizing the ROC and Calinski–Harabasz score{{cite key="CR109" label="109." text="Caliński et al., 1974"}} on the validation set. The hyperparameter space on which we perform a random search to choose the optimal set of hyperparameters is: the dimension of the nodes’ feature matrix ∈ [1,024, 2,048], dimension of the output layer ∈ [4, 8, 16, 32], lambda ∈ [0.1, 0.01, 0.001], learning rate for link prediction task ∈ [0.01, 0.001], learning rate for protein’s cell type classification task ∈ [0.1, 0.01, 0.001], number of attention heads ∈ [4, 8], weight decay rate ∈ [0.0001, 0.00001], dropout rate ∈ [0.3, 0.4, 0.5, 0.6, 0.7] and normalization layer ∈ [layernorm, batchnorm, graphnorm, none]. The best hyperparameters are as follows: the dimension of the nodes’ feature matrix = 1,024, dimension of the output layer = 16, lambda = 0.1, learning rate for link prediction task = 0.01, learning rate for protein’s cell type classification task = 0.1, number of attention heads = 8, weight decay rate = 0.00001, dropout rate = 0.6, and normalization layers are layernorm and batchnorm. Further, PINNACLE consists of two custom graph attention neural network layers (‘Protein-level attention with cell type specificity’ and ‘Metagraph-level attention on cellular interactions and tissue hierarchy’ sections in Methods) per cell type-specific PPI network and metagraph and is trained for 250 epochs.

## Implementation

We implement PINNACLE using Pytorch (Version 1.12.1){{cite key="CR110" label="110." text="110."}} and Pytorch Geometric (Version 2.1.0){{cite key="CR111" label="111." text="111."}}. We leverage Weights and Biases{{cite key="CR108" label="108." text="108."}} for hyperparameter tuning and model training visualization, and we create interactive demos of the model using Gradio{{cite key="CR112" label="112." text="112."}}. Models are trained on a single NVIDIA Tesla V100-SXM2-16GB GPU.

## Generating contextualized 3D protein representations

After pretraining PINNACLE, we can leverage the output protein representations for diverse downstream tasks. Here, we demonstrate PINNACLE’s ability to improve the prediction of PPIs by injecting context into 3D molecular structures of proteins.

## Overview

Given a protein of interest, we generate both the context-free structure-based representation via MaSIF{{cite key="CR3" doi="10.1038/s41592-019-0666-6" pmid="31819266" label="3." text="Gainza, 2019"}},{{cite key="CR17" doi="10.1038/s41586-023-05993-x" pmid="37100904" label="17." text="Gainza, 2023"}} and a contextualized PPI network-based representation via PINNACLE. We calculate the binding score of a pair of proteins based on either context-free representations or contextualized representations of the proteins. To quantify the added value, if any, provided by contextualizing protein representations with cell type context, we compare the size of the gap between the average binding scores of binding and nonbinding proteins in the two approaches.

## Dataset

The proteins being compared are PD-1, PD-L1, B7-1, CTLA-4, RalB, RalBP1, EPO, EPOR, C3 and CFH. The pairs of binding proteins are PD-1/PD-L1 (PDB ID: 4ZQK) and B7-1/CTLA-4 (PDB ID: 1I8L). The nonbinding proteins are any of the four proteins paired with any of the remaining six proteins (for example, PD-1/RalB, PD-1/RalBP1 and PD-L1/RalBP1). The PDB IDs for the other six proteins are 2KWI for RalB/RalBP1, 1CN4 for EPO/EPOR, and 3OXU for C3/CFH.

## Structure-based protein representation learning

We directly apply the pretrained model for MaSIF{{cite key="CR3" doi="10.1038/s41592-019-0666-6" pmid="31819266" label="3." text="Gainza, 2019"}},{{cite key="CR17" doi="10.1038/s41586-023-05993-x" pmid="37100904" label="17." text="Gainza, 2023"}} to generate the 3D structure-based protein representations. We use the model pretrained for MaSIF-site task, named all_feat_3l_seed_benchmark. The output of the pretrained model for a given protein is *P* × *d*, where *P* is the number of patches (precomputed by the authors of MaSIF{{cite key="CR3" doi="10.1038/s41592-019-0666-6" pmid="31819266" label="3." text="Gainza, 2019"}},{{cite key="CR17" doi="10.1038/s41586-023-05993-x" pmid="37100904" label="17." text="Gainza, 2023"}}) and *d* = 4 is the dimension of the pretrained model’s output layer. As proteins vary in size (that is, the number of patches to cover the surface of the protein), we select a fixed *k* number of patches that are most likely to be part of the binding site (according to the pretrained MaSIF model). For each protein, we select *k* = 200 patches, which is the average number of patches for PD-1, PD-L1, B7-1 and CTLA-4, resulting in a matrix of size 200 × 4. Finally, we take the element-wise median on the 200 × 4 matrix to transform it into a vector of length 200. This vector becomes the structure-based protein representation for a given protein.

## Experimental setup

For each cell type context of a given protein, we concatenate the 3D structure-based protein representation (from MaSIF) with the cell type-specific protein representation (from PINNACLE) to generate a contextualized structure-based protein representation. To create the context-free protein representation, we concatenate the structure-based protein representation with an element-wise average of PINNACLE’s protein representations. This is to maintain consistent dimensionality and latent space between context-free and contextualized protein representations. Given a pair of proteins, we calculate a score via cosine similarity (a function provided by sklearn{{cite key="CR113" doi="10.21105/joss.03021" label="113." text="Waskom, 2021"}}) using the context-free or contextualized protein representations. Lastly, we quantify the gap between the scores of binding and nonbinding proteins using context-free or contextualized protein representations to evaluate the added value (if any) of contextual AI.

## Fine-tuning PINNACLE for context-specific target prioritization

After pretraining PINNACLE, we can fine-tune the output protein representations for diverse biomedical downstream tasks. Here, we demonstrate PINNACLE’s ability to enhance the performance of predicting a protein’s therapeutic potential for a specific therapeutic area.

For each protein of interest, we feed its PINNACLE-generated embedding into an MLP. The model outputs a score between 0 and 1, where 1 indicates strong candidacy to target (that is, by a compound/drug) for treating the therapeutic area and 0 otherwise. Since a protein has multiple representations corresponding to the cell types it is activated in, the MLP model generates a score for each of the protein’s cell type-specific representations (Fig. 4a). For example, Protein 1’s representation from Cell type 1 is scored independently of its representation from Cell type 2. The output scores can be examined to identify the most predictive cell types and the strongest candidates for therapeutic targets in any specific cell type.

## Therapeutic targets dataset

We obtain labels for therapeutic targets from the Open Targets Platform{{cite key="CR61" doi="10.1093/nar/gkaa1027" pmid="33196847" label="61." text="Ochoa, 2020"}}.

## Therapeutic area selection

To curate target information for a therapeutic area, we examine the drugs indicated for the therapeutic area of interest and its descendants. The two therapeutic areas examined are RA and IBD. For RA, we collected therapeutic data (that is, targets of drugs indicated for the therapeutic area) from OpenTargets{{cite key="CR61" doi="10.1093/nar/gkaa1027" pmid="33196847" label="61." text="Ochoa, 2020"}} for RA (EFO_0000685), ankylosing spondylitis (EFO_0003898) and psoriatic arthritis (EFO_0003778). For IBD, we collected therapeutic data for ulcerative colitis (EFO_0000729), collagenous colitis (EFO_1001293), colitis (EFO_0003872), proctitis (EFO_0005628), Crohn’s colitis (EFO_0005622), lymphocytic colitis (EFO_1001294), Crohn’s disease (EFO_0000384), microscopic colitis (EFO_1001295), IBD (EFO_0003767), appendicitis (EFO_0007149), ulcerative proctosigmoiditis (EFO_1001223) and small bowel Crohn’s disease (EFO_0005629).

## Positive training examples

We define positive examples (that is, where the label *y* = 1) as proteins targeted by drugs that have at least completed phase 2 of clinical trials for treating a certain therapeutic area. As such, a protein is a promising candidate if a compound that targets the protein is safe for humans and effective for treating the disease. We retain positive training examples that are activated in at least one cell type-specific protein interaction network. The final number of positive training examples for RA and IBD is 152 and 114, respectively.

## Negative training examples

We define negative examples (that is, where the label *y* = 0) as druggable proteins that do not have any known association with the therapeutic area of interest according to OpenTargets. A protein is deemed druggable if it is targeted by at least one existing drug{{cite key="CR114" doi="10.1126/scitranslmed.aag1166" pmid="28356508" label="114." text="Finan, 2017"}}. We extract drugs and their nominal targets from DrugBank{{cite key="CR79" doi="10.1093/nar/gkx1037" pmid="29126136" label="79." text="79."}}. We retain negative training examples that are activated in at least one cell type-specific protein interaction network. The final number of negative training examples for RA and IBD is 1,465 and 1,377, respectively.

## Data processing workflow

For a therapeutic area of interest, we identify its descendants. With the list of disease terms for the therapeutic area, we curate its positive and negative training examples. We split the dataset such that about 60%, 20% and 20% of the proteins are in the train, validation and test sets, respectively. We additionally apply two criteria to avoid data leakage and ensure that all cell types are represented during training/inference: Proteins are assigned to train (60%), validation (20%) and test (20%) datasets based on their identity; this is to prevent data leakage where cell type-specific representations of a single protein are observed in multiple data splits. We also ensure that there are sufficient numbers of train, validation and test positive samples per cell type; proteins may be reassigned to a different data split so that each cell type is represented during training, validating and testing stages. With these criteria, the train, validation and test dataset splits may not necessarily consist of approximately 60%, 20% and 20% of the total protein representations (Supplementary Table 6).

## Fine-tuning model details

## Model architecture

Our MLP comprises an input feedforward neural network, one hidden feedforward neural network layer and an output feedforward neural network layer. In between each layer, we have a nonlinear activation layer. In addition, we use dropout and normalization layers between the input and hidden layer (see ‘Implementation’ section for more information). Our objective function is binary cross-entropy loss.

## Hyperparameter tuning

We leverage Weights and Biases{{cite key="CR108" label="108." text="108."}} to select optimal hyperparameters via a random search over the hyperparameter space. The best-performing hyperparameters are selected by optimizing the AUPRC on the validation set. The hyperparameter space on which we perform a random search to choose the optimal set of hyperparameters is the dimension of the first hidden layer ∈ [8, 16, 32], dimension of the second hidden layer ∈ [8, 16, 32], learning rate ∈ [0.01, 0.001, 0.0001], weight decay rate ∈ [0.001, 0.0001, 0.00001, 0.000001], dropout rate ∈ [0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8], normalization layer ∈ [layernorm, batchnorm, none] and the ordering of dropout and normalization layer (that is, normalization before dropout or vice versa).

## Implementation

We implement the MLP using Pytorch (Version 1.12.1){{cite key="CR110" label="110." text="110."}}. In addition, we use Weights and Biases{{cite key="CR108" label="108." text="108."}} for hyperparameter tuning and model training visualization. Models are trained on a single NVIDIA Tesla M40 GPU.

## Metrics and statistical analyses

Here, we describe metrics, visualization methods and statistical tests used in our analysis.

## Visualization of embeddings

We visualize PINNACLE’s embeddings using a uniform manifold approximation and projection for dimension reduction (UMAP){{cite key="CR115" doi="10.21105/joss.00861" label="115." text="McInnes et al., 2018"}} and seaborn. Using the Python package, umap, we transform PINNACLE’s embeddings to two-dimensional vectors via the parameters: n_neighbors = 10, min_dist = 0.9, n_components = 2 and the euclidean distance metric. The plots are created using the seaborn package’s scatterplot function.

## Visualization of cell type embedding similarity

The pairwise similarity of PINNACLE’s cell type embeddings is calculated using cosine similarity (a function provided by sklearn{{cite key="CR113" doi="10.21105/joss.03021" label="113." text="Waskom, 2021"}}). Then, these similarity scores are visualized using the seaborn package’s clustermap function. For visualization purposes, similarity scores are mapped to colors after being raised to the 20th power.

## Spatial enrichment analysis of PINNACLE’s protein embeddings

To quantify the spatial enrichment for PINNACLE’s protein embedding regions, we apply a systematic approach, SAFE{{cite key="CR31" doi="10.1016/j.cels.2016.04.014" pmid="27237738" label="31." text="Baryshnikova, 2016"}}, that identifies regions that are overrepresented for a feature of interest (Extended Data Figs. 3 and 4). The required input data for SAFE are networks and annotations of each node. We first construct an unweighted similarity network on PINNACLE protein embeddings: (1) calculate pairwise cosine similarity, (2) apply a similarity threshold on the similarity matrix to generate an adjacency matrix and (3) extract the largest connected component. The protein nodes are labeled as 1 if they belong to a given cell type context and 0 otherwise. We then apply SAFE to each network using the recommended settings: neighborhoods are defined using the shortpath_weighted_layout metric for node distance and neighborhood radius of 0.15, and *P* values are computed using the hypergeometric test, adjusted using the Benjamini–Hochberg false discovery rate correction (significance cutoff *α* = 0.05).

Due to computation and memory constraints, we sample 50 protein embeddings from a cell type context of interest and 10 protein embeddings from each of the other 155 cell type contexts. We use a threshold of 0.3 in our evaluation of PINNACLE’s protein embedding regions (Fig. 2 and Extended Data Fig. 3). We also evaluate the spatial enrichment analysis on networks constructed from different thresholds to ensure that the enrichment is not sensitive to our network construction method: [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9] (Extended Data Fig. 4). We use the Python implementation of SAFE (https://github.com/baryshnikova-lab/safepy).

## Statistical significance of tissue embedding distance

Tissue embedding distance between a given pair of tissue nodes is calculated using cosine distance (a function provided by sklearn{{cite key="CR113" doi="10.21105/joss.03021" label="113." text="Waskom, 2021"}}). Tissue ontology distance between a given pair of tissue nodes is calculated by taking the sum of the nodes’ shortest path lengths to the lowest common ancestor (functions provided by networkx{{cite key="CR116" label="116." text="116."}}. We use the two-sample Kolmogorov–Smirnov test (a function provided by scipy{{cite key="CR117" doi="10.1038/s41592-019-0686-2" pmid="32015543" label="117." text="Virtanen, 2020"}}) to compare PINNACLE embedding distances against randomly generated vectors (via the randn function in numpy to sample an equal number of vectors from a standard normal distribution). We also use the Spearman correlation (a function provided by scipy{{cite key="CR117" doi="10.1038/s41592-019-0686-2" pmid="32015543" label="117." text="Virtanen, 2020"}}) to correlate PINNACLE embedding distance to tissue ontology distance. We additionally generate a null distribution of tissue ontology distance by calculating tissue ontology distance on a shuffled tissue hierarchy (repeated ten times). Concretely, we shuffle the node identities of the Brenda Tissue Ontology{{cite key="CR106" doi="10.1093/nar/gkq968" pmid="21030441" label="106." text="106."}} and compute the pairwise tissue ontology distances.

## Statistical significance of binding and nonbinding proteins’ score gaps

We perform a one-sided nonparametric permutation test. First, we concatenate the scores for the *N* binding pairs and *M* nonbinding pairs. Next, for 100,000 iterations, we randomly sample *N* scores as the new set of binding protein scores and *M* scores as the new set of nonbinding protein scores, calculate the mean *μ**N* of the *N* binding protein scores and the mean *μ**M* of the *M* nonbinding protein scores, calculate the score gap by taking the difference of the means as *μ**N*  − *μ**M*, and keep track of the score gaps that are greater than or equal to the true score gap calculated from the real data. Lastly, we calculate the *P* value, defined as the fraction of 100,000 iterations in which the permuted score gap is greater than or equal to the true score gap (that is, one-sided nonparametric permutation test).

## Performance metric for therapeutic target prioritization

For our downstream therapeutic target prioritization task (‘Fine-tuning PINNACLE for context-specific target prioritization’ section in Methods), we use a metric called Average Precision and Recall at K (APR@K) to evaluate model performance. APR@K leverages a combination of Precision@K and Recall@K to measure the ability to rank the most relevant items (in our case, proteins) among the top *K* predictions. In essence, APR@K calculates Precision@K for each *k* ∈ [1, …, *K*], multiplying each Precision@*k* by whether the *k*th item is relevant, and divides by the total number of relevant items *r* at *K*:\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{\rm{APR}}}}@K=\frac{1}{r}\mathop{\sum}\limits_{k=1}^{K}{{{\rm{Precision}}}}@k\times {{{\rm{rel}}}}(k),APR@K=1r∑k=1KPrecision@k×rel(k),where\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathrm{rel}}(k)=\left\{\begin{array}{ll}1,\quad &\,{{\mbox{if item at}}}\,\,k\,\,{{\mbox{is relevant}}}\,\\ 0,\quad &{{{\rm{otherwise}}}}\end{array}.\right.rel(k)=1,if item atkis relevant0,otherwise.Given the nature of our target prioritization task, some key advantages of using APR@K include robustness to (1) varied numbers of protein targets activated across cell type-specific protein interaction networks and (2) varied sizes of cell type-specific protein interaction networks.

## Reporting summary

Further information on research design is available in the Nature Portfolio Reporting Summary linked to this article.

## Online content

Any methods, additional references, Nature Portfolio reporting summaries, source data, extended data, supplementary information, acknowledgements, peer review information; details of author contributions and competing interests; and statements of data and code availability are available at 10.1038/s41592-024-02341-3.

## Supplementary information

Supplementary InformationSupplementary Notes 1–3, Tables 1–6 and references.
Reporting Summary
Peer Review File

## Bibliography

- {{cite key="CR1" doi="10.1038/s41592-021-01202-7" pmid="34211189" label="1." text="Lund-Johansen et al., 2021"}} Lund-Johansen, Tran, Mehta (2021). Towards reproducibility in large-scale analysis of protein–protein interactions Nat. Methods
- {{cite key="CR2" doi="10.1038/s41592-022-01454-x" pmid="35534633" label="2." text="Kustatscher et al., 2022"}} Kustatscher (2022). Understudied proteins: opportunities and challenges for functional proteomics Nat. Methods
- {{cite key="CR3" doi="10.1038/s41592-019-0666-6" pmid="31819266" label="3." text="Gainza et al., 2019"}} Gainza (2019). Deciphering interaction fingerprints from protein molecular surfaces using geometric deep learning Nat. Methods
- {{cite key="CR4" doi="10.1038/nrg2918" pmid="21164525" label="4." text="Barabási et al., 2010"}} Barabási, Gulbahce, Loscalzo (2010). Network medicine: a network-based approach to human disease Nat. Rev. Genet.
- {{cite key="CR5" doi="10.1126/science.abn2100" pmid="35862514" label="5." text="Wang et al., 2022"}} Wang (2022). Scaffolding protein functional sites using deep learning Science
- {{cite key="CR6" doi="10.1073/pnas.2025581118" pmid="33906951" label="6." text="6."}}  ().
- {{cite key="CR7" doi="10.1096/fj.202201683R" pmid="36468661" label="7." text="7."}}  ().
- {{cite key="CR8" label="8." text="8."}}  ().
- {{cite key="CR9" label="9." text="9."}}  ().
- {{cite key="CR10" doi="10.1073/pnas.2016239118" pmid="33876751" label="10." text="Rives et al., 2021"}} Rives (2021). Biological structure and function emerge from scaling unsupervised learning to 250 million protein sequences Proc. Natl Acad. Sci. USA
- {{cite key="CR11" doi="10.1038/ng.3259" pmid="25915600" label="11." text="Greene et al., 2015"}} Greene (2015). Understanding multicellular function and disease with human tissue-specific networks Nat. Genet.
- {{cite key="CR12" doi="10.1093/bioinformatics/btx252" pmid="28881986" label="12." text="Zitnik et al., 2017"}} Zitnik, Leskovec (2017). Predicting multicellular function through multi-layer tissue networks Bioinformatics
- {{cite key="CR13" doi="10.1016/j.jmb.2022.167532" pmid="35662455" label="13." text="13."}}  ().
- {{cite key="CR14" doi="10.1016/j.cels.2019.10.007" pmid="31786210" label="14." text="Mohammadi et al., 2019"}} Mohammadi, Davila-Velderrain, Kellis (2019). Reconstruction of cell-type-specific interactomes at single-cell resolution Cell Syst.
- {{cite key="CR15" doi="10.1038/s41592-022-01616-x" pmid="36192463" label="15." text="15."}}  ().
- {{cite key="CR16" label="16." text="16."}}  ().
- {{cite key="CR17" doi="10.1038/s41586-023-05993-x" pmid="37100904" label="17." text="Gainza et al., 2023"}} Gainza (2023). De novo design of protein interactions with learned surface fingerprints Nature
- {{cite key="CR18" doi="10.1002/humu.23155" pmid="27957775" label="18." text="18."}}  ().
- {{cite key="CR19" doi="10.1016/j.cels.2021.12.005" pmid="35085500" label="19." text="Pan et al., 2022"}} Pan (2022). Sparse dictionary learning recovers pleiotropy from human cell fitness screens Cell Syst.
- {{cite key="CR20" doi="10.1126/science.abl4896" pmid="35549404" label="20." text="20."}}  ().
- {{cite key="CR21" doi="10.1126/sciadv.aba2083" pmid="32917697" label="21." text="21."}}  ().
- {{cite key="CR22" doi="10.1038/s41576-019-0200-9" pmid="31913361" label="22." text="Hekselman et al., 2020"}} Hekselman, Yeger-Lotem (2020). Mechanisms of tissue and cell-type specificity in heritable traits and diseases Nat. Rev. Genet.
- {{cite key="CR23" doi="10.1038/s41592-021-01336-8" pmid="34949812" label="23." text="Luecken et al., 2022"}} Luecken (2022). Benchmarking atlas-level data integration in single-cell genomics Nat. Methods
- {{cite key="CR24" doi="10.1016/j.celrep.2019.07.091" pmid="31461658" label="24." text="Lewis et al., 2019"}} Lewis (2019). Molecular portraits of early rheumatoid arthritis identify clinical and treatment response phenotypes Cell Rep.
- {{cite key="CR25" doi="10.1038/s41586-023-06708-y" pmid="37938773" label="25." text="Zhang et al., 2023"}} Zhang (2023). Deconstruction of rheumatoid arthritis synovium defines inflammatory subtypes Nature
- {{cite key="CR26" doi="10.1016/j.cell.2019.06.029" pmid="31348891" label="26." text="Smillie et al., 2019"}} Smillie (2019). Intra- and inter-cellular rewiring of the human colon during ulcerative colitis Cell
- {{cite key="CR27" doi="10.1016/j.immuni.2023.01.002" pmid="36720220" label="27." text="27."}}  ().
- {{cite key="CR28" label="28." text="28."}}  ().
- {{cite key="CR29" doi="10.1038/s42256-023-00624-6" pmid="38076673" label="29." text="Ektefaie et al., 2023"}} Ektefaie, Dasoulas, Noori et al. (2023). Multimodal learning with graphs Nat. Mach. Intell.
- {{cite key="CR30" doi="10.1038/s41586-023-06139-9" pmid="37258680" label="30." text="Theodoris et al., 2023"}} Theodoris (2023). Transfer learning enables predictions in network biology Nature
- {{cite key="CR31" doi="10.1016/j.cels.2016.04.014" pmid="27237738" label="31." text="Baryshnikova et al., 2016"}} Baryshnikova (2016). Systematic functional annotation and visualization of biological networks Cell Syst.
- {{cite key="CR32" doi="10.1038/s41598-017-07351-0" pmid="28775330" label="32." text="Halakou et al., 2017"}} Halakou, Kilic, Cukuroglu et al. (2017). Enriching traditional protein–protein interaction networks with alternative conformations of proteins Sci. Rep.
- {{cite key="CR33" doi="10.1016/j.celrep.2015.12.010" pmid="26725117" label="33." text="Chakrabarti et al., 2016"}} Chakrabarti (2016). Conformational selection in a protein–protein interaction revealed by dynamic pathway analysis Cell Rep.
- {{cite key="CR34" doi="10.1016/j.patter.2020.100153" pmid="33511361" label="34." text="Federico et al., 2021"}} Federico, Monti (2021). Contextualized protein–protein interactions Patterns
- {{cite key="CR35" doi="10.1038/s41576-021-00441-w" pmid="35013567" label="35." text="Braberg et al., 2022"}} Braberg, Echeverria, Kaake et al. (2022). From systems to structure—using genetic data to model protein structures Nat. Rev. Genet.
- {{cite key="CR36" doi="10.1038/s41467-020-17670-y" pmid="32732879" label="36." text="Robert et al., 2020"}} Robert (2020). A decade of immune-checkpoint inhibitors in cancer therapy Nat. Commun.
- {{cite key="CR37" doi="10.3390/cells7100161" pmid="30304822" label="37." text="Yap et al., 2018"}} Yap (2018). Pathogenic role of immune cells in rheumatoid arthritis: implications in clinical treatment and biomarker development Cells
- {{cite key="CR38" doi="10.1016/j.celrep.2021.109902" pmid="34706228" label="38." text="38."}}  ().
- {{cite key="CR39" doi="10.1038/s42003-022-03050-3" pmid="35149753" label="39." text="39."}}  ().
- {{cite key="CR40" doi="10.1056/NEJMra2002697" pmid="33382932" label="40." text="Chang et al., 2020"}} Chang (2020). Pathophysiology of inflammatory bowel diseases N. Engl. J. Med.
- {{cite key="CR41" doi="10.1002/jcp.27860" pmid="30536757" label="41." text="Abbasi et al., 2018"}} Abbasi (2018). Strategies toward rheumatoid arthritis therapy; the old and the new J. Cell. Physiol.
- {{cite key="CR42" doi="10.1056/NEJMoa2004114" pmid="32668112" label="42." text="42."}}  ().
- {{cite key="CR43" pmid="29218874" label="43." text="Agrawal et al., 2018"}} Agrawal, Zitnik, Leskovec (2018). Large-scale analysis of disease pathways in the human interactome Pacific Symposium on Biocomputing
- {{cite key="CR44" label="44." text="44."}}  ().
- {{cite key="CR45" doi="10.1073/pnas.0502854102" pmid="15939878" label="45." text="Evans et al., 2005"}} Evans (2005). Gene transfer to human joints: progress toward a gene therapy of arthritis Proc. Natl Acad. Sci. USA
- {{cite key="CR46" doi="10.4291/wjgp.v2.i6.114" pmid="22180846" label="46." text="46."}}  ().
- {{cite key="CR47" doi="10.1016/j.cell.2020.08.022" pmid="32961131" label="47." text="Parker et al., 2020"}} Parker (2020). Single-cell analyses identify brain mural cells expressing CD19 as potential off-tumor targets for CAR-T immunotherapies Cell
- {{cite key="CR48" doi="10.1039/D0BM01359E" pmid="33404019" label="48." text="Verma et al., 2021"}} Verma, Srivastava, Srikanth et al. (2021). Nanoparticle-mediated gene therapy strategies for mitigating inflammatory bowel disease Biomater. Sci.
- {{cite key="CR49" doi="10.1186/s40779-022-00393-0" pmid="35729676" label="49." text="49."}}  ().
- {{cite key="CR50" doi="10.1016/j.rdc.2017.09.005" pmid="29149929" label="50." text="Craig et al., 2018"}} Craig, Cappelli (2018). Gastrointestinal and hepatic disease in rheumatoid arthritis Rheum. Dis. Clin. North Am.
- {{cite key="CR51" doi="10.4292/wjgpt.v1.i1.15" pmid="21577290" label="51." text="Dios et al., 2010"}} Dios (2010). Inflammatory role of the acinar cells during acute pancreatitis World J. Gastrointest. Pharmacol. Ther.
- {{cite key="CR52" doi="10.1155/2016/6813016" pmid="27122657" label="52." text="52."}}  ().
- {{cite key="CR53" doi="10.1093/rheumatology/kem237" pmid="17908700" label="53." text="Parker et al., 2007"}} Parker, Chattopadhyay (2007). A case of rheumatoid vasculitis involving the gastrointestinal tract in early disease Rheumatology
- {{cite key="CR54" doi="10.3748/wjg.v16.i34.4264" pmid="20818809" label="54." text="Roda et al., 2010"}} Roda (2010). Intestinal epithelial cells in inflammatory bowel diseases World J. Gastroenterol.
- {{cite key="CR55" doi="10.1038/s41591-022-01680-y" pmid="35190725" label="55." text="Uzzan et al., 2022"}} Uzzan (2022). Ulcerative colitis is characterized by a plasmablast-skewed humoral response associated with disease activity Nat. Med.
- {{cite key="CR56" doi="10.3389/fimmu.2018.01212" pmid="29910812" label="56." text="Imam et al., 2018"}} Imam, Park, Kaplan et al. (2018). Effector T helper cell subsets in inflammatory bowel diseases Front. Immunol.
- {{cite key="CR57" doi="10.3389/fimmu.2021.738762" pmid="34707610" label="57." text="Casalegno et al., 2021"}} Casalegno Garduño, Däbritz (2021). New insights on CD8+ T cells in inflammatory bowel disease and therapeutic approaches Front. Immunol.
- {{cite key="CR58" doi="10.3390/cells9010110" pmid="31906479" label="58." text="Tindemans et al., 2020"}} Tindemans, Joosse, Samsom (2020). Dissecting the heterogeneity in T-cell mediated inflammation in ibd Cells
- {{cite key="CR59" doi="10.1073/pnas.2204269120" pmid="36574662" label="59." text="Yokoi et al., 2023"}} Yokoi (2023). Identification of a unique subset of tissue-resident memory CD4+ T cells in Crohn’s disease Proc. Natl Acad. Sci. USA
- {{cite key="CR60" doi="10.2147/JIR.S219586" pmid="32982367" label="60." text="60."}}  ().
- {{cite key="CR61" doi="10.1093/nar/gkaa1027" pmid="33196847" label="61." text="Ochoa et al., 2020"}} Ochoa (2020). Open Targets Platform: supporting systematic drug-target identification and prioritisation Nucleic Acids Res.
- {{cite key="CR62" doi="10.1093/rheumatology/ket466" pmid="24441153" label="62." text="Sonomoto et al., 2014"}} Sonomoto (2014). Effects of tofacitinib on lymphocytes in rheumatoid arthritis: relation to efficacy and infectious adverse events Rheumatology
- {{cite key="CR63" doi="10.3389/fimmu.2019.02590" pmid="31781102" label="63." text="63."}}  ().
- {{cite key="CR64" doi="10.1182/blood-2011-06-363408" pmid="21917753" label="64." text="64."}}  ().
- {{cite key="CR65" doi="10.3389/fimmu.2022.947636" pmid="36016949" label="65." text="Kotschenreuther et al., 2022"}} Kotschenreuther, Yan, Kofler (2022). Migration and homeostasis of regulatory T cells in rheumatoid arthritis Front. Immunol.
- {{cite key="CR66" doi="10.1302/2046-3758.117.BJR-2021-0594.R1" pmid="35775145" label="66." text="Luo et al., 2022"}} Luo (2022). Immunomodulatory role of T helper cells in rheumatoid arthritis: a comprehensive research review Bone Joint Res.
- {{cite key="CR67" doi="10.1046/j.1365-2249.1997.4001304.x" pmid="9182906" label="67." text="Sharfe et al., 1997"}} Sharfe, Dadi, O’Shea et al. (1997). Jak3 activation in human lymphocyte precursor cells Clin. Exp. Immunol.
- {{cite key="CR68" doi="10.1007/s100670050089" pmid="11206348" label="68." text="Liu et al., 1999"}} Liu (1999). Distribution of double-negative (CD4− CD8−, DN) T subsets in blood and synovial fluid from patients with rheumatoid arthritis Clin. Rheumatol.
- {{cite key="CR69" doi="10.3389/fnins.2014.00357" pmid="25414636" label="69." text="69."}}  ().
- {{cite key="CR70" doi="10.1177/09727531211070532" pmid="35341232" label="70." text="70."}}  ().
- {{cite key="CR71" doi="10.1093/rheumatology/kep329" pmid="19854855" label="71." text="Dayer et al., 2009"}} Dayer, Choy (2009). Therapeutic targets in rheumatoid arthritis: the interleukin-6 receptor Rheumatology
- {{cite key="CR72" doi="10.1002/JLB.3MR0621-616RR" pmid="34405445" label="72." text="Xu et al., 2021"}} Xu, Cheng, Shang et al. (2021). Role of IL-6 in dendritic cell functions J. Leukocyte Biol.
- {{cite key="CR73" doi="10.1038/s41584-020-0419-z" pmid="32327746" label="73." text="Choy et al., 2020"}} Choy (2020). Translating IL-6 biology into effective treatments Nat. Rev. Rheumatol.
- {{cite key="CR74" doi="10.1016/j.ebiom.2021.103427" pmid="34161884" label="74." text="Lopez-Santalla et al., 2021"}} Lopez-Santalla, Bueren, Garin (2021). Mesenchymal stem/stromal cell-based therapy for the treatment of rheumatoid arthritis: an update on preclinical studies eBioMedicine
- {{cite key="CR75" doi="10.1038/s41591-022-02104-7" pmid="36482102" label="75." text="Rood et al., 2022"}} Rood, Maartens, Hupalowska et al. (2022). Impact of the human cell atlas on medicine Nat. Med.
- {{cite key="CR76" doi="10.2147/CEG.S293272" pmid="34466013" label="76." text="Gubatan et al., 2021"}} Gubatan (2021). Anti-integrins for the treatment of inflammatory bowel disease: current evidence and perspectives Clin. Exp. Gastroenterol.
- {{cite key="CR77" doi="10.1002/med.21601" pmid="31215680" label="77." text="Dotan et al., 2019"}} Dotan (2019). The role of integrins in the pathogenesis of inflammatory bowel disease: approved and investigational anti-integrin therapies Med. Res. Rev.
- {{cite key="CR78" doi="10.1136/gut.2004.040360" pmid="15647187" label="78." text="Baumgart et al., 2005"}} Baumgart (2005). Patients with active inflammatory bowel disease lack immature peripheral blood plasmacytoid and myeloid dendritic cells Gut
- {{cite key="CR79" doi="10.1093/nar/gkx1037" pmid="29126136" label="79." text="79."}}  ().
- {{cite key="CR80" doi="10.1155/2012/620839" pmid="22997506" label="80." text="80."}}  ().
- {{cite key="CR81" doi="10.1038/srep36937" pmid="27853235" label="81." text="Duszka et al., 2016"}} Duszka (2016). Intestinal PPARγ signalling is required for sympathetic nervous system activation in response to caloric restriction Sci. Rep.
- {{cite key="CR82" doi="10.1016/j.dld.2018.04.016" pmid="29891333" label="82." text="Zhao et al., 2018"}} Zhao, Zhao, Cheng et al. (2018). Peroxisome proliferator-activated receptor gamma activation promotes intestinal barrier function by improving mucus and tight junctions in a mouse colitis model Digest. Liver Dis.
- {{cite key="CR83" doi="10.3389/fimmu.2019.01070" pmid="31139192" label="83." text="83."}}  ().
- {{cite key="CR84" doi="10.1161/CIRCRESAHA.107.164384" pmid="18276926" label="84." text="Duan et al., 2008"}} Duan, Usher, Mortensen (2008). Peroxisome proliferator-activated receptor-γ-mediated effects in the vasculature Circ. Res.
- {{cite key="CR85" doi="10.1155/2016/8492353" pmid="28053991" label="85." text="85."}}  ().
- {{cite key="CR86" doi="10.1155/2015/970890" pmid="26839731" label="86." text="86."}}  ().
- {{cite key="CR87" doi="10.3389/fphar.2023.1254317" pmid="37701041" label="87." text="87."}}  ().
- {{cite key="CR88" doi="10.3389/fimmu.2020.00410" pmid="32256490" label="88." text="Caër et al., 2020"}} Caër, Wick (2020). Human intestinal mononuclear phagocytes in health and inflammatory bowel disease Front. Immunol.
- {{cite key="CR89" doi="10.4049/jimmunol.1800649" pmid="30061200" label="89." text="Lakshmi et al., 2018"}} Lakshmi, Reddy, Banno et al. (2018). Airway epithelial cell peroxisome proliferator-activated receptor γ regulates inflammation and mucin expression in allergic airway disease J. Immunol.
- {{cite key="CR90" doi="10.1016/j.chpulm.2023.100018" pmid="42548539" label="90." text="Ghosh et al., 2023"}} Ghosh (2023). Pulmonary manifestations of inflammatory bowel disease and treatment strategies CHEST Pulmon.
- {{cite key="CR91" doi="10.1038/s41586-020-2188-x" pmid="32296183" label="91." text="Luck et al., 2020"}} Luck (2020). A reference map of the human binary protein interactome Nature
- {{cite key="CR92" label="92." text="92."}}  ().
- {{cite key="CR93" doi="10.1016/j.medj.2022.05.002" pmid="35649411" label="93." text="93."}}  ().
- {{cite key="CR94" doi="10.1073/pnas.2115601119" pmid="34930827" label="94." text="94."}}  ().
- {{cite key="CR95" doi="10.1158/0008-5472.CAN-19-0122" pmid="31289135" label="95." text="Prieto-Vila et al., 2019"}} Prieto-Vila (2019). Single-cell analysis reveals a preexisting drug-resistant subpopulation in the luminal breast cancer subtype Cancer Res.
- {{cite key="CR96" doi="10.1093/nar/gkab897" pmid="34634794" label="96." text="96."}}  ().
- {{cite key="CR97" doi="10.1038/s41467-023-35832-6" pmid="36720863" label="97." text="97."}}  ().
- {{cite key="CR98" label="98." text="98."}}  ().
- {{cite key="CR99" doi="10.1038/s41551-022-00997-w" pmid="36564627" label="99." text="99."}}  ().
- {{cite key="CR100" doi="10.3389/fimmu.2021.702636" pmid="34322133" label="100." text="100."}}  ().
- {{cite key="CR101" doi="10.1093/nar/gky1079" pmid="30476227" label="101." text="101."}}  ().
- {{cite key="CR102" doi="10.1093/nar/gkj109" pmid="16381927" label="102." text="102."}}  ().
- {{cite key="CR103" doi="10.1126/science.1257601" pmid="25700523" label="103." text="Menche et al., 2015"}} Menche (2015). Uncovering disease–disease relationships through the incomplete interactome Science
- {{cite key="CR104" doi="10.1038/s41596-020-0292-x" pmid="32103204" label="104." text="104."}}  ().
- {{cite key="CR105" doi="10.1016/j.cels.2019.05.003" pmid="31176620" label="105." text="105."}}  ().
- {{cite key="CR106" doi="10.1093/nar/gkq968" pmid="21030441" label="106." text="106."}}  ().
- {{cite key="CR107" label="107." text="107."}}  ().
- {{cite key="CR108" label="108." text="108."}}  ().
- {{cite key="CR109" label="109." text="Caliński et al., 1974"}} Caliński, Harabasz (1974). A dendrite method for cluster analysis Commun. Stat.
- {{cite key="CR110" label="110." text="110."}}  ().
- {{cite key="CR111" label="111." text="111."}}  ().
- {{cite key="CR112" label="112." text="112."}}  ().
- {{cite key="CR113" doi="10.21105/joss.03021" label="113." text="Waskom et al., 2021"}} Waskom (2021). seaborn: statistical data visualization J. Open Source Softw.
- {{cite key="CR114" doi="10.1126/scitranslmed.aag1166" pmid="28356508" label="114." text="Finan et al., 2017"}} Finan (2017). The druggable genome and support for target identification and validation in drug development Sci. Transl. Med.
- {{cite key="CR115" doi="10.21105/joss.00861" label="115." text="McInnes et al., 2018"}} McInnes, Healy, Saul et al. (2018). UMAP: uniform manifold approximation and projection J. Open Source Softw.
- {{cite key="CR116" label="116." text="116."}}  ().
- {{cite key="CR117" doi="10.1038/s41592-019-0686-2" pmid="32015543" label="117." text="Virtanen et al., 2020"}} Virtanen (2020). SciPy 1.0: fundamental algorithms for scientific computing in Python Nat. Methods
- {{cite key="CR118" label="118." text="118."}}  ().
