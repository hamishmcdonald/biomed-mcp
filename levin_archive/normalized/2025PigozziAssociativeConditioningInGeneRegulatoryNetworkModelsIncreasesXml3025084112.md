---
title: "Associative conditioning in gene regulatory network models increases integrative causal emergence"
year: "2025"
doi: "10.1038/s42003-025-08411-2"
source_format: "xml"
source_path: "levin_archive\papers\2025PigozziAssociativeConditioningInGeneRegulatoryNetworkModelsI.xml"
quality: "ok"
quality_reasons: ""
---

# Associative conditioning in gene regulatory network models increases integrative causal emergence

## Abstract

How does learning affect the integration of an agent’s internal components into an emergent whole? We analyzed gene regulatory networks, which learn to associate distinct stimuli, using causal emergence, which captures the degree to which an integrated system is more than the sum of its parts. Analyzing 29 biological (experimentally derived) networks before, during, after training, we discovered that biological networks increase their causal emergence due to training. Clustering analysis uncovered five distinct ways in which networks’ emergence responds to training, not mapping to traditional ways to characterize network structure and function but correlating to different biological categories. Our analysis reveals how learning can reify the existence of an agent emerging over its parts and suggests that this property is favored by evolution. Our data have implications for the scaling of diverse intelligence, and for a biomedical roadmap to exploit these remarkable features in networks with relevance for health and disease.

Subject terms: Computational biology and bioinformatics, Neuroscience, Systems biology

## Introduction

When is a system more than the sum of its parts? When and how do the properties of active components enable the emergence of a high-level, integrated decision-making entity{{cite key="CR1" label="1." text="1."}}–{{cite key="CR5" doi="10.1098/rsif.2016.0555" pmid="27807271" label="5." text="5."}}? These questions bear on issues in ecology, philosophy mind, psychiatry, swarm robotics, and developmental biology{{cite key="CR6" doi="10.1016/j.molmed.2023.06.007" pmid="37481382" label="6." text="6."}}–{{cite key="CR13" doi="10.1111/j.1558-5646.2009.00929.x" pmid="20100213" label="13." text="13."}}. In a sense, all intelligence is collective intelligence{{cite key="CR14" doi="10.3389/fpsyg.2019.02688" pmid="31920779" label="14." text="14."}},{{cite key="CR15" doi="10.3389/fnsys.2022.768201" pmid="35401131" label="15." text="15."}} because even human minds supervene on a collection of cells which are themselves active agents. One practical way to define integrated emergent systems is by the fact that they have goals, memories, preferences, and problem-solving capabilities that their parts do not have. For example, while individual cells solve problems in metabolic, physiological, and transcriptional spaces, what makes an embryo more than a collection of cells is the alignment of cellular activity toward a specific outcome in anatomical morphospace{{cite key="CR16" doi="10.3390/e24060819" pmid="35741540" label="16." text="16."}}. Here, we focus on one aspect of emergent agency: integrated, distributed memory.

When a rat learns to press a lever to receive a reward, the cells at the paw touch the lever, those in the gut receive the delicious food - no individual cell has both experiences. The “rat” is the owner of the associative memory that none of its parts can have. This ability to bind together individual experiences of their parts is a hallmark of emergent agents. The rat can do associative learning because it has the right causal architecture (implemented by the nervous system) to integrate information across space and time within its body. However, this ability is not unique to brainy animals—various kinds of problem-solving and learning occur in single cells (reviewed in refs. {{cite key="CR17" doi="10.3389/fpsyg.2016.00902" pmid="27445884" label="17." text="17."}}–{{cite key="CR19" doi="10.1016/j.cub.2024.10.041" pmid="39566497" label="19." text="19."}}) because biology fundamentally exploits a multi-scale competency architecture in which the molecular components within a cell are likewise integrated to provide system-level context-sensitive responses.

Regardless of specific material implementation, certain functional topologies exhibit high emergent integration. In recent years, this topic has moved from philosophical debates over supervenience and downward causation to empirical science, as quantitative methods have been developed to measure a degree to which a system is more than its parts and possesses higher levels of organization that do causal work distinct from its lowest level mechanisms{{cite key="CR20" doi="10.1098/rsta.2016.0358" pmid="29133455" label="20." text="20."}}–{{cite key="CR23" doi="10.1371/journal.pcbi.1006114" pmid="29684020" label="23." text="23."}}. This now enables a study of the relationship between minimal cognition and collective intelligence. A degree of integration among parts is required for any amount of cognitive function, such as learning. Here, we explore the inverse hypothesis: could the process of learning increase integration within a system? That is, could training a system reify and strengthen the existence of it as a unified, emergent, virtual governor{{cite key="CR24" label="24." text="24."}}?

To study this question in the most minimal model system, in which all the components are well-defined, deterministic, and transparent, we chose Gene Regulatory Networks. GRN models represent sets of gene products that up- or down-regulate each other’s activity based on a given functional connectivity map{{cite key="CR25" doi="10.1126/science.1069883" pmid="11872831" label="25." text="25."}}. These networks are very important topics in biomedicine{{cite key="CR26" doi="10.1007/s00018-017-2679-6" pmid="29018868" label="26." text="26."}}–{{cite key="CR28" doi="10.1016/j.pharmthera.2013.01.016" pmid="23384594" label="28." text="28."}}, evolutionary developmental biology{{cite key="CR29" doi="10.1371/journal.pcbi.1002208" pmid="21998573" label="29." text="29."}}–{{cite key="CR31" doi="10.1534/genetics.118.300995" pmid="30049818" label="31." text="31."}}, and synthetic biology{{cite key="CR32" doi="10.1016/j.tibtech.2017.11.003" pmid="29229492" label="32." text="32."}}–{{cite key="CR35" doi="10.18388/abp.2020_5744" pmid="34460209" label="35." text="35."}}. It is essential to be able to not only predict their behaviors, but also to induce desired dynamics for interventions in regenerative medicine and bioengineering{{cite key="CR36" doi="10.1038/ncomms12959" pmid="27694830" label="36." text="36."}}–{{cite key="CR41" doi="10.1162/artl_a_00262" pmid="29664344" label="41." text="41."}}. These networks are well-recognized to have emergent properties{{cite key="CR42" pmid="14756344" label="42." text="42."}}–{{cite key="CR48" label="48." text="48."}}, yet their control remains challenging{{cite key="CR49" doi="10.1016/j.tibs.2019.12.005" pmid="32008897" label="49." text="49."}}–{{cite key="CR55" doi="10.1186/s13062-015-0097-y" pmid="26631109" label="55." text="55."}}. We recently showed that such networks can be trained by providing stimuli on chosen nodes and reading out responses on other nodes. Well-known paradigms from behavioral and cognitive science can be used to predictably change future responses as a function of experience. Biological networks show several different kinds of learning, including Pavlovian conditioning. Thus, we sought to measure emergent integration in these networks before, during, and after training, to determine what effect the induction of memory has on the network as a coherent agent.

To quantify this property, we took advantage of tools from neuroscience, where several measures of “integrated information” have been proposed to explain how the activity of individual neurons gives rise to a unified emergent mind{{cite key="CR56" doi="10.1080/19420889.2020.1802914" pmid="33014263" label="56." text="56."}}–{{cite key="CR59" doi="10.1093/nc/niw012" pmid="30788150" label="59." text="59."}}. Different flavors of integrated information have been applied to study information dynamics in, among the others, natural evolution{{cite key="CR60" label="60." text="60."}}, genetic information flow{{cite key="CR61" doi="10.1038/s41467-020-15968-5" pmid="32350282" label="61." text="61."}}, and biological and artificial neural systems{{cite key="CR62" doi="10.1038/s42003-023-04843-w" pmid="37095282" label="62." text="62."}}, and have even been suggested as indicators of “consciousness”{{cite key="CR63" doi="10.1371/journal.pcbi.1003588" pmid="24811198" label="63." text="63."}}. Without seconding any of its claims about consciousness, we adopt the framework of Integrated Information Decomposition (ΦID){{cite key="CR64" label="64." text="64."}} to specifically define a measure of *causal emergence*: it quantifies to what extent the whole system provides information about the future evolution that cannot be inferred by any of its individual components, or, in other words, the extent to which the system behaves as a collective whole{{cite key="CR65" doi="10.1098/rsta.2021.0246" pmid="35599558" label="65." text="65."}}. Intuitively, the higher causal emergence, the stronger the integration (or inseparability) of a collective of components. ΦID provides a rigorous framework to study causal emergence in a variety of different systems, from Conway’s game of life{{cite key="CR66" doi="10.1371/journal.pcbi.1008289" pmid="33347467" label="66." text="66."}} to human and primate neural dynamics{{cite key="CR67" doi="10.1038/s41593-022-01070-0" pmid="35618951" label="67." text="67."}}, including for the comatose{{cite key="CR68" doi="10.7554/eLife.88173" pmid="39022924" label="68." text="68."}} and the brain-injured{{cite key="CR69" doi="10.1016/j.neuroimage.2023.119926" pmid="36740030" label="69." text="69."}}.

Here, we analyze in silico simulations showing how causal emergence increases in response to associative training in specific GRNs, characterize the GRNs’ integration behaviors, and uncover a relationship between this phenomenon and the underlying biology (phylogeny and gene ontology of specific networks).

