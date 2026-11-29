---
title: "Open Problems in Synthetic Multicellularity , Preprints"
year: "2024"
doi: "10.20944/preprints202407.1896.v1"
source_format: "markdown"
source_path: "levin_archive\papers\2024SoleOpenProblemsInSyntheticMulticellularityPreprints.md"
quality: "ok"
quality_reasons: ""
---

# Open Problems in Synthetic Multicellularity , Preprints

## Abstract

Multicellularity is one of the major evolutionary transitions, and its rise provided the ingredients for the emergence of a biosphere inhabited by complex organisms. Over the last decades, the potential for bioengineering multicellular systems has been instrumental in interrogating nature and exploring novel paths to regeneration, disease, cognition, and behaviour. Here, we provide a list of open problems that encapsulate many of the ongoing and future challenges in the field and suggest conceptual approaches that may facilitate progress.

### Complex multicellularity is linked with expanded specialized metabolite production in microorganisms

### Overcoming key challenges in the evolutionary transition to multicellularity

### Direct benefits are not necessary for the evolution of multicellularity

- Multicellular systems

- Synthetic biology

- Evolution of Multicellularity and Cell Type Diversification

## Introduction

Life forms in our biosphere fall into two categories: unicellular (UC) and multicellular (MC). UC organisms act independently, dealing with their environments autonomously, while MC organisms consist of various cell types with division of labor and cooperation 1 , 2 . UC complexity is energetically favourable, involving simple replication and minimal life cycles. MC systems exhibit complex traits like developmental programs, self-maintenance, and spatial patterns 3 .

Experimental and comparative methods have traditionally helped the study of MC, while theoretical models and the revolutionary tools provided by molecular phylogenetics 4 , 5 , 6 . These studies have revealed unexpected insights concerning the tempo and mode of MC change and the role played by dynamical patterning modules 7 , 8 . However, thinking at the organism level beyond structural patterns, MC also includes other phenomena, such as movement or cognition, both relevant to our understanding of MC evolution. This paper considers the potential insights provided by synthetic alternatives based on diverse approaches to build cellular assemblies, from microbial consortia on a Petri Dish or cell clusters to organoids and living bots. Some examples are displayed in Fig. 1 , with three examples from biology (first column) and several synthetic MC case studies with different levels of complexity. Here complexity is not defined in rigorous terms and several quantitative measures have been defined 9 , and specific choices are usually tied to the nature of the system under consideration.

These case studies include three natural examples (left column) of patterns and processes associated with hierarchical and emergent mechanisms and evolutionary dynamics. A classic example of a top-down mechanism in morphogenesis is the formation of gradients and stripes in Drosophila ( a Data from the FlyEx database). These processes can be approached by ( b ) a synthetic band-pass filter using engineered E. coli 138 (image courtesy of Ron Weiss), ( c ) the generation of multiple coexisting cell fates 73 (image courtesy of Michael Elowitz) and ( d ) programmable symmetry breaking-induced structure formation (from ref. 78 , image courtesy of Wendell Lim). Morphogenetic processes are spatially organized through multiscale feedback loops shaping embryos ( e ; image courtesy of James Sharpe). Synthetic counterparts of the underlying emergent phenomena include ( f ) kidney organoid development, ( g ) Turing-like branching morphogenesis of bacteria ( g , h ) the development of Anthrobots. The simplest, aneural metazoans are exemplified by Placozoans (image courtesy of Sebastian R. Najle, CRG) ( i ), while evolved cell assemblies emerge under synthetic selection mechanisms, including cell-cell adhesion to escape from predators ( j ; adapted from ref. 12 . with permission), yeast MC aggregates ( k ; adapted from ref. 156 , with permission) and Xenobots ( l ). The latter were obtained through a combination of in silico evolutionary algorithms and bioengineering.

The first two rows are related to hierarchical and emergent mechanisms of pattern generation 10 . These correspond to top-down (predictable) versus bottom-up (emergent) mechanisms, respectively, and both are relevant to our understanding (and engineering) of MC systems. Programmable MC synthetic systems shown in Fig. 1 (b–d) include gradient-forming microbial consortia and multistable cell fates. On the other hand, many crucial developmental processes shaping embryos (Fig. 1 e) include emergent phenomena captured by some synthetic MC systems, including organoids, branching bacterial populations and Anthrobots (Fig. 1 f-h). Finally, the third row showcases the use of evolutionary strategies in the design of MC assemblies. The challenge here is to generate simple synthetic organisms, such as Placozoans (Fig. 1 i). Successful evolution in vitro of simple multicellular systems 11 , 12 has been achieved (Fig. 1 j, k) and in silico evolutionary algorithms have been used to design reconfigurable organisms 13 , 14 .

Multicellular complexity is a tale of multiple scales, and understanding its origins, universal properties, and contingencies inevitably calls for an interdisciplinary picture in which theory has played a crucial role. As pointed out by the late Brian Goodwin 15 , the traditional, reductionist approach to the problem led to an inadequate view of the nature of organisms. Additionally, feedback loops connecting different levels (such as genes, gene networks and cell-cell interactions) are deeply constrained by the laws governing pattern formation 16 , 17 . This includes symmetry breaking 18 , the structure of attractor landscapes 19 , 20 or collective properties 21 , 22 . Synthetic alternatives 23 provide a unique opportunity of dissecting MC complexity 24 , 25 . Importantly, they allow the study of emergent form, function, and levels of autonomy and agency without an explicit evolutionary history 14 . Unlike traditional biological model systems, sculpted by aeons of selection, synthetic organisms allow us to observe the plasticity of life’s agential materials as they solve new problems 26 , 27 . Adaptive structure and behaviour arise in real-time in novel configurations not previously tested by evolution.

The early days of synthetic biology were primarily dominated by modifying microorganisms, which have become the perfect chassis to build complex cellular circuits capable of sensing and reacting to their environments in complex ways. On the other hand, stem cell technology and new cell culture methods have made it possible to reach new complexity levels associated with tissue or even organs 28 , 29 . Because of their relevance in bioengineering and potential biomedical impact, organoids have emerged as a unique opportunity for the study of diseases and as a complement to animal models. Finally, engineering behaviour, motion and self-repair in embodied, motile living systems have provided unexpected insights 30 , 31 .

In most case studies, the complexity of synthetic living agents is achieved through a combination of design and self-organization. Far from standard engineering, synthetic MC exploits intrinsic properties of living matter and offers opportunities for predictable design based on computational modelling and evolution in silico. Sometimes, the design principles depart from both natural and human-designed solutions. The current landscape of synthetic MC systems can be roughly decomposed into three (partially overlapping) classes:

- 1. Synthetic multicellular circuits. This class involves cellular circuits that have been modified or introduced through genetic engineering within living cells, typically used as a chassis 32 , 33 , 34 , 35 , 36 . Many designs within this domain rely on a modular approach to circuit complexity based on standard combinatorial circuit design 37 , 38 , 39 . Cellular consortia have been used as MC implementations of all kinds of simple responses, from combining Boolean gates 40 , 41 , 42 , 43 to pattern formation 44 , 45 . These designs involve strains interacting through chemical signals propagating in a liquid medium or diffusing over short distances on an agar plate.

Synthetic multicellular circuits. This class involves cellular circuits that have been modified or introduced through genetic engineering within living cells, typically used as a chassis 32 , 33 , 34 , 35 , 36 . Many designs within this domain rely on a modular approach to circuit complexity based on standard combinatorial circuit design 37 , 38 , 39 . Cellular consortia have been used as MC implementations of all kinds of simple responses, from combining Boolean gates 40 , 41 , 42 , 43 to pattern formation 44 , 45 . These designs involve strains interacting through chemical signals propagating in a liquid medium or diffusing over short distances on an agar plate.

- 2. Programmable synthetic assemblies. The next step towards engineering MC systems exploits the predictable properties displayed by adhesion-driven spatial morphodynamics. Again, this bottom-up engineering allows predicting (i. e. programming) the outcome of the final spatial structure. It was early understood that cell sorting due to different adhesion energies could easily explain the self-organized aggregation of a set of randomly mixed cells 46 , 47 . Despite the self-organized nature of the process, it is possible to make some predictions concerning the spatial arrangements at steady state.

Programmable synthetic assemblies. The next step towards engineering MC systems exploits the predictable properties displayed by adhesion-driven spatial morphodynamics. Again, this bottom-up engineering allows predicting (i. e. programming) the outcome of the final spatial structure. It was early understood that cell sorting due to different adhesion energies could easily explain the self-organized aggregation of a set of randomly mixed cells 46 , 47 . Despite the self-organized nature of the process, it is possible to make some predictions concerning the spatial arrangements at steady state.

- 3. Synthetic morphology and agential materials. One way of moving beyond cell-level engineering involves considering cell collectives as agential materials . These systems exhibit emergent properties at the system level that cannot be understood in terms of the properties of the constituents (genes and cells). This approach takes advantage of higher-order properties of embodied living matter (such as memory, context-sensitive navigation of problem spaces and homeostasis) to perform computations and design morphologies beyond the bottom-up principles of synthetic biology 26 , 48 . This class includes organoids and biobots. The latter can be defined as a fully biological agent designed and engineered to perform specific tasks. It is created using living cells, often through computational models that guide their self-organization and assembly into functional structures. Unlike traditional robots, biobots are entirely composed of biological material and can move, adapt, and interact with their environment with some degree of autonomy.

Synthetic morphology and agential materials. One way of moving beyond cell-level engineering involves considering cell collectives as agential materials . These systems exhibit emergent properties at the system level that cannot be understood in terms of the properties of the constituents (genes and cells). This approach takes advantage of higher-order properties of embodied living matter (such as memory, context-sensitive navigation of problem spaces and homeostasis) to perform computations and design morphologies beyond the bottom-up principles of synthetic biology 26 , 48 . This class includes organoids and biobots. The latter can be defined as a fully biological agent designed and engineered to perform specific tasks. It is created using living cells, often through computational models that guide their self-organization and assembly into functional structures. Unlike traditional robots, biobots are entirely composed of biological material and can move, adapt, and interact with their environment with some degree of autonomy.

## Synthetic multicellular classes

The three domains listed above have contributed to a new wave of exploring biological complexity and interrogating the principles of living systems. They have also provided a great source for novel biomedical research and applications. While some constraints need to be addressed (such as the limits to organoid size), some engineered constructs have revealed unique properties that question some old assumptions concerning the nature of computation or agency. The following section summarises each class’s key features before defining our challenges and open questions.

While standard engineering design has exploited inert matter, bioengineering constructs are made of molecular and cellular substrates tied to living structures (or their components). What is different? If we compare with physical systems, physicist John Hopfield argued that what makes biology different is its potential to perform computations 49 . More precisely, biological agents that navigate their environments searching for resources (and thus involving purpose) “compute” incoming information (internal and external) and respond to it in adaptive ways. However, this general connection should not be seen as a claim that cells are machines 50 . In particular, the distinction between hardware and software that characterizes computer architectures is largely blurred when dealing with living agents.

The first (but incomplete) layer to approach this problem from synthetic biology involves building logic circuits, including a whole array of logic gates, oscillators, band-pass filters, sensing-reacting networks and even sophisticated circuits capable of making decisions, such as targeting and killing cancer cells 51 , 52 , 53 , 54 , 55 . Complex dynamical states (such as critical states) have also been engineered 56 . Some of these examples, associated with UC implementations, are depicted on the left lower wall in Fig. 2 a., where a space of synthetic biology designs has been depicted. Some case studies from nature, such as protozoans and biofilms, have also been included. They are indicated as small spheres, but a more nuanced view should display them as a more extended domain since they span a broad range of agencies. In this space, one axis introduces the main target of most designs: computational complexity, which describes the diversity of computational tasks performed by each circuit design. A second axis weights the relative role played by interactions between different engineered strains. Moving up, MC designs are represented by swarms 57 , learning consortia 58 , or MC computation 59 . Some examples, such as synthetic swarms, still need to be implemented. In all these examples, cell populations live in a well-mixed medium.

Engineering cells at the gene level have provided a broad range of simple computational circuits, including both unicellular (UC) and multicellular (MC) designs. In ( a ), a biocomputation space involving implementations based on consortia is shown. Here, the locations are relative to each other. We use three axes in this space: agency, computational complexity and the diversity of network interactions among cells. The bottom left of this cube includes several implementations that use a unicellular chassis, whereas MC consortia are found close to the right wall (grey area). Some designs, such as flip-flop memory devices 100 or learning systems 58 , are obtained using a microbial consortium. However, computational designs can depart from nature and engineering, as shown by synthetic Distributed Computation models 41 , 43 , 63 . An illustration is provided in ( b , c ). In ( b ), a single-cell implementation of a multiplexer circuit (MUX), along with the truth table (left) and the corresponding combinatorial circuit (right). A simpler two-cell MUX is shown in ( c ) and involves much simpler circuits and reusable parts; notice that the two cells are not connected.

As the field advanced, a limitation in engineered design predictability became evident. Circuit design complexity in cells often causes cross-talk: a transcription factor linking genes disrupts other processes. This “wiring problem” arises from the evolved nature of cellular circuits, differing from standard designs due to natural selection and reuse of parts 60 . This is particularly relevant when comparing computers and living systems regarding hardware and software separation. In living systems, modularity and integration are intertwined. Experiments in evolutionary computation highlight this difference 61 : in silico evolved circuits perform better and are more reliable than human-made ones, though more challenging to understand.

To address this, a standard approach isolates circuit modules within cellular circuitry, and modularisation has become a design principle 62 . However, a different MC design allows a combinatorial approach, differing from traditional engineering 41 , 63 . We will use this approach to illustrate the potential for non-standard solutions within bioengineered agents. This uses distributed computation logic, creating a cell library with minimal engineering and no connections, producing an OR logic output 63 . Figure 2 b–c illustrates this with a three-input, one-output multiplexer. While the UC design (b) requires several wires to connect the different genes, an MC alternative (c) shows that very simple, reusable constructs can be engineered within two cells, both including a GFP reporter gene and not connected to each other through communication signals. If one of the reporters is expressed, we take the system’s response as one ("ON”), whereas if none does, the output is zero ("OFF”).

