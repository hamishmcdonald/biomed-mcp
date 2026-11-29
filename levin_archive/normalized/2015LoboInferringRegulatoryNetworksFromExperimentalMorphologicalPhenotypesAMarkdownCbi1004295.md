---
title: "Inferring regulatory networks from experimental morphological phenotypes: a computational method reverse-engineers planarian regeneration , PLoS Computational Biology , 11(6): e1004295"
year: "2015"
doi: "10.1371/journal.pcbi.1004295"
source_format: "markdown"
source_path: "levin_archive\papers\2015LoboInferringRegulatoryNetworksFromExperimentalMorphologica.md"
quality: "ok"
quality_reasons: ""
---

# Inferring regulatory networks from experimental morphological phenotypes: a computational method reverse-engineers planarian regeneration , PLoS Computational Biology , 11(6): e1004295

## Abstract

Transformative applications in biomedicine require the discovery of complex regulatory networks that explain the development and regeneration of anatomical structures, and reveal what external signals will trigger desired changes of large-scale pattern. Despite recent advances in bioinformatics, extracting mechanistic pathway models from experimental morphological data is a key open challenge that has resisted automation. The fundamental difficulty of manually predicting emergent behavior of even simple networks has limited the models invented by human scientists to pathway diagrams that show necessary subunit interactions but do not reveal the dynamics that are sufficient for complex, self-regulating pattern to emerge. To finally bridge the gap between high-resolution genetic data and the ability to understand and control patterning, it is critical to develop computational tools to efficiently extract regulatory pathways from the resultant experimental shape phenotypes. For example, planarian regeneration has been studied for over a century, but despite increasing insight into the pathways that control its stem cells, no constructive, mechanistic model has yet been found by human scientists that explains more than one or two key features of its remarkable ability to regenerate its correct anatomical pattern after drastic perturbations. We present a method to infer the molecular products, topology, and spatial and temporal non-linear dynamics of regulatory networks recapitulating in silico the rich dataset of morphological phenotypes resulting from genetic, surgical, and pharmacological experiments. We demonstrated our approach by inferring complete regulatory networks explaining the outcomes of the main functional regeneration experiments in the planarian literature; By analyzing all the datasets together, our system inferred the first systems-biology comprehensive dynamical model explaining patterning in planarian regeneration. This method provides an automated, highly generalizable framework for identifying the underlying control mechanisms responsible for the dynamic regulation of growth and form.

## Author Summary

Developmental and regenerative biology experiments are producing a huge number of morphological phenotypes from functional perturbation experiments. However, existing pathway models do not generally explain the dynamic regulation of anatomical shape due to the difficulty of inferring and testing non-linear regulatory networks responsible for appropriate form, shape, and pattern. We present a method that automates the discovery and testing of regulatory networks explaining morphological outcomes directly from the resultant phenotypes, producing network models as testable hypotheses explaining regeneration data. Our system integrates a formalization of the published results in planarian regeneration, an in silico simulator in which the patterning properties of regulatory networks can be quantitatively tested in a regeneration assay, and a machine learning module that evolves networks whose behavior in this assay optimally matches the database of planarian results. We applied our method to explain the key experiments in planarian regeneration, and discovered the first comprehensive model of anterior-posterior patterning in planaria under surgical, pharmacological, and genetic manipulations. Beyond the planarian data, our approach is readily generalizable to facilitate the discovery of testable regulatory networks in developmental biology and biomedicine, and represents the first developmental model discovered de novo from morphological outcomes by an automated system.

Citation: Lobo D, Levin M 2015 Inferring Regulatory Networks from Experimental Morphological Phenotypes: A Computational Method Reverse-Engineers Planarian Regeneration. PLoS Comput Biol 11(6):
 e1004295.

 {{cite key="10.1371/journal.pcbi.1004295" doi="10.1371/journal.pcbi.1004295" text="10.1371/journal.pcbi.1004295"}}

Editor: Jeffrey J. Saucerman, University of Virginia, UNITED STATES

Received: November 24, 2014; Accepted: April 21, 2015; Published: June 4, 2015

Copyright: © 2015 Lobo, Levin. This is an open access article distributed under the terms of the Creative Commons Attribution License , which permits unrestricted use, distribution, and reproduction in any medium, provided the original author and source are credited

Data Availability: All relevant data are within the paper and its Supporting Information files.

Funding: This work was supported by NSF grant EF-1124651, NIH grant GM078484, USAMRMC grant W81XWH-10-2-0058, and the Mathers Foundation. Computation used the Extreme Science and Engineering Discovery Environment (XSEDE), which is supported by NSF grant OCI-1053575, and a cluster computer awarded by Silicon Mechanics. The funders had no role in study design, data collection and analysis, decision to publish, or preparation of the manuscript.

Competing interests: The authors have declared that no competing interests exist.

## Introduction

Advances in developmental biology and regenerative medicine require a mechanistic understanding of the generation and repair processes that construct and repair complex anatomical structures [ 1 ]. For example, a salamander can regenerate complete limbs, eyes, tails, and jaws [ 2 ]; a tail grafted to its flank will, within a few months, becomes re-patterned into a structure more appropriate to its new location—a limb [ 3 , 4 ]. During metamorphosis, tadpole faces with very abnormal organ positions become transformed into normal frog faces, as each organ undergoes evolutionarily-novel movements to ensure that it ends up in the right position relative to the others [ 5 ]. Planarian flatworms regenerate their complex body from almost any surgical amputation, and cease new growth and remodeling when their correct body pattern has been restored [ 6 ]. Learning to understand and harness these high-order pattern control programs is of high importance not only to basic developmental and evolutionary biology, but also underlies the roadmap to transformative advances in regenerative medicine, birth defects, and synthetic bioengineering.

High-resolution genetic analyses are revealing an increasing number of regulatory genes, while developmental and regenerative research is producing a rich dataset of in vivo experimental manipulations and their resultant morphological phenotypes [ 7 ]. Unfortunately, our ability to understand and manipulate 3-dimensional patterning outcomes has not kept pace. A fundamental gap exists between the gene products experimentally identified as necessary for producing a morphological phenotype, and a mechanistic regulatory network that would be sufficient to explain exactly how and why a complex morphology is generated in the precisely correct size, shape, and orientation [ 8 – 10 ]. There exist individual examples of models that incorporate geometry [ 11 – 19 ] and attempt to understand the dynamics of patterning [ 20 – 29 ], but the most prevalent arrow diagrams derived from genetic experiments largely do not specify, constrain, or explain the remarkable geometry and regenerative regulation of biological systems.

Finding the mechanisms responsible for a given set of anatomical phenotypic data remains a significant challenge due to the non-linearity of many biological processes [ 30 ]. The increasing deluge of genetic data does not generally result in constructivist models that truly explain dynamic morphogenesis of living structures because it is simply too hard for human scientists to invent a model with all of the appropriate higher-order patterning properties. Indeed each additional dataset on patterning outcomes from some perturbation makes it more difficult, not easier, to come up with a model that matches all of the results. Thus, there is a clear need for automated tools to assist in the discovery of mechanistic models that explain the ever-increasing set of functional phenotypic results in the scientific literature on developmental and regenerative biology [ 1 ].

Tremendous progress has been made in developing bioinformatics tools for the reverse-engineering of dynamical models of regulatory networks from microarrays and quantitative PCR gene expression profiling data [ 31 – 43 ] as well as of metabolic networks from time-series concentration data [ 44 – 46 ]. However, these approaches produce models lacking spatial information and are not applicable to patterning and morphological experimental data. Indeed, inferring characterized regulatory networks from experimental resultant spatial patterns is exceedingly challenging due to the difficulties in robustly quantifying phenotypic data [ 47 ], evaluating spatial-temporal models with these data [ 48 ], and automatically characterizing known and unknown products and their underlying complex, non-linear interactions resulting in the desired patterning behavior [ 49 , 50 ]. The gene circuit method [ 51 – 53 ] and subsequent automated approaches [ 54 – 63 ] have successfully reverse engineered a complex dynamical regulatory network from spatial data: the gap gene network controlling Drosophila blastoderm patterning. However, these methods are still limited to quantitative 1-dimensional gene expression data and are not amenable for morphological phenotypes resulting from surgical manipulations and genetic and pharmacological treatments that are common in developmental and regenerative biology.

No tools yet exist for mining the published datasets of experimental morphological data in regeneration and developmental biology. The complexity of anatomical and morphological data, the elaborate surgical, genetic, and pharmacological perturbation experiments, and the lack of methods to formalize in a mathematical language these data prevent us from reverse-engineering the key regulatory networks in development and regeneration. In consequence, the discovery of mechanistic regulatory networks has not kept pace with the increasing generation of phenotypic data from perturbation experiments. For example, despite over 100 years of focused attention, no quantitative model has been found that reproduces more than a few of the main features of the rich functional dataset on planarian regeneration [ 64 ]. We have learned much about the molecular pathways regulating stem cell decision-making [ 65 , 66 ], but the understanding of axial polarity, morphogenesis, and persistent changes to the bodyplan [ 67 ] still lacks constructivist models. In order to make use of the ever-increasing data on patterning outcomes of genetic, pharmacological, and surgical experiments, bioinformatics must be extended to anatomy and pattern formation.

We present here an automated method for the discovery of regulatory networks explaining the morphological patterning results from surgical, genetic, and pharmacological perturbation experiments ( Fig 1 ). Our system integrates a formalization of the published results in planarian regeneration, a versatile in silico simulator in which the patterning properties of any regulatory network can be quantitatively tested in a regeneration assay, and a machine learning module that evolves networks whose patterning behavior optimally matches the dataset of planarian results. We demonstrate that regulatory networks comprising specific biological products can be automatically inferred from phenotypic morphological data resulting from functional experiments by an evolutionary computation process. The formalized experimental descriptions of surgical manipulations, genetic and pharmacologic treatments, and resultant phenotypes are used to infer the necessary and sufficient molecular products, their interactions, and the spatial and temporal dynamics of a regulatory network explaining the given set of phenotypic experiments.

- PNG larger image

- TIFF original image

( A ) Surgical, genetic, and pharmacological experiments result in a set of patterning phenotypes. ( B ) Using a mathematical functional ontology, the experimental manipulations and the resultant phenotypes are formalized in a database. ( C ) Without any further knowledge beyond that dataset, the algorithm automatically infers a regulatory network that, when quantitatively modeled in a simulator, explains all the resultant phenotypes in the experiments. Discovered regulatory networks comprise specific genetic products ( β-catenin , notum , wnt1 ), phenotypic products (head, trunk, tail, wound signal), and yet-unidentified products (labeled with single letters, e.g. ‘a’). Products can travel intercellularly (dashed border) or be intracellularly confined (solid border). Regulatory interactions can activate (blue lines) or repress (red lines) a product and these can be combined in a necessary (dashed lines) or sufficient (solid lines) fashion.

