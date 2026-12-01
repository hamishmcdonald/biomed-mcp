---
title: "Structure-based drug design with equivariant diffusion models"
year: "2024"
doi: "10.1038/s43588-024-00737-x"
source_format: "xml"
source_path: "levin_archive/papers/2024ArneStructureBasedDrugDesignWithEquivariantDiffusionModels.xml"
quality: "ok"
quality_reasons: ""
---

# Structure-based drug design with equivariant diffusion models

## Abstract

Structure-based drug design (SBDD) aims to design small-molecule ligands that bind with high affinity and specificity to pre-determined protein targets. Generative SBDD methods leverage structural data of drugs with their protein targets to propose new drug candidates. However, most existing methods focus exclusively on bottom-up de novo design of compounds or tackle other drug development challenges with task-specific models. The latter requires curation of suitable datasets, careful engineering of the models and retraining from scratch for each task. Here we show how a single pretrained diffusion model can be applied to a broader range of problems, such as off-the-shelf property optimization, explicit negative design and partial molecular design with inpainting. We formulate SBDD as a three-dimensional conditional generation problem and present DiffSBDD, an SE(3)-equivariant diffusion model that generates novel ligands conditioned on protein pockets. Furthermore, we show how additional constraints can be used to improve the generated drug candidates according to a variety of computational metrics.

## Main

The rational design of small molecules with drug-like properties remains an outstanding challenge in both fundamental and biopharmaceutical research. Structure-based drug design (SBDD) aims to find small-molecule ligands that bind to specific three-dimensional (3D) sites in proteins with high affinity and specificity{{cite key="CR1" doi="10.1016/j.chembiol.2003.09.002" pmid="14522049" label="1." text="Anderson, 2003"}}. Traditionally, SBDD campaigns are usually initiated either by high-throughput experimental or virtual screening{{cite key="CR2" doi="10.1016/s1359-6446(02)02483-2" pmid="12546894" label="2." text="Lyne, 2002"}},{{cite key="CR3" doi="10.1038/nature03197" pmid="15602552" label="3." text="Shoichet, 2004"}} of large chemical databases. In general, these approaches are expensive and time-consuming, but they also restrict the exploration of the chemical space to previously studied molecules, with a further emphasis usually placed on commercial availability{{cite key="CR4" doi="10.1021/ci049714" pmid="15667143" label="4." text="Irwin et al., 2005"}}. Moreover, the optimization of initial lead molecules is often a biased process, with strong reliance on human intuition{{cite key="CR5" doi="10.3390/molecules200713384" pmid="26205061" label="5." text="Ferreira et al., 2015"}}. Recent advances in geometric deep learning, especially in modeling 3D structures of biomolecules{{cite key="CR6" label="6." text="6."}}–{{cite key="CR8" doi="10.1016/j.cels.2023.10.006" pmid="37972559" label="8." text="Khakzad, 2023"}}, provide a promising direction for SBDD{{cite key="CR9" doi="10.1093/bib/bbab159" pmid="34013350" label="9." text="9."}}. Despite considerable progress in the use of deep learning as surrogate docking models{{cite key="CR10" label="10." text="10."}}–{{cite key="CR12" label="12." text="12."}}, deep learning-based design of ligands that bind to target proteins remains an overarching problem in molecular modeling. Early attempts have been made to represent molecules as atomic density maps, with variational autoencoders generating new atomic density maps corresponding to novel molecules{{cite key="CR13" doi="10.1039/d1sc05976a" pmid="35356675" label="13." text="Ragoza et al., 2022"}}. However, it is non-trivial to map atomic density maps back to molecular space, requiring an additional atom-fitting stage. An alternative is to represent molecules as 3D graphs with atomic coordinates and types, which naturally circumvents the postprocessing steps. Li et al.{{cite key="CR14" doi="10.1039/d1sc04444c" pmid="34760151" label="14." text="Li et al., 2021"}} proposed an autoregressive generative model to sample ligands given the protein pocket as a conditioning constraint. Peng et al.{{cite key="CR15" label="15." text="15."}} improved this method by using an E(3)-equivariant graph neural network (GNN), which respects rotation and translation symmetries in 3D space. Similarly, Drotár et al.{{cite key="CR16" label="16." text="16."}} and Liu et al.{{cite key="CR17" label="17." text="17."}} used autoregressive models to generate atoms sequentially and incorporate angles during the generation process. However, the main premise of sequential generation methods may not hold in real scenarios, as it imposes an artificial ordering scheme in the generation process and, as a result, the global context of the generated ligands may be lost. Very recently, a number of diffusion models have been put forward for target-specific molecule design{{cite key="CR18" label="18." text="18."}}–{{cite key="CR22" doi="10.1038/s43588-023-00532-0" pmid="38177755" label="22." text="22."}}. These models place all atoms simultaneously, allowing them to reason about the whole molecule at once and typically enabling faster sampling. While this class of models has already shown great promise in de novo ligand generation, their potential in other parts of the drug design pipeline has not been thoroughly explored.

In this study, we propose DiffSBDD, an SE(3)-equivariant 3D conditional diffusion model for SBDD that respects translation, rotation and permutation symmetries. To evaluate our approach, we first show that diffusion models are a powerful framework for learning the distribution of 3D molecular data by generating new target-specific ligands de novo without additional constraints or optimizing a particular property (‘DiffSBDD captures the underlying data distribution’ section). We then demonstrate how the flexibility of diffusion models enables partial molecular redesign to incorporate specific design constraints without needing to develop specialized models (‘Generating chemical matter from known substructures’ section), and iterative improvement of molecular properties measured by user-specified oracles (‘Iterative search for better molecule candidates’ section). While we provide empirical results for only our model, the methodology can be readily used in combination with other recently published diffusion models for small-molecule design{{cite key="CR18" label="18." text="18."}}–{{cite key="CR22" doi="10.1038/s43588-023-00532-0" pmid="38177755" label="22." text="22."}}.

## Equivariant diffusion models for SBDD

We leverage equivariant denoising diffusion probabilistic models (DDPMs){{cite key="CR23" label="23." text="Ho et al., 2020"}},{{cite key="CR24" label="24." text="24."}} to generate molecules and binding conformations jointly for a given protein target. Figure 1a schematically depicts the 3D diffusion procedure. During training, varying amounts of random noise are applied to 3D structures of real ligands and a neural network learns to predict the noiseless features of the molecules. For sampling, these predictions are used to parameterize denoising transition probabilities, which allow us to gradually move a sample from a standard normal distribution onto the data manifold. Both the protein and the ligand are represented as 3D point clouds, where atom types are encoded as one-hot vectors and all objects are processed as graphs. For improved computational efficiency, we define independently tunable distance cut-offs for intermolecular edges between nodes of the ligand and pocket and intramolecular edges between two nodes from the same molecule (Fig. 1b). This means that information is propagated only between spatially proximal atoms. Our neural network is designed to respect natural symmetries of the molecular system, which include rotations and translations but exclude non-superposable transformations. That is, we process rigid transformations in an equivariant way but not reflections. This design choice is motivated by well-studied examples of drugs whose stereochemistry affects their activity and toxicity. For instance, the antidepressant citalopram (Fig. 1e) has two enantiomers but only the *S* enantiomer has the desired therapeutic effect. The difference between the *S* and *R* forms of the molecule, however, is only detectable by a reflection-sensitive GNN (Supplementary Section 4). Further technical details of the diffusion framework and equivariant neural network (Fig. 1f) are described in ‘Denoising diffusion probabilistic models’ and ‘SE(3)-equivariant GNNs’ in Methods.Fig. 1Method overview.**a**, The diffusion process *q* yields a noised version \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\bf{z}}}_{t}^{({\mathrm{L}})}zt(L) of the original atomic point cloud \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\bf{z}}}_{{\rm{data}}}^{({\mathrm{L}})}zdata(L) for a time step *t* ≤ *T*. The neural network model is trained to approximate the reverse process conditioned on the target protein structure \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\bf{z}}}_{{\rm{data}}}^{({\mathrm{P}})}zdata(P). Once trained, an initial noisy point cloud is sampled from a Gaussian distribution \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\bf{z}}}_{T}^{({\mathrm{L}})} \sim {\mathcal{N}}\left({\bf{0}},{\bf{I}}\right)zT(L)~N0,I and progressively denoised using the learned transition probability *p**θ*. Covalent bonds are added to the resultant point cloud at the end of the generation. Optionally, fixed substructures (for instance, fragments) can be provided to condition the generative process. Carbon, oxygen and nitrogen atoms are shown in orange, red and blue, respectively. **b**, Each state is processed as a graph where edges are introduced according to edge type-specific distance thresholds, for instance, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {d}_{\max }^{{\mathrm{L}}-{\mathrm{L}}}dmaxL−L and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {d}_{\max }^{{\mathrm{L}}-{\mathrm{P}}}dmaxL−P. **c**, To generate new chemical matter conditioned on molecular substructures, we apply the learned denoising process to the entire molecule (superscript ‘gen’), but at every step we replace the prediction for the static substructure with the ground-truth noised version computed with *q* (superscript ‘input’). The protein context (gray) remains unchanged in every step. **d**, To tune molecular features, we find variations of a starting molecule by applying small amounts of noise and running an appropriate number of denoising steps. The new set of molecules is ranked by an oracle and the procedure is repeated for the best-scoring candidates. **e**, DiffSBDD is sensitive to reflections and can thus distinguish molecules with different stereochemistry. **f**, The neural network backbone is composed of MLPs that map scalar features *h* of ligand and pockets nodes into a joint embedding space, and SE(3)-equivariant message passing layers that operate on these features, each node’s coordinates *x* and a time step embedding *t*. It outputs the predicted noise values \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \hat{\epsilon }ϵ^ for every vertex.