We have skipped the third axis of our space in Fig. 2 a. It is labelled as “agency” and reconnects us with Hopfield’s conjecture about the nature of living systems. Within the context of cells, agency refers to their ability to sense, respond to, and adapt to their environment through autonomous processes 64 , 65 , 66 . They expend effort to attain specific preferred states, using different degrees of problem-solving competency, learning, and active inference to resist perturbations and autonomously project their actions into new problem spaces. Living systems display agency, and we situate synthetic UC designs on the left wall since the individual agency is not modified by adding an extra genetic construct. Instead, complex circuits generated using cellular consortia (grey area) lack this property due to their disconnected nature and their special implementation, which requires all cellular components to perform the computation but not the interaction as a system with their environments. To incorporate this feature within synthetic MC systems, we must expand the reach of standard biocomputation designs. In this context, a pluralist stance, known as polycomputation 31 , suggests that living organisms harness various forms of information processing across different scales and contexts to control their development, behaviour, and adaptation. As discussed in the next sections, the embodied nature of MC complexity facilitates such multiscale processing, sometimes in unexpected directions.

Developing complex multicellular agents requires two crucial features: (1) a mechanism to generate cellular diversity and (2) a predictable spatial organization that allows coherent system-level responses. Increasing cell types displays an evolutionary trend: with the rise of animals, the number of different cellular phenotypes has increased 67 , 68 . The current understanding of generating different cell states is grounded on the concept of attractors 69 , 70 . By using simple models of gene-gene interactions, it is possible to show that different stable expression states are accessible from different initial conditions. Small two-gene cross-inhibitory networks have achieved this 71 , and synthetic implementations exist 72 . But only recently has it been possible to design a circuit that displays many different states 73 , see Box 1 .

How can we build MC systems with a spatial organization that can be predicted from the basic units (genes, molecules and cells) and their interactions? Getting closer to organs, organisms, and embryos implies introducing several extra layers of complexity, and the mapping between these components and the system-level properties is known to be highly nonlinear (Box 2 ). In other words, the nonlinear dynamics connecting gene network states with the unfolding of cell-cell interactions is far from trivial. This is particularly true with growing systems, where even the boundary conditions change through development. However, there is a domain of predictability given by engineering strategies that exploit some hierarchical cell-cell interactions. The best candidate, which has a long tradition within embryology and theoretical biology, is based on combining adhesion molecules.

Adhesion dynamic and the associated cell displacements occur via energy minimisation 46 , 74 . A model can be easily defined by a cell population on a discrete lattice. Cell states (cell types or engineered strains) are indicated as σ n ∈ {0, 1, 2, . . . } and cells can move to neighbouring sites. To illustrate how the model works, consider a three-state example: two cell types plus empty space, to be indicated as σ 1 , σ 2 and σ 0 , respectively.

Different cells have different adhesion strengths. These are defined by means of an adhesion matrix \({\bf{{\mathcal{W}}}}\) :

As defined, we have: ω ( a , b ) = ω ( b , a ), and ω ( σ 0 , σ 0 ) = 0. An energy function \({\mathcal{H}}\) that is defined for each lattice site μ i. e.:

where Γ μ is the set defined by the nearest neighbours of a cell in position μ each of which occupies a position η , and has a defined state σ η . If we try to swap one cell to one of its nearest locations, we first determine the new energy \({\mathcal{H}}^{\prime}\) using the same expression. The energy difference between the original and the chosen location is \(\Delta {\mathcal{H}}={\mathcal{H}}^{\prime} -{{\mathcal{H}}}^{* }\) . The probability associated to this is given by the so-called Boltzmann rule:

where the parameter T is a noise factor tuning the degree of randomness associated to our model. The Boltzmann factor \({e}^{\Delta {\mathcal{H}}/T}\) acts in such a way that if \(\Delta {\mathcal{H}}=0\) , the probability of swapping is 1/2. For small T , the probability of swapping rapidly increases when \(\Delta {\mathcal{H}} \,>\, 0\) , whereas is very small when \(\Delta {\mathcal{H}} \,<\, 0\) . The relative weights of the matrix elements induce a hierarchy that allows to predict the kinds of patterns that can result from a given engineering design associated to adhesion properties (see 75 for details).

This simple microscopic set of rules provides the causal framework that explains re-aggregation experiments, as shown in the sequence of Fig. 3 a–c displaying a set of dissociated cells (two types of retinal cells) evolves to a segregated structure 76 . Following these basic principles, orthogonal cell adhesion toolboxes have been designed to exploit the weight hierarchy, leading to synthetic programmable morphologies 77 , 78 . Furthermore, using a stochastic recombinase genetic switch allows programmable symmetry breaking and commitment to downstream cell fates 79 . This synthetic induction of SB could be an important step towards inducing differentiation in organoids.

Spatial self-organization (SO) rules associated with cell-cell nonlinear interactions are responsible for SO phenomena such as re-aggregation of tissues ( a – c ) due to differential adhesion (image adapted from ref. 76 ). This SO rule is part of the processes shaping MC embodied complexity, captured in ( d ) using a 3D space for natural (dark spheres) and engineered or artificially evolved multicellular systems (light spheres). Each system is located in terms of its relative positions, not in quantitative terms. Here, the three axes include ( a ) spatial complexity (how different cells are distributed over space), ( b ) developmental complexity (the relative relevance of self-organization and hierarchy participates in the building of the agent) and ( c ) computational complexity axis. The latter aims to capture the complexity of the computational decision-making actions displayed by each system. The current synthetic MC designs occupy the left corner, where synthetic circuits (dark grey) and embodied systems (light grey) are highlighted. A large void on the right reminds us of the large gap between current achievements and the natural counterparts of MC complexity.

The predictable nature of these designs faces challenges when dealing with the reality of more complex cellular aggregates and developmental processes. Along with symmetry breaking, population growth and the role played by physical forces beyond differential adhesion need to be considered, as well as intrinsic properties of cells and tissues as agential materials 26 .

Natural MC development relies on multiple cellular states expressed by the same genotype. Mathematically, these states correspond to different attractors (stable equilibria) of the dynamical system describing the behaviour of relevant genes. These attractors coexist for specific parameter values, making the system multistable. This is similar to the content-addressable memory in Hopfield networks, where attractors represent distinct information patterns the neural network converges to based on its initial state 157 . This associative memory is analogous to the differentiation trajectories in MC systems during development. A common circuit module leading to bistable cellular fates is the mutual inhibition circuit, where two proteins inhibit each other’s expression:

Here, A and B are the concentrations of the main regulators of the two cellular states (usually transcription factors, TFs), normalized to their repression thresholds. The first two terms represent basal and regulated gene expression, while the third term is linear protein decay. This model exhibits two coexisting equilibria, where one transcription factor is practically absent (if α ≪ β ), determining the associated cell fate 158 .

The number of cell fates in the mutual inhibition circuit described above scales linearly with the number of cellular components, as each new transcription factor adds only one extra state where only that factor is present. Supra-linear scalability requires multiple transcription factors, complex DNA promoter regions and intricate regulatory architecture. A simpler solution is using dimerization among circuit proteins for mutual inhibition 73 . In this case, heterodimers sequester monomers, which activate gene expression as homodimers:

This model shows scalability, with interaction terms included in the last term. Stability analysis and experiments with zinc-finger TFs and unique dimerization domains demonstrate that mixed fixed points with multiple TFs can be stable in large parameter spaces 73 .

### Box 2 Multicellularity, irreducible complexity and the genotype-phenotype mapping

The absence of a simple theory for the evolution of biological complexity is tied to the nonlinear nature of the genotype-phenotype mapping. Such mapping is mediated by several networks associated with different levels of organismal complexity. To illustrate this concept, let us start with a (single cell) gene network, where the expression level of a set of genes, { x i }, i = 1, . . . , n , can be described by 159 :

where ω i j ∈ W defines the interaction matrix and δ j the decay (degradation) rates. Gene networks display emergent patterns in the architecture of the underlying attractors \({X}_{k}^{* }\) = ( \({x}_{1}^{* },...,{x}_{n}^{* }\) ) k , obtained from the condition d x i / d t = 0. The properties of the attractor landscape emerge from the nature of bifurcations associated with the nonlinear dynamical equations and are, in particular, dependent on the density of connections 69 . Spatial patterns can be generated, for example, by expanding the previous dynamics over a MC system. The new set defines a discrete version of a tissue:

where the terms on the right-hand side are associated with gene-gene interaction (as defined in the previous equation), passive diffusion between concentrations in the μ -the cell and its q i nearest cell neighbours (with a rate D i , with Γ i indicating the set of nearest cells) and decay terms, respectively 159 , 160 , 161 . Introducing spatial degrees of freedom expands the possibilities of phenotypic complexity due to the reaction-diffusion couplings. Space allows further emergent patterns relevant to morphogenesis, from spatial gradients and oscillation-driven somitogenesis to symmetry-breaking instabilities 18 , 162 , 163 and noise-induced phenomena 164 . How is the landscape of spatial patterns Φ (our phenotypes) connected to the space W of gene wiring networks? This mapping can be expressed as a function Ω,

and has been systematically studied for some special pattern-forming models 165 , 166 . Connectivity thresholds give an example of the implications of the GPM nonlinearity: once a critical value is reached, all possible spatial patterns are accessible 167 . The nonlinearity of this mapping goes far beyond gene regulatory network (GRN) wiring diagrams when growth and pattern formation occur together. These morphodynamic processes add additional layers of nonlinearity to the GPM 10 . The upper layers of this organismal complexity hierarchy deal with behaviour and cognition. For neural agents, this means another network, where variables are neuron activity and threshold-like propagation dynamics, along with learning and memory. Classic formulations of these networks follow sets of nonlinear coupled equations:

In this picture (which is a simplified one), the matrix of couplings J i j , which would be affected by genetics, development and the interaction with the environment. However, even without neurons, learning and memory are possible in physical networks 168 , 169 , and in cells and tissues as living materials 26 . Finally, to address agency, embodied interactions among different networks need to be considered 170 . In summary, the GPM is a multilayer network structure 171 that connects organismal complexity across scales, each one involving emergent properties, each one irreducible to the properties of the lower layers.

The predictable nature of the previous examples becomes less reliable as we move towards complex MC systems, from organs to full organisms. The lack of predictability is due to the nonlinear nature of the genotype-phenotype mapping (see Box 2 ). In a formal fashion, it is a mapping Ω between the space of genotypes \({\mathcal{G}}\) and the space of (possible) phenotypes Φ :

In a nutshell, while the nature of adhesion rules allows programmable designs, living agents are the result of developmental programs that require growth and self-organisation, as well as regeneration, reproduction and behaviour. The information at the level of genes and gene-gene interactions will typically be incomplete in explaining the next complexity layers because the phenotype is not only the result of open-loop emergent complexity, but of directed navigation of anatomical morphospace guided by perception-action loops and setpoints encoded in bioelectrical, biochemical, and biomechanical properties. One crucial but traditionally ignored aspect is the presence of agency, i.e., the capacity for goal-directed changes to one’s self and the environment 27 , 80 . Agency itself is not only a general feature of life but also a multiscale property, because living organisms are composed of numerous layers of overlapping cooperating and competing agents which distort the option landscape for their parts and provide abstraction layers of competent subroutines for the systems they in turn comprise (?). Two synthetic counterparts to these MC agents are discussed here: organoids and living robots.

One successful implementation of embodied MC systems is provided by organoids, representing the last part of a timeline starting from re-aggregation experiments 81 , 82 . In a nutshell, organoids are in vitro tissue-engineered cell models that can behave as miniature versions of the full-fledged organs they represent. Along with the self-organised component of their development 83 , we need to use adult stem cells or pluripotent stem cells. The latter, in particular, have been exploited to generate different organoids, bringing the right conditions for a given set of cell types to emerge and get together. Afterwards, cell-cell interactions, both in signalling and mechanic forces, take control of morphodynamics.

Stem cell engineering has been used to study gene circuits and physical cues in morphogenesis. One particularly groundbreaking work was the self-organized emergence of optic cup organoids, later followed by brain organoids with regional identities using soluble compounds 83 . In all these cases, one major challenge is reproducibility, making organoids scalable and closer to their reference organs, and generating vascular or neural networks for realistic contexts. It is worth noting that improvements in the field have benefited from the emulation of native tissue properties like stiffness and geometry. Similar results in whole embryo models, known as gastruloids, reveal symmetry-breaking mechanisms and axis formation in models of early embryogenesis 84 , 85 .

The previous case studies lack two critical components of MC complexity. One is the order for free resulting from intrinsic system properties, which allow the material to exploit its nested multiscale competency. Secondly, two innovations were required for the rise of cognitive complexity in metazoans: movement and sight 86 . Movement is likely a precondition for the rise of the first multicellular cognitive agents 87 , 88 . Perhaps not surprisingly, it has been also suggested that these new classes of MC agents emerged around the Cambrian explosion with the rise of predators and associative learning 89 , 90 , 91 , 92 . Along with sensors, it allows the existence of behavioural patterns. Can these nontrivial features be implemented in engineered MC agents? Are the synthetic designs necessarily grounded in engineered gene networks or signalling circuits?

Biology features problem-solving at each level of organisation—a kind of agential material with agendas, homeostatic loops, and the ability to maximize or minimize specific goal states with various degrees of robustness despite novel circumstances. This is well-known in neuroscience, where the CNS provides a learning interface that allows simple stimuli, such as reward and punishment, to drive complex internal rearrangements that the trainer could not achieve via micromanaging the molecular details. Numerous examples of learning 93 , problem-solving, and optimization in biological systems such as molecular networks, cells, and tissues represent highly tractable targets for engineering top-down. The previously discussed examples cannot incorporate many aspects of agency we can find in the living world. The gap in the space of Fig. 2 a is a reminder that designed computational circuits and programmable spheroids impose some restrictions on the behavioural repertoire of these constructs. There is a twilight zone that requires extra features capable of exploiting the intrinsic agential properties of cells and tissues.

A novel approach to the previous questions that provides one way to explore the voids in these spaces is provided by Xenobots 13 and Anthrobots 94 , which show that endogenous functional capacities can be reached with no genetic editing or synthetic circuits. Xenobots are constructed from the skin and heart cells of the African clawed frog ( Xenopus laevis ). These choices allow them to move in predictable ways, pushing objects and working collectively (although their learning capacity and ability to achieve specific ends is only beginning to be investigated). Moreover, because of the chosen cells, they have self-repair properties. Importantly, they were designed using an evolutionary optimization algorithm that explored the space of soft physical shapes that could crawl in (a virtual) space. The optimal shapes were then sculpted in living tissue using microsurgery 13 , 14 . Anthrobots, on the other hand, are self-constructed moving spheroids obtained out of human lung cells that allow cilia-driven propulsion. By contrast to Xenobots, they require no evolutionary algorithms, manual sculpting, or embryonic tissues. Instead, they grow and self-organize into three-dimensional, living structures. Through precise biological and chemical cues, the cells naturally assemble into functional forms that can move and interact with their environment.

