---
title: "Open problems in synthetic multicellularity , npj Systems Biology and Applications 10, 151"
year: "2024"
doi: "10.1038/s41540-024-00477-8"
source_format: "xml"
source_path: "levin_archive\papers\2024SolOpenProblemsInSyntheticMulticellularityNpjSystemsBiol.xml"
quality: "ok"
quality_reasons: ""
---

# Open problems in synthetic multicellularity , npj Systems Biology and Applications 10, 151

## Abstract

Multicellularity is one of the major evolutionary transitions, and its rise provided the ingredients for the emergence of a biosphere inhabited by complex organisms. Over the last decades, the potential for bioengineering multicellular systems has been instrumental in interrogating nature and exploring novel paths to regeneration, disease, cognition, and behaviour. Here, we provide a list of open problems that encapsulate many of the ongoing and future challenges in the field and suggest conceptual approaches that may facilitate progress.

## Introduction

Life forms in our biosphere fall into two categories: unicellular (UC) and multicellular (MC). UC organisms act independently, dealing with their environments autonomously, while MC organisms consist of various cell types with division of labor and cooperation{{cite key="CR1" doi="10.1146/annurev.earth.031208.100209" label="1." text="Knoll, 2011"}},{{cite key="CR2" doi="10.1146/annurev.ecolsys.36.102403.114735" label="2." text="Grosberg et al., 2007"}}. UC complexity is energetically favourable, involving simple replication and minimal life cycles. MC systems exhibit complex traits like developmental programs, self-maintenance, and spatial patterns{{cite key="CR3" doi="10.3389/fpsyg.2019.02688" pmid="31920779" label="3." text="Levin, 2019"}}.

Experimental and comparative methods have traditionally helped the study of MC, while theoretical models and the revolutionary tools provided by molecular phylogenetics{{cite key="CR4" doi="10.1016/j.tig.2007.01.005" pmid="17275133" label="4." text="Ruiz-Trillo, 2007"}}–{{cite key="CR6" doi="10.1038/nrg.2017.21" pmid="28479598" label="6." text="Sebé-Pedrós et al., 2017"}}. These studies have revealed unexpected insights concerning the tempo and mode of MC change and the role played by dynamical patterning modules{{cite key="CR7" doi="10.1387/ijdb.072481sn" pmid="19378259" label="7." text="Newman et al., 2009"}},{{cite key="CR8" doi="10.1126/science.1222003" pmid="23066074" label="8." text="Newman, 2012"}}. However, thinking at the organism level beyond structural patterns, MC also includes other phenomena, such as movement or cognition, both relevant to our understanding of MC evolution. This paper considers the potential insights provided by *synthetic* alternatives based on diverse approaches to build cellular assemblies, from microbial consortia on a Petri Dish or cell clusters to organoids and living bots. Some examples are displayed in Fig. 1, with three examples from biology (first column) and several synthetic MC case studies with different levels of complexity. Here complexity is not defined in rigorous terms and several quantitative measures have been defined{{cite key="CR9" doi="10.1109/MCS.2001.939938" label="9." text="Lloyd, 2001"}}, and specific choices are usually tied to the nature of the system under consideration.Fig. 1Natural and synthetic multicellularity.These case studies include three natural examples (left column) of patterns and processes associated with hierarchical and emergent mechanisms and evolutionary dynamics. A classic example of a top-down mechanism in morphogenesis is the formation of gradients and stripes in *Drosophila* (**a** Data from the FlyEx database). These processes can be approached by (**b**) a synthetic band-pass filter using engineered E. coli{{cite key="CR138" doi="10.1038/msb4100073" pmid="16738572" label="138." text="Andrianantoandro et al., 2006"}} (image courtesy of Ron Weiss), (**c**) the generation of multiple coexisting cell fates{{cite key="CR73" doi="10.1126/science.abg9765" pmid="35050677" label="73." text="Zhu et al., 2022"}} (image courtesy of Michael Elowitz) and (**d**) programmable symmetry breaking-induced structure formation (from ref. {{cite key="CR78" doi="10.1038/s41586-022-05622-z" pmid="36509107" label="78." text="Stevens, 2023"}}, image courtesy of Wendell Lim). Morphogenetic processes are spatially organized through multiscale feedback loops shaping embryos (**e**; image courtesy of James Sharpe). Synthetic counterparts of the underlying emergent phenomena include (**f**) kidney organoid development, (**g**) Turing-like branching morphogenesis of bacteria (**g**, **h**) the development of Anthrobots. The simplest, aneural metazoans are exemplified by Placozoans (image courtesy of Sebastian R. Najle, CRG) (**i**), while evolved cell assemblies emerge under synthetic selection mechanisms, including cell-cell adhesion to escape from predators (**j**; adapted from ref. {{cite key="CR12" doi="10.1038/s41598-019-39558-8" pmid="30787483" label="12." text="Herron, 2019"}}. with permission), yeast MC aggregates (**k**; adapted from ref. {{cite key="CR156" doi="10.1038/s41467-021-23104-0" pmid="33990594" label="156." text="Bozdag et al., 2021"}}, with permission) and Xenobots (**l**). The latter were obtained through a combination of in silico evolutionary algorithms and bioengineering.

The first two rows are related to hierarchical and emergent mechanisms of pattern generation{{cite key="CR10" doi="10.1046/j.1525-142x.2001.003002084.x" pmid="11341677" label="10." text="Salazar-Ciudad et al., 2001"}}. These correspond to top-down (predictable) versus bottom-up (emergent) mechanisms, respectively, and both are relevant to our understanding (and engineering) of MC systems. Programmable MC synthetic systems shown in Fig. 1(b–d) include gradient-forming microbial consortia and multistable cell fates. On the other hand, many crucial developmental processes shaping embryos (Fig. 1e) include emergent phenomena captured by some synthetic MC systems, including organoids, branching bacterial populations and Anthrobots (Fig. 1f-h). Finally, the third row showcases the use of evolutionary strategies in the design of MC assemblies. The challenge here is to generate simple synthetic organisms, such as Placozoans (Fig. 1i). Successful evolution in vitro of simple multicellular systems{{cite key="CR11" doi="10.1073/pnas.1115323109" pmid="22307617" label="11." text="Ratcliff et al., 2012"}},{{cite key="CR12" doi="10.1038/s41598-019-39558-8" pmid="30787483" label="12." text="Herron, 2019"}} has been achieved (Fig. 1 j, k) and in silico evolutionary algorithms have been used to design reconfigurable organisms{{cite key="CR13" doi="10.1073/pnas.1910837117" pmid="31932426" label="13." text="Kriegman et al., 2020"}},{{cite key="CR14" doi="10.1089/soro.2022.0142" pmid="37083430" label="14." text="Blackiston et al., 2023"}}.

Multicellular complexity is a tale of multiple scales, and understanding its origins, universal properties, and contingencies inevitably calls for an interdisciplinary picture in which theory has played a crucial role. As pointed out by the late Brian Goodwin{{cite key="CR15" label="15." text="15."}}, the traditional, reductionist approach to the problem led to an inadequate view of the nature of organisms. Additionally, feedback loops connecting different levels (such as genes, gene networks and cell-cell interactions) are deeply constrained by the laws governing pattern formation{{cite key="CR16" doi="10.1016/S0016-6995(89)80006-3" label="16." text="Alberch, 1989"}},{{cite key="CR17" doi="10.1007/BF00123979" pmid="1874440" label="17." text="Alberch, 1991"}}. This includes symmetry breaking{{cite key="CR18" doi="10.1007/BF02459572" pmid="2185858" label="18." text="Turing, 1990"}}, the structure of attractor landscapes{{cite key="CR19" doi="10.1002/bies.201100031" pmid="22102361" label="19." text="Huang, 2012"}},{{cite key="CR20" doi="10.1103/PhysRevLett.84.6130" pmid="10991141" label="20." text="Furusawa et al., 2000"}} or collective properties{{cite key="CR21" doi="10.1098/rspb.2012.2770" pmid="23363630" label="21." text="Nadell, 2013"}},{{cite key="CR22" doi="10.1038/s42003-024-06037-4" pmid="38548821" label="22." text="McMillen et al., 2024"}}. Synthetic alternatives{{cite key="CR23" doi="10.1098/rstb.2015.0438" pmid="27431516" label="23." text="Solé, 2016"}} provide a unique opportunity of dissecting MC complexity{{cite key="CR24" doi="10.1016/j.cbpa.2019.04.006" pmid="31102790" label="24." text="Ebrahimkhani et al., 2019"}},{{cite key="CR25" doi="10.1126/science.add9666" pmid="36423299" label="25." text="Martínez-Ara et al., 2022"}}. Importantly, they allow the study of emergent form, function, and levels of autonomy and agency without an explicit evolutionary history{{cite key="CR14" doi="10.1089/soro.2022.0142" pmid="37083430" label="14." text="Blackiston et al., 2023"}}. Unlike traditional biological model systems, sculpted by aeons of selection, synthetic organisms allow us to observe the plasticity of life’s agential materials as they solve new problems{{cite key="CR26" doi="10.1038/s44222-022-00001-9" label="26." text="Davies et al., 2023"}},{{cite key="CR27" doi="10.1007/s00018-023-04790-z" pmid="37156924" label="27." text="27."}}. Adaptive structure and behaviour arise in real-time in novel configurations not previously tested by evolution.

The early days of synthetic biology were primarily dominated by modifying microorganisms, which have become the perfect chassis to build complex cellular circuits capable of sensing and reacting to their environments in complex ways. On the other hand, stem cell technology and new cell culture methods have made it possible to reach new complexity levels associated with tissue or even organs{{cite key="CR28" doi="10.1007/s10439-013-0902-7" pmid="24006130" label="28." text="Kamm et al., 2013"}},{{cite key="CR29" doi="10.1063/1.5038337" pmid="31069321" label="29." text="29."}}. Because of their relevance in bioengineering and potential biomedical impact, organoids have emerged as a unique opportunity for the study of diseases and as a complement to animal models. Finally, engineering behaviour, motion and self-repair in embodied, motile living systems have provided unexpected insights{{cite key="CR30" doi="10.3389/fevo.2021.650726" label="30." text="Bongard et al., 2021"}},{{cite key="CR31" doi="10.3390/biomimetics8010110" pmid="36975340" label="31." text="Bongard et al., 2023"}}.