To condition the 3D generative model on the structure of the protein pocket, we consider two distinct approaches. In the first approach, DiffSBDD-cond, we provide fixed 3D context in each step of the denoising process. To this end, we supplement the ligand atomic point cloud \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\bf{z}}}_{t}^{({\mathrm{L}})}zt(L), denoted by superscript L and diffusion time step *t*, with protein pocket nodes \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\bf{z}}}_{{\rm{data}}}^{({\mathrm{P}})}zdata(P), denoted by superscript P, that remain unchanged throughout the reverse diffusion process (Fig. 1a). For the second method, DiffSBDD-joint, we initially train a diffusion model to approximate the joint distribution \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 p({{\bf{z}}}_{{\rm{data}}}^{({\mathrm{L}})},{{\bf{z}}}_{{\rm{data}}}^{({\mathrm{P}})})p(zdata(L),zdata(P)) of ligand–pocket pairs, and inject information about target pockets only at inference time. The methodology is analogous to the substructure inpainting approach described below (‘Inpainting’ in Methods and Fig. 1c). Both approaches are equally applicable to the small-molecule design task and in practice differ in only whether the neural network expects the original pocket or a noisy version as input.

## DiffSBDD captures the underlying data distribution

As a first test to our model, we probe its ability to accurately represent the properties of real binders, and compare the results with Pocket2Mol{{cite key="CR15" label="15." text="15."}}, ResGen{{cite key="CR25" label="25." text="25."}}, PocketFlow{{cite key="CR26" doi="10.1038/s42256-024-00808-8" label="26." text="Jiang, 2024"}} and DeepICL{{cite key="CR27" doi="10.1038/s41467-024-47011-2" pmid="38538598" label="27." text="Zhung et al., 2024"}}, four recently published autoregressive models, which represent the previous state-of-the-art class of machine learning models for SBDD. We use publicly available code and weights of the models (see ‘Code availability’). Note that not all baseline models have been trained on identical training sets (see ‘Experimental set-up’ in Methods).

Figure 2a shows that both DiffSBDD and Pocket2Mol Vina scores are centered around the reference but the spread is larger in the case of the diffusion models, which means that their samples contain larger fractions of low-scoring molecules but also ligands that potentially bind more tightly than the native counterparts. The greater abundance of high-scoring molecules is particularly important in anticipation of downstream design applications, where we often look for the most competitive binder rather than average candidates. A similar observation holds for the Binding MOAD{{cite key="CR28" doi="10.1002/prot.20512" pmid="15971202" label="28." text="Hu et al., 2005"}} dataset with experimentally determined binding complexes. However, unlike the CrossDocked case, docking scores are worse on average than the scores of corresponding reference ligands from this dataset. We believe the reason to be twofold: the Binding MOAD training set is much smaller and also contains more challenging ground-truth ligands (native binders) whereas CrossDocked complexes can have unrealistic protein–ligand interactions. This hypothesis is supported by less favorable Vina scores of reference molecules from the synthetic dataset on average (−7.68 versus −9.17). This result underscores the importance of high-quality training sets for SBDD models that aim to design high-affinity binders. Lastly, the DiffSBDD models also produce molecules that are slightly more similar to the reference on average (Fig. 2a,d) and contain a comparable amount of five- and six-membered rings to natural ligands (Fig. 2b,e). However, very small and very large ring systems consisting of less than four or more than seven atoms, respectively, are typically over-represented in DiffSBDD molecules. It is worth mentioning that differences between the two conditioning approaches (DiffSBDD-cond and DiffSBDD-joint) are typically much smaller than the differences between DiffSBDD and other models. Thus, the empirical evidence does not clearly favor one conditioned diffusion approach over the other. Additional tests of the distribution learning capabilities are summarized in Supplementary Section 5.1.Fig. 2Evaluation of distribution learning capabilities and generated examples.All targets are taken from the CrossDocked and Binding MOAD test sets. **a**, Comparison of generated molecules with the reference molecule from the same pocket. We compare the Tanimoto similarity of the molecular fingerprints and compute the difference Vinagen − Vinaref between their Vina docking scores. *n* = 7,800, 7,800, 7,642, 8,932, 7,800 and 7,733, from left to right. **b**, Average number of rings of different sizes per generated molecule. **c**, Example molecules generated by DiffSBDD-cond for a pocket from the CrossDocked test set. We compared all generated molecules with the approximately 4.2 million compounds from the Enamine Screening Collection, and selected the three closest hits with drug-likeness QED > 0.5. Vina docking score, QED drug-likeness score and fingerprint similarity to the most similar Enamine molecules are reported in each case. **d**–**f**, The same analyses as in **a**–**c** but for target pockets from the Binding MOAD test set. *n* = 11,623, 11,581, 15,718, 13,072 and 11,900, from left to right. Carbon atoms are shown in orange or magenta. Oxygen, nitrogen, sulfur, chlorine and fluorine are shown in red, dark blue, yellow, green and light blue, respectively. All box plots within violins include the median line, a box denoting the interquartile range (IQR) and whiskers showing data within ±1.5 × IQR.Source data

Figure 2c,f shows a representative selection of molecules for one target from each test set. The selection is filtered to contain examples that are drug-like (quantitative estimate of drug-likeness (QED) > 0.5) and similar to purchasable molecules from the Enamine Screening Collection. These filters represent favorable properties one might look for in a drug design campaign. The target with Protein Data Bank (PDB) identifier 6c0b, for example, is a human receptor that is involved in microbial infection{{cite key="CR29" doi="10.1126/science.aar1999" pmid="29748286" label="29." text="Chen, 2018"}} and possibly tumor suppression{{cite key="CR30" doi="10.3892/or.2015.3811" pmid="25695658" label="30." text="Ding, 2016"}}. The reference molecule, a long fatty acid (Fig. 2f, bottom) that aids receptor binding{{cite key="CR29" doi="10.1126/science.aar1999" pmid="29748286" label="29." text="Chen, 2018"}}, has too high a number of rotatable bonds and low a number of hydrogen bond donors/acceptors to be considered a suitable drug-like compound (QED = 0.36). Our model, however, generates drug-like (QED = 0.87 in the first example) and suitably sized molecules by adding aromatic rings connected by a few rotatable bonds, which allows the molecules to adopt a complementary binding geometry and is entropically favorable by reducing the degrees of freedom, a classic approach in medicinal chemistry{{cite key="CR31" doi="10.1016/j.drudis.2009.07.014" pmid="19729075" label="31." text="Ritchie et al., 2009"}}. Larger random samples of generated molecules are presented in Supplementary Figs. 8 and 9. Moreover, Supplementary Table 4 summarizes the fractions of novel and unique generated molecules.

## Generating chemical matter from known substructures

In drug discovery, it is common to design molecules around previously identified active substructures. For example, some important tasks are to design a scaffold around a set of functional groups (scaffold hopping) or extend an existing fragment to make a whole molecule (fragment growing). Generating compounds, or parts thereof, conditioned on a given molecular context is reminiscent of inpainting, a technique originally introduced for completing missing parts of images{{cite key="CR32" label="32." text="32."}},{{cite key="CR33" label="33." text="33."}} but also adopted in other domains, including biomolecular structures{{cite key="CR34" doi="10.1126/science.abn2100" pmid="35862514" label="34." text="Wang, 2022"}}. We can realize a number of drug discovery sub-tasks via an inpainting technique known as the ‘replacement method’{{cite key="CR33" label="33." text="33."}},{{cite key="CR35" label="35." text="Ho, 2022"}}, whereby we add new atoms in and around fixed regions of the substructure to design whole molecules (Fig. 1c and ‘Inpainting’ in Methods). Unlike previous methods, using DiffSBDD in this way does not require retraining a model on any specialized or synthetic datasets. Curating such datasets is often time and labor intensive, and typically relies on potentially sub-optimal assumptions (for example, definition of fragments) to convert a general dataset of small molecules into a task-specific dataset that can be used to train specialized models. With our proposed approach, by contrast, the simple definition of an arbitrary binary mask is sufficient for the diffusion model to generalize to any inpainting task while using a neural network trained on all available protein–ligand data in raw form. Examples of five different design applications can be found in Extended Data Fig. 1. A systematic test on the Binding MOAD test set in the tasks of linker design, scaffold hopping and scaffold elaboration is presented in Supplementary Section 5.5. We find that constraining fixed regions to highly complementary substructures within the protein pocket substantially enhances Vina scores compared with the baseline version of DiffSBDD in all three tasks. For fragment linking, our general sampling strategy even achieves results comparable to the specialist model DiffLinker{{cite key="CR36" label="36." text="36."}}.