In both cases, instead of implementing desired functionality explicitly with transcriptional circuits, these living robots featured no genetic editing or synthetic circuits. Their capabilities, such as group reproduction, repair of neural wounds, etc., are endogenous and novel functions controlled by behaviour-shaping, not bottom-up engineering.

Regenerating and developing systems offer numerous examples of biological systems navigating the anatomical morphospace to solve novel problems. This capacity is a highly tractable set of built-in software modules accessible to the bioengineer, in addition to the specific pathways and molecules that are usually targeted. More recently, it has been claimed that living tissue can be understood (and efficiently controlled) as an agential material—a substrate with its own competencies and agendas in transcriptional, anatomical and physiological problem spaces that can be manipulated using the tools of behaviour science, not only biochemistry 95 . Indeed, work to understand the policies by which the homeodynamic set points scale, from the humble metabolic goals of single cells to the dynamic maintenance of grandiose construction projects such as regenerating limbs, has led to new approaches to combat the failure of this scaling, in the form of cancer 96 , 97 .

The three classes of synthetic MC systems reveal a very wide space of possibilities for further exploration. On one hand, the combinatorial nature of genetic circuits and programmable adhesion hierarchies provides a potential source of logic functionalities that can be combined with other features, particularly embodied architectures. On the other hand, the realization that key aspects of agency can be available for free, both in living tissues and in engineered biobots, reveals some unexpected properties of living matter that could be exploited to understand evolutionary constraints to the evolution of MC forms 15 , 16 , 98 while pushing the boundaries of the possible. In the next section, we propose several open problems regarding this potential for synthetic multicellularity.

## Open problems

The suggestion that there is a universal toolkit defining a finite set of dynamical patterning modules 8 could be studied within the synthetic MC framework. The programmable design of MC aggregates using adhesion molecules and symmetry-breaking mechanisms 79 would be one example within this validation of the theory. The advantages provided by scalable generation of cell types 73 and that can recapitulate the Waddington landscape concept 99 , combined with using other developmental modules (introducing polarity or dynamic oscillations), could lead to a taxonomy of possible embodied designs.

Current synthetic designs dealing with memory circuits rely on the standard approach of electronic switches. Synthetic flip-flops have been implemented using MC consortia 100 , and theoretical models have shown how learning could be implemented using MC consortia 58 . Can we move beyond these standard metaphors? It has been shown that learning in living systems can occur without a neural substrate 93 and that GRNs and pathways can learn with no genetic changes needed 101 , 102 . Moreover, memory can also be mediated by electrical, rather than biochemical, signals, as shown recently in bacterial biofilms 103 . Learning can also be implemented at the global regulatory network level to interpret the nonlinear high-dimensional projection of time-dependent external signals by intracellular recurrent networks of genes and proteins 104 , 105 . New MC constructs using organoids or biobots could benefit from memory enhancements grounded in these novel views.

One dominant form of intelligent behaviour that rules the biosphere outside standard brains is based on collective intelligence (CI). In general terms, it refers to the enhanced capacity that emerges from the collective interactions among agents in a group, resulting in solutions that cannot be explained in terms of single individual actions. Insect societies provide the standard example 106 , 107 , 108 , 109 . It has been conjectured that the conceptual basis for CI can be translated into synthetic CI counterparts 57 . Moreover, electrical transmission of information in biofilms has shown the unexpected potential 110 , 111 that reminds us of some general principles of neuronal tissue dynamics 112 . In recent years, collective intelligence has been recognized as a general principle in agential MC systems beyond animal societies 22 . Moreover, it has been pointed out that multicellular organisms and social insect colonies share fundamental common organizing principles 113 . Could we use synthetic MC designs to explore this connection? Can we exploit general information-sharing and processing principles in MC agents to build novel forms of embodied CI?

Recent advances in microfabrication are allowing the development of precision neuroengineering methods through which neurons in in vitro cultures can be connected to one another in pre-designed ways 114 . These advances are revealing, for instance, the importance of modularity in the emerging activity of neural networks 115 , and pave the way for the design of prescribed collective activity in neuronal assemblies. Can they inspire the development of augmented embodied agents to expand the cognitive potential of spheroids, organoids or Xenobots? One obvious possibility is to follow the path of standard synthetic circuit design on a new scale: instead of using single cells as a chassis for engineered circuits, use whole cell assemblies as the chassis for engineered cell types carrying computational circuits.

One challenge for synthetic MC designs is the design and development of complex assemblies that can be considered simple forms of organisms, developing from single cells in predictable ways and able to self-replicate themselves. Theoretical and computational models 113 , 116 , have shown that a discrete set of life cycles seems possible. What kind of life cycles can be obtained from synthetic designs? A minimal synthetic design should include the growth of a whole assembly from a single cell and the potential for some cells in the assembly to leave it by detaching from other cells, which should then be able to repeat the growth process. A successful example of such a synthetic counterpart of a life cycle is provided by the snowflake yeast model system 11 , a strain was been engineered to form groups via aggregation or via clonal development, and then evolved over many generations 117 . The experiments and models give support of clonal development favouring selection at the group rather than the cellular level. Anthrobots, on the other hand, also possess some key components for such a goal: they develop in a predictable way from single stem cells, complete their developmental path into a multicellular spheroid (with variable size), display phenotypic traits (associated with a variable shape), and display simple behavioural patterns including the ability to heal neural wounds. Xenobots, on the other hand, can display a remarkable (and once again, unexpected) property of organismality: self-reproduction 118 : the Xenobot autonomously constructs copies of itself using available materials in its environment. Is this an indication that there are multiple paths to build autonomous organisms and their life cycles? Further insight concerning the rise of synthetic MC systems is provided by and ecological scaffolding framework in which MC emerges after cells modify the environment that later becomes the scaffold giving rise to MC individuality 119 .

The organ level of organization is a missing component of current theories of organismality. Although they are identified as discrete modules within animal bodies, we do not have a systems-level theory that provides predictable insights concerning their expected agency, number, nature and embedding within systems 75 , 120 . One possible path towards a better understanding of these mesoscale structures would be the synthesis of novel organs. A proof of concept would require building a stable, self-maintaining structure within a model organism and being able to perform a given functionality. Some inspiration in this context can come from the developmental processes leading to nest construction in social insects 121 , 122 , 123 , where self-organization, broken symmetries and specialised parts emerge (and are maintained and regenerated) out of swarm intelligence.

Current and future synthetic biology applications in the biomedical context often involve single UC agents as potential carriers. One major field of research involves the study of synthetic microbes used to repair dysbiotic microbiomes 124 , 125 or even terraforming extant ecosystems 126 , 127 . In all these cases, we deal with the holobiont: an organism that contains other organisms, defining an ecological unit 128 . However, ongoing research reveals that we might need to expand this towards how MC agents can also interact with a context defined by tissues, organs or another organism. This includes the repair behaviour displayed by Anthrobots 94 and the swimming microrobots made out of algae and coated with nanoparticles, used to deliver drugs directly to metastatic lung tumours 129 . Could MC agents persistently coexist (maintaining their individuality) with tissues and organs within organisms, defining a new class of synthetic holobionts?

Work in minimal animals such as C. elegans has shown that sophisticated experience-dependent behaviour, such as salt attraction or repulsion depending on previous cultivation conditions 130 , 131 , is encoded by small protein circuits in a single synapse 132 . This multiscale simplicity level encourages designing similarly complex behaviours in synthetic minimal animals. Moreover, the study of basal cognition opens new avenues to define behaviour 133 . Robots have been extensively used to study the evolution of adaptive behaviour 134 , 135 An interesting avenue could be to use Xenobots to study fossil behaviour 136 as represented by the tracks or burrows of ancient animals, which has been studied using robot models 137 . Could living robots with different levels of behavioural complexity recapitulate the taxonomy of fossil traces and help understand their origins?

A generic problem, namely, to what extent the predictability of the MC designs is feasible, remains to be addressed 138 , 139 . Most synthetic systems, from UC to MC, are built to live under in vitro conditions, and those used to target tissues or organs are used as a chassis for an isolated design that is largely disconnected from the rest of the cellular circuitry. In this context, one central topic within the study of how MC evolves concerns the constraints imposed by organismality on individual cells and their agential nature 140 , 141 . What kind of trade-offs are involved in the evolution of MC individuals? One fascinating concept, also to be addressed by synthetic biology, is the presence of a complexity drain , i.e. a loss of functional diversity at the cellular level as functional demands are transferred to the higher MC level 142 . The dream of understanding this hierarchical complexity under a top-down view, in ways close to standard engineering 143 might be limited by the non-standard, tangled nature of cellular circuits and the presence of emergent phenomena. Although emergence is on our side in many ways 24 , shaping organoids and allowing behaviour out of form, we lack a general picture of the limits of what can be predicted. The voids within the spaces shown in Figs. 2 and 3 are a reminder of the difficulties associated with building MC complexity from scratch without the natural developmental context. Perhaps we must accept that we cannot engineer the way we did so far with passive materials, micromanaging everything from the bottom up. We must collaborate with the materials and take advantage of their basal cognition.

## Discussion

What determines the intrinsic complexity of organisms and developmental paths? Morphological complexity results from a highly non-linear mapping between genotype and phenotype 144 . In this context, self-organization processes beyond the gene level must be considered when dealing with tissue, organ and organismal complexity. In this perspective paper, we have examined the problem of multicellularity under the light of its synthetic counterparts. We have used a broad range of model systems to achieve this goal, including engineered microbial consortia, organoids, and biorobots (Xenobots and Anthrobots). However, the list is not exhaustive, and we have not included some fascinating case studies, such as slime moulds, which occupy an intermediate position at the boundaries between cellular and multicellular systems 145 , 146 . Similarly, Physarum polycephalum , another slime mould, is a giant multinucleated but unicellular protist that exhibits multicellular-like traits associated with its morphological complexity 147 . They are a good reminder that much needs to be explored in terms of the deep connections between UC and MC spaces.

A universal outcome of self-organization is the presence of emergent properties, i.e., qualitative properties exhibited by a system that results from interactions between units but that cannot be reduced to the properties of those units. Recent theoretical and experimental studies have shown that inspiration from the physics of phase transitions might help to deal with these emergent properties and their universal patterns 148 , 149 , 150 . The growing ambitions of bioengineering towards creating artificial macroscopic systems face dealing with emergent patterns, emergent (primitive) cognition and their scalability. All in all, we have a real world where our goal of designing increasingly complex cell assemblies is challenged by the underlying nonlinearities that connect genotypes and phenotypes. Figure 4 summarises these difficulties using a metaphor: Waddington’s Demon. This hypothetical creature is inspired by the famous Laplace’s Demon, proposed by Pierre-Simon Laplace, capable of knowing the precise location and momentum of every atom in the universe. This information could predict the past and future of every particle, demonstrating a deterministic universe where the future is entirely predictable given complete knowledge of the present. Waddington’s demon, on the other hand, using all the available molecular information at the cellular and subcellular scales, tries to predict the outcome of all the microscopic interactions, but now failing to succeed due to the emergent nature of multicellular systems. The uncertainties of this mapping might be reduced by the presence of constraints 16 , 17 and the universal properties associated with pattern-forming mechanisms 8 . In this context, theoretical and computational models help us test the different levels of uncertainty and how they depend on the presence of modularity and hierarchy 151 , 152 , 153 .

One major challenge for synthetic multicellular designs is associated with the lack of predictability that would be in place if the genotype-phenotype map were simple and different scales reducible to lower-level entities. Here we depict the “Waddington demon'': an idealized entity trying to predict higher-scale structures (organs, embryos or organisms) from the observable microscopic dynamics (genes, gene interactions and early developmental states). This cartoon summarizes the difficulties in predicting multicellular complexity, both within developmental biology and in bioengineering. Because of emergent phenomena, such a prediction might be difficult to achieve unless we use the right scale, ignoring the details on the lower levels (drawing by R. Solé).

Is the emergent nature of MC complexity a sharp obstacle to our understanding of how cells self-organize into tissues, organs or even organisms? Perhaps not. Although predicting precise properties of a given layer in the MC hierarchy from lower-level information might be very difficult or even impossible, some universal features might come to our help. The presence of a set of basic building blocks of developmental complexity, as defined by the developmental toolkit 8 points to a potentially limited repertoire of possibilities, matching the pervasive character of evolutionary convergence 154 , 155 . Some structural properties of MC complexity might also be universal, including three layers in embryonic development or fundamental body symmetries. Our synthetic alternative to the natural world might be useful to determine if these commonalities (as well as the forbidden solutions) are due to contingencies, optimality or inevitable emergence.

Synthetic biology, stem cell-derived organoids, and the synthesis of living robots allow us to interrogate nature in novel ways, explicitly considering emergent properties that allow experimental validation of hypotheses and formulating models that deal with self-organization and agency. These tools can collectively bridge the gap between cellular- and tissue/organ-level biological models, resulting in a more realistic, functionally meaningful representation of the in vivo tissue spatial structures and the interactions between the cellular and extracellular environments. Organoid designs offer a unique opportunity to analyse the nature of emergence and the limits imposed by context and self-organization on the generative potential of bioengineering, while Xenobots and Anthrobots are the front layers that will help us understand complex biology at the organismal level, from development to behaviour. All the lessons obtained by answering the open problems discussed above will be instrumental to understanding the evolution of complexity and they will also allow the development of new ways to deal with health and disease beyond the molecular and cellular scales. Agential interventions could be used to learn about the state of tissues or to execute repairs.

## References

- Knoll, A. H. The multiple origins of complex multicellularity. Annu Rev. Earth Planetary Sci. 39 , 217–239 2011. Article CAS Google Scholar

Knoll, A. H. The multiple origins of complex multicellularity. Annu Rev. Earth Planetary Sci. 39 , 217–239 2011.

Article CAS Google Scholar

- Grosberg, R. K. & Strathmann, R. R. The evolution of multicellularity: a minor major transition? Annu. Rev. Ecol. Evol. Syst. 38 , 621–654 2007. Article Google Scholar

Grosberg, R. K. & Strathmann, R. R. The evolution of multicellularity: a minor major transition? Annu. Rev. Ecol. Evol. Syst. 38 , 621–654 2007.

Article Google Scholar

- Levin, M. The computational boundary of a “self”: developmental bioelectricity drives multicellularity and scale-free cognition. Front Psychol. 10 , 2688 2019. Article PubMed PubMed Central Google Scholar

Levin, M. The computational boundary of a “self”: developmental bioelectricity drives multicellularity and scale-free cognition. Front Psychol. 10 , 2688 2019.

