---
title: "Leveraging multivariate information for community detection in functional brain networks"
year: "2025"
doi: "10.1038/s42003-025-08198-2"
source_format: "xml"
source_path: "levin_archive/papers/2025MariaLeveragingMultivariateInformationForCommunityDetectionInFunc.xml"
quality: "ok"
quality_reasons: ""
---

# Leveraging multivariate information for community detection in functional brain networks

## Abstract

Brain functioning relies on specialized systems whose integration enables cognition and behavior. Network science provides tools to model the brain as a set of interconnected brain regions wherein those segregated systems (modules) can be identified by optimizing the weights of pairwise connections within them. However, knowledge alone of these pairwise connections might not suffice: brain dynamics are also engendered by higher-order interactions that simultaneously involve multiple brain areas. Here, we propose a community detection algorithm that accounts for multivariate interactions and finds modules of brain regions whose activity is maximally redundant. We compared redundancy-dominated modules to those identified with conventional methods, uncovering a new organization of the transmodal cortex. Moreover, by identifying a spatial resolution where within-module redundancy and between-module synergy are maximally balanced, we captured a higher-order manifestation of the interplay between segregation and integration of information. Finally, we distinguish brain regions with high and low topological specialization based on their contribution to within- or between-module redundancy, and we observed how redundant modules reconfigure across the lifespan. Altogether, the results show a modular organization of the brain that accounts for higher-order interactions and pave the way for future investigations that might link it to cognition, behavior, or disease.

## Introduction

Emergent properties of complex systems arise from a balance between segregation and integration of the system’s fundamental units{{cite key="CR1" doi="10.1073/pnas.91.11.5033" pmid="8197179" label="1." text="Tononi et al., 1994"}}. A prominent example of such a system is the brain, which displays ongoing transitions between segregated and integrated activity{{cite key="CR2" doi="10.1016/j.neuron.2016.09.018" pmid="27693256" label="2." text="Shine, 2016"}}–{{cite key="CR8" doi="10.1038/s42003-020-01331-3" pmid="33097809" label="8." text="Fukushima et al., 2020"}}. On the one hand, functional specialization pushes the brain to segregate functionally related groups of neurons, neural populations, or brain areas. On the other hand, the integration of these systems promotes global communication required for coherent perception and behavior. Thus, identifying the principles able to model and recapitulate this interplay is a key goal of computational cognitive neuroscience.

The balance between local segregation and global integration can be viewed through the lens of network science. Under the network conceptualization, the brain can be modeled as an ensemble of distributed brain regions (nodes) linked by anatomical connections (anatomical networks) or dynamic interactions (functional networks){{cite key="CR9" doi="10.1038/nn.4502" pmid="28230844" label="9." text="Bassett et al., 2017"}},{{cite key="CR10" doi="10.1038/nrn2575" pmid="19190637" label="10." text="Bullmore et al., 2009"}}. Segregation in functional brain networks has been studied primarily by observing how nodes are organized into modules{{cite key="CR11" doi="10.1146/annurev-psych-122414-033634" pmid="26393868" label="11." text="Sporns et al., 2016"}},{{cite key="CR12" doi="10.1016/j.tics.2017.09.006" pmid="29100737" label="12." text="Wig, 2017"}}. Network modules, also referred to as communities or clusters, are groups of nodes that form strong (or dense) connections to one another and weak (or sparse) connections to other nodes in the network. Strongly connected brain modules map out functional systems that are often invoked as building blocks of cognition and behavior{{cite key="CR13" doi="10.1162/jocn_a_00810" pmid="25803596" label="13." text="Medaglia et al., 2015"}}. Complementing brain modules are network hubs—nodes highly interconnected with the whole network—which enable information transmission between modules and thus functional integration{{cite key="CR14" doi="10.1016/j.tics.2013.09.012" pmid="24231140" label="14." text="van den Heuvel et al., 2013"}},{{cite key="CR15" doi="10.1523/JNEUROSCI.3539-11.2011" pmid="22049421" label="15." text="van den Heuvel et al., 2011"}}.

The identification of modules, commonly called community detection, is usually conducted using the so-called functional connectivity matrix–the matrix formed by measuring covariance between pairs of neural elements. While valid, this approach is also limited in scope. By design, most community detection techniques search for groupings of elements according to pairwise similarities, without taking into account that more than two neural units can (and do) engage with each other, enabling higher-order interactions{{cite key="CR16" doi="10.1016/j.physrep.2020.05.004" label="16." text="Battiston, 2020"}}–{{cite key="CR18" doi="10.1038/s41567-021-01371-4" label="18." text="Battiston, 2021"}}. An increasing body of literature centers on these higher-order interactions as key features of complex systems, including the brain{{cite key="CR19" doi="10.1073/pnas.2300888120" pmid="37467265" label="19." text="Varley et al., 2023"}}–{{cite key="CR23" doi="10.1038/s41593-022-01070-0" pmid="35618951" label="23." text="Luppi, 2022"}}. This surge in interest demands new tools able to reveal brain organizational principles by leveraging this augmented space of possible interactions.

In the current paper, we tackle this issue by introducing a new framework to model and investigate how segregation emerges from higher-order interactions of brain regions. We build our work exploiting recent advances in information theory, which provides the mathematics to describe polyadic dependencies in multivariate systems{{cite key="CR24" doi="10.1103/PhysRevE.100.032305" pmid="31640038" label="24." text="Rosas et al., 2019"}}. Given a set of brain regions and their activity portrayed through time series, information theory can help us discern two types of interactions: redundant and synergistic{{cite key="CR25" doi="10.1007/s10827-013-0458-4" pmid="23820856" label="25." text="Timme et al., 2014"}}. While *redundant information* captures how much information is copied across the elements (i.e., brain regions), *synergistic information* is the information that is accessible only by considering the state of all the elements as a whole{{cite key="CR26" label="26." text="26."}}. We postulate that the way the brain organizes itself into segregated subsystems can be captured by higher-order interactions within subsets of brain regions whose activity is maximally redundant, jointly sharing the same information. How information is integrated over the whole brain system can then be estimated by quantifying the level of synergy between elements of different subsets.

For this purpose, we developed a community detection algorithm that finds maximally redundant modules at multiple spatial scales. We assessed how they relate to canonical functional systems and to the modules identified with conventional methods that only consider pairwise interactions. We also quantified the extent to which the information carried by the subsets is integrated over the entire system through synergistic interactions. Moreover, after describing where these subsets are located in the cortex, we also defined a new local index of segregation and integration, based on subset interactions. Finally, we applied our algorithm to a human lifespan fMRI dataset to observe how this higher-order redundancy-dominated modular structure evolves from youth to senescence. Collectively, our work represents a methodological advancement towards a more comprehensive characterization of organizational principles in multivariate systems, and its application provides new insights into how the brain organizes itself into functionally segregated subsystems.

## Results

Numerous studies investigated the modular structure of functional brain networks. One challenge is to move beyond the pairwise representation to reveal a more realistic organization of the brain’s dynamics that includes multivariate interactions among multiple brain areas. Here, we address this issue by introducing an algorithm that groups together brain areas that share a significant amount of identical information in their neural activity, that is, we group together maximally redundant brain areas.

Throughout the analyses we used functional connectivity (FC) data derived from resting-state fMRI recordings of three different datasets: the Human Connectome Project (HCP){{cite key="CR27" doi="10.1016/j.neuroimage.2013.05.041" pmid="23684880" label="27." text="Van Essen, 2013"}}, the Microstructure-Informed Connectomics (MICA-MICs) data{{cite key="CR28" doi="10.1038/s41597-022-01682-y" pmid="36109562" label="28." text="Royer, 2022"}}, and the Nathan Kline Institute (NKI) lifespan data{{cite key="CR29" doi="10.3389/fnins.2012.00152" pmid="23087608" label="29." text="29."}}. In each dataset, the cerebral cortex was parcellated into 200 nodes{{cite key="CR30" doi="10.1093/cercor/bhx179" pmid="28981612" label="30." text="Schaefer, 2018"}} and covariance matrices encoding FC were derived from the BOLD time series. Because the data can be described as a multivariate Gaussian{{cite key="CR31" doi="10.1016/S1053-8119(03)00358-6" pmid="14568479" label="31." text="Chen et al., 2003"}}, we relied on Gaussian assumptions to estimate multivariate information theoretic measures from the covariance matrices. See further details on the datasets and signal retrieval methods on the “Methods” section.

## Community detection via total correlation maximization

The most popular methods for community detection group together nodes based on the density and strength of their pairwise interactions. Among these, modularity maximization{{cite key="CR32" doi="10.1103/PhysRevE.69.026113" pmid="14995526" label="32." text="Newman et al., 2004"}}, implemented with the Louvain algorithm{{cite key="CR33" doi="10.1088/1742-5468/2008/10/P10008" label="33." text="Blondel et al., 2008"}}, is the most widely used in neuroscience applications. It is based on a quality function called ‘modularity’ (Q) that measures the goodness of a partition by counting how many connections fit within a given set of modules compared to chance, i.e., what we would observe in a null network model partitioned in the same way. The Q heuristic can be optimized outright to discover modular community structure, and the optimization can be tuned to find modules at different spatial scales, from coarser to finer (see also “Methods” “Multiscale modularity maximization”). While modularity maximization has been proven useful in linking brain network topology to function and behavior, the communities that it finds do not account for higher-order interactions among subsets of nodes and therefore might miss important multivariate aspects of brain organization. Here, we overcame this issue by introducing a community detection algorithm that leverages higher-order interactions.

Information theory proposes the total correlation (TC) as a proxy for redundancy{{cite key="CR1" doi="10.1073/pnas.91.11.5033" pmid="8197179" label="1." text="Tononi et al., 1994"}},{{cite key="CR34" doi="10.1147/rd.41.0066" label="34." text="Watanabe, 1960"}}–{{cite key="CR36" doi="10.1103/PhysRevLett.91.238701" pmid="14683220" label="36." text="Schneidman et al., 2003"}}. Given a multivariate system, TC is low when every element is independent and high when the joint state of the elements has low entropy, given the individual entropies, i.e., the system is dominated by redundant interactions. For a full mathematical description of TC see Eqs. (7) and (13) in “Methods”. We hypothesized that modules are made of maximally redundant brain areas, that is, sets of nodes that share a large amount of information (see Fig. 1A for a schematic). Thus, we introduced the total correlation score (\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mbox{TC}}}_{{{{\rm{score}}}}}TCscore), a new quality function that, given a partition of the brain into subsets, estimates the redundancy of the modules compared to chance:1\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 T{C}_{score}=\frac{1}{N}{\sum }_{m=1}^{M}(T{C}_{m}-E[T{C}_{m}]).TCscore=1N∑m=1M(TCm−E[TCm]).with *N* being the number of nodes, *M* the number of modules, *T**C**m* the total correlation within module *m*, and *E*[*T**C**m*] the mean level of integration for randomly selected subsets of the same size of module *m*. Thus, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mbox{TC}}}_{{{{\rm{score}}}}}TCscore is higher the more the TC within modules exceeds the average TC of equal size subsets. High \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mbox{TC}}}_{{{{\rm{score}}}}}TCscore values entail a good partition, whereas for particularly poor partitions, or very weakly integrated systems, this quality function can even be negative.Fig. 1Schematic of the algorithm.**A** Whereas with modularity maximization nodes are grouped together based on the strength of their pairwise connections (stronger connections fall within a module), with our algorithm we group together nodes if the TC of their time series is higher, on average, than the TC of an equally sized subsets of nodes. In the figure the yellow nodes constitute a module that satisfies both criteria for community detection. **B** TSE curves for the HCP covariance matrix. For any subset size, they provide an estimate of the average (blue) and maximum (purple) levels of integration of the nodes in the subsets in terms of total correlation. By partitioning the system into modules, we can compute the TC of the modules as the TC of the nodes constituting each module. Then, we can map them in the same graph to see where these values are located with respect to the average level of integration for subsets of the same size. The white dots are the TC of the modules of a random partition, whereas the red dots are the TC of the modules of the optimized partition. **C** A zoomed in version of panel B, which clarifies that in the optimized partition the modules have a much higher level of integration. **D** An example of a random seed partition and the partition obtained after the optimization, projected on the cortex. **E** How similar the partitions obtained from different runs of the optimization are, measured at each spatial scale by using variation of information (VI) as the similarity metric.

Analogously to Q, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mbox{TC}}}_{{{{\rm{score}}}}}TCscore can be used to assess the goodness of a partition, or it can be maximized to infer an optimal modular structure. Here, we implemented an optimization algorithm based on simulated annealing, for which we report the pseudocode in Table 1. The first step of the algorithm consists of computing the TSE complexity curve{{cite key="CR1" doi="10.1073/pnas.91.11.5033" pmid="8197179" label="1." text="Tononi et al., 1994"}}. This provides the maximum and mean levels of integration for any subset size for the network that we want to partition (all possible E[TCm] in Eq. (1), and see Fig. 1B, C). Starting from a random (seed) partition then, we can compute the TC of the subsets identified by this partition and compute \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mbox{TC}}}_{{{{\rm{score}}}}}TCscore. At this point, the algorithm randomly switches node assignments (without changing the number of modules) and uses simulated annealing to search in the space of solutions for a partition that maximizes \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mbox{TC}}}_{{{{\rm{score}}}}}TCscore.Table 1Pseudocode of our algorithm for community detection via total correlation optimization• compute TSE curve• for *i**t* = 1 through *i**t* = *I**T**E**R*• plant a random seed partition *C*0• compute *T**C**s**c**o**r**e* on *C*0 → *s**c**o**r**e*0• for h=0 through h=H• define temperature \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 T={T}_{0}\times {(1-{h}_{frac}/H)}^{h}T=T0×(1−hfrac/H)h• switch module assignment for a random node *i* → *C**i*• compute new *T**C**s**c**o**r**e* on *C**i* → *s**c**o**r**e**i*• if \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 scor{e}_{i} > scor{e}_{0}\& \& \exp \left(\frac{scor{e}_{i}-scor{e}_{0}}{T}\right)\, > \, rand(0,1)scorei>score0&&expscorei−score0T>rand(0,1)• update partition  → *C*0 = *C*1• update *T**C**s**c**o**r**e* → *s**c**o**r**e*0 = *s**c**o**r**e**i*We set the parameters as follows: H = 100,000 (number of iterations in the annealing process); ITER = 100 (number of times we perform the optimization through annealing); *h**f**r**a**c* = 10; *T*0 = 1.