( A ) Surgical, genetic, and pharmacological experiments result in a set of patterning phenotypes. ( B ) Using a mathematical functional ontology, the experimental manipulations and the resultant phenotypes are formalized in a database. ( C ) Without any further knowledge beyond that dataset, the algorithm automatically infers a regulatory network that, when quantitatively modeled in a simulator, explains all the resultant phenotypes in the experiments. Discovered regulatory networks comprise specific genetic products ( β-catenin , notum , wnt1 ), phenotypic products (head, trunk, tail, wound signal), and yet-unidentified products (labeled with single letters, e.g. ‘a’). Products can travel intercellularly (dashed border) or be intracellularly confined (solid border). Regulatory interactions can activate (blue lines) or repress (red lines) a product and these can be combined in a necessary (dashed lines) or sufficient (solid lines) fashion.

{{cite key="10.1371/journal.pcbi.1004295.g001" doi="10.1371/journal.pcbi.1004295.g001" text="10.1371/journal.pcbi.1004295.g001"}}

In inferring regulatory networks from phenotypic experimental data, unambiguous mathematical formalisms must be used to describe the relevant characteristics of the experimental dataset to explain ( Fig 1 ). To this purpose, we used a functional mathematical ontology with an adequate level of abstraction for the formalization of developmental and regenerative experiments [ 47 ]. In contrast to ontologies based on natural language, our functional ontology uses mathematical language for unambiguously describing the experimental procedures as a hierarchy of elemental actions and their morphological outcomes as a set of interconnected body regions (head, trunk, and tail). Thus, the formalized experimental procedures can be reliably performed in a simulator in silico , and the phenotypes of the formalized experiments are amenable to automated comparison with the predictions of models. Using an evolutionary algorithm search module, our system discovered the first quantitative, constructive model that predicts the main features of planarian regeneration.

## Results

### Method to infer regulatory networks from morphological outcomes

We developed a generalized method to infer regulatory networks from a set of formalized, morphology-based experiments ( Fig 2 ). Focusing on the planarian regeneration data [ 68 ] for the first proof-of-principle, our goal was to identify a regulatory network that could be executed on every cell in a virtual worm such that the patterning outcomes of simulated experiments would match the published data. Based on evolutionary computation principles [ 69 ], the algorithm maintains an evolving population of candidate regulatory networks for searching the space of possible networks. The algorithm searches simultaneously for the necessary products, topology, specific regulatory interactions, and parameters of the regulatory networks, which are implemented as a non-linear system of partial differential equations. Nodes in the regulatory network can represent either signaling products or special products with a phenotypic meaning specific to the dataset (head, trunk, and tail regions in the worm).

- PNG larger image

- TIFF original image

Taking a dataset of formalized experiments as input, the algorithm cyclically generates candidate regulatory networks, simulates the experimental manipulations, and discards the networks with the highest errors (lowest predictive power); this process is repeated until a network with zero error is found.

Taking a dataset of formalized experiments as input, the algorithm cyclically generates candidate regulatory networks, simulates the experimental manipulations, and discards the networks with the highest errors (lowest predictive power); this process is repeated until a network with zero error is found.

{{cite key="10.1371/journal.pcbi.1004295.g002" doi="10.1371/journal.pcbi.1004295.g002" text="10.1371/journal.pcbi.1004295.g002"}}

The initial population of candidate regulatory networks is made of simple networks with random regulations and parameters. New regulatory networks are created in each generation, by combining two existent (parent) regulatory networks from the current population and probabilistically adding and removing products and regulations, and altering their parameters (see methods section). The population is cyclically updated replacing old regulatory networks with the new regulatory networks that better fit the experimental dataset. The algorithm stops when a regulatory network is found that perfectly reproduces the same resultant phenotypes in all the experiments as formalized in the input dataset.

Our system uses in silico experiments equivalent to the in vivo experiments formalized in the dataset to evaluate the predictive ability of candidate regulatory networks. For this, we implemented a simulator capable of performing the same kind of experiments formalized in the dataset, including surgical manipulations and genetic and pharmacological perturbations. An experiment stored in the dataset is simulated using a specific regulatory network in two stages: the wild-type morphology stage where the regulatory network can reach a stable state and the experimental stage where the resultant phenotypes are obtained. During the first stage, the product concentrations are initialized and the system of partial differential equations with this initial condition is numerically solved for a constant time interval. Phenotypic products are initialized to match the morphological regions pattern (head-trunk-tail) of the formalized wild-type morphology, while the signaling products are set to a continuous parameter value automatically found by the inferring method for each product. The second stage proceeds by applying the surgical manipulations and pharmacological treatments. Surgical manipulations change the system boundaries, while genetic and pharmacological treatments alter specific parameters of the differential equations corresponding to the perturbed products. Next, the new system of partial differential equations with the new initial condition and boundary is numerically solved for an additional constant time interval. The final state represents the resultant phenotype corresponding to the simulated experiment.

Thus, each candidate network model is tested in a virtual worm, under simulated experiments, to determine its patterning properties in each case. Then, to determine the quality of a candidate regulatory network, the algorithm compares the resultant phenotypes from the simulation of each experiment with real published data in our planarian database [ 47 , 70 ]. To quantitatively ascertain the predictive quality of each model (how well it matches the available data), we calculate a composite error score representing how well each experiment’s final pattern matches the known result of such an experiment in real planaria. For this purpose, we implemented a phenotypic distance metric that measures how different any two morphological phenotypes are [ 71 ]. The metric calculates the average differences between the phenotypic product concentrations of the two phenotypes. The predictive error of a regulatory network is then calculated as the average phenotypic distance between the resultant phenotypes from the simulated experiments and those corresponding to the formalized experimental dataset.

Using this algorithmic approach, we inferred novel regulatory networks ( Fig 3 and S1 – S6 Movies) explaining the experimental data presented in a selection of key papers [ 72 – 79 ] studying the head-versus-tail regeneration decision making in the planarian flatworms S . mediterranea and D . japonica . First, we formalized datasets containing the surgical manipulations, pharmacological and genetic treatments, and their resultant experimental phenotypes for each of the selected papers. We next applied the method individually to each dataset to infer the subjacent regulatory networks explaining the experimental data presented on each of the papers. For each dataset, the algorithm found a complete system of differential equations ( S1 File ) that represent a regulatory network explaining the dynamical regeneration of the correct position, 2D shape, and proportions of the head, trunk, and tail regions of all the experimental phenotypes in each dataset.

- PNG larger image

- TIFF original image

The algorithm infers both the parameters and topology of the regulatory networks containing specific experimentally-perturbed products when available and unknown products when necessary, and explaining the regeneration dynamics of the correct position, shape, and proportions of the head, trunk, and tail regions of the worm for all the experiments in each dataset. ( A ) β-catenin / APC knock-down experiments. ( B ) wnt1 / wnt11-5 knock-down experiments [ 75 ]. ( C) β-catenin / notum / wnt1 knock-down experiments [ 76 ]; ( D ) β-catenin / hh / wnt1 / ptc knock-down experiments [ 77 ]; ( E ) Gap junction communication blockage with octanol [ 78 ]; ( F ) Classical trunk/anterior/posterior fragment cuts [ 79 ].

The algorithm infers both the parameters and topology of the regulatory networks containing specific experimentally-perturbed products when available and unknown products when necessary, and explaining the regeneration dynamics of the correct position, shape, and proportions of the head, trunk, and tail regions of the worm for all the experiments in each dataset. ( A ) β-catenin / APC knock-down experiments. ( B ) wnt1 / wnt11-5 knock-down experiments [ 75 ]. ( C) β-catenin / notum / wnt1 knock-down experiments [ 76 ]; ( D ) β-catenin / hh / wnt1 / ptc knock-down experiments [ 77 ]; ( E ) Gap junction communication blockage with octanol [ 78 ]; ( F ) Classical trunk/anterior/posterior fragment cuts [ 79 ].

{{cite key="10.1371/journal.pcbi.1004295.g003" doi="10.1371/journal.pcbi.1004295.g003" text="10.1371/journal.pcbi.1004295.g003"}}

Remarkably, without any prior knowledge of genetic expression patterns or regulatory interactions among genes, but using only the pharmacological, genetic, and surgical experimental perturbations and the position, shape, and proportions of their morphological outcomes (encoded as head, trunk, and tail regions), the algorithm discovered the correct known regulatory pathways of several signaling mechanisms ( Fig 3 ). For example, the algorithm discovered the Wnt/β-catenin canonical regulation (Fig 3C and 3D ), the inhibition of head structures and promotion of tail structures by β-catenin (Fig 3A , 3C and 3D ), the inhibition of β-catenin by both APC ( Fig 3A ) and notum ( Fig 3C ), and the cryptic lack of posterior tissue re-specification (remaining as trunk) due to the knock-down of wnt1 and notum ( Fig 3C ), hh ( Fig 3D ), or wnt1 and hh ( Fig 3D ). In addition, several novel regulatory interactions and unidentified products were detected as necessary for the correct prediction of the experiments in the datasets.

Fig 4 shows two experiments performed in silico using the regulatory network discovered from the search of the model in Fig 3A . The concentration dynamics during both experiments are shown for a selection of locations in the virtual worm. In the control experiment ( Fig 4B ), no genetic or pharmacological perturbation was applied to the worm, resulting in the regeneration of the correct head-trunk-tail pattern. However, when β-catenin is blocked in the second experiment ( Fig 4C ), the same regulatory network predicts the regeneration of a double-head worm, which is the exact phenotype resulting from the experiments in vivo . The discovered regulatory network also predicted the known role of APC inhibiting β-catenin , which explains the resultant double-tail phenotype after APC (RNAi) ( Fig 3A ).

- PNG larger image

- TIFF original image

( A ) Regulatory network used in the experiment, corresponding to the inferred network shown in Fig 3A . ( B ) An experiment is performed by loading and initializing the product concentrations according to the wild-type morphology, integrating the network equations, performing the manipulation specified in the experiment, and integrating for a second time the network equations. The product concentrations over time from a selection of locations in the worm are shown. Graph colors correspond to product colors in panel A. ( C ) Knock-down of β-catenin (RNAi) is simulated by setting its production constant to zero, which alters the dynamics of the network and results in the regeneration of a double-head morphology.

( A ) Regulatory network used in the experiment, corresponding to the inferred network shown in Fig 3A . ( B ) An experiment is performed by loading and initializing the product concentrations according to the wild-type morphology, integrating the network equations, performing the manipulation specified in the experiment, and integrating for a second time the network equations. The product concentrations over time from a selection of locations in the worm are shown. Graph colors correspond to product colors in panel A. ( C ) Knock-down of β-catenin (RNAi) is simulated by setting its production constant to zero, which alters the dynamics of the network and results in the regeneration of a double-head morphology.

{{cite key="10.1371/journal.pcbi.1004295.g004" doi="10.1371/journal.pcbi.1004295.g004" text="10.1371/journal.pcbi.1004295.g004"}}