## Results

We adopted the recent framework of Integrated Information Decomposition ΦID{{cite key="CR64" label="64." text="64."}}, an established approach to quantify causal emergence, in the dynamics of 29 GRNs (described as Ordinary Differential Equations, or ODEs) from the BioModels database{{cite key="CR70" doi="10.1093/nar/gkz1055" pmid="31701150" label="70." text="70."}}, before and after training the networks for an associative memory task. We assessed how learning strengthens causal emergence in basal biological systems like regulatory networks, and how this results in qualitatively different patterns of behavior of the GRNs related to the biology (phylogeny and gene ontology) of the networks.

We illustrate how associative memory works in Fig. 1A, B. For each network, we pre-tested every triplet of its nodes (a circuit in which we assign nodes to the roles of unconditioned stimulus (UCS), a neutral stimulus (NS), and a response (R)) to determine whether it passed the test for associative memory{{cite key="CR70" doi="10.1093/nar/gkz1055" pmid="31701150" label="70." text="70."}}; similarly to Pavlovian conditioning in animals. We did so by: ensuring that stimulating the UCS alone triggers an increase in R, ensuring that stimulating the NS alone does not trigger R, and then: (1) “relaxing” the network in the initial phase; (2) stimulating both unconditioned and neutral stimuli during the subsequent training phase; (3) verifying that after the paired exposure, stimulation of the NS alone regulated the R (see “Materials and Methods”). Out of all the circuits, 808 (among 19 networks) passed this pretest and we considered these for all subsequent analyzes.

We then applied the ΦID to compute causal emergence on the genes’ expression signals, exploiting it as an exhaustive measurement of all the ways a macroscopic (i.e., whole network) feature could affect the future of any parts of the network (including the network itself). Intuitively, this definition quantifies the degree to which the whole system influences the future in a way not discernible by considering the parts only (schematized by the dog of Fig. 1 progressively becoming more of a unified, centralized agent and less a collection of cells). Causal emergence is a numerical quantity measured in natural units of information; the higher it is, the more “emergent” the system is, in the sense that the more the “macro” beats the “micro” in explaining the system dynamics{{cite key="CR71" doi="10.1016/0925-4773(94)00310-j" pmid="7748785" label="71." text="71."}},{{cite key="CR72" doi="10.1038/nature14539" pmid="26017442" label="72." text="72."}}. In Fig. 1C, we report a key finding: that associative training raises causal emergence in most of the GRNs studied.

## Emergence increases after training

We set out to study how causal emergence changes before and after training GRNs for associative memory, and specifically to test the conjecture that the experience of learning an associative task raises the causal integration of the system. Because we also wanted to know whether biological networks have any unique properties in this regard, we constructed a set of 145 random networks as controls, by the established gene circuit method (see “Materials and Methods”){{cite key="CR71" doi="10.1016/0925-4773(94)00310-j" pmid="7748785" label="71." text="71."}}, which involves randomizing the topology and connection strengths of these pseudo-biological networks with different random seeds. We computed the average % change in causal emergence from before to after “training” with paired stimuli (Fig. 2A), where each point corresponds to one circuit of one network for biological and random networks. We also plotted in Fig. 2B the ratio of biological GRNs that had any associative memory and witnessed an increase in causal emergence from before to after “training” in most networks. Finally, we verified the change in causal emergence was persistent by simulating the networks for longer without any stimulation and found the trend to persist and not be different from what was observed during the test phase.

In total, causal emergence was strengthened in 17 out of 19 networks. The change amounted, on average, to a 128.32 ± 81.31% increase from before to after training. This result was significant (*p* < 0.001) with the Wilcoxon signed-rank test for paired data, indicating that the two samples of before and after training came from statistically different distributions, confirming that training for associative memory increased causal emergence for most of the networks studied. Random networks had an average change of 56.25 ± 51.40% and the difference with biological networks was significant (*p* < 0.001). Instead, random networks had higher levels of absolute causal emergence before training. In other words, random networks started with higher emergence but did not increase it, while biological networks started with lower emergence but increased it with experience.

## Previous network structure and function classifications do not capture emergence

We next sought to test whether our ΦID results captured new information about these networks that could not be derived with other previously existing metrics. To this end, we characterized the GRNs along existing structural and functional metrics. For all the circuits with memory, we computed established properties from network theory (in-degree, out-degree, betweenness centrality, PageRank, and HITS scores) for the structure and from dynamical systems literature (sample entropy, Lyapunov exponents, correlation dimension, detrended fluctuation analysis, and generalized Hurst exponent) for the function. We found no significant or only weak correlation with the change in causal emergence (Fig. 3A, B). These findings reveal that our experimental protocol uncovers new information that existing classifications of networks do not capture: how training GRNs affects causal emergence.

We next tested whether ΦID corresponds to mere network “activity” (i.e., checking that periods of low integration did not merely correspond to quiescent periods of low signaling). We characterized overall network “activity” as the first derivative of the ODE state variables and found no correlation with % change in causal emergence (Fig. 3C), revealing that causal emergence is not the same as network activity. If, for example, causal emergence spikes up, it is not an artifact of increased network activity. Similarly, if causal emergence drops, it is not attributable to a drop in signaling among nodes. In other words, we found that the dynamics of causal emergence are distinct from the levels of native or induced activity within the networks.

## Automatic classification of emergence trajectories into behaviors finds five “species”

We observed several different ways in which integration of a network changed due to the training phase (Fig. 4). We wondered if the effects of training on integration across networks were highly diverse (forming a smooth space of possible effects of training), or whether there would be discrete categories of effects which define a kind of “species” with respect to how GRNs’ causal emergence affected training. We first described each test phase’s causal emergence trajectory using behavioral descriptors; alternatively, we could have extracted learned features through a neural network, but these would have been less interpretable{{cite key="CR72" doi="10.1038/nature14539" pmid="26017442" label="72." text="72."}}. We settled on seven descriptors we found (after manual search) to be, at the same time, the most expressive (in terms of quality of the classification) and compact: trend, monotonicity, flatness, number of peaks, average distance among peaks, average difference among peaks, and range (see “Materials and Methods” for detailed procedure).

We applied k-means{{cite key="CR73" label="73." text="73."}}, an established unsupervised learning technique, to automatically classify the extracted behavioral descriptors from each test phase of the circuits that have memory. This technique revealed discrete clusters in terms of the behavior descriptors (how emergence changes due to training), in effect classifying networks into “species” of individuals that exhibited similar effects of training upon their causal emergence. We tuned the number of species to be the optimal one according to the Silhouette coefficient of quality of a clustering. We found five optimal “species” of behavior and nicknamed them *homing*, *inflating*, *deflating*, *spiky*, and *steppy* after their characteristics (see next section). We plotted the t-SNE{{cite key="CR74" label="74." text="74."}} embedding in 2D of the descriptors of each test phase trajectory, colored by the assigned behavior, in Fig. 5. We found that behaviors corresponded to very clear separation in the t-SNE embedding, with some overlapping around the intersection of the five behaviors. The Silhouette coefficient of 0.5 indicates a good partitioning, i.e., a partitioning that is significantly different from random assignment (in which case the coefficient would be 0). We report the value counts per species in Table 1. This analysis showed that the species distribution was uneven, with a slight plurality of homing individuals, and Steppy being the rarest of all species among the GRNs that have memory.

Finally, we tested whether different circuits within the same network have different behaviors or consistently fall into one; in other words, we tested whether the same network can have multiple different “personalities” with respect to housing circuits that respond differently to training. We performed a chi-squared test for independence between the network identifier and its behavior label, which revealed (*p* < 0.001) that circuits belonging to the same network preferentially adopted one species of behavior.

## Visualization of the five behaviors reveals relevant patterns

We then set out to study how the five types of behaviors differed. We plotted five sample trajectories for each behavior in Fig. 4, where the *x*-axis corresponds to simulated time. Each behavior represented trajectories sharing a distinct pattern, as if the GRN agents were adopting a specific behavior in the emergence space. Homing trajectories frequently oscillated around their mean, as if the GRN was “numb”. Inflating individuals had an overall positive trend, as the name suggests, as if training made them more and more emergent, whereas the opposite was true for deflating individuals. The spiky behavior consisted of a few periodic, extreme bursts of emergence that left the trend unchanged in the long term. Finally, Steppy was about having a few prolonged (not short, like inflating) bursts of emergence as if they were strides.

The descriptor histograms in Fig. 6 illustrate the effects of training on emergence. They show, for example, how homing individuals were non-monotonous and flat; spiky individuals were also flat but had, on average, more distanced peaks and a larger range; finally, deflating individuals were more negatively monotonous, whereas inflating ones had positively monotonic effects on causal emergence.

## Behaviors differ by phylogeny and gene ontology