In most case studies, the complexity of synthetic living agents is achieved through a combination of design and self-organization. Far from standard engineering, synthetic MC exploits intrinsic properties of living matter and offers opportunities for predictable design based on computational modelling and evolution in silico. Sometimes, the design principles depart from both natural and human-designed solutions. The current landscape of synthetic MC systems can be roughly decomposed into three (partially overlapping) classes:Synthetic multicellular circuits. This class involves cellular circuits that have been modified or introduced through genetic engineering within living cells, typically used as a chassis{{cite key="CR32" doi="10.1146/annurev.biophys.050708.133652" pmid="20192780" label="32." text="Bashor et al., 2010"}}–{{cite key="CR36" doi="10.1126/science.1242782" pmid="24503857" label="36." text="Youk et al., 2014"}}. Many designs within this domain rely on a modular approach to circuit complexity based on standard combinatorial circuit design{{cite key="CR37" label="37." text="37."}}–{{cite key="CR39" doi="10.1145/3635470" pmid="41867488" label="39." text="Goñi-Moreno, 2024"}}. Cellular consortia have been used as MC implementations of all kinds of simple responses, from combining Boolean gates{{cite key="CR40" doi="10.1038/nature09565" pmid="21150903" label="40." text="Tamsir et al., 2011"}}–{{cite key="CR43" doi="10.1371/journal.pcbi.1004685" pmid="26829588" label="43." text="Macia, 2016"}} to pattern formation{{cite key="CR44" doi="10.1038/nature03461" pmid="15858574" label="44." text="Basu et al., 2005"}},{{cite key="CR45" doi="10.1039/c4cs00114a" pmid="25017039" label="45." text="Song et al., 2014"}}. These designs involve strains interacting through chemical signals propagating in a liquid medium or diffusing over short distances on an agar plate.Programmable synthetic assemblies. The next step towards engineering MC systems exploits the predictable properties displayed by adhesion-driven spatial morphodynamics. Again, this bottom-up engineering allows predicting (i. e. programming) the outcome of the final spatial structure. It was early understood that cell sorting due to different adhesion energies could easily explain the self-organized aggregation of a set of randomly mixed cells{{cite key="CR46" doi="10.1016/j.gde.2007.05.002" pmid="17624758" label="46." text="Steinberg, 2007"}},{{cite key="CR47" doi="10.1016/B978-0-12-385065-2.00006-2" pmid="21501752" label="47." text="Krens et al., 2011"}}. Despite the self-organized nature of the process, it is possible to make some predictions concerning the spatial arrangements at steady state.Synthetic morphology and agential materials. One way of moving beyond cell-level engineering involves considering cell collectives as *agential materials*. These systems exhibit emergent properties at the system level that cannot be understood in terms of the properties of the constituents (genes and cells). This approach takes advantage of higher-order properties of embodied living matter (such as memory, context-sensitive navigation of problem spaces and homeostasis) to perform computations and design morphologies beyond the bottom-up principles of synthetic biology{{cite key="CR26" doi="10.1038/s44222-022-00001-9" label="26." text="Davies et al., 2023"}},{{cite key="CR48" doi="10.1111/j.1469-7580.2008.00896.x" pmid="18510501" label="48." text="Davies, 2008"}}. This class includes organoids and biobots. The latter can be defined as a fully biological agent designed and engineered to perform specific tasks. It is created using living cells, often through computational models that guide their self-organization and assembly into functional structures. Unlike traditional robots, biobots are entirely composed of biological material and can move, adapt, and interact with their environment with some degree of autonomy.

## Synthetic multicellular classes

The three domains listed above have contributed to a new wave of exploring biological complexity and interrogating the principles of living systems. They have also provided a great source for novel biomedical research and applications. While some constraints need to be addressed (such as the limits to organoid size), some engineered constructs have revealed unique properties that question some old assumptions concerning the nature of computation or agency. The following section summarises each class’s key features before defining our challenges and open questions.

## Synthetic multicellular circuits

While standard engineering design has exploited inert matter, bioengineering constructs are made of molecular and cellular substrates tied to living structures (or their components). What is different? If we compare with physical systems, physicist John Hopfield argued that what makes biology different is its potential to perform computations{{cite key="CR49" doi="10.1006/jtbi.1994.1211" label="49." text="Hopfield, 1994"}}. More precisely, biological agents that navigate their environments searching for resources (and thus involving purpose) “compute” incoming information (internal and external) and respond to it in adaptive ways. However, this general connection should not be seen as a claim that cells are machines{{cite key="CR50" doi="10.1016/j.jtbi.2019.06.002" pmid="31173758" label="50." text="Nicholson, 2019"}}. In particular, the distinction between hardware and software that characterizes computer architectures is largely blurred when dealing with living agents.

The first (but incomplete) layer to approach this problem from synthetic biology involves building logic circuits, including a whole array of logic gates, oscillators, band-pass filters, sensing-reacting networks and even sophisticated circuits capable of making decisions, such as targeting and killing cancer cells{{cite key="CR51" doi="10.1016/j.copbio.2006.09.001" pmid="16978856" label="51." text="Voigt, 2006"}}–{{cite key="CR55" doi="10.1016/j.cels.2020.08.002" pmid="32916097" label="55." text="Dannenfelser, 2020"}}. Complex dynamical states (such as critical states) have also been engineered{{cite key="CR56" doi="10.1038/s41467-021-24695-4" pmid="34285228" label="56." text="Vidiella, 2021"}}. Some of these examples, associated with UC implementations, are depicted on the left lower wall in Fig. 2a., where a space of synthetic biology designs has been depicted. Some case studies from nature, such as protozoans and biofilms, have also been included. They are indicated as small spheres, but a more nuanced view should display them as a more extended domain since they span a broad range of agencies. In this space, one axis introduces the main target of most designs: computational complexity, which describes the diversity of computational tasks performed by each circuit design. A second axis weights the relative role played by interactions between different engineered strains. Moving up, MC designs are represented by swarms{{cite key="CR57" doi="10.1016/j.biosystems.2016.01.002" pmid="26868302" label="57." text="Solé, 2016"}}, learning consortia{{cite key="CR58" doi="10.1098/rsif.2017.0158" pmid="28404872" label="58." text="Macia et al., 2017"}}, or MC computation{{cite key="CR59" doi="10.1007/s11047-013-9380-y" label="59." text="Solé et al., 2013"}}. Some examples, such as synthetic swarms, still need to be implemented. In all these examples, cell populations live in a well-mixed medium.Fig. 2Synthetic cellular computation.Engineering cells at the gene level have provided a broad range of simple computational circuits, including both unicellular (UC) and multicellular (MC) designs. In (**a**), a biocomputation space involving implementations based on consortia is shown. Here, the locations are relative to each other. We use three axes in this space: agency, computational complexity and the diversity of network interactions among cells. The bottom left of this cube includes several implementations that use a unicellular chassis, whereas MC consortia are found close to the right wall (grey area). Some designs, such as flip-flop memory devices{{cite key="CR100" doi="10.1021/acssynbio.5b00252" pmid="27439436" label="100." text="Urrios, 2016"}} or learning systems{{cite key="CR58" doi="10.1098/rsif.2017.0158" pmid="28404872" label="58." text="Macia et al., 2017"}}, are obtained using a microbial consortium. However, computational designs can depart from nature and engineering, as shown by synthetic Distributed Computation models{{cite key="CR41" doi="10.1038/nature09679" pmid="21150900" label="41." text="Regot, 2011"}},{{cite key="CR43" doi="10.1371/journal.pcbi.1004685" pmid="26829588" label="43." text="Macia, 2016"}},{{cite key="CR63" doi="10.1371/journal.pone.0081248" pmid="24586222" label="63." text="Macia et al., 2014"}}. An illustration is provided in (**b**, **c**). In (**b**), a single-cell implementation of a multiplexer circuit (MUX), along with the truth table (left) and the corresponding combinatorial circuit (right). A simpler two-cell MUX is shown in (**c**) and involves much simpler circuits and reusable parts; notice that the two cells are not connected.

As the field advanced, a limitation in engineered design predictability became evident. Circuit design complexity in cells often causes cross-talk: a transcription factor linking genes disrupts other processes. This “wiring problem” arises from the evolved nature of cellular circuits, differing from standard designs due to natural selection and reuse of parts{{cite key="CR60" doi="10.1098/rstb.2019.0325" pmid="32089118" label="60." text="Solé et al., 2020"}}. This is particularly relevant when comparing computers and living systems regarding hardware and software separation. In living systems, modularity and integration are intertwined. Experiments in evolutionary computation highlight this difference{{cite key="CR61" doi="10.1038/scientificamerican0203-52" pmid="12561458" label="61." text="Koza et al., 2003"}}: in silico evolved circuits perform better and are more reliable than human-made ones, though more challenging to understand.

To address this, a standard approach isolates circuit modules within cellular circuitry, and modularisation has become a design principle{{cite key="CR62" doi="10.1038/ncomms1516" pmid="22009040" label="62." text="Wang et al., 2011"}}. However, a different MC design allows a combinatorial approach, differing from traditional engineering{{cite key="CR41" doi="10.1038/nature09679" pmid="21150900" label="41." text="Regot, 2011"}},{{cite key="CR63" doi="10.1371/journal.pone.0081248" pmid="24586222" label="63." text="Macia et al., 2014"}}. We will use this approach to illustrate the potential for non-standard solutions within bioengineered agents. This uses distributed computation logic, creating a cell library with minimal engineering and no connections, producing an OR logic output{{cite key="CR63" doi="10.1371/journal.pone.0081248" pmid="24586222" label="63." text="Macia et al., 2014"}}. Figure 2b–c illustrates this with a three-input, one-output multiplexer. While the UC design (b) requires several wires to connect the different genes, an MC alternative (c) shows that very simple, reusable constructs can be engineered within two cells, both including a GFP reporter gene and not connected to each other through communication signals. If one of the reporters is expressed, we take the system’s response as one ("ON”), whereas if none does, the output is zero ("OFF”).

We have skipped the third axis of our space in Fig. 2a. It is labelled as “agency” and reconnects us with Hopfield’s conjecture about the nature of living systems. Within the context of cells, agency refers to their ability to sense, respond to, and adapt to their environment through autonomous processes{{cite key="CR64" doi="10.1162/1064546053278919" pmid="15811225" label="64." text="Moreno et al., 2005"}}–{{cite key="CR66" label="66." text="66."}}. They expend effort to attain specific preferred states, using different degrees of problem-solving competency, learning, and active inference to resist perturbations and autonomously project their actions into new problem spaces. Living systems display agency, and we situate synthetic UC designs on the left wall since the individual agency is not modified by adding an extra genetic construct. Instead, complex circuits generated using cellular consortia (grey area) lack this property due to their disconnected nature and their special implementation, which requires all cellular components to perform the computation but not the interaction *as a system* with their environments. To incorporate this feature within synthetic MC systems, we must expand the reach of standard biocomputation designs. In this context, a pluralist stance, known as polycomputation{{cite key="CR31" doi="10.3390/biomimetics8010110" pmid="36975340" label="31." text="Bongard et al., 2023"}}, suggests that living organisms harness various forms of information processing across different scales and contexts to control their development, behaviour, and adaptation. As discussed in the next sections, the embodied nature of MC complexity facilitates such multiscale processing, sometimes in unexpected directions.

## Programmable synthetic assemblies