In Fig. 1D we report an example of what we obtained by running the algorithm on the HCP data. We projected on the cortex an initial random partition and the partition that optimizes \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mbox{TC}}}_{{{{\rm{score}}}}}TCscore. Analogously, we display in Fig. 1C the TC of the initial random modules and the TC of the optimized modules, which is much higher compared to the average TC of subsets of equivalent size. Finally, we ran the algorithm 100 times, varying the number of modules from 2 to 12. We computed the similarity between the 100 optimized partitions at each resolution in terms of variation of information (VI){{cite key="CR37" doi="10.1016/j.jmva.2006.11.013" label="37." text="Meilă, 2007"}}. Low VI values suggest that the algorithm delivered partitions that were highly similar and consistent across multiple attempts (Fig. 1E).

## Relation between \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mbox{TC}}}_{{{{\rm{score}}}}}TCscore and Q

How do the two heuristics \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mbox{TC}}}_{{{{\rm{score}}}}}TCscore and Q, relate to each other? To answer this question, we applied multiresolution consensus clustering (MRCC){{cite key="CR38" doi="10.1038/s41598-018-21352-7" pmid="29459635" label="38." text="Jeub et al., 2018"}} to the HCP FC covariance matrix and we computed the \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mbox{TC}}}_{{{{\rm{score}}}}}TCscore on the resulting partitions. MRCC uses the Louvain algorithm to optimize Q at different spatial scales, thus providing partitions made of finer and coarser modules. By running MRCC, we obtained 990 partitions made of a number of modules within the range [2, 50] (see also Methods “Multiscale modularity maximization”). Each one of these partitions is associated with a Q-value that resulted from the optimization, which we compared to the \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mbox{TC}}}_{{{{\rm{score}}}}}TCscore values computed on the same partitions. \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mbox{TC}}}_{{{{\rm{score}}}}}TCscore and Q are significantly and strongly correlated (*r* = 0.91; *p**v**a**l* < 10–15; Fig. 2A). However, if we divide the ensemble of data points into groups where partitions have the same number of modules, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mbox{TC}}}_{{{{\rm{score}}}}}TCscore and Q result anti-correlated (Fig. 2B). This means that \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mbox{TC}}}_{{{{\rm{score}}}}}TCscore and Q are linked by a Simpson’s paradox: overall the two variables are positively correlated, but this correlation is reversed when the ensemble is divided into groups. Specifically, both \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mbox{TC}}}_{{{{\rm{score}}}}}TCscore and Q values increase for coarser partitions (i.e., partitions made of fewer modules), but if we consider partitions with equal levels of granularity the partition with higher \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mbox{TC}}}_{{{{\rm{score}}}}}TCscore is the one with lower Q and vice versa.Fig. 2Relation between \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\rm{TC}}}}}_{{{{\rm{score}}}}}TCscore and Q.**A** Trend of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\rm{TC}}}}}_{{{{\rm{score}}}}}TCscore relative to Q. Each point corresponds to a partition obtained optimizing Q on the HCP FC network, and on which we computed \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\rm{TC}}}}}_{{{{\rm{score}}}}}TCscore downstream. Colors code the spatial resolution of the partitions indicating the number of clusters. **B** For each group of partitions with an equal number of modules, we computed the correlation between \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\rm{TC}}}}}_{{{{\rm{score}}}}}TCscore and Q and reported here the correlation coefficients. Points colored in orange identify statistically significant correlations. **C**, **D**. Values of variance of the modules size and symmetry between hemispheres at each spatial resolution for the two partitions with highest and lowest \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\rm{TC}}}}}_{{{{\rm{score}}}}}TCscore. **E** Example of how the positive correlation observed in (**A**) is reversed if we consider groups of partitions with equal resolution (or equal number of modules). In this case, we report the reversed correlation for groups of partitions with 6, 7, and 8 modules. We also report a projection on the cortex surface of the modular structure of the 7-module partitions with the highest and lowest \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\rm{TC}}}}}_{{{{\rm{score}}}}}TCscore.

We explored what might cause the anticorrelation within partition groups. For each set of partitions with an equal number of modules we considered the two partitions with the highest and lowest \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mbox{TC}}}_{{{{\rm{score}}}}}TCscore (Fig. 2C) and computed the variance of the modules size and the symmetry of the modules between the hemispheres. The variance of modules size was computed as the standard deviation of the size of the modules (i.e., how many nodes belong to one module) so that higher values mean that the sizes of modules are heterogeneous within the partition. To assess the hemispheric symmetry of a partition, we calculated, for each module, the difference between the number of nodes in the left and right hemispheres, normalized by the total number of nodes in the module. The complement of the average of this measure across all modules serves as a proxy for hemispheric symmetry (HS, Eq. (2)). Higher HS values indicates greater symmetry in the partition.2\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 HS=1-\frac{1}{M}{\sum }_{m=1}^{M}\frac{| {N}_{LH}-{N}_{RH}| }{{N}_{LH}+{N}_{RH}}.HS=1−1M∑m=1M∣NLH−NRH∣NLH+NRH.where *N**L**H* and *N**R**H* are the number of nodes in module *m* in the left and right hemispheres, respectively. The results, reported in Fig. 2D, E, show that the partitions with the lowest \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mbox{TC}}}_{{{{\rm{score}}}}}TCscore (higher Q) consistently present modules with greater variance and a lower hemispheric symmetry, compared to the partitions with the highest \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mbox{TC}}}_{{{{\rm{score}}}}}TCscore (lowest Q).

Altogether, these findings suggest that our newly introduced \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mbox{TC}}}_{{{{\rm{score}}}}}TCscore fairly recapitulates Q in some aspects. However, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mbox{TC}}}_{{{{\rm{score}}}}}TCscore rewards modular structures that are more symmetric between cortical hemispheres and composed of modules of similar size.

Lastly, although widely used, modularity maximization is not the only community detection algorithm. Thus, we carried out a supplementary analysis to compare \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mbox{TC}}}_{{{{\rm{score}}}}}TCscore to partitions obtained via a hierarchical version of the Stochastic Blockmodel (SBM){{cite key="CR39" label="39." text="Peixoto, 2014"}}, which yields more general classes of partitions, including assortative, disassortative, and core-periphery (Fig. S2).

## Relation with the canonical systems

In the previous section, we used \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mbox{TC}}}_{{{{\rm{score}}}}}TCscore as a quality function to assess the goodness of partitions found with modularity maximization to see how well our metric recapitulates conventionally detected modular structures. Here, we use our algorithm to maximize \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mbox{TC}}}_{{{{\rm{score}}}}}TCscore on FC networks. One question when inferring a new modular structure in the human brain is how it relates to resting state functional systems (RSFS). Throughout the neuroimaging literature, different labels have been applied to RSFC communities, nonetheless, the patterns of organization have been largely consistent{{cite key="CR40" doi="10.1016/j.neuron.2011.09.006" pmid="22099467" label="40." text="Power, 2011"}}–{{cite key="CR42" doi="10.1152/jn.00895.2010" pmid="21430278" label="42." text="Doucet, 2011"}}. However, all these studies have always overlooked higher-order interactions among brain regions, at least in terms of redundancy and synergy. In this section, we report how the modules derived from TCscore maximization, relate to previously reported RSFS, and specifically to well-established canonical systems{{cite key="CR41" doi="10.1152/jn.00338.2011" pmid="21653723" label="41." text="Thomas Yeo, 2011"}}.

We ran our algorithm initializing it with partition seeds characterized by a different number of communities (M = [2, 12]), so that also the number of communities of the optimized partitions varied across spatial scales. For each spatial resolution we ran the algorithm 100 times and, for each one of these iterations, we computed the similarity between the detected partition and the partition corresponding to the canonical systems. As an index of similarity, we used the Adjusted Mutual Information (AMI){{cite key="CR43" label="43." text="43."}}, a measure that theoretically accounts for differences in the number of modules between two partitions. The AMI is bounded in the range [0, 1], with higher values indicating higer similarity (AMI = 1 means identical partitions). As reported in Fig. 3A, at each resolution the optimized partitions present some level of overlap with the canonical systems (the AMI is never 0), but at the same time, they are never identical (the AMI is never 1). As expected, the maximum similarity is obtained when M = 7, that is the number of the canonical systems.Fig. 3Relation with the canonical RSFS.**A** Similarity between the partitions inferred by maximizing \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\rm{TC}}}}}_{{{{\rm{score}}}}}TCscore, and the canonical systems in terms of Adjusted Mutual Information. The boxplots summarize the statistics of the 100 iterations of the algorithm at each spatial scale. **B** Projection on the cortex surface of the canonical systems (left) and the partition obtained optimizing \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\rm{TC}}}}}_{{{{\rm{score}}}}}TCscore (right). For the representation of the latter, we report the centroid partition (the partition most similar to all the others within the 100 iterations of the optimization algorithm) with 7 modules. **C** In this panel, each dot is a node and we show to which module/system it is assigned in the two partitions shown in (**B**). The colors follow the RSFS classification. **D** We further assessed the overlap across all 100 partitions obtained from the 100 optimization iterations. To do so, each partition was first aligned with the canonical systems by assigning numbers (1–7) to the systems and relabeling partitions to maximize node overlap between modules and their corresponding systems. We report on the cortex and through a bar plot the number of times nodes are coassigned between the canonical systems and their corresponding module across the 100 partitions. On the right, we present a visualization similar to (**C**), where we computed the overlap between each module and each canonical system, averaged across all iterations. Darker squares indicate a greater overlap between modules across iterations.

Next, we investigated the relation of our partitions to canonical systems in more detail. We focused on TC-optimized partitions with 7 modules. A first visual comparison can be drawn from Fig. 3B, where we represented a projection on the cortex of the two partitions. We noticed that modules largely overlap, with some differences. We further mapped *how* they overlap by module/system in Fig. 3C, demonstrating that the greatest correspondence between module assignment is found for the visual system, the dorsal attention network (DAN), and the limbic system, which are well captured by modules 1, 3, and 5 of our optimized partition. The somatomotor system (SM) splits into modules 2 and 4, and part of it is co-assigned to the ventral attention system (VAN). Interestingly, recent studies highlighted high levels of co-activations between the two{{cite key="CR44" doi="10.1038/s41593-020-00719-y" pmid="33077948" label="44." text="Faskowitz et al., 2020"}}–{{cite key="CR46" label="46." text="46."}}. The default mode network (DMN) and frontoparietal networks (FP) instead are mixed into modules 6 and 7, suggesting that association areas are redistributed when considering higher-order interactions in the community detection process. These results are consistent among the 100 iterations of the algorithm (Fig. 3D), and are mostly replicated in the MICA dataset (Fig. S1, A–D).

Altogether these results suggest that partitions inferred by considering higher-order interactions via \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mbox{TC}}}_{{{{\rm{score}}}}}TCscore maximization partially preserve the organization recapitulated by the familiar canonical systems. However, they also suggest a different organization for regions comprising higher order association systems.

## Redundancy dominated modules across spatial scales

In this section, we provide a more thorough description of the modular structure inferred by maximizing \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mbox{TC}}}_{{{{\rm{score}}}}}TCscore, analyzing how it balances segregation and integration of information at different spatial resolutions. For this purpose, we used the same set of optimized partitions of the previous analysis. This set comprises 100 instances for each spatial scale (identified by the number of clusters, M = [2, 12]), derived from the HCP FC covariance matrices.

First, we investigated how \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mbox{TC}}}_{{{{\rm{score}}}}}TCscore varies across spatial scales. It showed a decreasing trend with respect to M (Fig. 4A), with a peak in correspondence of partitions made of 3 modules. This means that, as the partitions become finer and modules smaller, modules are comprised of nodes carrying less redundant information. Thus, because the modules are less well-defined in terms of their redundant information content, we can say that the entire brain system becomes less segregated. The peak observed for three modules is a direct consequence of the TSE diagram in Fig. 1B where the maximum difference between average and maximum integration levels occurs for subsets of approximately 70 nodes—the expected size of three clusters in a 200-node network. We further analyzed the relationship between the covariance matrix, the leaf shape of the TSE curve, and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mbox{TC}}}_{{{{\rm{score}}}}}TCscore in Fig. S3.Fig. 4Redundancy and synergy across spatial resolutions.**A** Trend of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\rm{TC}}}}}_{{{{\rm{score}}}}}TCscore versus the number of clusters. The statistics to display the boxplots were carried out considering 100 iterations of the optimization algorithm for each spatial scale. **B** Trend of O-information versus number of clusters in the optimized partitions (purple) and in randomized nodes (gray). **C** Trend of B, the index that recapitulates the balance between redundancy within modules and synergy between modules (segregation-integration balance in a higher order space), across spatial resolutions. **D** Median difference effect size of the observations from the two distributions of empirical and null model-derived O-information. **E** Correlation coefficients obtained by computing the Pearson correlation between \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\rm{TC}}}}}_{{{{\rm{score}}}}}TCscore and O-information among the 100 iterations at each spatial scale. Statistically significant correlations have been highlighted in yellow. **F** Example of such correlation for M = 5. **G** Projection on the cortex of the 5-module partition with highest \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\rm{TC}}}}}_{{{{\rm{score}}}}}TCscore and lowest O-information.

