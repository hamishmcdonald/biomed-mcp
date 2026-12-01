---
title: "MultiVERSE: a multiplex and multiplex-heterogeneous network embedding approach"
year: "2021"
doi: "10.1038/s41598-021-87987-1"
source_format: "xml"
source_path: "levin_archive/papers/2021LOMultiverseAMultiplexAndMultiplexHeterogeneousNetworkEmbeddin.xml"
quality: "ok"
quality_reasons: ""
---

# MultiVERSE: a multiplex and multiplex-heterogeneous network embedding approach

## Abstract

Network embedding approaches are gaining momentum to analyse a large variety of networks. Indeed, these approaches have demonstrated their effectiveness in tasks such as community detection, node classification, and link prediction. However, very few network embedding methods have been specifically designed to handle multiplex networks, i.e. networks composed of different layers sharing the same set of nodes but having different types of edges. Moreover, to our knowledge, existing approaches cannot embed multiple nodes from multiplex-heterogeneous networks, i.e. networks composed of several multiplex networks containing both different types of nodes and edges. In this study, we propose MultiVERSE, an extension of the VERSE framework using Random Walks with Restart on Multiplex (RWR-M) and Multiplex-Heterogeneous (RWR-MH) networks. MultiVERSE is a fast and scalable method to learn node embeddings from multiplex and multiplex-heterogeneous networks. We evaluate MultiVERSE on several biological and social networks and demonstrate its performance. MultiVERSE indeed outperforms most of the other methods in the tasks of link prediction and network reconstruction for multiplex network embedding, and is also efficient in link prediction for multiplex-heterogeneous network embedding. Finally, we apply MultiVERSE to study rare disease-gene associations using link prediction and clustering. MultiVERSE is freely available on github at https://github.com/Lpiol/MultiVERSE.

## Introduction

Networks are powerful representations to describe, visualize, and analyse complex systems in many domains. Recently, machine learning techniques started to be used on networks, but these techniques have been developed for vector data and cannot be directly applied. A major challenge thus pertains to the encoding of high-dimensional graph-based data into a feature vector. Network embedding (also known as graph representation learning) provides a solution to this challenge and allows opening the complete machine learning toolbox for network analysis.

The high efficiency of network embedding approaches has been demonstrated in a wide range of applications such as community detection, node classification, or link prediction. Moreover, network embedding approaches can exploit very large graphs, with millions of nodes{{cite key="CR1" label="1." text="1."}}. Thus, with the explosion of big data, network embeddings have been used to study many different networks, such as social{{cite key="CR2" doi="10.1109/TKDE.2018.2819980" label="2." text="Liao et al., 2018"}}, neuronal{{cite key="CR3" label="3." text="3."}} and molecular networks{{cite key="CR4" doi="10.3389/fgene.2019.00381" pmid="31118945" label="4." text="Nelson, 2019"}}.

So far, network embedding approaches have been mainly applied to monoplex networks (i.e. single networks composed of one type of nodes and edges){{cite key="CR1" label="1." text="1."}},{{cite key="CR5" label="5." text="5."}},{{cite key="CR6" doi="10.1145/2939672.2939754" pmid="27853626" label="6." text="6."}}. Current technological advances however generate a large spectrum of data, which form large heterogeneous datasets. Single monoplex networks are not suited to represent such diversity. Therefore, multi-layer networks, including multiplex{{cite key="CR7" doi="10.1093/comnet/cnu016" label="7." text="Kivelä, 2014"}} and multiplex-heterogeneous{{cite key="CR8" doi="10.1093/bioinformatics/bty637" pmid="30020411" label="8." text="Valdeolivas, 2018"}} networks have been proposed to handle these richer sets of relationships.

Multiplex networks are composed of several layers, each layer being a monoplex network. All the layers share the same set of nodes, but their edges belong to different categories (Fig. 1A). Multiplex representation is pertinent to depict the diversity of interactions between the same nodes. For instance, in a molecular multiplex network, the different layers could represent physical interactions between proteins, their belonging to the same molecular complexes or the correlation of expression of the genes across different tissues. Analogously, in social multiplex networks, a person can belong to different layers describing different types of relationships, such as friendships or common interests.

A heterogeneous network is a multi-layer network in which each layer is a monoplex network with its specific type of nodes and edges (Fig. 1B). The two monoplex networks are connected by bipartite interactions, *i.e.* edges linking the different types of nodes belonging to the two monoplex networks. Such heterogeneous networks have been studied in different research fields. For example, in network medicine, a drug-protein target heterogeneous network has been constructed with a drug-drug similarity monoplex network, a protein-protein interaction monoplex network and bipartite interactions between drugs and their target proteins{{cite key="CR9" doi="10.1038/s41467-016-0009-6" pmid="28924171" label="9." text="Luo, 2017"}}. In social science, citation networks are constructed with author-author and document-document monoplex networks connected by author-documents bipartite interactions, as in{{cite key="CR10" label="10." text="10."}}.

A multiplex-heterogeneous network is a combination of heterogeneous and multiplex networks by connecting several multiplex networks through bipartite interactions (Fig. 1C). The multiplex-heterogeneous structure is expected to provide a richer view on biological{{cite key="CR8" doi="10.1093/bioinformatics/bty637" pmid="30020411" label="8." text="Valdeolivas, 2018"}}, social{{cite key="CR11" label="11." text="11."}} or other real-world systems describing complex relations among different components.Figure 1Illustrations of the different types of networks. (**A**) A multiplex network. The different layers share the same set of nodes but different types of edges. (**B**) A heterogeneous network. The two networks are composed of different types of nodes and edges, connected by bipartite interactions (black dashed lines). (**C**) A multiplex-heterogeneous network composed of two multiplex networks. The multiplex networks are connected by bipartite interactions (dashed lines). For the sake of simplicity, the figure does not represent all the possible bipartite interactions (each layer of a given multiplex is in reality linked with every layer of the other multiplex).

Recently, different studies proposed embedding approaches for multiplex networks{{cite key="CR11" label="11." text="11."}}–{{cite key="CR14" label="14." text="14."}} and heterogeneous networks{{cite key="CR15" label="15." text="15."}},{{cite key="CR16" doi="10.1109/TKDE.2018.2833443" label="16." text="Shi et al., 2018"}}. A recent method uses multiplex-heterogeneous information to embed one category of nodes{{cite key="CR17" label="17." text="17."}}. However, to our knowledge, no embedding methods are specifically dedicated to the embedding of nodes of different types from multiplex-heterogeneous networks. In this paper, we present MultiVERSE, a fast, scalable and versatile embedding approach to learn node embeddings on multiplex and multiplex-heterogeneous networks. MultiVERSE is based on the VERSE framework{{cite key="CR18" label="18." text="18."}}, and coupled with Random Walks with Restart on Multiplex (RWR-M) and on Multiplex-heterogeneous (RWR-MH) networks{{cite key="CR8" doi="10.1093/bioinformatics/bty637" pmid="30020411" label="8." text="Valdeolivas, 2018"}}. Our contributions are the following:We propose an evaluation protocol in order to evaluate multiplex network embedding. It is based on 7 datasets in 4 disciplines (biological, neuronal, co-authorship and social networks), 6 embedding methods (and 4 additional link prediction heuristics), and two tasks: link prediction and a new protocol approach based on network reconstruction.We demonstrate the higher performance of MultiVERSE over state-of-the-art network embedding methods in the tasks of link prediction and network reconstruction for multiplex network embedding.We propose, to our knowledge, the first multiplex-heterogeneous network embedding method (with an embedding of the different types of nodes).We propose a method to evaluate multiplex-heterogeneous network embedding on link prediction. We demonstrate the effectiveness of MultiVERSE on this task on two biological multiplex-heterogeneous networks.We present a biological application of MultiVERSE for the study of gene-disease associations using link prediction and clustering.

## Related work in network embedding

Network embedding relies on two key components: a similarity measure between pairs of nodes in the original network and a learning algorithm. Given a network and a similarity measure, the aim of network embedding is to learn vector representations of the nodes in a lower dimension space, while preserving as much as possible the similarity. In the next sections we will present the state-of-the-art of monoplex, multiplex and multiplex-heterogeneous network embedding.

## Monoplex network embedding

Many network embedding methods have been recently developed to study a large variety of networks, from biological to social ones. The classical method deepwalk{{cite key="CR5" label="5." text="5."}} inspired a series of methods such as node2vec{{cite key="CR6" doi="10.1145/2939672.2939754" pmid="27853626" label="6." text="6."}} and LINE (for Large-scale Information Network Embedding){{cite key="CR19" label="19." text="19."}}. Deepwalk uses truncated random walks to compute the node similarity in the network. Then, a combination of the skip-gram learning algorithm{{cite key="CR20" label="20." text="20."}} and hierarchical softmax{{cite key="CR21" label="21." text="21."}} is used to learn the graph representations. Skip-gram is a model based on natural language processing. It intends to maximize the probability of co-occurrence of nodes within a walk, focusing on a window, i.e. a section of the path around the node. Node2vec{{cite key="CR6" doi="10.1145/2939672.2939754" pmid="27853626" label="6." text="6."}} upgrades deepwalk by introducing negative sampling during the learning phase{{cite key="CR22" label="22." text="22."}}. Moreover, node2vec allows biasing the random walks towards depth or breadth-first random walks, in order to tune the exploration of the search space. LINE{{cite key="CR19" label="19." text="19."}} follows a different approach to optimize the embedding: it computes the node similarity using an adjacency-based proximity measure in association with negative sampling. Other embedding methods are based on matrix-factorization, such as GraRep{{cite key="CR23" label="23." text="23."}} or HOPE{{cite key="CR24" label="24." text="24."}}. It has been shown that random-walk based methods for network embedding can be expressed in terms of matrix-factorization{{cite key="CR25" label="25." text="25."}}. Another class of methods are based on neural networks such as GraphSAGE{{cite key="CR26" label="26." text="26."}}, graph convolutional networks (GCN){{cite key="CR27" label="27." text="27."}} or graph auto-encoders (GAE/VGAE){{cite key="CR28" label="28." text="28."}}.

These embedding methods have been applied to link prediction or node labelling tasks. Their performance rely upon multiple criteria such as the size of the network, its density, the embedding dimension or the evaluation metrics{{cite key="CR29" label="29." text="29."}}. Overall, they have been designed to handle monoplex networks. However, we now have access to a richer representation of complex systems as multiplex networks, and some recent methods have explored the embedding of such multiplex networks.

## Multiplex network embedding

The most straightforward approach to deal with multiplex networks is to merge the different layers into a monoplex network{{cite key="CR30" doi="10.1016/j.physrep.2014.07.001" pmid="32834429" label="30." text="Boccaletti, 2014"}}. However, this merging creates a new network with its own topology, and loses the topological features of the individual layers. This new topology is logically biased towards the initial topology of the denser layers{{cite key="CR31" doi="10.1038/nphys3865" label="31." text="De Domenico et al., 2016"}}. Different network embedding methods have been introduced in order to avoid merging multiplex network layers and take advantage of the multiplex structure{{cite key="CR11" label="11." text="11."}}–{{cite key="CR14" label="14." text="14."}}. Overall, these approaches are based on truncated random walks to compute the similarity in the multiplex network. Ohmnet{{cite key="CR13" doi="10.1093/bioinformatics/btx252" pmid="28881986" label="13." text="Zitnik et al., 2017"}} relies on node2vec{{cite key="CR6" doi="10.1145/2939672.2939754" pmid="27853626" label="6." text="6."}} and requires the definition of a hierarchy of layers to model dependencies between them. But usually, this layer hierarchy information is not known or easy to establish, particularly for multiplex networks such as social or molecular networks. The Scalable Multiplex Network Embedding (MNE) method{{cite key="CR12" label="12." text="Zhang et al., 2018"}} is also based on node2vec{{cite key="CR6" doi="10.1145/2939672.2939754" pmid="27853626" label="6." text="6."}}. For each network node, it extracts one high-dimensional common embedding shared across all the layers of the multiplex network. In addition, MNE computes a lower-dimensional embedding for every node in each layer of the multiplex network. Multi-node2vec{{cite key="CR14" label="14." text="14."}} is another method based on node2vec that constructs the multiplex embedding with the random walks jumping from one layer to another. Multi-Net{{cite key="CR11" label="11." text="11."}} also proposes a random walks procedure in the multiplex network, inspired from{{cite key="CR32" doi="10.1038/s41598-016-0001-8" pmid="27892508" label="32." text="Guo et al., 2016"}}. Similarly to multi-node2vec, the random walks can jump from one layer to another. Multi-Net learns the embeddings using stochastic gradient descent. The performances of Ohmnet{{cite key="CR13" doi="10.1093/bioinformatics/btx252" pmid="28881986" label="13." text="Zitnik et al., 2017"}}, Multi-net{{cite key="CR11" label="11." text="11."}} and MNE{{cite key="CR12" label="12." text="Zhang et al., 2018"}} have been compared in the context of network reconstruction{{cite key="CR11" label="11." text="11."}}. In this task, the aim is to reconstruct one layer of the multiplex network from the embeddings of the other layers. The results show better performances for Multi-net on a set of social and biological multiplex networks{{cite key="CR11" label="11." text="11."}}.

