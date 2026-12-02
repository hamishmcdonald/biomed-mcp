---
title: "AI-driven automated discovery tools reveal diverse behavioral competencies of biological networks"
year: "2023"
doi: "10.31219/osf.io/s6thq"
source_format: "markdown"
source_path: "levin_archive\papers\2023EtcheverryAiDrivenAutomatedDiscoveryToolsRevealDiverseBehavioral.md"
quality: "ok"
quality_reasons: ""
license: "cc-by-4.0"
license_url: "https://creativecommons.org/licenses/by/4.0/"
license_source: "unpaywall"
redistribution: "public_ok"
oa_status: "gold"
---
# AI-driven automated discovery tools reveal diverse behavioral competencies of biological networks

#### Roles

Collection date 2025.

This article is distributed under the terms of the Creative Commons Attribution License , which permits unrestricted use and redistribution provided that the original author and source are credited.

## Abstract

Many applications in biomedicine and synthetic bioengineering rely on understanding, mapping, predicting, and controlling the complex behavior of chemical and genetic networks. The emerging field of diverse intelligence investigates the problem-solving capacities of unconventional agents. However, few quantitative tools exist for exploring the competencies of non-conventional systems. Here, we view gene regulatory networks (GRNs) as agents navigating a problem space and develop automated tools to map the robust goal states GRNs can reach despite perturbations. Our contributions include: (1) Adapting curiosity-driven exploration algorithms from AI to discover the range of reachable goal states of GRNs, and (2) Proposing empirical tests inspired by behaviorist approaches to assess their navigation competencies. Our data shows that models inferred from biological data can reach a wide spectrum of steady states, exhibiting various competencies in physiological network dynamics without requiring structural changes in network properties or connectivity. We also explore the applicability of these ‘behavioral catalogs’ for comparing evolved competencies across biological networks, for designing drug interventions in biomedical contexts and synthetic gene networks for bioengineering. These tools and the emphasis on behavior-shaping open new paths for efficiently exploring the complex behavior of biological networks. For the interactive version of this paper, please visit https://developmentalsystems.org/curious-exploration-of-grn-competencies .

Research organism: None

## Introduction

Developing methods to recognize, map, predict, and control the complex, context-sensitive behavior of chemical and genetic networks is an essential frontier of research in science and engineering. These systems, such as gene regulatory networks and protein pathways, are known to be instructive drivers of embryogenesis, cell behavior, and complex physiology {{cite key="Sanz_Ezquerro_et_al__2017" text="Sanz-Ezquerro et al., 2017"}} Padilla-Longoria Enrique {{cite key="Balleza_et_al__2008" text="Balleza et al., 2008"}} {{cite key="Huang_et_al__2005" text="Huang et al., 2005"}}. Understanding the control properties of these systems is critical not only for the study of evolutionary developmental biology {{cite key="Davidson_2010" text="Davidson, 2010"}} {{cite key="Peter_and_Davidson_2011" text="Peter and Davidson, 2011"}} Ten {{cite key="Tusscher_and_Hogeweg_2011" text="Tusscher and Hogeweg, 2011"}} {{cite key="Kim_and_Sayama_2018" text="Kim and Sayama, 2018"}} {{cite key="Srivastava_2021" text="Srivastava, 2021"}}, but also for comprehending and intervening in various disease states, including cancer {{cite key="Singh_et_al__2018" text="Singh et al., 2018"}} {{cite key="Qin_et_al__2019" text="Qin et al., 2019"}} {{cite key="Fazilaty_et_al__2019" text="Fazilaty et al., 2019"}}, and for the construction of novel synthetic biologicals in bioengineering contexts {{cite key="Davies_and_Levin_2022" text="Davies and Levin, 2022"}} {{cite key="Toda_et_al__2018" text="Toda et al., 2018"}} {{cite key="Toda_et_al__2020" text="Toda et al., 2020"}} {{cite key="Ho_and_Morsut_2021" text="Ho and Morsut, 2021"}} {{cite key="Santorelli_et_al__2019" text="Santorelli et al., 2019"}}.

Thus, much work has gone into mathematical modeling and computational inference of both protein pathways and gene regulatory network models de {{cite key="Jong_2002" text="Jong, 2002"}} {{cite key="Schlitt_and_Brazma_2007" text="Schlitt and Brazma, 2007"}} {{cite key="Fetrow_and_Babbitt_2018" text="Fetrow and Babbitt, 2018"}} Delgado and Gómez-{{cite key="Vela_2019" text="Vela, 2019"}}, which has resulted in the development of large collections of publicly-available models such as the Biomodels database {{cite key="Glont_2018" text="Glont, 2018"}} {{cite key="Malik_Sheriff_et_al__2020" text="Malik-Sheriff et al., 2020"}}. Yet, despite the wealth of available models, scientists still largely lack an effective understanding of the range of possible behaviors that these models can exhibit under different initial conditions and environmental stimuli, and are in search of systematic methods to reveal and optimize those behaviors via external interventions. The full extent of the computational and control properties of such networks are not yet well-understood; while dynamical systems theory has been extensively used to characterize their behavior {{cite key="Kauffman_1993" text="Kauffman, 1993"}} {{cite key="Kauffman_1995" text="Kauffman, 1995"}}, it is not known what other sets of tools might reveal and exploit interesting properties of this ubiquitous biological substrate. The field of diverse intelligence (also known as basal cognition) has suggested that strong functional symmetries between pathway networks and neural networks could imply the existence of learning and other kinds of behavior in this unconventional substrate {{cite key="Abramson_and_Levin_2021" text="Abramson and Levin, 2021"}} Baluška and {{cite key="Levin_2016" text="Levin, 2016"}} {{cite key="Dodig_Crnkovic_2022" text="Dodig-Crnkovic, 2022"}} {{cite key="Dodig_Crnkovic_2022" text="Dodig-Crnkovic, 2022"}} Timsit and Grégoire, 2021 {{cite key="Katz_et_al__2018" text="Katz et al., 2018"}}. Specifically, it has been hypothesized that gene regulatory networks (GRNs) and other molecular networks could be endowed with surprising navigation competencies allowing them to robustly reach diverse homeostatic or allostatic states despite a wide range of perturbations {{cite key="Csermely_et_al__2020" text="Csermely et al., 2020"}} Gyurkó et al., 2013 {{cite key="Fields_and_Levin_2022" text="Fields and Levin, 2022"}} {{cite key="Watson_et_al__2010" text="Watson et al., 2010"}}, and that exploiting these innate competencies could provide a promising roadmap for the design of interventions in regenerative medicine and bioengineering contexts {{cite key="Mathews_et_al__2023" text="Mathews et al., 2023"}} {{cite key="Lagasse_and_Levin_2023" text="Lagasse and Levin, 2023"}}.

However, significant challenges remain in practice for the exploration and behavior-shaping of these innate competencies, which presents a barrier to the use of these ideas in regenerative medicine and bioengineering. Because of the non-linearity and redundancy in pathway dynamics, passive exploration strategies such as random screening are likely to either fail in uncovering the full range of potential behaviors or require time and energy beyond the available resources. Here, we formalize and investigate a view of gene regulatory networks as agents navigating a problem space. We propose a framework and automated tools, leveraging (1) curiosity-driven goal-directed exploration algorithms coming from recent advances in machine learning and (2) a battery of empirical tests inspired by behaviorist approaches, for mapping the repertoire of robust goal states that GRNs can reach within this problem space despite various perturbations. A key novelty of this work is the use of AI-based exploration tools to map the space of possible behaviors in biological networks, which opens interesting avenues for efficient mapping of unfamiliar system behaviors, yielding transferable insights for diverse problem-solving once such a map is discovered.

The challenge of exploring and mapping spaces of complex and self-organized behaviors appears in many fields such as diverse intelligence in biological systems, minimal active matter, and robotics: many systems in these areas provide a rich space of evolved, engineered, and hybrid systems that offer many of the same fundamental problems of behavior and control regardless of specific composition or provenance {{cite key="Clawson_and_Levin_2023" text="Clawson and Levin, 2023"}}. These span many orders of spatio-temporal scale, from molecular assemblies to swarms of complex organisms Timsit and Grégoire, 2021 {{cite key="Krist_et_al__2021" text="Krist et al., 2021"}} Čejková et al., 2017 {{cite key="Hanczyc_et_al__2011" text="Hanczyc et al., 2011"}}. One set of approaches seeks to develop tools to identify the optimal level of control, ranging from physical rewiring to various methods from cybernetics and behavioral sciences, to reveal and exploit the native competencies and computational capacities of these systems {{cite key="Davies_and_Levin_2022" text="Davies and Levin, 2022"}}. Specifically, it is increasingly realized that the level of competency (and thus the appropriate level of control) often cannot be guessed by inspection of a system’s components, and that its position on a spectrum ranging from passive matter to complex metacognition must be determined empirically {{cite key="Rosenblueth_et_al__1943" text="Rosenblueth et al., 1943"}} {{cite key="Bongard_and_Levin_2021" text="Bongard and Levin, 2021"}} , {{cite key="Levin_2022" text="Levin, 2022"}}, {{cite key="Clawson_and_Levin_2023" text="Clawson and Levin, 2023"}}. This is critical not only for fundamental understanding of evolution of bodies and minds {{cite key="Lyon_2006" text="Lyon, 2006"}} {{cite key="Barandiaran_and_Moreno_2006" text="Barandiaran and Moreno, 2006"}} Müller and {{cite key="Lengeler_2000" text="Lengeler, 2000"}} Baluška and {{cite key="Levin_2016" text="Levin, 2016"}} {{cite key="McGivern_2020" text="McGivern, 2020"}} {{cite key="Levin_2023b" text="Levin, 2023b"}}, but also for the design of interventions in biomedicine and synthetic morphology contexts {{cite key="Pezzulo_and_Levin_2015" text="Pezzulo and Levin, 2015"}} {{cite key="Pezzulo_and_Levin_2016" text="Pezzulo and Levin, 2016"}}. Yet, a common property in many of these systems is that it is expensive in time and energy to conduct experiments: empirical exploration needs to be made under limited resources. Thus, methods for automating efficient exploration and discovery of a diversity of behaviors in these spaces may be widely useful. As explained below, we will here leverage methods from developmental artificial intelligence initially designed for the specific purpose of exploring a diversity of behaviors using a limited budget of experiments.

One especially fascinating set of systems concerns cellular molecular pathways, or GRNs. In the lab or clinic, these pathways are usually treated as simple machines, with intervention strategies focusing on rewiring their structure to achieve a desired outcome: adding or removing nodes (gene therapy), or changing connection weights (by targeting promoter sequences or protein structures) {{cite key="Wong_et_al__2008" text="Wong et al., 2008"}} {{cite key="Samuel_et_al__2018" text="Samuel et al., 2018"}} Krzysztoń et al., 2021 {{cite key="Baum_2007" text="Baum, 2007"}}. However, the emergent, generative nature of development and physiology ensures that it is often very hard to know which genes/proteins to modify, and how, in order to reach a complex desired system-level outcome {{cite key="Lobo_et_al__2014" text="Lobo et al., 2014"}}. Moreover, the responses of cells and tissues to drugs changes over time, making it even more difficult to infer specific interventions (e.g. drugs) that will induce a stable improvement in pathway state in vivo. Indeed, with the exception of antibiotics and surgery, most available treatment modalities do not solve the underlying problem – they seek to mitigate symptoms, which recur (or expand) once the drug is withdrawn. This is because current therapeutics function bottom-up, attempting to force specific molecular states, as it has been challenging to develop methods for shifting complex tissues and organs towards a stable health profile. Next-generation solutions, which would offer true healing (stable correction), require an understanding of the homeostatic and allostatic properties of networks with respect to how they traverse the space of transcriptional, physiological, and anatomical states. An understanding of the behavior policies of networks as they dynamically navigate these problem spaces is essential for predicting what stimuli can be used to re-set their setpoints and guide them to autonomously maintain a healthy state. In the language of behavioral neuroscience, this strategy corresponds to exploiting their native robustness, decision-making, and navigational competencies to induce predictable, long-lasting changes in functionality.

Significant challenges remain in revealing and controlling the range of behaviors that can self-organize in these cellular and molecular pathways. To characterize steady-state concentrations and responses to small perturbations, conventional methods rely on piecewise-linear approximation of the system behavior {{cite key="Stucki_1979" text="Stucki, 1979"}} {{cite key="Ingalls_2004" text="Ingalls, 2004"}} {{cite key="Ingalls_2008" text="Ingalls, 2008"}} Donzé et al., 2010 {{cite key="Dang_et_al__2011" text="Dang et al., 2011"}}, but struggle with higher-dimensional systems or wider parameter ranges which limits their applicability Donzé et al., 2011. Other works have proposed the porting of tools from network control theory to identify sets of control nodes allowing to drive the network behavior toward target steady states {{cite key="Rozum_and_Albert_2022" text="Rozum and Albert, 2022"}}. These methods typically exploit the network topology {{cite key="Rozum_and_Albert_2022" text="Rozum and Albert, 2022"}} {{cite key="Steinway_et_al__2015" text="Steinway et al., 2015"}} Zañudo and {{cite key="Albert_2015" text="Albert, 2015"}} Zañudo et al., 2017 {{cite key="Fontanals_et_al__2020" text="Fontanals et al., 2020"}} or regulatory structure {{cite key="Murrugarra_et_al__2016" text="Murrugarra et al., 2016"}} {{cite key="Choo_et_al__2018" text="Choo et al., 2018"}} {{cite key="Choo_et_al__2019" text="Choo et al., 2019"}} to identify control strategies based either on permanent knockout/activation of genes or on temporary perturbations, the latter being preferable in biomedical context.

However, these approaches often require prior knowledge of target attractor states or are limited to Boolean network models. Other works have explored the use of machine learning tools, such as evolutionary search {{cite key="Paladugu_et_al__2006" text="Paladugu et al., 2006"}} François, 2014 {{cite key="Noman_et_al__2015" text="Noman et al., 2015"}} and gradient-descent optimization {{cite key="Hiscock_2019" text="Hiscock, 2019"}} {{cite key="Shen_et_al__2021" text="Shen et al., 2021"}}, for controlling continuous ODE biomolecular networks with high-dimensional parameter spaces, mainly in the context of synthetic circuit engineering {{cite key="Camacho_et_al__2018" text="Camacho et al., 2018"}} {{cite key="Volk_et_al__2020" text="Volk et al., 2020"}}. While providing powerful optimization tools, these approaches tend to focus on rewiring network structure and connectivity. Moreover, the choice of a predefined fitness function and parameter range initialization is not only critical to the success of optimization François, 2014 but largely restricts the exploration of the behavior space {{cite key="Shen_et_al__2021" text="Shen et al., 2021"}}.

In contrast, an alternative line of research proposes exploring and leveraging the inherent molecular mechanisms of adaptivity and robustness in cellular pathways as a promising approach for drug interventions that do not rely on genomic editing or gene therapy {{cite key="Csermely_et_al__2020" text="Csermely et al., 2020"}} {{cite key="Kitano_2007a" text="Kitano, 2007a"}}. Recently, a broad, substrate-independent behavior science perspective suggests novel properties of GRNs and other biological networks {{cite key="Abramson_and_Levin_2021" text="Abramson and Levin, 2021"}} {{cite key="Manicka_and_Levin_2019" text="Manicka and Levin, 2019"}}. This perspective views GRNs as agents that convert activation levels of specific genes (inputs) to those of effector genes (outputs), with intermediate nodes in between, leading to strategies for controlling network behavior based on a specific history of inputs (experience) rather than through network rewiring. Notably, the concept of training a chemical pathway using pulsed input stimuli (node activation or suppression drugs) has been formalized, and several networks have been analyzed to establish a taxonomy of memory types found in biological GRNs and pathways {{cite key="Biswas_et_al__2021" text="Biswas et al., 2021"}} {{cite key="Biswas_et_al__2023" text="Biswas et al., 2023"}}.

Here, building upon recent research {{cite key="Fields_and_Levin_2022" text="Fields and Levin, 2022"}} {{cite key="Biswas_et_al__2021" text="Biswas et al., 2021"}} {{cite key="Biswas_et_al__2023" text="Biswas et al., 2023"}}, we take the next step and investigate a view of gene regulatory networks as agents navigating a problem space toward target goal states with varying degrees of competency ( Figure 1a ). We seek to implement a definition of goal that abstracts it from conventional associations with human or other advanced brains and facilitates the use of tools from cybernetics, behavior science, and control theory to understand broader aspects of biological regulation. Here, we use the term ‘goal’ state to refer to a system’s steady state, which it expends effort to reach despite interventions or barriers - a definition appropriate to the study of basal (or minimal) proto-cognitive regulatory systems. Our definition of goal does not imply ‘purpose’ (high-level goals where an agent has the meta-cognition to think about having goals and what they might be), and we do not attribute high-level competencies (such as re-setting one’s own goals) to GRNs.

( a ) MOTIVATION: We often focus on studying the navigation and behavior of organisms in conventional three-dimensional environments, neglecting the intelligence underlying competencies at sub-organismal scales {{cite key="Fields_and_Levin_2022" text="Fields and Levin, 2022"}}. To better understand navigation competencies in unconventional organisms solving problems in unconventional spaces (e.g., embryos in morphological space), it is essential to construct comprehensive ‘behavioral catalogs’ for these novel entities, which in turn requires sophisticated exploration methods to discover the extent of possible behaviors. Images are taken and adapted with permissions from Figure 2C in Levin, 2022 , Figure 6A in Levin, 2023a (image made by Alexis Pietak), graphical abstract of Murugan et al., 2021 , Figure 3D of Kriegman et al., 2020 (image made by Douglas Blackiston) and Figure 4A of Bongard and Levin, 2023 . ( b ) EXPERIMENTAL DESIGNS: We formalize gene regulatory network (GRN) behavior as a navigation task and propose to investigate it by defining abstract and observer-dependent ‘problem spaces’ that we use to organize the observed biological behaviors and their exploration in practice. ( c ) AUTOMATED EXPERIMENTATION: Pseudo-code of the curiosity-driven goal exploration process we use to automate the discovery of behavioral abilities that the GRN can exhibit in behavior space. ( d ) EMPIRICAL TESTS: We use a battery of empirical tests to identify the robust goal states of the systems, i.e., the one that can be attained under a wide variety of perturbation (including noise in gene expression, and pushes or walls during traversal of transcription space). ( e ) PERSPECTIVES: We explore several potential reuses of the discovered ‘behavioral catalog’ and proposed framework across evolutionary biology, biomedicine, and bioengineering contexts.

© 2021, John Wiley and Sons

Part of Panel A is reproduced from Murugan et al., 2021 with permission from John Wiley and Sons. It is not covered by the CC-BY 4.0 licence and further reproduction of this panel would need permission from the copyright holder.

Our particular focus lies in investigating two types of navigation competencies: versatility , which refers to the capacity to reach diverse goal states under different interventions, and robustness , which refers to the ability to reach a goal state despite various perturbations. The primary scientific question we aim to address is: What is the repertoire of robust goal states that a GRN can actively reach through minimal and non-genetic interventions within a navigation task context, and can we develop systematic methods and automated tools to aid scientists in discovering this repertoire?

To address this question in practice, our experimental framework revolves around the definition of ‘problem spaces,’ which we use as tractable components of the GRN’s overall state space ( Figure 1b ), and on a set of methodological contributions which we organize around three sub-questions:

- Automated discovery of diverse behavioral abilities with autotelic curiosity search ( Figure 1c ): What is the range of possible goal states that GRNs can exhibit and how can we devise efficient exploration strategies to automatically identify these goal states? Defining goal states as attractor states of the underlying gene regulatory network, we show that traditional screening methods can be very inefficient in discovering the range of possible goal states. To address this, we propose to use intrinsically-motivated goal exploration processes (IMGEP) {{cite key="Baranes_and_Oudeyer_2013" text="Baranes and Oudeyer, 2013"}} {{cite key="Forestier_et_al__2022" text="Forestier et al., 2022"}}, a recent family of diversity-driven machine learning approaches also known as autotelic curiosity search which was recently shown to form a useful discovery assistant for revealing the behavioral diversity of unfamiliar systems such as chemical oil-droplet systems {{cite key="Grizou_et_al__2020" text="Grizou et al., 2020"}}, physical non-equilibrium systems {{cite key="Falk_et_al__2024" text="Falk et al., 2024"}} and models of continuous cellular automata {{cite key="Reinke_et_al__2020" text="Reinke et al., 2020"}} {{cite key="Etcheverry_et_al__2020" text="Etcheverry et al., 2020"}} {{cite key="Hamon_et_al__2024" text="Hamon et al., 2024"}}.