Then, we focused on how the information carried by single modules is integrated throughout the system at different spatial scales. We hypothesized that an informationally optimal community structure is one where modules carry distinct information that becomes accessible when observed together. This phenomenon is well captured by the notion of synergy, which we computationally quantify through the organizational information, or O-information{{cite key="CR24" doi="10.1103/PhysRevE.100.032305" pmid="31640038" label="24." text="Rosas et al., 2019"}}. In a multivariate system, the O-information represents the overall balance between redundancy and synergy. Synergy-dominated structures present negative values of O-information, with lower values indicating a higher degree of synergistic information (for details see “Methods” “Synergistic and redundant information in multivariate systems”). To have an estimate of how synergistic information manifests across modules, we randomly sampled nodes from different modules, for a total of 1000 times for each spatial scale, and computed the O-information on the obtained subsets. For instance, in partitions made of 7 modules, we sampled 7 nodes, each belonging to a different module, and computed the O-information in such subset. We carried out the same analysis on a null model, where we sampled the same number of nodes but at random, without considering the modular structure. Whereas \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mbox{TC}}}_{{{{\rm{score}}}}}TCscore is defined relative to a null model (the average level of integration in the TSE curve), the O-information lacks a similar comparison in its formulation, thus necessitating this extra null model comparison. We observed lower O-information in coarser partitions, however, in finer partitions, the O-information deviates more from the null model (Fig. 4B). We quantified this deviation by computing the effect size (ES) as the difference between the means of the observed and the null O-information (Fig. 4D). This metric captures that in finer partitions the amount of synergistic information retrievable in a subset of nodes is more closely linked to the community structure - nodes from different modules actually carry distinct information - whereas at a coarser scale we might obtain lower O-information just because it is computed on a smaller number of elements.

Next, we investigated the relationship between \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mbox{TC}}}_{{{{\rm{score}}}}}TCscore and O-information for specific spatial scales. For any given resolution, we computed the correlation between the two variables across the 100 iterations (Fig. 4E, G). For most of the scales, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mbox{TC}}}_{{{{\rm{score}}}}}TCscore and O-information was significantly anti-correlated: the partitions that have maximally redundant modules are also those where the synergy between modules is the greatest. This balance of redundancy within and synergy between modules can be view as an expression of the co-existence of segregation and integration in a higher-order space.

Once we observed the trends of redundancy and synergy across scales, we asked: Is there an optimal scale where redundancy within and synergy between modules are maximally balanced? To answer this question, we examined the interaction between \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mbox{TC}}}_{{{{\rm{score}}}}}TCscore and O-information. While these indices can be combined in multiple ways, here we defined the segregation-integration balance index (B) as follows:3\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 B=T{C}_{score}[(1-O\, information)ES]B=TCscore[(1−Oinformation)ES]

Ideally, we want the B to be as high as possible: when the three factors are high, we have maximum redundancy within and maximum synergy between modules. In other words, each module is made of nodes that share a large amount of information (high \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mbox{TC}}}_{{{{\rm{score}}}}}TCscore) and carry different information to the network (high (1 - Oinformation) × ES). Tracking this index along spatial resolutions (Fig. 4C) resulted in a bell shape with a peak in M = 9 and highest values in the range M = [7, 9]. This is a direct consequence of what observed in Fig. 4A, B. The redundancy within modules is higher in coarser partitions. The synergy between modules is also higher in coarser partitions, however, it deviates more from what we would observe in a null model (measured by ES) as the partitions become finer. Thus, it is intuitive that a combination of redundancy and synergy, that captures the higher-order balance between segregation and integration, can be observed at intermediate scales, when partitions are neither too coarse nor too fine.

Altogether, these results suggest that redundancy and synergy of brain activity within and between modules, and their interplay, vary across spatial resolution. An optimal balance has been found in partitions composed of 7 to 9 modules. All the findings are replicated in the MICA dataset (Fig. S1, E–H).

## Local properties of the redundancy dominated modular structure

Having defined globally in which way the new modular structure balances redundant and synergistic information, we now want to characterize its local properties. Specifically, we want to investigate how much single brain regions participate in the redundant integration of the module to which they belong, relative to how much they participate in the redundant integration of the whole network. This concept is analogous to what is commonly known in network science as *participation coefficient*{{cite key="CR47" doi="10.1038/nature03288" pmid="15729348" label="47." text="Guimer et al., 2005"}}, but here we include the consideration of higher-order interactions. While computing nodal measures in bivariate networks is straightforward, it becomes more difficult when considering multivariate measures such as TC, which by definition, cannot be computed on single nodes.

To address this issue, we defined the Relative Integration Coefficient (RIC), which can be computed for each node *i*, and that is formulated as follows:4\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 RI{C}_{i}=\frac{T{C}_{M}-T{C}_{M-i}}{T{C}_{N}-T{C}_{N-i}}RICi=TCM−TCM−iTCN−TCN−i

Where *T**C**M* is the *T**C* computed on the module *M* to which node *i* belongs, *T**C**M*−*i* is the *T**C* of the same module when node *i* is removed, *T**C**N* is the *T**C* computed on the whole network, and *T**C**N*−*i* is the *T**C* computed on the whole network after removing node *i*. The idea is that, even if we cannot compute TC on single nodes, we can look at how much the TC increases (or decreases) when we remove node i from the modules and the network, in order to quantify how much it participates in the redundancy of its module compared to the redundancy of the whole system. High RIC values indicate that the node contributes to the redundancy of the module more than to the redundancy of the network (if we remove it, the TC of the module becomes low, hence the numerator is high). The role of these nodes is to share information predominantly with nodes of the same module, meaning they exhibit high topological specialization. This is particularly true when RIC > 1. Conversely, low RIC values indicate that a node either scarcely contributes to its module’s redundancy or significantly to the network’s overall redundancy (i.e., its removal increases the network’s TC, lowering the denominator). These nodes share information across the entire network, indicating low topological specialization.

In Fig. 5A we displayed the RIC distribution computed on the centroid partition of the 100 instantiations with 7 modules. It shows a left and right tails of nodes with low and high topological specialization, respectively. In panels B–D, we mapped those nodes onto the cortex relative to their canonical systems. Nodes with high topological specialization are primarily found in the visual and somatomotor systems, i.e., in the sensory areas. Conversely, nodes with low topological specialization are mostly located in the VAN and DMN, i.e., in the transmodal and association cortex (although the DMN also includes a few nodes with high topological specialization). This distribution aligns with their role of integrating information from different areas to support cognitive functions. While most nodes in the limbic systems exhibit very low RIC values, this is mainly due to their minimal contribution to redundancy, either in the module and in the whole network (see panel C), which is expected given the inherently noisy nature of the signals from that region of the brain. This local mapping is consistent across the 100 iterations of the algorithm and spatial scales (Fig. 5E, F). Moreover, a replication on the MICA dataset shows coherent results (Fig. S1, I–K).Fig. 5Relative integration coefficient.**A** Histogram of relative integration coefficient computed for each node. The area where RIC is greater than 1, denoting nodes with high topological specialization, has been highlighted in green, whereas the area containing 10% of the lowest RIC values, denoting nodes with low topological specialization, has been colored in pink. **B** Count of nodes with high and low topological specialization within the canonical systems. **C** Trend of *T**C**N* − *T**C**N*−*i* versus *T**C**M* − *T**C**M*−*i*. These two measures are highly correlated, as a node contributing to its module’s redundancy also inherently contributes to the network’s redundancy. Nodes with high and low topological specialization are color-coded according to their canonical system, with their contour indicating their functional role. **D** Projection on the cortex of the nodes with high (green) and low (pink) topological specialization in the centroid partition with 7 modules. **E**, **F** Projection on the cortex of the frequency with which nodes have resulted with high or low topological specialization among the 100 partitions with 7 modules (**C**) and the centroids partitions across spatial scales (**D**). The intensity of the color is proportional to that frequency.

Ultimately, with this local analysis, we could assign a role to single nodes, derived from their participation in higher-order interactions relative to the modular structure. We were able to identify brain areas more devoted to sharing information with similar nodes (i.e., nodes belonging to the same community) as well as brain areas whose primary purpose is integrating information across the whole network.

## Redundancy dominated modular structure across the human lifespan

Lastly, we wanted to test the ability of TC-based community detection to capture variations in functional connectivity organization that could naturally arise when considering clinical cohorts, or large-scale multi-subject datasets. To this purpose, we applied our new methodology to a lifespan dataset, as the progressive modifications exhibited during development, adulthood, and senescence, are one of the most striking and well-documented examples of functional connectivity re-organization{{cite key="CR48" doi="10.1038/s41593-025-01907-4" pmid="40181189" label="48." text="48."}}–{{cite key="CR50" doi="10.1016/j.tics.2016.10.005" pmid="27865786" label="50." text="Zuo, 2017"}}.

We leveraged the NKI dataset{{cite key="CR29" doi="10.3389/fnins.2012.00152" pmid="23087608" label="29." text="29."}}, comprised of 917 subjects with ages heterogeneously distributed between 6 to 85 years (Fig. S4, A). For each one of the subjects, we performed 100 iterations of the \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mbox{TC}}}_{{{{\rm{score}}}}}TCscore optimization at different spatial resolutions, obtaining partitions with a number of modules between 2 and 10. For consistency with previous analyses, we report the results for M = 7 (for each subject we considered the centroid partition after iterating the algorithm 100 times). However, results are consistent across spatial scale (Fig. S5) and specifically replicate for M=9, which corresponds to the resolution with optimal balance between segregation and integration (Fig. S6).

Here, we show how theoretical information measures computed on such partitions change with age. Note that, due to the shorter time series in the NKI dataset, the range of these measures differs from that observed in previous analyses on the HCP and MICA datasets. For a thorough examination of how information theory measures depends on the length of time series see Supplementary Material (Fig. S7), and the Technical Consideration section in the Discussion. Here, we invite the reader to focus on the trends over the lifespan rather than absolute values.

First, we inspected how redundancy within modules and synergy among them vary with age (Fig. 6A, B). We found that \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mbox{TC}}}_{{{{\rm{score}}}}}TCscore significantly decreases with age (\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {r}_{({{\mbox{TC}}}_{{{{\rm{score}}}}},{{{\rm{age}}}})}=-0.70r(TCscore,age)=−0.70, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 pva{l}_{({{{{\rm{TC}}}}}_{{{{\rm{score}}}}},{{{\rm{age}}}})} < 1{0}^{-15}pval(TCscore,age)<10−15), whereas O-information between modules significantly increases (*r*(Oinformation, age) = 0.41, *p**v**a**l*(Oinformation,age) < 10−15). This result suggests that aging is associated with a decrease of segregation of the network, a phenomenon largely observed in previous studies{{cite key="CR12" doi="10.1016/j.tics.2017.09.006" pmid="29100737" label="12." text="Wig, 2017"}}. Moreover, aging is associated with less stability of the algorithm (Fig. S8), which might indicate that it is more difficult to retrieve maximally redundant modules in older adults.Fig. 6Application to the NKI dataset.**A** Values of the \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\rm{TC}}}}}_{{{{\rm{score}}}}}TCscore for the partitions inferred at the single-subject level, versus age. **B** Values of O-information between modules computed on single-subject partitions versus age. **C** RIC values averaged across nodes for each subject versus age. **D** RIC values averaged within the canonical systems, for each subject, versus age. Throughout panels A-D, because the population is not uniformly distributed across age, we represented values in age bins with higher population density with darker colors. **E** With the nodal flexibility we depict how much single nodes change module assignment across the lifespan. Yellow colors indicate high entropy, i.e., nodes that are more likely to change module, and vice versa colors toward blue indicate nodes whose module assignment is stable. **F** Projection on the cortex surface of the nodal flexibility, averaged across age-groups. **G** Distribution and average of nodal flexibility reported for each age group. There is a statistically significant difference between consecutive distribution; *p**v**a**l**u**e**s* of the six paired *t*-test: [0.0014, 0.0003, 0.0466, 0.0391, 0.0002, 0.0107]. **H** Values of nodal flexibility reported for each canonical systems and each age group. All systems show an increase of nodal flexibility (i.e., reconfiguration of module assignment) across the seven age groups, except for the Limbic system, the FP, and DMN.

Next, we computed the RIC-values of each node, thus mapping age-related variations of the extent to which a node participates to the redundancy of its module. We found that the average RIC values decrease with age (Fig. 6C), meaning that later in life nodes participate more to the integration of the network, rather than individual modules. Unpacking the RIC’s trend for each canonical system (Fig. 6D), we observed that nodes in the somatomotor and visual systems, previously classified as nodes with high topological specialization, have the steepest decline of RIC, which means that they drive the progressive integration of the network. On the other hand, nodes from the DMN and FP networks (low topological specialization) show a modest decline of RIC. Nodes from other canonical systems, not reported in the figure, presented an intermediate pattern.