Having seen that the integrated nature of biological networks displayed different responses to training, we wondered if these classes corresponded to distinct biology (phylogeny and gene ontology of the network): might networks belonging to different types of processes or species exhibit different responses with respect to how much they are reified by the associative conditioning? We extracted this information directly from the BioModels website and visualized the results in Fig. 7 with heatmaps. Figure 7A shows the relative occurrence (i.e., all the behaviors sum to 1) of the five automatically classified behaviors by phylogeny (top row) and gene ontology (bottom row). Some cells are marked with “N/A” because not every behavior is represented in every phylogeny or gene ontology. From the tables, we saw that there existed a relationship between phylogeny (or gene ontology) and behavior occurrence. For example, lower vertebrates (which mostly include *Xenopus laevis*) have the highest diversity, followed by insects and plants, whereas mammals show the least. Slime molds broke down similarly to mammals, but it was hard to draw conclusions from that comparison because only one network fell under this taxon (from *Physarum polycephalum*), but we still included its results for completeness. When looking at gene ontology, the MAPK cascade and the mitotic cell cycle were the most diverse, and stem cell differentiation was the least. Similarly to slime molds, some gene ontologies (the far-red right signaling in *P. polycephalum* and the sucrose biosynthetic process in *Saccharum officinarum*) were represented by only one network, but we included their results for completeness, even though few inferences could be made.

A similar result was revealed analyzing the average (across the circuits) % change in causal emergence from before to after training in Fig. 7B, which includes the margins. Plants showed the greatest increase in emergence and insects the greatest decrease, while also having the highest behavior diversity (Fig. 7A). On the other axis, the sucrose biosynthetic process showed the greatest increase in causal emergence and the regulation of the circadian rhythm showed the greatest decrease. We performed a chi-squared test for independence in two-way tables for all the tables of Fig. 7 and found the results to be significant, confirming our hypothesis that the specific ways in which causal emergence is potentiated by learning correlate with specific phylogeny and gene ontology of the networks.

## Discussion

How could a system’s supervenience over its parts be increased? Here we showed that re-engineering its hardware architecture (physical topology) is not required to accomplish this. Rather, by using an in silico model of a minimal agent, we found that training a network for associative memory can increase its integrated causal power. We also demonstrated another surprising result: the relationship between causal integration and learning can be bi-directional: not only is integration needed for a system to be capable of associating the experiences of its parts into associative learning in the collective, but it turns out that conversely, associative conditioning experiences can potentiate the collectivity and integration of networks.

We have shown that these results hold for a specific type of system, ODE GRNs, which has relevance to mechanisms necessary for physiological regulation and cognition in animals, both at the evolutionary and individual behavioral scale. Our work was motivated by two considerations. The first was aimed at the nascent field of diverse intelligence and unconventional cognition{{cite key="CR75" label="75." text="75."}}, seeking to understand the dynamics necessary and sufficient for the emergence of integrated selves on a scale from the most minimal matter to human metacognition and beyond{{cite key="CR76" label="76." text="76."}}. The second is a roadmap toward new ways to manipulate biological matter for biomedical and bioengineering applications, that moves beyond rewiring biochemical details toward programming, communicating with, and motivating living tissues toward desired system-level outcomes{{cite key="CR6" doi="10.1016/j.molmed.2023.06.007" pmid="37481382" label="6." text="6."}}.

Network theory{{cite key="CR77" label="77." text="77."}} and dynamical systems theory{{cite key="CR78" label="78." text="78."}} provide metrics to analyze networks, including computational models of GRNs{{cite key="CR79" doi="10.1089/10665270252833208" pmid="11911796" label="79." text="79."}}. These existing tools allow the inference of biological pathways from data{{cite key="CR80" doi="10.1038/s41540-023-00312-6" pmid="37857632" label="80." text="80."}}, as well as algorithms for predicting how they will respond to new inputs{{cite key="CR81" doi="10.1186/1471-2105-8-S6-S9" pmid="17903290" label="81." text="81."}}. While very useful{{cite key="CR32" doi="10.1016/j.tibtech.2017.11.003" pmid="29229492" label="32." text="32."}},{{cite key="CR35" doi="10.18388/abp.2020_5744" pmid="34460209" label="35." text="35."}},{{cite key="CR82" doi="10.1016/j.stemcr.2021.04.007" pmid="33979593" label="82." text="82."}}, advances are limited by the assumption that structure fully explains function{{cite key="CR83" doi="10.1038/nature10011" pmid="21562557" label="83." text="83."}},{{cite key="CR84" doi="10.1073/pnas.1617387114" pmid="28655847" label="84." text="84."}}: a view of molecular pathways as mechanical machines inevitably focuses attention on the hardware and approaches to modify it, such as CRISPR, protein engineering, and the editing of promoters to create novel connections between them. However, network rewiring is hard and time-consuming, with many challenges for the synthetic biologist{{cite key="CR85" doi="10.1038/srep24456" pmid="27087469" label="85." text="85."}} or the designer of gene therapies. Recent research has shown that GRNs can demonstrate a variety of unanticipated behaviors, such as associative memory{{cite key="CR86" doi="10.1016/j.isci.2021.102131" pmid="33748699" label="86." text="86."}},{{cite key="CR87" doi="10.3390/ijms24010285" pmid="36613729" label="87." text="87."}}—and that such behavior arises from changes in the *signaling* within a specific network rather than changes in its wiring (which has significant implications for the development of biomedical applications that use patterns of stimuli and do not rely on gene therapy{{cite key="CR88" doi="10.1016/j.patter.2023.100737" pmid="37223267" label="88." text="88."}}).

More broadly, the field of diverse intelligence research{{cite key="CR17" doi="10.3389/fpsyg.2016.00902" pmid="27445884" label="17." text="17."}},{{cite key="CR18" doi="10.3389/fmicb.2015.00264" pmid="25926819" label="18." text="18."}},{{cite key="CR89" label="89." text="89."}}–{{cite key="CR92" doi="10.1007/s10339-005-0016-8" pmid="16628463" label="92." text="92."}} seeks to understand cognition in unfamiliar guises and implementations. Beyond traditional studies of organisms with brains, it seeks to understand ways in which learning, decision-making, and different degrees of intelligent problem-solving can be implemented in a wide range of media. Especially important are ways in which evolutionary and engineering processes can scale up the basal cognitive capacity of minimal active matter{{cite key="CR76" label="76." text="76."}} and lead to the emergence of new agents that are in crucial ways “more than the sum of their parts”. Thus, in addition to the biomedical motivation for finding new ways to induce and manipulate memories in GRNs, we seek to use memory in gene regulatory networks as a model system in which to understand the origin of unconventional, minimal cognitive systems. By expanding concepts from neuroscience (such as measures of integration) to novel substrates{{cite key="CR93" doi="10.1080/19420889.2021.2005863" pmid="34925687" label="93." text="93."}}, we hope to understand the relationship between learning and the causal structures that implement active agents composed of parts (i.e., all of us). In doing so, we found a surprising result, in which training reifies the causal potency of a distributed system.

Training a biological network for associative memory increases causal emergence by 128.32%, on average, meaning a factor of almost two-and-a-half. This does not happen for every network: some GRNs remain as they were natively, before their training, while others (the vast majority) adapt based on what they experience. Borrowing an analogy from circuit components, some GRNs behave like resistors (which function the same regardless of their history or the frequency of the incoming signal), while others behave like memristors{{cite key="CR94" doi="10.1080/15592324.2015.1071750" pmid="26237427" label="94." text="94."}} (which have a high degree of hysteresis and are also frequency-dependent). Interestingly, the specific way in which causal emergence rises after training is similar within the various circuits of a given network, suggesting that a network has a consistent “personality” with respect to how stimulation of its various input nodes affects its integrated nature.

This increased causal emergence contrasts dramatically with what we observed in random networks, which have an average increase of only 56.25%. This result suggests that evolution may have selected biological networks to be more responsive to training in a way that is not reducible to random network dynamics. In other words, unlike some generic network properties (attractors, stability, etc.) that are found in even random networks{{cite key="CR95" label="95." text="95."}}, the ones we describe have been (directly or indirectly) reinforced by the processes of life{{cite key="CR96" doi="10.1063/5.0200425" pmid="38865092" label="96." text="96."}}. There was no correlation between causal emergence and mere GRN activity, meaning that our findings cannot be derived from established metrics on networks. This result is consistent with studies on integrated information and psychedelics{{cite key="CR97" doi="10.3389/fnhum.2015.00346" pmid="26124719" label="97." text="97."}},{{cite key="CR98" doi="10.1093/nc/niy008" pmid="30254752" label="98." text="98."}}, which have shown that measurements of “how much activity” exists in the brain do not correlate well with the richness of corresponding conscious experience.

We automatically categorized causal emergence trajectories into behaviors and investigated how the behavior depends on the biology of the network, in particular, phylogeny and gene ontology. We found a dependence between the two, with different phylogenies and gene ontologies responding with different characteristic behaviors. However, we found no relationship between evolutionary history and behavior. Mammals and slime molds are, respectively, the most recent and one of the most ancient taxa in our study, yet they share low levels of diversity and relatively higher levels of increase in causal emergence. Plants (an ancient taxon{{cite key="CR99" label="99." text="99."}}) and insects (a less ancient taxon{{cite key="CR100" label="100." text="100."}}) have, respectively, the greatest positive and negative change of causal emergence. In the future, we will investigate what happens when considering a wider repertoire of ontologies for each phylogeny. Crucially, there is also no relationship between “intelligence” when measured as the number of neurons (if any){{cite key="CR101" doi="10.1134/S0006350922020051" pmid="35789557" label="101." text="101."}} and the effects of training on integration. Mammals (which, in our study, mostly consist of human GRNs) are dominated by plants (that do not even have a nervous system{{cite key="CR99" label="99." text="99."}}) in terms of causal emergence change, and slime molds (having the most primitive nervous systems{{cite key="CR102" doi="10.1016/j.biosystems.2017.12.011" pmid="29326068" label="102." text="102."}}) dominate insects. Subsequent research may identify other biological parameters that map more tightly to the different classes of response that we found in these GRNs (but what we know already is that popular ways to categorize networks are not sufficient to capture the dynamics we observed).