Automated discovery of diverse behavioral abilities with autotelic curiosity search ( Figure 1c ): What is the range of possible goal states that GRNs can exhibit and how can we devise efficient exploration strategies to automatically identify these goal states? Defining goal states as attractor states of the underlying gene regulatory network, we show that traditional screening methods can be very inefficient in discovering the range of possible goal states. To address this, we propose to use intrinsically-motivated goal exploration processes (IMGEP) {{cite key="Baranes_and_Oudeyer_2013" text="Baranes and Oudeyer, 2013"}} {{cite key="Forestier_et_al__2022" text="Forestier et al., 2022"}}, a recent family of diversity-driven machine learning approaches also known as autotelic curiosity search which was recently shown to form a useful discovery assistant for revealing the behavioral diversity of unfamiliar systems such as chemical oil-droplet systems {{cite key="Grizou_et_al__2020" text="Grizou et al., 2020"}}, physical non-equilibrium systems {{cite key="Falk_et_al__2024" text="Falk et al., 2024"}} and models of continuous cellular automata {{cite key="Reinke_et_al__2020" text="Reinke et al., 2020"}} {{cite key="Etcheverry_et_al__2020" text="Etcheverry et al., 2020"}} {{cite key="Hamon_et_al__2024" text="Hamon et al., 2024"}}.

- Evaluation of the navigation competencies ( Figure 1d ): How competent is the GRN, in terms of robustness to perturbations, in attaining the diverse previously-identified goal states? Prior studies have offered definitions of robustness in biological networks, characterized as the degree of variation in functionality {{cite key="Kitano_2007b" text="Kitano, 2007b"}} or phenotypic trait Félix and {{cite key="Barkoulas_2015" text="Barkoulas, 2015"}} under specific environmental or genetic changes. However, these studies often consider a predefined functionality and random perturbations in network parameters {{cite key="Ingolia_2004" text="Ingolia, 2004"}} {{cite key="Ma_et_al__2006" text="Ma et al., 2006"}} {{cite key="Noman_et_al__2015" text="Noman et al., 2015"}} or specific gene knockouts {{cite key="Deutscher_et_al__2006" text="Deutscher et al., 2006"}}. Environmental perturbations on the other hand are often limited to random variations in initial conditions within a predefined range Donzé et al., 2011 von {{cite key="Dassow_et_al__2000" text="Dassow et al., 2000"}}. Here, inspired by behaviorist approaches, we test hypotheses about non-genetic resistance with respect to various navigation competencies that living agents often exhibit, and that do not require structural changes of network properties or connectivity. Those tests assess the system’s ability to maintain robustness despite various perturbations encountered during traversal, including developmental noise in gene expression levels, sudden ‘pushes’ within transcriptional space, and the presence of energy barriers or ‘walls’ acting as force fields in the environment.

Evaluation of the navigation competencies ( Figure 1d ): How competent is the GRN, in terms of robustness to perturbations, in attaining the diverse previously-identified goal states? Prior studies have offered definitions of robustness in biological networks, characterized as the degree of variation in functionality {{cite key="Kitano_2007b" text="Kitano, 2007b"}} or phenotypic trait Félix and {{cite key="Barkoulas_2015" text="Barkoulas, 2015"}} under specific environmental or genetic changes. However, these studies often consider a predefined functionality and random perturbations in network parameters {{cite key="Ingolia_2004" text="Ingolia, 2004"}} {{cite key="Ma_et_al__2006" text="Ma et al., 2006"}} {{cite key="Noman_et_al__2015" text="Noman et al., 2015"}} or specific gene knockouts {{cite key="Deutscher_et_al__2006" text="Deutscher et al., 2006"}}. Environmental perturbations on the other hand are often limited to random variations in initial conditions within a predefined range Donzé et al., 2011 von {{cite key="Dassow_et_al__2000" text="Dassow et al., 2000"}}. Here, inspired by behaviorist approaches, we test hypotheses about non-genetic resistance with respect to various navigation competencies that living agents often exhibit, and that do not require structural changes of network properties or connectivity. Those tests assess the system’s ability to maintain robustness despite various perturbations encountered during traversal, including developmental noise in gene expression levels, sudden ‘pushes’ within transcriptional space, and the presence of energy barriers or ‘walls’ acting as force fields in the environment.

- Potential reuses of the discovered ‘behavioral catalog’ and framework ( Figure 1e ): Can the constructed behavioral catalogs be useful for fundamental research and practical therapeutic applications, and can the framework be easily applied to other systems and problem spaces? We propose that the discovered competencies may provide valuable insights for understanding evolvability and developmental robustness, and provide a fertile source for the design of interventions in biomedicine and synthetic morphology contexts. We also suggest that the framework and automated tools, which are observer-focused and substrate-independent, could be transposed to other systems and problem spaces.

Potential reuses of the discovered ‘behavioral catalog’ and framework ( Figure 1e ): Can the constructed behavioral catalogs be useful for fundamental research and practical therapeutic applications, and can the framework be easily applied to other systems and problem spaces? We propose that the discovered competencies may provide valuable insights for understanding evolvability and developmental robustness, and provide a fertile source for the design of interventions in biomedicine and synthetic morphology contexts. We also suggest that the framework and automated tools, which are observer-focused and substrate-independent, could be transposed to other systems and problem spaces.

The overall framework is summarized in Figure 1 . Applying it on a database of 30 continuous (ODE) models from the Biomodels website, consisting of a total of 432 systems defined as GRN model-behavior space tuples, revealed several interesting insights. First, results suggested that most of the surveyed systems are capable of reaching a surprisingly wide spectrum of steady states depending on their initial state. Interestingly, random screening strategies were not able to reveal this diversity of reachable states (or at least not in a sample efficient way), confirming the need for more advanced exploration strategies like curiosity search. Second, among the discovered steady states, we were able to identify several robust goal states i.e., ones that the system consistently reaches despite various perturbations during traversal of transcriptional space. Altogether, these findings seem to suggest that cell phenotype and functionality could be the result of a multi-step program {{cite key="Steinway_et_al__2015" text="Steinway et al., 2015"}} that could be flexibly and robustly reprogrammed by appropriate stimuli {{cite key="Levin_2022" text="Levin, 2022"}}. Finally, we demonstrate possible reuses of this ‘behavioral catalog’ for comparing the network’s competencies across different classes of organisms, as well as for the design of non-genetic drug interventions. We also demonstrate an alternative reuse of the framework to reveal new kinds of reachable ‘goals’ in synthetic gene networks, suggesting alternative strategies for the design of gene networks in a bioengineering context.

An interactive executable version of the paper, as well as step-by-step tutorials and notebooks, can be found online at https://developmentalsystems.org/curious-exploration-of-grn-competencies . The full codebase of the proposed automated experimentation pipeline is written end-to-end in JAX, a high-performance numerical computing library that we leverage for parallel experimentation and computational speedups of the ODE models time-course simulations.

## Results

The GRNs analyzed in this study are biological pathway networks taken from the BioModels repository {{cite key="Glont_2018" text="Glont, 2018"}} {{cite key="Malik_Sheriff_et_al__2020" text="Malik-Sheriff et al., 2020"}}. The term ‘GRN’ is used broadly to include protein interaction, gene regulatory, and metabolic networks. In these mathematical models, the dynamic interactions between nodes of the network (molecular species) are modeled with a system of ordinary differential equations, enabling to quantitatively simulate time-course behavior (model rollouts) and observe the dynamics of node activities over time ( Figure 2a ). Here, following a terminology which aims to integrate concepts from dynamical complex systems with concepts from behavioral sciences, we propose to conceptualize GRN behavior as a navigation task ( Table 1 ). Model rollouts are viewed as ‘trajectories’ in transcriptional space where network steady states are ‘goal states’ (endpoints) that the ‘agent’ (GRN) can reach with varying levels of competencies. As for living agents, these competencies may range from unstable locomotion patterns to more advanced forms of goal-directed behavior like path following, obstacle avoidance, or even forms of spatial memory and foresight. In this paper, we are particularly interested in investigating two forms of navigation competencies that we refer to as versatility , the capacity to reach diverse goal states under various interventions, and robustness , the capacity to reach a goal state despite various perturbations. Note that versatility and robustness are studied with respect to different sources of incoming environmental variation, respectively interventions and perturbations.

#### Figure 2. Illustration of the experimental setup and chosen problem spaces on an example gene regulatory network (GRN) model which has 10 nodes and models the influence of RKIP on the ERK Signaling Pathway {{cite key="Lehman_and_Stanley_2011" text="Lehman and Stanley, 2011"}}.

( a ) Time-course evolution of the different nodes y1, …, y10 (one color per node) when starting from the default initial conditions as provided in {{cite key="Lehman_and_Stanley_2011" text="Lehman and Stanley, 2011"}}. The observation captures the states taken through time o=[y(t=0), …, y(t=T)] where y=[y1, …, y10]. ( b ) Corresponding trajectory in transcriptional space (phase space), for two target nodes (ERK, RKIPP_RP), from t=0 (A, in red) to T=1000 s (B, in cyan). We can see that the trajectory converges to endpoint B in less than 100 s, and then stay there. The behavior (or reached goal state) is the endpoint B = y E R K T , y R K I P R P T , where T is chosen big enough to ensure convergence. ( c ) The intervention is setting the initial state of the system trajectory (for all nodes): i = [y1(t=0), …, y10(t=0)]. ( d-e ) Example of perturbations used in this paper. ( d ) Noise perturbation, here applied to all 10 nodes every 5 s until t=80 s. ( e ) Push perturbation, here applied to the two target nodes (ERK, RKIPP_RP) at t=3 s. ( f ) Wall perturbation, also applied to the two target nodes (ERK, RKIPP_RP), here at 10% and 90% of the total distance traveled. Figure supplement shows examples of other possible ‘drug’ or ‘genome’ interventions that can be implemented in the accompanying software, as well as the possibility to perform interventions (or perturbations) in parallel using batched computations.

##### Figure 2—figure supplement 1. Examples of interventions that can be implemented within the accompanying AutodiscJax software.

#### Table 1. Glossary of terms used in this paper, with the proposed isomorphism which investigates concepts from dynamical complex systems and behavioral sciences under a common navigation task perspective.

To investigate these competencies in practice, our experimental framework is based on the definition of ‘problem spaces,’ which include the observation space (O), behavior space (Z), intervention space (I), and perturbation space (U) as defined in Table 2 . To be consistent with our navigation task terminology introduced in Table 1 , we refer to a behavior z as the reached ‘goal state’ of a GRN trajectory. However these ‘goals’ may lie on a continuum between complete robustness and high sensitivity, and our primary interest lies in identifying robust goals of the system. Whereas several choices could be made for the intervention space I and perturbation space U, we intentionally consider minimal and non-genetic interventions to investigate the ‘native’ goal states of the GRN, and environmental obstacles to investigate for navigation competencies classically observed in other living agents. Examples of simulations, interventions, and perturbations are illustrated in Figure 2 .

#### Table 2. Problem spaces used in this study.

Then, a typical analysis using our framework relies on a 2-step procedure, detailed in the subsequent sections. First, to assess the versatility of the GRN, we define an exploration strategy which organizes the sequence of interventions i 1 , … , i N used to drive the system toward a maximally diverse set of reachable endpoints { z k ∈ Z } k = 1 . . N , while being given a limited budget of experiments N. Second, to assess the robustness of the discovered goal states { z k ∈ Z } , we conduct a battery of empirical tests to characterize their degree of sensitivity to novel perturbations, with a fixed experimental budget of P perturbations per selected behavior z. At the end of this two-step procedure, we obtain the ‘behavioral catalog’ (H) of the studied GRN, which includes the history of experiments H = { i k , o k , z k , { u p , o p , z p , p = 1 . . . P } , k = 1 … N } .

Following this framework, the behavioral catalog is constructed for a database of 30 biological networks consisting of a total of 432 systems, where a system is defined as a (GRN model, intervention space (I), behavior space (Z)) tuple, as described in Materials and Methods and Supplementary file 1 . These catalogs provide valuable empirical observations and insights into the navigation competencies of the studied GRNs, particularly in their ability to consistently achieve diverse goal states under various tested perturbations. Statistical analyses of the results are presented in Figure 3 ; Figure 5; Figure 7, and specific results for the RKIP-ERK signaling pathway {{cite key="Kwang_Hyun_et_al__2003" text="Kwang-Hyun et al., 2003"}} are shown in Figure 2 ; Figure 4 , Figures 6, 8.

#### Figure 3. Curiosity search uncovers a wide spectrum of reachable states in behavior space Z.

( a ) Diversity of endpoints discovered by random search (pink) and curiosity search (blue) for the 432 systems. Diversity is measured as the volume of the union of the set of hyperballs of radius ϵ that have for centers the discovered endpoints { z ∈ Z } as depicted by the shaded area in ( b–c ) with ϵ = 0.05 . (a-left) Mean and standard deviation curves of the diversity of behaviors discovered throughout exploration (with random search having twice more experiments n=900). Dots indicates significance (p<0.05) when testing curiosity search ( n ) against random search ( n ) in brown, and against random search (n=900) in black, with a Welch’s t-test. Standard deviation is divided by 4 for visibility. (a-right) Detail of the diversity obtained in the left plot for all 432 systems at n=450 and n=900, where *** indicates significance (p<0.001). ( b–c ) Discovered endpoints at the end of exploration (n=450) by random search (pink) and curiosity search (blue) for 6 example systems of our database. ( b ) Examples of systems for which curiosity search is much more sample-efficient than random search in finding a diversity of reachable states in behavior space Z. ( c ) Examples of systems with low-redundancy mapping I ->Z such that random search in I is already quite efficient in covering behavior space Z, and curiosity search performs equivalently.

##### Figure 3—figure supplement 1. Sanity Check.

#### Figure 4. Illustration of the non linearity and redundancy of the I->Z mapping, and of the interest of using goal-directed exploration strategies.

Plot shows the reachable points discovered by curiosity search ( a ) and by random search ( b ) in the behavior space Z and their corresponding starting points in the intervention space I, for the RKIP-ERK signaling pathway system {{cite key="Kwang_Hyun_et_al__2003" text="Kwang-Hyun et al., 2003"}}. The intervention space is 10-dimensional, and here we show the TSNE reduction in 2D. We apply HDBSCAN clustering {{cite key="McInnes_et_al__2017" text="McInnes et al., 2017"}} on the points discovered in Z, which produced four clusters for curiosity search (displayed in gray, green, purple, and orange; non-assigned points are displayed in light blue) and two clusters for random search (displayed in light and dark orange). We then visualize where those regions in behavior space are mapped back in the intervention space, by applying the same coloring. ( a ) Looking at the curiosity search discoveries, we can see the non-linearity of the I->Z mapping, where small regions of intervention space can map to large regions of the behavior space (like the orange area) and reversely (gray area). We can also see the redundancy of the behavior space which is clearly concentrated in the left border of the space (ERK close to zero) which can seemingly be reached from very large portions of the intervention space (gray area). ( b ) Looking at random search discoveries, we can understand that it is very inefficient as it spends most of its exploration budget in the region of intervention space that converges to the left border in Z, and fails to explore the orange, purple, and green regions discovered by curiosity search which seemingly lead to the more novelty in Z.

### Curiosity search uncovers a diversity of reachable goal states

One advantage of modeling GRN behavior within a tractable behavior space Z is that we can then deploy strategies to efficiently discover and map that space. Notably, recent diversity-driven machine learning techniques such as Novelty Search {{cite key="Lehman_and_Stanley_2008" text="Lehman and Stanley, 2008"}} {{cite key="Lehman_and_Stanley_2011" text="Lehman and Stanley, 2011"}}, Quality Diversity {{cite key="Cully_et_al__2015" text="Cully et al., 2015"}} {{cite key="Pugh_et_al__2016" text="Pugh et al., 2016"}} and Intrinsically-Motivated Goal Exploration Processes (IMGEP) {{cite key="Baranes_and_Oudeyer_2013" text="Baranes and Oudeyer, 2013"}} {{cite key="Forestier_et_al__2022" text="Forestier et al., 2022"}} are explicitly designed to efficiently explore a so-called ‘behavior space’ or ‘goal space’ which is basically a (predefined or learned) model of the overall state space. In particular IMGEPs, which were originally developed for the learning of inverse models of highly-redundant mapping in robotics context {{cite key="Baranes_and_Oudeyer_2013" text="Baranes and Oudeyer, 2013"}}, were recently shown to successfully assist discovery in complex self-organizing systems {{cite key="Grizou_et_al__2020" text="Grizou et al., 2020"}} {{cite key="Falk_et_al__2024" text="Falk et al., 2024"}} {{cite key="Reinke_et_al__2020" text="Reinke et al., 2020"}} {{cite key="Etcheverry_et_al__2020" text="Etcheverry et al., 2020"}}.

Here, we propose to use an IMGEP to control GRN initial states and maximize the diversity of discovered endpoints { z ∈ Z } within a limited budget of N experiments. The IMGEP operates in two phases: initially, N ∫ interventions are sampled randomly from I to populate history H , then remaining interventions are generated through a goal-directed process which relies on several key internal models. Those including a goal-embedding module R that encodes observations o into the IMGEP goal space Ƭ , a goal generator module G that samples goals from the goal space based on intrinsic motivation incentives (e.g. to promote novelty or learning progress), and a goal-conditioned optimization policy Π that generates candidate intervention parameters to achieve the current goal. Given those internal models, the goal-directed phase iterates through (1) sample a target goal g ∼ G H , (2) infer intervention parameters to achieve that goal i ∼ Π g , H , (3) conduct an experiment with the intervention i, observe the outcome o, and compute the reached goal z = R o , and (4) store the tuple i , o , z in history H . Here, we use the GRN behavior space Z as the IMGEP goal space Ƭ = Z . Hence ‘target goal’ refers to a goal sampled by IMGEP while ‘reached goal’ refers to an actual endpoint of the GRN trajectory, discovered by IMGEP while targeting a potentially different point in Z. Throughout exploration, the IMGEP dynamically refines its Z-traversal strategy based on the knowledge acquired by its discoveries. Here, we opt for a simple IMGEP variant such that the exploration process can be seen as performing novelty search in behavior space Z {{cite key="Doncieux_et_al__2019" text="Doncieux et al., 2019"}}. The pseudocode of our IMGEP pipeline is shown in Figure 1c and details about the internal models are provided in Materials and Methods. The final outcome is a ‘behavioral catalog’ of the GRN, containing the diverse goal states discovered by IMGEP: H = { i k , o k , z k , k = 1 … N } .

We deploy the IMGEP, also known as ‘curiosity search,’ on all 432 systems in the biological network database. Our evaluation focuses on two related competencies: the IMGEP agent’s ability to empirically reveal a diversity of reachable goal states in the (GRN, I, Z) system, referred to as ‘discovered diversity,’ and the GRN agent’s competency to naturally reach diverse goal states, referred to as ‘versatility.’ The true versatility of the GRN is unknown and can only be inferred through empirical exploration and proxy metrics.

For evaluating diversity, we measure the area covered in Z by the IMGEP discoveries using the threshold-coverage metric {{cite key="Benureau_2015" text="Benureau, 2015"}} and compare it with the area covered by the diversity of a naive random screening strategy (which uniformly samples interventions in I ). In Figure 3 , the diversity discovered by the two exploration variants is shown for the 432 G R N , I , Z systems, where random search is given a budget of experiments N which is twice bigger (n=900) as the one given to the curiosity-search algorithm (n=450). Interestingly we see that, on average, at n=290 the curiosity search already significantly outperforms the final diversity achieved by random search, while only utilizing one-third of its experimental budget (n=900). Whereas we are dealing with numerical systems and our codebase allow for efficient and parallel execution, each experiment still consists of T Δ T = 25000 model steps, where each step integrates the ODE system. Repeating that N times for each of the 432 systems starts to be very costly, which is why having efficient exploration strategies is very valuable (and would be even more valuable when scaling the framework to larger databases). Even more critical, as illustrated in Figure 3b , it seems that, for some systems, random search is not able to discover the ‘latent’ regions revealed by the IMGEP in Z, or it would need an extremely large budget of experiments. On the other hand, as illustrated in Figure 3c , there are some systems for which random search is already quite efficient in revealing diverse behaviors in Z, and for which IMGEP performs equivalently.