Article PubMed PubMed Central Google Scholar

- Ruiz-Trillo, I. et al. The origins of multicellularity: a multi-taxon genome initiative. Trend Genetics 23 , 113–118 2007. Article CAS Google Scholar

Ruiz-Trillo, I. et al. The origins of multicellularity: a multi-taxon genome initiative. Trend Genetics 23 , 113–118 2007.

Article CAS Google Scholar

- Ruiz-Trillo, I. & Nedelcu, A. M. Evolutionary Transitions to Multicellular Life: Principles and Mechanisms 1st edn, vol. 489 {{cite key="Springer_2015" text="Springer, 2015"}}.

Ruiz-Trillo, I. & Nedelcu, A. M. Evolutionary Transitions to Multicellular Life: Principles and Mechanisms 1st edn, vol. 489 {{cite key="Springer_2015" text="Springer, 2015"}}.

- Sebé-Pedrós, A., Degnan, B. M. & Ruiz-Trillo, I. The origin of metazoa: a unicellular perspective. Nat. Rev. Genetics 18 , 498–512 2017. Article PubMed Google Scholar

Sebé-Pedrós, A., Degnan, B. M. & Ruiz-Trillo, I. The origin of metazoa: a unicellular perspective. Nat. Rev. Genetics 18 , 498–512 2017.

Article PubMed Google Scholar

- Newman, S. A. & Bhat, R. Dynamical patterning modules: a “pattern language” for development and evolution of multicellular form. Int. J. Dev. Biol. 53 , 693 2009. Article CAS PubMed Google Scholar

Newman, S. A. & Bhat, R. Dynamical patterning modules: a “pattern language” for development and evolution of multicellular form. Int. J. Dev. Biol. 53 , 693 2009.

Article CAS PubMed Google Scholar

- Newman, S. A. Physico-genetic determinants in the evolution of development. Science 338 , 217–219 2012. Article CAS PubMed Google Scholar

Newman, S. A. Physico-genetic determinants in the evolution of development. Science 338 , 217–219 2012.

Article CAS PubMed Google Scholar

- Lloyd, S. Measures of complexity: a nonexhaustive list. IEEE Control Syst. Magaz. 21 , 7–8 2001. Article Google Scholar

Lloyd, S. Measures of complexity: a nonexhaustive list. IEEE Control Syst. Magaz. 21 , 7–8 2001.

Article Google Scholar

- Salazar-Ciudad, I., Newman, S. & Solé, R. Phenotypic and dynamical transitions in model genetic networks i. emergence of patterns and genotype-phenotype relationships. Evol. Dev. 3 , 84–94 2001. Article CAS PubMed Google Scholar

Salazar-Ciudad, I., Newman, S. & Solé, R. Phenotypic and dynamical transitions in model genetic networks i. emergence of patterns and genotype-phenotype relationships. Evol. Dev. 3 , 84–94 2001.

Article CAS PubMed Google Scholar

- Ratcliff, W. C., Denison, R. F., Borrello, M. & Travisano, M. Experimental evolution of multicellularity. Proc. Natl Acad. Sci. USA 109 , 1595–1600 2012. Article CAS PubMed PubMed Central Google Scholar

Ratcliff, W. C., Denison, R. F., Borrello, M. & Travisano, M. Experimental evolution of multicellularity. Proc. Natl Acad. Sci. USA 109 , 1595–1600 2012.

Article CAS PubMed PubMed Central Google Scholar

- Herron, M. D. et al. De novo origins of multicellularity in response to predation. Sci. Rep. 9 , 2328 2019. Article PubMed PubMed Central Google Scholar

Herron, M. D. et al. De novo origins of multicellularity in response to predation. Sci. Rep. 9 , 2328 2019.

Article PubMed PubMed Central Google Scholar

- Kriegman, S., Blackiston, D., Levin, M. & Bongard, J. A scalable pipeline for designing reconfigurable organisms. Proc. Natl Acad. Sci. USA 117 , 1853–1859 2020. Article CAS PubMed PubMed Central Google Scholar

Kriegman, S., Blackiston, D., Levin, M. & Bongard, J. A scalable pipeline for designing reconfigurable organisms. Proc. Natl Acad. Sci. USA 117 , 1853–1859 2020.

Article CAS PubMed PubMed Central Google Scholar

- Blackiston, D., Kriegman, S., Bongard, J. & Levin, M. Biological robots: perspectives on an emerging interdisciplinary field. Soft Robotics 10 , 674–686 2023. Article PubMed PubMed Central Google Scholar

Blackiston, D., Kriegman, S., Bongard, J. & Levin, M. Biological robots: perspectives on an emerging interdisciplinary field. Soft Robotics 10 , 674–686 2023.

Article PubMed PubMed Central Google Scholar

- Goodwin, B. How the Leopard Changed its Spots: The Evolution of Complexity , Reprint ed, Vol. 276 Princeton University {{cite key="Press_2001" text="Press, 2001"}}.

Goodwin, B. How the Leopard Changed its Spots: The Evolution of Complexity , Reprint ed, Vol. 276 Princeton University {{cite key="Press_2001" text="Press, 2001"}}.

- Alberch, P. The logic of monsters: evidence for internal constraint in development and evolution. Geobios 22 , 21–57 1989. Article Google Scholar

Alberch, P. The logic of monsters: evidence for internal constraint in development and evolution. Geobios 22 , 21–57 1989.

Article Google Scholar

- Alberch, P. From genes to phenotype: dynamical systems and evolvability. Genetica 84 , 5–11 1991. Article CAS PubMed Google Scholar

Alberch, P. From genes to phenotype: dynamical systems and evolvability. Genetica 84 , 5–11 1991.

Article CAS PubMed Google Scholar

- Turing, A. M. The chemical basis of morphogenesis. Bull. Math. Biol. 52 , 153–197 1990. Article CAS PubMed Google Scholar

Turing, A. M. The chemical basis of morphogenesis. Bull. Math. Biol. 52 , 153–197 1990.

Article CAS PubMed Google Scholar

- Huang, S. The molecular and mathematical basis of Waddington’s epigenetic landscape: a framework for post-Darwinian biology? Bioessays 34 , 149–157 2012. Article CAS PubMed Google Scholar

Huang, S. The molecular and mathematical basis of Waddington’s epigenetic landscape: a framework for post-Darwinian biology? Bioessays 34 , 149–157 2012.

Article CAS PubMed Google Scholar

- Furusawa, C. & Kaneko, K. Origin of complexity in multicellular organisms. Phys. Rev. Lett. 84 , 6130 2000. Article CAS PubMed Google Scholar

Furusawa, C. & Kaneko, K. Origin of complexity in multicellular organisms. Phys. Rev. Lett. 84 , 6130 2000.

Article CAS PubMed Google Scholar

- Nadell, C. D. et al. Cutting through the complexity of cell collectives. Proc. R. Soc. B Biol. Sci. 280 , 20122770 2013. Article Google Scholar

Nadell, C. D. et al. Cutting through the complexity of cell collectives. Proc. R. Soc. B Biol. Sci. 280 , 20122770 2013.

Article Google Scholar

- McMillen, P. & Levin, M. Collective intelligence: A unifying concept for integrating biology across scales and substrates. Communi. Biol. 7 , 378 2024. Article Google Scholar

McMillen, P. & Levin, M. Collective intelligence: A unifying concept for integrating biology across scales and substrates. Communi. Biol. 7 , 378 2024.

Article Google Scholar

- Solé, R. Synthetic transitions: towards a new synthesis. Philo. Trans. R. Soc. B Biological Sciences 371 , 20150438 2016. Article Google Scholar

Solé, R. Synthetic transitions: towards a new synthesis. Philo. Trans. R. Soc. B Biological Sciences 371 , 20150438 2016.

Article Google Scholar

- Ebrahimkhani, M. R. & Ebisuya, M. Synthetic developmental biology: build and control multicellular systems. Cur. Opin. Chem. Biol. 52 , 9–15 2019. Article CAS Google Scholar

Ebrahimkhani, M. R. & Ebisuya, M. Synthetic developmental biology: build and control multicellular systems. Cur. Opin. Chem. Biol. 52 , 9–15 2019.

Article CAS Google Scholar

- Martínez-Ara, G., Stapornwongkul, K. S. & Ebisuya, M. Scaling up complexity in synthetic developmental biology. Science 378 , 864–868 2022. Article PubMed Google Scholar

Martínez-Ara, G., Stapornwongkul, K. S. & Ebisuya, M. Scaling up complexity in synthetic developmental biology. Science 378 , 864–868 2022.

Article PubMed Google Scholar

- Davies, J. & Levin, M. Synthetic morphology with agential materials. Nat. Rev. Bioeng. 1 , 46–59 2023. Article CAS Google Scholar

Davies, J. & Levin, M. Synthetic morphology with agential materials. Nat. Rev. Bioeng. 1 , 46–59 2023.

Article CAS Google Scholar

- Levin, M. Darwin’s agential materials: evolutionary implications of multiscale competency in developmental biology. Cell. Mol. Life Sci. 80 , 142 2023.

Levin, M. Darwin’s agential materials: evolutionary implications of multiscale competency in developmental biology. Cell. Mol. Life Sci. 80 , 142 2023.

- Kamm, R. D. & Bashir, R. Creating living cellular machines. Annal. Biomed. Eng. 42 , 445–459 2013. Article Google Scholar

Kamm, R. D. & Bashir, R. Creating living cellular machines. Annal. Biomed. Eng. 42 , 445–459 2013.

Article Google Scholar

- Kamm, R. D. et al. Perspective: The promise of multi-cellular engineered living systems. APL Bioeng. 2 , 040901 2018.

Kamm, R. D. et al. Perspective: The promise of multi-cellular engineered living systems. APL Bioeng. 2 , 040901 2018.

- Bongard, J. & Levin, M. Living things are not (20th century) machines: updating mechanism metaphors in light of the modern science of machine behavior. Front. Ecoll. Evol. 9 , 650726 2021. Article Google Scholar

Bongard, J. & Levin, M. Living things are not (20th century) machines: updating mechanism metaphors in light of the modern science of machine behavior. Front. Ecoll. Evol. 9 , 650726 2021.

Article Google Scholar

- Bongard, J. & Levin, M. There’s plenty of room right here: Biological systems as evolved, overloaded, multi-scale machines. Biomimetics 8 , 110 2023. Article PubMed PubMed Central Google Scholar

Bongard, J. & Levin, M. There’s plenty of room right here: Biological systems as evolved, overloaded, multi-scale machines. Biomimetics 8 , 110 2023.

Article PubMed PubMed Central Google Scholar

- Bashor, C. J., Horwitz, A. A., Peisajovich, S. G. & Lim, W. A. Rewiring cells: synthetic biology as a tool to interrogate the organizational principles of living systems. Ann. Rev. Biophys. 39 , 515–537 2010. Article CAS Google Scholar

Bashor, C. J., Horwitz, A. A., Peisajovich, S. G. & Lim, W. A. Rewiring cells: synthetic biology as a tool to interrogate the organizational principles of living systems. Ann. Rev. Biophys. 39 , 515–537 2010.

Article CAS Google Scholar

- Nielsen, A. A. et al. Genetic circuit design automation. Science 352 , aac7341 2016. Article PubMed Google Scholar

Nielsen, A. A. et al. Genetic circuit design automation. Science 352 , aac7341 2016.

Article PubMed Google Scholar

- Cameron, D. E., Bashor, C. J. & Collins, J. J. A brief history of synthetic biology. Nat/. Rev. Microbiol. 12 , 381–390 2014. Article CAS PubMed Google Scholar

Cameron, D. E., Bashor, C. J. & Collins, J. J. A brief history of synthetic biology. Nat/. Rev. Microbiol. 12 , 381–390 2014.

Article CAS PubMed Google Scholar

- Ma, Y. et al. Synthetic mammalian signaling circuits for robust cell population control. Cell 185 , 967–979.e12 2022. Article PubMed PubMed Central Google Scholar

Ma, Y. et al. Synthetic mammalian signaling circuits for robust cell population control. Cell 185 , 967–979.e12 2022.

Article PubMed PubMed Central Google Scholar

- Youk, H. & Lim, W. A. Secreting and sensing the same molecule allows cells to achieve versatile social behaviors. Science 343 , 1242782 2014. Article PubMed PubMed Central Google Scholar

Youk, H. & Lim, W. A. Secreting and sensing the same molecule allows cells to achieve versatile social behaviors. Science 343 , 1242782 2014.

Article PubMed PubMed Central Google Scholar

- Amos, M. Cellular computing. In Computational Complexity (ed. Meyers, R.) {{cite key="Springer_2004" text="Springer, 2004"}}.

Amos, M. Cellular computing. In Computational Complexity (ed. Meyers, R.) {{cite key="Springer_2004" text="Springer, 2004"}}.

- Grozinger, L. et al. Pathways to cellular supremacy in biocomputing. Nat. Commun. 10 , 5250 2019. Article PubMed PubMed Central Google Scholar

Grozinger, L. et al. Pathways to cellular supremacy in biocomputing. Nat. Commun. 10 , 5250 2019.

Article PubMed PubMed Central Google Scholar

- Goñi-Moreno, Á. Biocomputation: Moving beyond turing with living cellular computers. Commun. ACM 67 , 70–77 2024. Article Google Scholar

Goñi-Moreno, Á. Biocomputation: Moving beyond turing with living cellular computers. Commun. ACM 67 , 70–77 2024.

Article Google Scholar

- Tamsir, A., Tabor, J. J. & Voigt, C. A. Robust multicellular computing using genetically encoded nor gates and chemical ‘wires’. Nature 469 , 212–215 2011. Article CAS PubMed Google Scholar

Tamsir, A., Tabor, J. J. & Voigt, C. A. Robust multicellular computing using genetically encoded nor gates and chemical ‘wires’. Nature 469 , 212–215 2011.

Article CAS PubMed Google Scholar

- Regot, S. et al. Distributed biological computation with multicellular engineered networks. Nature 469 , 207–211 2011. Article CAS PubMed Google Scholar

Regot, S. et al. Distributed biological computation with multicellular engineered networks. Nature 469 , 207–211 2011.

Article CAS PubMed Google Scholar

- Moon, T. S., Lou, C., Tamsir, A., Stanton, B. C. & Voigt, C. A. Genetic programs constructed from layered logic gates in single cells. Nature 491 , 249–253 2012. Article CAS PubMed PubMed Central Google Scholar

Moon, T. S., Lou, C., Tamsir, A., Stanton, B. C. & Voigt, C. A. Genetic programs constructed from layered logic gates in single cells. Nature 491 , 249–253 2012.