## Multiplex-heterogeneous network embedding

Some methods can perform the embedding of heterogeneous networks{{cite key="CR15" label="15." text="15."}},{{cite key="CR16" doi="10.1109/TKDE.2018.2833443" label="16." text="Shi et al., 2018"}}. A famous approach is metapath2vec{{cite key="CR15" label="15." text="15."}}. It extends skip-gram to learn node embeddings for heterogeneous networks using meta-paths, which are predefined composite relations between different types of nodes. For instance, in the context of a drug-protein target heterogeneous network, the meta-path drug-protein target-drug in the network could bias the random walks to extract the information related to drug combinations.

Nevertheless, to our knowledge, no approach is specifically dedicated to the embedding of different types of nodes from multiplex-heterogeneous networks. In the next section, we present formally MultiVERSE, a new method for multiplex and multiplex-heterogeneous network embedding relying on VERSE{{cite key="CR18" label="18." text="18."}} and coupled with Random Walks with Restart extended to Multiplex (RWR-M) and Multiplex-Heterogeneous graphs (RWR-MH){{cite key="CR8" doi="10.1093/bioinformatics/bty637" pmid="30020411" label="8." text="Valdeolivas, 2018"}}.

## MultiVERSE

In this section, we present the key components of MultiVERSE: the VERSE general framework, the learning objective, and our particular implementation with Random Walk with Restart for Multiplex networks (RWR-M) and Random Walk with Restart for Multiplex-Heterogeneous networks (RWR-MH) (Fig. 2). We finally describe the MultiVERSE algorithm.Figure 2Overview of the MultiVERSE pipeline. Starting from a multiplex-heterogeneous network, we represent its structure through an adjacency matrix (size \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 |V| \times |V||V|×|V|); we then compute a similarity matrix using Random Walk with Restart algorithm, and apply an optimized version of the VERSE algorithm to compute the embeddings. The resulting matrix of embeddings will be used for the applications.

## VERSE: a general framework for network embedding

The aim of VERSE network embedding is to learn a low-dimensional nonlinear representation \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 w_iwi of the nodes \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 v_ivi to a *d*-dimensional continuous vector, where \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 d < nd<n, using Kullback-Leibler optimization{{cite key="CR18" label="18." text="18."}}. We denote *d* the dimension of the embedding space, and *n* the dimension of the adjacency matrix. VERSE was originally developed for the embedding of monoplex networks{{cite key="CR18" label="18." text="18."}}. The VERSE framework is nevertheless general and versatile enough to be expanded to multiplex and multiplex-heterogeneous networks.

## Similarity distributions

Consider an undirected graph \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 G=(V, E)G=(V,E) with \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 V=\{v_i, i=1, \dots ,n\}V={vi,i=1,⋯,n} the set of nodes (\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 |V| = n|V|=n), and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 E \subseteq V \times VE⊆V×V the set of edges, and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 sim_G\,:\,V \times V \rightarrow \mathbb {R}simG:V×V→R a given similarity measure on *G* such that1\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \begin{aligned} \forall v \in V, \ \sum _{u\in V} sim_{G} (v, u) = 1\,. \end{aligned}∀v∈V,∑u∈VsimG(v,u)=1.Hence, the similarity for any node *v* is expressed as a probability distribution \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 sim_G(v,.)simG(v,.).

We note \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 w_iwi the vector representation of node *i* in the embedding space (*W* is a \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 (n \times d)(n×d)-matrix). The (non-normalized) similarity between two nodes embeddings \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 w_uwu and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 w_vwv is defined as the dot product \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 w_u \cdot w_v^Twu·wvT. Using the softmax function, we obtain the normalized similarity distribution in the embedding or vector space:2\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \begin{aligned} sim_{Emb}(v, .) = \frac{exp(w_v \cdot w^T)}{\sum _{i=1}^n exp (w_v \cdot w_i)}\,. \end{aligned}simEmb(v,.)=exp(wv·wT)∑i=1nexp(wv·wi).Finally, the output of any network embedding method is a matrix of embeddings *W* such as, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \forall v \in V∀v∈V, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 sim_{Emb}(v, .) \approx sim_G(v, .)simEmb(v,.)≈simG(v,.). This requires a learning phase, which is described in the next section.

## Learning objective

This step updates the embeddings at each iteration in order to project \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 sim_GsimG into the embedding space leading to the preservation of the topological structure of the graph. In the framework of VERSE, as \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 sim_{Emb}simEmb and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 sim_GsimG are both probability distributions, this optimization phase aims to minimize the Kullback-Leibler divergence (KL-divergence) between these two similarities:3\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \begin{aligned} \sum _{v \in V_M} KL(sim_G(v, .)~\Vert ~ sim_{Emb}(v,.)) \end{aligned}∑v∈VMKL(simG(v,.)‖simEmb(v,.))We can keep only the parts related to \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 sim_{Emb}simEmb as it is the target to optimize and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 sim_GsimG is constant. This leads to the following objective function:4\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \begin{aligned} \mathcal {L} = - \sum _{v \in V_M} sim_G(v, .)~log(sim_{Emb}(v,.)) \end{aligned}L=-∑v∈VMsimG(v,.)log(simEmb(v,.))\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 sim_{Emb}simEmb is defined as a softmax function and needs to be normalized over all the nodes of the graph at each iteration, which is computationally heavy. Therefore, following the VERSE algorithm{{cite key="CR18" label="18." text="18."}}, we used Noise Contrastive Estimation (NCE) to compute this objective function{{cite key="CR33" label="33." text="33."}},{{cite key="CR34" label="34." text="34."}}. NCE trains a binary classifier to distinguish node samples coming from the distribution of similarity in the graph \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 sim_GsimG and those generated by a noise distribution *Q*. We define *D* as the random variable representing the classes, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 D=0D=0 for a node if it has been drawn from the noise distribution *Q* or \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 D=1D=1 if it has been drawn from the empirical distribution and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \mathbb {E}E is the expected value. With *u* a node drawn from \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \mathcal {P}P and *v* drawn from \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 sim_G (u, .)simG(u,.), with NCE we draw \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 s < ns<n negative samples \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 v_{neg}vneg from *Q*(*u*).

In this framework, the objective function becomes the negative log-likelihood that we want to minimize via logistic regression:5\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \begin{aligned} \begin{aligned} \mathcal {L}_{NCE}&= \sum _{\begin{array}{c} u \sim \mathcal {P} \\ v \sim sim_G(u,.) \end{array}} \left[ log P_W (D=1 ~|~ sim_{Emb}(u,v))\right. \\&\left. +\,s.\mathbb {E}_{v_{neg} \sim Q(u)} log P_W(D=0 ~|~ sim_{Emb}(u, \widetilde{v})) \right] \end{aligned} \end{aligned}LNCE=∑u∼Pv∼simG(u,.)logPW(D=1|simEmb(u,v))+s.Evneg∼Q(u)logPW(D=0|simEmb(u,v~))where \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 P_WPW is computed as the sigmoid (\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \sigma (x) = (1 + e^{-x})^{-1}σ(x)=(1+e-x)-1) of the dot product of the embeddings \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 w_uwu and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 w_vwv, and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 sim_{Emb}(u,.)simEmb(u,.) is computed without normalization. It has been proven that the derivative of NCE converges to gradient of cross-entropy when *s* increases, but in practice small values work well{{cite key="CR34" label="34." text="34."}}. Therefore, we are minimizing the KL-divergence from \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 sim_GsimG.

Overall, VERSE is a general framework for network embedding with the only constraint that \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 sim_GsimG must be defined as a probability distribution. In this work, we computed \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 sim_GsimG using Random Walks with Restart on Multiplex (RWR-M) and Random Walks with Restart on Multiplex-Heterogeneous (RWR-MH) networks{{cite key="CR8" doi="10.1093/bioinformatics/bty637" pmid="30020411" label="8." text="Valdeolivas, 2018"}}. We describe this particular implementation in the next section.

## Random walk with restart on multiplex and multiplex-heterogeneous networks

## Random walk (RW) and random walk with restart (RWR)

Let us consider a finite graph, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 G = (V,E)G=(V,E), with adjacency matrix *A*. In a classical RW, an imaginary particle starts from a given initial node, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 v_{0}v0. Then, the particle moves to a randomly selected neighbour of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 v_{0}v0 with a probability defined by its degree. We can define \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 p_{t}(v)pt(v) as the probability for the random walk to be at node *v* at time *t*. Therefore, the evolution of the probability distribution, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \mathbf{p} _{t}=(p_{t}(v))_{v \in V}pt=(pt(v))v∈V, can be described as follows:6\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \begin{aligned} \mathbf{p} ^{T}_{t+1}=M\mathbf{p} ^{T}_{t}\, \end{aligned}pt+1T=MptTwhere *M* denotes a transition matrix that is the column normalization of *A*. The stationary distribution of Eq. (6) represents the probability for the particle to be located at a specific node when times tends to infinity{{cite key="CR35" label="35." text="35."}}.

Random Walk with Restart (RWR) additionally allows the particle to jump back to the initial node(s), known as seed(s), with a probability \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 r \in (0,1)r∈(0,1) at each step. In this case, the stationary distribution can be interpreted as a measure of the proximity between the seed(s) and all the other nodes in the graph. We can formally define RWR by including the restart probability in Eq. (6):7\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \begin{aligned} \mathbf{p} ^{T}_{t+1}=(1-r)M\mathbf{p} ^{T}_{t} + r\mathbf{p} ^{T}_{0} \end{aligned}pt+1T=(1-r)MptT+rp0TThe vector \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \mathbf{p} _{0}p0 is the initial probability distribution. Therefore, in \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \mathbf{p} _{0}p0, only the seed(s) have values different from zero. Equation (7) can be solved in a iterative way{{cite key="CR8" doi="10.1093/bioinformatics/bty637" pmid="30020411" label="8." text="Valdeolivas, 2018"}}.

In our previous work, we expanded the Random Walk with Restart algorithm to Multiplex (RWR-M) and Multiplex-Heterogeneous networks (RWR-MH){{cite key="CR8" doi="10.1093/bioinformatics/bty637" pmid="30020411" label="8." text="Valdeolivas, 2018"}}. Below, we show how the output of RWR-M and RWR-MH can easily be adapted to produce \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 sim_GsimG, the required input for the VERSE framework.

## Random walk with restart on multiplex networks (RWR-M)

We define a multiplex graph as a set of *L* undirected graphs, termed layers, which share the same set of *n* nodes{{cite key="CR7" doi="10.1093/comnet/cnu016" label="7." text="Kivelä, 2014"}},{{cite key="CR36" doi="10.1073/pnas.1318469111" pmid="24912174" label="36." text="De Domenico et al., 2014"}}. The different layers, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \alpha =1, \dots ,Lα=1,⋯,L, are defined by their respective \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 n \times nn×n adjacency matrices, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 A^{[\alpha ]}=({A^{[\alpha ]}(i,j)})_{i,j=1,\dots ,n}A[α]=(A[α](i,j))i,j=1,⋯,n. \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 A^{[\alpha ]}(i,j) =1A[α](i,j)=1 if node i and node j are connected on layer \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \alphaα, and 0 otherwise{{cite key="CR37" doi="10.1103/PhysRevE.89.032804" pmid="24730896" label="37." text="Battiston et al., 2014"}}. We do not take into account potential self-interactions and therefore set \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {A^{[\alpha ]}(i,i)} = 0 \ \forall \ i=1,\dots ,nA[α](i,i)=0∀i=1,⋯,n. In addition, we consider that \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 v_i^{\alpha }viα represents the node *i* in layer \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \alphaα.

Thus, we can represent a multiplex graph by its adjacency matrix:8\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \begin{aligned} \mathbf{A} = {A^{[1]}, \dots ,A^{[L]}}\, \end{aligned}A=A[1],⋯,A[L]and define it as \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 G_{M}=(V_{M},E_{M})GM=(VM,EM), where:\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \begin{aligned} V_{M}= & {} \left\{ v_{i}^{\alpha }, \ i=1,\dots ,n , \ \alpha =1,\dots ,L \right\} \,, \\ E_{M}= & {} \left\{ (v_{i}^{\alpha },v_{j}^{\alpha }), \ i,j=1,\dots ,n , \ \alpha =1,\dots ,L, \ {A^{[\alpha ]}(i,j)} \ne 0 \right\} \bigcup \\&\left\{ (v_{i}^{\alpha },v_{i}^{\beta }), \ i=1,\dots ,n, \ \alpha \ne \beta \right\} \, . \end{aligned}VM=viα,i=1,⋯,n,α=1,⋯,L,EM=(viα,vjα),i,j=1,⋯,n,α=1,⋯,L,A[α](i,j)≠0⋃(viα,viβ),i=1,⋯,n,α≠β.RWR-M should ideally explore in parallel all the layers of a multiplex graph to capture as much topological information as possible. Therefore, a particle located in a given node, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 v_{i}^{\alpha }viα, may be able to either walk to any of its neighbours within the layer \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \alphaα or to jump to its counterpart node in another layer, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 v_{i}^{\beta }viβ with \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \beta \ne \alphaβ≠α{{cite key="CR38" label="38." text="38."}}. Additionally, the particle can restart in the seed node(s) on any layer of the multiplex graph. In order to match these requirements, we previously defined a multiplex transition matrix and expanded the restart probability vector, allowing us to apply Eq. (6) on multiplex graphs{{cite key="CR8" doi="10.1093/bioinformatics/bty637" pmid="30020411" label="8." text="Valdeolivas, 2018"}}.