Developing complex multicellular agents requires two crucial features: (1) a mechanism to generate cellular diversity and (2) a predictable spatial organization that allows coherent system-level responses. Increasing cell types displays an evolutionary trend: with the rise of animals, the number of different cellular phenotypes has increased{{cite key="CR67" label="67." text="67."}},{{cite key="CR68" doi="10.1017/S0094837300012641" label="68." text="Valentine et al., 1994"}}. The current understanding of generating different cell states is grounded on the concept of attractors{{cite key="CR69" doi="10.1016/0022-5193(69)90015-0" pmid="5803332" label="69." text="Kauffman, 1969"}},{{cite key="CR70" label="70." text="70."}}. By using simple models of gene-gene interactions, it is possible to show that different stable expression states are accessible from different initial conditions. Small two-gene cross-inhibitory networks have achieved this{{cite key="CR71" doi="10.1371/journal.pone.0004872" pmid="19283068" label="71." text="Koseska et al., 2009"}}, and synthetic implementations exist{{cite key="CR72" doi="10.1038/35002131" pmid="10659857" label="72." text="Gardner et al., 2000"}}. But only recently has it been possible to design a circuit that displays many different states{{cite key="CR73" doi="10.1126/science.abg9765" pmid="35050677" label="73." text="Zhu et al., 2022"}}, see Box 1.

How can we build MC systems with a spatial organization that can be predicted from the basic units (genes, molecules and cells) and their interactions? Getting closer to organs, organisms, and embryos implies introducing several extra layers of complexity, and the mapping between these components and the system-level properties is known to be highly nonlinear (Box 2). In other words, the nonlinear dynamics connecting gene network states with the unfolding of cell-cell interactions is far from trivial. This is particularly true with growing systems, where even the boundary conditions change through development. However, there is a domain of predictability given by engineering strategies that exploit some hierarchical cell-cell interactions. The best candidate, which has a long tradition within embryology and theoretical biology, is based on combining adhesion molecules.

Adhesion dynamic and the associated cell displacements occur via energy minimisation{{cite key="CR46" doi="10.1016/j.gde.2007.05.002" pmid="17624758" label="46." text="Steinberg, 2007"}},{{cite key="CR74" label="74." text="74."}}. A model can be easily defined by a cell population on a discrete lattice. Cell states (cell types or engineered strains) are indicated as *σ**n* ∈ {0, 1, 2, . . . } and cells can move to neighbouring sites. To illustrate how the model works, consider a three-state example: two cell types plus empty space, to be indicated as *σ*1, *σ*2 and *σ*0, respectively.

Different cells have different adhesion strengths. These are defined by means of an adhesion matrix \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym}
 \usepackage{amsfonts}
 \usepackage{amssymb}
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\bf{{\mathcal{W}}}}W:3\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym}
 \usepackage{amsfonts}
 \usepackage{amssymb}
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\bf{{\mathcal{W}}}}=\left(\begin{array}{ccc}\omega ({\sigma }_{0},{\sigma }_{0})&\omega ({\sigma }_{0},{\sigma }_{1})&\omega ({\sigma }_{0},{\sigma }_{2})\\ \omega ({\sigma }_{1},{\sigma }_{0})&\omega ({\sigma }_{1},{\sigma }_{1})&\omega ({\sigma }_{1},{\sigma }_{2})\\ \omega ({\sigma }_{2},{\sigma }_{0})&\omega ({\sigma }_{2},{\sigma }_{1})&\omega ({\sigma }_{2},{\sigma }_{2})\end{array}\right).W=ω(σ0,σ0)ω(σ0,σ1)ω(σ0,σ2)ω(σ1,σ0)ω(σ1,σ1)ω(σ1,σ2)ω(σ2,σ0)ω(σ2,σ1)ω(σ2,σ2).As defined, we have: *ω*(*a*, *b*) = *ω*(*b*, *a*), and *ω*(*σ*0, *σ*0) = 0. An energy function \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym}
 \usepackage{amsfonts}
 \usepackage{amssymb}
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathcal{H}}H that is defined for each lattice site *μ* i. e.:4\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym}
 \usepackage{amsfonts}
 \usepackage{amssymb}
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{\mathcal{H}}}_{\mu }=\sum _{{\sigma }_{\eta }\in {\Gamma }_{\mu }}\omega ({\sigma }_{\mu },{\sigma }_{\eta })Hμ=∑ση∈Γμω(σμ,ση)where *Γ**μ* is the set defined by the nearest neighbours of a cell in position *μ* each of which occupies a position *η*, and has a defined state *σ**η*. If we try to swap one cell to one of its nearest locations, we first determine the new energy \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym}
 \usepackage{amsfonts}
 \usepackage{amssymb}
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathcal{H}}^{\prime}H′ using the same expression. The energy difference between the original and the chosen location is \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym}
 \usepackage{amsfonts}
 \usepackage{amssymb}
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \Delta {\mathcal{H}}={\mathcal{H}}^{\prime} -{{\mathcal{H}}}^{* }ΔH=H′−H*. The probability associated to this is given by the so-called Boltzmann rule:5\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym}
 \usepackage{amsfonts}
 \usepackage{amssymb}
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 P({\sigma }_{\mu }\to {\sigma }_{\eta })=\dfrac{1}{1+{e}^{\Delta {\mathcal{H}}/T}}P(σμ→ση)=11+eΔH/Twhere the parameter *T* is a noise factor tuning the degree of randomness associated to our model. The Boltzmann factor \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym}
 \usepackage{amsfonts}
 \usepackage{amssymb}
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {e}^{\Delta {\mathcal{H}}/T}eΔH/T acts in such a way that if \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym}
 \usepackage{amsfonts}
 \usepackage{amssymb}
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \Delta {\mathcal{H}}=0ΔH=0, the probability of swapping is 1/2. For small *T*, the probability of swapping rapidly increases when \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym}
 \usepackage{amsfonts}
 \usepackage{amssymb}
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \Delta {\mathcal{H}} \,>\, 0ΔH>0, whereas is very small when \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym}
 \usepackage{amsfonts}
 \usepackage{amssymb}
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \Delta {\mathcal{H}} \,<\, 0ΔH<0. The relative weights of the matrix elements induce a hierarchy that allows to predict the kinds of patterns that can result from a given engineering design associated to adhesion properties (see{{cite key="CR75" doi="10.1039/c5ib00324e" pmid="27032985" label="75." text="Ollé-Vila et al., 2016"}} for details).

This simple microscopic set of rules provides the causal framework that explains re-aggregation experiments, as shown in the sequence of Fig. 3a–c displaying a set of dissociated cells (two types of retinal cells) evolves to a segregated structure{{cite key="CR76" doi="10.1103/PhysRevLett.75.2244" pmid="10059250" label="76." text="Mombach et al., 1995"}}. Following these basic principles, orthogonal cell adhesion toolboxes have been designed to exploit the weight hierarchy, leading to synthetic programmable morphologies{{cite key="CR77" doi="10.1016/j.cell.2018.06.041" pmid="30033369" label="77." text="Glass et al., 2018"}},{{cite key="CR78" doi="10.1038/s41586-022-05622-z" pmid="36509107" label="78." text="Stevens, 2023"}}. Furthermore, using a stochastic recombinase genetic switch allows programmable symmetry breaking and commitment to downstream cell fates{{cite key="CR79" doi="10.1016/j.cels.2023.08.001" pmid="37689062" label="79." text="Wauford, 2023"}}. This synthetic induction of SB could be an important step towards inducing differentiation in organoids.Fig. 3A space for synthetic embodied MC.Spatial self-organization (SO) rules associated with cell-cell nonlinear interactions are responsible for SO phenomena such as re-aggregation of tissues (**a**–**c**) due to differential adhesion (image adapted from ref. {{cite key="CR76" doi="10.1103/PhysRevLett.75.2244" pmid="10059250" label="76." text="Mombach et al., 1995"}}). This SO rule is part of the processes shaping MC embodied complexity, captured in (**d**) using a 3D space for natural (dark spheres) and engineered or artificially evolved multicellular systems (light spheres). Each system is located in terms of its relative positions, not in quantitative terms. Here, the three axes include (**a**) spatial complexity (how different cells are distributed over space), (**b**) developmental complexity (the relative relevance of self-organization and hierarchy participates in the building of the agent) and (**c**) computational complexity axis. The latter aims to capture the complexity of the computational decision-making actions displayed by each system. The current synthetic MC designs occupy the left corner, where synthetic circuits (dark grey) and embodied systems (light grey) are highlighted. A large void on the right reminds us of the large gap between current achievements and the natural counterparts of MC complexity.

The predictable nature of these designs faces challenges when dealing with the reality of more complex cellular aggregates and developmental processes. Along with symmetry breaking, population growth and the role played by physical forces beyond differential adhesion need to be considered, as well as intrinsic properties of cells and tissues as agential materials{{cite key="CR26" doi="10.1038/s44222-022-00001-9" label="26." text="Davies et al., 2023"}}.

## Synthetic morphology and agential materials

The predictable nature of the previous examples becomes less reliable as we move towards complex MC systems, from organs to full organisms. The lack of predictability is due to the nonlinear nature of the genotype-phenotype mapping (see Box 2). In a formal fashion, it is a mapping *Ω* between the space of genotypes \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym}
 \usepackage{amsfonts}
 \usepackage{amssymb}
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\mathcal{G}}G and the space of (possible) phenotypes *Φ*:10\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym}
 \usepackage{amsfonts}
 \usepackage{amssymb}
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \Omega :{\mathcal{G}}\longrightarrow \Phi.Ω:G⟶Φ.In a nutshell, while the nature of adhesion rules allows programmable designs, living agents are the result of developmental programs that require growth and self-organisation, as well as regeneration, reproduction and behaviour. The information at the level of genes and gene-gene interactions will typically be incomplete in explaining the next complexity layers because the phenotype is not only the result of open-loop emergent complexity, but of directed navigation of anatomical morphospace guided by perception-action loops and setpoints encoded in bioelectrical, biochemical, and biomechanical properties. One crucial but traditionally ignored aspect is the presence of agency, i.e., the capacity for goal-directed changes to one’s self and the environment{{cite key="CR27" doi="10.1007/s00018-023-04790-z" pmid="37156924" label="27." text="27."}},{{cite key="CR80" label="80." text="80."}}. Agency itself is not only a general feature of life but also a multiscale property, because living organisms are composed of numerous layers of overlapping cooperating and competing agents which distort the option landscape for their parts and provide abstraction layers of competent subroutines for the systems they in turn comprise (?). Two synthetic counterparts to these MC agents are discussed here: organoids and living robots.

One successful implementation of embodied MC systems is provided by organoids, representing the last part of a timeline starting from re-aggregation experiments{{cite key="CR81" doi="10.1152/ajpcell.00120.2020" pmid="32459504" label="81." text="Corrò et al., 2020"}},{{cite key="CR82" doi="10.1126/science.1247125" pmid="25035496" label="82." text="Lancaster et al., 2014"}}. In a nutshell, organoids are in vitro tissue-engineered cell models that can behave as miniature versions of the full-fledged organs they represent. Along with the self-organised component of their development{{cite key="CR83" doi="10.1038/nature11859" pmid="23325214" label="83." text="Sasai, 2013"}}, we need to use adult stem cells or pluripotent stem cells. The latter, in particular, have been exploited to generate different organoids, bringing the right conditions for a given set of cell types to emerge and get together. Afterwards, cell-cell interactions, both in signalling and mechanic forces, take control of morphodynamics.