## Iterative search for better molecule candidates

For hit identification and optimization of lead molecules in real use cases, it is not enough to just sample molecules from the whole training data distribution. Instead, we are usually interested in the better-performing tail of the distribution, and only want to pursue the most promising candidates. As we could show that DiffSBDD recapitulates the chemical space of the training set including high-scoring molecules, we should always find promising drug candidates with strong docking scores, synthetic accessibility and other desired properties. Here we propose a simple protocol to access them efficiently through repeated noising/denoising combined with selection of the most promising candidates in each iteration (Fig. 1d and ‘Implementation details’ in Methods). Optimization of synthetic accessibility, QED and Vina scores is demonstrated in Extended Data Fig. 2a–d.

Furthermore, we consider the challenging case of highly selective kinase inhibitor design (Extended Data Fig. 2e–g). In our experiment, we perform positive design against our on-target kinase BIKE (PDB code 4w9w) while simultaneously performing negative design against the structurally similar off-target kinase MPSK1 (PDB code 2buj) (Extended Data Fig. 2e). Within five rounds of optimization, we managed to improve the on-target docking score from −7.2 to −13.9 while simultaneously decreasing the off-target value from −10.8 to −8.7, demonstrating substantially improved specificity.

## Conclusion

Many machine learning methods for SBDD focus exclusively on the de novo generation of new ligands from scratch, which often limits their sample quality and synthesizability, and ultimately hinders lab validation of designs. While the purely de novo design of chemical matter remains challenging for our diffusion model, we could show that learning-based tools are ready to be incorporated in drug development pipelines if additional design constraints are enforced. Constraining the problem to realistic substructures such as fragments or scaffolds leads to better designs because it prevents the neural network from overly hallucinating. Retaining substructures of previously synthesized molecules holds promise in facilitating chemical synthesis and experimental testing. Moreover, the capability to further ‘locally’ (in chemical space) optimize designed ligands is important in real-world drug discovery and effectively improves the quality of the initial designs. For similar applications, previous studies typically resorted to specialized models that were trained on tailored datasets and performed well on only narrowly defined tasks. Here we provided evidence that a powerful general diffusion model can be used as a drop-in replacement for these specialized models if the sampling procedure is modified appropriately. This means in the future we can expect better performance in all discussed sub-tasks, solely by improving the distribution learning capabilities and sample quality of the main model.

## Methods

## Denoising diffusion probabilistic models

DDPMs{{cite key="CR23" label="23." text="Ho et al., 2020"}} are a class of generative models inspired by non-equilibrium thermodynamics. In brief, they define a Markovian chain of random diffusion steps by slowly adding noise to sample data and then learning the reverse of this process (typically via a neural network) to reconstruct data samples from noise.

In this work, we closely follow the framework developed by Hoogeboom et al.{{cite key="CR24" label="24." text="24."}}. In our setting, data samples are atomic point clouds **z**data = [**x**, **h**] with 3D geometric coordinates \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\bf{x}}\in {{\mathbb{R}}}^{N\times 3}x∈RN×3 and categorical features \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\bf{h}}\in {{\mathbb{R}}}^{N\times d}h∈RN×d, where *N* is the number of atoms. A fixed noise process1\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 q\left({{\bf{z}}}_{t}| {{\bf{z}}}_{{\rm{data}}}\right)={\mathcal{N}}\left({{\bf{z}}}_{t}| {\alpha }_{t}{{\bf{z}}}_{{\rm{data}}},{\sigma }_{t}^{2}{I}\right)qzt∣zdata=Nzt∣αtzdata,σt2Iadds noise to the data **z**data and produces a latent noised representation **z***t* for *t* = 0, …, *T*. \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\sigma }_{t}^{2}σt2 is the variance of the Gaussian noise distribution. *α**t* controls the signal-to-noise ratio \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \,\text{SNR}\,(t)={\alpha }_{t}^{2}/{\sigma }_{t}^{2}SNR(t)=αt2/σt2 and follows either a learned or pre-defined schedule from *α*0 ≈ 1 to *α**T* ≈ 0 (ref. {{cite key="CR37" label="37." text="Kingma et al., 2021"}}). We choose a variance-preserving noising process{{cite key="CR32" label="32." text="32."}} with \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\alpha }_{t}=\sqrt{1-{\sigma }_{t}^{2}}αt=1−σt2. *I* is an identity matrix.

As the noising process is Markovian, we can write the denoising transition from time step *t* to *s* < *t* in closed form as2\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 q({{\bf{z}}}_{s}| {{\bf{z}}}_{{\rm{data}}},{{\bf{z}}}_{t})={\mathcal{N}}\left({{\bf{z}}}_{s}\left\vert \frac{{\alpha }_{t| s}{\sigma }_{s}^{2}}{{\sigma }_{t}^{2}}\right.{{\bf{z}}}_{t}+\frac{{\alpha }_{s}{\sigma }_{t| s}^{2}}{{\sigma }_{t}^{2}}{{\bf{z}}}_{{\rm{data}}},\frac{{\sigma }_{t| s}^{2}{\sigma }_{s}^{2}}{{\sigma }_{t}^{2}}{I}\right)q(zs∣zdata,zt)=Nzsαt∣sσs2σt2zt+αsσt∣s2σt2zdata,σt∣s2σs2σt2Iwith \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\alpha }_{t| s}=\frac{{\alpha }_{t}}{{\alpha }_{s}}αt∣s=αtαs and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\sigma }_{t| s}^{2}={\sigma }_{t}^{2}-{\alpha }_{t| s}^{2}{\sigma }_{s}^{2}σt∣s2=σt2−αt∣s2σs2 following the notation of Hoogeboom et al.{{cite key="CR24" label="24." text="24."}}. This true denoising process depends on the data sample **z**data, which is not available when using the model for generating new samples. Instead, a neural network *ϕ**θ*, where *θ* indicates trainable parameters, is used to approximate the sample \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\hat{{\bf{z}}}}_{{\rm{data}}}z^data. More specifically, we can reparameterize equation (1) as **z***t* = *α**t***z**data + *σ**t***ϵ** with \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\bf{\upepsilon }} \sim {\mathcal{N}}({\bf{0}},{I})𝛆~N(0,I) and directly predict the Gaussian noise \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\hat{{\bf{\upepsilon }}}}_{\theta }={\phi }_{\theta }({{\bf{z}}}_{t},t)𝛆^θ=ϕθ(zt,t). Thus, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\hat{{\bf{z}}}}_{{\rm{data}}}z^data is simply given as \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\hat{{\bf{z}}}}_{{\rm{data}}}=\frac{1}{{\alpha }_{t}}{{\bf{z}}}_{t}-\frac{{\sigma }_{t}}{{\alpha }_{t}}{\hat{{\bf{\upepsilon }}}}_{\theta }z^data=1αtzt−σtαt𝛆^θ.

The neural network is trained to maximize the likelihood of observed data by optimizing a variational lower bound on the data, which is equivalent to the simplified training objective \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathcal{L}}}_{{\rm{train}}}=\frac{1}{2}| | {\bf{\upepsilon }}-{\phi }_{\theta }({{\bf{z}}}_{t},t)| {| }^{2}Ltrain=12∣∣𝛆−ϕθ(zt,t)∣∣2 up to a scale factor{{cite key="CR23" label="23." text="Ho et al., 2020"}},{{cite key="CR37" label="37." text="Kingma et al., 2021"}}. See Supplementary Section 1 for details.

## Equivariance