In fact, the goal-directed strategy of the IMGEP is particularly beneficial for G R N , I , Z systems with high nonlinearity or redundancy in their I → Z mapping, as seen in Figure 4 and studied in robotics contexts {{cite key="Benureau_2015" text="Benureau, 2015"}}. Redundancy implies that many interventions in I lead to similar effects in Z , as illustrated in Figure 2 where various interventions and perturbations converge to the same endpoint. In these systems, random search will preferentially discover points in areas of high redundancy in Z whereas the IMGEP, whose exploration is directed uniformly in goal space, should cover different levels of redundancy equally. In general, when dealing with large intervention spaces and limited experimental budgets, curiosity search can be particularly useful for efficiently navigating Z-space.

Finally, as the IMGEP efficiently drives the GRN into diverse goal states with minimal interventions, we propose that the diversity achieved by the IMGEP can serve as a good proxy metric of the GRN versatility. Notably, analysis of example systems in Figure 3 reveals that many GRNs can reach a broad spectrum of steady states. Whereas our database is limited to certain systems (see Materials and methods) and might not be representative of all biological pathways, this observation underlines the existence of various phenotypes that can be realized. It also highlights the critical importance of identifying salient interventions that can effectively control cellular states within this spectrum of possibilities, notably as many cancer types are due to epigenetically non-identical cells {{cite key="Bell_and_Gilan_2020" text="Bell and Gilan, 2020"}}.

We are then interested in characterizing the degree of robustness of the previously-discovered ‘goal states’ in order to identify the ones that can consistently be reached by the GRN despite encountering various perturbations. Whereas many studies have proposed rigorous analysis of the ‘robustness’ of biological networks {{cite key="Kitano_2007b" text="Kitano, 2007b"}} Félix and {{cite key="Barkoulas_2015" text="Barkoulas, 2015"}}, the generated perturbations often target variations in the regulatory rules (i.e. variations at the hardware level) and variations are often sampled independently (and prior) to observations of the GRN dynamical behaviors von {{cite key="Dassow_et_al__2000" text="Dassow et al., 2000"}} {{cite key="Ingolia_2004" text="Ingolia, 2004"}} {{cite key="Ma_et_al__2006" text="Ma et al., 2006"}} {{cite key="Noman_et_al__2015" text="Noman et al., 2015"}} {{cite key="Rizk_et_al__2009" text="Rizk et al., 2009"}} Donzé et al., 2011. Here instead, we propose to conduct a battery of empirical tests that draw inspiration from classical ‘displacement experiments’ {{cite key="Walcott_1996" text="Walcott, 1996"}} {{cite key="Luschi_et_al__2001" text="Luschi et al., 2001"}} and ‘barrier experiments’ {{cite key="Bisch_Knaden_and_Wehner_2001" text="Bisch-Knaden and Wehner, 2001"}} commonly used in behavioral sciences to assess the navigation competencies of various animals. As illustrated in Figure 2 , we consider environmental perturbations that perturb the GRN trajectory with (1) various degree of noise in the gene expression levels, (2) sudden ‘pushes’ during the GRN traversal of transcriptional space, and (3) energy barriers or ‘walls’ acting as new force fields that constrain the GRN traversal. Importantly, those perturbations are conditioned on the observed behavior of the GRN. The magnitude of the noise and of the pushes is scaled proportionally to the extent of the observed trajectories, and the walls are generated in locations of the space that the GRN would ‘naturally’ visit without the induced perturbation. While intuitive from a behaviorist point of view, where one would adapt experimentation when testing animals in different contexts (e.g. to study homing behavior of an ant and of a sea turtle, or of an ant in food deprivation and in reproduction phase) {{cite key="Abramson_1994" text="Abramson, 1994"}}, robustness studies in systems biology often neglect those aspects. We propose that a behaviorist lens on robustness can help in understanding forms of non-genetic resistance in transcriptional space, which is crucial for the development of therapeutic strategies {{cite key="Bell_and_Gilan_2020" text="Bell and Gilan, 2020"}}.

To assess the degree of robustness of the discovered goal states, our evaluation procedure is the following. For each (GRN, I, Z) system of the database, we retrieve a representative set of trajectories previously discovered using the curiosity-search algorithm and subject these trajectories to P = s × r perturbations conditioned on the GRN goal-reaching trajectory i → z prior perturbation. Here, s represents the different perturbation distributions which correspond to various ‘tests’ and ‘levels of difficulty’ (e.g. noise magnitude and frequency, number of walls, etc.) and r is the number of (stochastic) perturbations sampled per family. The pseudocode is illustrated in Figure 1c and details about the different family of perturbations are provided in Materials and Methods. At the end of this process, the behavioral catalog is augmented with the perturbed trajectories H = { i k , o k , z k , { u p , o p , z p , p = 1 . . . P } , k = 1 … K } .

As the use of ‘spaces’ comes with the notion of similarity and distance, we can then easily evaluate the sensitivity of a goal state z with respect to a set of perturbation { u p , p = 1 . . . P } as the average distance in behavior space Z between the original trajectory endpoint z and the perturbed trajectories endpoints { z p } . Here our distance is simply the Euclidean distance, normalized by the extent of the trajectory prior perturbation in Z. We can then identify the so-called ‘robust goals’ of the systems as the ones that have the lower sensitivity to perturbations. These sensitivity analyses can be useful in two important ways. On the one hand, they allow us to quickly identify the ‘extreme’ examples of robustness, both at the system-level and at the goal-level, providing several insights into the degree of ‘competencies’ that some biological networks might exhibit in their relative space ( Figure 5 ). On the other hand, these analyses also allow us to map the heterogeneity of cellular responses and to better understand how non-genetic perturbations might modulate the landscape of reachable cell phenotypes ( Figure 6 ).

#### Figure 5. Identification of robust traversal strategies in transcriptional space.