Article CAS PubMed PubMed Central Google Scholar

- Macia, J. et al. Implementation of complex biological logic circuits using spatially distributed multicellular consortia. PLOS Computational Biology 12 , e1004685 2016. Article PubMed PubMed Central Google Scholar

Macia, J. et al. Implementation of complex biological logic circuits using spatially distributed multicellular consortia. PLOS Computational Biology 12 , e1004685 2016.

Article PubMed PubMed Central Google Scholar

- Basu, S., Gerchman, Y., Collins, C. H., Arnold, F. H. & Weiss, R. A synthetic multicellular system for programmed pattern formation. Nature 434 , 1130–1134 2005. Article CAS PubMed Google Scholar

Basu, S., Gerchman, Y., Collins, C. H., Arnold, F. H. & Weiss, R. A synthetic multicellular system for programmed pattern formation. Nature 434 , 1130–1134 2005.

Article CAS PubMed Google Scholar

- Song, H., Ding, M.-Z., Jia, X.-Q., Ma, Q. & Yuan, Y.-J. Synthetic microbial consortia: from systematic analysis to construction and applications. Chem. Soc. Rev. 43 , 6954–6981 2014. Article CAS PubMed Google Scholar

Song, H., Ding, M.-Z., Jia, X.-Q., Ma, Q. & Yuan, Y.-J. Synthetic microbial consortia: from systematic analysis to construction and applications. Chem. Soc. Rev. 43 , 6954–6981 2014.

Article CAS PubMed Google Scholar

- Steinberg, M. S. Differential adhesion in morphogenesis: a modern view. Curr. Opin. Genet Dev. 17 , 281–286 2007. Article CAS PubMed Google Scholar

Steinberg, M. S. Differential adhesion in morphogenesis: a modern view. Curr. Opin. Genet Dev. 17 , 281–286 2007.

Article CAS PubMed Google Scholar

- Krens, S. G. & Heisenberg, C.-P. Cell sorting in development. Curr. Top. Dev. Biol. 95 , 189–213 2011. Article PubMed Google Scholar

Krens, S. G. & Heisenberg, C.-P. Cell sorting in development. Curr. Top. Dev. Biol. 95 , 189–213 2011.

Article PubMed Google Scholar

- Davies, J. A. Synthetic morphology: prospects for engineered, self-constructing anatomies. J. Anatomy 212 , 707–719 2008. Article CAS Google Scholar

Davies, J. A. Synthetic morphology: prospects for engineered, self-constructing anatomies. J. Anatomy 212 , 707–719 2008.

Article CAS Google Scholar

- Hopfield, J. Physics, computation, and why biology looks so different. J. Theor. Biol. 171 , 53–60 1994. Article Google Scholar

Hopfield, J. Physics, computation, and why biology looks so different. J. Theor. Biol. 171 , 53–60 1994.

Article Google Scholar

- Nicholson, D. J. Is the cell really a machine? J. Theor. Biol. 477 , 108–126 2019. Article PubMed Google Scholar

Nicholson, D. J. Is the cell really a machine? J. Theor. Biol. 477 , 108–126 2019.

Article PubMed Google Scholar

- Voigt, C. A. Genetic parts to program bacteria. Curr. Opin. Biotechnol. 17 , 548–557 2006. Article CAS PubMed Google Scholar

Voigt, C. A. Genetic parts to program bacteria. Curr. Opin. Biotechnol. 17 , 548–557 2006.

Article CAS PubMed Google Scholar

- Ruder, W. C., Lu, T. & Collins, J. J. Synthetic biology moving into the clinic. Science 333 , 1248–1252 2011. Article CAS PubMed Google Scholar

Ruder, W. C., Lu, T. & Collins, J. J. Synthetic biology moving into the clinic. Science 333 , 1248–1252 2011.

Article CAS PubMed Google Scholar

- Benenson, Y. Biomolecular computing systems: principles, progress and potential. Nat. Rev. Genet. 13 , 455–468 2012. Article CAS PubMed Google Scholar

Benenson, Y. Biomolecular computing systems: principles, progress and potential. Nat. Rev. Genet. 13 , 455–468 2012.

Article CAS PubMed Google Scholar

- Brophy, J. A. & Voigt, C. A. Principles of genetic circuit design. Nat. Methods 11 , 508–520 2014. Article CAS PubMed PubMed Central Google Scholar

Brophy, J. A. & Voigt, C. A. Principles of genetic circuit design. Nat. Methods 11 , 508–520 2014.

Article CAS PubMed PubMed Central Google Scholar

- Dannenfelser, R. et al. Discriminatory power of combinatorial antigen recognition in cancer t cell therapies. Cell Syst. 11 , 215–228.e5 2020. PubMed PubMed Central Google Scholar

Dannenfelser, R. et al. Discriminatory power of combinatorial antigen recognition in cancer t cell therapies. Cell Syst. 11 , 215–228.e5 2020.

PubMed PubMed Central Google Scholar

- Vidiella, B. et al. Engineering self-organized criticality in living cells. Nat. Commun. 12 , 4415 2021. Article CAS PubMed PubMed Central Google Scholar

Vidiella, B. et al. Engineering self-organized criticality in living cells. Nat. Commun. 12 , 4415 2021.

Article CAS PubMed PubMed Central Google Scholar

- Solé, R. et al. Synthetic collective intelligence. Biosystems 148 , 47–61 2016. Article PubMed Google Scholar

Solé, R. et al. Synthetic collective intelligence. Biosystems 148 , 47–61 2016.

Article PubMed Google Scholar

- Macia, J., Vidiella, B. & Solé, R. V. Synthetic associative learning in engineered multicellular consortia. J. R. Soc. Interface 14 , 20170158 2017. Article PubMed PubMed Central Google Scholar

Macia, J., Vidiella, B. & Solé, R. V. Synthetic associative learning in engineered multicellular consortia. J. R. Soc. Interface 14 , 20170158 2017.

Article PubMed PubMed Central Google Scholar

- Solé, R. V. & Macia, J. Expanding the landscape of biological computation with synthetic multicellular consortia. Nat. Comput. 12 , 485–497 2013. Article Google Scholar

Solé, R. V. & Macia, J. Expanding the landscape of biological computation with synthetic multicellular consortia. Nat. Comput. 12 , 485–497 2013.

Article Google Scholar

- Solé, R. & Valverde, S. Evolving complexity: how tinkering shapes cells, software and ecological networks. Philos. Trans. R. Soc. B. Biol. Sci. 375 , 20190325 2020. Article Google Scholar

Solé, R. & Valverde, S. Evolving complexity: how tinkering shapes cells, software and ecological networks. Philos. Trans. R. Soc. B. Biol. Sci. 375 , 20190325 2020.

Article Google Scholar

- Koza, J. R., Keane, M. A. & Streeter, M. J. Evolving inventions. Sci. Am. 288 , 52–59 2003. Article PubMed Google Scholar

Koza, J. R., Keane, M. A. & Streeter, M. J. Evolving inventions. Sci. Am. 288 , 52–59 2003.

Article PubMed Google Scholar

- Wang, B., Kitney, R. I., Joly, N. & Buck, M. Engineering modular and orthogonal genetic logic gates for robust digital-like synthetic biology. Nat. Commun. 2 , 508 2011. Article PubMed Google Scholar

Wang, B., Kitney, R. I., Joly, N. & Buck, M. Engineering modular and orthogonal genetic logic gates for robust digital-like synthetic biology. Nat. Commun. 2 , 508 2011.

Article PubMed Google Scholar

- Macia, J. & Sole, R. How to make a synthetic multicellular computer. PLoS ONE 9 , e81248 2014. Article PubMed PubMed Central Google Scholar

Macia, J. & Sole, R. How to make a synthetic multicellular computer. PLoS ONE 9 , e81248 2014.

Article PubMed PubMed Central Google Scholar

- Moreno, A. & Etxeberria, A. Agency in natural and artificial systems. Artificial Life 11 , 161–175 2005. Article PubMed Google Scholar

Moreno, A. & Etxeberria, A. Agency in natural and artificial systems. Artificial Life 11 , 161–175 2005.

Article PubMed Google Scholar

- Moreno, A. On minimal autonomous agency: natural and artificial. Complex Syste. 27 , 289–313 2018. Article Google Scholar

Moreno, A. On minimal autonomous agency: natural and artificial. Complex Syste. 27 , 289–313 2018.

Article Google Scholar

- Ball, P. How Life Works: a User’s Guide to the New Biology , Vol, 541 University of Chicago {{cite key="Press_2023" text="Press, 2023"}}.

Ball, P. How Life Works: a User’s Guide to the New Biology , Vol, 541 University of Chicago {{cite key="Press_2023" text="Press, 2023"}}.

- Bonner, J. T. The Evolution of Complexity by Means of Natural Selection Princeton University {{cite key="Press_1988" text="Press, 1988"}}.

Bonner, J. T. The Evolution of Complexity by Means of Natural Selection Princeton University {{cite key="Press_1988" text="Press, 1988"}}.

- Valentine, J. W., Collins, A. G. & Meyer, C. P. Morphological complexity increase in metazoans. Paleobiology 20 , 131–142 1994. Article Google Scholar

Valentine, J. W., Collins, A. G. & Meyer, C. P. Morphological complexity increase in metazoans. Paleobiology 20 , 131–142 1994.

Article Google Scholar

- Kauffman, S. A. Metabolic stability and epigenesis in randomly constructed genetic nets. J. Theor Biol. 22 , 437–467 1969. Article CAS PubMed Google Scholar

Kauffman, S. A. Metabolic stability and epigenesis in randomly constructed genetic nets. J. Theor Biol. 22 , 437–467 1969.

Article CAS PubMed Google Scholar

- Huang, S. Multistability and multicellularity: cell fates as high-dimensional attractors of gene regulatory networks. In Computational Systems Biology , 293–326 {{cite key="Elsevier_2006" text="Elsevier, 2006"}}.

Huang, S. Multistability and multicellularity: cell fates as high-dimensional attractors of gene regulatory networks. In Computational Systems Biology , 293–326 {{cite key="Elsevier_2006" text="Elsevier, 2006"}}.

- Koseska, A., Zaikin, A., Kurths, J. & García-Ojalvo, J. Timing cellular decision making under noise via cell-cell communication. PLoS ONE 4 , e4872 2009. Article PubMed PubMed Central Google Scholar

Koseska, A., Zaikin, A., Kurths, J. & García-Ojalvo, J. Timing cellular decision making under noise via cell-cell communication. PLoS ONE 4 , e4872 2009.

Article PubMed PubMed Central Google Scholar

- Gardner, T. S., Cantor, C. R. & Collins, J. J. Construction of a genetic toggle switch in Escherichia coli. Nature 403 , 339–342 2000. Article CAS PubMed Google Scholar

Gardner, T. S., Cantor, C. R. & Collins, J. J. Construction of a genetic toggle switch in Escherichia coli. Nature 403 , 339–342 2000.

Article CAS PubMed Google Scholar

- Zhu, R., del Rio-Salgado, J. M., Garcia-Ojalvo, J. & Elowitz, M. B. Synthetic multistability in mammalian cells. Science 375 , eabg9765 2022. Article CAS PubMed Google Scholar

Zhu, R., del Rio-Salgado, J. M., Garcia-Ojalvo, J. & Elowitz, M. B. Synthetic multistability in mammalian cells. Science 375 , eabg9765 2022.

Article CAS PubMed Google Scholar

- Deutsch, A. & Dormann, S. Mathematical modeling of biological pattern formation {{cite key="Springer_2005" text="Springer, 2005"}}.

Deutsch, A. & Dormann, S. Mathematical modeling of biological pattern formation {{cite key="Springer_2005" text="Springer, 2005"}}.

- Ollé-Vila, A., Duran-Nebreda, S., Conde-Pueyo, N., Montañez, R. & Solé, R. A morphospace for synthetic organs and organoids: the possible and the actual. Integrative Biol. 8 , 485–503 2016. Article Google Scholar

Ollé-Vila, A., Duran-Nebreda, S., Conde-Pueyo, N., Montañez, R. & Solé, R. A morphospace for synthetic organs and organoids: the possible and the actual. Integrative Biol. 8 , 485–503 2016.

Article Google Scholar

- Mombach, J. C., Glazier, J. A., Raphael, R. C. & Zajac, M. Quantitative comparison between differential adhesion models and cell sorting in the presence and absence of fluctuations. Phys. Rev. Lett. 75 , 2244 1995. Article CAS PubMed Google Scholar

Mombach, J. C., Glazier, J. A., Raphael, R. C. & Zajac, M. Quantitative comparison between differential adhesion models and cell sorting in the presence and absence of fluctuations. Phys. Rev. Lett. 75 , 2244 1995.

Article CAS PubMed Google Scholar

- Glass, D. S. & Riedel-Kruse, I. H. A synthetic bacterial cell-cell adhesion toolbox for programming multicellular morphologies and patterns. Cell 174 , 649–658 2018. Article CAS PubMed Google Scholar

Glass, D. S. & Riedel-Kruse, I. H. A synthetic bacterial cell-cell adhesion toolbox for programming multicellular morphologies and patterns. Cell 174 , 649–658 2018.

Article CAS PubMed Google Scholar

- Stevens, A. J. et al. Programming multicellular assembly with synthetic cell adhesion molecules. Nature 614 , 144–152 2023. Article CAS PubMed Google Scholar

Stevens, A. J. et al. Programming multicellular assembly with synthetic cell adhesion molecules. Nature 614 , 144–152 2023.

Article CAS PubMed Google Scholar

- Wauford, N. et al. Synthetic symmetry breaking and programmable multicellular structure formation. Cell Syst. 14 , 806–818 2023. Article CAS PubMed PubMed Central Google Scholar

Wauford, N. et al. Synthetic symmetry breaking and programmable multicellular structure formation. Cell Syst. 14 , 806–818 2023.

Article CAS PubMed PubMed Central Google Scholar

- Ball, P. Organisms as Agents of Evolution. https://www.templeton.org/discoveries/agency-in-biology 2023.

Ball, P. Organisms as Agents of Evolution. https://www.templeton.org/discoveries/agency-in-biology 2023.

- Corrò, C., Novellasdemunt, L. & Li, V. S. A brief history of organoids. Am. J. Physiol. Cell Physiol. 319 , C151–C165 2020. Article PubMed PubMed Central Google Scholar

Corrò, C., Novellasdemunt, L. & Li, V. S. A brief history of organoids. Am. J. Physiol. Cell Physiol. 319 , C151–C165 2020.