Structural biology remains a rather data-sparse domain. It is therefore common practice to encode known geometric constraints, typically equivariance to rotations and translations, directly into the neural network architecture, thereby facilitating the learning task because possible neural operations are limited to a meaningful subset. In the 3D molecule-generation setting, we explicitly exclude reflection-equivariant operations because they would make the model blind to some aspects of stereochemistry. It is known that different stereoisomers can have fundamentally different therapeutic effects (for example, ref. {{cite key="CR38" doi="10.1097/00004850-200405000-00005" pmid="15107657" label="38." text="Lepola et al., 2004"}}; Fig. 1e) and might even lead to unforeseen off-target activity and hence toxicity. We therefore developed a reflection-sensitive system that is SE(3)-equivariant rather than E(3)-equivariant although the latter is more commonly adopted in related studies{{cite key="CR18" label="18." text="18."}},{{cite key="CR24" label="24." text="24."}},{{cite key="CR39" label="39." text="39."}}.

Technically, we ensure SE(3)-equivariance in the following sense: evaluating the likelihood of a molecule \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\bf{x}}}^{({\mathrm{L}})}\in {{\mathbb{R}}}^{3\times {N}_{{\mathrm{L}}}}x(L)∈R3×NL given the 3D representation of a protein pocket \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\bf{x}}}^{({\mathrm{P}})}\in {{\mathbb{R}}}^{3\times {N}_{{\mathrm{P}}}}x(P)∈R3×NP should not depend on global SE(3)-transformations of the system, meaning *p*(*R***x**(L) + **t**∣*R***x**(P) + **t**) = *p*(**x**(L)∣**x**(P)) for orthogonal \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {R}\in {{\mathbb{R}}}^{3\times 3}R∈R3×3 with *R**T**R* = *I*, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \det ({R})=1det(R)=1 and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\bf{t}}\in {{\mathbb{R}}}^{3}t∈R3 added column-wise. At the same time, it should be possible to generate samples **x**(L) ~ *p*(**x**(L)∣**x**(P)) from this conditional probability distribution so that equivalently transformed ligands *R***x**(L) + **t** are sampled with the same probability if the input pocket is rotated and translated and we sample from *p*(*R***x**(L) + **t**∣*R***x**(P) + **t**). This definition explicitly excludes reflections that are connected with chirality and can alter the biomolecule’s properties. Node-type features, which transform invariantly, are ignored in this discussion for simpler notation.

In our set-up, equivariance to the orthogonal group *O*(3) (comprising rotations and reflections) is achieved because we model both prior and transition probabilities with isotropic Gaussians where the mean vector transforms equivariantly with respect to rotations of the context (see Hoogeboom et al.{{cite key="CR24" label="24." text="24."}} and Supplementary Section 3). Ensuring translation equivariance, however, is harder because the transition probabilities *p*(**z***t*−1∣**z***t*) are not inherently translation-equivariant. To circumvent this issue, we follow previous studies{{cite key="CR24" label="24." text="24."}},{{cite key="CR40" label="40." text="40."}} by limiting the whole sampling process to a linear subspace where the center of mass (COM) of the system is zero. In practice, this is achieved by subtracting the COM of the system before performing likelihood computations or denoising steps. As equivariance of the transition probabilities depends on the parameterization of the noise predictor \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\hat{{\bf{\upepsilon }}}}_{\theta }𝛆^θ, we can make the model sensitive to reflections with a simple additive cross-product term in the neural network’s coordinate update as discussed in the next section and Supplementary Section 4.

## SE(3)-equivariant GNNs

A function \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 f:{\mathcal{X}}\to {\mathcal{Y}}f:X→Y is said to be equivariant with respect to the group *G* if *f*(*g*.**x**) = *g*.*f*(**x**), where *g*. denotes the action of the group element *g* ∈ *G* on \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathcal{X}}X and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathcal{Y}}Y (ref. {{cite key="CR41" label="41." text="41."}}). GNNs are learnable functions that process graph-structured data in a permutation-equivariant way, making them particularly useful for molecular systems where nodes do not have an intrinsic order. Permutation invariance means that GNN(*ΠX*) = *Π*GNN(*X*) where *Π* is an *n* × *n* permutation matrix acting on the node feature matrix.

As the nodes of the molecular graph represent the 3D coordinates of atoms, we are interested in additional equivariance with respect to the Euclidean group E(3) or rigid transformations. An E(3)-equivariant GNN (EGNN) satisfies EGNN(*ΠXA* + **b**) = *Π* EGNN(*X*)*A* + **b** for an orthogonal 3 × 3 matrix *A* with *A*⊤*A* = *I* and some translation vector **b** added row-wise.

In our case, as the nodes have both geometric atomic coordinates **x** as well as atomic type features **h**, we can use a simple implementation of EGNN proposed by Satorras et al.{{cite key="CR39" label="39." text="39."}}, in which the updates for features **h** and coordinates **x** of node *i* at layer *l* are computed as follows:3\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\bf{m}}}_{ij}={\phi }_{e}\left({{\bf{h}}}_{i}^{l},{{\bf{h}}}_{j}^{l},{d}_{ij}^{\,2},{a}_{ij}\right),\,{\tilde{e}}_{ij}={\phi }_{{\rm{att}}}\left({{\bf{m}}}_{ij}\right)mij=ϕehil,hjl,dij2,aij,e~ij=ϕattmij4\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\bf{h}}}_{i}^{l+1}={\phi }_{h}\left({{\bf{h}}}_{i}^{l},\sum _{j\ne i}{\tilde{e}}_{ij}{{\bf{m}}}_{ij}\right)hil+1=ϕhhil,∑j≠ie~ijmij5\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\bf{x}}}_{i}^{l+1}={{\bf{x}}}_{i}^{l}+\sum _{j\ne i}\frac{{{\bf{x}}}_{i}^{l}-{{\bf{x}}}_{j}^{l}}{{d}_{ij}+1}{\phi }_{x}\left({{\bf{h}}}_{i}^{l},{{\bf{h}}}_{j}^{l},{d}_{ij}^{2},{a}_{ij}\right)xil+1=xil+∑j≠ixil−xjldij+1ϕxhil,hjl,dij2,aijwhere *ϕ**e*, *ϕ*att, *ϕ**h* and *ϕ**x* are learnable multilayer perceptrons (MLPs) and *d**i**j* and *a**i**j* are the relative distances and edge features between nodes *i* and *j* respectively. *m**ij* and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \tilde{e}_{ij}e~ij are messages and attention coefficients, respectively. Following Igashov et al.{{cite key="CR36" label="36." text="36."}}, we do not update the coordinates of nodes that belong to the pocket to ensure the 3D protein context remains fixed throughout the EGNN layers.

We can break the symmetry to reflections and thereby make the GNN layer SE(3)-equivariant by adding a cross-product-dependent term to the coordinate update, which changes sign under reflection:6\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\bf{x}}}_{i}^{l+1}={{\bf{x}}}_{i}^{l}+\sum _{j\ne i}\frac{{{\bf{x}}}_{i}^{l}-{{\bf{x}}}_{j}^{l}}{{d}_{ij}+1}{\phi }_{x}^{d}\left({{\bf{h}}}_{i}^{l},{{\bf{h}}}_{j}^{l},{d}_{ij}^{2},{a}_{ij}\right)xil+1=xil+∑j≠ixil−xjldij+1ϕxdhil,hjl,dij2,aij7\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 +\frac{\left({{\bf{x}}}_{i}^{l}-{\bar{{\bf{x}}}}^{l}\right)\times \left({{\bf{x}}}_{j}^{l}-{\bar{{\bf{x}}}}^{l}\right)}{\parallel \left({{\bf{x}}}_{i}^{l}-{\bar{{\bf{x}}}}^{l}\right)\times \left({{\bf{x}}}_{j}^{l}-{\bar{{\bf{x}}}}^{l}\right)\parallel +1}{\phi }_{x}^{\times }\left({{\bf{h}}}_{i}^{l},{{\bf{h}}}_{j}^{l},{d}_{ij}^{2},{a}_{ij}\right).+xil−x¯l×xjl−x¯l∥xil−x¯l×xjl−x¯l∥+1ϕx×hil,hjl,dij2,aij.Here, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\bar{{\bf{x}}}}^{l}x¯l denotes the COM of all nodes at layer *l*. \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\phi }_{x}^{\times }ϕx× is an additional MLP. The desired SE(3)-equivariance of this modification is discussed in Supplementary Section 4.

## Inpainting