( a ) Violin plots show, for each of the 432 systems (one point per system), the median sensitivity (over the K representative goal states) to the noise (green), push (gray), and wall (yellow) perturbation families. Violin plots on the right detail the median sensitivity for the 18 sub-families. ( b–g ) Each row provides examples of perturbed trajectories of either extremely-robust or extremely-sensitive example (gene regulatory network. GRN, Z) system (on average over the K goal states) for the three families of perturbations, as shown by annotations in ( a ). For instance, the first row ( b ) shows perturbed trajectories of the (model #10, nodes (3, 7)) system which has the highest sensitivity to noise whereas the last row ( g ) shows trajectories of the (model #272, nodes (2, 3)) system which has a nearly perfect robustness to walls. Each image contains an example trajectory for a given i , u , and one u per sub-family is shown per column. For instance, in the first row ( b ), the trajectories are perturbed with the different sub-families of noise σ n ∈ 0.001,0 . 005,0 . 1 , p n ∈ 10,5 , 1 which can be seen as various levels of difficulty. For each trajectory we annotate the starting position (A), endpoint prior perturbation (B), and endpoint after perturbation (B’), and show the original trajectory in black. The perturbed trajectory is shown in color scale (from red at t=0 to cyan at t=3000 s). ( b ) Except for few cases (trajectory #43), the system (model #10, nodes (3, 7)) system is not robust to noise as its trajectories are easily deviated from the original endpoint. ( c ) The (model #52, nodes (4, 7)) system however, except for rare cases (trajectory #35), consistently reaches its original target despite encountering various amounts of noise. Interestingly, trajectories #36 and #40 consistently follows a complex up->right-down->left path, despite the induced noise. ( d ) The (model #647, nodes (2, 10)) system, except for few cases (trajectory #0), is typically deviated from its original trajectory when being pushed away. Interestingly though, it seems to follow similar (parallel) trajectories. ( e ) The (model #284, nodes (4, 6)) system, is an example of an extremely robust system which, despite many push configurations (in magnitude and number), consistently returns to its original trajectory. Interestingly, the trajectories of this system are relatively complex with several loops and detours. ( f ) The (model #84, nodes (4, 6)) system is not very robust to walls, and typically deviates or blocked when it encounters a wall. ( g ) The (model #272, nodes (2, 3)) system is another example of an extremely robust system which, despite many wall configurations (in length and number), consistently returns to its original path. Once again interestingly, the trajectories of this system are relatively complex with several loops and detours.

##### Figure 5—figure supplement 1. Wall implementation.

#### Figure 6. Visualization of the system-level energy landscape.

Energy landscape visualization based on the trajectory-based landscape generation method {{cite key="Li_and_Wang_2013" text="Li and Wang, 2013"}}, and constructed from different sets of gene regulatory network (GRN) trajectories, respectively trajectories generated ( a ) by the random search exploration, ( b ) by the curiosity-driven exploration, and ( c ) by the robustness tests experiments.

Figure 5 shows the median sensitivity, over the representative goal states, for the 432 systems of our database and for the noise, push, and wall perturbations families (as well as for the s=18 sub-families which correspond to varying degrees of perturbations). Overall, even though we observe varying degrees of sensitivity between systems (and between magnitudes of perturbations, which is expected), one first and interesting observation is that the median sensitivity remains relatively low, suggesting that GRNs could not only exhibit versatility (with respect to the considered interventions) but also robustness (with respect to the considered perturbations). In fact, looking at the ‘extreme’ examples, we can identify quite impressive examples of complex and yet highly-robust space traversal strategies, with non-linear trajectories exhibiting many ‘detours’ and ‘loops’ but yet consistently reaching the same endpoint despite several pushes ( Figure 5e ) or walls ( Figure 5g ) on the way.

Figure 6 shows how the constructed catalog H can be used to generate the energy landscape of the studied system. In biology, landscape formalisms have been used to comprehend the underlying dynamics of several systems, such as cell cycles and cell differentiation {{cite key="Li_and_Wang_2014" text="Li and Wang, 2014"}} {{cite key="Li_and_Wang_2013" text="Li and Wang, 2013"}}. It is believed that such system-level visualizations could be particularly useful to apprehend non-genetic heterogeneity in the context of cancer treatment and stem cell differentiation ( Bell and Gilan, 2020 ; Venkatachalapathy et al., 2021 ). A recent landscape-generation method only proposes to approximate the pseudopotential energy through simulation trajectories obtained throughout exploration of the system ( Venkatachalapathy et al., 2021 ), making it a widely applicable method which we can directly apply here. However, the paper relied on Monte Carlo simulation to generate the trajectories. Due to the previously mentioned non-linearity and redundancy of the I->Z mapping, this can lead to poor estimation of the overall energy landscape ( Figure 6a ). Instead, when generating the landscape from the trajectories discovered by our curiosity search exploration, we are able to reveal a new and wide ‘valley’ of reachable states ( Figure 6b ). Interestingly, the landscape-generation method can also be used to better comprehend the effect of external cues on the gene regulatory network, by visualizing how much they deform the energy landscape for instance leading to new shaped valleys ( Figure 6c ). For the example system RKIP-ERK pathway ( Kwang-Hyun et al., 2003 ), results highlighted a specific region of behavior space (with low RKIP and high ERK activation levels) that seems to be particularly robust, i.e., consistently reached by the GRN from certain initial conditions, and that might be associated with tumor development ( Lee et al., 2006 ).

Our framework generated a catalog of stimuli, responses, and navigation tests for the different GRN models contained in our database. Creating and sharing such a ‘behavioral catalog’ with the scientific community is possibly one of the more exciting aspects of the work with new organisms. Furnished with such an empirically based data-set and detailed observations, one can (1) conduct statistical analysis across the population of studied organisms to inform fundamental research questions and (2) reuse the acquired knowledge to design specific behavior-shaping experiments in organisms of interest. As our framework focuses on observable behavior and is agnostic about the internal construction of the organism, another exciting perspective is to deploy it to different problem spaces and other classes of natural, chimeric, or synthetic organisms. This section illustrates preliminary experiments along those three types of reuse.

### To develop insights on the degree of sophistication of the different GRNs

The first use-case we explore is to conduct statistical analysis to categorize versatility and robustness in the surveyed networks on the basis of species in evolutionary strata. We consider seven categories, namely, plant, bacteria, slime mold, amphibian, rodent, Homo sapiens , or generic. Here, generic corresponds to the networks not associated with any species but related to generalized biological processes. Please note that the surveyed database is relatively small with respect to the wealth of available models and biological pathways, so we can hardly claim that these results represent the true distribution of competencies across these organism categories. Still, as shown in Figure 7 , results suggested interesting patterns.

#### Figure 7. Analysis and comparison of the degree of sophistication, in terms of versatility and robustness, between different classes of gene regulatory network (GRN).

We categorize the GRNs by class of organism they belong to: plant, bacteria, slime mold, amphibian, rodent, Homo sapiens , or generic. ‘n/a’ refers to network models for which this information is not available. ( a ) Violin plots show the versatility of the 432 systems (one point per system) for each class. Versatility of one system is measured as the area covered by all the goal states discovered by curiosity search (equivalent to what we call diversity in Figure 3 ). ( b ) Trade-off (aka Pareto) mean and standard deviation curves that represent the trade-off among versatility and wall robustness performances as taken by the different classes of GRNs (standard deviation is divided by 4 for visibility). For each system, versatility (y-value) is measured as the area covered by the set of robustly achieved goal states, where the criterion of goal-achievement is a binary which tests whether the goal-reaching sensitivity (on average overall wall perturbations) is below a certain threshold (x-values). Violin plots in ( a ) are ordered in ascending order according to the class mean y-value at x=0.4 in ( b ).

First, on average, generic and Homo sapiens GRNs exhibit higher versatility (mean 0.228 and 0.238) compared to rodent and amphibian GRNs (mean 0.163 and 0.169), which in turn show higher versatility than bacteria and plant GRNs (mean 0.136 and 0.117). These findings are particularly intriguing in the context of the recently-formulated hypothesis of multi-scale competency architecture ( Levin, 2022 ): could the observed variation in versatility among different classes of GRNs contribute to the degree of versatility observed at higher-level scales? Collecting such experimental data for broader classes of organisms and GRNs will be crucial to understand how competencies at the molecular scale can impact the overall functionality and adaptability of organisms at higher scales, and to understand how evolution might have exploited this modular architecture for shaping the observed adaptivity and reprogrammability of biological systems.

Second, when comparing with the versatility of random networks (in black), generated to follow the same distributions of network size and connectivity as biological networks (as proposed in Biswas et al., 2023 , see Materials and Methods), we observe that random network versatility is much lower (<0.026) than the versatility observed in biological networks. Once again, it is difficult to draw strong conclusions as the gene circuit model used for the random networks is relatively limited, whilst generic and studied across a range of biological contexts ( Reinitz and Sharp, 1995 ; Jaeger et al., 2004 ; Cotterell and Sharpe, 2010 ; Molinelli et al., 2013 ), and it will be interesting to scale the comparison to a broader and more complex range of ODE-based random models. Still, these findings hint that versatility prevalence might be a strong invariant of biological intelligence shaped by evolutionary processes.

Finally, we categorize the versatility-robustness tradeoff in the different categories of organisms. The idea is to compare the GRN competencies to robustly achieve diverse goal states, for different robustness thresholds. In Figure 7b , we plot the mean and standard deviation pareto curves for the different categories of organisms and observe that, in average, the pareto-optimal solutions are mostly achieved by generic cell GRNs, even though bacteria GRNs can robustly reach more goal states for exigent robustness criteria (high x-values). The slime mold GRN can reach highly diverse goal states but the tradeoff quickly drops with wall perturbations, and there is only one system in our database belonging to this category so results might be not representative. Once again, those results are very interesting as generic cells GRNs are a building block that has been extensively reused by evolution across several organisms and contexts, bacteria have evolved to be very resistant (e.g. to antibiotics), and slime molds are an unicellular organism well known for its diverse capabilities, especially navigational ones ( Vallverdú et al., 2018 ; Beekman and Latty, 2015 ; Saigusa et al., 2008 ; Nakagaki and Guy, 2008 ).

Understanding forms of non-genetic resistance and non-genetic heterogeneity is crucial across a wide range of cancer and treatment contexts ( Bell and Gilan, 2020 ). Here, we illustrate how the constructed behavioral catalog can provide a fertile source for the design of therapeutic strategies, notably in the context of network control, using again the example of the RKIP-ERK signaling pathway ( Kwang-Hyun et al., 2003 ). In Figure 4 , we saw that curiosity search revealed four clusters of reachable steady states for this system. From a clinical perspective, one might denote the green cluster as ‘healthy’ region of behavior space and the orange cluster as ‘disease’ region of the behavior space, as high levels of ERK and low-levels of RKIP are often linked to tumor development ( Lee et al., 2006 ). In Figure 8a , we plot those two clusters as well as the 10 more robust goal-reaching behaviors from the behavioral catalog of this system, i.e., the goal states with the lower average sensitivity to the induced perturbations. We see that 6 out of the 10 more robust trajectories end up in the ‘disease’ region, suggesting that certain configurations of initial state are very likely to reach that region despite chemical blockers (here pushes, walls, and noise), which was also visible on the system’s energy landscape in Figure 6c . Looking at the six trajectories, it seems that they all follow similar patterns where RKIP activation level increases past a certain threshold, and only then converge toward the disease region. This might already provide an interesting biomarker for prediction of tumor development, but what we are really interested here is to build upon that knowledge to develop stimuli-based interventions allowing to re-set the gene regulatory network (GRN) setpoints from the identified ‘disease’ steady states back to steady states within the identified ‘healthy’ region. To do so, we define a parameterized stimuli-based intervention and a performance function, and search for parameters that optimize this performance. For the intervention function, we use a piecewise constant function that determines which nodes to intervene on (here MEKPP), when to apply the intervention (here every 10 s for 100 s), and with what amplitude (which are the parameters that we are seeking to optimize). The choice of the intervention function, which is arbitrary in this example, would typically depend on the experimental constraints, e.g., which nodes can be targeted with drugs and at which precision. For the performance function, we define the centroid of the ‘healthy’ region as the target setpoint and compute performance of the stepwise intervention as the average distance of the novel setpoints (after intervention when starting from the 6 disease setpoints) to the target setpoint, and under a distribution of stochastic walls, pushes and noise perturbations. Hence a successful intervention should re-set the disease setpoints to healthy setpoints for all discovered disease states and robustly across the various tested perturbations. For optimization, we simply perform random search as this was sufficient here to discover one intervention (as shown in Figure 8b ) that successfully reset the setpoints (as shown in Figure 8c ) under various tested perturbations (as shown in Figure 8—figure supplement 1 ). Here random search was sufficient to find a successful intervention, but more advanced optimization strategies like evolutionary algorithms or stochastic gradient descent could be envisaged for harder problems. Overall, mapping the ‘latent’ behavioral abilities of GRNs in healthy physiology and disease states may have important implications for the identification of robust stimuli-based interventions that focus on behavior shaping instead of micromanaging all molecular states, and that can be exploited in therapeutic contexts.

#### Figure 8. Identification of stimuli-based stepwise intervention triggering robust re-set of disease states into healthy physiological states.

( a ) The 10 most robust identified goal states (average sensitivity <0.05) and the corresponding reaching trajectories are displayed for the example RKIP-ERK signaling pathway ( Kwang-Hyun et al., 2003 ). We can see that most of them converge toward attractors in the ‘disease’ region (orange). ( b ) Discovered stepwise stimuli intervention on MEKPP which we apply on states stuck in the ‘disease’ region for 100 s. ( c ) The discovered intervention successfully brings back all points from the ‘disease’ region closer to the target endpoint in the ‘healthy’ region, and this is under various tested perturbations (as shown in figure supplement). The optimization procedure that led to the discovery of this intervention is described in the main text.

##### Figure 8—figure supplement 1. Resulting trajectories after applying the discovered stimuli-based intervention, as shown in Figure 8b , to the example RKIP-ERK signaling pathway ( Kwang-Hyun et al., 2003 ) for the 6 ‘disease’ trajectories originally discovered in the behavioral catalog (shown in Figure 8a ).

The final type of reuse we explore is not a direct reuse of the constructed behavioral catalogs, but rather a reuse of the proposed automated tools to reveal different kinds of behaviors in a bioengineering context. A common problem in synthetic biology is to optimize the configuration and parameters of a gene model network to optimally perform a desired functionality, also known as gene circuit engineering ( Volk et al., 2020 ). Recent approaches rely on optimization-driven machine-learning strategies, such as evolutionary algorithms and stochastic gradient descent. However, choosing the right loss function and parameter initialization for these optimization methods is a well-known problem in machine learning. These issues can lead to optimization algorithms getting trapped in local minima within the complex landscape of possibilities. In response to these challenges, we propose to investigate whether the curiosity-driven exploration strategy can be employed as an alternative (diversity-driven) strategy. Whereas traditionally-employed for exploratory purposes, these exploration strategies were also shown to facilitate the resolution of external, pre-defined tasks characterized by sparse or deceptive rewards ( Colas et al., 2018 ), by effectively exploring solution space.

Here, we consider the target application of oscillator circuit engineering followed in Hiscock, 2019 , where parameters of a gene circuit model are optimized to produce oscillation patterns with target amplitude A , frequency w and offset b . This time, the intervention space includes both genetic interventions (setting kinematic parameters of regulatory rules) and environmental interventions (setting the initial state y 0 ). We then compare several exploration strategies: a random search, two optimization-driven strategies, one using gradient descent as proposed in Hiscock, 2019 and one using an evolutionary algorithm, and finally a diversity-driven strategy using the proposed curiosity search. All algorithms are given the same experimental budget N = 5000 . For curiosity search, the behavior space Z is defined as the image space of the discrete Fourier transform of the observation. We then use the exact same IMGEP algorithm as before, but operating within the novel problem spaces I , Z . For gradient descent, we follow the procedure proposed in Hiscock, 2019 . We define a loss function which measures the mean square error between the observed node activation levels y and the target oscillation (represented as a cosine wave). We then randomly initialize the parameters i ∼ U I and use Adam optimizer for n=5000 optimization steps. For the evolutionary algorithm, we use the CMA-ES algorithm ( Hansen et al., 2003 ), with the negative of the loss as fitness function. In addition, we also use gradient descent for local refinement of the best discoveries made by the other exploration strategies (curiosity search and random search), this time with a limited budget of N = 100 optimization steps.

In Figure 9 , we show that curiosity search is again significantly more efficient than random search in revealing a diversity of possible oscillator behaviors. Out of 5000 trials, random search was able to find only 42 configurations leading to sustained oscillations whereas curiosity search was able to find 1167 (and gradient descent did not find any). Without focusing on the target objective, curiosity search is able to efficiently cover the analytic A , ω , b space ( Figure 9a-c ), thus discovering oscillators close to the target one ( Figure 9d ). Instead, when starting from a random initial condition, gradient descent is very likely to get trapped in a local minimum where it converges to the target offset b but fails to produce oscillations ( Figure 9h-f ). While CMA-ES explores more the solution space at the beginning of optimization than SGD does, it also ultimately converges into a similar local minima. However, whereas the global optimization strategies are unsuccessful in this example, they seem to be useful to locally refine close-enough solutions, as can be seen here when refining the best discoveries made by curiosity search and random search with gradient descent ( Figure 9i-j ). These results suggest that a diversity-driven exploration strategy, eventually combined with a more advanced local optimization strategy, can offer promising and cost-effective alternatives for the design of synthetic gene networks. More generally, as our framework only relies on empirical investigation for inferring the mapping between interventions and behaviors (treating them as abstract variables in observable problem spaces), we believe it offers an exciting perspective to be deployed across various problem spaces and classes of organisms.

#### Figure 9. Comparison of four alternative strategies for the design of oscillator circuits: curiosity search (blue), random search (pink), gradient descent (orange), and an evolutionary algorithm (green).

( a–c ) Given a budget of 5000 experiments, curiosity search is able to find 1167 oscillator circuits (ones showing sustained oscillations), whereas random search only finds 42 oscillators and optimization-driven search fail to discover them (only one discovered by CMA-ES and none for gradient descent when starting from a single random initialization). ( a ) 3D scatter plot of the 42 random search discoveries (pink) and 1167 curiosity search ones (blue) in the (amplitude, main frequency, offset) analytic behavior space. ( b ) Box plots projecting points from the 3D scatter plot into the respective (amplitude, main frequency, offset) axes. ( c ) Diversity is discovered throughout exploration, where diversity is measured with a binning-based space coverage metric (20 bins per dimension). ( d-e-f-g ) Best discoveries (for which is minimal) made by the four exploration strategies. ( h ) Evolution of the optimization loss L for the four algorithm variants. ( i ) Evolution of the local training loss when finetuning of the best Intrinsically-Motivated Goal Exploration Processes (IMGEP) (blue) and RS (pink) discoveries with gradient descent, with the finetuned results displayed in ( j–k ).

## Discussion

This paper presents a novel framework aimed at uncovering the navigation competencies of GRNs. The framework conceptualizes GRNs as agents actively navigating the transcriptional space and provides a set of tools, leveraging computational models of curiosity-driven learning and exploration, with a battery of empirical tests inspired from behaviorist tradition, for automated experimentation and behavioral characterization. The proposed framework is novel in two central ways. First, it introduces a novel AI-based toolbox to the field of biological network analysis. We show how this toolbox, leveraging the successful ingredients of recent intrinsically motivated learning algorithms - originally developed to enable robotic AI agents to explore and learn diverse skills in novel and unstructured environments ( Baranes and Oudeyer, 2013 ; Forestier et al., 2022 ) - can be transposed to assist efficient discovery of behavioral abilities within biological pathway models like GRNs. Second, rather than merely mapping the attractor states ( Kauffman, 1993 ; Kauffman, 1995 ; Dang et al., 2011 ) or analyzing their sensitivity to model parameter changes ( Ingalls, 2004 ; Ingalls, 2008 ) as extensively proposed in conventional GRN analysis methods, our framework investigates the dynamic adaptability of these networks' navigation competencies in response to various changing environmental conditions. With this approach, our aim is to uncover whether diverse competencies, analogous to the ones exhibited by living agents, can be found within physiological network dynamics. Notably, these competencies are discovered without necessitating structural alterations to network properties or connectivity. Importantly, our framework and its associated tools do not make any assumptions about the structure or origin of the biological network, making it in theory adaptable to the study of diverse unconventional intelligences across various domains.

By applying this framework to a curated database of GRN models, we discovered a diverse range of behavioral responses that GRN can exhibit under different initial conditions and characterized their robustness to various perturbations. Notably, our analysis revealed a number of interesting aspects of navigation of the state space which can be leveraged in several contexts. These automated tools form the first step towards cost-effective in silico simulation and interrogation platforms; as the ‘behavioral catalogs’ produced by this process can be a first stepping stone for better understanding the GRN functionalities as well as for designing drug-driven interventions in a biomedical or bioengineering context.

There are several limitations and avenues for future work on this study. First, these networks are studied as a model in isolation and it is possible that some of the ODE models (or solvers) provide spurious behaviors within certain parameter ranges which might not map to observable phenotypes in vitro. Interestingly, this limitation also suggests an interesting further direction to this work: using the automated discovery toolbox to assist model inference, allowing to efficiently identify the rare or unexpected behaviors of the ODE model and suggest whether further refinement is needed or not. Another interesting direction for future work, as our framework considers the GRN model as a black-box and works with limited experimental budget, would be to directly apply it to in vitro GRN models at the bench. One could for instance integrate experimental constraints to the search by defining families of empirically-testable interventions and perturbations, as well as specify clinically-relevant goal spaces and perturbations. Even if in a biological setting versatility and robustness phenomena may be harder to detect, or harder to alter, these results can be used to (1) design synthetic biology circuits with advanced capabilities ( Pandi et al., 2022 ), and (2) conduct studies of subcellular proto-cognitive phylogenetics, to help understand the evolutionary pressures for and against reprogrammability in cell regulatory machinery. Another limitation of our work is that we consider predefined problem spaces, here the space of GRN steady states (or Fourier descriptors of the dynamics in the bioengineering example). The dynamics of gene regulatory networks are relatively simple (usually converge to stable points or periodic orbits) allowing such hand-defined descriptors. To scale the framework to higher-dimensional and more complex problem spaces, recent works from the IMGEP literature suggest using unsupervised learning of goal space representations ( Reinke et al., 2020 ; Etcheverry et al., 2020 ). Whereas these works were applied to abstract models of multicellular patterning, similar works could be envisaged in more realistic systems, such as sophisticated model of multicellular morphogen and/or bioelectrical patterning which were used to suggest in-vitro experimental manipulations ( Libby et al., 2019 ; Pietak and Levin, 2016 ; Pietak and Levin, 2016 ).

The tools presented here, and the behavioral repertoire we identified, are just the beginning, and much work remains. Future efforts must test additional competencies across the spectrum of cognition (memory, creative problem-solving, valence, etc.) and extend the tools we presented here to explore them. The predictions made by our computational tools can now be tested in real cells, using emerging tools for physiological profiling in the living state and a diverse set of biochemical, biomechanical, and bioelectrical perturbations. We anticipate a tight and productive feedback loop between computational theory that suggests new experiments, and results in living cells that greatly extend our computational perspective on what they can do ( Koseska and Bastiaens, 2017 ; Baluška et al., 2022 ; Baluška et al., 2023 ; Reber and Baluška, 2021 ; Baluška and Reber, 2021 ). Such interdisciplinary work, pulling together concepts and techniques across fields, is likely to have major implications for fundamental understanding of evolution, intelligence, and dynamical control, as well as drive novel kinds of therapeutics that leverage the innate behavioral competencies of living matter ( Levin, 2023b ; Bernheim-Groswasser et al., 2018 ).

## Methods

This study employs ordinary differential equation (ODE) models to represent molecular pathways, with nodes representing pathway components and edges capturing their interactions. The continuous node states, encompassing variables like gene expression levels and protein concentrations, are interconnected through a system of ODEs, enabling the modeling of complex regulatory dynamics. ODE models are often available in the Systems Biology Markup Language (SBML), a standardized format that contains essential information about variables, parameters, equations, and model metadata in XML files.

To perform numerical simulations of ODE SBML models, we rely on the SBMLtoODEjax python library, a recent development that automates the parsing and conversion of SBML models into Python models written entirely in JAX ( Scheiner, 2019 ). Taking advantage of JAX computing capabilities, SBMLtoODEjax enables efficient and parallel numerical solutions for gene expression levels and other node states by recursively invoking the generated Python models to integrate the ODE equations with current gene expression levels. Additionally, we have developed a Python library (copy archived at Etcheverry et al., 2023a ) comprising additional modules and pipelines that facilitate interventions on the GRN models such as genome or drug interventions, as well as other perturbations such as noise, pushes, and walls that can be applied to the states and kinematic parameters of gene regulatory networks.

Given the model species initial state y t = 0 , the desired rollout length T s e c s and step size Δ T , as well as the chosen intervention i and/or perturbation u , the model rollout iteratively (1) integrates the system of ODE-governed equations that specifies the rate of species changes d y d t using JAX odeint solver to update model species y t → y t + Δ T , (2) calls the model assignment rules to update kinematic parameters if needed, and (3) apply the intervention and/or perturbation function to update y t + Δ T , w t + Δ T , c accordingly. In this paper, we use T = 2500 s and Δ T = 0.1 (25,001 time points per rollout including t 0 ). The ODE solver uses an absolute tolerance of 1 e − 6 and relative tolerance of 1 e − 12 , with maximum number of solver steps of 1000. For a step-by-step guide on utilizing these libraries within the proposed framework, we refer interested readers to our tutorial ( https://developmentalsystems.org/curious-exploration-of-grn-competencies/tuto1.html ), which offers practical examples and detailed instructions.

In our computational models, we are able to record the activities of all nodes during a model rollout. The observation space O ⊂ R + n × T Δ T is such that o = ( y ( 0 ) , … , y ( T ) ) where y(t) represents the n-dimensional vector of node states at each time step, with T being the total reaction time. The boundaries of the observation space are not known.

Regarding the exploration of problem spaces, namely the intervention space I and behavior space Z, we specify them as follows.

For the main experiments on biological networks, the intervention space I ⊂ R + n consists of initial node states sampled from the hyper-rectangle y 0 , m i n , y 0 , m a x where y 0 , m i n = 1 r × y d , m i n and y 0 , m a x = r × y d , m a x with r = 20 and y d , m i n , y d , m a x the minimum and maximum of each node of the model over the default time course simulation (with initial conditions provided in the SBML file and T=25000). On the other hand, the behavior space Z ⊂ R + 2 endpoint states z = y i T , y j T where i , j corresponds to the target phenotype nodes. We ensure that most trajectories have reached stable states at T=2500 (as elaborated in the next section) such that Z can be viewed as the space of reachable endpoints, whose boundaries are not known.

#### Biological networks database

All the ODE models we use in this work are s, and that are handled by the SBMLtoODEjax simulator (as SBMLtoODEjax does not handle models with discrete events, custom functions, or other specific cases as detailed in Etcheverry et al., 2023b ). Note that the original models 37, 262, 263, 284, 454, 455, 459, 461, and 624 have been previously analyzed while clamping certain nodes at fixed values (as detailed in Supplementary file 1 ). Here, we relaxed this condition for a more realistic simulation in which all of the nodes' concentration are free to vary.

To ensure the inclusion of models suitable for our analyses, we then applied specific filters to the collected models.

First, we simulated the default model rollout for each model to obtain the concentration profiles of the pathway components over a short time span (T=10 s and Δ T = 0.1 ). We discarded simulation results containing invalid values (NaN or negative concentrations) or those that took an excessive amount of time (>1 s). While it is acceptable that a rollout sometimes returns NaN values (when there are no solutions given ODE tolerance options for specific initial conditions), we consider the model invalid if this occurs for the default initial conditions provided in the SBML file.

For the remaining models, we conducted further simulations with an extended time span (T=2500) and 50 random initial conditions uniformly sampled within the model’s intervention space I (as defined before). Once again we discarded models whose batch simulations took an excessive amount of time (>15 s). From the remaining models, we derived the resulting 50 trajectories for each node pair (i, j) and subjected them to additional filters to refine the database. We removed node pairs where either (1) [filter F1] a substantial proportion of trajectories (20%) exhibited invalid concentrations (NaN or negative) or unsettled behaviors ( ∃ t ≥ 2400 s u c h t h a t | y ( t ) − y ( T ) | ≥ 0.02 × | y ( T ) − y ( 0 ) | ) or periodic patterns ( ∃ f > 0 s u c h t h a t | S ( f ) | ≥ 40 w h e r e S = D F T ( [ y ( T 2 ) , ⋯ , y ( T ) ] ) ) ; or [filter F2] the reached space in Z was too small ( ( m a x k = 1 ⋯ 50 y k ( T ) − m i n k = 1 ⋯ 5 y k ( T ) ) < 0.1 ) to discard cases where ‘diversity’ could result from floating point rounding errors; or [filter F3] the number of attractors was less than four { y k T } k = 1 ⋯ 50 c o v e r ≤ 4 b i n s a 20 × 20 b i n n i n g o f Z .

Upon completion of the filtering process, our final database comprised 30 models, consisting of a total of 432 systems, as detailed in Supplementary file 1 . These curated models and systems served as the foundation for our subsequent analyses and investigations into the navigation competencies of the molecular pathways.

#### Random networks database

Following the methodology proposed in Biswas et al., 2023 , we aimed to create a database of synthetic networks with topologies similar to those of the biological networks, but with random regulatory rules instead of evolved ones. The objective was to compare the versatility and robustness competencies between biological and random networks, akin to the approach used for memory competencies in Biswas et al., 2023 . To achieve this, we initially generated 300 networks based on the transcriptional gene circuit model ( Reinitz and Sharp, 1995 ), ensuring that they had the same distribution of network size (number of nodes) and connectivity (nodes in-degree) as the biological network database (using fitted Gaussian distributions). The kinematic parameters W , b , τ of these networks were randomized W ∼ − 30,30 n × n , B ∼ − 10,10 n , τ ∼ 1,15 where model step is defined as y t + 1 = Δ T τ × s i g m o i d W y + B + 1 − Δ T τ × y and in-degree connectivity is enforced by setting some weights of W to zero. However, during the creation process, we observed that none of the generated networks met the criterion for exhibiting a sufficient number of steady states (criterion F3). This limitation arose from the inherent constraints imposed by the gene circuit model’s shape of ODE equations, limiting the diversity of possible dynamical behaviors. As our focus was on networks with a possible spectrum of steady states, akin to the biological network database, we decided not to pursue further analyses on these networks.

Instead, we selected the systems (models and pairs of nodes) that demonstrated the highest versatility (metric detailed below) from among all the generated systems that passed the filters F1 and F2. The selected networks' versatility is presented in Figure 7 , but for future research, it would be interesting to explore broader and more complex classes of equations to assess their potential for achieving higher behavioral diversity.

#### Sanity check

We also tested our exploration pipeline on two simple models, namely BIOMD0000000341 as described in the paper ‘A model of beta-cell mass, insulin, and glucose kinetics: pathways to diabetes’ ( Topp et al., 2000 ) and BIOMD0000000454 as described in the ‘Example One’ of the ‘Metabolic Control Analysis: Rereading Reder’ paper ( Smallbone, 2013 ). For both these models, the ground truth goal states (attractors of the models) are already known, because easy to find analytically or numerically as described in the corresponding papers. As a sanity check, we validate that our exploration pipeline is able to re-discover those goal states and added those results in Figure 3—figure supplement 1 for completeness. Note that a more complex variant of BIOMD0000000454 is also included in our main biological networks database where we let the metabolite concentrations y1(t),...y5(t) evolve in time. We also illustrate results of our curiosity-driven exploration method and of a random search method on this more complex variant in the figure.

This section provides additional information about the internal models and hyperparameters of the intrinsically-motivated goal exploration process. The overall IMGEP pipeline is illustrated in Figure 1c . To sample a goal, the IMGEP uses a uniform sampling strategy within the bounding hyper-rectangle of currently reached goals (scaled by a factor 1.3). Hence sampling bounds adapt to the discoveries and do not need to be predefined via expert knowledge. The volume of the hyper-rectangle is larger compared to the cloud of currently-reached goals, which incentivizes targeting unexplored areas outside of the cloud and promotes diversity in the exploration process. Then, to generate an intervention for achieving the sampled goal, the IMGEP selects the nearest previously reached goal in Z , identifies its associated intervention, and performs a local random step from that point s t e p s i z e ∼ N 0,0.1 ∗ y 0 , m a x − y 0 , m i n in the intervention space.

While our implementation choices for the IMGEP goal representation, goal generation, and goal-conditioned optimization are relatively straightforward, it is worth noting that alternative strategies could be considered for each of these components for more complex problems. The Python library AutoDiscJax (copy archived at Etcheverry et al., 2023a ) that accompanies this paper can be used to implement this and other IMGEP variants in JAX.

We define three family of perturbations: (1) the noise perturbation U n σ n , p n ∨ y which is parametrized by its standard-deviation (scaled proportionally to the extent of the observed trajectory y prior perturbation) and period (secs); (2) the push perturbation U p m p , n p ∨ y parametrized by its magnitude (proportional to the extent of y ) and number of occurrences; (3) the wall perturbation U w l w , n w ∨ y parametrized by its length (proportional to the extent of y ) and number, and where walls are generated in locations of the space that the GRN would ‘naturally’ visit without the induced perturbation. Details about the implementation of walls are provided in Figure 5—figure supplement 1 .

To assess the robustness of the GRN systems in our database, we employ an evaluation procedure, as depicted in Figure 1d . For each system I , Z in the database with its corresponding behavioral catalog H discovered using the curiosity-search algorithm, we perform the following steps. We first retrieve K representative trajectories out of the N discoveries, i.e., ones that cover well the reachable space. To do so, we randomly sample tuples of K discoveries (among N) 500 times, and select the one with the maximum diversity. One could test all trajectories with K=N but here we use K=N/10 mainly for compute reasons, as we run the experimental campaign on all 432 systems. Next, we subject each of these K trajectories { y k , k = 1 . . K } to s=18 different perturbation distributions, each representing various levels of difficulty: ( σ n , p n ) ∈ { ( 0.001 , 5 ) , ( 0.005 , 5 ) , ( 0.1 , 5 ) , ( 0.005 , 10 ) , ( 0.005 , 5 ) , ( 0.005 , 1 ) } , ( m p , n p ) ∈ { ( 0.05 , 1 ) , ( 0.1 , 1 ) , ( 0.15 , 1 ) , ( 1 , 0.1 ) , ( 2 , 0.1 ) , ( 3 , 0.1 ) } , ( l w , n w ) ∈ { ( 0.05 , 1 ) , ( 0.1 , 1 ) , ( 0.15 , 1 ) , ( 1 , 0.1 ) , ( 2 , 0.1 ) , ( 3 , 0.1 ) } . In each perturbation distribution, we sample r =3 random perturbations, resulting in P = s ∗ r perturbations. For each perturbation in the set { u p , p = 1 . . . P } , we re-run the trajectory starting from the same initial state i but with the sampled perturbation applied i , u p , and observe the resulting outcome o p and reached endpoint z p .

At the end of this process, the behavioral catalog is augmented with the perturbed trajectories H = { i k , o k , z k , { u p , o p , z p , p = 1 . . . P } , k = 1 … K } .

#### Diversity measure

Diversity is measured by the area that explored observations cover in behavior space Z. Each single exploration results in a new point in this space, such that diversity measures how much area the algorithms explored in those spaces.

In general, existing approaches in the NS, QD, and IMGEP literature use binning-based metrics ( Reinke et al., 2020 ; Etcheverry et al., 2020 ; Pugh et al., 2015 ) or distance-based metric from ecology ( Scheiner, 2019 ) to quantify the diversity of a set of explored instances. However, those metrics are sensitive to the binning strategy, or fail to discriminate between qualitatively significantly different explorations ( Benureau, 2015 ). Another approach, called the threshold coverage, measures diversity as the volume of the union of the set of hyperballs of radius ϵ that have for centers the observed effects { z ∈ Z } . This diversity measure, while difficult to compute in high-dimensional spaces, avoids the pitfalls of bin-based and distance-based metrics and is easily computable in 2-dimensional spaces ( Benureau, 2015 ).

Threshold coverage quantifies the area of the space that has been reached at a given precision ϵ (the threshold), and is what we used in Figure 3 to compare random search and curiosity-driven exploration strategies.

#### Sensitivity measure

In general, existing approaches in systems biology and evolutionary genetics measure sensitivity (opposite of robustness) in a relative manner with respect to (1) a functionality ( Kitano, 2007b ) or phenotypic trait ( Félix and Barkoulas, 2015 ) of interest, (2) specific perturbations (environmental or genetic changes), and (3) a measure of the degree of variation. Here, we adopt a similar metric where (1) the phenotypic trait of interest is defined as a goal state z ∈ Z discovered by curiosity search, (2) the set of perturbation { u p } is defined in previous section and conditioned on the GRN goal-reaching trajectory i → z , and (3) variation is measured as the Euclidean distance in behavior space, normalized by the extent of the trajectory prior perturbation in Z.

This distance-based sensitivity measure proves straightforward as we explicitly use ‘spaces’ to observe and analyze behaviors. The results of this sensitivity analysis are presented in Figure 5 .

#### Versatility-robustness measure

In this study, we introduce the terms ‘diversity’ and ‘versatility’ to characterize the competencies of the exploration agent (IMGEP) and the GRN agent, respectively. Diversity refers to the ability of the IMGEP agent to reveal a wide range of behaviors in the GRN, while versatility refers to the capability of the GRN agent to reach diverse goal states. The GRN versatility is unknown, and can only be approximated via proxy metric. Here, we consider that the diversity of the IMGEP (measured with the threshold coverage metric) is a good approximation of the versatility of a given GRN, as the IMGEP was shown to efficiently drive the GRN into diverse possible goal states. In Figure 7a , we employ this diversity metric to categorize the versatility of surveyed networks based on the class of organism they belong to. For the random networks, as they all have less or equal than 4 attractors, the versatility remains below 0.026 = 4 × π ϵ 2 1 + 2 ϵ 2 .

Figure 7b , we introduce the versatility-robustness metric, which conditions the diversity metric on a sensitivity threshold. Only goal states with sensitivity to perturbations below this threshold are considered when computing the reached area of the space. A high versatility-robustness score indicates that diverse goal states are achieved with a high level of precision.

This section details the additional experiments conducted on the RKIP-ERK signaling pathway ( Lehman and Stanley, 2011 ). We refer to the accompanying notebook tutorial for reproducing these experiments: https://developmentalsystems.org/curious-exploration-of-grn-competencies/tuto1.html .

For Figure 4 , clustering in behavior space was performed using the HDBSCAN algorithm ( McInnes et al., 2017 ) with hyperparameters set as min_cluster_size = 10 and cluster_selection_epsilon = 0.1. Points in the 10-dimensional intervention space are visualized by applying a TSNE 2-dimensional reduction. To visualize the clusters in behavior space (and corresponding clusters in intervention space), we fitted polygons on the cluster points using shapely library unary_union, dilatation, and erosion operations ( Pugh et al., 2015 ; Gillies, 2022 ).

In Figure 6 , we generated trajectory-based energy landscapes following the method proposed in Venkatachalapathy et al., 2021 . Energy landscapes provide an intuitive way to understand how a system with multiple steady states behave, by picturing it as a ball rolling downhill towards low-energy valleys (steady states). Given a set of trajectories in behavior space Z, we constructed a probability distribution (P) of system states and converted it into a pseudopotential energy surface (U = −ln(P)). This energy surface was smoothed using cubic spline interpolation and visualized using Plotly 3D surface plots. Figure 6a, b, c differed by the input set of trajectories used for generating the landscape: (a) employed the set of trajectories discovered by random search, (b) used the set of trajectories discovered by curiosity search, and (c) utilized the set of trajectories generated by robustness tests.

In Figure 8 , the ‘healthy’ and ‘disease’ clusters were the same as in Figure 4 and visualized similarly. We displayed trajectories with the lowest sensitivity (averaged over all P = 3 × 18 perturbations). The stimuli-based intervention shown in Figure 8b was found using a simple random search procedure. First, we defined an arbitrary target node and a stepwise node-activation function, clamping MKEPP values to desired values x = y M E K P P 1 , ⋯ , y M E K P P 10 every 10 s for 100 s. Then, we randomly sampled x within a range of values near the MKEPP current steady states (endpoints from the 6 ‘disease’ trajectories, assuming that the drug intervention cannot drastically remodel those values). For each candidate x, we ran new trajectories starting from the disease states and applying the intervention x under a distribution of noise, push, and wall perturbations. Finally, we selected the intervention x that most successfully brought ERK-RKIP levels back to the target setpoint (centroid of the healthy region). The resulting intervention (shown in Figure 8b ) succeeds to robustly reset all 6 disease state points despite perturbations, as shown in Figure 8c . We refer to the notebook for reproducing the experiments.

This section details the additional experiments conducted on the synthetic gene networks ( Figure 9 ). We refer to the second accompanying tutorial for the full codebase: https://developmentalsystems.org/curious-exploration-of-grn-competencies/tuto2.html .

In these experiments, we consider the target application of gene circuit engineering followed in Hiscock, 2019 , where parameters of a gene circuit model are optimized to produce target oscillator patterns. The gene circuit model employed in Hiscock, 2019 is the same than the one used for the random networks database (Eq 1), with τ = 1 . Hence the intervention space is a n 2 + 2 n dimensional space defined as I = y t = 0 , m i n , y t = 0 , m a x ⊕ W m i n , W m a x ⊕ B m i n , B m a x , with y 0 , m i n = 0 , y 0 , m a x = 1 , W m i n = − 30 , W m a x = 30 , B m i n = − 10 , B m a x = 10 . Here, we consider networks of n=3 nodes, with the first node being the target phenotype node. Thus, what we seek here is kinematic parameters W , B and initial concentrations y 0 that would produce a periodic pattern y = y n = 0 0 , ⋯ , y n = 0 T with target amplitude A , frequency w and offset b . Here, the target A , ω , b are sample randomly with A ∼ U 0.1,0 . 5 , b ∼ U A , 1 − A , ω ∼ B e t a α = 2 , β = 8 .

We then compare three alternative exploration strategies: (1) curiosity search, (2) random search and (3) gradient descent, i.e., pure optimization-driven search as proposed in Hiscock, 2019 , all given the same experimental budget N = 5000 .

For curiosity search, the behavior space Z is defined as the image space of the discrete Fourier transform of the 1d-signal y , where distance in the space measures average difference in spectral amplitude. The IMGEP algorithm is then the same that the one previously used, as detailed in Figure 1c , but operating within the novel problem spaces I , Z .

For random search, interventions are sample uniformly i 1 , ⋯ , i N ∼ U I .

For gradient descent, we follow the procedure proposed in Hiscock, 2019 . We define a loss function which, for a set of parameters i = W , B , y 0 , measures the mean square error between the phenotype node activation levels y and the target oscillation represented as a cosine wave with the desired A , ω , b : L = ∑ t ( y ( t ) − ( A c o s ( 2 π ω t ) + b ) ) 2 . We then sample a random parameter i ∼ U I and use Adam optimizer with l r = 1 0 − 3 , b 1 = 0.02 , b 3 = 0.001 , ϵ = 1 0 − 8 for N = 5000 optimization steps (same number of model rollouts allowed than for curiosity search and random search).

In addition, we use gradient descent for local refinement of the best discoveries made by the other exploration strategies (curiosity search and random search), this time with a limited budget of N = 100 optimization steps.

Visualizations in Figure 9 show: (a-b) the oscillators discovered by random search and curiosity search (gradient descent did not find any oscillator in this example) in the A , ω , b space, (c) the corresponding diversity (using this time a binning-based space coverage measure with 20 3 bins as the space is 3-dimensional), (d) the evolution of the training loss L throughout the n=5000 trials for the three exploration strategies, (e-f-g) the corresponding best discoveries (for which L is minimal) for the three exploration strategies, and (h-i) the local training loss and resulting finetuning of the best discoveries with gradient descent.

Statistical analyses were performed using custom code in Python 3.9 (relevant libraries include jax 0.4.8 and scipy 1.10 and plotly 5.16.1). Welch’s two-sample t-tests reported in Figure 3 are two-tailed, and additional details on statistical analyses are provided in the figure legend.

## Acknowledgements

We thank Patrick Erickson and Randall Jordan Ellis for review and discussion, as well as Tom Cirrito, Wesley Clawson, and Santosh Manicka for useful discussions. We also thank Alexander Mordvinstev for providing the executable paper template, as well as Julia Poirier for assistance with the manuscript. The authors acknowledge support from the biotechnology company Poietis and the French National Association of Research and Technology (ANRT), as well as from the French National Research Agency (ANR, DeepCuriosity AI chair project). ML gratefully acknowledges funding support from Astonishing Labs, and from the Templeton World Charity Foundation via grant TWCF0606. This work also benefited from the use of the Jean Zay supercomputer associated with the Genci grant A0151011996.

## Funding Statement

The funders had no role in study design, data collection and interpretation, or the decision to submit the work for publication.

## Contributor Information

Arvind Murugan, University of Chicago, United States.

Aleksandra M Walczak, École Normale Supérieure - PSL, France.

## Funding Information

This paper was supported by the following grants:

- Poietis Company

Poietis Company

- French National Association of Research and Technology

French National Association of Research and Technology

- French National Research Agency

DeepCuriosity AI chair project to Pierre-Yves Oudeyer.

French National Research Agency

DeepCuriosity AI chair project to Pierre-Yves Oudeyer.

- Astonishing Labs
 to Michael Levin.

Astonishing Labs
 to Michael Levin.

- Templeton World Charity Foundation

TWCF0606 to Michael Levin.

Templeton World Charity Foundation

TWCF0606 to Michael Levin.

- Genci

A0151011996 to Mayalen Etcheverry, Clément Moulin-Frier, Pierre-Yves Oudeyer.

Genci

A0151011996 to Mayalen Etcheverry, Clément Moulin-Frier, Pierre-Yves Oudeyer.

## Additional information

No competing interests declared.

lab receives funding in the form of a sponsored research agreement from, and consults for, Astonishing Labs, which has interest in therapeutic applications of GRN learning behaviors.

Conceptualization, Data curation, Software, Formal analysis, Funding acquisition, Validation, Investigation, Visualization, Methodology, Writing – original draft, Writing – review and editing.

Conceptualization, Resources, Supervision, Funding acquisition, Methodology, Writing – original draft, Project administration, Writing – review and editing.

Conceptualization, Resources, Supervision, Funding acquisition, Methodology, Writing – original draft, Project administration, Writing – review and editing.

Conceptualization, Resources, Supervision, Funding acquisition, Methodology, Writing – original draft, Project administration, Writing – review and editing.

## Additional files

## Data availability

Source code is available on GitHub (copy archived at Etcheverry et al., 2024 ). It contains experimental data and an executable notebook version of the paper to reproduce all paper figures. It also contains additional step-by-step tutorials to reproduce results from scratch for Figures 4, 6 and 8 and Figure 9 , as well as the codebase to reproduce the whole experimental campaign. All our codebase is open-source under MIT License. The ODE models we use in this work are

## References

- Abramson CI. A Primer of Invertebrate Learning: The Behavioral Perspective. American Psychological Association; 1994. [ Google Scholar ]

- Abramson CI, Levin M. Behaviorist approaches to investigating memory and learning: a primer for synthetic biology and bioengineering. Communicative & Integrative Biology. 2021;14:230–247. doi: 10.1080/19420889.2021.2005863. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Baluška F, Levin M. On having no head: cognition throughout biological systems. Frontiers in Psychology. 2016;7:902. doi: 10.3389/fpsyg.2016.00902. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Baluška F, Reber AS. Cellular and organismal agency - not based on genes: a comment on baverstock. Progress in Biophysics and Molecular Biology. 2021;167:161–162. doi: 10.1016/j.pbiomolbio.2021.11.001. [ DOI ] [ PubMed ] [ Google Scholar ]

- Baluška F, Reber AS, Miller WB. Cellular sentience as the primary source of biological order and evolution. Bio Systems. 2022;218:104694. doi: 10.1016/j.biosystems.2022.104694. [ DOI ] [ PubMed ] [ Google Scholar ]

- Baluška F, Miller WB, Reber AS. Cellular and evolutionary perspectives on organismal cognition: from unicellular to multicellular organisms. Biological Journal of the Linnean Society. 2023;139:503–513. doi: 10.1093/biolinnean/blac005. [ DOI ] [ Google Scholar ]

- Barandiaran X, Moreno A. On what makes certain dynamical systems cognitive: a minimally cognitive organization program. Adaptive Behavior. 2006;14:171–185. doi: 10.1177/105971230601400208. [ DOI ] [ Google Scholar ]

- Baranes A, Oudeyer PY. Active learning of inverse models with intrinsically motivated goal exploration in robots. Robotics and Autonomous Systems. 2013;61:49–73. doi: 10.1016/j.robot.2012.05.008. [ DOI ] [ Google Scholar ]

- Baum C. Insertional mutagenesis in gene therapy and stem cell biology. Current Opinion in Hematology. 2007;14:337–342. doi: 10.1097/MOH.0b013e3281900f01. [ DOI ] [ PubMed ] [ Google Scholar ]

- Beekman M, Latty T. Brainless but multi-headed: decision making by the acellular slime mould physarum polycephalum. Journal of Molecular Biology. 2015;427:3734–3743. doi: 10.1016/j.jmb.2015.07.007. [ DOI ] [ PubMed ] [ Google Scholar ]

- Bell CC, Gilan O. Principles and mechanisms of non-genetic resistance in cancer. British Journal of Cancer. 2020;122:465–472. doi: 10.1038/s41416-019-0648-6. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Benureau F. Self Exploration of Sensorimotor Spaces in Robots. Hal theses; 2015. [ Google Scholar ]

- Bernheim-Groswasser A, Gov NS, Safran SA, Tzlil S. Living matter: mesoscopic active materials. Advanced Materials. 2018;30:e1707028. doi: 10.1002/adma.201707028. [ DOI ] [ PubMed ] [ Google Scholar ]

- Bisch-Knaden S, Wehner R. Egocentric information helps desert ants to navigate around familiar obstacles. The Journal of Experimental Biology. 2001;204:4177–4184. doi: 10.1242/jeb.204.24.4177. [ DOI ] [ PubMed ] [ Google Scholar ]

- Biswas S, Manicka S, Hoel E, Levin M. Gene regulatory networks exhibit several kinds of memory: quantification of memory in biological and random transcriptional networks. iScience. 2021;24:102131. doi: 10.1016/j.isci.2021.102131. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Biswas S, Clawson W, Levin M. Learning in transcriptional network models: computational discovery of pathway-level memory and effective interventions. International Journal of Molecular Sciences. 2023;24:285. doi: 10.3390/ijms24010285. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Bongard J, Levin M. Living things are not (20th Century) machines: updating mechanism metaphors in light of the modern science of machine behavior. Frontiers in Ecology and Evolution. 2021;9:650726. doi: 10.3389/fevo.2021.650726. [ DOI ] [ Google Scholar ]

- Bongard J, Levin M. There’s plenty of room right here: biological systems as evolved, overloaded, multi-scale machines. Biomimetics. 2023;8:110. doi: 10.3390/biomimetics8010110. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Camacho DM, Collins KM, Powers RK, Costello JC, Collins JJ. Next-generation machine learning for biological networks. Cell. 2018;173:1581–1592. doi: 10.1016/j.cell.2018.05.015. [ DOI ] [ PubMed ] [ Google Scholar ]

- Čejková J, Banno T, Hanczyc MM, Štěpánek F. Droplets As Liquid Robots. Artificial Life. 2017;23:528–549. doi: 10.1162/ARTL_a_00243. [ DOI ] [ PubMed ] [ Google Scholar ]

- Choo SM, Ban B, Joo JI, Cho KH. The phenotype control kernel of a biomolecular regulatory network. BMC Systems Biology. 2018;12:49. doi: 10.1186/s12918-018-0576-8. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Choo SM, Park SM, Cho KH. Minimal intervening control of biomolecular networks leading to a desired cellular state. Scientific Reports. 2019;9:49571-6. doi: 10.1038/s41598-019-49571-6. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Clawson WP, Levin M. Endless forms most beautiful 2.0: teleonomy and the bioengineering of chimaeric and synthetic organisms. Biological Journal of the Linnean Society. 2023;139:457–486. doi: 10.1093/biolinnean/blac073. [ DOI ] [ Google Scholar ]

- Colas C, Sigaud O, Oudeyer PY. GEP-PG: decoupling exploration and exploitation in deep reinforcement learning algorithms. arXiv. 2018 https://arxiv.org/abs/1802.05054

- Cotterell J, Sharpe J. An atlas of gene regulatory networks reveals multiple three-gene mechanisms for interpreting morphogen gradients. Molecular Systems Biology. 2010;6:425. doi: 10.1038/msb.2010.74. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Csermely P, Kunsic N, Mendik P, Kerestély M, Faragó T, Veres DV, Tompa P. Learning of signaling networks: molecular mechanisms. Trends in Biochemical Sciences. 2020;45:284–294. doi: 10.1016/j.tibs.2019.12.005. [ DOI ] [ PubMed ] [ Google Scholar ]

- Cully A, Clune J, Tarapore D, Mouret JB. Robots that can adapt like animals. Nature. 2015;521:503–507. doi: 10.1038/nature14422. [ DOI ] [ PubMed ] [ Google Scholar ]

- Dang T, Le Guernic C, Maler O. Computing reachable states for nonlinear biological models. Theoretical Computer Science. 2011;412:2095–2107. doi: 10.1016/j.tcs.2011.01.014. [ DOI ] [ Google Scholar ]

- Davidson EH. Emerging properties of animal gene regulatory networks. Nature. 2010;468:911–920. doi: 10.1038/nature09645. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Davies J, Levin M. Synthetic morphology via active and agential matter. 1OSF. 2022 https://osf.io/preprints/osf/xrv8h

- de Jong H. Modeling and simulation of genetic regulatory systems: a literature review. Journal of Computational Biology. 2002;9:67–103. doi: 10.1089/10665270252833208. [ DOI ] [ PubMed ] [ Google Scholar ]

- Delgado FM, Gómez-Vela F. Computational methods for Gene Regulatory Networks reconstruction and analysis: A review. Artificial Intelligence in Medicine. 2019;95:133–145. doi: 10.1016/j.artmed.2018.10.006. [ DOI ] [ PubMed ] [ Google Scholar ]

- Deutscher D, Meilijson I, Kupiec M, Ruppin E. Multiple knockout analysis of genetic robustness in the yeast metabolic network. Nature Genetics. 2006;38:993–998. doi: 10.1038/ng1856. [ DOI ] [ PubMed ] [ Google Scholar ]

- Dodig-Crnkovic G. Cognition as morphological/morphogenetic embodied computation in vivo. Entropy. 2022;24:1576. doi: 10.3390/e24111576. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Doncieux S, Laflaquière A, Coninx A. Novelty search: a theoretical perspective. ACM; 2019. [ DOI ] [ Google Scholar ]

- Donzé A, Clermont G, Langmead CJ. Parameter synthesis in nonlinear dynamical systems: application to systems biology. Journal of Computational Biology. 2010;17:325–336. doi: 10.1089/cmb.2009.0172. [ DOI ] [ PubMed ] [ Google Scholar ]

- Donzé A, Fanchon E, Gattepaille LM, Maler O, Tracqui P. Robustness analysis and behavior discrimination in enzymatic reaction networks. PLOS ONE. 2011;6:e24246. doi: 10.1371/journal.pone.0024246. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Etcheverry M, Moulin-Frier C, Oudeyer PY. Hierarchically organized latent modules for exploratory search in morphogenetic systems inc. arXiv. 2020 https://proceedings.neurips.cc/paper/2020/hash/33a5435d4f945aa6154b31a73bab3b73-Abstract.html

- Etcheverry M, Moulin-Frier C, Oudeyer PY, Levin M. Autodiscjax. swh:1:rev:8c982520df23c81bacdc2cd01a391270f7245a7eSoftware Heritage. 2023a https://archive.softwareheritage.org/swh:1:dir:42621b3be29cd15707e686cc6291989ca3fbc10c;origin=https://github.com/flowersteam/autodiscjax;visit=swh:1:snp:9739e294a1ffed385ee762c138b76576f804592d;anchor=swh:1:rev:8c982520df23c81bacdc2cd01a391270f7245a7e

- Etcheverry M, Levin M, Moulin-Frier C, Oudeyer PY. SBMLtoODEjax: efficient simulation and optimization of ODE SBML Models in JAX. arXiv. 2023b doi: 10.48550/arXiv.2307.08452. [ DOI ]

- Etcheverry M, Moulin-Frier C, Oudeyer PY, Levin M. Curious-exploration-of-grn-competencies. swh:1:rev:27e5f7d1c91fd6d58073b8d8d5d74125812f9217Software Heritage. 2024 https://archive.softwareheritage.org/swh:1:dir:3b2b6e25ad6d8d3e928fd6de506b346e7b462fb3;origin=https://github.com/flowersteam/curious-exploration-of-grn-competencies;visit=swh:1:snp:ebd916791c99bbab532515e8f5303757efa39729;anchor=swh:1:rev:27e5f7d1c91fd6d58073b8d8d5d74125812f9217

- Falk MJ, Roach FD, Gilpin W, Murugan A. Curiosity-Driven Search for Novel Nonequilibrium Behaviors. bioRxiv. 2024 doi: 10.1101/671362. [ DOI ] [ PMC free article ] [ PubMed ]

- Fazilaty H, Rago L, Kass Youssef K, Ocaña OH, Garcia-Asencio F, Arcas A, Galceran J, Nieto MA. A gene regulatory network to control EMT programs in development and disease. Nature Communications. 2019;10:5115. doi: 10.1038/s41467-019-13091-8. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Félix MA, Barkoulas M. Pervasive robustness in biological systems. Nature Reviews. Genetics. 2015;16:483–496. doi: 10.1038/nrg3949. [ DOI ] [ PubMed ] [ Google Scholar ]

- Fetrow JS, Babbitt PC. New computational approaches to understanding molecular protein function. PLOS Computational Biology. 2018;14:e1005756. doi: 10.1371/journal.pcbi.1005756. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Fields C, Levin M. competency in navigating arbitrary spaces: intelligence as an invariant for analyzing cognition in diverse embodiments. PsyArXiv. 2022 doi: 10.31234/osf.io/87nzu. [ DOI ] [ PMC free article ] [ PubMed ]

- Fontanals LC, Tonello E, Siebert H. In: Cham. Abate A, Petrov T, Wolf V, editors. Springer International Publishing; 2020. Control strategy identification via trap spaces in boolean networks; pp. 159–175. [ DOI ] [ Google Scholar ]

- Forestier S, Portelas R, Mollard Y, Oudeyer PY. Intrinsically motivated goal exploration processes with automatic curriculum learning. arXiv. 2022 http://arxiv.org/abs/1708.02190

- François P. Evolving phenotypic networks in silico. Seminars in Cell & Developmental Biology. 2014;35:90–97. doi: 10.1016/j.semcdb.2014.06.012. [ DOI ] [ PubMed ] [ Google Scholar ]

- Gillies S. The Shapely User Manual. 2022. [July 20, 2023]. https://shapely.readthedocs.io/en/stable/manual.html

- Glont M. BioModels: expanding horizons to include more modelling approaches and formats. Nucleic Acids Research. 2018;46:D1248–D1253. doi: 10.1093/nar/gkx1023. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Grizou J, Points LJ, Sharma A, Cronin L. A curious formulation robot enables the discovery of A novel protocell behavior. Science Advances. 2020;6:eaay4237. doi: 10.1126/sciadv.aay4237. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Gyurkó DM, Veres DV, Módos D, Lenti K, Korcsmáros T, Csermely P. Adaptation and learning of molecular networks as a description of cancer development at the systems-level: potential use in anti-cancer therapies. Seminars in Cancer Biology. 2013;23:262–269. doi: 10.1016/j.semcancer.2013.06.005. [ DOI ] [ PubMed ] [ Google Scholar ]

- Hamon G, Etcheverry M, Chan BWC, Moulin-Frier C, Oudeyer PY. Discovering Sensorimotor Agency in Cellular Automata Using Diversity Search. arXiv. 2024 doi: 10.1126/sciadv.adp0834. https://arxiv.org/abs/2402.10236 [ DOI ] [ PMC free article ] [ PubMed ]

- Hanczyc MM, Caschera F, Rasmussen S. Models of minimal physical intelligence. Procedia Computer Science. 2011;7:275–277. doi: 10.1016/j.procs.2011.09.058. [ DOI ] [ Google Scholar ]

- Hansen N, Müller SD, Koumoutsakos P. Reducing the time complexity of the derandomized evolution strategy with covariance matrix adaptation (CMA-ES) Evolutionary Computation. 2003;11:1–18. doi: 10.1162/106365603321828970. [ DOI ] [ PubMed ] [ Google Scholar ]

- Hiscock TW. Adapting machine-learning algorithms to design gene circuits. BMC Bioinformatics. 2019;20:214. doi: 10.1186/s12859-019-2788-3. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Ho C, Morsut L. Novel synthetic biology approaches for developmental systems. Stem Cell Reports. 2021;16:1051–1064. doi: 10.1016/j.stemcr.2021.04.007. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Huang S, Eichler G, Bar-Yam Y, Ingber DE. Cell fates as high-dimensional attractor states of a complex gene regulatory network. Physical Review Letters. 2005;94:128701. doi: 10.1103/PhysRevLett.94.128701. [ DOI ] [ PubMed ] [ Google Scholar ]

- Ingalls BP. A frequency domain approach to sensitivity analysis of biochemical networks. The Journal of Physical Chemistry B. 2004;108:1143–1152. doi: 10.1021/jp036567u. [ DOI ] [ Google Scholar ]

- Ingalls B. Sensitivity analysis: from model parameters to system behaviour. Essays in Biochemistry. 2008;45:177–193. doi: 10.1042/BSE0450177. [ DOI ] [ PubMed ] [ Google Scholar ]

- Ingolia NT. Topology and robustness in the Drosophila segment polarity network. PLOS Biology. 2004;2:e123. doi: 10.1371/journal.pbio.0020123. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Jaeger J, Blagov M, Kosman D, Kozlov KN, Myasnikova E, Surkova S, Vanario-Alonso CE, Samsonova M, Sharp DH, Reinitz J. Dynamical analysis of regulatory interactions in the gap gene system of Drosophila melanogaster. Genetics. 2004;167:1721–1737. doi: 10.1534/genetics.104.027334. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Katz Y, Springer M, Fontana W. Embodying probabilistic inference in biochemical circuits. arXiv. 2018 doi: 10.3390/e24050629. https://arxiv.org/abs/1806.10161 [ DOI ] [ PMC free article ] [ PubMed ]

- Kauffman SA. The origins of order: self-organization and selection in evolution. Oxford University Press; 1993. [ DOI ] [ Google Scholar ]

- Kauffman SA. At home in the universe: the search for laws of self-organization and complexity. Oxford University Press; 1995. [ Google Scholar ]

- Kim H, Sayama H. How criticality of gene regulatory networks affects the resulting morphogenesis under genetic perturbations. Artificial Life. 2018;24:85–105. doi: 10.1162/ARTL_a_00262. [ DOI ] [ PubMed ] [ Google Scholar ]

- Kitano H. A robustness-based approach to systems-oriented drug design. Nature Reviews. Drug Discovery. 2007a;6:202–210. doi: 10.1038/nrd2195. [ DOI ] [ PubMed ] [ Google Scholar ]

- Kitano H. Towards a theory of biological robustness. Molecular Systems Biology. 2007b;3:137. doi: 10.1038/msb4100179. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Koseska A, Bastiaens PI. Cell signaling as a cognitive process. The EMBO Journal. 2017;36:568–582. doi: 10.15252/embj.201695383. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Kriegman S, Blackiston D, Levin M, Bongard J. A scalable pipeline for designing reconfigurable organisms. PNAS. 2020;117:1853–1859. doi: 10.1073/pnas.1910837117. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Krist KT, Sen A, Noid WG. A simple theory for molecular chemotaxis driven by specific binding interactions. The Journal of Chemical Physics. 2021;155:164902. doi: 10.1063/5.0061376. [ DOI ] [ PubMed ] [ Google Scholar ]

- Krzysztoń R, Wan Y, Petreczky J, Balázsi G. Gene-circuit therapy on the horizon: synthetic biology tools for engineered therapeutics. Acta Biochimica Polonica. 2021;68:377–383. doi: 10.18388/abp.2020_5744. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Kwang-Hyun C, Sung-Young S, Hyun-Woo K, Wolkenhauer O, McFerran B, Kolch W. In: Computational Methods in Systems Biology. Priami C, editor. Springer; 2003. Mathematical modeling of the influence of RKIP on the ERK signaling pathway; pp. 127–141. [ DOI ] [ Google Scholar ]

- Lagasse E, Levin M. Future medicine: from molecular pathways to the collective intelligence of the body. Trends in Molecular Medicine. 2023;29:687–710. doi: 10.1016/j.molmed.2023.06.007. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Lee HC, Tian B, Sedivy JM, Wands JR, Kim M. Loss of Raf kinase inhibitor protein promotes cell proliferation and migration of human hepatoma cells. Gastroenterology. 2006;131:1208–1217. doi: 10.1053/j.gastro.2006.07.012. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Lehman J, Stanley KO. Exploiting open-endedness to solve problems through the search for novelty. Eleventh International Conference on the Simulation and Synthesis of Living Systems; 2008. [ Google Scholar ]

- Lehman J, Stanley KO. Abandoning objectives: evolution through the search for novelty alone. Evolutionary Computation. 2011;19:189–223. doi: 10.1162/EVCO_a_00025. [ DOI ] [ PubMed ] [ Google Scholar ]

- Levin M. Technological approach to mind everywhere: an experimentally-grounded framework for understanding diverse bodies and minds. Frontiers in Systems Neuroscience. 2022;16:768201. doi: 10.3389/fnsys.2022.768201. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Levin M. Bioelectric networks: the cognitive glue enabling evolutionary scaling from physiology to mind. Animal Cognition. 2023a;26:1865–1891. doi: 10.1007/s10071-023-01780-3. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Levin M. Darwin’s agential materials: evolutionary implications of multiscale competency in developmental biology. Cellular and Molecular Life Sciences. 2023b;80:142. doi: 10.1007/s00018-023-04790-z. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Li C, Wang J. Quantifying cell fate decisions for differentiation and reprogramming of a human stem cell network: landscape and biological paths. PLOS Computational Biology. 2013;9:e1003165. doi: 10.1371/journal.pcbi.1003165. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Li C, Wang J. Landscape and flux reveal a new global view and physical quantification of mammalian cell cycle. PNAS. 2014;111:14130–14135. doi: 10.1073/pnas.1408628111. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Libby ARG, Briers D, Haghighi I, Joy DA, Conklin BR, Belta C, McDevitt TC. Automated design of pluripotent stem cell self-organization. Cell Systems. 2019;9:483–495. doi: 10.1016/j.cels.2019.10.008. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Lobo D, Solano M, Bubenik GA, Levin M. A linear-encoding model explains the variability of the target morphology in regeneration. Journal of the Royal Society, Interface. 2014;11:20130918. doi: 10.1098/rsif.2013.0918. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Luschi P, Åkesson S, Broderick A, Glen F, Godley B, Papi F, Hays G. Testing the navigational abilities of ocean migrants: displacement experiments on green sea turtles (Chelonia mydas) Behavioral Ecology and Sociobiology. 2001;50:528–534. doi: 10.1007/s002650100396. [ DOI ] [ Google Scholar ]

- Lyon P. The biogenic approach to cognition. Cognitive Processing. 2006;7:11–29. doi: 10.1007/s10339-005-0016-8. [ DOI ] [ PubMed ] [ Google Scholar ]

- Ma W, Lai L, Ouyang Q, Tang C. Robustness and modular design of the Drosophila segment polarity network. Molecular Systems Biology. 2006;2:70. doi: 10.1038/msb4100111. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Malik-Sheriff RS, Glont M, Nguyen TVN, Tiwari K, Roberts MG, Xavier A, Vu MT, Men J, Maire M, Kananathan S, Fairbanks EL, Meyer JP, Arankalle C, Varusai TM, Knight-Schrijver V, Li L, Dueñas-Roca C, Dass G, Keating SM, Park YM, Buso N, Rodriguez N, Hucka M, Hermjakob H. BioModels-15 years of sharing computational models in life science. Nucleic Acids Research. 2020;48:D407–D415. doi: 10.1093/nar/gkz1055. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Manicka S, Levin M. The Cognitive Lens: a primer on conceptual tools for analysing information processing in developmental and regenerative morphogenesis. Philosophical Transactions of the Royal Society B. 2019;374:20180369. doi: 10.1098/rstb.2018.0369. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Mathews J, Chang AJ, Devlin L, Levin M. Cellular signaling pathways as plastic, proto-cognitive systems: Implications for biomedicine. Patterns. 2023;4:100737. doi: 10.1016/j.patter.2023.100737. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- McGivern P. Active materials: minimal models of cognition? Adaptive Behavior. 2020;28:441–451. doi: 10.1177/1059712319891742. [ DOI ] [ Google Scholar ]

- McInnes L, Healy J, Astels S. hdbscan: Hierarchical density based clustering. The Journal of Open Source Software. 2017;2:205. doi: 10.21105/joss.00205. [ DOI ] [ Google Scholar ]

- Molinelli EJ, Korkut A, Wang W, Miller ML, Gauthier NP, Jing X, Kaushik P, He Q, Mills G, Solit DB, Pratilas CA, Weigt M, Braunstein A, Pagnani A, Zecchina R, Sander C. Perturbation biology: inferring signaling networks in cellular systems. PLOS Computational Biology. 2013;9:e1003290. doi: 10.1371/journal.pcbi.1003290. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Müller BS, Lengeler JW. Minimal cognition in unicellular organisms. Anim. Animats. 2000;01:3–12. [ Google Scholar ]

- Murrugarra D, Veliz-Cuba A, Aguilar B, Laubenbacher R. Identification of control targets in Boolean molecular network models via computational algebra. BMC Systems Biology. 2016;10:94. doi: 10.1186/s12918-016-0332-x. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Murugan NJ, Kaltman DH, Jin PH, Chien M, Martinez R, Nguyen CQ, Kane A, Novak R, Ingber DE, Levin M. Mechanosensation mediates long‐range spatial decision‐making in an aneural organism. Advanced Materials. 2021;33:e2008161. doi: 10.1002/adma.202008161. [ DOI ] [ PubMed ] [ Google Scholar ]

- Nakagaki T, Guy RD. Intelligent behaviors of amoeboid movement based on complex dynamics of soft matter. Soft Matter. 2008;4:57–67. doi: 10.1039/B706317M. [ DOI ] [ PubMed ] [ Google Scholar ]

- Noman N, Monjo T, Moscato P, Iba H. Evolving robust gene regulatory networks. PLOS ONE. 2015;10:e0116258. doi: 10.1371/journal.pone.0116258. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Padilla-Longoria Enrique Balleza E, Benítez M, Espinosa-Soto C, Benítez M. In: Practical Systems Biology. Padilla-Longoria Enrique Balleza E, editor. Taylor & Francis; 2008. Gene regulatory network models: A dynamic and integrative approach to development; pp. 113–139. [ PubMed ] [ Google Scholar ]

- Paladugu SR, Chickarmane V, Deckard A, Frumkin JP, McCormack M, Sauro HM. In silico evolution of functional modules in biochemical networks. IEE Proceedings - Systems Biology. 2006;153:223. doi: 10.1049/ip-syb:20050096. [ DOI ] [ PubMed ] [ Google Scholar ]

- Pandi A, Diehl C, Yazdizadeh Kharrazi A, Scholz SA, Bobkova E, Faure L, Nattermann M, Adam D, Chapin N, Foroughijabbari Y, Moritz C, Paczia N, Cortina NS, Faulon J-L, Erb TJ. A versatile active learning workflow for optimization of genetic and metabolic networks. Nature Communications. 2022;13:3876. doi: 10.1038/s41467-022-31245-z. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Peter IS, Davidson EH. Evolution of gene regulatory networks controlling body plan development. Cell. 2011;144:970–985. doi: 10.1016/j.cell.2011.02.017. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Pezzulo G, Levin M. Re-membering the body: applications of computational neuroscience to the top-down control of regeneration of limbs and other complex organs. Integrative Biology. 2015;7:1487–1517. doi: 10.1039/C5IB00221D. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Pezzulo G, Levin M. Top-down models in biology: explanation and control of complex living systems above the molecular level. Journal of the Royal Society, Interface. 2016;13:20160555. doi: 10.1098/rsif.2016.0555. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Pietak A, Levin M. Exploring instructive physiological signaling with the bioelectric tissue simulation engine. Frontiers in Bioengineering and Biotechnology. 2016;4:55. doi: 10.3389/fbioe.2016.00055. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Pugh JK, Soros LB, Szerlip PA, Stanley KO. Confronting the challenge of quality diversity. GECCO ’15; 2015. [ DOI ] [ Google Scholar ]

- Pugh JK, Soros LB, Stanley KO. Quality diversity: a new frontier for evolutionary computation. Frontiers in Robotics and AI. 2016;3:00040. doi: 10.3389/frobt.2016.00040. [ DOI ] [ Google Scholar ]

- Qin G, Yang L, Ma Y, Liu J, Huo Q. The exploration of disease-specific gene regulatory networks in esophageal carcinoma and stomach adenocarcinoma. BMC Bioinformatics. 2019;20:717. doi: 10.1186/s12859-019-3230-6. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Reber AS, Baluška F. Cognition in some surprising places. Biochemical and Biophysical Research Communications. 2021;564:150–157. doi: 10.1016/j.bbrc.2020.08.115. [ DOI ] [ PubMed ] [ Google Scholar ]

- Reinitz J, Sharp DH. Mechanism of eve stripe formation. Mechanisms of Development. 1995;49:133–158. doi: 10.1016/0925-4773(94)00310-j. [ DOI ] [ PubMed ] [ Google Scholar ]

- Reinke C, Etcheverry M, Oudeyer PY. Intrinsically motivated discovery of diverse patterns in self-organizing systems. presented at the Eighth International Conference on Learning Representations.2020. [ Google Scholar ]

- Rizk A, Batt G, Fages F, Soliman S. A general computational method for robustness analysis with applications to synthetic gene networks. Bioinformatics. 2009;25:i169–i178. doi: 10.1093/bioinformatics/btp200. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Rosenblueth A, Wiener N, Bigelow J. Behavior, Purpose and Teleology. Philosophy of Science. 1943;10:18–24. doi: 10.1086/286788. [ DOI ] [ Google Scholar ]

- Rozum J, Albert R. Leveraging network structure in nonlinear control. NPJ Systems Biology and Applications. 2022;8:36. doi: 10.1038/s41540-022-00249-2. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Saigusa T, Tero A, Nakagaki T, Kuramoto Y. Amoebae anticipate periodic events. Physical Review Letters. 2008;100:018101. doi: 10.1103/PhysRevLett.100.018101. [ DOI ] [ PubMed ] [ Google Scholar ]

- Samuel TJ, Rosenberry RP, Lee S, Pan Z. Correcting calcium dysregulation in chronic heart failure using SERCA2a gene therapy. International Journal of Molecular Sciences. 2018;19:1086. doi: 10.3390/ijms19041086. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Santorelli M, Lam C, Morsut L. Synthetic development: building mammalian multicellular structures with artificial genetic programs. Current Opinion in Biotechnology. 2019;59:130–140. doi: 10.1016/j.copbio.2019.03.016. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Sanz-Ezquerro JJ, Münsterberg AE, Stricker S. Editorial: signaling pathways in embryonic development. Frontiers in Cell and Developmental Biology. 2017;5:76. doi: 10.3389/fcell.2017.00076. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Scheiner SM. A compilation of and typology for abundance-, phylogenetic- and functional-based diversity metrics. bioRxiv. 2019 doi: 10.1101/530782. [ DOI ]

- Schlitt T, Brazma A. Current approaches to gene regulatory network modelling. BMC Bioinformatics. 2007;8 Suppl 6:S9. doi: 10.1186/1471-2105-8-S6-S9. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Shen J, Liu F, Tu Y, Tang C. Finding gene network topologies for given biological function with recurrent neural network. Nature Communications. 2021;12:23420-5. doi: 10.1038/s41467-021-23420-5. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Singh AJ, Ramsey SA, Filtz TM, Kioussi C. Differential gene regulatory networks in development and disease. Cellular and Molecular Life Sciences : CMLS. 2018;75:1013–1025. doi: 10.1007/s00018-017-2679-6. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Smallbone K. Metabolic control analysis: rereading reder. arXiv. 2013 http://arxiv.org/abs/1305.6449

- Srivastava M. beyond casual resemblance: rigorous frameworks for comparing regeneration across species. Annual Review of Cell and Developmental Biology. 2021;37:415–440. doi: 10.1146/annurev-cellbio-120319-114716. [ DOI ] [ PubMed ] [ Google Scholar ]

- Steinway SN, Zañudo JGT, Michel PJ, Feith DJ, Loughran TP, Albert R. Combinatorial interventions inhibit TGFβ-driven epithelial-to-mesenchymal transition and support hybrid cellular phenotypes. NPJ Systems Biology and Applications. 2015;1:15014. doi: 10.1038/npjsba.2015.14. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Stucki JW. Stability analysis of biochemical systems— A practical guide. Progress in Biophysics and Molecular Biology. 1979;33:99–187. doi: 10.1016/0079-6107(79)90027-0. [ DOI ] [ PubMed ] [ Google Scholar ]

- Ten Tusscher KH, Hogeweg P. Evolution of networks for body plan patterning; interplay of modularity, robustness and evolvability. PLOS Computational Biology. 2011;7:e1002208. doi: 10.1371/journal.pcbi.1002208. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Timsit Y, Grégoire SP. Towards the idea of molecular brains. International Journal of Molecular Sciences. 2021;22:11868. doi: 10.3390/ijms222111868. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Toda S, Blauch LR, Tang SKY, Morsut L, Lim WA. Programming self-organizing multicellular structures with synthetic cell-cell signaling. Science. 2018;361:156–162. doi: 10.1126/science.aat0271. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Toda S, McKeithan WL, Hakkinen TJ, Lopez P, Klein OD, Lim WA. Engineering synthetic morphogen systems that can program multicellular patterning. Science. 2020;370:327–331. doi: 10.1126/science.abc0033. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Topp B, Promislow K, deVries G, Miura RM, Finegood DT. A model of beta-cell mass, insulin, and glucose kinetics: pathways to diabetes. Journal of Theoretical Biology. 2000;206:605–619. doi: 10.1006/jtbi.2000.2150. [ DOI ] [ PubMed ] [ Google Scholar ]

- Vallverdú J, Castro O, Mayne R, Talanov M, Levin M, Baluška F, Gunji Y, Dussutour A, Zenil H, Adamatzky A. Slime mould: the fundamental mechanisms of biological cognition. Bio Systems. 2018;165:57–70. doi: 10.1016/j.biosystems.2017.12.011. [ DOI ] [ PubMed ] [ Google Scholar ]

- Venkatachalapathy H, Azarin SM, Sarkar CA. Trajectory-based energy landscapes of gene regulatory networks. Biophysical Journal. 2021;120:687–698. doi: 10.1016/j.bpj.2020.11.2279. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Volk MJ, Lourentzou I, Mishra S, Vo LT, Zhai C, Zhao H. Biosystems design by machine learning. ACS Synthetic Biology. 2020;9:1514–1533. doi: 10.1021/acssynbio.0c00129. [ DOI ] [ PubMed ] [ Google Scholar ]

- von Dassow G, Meir E, Munro EM, Odell GM. The segment polarity network is a robust developmental module. Nature. 2000;406:188–192. doi: 10.1038/35018085. [ DOI ] [ PubMed ] [ Google Scholar ]

- Walcott C. Pigeon homing: observations, experiments and confusions. The Journal of Experimental Biology. 1996;199:21–27. doi: 10.1242/jeb.199.1.21. [ DOI ] [ PubMed ] [ Google Scholar ]

- Watson R, Buckley CL, Mills R, Davies A. Associative memory in gene regulation networks. Artificial Life XII: Proceedings of the Twelfth International Conference on the Synthesis and Simulation of Living Systems; 2010. pp. 659–666. [ Google Scholar ]

- Wong DJ, Nuyten DSA, Regev A, Lin M, Adler AS, Segal E, van de Vijver MJ, Chang HY. Revealing targeted therapy for human cancer by gene module maps. Cancer Research. 2008;68:369–378. doi: 10.1158/0008-5472.CAN-07-0382. [ DOI ] [ PubMed ] [ Google Scholar ]

- Zañudo JGT, Albert R. Cell fate reprogramming by control of intracellular network dynamics. PLOS Computational Biology. 2015;11:e1004193. doi: 10.1371/journal.pcbi.1004193. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- Zañudo JGT, Yang G, Albert R. Structure-based control of complex networks with nonlinear dynamics. PNAS. 2017;114:7234–7239. doi: 10.1073/pnas.1617387114. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

# eLife assessment

#### Roles

This important study develops a machine learning method to reveal hidden unknown functions and behaviors in gene regulatory networks by searching parameter space in an efficient way. Solid evidence is presented for the method, which should be of broad interest to anyone working in biology, as the ideas put forward by the authors extend beyond gene regulatory networks to reveal hidden functions in any complex system with many interacting parts.

# Reviewer #1 (Public Review):

#### Roles

Summary:

This paper suggests to apply intrinsically-motivated exploration for the discovery of robust goal states in gene regulatory networks.

Strengths:

The paper is well written. The biological motivation and the need for such methods are formulated extraordinarily well. The battery of experimental models is impressive.

Weaknesses:

(1) The proposed method is compared to the random search. That says little about the performance with regard to the true steady-state goal sets. The latter could be calculated at least for a few simple ODE (e.g., BIOMD0000000454, `Metabolic Control Analysis: Rereading Reder'). The experiment with 'oscillator circuits' may not be directly interpolated to the other models.

The lack of comparison to the ground truth goal set (attractors of ODE) from arbitrary initial conditions makes it hard to evaluate the true performance/contribution of the method. A part of the used models can be analyzed numerically using JAX, while there are models that can be analyzed analytically.

"...The true versatility of the GRN is unknown and can only be inferred through empirical exploration and proxy metrics....": one could perform a sensitivity analysis of the ODEs, identifying stable equilibria. That could provide a proxy for the ground truth 'versatility'.

(2) The proposed method is based on `Intrinsically Motivated Goal Exploration Processes with Automatic Curriculum Learning', which assumes state action trajectories [s_{t_0:t}, a_{t_0:t}], (2.1 Notations and Assumptions' in the IMGEP paper). However, the models used in the current work do not include external control actions, but rather only the initial conditions can be set. It is not clear from the methods whether IMGEP was adapted to this setting, and how the exploration policy was designed w/o actual time-dependent actions. What does "...generates candidate intervention parameters to achieve the current goal...."

mean considering that interventions 'Sets the initial state...' as explained in Table 2?

(3) Fig 2 shows the phase space for (ERK, RKIPP_RP) without mentioning the typical full scale of ERK, RKIPP_RP. It is unclear whether the path from (0, 0) to (~0.575, ~3.75) at t=1000 is significant on the typical scale of this phase space. is it significant on the typical scale of this phase space?

(4) Table 2:

(a) Where is 'effective intervention' used in the method?

(b) In my opinion 'controllability', 'trainability', and 'versatility' are different terms. If there correspondence is important I would suggest to extend/enhance the column "Proposed Isomorphism". otherwise, it may be confusing. I don't see how this table generalizes generalizes "concepts from dynamical complex systems and behavioral sciences under a common navigation task perspective".

# Reviewer #2 (Public Review):

#### Roles

Summary:

Etcheverry et al. present two computational frameworks for exploring the functional capabilities of gene regulatory networks (GRNs). The first is a framework based on intrinsically motivated exploration, here used to reveal the set of steady states achievable by a given gene regulatory network as a function of initial conditions. The second is a behaviorist framework, here used to assess the robustness of steady states to dynamical perturbations experienced along typical trajectories to those steady states. In Figs. 1-5, the authors convincingly show how these frameworks can explore and quantify the diversity of behaviors that can be displayed by GRNs. In Figs. 6-9, the authors present applications of their framework to the analysis and control of GRNs, but the support presented for their case studies is often incomplete.

Following revision, my overall perspective of the paper remains unchanged. The first half of the paper provides solid evidence to support an important conceptual framework. The evidence presented for the use cases in the latter half is incomplete; as the authors note, they are preliminary and meant to be built on in future work. I have included my first round comments below.

Strengths:

Overall, the paper presents an important development for exploring and understanding GRNs/dynamical systems broadly, with solid evidence supporting the first half of their paper in a narratively clear way.

The behaviorist point of view for robustness is potentially of interest to a broad community, and to my knowledge introduces novel considerations for defining robustness in the GRN context.

Some specific weaknesses, mostly concerning incomplete analyses in the second half of the paper:

(1) The analysis presented in Fig. 6 is exciting but preliminary. Are there other appropriate methods for constructing energy landscapes from dynamical trajectories in gene regulatory networks? How do the results in this particular case study compare to other GRNs studied in the paper?

Additionally, it is unclear whether the analysis presented in Fig. 6C is appropriate. In particular, if the pseudopotential landscapes are constructed from statistics of visited states along trajectories to the steady state, then the trajectories derived from dynamical perturbations do not only reflect the underlying pseudo-landscape of the GRN. Instead, they also include contributions from the perturbations themselves.

(2) In Fig. 7, I'm not sure how much is possible to take away from the results as given here, as they depend sensitively on the cohort of 432 (GRN, Z) pairs used. The comparison against random networks is well-motivated. However, as the authors note, comparison between organismal categories is more difficult due to low sample size; for instance, the "plant" and "slime mold" categories each only has 1 associated GRN. Additionally, the "n/a" category is difficult to interpret.

(3) In Fig. 8, it is unclear whether the behavioral catalog generated is important to the intervention design problem of moving a system in one attractor basin to another. The authors note that evolutionary searches or SGD could also be used to solve the problem. Is the analysis somehow enabled by the behavioral catalog in a way that is complementary to those methods? If not, comparison against those methods (or others e.g. optimal control) would strengthen the paper.

(4) The analysis presented in Fig. 9 also is preliminary. The authors note that there exist many algorithms for choosing/identifying the parameter values of a dynamical system that give rise to a desired time series. It would be a stronger result to compare their approach to more sophisticated methods, as opposed to random search and SGD. Other options from the recent literature include Bayesian techniques, sparse nonlinear regression techniques (e.g. SINDy), and evolutionary searches. The authors note that some methods require fine-tuning in order to be successful, but even so, it would be good to know the degree of fine-tuning which is necessary compared to their method. [second round: the authors have included a comparison against CMA-ES, an evolutionary algorithm]

# Author response

#### Roles

Collection date 2025.

The following is the authors’ response to the previous reviews.

Recommendations for the authors:

Reviewer #1 (Recommendations For The Authors):

My main concern is still in place. It is unclear whether the proposed method can find actual goal states, and as a result it is unclear what states it finds. Table S1 mentions the model BIOMD0000000454, which is a small metabolic pathway with known equations given in "Example One" in "Metabolic Control Analysis: Rereading Reder". In this model the goal states can be calculated analytically.

Regarding your statements below: I am not concerned that your method will be less efficient than random search (or any other search..) on small models, but I think it is important for the readers to have evidence that your method is able to discover true goal states at least in small networks, used in your study. You do show that your method scales to complex models. So, in my opinion, the missing part is to show that it is able to find true goal states.

"...For simple models whose true steady-state distribution can be derived numerically and/or analytically, it is very likely that their exploration will be much simpler and this is not where a lot of improvement over random search may be found, which explains our focus on more complex models..."

We thank you for your response and for your concerns on the lack of evidence that our method is able to re-discover the true goal states of simple models when these are known a priori. We acknowledge that adding these simple cases is useful for completeness. We did not include these simple models in our main study because in most cases a basic random search over the initial conditions will lead to the re-discovery of these goal states. For instance for the mentioned model BIOMD0000000454 described in the "Example One" from the "Metabolic Control Analysis: Rereading Reder" paper, several simplifying assumptions are made such that the system only has one steady state (x1=0.056, x2=0.769, x3=4.231) which can be found analytically as shown in the paper. In that simple case, this goal state is also straightforward to find with numerical simulation as any valid initial condition will converge to it.

To address the concerns of the reviewer, we propose to add an additional "sanity check" figure in the supplementary of the revised paper (Figure S4), as well as a “sanity check” subsection in the “Methods”, to present additional experiments made on simple models such as this one. The novel figure and subsection can be visualized on the paper’s interactive version available online https://developmentalsystems.org/curious-exploration-of-grn-competencies, and we plan to include them as such in the further revision. We have also included the full code to reproduce this sanity check as a ‘sanity_check.ipynb’ jupyter notebook in the github repository ( https://github.com/flowersteam/curious-exploration-of-grn-competencies/blob/main/notebooks/sanity_check.ipynb ).

In the novel figure S4-b, we show the results of our exploration pipeline on the suggested model BIOMD0000000454 as described in the "Example One" of the paper. These results provide evidence that the curiosity search is able to find back the correct unique goal state (x1=0.056, x2=0.769, x3=4.231), as expected.

We also include a second sanity check on BIOMD0000000341 which models the dynamics of beta-cell mass, insulin and glucose dynamics. This model has two stable fixed points representing physiological (B=300, I=10, G=100) and pathological (B=0, I=0, G=600) steady states, which are the known ground truth steady states as described in Figure 3 of the "A Model of b-Cell Mass, Insulin, and Glucose Kinetics: Pathways to Diabetes" paper. Again, as expected, curiosity search is able to find back those two steady states (Figure S4-a).

As stated in our previous answer, our main study focuses on more complex models that are not limited to one or few attractors that can easily be discovered with random initial conditions. Regarding the mentioned BIOMD0000000454, maybe something that has been confusing for the reviewer is that we indeed included it in our main study but, as specified in the caption of table S4, at the difference of what is done in the "example one" of the original paper, we let the metabolite concentrations y1,...,y5 evolve in time (instead of enforcing them as constants). When doing so, the resulting dynamics of the system are more complex and exhibit a spectrum of possible steady states (unknown a priori), which differ from the previous case with a single steady state. In that case, the new attractors are not analytically easy to find and the proposed curiosity search becomes interesting as it is able to uncover the distribution of possible steady states much more efficiently than a random search baseline, as shown in the new figures S4-c and S4-d.

We hope that these new results will address the reviewer’s concerns and provide evidence to the readers on the validity of the approach on simple networks.

eLife assessment

This important study develops a machine learning method to reveal hidden unknown functions and behavior in gene regulatory networks by searching parameter space in an efficient way. The evidence for some parts of the paper is still incomplete and needs systematic comparison to other methods and to the ground truth, but the work will be of broad interest to anyone working in biology of all stripes since the ideas reach beyond gene regulatory networks to revealing hidden functions in any complex system with many interacting parts.

We thank the editors and reviewers for their positive assessment and constructive suggestions. In our response, we acknowledge the importance of systematic comparison to other methods and to the ground truth, when available. However we also emphasize the challenges associated with evaluating such methods in the context of uncovering hidden behaviors in complex biological networks as the ground truth is often unknown. We hope that our explanations will clarify the potential of our approach in advancing the exploration of these systems.

Public Reviews:

Reviewer #1 (Public Review):

Summary: This paper suggests to apply intrinsically-motivated exploration for the discovery of robust goal states in gene regulatory networks.

Strengths:

The paper is well written. The biological motivation and the need for such methods are formulated extraordinarily well. The battery of experimental models is impressive.

We thank the reviewer for sharing interest in the research problem and for recognizing the strengths of our work.

Weaknesses:

(1) The proposed method is compared to the random search. That says little about the performance with regard to the true steady-state goal sets. The latter could be calculated at least for a few simple ODE (e.g., BIOMD0000000454, `Metabolic Control Analysis: Rereading Reder'). The experiment with 'oscillator circuits' may not be directly interpolated to the other models.

The lack of comparison to the ground truth goal set (attractors of ODE) from arbitrary initial conditions makes it hard to evaluate the true performance/contribution of the method. A part of the used models can be analyzed numerically using JAX, while there are models that can be analyzed analytically.

"...The true versatility of the GRN is unknown and can only be inferred through empirical exploration and proxy metrics....": one could perform a sensitivity analysis of the ODEs, identifying stable equilibria. That could provide a proxy for the ground truth 'versatility'.

We agree with the reviewer that one primary concern is to properly evaluate the effectiveness of the proposed method. However, as we move toward complex pathways, knowledge of the “true” steady-state goal sets is often unknown which is where the use of machine learning methods as the one we propose are particularly interesting (but challenging to evaluate).

For simple models whose true steady-state distribution can be derived numerically and/or analytically, it is very likely that their exploration will be much simpler and this is not where a lot of improvement over random search may be found, which explains our focus on more complex models. While we agree that it is still interesting to evaluate exploration methods on these simple models for checking their behavior, it is not clear how to scale this analysis to the targeted more complex systems.

For systems whose true steady state distribution cannot be derived analytically or numerically, we believe that random search is a pertinent baseline as it is commonly used in the literature to discover the attractors/trajectories of a biological network. For instance, Venkatachalapathy et al. [1] initialize stochastic simulations at multiple randomly sampled starting conditions (which is called a kinetic Monte Carlo-based method) to capture the steady states of a biological system. Similarly, Donzé et al. [29] use a Monte Carlo approach to compute the reachable set of a biological network «when the number of parameters is large and their uncertain range is not negligible». For the considered models, the true steady-state goal set is unknown, which is why we chose comparison with random search. We added a “Statistics” subsection in the Methods section providing additional details about the statistical analyses we perform between our method and the random search baseline.

(2) The proposed method is based on `Intrinsically Motivated Goal Exploration Processes with Automatic Curriculum Learning', which assumes state action trajectories [s_{t_0:t}, a_{t_0:t}], (2.1 Notations and Assumptions' in the IMGEP paper). However, the models used in the current work do not include external control actions, but rather only the initial conditions can be set. It is not clear from the methods whether IMGEP was adapted to this setting, and how the exploration policy was designed w/o actual time-dependent actions. What does "...generates candidate intervention parameters to achieve the current goal....", mean considering that interventions 'Sets the initial state...' as explained in Table 2?

We thank the reviewer for asking for clarification, as indeed the IMGEP methodology originates from developmental robotics scenarios which generally focus on the problem of robotic sequential decision-making, therefore assuming state action trajectories as presented in Forestier et al. [65]. However, in both cases, note that the IMGEP is responsible for sampling parameters which then govern the exploration of the dynamical system. In Forestier et al. [65], the IMGEP also only sets one vector at the start (denoted) which was specifying parameters of a movement (like the initial state of the GRN), which was then actually produced with dynamic motion primitives which are dynamical system equations similar to GRN ODEs, so the two systems are mathematically equivalent. More generally, while in our case the “intervention” of the IMGEP (denoted) only controls the initial state of the GRN, future work could consider more advanced sequential interventions simply by setting parameters of an action policy at the start which could be called during the GRN’s trajectory to sample control actions where would be the state of the GRN. In practice this would also require setting only one vector at the start, so it would remain the same exploration algorithm and only the space of parameters would change, which illustrates the generality of the approach.

(3) Fig 2 shows the phase space for (ERK, RKIPP_RP) without mentioning the typical full scale of ERK, RKIPP_RP. It is unclear whether the path from (0, 0) to (~0.575, ~3.75) at t=1000 is significant on the typical scale of this phase space. is it significant on the typical scale of this phase space?

The purpose of Figure 2 is to illustrate an example of GRN trajectory in transcriptional space, and to illustrate what “interventions” and “perturbations” can be in that context. To that end we have used the fixed initial conditions provided in the BIOMD0000000647, replicating Figure 5 of Cho et al. [56].

While we are not sure of what the reviewer means with “typical” scale of this phase space, we would like to point reviewer toward Figure 8 which shows examples of certain paths that indeed reach further point in the same phase space (up to ~10 in RKIPP_RP levels and ~300 in ERK levels). However, while the paths displayed in Figure 8 are possible (and were discovered with the IMGEP), note that they may be “rarer” to occur naturally in the sense that a large portion of the tested initial conditions with random search tend to converge toward smaller (ERK, RKIPP_RP) steady-state values similar to the ones displayed in Figure 2.

(4) Table 2:

a. Where is 'effective intervention' used in the method?

b. in my opinion 'controllability', 'trainability', and 'versatility' are different terms. If their correspondence is important I would suggest to extend/enhance the column "Proposed Isomorphism". otherwise, it may be confusing.

a) We thank the reviewer for pointing out that “effective intervention” is not explicitly used in the method. The idea here is that as we are exploring a complex dynamical system (here the GRN), some of the sampled interventions will be particularly effective at revealing novel unseen outcomes whereas others will fail to produce a qualitative change to the distribution of discovered outcomes. What we show in this paper, for instance in Figure 3a and Figure 4, is that the IMGEP method is particularly sample-efficient in finding those “effective interventions”, at least more than a random exploration. However we agree that the term “effective intervention” is ambiguous (does not say effective in what) and we have replaced it with “salient intervention” in the revised version.

b) We thank the reviewer for highlighting some confusing terms in our chosen vocabulary, and we have clarified those terms in the revised version. We agree that controllability/trainability and versatility are not exactly equivalent concepts, as controllability/trainability typically refers to the amount to which a system is externally controllable/trainable whereas versatility typically refers to the inherent adaptability or diversity of behaviors that a system can exhibit in response to inputs or conditions. However, they are both measuring the extent of states that can be reached by the system under a distribution of stimuli/conditions, whether natural conditions or engineered ones, which is why we believe that their correspondence is relevant.