Article PubMed PubMed Central Google Scholar

- Lancaster, M. A. & Knoblich, J. A. Organogenesis in a dish: modeling development and disease using organoid technologies. Science 345 , 1247125 2014. Article PubMed Google Scholar

Lancaster, M. A. & Knoblich, J. A. Organogenesis in a dish: modeling development and disease using organoid technologies. Science 345 , 1247125 2014.

Article PubMed Google Scholar

- Sasai, Y. Cytosystems dynamics in self-organization of tissue architecture. Nature 493 , 318–326 2013. Article CAS PubMed Google Scholar

Sasai, Y. Cytosystems dynamics in self-organization of tissue architecture. Nature 493 , 318–326 2013.

Article CAS PubMed Google Scholar

- Moris, N. et al. An in vitro model of early anteroposterior organization during human development. Nature 582 , 410–415 2020. Article CAS PubMed Google Scholar

Moris, N. et al. An in vitro model of early anteroposterior organization during human development. Nature 582 , 410–415 2020.

Article CAS PubMed Google Scholar

- Beccari, L. et al. Multi-axial self-organization properties of mouse embryonic stem cells into gastruloids. Nature 562 , 272–276 2018. Article CAS PubMed Google Scholar

Beccari, L. et al. Multi-axial self-organization properties of mouse embryonic stem cells into gastruloids. Nature 562 , 272–276 2018.

Article CAS PubMed Google Scholar

- Lane, N. Life Ascending: The Ten Great Inventions of Evolution Reprint edn, Vol. 352 WW {{cite key="Norton_2010" text="Norton, 2010"}}.

Lane, N. Life Ascending: The Ten Great Inventions of Evolution Reprint edn, Vol. 352 WW {{cite key="Norton_2010" text="Norton, 2010"}}.

- Llinás, R. R. I of the Vortex: From Neurons to Self . Vol. 314 MIT {{cite key="Press_2002" text="Press, 2002"}}.

Llinás, R. R. I of the Vortex: From Neurons to Self . Vol. 314 MIT {{cite key="Press_2002" text="Press, 2002"}}.

- Jablonka, E. & Lamb, M. J. The evolution of information in the major transitions. J. Theor. Biol. 239 , 236–246 2006. Article CAS PubMed Google Scholar

Jablonka, E. & Lamb, M. J. The evolution of information in the major transitions. J. Theor. Biol. 239 , 236–246 2006.

Article CAS PubMed Google Scholar

- Ginsburg, S. & Jablonka, E. The evolution of associative learning: a factor in the Cambrian explosion. J. Theor. Biol. 266 , 11–20 2010. Article PubMed Google Scholar

Ginsburg, S. & Jablonka, E. The evolution of associative learning: a factor in the Cambrian explosion. J. Theor. Biol. 266 , 11–20 2010.

Article PubMed Google Scholar

- Trestman, M. The Cambrian explosion and the origins of embodied cognition. Biol. Theory 8 , 80–92 2013. Article Google Scholar

Trestman, M. The Cambrian explosion and the origins of embodied cognition. Biol. Theory 8 , 80–92 2013.

Article Google Scholar

- Ginsburg, S. & Jablonka, E. Evolutionary transitions in learning and cognition. Philos. Trans.e R. Soc. B 376 , 20190766 2021. Article Google Scholar

Ginsburg, S. & Jablonka, E. Evolutionary transitions in learning and cognition. Philos. Trans.e R. Soc. B 376 , 20190766 2021.

Article Google Scholar

- Hsieh, S., Plotnick, R. E. & Bush, A. M. The phanerozoic aftermath of the Cambrian information revolution: sensory and cognitive complexity in marine faunas. Paleobiology 48 , 397–419 2022. Article Google Scholar

Hsieh, S., Plotnick, R. E. & Bush, A. M. The phanerozoic aftermath of the Cambrian information revolution: sensory and cognitive complexity in marine faunas. Paleobiology 48 , 397–419 2022.

Article Google Scholar

- Gunawardena, J. Learning outside the brain: Integrating cognitive science and systems biology. Proc. IEEE 110 , 590–612 2022. Article Google Scholar

Gunawardena, J. Learning outside the brain: Integrating cognitive science and systems biology. Proc. IEEE 110 , 590–612 2022.

Article Google Scholar

- Gumuskaya, G. et al. Motile living biobots self-construct from adult human somatic progenitor seed cells. Adv. Sci. 11 , 2303575 2024. Article CAS Google Scholar

Gumuskaya, G. et al. Motile living biobots self-construct from adult human somatic progenitor seed cells. Adv. Sci. 11 , 2303575 2024.

Article CAS Google Scholar

- Fields, C. & Levin, M. Competency in navigating arbitrary spaces as an invariant for analyzing cognition in diverse embodiments. Entropy 24 , 819 2022. Article PubMed PubMed Central Google Scholar

Fields, C. & Levin, M. Competency in navigating arbitrary spaces as an invariant for analyzing cognition in diverse embodiments. Entropy 24 , 819 2022.

Article PubMed PubMed Central Google Scholar

- Chernet, B. T. & Levin, M. Transmembrane voltage potential is an essential cellular parameter for the detection and control of tumor development in axenopusmodel. Dis. Mod. Mech. 6 , 595–607 2013. CAS Google Scholar

Chernet, B. T. & Levin, M. Transmembrane voltage potential is an essential cellular parameter for the detection and control of tumor development in axenopusmodel. Dis. Mod. Mech. 6 , 595–607 2013.

CAS Google Scholar

- Levin, M. Bioelectrical approaches to cancer as a problem of the scaling of the cellular self. Prog. Biophys. Mol. Biol. 165 , 102–113 2021. Article CAS PubMed Google Scholar

Levin, M. Bioelectrical approaches to cancer as a problem of the scaling of the cellular self. Prog. Biophys. Mol. Biol. 165 , 102–113 2021.

Article CAS PubMed Google Scholar

- Smith, J. M. et al. Developmental constraints and evolution: a perspective from the Mountain Lake conference on development and evolution. Quarterly Rev. Biol. 60 , 265–287 1985. Article Google Scholar

Smith, J. M. et al. Developmental constraints and evolution: a perspective from the Mountain Lake conference on development and evolution. Quarterly Rev. Biol. 60 , 265–287 1985.

Article Google Scholar

- Ferrell, J. E. Bistability, bifurcations, and Waddington’s epigenetic landscape. Currr. Biol. 22 , R458–R466 2012. Article CAS Google Scholar

Ferrell, J. E. Bistability, bifurcations, and Waddington’s epigenetic landscape. Currr. Biol. 22 , R458–R466 2012.

Article CAS Google Scholar

- Urrios, A. et al. A synthetic multicellular memory device. ACS Synthetic Biol. 5 , 862–873 2016. Article CAS Google Scholar

Urrios, A. et al. A synthetic multicellular memory device. ACS Synthetic Biol. 5 , 862–873 2016.

Article CAS Google Scholar

- Biswas, S., Manicka, S., Hoel, E. & Levin, M. Gene regulatory networks exhibit several kinds of memory: quantification of memory in biological and random transcriptional networks. iScience 24 , 102131 2021. Article CAS PubMed PubMed Central Google Scholar

Biswas, S., Manicka, S., Hoel, E. & Levin, M. Gene regulatory networks exhibit several kinds of memory: quantification of memory in biological and random transcriptional networks. iScience 24 , 102131 2021.

Article CAS PubMed PubMed Central Google Scholar

- Biswas, S., Clawson, W. & Levin, M. Learning in transcriptional network models: computational discovery of pathway-level memory and effective interventions. Int. J. Mol. Sci. 24 , 285 2022. Article PubMed PubMed Central Google Scholar

Biswas, S., Clawson, W. & Levin, M. Learning in transcriptional network models: computational discovery of pathway-level memory and effective interventions. Int. J. Mol. Sci. 24 , 285 2022.

Article PubMed PubMed Central Google Scholar

- Yang, C.-Y. et al. Encoding membrane-potential-based memory within a microbial community. Cell Syst. 10 , 417–423.e3 2020. PubMed PubMed Central Google Scholar

Yang, C.-Y. et al. Encoding membrane-potential-based memory within a microbial community. Cell Syst. 10 , 417–423.e3 2020.

PubMed PubMed Central Google Scholar

- Gabalda-Sagarra, M., Carey, L. B. & Garcia-Ojalvo, J. Recurrence-based information processing in gene regulatory networks. Chaos. Interdiscip. J. Nonlinear Sci. 28 , 106313 2018. Article Google Scholar

Gabalda-Sagarra, M., Carey, L. B. & Garcia-Ojalvo, J. Recurrence-based information processing in gene regulatory networks. Chaos. Interdiscip. J. Nonlinear Sci. 28 , 106313 2018.

Article Google Scholar

- Vidal-Saez, M. S., Vilarroya, O. & Garcia-Ojalvo, J. Biological computation through recurrence. Biochem. Biophys. Res. Commun. 728 , 150301 2024. Article CAS PubMed Google Scholar

Vidal-Saez, M. S., Vilarroya, O. & Garcia-Ojalvo, J. Biological computation through recurrence. Biochem. Biophys. Res. Commun. 728 , 150301 2024.

Article CAS PubMed Google Scholar

- Wilson, E. O. The Insect Societies illustrated edn, Vol 562 Harvard University {{cite key="Press_1971" text="Press, 1971"}}.

Wilson, E. O. The Insect Societies illustrated edn, Vol 562 Harvard University {{cite key="Press_1971" text="Press, 1971"}}.

- Bonabeau, E., Theraulaz, G., Deneubourg, J.-L., Aron, S. & Camazine, S. Self-organization in social insects. Trend Ecol. Evol. 12 , 188–193 1997. Article CAS Google Scholar

Bonabeau, E., Theraulaz, G., Deneubourg, J.-L., Aron, S. & Camazine, S. Self-organization in social insects. Trend Ecol. Evol. 12 , 188–193 1997.

Article CAS Google Scholar

- Gordon, D. M. Ants at Work: How an Insect Society is Organized Vol. 192 {{cite key="Simon_and_Schuster_1999" text="Simon and Schuster, 1999"}}.

Gordon, D. M. Ants at Work: How an Insect Society is Organized Vol. 192 {{cite key="Simon_and_Schuster_1999" text="Simon and Schuster, 1999"}}.

- Bonabeau, E., Dorigo, M. & Theraulaz, G. Swarm Intelligence: From Natural to Artificial Systems Vol. 320 Oxford University {{cite key="Press_1999" text="Press, 1999"}}.

Bonabeau, E., Dorigo, M. & Theraulaz, G. Swarm Intelligence: From Natural to Artificial Systems Vol. 320 Oxford University {{cite key="Press_1999" text="Press, 1999"}}.

- Prindle, A. et al. Ion channels enable electrical communication in bacterial communities. Nature 527 , 59–63 2015. Article CAS PubMed PubMed Central Google Scholar

Prindle, A. et al. Ion channels enable electrical communication in bacterial communities. Nature 527 , 59–63 2015.

Article CAS PubMed PubMed Central Google Scholar

- Larkin, J. W. et al. Signal percolation within a bacterial commun ity. Cell Syst. 7 , 137–145.e3 2018. PubMed PubMed Central Google Scholar

Larkin, J. W. et al. Signal percolation within a bacterial commun ity. Cell Syst. 7 , 137–145.e3 2018.

PubMed PubMed Central Google Scholar

- Martinez-Corral, R., Liu, J., Prindle, A., Süel, G. M. & Garcia-Ojalvo, J. Metabolic basis of brain-like electrical signalling in bacterial communities. Philos. Trans. R. Soc. B 374 , 20180382 2019. Article CAS Google Scholar

Martinez-Corral, R., Liu, J., Prindle, A., Süel, G. M. & Garcia-Ojalvo, J. Metabolic basis of brain-like electrical signalling in bacterial communities. Philos. Trans. R. Soc. B 374 , 20180382 2019.

Article CAS Google Scholar

- Libby, E. & Rainey, P. B. A conceptual framework for the evolutionary origins of multicellularity. Phys. Biol. 10 , 035001 2013. Article PubMed Google Scholar

Libby, E. & Rainey, P. B. A conceptual framework for the evolutionary origins of multicellularity. Phys. Biol. 10 , 035001 2013.

Article PubMed Google Scholar

- Yamamoto, H. et al. Impact of modular organization on dynamical richness in cortical networks. Sci. Adv. 4 , eaau4914 2018. Article PubMed PubMed Central Google Scholar

Yamamoto, H. et al. Impact of modular organization on dynamical richness in cortical networks. Sci. Adv. 4 , eaau4914 2018.

Article PubMed PubMed Central Google Scholar

- Yamamoto, H. et al. Modular architecture facilitates noise-driven control of synchrony in neuronal networks. Sci. Adv. 9 , eade1755 2023. Article CAS PubMed PubMed Central Google Scholar

Yamamoto, H. et al. Modular architecture facilitates noise-driven control of synchrony in neuronal networks. Sci. Adv. 9 , eade1755 2023.

Article CAS PubMed PubMed Central Google Scholar

- Staps, M., Van Gestel, J. & Tarnita, C. E. Emergence of diverse life cycles and life histories at the origin of multicellularity. Nat. Ecol. Evol. 3 , 1197–1205 2019. Article PubMed Google Scholar

Staps, M., Van Gestel, J. & Tarnita, C. E. Emergence of diverse life cycles and life histories at the origin of multicellularity. Nat. Ecol. Evol. 3 , 1197–1205 2019.

Article PubMed Google Scholar

- Pentz, J. T. et al. Evolutionary consequences of nascent multicellular life cycles. Elife 12 , e84336 2023. Article CAS PubMed PubMed Central Google Scholar

Pentz, J. T. et al. Evolutionary consequences of nascent multicellular life cycles. Elife 12 , e84336 2023.

Article CAS PubMed PubMed Central Google Scholar

- Kriegman, S., Blackiston, D., Levin, M. & Bongard, J. Kinematic self-replication in reconfigurable organisms. Proc. Natl Acad. Sci. USA 118 , e2112672118 2021. Article CAS PubMed PubMed Central Google Scholar

Kriegman, S., Blackiston, D., Levin, M. & Bongard, J. Kinematic self-replication in reconfigurable organisms. Proc. Natl Acad. Sci. USA 118 , e2112672118 2021.

Article CAS PubMed PubMed Central Google Scholar

- Doulcier, G., Takacs, P., Hammerschmidt, K. & Bourrat, P. Stability of ecologically scaffolded traits during evolutionary transitions in individuality. Nat. Commun. 15 , 6566 2024. Article CAS PubMed PubMed Central Google Scholar