The relationship between causal emergence and gene ontology also deserves mention. The MAPK cascade is not only the most diverse ontology here, but it also corresponds to an almost doubling of causal emergence after training. This finding is relevant considering that, in addition to regulating response to a wide array of stimuli and being found in most eukaryotes{{cite key="CR103" doi="10.1210/edrv.22.2.0428" pmid="11294822" label="103." text="103."}}, this pathway pre-organizes pathway segments so that they respond faster and stronger to subsequent stimuli—that is, that they form new memories more readily{{cite key="CR104" doi="10.1007/s00018-024-05112-7" pmid="38372750" label="104." text="104."}}. MAPK is especially interesting given its central role in stress response and memory, which are very relevant as a kind of cognitive glue{{cite key="CR14" doi="10.3389/fpsyg.2019.02688" pmid="31920779" label="14." text="14."}},{{cite key="CR105" doi="10.1016/j.bbrc.2024.150396" pmid="39018974" label="105." text="105."}},{{cite key="CR106" doi="10.3389/fpls.2018.01697" pmid="30515185" label="106." text="106."}} that helps bind active subunits (such as cells and molecular networks) toward a common purpose in multicellular organisms navigating a range of problem spaces{{cite key="CR16" doi="10.3390/e24060819" pmid="35741540" label="16." text="16."}}.

Similarly, the mitotic cell cycle (the second most diverse ontology) also plays a key role in the reproduction of every cell in the organism. On the other hand, the regulation of the circadian rhythm results in the greatest negative change in emergence after training, contrary to what happens with most ontologies. One possible reason is that the circadian GRNs are not persuadable, or, in other words, hold to their priors more strongly, but it is hard to draw conclusions in the absence of more experiments. In general, our intuitions are limited by the subset of networks analyzed and would be stronger if tested on a larger and more diverse pool of GRNs, consisting of, for example, phylogenies not considered so far in this work. It is a limitation of this area of inquiry that biologically accurate, fully parameterized network models are not plentiful.

There are several essential areas for future work. ODEs are a convenient formalism to study continuous-time GRNs{{cite key="CR107" label="107." text="107."}}, but it is possible they provide spurious behaviors (within certain parameter ranges) that may not map to observable phenotypes{{cite key="CR108" doi="10.7554/eLife.92683" pmid="39804159" label="108." text="108."}}. Also, ODEs model GRNs that operate in isolation and do not consider the biological noise and interactions coming from the intracellular matrix (future work will model the matrix as an environment for receiving and sending feedback to GRNs). Our tests were done in a highly simplified model, focusing on just one layer of biological control, specifically to show the minimal features sufficient to couple learning to increases of causal emergence. Next steps include the integration of this analysis with models of bioelectric{{cite key="CR109" doi="10.1098/rsif.2017.0425" pmid="28954851" label="109." text="109."}}–{{cite key="CR114" doi="10.1021/acs.jpcb.9b01717" pmid="31003574" label="114." text="114."}} and biomechanical{{cite key="CR115" doi="10.1371/journal.pcbi.1012629" pmid="39621778" label="115." text="115."}}–{{cite key="CR117" doi="10.1080/1025584021000047641" pmid="12623438" label="117." text="117."}} aspects of cellular function, to see how these other layers compare with the biochemical one we analyzed here, with respect to the relationship of memories and integration.

It is, of course, essential to test these findings in real cells; technologies such as optogenetics and mesofluidics now exist that can provide the necessary level of temporal control{{cite key="CR118" doi="10.1083/jcb.201612094" pmid="28003330" label="118." text="118."}}. Future work will also consider how causal emergence differs across other dimensions, such as the age of the host (i.e., GRNs in uteri, middle-aged adults, and elderly patients). An intriguing hypothesis is that cancer networks may react differently than tissue networks to training. Such insights would then inform biomedical control for the development of more efficacious drugs with fewer side effects. We have previously suggested that taking advantage of the decision-making, problem-solving, and other competencies of living material, such as by understanding how experiences affect its causality as an integrated whole distinct from the collection of parts, will lead to a much different therapeutic landscape{{cite key="CR6" doi="10.1016/j.molmed.2023.06.007" pmid="37481382" label="6." text="6."}},{{cite key="CR88" doi="10.1016/j.patter.2023.100737" pmid="37223267" label="88." text="88."}}.

Alternative approaches to model causality exist, especially in the field of free energy minimization{{cite key="CR119" doi="10.3390/e14112100" pmid="23204829" label="119." text="119."}}. However, while useful for inferring interactions from data, they either rely on generative models and priors (e.g., dynamic causal models) or do not inherently address causal emergence but mainly represent statistical structure (e.g., Bayesian networks), further justifying the ΦID as the preferred measure of causal emergence. Still, studies on the interlink between integrated information and the free energy principle have improved our understanding of the human mind{{cite key="CR120" doi="10.3389/frai.2020.00030" pmid="33733149" label="120." text="120."}} and virtual agents and environments{{cite key="CR121" doi="10.1371/journal.pcbi.1011346" pmid="37862364" label="121." text="121."}}, and future work will fully merge causal emergence in GRNs with free energy minimization.

Three other areas offer immediate opportunities for further investigation. First is evolution. Significant work has looked at the interplay between intelligence and evolvability{{cite key="CR122" doi="10.1098/rsfs.2016.0158" pmid="28479986" label="122." text="122."}}–{{cite key="CR129" label="129." text="129."}}. Simulations and in vitro experiments could now look at the effects of learning-induced potentiation of integrated agency on the evolutionary process. We hypothesize that such experiments could reveal bootstrapping and feedback loop dynamics in which causal emergence improves learning ability, which in turn increases causal emergence, leading to an intelligence ratchet that could potentiate the emergence of agency in the world. Second, the study of the phylogenetic and ontogenetic origins of Selfhood and integrated minds may be enriched by a better understanding of relevant dynamics not tied to a specific neural basis. Third, an expanded survey of training modes (besides associative conditioning), and subject matter (pathways, and other networks in biological and technological systems) should be examined for these dynamics.

Furthermore, these data may suggest that GRN modification (i.e., almost all pharmacological interventions) may need to be part of the discussions that regulate the tradeoff between the needs of human patients and those of biologicals used for research. This includes both those used for basic science experiments, and those that produce therapeutics—animals making antibodies and other drugs, humanized pigs and other sources of heterologous transplantation materials. In other words, to whatever extent integration metrics may relate to the existence of an inner perspective in a system{{cite key="CR57" doi="10.1038/nrn.2016.44" pmid="27225071" label="57." text="57."}},{{cite key="CR63" doi="10.1371/journal.pcbi.1003588" pmid="24811198" label="63." text="63."}},{{cite key="CR130" doi="10.1093/nc/niy007" pmid="30042860" label="130." text="130."}}–{{cite key="CR132" doi="10.2307/25470707" pmid="19098144" label="132." text="132."}}, the work described here provides an additional tool for discussions of ethics in the practice of biology and medicine.

## Conclusions

Questions about the capabilities of living matter, and the applicability of tools from computational and cognitive sciences outside the neural domain, form the basis of an exciting emerging field that encompasses efforts to understand basal cognition, diverse intelligence, active matter, and unconventional computing{{cite key="CR15" doi="10.3389/fnsys.2022.768201" pmid="35401131" label="15." text="15."}},{{cite key="CR102" doi="10.1016/j.biosystems.2017.12.011" pmid="29326068" label="102." text="102."}},{{cite key="CR133" doi="10.1016/j.biosystems.2022.104694" pmid="35595194" label="133." text="133."}}–{{cite key="CR146" doi="10.1016/j.copbio.2015.02.011" pmid="25765672" label="146." text="146."}}. We suspect it is likely that the ability to modulate integrated emergent agency by specific training experiences (that do not require physical rewiring) will have implications for not only evolutionary biology and philosophy of mind but also for engineering efforts involving biological, engineered, and hybrid agents.

## Materials and methods

## Biological models and simulation