I don't see how this table generalizes "concepts from dynamical complex systems and behavioral sciences under a common navigation task perspective".

We have replaced the verb “generalize” with “investigate” in the revised version.

Reviewer #2 (Public Review):

Summary:

Etcheverry et al. present two computational frameworks for exploring the functional capabilities of gene regulatory networks (GRNs). The first is a framework based on intrinsically-motivated exploration, here used to reveal the set of steady states achievable by a given gene regulatory network as a function of initial conditions. The second is a behaviorist framework, here used to assess the robustness of steady states to dynamical perturbations experienced along typical trajectories to those steady states. In Figs. 1-5, the authors convincingly show how these frameworks can explore and quantify the diversity of behaviors that can be displayed by GRNs. In Figs. 6-9, the authors present applications of their framework to the analysis and control of GRNs, but the support presented for their case studies is often incomplete.

Strengths:

Overall, the paper presents an important development for exploring and understanding GRNs/dynamical systems broadly, with solid evidence supporting the first half of their paper in a narratively clear way.

The behaviorist point of view for robustness is potentially of interest to a broad community, and to my knowledge introduces novel considerations for defining robustness in the GRN context.

We thank the reviewer for recognizing the strengths and novelty of the proposed experimental framework for exploring and understanding GRNs, and complex dynamical systems more generally. We agree that the results presented in the section “Possible Reuses of the Behavioral Catalog and Framework” (Fig 6-9) can be seen as incomplete along certain aspects, which we tried to make as explicit as possible throughout the paper, and why we explicitly state that these are “preliminary experiments”. Despite the discussed limitations, we believe that these experiments are still very useful to illustrate the variety of potential use-cases in which the community could benefit from such computational methods and experimental framework, and build on for future work.