In this study, we independently run the RWR-M algorithm *n* times, using each time a different node as seed. As a result, we obtain a \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 n \times nn×n matrix in which each column describes the probability of finding the particle in every network node when the steady state is reached. We use this probability distribution as a measure of similarity between a given node and all the other nodes of the multiplex graph. Hence, we have \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \sum _{u\in V_{M}} sim_{G} (v, u) = 1 \; \forall \, v \in V_{M}∑u∈VMsimG(v,u)=1∀v∈VM, therefore fulfilling the requirements of the VERSE input. We set the RWR-M parameters to the same values used in our original study (\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 r = 0.7r=0.7, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \varvec{\tau } = (1/L,1/L,\dots ,1/L)τ=(1/L,1/L,⋯,1/L), \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \delta = 0.5δ=0.5){{cite key="CR8" doi="10.1093/bioinformatics/bty637" pmid="30020411" label="8." text="Valdeolivas, 2018"}}.

## Random walk with restart on multiplex-heterogeneous networks (RWR-MH)

A heterogeneous graph is composed of two graphs with different types of nodes and edges. In addition, it also contains a bipartite graph in order to link the nodes of different type (bipartite edges){{cite key="CR39" doi="10.1016/j.eswa.2012.08.004" label="39." text="Lee et al., 2013"}}. In our previous study{{cite key="CR8" doi="10.1093/bioinformatics/bty637" pmid="30020411" label="8." text="Valdeolivas, 2018"}}, we described how to extend the RWR to a graph which is both multiplex and heterogeneous. However, this study considered only one multiplex graph in the multiplex-heterogeneous graph. For the present work, we additionally expanded RWR-MH to a complete multiplex-heterogeneous graph, i.e. both components of the heterogeneous graph can be multiplex (Fig. 1C), based on the work of{{cite key="CR40" label="40." text="40."}}. Let us consider a *L*-layers multiplex graph, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 G_{M}=(V_{M},E_{M})GM=(VM,EM), with \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 n \times Ln×L nodes, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 V_{M} = \left\{ v_{i}^{\alpha }, \ i=1,\dots ,n , \ \alpha =1,\dots ,L \right\}VM=viα,i=1,⋯,n,α=1,⋯,L. We also define a second *L*-layers multiplex graph, with \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 m \times Lm×L nodes, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 U_{M} = \left\{ u_{j}^{\alpha }, \ j=1,\dots ,m , \ \alpha =1,\dots ,L \right\}UM=ujα,j=1,⋯,m,α=1,⋯,L. We additionally need a bipartite graph \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 G_{B}=(V_{M} \cup U_{M}, E_{B})GB=(VM∪UM,EB) with \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 E_{B} \subseteq V_{M} \times U_{M}EB⊆VM×UM. The edges of the bipartite graph only connect pairs of nodes from the different sets of nodes, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 V_{M}VM and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 U_{M}UM. It is to note that the bipartite edges should link nodes with every layer of the multiplex graphs. We therefore need *L* identical bipartite graphs, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 G_{B}^{[\alpha ]}= (V_{M} \cup U_{M}, E^{[\alpha ]}_{B})GB[α]=(VM∪UM,EB[α]) to define the multiplex-heterogeneous graph. We can then describe a multiplex-heterogeneous graph, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 G_{MH}=(V_{MH}, E_{MH})GMH=(VMH,EMH), as:\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \begin{aligned} V_{MH}= & {} \left\{ V_{M} \cup U_{M} \right\} \\ E_{MH}= & {} \left\{ \cup _{\alpha =1,\dots ,L}E^{[\alpha ]}_{B} \cup E_{V_{M}} \cup E_{U_{M}} \right\} \end{aligned}VMH=VM∪UMEMH=∪α=1,⋯,LEB[α]∪EVM∪EUMIn the RWR-MH algorithm, the particle should be allowed to move in any of the multiplex graphs as described in the RWR-M section. In addition, it may be able to jump from a node in one multiplex graph to the other multiplex graph following a bipartite edge. We also have to bear in mind that the particle could now restart in different types of node(s), i.e. we can have seed(s) of different category (see Fig. 1C). We accordingly defined a multiplex-heterogeneous transition matrix and expanded the restart probability vector. This gave us the opportunity to extent and apply Eq. (6) on multiplex-heterogeneous graphs{{cite key="CR8" doi="10.1093/bioinformatics/bty637" pmid="30020411" label="8." text="Valdeolivas, 2018"}},{{cite key="CR40" label="40." text="40."}}.

In the context of MultiVERSE, we independently run the RWR-MH algorithm \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 n+mn+m times. In each execution, we select a different seed node until all the nodes from both multiplex graphs have been used as individual seeds. As a result, we can define a node-to-node similarity matrix matching VERSE input criteria, i.e \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \sum _{u\in V_{MH}} sim_{G} (v, u) = 1 \; \forall \, v \in V_{EM}∑u∈VMHsimG(v,u)=1∀v∈VEM. We set the RWR-MH parameters to the same values used in the original study (\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 r = 0.7r=0.7, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \varvec{\tau } = (1/L,1/L,\dots ,1/L)τ=(1/L,1/L,⋯,1/L), \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \delta = 0.5δ=0.5, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \lambda =0.5λ=0.5, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \eta =0.5η=0.5){{cite key="CR8" doi="10.1093/bioinformatics/bty637" pmid="30020411" label="8." text="Valdeolivas, 2018"}}.

## MultiVERSE algorithm

Algorithm 1 presents the pseudo-code of MultiVERSE based on RWR on multiplex and multiplex-heterogeneous networks{{cite key="CR8" doi="10.1093/bioinformatics/bty637" pmid="30020411" label="8." text="Valdeolivas, 2018"}} and Kullback-Leibler optimization from the VERSE algorithm{{cite key="CR18" label="18." text="18."}}.

Our implementation of VERSE with NCE is slightly different from the original. We perform first the RWR-M or RWR-MH for all the nodes of the network in order to obtain the similarity distribution \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 sim_{G_M}simGM. The output of this step is the probability matrix \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \overline{\mathbf{p }}p¯, where \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \overline{\mathbf{p }}_up¯u is the probability vector representing the similarities between *u* and all the other nodes. The matrix of the embedded representation of the nodes, *W*, is randomly initialized. For each iteration, from one node *u* sampled randomly from a uniform distribution \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \mathcal {U}U, we truncate the probability vector \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \overline{\mathbf{p }}_up¯u. We keep the \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 N_{max}Nmax highest probabilities because the shape of the distribution of probabilities falls very fast to very low probabilities. Doing so, we can speed up the calculation and reduce memory constraints by filtering out the lowest probabilities and by reducing the size of the similarity matrix. We normalize this resulting probability vector \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \dot{\mathbf{p }}_up˙u, and sample one node *v* according to its probability in \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \overline{\mathbf{p }}_up¯u. We set empirically the parameter \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 N_{max} = 300Nmax=300 for networks with more than 5000 nodes. For smaller networks, we set this parameter to \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 10\%-20\%10%-20% of the number of nodes of the network, depending on the shape of the distribution. These choices of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 N_{max}Nmax have been done for memory and quality of embeddings reasons. Indeed, these values are sufficient to obtain high quality embeddings, and avoid storing and manipulating the whole output of RWR-M(H), which is a \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 n \times nn×n matrix. We store with this truncated sampling strategy a \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 n \times N_maxn×Nmax matrix. These two steps (lines 6 and 7) were not in the original VERSE. We parallelized the repeat loop (line 4) and added a parallelized for loop after line 5 in order to run the code from line 6 to 12 in parallel *P* times. In our simulations, we set \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 P=100P=100.

Then, we update \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 W_uWu and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 W_vWv according to algorithm 2 by reducing their distances in the embedding space. We added the bias for NCE: \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 bias_{pos}=log(N)biaspos=log(N) and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 bias_{neg}=log(N/s)biasneg=log(N/s).

Then, *s* negative nodes are sampled from \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \mathcal {Q}(u)Q(u) and we update the corresponding embeddings by increasing their distances in the embedding space. The parameter s has been set to s=10 for networks with a number of nodes superior to 5000 and to \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 s = 3s=3 as in the VERSE original algorithm for smaller networks. The precision of the NCE depends on the parameter *s*, and small values work well in practice{{cite key="CR34" label="34." text="34."}}. The update can also be seen as the training part with *lr* as the learning rate of the binary classifier of the NCE estimation as described in Eq. (5). The whole process is repeated until the maximum steps are reached.