For molecular inpainting as shown in Fig. 1c, a subset of all atoms is fixed and serves as the molecular context we want to condition on. All other atoms are generated by the DDPM. To this end, we sample a diffused representation \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\bf{z}}}_{t}^{{\rm{input}}}ztinput of the fixed atoms **z**data at every time step *t* in addition to the predicted latent representation \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {z}_{t}^{\,{\rm{gen}}}ztgen. A set of mask indices \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathcal{M}}M uniquely identifies nodes corresponding to fixed atoms in \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\bf{z}}}_{t}^{\,{\rm{gen}}}ztgen. Note that \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\bf{z}}}_{t}^{{\rm{input}}}ztinput contains exactly \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 | {\mathcal{M}}|∣M∣ atoms while \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {z}_{t}^{\,{\rm{gen}}}ztgen is bigger. For every denoising step, we then replace the generated atoms corresponding to fixed nodes (\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\bf{z}}}_{t-1,i\in {\mathcal{M}}}^{\,{\rm{gen}}}zt−1,i∈Mgen) with their forward noised counterparts:8\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\bf{z}}}_{t-1}^{{\rm{input}}} \sim q\left({{\bf{z}}}_{t-1}| {{\bf{z}}}_{{\rm{data}}}\right)zt−1input~qzt−1∣zdata9\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\bf{z}}}_{t-1}^{{\rm{gen}}} \sim {p}_{\theta }\left({{\bf{z}}}_{t-1}| {{\bf{z}}}_{t}\right)zt−1gen~pθzt−1∣zt10\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\bf{z}}}_{t-1}=\left[{{\bf{z}}}_{t-1}^{{\rm{input}}},{{\bf{z}}}_{t-1,i\notin {\mathcal{M}}}^{{\rm{gen}}}\right].zt−1=zt−1input,zt−1,i∉Mgen.In this manner, we traverse the Markov chain in reverse order from *t* = *T* to *t* = 0 to generate conditional samples. Because the noise schedule decreases the noising process’s variance to almost zero at *t* = 0 (‘Denoising diffusion probabilistic models’ section), the final sample is guaranteed to contain an unperturbed representation of the fixed atoms. This approach was applied to pocket-conditioned ligand inpainting by fixing all pocket nodes when sampling from the joint distribution model (DiffSBDD-joint). It was also used in the substructure design experiments.

## Equivariance

As the equivariant diffusion process is defined for a COM-free system, we must ensure that this requirement remains satisfied after the substitution step in equation (10). To prevent a COM shift, we therefore translate the fixed atom representation so that its COM coincides with the predicted representation:11\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\tilde{{\bf{x}}}}_{t-1}^{{\rm{input}}}={{\bf{x}}}_{t-1}^{{\rm{input}}}+\frac{1}{n}\sum _{i\in {\mathcal{M}}}{{\bf{x}}}_{t-1,i}^{{\rm{gen}}}-\frac{1}{n}\sum _{i\in {\mathcal{M}}}{{\bf{x}}}_{t-1,i}^{{\rm{input}}}x~t−1input=xt−1input+1n∑i∈Mxt−1,igen−1n∑i∈Mxt−1,iinputbefore creating the new combined representation12\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\bf{z}}}_{t-1}=\left[{\tilde{{\bf{z}}}}_{t-1}^{{\rm{input}}},{{\bf{z}}}_{t-1,i\notin {\mathcal{M}}}^{{\rm{gen}}}\right]zt−1=z~t−1input,zt−1,i∉Mgenwith \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\tilde{{\bf{z}}}}_{t-1}^{{\rm{input}}}=\left[{\tilde{{\bf{x}}}}_{t-1}^{{\rm{input}}},{{\bf{h}}}_{t-1}^{{\rm{input}}}\right]z~t−1input=x~t−1input,ht−1input and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 n=| {\mathcal{M}}|n=∣M∣.

## Resampling

Trippe et al.{{cite key="CR42" label="42." text="42."}} showed that this simple replacement method inevitably introduces approximation error that can lead to inconsistent inpainted regions. In our experiments, we observe that the inpainting solution sometimes generates disconnected molecules that are not properly positioned in the target pocket (see Supplementary Fig. 1a for an example). Trippe et al.{{cite key="CR42" label="42." text="42."}} proposed to address this limitation with a particle filtering scheme that upweights more consistent samples in each denoising step. We, however, choose to adopt the conceptually simpler idea of resampling{{cite key="CR33" label="33." text="33."}}, where each latent representation is repeatedly diffused back and forth before advancing to the next time step as demonstrated in the algorithm in Supplementary Section 6.4. This enables the model to harmonize its prediction for the generated part and the noisy sample from the fixed part, which does not include any information about the generated part. We choose *r* = 10 resamplings per denoising step for our experiments with DiffSBDD-joint based on empirical results discussed in Supplementary Section 5.4.

## Implementation details

## Molecule size

As part of a sample’s overall likelihood, we compute the empirical joint distribution of ligand and pocket nodes *p*(*N*L, *N*P) observed in the training set and smooth it with a Gaussian filter (*σ* = 1). In the conditional generation scenario, we derive the distribution *p*(*N*L∣*N*P) and use it for likelihood computations.

For sampling, we can either fix molecule sizes manually or sample the number of ligand nodes from the same distribution given the number of nodes in the target pocket:13\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {N}_{{\mathrm{L}}} \sim p({N}_{{\mathrm{L}}}| {N}_{{\mathrm{P}}}).NL~p(NL∣NP).For the experiments discussed in ‘DiffSBDD captures the underlying data distribution’ section, we increase the mean size of sampled molecules by five (CrossDocked) and ten (Binding MOAD) atoms, respectively, to approximately match the sizes of molecules found in the test set. This modification makes the reported Vina scores more comparable as the in silico docking score is highly correlated with the molecular size, which is demonstrated in Supplementary Fig. 4. Average molecule sizes after applying the correction are shown in Supplementary Table 7 together with corresponding values for generated molecules from other methods.

## Featurization

All molecules are expressed as graphs in which every atom is represented by a node. To process ligand and pocket nodes with a single GNN, atom types and residue types are first embedded in a joint node embedding space by separate learnable MLPs (Fig. 1f). We also experimented with coarse-grained *C**α* descriptions of the pockets to reduce processing time but found this representation to be inferior in most cases (Supplementary Section 5.9). The full atom model uses the same one-hot encoding of atom types for ligand and protein nodes. For the *C**α*-only model, the node features of the protein are set as one-hot encodings of the amino acid type instead.

## Noise schedule

We use the pre-defined polynomial noise schedule introduced in ref. {{cite key="CR24" label="24." text="24."}}:14\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\tilde{\alpha }}_{t}=1-{\left(\frac{t}{T}\right)}^{2},\quad t=0,\ldots ,T.α~t=1−tT2,t=0,…,T.Following refs. {{cite key="CR24" label="24." text="24."}},{{cite key="CR43" label="43." text="43."}}, values of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\tilde{\alpha }}_{t| s}^{2}={\left(\frac{{\tilde{\alpha }}_{t}}{{\tilde{\alpha }}_{s}}\right)}^{2}α~t∣s2=α~tα~s2 are clipped between 0.001 and 1 for numerical stability near *t* = *T*, and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\tilde{\alpha }}_{t}α~t is recomputed as15\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\tilde{\alpha }}_{t}=\mathop{\prod }\limits_{\tau =0}^{t}{\tilde{\alpha }}_{\tau | \tau -1}.α~t=∏τ=0tα~τ∣τ−1.A tiny offset *ϵ* = 10−5 is used to avoid numerical problems at *t* = 0 defining the final noise schedule:16\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\alpha }_{t}^{2}=(1-2\epsilon )\cdot {\tilde{\alpha }}_{t}^{2}+\epsilon .αt2=(1−2ϵ)⋅α~t2+ϵ.

## Feature scaling

We scale the node-type features **h** by a factor of 0.25 relative to the coordinates **x**, which was empirically found to improve model performance in previous work{{cite key="CR24" label="24." text="24."}}. To train joint probability models in the all-atom scenario, it was necessary to scale down the coordinates (and corresponding distance cut-offs) by a factor of 0.2 instead to avoid introducing too many edges in the graph near the end of the diffusion process at *t* = *T*.

## Postprocessing

For postprocessing of generated molecules, we use a similar procedure as in ref. {{cite key="CR44" label="44." text="Luo et al., 2021"}}. Given a list of atom types and coordinates, bonds are first added using OpenBabel{{cite key="CR45" doi="10.1186/1758-2946-3-33" pmid="21982300" label="45." text="O’Boyle, 2011"}}. We then use RDKit to sanitize molecules and filter for the largest molecular fragment.

## Quantitative evaluation of inpainting for the whole Binding MOAD test set

For all inpainting experiments across the whole test set, we perform automatic masking of atoms that are to be fixed. For scaffold elaboration, we extract the Bemis–Murcko scaffold{{cite key="CR46" doi="10.1021/jm9602928" pmid="8709122" label="46." text="Bemis et al., 1996"}} using RDKit and compute a binary mask to fix the scaffold, while functional groups are redesigned. For scaffold hopping, we simply take the inverse of the mask used for scaffold elaboration. For linker design, we fragment each molecule in the test set in multiple ways as in Igashov et al.{{cite key="CR36" label="36." text="36."}}. To benchmark against DiffLinker, we use the model weights and protocol as described in Igashov et al.{{cite key="CR36" label="36." text="36."}} except we give the ground-truth linker size as input, rather than predict it using the auxiliary model, for fairness. In small-scale experiments where finer control is desirable (for example, as in the fragment merging example described below), the binary mask is defined manually.