Stem cell engineering has been used to study gene circuits and physical cues in morphogenesis. One particularly groundbreaking work was the self-organized emergence of optic cup organoids, later followed by brain organoids with regional identities using soluble compounds{{cite key="CR83" doi="10.1038/nature11859" pmid="23325214" label="83." text="Sasai, 2013"}}. In all these cases, one major challenge is reproducibility, making organoids scalable and closer to their reference organs, and generating vascular or neural networks for realistic contexts. It is worth noting that improvements in the field have benefited from the emulation of native tissue properties like stiffness and geometry. Similar results in whole embryo models, known as gastruloids, reveal symmetry-breaking mechanisms and axis formation in models of early embryogenesis{{cite key="CR84" doi="10.1038/s41586-020-2383-9" pmid="32528178" label="84." text="Moris, 2020"}},{{cite key="CR85" doi="10.1038/s41586-018-0578-0" pmid="30283134" label="85." text="Beccari, 2018"}}.

The previous case studies lack two critical components of MC complexity. One is the order for free resulting from intrinsic system properties, which allow the material to exploit its nested multiscale competency. Secondly, two innovations were required for the rise of cognitive complexity in metazoans: movement and sight{{cite key="CR86" label="86." text="86."}}. Movement is likely a precondition for the rise of *the first* multicellular cognitive agents{{cite key="CR87" label="87." text="87."}},{{cite key="CR88" doi="10.1016/j.jtbi.2005.08.038" pmid="16236324" label="88." text="Jablonka et al., 2006"}}. Perhaps not surprisingly, it has been also suggested that these new classes of MC agents emerged around the Cambrian explosion with the rise of predators and associative learning{{cite key="CR89" doi="10.1016/j.jtbi.2010.06.017" pmid="20558182" label="89." text="Ginsburg et al., 2010"}}–{{cite key="CR92" doi="10.1017/pab.2021.46" label="92." text="Hsieh et al., 2022"}}. Along with sensors, it allows the existence of behavioural patterns. Can these nontrivial features be implemented in engineered MC agents? Are the synthetic designs necessarily grounded in engineered gene networks or signalling circuits?

Biology features problem-solving at each level of organisation—a kind of agential material with agendas, homeostatic loops, and the ability to maximize or minimize specific goal states with various degrees of robustness despite novel circumstances. This is well-known in neuroscience, where the CNS provides a learning interface that allows simple stimuli, such as reward and punishment, to drive complex internal rearrangements that the trainer could not achieve via micromanaging the molecular details. Numerous examples of learning{{cite key="CR93" doi="10.1109/JPROC.2022.3162791" label="93." text="Gunawardena, 2022"}}, problem-solving, and optimization in biological systems such as molecular networks, cells, and tissues represent highly tractable targets for engineering top-down. The previously discussed examples cannot incorporate many aspects of agency we can find in the living world. The gap in the space of Fig. 2a is a reminder that designed computational circuits and programmable spheroids impose some restrictions on the behavioural repertoire of these constructs. There is a twilight zone that requires extra features capable of exploiting the intrinsic agential properties of cells and tissues.

A novel approach to the previous questions that provides one way to explore the voids in these spaces is provided by Xenobots{{cite key="CR13" doi="10.1073/pnas.1910837117" pmid="31932426" label="13." text="Kriegman et al., 2020"}} and Anthrobots{{cite key="CR94" doi="10.1002/advs.202303575" pmid="38032125" label="94." text="Gumuskaya, 2024"}}, which show that endogenous functional capacities can be reached with no genetic editing or synthetic circuits. Xenobots are constructed from the skin and heart cells of the African clawed frog (*Xenopus laevis*). These choices allow them to move in predictable ways, pushing objects and working collectively (although their learning capacity and ability to achieve specific ends is only beginning to be investigated). Moreover, because of the chosen cells, they have self-repair properties. Importantly, they were designed using an evolutionary optimization algorithm that explored the space of soft physical shapes that could crawl in (a virtual) space. The optimal shapes were then sculpted in living tissue using microsurgery{{cite key="CR13" doi="10.1073/pnas.1910837117" pmid="31932426" label="13." text="Kriegman et al., 2020"}},{{cite key="CR14" doi="10.1089/soro.2022.0142" pmid="37083430" label="14." text="Blackiston et al., 2023"}}. Anthrobots, on the other hand, are self-constructed moving spheroids obtained out of human lung cells that allow cilia-driven propulsion. By contrast to Xenobots, they require no evolutionary algorithms, manual sculpting, or embryonic tissues. Instead, they grow and self-organize into three-dimensional, living structures. Through precise biological and chemical cues, the cells naturally assemble into functional forms that can move and interact with their environment.

In both cases, instead of implementing desired functionality explicitly with transcriptional circuits, these living robots featured no genetic editing or synthetic circuits. Their capabilities, such as group reproduction, repair of neural wounds, etc., are endogenous and novel functions controlled by behaviour-shaping, not bottom-up engineering.

Regenerating and developing systems offer numerous examples of biological systems navigating the anatomical morphospace to solve novel problems. This capacity is a highly tractable set of built-in software modules accessible to the bioengineer, in addition to the specific pathways and molecules that are usually targeted. More recently, it has been claimed that living tissue can be understood (and efficiently controlled) as an agential material—a substrate with its own competencies and agendas in transcriptional, anatomical and physiological problem spaces that can be manipulated using the tools of behaviour science, not only biochemistry{{cite key="CR95" doi="10.3390/e24060819" pmid="35741540" label="95." text="Fields et al., 2022"}}. Indeed, work to understand the policies by which the homeodynamic set points scale, from the humble metabolic goals of single cells to the dynamic maintenance of grandiose construction projects such as regenerating limbs, has led to new approaches to combat the failure of this scaling, in the form of cancer{{cite key="CR96" doi="10.1242/dmm.010835" pmid="23471912" label="96." text="Chernet et al., 2013"}},{{cite key="CR97" doi="10.1016/j.pbiomolbio.2021.04.007" pmid="33961843" label="97." text="Levin, 2021"}}.

The three classes of synthetic MC systems reveal a very wide space of possibilities for further exploration. On one hand, the combinatorial nature of genetic circuits and programmable adhesion hierarchies provides a potential source of logic functionalities that can be combined with other features, particularly embodied architectures. On the other hand, the realization that key aspects of agency can be available for free, both in living tissues and in engineered biobots, reveals some unexpected properties of living matter that could be exploited to understand evolutionary constraints to the evolution of MC forms{{cite key="CR15" label="15." text="15."}},{{cite key="CR16" doi="10.1016/S0016-6995(89)80006-3" label="16." text="Alberch, 1989"}},{{cite key="CR98" doi="10.1086/414425" label="98." text="Smith, 1985"}} while pushing the boundaries of the possible. In the next section, we propose several open problems regarding this potential for synthetic multicellularity.

## Open problems

## Synthetic developmental programs: the possible and the actual

The suggestion that there is a universal toolkit defining a finite set of dynamical patterning modules{{cite key="CR8" doi="10.1126/science.1222003" pmid="23066074" label="8." text="Newman, 2012"}} could be studied within the synthetic MC framework. The programmable design of MC aggregates using adhesion molecules and symmetry-breaking mechanisms{{cite key="CR79" doi="10.1016/j.cels.2023.08.001" pmid="37689062" label="79." text="Wauford, 2023"}} would be one example within this validation of the theory. The advantages provided by scalable generation of cell types{{cite key="CR73" doi="10.1126/science.abg9765" pmid="35050677" label="73." text="Zhu et al., 2022"}} and that can recapitulate the Waddington landscape concept{{cite key="CR99" doi="10.1016/j.cub.2012.03.045" pmid="22677291" label="99." text="Ferrell, 2012"}}, combined with using other developmental modules (introducing polarity or dynamic oscillations), could lead to a taxonomy of possible embodied designs.

## Embodied memory and learning

Current synthetic designs dealing with memory circuits rely on the standard approach of electronic switches. Synthetic flip-flops have been implemented using MC consortia{{cite key="CR100" doi="10.1021/acssynbio.5b00252" pmid="27439436" label="100." text="Urrios, 2016"}}, and theoretical models have shown how learning could be implemented using MC consortia{{cite key="CR58" doi="10.1098/rsif.2017.0158" pmid="28404872" label="58." text="Macia et al., 2017"}}. Can we move beyond these standard metaphors? It has been shown that learning in living systems can occur without a neural substrate{{cite key="CR93" doi="10.1109/JPROC.2022.3162791" label="93." text="Gunawardena, 2022"}} and that GRNs and pathways can learn with no genetic changes needed{{cite key="CR101" doi="10.1016/j.isci.2021.102131" pmid="33748699" label="101." text="Biswas et al., 2021"}},{{cite key="CR102" doi="10.3390/ijms24010285" pmid="36613729" label="102." text="Biswas et al., 2022"}}. Moreover, memory can also be mediated by electrical, rather than biochemical, signals, as shown recently in bacterial biofilms{{cite key="CR103" doi="10.1016/j.cels.2020.04.002" pmid="32343961" label="103." text="Yang, 2020"}}. Learning can also be implemented at the global regulatory network level to interpret the nonlinear high-dimensional projection of time-dependent external signals by intracellular recurrent networks of genes and proteins{{cite key="CR104" doi="10.1063/1.5039861" pmid="30384649" label="104." text="Gabalda-Sagarra et al., 2018"}},{{cite key="CR105" doi="10.1016/j.bbrc.2024.150301" pmid="38971000" label="105." text="Vidal-Saez et al., 2024"}}. New MC constructs using organoids or biobots could benefit from memory enhancements grounded in these novel views.

## Synthetic collective intelligence

One dominant form of intelligent behaviour that rules the biosphere outside standard brains is based on collective intelligence (CI). In general terms, it refers to the enhanced capacity that emerges from the collective interactions among agents in a group, resulting in solutions that cannot be explained in terms of single individual actions. Insect societies provide the standard example{{cite key="CR106" label="106." text="106."}}–{{cite key="CR109" label="109." text="109."}}. It has been conjectured that the conceptual basis for CI can be translated into synthetic CI counterparts{{cite key="CR57" doi="10.1016/j.biosystems.2016.01.002" pmid="26868302" label="57." text="Solé, 2016"}}. Moreover, electrical transmission of information in biofilms has shown the unexpected potential{{cite key="CR110" doi="10.1038/nature15709" pmid="26503040" label="110." text="Prindle, 2015"}},{{cite key="CR111" doi="10.1016/j.cels.2018.06.005" pmid="30056004" label="111." text="Larkin, 2018"}} that reminds us of some general principles of neuronal tissue dynamics{{cite key="CR112" doi="10.1098/rstb.2018.0382" pmid="31006362" label="112." text="Martinez-Corral et al., 2019"}}. In recent years, collective intelligence has been recognized as a general principle in agential MC systems beyond animal societies{{cite key="CR22" doi="10.1038/s42003-024-06037-4" pmid="38548821" label="22." text="McMillen et al., 2024"}}. Moreover, it has been pointed out that multicellular organisms and social insect colonies share fundamental common organizing principles{{cite key="CR113" doi="10.1088/1478-3975/10/3/035001" pmid="23735467" label="113." text="Libby et al., 2013"}}. Could we use synthetic MC designs to explore this connection? Can we exploit general information-sharing and processing principles in MC agents to build novel forms of embodied CI?

## Synthetic neural cognition