Multiple knock-downs in the wnt1/wnt11-5 regulatory pathway are necessary to perturb the resultant phenotype from a trunk fragment [ 75 ] ( wnt1 and wnt11-5 were known as wntP-1 and wntP-2 , respectively [ 80 ]). When we applied the automated method to this dataset, the resultant model found consisted in a redundant modular network ( Fig 3B ). Fig 5 illustrates the experiments in this dataset performed in silico with the network automatically discovered. The regulatory network presents both wnt1 and wnt11-5 activating the regeneration of tail and inhibiting the regeneration of head, and both of them activated by an unknown common product. Due to this redundancy in the network design, the knock-down of either wnt1 or wnt11-5 results in the same phenotype than the control: the correct head-trunk-tail pattern. However, when both wnt1 and wnt11-5 are simultaneously knocked down, the regenerated phenotype is then a double-head worm, similarly to the phenotypes obtained in vivo .

- PNG larger image

- TIFF original image

( A ) Regulatory network used in the experiments, corresponding to the inferred network shown in Fig 3B . ( B ) First stage of the simulation, where the wild-type morphology is loaded, and the regulatory network is numerically simulated for a constant amount of time, converging to a stable state. The product concentrations of the anterior-posterior middle line are shown during different time steps. ( C-F ) Second stage of the simulation of a set of knock-down experiments. Starting with the resultant stable state in the first stage, the manipulations are performed, and the regulatory network is numerically simulated for a constant amount of time, converging to a stable state. The simulation shows how a simple cut or a single knock-down of either wnt1 or wnt11-5 results in the wild-type morphology, but a double knock-down of both wnt1 and wnt11-5 results in a double-head morphology.

( A ) Regulatory network used in the experiments, corresponding to the inferred network shown in Fig 3B . ( B ) First stage of the simulation, where the wild-type morphology is loaded, and the regulatory network is numerically simulated for a constant amount of time, converging to a stable state. The product concentrations of the anterior-posterior middle line are shown during different time steps. ( C-F ) Second stage of the simulation of a set of knock-down experiments. Starting with the resultant stable state in the first stage, the manipulations are performed, and the regulatory network is numerically simulated for a constant amount of time, converging to a stable state. The simulation shows how a simple cut or a single knock-down of either wnt1 or wnt11-5 results in the wild-type morphology, but a double knock-down of both wnt1 and wnt11-5 results in a double-head morphology.

{{cite key="10.1371/journal.pcbi.1004295.g005" doi="10.1371/journal.pcbi.1004295.g005" text="10.1371/journal.pcbi.1004295.g005"}}

The inferring method iteratively produces regulatory networks that better predict the experiments in the dataset. Fig 6 shows a selection of candidate regulatory networks generated during the search of the model in Fig 3C (see S1 File for the system of equations for each regulatory network). The initial random regulatory networks (generation 0) usually cannot reproduce any of the resultant phenotypes in the dataset, neither maintain the wild type morphology pattern. New candidate regulatory networks are generated by randomly combining previous networks and performing random changes, additions, and deletions, including nodes representing knocked-down genes in the experiments or unknown nodes found de novo . Incrementally, the new candidate networks can explain a higher number of experiments, and the final regulatory network can correctly explain all the experiments in the dataset.

- PNG larger image

- TIFF original image

Networks early in the search have low complexity and a limited capacity to explain the experiments in the dataset. The algorithm produces new networks by adding, deleting, and modifying products and regulations, until a network perfectly explaining all the experiments is found. The networks shown are a selection from the search of the model presented in Fig 3C .

Networks early in the search have low complexity and a limited capacity to explain the experiments in the dataset. The algorithm produces new networks by adding, deleting, and modifying products and regulations, until a network perfectly explaining all the experiments is found. The networks shown are a selection from the search of the model presented in Fig 3C .

{{cite key="10.1371/journal.pcbi.1004295.g006" doi="10.1371/journal.pcbi.1004295.g006" text="10.1371/journal.pcbi.1004295.g006"}}

The time to converge to a satisfactory regulatory network depends on the complexity and quantity of the experiments included in the input dataset ( Fig 7 ). The inferring algorithm is intrinsically parallel, since the simulation and evaluation of a population of candidate regulatory networks can be done independently. Using a parallel implementation of the algorithm in a computer cluster, the time to find a regulatory network from knock-down experiments ranged from an average of one hour for four-experiment datasets to seven hours for eight-experiment datasets. Datasets with experiments blocking the diffusion of a product averaged four hours. The dataset with three classical cut experiments averaged a time to find of 21 hours, suggesting a higher difficulty in inferring de novo all the unknown components in the regulatory network.

- PNG larger image

- TIFF original image

The computation time increases with the number of experiments in the dataset and their complexity. Knock-down experiments (RNAi) are faster to process than diffusion blocking experiments (GJC), with surgical cut experiments being the most difficult to infer. Letters refer to panels in Fig 3 . Error bars denote the standard deviation.

The computation time increases with the number of experiments in the dataset and their complexity. Knock-down experiments (RNAi) are faster to process than diffusion blocking experiments (GJC), with surgical cut experiments being the most difficult to infer. Letters refer to panels in Fig 3 . Error bars denote the standard deviation.

{{cite key="10.1371/journal.pcbi.1004295.g007" doi="10.1371/journal.pcbi.1004295.g007" text="10.1371/journal.pcbi.1004295.g007"}}

We can visualize the evolution of regulatory networks during a search process by tracking the error of the best network (lowest error) in the population and its complexity (the sum of the number of products and number of regulatory interactions in the network) over time ( S1 Fig ). The graphs show how the initial population contains networks with low complexity and high error. Gradually over time, the error of the networks improves, while their complexity increases, until a network with zero error is found by the algorithm. During the search process, regulatory networks can evolve products and regulations that do not participate directly or indirectly in the regulation of phenotypic products, and hence do not affect the dynamics of the phenotypic products ( S2 Fig ). These auxiliary products are not included during the simulation of a regulatory network, but they can evolve independently through neutral mutations, and be reused at later generations by the search algorithm.

We next applied the algorithm to a combined experimental dataset comprising all the selected head-versus-tail planarian regeneration papers to determine whether our approach could identify a comprehensive regulatory network of planarian regeneration ( Fig 8 and S7 Movie ). Remarkably, after 42 hours, the algorithm returned the discovered system of equations ( S1 File ) representing a regulatory network that correctly predicts all 16 experiments included in the dataset. The network comprises seven known regulatory molecules inferred from knock-down experiments, one unknown gap junction-permeable diffusible product inferred from a gap junction blockage experiment, and two unknown general regulatory products. This automatically inferred regulatory network represents the most comprehensive model of planarian regeneration found to date, the only known model that mechanistically explains anterior-posterior polarity determination in planaria under many different functional experiments, and the first patterning model discovered from morphological outcomes by an automated method—a new successful application towards the augmenting of scientific discovery with artificial intelligence [ 81 – 83 ].

- PNG larger image

- TIFF original image

( A ) Regulatory network found by the automated system, which explains the combined phenotypic experimental data of the key publications of head-trunk-tail planarian regeneration. ( B ) Simulation of the 16 experiments comprising the dataset, resulting in the same reported experimental phenotypes. ( C ) Evolution of the error and complexity (number of products and regulations) of the best regulatory network in the population over time during the algorithm search.

( A ) Regulatory network found by the automated system, which explains the combined phenotypic experimental data of the key publications of head-trunk-tail planarian regeneration. ( B ) Simulation of the 16 experiments comprising the dataset, resulting in the same reported experimental phenotypes. ( C ) Evolution of the error and complexity (number of products and regulations) of the best regulatory network in the population over time during the algorithm search.

{{cite key="10.1371/journal.pcbi.1004295.g008" doi="10.1371/journal.pcbi.1004295.g008" text="10.1371/journal.pcbi.1004295.g008"}}

In order to characterize the two unknown regulatory products identified by the algorithm, we searched for products with similar interactions in public molecular interaction databases. Using the MiMI database [ 84 , 85 ], we extracted all the known products (in Homo sapiens ) interacting with the products that were predicted to regulate node ‘b’ ( β-catenin and hh ; see Fig 8 ) and found hnf4 as the only common product interacting with both of them. This is thus an excellent candidate for node ‘b’, and a homolog for this gene has already been found in planaria [ 86 ]. For node ‘a’, we used the STRING database [ 87 ], and identified the Frizzled family of receptors as commonly interacting (with the highest confidence score of 0.9) with β-catenin , wnt1 , and wnt11 . Indeed, several Frizzled protein homologs have been already identified in planaria [ 72 ]; since phenotypes for each individual Frizzled gene product have not yet been uncovered by loss-of-function analyses in the literature (suggesting redundancy), our network’s node ‘a’ likely represents the regulatory actions of several of these family members as a group.

We next tested whether some regulatory pathways were robustly found by the search method—consistently discovered by independent evolutionary searches. To this end, we performed multiple runs of the method with the same comprehensive set of experiments. These searches resulted in three different regulatory networks that can correctly reproduce the complete set of experiments (Fig 9A – 9C ; A being the most parsimonious network that was presented in Fig 8 ). All the regulations shared by these three networks are seen together in a common subnetwork ( Fig 9D ). Remarkably, 14 regulatory interactions were consistently found by the search method, suggesting that these relationships are the most important interactions explaining the comprehensive dataset of experiments.

- PNG larger image

- TIFF original image

( A-C ) Regulatory networks found by the automated system during three different searches with the same 16 experiments of head-trunk-tail planarian regeneration as the input dataset. The three found networks can correctly explain all the experiments in the comprehensive dataset. ( D ) Common regulatory interactions present in the three found networks. These regulations consistently found by the automated method represent the most robust interactions that can be extracted from the comprehensive dataset.

( A-C ) Regulatory networks found by the automated system during three different searches with the same 16 experiments of head-trunk-tail planarian regeneration as the input dataset. The three found networks can correctly explain all the experiments in the comprehensive dataset. ( D ) Common regulatory interactions present in the three found networks. These regulations consistently found by the automated method represent the most robust interactions that can be extracted from the comprehensive dataset.

{{cite key="10.1371/journal.pcbi.1004295.g009" doi="10.1371/journal.pcbi.1004295.g009" text="10.1371/journal.pcbi.1004295.g009"}}

Finally, we tested the robustness and predictive ability of the regulatory networks found by our automated method in an experiment designed to test the predictive value of the discovered models for data they had never seen (not included in the search process). We omitted three key experiments from the comprehensive dataset, and used the automated method to find a regulatory network that could correctly reproduce this reduced (partial) dataset (Fig 10A and 10B ). Crucially, the found regulatory network correctly predicted the outcomes of these three novel experiments—the model correctly explained the outcomes that were not known to it during the search ( Fig 10C ). These results validate the ability of the automated search method to find regulatory networks capable of not only explaining the resultant phenotypes from the experiments performed in vivo included in the learning dataset, but also of predicting the resultant phenotypes from novel experiments. We conclude that the networks uncovered by this system have predictive value for novel results, in addition to helping to understand existing data from which they were extracted.