A final question is how much and in what way the modular structure changes across the lifespan. To answer this question, we divided the dataset into 8 age groups, each spanning 10 years. Analogously to what has been done in ref. {{cite key="CR51" doi="10.1016/j.neuroimage.2020.116974" pmid="32450249" label="51." text="Puxeddu, 2020"}}, we used a bootstrap strategy where for 500 iterations we sampled subjects in each group, to then identify which nodes change allegiance to modules across consecutive groups. This can be quantified via flexibility{{cite key="CR52" doi="10.1073/pnas.1018985108" pmid="21502525" label="52." text="Bassett, 2011"}}, a measure that captures how often a node changes module assignment across partitions. Here, we aligned the partition labels across age-groups, computed the nodal flexibility between consecutive groups, and averaged the results over the 500 iterations. We observed that the nodes belonging to the visual and somatomotor systems are the most stable across the lifespan (Fig. 6E, F). We also averaged this measure within the canonical systems (Fig. 6G, H), finding that in the late lifespan, the reconfiguration of the modular structure is greater than at the beginning (i.e., the entropy increases). Most of the systems reconfigure more with age, except for the DMN and the FP networks, which keep the most stable levels of nodal flexibility.

Overall, these results suggest that our newly introduced algorithm is able to track changes in functional organization. The sensory areas overlap with the most stable modules. However, the changes that they present are aimed at integrating the whole system. The DMN, FP and attention networks are those that reconfigure the most, but they keep stable levels of integration with the whole network from the beginning of the lifespan to the end.

## Discussion

In this paper, we proposed an algorithm that uncovers modular structure in functional brain networks by accounting for higher-order interactions. Our approach leverages the mathematical framework of information theory to find highly redundant subsets of nodes. We provided a new view of brain organization and showed how it contrasts with canonical functional systems and with the modular structure uncovered with traditional methods based on pairwise interactions. The discovery of a Simpson’s paradox relating \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\rm{TC}}}}}_{{{{\rm{score}}}}}TCscore and modularity suggests that, when higher-order interactions are accounted for, the notion of ’structure’ in complex systems becomes much richer than is typically observed in purely bivariate systems. This may be a fruitful new perspective, as the Simpson’s paradox typically reflects non-trivial interactions between elements of a system, when viewed relative to certain bounds. We also presented two new indices: a global index that estimates how the redundant modules balance segregation and integration of information across the whole network, and a local index that characterizes node diversity in terms of contribution to network integration. Finally, we delineated the evolution of redundant modular structure across the human lifespan.

## Redundancy dominated systems of the human brain

Decades of neuroimaging research have been devoted to defining functional systems of the human brain. Task-based experiments identified such systems as collections of co-activated brain areas{{cite key="CR53" doi="10.1038/nrn755" pmid="11994752" label="53." text="Corbetta et al., 2002"}},{{cite key="CR54" doi="10.1016/j.neuron.2006.04.031" pmid="16731517" label="54." text="Dosenbach, 2006"}}. More recently, the idea that brain function is intrinsic{{cite key="CR55" doi="10.1098/rstb.2014.0172" pmid="25823869" label="55." text="Raichle, 2015"}}, constantly processing information for interpreting and responding to environmental demands, led to a description of functional systems of highly correlated spontaneous activity{{cite key="CR40" doi="10.1016/j.neuron.2011.09.006" pmid="22099467" label="40." text="Power, 2011"}}–{{cite key="CR42" doi="10.1152/jn.00895.2010" pmid="21430278" label="42." text="Doucet, 2011"}}. Proof that such systems are grounded in neurophysiology is widespread. Not only are they largely consistent across studies and methodologies, but some of them also match patterns of brain damage observed in clinical cohorts{{cite key="CR56" doi="10.1093/brain/awu132" pmid="25057133" label="56." text="Crossley, 2014"}}. However, there exist co-fluctuating areas that have not been firmly aligned with independently validated brain systems{{cite key="CR12" doi="10.1016/j.tics.2017.09.006" pmid="29100737" label="12." text="Wig, 2017"}}. Whether they correspond to undefined brain systems or are artifacts induced by network construction is yet to be determined. We argue that accounting for higher-order interactions is an avenue to unravel more complex relationships among brain areas. This can lead to a different perspective on brain organization and elucidate the role of nodes that are more difficult to place in the classical framework.

We compared redundancy dominated modules to canonical resting-state systems. While some level of similarity was expected (canonical systems are dominated by redundant interactions{{cite key="CR57" label="57." text="57."}}), we highlight how they differ. Our method led to a clear identification of the visual and somatomotor systems, and the dorsal attention network, which are also the systems more consistently detected across reports. However, the somatomotor system is split into two modules. This is consistent with a dorsal and a ventral representation of such system, reported in ref. {{cite key="CR40" doi="10.1016/j.neuron.2011.09.006" pmid="22099467" label="40." text="Power, 2011"}}. In our partition, some brain areas normally associated with the ventral attention system are co-assigned to nodes of the ventral part of the somatomotor area. Interestingly, previous reports showed co-fluctuations among those regions{{cite key="CR44" doi="10.1038/s41593-020-00719-y" pmid="33077948" label="44." text="Faskowitz et al., 2020"}}–{{cite key="CR46" label="46." text="46."}}. This is an example of how beyond pairwise interactions offer a different angle on how co-activated brain regions could form coherent systems, still grounded in neurophysiology. As for the brain areas belonging to the frontoparietal system and DMN, these converge into two redundant modules where they are mixed. Future investigations will clarify the role of these new systems during tasks, cognitive functions, or disease progression.

## A higher-order lens on segregation and integration of brain systems

The modular organization of the human brain supports segregation and integration of information among functional brain systems{{cite key="CR3" doi="10.1016/j.conb.2012.11.015" pmid="23294553" label="3." text="Sporns, 2013"}}, enabling cognition and behavior. Recent studies{{cite key="CR58" doi="10.1523/JNEUROSCI.2965-15.2016" pmid="27903719" label="58." text="Cohen et al., 2016"}} found proof that local within-systems connectivity is critical for motor execution, and between-systems connectivity is crucial for cognitive tasks. Furthermore, brain organization benefits from the coexistence of segregation and integration. While lack of segregation hampers functional specialization and fails to protect the system from the spreading of disease{{cite key="CR59" doi="10.1371/journal.pcbi.1000736" pmid="20386735" label="59." text="Salathé et al., 2010"}}, a complete disconnection between brain systems is associated with brain disorders (e.g., Alzheimer’s{{cite key="CR60" doi="10.1093/brain/awn262" pmid="18952674" label="60." text="Stam, 2009"}} and Parkinson’s{{cite key="CR61" doi="10.1007/s00702-008-0132-6" pmid="18982241" label="61." text="Bosboom et al., 2009"}} disease, or schizophrenia{{cite key="CR62" doi="10.1523/JNEUROSCI.0333-10.2010" pmid="20631176" label="62." text="Lynall, 2010"}}) and leads to cognitive deficit{{cite key="CR63" doi="10.1073/pnas.1322173111" pmid="25225403" label="63." text="Warren, 2014"}}.

In our work, we explored how the balance between segregation and integration is expressed when considering higher-order interactions. Notably, the TSE complexity{{cite key="CR1" doi="10.1073/pnas.91.11.5033" pmid="8197179" label="1." text="Tononi et al., 1994"}}, that inspired our \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{\rm{TC}}}}}_{{{{\rm{score}}}}}TCscore, was designed to capture how brain dynamics optimizes segregation and integration of information. However, it did not account for any modular structure, which now we know is central to brain organization. Instead, we hypothesize that the dichotomy of segregation-integration is supported by a mesoscale organization made of subsystems where brain activity is redundant (copied over the system’s elements) and whose interaction with each other leads to a new type of information, which is synergistic, that goes beyond functional and local specialization. Interestingly, we found these two measures to be anti-correlated in the HCP dataset. This suggests that the brain may be organized in a way where increased redundancy within subsystems corresponds to greater synergistic information between them. Spontaneously and even under a higher-order perspective, brain activity manifests in a manner where segregation and integration are maximized. We further characterized the balance between segregation and integration via an index that tracks how information encoded in brain activity is redundant within subsystems and synergistic between them. We explored how this index is conveyed across spatial resolutions, finding that a division of the neocortex into 9 subsystems optimizes the above-mentioned balance, immediately followed by partitions into 8 and 7 subsystems.

## Nodal diversity in redundancy-dominated modular structure

Given a division of the brain into subsystems, individual nodes can behave differently in how much they interact with nodes of the same system versus how much they interact with other nodes assigned to different systems. In this sense, we might say that they serve distinct functional roles, especially if they are highly interconnected hubs: they either foster local specialization (provincial hubs) or facilitate inter-module communication (connector hubs). The participation coefficient{{cite key="CR47" doi="10.1038/nature03288" pmid="15729348" label="47." text="Guimer et al., 2005"}},{{cite key="CR64" doi="10.1088/1742-5468/2005/02/P02001" pmid="18159217" label="64." text="Guimerà et al., 2005"}} was introduced to quantify the extent to which they cover one role or the other. Many reports located connector hubs in the association cortex{{cite key="CR14" doi="10.1016/j.tics.2013.09.012" pmid="24231140" label="14." text="van den Heuvel et al., 2013"}},{{cite key="CR65" doi="10.1016/j.dcn.2018.12.005" pmid="30579789" label="65." text="Oldham et al., 2019"}},{{cite key="CR66" doi="10.1016/j.neuron.2013.07.035" pmid="23972601" label="66." text="Power et al., 2013"}} highlighting how they are involved in a wide repertoire of tasks and functions{{cite key="CR67" doi="10.1038/nn.3470" pmid="23892552" label="67." text="Cole, 2013"}},{{cite key="CR68" doi="10.1073/pnas.1510619112" pmid="26598686" label="68." text="Bertolero et al., 2015"}}.

All these findings build on a dyadic view of the interactions among brain regions. Recent works{{cite key="CR69" doi="10.1371/journal.pcbi.1004858" pmid="27159884" label="69." text="Timme, 2016"}},{{cite key="CR70" doi="10.1162/netn_a_00069" pmid="30793088" label="70." text="Faber et al., 2019"}} studied how being a hub affects computation capacity estimated in terms of multivariate information processing, and information theory has also been used to extend the formulation of participation coefficient to the case where multiple sets of partitions can describe the mesoscale organization of a complex system{{cite key="CR71" doi="10.1088/2632-072X/ad32da" label="71." text="Cajic, 2024"}}. However, a measure able to capture the role of the nodes in the modular organization, which also accounts for higher-order interactions, is missing. Thus, we introduced the Relative Integration Coefficient. By shifting the concept of participation coefficient to a higher-order space, we identified nodes with high and low topological specialization based on the amount of information shared with co-assigned and non-coassigned nodes. Sensory areas mainly present high topological specialization, whereas regions from the DMN, ventral attention and frontoparietal networks have the lowest topological specialization. Notably, brain regions whose predominant role is to enhance modular redundancy were also found to be the most synergistic areas in the system, regardless of the modular structure{{cite key="CR20" doi="10.1038/s42003-023-04843-w" pmid="37095282" label="20." text="Varley et al., 2023"}},{{cite key="CR23" doi="10.1038/s41593-022-01070-0" pmid="35618951" label="23." text="Luppi, 2022"}}. A similar distinction between sensory and association areas has also been observed in ref. {{cite key="CR72" label="72." text="Santoro et al., 2023"}}, where the study of co-fluctuations between sets of three and four regions saw the sensory areas as maximally coherent, as opposed to association areas. Future works will elucidate how these maximally synergistic, provincial, coherent areas engage during tasks or in different clinical cohorts.

## Brain redundant subsystems have unique trajectories during the lifespan

The application of our algorithm to a lifespan dataset mainly served the purpose of validating its ability to detect changes in modular organization. Nonetheless, understanding how higher-order interactions change across the years, and with them the emerging modular structure, is of crucial importance and here we provided a first glance at it.

Alterations in the organization of brain connectivity have been observed, even in the absence of disease, in anatomical and functional networks, and in their relationship{{cite key="CR48" doi="10.1038/s41593-025-01907-4" pmid="40181189" label="48." text="48."}}–{{cite key="CR51" doi="10.1016/j.neuroimage.2020.116974" pmid="32450249" label="51." text="Puxeddu, 2020"}},{{cite key="CR73" doi="10.1073/pnas.1912034117" pmid="31874926" label="73." text="Baum, 2020"}}. Thus, it is safe to assume that multivariate interactions among brain regions are also subject to change over the lifespan. By uncovering redundancy-dominated modules in subjects between 6 and 85 years old, we tested if, and to what extent, our algorithm is able to capture such changes. First, we observed a decrease within-module redundancy, and thus segregation of information, associated with aging. Evidence of this phenomenon is overwhelming in analyses of pairwise connectivity{{cite key="CR74" doi="10.1523/JNEUROSCI.2406-16.2017" pmid="28174333" label="74." text="Chan et al., 2017"}}–{{cite key="CR78" doi="10.1016/j.neurobiolaging.2016.02.020" pmid="27103529" label="78." text="Grady et al., 2016"}}, but also in those accounting for higher-order interactions{{cite key="CR79" doi="10.1089/brain.2020.0982" pmid="33858199" label="79." text="Gatica, 2021"}}–{{cite key="CR81" doi="10.3390/e20100742" pmid="33265831" label="81." text="Camino-Pontes, 2018"}}. The fact that we could replicate this ensures that our algorithm is able to track changes in modular organization. We then extended our analysis by portraying how the heterogeneity of node processing with respect to the modular organization unravels over the lifespan. Nodes with high topological specialization become increasingly less specialized with age, whereas nodes with low topological specialization become only mildly more integrated in the system. This suggests that the decreased segregation is majorly driven by sensory areas that share more and more information with other systems. This might align with a reduction in the distinction between connector and non-connector nodes in less segregated systems{{cite key="CR74" doi="10.1523/JNEUROSCI.2406-16.2017" pmid="28174333" label="74." text="Chan et al., 2017"}}. We also described the reconfiguration of redundant brain systems, finding that regions in the dorsal attention and ventral attention networks are more prone to change module assignment. Taken together, these results indicate that sensory areas form brain systems that are the most stable throughout the lifespan, but at the same time, they drive the drop of segregation of information by sharing increasingly more information with regions outside of sensory cortex.