Recent advances in microfabrication are allowing the development of precision neuroengineering methods through which neurons in in vitro cultures can be connected to one another in pre-designed ways{{cite key="CR114" doi="10.1126/sciadv.aau4914" pmid="30443598" label="114." text="Yamamoto, 2018"}}. These advances are revealing, for instance, the importance of modularity in the emerging activity of neural networks{{cite key="CR115" doi="10.1126/sciadv.ade1755" pmid="37624893" label="115." text="Yamamoto, 2023"}}, and pave the way for the design of prescribed collective activity in neuronal assemblies. Can they inspire the development of augmented embodied agents to expand the cognitive potential of spheroids, organoids or Xenobots? One obvious possibility is to follow the path of standard synthetic circuit design on a new scale: instead of using single cells as a chassis for engineered circuits, use whole cell assemblies as the chassis for engineered cell types carrying computational circuits.

## Synthetic proto-organisms and life cycles

One challenge for synthetic MC designs is the design and development of complex assemblies that can be considered simple forms of organisms, developing from single cells in predictable ways and able to self-replicate themselves. Theoretical and computational models{{cite key="CR113" doi="10.1088/1478-3975/10/3/035001" pmid="23735467" label="113." text="Libby et al., 2013"}},{{cite key="CR116" doi="10.1038/s41559-019-0940-0" pmid="31285576" label="116." text="Staps et al., 2019"}}, have shown that a discrete set of life cycles seems possible. What kind of life cycles can be obtained from synthetic designs? A minimal synthetic design should include the growth of a whole assembly from a single cell and the potential for some cells in the assembly to leave it by detaching from other cells, which should then be able to repeat the growth process. A successful example of such a synthetic counterpart of a life cycle is provided by the snowflake yeast model system{{cite key="CR11" doi="10.1073/pnas.1115323109" pmid="22307617" label="11." text="Ratcliff et al., 2012"}}, a strain was been engineered to form groups via aggregation or via clonal development, and then evolved over many generations{{cite key="CR117" doi="10.7554/eLife.84336" pmid="37889142" label="117." text="Pentz, 2023"}}. The experiments and models give support of clonal development favouring selection at the group rather than the cellular level. Anthrobots, on the other hand, also possess some key components for such a goal: they develop in a predictable way from single stem cells, complete their developmental path into a multicellular spheroid (with variable size), display phenotypic traits (associated with a variable shape), and display simple behavioural patterns including the ability to heal neural wounds. Xenobots, on the other hand, can display a remarkable (and once again, unexpected) property of organismality: self-reproduction{{cite key="CR118" doi="10.1073/pnas.2112672118" pmid="34845026" label="118." text="Kriegman et al., 2021"}}: the Xenobot autonomously constructs copies of itself using available materials in its environment. Is this an indication that there are multiple paths to build autonomous organisms and their life cycles? Further insight concerning the rise of synthetic MC systems is provided by and ecological scaffolding framework in which MC emerges after cells modify the environment that later becomes the scaffold giving rise to MC individuality{{cite key="CR119" doi="10.1038/s41467-024-50625-1" pmid="39095362" label="119." text="Doulcier et al., 2024"}}.

## Building novel organs

The organ level of organization is a missing component of current theories of organismality. Although they are identified as discrete modules within animal bodies, we do not have a systems-level theory that provides predictable insights concerning their expected agency, number, nature and embedding within systems{{cite key="CR75" doi="10.1039/c5ib00324e" pmid="27032985" label="75." text="Ollé-Vila et al., 2016"}},{{cite key="CR120" doi="10.1007/s12052-008-0076-1" label="120." text="Gregory, 2008"}}. One possible path towards a better understanding of these mesoscale structures would be the synthesis of novel organs. A proof of concept would require building a stable, self-maintaining structure within a model organism and being able to perform a given functionality. Some inspiration in this context can come from the developmental processes leading to nest construction in social insects{{cite key="CR121" doi="10.1002/(SICI)1099-0526(199807/08)3:6<15::AID-CPLX3>3.0.CO;2-V" label="121." text="Theraulaz et al., 1998"}}–{{cite key="CR123" doi="10.1007/s11721-010-0049-1" label="123." text="Turner, 2011"}}, where self-organization, broken symmetries and specialised parts emerge (and are maintained and regenerated) out of swarm intelligence.

## Multiscale synthetic holobionts

Current and future synthetic biology applications in the biomedical context often involve single UC agents as potential carriers. One major field of research involves the study of synthetic microbes used to repair dysbiotic microbiomes{{cite key="CR124" doi="10.1002/biot.201600099" pmid="28133942" label="124." text="Foo et al., 2017"}},{{cite key="CR125" doi="10.1002/biot.201700159" pmid="28976641" label="125." text="Dou et al., 2018"}} or even terraforming extant ecosystems{{cite key="CR126" doi="10.1186/s13062-015-0064-7" pmid="26187273" label="126." text="Solé et al., 2015"}},{{cite key="CR127" doi="10.3390/life10020014" pmid="32050455" label="127." text="Conde-Pueyo, 2020"}}. In all these cases, we deal with the holobiont: an organism that contains other organisms, defining an ecological unit{{cite key="CR128" doi="10.1038/nature23292" pmid="28770836" label="128." text="Foster et al., 2017"}}. However, ongoing research reveals that we might need to expand this towards how MC agents can also interact with a context defined by tissues, organs or another organism. This includes the repair behaviour displayed by Anthrobots{{cite key="CR94" doi="10.1002/advs.202303575" pmid="38032125" label="94." text="Gumuskaya, 2024"}} and the swimming microrobots made out of algae and coated with nanoparticles, used to deliver drugs directly to metastatic lung tumours{{cite key="CR129" doi="10.1126/sciadv.adn6157" pmid="38865468" label="129." text="Zhang, 2024"}}. Could MC agents persistently coexist (maintaining their individuality) with tissues and organs within organisms, defining a new class of synthetic holobionts?

## Synthetic behaviour

Work in minimal animals such as *C. elegans* has shown that sophisticated experience-dependent behaviour, such as salt attraction or repulsion depending on previous cultivation conditions{{cite key="CR130" doi="10.1038/ncomms3210" pmid="23887678" label="130." text="Kunitomo, 2013"}},{{cite key="CR131" doi="10.1038/s41467-022-30279-7" pmid="35624091" label="131." text="Hiroki, 2022"}}, is encoded by small protein circuits in a single synapse{{cite key="CR132" doi="10.1016/j.bpj.2024.05.008" pmid="38815587" label="132." text="Vidal-Saez et al., 2024"}}. This multiscale simplicity level encourages designing similarly complex behaviours in synthetic minimal animals. Moreover, the study of basal cognition opens new avenues to define behaviour{{cite key="CR133" doi="10.1098/rstb.2019.0750" pmid="33487107" label="133." text="Lyon et al., 2021"}}. Robots have been extensively used to study the evolution of adaptive behaviour{{cite key="CR134" doi="10.1145/2493883" label="134." text="Bongard, 2013"}},{{cite key="CR135" label="135." text="135."}} An interesting avenue could be to use Xenobots to study fossil behaviour{{cite key="CR136" doi="10.1038/scientificamerican0867-72" label="136." text="Seilacher, 1967"}} as represented by the tracks or burrows of ancient animals, which has been studied using robot models{{cite key="CR137" doi="10.1666/11008.1" label="137." text="Plotnick, 2012"}}. Could living robots with different levels of behavioural complexity recapitulate the taxonomy of fossil traces and help understand their origins?

## Predictable designs?

A generic problem, namely, to what extent the predictability of the MC designs is feasible, remains to be addressed{{cite key="CR138" doi="10.1038/msb4100073" pmid="16738572" label="138." text="Andrianantoandro et al., 2006"}},{{cite key="CR139" doi="10.1038/s41579-020-0372-5" pmid="32472051" label="139." text="Lopatkin et al., 2020"}}. Most synthetic systems, from UC to MC, are built to live under in vitro conditions, and those used to target tissues or organs are used as a chassis for an isolated design that is largely disconnected from the rest of the cellular circuitry. In this context, one central topic within the study of how MC evolves concerns the constraints imposed by organismality on individual cells and their agential nature{{cite key="CR140" doi="10.1073/pnas.0701489104" pmid="17494748" label="140." text="Michod, 2007"}},{{cite key="CR141" label="141." text="141."}}. What kind of trade-offs are involved in the evolution of MC individuals? One fascinating concept, also to be addressed by synthetic biology, is the presence of a *complexity drain*, i.e. a loss of functional diversity at the cellular level as functional demands are transferred to the higher MC level{{cite key="CR142" doi="10.1111/j.0014-3820.2002.tb01357.x" pmid="11989676" label="142." text="McShea, 2002"}}. The dream of understanding this hierarchical complexity under a top-down view, in ways close to standard engineering{{cite key="CR143" doi="10.1016/s1535-6108(02)00133-2" pmid="12242150" label="143." text="Lazebnik, 2002"}} might be limited by the non-standard, tangled nature of cellular circuits and the presence of emergent phenomena. Although emergence is on our side in many ways{{cite key="CR24" doi="10.1016/j.cbpa.2019.04.006" pmid="31102790" label="24." text="Ebrahimkhani et al., 2019"}}, shaping organoids and allowing behaviour out of form, we lack a general picture of the limits of what can be predicted. The voids within the spaces shown in Figs. 2 and 3 are a reminder of the difficulties associated with building MC complexity from scratch without the natural developmental context. Perhaps we must accept that we cannot engineer the way we did so far with passive materials, micromanaging everything from the bottom up. We must collaborate with the materials and take advantage of their basal cognition.

## Discussion

What determines the intrinsic complexity of organisms and developmental paths? Morphological complexity results from a highly non-linear mapping between genotype and phenotype{{cite key="CR144" doi="10.1098/rsif.2013.0918" pmid="24402915" label="144." text="Lobo et al., 2014"}}. In this context, self-organization processes beyond the gene level must be considered when dealing with tissue, organ and organismal complexity. In this perspective paper, we have examined the problem of multicellularity under the light of its synthetic counterparts. We have used a broad range of model systems to achieve this goal, including engineered microbial consortia, organoids, and biorobots (Xenobots and Anthrobots). However, the list is not exhaustive, and we have not included some fascinating case studies, such as slime moulds, which occupy an intermediate position at the boundaries between cellular and multicellular systems{{cite key="CR145" label="145." text="145."}},{{cite key="CR146" doi="10.1073/pnas.97.19.10448" pmid="10984537" label="146." text="Palsson et al., 2000"}}. Similarly, *Physarum polycephalum*, another slime mould, is a giant multinucleated but unicellular protist that exhibits multicellular-like traits associated with its morphological complexity{{cite key="CR147" label="147." text="147."}}. They are a good reminder that much needs to be explored in terms of the deep connections between UC and MC spaces.