- PNG larger image

- TIFF original image

( A ) Regulatory network found by the automated system from a reduced comprehensive dataset excluding three experiments. ( B ) Simulations of the reduced dataset of experiments used during the search with the found network result in the regeneration of the correct phenotypes. ( C ) Simulations of the three novel experiments not included during the search with the found network result in the exact correct phenotypes obtained in vivo .

( A ) Regulatory network found by the automated system from a reduced comprehensive dataset excluding three experiments. ( B ) Simulations of the reduced dataset of experiments used during the search with the found network result in the regeneration of the correct phenotypes. ( C ) Simulations of the three novel experiments not included during the search with the found network result in the exact correct phenotypes obtained in vivo .

{{cite key="10.1371/journal.pcbi.1004295.g010" doi="10.1371/journal.pcbi.1004295.g010" text="10.1371/journal.pcbi.1004295.g010"}}

## Discussion

Our system addresses the gap between the wet-lab discovery of genetic regulatory interactions and an understanding of the dynamic patterning behavior of regenerative systems. Comprising (1) a formalized database of functional patterning outcomes in the planarian literature, (2) a simulator in which any (human- or computer-derived) regulatory model can be evaluated for fit to known anatomical data, and (3) a network discovery machine learning method, this system is a first step towards a new bioinformatics of shape. These three modules are integrated into a workflow designed to help human scientists discover mechanistic, constructivist models that optimally match the ever-growing dataset of regeneration data.

Our results demonstrate the discovery of regulatory networks directly from formalized experimental morphological data with the use of an automated computational algorithm—the first automated linkage of morphological output and molecular-genetic underpinnings. With no prior information beyond the input dataset of functional outcomes of surgical, genetic, and pharmacological experiments, the method is capable of identifying the necessary biochemical products and their regulations and parameters that form a system of partial differential equations explaining the resultant phenotypes from the dataset. The networks discovered by our system represent immediately testable hypotheses for the control algorithms underlying regeneration.

Our method improves the current state of the art for reverse-engineering dynamic regulatory networks in several areas. Foremost, our method is the first to be applicable to data containing morphological outcomes and surgical perturbations, which is essential for the regeneration field. Current methods are limited to inferring networks from dimensionless gene expression profiling data or 1-dimensional expression data resulting from genetic perturbations. In contrast, our method is flexible enough to extract regulatory networks directly from resultant 2-dimensional morphological patterning outcomes and to process a wide array of experimental perturbations, including surgical manipulations, pharmacological treatments, and genetic knock-downs. To this end, we implemented a whole-body developmental simulator that differs from current approaches [ 88 – 91 ] in that the input is a formalization of both the experimental surgical and genetic perturbations to perform and the dynamical regulatory model to test. This allows our method to be applicable to the reverse engineering of regulatory networks from the morphological outcomes of developmental systems, previously out of the range of automated inference methods, including the large experimental dataset of regenerative model organisms lacking mechanistic dynamical explanations.

Importantly, our method can infer regulatory networks containing not only the specific products and genes perturbed in the input experimental dataset, but also discover completely de novo unknown products detected as necessary to explain the resultant phenotypes: predict their existence, functional roles in the network, and properties of interaction with known molecular components. This makes our approach applicable to even datasets with perturbations affecting unknown mechanisms, as well as datasets lacking all the experimental perturbations necessary to explain all the experimental data. In this way, our method can infer regulatory pathways not apparent from the input dataset and novel interactions not reported in the literature, whose yet-to-be-characterized products can be identified from the multiple interactome databases available in the literature—these inferences then serve as predictions of the model which can be empirically tested. We are currently implementing an automated method to characterize such unknown products.

The inferred regulatory networks by our method contain more versatile regulatory interactions than previous approaches. Due to their capability to model a diverse set of biological regulations, we employed Hill functions to model the regulation between two products. Using two parameters per interaction (the Hill coefficient and the disassociation constant), the model can accommodate a richer variety of non-linear interactions compared to linear and one-parameter non-linear functions. Furthermore, the regulatory networks inferred by our method improve current approaches by permitting different types of aggregated interactions between multiple regulations for a single product, such as necessary regulations (both regulators are required), sufficient regulations (any regulator is enough), or any combination of them. The high flexibility of the inferred regulatory networks makes our method a very versatile approach.

The discovered regulatory networks reveal several interesting properties of the inference method. Networks matching many functional experiments that quantitatively and qualitatively explain regeneration of anatomical polarity—which had eluded human scientists—could be discovered in acceptable time by an automatic search performed by a computer. Surprisingly, the fully parameterized regulatory networks that were identified by this process are not highly complex tangles, but are similar in complexity to qualitative models proposed by human scientists in the literature and thus readily understandable. Moreover, the discovered networks contain only a few to-be-identified gene products, which facilitate their identification from known interactome data. Indeed, we could manually identify the two gene unknown products found by our method using publicly available molecular interaction databases. Currently, we are developing an automated method to facilitate the characterization of such products. Precise predictions can readily be made from the simulation of novel experiments with the discovered networks, guiding in the design of the best next set of experimental manipulations.

The comprehensive model of planarian regeneration reverse-engineered by our method represents the first quantitative model able to recapitulate regeneration under genetic knock-downs, pharmacological treatments, and surgical manipulations. Unlike conventional arrow diagrams derived from molecular genetic experiments, this system identifies models that not only include necessary components (without which regeneration cannot occur normally), but are fully-specified as a constructive model showing which dynamics are sufficient to give rise to the remarkable pattern homeostasis of planaria. Most models of regeneration are based on generalized mechanisms and do not consider the specific dynamic regulatory mechanisms or network topology necessary to precisely recapitulate the observed patterning phenotypes [ 92 – 96 ]. Meinhardt’s pioneering work on the mechanisms of pattern formation represents the only dynamic models of planarian regeneration proposed to date, based on reaction-diffusion mechanisms and able to recapitulate the head-versus-tail polarity regeneration and midline formation [ 23 , 64 , 97 , 98 ]. However, this approach was purely numerical as a proof of the general dynamic mathematical principles, without characterizing any of the regulatory products, and hence accounting only for surgical amputations. Our model was inferred directly from experimental data and includes particular genetic regulatory components able to precisely predict genetic and pharmacological interventions in addition to surgical manipulations. Hence, the models inferred with our method can be used to predict the morphological outcomes in specific genetic knock-downs.

The method can identify those interactions most strongly implied by the dataset, by performing multiple searches and extracting the common pathways found in the resultant set of regulatory networks. Interestingly, the consensus model found in this way includes most of the genetic regulations of head vs. tail planarian regeneration published in the field to date, as well as novel genetic regulations only discovered recently in other model organisms, such as the inhibition of wnt by notum [ 99 ]. Furthermore, the method can be used as a generable protocol for automatically finding the less-universal regulatory interactions inferred from the data, and for automatically suggesting additional perturbations for in vivo experimental testing. Importantly, the robustness of the method to infer predictive regulatory networks was validated with a subtraction control test, which successfully produced a regulatory network that not only predicted all the experiments in the dataset used during the search, but also predicted the exact resultant phenotypes from a set of new in vivo experiments that were not part of the search process. In summary, these results validate the capacity of our method to reverse engineer robust regulatory networks with a high predictive power.

Although our method has produced the most comprehensive model of planarian regeneration to date, it contains several limitations. We have restricted our experimental formalization and simulation to 2-dimensional spatial data; thus, the discovered models do not yet address the regulatory mechanisms necessary to specify the dorsoventral axis patterning in planaria [ 100 – 103 ], or the detailed patterning of individual internal organs. In addition, the discovered models are deterministic, and do not account for the stochasticity shown by some partial penetrance phenotypes. Adding a stochastic component to such equations does not represent any technical difficulty; however, the computational requirements of the method to quantify the frequency for each of the possible resultant phenotypes in each experiment would increase by several-fold. Because the basic paradigm is fundamentally very flexible, future work will address these limitations, leading to further improvements in the ability to reverse engineer models that are more complete, including specific modeling of the numerous cellular mechanisms that physically implement such outcomes, such as cell migration, division, differentiation, or apoptosis.

Our approach is broadly applicable to any model system whose experimental procedures and anatomical outcomes can be formalized [ 104 , 105 ] and can readily be extended to other problems in morphogenesis, including embryonic development or the programmed self-assembly of hybrid systems such as bioinspired robots [ 106 – 109 ]. The models discovered with this method allow the identification of the key mechanisms and the major regulatory products, including those directly perturbed during the experiments as well as-yet unidentified necessary products, explaining the resultant experimental phenotypes. Such models are required for the identification of intervention strategies to produce desired changes in large-scale shape, for birth defects, regenerative medicine, or synthetic bioengineering research. Our method represents a proof of principle towards the use of evolutionary search and quantitative spatial simulation to help constructively understand complex morphological outcomes in embryogenesis, regeneration, and synthetic bioengineering.

## Methods

We created the input datasets of formalized experiments for the automated search algorithm with the software tool Planform [ 70 ]. Planform uses a functional ontology based on mathematical graphs [ 47 ], a set of interconnected nodes [ 110 ], to unambiguously describe the main characteristics of the morphology, including the overall shape and the location of specific phenotypic regions (head, trunk, and tail regions in the worm). Experimental procedures are described in the ontology as a nested set of basic operations, including amputations, cuts, genetic/pharmacological perturbations, and their parameters. Using the graphical user interface, we created a separated dataset with the phenotypic experiments presented in each of the main publications of head-versus-tail planarian regeneration [ 72 – 79 ], and an additional dataset including all the experiments together.

To apply an automated discovery system capable of finding complex spatial and temporal dynamic networks, we modeled the behavior of gene, protein, and metabolite regulatory network with a system of nonlinear partial differential equations (PDE). Products can act as intercellular signals or be confined intracellularly, decay with time, and be activated or inhibited by other products in the regulatory network. Each product can be regulated by several other products, where interactions can be combined in either a necessary or sufficient fashion.

A regulatory network is made of phenotypic products and signaling products. Phenotypic products represent phenotypic regions in the organism, and as such cannot regulate other products. In this way, morphological features of the phenotype are abstracted as a single product, resulting in inferred regulatory networks centered on the signaling mechanisms and not the molecular details to form specific morphological features. For example, full-body worm phenotypic data are formalized using head, trunk, and tail regions, whereas the inferred networks employ corresponding specific products representing head, trunk, and tail outcomes.

Signaling products can regulate other products, and they can represent the product of specific genes (such as β-catenin or wnt1 ) inferred from the perturbation experiments in the dataset, or be found de novo as necessary by the search algorithm. In addition, special products are used to model specific aspects of an experiment. In particular, we implemented a wound signal product, which is produced in the area adjacent to a surgical cut during an experiment.