## Technical considerations and future directions

A first technical consideration is that all the measures here reported are built upon the covariance matrices of couples of variables, so they come with an assumption of linearity of the data. Talking about redundant and synergistic interactions in this context might sound counterintuitive. However, prior works show that it is possible to search for higher-order interactions in a linear system, only capitalizing on its pairwise relationships. In{{cite key="CR82" doi="10.1103/PhysRevE.91.052802" pmid="26066207" label="82." text="Barrett, 2015"}} it has been shown that purely Gaussian systems can present higher-order synergies and that total correlation is tied to mutual information. Thus, polyadic dependencies can be observed even in linear systems. Even from{{cite key="CR83" label="83." text="83."}} we know that the multivariate Gaussian is the maximum entropy distribution constrained by pairwise covariance. In other words, pairwise linear interactions set the structure upon which beyond-pairwise interactions coexist.

It is also important to note that the covariance matrices used in this paper are derived from BOLD time series of different lengths in the three datasets. In the HCP and MICA datasets we concatenated data from every subject at the node level, obtaining time series with a large number of samples; in the NKI we derived FC matrices at the subject level, from shorter time series. Information theory measures are sensitive to the length of the data on which they are computed, and from the current results, it is clear that they lie in different ranges when computed on the NKI single-subject data. Thus, we pursued a simulation study to test how having fewer data points skews such measures (Fig. S7). We found that TC is overestimated when computed on shorter time series, and this effect worsens the larger the subset size. However, this bias is consistent across iterations such that it does not invalidate our analyses. The effect shows constant magnitude for a given length of time series, which presumably is protracted across subjects in the same way, allowing between-subject comparisons.

Another source of ambiguity is the global signal regression (GSR) performed on the BOLD time series. Previous studies suggest that global signal influences functional connectivity in a way that is spatially non-uniform, and there is a synergistic interaction between the two signals{{cite key="CR84" doi="10.1016/j.neuroimage.2020.116699" pmid="32179104" label="84." text="Colenbier, 2020"}}. Moreover, GSR removes a large amount of redundancy present in the data{{cite key="CR20" doi="10.1038/s42003-023-04843-w" pmid="37095282" label="20." text="Varley et al., 2023"}}. Because we leveraged Gaussian assumptions to compute multivariate information theoretical measures on covariance matrices, possible confounds have to be taken into account. Nonetheless, the proposed framework is independent of the specific neural signal and could be replicated on datasets exploiting different neuroimaging modalities.

A possible limitation of our framework is that the number of communities provided as output is determined a priori by the number of communities that we impose in the seed partition. The algorithm, implemented as it is, cannot tune the spatial resolution. We tried to overcome this issue not only by examining redundant modular organization in a broad range of spatial scales, but also by identifying the most relevant scales, characterized by a balance between segregation and integration of information. Besides, an advantage of our framework is that it can be applied broadly to any set of multivariate time series. Its formulation is irrespective of the fact that our field of application is neuroscience, and it can be tested on other complex systems, such as biological{{cite key="CR85" doi="10.1371/journal.pbio.3000550" pmid="31830028" label="85." text="Sanchez-Gorostiaga et al., 2019"}}, ecological{{cite key="CR86" doi="10.1038/nature23273" pmid="28746307" label="86." text="Grilli et al., 2017"}}, and epidemiological{{cite key="CR87" doi="10.1038/s41467-019-08616-0" pmid="30796206" label="87." text="Scarpino et al., 2019"}}.

This paper opens the door to a multitude of future investigations. One question is how the balance between higher-order segregation and integration is manifested in clinical cohorts. Several brain diseases are known to lack this balance{{cite key="CR88" doi="10.1002/hbm.26087" pmid="36161679" label="88." text="Chang et al., 2023"}}, and multivariate information theory has already been proven relevant in clinical and behavioral contexts{{cite key="CR89" doi="10.1016/j.nbd.2022.105918" pmid="36375407" label="89." text="Herzog, 2022"}}–{{cite key="CR91" doi="10.1073/pnas.2207677120" pmid="36603032" label="91." text="Varley et al., 2023"}}. Intuitively, given that neurotypical cognitive functioning requires the coordination of multiple brain regions{{cite key="CR2" doi="10.1016/j.neuron.2016.09.018" pmid="27693256" label="2." text="Shine, 2016"}},{{cite key="CR92" doi="10.1126/sciadv.aat7603" pmid="30775433" label="92." text="Demertzi, 2019"}}, beyond pairwise frameworks are needed to discover biomarkers of neurodegeneration onsets. Another line of research revolves around the relationship between structural and functional connectivity. Ebbs and flows of modular organization{{cite key="CR93" doi="10.1007/s00429-017-1539-3" pmid="29090337" label="93." text="Fukushima, 2018"}}can be reanalyzed exploiting our measures, introducing sensitivity to higher-order interactions. Finally, one can pursue investigations where our framework is modified to accommodate, for instance, a different quality function that optimizes not only the redundancy within module, but also the synergy between modules. This would require preliminary steps where a graph similar to the TSE is built for the O-information, so that it can also be compared to a chance level. Further modifications can accommodate multilayer investigations. In the case of modularity maximization, having a multilayer formulation{{cite key="CR94" doi="10.1126/science.1184819" pmid="20466926" label="94." text="Mucha et al., 2010"}} has been proven convenient to track modular structure across time{{cite key="CR52" doi="10.1073/pnas.1018985108" pmid="21502525" label="52." text="Bassett, 2011"}}, subjects{{cite key="CR95" doi="10.1016/j.neuroimage.2019.07.003" pmid="31291606" label="95." text="Betzel, 2019"}}, or types of connectivity{{cite key="CR96" doi="10.1016/j.neuroimage.2022.119673" pmid="36257489" label="96." text="Puxeddu et al., 2022"}} because nodes labeling is consistent across layers. We do believe that a similar advantage is in fact achievable with our algorithm if we optimize individual layers planting the same seed. Future investigation will elucidate the feasibility of this direction.

## Methods

## Datasets and data processing

The analyses presented in this paper were conducted on three independent resting state fMRI datasets, derived from the Human Connectome Project (HCP){{cite key="CR27" doi="10.1016/j.neuroimage.2013.05.041" pmid="23684880" label="27." text="Van Essen, 2013"}}, the MICA57 (an open-source repository){{cite key="CR28" doi="10.1038/s41597-022-01682-y" pmid="36109562" label="28." text="Royer, 2022"}}, and the Nathan Kline Institute Rockland Sample (NKI){{cite key="CR29" doi="10.3389/fnins.2012.00152" pmid="23087608" label="29." text="29."}}. Several previous studies have used those datasets and described in detail their image acquisition and preprocessing pipelines (see for instance{{cite key="CR97" doi="10.1038/s41467-022-29770-y" pmid="35440659" label="97." text="Zamani Esfahlani et al., 2022"}} for the HCP,{{cite key="CR21" doi="10.1088/2632-072X/adbaa9" pmid="40843113" label="21." text="Pope et al., 2025"}} for MICA, and{{cite key="CR98" doi="10.1162/NETN.a.515" pmid="41782939" label="98." text="98."}} for the NKI). In the following paragraphs, we recapitulate them.

## HCP

The HCP data were derived from 100 unrelated subjects, who provided informed consent. The study protocols and procedures were approved by the Washington University Institutional Review Board. Resting-state fMRI (rs-fMRI) data were collected with a Siemens 3T Connectom Skyra (32-channel head coil) during four scans in two separate days. A gradient-echo echo-planar imaging (EPI) sequence (scan duration: 14:33 min; eyes open) was used with the following acquisition parameters: TR = 720 ms; TE = 33.1 ms; 52° flip angle; isotropic voxel resolution = 2 mm; multiband factor = 8.

Functional data were mapped into 200 regions covering the entire cerebral cortex, identified via the parcellation scheme proposed in ref. {{cite key="CR30" doi="10.1093/cercor/bhx179" pmid="28981612" label="30." text="Schaefer, 2018"}} and aligned to the Yeo canonical resting state networks{{cite key="CR41" doi="10.1152/jn.00338.2011" pmid="21653723" label="41." text="Thomas Yeo, 2011"}}. A rigorous quality control of the images was performed and led to the exclusion of 5 of the 100 unrelated subjects. Exclusion criteria included mean and mean absolute deviation of the relative root mean square (RMS) motion across resting-state fMRI and diffusion MRI scans. Four subjects exceeding 1.5 times the interquartile range of the measure distributions were excluded. One subject was then excluded because of a software error during diffusion MRI preprocessing. Downstream quality control, the data included 95 subjects, 56% female, with a mean age of 29.29 ± 3.66.

Following a minimal preprocessing pipeline described in ref. {{cite key="CR99" doi="10.1016/j.neuroimage.2013.04.127" pmid="23668970" label="99." text="Glasser, 2013"}}, functional images were corrected for gradient distortion, susceptibility distortion, and motion, and then aligned to the T1-weighted data. The volume was corrected for intensity bias, normalized to a mean of 10,000, then projected onto the 32*k*_*f**s*_*L**R* mesh, and aligned to a common space with a multimodal surface registration91. Moreover, global signal regression (GSR), detrending and band pass filtering (0.008–0.08 HZ) were performed{{cite key="CR100" doi="10.1016/j.neuroimage.2017.12.073" pmid="29278773" label="100." text="Parkes et al., 2018"}}. Finally, the first and last 50 frames of the time series were discarded, resulting in a scan length of 13.2 min and 1100 frames.

## MICA

The MICA dataset was approved by the Ethics Committee of the Montreal Neurological Institute and Hospital, and includes 50 unrelated subjects who provided written informed consent. Resting-state fMRI data were collected using a 3T Siemens Magnetom Prisma-Fit (64-channel head coil). Data collections included a single scan session of 7 min during which participants were asked to look at a fixation cross. An EPI sequence was executed with the following acquisition parameters: TR = 600 ms; TE = 48 ms; 52° flip angle; isotropic voxel resolution = 3 mm; multiband factor = 6.

Data were mapped in 200 regions of the cerebral cortex following the same parcellation scheme used for the HCP data and described in ref. {{cite key="CR30" doi="10.1093/cercor/bhx179" pmid="28981612" label="30." text="Schaefer, 2018"}}. Functional images were preprocessed as outlined in ref. {{cite key="CR28" doi="10.1038/s41597-022-01682-y" pmid="36109562" label="28." text="Royer, 2022"}}. Briefly, data went through motion and distortion correction, as well as FSL’s ICA FIX tool trained with an in-house classifier. Nodes were defined in the FreeSurfer surface and used to project each subject’s time series. More details about preprocessing can be found in ref. {{cite key="CR101" doi="10.1016/j.neuroimage.2022.119612" pmid="36070839" label="101." text="Cruces, 2022"}}, where the Micapipe93 processing pipeline is thoroughly described. Downstream, GSR was performed, as also done for the HCP data.

## NKI

The NKI dataset consists of imaging data from a community sample of subjects encompassing a large portion of the lifespan. All participants gave written informed consent. The study received approval by the Institutional Review Boards of Nathan Kline Institute and Monclair State University. fMRI data were collected with a Siemens Magneton Trio (12-channel head coil), during a scan that lasted 9:40 seconds, where 971 participants were instructed to fixate a cross. Images were acquired using a gradient-echo planar imaging sequence with acquisition parameters set as follows: TR = 645 ms; TE = 30 ms; 60° flip angle; isotropic voxel resolution = 3 mm; multiband factor = 4.

Quality control of the data included excluding subjects if the scans exceeded 1.5 interquartile range in three or more of the following metrics: DVARS standard deviation, DVARS voxel-wise standard deviation, framewise displacement mean, AFNI’s outlier ratio, and AFNI’s quality index.