A universal outcome of self-organization is the presence of emergent properties, i.e., qualitative properties exhibited by a system that results from interactions between units but that cannot be reduced to the properties of those units. Recent theoretical and experimental studies have shown that inspiration from the physics of phase transitions might help to deal with these emergent properties and their universal patterns{{cite key="CR148" doi="10.3389/fphy.2021.666916" label="148." text="Corominas-Murtra et al., 2021"}}–{{cite key="CR150" doi="10.1038/s41467-022-28151-9" pmid="35115507" label="150." text="Lenne et al., 2022"}}. The growing ambitions of bioengineering towards creating artificial macroscopic systems face dealing with emergent patterns, emergent (primitive) cognition and their scalability. All in all, we have a real world where our goal of designing increasingly complex cell assemblies is challenged by the underlying nonlinearities that connect genotypes and phenotypes. Figure 4 summarises these difficulties using a metaphor: Waddington’s Demon. This hypothetical creature is inspired by the famous Laplace’s Demon, proposed by Pierre-Simon Laplace, capable of knowing the precise location and momentum of every atom in the universe. This information could predict the past and future of every particle, demonstrating a deterministic universe where the future is entirely predictable given complete knowledge of the present. Waddington’s demon, on the other hand, using all the available molecular information at the cellular and subcellular scales, tries to predict the outcome of all the microscopic interactions, but now failing to succeed due to the emergent nature of multicellular systems. The uncertainties of this mapping might be reduced by the presence of constraints{{cite key="CR16" doi="10.1016/S0016-6995(89)80006-3" label="16." text="Alberch, 1989"}},{{cite key="CR17" doi="10.1007/BF00123979" pmid="1874440" label="17." text="Alberch, 1991"}} and the universal properties associated with pattern-forming mechanisms{{cite key="CR8" doi="10.1126/science.1222003" pmid="23066074" label="8." text="Newman, 2012"}}. In this context, theoretical and computational models help us test the different levels of uncertainty and how they depend on the presence of modularity and hierarchy{{cite key="CR151" doi="10.1007/s11047-013-9398-1" label="151." text="Doursat et al., 2013"}}–{{cite key="CR153" doi="10.1126/scirobotics.aau9178" pmid="33141694" label="153." text="Slavkov, 2018"}}.Fig. 4Prediction and emergence in multicellularity.One major challenge for synthetic multicellular designs is associated with the lack of predictability that would be in place if the genotype-phenotype map were simple and different scales reducible to lower-level entities. Here we depict the “Waddington demon'': an idealized entity trying to predict higher-scale structures (organs, embryos or organisms) from the observable microscopic dynamics (genes, gene interactions and early developmental states). This cartoon summarizes the difficulties in predicting multicellular complexity, both within developmental biology and in bioengineering. Because of emergent phenomena, such a prediction might be difficult to achieve unless we use the right scale, ignoring the details on the lower levels (drawing by R. Solé).

Is the emergent nature of MC complexity a sharp obstacle to our understanding of how cells self-organize into tissues, organs or even organisms? Perhaps not. Although predicting precise properties of a given layer in the MC hierarchy from lower-level information might be very difficult or even impossible, some universal features might come to our help. The presence of a set of basic building blocks of developmental complexity, as defined by the developmental toolkit{{cite key="CR8" doi="10.1126/science.1222003" pmid="23066074" label="8." text="Newman, 2012"}} points to a potentially limited repertoire of possibilities, matching the pervasive character of evolutionary convergence{{cite key="CR154" label="154." text="154."}},{{cite key="CR155" doi="10.1098/rsfs.2024.0010" pmid="39464646" label="155." text="155."}}. Some structural properties of MC complexity might also be universal, including three layers in embryonic development or fundamental body symmetries. Our synthetic alternative to the natural world might be useful to determine if these commonalities (as well as the forbidden solutions) are due to contingencies, optimality or inevitable emergence.

Synthetic biology, stem cell-derived organoids, and the synthesis of living robots allow us to interrogate nature in novel ways, explicitly considering emergent properties that allow experimental validation of hypotheses and formulating models that deal with self-organization and agency. These tools can collectively bridge the gap between cellular- and tissue/organ-level biological models, resulting in a more realistic, functionally meaningful representation of the in vivo tissue spatial structures and the interactions between the cellular and extracellular environments. Organoid designs offer a unique opportunity to analyse the nature of emergence and the limits imposed by context and self-organization on the generative potential of bioengineering, while Xenobots and Anthrobots are the front layers that will help us understand complex biology at the organismal level, from development to behaviour. All the lessons obtained by answering the open problems discussed above will be instrumental to understanding the evolution of complexity and they will also allow the development of new ways to deal with health and disease beyond the molecular and cellular scales. Agential interventions could be used to learn about the state of tissues or to execute repairs.

## Bibliography