We curated a dataset of 29 peer-reviewed biological network models from the BioModels open database{{cite key="CR70" doi="10.1093/nar/gkz1055" pmid="31701150" label="70." text="70."}} encompassing all the strata of life (from bacteria to humans), the same adopted in ref. {{cite key="CR87" doi="10.3390/ijms24010285" pmid="36613729" label="87." text="87."}}. Each model describes a GRN whose nodes are proteins, metabolites, or genes (the species of a network) and whose edges are mutual reactions. Each network is modeled over time according to chemical rate law ODEs, and so each one is a continuous-time dynamical system. Species take values on a continuous domain (like protein concentrations or gene expression levels). We relied on the SBMLtoODEjax Python library{{cite key="CR147" label="147." text="147."}}, which parses System Biology Markup Language specification files into JAX programs. We then simulated each model in AutoDiscJAX (https://github.com/flowersteam/autodiscjax), which is not only written in the highly efficient and compute-optimized JAX language but also enables interventions on GRNs like applying stimuli. For all experiments, simulations were integrated with the fourth-order Runge-Kutta method using a step size of 0.01.

## Random models

We built a set of 145 (5 different seeds per biological model) random networks by the gene circuit method{{cite key="CR71" doi="10.1016/0925-4773(94)00310-j" pmid="7748785" label="71." text="71."}}, as in ref. {{cite key="CR87" doi="10.3390/ijms24010285" pmid="36613729" label="87." text="87."}}. For each biological network, we created five different random networks by sampling—with different random seeds—the parameters (i.e., connection strengths, initial concentrations, and constants) from a uniform distribution U(0, 1), where we set the bounds to be consistent with the empirical distribution of parameters in the biological models. So, we created a total of 145 random networks. These models had the same distribution of structural properties, in particular topology and network theoretic properties (in-degree, out-degree, betweenness centrality, PageRank, HITS scores) as the biological models they are built from, thus representing a class of synthetic biological networks with structured properties and random weights.

## Memory evaluation

Of the types of memory identified in ref. {{cite key="CR87" doi="10.3390/ijms24010285" pmid="36613729" label="87." text="87."}}, here we focused on *associative* memory, since it most emphasizes the need for a network to integrate experiences across different nodes, and because it is the most interesting clinically (offering the possibility of associating powerful but toxic drugs with “placebo” triggers){{cite key="CR88" doi="10.1016/j.patter.2023.100737" pmid="37223267" label="88." text="88."}}. Associative memory is analogous to Pavlovian training in animals; we present an illustration in Fig. 1A, with the corresponding training schedule for our ODE GRNs in Fig. 1B. Associative memory involves a triplet of nodes (a *circuit*): a target R, an UCS that regulates R, and a NS that does not. We first “relaxed” the GRN to allow it to settle on a steady state and have a baseline for its pre-training behavior (*relaxation* phase) by simulating it for *t*s time steps without any stimuli. We then trained it by stimulating UCS and NS simultaneously (*training* phase) for another *t*s time steps. If, finally, stimulation of NS only regulated (*testing* phase) for other *t*s time steps, we said the network had “learned” to associate UCS with NS, turning NS into a conditioned stimulus CS. After preliminary experiments, we found *t*s = 250,000 (2500 s of simulated time) to be sufficient for all the networks to settle on steady values.

For each network, we tested every possible triplet of nodes for associative memory. Since biological entities take on continuous values in ODE networks, we can either up-stimulate (increase the value to some extent) or down-stimulate (decrease the value up to some extent) for a specific species. Similarly, stimulation can up-regulate or down-regulate R, depending on whether stimulation increases or decreases its value. Following{{cite key="CR87" doi="10.3390/ijms24010285" pmid="36613729" label="87." text="87."}}, we up-stimulated and down-stimulated by setting the quantity of a stimulus ST to *e*maxSTx100 and *e*minST/100, respectively, where *e*maxST and *e*minST were the maximum and the minimum values the species attained. We called R up-regulated if the mean value during testing was at least twice that during relaxation, and down-regulated if it was no more than half. In line with{{cite key="CR87" doi="10.3390/ijms24010285" pmid="36613729" label="87." text="87."}}, we found these values for stimulation and regulation to result in associative learning in our network and simulate the delivery of real-world drugs.

Stimulation through the delivery of real-world drugs did not take place in one persistent bout, but in several time-delayed dispensations. For this reason, we applied stimulation in pulses: we partitioned the phase (whether training or testing) into five equally sized time intervals and alternated between applying the stimulus (i.e., at the first, third, and fifth intervals) and not applying it. When a stimulus was not applied, the species followed their intrinsic dynamics as dictated by the network; in the Results, we verify that this pulsed stimulation was not correlated with causal emergence and, thus, could not alone explain the increase in emergence after training.

Of all the triplets of the 29 biological networks considered, the 808 that passed the pretest belonged to 19 networks (more than half), in line with ref. {{cite key="CR87" doi="10.3390/ijms24010285" pmid="36613729" label="87." text="87."}}. We considered these circuits for all the analyses and visualizations.

## Data preprocessing

We applied the following preprocessing steps from ref. {{cite key="CR148" doi="10.1371/journal.pcbi.1012149" pmid="40228211" label="148." text="148."}} to highlight underlying structures in the GRN simulation data and allow for more meaningful inferences. For each simulated ODE trajectory, we performed global signal regression by regressing out the mean at each time step across the species to filter out global artifacts; these could be of biological significance, but, when computing information flows, we are interested in changes from the baseline and not global trends{{cite key="CR149" doi="10.1016/j.neuroimage.2017.02.036" pmid="28213118" label="149." text="149."}}. Second, we removed autocorrelation. Indeed, biological signals are known to be autocorrelated, which could inflate pairwise dependencies between time series by reducing the effective degrees of freedom{{cite key="CR150" doi="10.1016/j.neuroimage.2019.05.011" pmid="31158478" label="150." text="150."}}. We followed the approach of{{cite key="CR151" label="151." text="151."}} and performed the following steps independently for each species: we computed the linear least-squares regression between time *t* –1 and *t*, computed the predicted values at time given the regression results, and finally obtained the residuals as our preprocessed signal.

## Information theory and partial information decomposition

Information theory, originally introduced to study the transmission capacity of communication channels, has over the years emerged as a principled language to evaluate dependencies in complex systems, including biological{{cite key="CR152" doi="10.3390/ijms23179580" pmid="36076979" label="152." text="152."}}. The basic object of study is Shannon’s entropy:

HX=−∑xpxlnpxWhere the summation is over the support of *X*, and it quantifies the amount of uncertainty about a random variable *X*. We can then define for a process consisting of a “source” variable *X* and a “target” variable *Y* the *mutual information* as the uncertainty that is left on *Y* after observing *X*, i.e., how much information observing *X* discloses about *Y*.

What if there is more than one source variable, as happens in complex systems like regulatory networks? For a finer-grained understanding of information, we must consider all the different ways information flows across a system. Intuitively, let us consider the case of stereoscopic vision in humans: with one eye open, we perceive a *unique* set of visual features for each, and also *redundant* features both of our eyes capture, but, finally, depth perception, which can only be captured if both eyes are open simultaneously, corresponds to *synergistic* information. The seminal work on Partial Information Decomposition (PID) provides a framework to parcel out mutual information into various information atoms (redundant, unique, and synergistic){{cite key="CR153" label="153." text="153."}}.

Mutual information and PID, by themselves, are instantaneous measures of integration; they fail to capture the temporal and causal aspects of information dependencies up to and including all future time steps, a crucial aspect for dynamical systems that evolve over time{{cite key="CR65" doi="10.1098/rsta.2021.0246" pmid="35599558" label="65." text="65."}}, like our models of biological regulation.

## Causal emergence and integrated information decomposition

We investigated how associative learning impacts the causal emergence of a system, meant as the ability of a whole to influence the future of its parts. Several operationalizations to quantify the integration of a system have blossomed, like the various Φ measures, with groundbreaking results in neuroscience{{cite key="CR154" doi="10.1186/1471-2202-5-42" pmid="15522121" label="154." text="154."}}. Still, they are unidimensional and so tend to behave inconsistently{{cite key="CR155" doi="10.1103/PhysRevE.100.032305" pmid="31640038" label="155." text="155."}}, like the famed Tononi’s Φ. We pursued a multidimensional decomposition and relied on the recent framework of Integrated Information Decomposition ΦID{{cite key="CR64" label="64." text="64."}}; it is a finer decomposition of the PID and captures all informational dependencies of a system in space (macro- and micro-scale) and time (instantaneous up to and including all future time steps). According to general assumptions outlined in ref. {{cite key="CR66" doi="10.1371/journal.pcbi.1008289" pmid="33347467" label="66." text="66."}}, a system’s capacity to display emergence depends on how much information the whole provides about the future evolution that cannot be inferred by any subset of parts. The ΦID formal apparatus then tells us that we can decompose emergence capacity as the sum of two terms:

) *Downward causation*: the amount of information that the whole predicts about the future of the single components;

) *Causal decoupling*: the amount of information that the whole predicts about the future of the whole.

This definition previously appeared to quantify the reduction in emergence capacity between healthy and brain-injured patients{{cite key="CR69" doi="10.1016/j.neuroimage.2023.119926" pmid="36740030" label="69." text="69."}}; we chose it as our measure of *causal emergence* in biological systems since it considers all types of influences the whole can have on the future of a system. We present a schematic of how causal emergence is derived from GRN data in Fig. 8.

## Gaussian information theory

Our models are continuous-valued biological dynamical systems, while information theory was originally defined for discrete random variables. We used the continuous generalization of Shannon’s entropy, the differential entropy:

HX=∫xpxlnpxdxWhere the integral is over the support of *X*. This generalization is, in general, hard to compute because it requires estimating *p*(*x*). But, if we assume that px is distributed as a Gaussian, we can leverage closed-form estimators for the entropy and, as a result, all the other information measures{{cite key="CR156" doi="10.1103/PhysRevE.91.052802" pmid="26066207" label="156." text="156."}}. Indeed, the bivariate mutual information (in natural units) becomes:

IX,Y=−ln1−ρ22Where ρ is the Pearson correlation coefficient between *X* and *Y*. While the Gaussian hypothesis is limiting in the general case, for our specific data we verified, through the Shapiro-Wilk test, that our preprocessed data were significantly described by the Gaussian distribution.

Most practical computations of causal emergence converge on the same simple form for Gaussian continuous variables that we adopted here. We first computed the lag-1 mutual information matrix among all pairs of nodes in the system using the equation above{{cite key="CR157" doi="10.1089/brain.2011.0008" pmid="22432952" label="157." text="157."}}. Since we cannot handle systems with several elements because of the combinatorics involved{{cite key="CR158" label="158." text="158."}}, we reduced the dimensionality by the Minimum Information Bipartition (MIB){{cite key="CR159" doi="10.3390/e20030173" pmid="33265264" label="159." text="159."}}. The MIB bisects the system into two components by approximating the bisection through the Fiedler vector (the eigenvector of the graph Laplacian corresponding to the smallest non-zero eigenvalue). After bisecting the graph with the Fiedler vector, we averaged within each component and compared the dynamics of the two parts to the whole. In essence, we sliced a watermelon along its longest axis and measured the extent to which the average number of seeds in one half predicted the average number of seeds in the other. Finally, we solved a linear system of equations relating the mutual information to the atoms the ΦID is decomposed in.

## Behavior descriptors

We extracted seven descriptors from each causal emergence trajectory to be fed to an unsupervised learning pipeline for automatic classification into behaviors. The descriptors are:

*Trend*: the slope of the least squares fit of the trajectory. A positive slope indicates an increasing trend, while a negative slope indicates a decreasing trend.

*Monotonicity*: the Kendall’s tau coefficient between the trajectory and the sequence of its time stamps. Kendall’s tau is a standard statistic to measure ordinal association between two quantities, and in our case, it is the highest for a perfectly monotonically increasing trajectory, and the lowest for a perfectly monotonically decreasing one, with values around zero corresponding to the trajectory fluctuating independently of the time axis.

*Flatness*: how flat the trajectory is and does not locally deviate from the mean. We divided the trajectory into consecutive intervals and approximated the trajectory with the mean over each interval. We computed flatness as the r-squared coefficient of this approximation: the higher the coefficient, the better fit are the local means, meaning the trajectory was locally flat (though jumps may have existed in correspondence with the interval boundaries). After preliminary experiments, we found an interval size of 100 to correctly capture the intuition behind the flatness of a trajectory.

*Number of peaks*: the number of local minima and maxima of the trajectory. To detect the maxima of a trajectory, we searched the time step list for values that are higher than the values neighboring them, and, to exclude weak maxima, filtered out those that were not equal to the maximum over a centered window of size 100 to correctly capture the intuition behind a peak. To detect the local minima, we repeated the same procedure but for values that are smaller.

*Average distance among peaks*: the average distance among all the peaks from 4) (or 0 if there were none).

*Average difference among peaks*: the average difference in causal emergence value of the peaks from 4) (or 0 if there were none).

*Range*: the difference in causal emergence value between the maximum and the minimum peaks.

## Statistics and reproducibility

General information on what statistical tests were carried out is made explicit in the text whenever a test is mentioned. For all tests, we used 0.05 as the confidence level and reported the sample sizes in the description of the corresponding experiment. When random data were simulated, five different random seeds were used to seed the replicates.

## Reporting summary

Further information on research design is available in the Nature Portfolio Reporting Summary linked to this article.

## Supplementary information

Reporting Summary

## Acknowledgments

We thank Thomas Varley, Mayalen Etcheverry, and Surama Biswas for their invaluable software help. We also thank Patrick Erickson and Léo Pio-Lopez for meaningful discussions, and Julia Poirier for assistance with the manuscript. M.L. gratefully acknowledges the support of the Templeton World Charity Foundation (TWCF0606).

## Author contributions

M.L. and F.P.—conceptualization of project goals, experimental design, data analysis and interpretation, manuscript preparation and editing. F.P.—coding, performing in silico experiments, data gathering. A.G.—interpretation, writing—review & editing. M.L.—funding acquisition.

## Peer review

## Peer review information

*Communications Biology* thanks Schahram Dustdar, Gordana Dodig-Crnkovic and Robert Prentner for their contribution to the peer review of this work. Primary Handling Editors: Aylin Bircan.

## Data availability

The biological gene regulatory networks employed in this study are freely available as part of the BioModels project{{cite key="CR70" doi="10.1093/nar/gkz1055" pmid="31701150" label="70." text="70."}}.

## Code availability

We released all the code necessary to reproduce and replicate the experiments of this paper at https://github.com/pigozzif/IntegratedInformationGeneRegulation.

## Competing interests

M.L. receives funding in the form of a sponsored research agreement to Tufts University from Astonishing Labs, a company that seeks to advance biomedicine via tools that exploit the basal cognition of molecular networks. All other authors declare no competing interests.

## Footnotes

**Publisher’s note** Springer Nature remains neutral with regard to jurisdictional claims in published maps and institutional affiliations.

**Change history**

/23/2026

A Correction to this paper has been published: 10.1038/s42003-026-09668-x

## Supplementary information

The online version contains supplementary material available at 10.1038/s42003-025-08411-2.

## References

Downward Causation and the Neurobiology of Free Will2.Downward Causation and the Neurobiology of Free Will3.J. R. Soc. Interface54.ProcALIFE 2012: The Thirteenth International Conference on the Synthesis and Simulation of Living Systems5.J. R. Soc. Interface136.Trends Mol. Med.297.Commun. Biol.78.Nature4459.Bioessays3110.Morphogenetic Engineering11.Commun. Eng.112.Sci. Robot.313.Evolution6414.Front. Psychol.1015.Front. Syst. Neurosci.1616.Entropy2417.Front. Psychol.718.Front. Microbiol.619.Curr. Biol.3420.Philos. Trans. A37521.ALIFE 2019: The 2019 Conference on Artificial Life22.PLoS Comput. Biol.1423.PLoS Comput. Biol.1424.Dewan, E. M. Consciousness as an emergent causal agent in the context of control system theory. (eds Globus G., Maxwell G., Savodnik I.) (Plenum Press, 1976).25.Science29526.Cell Mol. Life Sci.7527.Semin. Cancer Biol.2328.Pharm. Ther.13829.PLoS Comput. Biol.730.Cell14431.Genetics20932.Trends Biotechnol.3633.Nat. Methods1134.Biosens. Bioelectron.17835.Acta Biochim. Pol.6836.Nat. Commun.737.Nat. Commun.638.Nucleic Acids Res.4139.Nat. Rev. Genet.1340.PLoS ONE641.Artif. Life2442.Int. J. Dev. Biol.4743.Entropy2444.Philos. Trans. A36645.J. Comput. Biol.1846.J. Comput. Biol.1847.J. Theor. Biol.26548.Lect. Notes Comput. Sci.635049.Trends Biochem. Sci.4550.Sci. Rep.551.Sci. Rep.552.Mini Rev. Med. Chem.1553.Semin. Cancer Biol.3054.Nat. Commun.855.Biol. Direct.1056.Commun. Integr. Biol.1357.Nat. Rev. Neurosci.1758.PLoS Comput. Biol.559.Neurosci. Conscious201660.https://arxiv.org/abs/2310.2038661.Nat. Commun.1162.Commun. Biol.663.PLoS Comput. Biol.1064.https://arxiv.org/abs/1909.0229765.Philos. Trans. A38066.PLoS Comput. Biol.1667.Nat. Neurosci.2568.Elife1269.Neuroimage26970.Nucleic Acids Res.4871.Mech. Dev.4972.Nature52173.Appl. Stat.2874.J. Mach. Learn. Res.975.Biol. J. Linn. Soc.13976.Philos. Sci.1077.Complex Methods: Principles, Methods and Applications78.Introduction to Dynamical Systems79.J. Comput. Biol.980.NPJ Syst. Biol. Appl.981.BMC Bioinform.882.Stem Cell Rep.1683.Nature47384.Proc. Natl. Acad. Sci. USA11485.Sci. Rep.686.iScience2487.Int. J. Mol. Sci.2488.Patterns489.Biol. J. Linn. Soc.13990.Biochem. Biophys. Res. Commun.56491.Adapt. Behav.2892.Cogn. Process793.Commun. Integr. Biol.1494.Plant Signal Behav.1095.The Origins of Order:Self Organization and Selection in Evolution96.Chaos3497.Front. Hum. Neurosci.998.Neurosci. Conscious.201899.Evolution and Diversification of Land Plants100.The Insects: an Outline of Entomology101.Biophysics67102.Biosystems165103.Endocr. Rev.22104.Cell Mol. Life Sci.81105.Biochem. Biophys. Res. Commun.731106.Front. Plant Sci.9107.J. Membr. Comput.2108.Elife13109.J. R. Soc. Interface14110.Front. Bioeng. Biotechnol.4111.Cancers13112.J. Phys. Chem. Lett.11113.Prog. Biophys. Mol. Biol.149114.J. Phys. Chem. B123115.PLoS Comput. Biol.20116.Nat. Commun.8117.Comput. Methods Biomech. Biomed. Eng.6118.J. Cell Biol.216119.Entropy14120.Front. Artif. Intell.3121.PLoS Comput. Biol.19122.Interface Focus7123.Trends Ecol. Evol.31124.Evol. Biol.43125.Evol. Biol.39126.Entropy25127.Interface Focus13128.Biosemiotics15129.Complex Syst.1130.Neurosci. Conscious.2018131.Arch. Ital. Biol.150132.Biol. Bull.215133.Biosystems218134.Nature607135.Proc. Natl. Acad. Sci. USA118136.Proc. Natl. Acad. Sci. USA118137.Phys. Rev. X10138.Adapt. Behav.28139.Adv. Mater.30140.Nature594141.Soft Matter16142.Int. J. Parallel, Emerg. Distrib. Syst.33143.Bionanoscience8144.Interface Focus8145.Artif. Life23146.Curr. Opin. Biotechnol.34147.NeurIPS 2023 AI for Science Workshop148.PLOS Comput. Biol.21149.Neuroimage150150.Neuroimage199151.https://arxiv.org/abs/2201.02461152.Int. J. Mol. Sci23153.https://arxiv.org/abs/1004.2515154.BMC Neurosci.5155.Phys. Rev. E100156.Phys. Rev. E91157.Brain Connect1158.https://arxiv.org/abs/2410.06224159.Entropy20