Also for this dataset, the images were mapped onto 200 cerebral regions using the parcellation scheme in ref. {{cite key="CR30" doi="10.1093/cercor/bhx179" pmid="28981612" label="30." text="Schaefer, 2018"}}. The fMRI data were preprocessed using the fMRIPrep version 1.1.8{{cite key="CR102" doi="10.1038/s41592-018-0235-4" pmid="30532080" label="102." text="Esteban, 2019"}}, which comprises the briefly listed following steps, also described in its documentation. The workflow utilizes ANTs (2.1.0), FSL (5.0.9), AFNI (16.2.07), FreeSurfer (6.0.1), nipype{{cite key="CR103" doi="10.3389/fninf.2011.00013" pmid="21897815" label="103." text="103."}}, and nilearn{{cite key="CR104" doi="10.3389/fninf.2014.00014" pmid="24600388" label="104." text="104."}}. FreeSurfer’s cortical reconstruction workflow (version 6.0) was used to skull strip the T1w, which was then aligned to the MNI space. Functional data were slice time corrected and motion corrected, using AFNI 3dTshift and FSL mcflirt, respectively. “Fieldmap-less” distortion was performed by co-registering the functional image to the same-subject T1w with intensity inverted{{cite key="CR105" doi="10.3389/fninf.2017.00017" pmid="28270762" label="105." text="105."}} constrained with an average fieldmap template{{cite key="CR106" doi="10.1371/journal.pone.0152472" pmid="27027775" label="106." text="Treiber, 2016"}}, implemented with antsRegistration. Then, boundary-based registration{{cite key="CR107" doi="10.1016/j.neuroimage.2009.06.060" pmid="19573611" label="107." text="Greve et al., 2009"}} was performed using bbregister to co-register the corresponding T1w. Motion correcting transformation, field distortion correcting warp, and BOLD-to-T1w transformation warp were concatenated and applied altogether using antsApplyTransforms with Lanczos interpolation. For each functional run, frame-wise displacement{{cite key="CR108" doi="10.1016/j.neuroimage.2013.08.048" pmid="23994314" label="108." text="Power, 2014"}} was computed using Nipype. The first four frames of the BOLD data in the T1w space were discarded. After following the fMRIPrep pipeline, images were linearly detrended, band-pass filtered (0.008–0.08 Hz), confound regressed, and standardized. Furthermore, spike regressors for frames with motion greater than 0.5mm framewise displacement were applied. Finally, GSR was performed.

## Covariance matrices definition

As in ref. {{cite key="CR20" doi="10.1038/s42003-023-04843-w" pmid="37095282" label="20." text="Varley et al., 2023"}}, the HCP-based empirical analyses presented in this paper were conducted after combining all scans and subjects to obtain a single covariance (or FC) matrix representing a grand-average of the sample. For this purpose, BOLD time series were concatenated at the node level and Pearson correlation was computed for each node pair. The same grand-average FC matrix was computed with the MICA data. With the above-chosen parcellation of the cortex, which rendered 200 nodes representing different brain regions, the average FC matrices of the HCP and MICA datasets were highly correlated (*r* = 0.851, *p**v**a**l* < 10−15).

For the NKI-based analyses instead, we built FC matrices at the single subject level, as we wanted to be able to track individual differences linked to age. Thus, the Pearson correlation was computed for each pair of nodal time series, for each subject. After building the distribution of the mean FC values across subjects, we discarded those subjects whose mean FC exceeded the 95 percentile of the distribution. This left us with 917 covariance matrices relative to 917 subjects of age between 6 and 85 years old.

## Redundant and synergistic information in multivariate systems

In this paper, we quantified higher-order interactions by means of information theory. Specifically, given a multivariate set of signals (e.g., BOLD time series), we used the mathematics provided by information theory to measure how much the information carried by the system is shared among the variable, i.e., redundant information, and how much it banks on each variable’s contribution, i.e., synergistic information{{cite key="CR25" doi="10.1007/s10827-013-0458-4" pmid="23820856" label="25." text="Timme et al., 2014"}}.

As with most measures introduced in information theory, redundancy and synergy capitalize on the basic notion of entropy{{cite key="CR109" doi="10.1002/j.1538-7305.1948.tb01338.x" label="109." text="Shannon, 1948"}}, which quantifies the uncertainty associated with the state of a variable when only its distribution is known. Mathematically, if *X* is a discrete random variable, and *P*(*X* = *x*) is the probability distribution of its states, the entropy is formulated as follows:5\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {H}_{X}=-{\sum}_{x\in X}P(X)\,{\log }_{2}P(X)HX=−∑x∈XP(X)log2P(X)

In the case of a bivariate system, where we have access to two random variables *X*1 and *X*2, entropy is used to compute the Mutual Information (I){{cite key="CR109" doi="10.1002/j.1538-7305.1948.tb01338.x" label="109." text="Shannon, 1948"}}, which captures how much knowing the state of the variable *X*1 reduces the uncertainty associated with the state of *X*2. Mathematically, I is formulated as follows:6\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 I({X}_{1};{X}_{2}) =H({X}_{1})+H({X}_{2})-H({X}_{1},{X}_{2})\\ =H({X}_{1},{X}_{2})-[H({X}_{1}| {X}_{2})+H({X}_{2}| {X}_{1})]I(X1;X2)=H(X1)+H(X2)−H(X1,X2)=H(X1,X2)−[H(X1∣X2)+H(X2∣X1)]

Moving towards multivariate systems then, i.e., systems comprised by more than two variables, we can quantify higher-order dependencies by extending the MI formulation{{cite key="CR110" doi="10.3390/e22020216" pmid="33285991" label="110." text="Finn et al., 2020"}}. There exist multiple generalization of MI. Here, we focus on three of them that will be necessary to quantify redundant and synergistic information in neural data. These are: Total Correlation (TC){{cite key="CR1" doi="10.1073/pnas.91.11.5033" pmid="8197179" label="1." text="Tononi et al., 1994"}},{{cite key="CR34" doi="10.1147/rd.41.0066" label="34." text="Watanabe, 1960"}}, Dual Total Correlation (DTC){{cite key="CR111" doi="10.1016/j.physleta.2011.10.066" label="111." text="Abdallah et al., 2012"}}, and Organizational Information (*Ω*){{cite key="CR24" doi="10.1103/PhysRevE.100.032305" pmid="31640038" label="24." text="Rosas et al., 2019"}}. The TC is derived as in Eq. (7):7\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 TC({{{\bf{X}}}})={\sum }_{i=1}^{N}H({X}_{i})-H({{{\bf{X}}}})TC(X)=∑i=1NH(Xi)−H(X)where **X** = {*X*1, *X*2, …, *X**N*} is a macro-variable comprising a set of *N* random variables and *H*(**X**) is the joint entropy of **X**. *T**C* is low when every variable is independent and high when the joint-state of the whole system has low entropy. In other words, TC increases monotonically as the system **X** transitions from randomness to synchrony. TC can be used as a measure of redundancy: a multivariate system is dominated by redundant interactions when the variables share a large amount of information, hence, the state of a single variable considerably reduces the uncertainty associated with the state of every other variables, i.e., TC is high.

MI can be also generalized via the DTC as follows in Eq. (8):8\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 DTC({{{\bf{X}}}})=H({{{\bf{X}}}})-{\sum }_{i=1}^{N}H({X}_{i}| {{{{\bf{X}}}}}^{-i})DTC(X)=H(X)−∑i=1NH(Xi∣X−i)where *H*(*X**i*∣**X**−*i*) is the residual entropy, that is the uncertainty associated with the state of the variable *X**i* that is not disclosed by the state of any other variable, or subsets of variables, comprised in **X**. With this difference, DTC captures all the entropy that is shared at least between two elements of **X**. Contrarily to TC, DTC is high in systems where *some* information is shared, but is low in both cases where **X** comprises totally random or synchronized variables.

The organizational information is the difference between TC and DTC (Eq. (9)), so that when it is positive (TC(**X**) > DTC(**X**)) redundant information among the variables is predominant, whereas when it is negative (TC(**X**) < DTC(**X**)) the system is characterized by information that is both shared but not redundant.9\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \Omega ({{{\bf{X}}}})=TC({{{\bf{X}}}})-DTC({{{\bf{X}}}})Ω(X)=TC(X)−DTC(X)*Ω* is negative in systems dominated by synergistic interactions and positive in systems dominated by redundant interactions, and we used it as a proxy for synergy in our empirical analyses. For a thorough discussion on how the O-information can be interpreted see also refs. {{cite key="CR112" doi="10.1371/journal.pone.0297128" pmid="38315691" label="112." text="Varley, 2024"}},{{cite key="CR113" label="113." text="113."}}.

## Information theory in Gaussian systems

All the information theoretic measures reported above require the estimation of the entropy H(X), and specifically of P(x), which can be challenging on empirical continuous data, like fMRI BOLD signals. However, for normally distributed (Gaussian) multivariate systems, closed-form estimators exist{{cite key="CR114" label="114." text="114."}} that make the computation of the joint entropy easier. Under the assumption that BOLD data follows a multivariate Gaussian distribution - an assumption supported by numerous studies{{cite key="CR115" doi="10.1038/s41467-020-18037-z" pmid="32843633" label="115." text="Schulz, 2020"}}–{{cite key="CR117" doi="10.1016/j.neuroimage.2021.118518" pmid="34469853" label="117." text="Liégeois et al., 2021"}} - we can exploit those close-form estimators and derive information theoretical measures directly from the covariance matrix.

For a single Gaussian random variable *X* ~ *N*(*μ*, *σ*), the entropy can be computed as:10\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {H}^{N}(X)=\frac{\ln (2\pi e{\sigma }^{2})}{2}HN(X)=ln(2πeσ2)2

For a multivariate Gaussian random variable **X** = {*X*1, *X*2, …, *X**N*}, the joint entropy can be computed as:11\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {H}^{N}({{{\bf{X}}}})=\frac{\ln \left[{(2\pi e\sigma )}^{N}| \Sigma | \right]}{2}HN(X)=ln(2πeσ)N∣Σ∣2where ∣*Σ*∣ denotes the determinant of the covariance matrix of **X**.

Similarly to what has been shown in the previous section, we can generalize these formulations of entropy and derive the MI of a bivariate system comprising the variables *X*1 and *X*2. Then, given the Pearson correlation coefficient between *X*1 and *X*2, here referred to as *ρ*, the MI can be written as:12\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {I}^{N}({X}_{1};{X}_{2})=\frac{-\ln (1-{\rho }^{2})}{2}IN(X1;X2)=−ln(1−ρ2)2

Finally, the estimator for the total correlation of a multivariate Gaussian system has the following formulation:13\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 T{C}^{N}({{{\bf{X}}}})=\frac{-\ln (| \Sigma | )}{2}TCN(X)=−ln(∣Σ∣)2

Then, from these equations, it is straightforward to rewrite in close-form both the dual total correlation and the organizational information. For a more thorough description of how information theoretical measures can be drawn in close-form see also refs. {{cite key="CR20" doi="10.1038/s42003-023-04843-w" pmid="37095282" label="20." text="Varley et al., 2023"}},{{cite key="CR114" label="114." text="114."}}.

## Multiscale modularity maximization on brain networks

Modular structure was inferred on the HCP dataset via modularity maximization{{cite key="CR32" doi="10.1103/PhysRevE.69.026113" pmid="14995526" label="32." text="Newman et al., 2004"}}, which, given an adjacency matrix, returns partitions of the networks into modules that are maximally internally dense with respect to a chance level (or null model). Modularity is commonly indicated with Q and is formulated as follows:14\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 Q(\gamma )={\sum}_{ij}[{W}_{ij}-\gamma {P}_{ij}]\delta ({\sigma }_{i},{\sigma }_{j}).Q(γ)=∑ij[Wij−γPij]δ(σi,σj).where *W**i**j* and *P**i**j* are the weights of the connections between node *i* and node *j* in the adjacency matrix *W* and in the null model *P*, *γ* is a resolution parameter, and *δ*(*σ**i*, *σ**j*) is a factor whose value is 1 when *i* and node *j* belong to the same community and 0 otherwise.

The choice of the null model P is non-trivial. The weight that we expect to find between two nodes strongly depends on the characteristics of the adjacency matrix *W*{{cite key="CR118" doi="10.1016/j.neuroimage.2021.118607" pmid="34607022" label="118." text="Zamani Esfahlani, 2021"}}. For covariance matrices, i.e., full weighted matrices, a reasonable choice is the Potts null model, where *P**i**j* holds the same value for every pair of nodes and is modulated by *γ*. The choice of *γ* then defines the spatial resolution of the partition in terms of size and number of modules, so that low *γ*-values yield to a coarse modular structure, whilst high *γ*-values produce a finer modular structure.

In this paper, we applied a 2-step multiresolution approach, called multiresolution consensus clustering (MRCC){{cite key="CR38" doi="10.1038/s41598-018-21352-7" pmid="29459635" label="38." text="Jeub et al., 2018"}}. In the first step, we linearly sampled 1000 values of *γ* in the range [0, 1] and we ran modularity maximization with each one of these *γ*-values obtaining 1000 differently resolved partitions. At this point, two *γ*-values have been identified, *γ**L* and *γ**H*, which generated partitions with a number of modules between 2 and *N*/4 (with *N* = 200 being the number of nodes). Then, in the second step, we linearly sampled 1000 values of *γ*, but this time in the range [*γ**L*, *γ**H*], running modularity maximization with each of these values. Again, retaining partitions with at least 2 and maximum *N*/4 modules, we obtained 990 partitions (10 *γ*-values/partitions did not survive the limits imposed on clusters number) at different spatial resolutions that we used for our empirical analyses.

Multiscale modularity maximization was also applied to a modified adjacency matrix transformed based on Eq. (12), where the entries represent Mutual Information between pairs of time series instead of Pearson correlation. This complementary analysis was performed to assess the effect of this transformation on conventional community detection algorithms, and the results are reported in Fig. S9.

## Reporting summary

Further information on research design is available in the Nature Portfolio Reporting Summary linked to this article.

## Supplementary information

Supplementary Information
Description of Additional Supplementary Files
Supplementary data
reporting summary
Transparent Peer Review file

## Bibliography