Regarding computational time, it depends mainly on the available number of cores and number of nodes ((as RWR has a time complexity of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \mathcal {O}(n^2)O(n2))=. On a i7-6820HQ CPU @2.70GHz with 8 cores and 48 Gb of RAM, the whole computation of MultiVERSE for the molecular multiplex network (see next section) with \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 d=128d=128 and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 s=10s=10 takes 45 minutes.

MultiVERSE is freely available on github at https://github.com/Lpiol/MultiVERSE.

## Evaluation protocol

We propose a benchmark to compare the performance of MultiVERSE and other embedding methods for multiplex and multiplex-heterogeneous networks. The performances are evaluated through link prediction for both multiplex and multiplex-heterogeneous networks, and with network reconstruction for multiplex networks.

## Evaluation of multiplex network embedding

In the next sections, we describe the datasets, the evaluation tasks and the methods used for evaluations.

## Multiplex network datasets

We used 7 multiplex networks (2 molecular, 1 disease, 1 neuronal, 1 co-authorship and 2 social networks) to evaluate the different approaches of multiplex network embedding. The networks CKM, LAZEGA, C.ELE, ARXIV, and HOMO have been extracted from the CoMuNe lab database https://comunelab.fbk.eu/data.php. We constructed the other two networks, DIS and MOL. A description of each of these multiplex networks follows. The number of nodes and edges of the different layers are detailed in Table 1.*CKM physician innovation (CKM)* is a multiplex network describing how physicians in four towns in Illinois used the new drug tetracycline{{cite key="CR41" doi="10.2307/2785979" label="41." text="Coleman et al., 1957"}}. It is composed of 3 layers corresponding to three questions asked to the physicians: i) to whom do you usually turn when you need information or advice about questions of therapy? ii) who are the three or four physicians with whom you most often find yourself discussing cases or therapy in the course of an ordinary week – last week for instance? iii) would you tell me the first names of your three friends whom you see most often socially?*Lazega network (LAZEGA)* is a multiplex social network composed of 3 layers based on co-working, friendship and advice between partners and associates of a corporate law partnership{{cite key="CR42" label="42." text="42."}}.*Caenorabidis Elegans connectome (C.ELE)* is a neuronal multiplex network composed of 3 layers corresponding to different synaptic junctions{{cite key="CR43" doi="10.1073/pnas.0506806103" pmid="16537428" label="43." text="Chen et al., 2006"}},{{cite key="CR44" doi="10.1093/comnet/cnu038" label="44." text="De Domenico et al., 2015"}}: electrical, chemical poladic and chemical monadic.*ArXiv network (ARXIV)* is composed of 8 layers corresponding to different ArXiv categories. The dataset has been restricted to papers with ’networks’ in the title or abstract, up to May 2014{{cite key="CR45" label="45." text="De Domenico et al., 2015"}}. The original data from the CoMuNe Lab database is divided in 13 layers. We extracted the 8 layers (1-2-3-5-6-8-11-12) containing more than 1000 edges.*Homo sapiens network (HOMO)* is composed of 4 layers extracted from the original network on CoMuNe Lab{{cite key="CR44" doi="10.1093/comnet/cnu038" label="44." text="De Domenico et al., 2015"}}, keeping physical association, direct interaction, association and co-localization layers. The data are initially extracted from BioGRID{{cite key="CR46" doi="10.1093/nar/gkj109" pmid="16381927" label="46." text="Stark, 2006"}}*Disease multiplex network (DIS)* has been constructed, composed of 3 layers: i) A disease-disease network based on a projection of a disease-drug network from the Comparative Toxicogenomics Database (CTD){{cite key="CR47" doi="10.1093/nar/gky868" pmid="30247620" label="47." text="Davis, 2019"}} extracted from BioSNAP{{cite key="CR48" label="48." text="48."}}. In this network, an edge between two diseases is created if the Jaccard Index between the neighborhoods of the two nodes in the original bipartite network is superior to 0.4. Two diseases are thereby linked if they share a similar set of drugs. This projection has been done using NetworkX{{cite key="CR49" label="49." text="49."}}. ii) A disease-disease network where the edges are based on shared symptoms. The network has been constructed from the bipartite disease-symptoms network from{{cite key="CR50" doi="10.1038/ncomms5212" pmid="24967666" label="50." text="Zhou et al., 2014"}}. Similarly to{{cite key="CR50" doi="10.1038/ncomms5212" pmid="24967666" label="50." text="Zhou et al., 2014"}}, we use the cosine distance to compute the symptom-based diseases similarity for this network. We kept for the disease-disease network all interactions with a cosine distance superior to 0.5 iii) A comorbidity network from epidemiological data extracted from{{cite key="CR51" doi="10.1038/ncomms5022" pmid="24959948" label="51." text="Jensen, 2014"}}.*Human molecular multiplex network (MOL)* is a molecular network, consisting of 3 layers: (i) A protein-protein interaction (PPI) layer corresponding to the fusion of 3 datasets: APID (apid.dep.usal.es) (Level 2, human only), Hi-Union and Lit-BM (http://www.interactome-atlas.org/download). (ii) A pathways layer extracted from NDEx{{cite key="CR52" doi="10.1016/j.cels.2015.10.001" pmid="26594663" label="52." text="Pratt, 2015"}} and corresponding to the human Reactome data{{cite key="CR53" doi="10.1093/nar/gkt1102" pmid="24243840" label="53." text="Croft, 2014"}}. iii) A molecular complexes layer constructed from the fusion of Hu.map{{cite key="CR54" doi="10.15252/msb.20167490" pmid="28596423" label="54." text="Drew, 2017"}} and Corum{{cite key="CR55" doi="10.1093/nar/gky973" pmid="30357367" label="55." text="Giurgiu, 2019"}}, using OmniPathR{{cite key="CR56" doi="10.15252/msb.20209923" pmid="33749993" label="56." text="56."}}.Table 1Description of the 7 multiplex networks used for the evaluation protocol.DatasetLayersNodesEdgesCKM121544922314983228423LAZEGA171717269399371726C.ELE1253514226088832781703ARXIV1155830132505814,3873282660744157244235332873086186644207124619478461411,517HOMO112,,34548,528214,77083,4143162619534568018,381DIS13891117,52724155101,10434343137MOL114,704122,21127926194,5003853763,561

## Methods implemented for comparisons

We compare MultiVERSE with 6 methods designed for monoplex network embedding (deepwalk, node2vec, LINE) and multiplex network embedding (Ohmnet, MNE, Multi-node2vec), and 4 link prediction heuristic scores (only in the link prediction task).

## Monoplex network embedding methods

*deepwalk*{{cite key="CR5" label="5." text="5."}}: This method is based on non-biased random walks, and apply the skip-gram algorithm{{cite key="CR20" label="20." text="20."}} to learn the embeddings. We set the context window to 10, and the number of random walks to start at each node to 10.*node2vec*{{cite key="CR6" doi="10.1145/2939672.2939754" pmid="27853626" label="6." text="6."}}: This method is an extension of deepwalk with a pair of parameters *p* and *q* that biases the random walks for Breadth-first Sampling or Depth-first Sampling. We set \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 p=2p=2 and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 q = 1q=1 to promote moderate explorations of the random walks from a node, as stated in{{cite key="CR6" doi="10.1145/2939672.2939754" pmid="27853626" label="6." text="6."}}. We set the other parameters as for deepwalk.*LINE*{{cite key="CR19" label="19." text="19."}}: LINE is not based on random walks, but computes the similarities using an adjacency-based proximity measure in association with negative sampling. It approximates the first and second order proximities in the network from one node. First order proximity refers to the local pairwise proximity between the nodes in the network (only neighbours), and second order proximity look for nodes sharing many connections. We set the negative ratio to 5.

## Multiplex network embedding methods

*OhmNet*{{cite key="CR13" doi="10.1093/bioinformatics/btx252" pmid="28881986" label="13." text="Zitnik et al., 2017"}}: This approach takes into account the multi-layer structure of multiplex networks. It is a random walk-based method that uses node2vec to learn the embeddings layer by layer. We applied the same parameters as in node2vec. The user has to define a hierarchy between layers. We created a 2-level hierarchy for all multiplex networks with first layer as the higher in the hierarchy and the other layers are defined at the second level of the hierarchy, in the same way as{{cite key="CR11" label="11." text="11."}}.*MNE*{{cite key="CR12" label="12." text="Zhang et al., 2018"}}: This method is also designed for multiplex networks and uses node2vec to learn the embeddings layer by layer. For each node, MNE computes a high-dimensional common embedding and a lower-dimensional additional embedding for each type of relation of the multiplex network. The final embedding is computed using a weighted sum of these two high-dimensional and low-dimensional embeddings. We used the default parameters (https://github.com/HKUST-KnowComp/MNE).*Multi-node2vec*{{cite key="CR14" label="14." text="14."}}: This multiplex network embedding method is also based on node2vec. The random walks can jump to different layers and explore in this way the multiplex neighborhood. The length of the random walks is set to 100.We used OpenNE (https://github.com/thunlp/OpenNE) to implement deepwalk, node2vec and LINE. The other methods have been implemented from the source code associated to the different publications.

## Link prediction heuristics

In order to evaluate the relevance of the aforementioned network embedding methods, we also compared them with four classical and straightforward link prediction heuristic scores for node pairs{{cite key="CR6" doi="10.1145/2939672.2939754" pmid="27853626" label="6." text="6."}}. Table 2 provides formal definitions of these heuristic scores.Table 2Definition of the heuristic scores of a link (*u*, *v*) in the graph *G*(*V*, *E*).ScoreDefinitionJaccard Coefficient (JC)\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \frac{|\mathcal {N}(u) \cap \mathcal {N}(v)|}{|\mathcal {N}(u) \cup \mathcal {N}(v)|}|N(u)∩N(v)||N(u)∪N(v)|Common neighbours (CN)\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 |\mathcal {N}(u) \cap \mathcal {N}(v)||N(u)∩N(v)|Adamic Adar (AA)\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \sum _{t \in |\mathcal {N}(u) \cap \mathcal {N}(v)|}\frac{1}{\log |\mathcal {N}(t)|}∑t∈|N(u)∩N(v)|1log|N(t)|Preferential attachment (PA)\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 |\mathcal {N}(u)| . |\mathcal {N}(v)||N(u)|.|N(v)|\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \mathcal {N}(u)N(u) denotes the set of neighbour nodes of node \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 u \in Vu∈V in *G*(*V*, *E*).

## Evaluation tasks

On multiplex networks, we evaluate the different methods by measuring their performances in two different tasks: link prediction and network reconstruction. For all the evaluations, we set the embedding dimension to \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 d=128d=128 as in{{cite key="CR5" label="5." text="5."}},{{cite key="CR6" doi="10.1145/2939672.2939754" pmid="27853626" label="6." text="6."}},{{cite key="CR13" doi="10.1093/bioinformatics/btx252" pmid="28881986" label="13." text="Zitnik et al., 2017"}} for fair comparisons, and used the package EvalNE v0.3.1{{cite key="CR57" label="57." text="57."}}. EvalNE is a package dedicated to the evaluation of network embedding.

## From node embeddings to edges

MultiVERSE and the other embedding methods allow learning vector representations of nodes from networks. We aim here to test their performance on link prediction and network reconstruction. We hence need to predict whether an edge exists between every pairs of node embeddings. To do so, given two nodes *u* and *v*, we define an operator \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \circ∘ over the corresponding embeddings *f*(*u*) and *f*(*v*). This gives \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 g: V \times V \rightarrow \mathbb {R}^dg:V×V→Rd, with *d* the dimension of the embeddings, *V* the set of nodes and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 g(u,v)=f(u) \circ f(v)g(u,v)=f(u)∘f(v). Our test network contains both true and false edges (present and absent edges, respectively). We apply five different operators \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \circ∘: Hadamard, Average, Weighted-L1, Weighted-L2 and Cosine (Table 3)).

The outputs of the embedding operators are used to feed a binary classifier for the evaluation tasks. This classifier aims to predict if there is an edge or not between two nodes embeddings. Similarly, we use the output of the four link prediction heuristic scores described in Table 2 with a binary classifier to predict edges in a multiplex network.Table 3Embedding operators used to predict edges in the tasks of link prediction and network reconstruction.OperatorsSymbolDefinitionHadamard\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \boxdot⊡\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 [f(u) \boxdot f(v)]_i = \frac{f_i(u) * f_i(v)}{2}[f(u)⊡f(v)]i=fi(u)∗fi(v)2Average\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \boxplus⊞\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 [f(u) \boxplus f(v)]_i = f_i(u) + f_i(v)[f(u)⊞f(v)]i=fi(u)+fi(v)Weighted-L1\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \parallel . \parallel _{\overline{1}}‖.‖1¯\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \parallel f_i(u) . f_i(v) \parallel _{\overline{1}}i = \mid f_i(u) - f_i(v) \mid‖fi(u).fi(v)‖1¯i=∣fi(u)-fi(v)∣Weighted-L2\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \parallel . \parallel _{\overline{2}}‖.‖2¯\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \parallel f_i(u) . f_i(v) \parallel _{\overline{2}}i = \mid f_i(u) - f_i(v) \mid ^2‖fi(u).fi(v)‖2¯i=∣fi(u)-fi(v)∣2Cosine*cos*\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 cos[f(u), f(v)]_i = \frac{f_i(u) * f_i(v)}{\parallel f_i(u)\parallel \parallel f_i(v) \parallel }cos[f(u),f(v)]i=fi(u)∗fi(v)‖fi(u)‖‖fi(v)‖The definitions describe the \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 i^{th}ith components of *g*(*u*, *v*).

## Link prediction

We first evaluate the performance of the different methods to predict links removed from the original multiplex networks (Fig. 3). We remove 30% of the links in each layer of the original networks. We applied the Andrei Broder algorithm{{cite key="CR58" label="58." text="58."}} in order to randomly select the links to be removed while keeping a connected graph in each layer. This step provides the multiplex training network, to which we apply the 3 categories of methods (see Fig. 3):The methods specifically designed for monoplex network embedding (node2vec, deepwalk and LINE) are applied individually on each layer of the multiplex networks. We thereby obtain one embedding per layer and average them (arithmetic mean) in order to obtain a single embedding for each node. We then apply the embedding operators. We refer to these approaches in the results section as node2vec-av, deepwalk-av and LINE-av.Methods specifically designed for multiplex network embedding (Ohmnet, MNE, Multi-node2vec) are applied directly on the training multiplex network. We then apply the embedding operators.The link prediction heuristic scores JC, CN, AA and PA are applied individually on each layer of the multiplex networks. We then average the scores, as JC-av, CN-av, AA-av, and PA-av.From the outputs of the embedding operators and heuristic scores, we feed and train a binary classifier and then test it on the 30% of test edges that have been removed initially. The binary classifier is a logistic regressor.

The evaluation metrics for link prediction is ROC-AUC as it is commonly used for embedding evaluation on link prediction and to validate network embedding{{cite key="CR6" doi="10.1145/2939672.2939754" pmid="27853626" label="6." text="6."}},{{cite key="CR12" label="12." text="Zhang et al., 2018"}}. The ROC-AUC is computed as the area under the ROC curve, which plots the true positive rate (TPR) against the false positive rate (FPR) at various threshold settings. An AUC value of 1 represent a model that classifies perfectly the samples.Figure 3General approach for link prediction on multiplex networks: (top) for the link prediction heuristics, we apply them to each layer and average them across all layers; (center) for monoplex-based methods, we embed each layer with the given method, then average it; (bottom) for multiplex-based methods, we apply the specific embedding method to the network. The embedding operators are then applied to monoplex- and multiplex-based method embeddings. The three types of methods are finally evaluated for link prediction using a binary classifier and a ROC-AUC is computed.

## Network reconstruction

Network reconstruction is another approach to evaluate network embedding methods{{cite key="CR11" label="11." text="11."}},{{cite key="CR59" label="59." text="59."}},{{cite key="CR60" doi="10.1016/j.knosys.2018.03.022" label="60." text="Goyal et al., 2018"}}. In this case, the goal is to quantify the amount of topological information captured by the embedding methods. This is equivalent to predict if we can go back from the embedding to the original adjacency matrix of each layer of the multiplex network.

Theoretically, to reconstruct the networks, one would need to apply link prediction to every possible edge in the graphs. This is however in practice not scalable to large graphs. Indeed, it would correspond to \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 n(n-1)/2n(n-1)/2 potential edges to classify (for undirected networks of *n* nodes without self-loops). In addition, the networks in our study are sparse, with much more false (absent) than true (present) edges, leading to large class imbalance. In this context, ROC-AUC can be misleading, as large changes in the ROC Curve or ROC-AUC score can be caused by a small number of correct or incorrect predictions{{cite key="CR61" label="61." text="Fernández, 2018"}}. In order to account for class imbalance, we used the precision@*K*{{cite key="CR59" label="59." text="59."}}. This evaluation metric is based on the sorting in descending order of all predictions and consider the first *K* best predictions to evaluate how many true edges (the minority class) are predicted correctly by the binary classifier. From the outputs of the embedding operators, we perform network reconstruction by training a binary classifier on a subset of the original networks (Fig. 4). We choose a subset of 95% of the edge pairs from the original adjacency matrix of each layer for the smaller multiplex networks (CKM, LAZEGA and C.ELE) to construct the training graph. As the class imbalance increases with the number of nodes and sparsity of the networks, we choose smaller subsets for the largest networks, respectively 5% of edges for the ARXIV network and 2.5% for the other networks, as in previous publications{{cite key="CR59" label="59." text="59."}},{{cite key="CR60" doi="10.1016/j.knosys.2018.03.022" label="60." text="Goyal et al., 2018"}}. For each layer, *K* is defined as the maximum of true edges in this subset of edge pairs. We use a Random Forest algorithm as a binary classifier for network reconstruction, as it is known to be less sensitive to class imbalance{{cite key="CR62" label="62." text="62."}}. In network reconstruction, the results correspond to the training phase of the classifier, there is no test phase.Figure 4General approach for network reconstruction on multiplex networks: (top) for monoplex-based methods, embed each layer with the given method, then average it; (bottom) for multiplex-based methods, apply the specific embedding method to the network. Embedding operators are then applied to monoplex- and multiplex-based method embeddings. The three types of methods are finally evalutated for network embedding using a binary classifier and a precision@K score is computed.

## Evaluation of multiplex-heterogeneous network embedding

## Multiplex-heterogeneous network datasets

*Gene-disease multiplex-heterogeneous network* We use the two multiplex networks presented in the previous sections: the disease (DIS) and molecular multiplex networks (MOL) (Table 1). In addition, we extracted the curated gene-disease bipartite network from the DisGeNET database{{cite key="CR63" doi="10.1093/nar/gkz1021" pmid="31680165" label="63." text="Piñero, 2020"}} in order to connect the two multiplex networks. This bipartite interaction network contains 75445 interactions between 5188 diseases and 9179 genes. We obtain a multiplex-heterogeneous network, as represented in Fig. 1C.*Drug-target multiplex-heterogeneous network* We use the molecular multiplex network (MOL) from the previous multiplex-heterogeneous network. We constructed the following 3-layers drug multiplex network: (i) the first layer (2795 edges, 877 nodes) has been extracted from Bionetdata (https://rdrr.io/cran/bionetdata/man/DD.chem.data.html) and the edges correspond to Tanimoto chemical similarities between drugs if superior to 0.6, (ii) the second layer (678 edges, 362 nodes) comes from{{cite key="CR64" doi="10.1038/s41467-018-07882-8" pmid="30867426" label="64." text="Cheng et al., 2019"}} and the edges are based on drug combinations as reported in clinical data, (iii) the third layer (13397 edges, 658 nodes) is the adverse drug-drug interactions network available in{{cite key="CR64" doi="10.1038/s41467-018-07882-8" pmid="30867426" label="64." text="Cheng et al., 2019"}}. The drug-target bipartite network has been extracted from the same publication{{cite key="CR64" doi="10.1038/s41467-018-07882-8" pmid="30867426" label="64." text="Cheng et al., 2019"}}, and contains 15030 bipartite interactions between 4412 drugs and 2255 protein targets.

## Evaluation task

We validate the multiplex-heterogeneous network embedding using link prediction. We remove randomly 30% of the edges but only from the bipartite interactions to obtain a training graph. We then train a Random Forest on the training graph, and test on the 30% removed edges. Based on the multiplex-heterogeneous networks described previously, the idea behind this evaluation is to test if we can predict gene-disease and drug-gene links. Comparisons with other approaches are not possible as, to our knowledge, no existing multiplex-heterogeneous network embedding method are currently available in the literature.

## Case study: discovery of new gene-disease associations

## Link prediction

Our aim for this case-study is to predict new gene-disease links. We thereby applied MultiVERSE on the full gene-disease multiplex-heterogeneous network without removing any edges, and trained a binary classifier (Random Forest) using edges from the bipartite interactions. Then, we test all possible gene-disease edges that are not in the original bipartite interactions and involve Progeria and Xeroderma pigmentosum VII disease nodes. Finally, we select the top 5 new gene-disease associations for each disease.

## Clustering

We also applied MultiVERSE to the gene-disease multiplex-heterogeneous gene-disease network, followed by spherical K-means{{cite key="CR65" label="65." text="Buchta et al., 2012"}} to cluster the vector representations of nodes. Spherical K-means clustering is well-adapted to high-dimensional clustering{{cite key="CR66" label="66." text="66."}}. We define the number of clusters for spherical K-means to 500, in order to obtain cluster sizes that can be analysed from a biological point of view.

## Results

## Evaluation results for multiplex network embeddings

## Link prediction

We evaluate the performance of the different methods (link prediction heuristics and network embedding) on the task of link prediction applied to the set of multiplex networks. First, we can observe that the heuristics are not efficient for link prediction, with ROC-AUC only slightly better than random classification (Table 4).

The methods based on embedding always perform better than the heuristic baselines. In addition, the ROC-AUC is in most of the cases higher when the models take into account the multiplex network structure rather than the monoplex-average, as observed in{{cite key="CR12" label="12." text="Zhang et al., 2018"}}. For instance, using the Hadamard operator, the ROC-AUC average over all the networks of the three monoplex-average approaches (node2vec-av, deepwalk-av, LINE-av) is 0.8025, whereas the average of the three multiplex-based approaches (Ohmnet, MNE, Multi-node2vec) is 0.8381. The ROC-AUC score average of MultiVERSE in this context is 0.9011. Nevertheless, node2vec-av and deepwalk-av perform very well and even outperform multiplex-based approaches on various scenarios, for instance link prediction on the C.ELE and ARXIV networks.

MultiVERSE combined with the Hadamard operator outperforms the other methods for all the tested networks but CKM. In addition, MultiVERSE is the best approach when combined with three out of five operators (Hadamard, Average, Cosine). These results suggest that RWR-M is able to better capture the topological features of the networks under study.Table 4ROC-AUC scores for link prediction on the 7 reference multiplex networks, for link prediction heuristics (CN-av, AA-av, JC-av, PA-av) and network embedding methods combined with different operators (Hadamard, Weighted-L1, Weighted-L2, Average, and Cosine).OperatorsMethodCKMLAZEGAC.ELEARXIVDISHOMOMOLLink prediction heuristicsCN-av0.49440.61220.55480.50890.50970.51130.5408AA-av0.49720.61050.5490.50810.54280.51120.5404JC-av0.49110.5230.54240.51130.54250.51130.5433PA-av0.54740.67940.56340.51390.4960.51850.5278Hadamardnode2vec-av0.79080.63720.85520.97750.90930.86380.8753deepwalk-av0.74670.63010.85740.97760.91070.86380.8763LINE-av0.50730.49860.54470.85250.90130.88520.8918Ohmnet0.74650.79810.8330.96050.93330.90550.8613MNE0.57560.63560.7940.94390.90990.83130.8736Multi-node2vec0.81820.78840.83750.95810.85280.85920.8835MultiVERSE0.8177**0.8269****0.8866****0.9937****0.9401****0.917****0.9259**Weighted-L1node2vec-av0.75320.7370.86730.97380.8850.69840.7976deepwalk-av0.72260.70940.86350.97510.88880.71420.8089LINE-av0.60910.57760.61920.75390.85860.74390.7792Ohmnet0.74210.78490.81280.84880.85030.70070.6983MNE0.62890.65230.80190.78050.83130.76190.8182Multi-node2vec0.86110.80890.82610.96590.86280.84720.8997MultiVERSE0.70430.77890.75160.86470.77540.6830.7273Weighted-L2node2vec-av0.75560.68510.86910.97430.88670.70480.8028deepwalk-av0.72210.69040.8640.97710.88910.71450.813LINE-av0.58510.57560.62750.76090.86210.74290.7835Ohmnet0.75050.77880.81660.84390.85990.70410.6992MNE0.6010.53970.79990.78150.83330.74830.8122Multi-node2vec**0.8637**0.80910.82820.9680.86750.8525*0.9004*MultiVERSE0.71250.78010.74410.86610.78080.69180.7475Averagenode2vec-av0.590.65960.68420.66150.82560.83080.777deepwalk-av0.59540.6570.67840.65820.82670.83070.7737LINE-av0.54650.65810.66990.64650.84770.86530.8276Ohmnet0.57640.6560.73340.67720.85330.88250.7962MNE0.58820.66150.70280.67230.82420.80240.783Multi-node2vec0.55710.65840.73650.66570.82220.82160.7589MultiVERSE0.59630.67280.74380.67520.85860.86430.812Cosinenode2vec-av0.78050.73350.85150.97110.86430.73680.8105deepwalk-av0.74650.70660.84160.97240.86670.75120.8079LINE-av0.5450.51260.54770.81980.74090.67450.816Ohmnet0.78980.73520.80940.96420.8590.78290.7909MNE0.62030.65060.78770.89510.83470.64740.8102Multi-node2vec*0.8532*0.79310.78150.94350.71510.84770.8884MultiVERSE0.81480.81710.87190.99090.87750.87760.9103For each multiplex network, the best score is in bold; for each operator, the best scores are underlined. Overall, the MultiVERSE algorithm combined with the Hadamard shows the best scores.

## Network reconstruction

We next evaluate the performances of the different embedding methods on the task of network reconstruction applied to multiplex networks We now rely on the evaluation metric, precision@*K*. The experimental results are shown in Table 5.

On one hand, for the small networks (i.e., CKM, LAZEGA and C.ELE), the best precision is achieved with LINE-av in combination with any of the operators but Cosine. In particular, LINE-av obtains a perfect score for the CKM network using the Weighted-L2 or Hadamard operators. MNE is in second position with more than 99% of precision using the Weighted-L1 or Weighted-L2 operators. LINE-av also presents good performances for the C.ELE network with a precision of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 93.67\%93.67% using the Weighted-L2 operator, almost \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 20\%20% higher than the second best method on this network (Multi-node2vec with a score of 0.7568 using the Weighted-L2 operator).Table 5precision@*K* scores for network reconstruction on the 7 reference multiplex networks, for the network embedding methods combined with different embeddings operators (Hadamard, Weighted-L1, Weighted-L2, Average, and Cosine).OperatorsMethodCKM (95%)LAZEGA (95%)C.ELE (95%)ARXIV (5%)DIS (2,5%)HOMO (2,5%)MOL (2.5%)Hadamardnode2vec-av0.67640.91740.45260.82070.55780.75990.2989deepwalk-av0.65640.93510.44160.78860.54860.76360.3164LINE-av**1.0**0.99240.89240.82040.49550.51910.4006Ohmnet0.78420.83340.53290.91560.48110.69790.2591MNE0.95050.90940.27280.78910.42180.36410.1316Multi-node2vec0.83520.88110.68750.86050.60630.75840.3123MultiVERSE0.96870.96950.74360.90150.6734**0.8729**0.3674Weighted-L1node2vec-av0.59230.94940.51290.69220.58590.81230.3194deepwalk-av0.57910.97840.48960.68780.59210.79840.3206LINE-av0.99850.99530.92290.78370.49210.68390.3586Ohmnet0.73550.85810.57850.87710.60250.80190.3769MNE0.99260.9750.47220.85930.43770.52410.1861Multi-node2vec0.86360.92350.73790.76840.63560.76490.2671MultiVERSE0.85450.96380.74440.87050.66780.79130.3559Weighted-L2node2vec-av0.58860.94360.50970.69830.59530.81930.352deepwalk-av0.58290.96720.51460.68770.58570.8050.3233LINE-av**1.0****0.9962****0.9367**0.77490.49450.66970.392Ohmnet0.74180.86870.57240.86940.62090.81430.3701MNE0.99260.97640.46460.88180.43510.55290.176Multi-node2vec0.86440.930.75680.75480.63610.78960.2922MultiVERSE0.86530.9690.7540.8776**0.6784**0.78760.3701Averagenode2vec-av0.84080.9170.48170.8890.55870.68090.2686deepwalk-av0.83310.93790.5010.88530.53180.67140.2795LINE-av0.98550.93820.71030.87250.50930.56770.3244Ohmnet0.94120.82870.58250.9060.49890.65510.2887MNE0.91790.91510.29660.71460.41750.3520.1444Multi-node2vec0.97670.89370.67260.94980.62430.62160.2901MultiVERSE0.9780.90590.5326**0.9758**0.63160.7204**0.4143**Cosinenode2vec-av0.51030.49360.180.25370.18250.1160.0441deepwalk-av0.48070.47760.17410.28350.18540.10360.0462LINE-av0.32910.49740.18670.2638*0.2384*0.14760.0454Ohmnet0.56960.5090.17180.26550.19840.13110.044MNE0.31690.45360.17680.24450.19570.16670.044Multi-node2vec0.51270.520.1860.2730.1950.10320.0461MultiVERSE0.63950.50260.18180.2540.19830.15220.0474For each multiplex network, the best score is in bold; for each operator, the best score is underlined. The percentage of edges used for the reconstruction is indicated in parenthesis under the name of the network. In the case of large networks (DIS, ARXIV, HOMO and MOL) MultiVERSE achieves the best performance in combination with different operators.

On the other hand, we can group together the results obtained for the large networks (DIS, ARXIV, HOMO and MOL). In this case, MultiVERSE achieves the best performance in combination with different operators. Large networks are sparse, leading to high class imbalance. Still, MultiVERSE achieves a good score for the HOMO and DIS networks, with precision@*K* of 0.8729 and 0.6784, respectively. The precision obtained on the molecular network (MOL) is the lowest, with a precision@*K* of 0.4143. The complexity of the task is possibly higher as the number of nodes and class imbalance increase.

Overall, the lowest scores are obtained by MNE and, in general, the Cosine operator performs poorly for all methods. The network reconstruction process is a complex task, and the performance depends on the size and density of the different layers composing the multiplex network. Nevertheless, MultiVERSE obtains good results for most of the networks without any processing of the imbalanced data.

## Evaluation results for multiplex-heterogeneous network embedding

The task of link prediction on multiplex-heterogeneous networks is applied to MultiVERSE only, as to our knowledge no other methods exist for the embedding of multiple nodes from multiplex-heterogeneous networks. MultiVERSE has a score of ROC-AUC superior to 0.9 with the Hadamard and Average operators (Table 6), meaning that the method can predict with high precision the gene-disease and drug-target links from the corresponding multiplex-heterogeneous networks.Table 6ROC-AUC scores for link prediction using MultiVERSE on 2 multiplex-heterogeneous reference networks. Link predictions are computed for the bipartite interactions of the multiplex-heterogeneous networks.OperatorsGene-disease bipartiteDrug-target bipartiteHadamard**0.95****0.9701**Weighted-L10.79620.8057Weighted-L20.79510.8055Average**0.9603****0.9703**Cosine0.77650.8338The scores higher than 0.9 are highlighted in bold.

## Case study results: discovery of new gene-disease associations

## Discovery of new gene-disease associations with link prediction

The results of the evaluations on multiplex-heterogeneous network link prediction show that MultiVERSE combined with the Hadamard and Average operators reach ROC-AUC scores superior to 0.9 (Table 6). We here investigate in detail the top 5 new gene-disease associations predicted by MultiVERSE combined with these operators for Hutchinson-Gilford Progeria Syndrome (HGPS) and Xeroderma pigmentosum VII (Table 7) .Table 7Top 5 predictions of new gene-disease associations for HGPS and Xeroderma pigmentosum VII by MultiVERSE combined with Average and Hadamard operators.HGPSXeroderma p. VIIAverageHadamardAverageHadamard*NOS2**POT1**TNF**TNF**IL6**TERF1**SOD2**VCAM1**TNF**EEF1A1**IL6**NUP62**SOD1**TERF2**TP53**ERCC2**SOD2**TERF2IP**FN1**MCC*

## Hutchinson-Gilford Progeria Syndrome

Hutchinson-Gilford Progeria Syndrome (HGPS) is a rare premature aging genetic disease characterized by postnatal growth retardation, midface hypoplasia, micrognathia, premature atherosclerosis, coronary artery disease, lipodystrophy, alopecia and generalized osteodysplasia{{cite key="CR67" doi="10.1126/science.1084125" pmid="12702809" label="67." text="De Sandre-Giovannoli, 2003"}}. HGPS is caused by mutations in the *LMNA* genes that cause the production of a toxic form of the Lamin A protein called Progerin.

MultiVERSE top predictions reveal interesting candidate genes (Table 7). In particular, *NOS2* encodes a nitric oxide synthase expressed in liver. It has been associated with longevity{{cite key="CR68" doi="10.1007/s10522-013-9421-z" pmid="23572278" label="68." text="Montesanto, 2013"}}. *TNF* is a member of the tumor necrosis factor superfamily, and produces a multifunctional proinflammatory cytokine. *TNF* is also known to be involved in aging{{cite key="CR69" doi="10.1182/blood.2019000200" pmid="31311815" label="69." text="Davizon-Castillo, 2019"}} and has been previously linked to Progeria{{cite key="CR70" doi="10.1101/gad.197954.112" pmid="23019125" label="70." text="Osorio, 2012"}}. *TERF1* and *TERF2* both encode telomere-binding proteins and *TERF2IP* encodes a protein that is part of a complex involved in telomere length regulation. HGPS patients show increased activation of DNA damage signalling at telomeres associated to reduced telomere length{{cite key="CR71" doi="10.1016/j.mad.2009.03.001" pmid="19428457" label="71." text="Decker et al., 2009"}}. In addition, it has been reported DNA damage accumulation and *TRF2* degradation in atypical Werner syndrome (adult Progeria) fibroblasts with *LMNA* mutations{{cite key="CR72" doi="10.3389/fgene.2013.00129" pmid="23847654" label="72." text="Saha, 2013"}}. *POT1* also produces a telomeric protein that has been linked to the Werner syndrome{{cite key="CR73" doi="10.1093/nar/gkn385" pmid="18583366" label="73." text="Sowd et al., 2008"}}, the maintenance of haematopoeitic stem cell activity during aging{{cite key="CR74" doi="10.1038/s41467-017-00935-4" pmid="28986560" label="74." text="Hosokawa, 2017"}} and cellular senescence{{cite key="CR75" doi="10.1038/s41392-018-0034-5" pmid="31815007" label="75." text="Li, 2019"}}. *IL6* encodes a cytokine involved in inflammation, which have also been linked to aging{{cite key="CR76" doi="10.1093/gerona/61.6.575" pmid="16799139" label="76." text="Maggio et al., 2006"}}. Finally,*SOD1* and *SOD2* are members of the superoxide dismutase multigene family that destroy free superoxide radicals. They both have been associated to aging and cellular senescence{{cite key="CR77" doi="10.1016/j.redox.2016.10.014" pmid="27846439" label="77." text="Zhang, 2017"}},{{cite key="CR78" doi="10.18632/aging.100423" pmid="22278880" label="78." text="Velarde et al., 2012"}}.

## Xeroderma pigmentosum VII

Xeroderma Pigmentosum (XP) is characterized by extreme sensitivity to sunlight, resulting in sunburns, pigment changes in the skin and a highly elevated incidence of melanoma. It is a genetically heterogeneous autosomal recessive disorder. Several XP types exist, and the MeSH term Xeroderma pigmentosum VII corresponds to the group G, caused by mutations in the *ERCC5* gene, and with symptoms that overlap Cockayne syndrome{{cite key="CR79" doi="10.1001/archderm.1987.01660260111026" pmid="3545087" label="79." text="Kraemer et al., 1987"}},{{cite key="CR80" pmid="8317483" label="80." text="Vermeulen et al., 1993"}}.

MultiVERSE identified various candidates for this disease (see Table 7), we detail here the most interesting ones. *TNF* has been related to XP{{cite key="CR81" doi="10.1046/j.1523-1747.2000.00093.x" pmid="10998144" label="81." text="Capulas, 2000"}} and skin tumour development{{cite key="CR82" doi="10.1038/sj.onc.1207317" pmid="14661063" label="82." text="Arnott, 2004"}}. *IL6* is involved in melanoma, one of the major phenotypes of XP{{cite key="CR83" doi="10.1073/pnas.89.19.9215" pmid="1409627" label="83." text="Lu et al., 1992"}}. *SOD2*, also predicted as candidate for HGPS, have been recently associated to melanoma{{cite key="CR84" doi="10.3390/cancers12061661" pmid="32585852" label="84." text="Yuan, 2020"}}. *TP53* is a tumor suppressor implicated in many cancers, in particular melanomas{{cite key="CR85" doi="10.1002/humu.10179" pmid="12619107" label="85." text="Giglia-Mari et al., 2003"}}. It has also been associated to XP{{cite key="CR86" doi="10.1182/blood-2019-01-895698" pmid="30914417" label="86." text="Sarasin, 2019"}}. *VCAM1* encodes the Vascular Cell Adhesion Molecule, associated to melanoma{{cite key="CR87" doi="10.1002/jcp.21029" pmid="17352405" label="87." text="Klemke et al., 2007"}}, and *NUP62* encodes the Nuclear pore glycoprotein p62, involved in cell carcinoma proliferation{{cite key="CR88" doi="10.15252/embr.201744523" pmid="29217659" label="88." text="Hazawa, 2018"}}. *ERCC2* produces the *XPD* protein, mutated in XP group D{{cite key="CR89" doi="10.1073/pnas.94.16.8658" pmid="9238033" label="89." text="Taylor, 1997"}}.

## Discovery of new gene-disease associations with clustering

Another illustration of the advantages of multiplex-heterogeneous network embedding is clustering. We identify clusters with spectral K-means, and focus more particularly on the clusters containing HGPS and Xeroderma pigmentosum VII disease nodes. Clustering is particularly interesting as it can be applied directly on the embeddings without supervised training. In addition, it has been shown that clustering from embeddings outperforms the other methods for the detection of biological communities{{cite key="CR4" doi="10.3389/fgene.2019.00381" pmid="31118945" label="4." text="Nelson, 2019"}}.

## Cluster containing the HGPS disease node

The cluster containing the HGPS disease node (see Fig. 5) contains the *LMNA* node. *LMNA* mutations have been observed in many diseases that also belong to the identified cluster, including the Heart-hand syndrome (Slovenian type){{cite key="CR90" doi="10.1136/jmg.2008.060020" pmid="18611980" label="90." text="Renou, 2008"}}, lipodystrophy associated with mandibuloacral dysplasia{{cite key="CR91" doi="10.1210/jc.2008-0123" pmid="18796515" label="91." text="Agarwal et al., 2008"}}, the Charcot-Marie-Tooth disease, type 2B1{{cite key="CR92" pmid="25027075" label="92." text="Sinha et al., 2014"}}, *LMNA*-related muscular distrophy, and different cardiac diseases caused by *LMNA* mutations{{cite key="CR93" doi="10.1016/j.ahj.2007.07.038" pmid="18035086" label="93." text="van Tintelen, 2007"}}.Figure 5Cluster containing the HGPS disease node. Disease-Disease edges from the disease multiplex network are represented in green (shared symptoms) and blue (CTD projection). Gene-Gene edges from the molecular multiplex network are represented in pink (Reactome pathways), red (protein-protein interactions) and orange (molecular complexes). Gene-Disease bipartite interactions are represented with black dashed lines.

We also analysed the cluster’s genes annotations with g:Profiler{{cite key="CR94" doi="10.1093/nar/gkz369" pmid="31066453" label="94." text="Raudvere, 2019"}} (default parameters). We found significant enrichments in several annotations related to cell nuclear organization. One of the most significant enrichments is nuclear envelope, involving the following genes: *EMD*, *LEMD2*, *LMNA*, *KPNA1*, *MLIP*, *TMEM43*, and *ZMPSTE24*. HGPS is a disorder of the nuclear envelope{{cite key="CR95" doi="10.1101/cshperspect.a000760" pmid="20182615" label="95." text="Worman et al., 2010"}}.

## Cluster containing the Xeroderma pigmentosum VII disease node

We also analysed the cluster containing the Xeroderma pigmentosum VII disease node (Fig. 6). The cluster contains different diseases, including Xeroderma pigmentosum with normal DNA repair rates, and Cerebro-oculo-facio-skeletal syndrome 4, which is also a nuclear-excision repair disorder{{cite key="CR96" doi="10.1086/321295" pmid="11443545" label="96." text="Graham, 2001"}}.Figure 6Cluster containing the Xeroderma pigmentosum VII disease node. Gene-Gene edges from the molecular multiplex network are represented in pink (Reactome pathways), red (protein-protein interactions) and orange (molecular complexes). Gene-Disease bipartite interactions are represented with black dashed lines.

Several genes known for their implication in XP are present in the cluster, such as *ERCC1*, *ERCC4*, *ERCC5*, *XPA* and *XPC*{{cite key="CR97" doi="10.1093/carcin/bgm282" pmid="18174245" label="97." text="Sugasawa, 2008"}}. Using the complete list of genes in the cluster as an input for g:Profiler{{cite key="CR94" doi="10.1093/nar/gkz369" pmid="31066453" label="94." text="Raudvere, 2019"}} (default parameters), we identified several significantly enriched annotations. Among them, we can cite nucleotide-excision DNA repair, defective DNA repair after ultraviolet radiation damage or response to ultraviolet radiation. XP patients show important impairments in these biological processes{{cite key="CR79" doi="10.1001/archderm.1987.01660260111026" pmid="3545087" label="79." text="Kraemer et al., 1987"}}. *SPRTN* is another gene of interest. It encodes a metalloprotease that repairs DNA-protein crosslinks. *SPRTN* does not share interactions with genes known to be mutated in XP, but has been shown to be involved in UV sensibilization and cancer{{cite key="CR98" doi="10.1038/ng.3125" pmid="25352099" label="98." text="Hiom, 2014"}}.

## Discussion and conclusion

We present in this study MultiVERSE, a new approach for multiplex and multiplex-heterogeneous network embedding. MultiVERSE is fully parallelized and scalable, even if the current implementation requires the generation of dense matrices, which can raise memory issues when dealing with very large networks.

For multiplex network embedding, we compared MultiVERSE with state-of-the-art methods using link prediction and network reconstruction. We show that MultiVERSE outperforms various methods specifically developed for multiplex network embedding. Our results suggest that there are several advantages to use RWR for the computation of the similarity between nodes: we experimentally demonstrate that methods based on the SkipGram approach with the truncated random walks (such as node2vec-av, deepwalk-av, ohmnet, multi-node2vec and MNE) are less effective to learn node embedding from multiplex networks than MultiVERSE in several contexts. In particular, multi-node2vec, which is an extension of node2vec (and therefore SkipGram) to multiplex networks, shows reduced performance for our evaluation tasks than MultiVERSE. In addition, node2vec-av is also less effective to learn node embeddings from multiplex networks. SkipGram uses a truncated random walk whereas MultiVERSE uses a (non-truncated) global random walk with RWR to compute the similarity. As RWR-M applies a random walk in pseudo-infinite time, it might allow MultiVERSE to effectively capture node properties and a better representation of the topological structure of the multiplex network.

The methods we found in the literature with available code for multiplex network embedding (i.e., ohmnet, multi-node2vec, MNE) are all based on node2vec. Recently, several graph neural networks approaches have been developed for network embedding, including GCN and GAE/VGAE{{cite key="CR27" label="27." text="27."}},{{cite key="CR28" label="28." text="28."}}. These methods allow learning high quality embeddings for monoplex networks{{cite key="CR99" label="99." text="Khosla et al., 2019"}}. However, to the best of our knowledge, they have not yet been extended to multiplex or multiplex-heterogeneous network embedding. It will be interesting to compare MultiVERSE with this class of graph neural networks approaches once they will be developed for multiplex and multiplex-heterogeneous network embedding.

A natural extension of this work would be to consider multiplex networks composed of both directed and undirected layers. In a biological context, this would allow considering metabolic and signalling pathways networks into a multiplex structure without losing the information about the information flow. In addition, for the optimization phase, we set a neighborhood parameter \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 N_{max}Nmax that depends on the size of the network. A potential improvement could be to develop an adaptive version of the parameter \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 N_{max}Nmax that would depend on node topological properties.

For multiplex-heterogeneous network embedding, MultiVERSE allows the embedding of different types of nodes. We demonstrate its effectiveness for link prediction and illustrate its usefulness for the study of gene-disease associations. We here limited the multiplex-heterogeneous network to two multiplex and one bipartite network. Another natural extension of our work would be to generalize RWR for multiplex-heterogeneous for *n* multiplex networks and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 n(n-1)/2n(n-1)/2 bipartite linking them (\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 n \in \mathbb {N}n∈N). Doing so, one could easily integrate many different types of nodes. The previous discussion about directed networks is in addition also valid for multiplex-heterogeneous network embedding.

By integrating different types of edges for multiplex network embedding or by integrating different types of both edges and nodes for multiplex-heterogeneous network embedding, MultiVERSE could have a wide variety of applications in diverse domains such as network biology and medicine, social science, computer science, neuroscience or physics. Our illustration of MultiVERSE embedding to study gene-disease associations could easily be applied to drug repositioning and drug discovery, for instance with a multiplex drug-drug network, a drug-target bipartite and a molecular multiplex. In this way, genes, diseases and drugs could be projected in the same vector space for further studies. In neuroscience, multiplex-heterogeneous network embedding could be applied to study the links between genes and neurons{{cite key="CR100" doi="10.1371/journal.pone.0139204" pmid="26413834" label="100." text="Badhwar et al., 2015"}}. In social science, multiplex networks are gaining interest to understand human behaviour{{cite key="CR101" doi="10.1007/s10329-018-0686-3" pmid="30220057" label="101." text="Smith-Aguilar et al., 2019"}}. Multiplex-heterogeneous network embedding could give insights on epidemic spread{{cite key="CR102" doi="10.1038/srep14830" pmid="26445169" label="102." text="Johnson, 2015"}},{{cite key="CR103" doi="10.1073/pnas.1811115115" pmid="30463945" label="103." text="Liu, 2018"}}, socio-economic systems{{cite key="CR104" doi="10.1038/srep30286" pmid="27461469" label="104." text="Saracco et al., 2016"}} or socio-ecological systems{{cite key="CR105" doi="10.1371/journal.pone.0206672" pmid="30383800" label="105." text="Lenormand, 2018"}}.

## Bibliography

- {{cite key="CR1" label="1." text="1."}}  ().
- {{cite key="CR2" doi="10.1109/TKDE.2018.2819980" label="2." text="Liao et al., 2018"}} Liao, He, Zhang et al. (2018). Attributed social network embedding IEEE Trans. Knowl. Data Eng.
- {{cite key="CR3" label="3." text="3."}}  ().
- {{cite key="CR4" doi="10.3389/fgene.2019.00381" pmid="31118945" label="4." text="Nelson et al., 2019"}} Nelson (2019). To embed or not: Network embedding as a paradigm in computational biology Front. Genet.
- {{cite key="CR5" label="5." text="5."}}  ().
- {{cite key="CR6" doi="10.1145/2939672.2939754" pmid="27853626" label="6." text="6."}}  ().
- {{cite key="CR7" doi="10.1093/comnet/cnu016" label="7." text="Kivelä et al., 2014"}} Kivelä (2014). Multilayer networks J. Complex Netw.
- {{cite key="CR8" doi="10.1093/bioinformatics/bty637" pmid="30020411" label="8." text="Valdeolivas et al., 2018"}} Valdeolivas (2018). Random walk with restart on multiplex and heterogeneous biological networks Bioinformatics
- {{cite key="CR9" doi="10.1038/s41467-016-0009-6" pmid="28924171" label="9." text="Luo et al., 2017"}} Luo (2017). A network integration approach for drug-target interaction prediction and computational drug repositioning from heterogeneous information Nat. Commun.
- {{cite key="CR10" label="10." text="10."}}  ().
- {{cite key="CR11" label="11." text="11."}}  ().
- {{cite key="CR12" label="12." text="Zhang et al., 2018"}} Zhang, Qiu, Yi et al. (2018). Scalable multiplex network embedding IJCAI
- {{cite key="CR13" doi="10.1093/bioinformatics/btx252" pmid="28881986" label="13." text="Zitnik et al., 2017"}} Zitnik, Leskovec (2017). Predicting multicellular function through multi-layer tissue networks Bioinformatics
- {{cite key="CR14" label="14." text="14."}}  ().
- {{cite key="CR15" label="15." text="15."}}  ().
- {{cite key="CR16" doi="10.1109/TKDE.2018.2833443" label="16." text="Shi et al., 2018"}} Shi, Hu, Zhao et al. (2018). Heterogeneous information network embedding for recommendation IEEE Trans. Knowl. Data Eng.
- {{cite key="CR17" label="17." text="17."}}  ().
- {{cite key="CR18" label="18." text="18."}}  ().
- {{cite key="CR19" label="19." text="19."}}  ().
- {{cite key="CR20" label="20." text="20."}}  ().
- {{cite key="CR21" label="21." text="21."}}  ().
- {{cite key="CR22" label="22." text="22."}}  ().
- {{cite key="CR23" label="23." text="23."}}  ().
- {{cite key="CR24" label="24." text="24."}}  ().
- {{cite key="CR25" label="25." text="25."}}  ().
- {{cite key="CR26" label="26." text="26."}}  ().
- {{cite key="CR27" label="27." text="27."}}  ().
- {{cite key="CR28" label="28." text="28."}}  ().
- {{cite key="CR29" label="29." text="29."}}  ().
- {{cite key="CR30" doi="10.1016/j.physrep.2014.07.001" pmid="32834429" label="30." text="Boccaletti et al., 2014"}} Boccaletti (2014). The structure and dynamics of multilayer networks Phys. Rep.
- {{cite key="CR31" doi="10.1038/nphys3865" label="31." text="De et al., 2016"}} De Domenico, Granell, Porter et al. (2016). The physics of spreading processes in multilayer networks Nat. Phys.
- {{cite key="CR32" doi="10.1038/s41598-016-0001-8" pmid="27892508" label="32." text="Guo et al., 2016"}} Guo, Cozzo, Zheng et al. (2016). Levy random walks on multiplex networks Sci. Rep.
- {{cite key="CR33" label="33." text="33."}}  ().
- {{cite key="CR34" label="34." text="34."}}  ().
- {{cite key="CR35" label="35." text="35."}}  ().
- {{cite key="CR36" doi="10.1073/pnas.1318469111" pmid="24912174" label="36." text="De et al., 2014"}} De Domenico, Solé-Ribalta, Gómez et al. (2014). Navigability of interconnected networks under random failures Proc. Natl. Acad. Sci. USA
- {{cite key="CR37" doi="10.1103/PhysRevE.89.032804" pmid="24730896" label="37." text="Battiston et al., 2014"}} Battiston, Nicosia, Latora (2014). Structural measures for multiplex networks Phys. Rev. E
- {{cite key="CR38" label="38." text="38."}}  ().
- {{cite key="CR39" doi="10.1016/j.eswa.2012.08.004" label="39." text="Lee et al., 2013"}} Lee, Park, Kahng et al. (2013). PathRank: Ranking nodes on a heterogeneous graph for flexible hybrid recommender systems Expert Syst. Appl.
- {{cite key="CR40" label="40." text="40."}}  ().
- {{cite key="CR41" doi="10.2307/2785979" label="41." text="Coleman et al., 1957"}} Coleman, Katz, Menzel (1957). The diffusion of an innovation among physicians Sociometry
- {{cite key="CR42" label="42." text="42."}}  ().
- {{cite key="CR43" doi="10.1073/pnas.0506806103" pmid="16537428" label="43." text="Chen et al., 2006"}} Chen, Hall, Chklovskii (2006). Wiring optimization can relate neuronal structure and function Proc. Natl. Acad. Sci. USA
- {{cite key="CR44" doi="10.1093/comnet/cnu038" label="44." text="De et al., 2015"}} De Domenico, Porter, Arenas (2015). Muxviz: A tool for multilayer analysis and visualization of networks J. Complex Netw.
- {{cite key="CR45" label="45." text="De et al., 2015"}} De Domenico, Lancichinetti, Arenas et al. (2015). Identifying modular flows on multilayer networks reveals highly overlapping organization in interconnected systems Phys. Rev. X
- {{cite key="CR46" doi="10.1093/nar/gkj109" pmid="16381927" label="46." text="Stark et al., 2006"}} Stark (2006). Biogrid: A general repository for interaction datasets Nucleic Acids Research
- {{cite key="CR47" doi="10.1093/nar/gky868" pmid="30247620" label="47." text="Davis et al., 2019"}} Davis (2019). The comparative toxicogenomics database: Update 2019 Nucleic Acids Res.
- {{cite key="CR48" label="48." text="48."}}  ().
- {{cite key="CR49" label="49." text="49."}}  ().
- {{cite key="CR50" doi="10.1038/ncomms5212" pmid="24967666" label="50." text="Zhou et al., 2014"}} Zhou, Menche, Barabási et al. (2014). Human symptoms-disease network Nat. Commun.
- {{cite key="CR51" doi="10.1038/ncomms5022" pmid="24959948" label="51." text="Jensen et al., 2014"}} Jensen (2014). Temporal disease trajectories condensed from population-wide registry data covering 6.2 million patients Nat. Commun.
- {{cite key="CR52" doi="10.1016/j.cels.2015.10.001" pmid="26594663" label="52." text="Pratt et al., 2015"}} Pratt (2015). Ndex, the network data exchange Cell Syst.
- {{cite key="CR53" doi="10.1093/nar/gkt1102" pmid="24243840" label="53." text="Croft et al., 2014"}} Croft (2014). The reactome pathway knowledgebase Nucleic Acids Res.
- {{cite key="CR54" doi="10.15252/msb.20167490" pmid="28596423" label="54." text="Drew et al., 2017"}} Drew (2017). Integration of over 9,000 mass spectrometry experiments builds a global map of human protein complexes Mol. Syst. Biol.
- {{cite key="CR55" doi="10.1093/nar/gky973" pmid="30357367" label="55." text="Giurgiu et al., 2019"}} Giurgiu (2019). Corum: The comprehensive resource of mammalian protein complexes-2019 Nucleic Acids Res.
- {{cite key="CR56" doi="10.15252/msb.20209923" pmid="33749993" label="56." text="56."}}  ().
- {{cite key="CR57" label="57." text="57."}}  ().
- {{cite key="CR58" label="58." text="58."}}  ().
- {{cite key="CR59" label="59." text="59."}}  ().
- {{cite key="CR60" doi="10.1016/j.knosys.2018.03.022" label="60." text="Goyal et al., 2018"}} Goyal, Ferrara (2018). Graph embedding techniques, applications, and performance: A survey Knowl.-Based Syst.
- {{cite key="CR61" label="61." text="Fernández et al., 2018"}} Fernández (2018).  Learning From Imbalanced Data Sets
- {{cite key="CR62" label="62." text="62."}}  ().
- {{cite key="CR63" doi="10.1093/nar/gkz1021" pmid="31680165" label="63." text="Piñero et al., 2020"}} Piñero (2020). The disgenet knowledge platform for disease genomics: 2019 update Nucleic Acids Res.
- {{cite key="CR64" doi="10.1038/s41467-018-07882-8" pmid="30867426" label="64." text="Cheng et al., 2019"}} Cheng, Kovács, Barabási (2019). Network-based prediction of drug combinations Nat. Commun.
- {{cite key="CR65" label="65." text="Buchta et al., 2012"}} Buchta, Kober, Feinerer et al. (2012). Spherical k-means clustering J. Stat. Softw.
- {{cite key="CR66" label="66." text="66."}}  ().
- {{cite key="CR67" doi="10.1126/science.1084125" pmid="12702809" label="67." text="De et al., 2003"}} De Sandre-Giovannoli (2003). Lamin a truncation in Hutchinson–Gilford progeria Science
- {{cite key="CR68" doi="10.1007/s10522-013-9421-z" pmid="23572278" label="68." text="Montesanto et al., 2013"}} Montesanto (2013). Common polymorphisms in nitric oxide synthase (nos) genes influence quality of aging and longevity in humans Biogerontology
- {{cite key="CR69" doi="10.1182/blood.2019000200" pmid="31311815" label="69." text="Davizon-Castillo et al., 2019"}} Davizon-Castillo (2019). Tnf-\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \begin{document}$$\alpha $$\end{document}α-driven inflammation and mitochondrial dysfunction define the platelet hyperreactivity of aging Blood
- {{cite key="CR70" doi="10.1101/gad.197954.112" pmid="23019125" label="70." text="Osorio et al., 2012"}} Osorio (2012). Nuclear lamina defects cause atm-dependent nf-\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \begin{document}$$\kappa $$\end{document}κb activation and link accelerated aging to a systemic inflammatory response Genes Dev.
- {{cite key="CR71" doi="10.1016/j.mad.2009.03.001" pmid="19428457" label="71." text="Decker et al., 2009"}} Decker, Chavez, Vulto et al. (2009). Telomere length in Hutchinson–Gilford progeria syndrome Mech. Ageing Dev.
- {{cite key="CR72" doi="10.3389/fgene.2013.00129" pmid="23847654" label="72." text="Saha et al., 2013"}} Saha (2013). Dna damage accumulation and trf2 degradation in atypical werner syndrome fibroblasts with lmna mutations Front. Genet.
- {{cite key="CR73" doi="10.1093/nar/gkn385" pmid="18583366" label="73." text="Sowd et al., 2008"}} Sowd, Lei, Opresko (2008). Mechanism and substrate specificity of telomeric protein pot1 stimulation of the werner syndrome helicase Nucleic Acids Res.
- {{cite key="CR74" doi="10.1038/s41467-017-00935-4" pmid="28986560" label="74." text="Hosokawa et al., 2017"}} Hosokawa (2017). The telomere binding protein pot1 maintains haematopoietic stem cell activity with age Nat. Commun.
- {{cite key="CR75" doi="10.1038/s41392-018-0034-5" pmid="31815007" label="75." text="Li et al., 2019"}} Li (2019). Seryl trna synthetase cooperates with pot1 to regulate telomere length and cellular senescence Signal Trans. Target. Ther.
- {{cite key="CR76" doi="10.1093/gerona/61.6.575" pmid="16799139" label="76." text="Maggio et al., 2006"}} Maggio, Guralnik, Longo et al. (2006). Interleukin-6 in aging and chronic disease: A magnificent pathway J. Gerontol. A
- {{cite key="CR77" doi="10.1016/j.redox.2016.10.014" pmid="27846439" label="77." text="Zhang et al., 2017"}} Zhang (2017). A new role for oxidative stress in aging: The accelerated aging phenotype in sod1-/- mice is correlated to increased cellular senescence Redox Biol.
- {{cite key="CR78" doi="10.18632/aging.100423" pmid="22278880" label="78." text="Velarde et al., 2012"}} Velarde, Flynn, Day et al. (2012). Mitochondrial oxidative stress caused by sod2 deficiency promotes cellular senescence and aging phenotypes in the skin Aging
- {{cite key="CR79" doi="10.1001/archderm.1987.01660260111026" pmid="3545087" label="79." text="Kraemer et al., 1987"}} Kraemer, Lee, Scotto (1987). Xeroderma pigmentosum: Cutaneous, ocular, and neurologic abnormalities in 830 published cases Arch. Dermatol.
- {{cite key="CR80" pmid="8317483" label="80." text="Vermeulen et al., 1993"}} Vermeulen, Jaeken, Jaspers et al. (1993). Xeroderma pigmentosum complementation group g associated with cockayne syndrome Am. J. Hum. Genet.
- {{cite key="CR81" doi="10.1046/j.1523-1747.2000.00093.x" pmid="10998144" label="81." text="Capulas et al., 2000"}} Capulas (2000). Ultraviolet-b-induced apoptosis and cytokine release in xeroderma pigmentosum keratinocytes J. Investig. Dermatol.
- {{cite key="CR82" doi="10.1038/sj.onc.1207317" pmid="14661063" label="82." text="Arnott et al., 2004"}} Arnott (2004). Expression of both tnf-\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \begin{document}$$\alpha $$\end{document}α receptor subtypes is essential for optimal skin tumour development Oncogene
- {{cite key="CR83" doi="10.1073/pnas.89.19.9215" pmid="1409627" label="83." text="Lu et al., 1992"}} Lu, Vickers, Kerbel (1992). Interleukin 6: a fibroblast-derived growth inhibitor of human melanoma cells from early but not advanced stages of tumor progression Proc. Natl. Acad. Sci. USA
- {{cite key="CR84" doi="10.3390/cancers12061661" pmid="32585852" label="84." text="Yuan et al., 2020"}} Yuan (2020). Braf mutant melanoma adjusts to braf/mek inhibitors via dependence on increased antioxidant sod2 and increased reactive oxygen species levels Cancers
- {{cite key="CR85" doi="10.1002/humu.10179" pmid="12619107" label="85." text="Giglia-Mari et al., 2003"}} Giglia-Mari, Sarasin (2003). Tp53 mutations in human skin cancers Hum. Mutat.
- {{cite key="CR86" doi="10.1182/blood-2019-01-895698" pmid="30914417" label="86." text="Sarasin et al., 2019"}} Sarasin (2019). Familial predisposition to tp53/complex karyotype mds and leukemia in dna repair-deficient xeroderma pigmentosum Blood
- {{cite key="CR87" doi="10.1002/jcp.21029" pmid="17352405" label="87." text="Klemke et al., 2007"}} Klemke, Weschenfelder, Konstandin et al. (2007). High affinity interaction of integrin \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \begin{document}$$\alpha $$\end{document}α4\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \begin{document}$$\beta $$\end{document}β1 (vla-4) and vascular cell adhesion molecule 1 (vcam-1) enhances migration of human melanoma cells across activated endothelial cell layers J. Cell. Physiol.
- {{cite key="CR88" doi="10.15252/embr.201744523" pmid="29217659" label="88." text="Hazawa et al., 2018"}} Hazawa (2018). Rock-dependent phosphorylation of nup 62 regulates p63 nuclear transport and squamous cell carcinoma proliferation EMBO Rep.
- {{cite key="CR89" doi="10.1073/pnas.94.16.8658" pmid="9238033" label="89." text="Taylor et al., 1997"}} Taylor (1997). Xeroderma pigmentosum and trichothiodystrophy are associated with different mutations in the xpd (ercc2) repair/transcription gene Proc. Natl. Acad. Sci. USA
- {{cite key="CR90" doi="10.1136/jmg.2008.060020" pmid="18611980" label="90." text="Renou et al., 2008"}} Renou (2008). Heart-hand syndrome of Slovenian type: A new kind of laminopathy J. Med. Genet.
- {{cite key="CR91" doi="10.1210/jc.2008-0123" pmid="18796515" label="91." text="Agarwal et al., 2008"}} Agarwal, Kazachkova, Ten et al. (2008). Severe mandibuloacral dysplasia-associated lipodystrophy and progeria in a young girl with a novel homozygous arg527cys lmna mutation J. Clin. Endocrinol. Metab.
- {{cite key="CR92" pmid="25027075" label="92." text="Sinha et al., 2014"}} Sinha, Ghosh, Raghunath (2014). Progeria: A rare genetic premature ageing disorder Indian J. Med. Res.
- {{cite key="CR93" doi="10.1016/j.ahj.2007.07.038" pmid="18035086" label="93." text="van et al., 2007"}} van Tintelen (2007). High yield of LMNA mutations in patients with dilated cardiomyopathy and/or conduction disease referred to cardiogenetics outpatient clinics Am. Heart J.
- {{cite key="CR94" doi="10.1093/nar/gkz369" pmid="31066453" label="94." text="Raudvere et al., 2019"}} Raudvere (2019). g: Profiler: A web server for functional enrichment analysis and conversions of gene lists (2019 update) Nucleic acids Res.
- {{cite key="CR95" doi="10.1101/cshperspect.a000760" pmid="20182615" label="95." text="Worman et al., 2010"}} Worman, Östlund, Wang (2010). Diseases of the nuclear envelope Cold Spring Harbor Perspect. Biol.
- {{cite key="CR96" doi="10.1086/321295" pmid="11443545" label="96." text="Graham et al., 2001"}} Graham (2001). Cerebro-oculo-facio-skeletal syndrome with a nucleotide excision-repair defect and a mutated xpd gene, with prenatal diagnosis in a triplet pregnancy Am. J. Hum. Genet.
- {{cite key="CR97" doi="10.1093/carcin/bgm282" pmid="18174245" label="97." text="Sugasawa et al., 2008"}} Sugasawa (2008). Xeroderma pigmentosum genes: functions inside and outside DNA repair Carcinogenesis
- {{cite key="CR98" doi="10.1038/ng.3125" pmid="25352099" label="98." text="Hiom et al., 2014"}} Hiom (2014). Sprtn is a new player in an old story Nat. Genet.
- {{cite key="CR99" label="99." text="Khosla et al., 2019"}} Khosla, Setty, Anand (2019). A comparative study for unsupervised network representation learning IEEE Trans. Knowl. Data Eng.
- {{cite key="CR100" doi="10.1371/journal.pone.0139204" pmid="26413834" label="100." text="Badhwar et al., 2015"}} Badhwar, Bagler (2015). Control of neuronal network in caenorhabditis elegans PloS ONE
- {{cite key="CR101" doi="10.1007/s10329-018-0686-3" pmid="30220057" label="101." text="Smith-Aguilar et al., 2019"}} Smith-Aguilar, Aureli, Busia et al. (2019). Using multiplex networks to capture the multidimensional nature of social structure Primates
- {{cite key="CR102" doi="10.1038/srep14830" pmid="26445169" label="102." text="Johnson et al., 2015"}} Johnson (2015). Spillover and pandemic properties of zoonotic viruses with high host plasticity Sci. Rep.
- {{cite key="CR103" doi="10.1073/pnas.1811115115" pmid="30463945" label="103." text="Liu et al., 2018"}} Liu (2018). Measurability of the epidemic reproduction number in data-driven contact networks Proc. Natl. Acad. Sci. USA
- {{cite key="CR104" doi="10.1038/srep30286" pmid="27461469" label="104." text="Saracco et al., 2016"}} Saracco, Di Clemente, Gabrielli et al. (2016). Detecting early signs of the 2007–2008 crisis in the world trade Sci. Rep.
- {{cite key="CR105" doi="10.1371/journal.pone.0206672" pmid="30383800" label="105." text="Lenormand et al., 2018"}} Lenormand (2018). Multiscale socio-ecological networks in the age of information PloS ONE