Doulcier, G., Takacs, P., Hammerschmidt, K. & Bourrat, P. Stability of ecologically scaffolded traits during evolutionary transitions in individuality. Nat. Commun. 15 , 6566 2024.

Article CAS PubMed PubMed Central Google Scholar

- Gregory, T. R. The evolution of complex organs. Evol. Edu. Outreach 1 , 358–389 2008. Article Google Scholar

Gregory, T. R. The evolution of complex organs. Evol. Edu. Outreach 1 , 358–389 2008.

Article Google Scholar

- Theraulaz, G., Bonabeau, E. & Deneubourg, J.-L. The origin of nest complexity in social insects. Complexity 3 , 15–25 1998. Article Google Scholar

Theraulaz, G., Bonabeau, E. & Deneubourg, J.-L. The origin of nest complexity in social insects. Complexity 3 , 15–25 1998.

Article Google Scholar

- Bonabeau, E. et al. A model for the emergence of pillars, walls and royal chambers in termite nests. Philos. Trans. R. Soc. London. Series B. Biol. Sci. 353 , 1561–1576 1998. Article Google Scholar

Bonabeau, E. et al. A model for the emergence of pillars, walls and royal chambers in termite nests. Philos. Trans. R. Soc. London. Series B. Biol. Sci. 353 , 1561–1576 1998.

Article Google Scholar

- Turner, J. S. Termites as models of swarm cognition. Swarm Intell. 5 , 19–43 2011. Article Google Scholar

Turner, J. S. Termites as models of swarm cognition. Swarm Intell. 5 , 19–43 2011.

Article Google Scholar

- Foo, J. L., Ling, H., Lee, Y. S. & Chang, M. W. Microbiome engineering: current applications and its future. Biotechnol. J. 12 , 1600099 2017. Article Google Scholar

Foo, J. L., Ling, H., Lee, Y. S. & Chang, M. W. Microbiome engineering: current applications and its future. Biotechnol. J. 12 , 1600099 2017.

Article Google Scholar

- Dou, J. & Bennett, M. R. Synthetic biology and the gut microbiome. Biotechnol. J. 13 , 1700159 2018. Article Google Scholar

Dou, J. & Bennett, M. R. Synthetic biology and the gut microbiome. Biotechnol. J. 13 , 1700159 2018.

Article Google Scholar

- Solé, R. V., Montañez, R. & Duran-Nebreda, S. Synthetic circuit designs for earth terraformation. Biol. Direct 10 , 1–10 2015. Article Google Scholar

Solé, R. V., Montañez, R. & Duran-Nebreda, S. Synthetic circuit designs for earth terraformation. Biol. Direct 10 , 1–10 2015.

Article Google Scholar

- Conde-Pueyo, N. et al. Synthetic biology for terraformation lessons from Mars, Earth, and the microbiome. life 10 , 14 2020. Article PubMed PubMed Central Google Scholar

Conde-Pueyo, N. et al. Synthetic biology for terraformation lessons from Mars, Earth, and the microbiome. life 10 , 14 2020.

Article PubMed PubMed Central Google Scholar

- Foster, K. R., Schluter, J., Coyte, K. Z. & Rakoff-Nahoum, S. The evolution of the host microbiome as an ecosystem on a leash. Nature 548 , 43–51 2017. Article CAS PubMed PubMed Central Google Scholar

Foster, K. R., Schluter, J., Coyte, K. Z. & Rakoff-Nahoum, S. The evolution of the host microbiome as an ecosystem on a leash. Nature 548 , 43–51 2017.

Article CAS PubMed PubMed Central Google Scholar

- Zhang, F. et al. Biohybrid microrobots locally and actively deliver drug-loaded nanoparticles to inhibit the progression of lung metastasis. Sci. Adv. 10 , eadn6157 2024. Article CAS PubMed PubMed Central Google Scholar

Zhang, F. et al. Biohybrid microrobots locally and actively deliver drug-loaded nanoparticles to inhibit the progression of lung metastasis. Sci. Adv. 10 , eadn6157 2024.

Article CAS PubMed PubMed Central Google Scholar

- Kunitomo, H. et al. Concentration memory-dependent synaptic plasticity of a taste circuit regulates salt concentration chemotaxis in Caenorhabditis elegans. Nat. Commun. 4 , 2210 2013. Article PubMed Google Scholar

Kunitomo, H. et al. Concentration memory-dependent synaptic plasticity of a taste circuit regulates salt concentration chemotaxis in Caenorhabditis elegans. Nat. Commun. 4 , 2210 2013.

Article PubMed Google Scholar

- Hiroki, S. et al. Molecular encoding and synaptic decoding of context during salt chemotaxis in c. elegans. Nat. Commun. 13 , 2928 2022. Article CAS PubMed PubMed Central Google Scholar

Hiroki, S. et al. Molecular encoding and synaptic decoding of context during salt chemotaxis in c. elegans. Nat. Commun. 13 , 2928 2022.

Article CAS PubMed PubMed Central Google Scholar

- Vidal-Saez, M. S., Vilarroya, O. & Garcia-Ojalvo, J. A multiscale sensorimotor model of experience-dependent behavior in a minimal organism. Biophys. J. 123 , 1654–1667 2024. Article CAS PubMed Google Scholar

Vidal-Saez, M. S., Vilarroya, O. & Garcia-Ojalvo, J. A multiscale sensorimotor model of experience-dependent behavior in a minimal organism. Biophys. J. 123 , 1654–1667 2024.

Article CAS PubMed Google Scholar

- Lyon, P., Keijzer, F., Arendt, D. & Levin, M. Reframing cognition: getting down to biological basics. Philos. Trans. R. Soc. B. Biol. Sci. 376 , 20190750 2021. Article Google Scholar

Lyon, P., Keijzer, F., Arendt, D. & Levin, M. Reframing cognition: getting down to biological basics. Philos. Trans. R. Soc. B. Biol. Sci. 376 , 20190750 2021.

Article Google Scholar

- Bongard, J. C. Evolutionary robotics: aking a biologically inspired approach to the design of autonomous, adaptive machines. Commun. ACM 56 , 74–83 2013. Article Google Scholar

Bongard, J. C. Evolutionary robotics: aking a biologically inspired approach to the design of autonomous, adaptive machines. Commun. ACM 56 , 74–83 2013.

Article Google Scholar

- Nolfi, S., Bongard, J., Husbands, P. & Floreano, D. Evolutionary robotics. In Springer Handbook of Robotics (eds. Siciliano, B. & Khatib, O) 2035–2068 Springer International {{cite key="Publishing_2016" text="Publishing, 2016"}}.

Nolfi, S., Bongard, J., Husbands, P. & Floreano, D. Evolutionary robotics. In Springer Handbook of Robotics (eds. Siciliano, B. & Khatib, O) 2035–2068 Springer International {{cite key="Publishing_2016" text="Publishing, 2016"}}.

- Seilacher, A. Fossil behavior. Sci. Am. 217 , 72–83 1967. Article Google Scholar

Seilacher, A. Fossil behavior. Sci. Am. 217 , 72–83 1967.

Article Google Scholar

- Plotnick, R. E. Behavioral biology of trace fossils. Paleobiology 38 , 459–473 2012. Article Google Scholar

Plotnick, R. E. Behavioral biology of trace fossils. Paleobiology 38 , 459–473 2012.

Article Google Scholar

- Andrianantoandro, E., Basu, S., Karig, D. K. & Weiss, R. Synthetic biology: new engineering rules for an emerging discipline. Mol. Syst. Biol. 2 , 2006–0028 2006. Article PubMed Central Google Scholar

Andrianantoandro, E., Basu, S., Karig, D. K. & Weiss, R. Synthetic biology: new engineering rules for an emerging discipline. Mol. Syst. Biol. 2 , 2006–0028 2006.

Article PubMed Central Google Scholar

- Lopatkin, A. J. & Collins, J. J. Predictive biology: modelling, understanding and harnessing microbial complexity. Nat. Rev. Microbiol. 18 , 507–520 2020. Article CAS PubMed Google Scholar

Lopatkin, A. J. & Collins, J. J. Predictive biology: modelling, understanding and harnessing microbial complexity. Nat. Rev. Microbiol. 18 , 507–520 2020.

Article CAS PubMed Google Scholar

- Michod, R. E. Evolution of individuality during the transition from unicellular to multicellular life. Proc. Natl Acad. Sci. USA 104 , 8613–8618 2007. Article CAS PubMed PubMed Central Google Scholar

Michod, R. E. Evolution of individuality during the transition from unicellular to multicellular life. Proc. Natl Acad. Sci. USA 104 , 8613–8618 2007.

Article CAS PubMed PubMed Central Google Scholar

- Godfrey-Smith, P. Darwinian Populations and Natural Selection, Vol. 218 Oxford University Press, {{cite key="USA_2009" text="USA, 2009"}}.

Godfrey-Smith, P. Darwinian Populations and Natural Selection, Vol. 218 Oxford University Press, {{cite key="USA_2009" text="USA, 2009"}}.

- McShea, D. W. A complexity drain on cells in the evolution of multicellularity. Evolution 56 , 441–452 2002. PubMed Google Scholar

McShea, D. W. A complexity drain on cells in the evolution of multicellularity. Evolution 56 , 441–452 2002.

PubMed Google Scholar

- Lazebnik, Y. Can a biologist fix a radio?-or, what I learned while studying apoptosis. Cancer Cell 2 , 179–182 2002. Article CAS PubMed Google Scholar

Lazebnik, Y. Can a biologist fix a radio?-or, what I learned while studying apoptosis. Cancer Cell 2 , 179–182 2002.

Article CAS PubMed Google Scholar

- Lobo, D., Solano, M., Bubenik, G. A. & Levin, M. A linear-encoding model explains the variability of the target morphology in regeneration. J. R. Soc. Interface 11 , 20130918 2014. Article PubMed PubMed Central Google Scholar

Lobo, D., Solano, M., Bubenik, G. A. & Levin, M. A linear-encoding model explains the variability of the target morphology in regeneration. J. R. Soc. Interface 11 , 20130918 2014.

Article PubMed PubMed Central Google Scholar

- Bonner, J. T. The Social Amoebae: the Biology of Cellular Slime Molds, Vol. 144 Princeton University {{cite key="Press_2008" text="Press, 2008"}}.

Bonner, J. T. The Social Amoebae: the Biology of Cellular Slime Molds, Vol. 144 Princeton University {{cite key="Press_2008" text="Press, 2008"}}.

- Palsson, E. & Othmer, H. G. A model for individual and collective cell movement in dictyostelium discoideum. Proc. Natl Acad. Sci. USA 97 , 10448–10453 2000. Article CAS PubMed PubMed Central Google Scholar

Palsson, E. & Othmer, H. G. A model for individual and collective cell movement in dictyostelium discoideum. Proc. Natl Acad. Sci. USA 97 , 10448–10453 2000.

Article CAS PubMed PubMed Central Google Scholar

- Adamatzky, A. Physarum Machines: Computers From Slime Mould , Vol. 74 World {{cite key="Scientific_2010" text="Scientific, 2010"}}.

Adamatzky, A. Physarum Machines: Computers From Slime Mould , Vol. 74 World {{cite key="Scientific_2010" text="Scientific, 2010"}}.

- Corominas-Murtra, B. & Petridou, N. Viscoelastic networks: forming cells and tissues. Front. Phys. 9 , 666916 2021. Article Google Scholar

Corominas-Murtra, B. & Petridou, N. Viscoelastic networks: forming cells and tissues. Front. Phys. 9 , 666916 2021.

Article Google Scholar

- Petridou, N. I., Corominas-Murtra, B., Heisenberg, C.-P. & Hannezo, E. Rigidity percolation uncovers a structural basis for embryonic tissue phase transitions. Cell 184 , 1914–1928.e19 2021. Article PubMed PubMed Central Google Scholar

Petridou, N. I., Corominas-Murtra, B., Heisenberg, C.-P. & Hannezo, E. Rigidity percolation uncovers a structural basis for embryonic tissue phase transitions. Cell 184 , 1914–1928.e19 2021.

Article PubMed PubMed Central Google Scholar

- Lenne, P.-F. & Trivedi, V. Sculpting tissues by phase transitions. Nat. Commun. 13 , 664 2022. Article CAS PubMed PubMed Central Google Scholar

Lenne, P.-F. & Trivedi, V. Sculpting tissues by phase transitions. Nat. Commun. 13 , 664 2022.

Article CAS PubMed PubMed Central Google Scholar

- Doursat, R., Sayama, H. & Michel, O. A review of morphogenetic engineering. Nat. Comput. 12 , 517–535 2013. Article Google Scholar

Doursat, R., Sayama, H. & Michel, O. A review of morphogenetic engineering. Nat. Comput. 12 , 517–535 2013.

Article Google Scholar

- Delile, J., Herrmann, M., Peyriéras, N. & Doursat, R. A cell-based computational model of early embryogenesis coupling mechanical behaviour and gene regulation. Nat. Commun. 8 , 13929 2017. Article CAS PubMed PubMed Central Google Scholar

Delile, J., Herrmann, M., Peyriéras, N. & Doursat, R. A cell-based computational model of early embryogenesis coupling mechanical behaviour and gene regulation. Nat. Commun. 8 , 13929 2017.

Article CAS PubMed PubMed Central Google Scholar

- Slavkov, I. et al. Morphogenesis in robot swarms. Sci. Robotics 3 , eaau9178 2018. Article Google Scholar

Slavkov, I. et al. Morphogenesis in robot swarms. Sci. Robotics 3 , eaau9178 2018.

Article Google Scholar

- Morris, S. C. Life’s Solution: Inevitable Humans in a Lonely Universe Cambridge University {{cite key="Press_2003" text="Press, 2003"}}.

Morris, S. C. Life’s Solution: Inevitable Humans in a Lonely Universe Cambridge University {{cite key="Press_2003" text="Press, 2003"}}.

- Solé, R. et al. Fundamental constraints to the logic of living systems. Interface Focus. 14 , 20240010 2024.

Solé, R. et al. Fundamental constraints to the logic of living systems. Interface Focus. 14 , 20240010 2024.

- Bozdag, G. O., Libby, E., Pineau, R., Reinhard, C. T. & Ratcliff, W. C. Oxygen suppression of macroscopic multicellularity. Nat. Commun. 12 , 2838 2021. Article CAS PubMed PubMed Central Google Scholar

Bozdag, G. O., Libby, E., Pineau, R., Reinhard, C. T. & Ratcliff, W. C. Oxygen suppression of macroscopic multicellularity. Nat. Commun. 12 , 2838 2021.