Depending on the use case, we find it desirable to perform molecular inpainting within two regimes: (1) designing a completely new inpainted region de novo (DiffSBDD-de novo) to explore the entire chemical fitness landscape; or (2) redesigning an existing region via partial noising then denoising (Supplementary Section 5.7), thus locally exploring desired properties by exploitation (DiffSBDD-diversify). The first case is more amenable to situations in which we have no prior information other than the fixed substructure (for example, fragment linking after a fragment screen), meaning that unconstrained exploration of the chemical fitness landscape is the preferred approach for the majority of SBDD. The second case is more relevant in scenarios where we have prior information about the desired chemical and topological composition of the designed region that we can use to bias generation (with the choice of *t* being a hyperparameter). This is particularly relevant in the case of scaffold hopping, where we try to keep the properties of a molecule relatively unchanged while designing a new topology{{cite key="CR47" doi="10.1016/j.ddtec.2004.10.009" pmid="24981488" label="47." text="Böhm et al., 2004"}}.

## Molecular-inpainting case studies

All molecular-inpainting experiments shown in Extended Data Fig. 1a–e use a version of DiffSBDD-cond trained on Binding MOAD.

Scaffold hopping is performed for a mitotic kinesin Eg5 inhibitor (PDB code 2gm1){{cite key="CR48" doi="10.1016/j.bmcl.2006.05.037" pmid="16730979" label="48." text="Kim, 2006"}} where we fix the functional groups mediating the binding to the pocket while designing a new scaffold structure.

The opposite case of scaffold elaboration is applied to a rationally designed inhibitor targeting the actin-associated protein ENAH EVH1 (PDB code 6rcj){{cite key="CR49" doi="10.1073/pnas.2007213117" pmid="33184177" label="49." text="Barone, 2020"}} where we fix the scaffold and design new functional groups.

Fragment merging is the task of combining fragments with an overlapping binding site{{cite key="CR50" doi="10.3389/fmolb.2020.00180" pmid="32850968" label="50." text="Li, 2020"}}. For the example in this study, we replicate the results of Gahbauer et al.{{cite key="CR51" doi="10.1073/pnas.2212931120" pmid="36598939" label="51." text="Gahbauer, 2023"}}, who performed fragment merging of two fragments (PDB codes 5rsw and 5rue) identified by experimental screening{{cite key="CR52" doi="10.1126/sciadv.abf8711" pmid="33853786" label="52." text="Schuller, 2021"}} for the SARS-CoV-2 non-structural protein 3 (Nsp3) using the chemoinformatics-based method Fragmenstein{{cite key="CR53" doi="10.1186/s13321-025-00946-0" pmid="39806443" label="53." text="53."}}. To perform the fragment merge, instead of masking out and reinserting atoms, we instead choose to fix all atoms during generation except the atom on each fragment closest to the other. We need to perform *t* = 200 steps of the DiffSBDD-diversify procedure to allow the model to arrange the atom positions as well as change the atom types. All PDB files were already structurally aligned.

Fragment growing is performed around the central motif of another inhibitor for the ENAH EVH1 target (PDB entry 5ndu){{cite key="CR49" doi="10.1073/pnas.2007213117" pmid="33184177" label="49." text="Barone, 2020"}}.

The fragment linking example is based on the same target (PDB entry 5ndu). Here we are designing not only a small linker made of a few atoms but rather an entirely new fragment with two connecting linkers to join two outer fragments of the reference ligand.

## Iterative molecule optimization

To perform property optimization as shown in Fig. 1d, we first noise a molecule from an experimental protein–ligand complex for *t* steps, where *t* ≪ *T*, using the forward diffusion process. From this partially noised sample, we can then denoise the appropriate number of steps with the reverse process until *t* = 0. The stochasticity in this quick noise/denoise process allows us to sample new and diverse candidates of various properties while staying in the same region of chemical space, assuming *t* is small (Supplementary Fig. 3). Note that this approach, which is inspired by Luo et al.{{cite key="CR54" label="54." text="54."}}, does not allow for direct optimization of specific properties. Instead, it can be regarded as an exploration around the local chemical space while maintaining high shape and chemical complementary via the conditional denoising model.

We extend this idea by combining the partial noising/denoising procedure with a simple evolutionary algorithm that optimizes for specific molecular properties (Fig. 1d). At every stage in the optimization process, we generate 100 new molecules (from either the previous generation or the original molecule in the first case). Molecules are modified via partial noising/denoising with a randomly chosen *t* between 10 and 150. The new molecules are then passed to an oracle/score function (for instance, a docking program or synthetic accessibility predictor) to be ranked. The top-*k* molecules are then selected to seed the new population. In our study, we use *k* = 10.

For the selective kinase design experiment, we additionally pruned any candidates that regress with regard to the on- and off-target docking scores of the original molecule before selecting the top molecules (that is those above or left of the red star in Extended Data Fig. 2f) to bias the molecules to have high affinity to the on-target kinase as well as specificity. The starting molecule has ChEMBL identifier CHEMBL388978.

## Experimental set-up

## Datasets

We use the CrossDocked dataset{{cite key="CR55" doi="10.1021/acs.jcim.0c00411" pmid="32865404" label="55." text="Francoeur, 2020"}} with 100,000 high-quality protein–ligand pairs for training and 100 proteins for testing, following the sequence-based data split of previous studies{{cite key="CR15" label="15." text="15."}},{{cite key="CR44" label="44." text="Luo et al., 2021"}}.