Some specific weaknesses, mostly concerning incomplete analyses in the second half of the paper:

(1) The analysis presented in Fig. 6 is exciting but preliminary. Are there other appropriate methods for constructing energy landscapes from dynamical trajectories in gene regulatory networks? How do the results in this particular case study compare to other GRNs studied in the paper?

We are not aware of other methods than the one proposed by Venkatachalapathy et al. [1] for constructing an energy landscape given an input set of recorded dynamical trajectories, although it might indeed be the case. We want to emphasize that any of such methods would anyway depend on the input set of trajectories, and should therefore benefit from a set that is more representative of the diversity of behaviors that can be achieved by the GRN, which is why we believe the results presented in Figure 6 are interesting. As the IMGEP was able to find a higher diversity of reachable goal states (and corresponding trajectories) for many of the studied GRNs, we believe that similar effects should be observable when constructing the energy landscapes for these GRN models, with the discovery of additional or wider “valleys” of reachable steady states.

Additionally, it is unclear whether the analysis presented in Fig. 6C is appropriate. In particular, if the pseudopotential landscapes are constructed from statistics of visited states along trajectories to the steady state, then the trajectories derived from dynamical perturbations do not only reflect the underlying pseudo-landscape of the GRN. Instead, they also include contributions from the perturbations themselves.