- {{cite key="CR1" doi="10.1146/annurev.earth.031208.100209" label="1." text="Knoll, 2011"}}
- {{cite key="CR2" doi="10.1146/annurev.ecolsys.36.102403.114735" label="2." text="Grosberg et al., 2007"}}
- {{cite key="CR3" doi="10.3389/fpsyg.2019.02688" pmid="31920779" label="3." text="Levin, 2019"}}
- {{cite key="CR4" doi="10.1016/j.tig.2007.01.005" pmid="17275133" label="4." text="Ruiz-Trillo, 2007"}}
- {{cite key="CR6" doi="10.1038/nrg.2017.21" pmid="28479598" label="6." text="Sebé-Pedrós et al., 2017"}}
- {{cite key="CR7" doi="10.1387/ijdb.072481sn" pmid="19378259" label="7." text="Newman et al., 2009"}}
- {{cite key="CR8" doi="10.1126/science.1222003" pmid="23066074" label="8." text="Newman, 2012"}}
- {{cite key="CR9" doi="10.1109/MCS.2001.939938" label="9." text="Lloyd, 2001"}}
- {{cite key="CR138" doi="10.1038/msb4100073" pmid="16738572" label="138." text="Andrianantoandro et al., 2006"}}
- {{cite key="CR73" doi="10.1126/science.abg9765" pmid="35050677" label="73." text="Zhu et al., 2022"}}
- {{cite key="CR78" doi="10.1038/s41586-022-05622-z" pmid="36509107" label="78." text="Stevens, 2023"}}
- {{cite key="CR12" doi="10.1038/s41598-019-39558-8" pmid="30787483" label="12." text="Herron, 2019"}}
- {{cite key="CR156" doi="10.1038/s41467-021-23104-0" pmid="33990594" label="156." text="Bozdag et al., 2021"}}
- {{cite key="CR10" doi="10.1046/j.1525-142x.2001.003002084.x" pmid="11341677" label="10." text="Salazar-Ciudad et al., 2001"}}
- {{cite key="CR11" doi="10.1073/pnas.1115323109" pmid="22307617" label="11." text="Ratcliff et al., 2012"}}
- {{cite key="CR13" doi="10.1073/pnas.1910837117" pmid="31932426" label="13." text="Kriegman et al., 2020"}}
- {{cite key="CR14" doi="10.1089/soro.2022.0142" pmid="37083430" label="14." text="Blackiston et al., 2023"}}
- {{cite key="CR15" label="15." text="15."}}
- {{cite key="CR16" doi="10.1016/S0016-6995(89)80006-3" label="16." text="Alberch, 1989"}}
- {{cite key="CR17" doi="10.1007/BF00123979" pmid="1874440" label="17." text="Alberch, 1991"}}
- {{cite key="CR18" doi="10.1007/BF02459572" pmid="2185858" label="18." text="Turing, 1990"}}
- {{cite key="CR19" doi="10.1002/bies.201100031" pmid="22102361" label="19." text="Huang, 2012"}}
- {{cite key="CR20" doi="10.1103/PhysRevLett.84.6130" pmid="10991141" label="20." text="Furusawa et al., 2000"}}
- {{cite key="CR21" doi="10.1098/rspb.2012.2770" pmid="23363630" label="21." text="Nadell, 2013"}}
- {{cite key="CR22" doi="10.1038/s42003-024-06037-4" pmid="38548821" label="22." text="McMillen et al., 2024"}}
- {{cite key="CR23" doi="10.1098/rstb.2015.0438" pmid="27431516" label="23." text="Solé, 2016"}}
- {{cite key="CR24" doi="10.1016/j.cbpa.2019.04.006" pmid="31102790" label="24." text="Ebrahimkhani et al., 2019"}}
- {{cite key="CR25" doi="10.1126/science.add9666" pmid="36423299" label="25." text="Martínez-Ara et al., 2022"}}
- {{cite key="CR26" doi="10.1038/s44222-022-00001-9" label="26." text="Davies et al., 2023"}}
- {{cite key="CR27" doi="10.1007/s00018-023-04790-z" pmid="37156924" label="27." text="27."}}
- {{cite key="CR28" doi="10.1007/s10439-013-0902-7" pmid="24006130" label="28." text="Kamm et al., 2013"}}
- {{cite key="CR29" doi="10.1063/1.5038337" pmid="31069321" label="29." text="29."}}
- {{cite key="CR30" doi="10.3389/fevo.2021.650726" label="30." text="Bongard et al., 2021"}}
- {{cite key="CR31" doi="10.3390/biomimetics8010110" pmid="36975340" label="31." text="Bongard et al., 2023"}}
- {{cite key="CR32" doi="10.1146/annurev.biophys.050708.133652" pmid="20192780" label="32." text="Bashor et al., 2010"}}
- {{cite key="CR36" doi="10.1126/science.1242782" pmid="24503857" label="36." text="Youk et al., 2014"}}
- {{cite key="CR37" label="37." text="37."}}
- {{cite key="CR39" doi="10.1145/3635470" pmid="41867488" label="39." text="Goñi-Moreno, 2024"}}
- {{cite key="CR40" doi="10.1038/nature09565" pmid="21150903" label="40." text="Tamsir et al., 2011"}}
- {{cite key="CR43" doi="10.1371/journal.pcbi.1004685" pmid="26829588" label="43." text="Macia, 2016"}}
- {{cite key="CR44" doi="10.1038/nature03461" pmid="15858574" label="44." text="Basu et al., 2005"}}
- {{cite key="CR45" doi="10.1039/c4cs00114a" pmid="25017039" label="45." text="Song et al., 2014"}}
- {{cite key="CR46" doi="10.1016/j.gde.2007.05.002" pmid="17624758" label="46." text="Steinberg, 2007"}}
- {{cite key="CR47" doi="10.1016/B978-0-12-385065-2.00006-2" pmid="21501752" label="47." text="Krens et al., 2011"}}
- {{cite key="CR48" doi="10.1111/j.1469-7580.2008.00896.x" pmid="18510501" label="48." text="Davies, 2008"}}
- {{cite key="CR49" doi="10.1006/jtbi.1994.1211" label="49." text="Hopfield, 1994"}}
- {{cite key="CR50" doi="10.1016/j.jtbi.2019.06.002" pmid="31173758" label="50." text="Nicholson, 2019"}}
- {{cite key="CR51" doi="10.1016/j.copbio.2006.09.001" pmid="16978856" label="51." text="Voigt, 2006"}}
- {{cite key="CR55" doi="10.1016/j.cels.2020.08.002" pmid="32916097" label="55." text="Dannenfelser, 2020"}}
- {{cite key="CR56" doi="10.1038/s41467-021-24695-4" pmid="34285228" label="56." text="Vidiella, 2021"}}
- {{cite key="CR57" doi="10.1016/j.biosystems.2016.01.002" pmid="26868302" label="57." text="Solé, 2016"}}
- {{cite key="CR58" doi="10.1098/rsif.2017.0158" pmid="28404872" label="58." text="Macia et al., 2017"}}
- {{cite key="CR59" doi="10.1007/s11047-013-9380-y" label="59." text="Solé et al., 2013"}}
- {{cite key="CR100" doi="10.1021/acssynbio.5b00252" pmid="27439436" label="100." text="Urrios, 2016"}}
- {{cite key="CR41" doi="10.1038/nature09679" pmid="21150900" label="41." text="Regot, 2011"}}
- {{cite key="CR63" doi="10.1371/journal.pone.0081248" pmid="24586222" label="63." text="Macia et al., 2014"}}
- {{cite key="CR60" doi="10.1098/rstb.2019.0325" pmid="32089118" label="60." text="Solé et al., 2020"}}
- {{cite key="CR61" doi="10.1038/scientificamerican0203-52" pmid="12561458" label="61." text="Koza et al., 2003"}}
- {{cite key="CR62" doi="10.1038/ncomms1516" pmid="22009040" label="62." text="Wang et al., 2011"}}
- {{cite key="CR64" doi="10.1162/1064546053278919" pmid="15811225" label="64." text="Moreno et al., 2005"}}
- {{cite key="CR66" label="66." text="66."}}
- {{cite key="CR67" label="67." text="67."}}
- {{cite key="CR68" doi="10.1017/S0094837300012641" label="68." text="Valentine et al., 1994"}}
- {{cite key="CR69" doi="10.1016/0022-5193(69)90015-0" pmid="5803332" label="69." text="Kauffman, 1969"}}
- {{cite key="CR70" label="70." text="70."}}
- {{cite key="CR71" doi="10.1371/journal.pone.0004872" pmid="19283068" label="71." text="Koseska et al., 2009"}}
- {{cite key="CR72" doi="10.1038/35002131" pmid="10659857" label="72." text="Gardner et al., 2000"}}
- {{cite key="CR74" label="74." text="74."}}
- {{cite key="CR75" doi="10.1039/c5ib00324e" pmid="27032985" label="75." text="Ollé-Vila et al., 2016"}}
- {{cite key="CR76" doi="10.1103/PhysRevLett.75.2244" pmid="10059250" label="76." text="Mombach et al., 1995"}}
- {{cite key="CR77" doi="10.1016/j.cell.2018.06.041" pmid="30033369" label="77." text="Glass et al., 2018"}}
- {{cite key="CR79" doi="10.1016/j.cels.2023.08.001" pmid="37689062" label="79." text="Wauford, 2023"}}
- {{cite key="CR80" label="80." text="80."}}
- {{cite key="CR81" doi="10.1152/ajpcell.00120.2020" pmid="32459504" label="81." text="Corrò et al., 2020"}}
- {{cite key="CR82" doi="10.1126/science.1247125" pmid="25035496" label="82." text="Lancaster et al., 2014"}}
- {{cite key="CR83" doi="10.1038/nature11859" pmid="23325214" label="83." text="Sasai, 2013"}}
- {{cite key="CR84" doi="10.1038/s41586-020-2383-9" pmid="32528178" label="84." text="Moris, 2020"}}
- {{cite key="CR85" doi="10.1038/s41586-018-0578-0" pmid="30283134" label="85." text="Beccari, 2018"}}
- {{cite key="CR86" label="86." text="86."}}
- {{cite key="CR87" label="87." text="87."}}
- {{cite key="CR88" doi="10.1016/j.jtbi.2005.08.038" pmid="16236324" label="88." text="Jablonka et al., 2006"}}
- {{cite key="CR89" doi="10.1016/j.jtbi.2010.06.017" pmid="20558182" label="89." text="Ginsburg et al., 2010"}}
- {{cite key="CR92" doi="10.1017/pab.2021.46" label="92." text="Hsieh et al., 2022"}}
- {{cite key="CR93" doi="10.1109/JPROC.2022.3162791" label="93." text="Gunawardena, 2022"}}
- {{cite key="CR94" doi="10.1002/advs.202303575" pmid="38032125" label="94." text="Gumuskaya, 2024"}}
- {{cite key="CR95" doi="10.3390/e24060819" pmid="35741540" label="95." text="Fields et al., 2022"}}
- {{cite key="CR96" doi="10.1242/dmm.010835" pmid="23471912" label="96." text="Chernet et al., 2013"}}
- {{cite key="CR97" doi="10.1016/j.pbiomolbio.2021.04.007" pmid="33961843" label="97." text="Levin, 2021"}}
- {{cite key="CR98" doi="10.1086/414425" label="98." text="Smith, 1985"}}
- {{cite key="CR99" doi="10.1016/j.cub.2012.03.045" pmid="22677291" label="99." text="Ferrell, 2012"}}
- {{cite key="CR101" doi="10.1016/j.isci.2021.102131" pmid="33748699" label="101." text="Biswas et al., 2021"}}
- {{cite key="CR102" doi="10.3390/ijms24010285" pmid="36613729" label="102." text="Biswas et al., 2022"}}
- {{cite key="CR103" doi="10.1016/j.cels.2020.04.002" pmid="32343961" label="103." text="Yang, 2020"}}
- {{cite key="CR104" doi="10.1063/1.5039861" pmid="30384649" label="104." text="Gabalda-Sagarra et al., 2018"}}
- {{cite key="CR105" doi="10.1016/j.bbrc.2024.150301" pmid="38971000" label="105." text="Vidal-Saez et al., 2024"}}
- {{cite key="CR106" label="106." text="106."}}
- {{cite key="CR109" label="109." text="109."}}
- {{cite key="CR110" doi="10.1038/nature15709" pmid="26503040" label="110." text="Prindle, 2015"}}
- {{cite key="CR111" doi="10.1016/j.cels.2018.06.005" pmid="30056004" label="111." text="Larkin, 2018"}}
- {{cite key="CR112" doi="10.1098/rstb.2018.0382" pmid="31006362" label="112." text="Martinez-Corral et al., 2019"}}
- {{cite key="CR113" doi="10.1088/1478-3975/10/3/035001" pmid="23735467" label="113." text="Libby et al., 2013"}}
- {{cite key="CR114" doi="10.1126/sciadv.aau4914" pmid="30443598" label="114." text="Yamamoto, 2018"}}
- {{cite key="CR115" doi="10.1126/sciadv.ade1755" pmid="37624893" label="115." text="Yamamoto, 2023"}}
- {{cite key="CR116" doi="10.1038/s41559-019-0940-0" pmid="31285576" label="116." text="Staps et al., 2019"}}
- {{cite key="CR117" doi="10.7554/eLife.84336" pmid="37889142" label="117." text="Pentz, 2023"}}
- {{cite key="CR118" doi="10.1073/pnas.2112672118" pmid="34845026" label="118." text="Kriegman et al., 2021"}}
- {{cite key="CR119" doi="10.1038/s41467-024-50625-1" pmid="39095362" label="119." text="Doulcier et al., 2024"}}
- {{cite key="CR120" doi="10.1007/s12052-008-0076-1" label="120." text="Gregory, 2008"}}
- {{cite key="CR121" doi="10.1002/(SICI)1099-0526(199807/08)3:6<15::AID-CPLX3>3.0.CO;2-V" label="121." text="Theraulaz et al., 1998"}}
- {{cite key="CR123" doi="10.1007/s11721-010-0049-1" label="123." text="Turner, 2011"}}
- {{cite key="CR124" doi="10.1002/biot.201600099" pmid="28133942" label="124." text="Foo et al., 2017"}}
- {{cite key="CR125" doi="10.1002/biot.201700159" pmid="28976641" label="125." text="Dou et al., 2018"}}
- {{cite key="CR126" doi="10.1186/s13062-015-0064-7" pmid="26187273" label="126." text="Solé et al., 2015"}}
- {{cite key="CR127" doi="10.3390/life10020014" pmid="32050455" label="127." text="Conde-Pueyo, 2020"}}
- {{cite key="CR128" doi="10.1038/nature23292" pmid="28770836" label="128." text="Foster et al., 2017"}}
- {{cite key="CR129" doi="10.1126/sciadv.adn6157" pmid="38865468" label="129." text="Zhang, 2024"}}
- {{cite key="CR130" doi="10.1038/ncomms3210" pmid="23887678" label="130." text="Kunitomo, 2013"}}
- {{cite key="CR131" doi="10.1038/s41467-022-30279-7" pmid="35624091" label="131." text="Hiroki, 2022"}}
- {{cite key="CR132" doi="10.1016/j.bpj.2024.05.008" pmid="38815587" label="132." text="Vidal-Saez et al., 2024"}}
- {{cite key="CR133" doi="10.1098/rstb.2019.0750" pmid="33487107" label="133." text="Lyon et al., 2021"}}
- {{cite key="CR134" doi="10.1145/2493883" label="134." text="Bongard, 2013"}}
- {{cite key="CR135" label="135." text="135."}}
- {{cite key="CR136" doi="10.1038/scientificamerican0867-72" label="136." text="Seilacher, 1967"}}
- {{cite key="CR137" doi="10.1666/11008.1" label="137." text="Plotnick, 2012"}}
- {{cite key="CR139" doi="10.1038/s41579-020-0372-5" pmid="32472051" label="139." text="Lopatkin et al., 2020"}}
- {{cite key="CR140" doi="10.1073/pnas.0701489104" pmid="17494748" label="140." text="Michod, 2007"}}
- {{cite key="CR141" label="141." text="141."}}
- {{cite key="CR142" doi="10.1111/j.0014-3820.2002.tb01357.x" pmid="11989676" label="142." text="McShea, 2002"}}
- {{cite key="CR143" doi="10.1016/s1535-6108(02)00133-2" pmid="12242150" label="143." text="Lazebnik, 2002"}}
- {{cite key="CR144" doi="10.1098/rsif.2013.0918" pmid="24402915" label="144." text="Lobo et al., 2014"}}
- {{cite key="CR145" label="145." text="145."}}
- {{cite key="CR146" doi="10.1073/pnas.97.19.10448" pmid="10984537" label="146." text="Palsson et al., 2000"}}
- {{cite key="CR147" label="147." text="147."}}
- {{cite key="CR148" doi="10.3389/fphy.2021.666916" label="148." text="Corominas-Murtra et al., 2021"}}
- {{cite key="CR150" doi="10.1038/s41467-022-28151-9" pmid="35115507" label="150." text="Lenne et al., 2022"}}
- {{cite key="CR151" doi="10.1007/s11047-013-9398-1" label="151." text="Doursat et al., 2013"}}
- {{cite key="CR153" doi="10.1126/scirobotics.aau9178" pmid="33141694" label="153." text="Slavkov, 2018"}}
- {{cite key="CR154" label="154." text="154."}}
- {{cite key="CR155" doi="10.1098/rsfs.2024.0010" pmid="39464646" label="155." text="155."}}
- {{cite key="CR1" doi="10.1146/annurev.earth.031208.100209" label="1." text="Knoll et al., 2011"}}
- {{cite key="CR3" doi="10.3389/fpsyg.2019.02688" pmid="31920779" label="3." text="Levin et al., 2019"}}
- {{cite key="CR4" doi="10.1016/j.tig.2007.01.005" pmid="17275133" label="4." text="Ruiz-Trillo et al., 2007"}}
- {{cite key="CR5" label="5." text="5."}}
- {{cite key="CR8" doi="10.1126/science.1222003" pmid="23066074" label="8." text="Newman et al., 2012"}}
- {{cite key="CR9" doi="10.1109/MCS.2001.939938" label="9." text="Lloyd et al., 2001"}}
- {{cite key="CR12" doi="10.1038/s41598-019-39558-8" pmid="30787483" label="12." text="Herron et al., 2019"}}
- {{cite key="CR16" doi="10.1016/S0016-6995(89)80006-3" label="16." text="Alberch et al., 1989"}}
- {{cite key="CR17" doi="10.1007/BF00123979" pmid="1874440" label="17." text="Alberch et al., 1991"}}
- {{cite key="CR18" doi="10.1007/BF02459572" pmid="2185858" label="18." text="Turing et al., 1990"}}
- {{cite key="CR19" doi="10.1002/bies.201100031" pmid="22102361" label="19." text="Huang et al., 2012"}}
- {{cite key="CR21" doi="10.1098/rspb.2012.2770" pmid="23363630" label="21." text="Nadell et al., 2013"}}
- {{cite key="CR23" doi="10.1098/rstb.2015.0438" pmid="27431516" label="23." text="Solé et al., 2016"}}
- {{cite key="CR33" doi="10.1126/science.aac7341" pmid="27034378" label="33." text="Nielsen et al., 2016"}}
- {{cite key="CR34" doi="10.1038/nrmicro3239" pmid="24686414" label="34." text="Cameron et al., 2014"}}
- {{cite key="CR35" doi="10.1016/j.cell.2022.01.026" pmid="35235768" label="35." text="Ma et al., 2022"}}
- {{cite key="CR38" doi="10.1038/s41467-019-13232-z" pmid="31748511" label="38." text="Grozinger et al., 2019"}}
- {{cite key="CR39" doi="10.1145/3635470" pmid="41867488" label="39." text="Goñi-Moreno et al., 2024"}}
- {{cite key="CR41" doi="10.1038/nature09679" pmid="21150900" label="41." text="Regot et al., 2011"}}
- {{cite key="CR42" doi="10.1038/nature11516" pmid="23041931" label="42." text="Moon et al., 2012"}}
- {{cite key="CR43" doi="10.1371/journal.pcbi.1004685" pmid="26829588" label="43." text="Macia et al., 2016"}}
- {{cite key="CR46" doi="10.1016/j.gde.2007.05.002" pmid="17624758" label="46." text="Steinberg et al., 2007"}}
- {{cite key="CR48" doi="10.1111/j.1469-7580.2008.00896.x" pmid="18510501" label="48." text="Davies et al., 2008"}}
- {{cite key="CR49" doi="10.1006/jtbi.1994.1211" label="49." text="Hopfield et al., 1994"}}
- {{cite key="CR50" doi="10.1016/j.jtbi.2019.06.002" pmid="31173758" label="50." text="Nicholson et al., 2019"}}
- {{cite key="CR51" doi="10.1016/j.copbio.2006.09.001" pmid="16978856" label="51." text="Voigt et al., 2006"}}
- {{cite key="CR52" doi="10.1126/science.1206843" pmid="21885773" label="52." text="Ruder et al., 2011"}}
- {{cite key="CR53" doi="10.1038/nrg3197" pmid="22688678" label="53." text="Benenson et al., 2012"}}
- {{cite key="CR54" doi="10.1038/nmeth.2926" pmid="24781324" label="54." text="Brophy et al., 2014"}}
- {{cite key="CR55" doi="10.1016/j.cels.2020.08.002" pmid="32916097" label="55." text="Dannenfelser et al., 2020"}}
- {{cite key="CR56" doi="10.1038/s41467-021-24695-4" pmid="34285228" label="56." text="Vidiella et al., 2021"}}
- {{cite key="CR57" doi="10.1016/j.biosystems.2016.01.002" pmid="26868302" label="57." text="Solé et al., 2016"}}
- {{cite key="CR65" doi="10.25088/ComplexSystems.27.3.289" label="65." text="Moreno et al., 2018"}}
- {{cite key="CR69" doi="10.1016/0022-5193(69)90015-0" pmid="5803332" label="69." text="Kauffman et al., 1969"}}
- {{cite key="CR78" doi="10.1038/s41586-022-05622-z" pmid="36509107" label="78." text="Stevens et al., 2023"}}
- {{cite key="CR79" doi="10.1016/j.cels.2023.08.001" pmid="37689062" label="79." text="Wauford et al., 2023"}}
- {{cite key="CR83" doi="10.1038/nature11859" pmid="23325214" label="83." text="Sasai et al., 2013"}}
- {{cite key="CR84" doi="10.1038/s41586-020-2383-9" pmid="32528178" label="84." text="Moris et al., 2020"}}
- {{cite key="CR85" doi="10.1038/s41586-018-0578-0" pmid="30283134" label="85." text="Beccari et al., 2018"}}
- {{cite key="CR90" doi="10.1007/s13752-013-0102-6" label="90." text="Trestman et al., 2013"}}
- {{cite key="CR91" doi="10.1098/rstb.2019.0766" pmid="33550955" label="91." text="Ginsburg et al., 2021"}}
- {{cite key="CR93" doi="10.1109/JPROC.2022.3162791" label="93." text="Gunawardena et al., 2022"}}
- {{cite key="CR94" doi="10.1002/advs.202303575" pmid="38032125" label="94." text="Gumuskaya et al., 2024"}}
- {{cite key="CR97" doi="10.1016/j.pbiomolbio.2021.04.007" pmid="33961843" label="97." text="Levin et al., 2021"}}
- {{cite key="CR98" doi="10.1086/414425" label="98." text="Smith et al., 1985"}}
- {{cite key="CR99" doi="10.1016/j.cub.2012.03.045" pmid="22677291" label="99." text="Ferrell et al., 2012"}}
- {{cite key="CR100" doi="10.1021/acssynbio.5b00252" pmid="27439436" label="100." text="Urrios et al., 2016"}}
- {{cite key="CR103" doi="10.1016/j.cels.2020.04.002" pmid="32343961" label="103." text="Yang et al., 2020"}}
- {{cite key="CR107" doi="10.1016/s0169-5347(97)01048-3" pmid="21238030" label="107." text="Bonabeau et al., 1997"}}
- {{cite key="CR108" label="108." text="108."}}
- {{cite key="CR110" doi="10.1038/nature15709" pmid="26503040" label="110." text="Prindle et al., 2015"}}
- {{cite key="CR111" doi="10.1016/j.cels.2018.06.005" pmid="30056004" label="111." text="Larkin et al., 2018"}}
- {{cite key="CR114" doi="10.1126/sciadv.aau4914" pmid="30443598" label="114." text="Yamamoto et al., 2018"}}
- {{cite key="CR115" doi="10.1126/sciadv.ade1755" pmid="37624893" label="115." text="Yamamoto et al., 2023"}}
- {{cite key="CR117" doi="10.7554/eLife.84336" pmid="37889142" label="117." text="Pentz et al., 2023"}}
- {{cite key="CR120" doi="10.1007/s12052-008-0076-1" label="120." text="Gregory et al., 2008"}}
- {{cite key="CR122" doi="10.1098/rstb.1998.0310" label="122." text="Bonabeau et al., 1998"}}
- {{cite key="CR123" doi="10.1007/s11721-010-0049-1" label="123." text="Turner et al., 2011"}}
- {{cite key="CR127" doi="10.3390/life10020014" pmid="32050455" label="127." text="Conde-Pueyo et al., 2020"}}
- {{cite key="CR129" doi="10.1126/sciadv.adn6157" pmid="38865468" label="129." text="Zhang et al., 2024"}}
- {{cite key="CR130" doi="10.1038/ncomms3210" pmid="23887678" label="130." text="Kunitomo et al., 2013"}}
- {{cite key="CR131" doi="10.1038/s41467-022-30279-7" pmid="35624091" label="131." text="Hiroki et al., 2022"}}
- {{cite key="CR134" doi="10.1145/2493883" label="134." text="Bongard et al., 2013"}}
- {{cite key="CR136" doi="10.1038/scientificamerican0867-72" label="136." text="Seilacher et al., 1967"}}
- {{cite key="CR137" doi="10.1666/11008.1" label="137." text="Plotnick et al., 2012"}}
- {{cite key="CR140" doi="10.1073/pnas.0701489104" pmid="17494748" label="140." text="Michod et al., 2007"}}
- {{cite key="CR142" doi="10.1111/j.0014-3820.2002.tb01357.x" pmid="11989676" label="142." text="McShea et al., 2002"}}
- {{cite key="CR143" doi="10.1016/s1535-6108(02)00133-2" pmid="12242150" label="143." text="Lazebnik et al., 2002"}}
- {{cite key="CR149" doi="10.1016/j.cell.2021.02.017" pmid="33730596" label="149." text="Petridou et al., 2021"}}
- {{cite key="CR152" doi="10.1038/ncomms13929" pmid="28112150" label="152." text="Delile et al., 2017"}}
- {{cite key="CR153" doi="10.1126/scirobotics.aau9178" pmid="33141694" label="153." text="Slavkov et al., 2018"}}
- {{cite key="CR157" doi="10.1073/pnas.79.8.2554" pmid="6953413" label="157." text="Hopfield et al., 1982"}}
- {{cite key="CR158" doi="10.1016/j.tig.2010.11.002" pmid="21146896" label="158." text="Zhou et al., 2011"}}
- {{cite key="CR159" doi="10.1016/s0022-5193(05)80391-1" pmid="1758194" label="159." text="Mjolsness et al., 1991"}}
- {{cite key="CR160" doi="10.1006/jtbi.2000.2092" pmid="10931754" label="160." text="Salazar-Ciudad et al., 2000"}}
- {{cite key="CR161" doi="10.1016/S0378-4371(01)00580-5" label="161." text="Solé et al., 2002"}}
- {{cite key="CR162" doi="10.1103/RevModPhys.66.1481" label="162." text="Koch et al., 1994"}}
- {{cite key="CR163" label="163." text="163."}}
- {{cite key="CR164" doi="10.1103/RevModPhys.79.829" label="164." text="Sagués et al., 2007"}}
- {{cite key="CR165" doi="10.1371/journal.pcbi.1000226" pmid="19023404" label="165." text="Munteanu et al., 2008"}}
- {{cite key="CR166" doi="10.1038/msb.2010.74" pmid="21045819" label="166." text="Cotterell et al., 2010"}}
- {{cite key="CR167" pmid="14756344" label="167." text="Solé et al., 2003"}}
- {{cite key="CR168" doi="10.1146/annurev-conmatphys-040821-113439" label="168." text="Stern et al., 2023"}}
- {{cite key="CR169" doi="10.1103/PhysRevE.109.024311" pmid="38491658" label="169." text="Stern et al., 2024"}}
- {{cite key="CR170" label="170." text="170."}}
- {{cite key="CR171" label="171." text="De et al., 2013"}}