Article CAS PubMed PubMed Central Google Scholar

- Hopfield, J. J. Neural networks and physical systems with emergent collective computational abilities. Proc. Natl Acad. Sci. USA 79 , 2554–2558 1982. Article CAS PubMed PubMed Central Google Scholar

Hopfield, J. J. Neural networks and physical systems with emergent collective computational abilities. Proc. Natl Acad. Sci. USA 79 , 2554–2558 1982.

Article CAS PubMed PubMed Central Google Scholar

- Zhou, J. X. & Huang, S. Understanding gene circuits at cell-fate branch points for rational cell reprogramming. Trend Genet. 27 , 55–62 2011. Article CAS Google Scholar

Zhou, J. X. & Huang, S. Understanding gene circuits at cell-fate branch points for rational cell reprogramming. Trend Genet. 27 , 55–62 2011.

Article CAS Google Scholar

- Mjolsness, E., Sharp, D. H. & Reinitz, J. A connectionist model of development. J. Theor. Biol. 152 , 429–453 1991. Article CAS PubMed Google Scholar

Mjolsness, E., Sharp, D. H. & Reinitz, J. A connectionist model of development. J. Theor. Biol. 152 , 429–453 1991.

Article CAS PubMed Google Scholar

- Salazar-Ciudad, I., Garcia-Fernández, J. & Solé, R. V. Gene networks capable of pattern formation: from induction to reaction–diffusion. J. Theor. Biol. 205 , 587–603 2000. Article CAS PubMed Google Scholar

Salazar-Ciudad, I., Garcia-Fernández, J. & Solé, R. V. Gene networks capable of pattern formation: from induction to reaction–diffusion. J. Theor. Biol. 205 , 587–603 2000.

Article CAS PubMed Google Scholar

- Solé, R. V., Salazar-Ciudad, I. & Garcia-Fernández, J. Common pattern formation, modularity and phase transitions in a gene network model of morphogenesis. Phys. A. Stat. Mech. Appl. 305 , 640–654 2002. Article Google Scholar

Solé, R. V., Salazar-Ciudad, I. & Garcia-Fernández, J. Common pattern formation, modularity and phase transitions in a gene network model of morphogenesis. Phys. A. Stat. Mech. Appl. 305 , 640–654 2002.

Article Google Scholar

- Koch, A.-J. & Meinhardt, H. Biological pattern formation: from basic mechanisms to complex structures. Rev. Mod. Phys. 66 , 1481 1994. Article Google Scholar

Koch, A.-J. & Meinhardt, H. Biological pattern formation: from basic mechanisms to complex structures. Rev. Mod. Phys. 66 , 1481 1994.

Article Google Scholar

- Murray, J. D. Mathematical Biology II . Interdisciplinary Applied Mathematics 3 edn {{cite key="Springer_2002" text="Springer, 2002"}}.

Murray, J. D. Mathematical Biology II . Interdisciplinary Applied Mathematics 3 edn {{cite key="Springer_2002" text="Springer, 2002"}}.

- Sagués, F., Sancho, J. M. & García-Ojalvo, J. Spatiotemporal order out of noise. Rev. Modern Phys. 79 , 829–882 2007. Article Google Scholar

Sagués, F., Sancho, J. M. & García-Ojalvo, J. Spatiotemporal order out of noise. Rev. Modern Phys. 79 , 829–882 2007.

Article Google Scholar

- Munteanu, A. & Sole, R. V. Neutrality and robustness in evo-devo: emergence of lateral inhibition. PLoS Comput. Biol. 4 , e1000226 2008. Article PubMed PubMed Central Google Scholar

Munteanu, A. & Sole, R. V. Neutrality and robustness in evo-devo: emergence of lateral inhibition. PLoS Comput. Biol. 4 , e1000226 2008.

Article PubMed PubMed Central Google Scholar

- Cotterell, J. & Sharpe, J. An atlas of gene regulatory networks reveals multiple three-gene mechanisms for interpreting morphogen gradients. Mol. Syst. Biol. 6 , 425 2010. Article PubMed PubMed Central Google Scholar

Cotterell, J. & Sharpe, J. An atlas of gene regulatory networks reveals multiple three-gene mechanisms for interpreting morphogen gradients. Mol. Syst. Biol. 6 , 425 2010.

Article PubMed PubMed Central Google Scholar

- Solé, R. V., Fernández, P. & Kauffman, S. A. Adaptive walks in a gene network model of morphogenesis: insights into the Cambrian explosion. Int. J. Dev. Biol. 47 , 685–93 2003. PubMed Google Scholar

Solé, R. V., Fernández, P. & Kauffman, S. A. Adaptive walks in a gene network model of morphogenesis: insights into the Cambrian explosion. Int. J. Dev. Biol. 47 , 685–93 2003.

PubMed Google Scholar

- Stern, M. & Murugan, A. Learning without neurons in physical systems. Annu. Rev. Condensed Matter Phys. 14 , 417–441 2023. Article Google Scholar

Stern, M. & Murugan, A. Learning without neurons in physical systems. Annu. Rev. Condensed Matter Phys. 14 , 417–441 2023.

Article Google Scholar

- Stern, M., Liu, A. J. & Balasubramanian, V. Physical effects of learning. Phys. Rev. E 109 , 024311 2024. Article CAS PubMed Google Scholar

Stern, M., Liu, A. J. & Balasubramanian, V. Physical effects of learning. Phys. Rev. E 109 , 024311 2024.

Article CAS PubMed Google Scholar

- Pfeifer, R. & Scheier, C. Understanding Intelligence Vol. 700 MIT {{cite key="Press_2001" text="Press, 2001"}}.

Pfeifer, R. & Scheier, C. Understanding Intelligence Vol. 700 MIT {{cite key="Press_2001" text="Press, 2001"}}.

- De Domenico, M. et al. Mathematical formulation of multilayer networks. Phys. Rev. X 3 , 041022 2013. Google Scholar

De Domenico, M. et al. Mathematical formulation of multilayer networks. Phys. Rev. X 3 , 041022 2013.

Google Scholar

Download references

## Acknowledgements

R.S., N.C., and J.P.M. thank the members of the Complex Systems Lab for useful discussions and Aurora Picornell for her inspiring ideas. This work has been supported by an AGAUR 2021 SGR 0075 grant and the Santa Fe Institute. J.P.M. was supported by funding from the Spanish government “PRE2020-091968” (MCIN/AEI) grant. J.G.O. was supported by the Spanish Ministry of Science and Innovation, the Spanish State Research Agency and FEDER project {{cite key="PID_2021" text="PID, 2021"}}-127311NB-I00, by the Maria de Maeztu Programme for Units of Excellence in R&D project {{cite key="CEX_2018" text="CEX, 2018"}}-000792-M, and by the ICREA Academia programme. This work has received funding from the European Research Council (ERC) under the European Union’s Horizon 2020 research and innovation program ERCCoG-2020 101002478 ENGINORG to N.M. M.L. gratefully acknowledges the support of Grant 62212 from the John Templeton Foundation and Grant Number W911NF-23-1-0100 from the Army Research Office. The views and conclusions contained in this document are those of the authors and should not be interpreted as representing the official policies, either expressed or implied, of the Army Research Office or the U.S. Government.

## Author information

- ICREA–Complex Systems Lab, Universitat Pompeu Fabra, Dr Aiguader 88, 08003, Barcelona, Spain Ricard Solé, Núria Conde–Pueyo & Jordi Pla–Mauri

ICREA–Complex Systems Lab, Universitat Pompeu Fabra, Dr Aiguader 88, 08003, Barcelona, Spain

Ricard Solé, Núria Conde–Pueyo & Jordi Pla–Mauri

- Institut de Biologia Evolutiva, CSIC-UPF, Pg Maritim de la Barceloneta 37, 08003, Barcelona, Spain Ricard Solé & Jordi Pla–Mauri

Institut de Biologia Evolutiva, CSIC-UPF, Pg Maritim de la Barceloneta 37, 08003, Barcelona, Spain

Ricard Solé & Jordi Pla–Mauri

- Santa Fe Institute, 1399 Hyde Park Road, Santa Fe, NM, 87501, USA Ricard Solé

Santa Fe Institute, 1399 Hyde Park Road, Santa Fe, NM, 87501, USA

Ricard Solé

- EMBL Barcelona, European Molecular Biology Laboratory (EMBL), 08003, Barcelona, Spain Núria Conde–Pueyo

EMBL Barcelona, European Molecular Biology Laboratory (EMBL), 08003, Barcelona, Spain

Núria Conde–Pueyo

- Universitat Pompeu Fabra, Medicine and Life Sciences Department (MELIS), Barcelona, Spain Jordi Garcia–Ojalvo

Universitat Pompeu Fabra, Medicine and Life Sciences Department (MELIS), Barcelona, Spain

Jordi Garcia–Ojalvo

- Pluripotency for Organ Regeneration, Institute for Bioengineering of Catalonia (IBEC), Barcelona Institute of Science and Technology (BIST), Carrer de Baldiri i Reixac, 15-21, Barcelona, 08028, Spain Nuria Montserrat

Pluripotency for Organ Regeneration, Institute for Bioengineering of Catalonia (IBEC), Barcelona Institute of Science and Technology (BIST), Carrer de Baldiri i Reixac, 15-21, Barcelona, 08028, Spain

Nuria Montserrat

- Catalan Institute for Research and Advanced Studies (ICREA), Passeig de Lluís Companys 23, Barcelona, 08010, Spain Nuria Montserrat

Catalan Institute for Research and Advanced Studies (ICREA), Passeig de Lluís Companys 23, Barcelona, 08010, Spain

Nuria Montserrat

- Allen Discovery Center, Tufts University, Medford, MA, USA Michael Levin

Allen Discovery Center, Tufts University, Medford, MA, USA

- Wyss Institute for Biologically Inspired Engineering, Harvard University, Boston, MA, USA Michael Levin

Wyss Institute for Biologically Inspired Engineering, Harvard University, Boston, MA, USA

- Ricard Solé View author publications Search author on: PubMed Google Scholar

Search author on: PubMed Google Scholar

- Núria Conde–Pueyo View author publications Search author on: PubMed Google Scholar

Search author on: PubMed Google Scholar

- Jordi Pla–Mauri View author publications Search author on: PubMed Google Scholar

Search author on: PubMed Google Scholar

- Jordi Garcia–Ojalvo View author publications Search author on: PubMed Google Scholar

Search author on: PubMed Google Scholar

- Nuria Montserrat View author publications Search author on: PubMed Google Scholar

Search author on: PubMed Google Scholar

- Michael Levin View author publications Search author on: PubMed Google Scholar

Search author on: PubMed Google Scholar

R.S: Original conceptualization, supervision and first draft. N.C-P: writing, conceptualization and discussion. J.P-M: writing, conceptualization and discussion. J.G-O: writing, conceptualization and discussion. N.M: writing, conceptualization and discussion. writing, conceptualization and discussion. M.L: writing, supervision, conceptualization and discussion.

Correspondence to Ricard Solé .

## Ethics declarations

The authors declare no competing interests.

Not applicable.

All authors agree to publish the manuscript.

## Additional information

Publisher’s note Springer Nature remains neutral with regard to jurisdictional claims in published maps and institutional affiliations.

## Rights and permissions

Open Access This article is licensed under a Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License, which permits any non-commercial use, sharing, distribution and reproduction in any medium or format, as long as you give appropriate credit to the original author(s) and the source, provide a link to the Creative Commons licence, and indicate if you modified the licensed material. You do not have permission under this licence to share adapted material derived from this article or parts of it. The images or other third party material in this article are included in the article’s Creative Commons licence, unless indicated otherwise in a credit line to the material. If material is not included in the article’s Creative Commons licence and your intended use is not permitted by statutory regulation or exceeds the permitted use, you will need to obtain permission directly from the copyright holder. To view a copy of this licence, visit http://creativecommons.org/licenses/by-nc-nd/4.0/ .

Reprints and permissions

## About this article

Solé, R., Conde–Pueyo, N., Pla–Mauri, J. et al. Open problems in synthetic multicellularity. npj Syst Biol Appl 10 , 151 2024. {{cite key="10.1038/s41540-024-00477-8" doi="10.1038/s41540-024-00477-8" text="10.1038/s41540-024-00477-8"}}

Download citation

- Received : 22 July 2024

Received : 22 July 2024

- Accepted : 02 December 2024

Accepted : 02 December 2024

- Published : 31 December 2024

Published : 31 December 2024

- Version of record : 31 December 2024

Version of record : 31 December 2024

- DOI : {{cite key="10.1038/s41540-024-00477-8" doi="10.1038/s41540-024-00477-8" text="10.1038/s41540-024-00477-8"}}

DOI : {{cite key="10.1038/s41540-024-00477-8" doi="10.1038/s41540-024-00477-8" text="10.1038/s41540-024-00477-8"}}

Anyone you share the following link with will be able to read this content:

Sorry, a shareable link is not currently available for this article.

Provided by the Springer Nature SharedIt content-sharing initiative

## Bibliography

- {{cite key="Springer_2015" text="Springer, 2015"}}
- {{cite key="Press_2001" text="Press, 2001"}}
- {{cite key="Springer_2004" text="Springer, 2004"}}
- {{cite key="Press_2023" text="Press, 2023"}}
- {{cite key="Press_1988" text="Press, 1988"}}
- {{cite key="Elsevier_2006" text="Elsevier, 2006"}}
- {{cite key="Springer_2005" text="Springer, 2005"}}
- {{cite key="Norton_2010" text="Norton, 2010"}}
- {{cite key="Press_2002" text="Press, 2002"}}
- {{cite key="Press_1971" text="Press, 1971"}}
- {{cite key="Simon_and_Schuster_1999" text="Simon and Schuster, 1999"}}
- {{cite key="Press_1999" text="Press, 1999"}}
- {{cite key="Publishing_2016" text="Publishing, 2016"}}
- {{cite key="USA_2009" text="USA, 2009"}}
- {{cite key="Press_2008" text="Press, 2008"}}
- {{cite key="Scientific_2010" text="Scientific, 2010"}}
- {{cite key="Press_2003" text="Press, 2003"}}
- {{cite key="Springer_2002" text="Springer, 2002"}}
- {{cite key="PID_2021" text="PID, 2021"}}
- {{cite key="CEX_2018" text="CEX, 2018"}}
- {{cite key="10.1038/s41540-024-00477-8" doi="10.1038/s41540-024-00477-8" text="10.1038/s41540-024-00477-8"}}