- {{cite key="CR1" doi="10.1073/pnas.91.11.5033" pmid="8197179" label="1." text="Tononi et al., 1994"}} Tononi, Sporns, Edelman (1994). A measure for brain complexity: relating functional segregation and integration in the nervous system Proc. Natl. Acad. Sci. USA
- {{cite key="CR2" doi="10.1016/j.neuron.2016.09.018" pmid="27693256" label="2." text="Shine et al., 2016"}} Shine (2016). The dynamics of functional brain networks: integrated network states during cognitive task performance Neuron
- {{cite key="CR3" doi="10.1016/j.conb.2012.11.015" pmid="23294553" label="3." text="Sporns et al., 2013"}} Sporns (2013). Network attributes for segregation and integration in the human brain Curr. Opin. Neurobiol.
- {{cite key="CR4" doi="10.1038/nrn3214" pmid="22498897" label="4." text="Bullmore et al., 2012"}} Bullmore, Sporns (2012). The economy of brain network organization Nat. Rev. Neurosci.
- {{cite key="CR5" doi="10.1038/s41467-019-12658-9" pmid="31601811" label="5." text="Luppi et al., 2019"}} Luppi (2019). Consciousness-specific dynamic interactions of brain integration and functional diversity Nat. Commun.
- {{cite key="CR6" doi="10.1038/nrn3963" pmid="26081790" label="6." text="Deco et al., 2015"}} Deco, Tononi, Boly et al. (2015). Rethinking segregation and integration: contributions of whole-brain modelling Nat. Rev. Neurosci.
- {{cite key="CR7" doi="10.1073/pnas.2022288118" pmid="34074762" label="7." text="Wang et al., 2021"}} Wang (2021). Segregation, integration, and balance of large-scale resting brain networks configure different cognitive abilities Proc. Natl. Acad. Sci. USA
- {{cite key="CR8" doi="10.1038/s42003-020-01331-3" pmid="33097809" label="8." text="Fukushima et al., 2020"}} Fukushima, Sporns (2020). Structural determinants of dynamic fluctuations between segregation and integration on the human connectome Commun. Biol.
- {{cite key="CR9" doi="10.1038/nn.4502" pmid="28230844" label="9." text="Bassett et al., 2017"}} Bassett, Sporns (2017). Network neuroscience Nat. Neurosci.
- {{cite key="CR10" doi="10.1038/nrn2575" pmid="19190637" label="10." text="Bullmore et al., 2009"}} Bullmore, Sporns (2009). Complex brain networks: graph theoretical analysis of structural and functional systems Nat. Rev. Neurosci.
- {{cite key="CR11" doi="10.1146/annurev-psych-122414-033634" pmid="26393868" label="11." text="Sporns et al., 2016"}} Sporns, Betzel (2016). Modular brain networks Annu. Rev. Psychol.
- {{cite key="CR12" doi="10.1016/j.tics.2017.09.006" pmid="29100737" label="12." text="Wig et al., 2017"}} Wig (2017). Segregated systems of human brain networks Trends Cogn. Sci.
- {{cite key="CR13" doi="10.1162/jocn_a_00810" pmid="25803596" label="13." text="Medaglia et al., 2015"}} Medaglia, Lynall, Bassett (2015). Cognitive network neuroscience J. Cogn. Neurosci.
- {{cite key="CR14" doi="10.1016/j.tics.2013.09.012" pmid="24231140" label="14." text="van et al., 2013"}} van den Heuvel, Sporns (2013). Network hubs in the human brain Trends Cogn. Sci.
- {{cite key="CR15" doi="10.1523/JNEUROSCI.3539-11.2011" pmid="22049421" label="15." text="van et al., 2011"}} van den Heuvel, Sporns (2011). Rich-club organization of the human connectome J. Neurosci.
- {{cite key="CR16" doi="10.1016/j.physrep.2020.05.004" label="16." text="Battiston et al., 2020"}} Battiston (2020). Networks beyond pairwise interactions: structure and dynamics Phys. Rep.
- {{cite key="CR17" doi="10.1038/s41567-022-01548-5" label="17." text="Rosas et al., 2022"}} Rosas (2022). Disentangling high-order mechanisms and high-order behaviours in complex systems Nat. Phys.
- {{cite key="CR18" doi="10.1038/s41567-021-01371-4" label="18." text="Battiston et al., 2021"}} Battiston (2021). The physics of higher-order interactions in complex systems Nat. Phys.
- {{cite key="CR19" doi="10.1073/pnas.2300888120" pmid="37467265" label="19." text="Varley et al., 2023"}} Varley, Pope, Puxeddu et al. (2023). Partial entropy decomposition reveals higher-order information structures in human brain activity Proc. Natl. Acad. Sci. USA
- {{cite key="CR20" doi="10.1038/s42003-023-04843-w" pmid="37095282" label="20." text="Varley et al., 2023"}} Varley, Pope, Faskowitz et al. (2023). Multivariate information theory uncovers synergistic subsystems of the human cerebral cortex Commun. Biol.
- {{cite key="CR21" doi="10.1088/2632-072X/adbaa9" pmid="40843113" label="21." text="Pope et al., 2025"}} Pope, Varley, Puxeddu et al. (2025). Time-varying synergy/redundancy dominance in the human cerebral cortex J. Phys. Complex.
- {{cite key="CR22" doi="10.1016/j.tics.2023.11.005" pmid="38199949" label="22." text="Luppi et al., 2024"}} Luppi, Rosas, Mediano et al. (2024). Information decomposition and the informational architecture of the brain Trends Cogn. Sci.
- {{cite key="CR23" doi="10.1038/s41593-022-01070-0" pmid="35618951" label="23." text="Luppi et al., 2022"}} Luppi (2022). A synergistic core for human brain evolution and cognition Nat. Neurosci.
- {{cite key="CR24" doi="10.1103/PhysRevE.100.032305" pmid="31640038" label="24." text="Rosas et al., 2019"}} Rosas, Mediano, Gastpar et al. (2019). Quantifying high-order interdependencies via multivariate extensions of the mutual information Phys. Rev. E
- {{cite key="CR25" doi="10.1007/s10827-013-0458-4" pmid="23820856" label="25." text="Timme et al., 2014"}} Timme, Alford, Flecker et al. (2014). Synergy, redundancy, and multivariate information measures: an experimentalist’s perspective J. Comput. Neurosci.
- {{cite key="CR26" label="26." text="26."}}  ().
- {{cite key="CR27" doi="10.1016/j.neuroimage.2013.05.041" pmid="23684880" label="27." text="Van et al., 2013"}} Van Essen (2013). The WU-Minn human connectome project: an overview NeuroImage
- {{cite key="CR28" doi="10.1038/s41597-022-01682-y" pmid="36109562" label="28." text="Royer et al., 2022"}} Royer (2022). An open MRI dataset for multiscale neuroscience Sci. Data
- {{cite key="CR29" doi="10.3389/fnins.2012.00152" pmid="23087608" label="29." text="29."}}  ().
- {{cite key="CR30" doi="10.1093/cercor/bhx179" pmid="28981612" label="30." text="Schaefer et al., 2018"}} Schaefer (2018). Local-global parcellation of the human cerebral cortex from intrinsic functional connectivity MRI Cereb. Cortex
- {{cite key="CR31" doi="10.1016/S1053-8119(03)00358-6" pmid="14568479" label="31." text="Chen et al., 2003"}} Chen, Tyler, Baseler (2003). Statistical properties of BOLD magnetic resonance activity in the human brain NeuroImage
- {{cite key="CR32" doi="10.1103/PhysRevE.69.026113" pmid="14995526" label="32." text="Newman et al., 2004"}} Newman, Girvan (2004). Finding and evaluating community structure in networks Phys. Rev. E
- {{cite key="CR33" doi="10.1088/1742-5468/2008/10/P10008" label="33." text="Blondel et al., 2008"}} Blondel, Guillaume, Lambiotte et al. (2008). Fast unfolding of communities in large networks J. Stat. Mech.: Theory Exp.
- {{cite key="CR34" doi="10.1147/rd.41.0066" label="34." text="Watanabe et al., 1960"}} Watanabe (1960). Information theoretical analysis of multivariate correlation IBM J. Res. Dev.
- {{cite key="CR35" doi="10.1109/TIT.1954.1057469" label="35." text="McGill et al., 1954"}} McGill (1954). Multivariate information transmission Trans. IRE Professional Group Inf. Theory
- {{cite key="CR36" doi="10.1103/PhysRevLett.91.238701" pmid="14683220" label="36." text="Schneidman et al., 2003"}} Schneidman, Still, Berry et al. (2003). Network information and connected correlations Phys. Rev. Lett.
- {{cite key="CR37" doi="10.1016/j.jmva.2006.11.013" label="37." text="Meilă et al., 2007"}} Meilă (2007). Comparing clusterings–an information based distance J. Multivar. Anal.
- {{cite key="CR38" doi="10.1038/s41598-018-21352-7" pmid="29459635" label="38." text="Jeub et al., 2018"}} Jeub, Sporns, Fortunato (2018). Multiresolution consensus clustering in networks Sci. Rep.
- {{cite key="CR39" label="39." text="Peixoto et al., 2014"}} Peixoto (2014). Hierarchical block structures and high-resolution model selection in large networks Phys. Rev. X
- {{cite key="CR40" doi="10.1016/j.neuron.2011.09.006" pmid="22099467" label="40." text="Power et al., 2011"}} Power (2011). Functional network organization of the human brain Neuron
- {{cite key="CR41" doi="10.1152/jn.00338.2011" pmid="21653723" label="41." text="Thomas et al., 2011"}} Thomas Yeo (2011). The organization of the human cerebral cortex estimated by intrinsic functional connectivity J. Neurophysiol.
- {{cite key="CR42" doi="10.1152/jn.00895.2010" pmid="21430278" label="42." text="Doucet et al., 2011"}} Doucet (2011). Brain activity at rest: a multiscale hierarchical functional organization J. Neurophysiol.
- {{cite key="CR43" label="43." text="43."}}  ().
- {{cite key="CR44" doi="10.1038/s41593-020-00719-y" pmid="33077948" label="44." text="Faskowitz et al., 2020"}} Faskowitz, Esfahlani, Jo et al. (2020). Edge-centric functional network representations of human cerebral cortex reveal overlapping system-level architecture Nat. Neurosci.
- {{cite key="CR45" doi="10.1162/imag_a_00026" pmid="40799707" label="45." text="Tanner et al., 2023"}} Tanner (2023). Synchronous high-amplitude co-fluctuations of functional brain networks during movie-watching Imaging Neurosci.
- {{cite key="CR46" label="46." text="46."}}  ().
- {{cite key="CR47" doi="10.1038/nature03288" pmid="15729348" label="47." text="Guimer et al., 2005"}} Guimer, Nunes Amaral (2005). Functional cartography of complex metabolic networks Nature
- {{cite key="CR48" doi="10.1038/s41593-025-01907-4" pmid="40181189" label="48." text="48."}}  ().
- {{cite key="CR49" doi="10.1016/j.neuroimage.2014.07.067" pmid="25109530" label="49." text="Betzel et al., 2014"}} Betzel (2014). Changes in structural and functional connectivity among resting-state networks across the human lifespan NeuroImage
- {{cite key="CR50" doi="10.1016/j.tics.2016.10.005" pmid="27865786" label="50." text="Zuo et al., 2017"}} Zuo (2017). Human connectomics across the life span Trends Cogn. Sci.
- {{cite key="CR51" doi="10.1016/j.neuroimage.2020.116974" pmid="32450249" label="51." text="Puxeddu et al., 2020"}} Puxeddu (2020). The modular organization of brain cortical connectivity across the human lifespan NeuroImage
- {{cite key="CR52" doi="10.1073/pnas.1018985108" pmid="21502525" label="52." text="Bassett et al., 2011"}} Bassett (2011). Dynamic reconfiguration of human brain networks during learning Proc. Natl. Acad. Sci. USA
- {{cite key="CR53" doi="10.1038/nrn755" pmid="11994752" label="53." text="Corbetta et al., 2002"}} Corbetta, Shulman (2002). Control of goal-directed and stimulus-driven attention in the brain Nat. Rev. Neurosci.
- {{cite key="CR54" doi="10.1016/j.neuron.2006.04.031" pmid="16731517" label="54." text="Dosenbach et al., 2006"}} Dosenbach (2006). A core system for the implementation of task sets Neuron
- {{cite key="CR55" doi="10.1098/rstb.2014.0172" pmid="25823869" label="55." text="Raichle et al., 2015"}} Raichle (2015). The restless brain: how intrinsic activity organizes brain function Philos. Trans. R. Soc. B Biol. Sci.
- {{cite key="CR56" doi="10.1093/brain/awu132" pmid="25057133" label="56." text="Crossley et al., 2014"}} Crossley (2014). The hubs of the human connectome are generally implicated in the anatomy of brain disorders Brain
- {{cite key="CR57" label="57." text="57."}}  ().
- {{cite key="CR58" doi="10.1523/JNEUROSCI.2965-15.2016" pmid="27903719" label="58." text="Cohen et al., 2016"}} Cohen, D’Esposito (2016). The segregation and integration of distinct brain networks and their relationship to cognition J. Neurosci.
- {{cite key="CR59" doi="10.1371/journal.pcbi.1000736" pmid="20386735" label="59." text="Salathé et al., 2010"}} Salathé, Jones (2010). Dynamics and control of diseases in networks with community structure PLOS Comput. Biol.
- {{cite key="CR60" doi="10.1093/brain/awn262" pmid="18952674" label="60." text="Stam et al., 2009"}} Stam (2009). Graph theoretical analysis of magnetoencephalographic functional connectivity in Alzheimer’s disease Brain
- {{cite key="CR61" doi="10.1007/s00702-008-0132-6" pmid="18982241" label="61." text="Bosboom et al., 2009"}} Bosboom, Stoffers, Wolters et al. (2009). MEG resting state functional connectivity in Parkinson’s disease related dementia J. Neural Transm.
- {{cite key="CR62" doi="10.1523/JNEUROSCI.0333-10.2010" pmid="20631176" label="62." text="Lynall et al., 2010"}} Lynall (2010). Functional connectivity and brain networks in schizophrenia J. Neurosci.
- {{cite key="CR63" doi="10.1073/pnas.1322173111" pmid="25225403" label="63." text="Warren et al., 2014"}} Warren (2014). Network measures predict neuropsychological outcome after brain injury Proc. Natl. Acad. Sci. USA
- {{cite key="CR64" doi="10.1088/1742-5468/2005/02/P02001" pmid="18159217" label="64." text="Guimerà et al., 2005"}} Guimerà, Amaral (2005). Cartography of complex networks: modules and universal roles J. Stat. Mech. Theory Exp.
- {{cite key="CR65" doi="10.1016/j.dcn.2018.12.005" pmid="30579789" label="65." text="Oldham et al., 2019"}} Oldham, Fornito (2019). The development of brain network hubs Dev. Cogn. Neurosci.
- {{cite key="CR66" doi="10.1016/j.neuron.2013.07.035" pmid="23972601" label="66." text="Power et al., 2013"}} Power, Schlaggar, Lessov-Schlaggar et al. (2013). Evidence for hubs in human functional brain networks Neuron
- {{cite key="CR67" doi="10.1038/nn.3470" pmid="23892552" label="67." text="Cole et al., 2013"}} Cole (2013). Multi-task connectivity reveals flexible hubs for adaptive task control Nat. Neurosci.
- {{cite key="CR68" doi="10.1073/pnas.1510619112" pmid="26598686" label="68." text="Bertolero et al., 2015"}} Bertolero, Yeo, D’Esposito (2015). The modular and integrative functional architecture of the human brain Proc. Natl. Acad. Sci. USA
- {{cite key="CR69" doi="10.1371/journal.pcbi.1004858" pmid="27159884" label="69." text="Timme et al., 2016"}} Timme (2016). High-degree neurons feed cortical computations PLOS Comput. Biol.
- {{cite key="CR70" doi="10.1162/netn_a_00069" pmid="30793088" label="70." text="Faber et al., 2019"}} Faber, Timme, Beggs et al. (2019). Computation is concentrated in rich clubs of local cortical networks Netw. Neurosci.
- {{cite key="CR71" doi="10.1088/2632-072X/ad32da" label="71." text="Cajic et al., 2024"}} Cajic (2024). On the information-theoretic formulation of network participation J. Phys. Complex.
- {{cite key="CR72" label="72." text="Santoro et al., 2023"}} Santoro, Battiston, Petri et al. (2023). Higher-order organization of multivariate time series Nat. Phys.
- {{cite key="CR73" doi="10.1073/pnas.1912034117" pmid="31874926" label="73." text="Baum et al., 2020"}} Baum (2020). Development of structure-function coupling in human brain networks during youth Proc. Natl. Acad. Sci. USA
- {{cite key="CR74" doi="10.1523/JNEUROSCI.2406-16.2017" pmid="28174333" label="74." text="Chan et al., 2017"}} Chan, Alhazmi, Park et al. (2017). Resting-state network topology differentiates task signals across the adult life span J. Neurosci.
- {{cite key="CR75" doi="10.1093/cercor/bhu012" pmid="24532319" label="75." text="Geerligs et al., 2015"}} Geerligs, Renken, Saliasi et al. (2015). A brain-wide study of age-related changes in functional connectivity Cereb. Cortex
- {{cite key="CR76" doi="10.1089/brain.2014.0286" pmid="25183440" label="76." text="Song et al., 2014"}} Song (2014). Age-related reorganizational changes in modularity and functional connectivity of human brain networks Brain Connect.
- {{cite key="CR77" doi="10.1016/j.neurobiolaging.2016.05.020" pmid="27459935" label="77." text="Spreng et al., 2016"}} Spreng, Stevens, Viviano et al. (2016). Attenuated anticorrelation between the default and dorsal attention networks with aging: evidence from task and rest Neurobiol. Aging
- {{cite key="CR78" doi="10.1016/j.neurobiolaging.2016.02.020" pmid="27103529" label="78." text="Grady et al., 2016"}} Grady, Sarraf, Saverino et al. (2016). Age differences in the functional interactions among the default, frontoparietal control, and dorsal attention networks Neurobiol. Aging
- {{cite key="CR79" doi="10.1089/brain.2020.0982" pmid="33858199" label="79." text="Gatica et al., 2021"}} Gatica (2021). High-order interdependencies in the aging brain Brain Connecti.
- {{cite key="CR80" doi="10.1371/journal.pcbi.1010431" pmid="36054198" label="80." text="Gatica et al., 2022"}} Gatica (2022). High-order functional redundancy in ageing explained via alterations in the connectome in a whole-brain model PLOS Comput. Biol.
- {{cite key="CR81" doi="10.3390/e20100742" pmid="33265831" label="81." text="Camino-Pontes et al., 2018"}} Camino-Pontes (2018). Interaction information along lifespan of the resting brain dynamics reveals a major redundant role of the default mode network Entropy
- {{cite key="CR82" doi="10.1103/PhysRevE.91.052802" pmid="26066207" label="82." text="Barrett et al., 2015"}} Barrett (2015). Exploration of synergistic and redundant information sharing in static and dynamical Gaussian systems Phys. Rev. E
- {{cite key="CR83" label="83." text="83."}}  ().
- {{cite key="CR84" doi="10.1016/j.neuroimage.2020.116699" pmid="32179104" label="84." text="Colenbier et al., 2020"}} Colenbier (2020). Disambiguating the role of blood flow and global signal with partial information decomposition NeuroImage
- {{cite key="CR85" doi="10.1371/journal.pbio.3000550" pmid="31830028" label="85." text="Sanchez-Gorostiaga et al., 2019"}} Sanchez-Gorostiaga, Bajić, Osborne et al. (2019). High-order interactions distort the functional landscape of microbial consortia PLoS Biol.
- {{cite key="CR86" doi="10.1038/nature23273" pmid="28746307" label="86." text="Grilli et al., 2017"}} Grilli, Barabás, Michalska-Smith et al. (2017). Higher-order interactions stabilize dynamics in competitive network models Nature
- {{cite key="CR87" doi="10.1038/s41467-019-08616-0" pmid="30796206" label="87." text="Scarpino et al., 2019"}} Scarpino, Petri (2019). On the predictability of infectious disease outbreaks Nat. Commun.
- {{cite key="CR88" doi="10.1002/hbm.26087" pmid="36161679" label="88." text="Chang et al., 2023"}} Chang, Wang, Wu et al. (2023). Segregation, integration and balance in resting-state brain functional networks associated with bipolar disorder symptoms Hum. Brain Mapp.
- {{cite key="CR89" doi="10.1016/j.nbd.2022.105918" pmid="36375407" label="89." text="Herzog et al., 2022"}} Herzog (2022). Genuine high-order interactions in brain networks and neurodegeneration Neurobiol. Dis.
- {{cite key="CR90" doi="10.1186/s40708-023-00212-9" pmid="38052917" label="90." text="Koçillari et al., 2023"}} Koçillari (2023). Behavioural relevance of redundant and synergistic stimulus information between functionally connected neurons in mouse auditory cortex Brain Inform.
- {{cite key="CR91" doi="10.1073/pnas.2207677120" pmid="36603032" label="91." text="Varley et al., 2023"}} Varley, Sporns, Schaffelhofer et al. (2023). Information-processing dynamics in neural networks of macaque cerebral cortex reflect cognitive state and behavior Proc. Natl. Acad. Sci. USA
- {{cite key="CR92" doi="10.1126/sciadv.aat7603" pmid="30775433" label="92." text="Demertzi et al., 2019"}} Demertzi (2019). Human consciousness is supported by dynamic complex patterns of brain signal coordination Sci. Adv.
- {{cite key="CR93" doi="10.1007/s00429-017-1539-3" pmid="29090337" label="93." text="Fukushima et al., 2018"}} Fukushima (2018). Structure-function relationships during segregated and integrated network states of human brain functional connectivity Brain Struct. Funct.
- {{cite key="CR94" doi="10.1126/science.1184819" pmid="20466926" label="94." text="Mucha et al., 2010"}} Mucha, Richardson, Macon et al. (2010). Community structure in time-dependent, multiscale, and multiplex networks Science
- {{cite key="CR95" doi="10.1016/j.neuroimage.2019.07.003" pmid="31291606" label="95." text="Betzel et al., 2019"}} Betzel (2019). The community structure of functional brain networks exhibits scale-specific patterns of inter- and intra-subject variability NeuroImage
- {{cite key="CR96" doi="10.1016/j.neuroimage.2022.119673" pmid="36257489" label="96." text="Puxeddu et al., 2022"}} Puxeddu, Faskowitz, Sporns et al. (2022). Multi-modal and multi-subject modular organization of human brain networks NeuroImage
- {{cite key="CR97" doi="10.1038/s41467-022-29770-y" pmid="35440659" label="97." text="Zamani et al., 2022"}} Zamani Esfahlani, Faskowitz, Slack et al. (2022). Local structure-function relationships in human brain networks across the lifespan Nat. Commun.
- {{cite key="CR98" doi="10.1162/NETN.a.515" pmid="41782939" label="98." text="98."}}  ().
- {{cite key="CR99" doi="10.1016/j.neuroimage.2013.04.127" pmid="23668970" label="99." text="Glasser et al., 2013"}} Glasser (2013). The minimal preprocessing pipelines for the Human Connectome Project NeuroImage
- {{cite key="CR100" doi="10.1016/j.neuroimage.2017.12.073" pmid="29278773" label="100." text="Parkes et al., 2018"}} Parkes, Fulcher, Yücel et al. (2018). An evaluation of the efficacy, reliability, and sensitivity of motion correction strategies for resting-state functional MRI NeuroImage
- {{cite key="CR101" doi="10.1016/j.neuroimage.2022.119612" pmid="36070839" label="101." text="Cruces et al., 2022"}} Cruces (2022). Micapipe: a pipeline for multimodal neuroimaging and connectome analysis NeuroImage
- {{cite key="CR102" doi="10.1038/s41592-018-0235-4" pmid="30532080" label="102." text="Esteban et al., 2019"}} Esteban (2019). fMRIPrep: a robust preprocessing pipeline for functional MRI Nat. Methods
- {{cite key="CR103" doi="10.3389/fninf.2011.00013" pmid="21897815" label="103." text="103."}}  ().
- {{cite key="CR104" doi="10.3389/fninf.2014.00014" pmid="24600388" label="104." text="104."}}  ().
- {{cite key="CR105" doi="10.3389/fninf.2017.00017" pmid="28270762" label="105." text="105."}}  ().
- {{cite key="CR106" doi="10.1371/journal.pone.0152472" pmid="27027775" label="106." text="Treiber et al., 2016"}} Treiber (2016). Characterization and correction of geometric distortions in 814 diffusion weighted images PLoS ONE
- {{cite key="CR107" doi="10.1016/j.neuroimage.2009.06.060" pmid="19573611" label="107." text="Greve et al., 2009"}} Greve, Fischl (2009). Accurate and robust brain image alignment using boundary-based registration NeuroImage
- {{cite key="CR108" doi="10.1016/j.neuroimage.2013.08.048" pmid="23994314" label="108." text="Power et al., 2014"}} Power (2014). Methods to detect, characterize, and remove motion artifact in resting state fMRI NeuroImage
- {{cite key="CR109" doi="10.1002/j.1538-7305.1948.tb01338.x" label="109." text="Shannon et al., 1948"}} Shannon (1948). A mathematical theory of communication Bell Syst. Tech. J.
- {{cite key="CR110" doi="10.3390/e22020216" pmid="33285991" label="110." text="Finn et al., 2020"}} Finn, Lizier (2020). Generalised measures of multivariate information content Entropy
- {{cite key="CR111" doi="10.1016/j.physleta.2011.10.066" label="111." text="Abdallah et al., 2012"}} Abdallah, Plumbley (2012). A measure of statistical complexity based on predictive information with application to finite spin systems Phys. Lett. A
- {{cite key="CR112" doi="10.1371/journal.pone.0297128" pmid="38315691" label="112." text="Varley et al., 2024"}} Varley (2024). Generalized decomposition of multivariate information PLOS ONE
- {{cite key="CR113" label="113." text="113."}}  ().
- {{cite key="CR114" label="114." text="114."}}  ().
- {{cite key="CR115" doi="10.1038/s41467-020-18037-z" pmid="32843633" label="115." text="Schulz et al., 2020"}} Schulz (2020). Different scaling of linear models and deep learning in UKBiobank brain images versus machine-learning datasets Nat. Commun.
- {{cite key="CR116" doi="10.1016/j.neuroimage.2010.08.042" pmid="20800096" label="116." text="Hlinka et al., 2011"}} Hlinka, Paluš, Vejmelka et al. (2011). Functional connectivity in resting-state fMRI: Is linear correlation sufficient? NeuroImage
- {{cite key="CR117" doi="10.1016/j.neuroimage.2021.118518" pmid="34469853" label="117." text="Liégeois et al., 2021"}} Liégeois, Yeo, Van De Ville (2021). Interpreting null models of resting-state functional MRI dynamics: not throwing the model out with the hypothesis NeuroImage
- {{cite key="CR118" doi="10.1016/j.neuroimage.2021.118607" pmid="34607022" label="118." text="Zamani et al., 2021"}} Zamani Esfahlani (2021). Modularity maximization as a flexible and generic framework for brain network exploratory analysis NeuroImage