We agree that the landscape displayed Fig. 6C integrates contributions from the perturbations on the GRN’s behavior, and that it can shape the landscape in various ways, for instance affecting the paths that are accessible, the shape/depth of certain valleys, etc. But we believe that qualitatively or quantitatively analyzing the effect of these perturbations on the landscape is precisely what is interesting here: it might help (1) understand how a system respond to a range of perturbations and to visualize which behaviors are robust to those perturbations, (2) design better strategies for manipulating those systems to produce certain behaviors

(2) In Fig. 7, I'm not sure how much is possible to take away from the results as given here, as they depend sensitively on the cohort of 432 (GRN, Z) pairs used. The comparison against random networks is well-motivated. However, as the authors note, comparison between organismal categories is more difficult due to low sample size; for instance, the "plant" and "slime mold" categories each only have 1 associated GRN. Additionally, the "n/a" category is difficult to interpret.

We acknowledge that this part is speculative as stated in the paper: “the surveyed database is relatively small with respect to the wealth of available models and biological pathways, so we can hardly claim that these results represent the true distribution of competencies across these organism categories”. However, when further data is available, the same methodology can be reused and we believe that the resulting statistical analyses could be very informative to compare organismal (or other) categories.

(3) In Fig. 8, it is unclear whether the behavioral catalog generated is important to the intervention design problem of moving a system from one attractor basin to another. The authors note that evolutionary searches or SGD could also be used to solve the problem. Is the analysis somehow enabled by the behavioral catalog in a way that is complementary to those methods? If not, comparison against those methods (or others e.g. optimal control) would strengthen the paper.