Each equation in the system models the production rate of a product as the linear relation between a production term, a decay term, and a diffusion term. The production term is modeled with a combination of Hill functions, a widely-used nonlinear model of biochemical interactions and genetic regulation [ 111 ]. Each Hill function models the activation or repression of a product by another product (including itself). A product can be regulated by several regulatory interactions simultaneously, and these interactions can be grouped in a necessary (both regulators are required to produce the regulated product), sufficient (one regulator is enough to produce the regulated product), or any combination of them. Sufficient interactions are grouped together in a max operator, while necessary interactions are grouped together in a min operator; the set of sufficient interactions is considered as a necessary interaction by itself, and hence it is included inside the min operator. The rate or production is modulated by a production constant, which multiples the result of the combined Hill functions regulation. Products decay in an exponential fashion. Thus, the decay term is modeled with a decay constant multiplying the product current concentration. Intercellular signaling mechanisms are essential in the regulation of developmental and regenerative processes. We modeled the propagation of intercellular signals as a diffusion term in the differential equation, modulated by a diffusion constant. This allows the implementation of products that can propagate intercellularly, carrying signals regulating other products. The diffusion constant of a product can be zero, in which case the product is considered exclusively intracellular.

The following equation illustrates a model of the production of product a as regulated by two necessary products (activator b and inhibitor c ) and two sufficient products (activator d and inhibitor e ): where ρ a is the production constant, η i are the Hill coefficients, α i are the dissociation constants in the Hill functions, λ a is the decay constant, and D a is the diffusion constant.

In summary, each product of a regulatory network is defined according to four parameters (production, decay, and diffusion constants, and the initial concentration value), while each regulatory interaction is defined with three parameters (Hill coefficient, dissociation constant, and whether the regulation is necessary or sufficient). The values of all the parameters are automatically inferred by the search algorithm.

We implemented a simulator able to load morphological phenotypes and perform surgical, genetic, and pharmacological experiments formalized with the functional ontology. The simulator takes as input a formalized experiment with the functional ontology and a regulatory network described with a system of PDEs. The simulator outputs the resultant morphology after numerically integrating the PDE system and performing in silico the formalized experiment. Due to the dynamic boundaries of a developmental and regenerative simulated organism, we implemented an Euler finite difference method [ 112 ] to integrate the set of PDEs corresponding to a regulatory network.

The simulator performs an experiment in two stages. During the first stage, the original wild-type morphology is loaded into the simulator, the initial product concentrations are set according to the model, and the regulatory network defined in the PDE system is integrated for a fixed amount of time. This first stage allows the dynamical system to converge into a steady state, which will be used for the initial state in the second stage. A formalized morphology and regulatory network is loaded into the simulator by setting the initial concentration value for every product in the regulatory network. The concentration of phenotypic products (head, trunk, and tail in the worm dataset) is initialized according to the corresponding phenotypic regions. For example, the positions corresponding with a head region will be initialized with head product concentration of 1.0 and trunk and tail product concentrations of 0.0, whereas the positions corresponding with a trunk region will be initialized with trunk product concentration of 1.0 and head and tail product concentrations of 0.0. Signaling products are initially set homogenously according to either a numerical parameter for each product between 0.0 and 1.0 stored in the model or indicating a configuration similar to a phenotypic product.

During the second stage of the simulation, the surgical manipulations and genetic and pharmacologic perturbations are performed and the PDE system is integrated for another fix amount of time. The final state of the system is the resultant morphology of the in silico experiment. Surgical manipulations change the boundary of the system and set the concentration of all products outside of the new boundaries to zero. A genetic knock-down (RNAi) will eliminate all the activation regulations of the corresponding product. Pharmacological treatments (octanol) will set the corresponding product diffusion constant to zero, simulating a block of gap junction channels.

To calculate the error (predictive power) of a regulatory network, the resultant phenotypes of the simulated experiments using the network are scored by comparing them with the resultant phenotypes from the physical experiments. For this end, we implemented a distance metric between phenotypes.

Wild type planarians can vary their size by about an order of magnitude due to feeding and starvation [ 113 ], a common situation during regenerative experiments where worms may lack the ability to feed. In consequence, we made the distance metric between phenotypes tolerant to small variations between phenotypes. More precisely, the phenotypic metric is invariant in scale, for which the phenotypes are first centered and scaled before comparison. In addition, we included a concentration tolerance parameter ( ε ) and a radius tolerance parameter ( r ) within the metric, as defined below, which even out small differences between phenotypes.

The goal of the search algorithm is to find regulatory networks that produce stable phenotypes, and not transient states that are only temporally similar to the resultant phenotypes of the physical experiments. To bias the search towards stable networks, we included a concentration change penalty that is applied when the maximum concentration change in the last time step of a simulation is higher that certain parameter threshold ( μ ).

We then define a Euclidian distance between two locations a and b that measures the squared averaged distance between a set p of phenotypic products within a tolerance ε : where [ p ] a and [ p ] b are the concentrations of product p in the locations a and b , respectively.

Then, we define a distance metric between two phenotypes A and B of size w-h as the mean logarithmic minimum distance between every location a of phenotype A and every location b inside a radius r from a of phenotype B :

Finally, we define the error of a regulatory network model M for a set E of n experiments as: where is the resultant phenotype of simulating experiment e i with the model M , is the resultant phenotype from the physical experiment e i , is the average concentration change in the last time step of simulating experiment e i with the model M , and μ is the penalty concentration change threshold. The error of a network is calculated with the set of experiments formalized in the input dataset, plus an additional experiment with no surgical manipulation or perturbation to assure that a discovered regulatory network maintains the correct wild type morphology in the absence of any perturbation.

Having an automated measurement of the error of a given regulatory network model for a set of formalized experiments, we then implemented an optimization method to search for models that minimize the error. Our method is flexible enough to find the parameters, the topology, and the necessary products of the network.

We employed an evolutionary algorithm [ 114 ] approach to search for regulatory networks, where a population of candidate networks evolve in parallel until a network with zero error is found. The initial population comprises random networks with random parameters and regulations between the phenotypic products, the wound product, and the genetic and pharmacological perturbed products from the set of experiments to search.

New regulatory networks are produced from existing ones through crossover and mutation operators. A crossover mixes randomly two networks to produce two new networks. Products that are in common between the two networks are copied to the new networks randomly, each network receiving one of each product, while products not shared are distributed randomly between the two new networks. Products are copied to a new regulatory network together with their regulatory links. If the regulatory product of a copied link does not exist in the new network, it is substituted randomly by another regulatory product.

Mutations alter the regulatory network randomly. Each product or link parameter can be substituted by a random value with 1% probability. Products and links are duplicated with 1% probability. After duplicating a product, a new regulatory link and a new regulator link is created for the new product. After duplicating a link, the regulated and regulator products are chosen randomly. Products and links can be deleted with 1.5% probability, except phenotypic and perturbed products in the experiments, which cannot be deleted. These evolutionary parameters are not optimized; however, a higher probability of deletion with respect duplication is necessary to bias the evolution towards simpler networks and prevent bloating [ 115 ].

The evolutionary algorithm stops when a network with zero error is found and the complexity (number of products and links) of the simpler network with zero error have not been decreased for a certain number of generations. This extra evolutionary time is used to simplify the best network found, since the mutation operators are biased towards simpler networks.

Since new regulatory networks in a population can be simulated and evaluated independently, we implemented a parallel version of our evolutionary algorithm in a cluster computer using 256 cores. We used an island distribution approach [ 116 ], which improves performance and preserves genetic diversity by using many independently-evolving subpopulations. We used 32 parallel subpopulations with 64 regulatory networks each. For every 250 generations on average, all subpopulations are randomly paired and their regulatory networks are shuffled randomly; this compensates the trend for a single suboptimal regulatory network to saturate a single subpopulation.

We used the deterministic crowding selection method [ 117 ] with 75% crossover, 1% parameter change mutation, 1% duplication mutation, and 1.5% deletion mutation. All the parameters in the regulatory network can vary in the range (0,1), except the Hill coefficient, which can vary in the range (1,5). To calculate the regulatory network error, we used an Euclidian distance tolerance ε of 0.1, a distance comparison radius r of 2, and a penalty concentration change threshold of 10 –4 . We used 250 extra generations in the criteria to stop the algorithm after a network with zero error is found.