## Associated Data

## Supplementary Materials

Reporting Summary

## Data Availability Statement

The biological gene regulatory networks employed in this study are freely available as part of the BioModels project{{cite key="CR70" doi="10.1093/nar/gkz1055" pmid="31701150" label="70." text="70."}}.

We released all the code necessary to reproduce and replicate the experiments of this paper at https://github.com/pigozzif/IntegratedInformationGeneRegulation.

## Bibliography

- {{cite key="CR1" label="1." text="1."}}
- {{cite key="CR5" doi="10.1098/rsif.2016.0555" pmid="27807271" label="5." text="5."}}
- {{cite key="CR6" doi="10.1016/j.molmed.2023.06.007" pmid="37481382" label="6." text="6."}}
- {{cite key="CR13" doi="10.1111/j.1558-5646.2009.00929.x" pmid="20100213" label="13." text="13."}}
- {{cite key="CR14" doi="10.3389/fpsyg.2019.02688" pmid="31920779" label="14." text="14."}}
- {{cite key="CR15" doi="10.3389/fnsys.2022.768201" pmid="35401131" label="15." text="15."}}
- {{cite key="CR16" doi="10.3390/e24060819" pmid="35741540" label="16." text="16."}}
- {{cite key="CR17" doi="10.3389/fpsyg.2016.00902" pmid="27445884" label="17." text="17."}}
- {{cite key="CR19" doi="10.1016/j.cub.2024.10.041" pmid="39566497" label="19." text="19."}}
- {{cite key="CR20" doi="10.1098/rsta.2016.0358" pmid="29133455" label="20." text="20."}}
- {{cite key="CR23" doi="10.1371/journal.pcbi.1006114" pmid="29684020" label="23." text="23."}}
- {{cite key="CR24" label="24." text="24."}}
- {{cite key="CR25" doi="10.1126/science.1069883" pmid="11872831" label="25." text="25."}}
- {{cite key="CR26" doi="10.1007/s00018-017-2679-6" pmid="29018868" label="26." text="26."}}
- {{cite key="CR28" doi="10.1016/j.pharmthera.2013.01.016" pmid="23384594" label="28." text="28."}}
- {{cite key="CR29" doi="10.1371/journal.pcbi.1002208" pmid="21998573" label="29." text="29."}}
- {{cite key="CR31" doi="10.1534/genetics.118.300995" pmid="30049818" label="31." text="31."}}
- {{cite key="CR32" doi="10.1016/j.tibtech.2017.11.003" pmid="29229492" label="32." text="32."}}
- {{cite key="CR35" doi="10.18388/abp.2020_5744" pmid="34460209" label="35." text="35."}}
- {{cite key="CR36" doi="10.1038/ncomms12959" pmid="27694830" label="36." text="36."}}
- {{cite key="CR41" doi="10.1162/artl_a_00262" pmid="29664344" label="41." text="41."}}
- {{cite key="CR42" pmid="14756344" label="42." text="42."}}
- {{cite key="CR48" label="48." text="48."}}
- {{cite key="CR49" doi="10.1016/j.tibs.2019.12.005" pmid="32008897" label="49." text="49."}}
- {{cite key="CR55" doi="10.1186/s13062-015-0097-y" pmid="26631109" label="55." text="55."}}
- {{cite key="CR56" doi="10.1080/19420889.2020.1802914" pmid="33014263" label="56." text="56."}}
- {{cite key="CR59" doi="10.1093/nc/niw012" pmid="30788150" label="59." text="59."}}
- {{cite key="CR60" label="60." text="60."}}
- {{cite key="CR61" doi="10.1038/s41467-020-15968-5" pmid="32350282" label="61." text="61."}}
- {{cite key="CR62" doi="10.1038/s42003-023-04843-w" pmid="37095282" label="62." text="62."}}
- {{cite key="CR63" doi="10.1371/journal.pcbi.1003588" pmid="24811198" label="63." text="63."}}
- {{cite key="CR64" label="64." text="64."}}
- {{cite key="CR65" doi="10.1098/rsta.2021.0246" pmid="35599558" label="65." text="65."}}
- {{cite key="CR66" doi="10.1371/journal.pcbi.1008289" pmid="33347467" label="66." text="66."}}
- {{cite key="CR67" doi="10.1038/s41593-022-01070-0" pmid="35618951" label="67." text="67."}}
- {{cite key="CR68" doi="10.7554/eLife.88173" pmid="39022924" label="68." text="68."}}
- {{cite key="CR69" doi="10.1016/j.neuroimage.2023.119926" pmid="36740030" label="69." text="69."}}
- {{cite key="CR70" doi="10.1093/nar/gkz1055" pmid="31701150" label="70." text="70."}}
- {{cite key="CR71" doi="10.1016/0925-4773(94)00310-j" pmid="7748785" label="71." text="71."}}
- {{cite key="CR72" doi="10.1038/nature14539" pmid="26017442" label="72." text="72."}}
- {{cite key="CR73" label="73." text="73."}}
- {{cite key="CR74" label="74." text="74."}}
- {{cite key="CR75" label="75." text="75."}}
- {{cite key="CR76" label="76." text="76."}}
- {{cite key="CR77" label="77." text="77."}}
- {{cite key="CR78" label="78." text="78."}}
- {{cite key="CR79" doi="10.1089/10665270252833208" pmid="11911796" label="79." text="79."}}
- {{cite key="CR80" doi="10.1038/s41540-023-00312-6" pmid="37857632" label="80." text="80."}}
- {{cite key="CR81" doi="10.1186/1471-2105-8-S6-S9" pmid="17903290" label="81." text="81."}}
- {{cite key="CR82" doi="10.1016/j.stemcr.2021.04.007" pmid="33979593" label="82." text="82."}}
- {{cite key="CR83" doi="10.1038/nature10011" pmid="21562557" label="83." text="83."}}
- {{cite key="CR84" doi="10.1073/pnas.1617387114" pmid="28655847" label="84." text="84."}}
- {{cite key="CR85" doi="10.1038/srep24456" pmid="27087469" label="85." text="85."}}
- {{cite key="CR86" doi="10.1016/j.isci.2021.102131" pmid="33748699" label="86." text="86."}}
- {{cite key="CR87" doi="10.3390/ijms24010285" pmid="36613729" label="87." text="87."}}
- {{cite key="CR88" doi="10.1016/j.patter.2023.100737" pmid="37223267" label="88." text="88."}}
- {{cite key="CR18" doi="10.3389/fmicb.2015.00264" pmid="25926819" label="18." text="18."}}
- {{cite key="CR89" label="89." text="89."}}
- {{cite key="CR92" doi="10.1007/s10339-005-0016-8" pmid="16628463" label="92." text="92."}}
- {{cite key="CR93" doi="10.1080/19420889.2021.2005863" pmid="34925687" label="93." text="93."}}
- {{cite key="CR94" doi="10.1080/15592324.2015.1071750" pmid="26237427" label="94." text="94."}}
- {{cite key="CR95" label="95." text="95."}}
- {{cite key="CR96" doi="10.1063/5.0200425" pmid="38865092" label="96." text="96."}}
- {{cite key="CR97" doi="10.3389/fnhum.2015.00346" pmid="26124719" label="97." text="97."}}
- {{cite key="CR98" doi="10.1093/nc/niy008" pmid="30254752" label="98." text="98."}}
- {{cite key="CR99" label="99." text="99."}}
- {{cite key="CR100" label="100." text="100."}}
- {{cite key="CR101" doi="10.1134/S0006350922020051" pmid="35789557" label="101." text="101."}}
- {{cite key="CR102" doi="10.1016/j.biosystems.2017.12.011" pmid="29326068" label="102." text="102."}}
- {{cite key="CR103" doi="10.1210/edrv.22.2.0428" pmid="11294822" label="103." text="103."}}
- {{cite key="CR104" doi="10.1007/s00018-024-05112-7" pmid="38372750" label="104." text="104."}}
- {{cite key="CR105" doi="10.1016/j.bbrc.2024.150396" pmid="39018974" label="105." text="105."}}
- {{cite key="CR106" doi="10.3389/fpls.2018.01697" pmid="30515185" label="106." text="106."}}
- {{cite key="CR107" label="107." text="107."}}
- {{cite key="CR108" doi="10.7554/eLife.92683" pmid="39804159" label="108." text="108."}}
- {{cite key="CR109" doi="10.1098/rsif.2017.0425" pmid="28954851" label="109." text="109."}}
- {{cite key="CR114" doi="10.1021/acs.jpcb.9b01717" pmid="31003574" label="114." text="114."}}
- {{cite key="CR115" doi="10.1371/journal.pcbi.1012629" pmid="39621778" label="115." text="115."}}
- {{cite key="CR117" doi="10.1080/1025584021000047641" pmid="12623438" label="117." text="117."}}
- {{cite key="CR118" doi="10.1083/jcb.201612094" pmid="28003330" label="118." text="118."}}
- {{cite key="CR119" doi="10.3390/e14112100" pmid="23204829" label="119." text="119."}}
- {{cite key="CR120" doi="10.3389/frai.2020.00030" pmid="33733149" label="120." text="120."}}
- {{cite key="CR121" doi="10.1371/journal.pcbi.1011346" pmid="37862364" label="121." text="121."}}
- {{cite key="CR122" doi="10.1098/rsfs.2016.0158" pmid="28479986" label="122." text="122."}}
- {{cite key="CR129" label="129." text="129."}}
- {{cite key="CR57" doi="10.1038/nrn.2016.44" pmid="27225071" label="57." text="57."}}
- {{cite key="CR130" doi="10.1093/nc/niy007" pmid="30042860" label="130." text="130."}}
- {{cite key="CR132" doi="10.2307/25470707" pmid="19098144" label="132." text="132."}}
- {{cite key="CR133" doi="10.1016/j.biosystems.2022.104694" pmid="35595194" label="133." text="133."}}
- {{cite key="CR146" doi="10.1016/j.copbio.2015.02.011" pmid="25765672" label="146." text="146."}}
- {{cite key="CR147" label="147." text="147."}}
- {{cite key="CR148" doi="10.1371/journal.pcbi.1012149" pmid="40228211" label="148." text="148."}}
- {{cite key="CR149" doi="10.1016/j.neuroimage.2017.02.036" pmid="28213118" label="149." text="149."}}
- {{cite key="CR150" doi="10.1016/j.neuroimage.2019.05.011" pmid="31158478" label="150." text="150."}}
- {{cite key="CR151" label="151." text="151."}}
- {{cite key="CR152" doi="10.3390/ijms23179580" pmid="36076979" label="152." text="152."}}
- {{cite key="CR153" label="153." text="153."}}
- {{cite key="CR154" doi="10.1186/1471-2202-5-42" pmid="15522121" label="154." text="154."}}
- {{cite key="CR155" doi="10.1103/PhysRevE.100.032305" pmid="31640038" label="155." text="155."}}
- {{cite key="CR156" doi="10.1103/PhysRevE.91.052802" pmid="26066207" label="156." text="156."}}
- {{cite key="CR157" doi="10.1089/brain.2011.0008" pmid="22432952" label="157." text="157."}}
- {{cite key="CR158" label="158." text="158."}}
- {{cite key="CR159" doi="10.3390/e20030173" pmid="33265264" label="159." text="159."}}
- {{cite key="CR2" label="2." text="2."}}
- {{cite key="CR3" doi="10.1098/rsif.2008.0018" pmid="18319208" label="3." text="3."}}
- {{cite key="CR4" label="4." text="4."}}
- {{cite key="CR7" doi="10.1038/s42003-024-06037-4" pmid="38548821" label="7." text="7."}}
- {{cite key="CR8" doi="10.1038/445715a" pmid="17301775" label="8." text="8."}}
- {{cite key="CR9" doi="10.1002/bies.200800084" pmid="19204991" label="9." text="9."}}
- {{cite key="CR10" label="10." text="10."}}
- {{cite key="CR11" label="11." text="11."}}
- {{cite key="CR12" doi="10.1126/scirobotics.aau9178" pmid="33141694" label="12." text="12."}}
- {{cite key="CR21" label="21." text="21."}}
- {{cite key="CR22" doi="10.1371/journal.pcbi.1006343" pmid="30048445" label="22." text="22."}}
- {{cite key="CR27" doi="10.1016/j.semcancer.2013.06.005" pmid="23796463" label="27." text="27."}}
- {{cite key="CR30" doi="10.1016/j.cell.2011.02.017" pmid="21414487" label="30." text="30."}}
- {{cite key="CR33" doi="10.1038/nmeth.2926" pmid="24781324" label="33." text="33."}}
- {{cite key="CR34" doi="10.1016/j.bios.2021.113028" pmid="33508538" label="34." text="34."}}
- {{cite key="CR37" doi="10.1038/ncomms7226" pmid="25670371" label="37." text="37."}}
- {{cite key="CR38" doi="10.1093/nar/gkt605" pmid="23847100" label="38." text="38."}}
- {{cite key="CR39" doi="10.1038/nrg3227" pmid="22596318" label="39." text="39."}}
- {{cite key="CR40" doi="10.1371/journal.pone.0022490" pmid="21850228" label="40." text="40."}}
- {{cite key="CR43" doi="10.3390/e24030311" pmid="35327822" label="43." text="43."}}
- {{cite key="CR44" doi="10.1098/rsta.2007.2092" pmid="17673410" label="44." text="44."}}
- {{cite key="CR45" doi="10.1089/cmb.2010.0069" pmid="21214342" label="45." text="45."}}
- {{cite key="CR46" doi="10.1089/cmb.2010.0224" pmid="21417939" label="46." text="46."}}
- {{cite key="CR47" doi="10.1016/j.jtbi.2010.04.012" pmid="20399217" label="47." text="47."}}
- {{cite key="CR50" doi="10.1038/srep10182" pmid="25960144" label="50." text="50."}}
- {{cite key="CR51" doi="10.1038/srep13786" pmid="26348923" label="51." text="51."}}
- {{cite key="CR52" doi="10.2174/1389557515666150219144336" pmid="25694072" label="52." text="52."}}
- {{cite key="CR53" doi="10.1016/j.semcancer.2013.12.004" pmid="24412105" label="53." text="53."}}
- {{cite key="CR54" doi="10.1038/ncomms14826" pmid="28429717" label="54." text="54."}}
- {{cite key="CR58" doi="10.1371/journal.pcbi.1000462" pmid="19680424" label="58." text="58."}}
- {{cite key="CR90" doi="10.1016/j.bbrc.2020.08.115" pmid="32950231" label="90." text="90."}}
- {{cite key="CR91" label="91." text="91."}}
- {{cite key="CR110" doi="10.3389/fbioe.2016.00055" pmid="27458581" label="110." text="110."}}
- {{cite key="CR111" doi="10.3390/cancers13215300" pmid="34771463" label="111." text="111."}}
- {{cite key="CR112" doi="10.1021/acs.jpclett.0c00641" pmid="32243754" label="112." text="112."}}
- {{cite key="CR113" doi="10.1016/j.pbiomolbio.2019.06.004" pmid="31255702" label="113." text="113."}}
- {{cite key="CR116" doi="10.1038/ncomms13929" pmid="28112150" label="116." text="116."}}
- {{cite key="CR123" doi="10.1016/j.tree.2015.11.009" pmid="26705684" label="123." text="123."}}
- {{cite key="CR124" doi="10.1007/s11692-015-9358-z" pmid="27932852" label="124." text="124."}}
- {{cite key="CR125" doi="10.1007/s11692-011-9155-2" pmid="22923852" label="125." text="125."}}
- {{cite key="CR126" doi="10.3390/e25010131" pmid="36673272" label="126." text="126."}}
- {{cite key="CR127" doi="10.1098/rsfs.2022.0072" pmid="37065270" label="127." text="127."}}
- {{cite key="CR128" label="128." text="128."}}
- {{cite key="CR131" doi="10.4449/aib.v149i5.1388" pmid="23165867" label="131." text="131."}}
- {{cite key="CR134" doi="10.1038/s41586-022-04889-6" pmid="35831595" label="134." text="134."}}
- {{cite key="CR135" doi="10.1073/pnas.2111142118" pmid="34853169" label="135." text="135."}}
- {{cite key="CR136" doi="10.1073/pnas.2010542118" pmid="33547237" label="136." text="136."}}
- {{cite key="CR137" label="137." text="137."}}
- {{cite key="CR138" label="138." text="138."}}
- {{cite key="CR139" doi="10.1002/adma.201707028" pmid="30256463" label="139." text="139."}}
- {{cite key="CR140" doi="10.1038/s41586-021-03453-y" pmid="34135518" label="140." text="140."}}
- {{cite key="CR141" doi="10.1039/c9sm01806a" pmid="31976998" label="141." text="141."}}
- {{cite key="CR142" label="142." text="142."}}
- {{cite key="CR143" doi="10.1007/s12668-017-0425-z" pmid="29600158" label="143." text="143."}}
- {{cite key="CR144" doi="10.1098/rsfs.2018.0029" pmid="30443330" label="144." text="144."}}
- {{cite key="CR145" doi="10.1162/ARTL_a_00243" pmid="28985113" label="145." text="145."}}