We thank the reviewer for asking to clarify this point, which might not be clearly explained in the paper. Here the behavioral catalog is indeed used in a complementary way to the optimization method, by identifying a representative set of reachable attractors which are then used to define the optimization problem. For instance here, thanks to the catalog, we (1) were able to identify a “disease” region and several possible reachable states in that region and (2) use several of these states as starting points of our optimization problem, where we want to find a single intervention that can successfully and robustly reset all those points, as illustrated in Figure 8. Please note that given this problem formulation, a simple random search was used as an optimization strategy. When we mention more advanced techniques such as EA or SGD, it is to say that they might be more efficient optimizers than random search. However, we agree that in many cases optimizing directly will not work if starting from random or bad initial guess, and this even with EA or SGD. In that case the discovered behavioral catalog can be useful to better initialize this local search and make it more efficient/useful, akin to what is done in Figure 9.

(4) The analysis presented in Fig. 9 also is preliminary. The authors note that there exist many algorithms for choosing/identifying the parameter values of a dynamical system that give rise to a desired time-series. It would be a stronger result to compare their approach to more sophisticated methods, as opposed to random search and SGD. Other options from the recent literature include Bayesian techniques, sparse nonlinear regression techniques (e.g. SINDy), and evolutionary searches. The authors note that some methods require fine-tuning in order to be successful, but even so, it would be good to know the degree of fine-tuning which is necessary compared to their method.

We agree that the analysis presented in Figure 9 is preliminary, and thank the reviewer for the suggestion. We would first like to refer to other papers from the ML literature that have more thoroughly analyzed this issue, such as Colas et al. [74] and Pugh et al. [34], and shown the interest of diversity-driven strategies as promising alternatives. Additionally, as suggested by the reviewer, we added an additional comparison to the CMA-ES algorithm in the revised version in order to complete our analysis. CMA-ES is an evolutionary algorithm which is self-adaptive in the optimization steps and that is known to be better suited than SGD to escape local minimas when the number of parameters is not too high (here we only have 15 parameters). However, our results showed that while CMA-ES explores more the solution space at the beginning of optimization than SGD does, it also ultimately converges into a local minima similarly to SGD. The best solution converges toward a constant signal (of the target b) but fails to maintain the target oscillations, similar to the solutions discovered by gradient descent. We tried this for a few hyperparameters (init mean and std) but always found similar results. We have updated the figure 9 image and caption, as well as descriptive text, to include these novel results in the revised version. We also added a reference to the CMA-ES paper in the citations.

Reviewer #1 (Recommendations For The Authors):

I would suggest to conduct a more rigor analysis of the performance by estimating/approximating the ground truth robust goal sets in important GRNs.

Also, the use of terminology from different disciplines can be improved. Please see my comments above. Specifically, the connection between controllability in dynamical control systems and versatility used in this paper is unclear.

We hope to have addressed the reviewer's concerns in our previous answers.

Reviewer #2 (Recommendations For The Authors):

Fig 4b: I'm not sure if DBSCAN is the appropriate method to use here, as the visual focus on the core elements of the clusters downplays the full convex hull of the points that random sampling achieves in Z space. An analysis based on convex hulls or the ball-coverage from Fig. 3b would presumably generate plots that were more similar between random sampling and curiosity search. If the goal is to highlight redundancy/non-linearity in the mapping between Z and I, another approach might be to simply bin Z-space in a grid, or to use a clustering algorithm that is less stringent about core/noise distinctions.

We thank the reviewer for the suggestion. This plot is intended to convey the reader an understanding of why a method that uniformly samples goals in Z (what the IMGEP is doing), is more efficient than a method that uniformly samples parameters in I (what the random search is doing), in systems for which there is high redundancy/non-linearity in the mapping between I and Z. We agree that binning the Z-space in a grid and counting the number of achieved bins is a way to quantitatively measure this, which is by the way very close to what we do in Figure 3 for measuring the achieved diversity. We believe however that the clustering and coloring provides additional intuitions on why this is the case: it illustrates that large regions of the intervention space map to small regions in the outcome space and vice versa.

Additional changes in the revised version:

We added a sentence in the Methods section as well as in the caption of Table S1 providing additional details about the way we simulate the biological models from the BioModels website

We fixed a wrong reference to Figure 4 in the Methods “Sensitivity measure” subsection with reference to Figure 5.

# Associated Data

This section collects any data citations, data availability statements, or supplementary materials included in this article.

## Supplementary Materials

## Data Availability Statement

Source code is available on GitHub (copy archived at Etcheverry et al., 2024 ). It contains experimental data and an executable notebook version of the paper to reproduce all paper figures. It also contains additional step-by-step tutorials to reproduce results from scratch for Figures 4, 6 and 8 and Figure 9 , as well as the codebase to reproduce the whole experimental campaign. All our codebase is open-source under MIT License. The ODE models we use in this work are

## Bibliography

- {{cite key="Sanz_Ezquerro_et_al__2017" text="Sanz-Ezquerro et al., 2017"}}
- {{cite key="Balleza_et_al__2008" text="Balleza et al., 2008"}}
- {{cite key="Huang_et_al__2005" text="Huang et al., 2005"}}
- {{cite key="Davidson_2010" text="Davidson, 2010"}}
- {{cite key="Peter_and_Davidson_2011" text="Peter and Davidson, 2011"}}
- {{cite key="Tusscher_and_Hogeweg_2011" text="Tusscher and Hogeweg, 2011"}}
- {{cite key="Kim_and_Sayama_2018" text="Kim and Sayama, 2018"}}
- {{cite key="Srivastava_2021" text="Srivastava, 2021"}}
- {{cite key="Singh_et_al__2018" text="Singh et al., 2018"}}
- {{cite key="Qin_et_al__2019" text="Qin et al., 2019"}}
- {{cite key="Fazilaty_et_al__2019" text="Fazilaty et al., 2019"}}
- {{cite key="Davies_and_Levin_2022" text="Davies and Levin, 2022"}}
- {{cite key="Toda_et_al__2018" text="Toda et al., 2018"}}
- {{cite key="Toda_et_al__2020" text="Toda et al., 2020"}}
- {{cite key="Ho_and_Morsut_2021" text="Ho and Morsut, 2021"}}
- {{cite key="Santorelli_et_al__2019" text="Santorelli et al., 2019"}}
- {{cite key="Jong_2002" text="Jong, 2002"}}
- {{cite key="Schlitt_and_Brazma_2007" text="Schlitt and Brazma, 2007"}}
- {{cite key="Fetrow_and_Babbitt_2018" text="Fetrow and Babbitt, 2018"}}
- {{cite key="Vela_2019" text="Vela, 2019"}}
- {{cite key="Glont_2018" text="Glont, 2018"}}
- {{cite key="Malik_Sheriff_et_al__2020" text="Malik-Sheriff et al., 2020"}}
- {{cite key="Kauffman_1993" text="Kauffman, 1993"}}
- {{cite key="Kauffman_1995" text="Kauffman, 1995"}}
- {{cite key="Abramson_and_Levin_2021" text="Abramson and Levin, 2021"}}
- {{cite key="Levin_2016" text="Levin, 2016"}}
- {{cite key="Dodig_Crnkovic_2022" text="Dodig-Crnkovic, 2022"}}
- {{cite key="Katz_et_al__2018" text="Katz et al., 2018"}}
- {{cite key="Csermely_et_al__2020" text="Csermely et al., 2020"}}
- {{cite key="Fields_and_Levin_2022" text="Fields and Levin, 2022"}}
- {{cite key="Watson_et_al__2010" text="Watson et al., 2010"}}
- {{cite key="Mathews_et_al__2023" text="Mathews et al., 2023"}}
- {{cite key="Lagasse_and_Levin_2023" text="Lagasse and Levin, 2023"}}
- {{cite key="Clawson_and_Levin_2023" text="Clawson and Levin, 2023"}}
- {{cite key="Krist_et_al__2021" text="Krist et al., 2021"}}
- {{cite key="Hanczyc_et_al__2011" text="Hanczyc et al., 2011"}}
- {{cite key="Rosenblueth_et_al__1943" text="Rosenblueth et al., 1943"}}
- {{cite key="Bongard_and_Levin_2021" text="Bongard and Levin, 2021"}}
- {{cite key="Levin_2022" text="Levin, 2022"}}
- {{cite key="Lyon_2006" text="Lyon, 2006"}}
- {{cite key="Barandiaran_and_Moreno_2006" text="Barandiaran and Moreno, 2006"}}
- {{cite key="Lengeler_2000" text="Lengeler, 2000"}}
- {{cite key="McGivern_2020" text="McGivern, 2020"}}
- {{cite key="Levin_2023b" text="Levin, 2023b"}}
- {{cite key="Pezzulo_and_Levin_2015" text="Pezzulo and Levin, 2015"}}
- {{cite key="Pezzulo_and_Levin_2016" text="Pezzulo and Levin, 2016"}}
- {{cite key="Wong_et_al__2008" text="Wong et al., 2008"}}
- {{cite key="Samuel_et_al__2018" text="Samuel et al., 2018"}}
- {{cite key="Baum_2007" text="Baum, 2007"}}
- {{cite key="Lobo_et_al__2014" text="Lobo et al., 2014"}}
- {{cite key="Stucki_1979" text="Stucki, 1979"}}
- {{cite key="Ingalls_2004" text="Ingalls, 2004"}}
- {{cite key="Ingalls_2008" text="Ingalls, 2008"}}
- {{cite key="Dang_et_al__2011" text="Dang et al., 2011"}}
- {{cite key="Rozum_and_Albert_2022" text="Rozum and Albert, 2022"}}
- {{cite key="Steinway_et_al__2015" text="Steinway et al., 2015"}}
- {{cite key="Albert_2015" text="Albert, 2015"}}
- {{cite key="Fontanals_et_al__2020" text="Fontanals et al., 2020"}}
- {{cite key="Murrugarra_et_al__2016" text="Murrugarra et al., 2016"}}
- {{cite key="Choo_et_al__2018" text="Choo et al., 2018"}}
- {{cite key="Choo_et_al__2019" text="Choo et al., 2019"}}
- {{cite key="Paladugu_et_al__2006" text="Paladugu et al., 2006"}}
- {{cite key="Noman_et_al__2015" text="Noman et al., 2015"}}
- {{cite key="Hiscock_2019" text="Hiscock, 2019"}}
- {{cite key="Shen_et_al__2021" text="Shen et al., 2021"}}
- {{cite key="Camacho_et_al__2018" text="Camacho et al., 2018"}}
- {{cite key="Volk_et_al__2020" text="Volk et al., 2020"}}
- {{cite key="Kitano_2007a" text="Kitano, 2007a"}}
- {{cite key="Manicka_and_Levin_2019" text="Manicka and Levin, 2019"}}
- {{cite key="Biswas_et_al__2021" text="Biswas et al., 2021"}}
- {{cite key="Biswas_et_al__2023" text="Biswas et al., 2023"}}
- {{cite key="Baranes_and_Oudeyer_2013" text="Baranes and Oudeyer, 2013"}}
- {{cite key="Forestier_et_al__2022" text="Forestier et al., 2022"}}
- {{cite key="Grizou_et_al__2020" text="Grizou et al., 2020"}}
- {{cite key="Falk_et_al__2024" text="Falk et al., 2024"}}
- {{cite key="Reinke_et_al__2020" text="Reinke et al., 2020"}}
- {{cite key="Etcheverry_et_al__2020" text="Etcheverry et al., 2020"}}
- {{cite key="Hamon_et_al__2024" text="Hamon et al., 2024"}}
- {{cite key="Kitano_2007b" text="Kitano, 2007b"}}
- {{cite key="Barkoulas_2015" text="Barkoulas, 2015"}}
- {{cite key="Ingolia_2004" text="Ingolia, 2004"}}
- {{cite key="Ma_et_al__2006" text="Ma et al., 2006"}}
- {{cite key="Deutscher_et_al__2006" text="Deutscher et al., 2006"}}
- {{cite key="Dassow_et_al__2000" text="Dassow et al., 2000"}}
- {{cite key="Lehman_and_Stanley_2011" text="Lehman and Stanley, 2011"}}
- {{cite key="Kwang_Hyun_et_al__2003" text="Kwang-Hyun et al., 2003"}}
- {{cite key="McInnes_et_al__2017" text="McInnes et al., 2017"}}
- {{cite key="Lehman_and_Stanley_2008" text="Lehman and Stanley, 2008"}}
- {{cite key="Cully_et_al__2015" text="Cully et al., 2015"}}
- {{cite key="Pugh_et_al__2016" text="Pugh et al., 2016"}}
- {{cite key="Doncieux_et_al__2019" text="Doncieux et al., 2019"}}
- {{cite key="Benureau_2015" text="Benureau, 2015"}}
- {{cite key="Bell_and_Gilan_2020" text="Bell and Gilan, 2020"}}
- {{cite key="Rizk_et_al__2009" text="Rizk et al., 2009"}}
- {{cite key="Walcott_1996" text="Walcott, 1996"}}
- {{cite key="Luschi_et_al__2001" text="Luschi et al., 2001"}}
- {{cite key="Bisch_Knaden_and_Wehner_2001" text="Bisch-Knaden and Wehner, 2001"}}
- {{cite key="Abramson_1994" text="Abramson, 1994"}}
- {{cite key="Li_and_Wang_2013" text="Li and Wang, 2013"}}
- {{cite key="Li_and_Wang_2014" text="Li and Wang, 2014"}}