The simulation and search method was implemented in C++ using the Standard Library and the Eigen library ( http://eigen.tuxfamily.org ). Visualizations used the Qt libraries (The Qt Company Ltd.) and the Qwt library (Uwe Rathmann and Josef Wilgen). The software is freely available at http://www.daniel-lobo.com/planarianmodels .

## Supporting Information

### S1 Fig. Error and complexity over time of the best regulatory network of several search processes.

( A-F ) Each panel corresponds with the evolutionary search that resulted in the finding of the regulatory networks shown in Fig 3A – 3F , respectively.

{{cite key="10.1371/journal.pcbi.1004295.s001" doi="10.1371/journal.pcbi.1004295.s001" text="10.1371/journal.pcbi.1004295.s001"}}

(TIF)

### S2 Fig. Regulatory networks can include auxiliary products and regulations that do not affect the dynamics of the network but can evolve through neutral mutations during the search.

( A-F ) Final regulatory networks including known morphological and genetic products, novel products (labeled with letters), and auxiliary products (numbered, light grey) corresponding to the inferred networks shown in Fig 3A – 3F , respectively. Both the auxiliary products and novel products are found de novo by the search algorithm; however, in contrast to the novel products, the auxiliary products do not have regulatory interactions affecting directly or indirectly morphological outcomes (head, trunk, and tail products) and hence are not considered part of the final discovered signaling network.

{{cite key="10.1371/journal.pcbi.1004295.s002" doi="10.1371/journal.pcbi.1004295.s002" text="10.1371/journal.pcbi.1004295.s002"}}

(TIF)

{{cite key="10.1371/journal.pcbi.1004295.s003" doi="10.1371/journal.pcbi.1004295.s003" text="10.1371/journal.pcbi.1004295.s003"}}

(MP4)

{{cite key="10.1371/journal.pcbi.1004295.s004" doi="10.1371/journal.pcbi.1004295.s004" text="10.1371/journal.pcbi.1004295.s004"}}

(MP4)

### S3 Movie. Simulation of β-catenin/notum/wnt1 regulation model.

{{cite key="10.1371/journal.pcbi.1004295.s005" doi="10.1371/journal.pcbi.1004295.s005" text="10.1371/journal.pcbi.1004295.s005"}}

(MP4)

### S4 Movie. Simulation of β-catenin/shh/wnt1/ptc regulation model.

{{cite key="10.1371/journal.pcbi.1004295.s006" doi="10.1371/journal.pcbi.1004295.s006" text="10.1371/journal.pcbi.1004295.s006"}}

(MP4)

{{cite key="10.1371/journal.pcbi.1004295.s007" doi="10.1371/journal.pcbi.1004295.s007" text="10.1371/journal.pcbi.1004295.s007"}}

(MP4)

{{cite key="10.1371/journal.pcbi.1004295.s008" doi="10.1371/journal.pcbi.1004295.s008" text="10.1371/journal.pcbi.1004295.s008"}}

(MP4)

### S7 Movie. Simulation of comprehensive model of planarian regeneration.

{{cite key="10.1371/journal.pcbi.1004295.s009" doi="10.1371/journal.pcbi.1004295.s009" text="10.1371/journal.pcbi.1004295.s009"}}

(MP4)

{{cite key="10.1371/journal.pcbi.1004295.s010" doi="10.1371/journal.pcbi.1004295.s010" text="10.1371/journal.pcbi.1004295.s010"}}

(PDF)

## Acknowledgments

We gratefully acknowledge Chris Fields, Douglas J. Blackiston, Gary S. McDowell, and Junji Morokuma for helpful comments on the manuscript.

## Author Contributions

Conceived and designed the experiments: DL ML. Performed the experiments: DL. Analyzed the data: DL. Contributed reagents/materials/analysis tools: DL ML. Wrote the paper: DL ML.

## References

- 1. Lobo D, Beane WS, Levin M. Modeling planarian regeneration: a primer for reverse-engineering the worm. PLoS Comp Biol. 2012;8(4):e1002481. pmid:22570595 View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 2. Brockes JP, Kumar A. Appendage regeneration in adult vertebrates and implications for regenerative medicine. Science. 2005;310(5756):1919–23. Epub 2005/12/24. pmid:16373567. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 3. Farinella-Ferruzza N. The transformation of a tail into a limb after xenoplastic transformation. Experientia. 1956;15:304–5. View Article Google Scholar

- View Article

- Google Scholar

- 4. Guyenot E, Schotte OE. Greffe de regenerat et differenciation induite. Comptes Rendus de Societe de Phys His Nat Geneve. 1927;44:21–3. View Article Google Scholar

- View Article

- Google Scholar

- 5. Vandenberg LN, Adams DS, Levin M. Normalized shape and location of perturbed craniofacial structures in the Xenopus tadpole reveal an innate ability to achieve correct morphology. Dev Dyn. 2012;241(5):863–78. pmid:ISI:000302861200004. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 6. Reddien PW, Sánchez Alvarado A. Fundamentals of planarian regeneration. Annu Rev Cell Dev Biol. 2004;20:725–57. pmid:15473858 View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 7. Buetow KH. Cyberinfrastructure: Empowering a "Third Way" in biomedical research. Science. 2005;308(5723):821–4. pmid:15879210 View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 8. Oates AC, Gorfinkiel N, Gonzalez-Gaitan M, Heisenberg CP. Quantitative approaches in developmental biology. Nature reviews Genetics. 2009;10(8):517–30. Epub 2009/07/09. pmid:19584811. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 9. Dowell RD, Ryan O, Jansen A, Cheung D, Agarwala S, Danford T, et al. Genotype to phenotype: A complex problem. Science. 2010;328(5977):469-. pmid:WOS:000276952400033. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 10. Kicheva A, Cohen M, Briscoe J. Developmental pattern formation: insights from physics and biology. Science. 2012;338(6104):210–2. Epub 2012/10/16. pmid:23066071. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 11. Barkai N, Ben-Zvi D. 'Big frog, small frog'—maintaining proportions in embryonic development. Febs J. 2009;276(5):1196–207. pmid:19175672. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 12. Niehrs C. On growth and form: a Cartesian coordinate system of Wnt and BMP signaling specifies bilaterian body axes. Development. 2010;137(6):845–57. pmid:ISI:000274887300001. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 13. Economou AD, Green JB. Thick and thin fingers point out Turing waves. Genome biology. 2013;14(1):101. Epub 2013/01/26. pmid:23347888. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 14. Winkler DA, Burden FR, Halley JD. Predictive mesoscale network model of cell fate decisions during C . elegans embryogenesis. Artif Life. 2009;15(4):411–21. pmid:19463059. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 15. Pohl C, Bao Z. Chiral forces organize left-right patterning in C . elegans by uncoupling midline and anteroposterior axis. Dev Cell. 2010;19(3):402–12. Epub 2010/09/14. S1534-5807(10)00389-8 [pii] pmid:20833362. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 16. Fisher J, Piterman N, Hajnal A, Henzinger TA. Predictive Modeling of Signaling Crosstalk during C. elegans Vulval Development. PLoS computational biology. 2007;3(5):e92. pmid:17511512 View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 17. Kim KJ. Ingeneue: a software tool to simulate and explore genetic regulatory networks. Methods Mol Biol. 2009;500:169–200. Epub 2009/04/29. pmid:19399429. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 18. Salazar-Ciudad I, Jernvall J. A gene network model accounting for development and evolution of mammalian teeth. Proc Natl Acad Sci USA. 2002;99(12):8116–20. Epub 2002/06/06. pmid:12048258; PubMed Central PMCID: PMC123030. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 19. Salazar-Ciudad I, Jernvall J. A computational model of teeth and the developmental origins of morphological variation. Nature. 2010;464(7288):583–6. Epub 2010/03/12. pmid:20220757. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 20. Bodnar J, Bradley M. Programming the Drosophila embryo 2. Cell Biochem Biophys. 2001;34(2):153–90. pmid:11898863 View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 21. Bodnar JW. Programming the Drosophila embryo. J Theor Biol. 1997;188(4):391–445. Epub 1998/02/21. S0022-5193(96)90328-8 [pii] pmid:9367733. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 22. Slack JM. A serial threshold theory of regeneration. J Theor Biol. 1980;82(1):105–40. pmid:7401653. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 23. Meinhardt H. Beta-catenin and axis formation in planarians. Bioessays. 2009;31(1):5–9. pmid:19154002 View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 24. Meinhardt H. Models of biological pattern formation: from elementary steps to the organization of embryonic axes. Current topics in developmental biology. 2008;81:1–63. Epub 2007/11/21. pmid:18023723. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 25. Moustakas-Verho JE, Zimm R, Cebra-Thomas J, Lempiäinen NK, Kallonen A, Mitchell KL, et al. The origin and loss of periodic patterning in the turtle shell. Development. 2014;141(15):3033–9. pmid:25053434 View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 26. Hoyos E, Kim K, Milloz J, Barkoulas M, Pénigault J-B, Munro E, et al. Quantitative Variation in Autocrine Signaling and Pathway Crosstalk in the Caenorhabditis Vulval Network. Curr Biol. 21(7):527–38. pmid:21458263 View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 27. von Dassow G, Meir E, Munro E, Odell G. The segment polarity network is a robust developmental module. Nature. 2000;406(6792):188–92. pmid:10910359 View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 28. Sheth R, Marcon L, Bastida MF, Junco M, Quintana L, Dahn R, et al. Hox genes regulate digit patterning by controlling the wavelength of a Turing-type mechanism. Science. 2012;338(6113):1476–80. Epub 2012/12/15. pmid:23239739. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 29. Raspopovic J, Marcon L, Russo L, Sharpe J. Digit patterning is controlled by a Bmp-Sox9-Wnt Turing network modulated by morphogen gradients. Science. 2014;345(6196):566–70. pmid:25082703 View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 30. Lobo D, Solano M, Bubenik GA, Levin M. A linear-encoding model explains the variability of the target morphology in regeneration. J R Soc Interface. 2014;11(92). View Article Google Scholar

- View Article

- Google Scholar

- 31. Yeung MKS, Tegnér J, Collins JJ. Reverse engineering gene networks using singular value decomposition and robust regression. Proceedings of the National Academy of Sciences. 2002;99(9):6163–8. pmid:11983907 View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 32. Tegner J, Yeung MK, Hasty J, Collins JJ. Reverse engineering gene networks: integrating genetic perturbations with dynamical modeling. Proc Natl Acad Sci USA. 2003;100(10):5944–9. Epub 2003/05/06. pmid:12730377; PubMed Central PMCID: PMC156306. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 33. Gardner TS, di Bernardo D, Lorenz D, Collins JJ. Inferring genetic networks and identifying compound mode of action via expression profiling. Science. 2003;301(5629):102–5. pmid:ISI:000183914700043. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 34. Basso K, Margolin AA, Stolovitzky G, Klein U, Dalla-Favera R, Califano A. Reverse engineering of regulatory networks in human B cells. Nat Genet. 2005;37(4):382–90. pmid:15778709. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 35. Bonneau R, Reiss DJ, Shannon P, Facciotti M, Hood L, Baliga NS, et al. The Inferelator: an algorithm for learning parsimonious regulatory networks from systems-biology data sets de novo. Genome Biol. 2006;7(5). Artn R36 pmid:ISI:000238712900011. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 36. Margolin AA, Nemenman I, Basso K, Wiggins C, Stolovitzky G, Dalla Favera R, et al. ARACNE: an algorithm for the reconstruction of gene regulatory networks in a mammalian cellular context. BMC Bioinformatics. 2006;7 Suppl 1:S7. pmid:16723010; PubMed Central PMCID: PMC1810318. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 37. Bonneau R, Facciotti MT, Reiss DJ, Schmid AK, Pan M, Kaur A, et al. A predictive model for transcriptional control of physiology in a free living cell. Cell. 2007;131(7):1354–65. pmid:WOS:000252217200023. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 38. Faith JJ, Hayete B, Thaden JT, Mogno I, Wierzbowski J, Cottarel G, et al. Large-Scale Mapping and Validation of Escherichia coli Transcriptional Regulation from a Compendium of Expression Profiles. PLoS Biol. 2007;5(1):e8. pmid:17214507 View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 39. Cantone I, Marucci L, Iorio F, Ricci MA, Belcastro V, Bansal M, et al. A Yeast Synthetic Network for In Vivo Assessment of Reverse-Engineering and Modeling Approaches. Cell. 2009;137(1):172–81. pmid:WOS:000264813300023. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 40. Hecker M, Lambeck S, Toepfer S, Van Someren E, Guthke R. Gene regulatory network inference: data integration in dynamic models—a review. BioSyst. 2009;96(1):86–103. View Article Google Scholar

- View Article

- Google Scholar

- 41. Molinelli EJ, Korkut A, Wang W, Miller ML, Gauthier NP, Jing X, et al. Perturbation Biology: Inferring Signaling Networks in Cellular Systems. PLoS Comp Biol. 2013;9(12):e1003290. pmid:24367245 View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 42. Sirbu A, Ruskin H, Crane M. Comparison of evolutionary algorithms in gene regulatory network model inference. BMC Bioinformatics. 2010;11(1):59. View Article Google Scholar

- View Article

- Google Scholar

- 43. Botman D, Röttinger E, Martindale MQ, de Jong J, Kaandorp JA. A Computational Approach towards a Gene Regulatory Network for the Developing Nematostella vectensis Gut. PLoS One. 2014;9(7):e103341. pmid:25076223 View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 44. Edwards JS, Palsson BO. The Escherichia coli MG1655 in silico metabolic genotype: Its definition, characteristics, and capabilities. Proc Natl Acad Sci USA. 2000;97(10):5528–33. pmid:WOS:000086998500094. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 45. Patil KR, Nielsen J. Uncovering transcriptional regulation of metabolism by using metabolic network topology. Proc Natl Acad Sci USA. 2005;102(8):2685–9. pmid:WOS:000227232400006. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 46. Schmidt MD, Vallabhajosyula RR, Jenkins JW, Hood JE, Soni AS, Wikswo JP, et al. Automated refinement and inference of analytical models for metabolic networks. Phys Biol. 2011;8(5):055011. Artn 055011 pmid:ISI:000294604000012; PubMed Central PMCID: PMC4109817. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 47. Lobo D, Malone TJ, Levin M. Towards a bioinformatics of patterning: a computational approach to understanding regulative morphogenesis. Biology Open. 2013;2(2):156–69. pmid:23429669 View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 48. Kondo S, Miura T. Reaction-Diffusion Model as a Framework for Understanding Biological Pattern Formation. Science. 2010;329(5999):1616–20. pmid:WOS:000282098100031. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 49. Francois P, Hakim V. Design of genetic networks with specified functions by evolution in silico. Proc Natl Acad Sci USA. 2004;101(2):580–5. pmid:ISI:000188210400031. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 50. Bongard J, Lipson H. Automated reverse engineering of nonlinear dynamical systems. Proc Natl Acad Sci USA. 2007;104(24):9943–8. pmid:ISI:000247363000007. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 51. Reinitz J, Sharp DH. Mechanism of Eve Stripe Formation. Mech Dev. 1995;49(1–2):133–58. pmid:ISI:A1995QF46700013. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 52. Reinitz J, Mjolsness E, Sharp DH. Model for Cooperative Control of Positional Information in Drosophila by Bicoid and Maternal Hunchback. J Exp Zool. 1995;271(1):47–56. pmid:WOS:A1995QH42800005. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 53. Reinitz J, Kosman D, Vanario-Alonso CE, Sharp DH. Stripe forming architecture of the gap gene system. Dev Genet. 1998;23(1):11–27. pmid:WOS:000075132000002. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 54. Jaeger J, Blagov M, Kosman D, Kozlov KN, Manu , Myasnikova E, et al. Dynamical analysis of regulatory interactions in the gap gene system of Drosophila melanogaster. Genetics. 2004;167(4):1721–37. pmid:WOS:000223720300017. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 55. Jaeger J, Surkova S, Blagov M, Janssens H, Kosman D, Kozlov KN, et al. Dynamic control of positional information in the early Drosophila embryo. Nature. 2004;430(6997):368–71. pmid:ISI:000222631200045. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 56. Perkins TJ, Jaeger J, Reinitz J, Glass L. Reverse engineering the gap gene network of Drosophila melanogaster. PLoS Comp Biol. 2006;2(5):417–28. ARTN e51 pmid:ISI:000239493900010. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 57. Manu , Surkova S, Spirov AV, Gursky VV, Janssens H, Kim AR, et al. Canalization of gene expression and domain shifts in the Drosophila blastoderm by dynamical attractors. PLoS Comp Biol. 2009;5(3):e1000303. Epub 2009/03/14. pmid:19282965; PubMed Central PMCID: PMC2646127. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 58. Manu , Surkova S, Spirov AV, Gursky VV, Janssens H, Kim AR, et al. Canalization of Gene Expression in the Drosophila Blastoderm by Gap Gene Cross Regulation. PLoS Biol. 2009;7(3):591–603. ARTN e1000049 pmid:WOS:000265412600016. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 59. Gursky VV, Panok L, Myasnikova EM, Manu , Samsonova MG, Reinitz J, et al. Mechanisms of gap gene expression canalization in the Drosophila blastoderm. BMC Syst Biol. 2011;5:118. Epub 2011/07/29. pmid:21794172; PubMed Central PMCID: PMC3398401. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 60. Crombach A, Wotton KR, Cicin-Sain D, Ashyraliyev M, Jaeger J. Efficient reverse-engineering of a developmental gene regulatory network. PLoS Comp Biol. 2012;8(7):e1002589. Epub 2012/07/19. pmid:22807664; PubMed Central PMCID: PMC3395622. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 61. Becker K, Balsa-Canto E, Cicin-Sain D, Hoermann A, Janssens H, Banga JR, et al. Reverse-Engineering Post-Transcriptional Regulation of Gap Genes in Drosophila melanogaster. PLoS Comp Biol. 2013;9(10):e1003281. View Article Google Scholar

- View Article

- Google Scholar

- 62. Fomekong-Nanfack Y, Kaandorp JA, Blom J. Efficient parameter estimation for spatio-temporal models of pattern formation: case study of Drosophila melanogaster. Bioinformatics. 2007;23(24):3356–63. pmid:17893088 View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 63. Ilsley GR, Fisher J, Apweiler R, DePace AH, Luscombe NM. Cellular resolution models for even skipped regulation in the entire Drosophila embryo. Guigo R, editor2013 2013-8-6 13:57–58. pmid:23930223 View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 64. Meinhardt H. Models for the generation and interpretation of gradients. Cold Spring Harb Perspect Biol. 2009;1(4). pmid:ISI:000279879500006. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 65. Wagner DE, Wang IE, Reddien PW. Clonogenic neoblasts are pluripotent adult stem cells that underlie planarian regeneration. Science. 2011;332(6031):811–6. Epub 2011/05/14. pmid:21566185; PubMed Central PMCID: PMC3338249. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 66. Reddien PW, Oviedo NJ, Jennings JR, Jenkin JC, Sanchez Alvarado A. SMEDWI-2 is a PIWI-like protein that regulates planarian stem cells. Science. 2005;310(5752):1327–30. pmid:16311336. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 67. Oviedo NJ, Morokuma J, Walentek P, Kema IP, Gu MB, Ahn JM, et al. Long-range neural and gap junction protein-mediated cues control polarity during planarian regeneration. Dev Biol. 2010;339(1):188–99. Epub 2009/12/23. S0012-1606(09)01402-X [pii] pmid:20026026; PubMed Central PMCID: PMC2823934. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 68. Saló E, Abril JF, Adell T, Cebrià F, Eckelt K, Fernandez-Taboada E, et al. Planarian regeneration: achievements and future directions after 20 years of research. Int J Dev Biol. 2009;53(8–10):1317–27. pmid:19598128 View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 69. Holland JH. Adaptation in natural and artificial systems: an introductory analysis with applications to biology, control, and artificial intelligence. Ann Arbor, MI: Michigan Univ. Press; 1975.

- 70. Lobo D, Malone TJ, Levin M. Planform: an application and database of graph-encoded planarian regenerative experiments. Bioinformatics. 2013;29(8):1098–100. pmid:23426257 View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 71. Budnikova M, Habig J, Lobo D, Cornia N, Levin M, Andersen T. Design of a flexible component gathering algorithm for converting cell-based models to graph representations for use in evolutionary search. BMC Bioinformatics. 2014;15(1):178. View Article Google Scholar

- View Article

- Google Scholar

- 72. Gurley KA, Rink JC, Sánchez Alvarado A. β-Catenin defines head versus tail identity during planarian regeneration and homeostasis. Science. 2008;319(5861):323–7. pmid:18063757 View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 73. Petersen CP, Reddien PW. Smed-βcatenin-1 is required for anteroposterior blastema polarity in planarian regeneration. Science. 2008;319(5861):327–30. pmid:18063755 View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 74. Iglesias M, Gomez-Skarmeta JL, Saló E, Adell T. Silencing of Smed-βcatenin1 generates radial-like hypercephalized planarians. Development. 2008;135(7):1215–21. pmid:18287199 View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 75. Petersen CP, Reddien PW. A wound-induced Wnt expression program controls planarian regeneration polarity. Proc Natl Acad Sci USA. 2009;106(40):17061–6. pmid:ISI:000270537500037. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 76. Petersen CP, Reddien PW. Polarized notum activation at wounds inhibits Wnt function to promote planarian head regeneration. Science. 2011;332(6031):852–5. {{cite key="10.1126/science.1202143" doi="10.1126/science.1202143" text="10.1126/science.1202143"}} . pmid:21566195 View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 77. Rink JC, Gurley KA, Elliott SA, Sánchez Alvarado A. Planarian Hh signaling regulates regeneration polarity and links Hh pathway evolution to cilia. Science. 2009;326(5958):1406–10. pmid:19933103 View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 78. Oviedo NJ, Morokuma J, Walentek P, Kema I, Gu MB, Ahn J-M, et al. Long-range neural and gap junction protein-mediated cues control polarity during planarian regeneration. Dev Biol. 2010;339(1):188–99. pmid:20026026 View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 79. Morgan TH. Regeneration in planarians. Arch Entwicklung Org. 1900;10(1):58–119. pmid:ISI:000201430300003. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 80. Gurley KA, Elliott SA, Simakov O, Schmidt HA, Holstein TW, Sanchez Alvarado A. Expression of secreted Wnt pathway components reveals unexpected complexity of the planarian amputation response. Dev Biol. 2010;347(1):24–39. Epub 2010/08/17. pmid:20707997; PubMed Central PMCID: PMC2966944. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 81. King RD, Rowland J, Oliver SG, Young M, Aubrey W, Byrne E, et al. The automation of science. Science. 2009;324(5923):85–9. pmid:ISI:000264802100037. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 82. Sparkes A, Aubrey W, Byrne E, Clare A, Khan MN, Liakata M, et al. Towards Robot Scientists for autonomous scientific discovery. Autom Exp. 2010;2:1. Epub 2010/02/02. pmid:20119518; PubMed Central PMCID: PMC2813846. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 83. Gil Y, Greaves M, Hendler J, Hirsh H. Amplify scientific discovery with artificial intelligence. Science. 2014;346(6206):171–2. pmid:25301606 View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 84. Tarcea VG, Weymouth T, Ade A, Bookvich A, Gao J, Mahavisno V, et al. Michigan molecular interactions r2: from interacting proteins to pathways. Nucleic Acids Res. 2009;37(suppl 1):D642–D6. View Article Google Scholar

- View Article

- Google Scholar

- 85. Jayapandian M, Chapman A, Tarcea VG, Yu C, Elkiss A, Ianni A, et al. Michigan Molecular Interactions (MiMI): putting the jigsaw puzzle together. Nucleic Acids Res. 2007;35:D566–D71. pmid:WOS:000243494600114. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 86. Wagner DE, Wang IE, Reddien PW. Clonogenic Neoblasts Are Pluripotent Adult Stem Cells That Underlie Planarian Regeneration. Science. 2011;332(6031):811–6. pmid:21566185 View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 87. Franceschini A, Szklarczyk D, Frankild S, Kuhn M, Simonovic M, Roth A, et al. STRING v9.1: protein-protein interaction networks, with increased coverage and integration. Nucleic Acids Res. 2013;41(D1):D808–D15. pmid:WOS:000312893300114. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 88. de Jong H. Modeling and simulation of genetic regulatory systems: a literature review. J Comput Biol. 2002;9(1):67–103. pmid:11911796 View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 89. Davidson EH, Rast JP, Oliveri P, Ransick A, Calestani C, Yuh CH, et al. A genomic regulatory network for development. Science. 2002;295(5560):1669–78. pmid:11872831. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 90. Di Ventura B, Lemerle C, Michalodimitrakis K, Serrano L. From in vivo to in silico biology and back. Nature. 2006;443(7111):527–33. pmid:ISI:000240988200034. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 91. Iber D, Zeller R. Making sense—data-based simulations of vertebrate limb development. Curr Opin Genet Dev. 2012;22(6):570–7. {{cite key="10.1016/j.gde.2012.11.005" doi="10.1016/j.gde.2012.11.005" text="10.1016/j.gde.2012.11.005"}} . pmid:23266216 View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 92. Umesono Y, Tasaki J, Nishimura Y, Hrouda M, Kawaguchi E, Yazawa S, et al. The molecular logic for planarian regeneration along the anterior-posterior axis. Nature. 2013;advance online publication. http://www.nature.com/nature/journal/vaop/ncurrent/abs/nature12359.html#supplementary-information . View Article Google Scholar

- View Article

- Google Scholar

- 93. Rink JC. Stem cell systems and regeneration in planaria. Dev Genes Evol. 2013;223(1–2):67–84. Epub 2012/11/10. pmid:23138344; PubMed Central PMCID: PMC3552358. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 94. King RS, Newmark PA. The cell biology of regeneration. The Journal of cell biology. 2012;196(5):553–62. Epub 2012/03/07. pmid:22391035; PubMed Central PMCID: PMC3307701. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 95. Adell T, Cebrià F, Saló E. Gradients in planarian regeneration and homeostasis. Cold Spring Harb Perspect Biol. 2010;2(1):a000505. pmid:20182600 View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 96. Brockes JR, Kumar A. Comparative aspects of animal regeneration. Annu Rev Cell Dev Biol. 2008;24:525–49. pmid:ISI:000260851500022. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 97. Meinhardt H. Models of Biological Pattern Formation: Academic Press; 1982.

- 98. Meinhardt H. Different strategies for midline formation in bilaterians. Nat Rev Neurosci. 2004;5(6):502–10. pmid:15152200 View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 99. Kakugawa S, Langton PF, Zebisch M, Howell SA, Chang T-H, Liu Y, et al. Notum deacylates Wnt proteins to suppress signalling activity. Nature. 2015;519(7542):187–92. pmid:25731175 View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 100. Molina MD, Saló E, Cebrià F. The BMP pathway is essential for re-specification and maintenance of the dorsoventral axis in regenerating and intact planarians. Dev Biol. 2007;311(1):79–94. {{cite key="10.1016/j.ydbio.2007.08.019" doi="10.1016/j.ydbio.2007.08.019" text="10.1016/j.ydbio.2007.08.019"}} . pmid:17905225 View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 101. Orii H, Watanabe K. Bone morphogenetic protein is required for dorso-ventral patterning in the planarian Dugesia japonica. Dev Growth Differ. 2007;49(4):345–9. Epub 2007/05/16. pmid:17501910. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 102. Gaviño MA, Reddien PW. A Bmp/Admp regulatory circuit controls maintenance and regeneration of dorsal-ventral polarity in planarians. Curr Biol. 2011;21(4):294–9. Epub 2011/02/08. pmid:21295483; PubMed Central PMCID: PMC3079492. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 103. Molina MD, Neto A, Maeso I, Gomez-Skarmeta JL, Saló E, Cebrià F. Noggin and noggin-like genes control dorsoventral axis regeneration in planarians. Curr Biol. 2011;21(4):300–5. Epub 2011/02/08. pmid:21295481. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 104. Lobo D, Feldman EB, Shah M, Malone TJ, Levin M. A bioinformatics expert system linking functional data to anatomical outcomes in limb regeneration. Regeneration. 2014;1(2):37–56. pmid:25729585 View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 105. Lobo D, Feldman EB, Shah M, Malone TJ, Levin M. Limbform: a functional ontology-based database of limb regeneration experiments. Bioinformatics. 2014;30(24):3598–600. pmid:25170026; PubMed Central PMCID: PMC4253831. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 106. Mustard J, Levin M. Bioelectrical Mechanisms for Programming Growth and Form: Taming Physiological Networks for Soft Body Robotics. Soft Robotics. 2014;1(3):169–91. View Article Google Scholar

- View Article

- Google Scholar

- 107. Doursat R, Sayama H, Michel O. A review of morphogenetic engineering. Nat Comput. 2013;12(4):517–35. pmid:ISI:000328125300007. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 108. Lobo D, Fernández JD, Vico FJ. Behavior-Finding: Morphogenetic Designs Shaped by Function. In: Doursat R, Sayama H, Michel O, editors. Morphogenetic Engineering. Understanding Complex Systems: Springer Berlin Heidelberg; 2013. p. 441–72.

- 109. Lobo D, Hjelle DA, Lipson H. Reconfiguration algorithms for robotically manipulatable structures. ReMAR 2009: ASME/IFToMM International Conference on Reconfigurable Mechanisms and Robots; London; 2009. p. 13–22.

- 110. Diestel R. Graph theory. New York: Springer; 1997. xiv, 286 p. p.

- 111. Legewie S, Bluthgen N, Herzel H. Quantitative analysis of ultrasensitive responses. FEBS J. 2005;272(16):4071–9. pmid:ISI:000231021400006. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 112. Press WH, Flannery BP, Teukolsky SA, Vetterling WT. Numerical recipes. New York: Cambridge University Press; 1986.

- 113. Oviedo NJ, Newmark PA, Sánchez Alvarado A. Allometric scaling and proportion regulation in the freshwater planarian Schmidtea mediterranea. Dev Dyn. 2003;226(2):326–33. pmid:12557210 View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 114. Forrest S. Genetic algorithms: principles of natural selection applied to computation. Science. 1993;261(5123):872–8. pmid:8346439 View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 115. Luke S, Partait L. A comparison of bloat control methods for genetic programming. Evol Comput. 2006;14(3):309–44. pmid:ISI:000240667000004. View Article PubMed/NCBI Google Scholar

- View Article

- PubMed/NCBI

- Google Scholar

- 116. Whitley D, Rana S, Heckendorn RB. The island model genetic algorithm: On separability, population size and convergence. Journal of Computing and Information Technology. 1999;7:33–48. View Article Google Scholar

- View Article

- Google Scholar

- 117. Mahfoud SW. Crowding and preselection revisited. In: Manner R, Manderick B, editors. Parallel Problem Solving from Nature 2. New York: Elsevier; 1992. p. 27–36.

## Bibliography

- {{cite key="10.1371/journal.pcbi.1004295" doi="10.1371/journal.pcbi.1004295" text="10.1371/journal.pcbi.1004295"}}
- {{cite key="10.1371/journal.pcbi.1004295.g001" doi="10.1371/journal.pcbi.1004295.g001" text="10.1371/journal.pcbi.1004295.g001"}}
- {{cite key="10.1371/journal.pcbi.1004295.g002" doi="10.1371/journal.pcbi.1004295.g002" text="10.1371/journal.pcbi.1004295.g002"}}
- {{cite key="10.1371/journal.pcbi.1004295.g003" doi="10.1371/journal.pcbi.1004295.g003" text="10.1371/journal.pcbi.1004295.g003"}}
- {{cite key="10.1371/journal.pcbi.1004295.g004" doi="10.1371/journal.pcbi.1004295.g004" text="10.1371/journal.pcbi.1004295.g004"}}
- {{cite key="10.1371/journal.pcbi.1004295.g005" doi="10.1371/journal.pcbi.1004295.g005" text="10.1371/journal.pcbi.1004295.g005"}}
- {{cite key="10.1371/journal.pcbi.1004295.g006" doi="10.1371/journal.pcbi.1004295.g006" text="10.1371/journal.pcbi.1004295.g006"}}
- {{cite key="10.1371/journal.pcbi.1004295.g007" doi="10.1371/journal.pcbi.1004295.g007" text="10.1371/journal.pcbi.1004295.g007"}}
- {{cite key="10.1371/journal.pcbi.1004295.g008" doi="10.1371/journal.pcbi.1004295.g008" text="10.1371/journal.pcbi.1004295.g008"}}
- {{cite key="10.1371/journal.pcbi.1004295.g009" doi="10.1371/journal.pcbi.1004295.g009" text="10.1371/journal.pcbi.1004295.g009"}}
- {{cite key="10.1371/journal.pcbi.1004295.g010" doi="10.1371/journal.pcbi.1004295.g010" text="10.1371/journal.pcbi.1004295.g010"}}
- {{cite key="10.1371/journal.pcbi.1004295.s001" doi="10.1371/journal.pcbi.1004295.s001" text="10.1371/journal.pcbi.1004295.s001"}}
- {{cite key="10.1371/journal.pcbi.1004295.s002" doi="10.1371/journal.pcbi.1004295.s002" text="10.1371/journal.pcbi.1004295.s002"}}
- {{cite key="10.1371/journal.pcbi.1004295.s003" doi="10.1371/journal.pcbi.1004295.s003" text="10.1371/journal.pcbi.1004295.s003"}}
- {{cite key="10.1371/journal.pcbi.1004295.s004" doi="10.1371/journal.pcbi.1004295.s004" text="10.1371/journal.pcbi.1004295.s004"}}
- {{cite key="10.1371/journal.pcbi.1004295.s005" doi="10.1371/journal.pcbi.1004295.s005" text="10.1371/journal.pcbi.1004295.s005"}}
- {{cite key="10.1371/journal.pcbi.1004295.s006" doi="10.1371/journal.pcbi.1004295.s006" text="10.1371/journal.pcbi.1004295.s006"}}
- {{cite key="10.1371/journal.pcbi.1004295.s007" doi="10.1371/journal.pcbi.1004295.s007" text="10.1371/journal.pcbi.1004295.s007"}}
- {{cite key="10.1371/journal.pcbi.1004295.s008" doi="10.1371/journal.pcbi.1004295.s008" text="10.1371/journal.pcbi.1004295.s008"}}
- {{cite key="10.1371/journal.pcbi.1004295.s009" doi="10.1371/journal.pcbi.1004295.s009" text="10.1371/journal.pcbi.1004295.s009"}}
- {{cite key="10.1371/journal.pcbi.1004295.s010" doi="10.1371/journal.pcbi.1004295.s010" text="10.1371/journal.pcbi.1004295.s010"}}
- {{cite key="10.1126/science.1202143" doi="10.1126/science.1202143" text="10.1126/science.1202143"}}
- {{cite key="10.1016/j.gde.2012.11.005" doi="10.1016/j.gde.2012.11.005" text="10.1016/j.gde.2012.11.005"}}
- {{cite key="10.1016/j.ydbio.2007.08.019" doi="10.1016/j.ydbio.2007.08.019" text="10.1016/j.ydbio.2007.08.019"}}