We also evaluate our method on a curated dataset of experimentally determined complexed protein–ligand structures from Binding MOAD{{cite key="CR28" doi="10.1002/prot.20512" pmid="15971202" label="28." text="Hu et al., 2005"}}. We keep pockets with moderately ‘drug-like’ ligands with QED score >0.3 that pass the database’s validity criteria (http://www.bindingmoad.org/). We further discard small molecules that contain atom types ∉ {C, N, O, S, B, Br, Cl, P, I, F} as well as binding pockets with non-standard amino acids. We define binding pockets as the set of residues that have any atom within 8 Å of any ligand atom. Ligand redundancy is reduced by randomly sampling at most 50 molecules with the same chemical component identifier (3-letter-code). After removing corrupted entries that could not be processed, 40,344 training pairs and 130 testing pairs remain. A validation set of size 246 is used to monitor estimated log-likelihoods during training. The split is made to ensure different sets do not contain proteins from the same Enzyme Commission Number main class.

As various proteins could not be successfully processed by one or several baseline methods, our analysis of the distribution learning capabilities is performed for only pockets for which samples from all methods are available. These are 78 and 119 targets from CrossDocked and Binding MOAD, respectively.

## Baselines

We select four recently published autoregressive deep learning methods for SBDD. Pocket2Mol{{cite key="CR15" label="15." text="15."}}, ResGen{{cite key="CR25" label="25." text="25."}} and PocketFlow{{cite key="CR26" doi="10.1038/s42256-024-00808-8" label="26." text="Jiang, 2024"}} are sequential schemes relying on graph representations of the protein pocket and previously placed atoms to predict probabilities based on which new atoms are added. DeepICL{{cite key="CR27" doi="10.1038/s41467-024-47011-2" pmid="38538598" label="27." text="Zhung et al., 2024"}} pursues a similar sequential approach but strives to improve generalizability in the face of limited data by incorporating prior knowledge in the form of protein–ligand interaction patterns. They are currently the state of the art among this class of models. For Pocket2Mol, we re-evaluate already generated ligands on the CrossDocked dataset kindly provided by the authors. All other results were produced using the official implementations available online with default sampling parameters. Note that, unlike DiffSBDD, we therefore sample for the Binding MOAD test set with Pocket2Mol and ResGen models that have been trained on CrossDocked. As these two sets overlap (30 test set proteins from Binding MOAD are found in the CrossDocked training set), there is potential data leakage. In practice, however, we do not observe substantially different results when these targets are excluded from the analysis. We also attempted to train Pocket2Mol on Binding MOAD, but did not manage to robustly train the model on this dataset due to instability during training. PocketFlow was pretrained on about 8 million molecules from the ZINC database{{cite key="CR56" doi="10.1021/acs.jcim.0c00675" pmid="33118813" label="56." text="Irwin, 2020"}} and finetuned on a different subset of the CrossDocked dataset. DeepICL was trained on a much smaller dataset with about 11,000 structures from the PDBbind database{{cite key="CR57" doi="10.1021/acs.accounts.6b00491" pmid="28182403" label="57." text="Liu, 2017"}}.

For the fragment linking task, we compare against DiffLinker{{cite key="CR36" label="36." text="36."}}. DiffLinker is an equivariant diffusion model similar to ours, but takes the pocket and fixed fragments as inputs and then designs only a linker.

## Evaluation metrics

We use widely used metrics to assess the quality of our generated molecules{{cite key="CR14" doi="10.1039/d1sc04444c" pmid="34760151" label="14." text="Li et al., 2021"}},{{cite key="CR15" label="15." text="15."}}. (1) Vina score is an empirical estimate of the binding free energy of protein–small-molecule complexes. While it is not an ideal predictor of binding affinity, we chose the Vina score as a fast proxy that shows a certain level of correlation with experimentally determined values (see Extended Data Fig. 3 in ref. {{cite key="CR36" label="36." text="36."}}). (2) Convolutional neural network affinity is another predicted affinity score reported by the GNINA docking software{{cite key="CR58" doi="10.1186/s13321-021-00522-2" pmid="34108002" label="58." text="McNutt, 2021"}}. (3) QED is a quantitative estimation of drug-likeness combining several desirable molecular properties{{cite key="CR59" doi="10.1038/nchem.1243" pmid="22270643" label="59." text="Bickerton et al., 2012"}}. (4) SA estimates synthetic accessibility, that is, the difficulty of synthesis{{cite key="CR60" doi="10.1186/1758-2946-1-8" pmid="20298526" label="60." text="Ertl et al., 2009"}}. (5) log*P* is the predicted octanol–water partition coefficient, a measure of hydrophobicity{{cite key="CR61" doi="10.1021/ci990307l" label="61." text="Wildman et al., 1999"}}. (6) Lipinski measures how many rules in the Lipinski rule of five{{cite key="CR62" doi="10.1016/s0169-409x(00)00129-0" pmid="11259830" label="62." text="Lipinski et al., 2012"}} are satisfied (in addition to the original four rules we require ten or fewer rotatable bonds). (7) Diversity is computed as the average pairwise dissimilarity (1 − Tanimoto similarity) between molecular fingerprints of all generated molecules for each pocket. (8) Inference time is the average sampling time per target. Chemical properties are calculated with RDKit{{cite key="CR63" label="63." text="63."}}. Docking scores are obtained after local minimization with an empirical force field using the GNINA implementation{{cite key="CR58" doi="10.1186/s13321-021-00522-2" pmid="34108002" label="58." text="McNutt, 2021"}} or, if specified, after redocking with QuickVina2{{cite key="CR64" doi="10.1093/bioinformatics/btv082" pmid="25717194" label="64." text="Alhossary et al., 2015"}}.

## Statistics and reproducibility

No statistical method was used to predetermine sample size. While we aimed to sample 100 ligands per pocket for the results in the ‘DiffSBDD captures the underlying data distribution’ section, the exact number of available molecules varies slightly due to technical reasons and the characteristics of the different methods (Supplementary Table 9). Some metrics could be calculated only for molecules that pass RDKit’s sanitization step. Molecules not passing this filter were therefore excluded from the affected analyses. Furthermore, we exclude DeepICL from the comparison with Binding MOAD as we did not manage to sample any molecules for more than half of the test set proteins. Nevertheless we report distribution learning results of all methods on this substantially reduced set of targets in Supplementary Section 5.2.

## Software

All code was written in Python (v3.10.4). For dataset preparation, we used numpy (v1.22.4), BioPython (v1.81) and RDKit (v2023.9.4). The neural network models were implemented and trained with PyTorch (v1.12.1), PyTorch Lightning (v1.7.4), PyTorch Geometric (v2.2) and Weights & Biases (v0.13.1). OpenBabel (v3.1.1) and RDKit (v2023.9.4) were used to post-process molecules. Docking/scoring was performed using the Gnina (v1.1) and QuickVina (v2.1) softwares. The data were analyzed and visualized using Pandas (v1.4.2), SciPy (v1.7.3), Matplotlib (v3.4.3) and Seaborn (v0.12.0).

The code required to run the baseline models is available in public repositories. Pocket2Mol can be found at https://github.com/pengxingang/Pocket2Mol, ResGen at https://github.com/HaotianZhangAI4Science/ResGen, PocketFlow (latest) at https://github.com/Saoge123/PocketFlow, and DeepICL (v1.1.0) at https://github.com/ACE-KAIST/DeepICL. Finally, DiffLinker (v1.0) is available at https://github.com/igashov/DiffLinker. The Pocket2Mol and ResGen repositories do not provide version releases.

## Reporting summary

Further information on research design is available in the Nature Portfolio Reporting Summary linked to this article.

## Supplementary information

Supplementary InformationSupplementary Figs. 1–9, Tables 1–11, Algorithm 1, proofs, extended results and discussions, and additional references.
Reporting Summary

## Source data

Source Data Fig. 2Source data for Fig. 2a,b,d,e.
Source Data Extended Data Fig. 1Source data for Extended Data Fig. 1g.
Source Data Extended Data Fig. 2Source data for Extended Data Fig. 2b–d,f.

## Bibliography

- {{cite key="CR1" doi="10.1016/j.chembiol.2003.09.002" pmid="14522049" label="1." text="Anderson et al., 2003"}} Anderson (2003). The process of structure-based drug design Chem. Biol.
- {{cite key="CR2" doi="10.1016/s1359-6446(02)02483-2" pmid="12546894" label="2." text="Lyne et al., 2002"}} Lyne (2002). Structure-based virtual screening: an overview Drug Discov. Today
- {{cite key="CR3" doi="10.1038/nature03197" pmid="15602552" label="3." text="Shoichet et al., 2004"}} Shoichet (2004). Virtual screening of chemical libraries Nature
- {{cite key="CR4" doi="10.1021/ci049714" pmid="15667143" label="4." text="Irwin et al., 2005"}} Irwin, Shoichet (2005). ZINC—a free database of commercially available compounds for virtual screening J. Chem. Inf. Model.
- {{cite key="CR5" doi="10.3390/molecules200713384" pmid="26205061" label="5." text="Ferreira et al., 2015"}} Ferreira, Dos Santos, Oliva et al. (2015). Molecular docking and structure-based drug design strategies Molecules
- {{cite key="CR6" label="6." text="6."}}  ().
- {{cite key="CR7" doi="10.1038/s42256-021-00418-8" label="7." text="Atz et al., 2021"}} Atz, Grisoni, Schneider (2021). Geometric deep learning on molecular representations Nat. Mach. Intell.
- {{cite key="CR8" doi="10.1016/j.cels.2023.10.006" pmid="37972559" label="8." text="Khakzad et al., 2023"}} Khakzad (2023). A new age in protein design empowered by deep learning Cell Syst.
- {{cite key="CR9" doi="10.1093/bib/bbab159" pmid="34013350" label="9." text="9."}}  ().
- {{cite key="CR10" label="10." text="10."}}  ().
- {{cite key="CR11" label="11." text="11."}}  ().
- {{cite key="CR12" label="12." text="12."}}  ().
- {{cite key="CR13" doi="10.1039/d1sc05976a" pmid="35356675" label="13." text="Ragoza et al., 2022"}} Ragoza, Masuda, Koes (2022). Generating 3D molecules conditional on receptor binding sites with deep generative models Chem. Sci.
- {{cite key="CR14" doi="10.1039/d1sc04444c" pmid="34760151" label="14." text="Li et al., 2021"}} Li, Pei, Lai (2021). Structure-based de novo drug design using 3D deep generative models Chem. Sci.
- {{cite key="CR15" label="15." text="15."}}  ().
- {{cite key="CR16" label="16." text="16."}}  ().
- {{cite key="CR17" label="17." text="17."}}  ().
- {{cite key="CR18" label="18." text="18."}}  ().
- {{cite key="CR19" doi="10.1039/d4sc05894a" pmid="39713760" label="19." text="19."}}  ().
- {{cite key="CR20" label="20." text="20."}}  ().
- {{cite key="CR21" label="21." text="21."}}  ().
- {{cite key="CR22" doi="10.1038/s43588-023-00532-0" pmid="38177755" label="22." text="22."}}  ().
- {{cite key="CR23" label="23." text="Ho et al., 2020"}} Ho, Jain, Abbeel (2020). Denoising diffusion probabilistic models Adv. Neural Inf. Process. Syst.
- {{cite key="CR24" label="24." text="24."}}  ().
- {{cite key="CR25" label="25." text="25."}}  ().
- {{cite key="CR26" doi="10.1038/s42256-024-00808-8" label="26." text="Jiang et al., 2024"}} Jiang (2024). Pocketflow is a data-and-knowledge-driven structure-based molecular generative model Nat. Mach. Intell.
- {{cite key="CR27" doi="10.1038/s41467-024-47011-2" pmid="38538598" label="27." text="Zhung et al., 2024"}} Zhung, Kim, Kim (2024). 3D molecular generative framework for interaction-guided drug design Nat. Commun.
- {{cite key="CR28" doi="10.1002/prot.20512" pmid="15971202" label="28." text="Hu et al., 2005"}} Hu, Benson, Smith et al. (2005). Binding MOAD (Mother Of All Databases) Proteins
- {{cite key="CR29" doi="10.1126/science.aar1999" pmid="29748286" label="29." text="Chen et al., 2018"}} Chen (2018). Structural basis for recognition of frizzled proteins by Clostridium difficile toxin B Science
- {{cite key="CR30" doi="10.3892/or.2015.3811" pmid="25695658" label="30." text="Ding et al., 2016"}} Ding (2016). FZD2 inhibits the cell growth and migration of salivary adenoid cystic carcinomas Oncol. Rep.
- {{cite key="CR31" doi="10.1016/j.drudis.2009.07.014" pmid="19729075" label="31." text="Ritchie et al., 2009"}} Ritchie, Macdonald (2009). The impact of aromatic ring count on compound developability—are too many aromatic rings a liability in drug design? Drug Discov. Today
- {{cite key="CR32" label="32." text="32."}}  ().
- {{cite key="CR33" label="33." text="33."}}  ().
- {{cite key="CR34" doi="10.1126/science.abn2100" pmid="35862514" label="34." text="Wang et al., 2022"}} Wang (2022). Scaffolding protein functional sites using deep learning Science
- {{cite key="CR35" label="35." text="Ho et al., 2022"}} Ho (2022). Video diffusion models Adv. Neural Inf. Process. Syst.
- {{cite key="CR36" label="36." text="36."}}  ().
- {{cite key="CR37" label="37." text="Kingma et al., 2021"}} Kingma, Salimans, Poole et al. (2021). Variational diffusion models Adv. Neural Inf. Process. Syst.
- {{cite key="CR38" doi="10.1097/00004850-200405000-00005" pmid="15107657" label="38." text="Lepola et al., 2004"}} Lepola, Wade, Andersen (2004). Do equivalent doses of escitalopram and citalopram have similar efficacy? A pooled analysis of two positive placebo-controlled studies in major depressive disorder Int. Clin. Psychopharmacol.
- {{cite key="CR39" label="39." text="39."}}  ().
- {{cite key="CR40" label="40." text="40."}}  ().
- {{cite key="CR41" label="41." text="41."}}  ().
- {{cite key="CR42" label="42." text="42."}}  ().
- {{cite key="CR43" label="43." text="43."}}  ().
- {{cite key="CR44" label="44." text="Luo et al., 2021"}} Luo, Guan, Ma et al. (2021). A 3D generative model for structure-based drug design Adv. Neural Inf. Process. Syst.
- {{cite key="CR45" doi="10.1186/1758-2946-3-33" pmid="21982300" label="45." text="O’Boyle et al., 2011"}} O’Boyle (2011). Open Babel: an open chemical toolbox J. Cheminform.
- {{cite key="CR46" doi="10.1021/jm9602928" pmid="8709122" label="46." text="Bemis et al., 1996"}} Bemis, Murcko (1996). The properties of known drugs. 1. Molecular frameworks J. Med. Chem.
- {{cite key="CR47" doi="10.1016/j.ddtec.2004.10.009" pmid="24981488" label="47." text="Böhm et al., 2004"}} Böhm, Flohr, Stahl (2004). Scaffold hopping Drug Discov. Today Technol.
- {{cite key="CR48" doi="10.1016/j.bmcl.2006.05.037" pmid="16730979" label="48." text="Kim et al., 2006"}} Kim (2006). Synthesis and sar of pyrrolotriazine-4-one based Eg5 inhibitors Bioorg. Med. Chem. Lett.
- {{cite key="CR49" doi="10.1073/pnas.2007213117" pmid="33184177" label="49." text="Barone et al., 2020"}} Barone (2020). Designed nanomolar small-molecule inhibitors of Ena/VASP EVH1 interaction impair invasion and extravasation of breast cancer cells Proc. Natl Acad. Sci. USA
- {{cite key="CR50" doi="10.3389/fmolb.2020.00180" pmid="32850968" label="50." text="Li et al., 2020"}} Li (2020). Application of fragment-based drug discovery to versatile targets Front. Mol. Biosci.
- {{cite key="CR51" doi="10.1073/pnas.2212931120" pmid="36598939" label="51." text="Gahbauer et al., 2023"}} Gahbauer (2023). Iterative computational design and crystallographic screening identifies potent inhibitors targeting the Nsp3 macrodomain of SARS-CoV-2 Proc. Natl Acad. Sci. USA
- {{cite key="CR52" doi="10.1126/sciadv.abf8711" pmid="33853786" label="52." text="Schuller et al., 2021"}} Schuller (2021). Fragment binding to the Nsp3 macrodomain of SARS-CoV-2 identified through crystallographic screening and computational docking Sci. Adv.
- {{cite key="CR53" doi="10.1186/s13321-025-00946-0" pmid="39806443" label="53." text="53."}}  ().
- {{cite key="CR54" label="54." text="54."}}  ().
- {{cite key="CR55" doi="10.1021/acs.jcim.0c00411" pmid="32865404" label="55." text="Francoeur et al., 2020"}} Francoeur (2020). Three-dimensional convolutional neural networks and a cross-docked data set for structure-based drug design J. Chem. Inf. Model.
- {{cite key="CR56" doi="10.1021/acs.jcim.0c00675" pmid="33118813" label="56." text="Irwin et al., 2020"}} Irwin (2020). ZINC20—a free ultralarge-scale chemical database for ligand discovery J. Chem. Inf. Model.
- {{cite key="CR57" doi="10.1021/acs.accounts.6b00491" pmid="28182403" label="57." text="Liu et al., 2017"}} Liu (2017). Forging the basis for developing protein–ligand interaction scoring functions Acc. Chem. Res.
- {{cite key="CR58" doi="10.1186/s13321-021-00522-2" pmid="34108002" label="58." text="McNutt et al., 2021"}} McNutt (2021). GNINA 1.0: molecular docking with deep learning J. Cheminform.
- {{cite key="CR59" doi="10.1038/nchem.1243" pmid="22270643" label="59." text="Bickerton et al., 2012"}} Bickerton, Paolini, Besnard et al. (2012). Quantifying the chemical beauty of drugs Nat. Chem.
- {{cite key="CR60" doi="10.1186/1758-2946-1-8" pmid="20298526" label="60." text="Ertl et al., 2009"}} Ertl, Schuffenhauer (2009). Estimation of synthetic accessibility score of drug-like molecules based on molecular complexity and fragment contributions J. Cheminform.
- {{cite key="CR61" doi="10.1021/ci990307l" label="61." text="Wildman et al., 1999"}} Wildman, Crippen (1999). Prediction of physicochemical parameters by atomic contributions J. Chem. Inf. Comput. Sci.
- {{cite key="CR62" doi="10.1016/s0169-409x(00)00129-0" pmid="11259830" label="62." text="Lipinski et al., 2012"}} Lipinski, Lombardo, Dominy et al. (2012). Experimental and computational approaches to estimate solubility and permeability in drug discovery and development settings Adv. Drug Deliv. Rev.
- {{cite key="CR63" label="63." text="63."}}  ().
- {{cite key="CR64" doi="10.1093/bioinformatics/btv082" pmid="25717194" label="64." text="Alhossary et al., 2015"}} Alhossary, Handoko, Mu et al. (2015). Fast, accurate, and reliable molecular docking with QuickVina 2 Bioinformatics
- {{cite key="CR65" label="65." text="65."}}  ().
- {{cite key="CR66" label="66." text="66."}}  ().
- {{cite key="CR67" label="67." text="67."}}  ().
- {{cite key="CR68" label="68." text="68."}}  ().
- {{cite key="CR69" label="69." text="69."}}  ().
- {{cite key="CR70" label="70." text="70."}}  ().
- {{cite key="CR71" label="71." text="71."}}  ().
- {{cite key="CR72" label="72." text="72."}}  ().
- {{cite key="CR73" label="73." text="73."}}  ().
- {{cite key="CR74" label="74." text="74."}}  ().
- {{cite key="CR75" doi="10.1126/science.aar1999" pmid="29748286" label="75." text="75."}}  ().
- {{cite key="CR76" label="76." text="76."}}  ().
- {{cite key="CR77" label="77." text="77."}}  ().
- {{cite key="CR78" label="78." text="78."}}  ().
