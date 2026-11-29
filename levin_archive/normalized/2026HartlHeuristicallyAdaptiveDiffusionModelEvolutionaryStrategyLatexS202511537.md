---
title: "Heuristically Adaptive Diffusion-Model Evolutionary Strategy"
year: "2026"
doi: "10.1002/advs.202511537"
source_format: "latex"
source_path: "levin_archive\papers\2026HartlHeuristicallyAdaptiveDiffusionModelEvolutionaryStrategyLatex"
quality: "ok"
quality_reasons: ""
---

# Heuristically Adaptive Diffusion-Model Evolutionary Strategy

## Abstract

Diffusion Models represent a significant advancement in generative modeling, employing a dual-phase process that first degrades domain-specific information via Gaussian noise and restores it through a trainable model. This framework enables pure noise-to-data generation and modular reconstruction of, *e.g.*, images or videos. Concurrently, evolutionary algorithms employ optimization methods inspired by biological principles to refine sets of numerical parameters encoding potential solutions to rugged objective functions. Our research reveals a fundamental connection between diffusion models and evolutionary algorithms through their shared underlying generative mechanisms: both methods generate high-quality samples via iterative refinement on random initial distributions. By employing deep learning-based diffusion models as generative models across diverse evolutionary tasks and iteratively refining diffusion models with heuristically acquired databases, we can iteratively sample potentially better-adapted offspring parameters, integrating them into successive generations of the diffusion model. This approach achieves efficient convergence toward high-fitness parameters while maintaining explorative diversity. Diffusion models introduce enhanced memory capabilities into evolutionary algorithms, retaining historical information across generations and leveraging subtle data correlations to generate refined samples. We elevate evolutionary algorithms from procedures with shallow heuristics to frameworks with deep memory. By deploying classifier-free guidance for conditional sampling at the parameter level, we achieve precise control over evolutionary search dynamics to further specific genotypical, phenotypical, or population-wide traits. Our framework marks a major heuristic and algorithmic transition, offering increased flexibility, precision, and control in evolutionary optimization processes.

## Introduction

Two fundamental mechanisms in the biosphere are known to drive novelty: evolution and learning. Conventionally, evolution is understood as a gradual, slow variational process adapting organisms or lineages across generations to changing environmental conditions through natural selection {{cite key="darwin1959origin" text="Darwin et al., 1959"}} {{cite key="dawkins2016selfish" text="Dawkins et al., 2016"}}. In contrast, learning is a rapid transformational process enabling individuals to acquire knowledge and generalize based on subjective experiences within their lifetime {{cite key="kandel_principles_2013" text="Kandel et al., 2013"}} {{cite key="courville2006bayesian" text="Courville et al., 2006"}} {{cite key="holland2000emergence" text="Holland et al., 2000"}} {{cite key="dayan_theoretical_2001" text="Dayan et al., 2001"}}. These mechanisms are extensively researched in separate domains of artificial intelligence, and recent studies have begun highlighting similarities between evolution and learning {{cite key="watson2023collective" text="Watson et al., 2023"}} {{cite key="vanchurin2022toward" text="Vanchurin et al., 2022"}} {{cite key="levin2022technological" text="Levin et al., 2022"}} {{cite key="watson2022design" text="Watson et al., 2022"}} {{cite key="kouvaris2017evolution" text="Kouvaris et al., 2017"}} {{cite key="watson2016can" text="Watson et al., 2016"}} {{cite key="watson2016evolutionary" text="Watson et al., 2016"}} {{cite key="power2015can" text="Power et al., 2015"}} {{cite key="hinton1987learning" text="Hinton et al., 1987"}} {{cite key="baldwin2018new" text="Baldwin et al., 2018"}}.

Evolutionary algorithms (EAs) implement a search process using biologically inspired variational principles to iteratively refine sets of numerical parameters that encode potential solutions to often rugged, custom objective functions {{cite key="vikhar2016evolutionary" text="Vikhar et al., 2016"}} {{cite key="goldberg1989genetic" text="Golberg et al., 1989"}} {{cite key="grefenstette1993genetic" text="Grefenstette et al., 1993"}} {{cite key="holland1992adaptation" text="Holland et al., 1992"}}.
Traditional black box EAs utilize heuristic population data and associated fitness scores (, evaluations of the objective function reminiscent to the fitness of a phenotype in its environment) to sample new, potentially better adapted candidate solutions (, offspring comprising the next generation).
Depending on the specific implementation of the EA {{cite key="Katoch2020" doi="10.1007/s11042-020-10139-6" text="Katoch et al., 2020"}}, this sampling process of novel genotypic parameters can be population-based through recombination and mutation operations at the genotypic level of thereby iteratively adapted generations, or even leveraged by sampling novel data-points from successively re-parameterized probabilistic models, , with a Gaussian prior {{cite key="hansen2001completely" text="Hansen et al., 2001"}}.

Evolutionary algorithms incorporating generative processes operate on partial, heuristically-derived knowledge of the fitness landscape. These algorithms iteratively train probabilistic models using progressively refined data to identify and exploit genotypic correlations across generations. Through continuous refinement of the generative model, they aim to increase the probability of sampling high-fitness solutions, potentially accelerating optimization.
While this approach offers computational advantages, it presents notable challenges. The use of parameterized models to learn the manifold of correlated genotypic parameters introduces an inductive bias that may constrain the evolutionary search. This learned structure could limit exploration of novel solutions and lead to premature convergence, potentially leaving promising regions of the search space unexplored.

Moreover, it has become increasingly recognized that the evolution process does not simply build phenotypes adapted to specific environmental conditions {{cite key="Buckley2024NaturalInduction" doi="10.3390/e26090765" text="Buckley et al., 2024"}} {{cite key="McMillen2024Collective" doi="10.1038/s42003-024-06037-4" text="McMillen et al., 2024"}} {{cite key="levin2023darwin" text="Levin et al., 2023"}} {{cite key="levin2022technological" text="Levin et al., 2022"}}: While this certainly is a by-product, evolution seems to primarily bring forth agential problem solving machines on all scales in the biosphere.
While selection occurs at the phenotypic scale, most organisms are originally compressed into a single fertile cell.
Following recent insights from developmental evolutionary biology {{cite key="mitchell2024genomic" text="Mitchell et al., 2024"}} {{cite key="levin2023darwin" text="Levin et al., 2023"}} {{cite key="pezzulo_2015_remembering" doi="10.1039/c5ib00221d" text="Pezzulo et al., 2015"}} {{cite key="pezzulo_2016_topdown" doi="10.1098/rsif.2016.0555" text="Pezzulo et al., 2016"}}, the genome does not represent a direct blueprint of all details of the mature organism, it rather instantiates a generative model to construct the latter: genes encode protein sequences molecular hardware that enables cells and cellular collectives to communicate, compute, and navigate the space of anatomical possibilities (morphospace) in ways that can reach their target morphology, or some other functional embodiment, despite novel scenarios and perturbations {{cite key="LevinCollectiveIntelligence" doi="10.7551/mitpress/14642.003.0013" text="Levin et al., 2023"}} .
Through hierarchical steps of development, cells proliferate and organize into tissue, vessels, organs, bones, etc., until the organism is constructed and refined during morphogenesis.
Thus, there is an entire layer of physiological computation, which can perform context-sensitive problem-solving, between an organism's genes and its anatomical (phenotypic) form and function, rendering the relationship between genes and phenotypic traits not only indirect but in principle computationally irreducible {{cite key="Wolfram2002" text="Wolfram et al., 2002"}} and emergent {{cite key="levin2023darwin" text="Levin et al., 2023"}}.
This self-orchestrated developmental process exhibits fundamental plasticity in both structure and function, enabling the substrate comprising an organism to adapt to novel internal and environmental stressors {{cite key="levin2023darwin" text="Levin et al., 2023"}}. Such adaptive capability can be understood as a form of collective intelligence {{cite key="McMillen2024Collective" doi="10.1038/s42003-024-06037-4" text="McMillen et al., 2024"}} aligning with William James' definition {{cite key="Fields2023Regulative" doi="10.1016/j.biosystems.2023.104927" text="Fields et al., 2023"}}: ``Intelligence is the ability to reach the same goal by different means''.
Our biosphere is organized as a multi-scale competency architecture {{cite key="levin2023darwin" text="Levin et al., 2023"}}, which in turn has dramatic implications on the underlying evolutionary process {{cite key="hartl2024evolutionary" text="Hartl et al., 2024"}} {{cite key="Shreesha2023" doi="10.3390/e25010131" text="Shreesha et al., 2023"}}, which, however, is hardly aligned with current evolutionary search strategies.

This ability to adaptively respond to challenges and solve problems is not limited to the scale of cells and organisms in behavioral and morphogenetic spaces. At larger levels of organization, evolutionary dynamics demonstrate characteristics of adaptive associative memory, operating at both individual lineage {{cite key="Watson2014" doi="10.1111/evo.12337" text="Watson et al., 2014"}} and ecosystem levels {{cite key="power2015can" text="Power et al., 2015"}}. This memory-like behavior manifests through Hebbian learning mechanisms {{cite key="hebb1949organization" text="Hebb et al., 1949"}}, that exhibit a similar dynamic of to associative memory in neural networks {{cite key="Hopfield1982" doi="10.1103/PhysRev.83.34" text="Callen et al., 1951"}}.

Moreover, evolution and adaptation can occur in leaps {{cite key="szathmary2015toward" text="Szathm{ 'a}ry et al., 2015"}}, responding rapidly to changing environmental conditions, sometimes within just a few generations {{cite key="GarciaCastillo2024" doi="10.1126/sciadv.adp2102" text="Garcia Castillo et al., 2024"}}. This open-ended process appears to inherently promote diversity and adaptability {{cite key="stanley2015greatness" text="Stanley et al., 2015"}} {{cite key="lehman2011abandoning" text="Lehman et al., 2011"}} {{cite key="pugh2016qualitydiversity" doi="10.3389/frobt.2016.00040" text="Pugh et al., 2016"}} , though the underlying mechanisms remain incompletely understood.

Recent approaches have begun bridging the conceptual gaps between evolutionary biology, developmental biology, and technological applications. One promising direction employs Variational Auto-Encoders (VAEs) {{cite key="kingma2013auto" text="Kingma et al., 2013"}} to create low-dimensional genotypic search spaces for evolutionary algorithms, while conducting fitness evaluations in higher dimensional parameter spaces {{cite key="gaier2020discovering" text="Gaier et al., 2020"}} {{cite key="bentley2022evolving" text="Bentley et al., 2022"}}. A related approach, termed Deep Optimisation {{cite key="Caldwell2022DeepOpt" doi="10.1007/s42979-022-01109-w" text="Caldwell et al., 2022"}}, leverages multi-level evolutionary transitions, modeled with deep learning, to solve complex combinatorial problems with polynomial scaling. However, these methods tend to exhibit greedy behavior and require careful curation of the training dataset and architecture to enable exploration in a successively refined latent space representation rather than being constrained by the decoder's canalizing output {{cite key="Caldwell2022DeepOpt" doi="10.1007/s42979-022-01109-w" text="Caldwell et al., 2022"}}. While they effectively compress information from the training set to enable generalization, they do so by prioritizing a low bias–variance trade-off that minimizes variance on training error, ultimately limiting their capacity to generalize beyond the training data.
Significant questions remain about how biological evolution generates novelty {{cite key="levin2023darwin" text="Levin et al., 2023"}} {{cite key="watson2022design" text="Watson et al., 2022"}} {{cite key="watson2016evolutionary" text="Watson et al., 2016"}} {{cite key="Frank2019" doi="10.1016/j.jtbi.2019.02.012" text="Frank et al., 2019"}} {{cite key="Frank2018" doi="10.1073/pnas.1809787115" text="Frank, 2018"}} {{cite key="Frank2013" doi="10.1371/journal.pbio.1001578" text="Frank et al., 2013"}} {{cite key="Frank2007" doi="10.1371/journal.pone.0001021" text="Frank et al., 2007"}} {{cite key="Wagner2014" doi="10.1098/rsif.2013.1190" text="Wagner et al., 2014"}} {{cite key="Wagner2011" doi="10.1016/j.tig.2011.06.002" text="Wagner et al., 2011"}} {{cite key="Tusscher2011" doi="10.1371/journal.pcbi.1002208" text="Ten Tusscher et al., 2011"}} {{cite key="Wagner1996" text="Wagner et al., 1996"}}. Computational techniques such as novelty search {{cite key="lehman2011abandoning" text="Lehman et al., 2011"}} and quality-diversity algorithms {{cite key="pugh2016qualitydiversity" doi="10.3389/frobt.2016.00040" text="Pugh et al., 2016"}} have made progress in addressing these questions, though gaps in our understanding persist.
Recent efforts have started drawing connections between evolutionary processes and broader concepts of intelligence {{cite key="mitchell2024genomic" text="Mitchell et al., 2024"}} {{cite key="levin2023darwin" text="Levin et al., 2023"}} {{cite key="pezzulo_2016_topdown" doi="10.1098/rsif.2016.0555" text="Pezzulo et al., 2016"}} and learning theory {{cite key="kouvaris2017evolution" text="Kouvaris et al., 2017"}} {{cite key="watson2016can" text="Watson et al., 2016"}} {{cite key="watson2016evolutionary" text="Watson et al., 2016"}} {{cite key="power2015can" text="Power et al., 2015"}} {{cite key="Watson2014" doi="10.1111/evo.12337" text="Watson et al., 2014"}}.

Neural Cellular Automata (NCAs) {{cite key="hartl2024evolutionary" text="Hartl et al., 2024"}} {{cite key="Mordvintsev2022" doi="10.1162/isal_a_00552" text="Mordvintsev et al., 2022"}} {{cite key="Mordvintsev2020" doi="10.23915/distill.00023" text="Mordvintsev et al., 2020"}} {{cite key="Li2002" doi="10.1080/13658810210137004" text="Li et al., 2002"}}, computational tools from the field of *Artificial Life* {{cite key="Langton1997" text="Langton et al., 1997"}}, serve as generative models for studying morphogenesis through collective multi-agent processes. NCAs are particularly valuable for investigating the indirect encoding relationship between genotype and phenotype, as they capture the emergent, multi-scale properties inherent in biological development. Our recent work {{cite key="hartl2024evolutionary" text="Hartl et al., 2024"}} demonstrates that hierarchical functional genotypic encoding—a characteristic found in biological systems and modeled by NCAs—fundamentally influences evolutionary processes and enables rapid, modular adaptation to environmental changes {{cite key="Wagner2007" doi="10.1038/nrg2267" text="Wagner et al., 2007"}} {{cite key="Schlosser2004" text="Schlosser2004"}} {{cite key="Calabretta2003" doi="10.1016/S0303-2647(02)00140-5" text="Calabretta et al., 2003"}} {{cite key="Tusscher2011" doi="10.1371/journal.pcbi.1002208" text="Ten Tusscher et al., 2011"}} {{cite key="Wagner1996" text="Wagner et al., 1996"}}.
The multi-scale competency architecture of NCAs manifests through local cell-cell interactions generating global patterns and behaviors. This architecture enables collective pattern formation through distributed computation, while maintaining robust development despite perturbations. Furthermore, it facilitates adaptive responses across multiple spatial and temporal scales, culminating in the self-organization of modular, hierarchical structures. These characteristics mirror biological development's collective (intercellular) intelligence. However, training NCAs through gradient or evolutionary methods remains challenging.
Related promising approaches such as neuro-evolution techniques {{cite key="Stanley2002" doi="10.1162/106365602320169811" text="Stanley et al., 2002"}}, growing and self-assembling artificial neural networks {{cite key="najarro2022hypernca" text="Najarro et al., 2022"}}, neural developmental programming {{cite key="najarro2023towards" text="Najarro et al., 2023"}}, and self-modeling approaches {{cite key="chang2018neural" text="Chang et al., 2018"}} {{cite key="premakumar2024unexpectedbenefitsselfmodelingneural" text="Premakumar et al., 2024"}} {{cite key="zagal2011towards" text="Zagal et al., 2011"}} have further expanded our understanding. These methodologies collectively enhance our comprehension of how indirect encoding facilitates the emergence of complex, adaptive behaviors from simple, local rules.

In contrast, recent breakthroughs in generative deep learning, particularly through diffusion models (DMs) {{cite key="Dhariwal2021DMBeatGANs" text="Dhariwal et al., 2021"}} {{cite key="ho2020denoising" text="Ho et al., 2020"}} {{cite key="song2020denoising" text="song2020denoising"}} {{cite key="sohl2015deep" text="Sohl-Dickstein et al., 2015"}}, have to significant advances in artificial intelligence. These models utilize stepwise autoregressive denoising to generate novel, realistic data points that conform to complex target data distributions. Prominent implementations such as Stable Diffusion {{cite key="rombach2022high" text="Rombach et al., 2022"}} and Sora {{cite key="brooks2024video" text="Brooks et al., 2024"}} demonstrate unprecedented capabilities in generating diverse image and video content through conditional text prompts {{cite key="rombach2022high" text="Rombach et al., 2022"}} {{cite key="ho2022classifier" text="Ho et al., 2022"}}.
The impact of DMs extends significantly beyond visual content generation. In the field of computational biology, these models have advanced protein folding prediction {{cite key="Jumper2021" doi="10.1038/s41586-021-03819-2" text="Jumper et al., 2021"}}. Within optimization domains, DMs enable generative multi-objective optimization through pretraining on closed datasets {{cite key="yan2024EmoDM" text="Yan et al., 2024"}} {{cite key="Higham2023" text="Higham et al., 2023"}} {{cite key="krishnamoorthy2023diffusionmodelsblackboxoptimization" text="Krishnamoorthy et al., 2023"}} {{cite key="peebles2022learninglearngenerativemodels" text="Peebles et al., 2022"}}. Moreover, their application to generative game play through world modeling {{cite key="alonso2024diffusionworldmodelingvisual" text="Alonso et al., 2024"}} demonstrates their versatility as a fundamental architecture for complex generative tasks across diverse domains.

Generative DMs iteratively transform Gaussian distributions into structured data-points that conform to the training data distribution {{cite key="zhang2024diffevo" text="Zhang et al., 2024"}}. Drawing inspiration from dissipative systems of non-equilibrium physics {{cite key="sohl2015deep" text="Sohl-Dickstein et al., 2015"}} {{cite key="Callen1951" text="Callen1951"}}, these models implement a two-phase process: first, a forward (diffusion) process progressively corrupts data points with incremental noise; then, a model learns the reverse (generative) process to predict and remove this noise. This noise prediction enables autoregressive gradually denoising during the generative process, where initially noisy samples are systematically refined until they match the statistical properties of the training data. The iterative denoising steps create a smooth trajectory through the latent space, allowing the model to capture complex, multi-modal data distributions with remarkable fidelity.

A key strength of diffusion models lies in their conditional training and sampling capabilities {{cite key="rombach2022high" text="Rombach et al., 2022"}} {{cite key="ho2022classifier" text="Ho et al., 2022"}}, providing precise control over the generative output and thus offering unprecedented flexibility in directing the generation process toward desired outcomes.
In general, DMs are tightly related to associative memory systems {{cite key="Ambrogioni2023" text="Ambrogioni, 2023"}}, which fundamentally enables these generative models to sample diverse yet high-quality results on custom datasets while maintaining reliable training convergence.

The step-wise error correction process inherent to diffusion models bears striking resemblance to the mechanisms observed in NCAs, particularly in their application to modeling multicellular growth and development {{cite key="hartl2024evolutionary" text="Hartl et al., 2024"}}. This parallel suggests that diffusion models may be particularly well-suited for simulating computationally irreducible {{cite key="Wolfram2002" text="Wolfram et al., 2002"}} self-orchestrated biological processes, including morphogenesis and evolution. The fundamental similarity in iterative refinement between diffusion models and biological development indicates shared underlying principles governing both artificial and natural generative processes, potentially offering new insights into the nature of generative systems across different domains. One important direction, to which our research contributes, is the detection of unexpected emergent dynamics in processes driven by apparently simple rules: not just complexity and unpredictability, but new forms of problem-solving (intelligence) can emerge in surprising places. It is essential to identify the underlying principles of such capabilities, in different embodiments (biological, technological, etc.) in order to advance engineering, mitigate risk of emerging technologies, and create a deeper understanding of biology and computation.

In our complementary work {{cite key="zhang2024diffevo" text="Zhang et al., 2024"}}, we established the mathematical equivalence between successive adaptation in evolutionary processes and the generative mechanisms of probabilistic diffusion models. This equivalence emerges from a fundamental similarity in their iterative refinement processes: evolutionary systems combine directed selection with random mutations, while diffusion models balance progressive denoising with stochastic perturbations.
In evolutionary processes, natural selection and genetic recombination guide populations toward higher fitness, while random mutations and locality maintain diversity. Similarly, diffusion models employ iterative denoising to transform random samples into meaningful data, incorporating controlled stochastic elements to ensure generative diversity. Building on these parallels, we introduce in Ref. {{cite key="zhang2024diffevo" text="Zhang et al., 2024"}} the concept of model-free *Diffusion Evolution* — a framework capable of efficiently exploring complex high-dimensional parameter spaces to generate diverse solutions for evolutionary optimization tasks. This approach achieves performance competitive with mainstream methods, notably without deploying deep learning architectures.
This unified perspective illuminates a broader theoretical connection: diffusion models can serve as a crucial bridge between evolutionary and developmental biology concepts and contemporary machine learning approaches. Such integration offers novel pathways for incorporating biological principles into artificial intelligence systems and, conversely, provides new computational frameworks for understanding biological processes. The bidirectional nature of this relationship suggests potential breakthroughs in both fields through cross-pollination of ideas and methodologies.
The synthesis of these concepts opens new avenues for research at the intersection of artificial intelligence, evolutionary biology, and developmental processes. This convergence not only enhances our understanding of natural evolutionary systems but also provides powerful new tools for developing more robust and adaptable artificial intelligence systems.

Here, we empirically demonstrate that deep learning-based generative diffusion models can integrate genotypic reproduction processes from genetic algorithms to adapt within specific environmental and external conditions, guiding heuristic populations toward target parameter directions (see ). More specifically, we utilize probabilistic diffusion models {{cite key="ho2020denoising" text="Ho et al., 2020"}} {{cite key="song2020denoising" text="song2020denoising"}}, based on Artificial Neural Networks (ANNs), to incorporate generational reproduction in evolutionary optimization (refer to (A)). This approach allows us to explore diverse solutions in complex parameter spaces, achieving significantly higher evolutionary efficiency compared to conventional methods.

We emphasize, that, unlike previous work {{cite key="yan2024EmoDM" text="Yan et al., 2024"}} {{cite key="krishnamoorthy2023diffusionmodelsblackboxoptimization" text="Krishnamoorthy et al., 2023"}}, we do not, in any way, pretrain the diffusion model on existing data, but constantly refine the generative process of the diffusion model on successively evidence acquired throughout the underlying evolutionary process.

Our work redefines evolutionary algorithms as a reproduction mechanism enhanced by diffusion models. We incorporate epigenetic associative memory into the evolutionary search process by iteratively training the diffusion model on a heuristically acquired dataset buffer after each generation. This associative memory promotes modular adaptations during reproduction, by capitalizing on prior experiences while minimizing inductive biases.

Additionally, through classifier-free guidance techniques {{cite key="ho2022classifier" text="Ho et al., 2022"}}, we train generative diffusion models to conditionally associate high-quality parameters with specific genotypic, phenotypic, or even population-wide traits, independently of fitness scores (illustrated in (B-D)). This strategy enables us to control the evolutionary process's search dynamics without altering the objective function but by conditioning the diffusion model to generate offspring with designated target traits or qualities.

Consequently, our approach supports biologically inspired multi-objective optimization without the need for complex reward-shaping techniques {{cite key="Andrew1999PolicyInvarianceRewardTrafo" text="Ng et al., 1999"}}. This work establishes intriguing connections between conditional generative deep learning and evolutionary biology, demonstrating how memory and genotypic conditioning can influence evolutionary optimization algorithms to evolve lineages with specific genotypic, phenotypic, or population-wide characteristics.

Our findings suggest that the denoising process inherent in diffusion models can serve not only as a powerful tool for evolutionary optimization but also as a bridge between generative AI, diffusion models, and evolutionary programming—fields that may collectively advance toward more biologically plausible AI frameworks.

## Methods

### Evolutionary algorithms: Black-box heuristic optimization techniques

The principles of evolution have applications beyond biology, proving useful in addressing complex systems across different domains. The main components of this process - imperfect replication with heredity and fitness-based selection - are versatile and can be applied in diverse fields. In computer and data science, numerous optimization methods are employed; among the most widely used is stochastic gradient descent (SGD), which, with advancements like the Adam optimizer, excels in tasks where gradient calculations provide clear direction toward solutions. However, not all tasks crated equal, some are amenable to gradient-based methods, as gradient calculation can be intractable for many complex problems. For these cases, Evolutionary Algorithms (EAs) such as CMA-ES {{cite key="hansen2001completely" text="Hansen et al., 2001"}} and PEPG {{cite key="sehnke2010parameter" text="Sehnke et al., 2010"}} are essential. These heuristic optimization techniques {{cite key="vikhar2016evolutionary" text="Vikhar et al., 2016"}} {{cite key="grefenstette1993genetic" text="Grefenstette et al., 1993"}} {{cite key="goldberg1989genetic" text="Golberg et al., 1989"}} {{cite key="holland1992adaptation" text="Holland et al., 1992"}} maintain and evolve a population of genotypic parameters over successive generations using biologically inspired operations, including selection, reproduction, crossover, and mutation. The goal is to gradually adapt the genotypic parameters of the entire population so individual phenotypic samples perform well when evaluated against an objective- or fitness function. The evaluated numerical fitness score of an individual correlates with its probability of survival and reproduction to drive the evolutionary process toward more optimal solutions. Thus, these algorithms use evolutionary biology dynamics to discover optimal or near-optimal solutions within vast, complex, and otherwise intractable parameter spaces. Such approaches are particularly valuable when heuristic solutions are needed to explore extensive combinatorial and permutation landscapes.

EAs can work with either discrete or continuous sets of parameters, with the former being a subset of the latter. Our focus here is on continuous parameter spaces that have domain-specific structures, which are typically *a priori* unknown. As a result, the initial population is often sampled from a standard normal distribution. This population is then progressively refined with each generation to excel on a specific objective function. Essentially, the initially random parameters are heuristically adjusted by evolutionary algorithms, gradually transforming into highly structured parameters that perform effectively on the given task, with the goal of optimizing the objective function to solve the problem at hand.

The reproduction process of EAs to generate novel offspring parameters can either be population based through recombination and mutation operations at the genotypic level, or even leveraged by sampling novel data-points from successively re-parameterized probabilistic models, , with a Gaussian prior {{cite key="hansen2001completely" text="Hansen et al., 2001"}}.
In essence, evolutionary processes thus act like generative models that are parameterized, or trained, based on heuristic information gathered from previously explored areas of the parameter space, at least from the prior generation and considering the current state of their underlying generative model. This setup is aimed at generating offspring that may be better adapted for the next generation. Furthermore, as we demonstrate in a complementary contribution {{cite key="zhang2024diffevo" text="Zhang et al., 2024"}}, these evolutionary processes have similarities to diffusion models

### Integrating Diffusion Models as Offspring-Generative Process in Evolutionary Algorithms

The evolutionary process can be viewed as a transformation of genotype or phenotype distributions -- or, more generally, parameter distributions. The current population's distribution undergoes selection and mutation, evolving into a slightly different distribution after each time step. This perspective highlights the great potential of using generative models to simulate evolutionary dynamics. In particular, diffusion models, which have achieved state-of-the-art performance across various generative tasks--including image, video, and audio generation--are well-suited for modeling the complex distributional changes inherent in evolution. Given their capability to capture intricate data distributions, we hypothesize that a well-trained diffusion model should outperform traditional methods in evolutionary strategies.

Therefore, we propose diffusion model-based evolutionary strategies to generate offspring efficiently by sampling more from high-fitness regions in the parameter space. Given a population $ _,i $ at time $$, we evaluate their fitness values $f_,i = f(_,i)$ using a fitness function $f: ^n $. Our key idea is to train a generative model on the current population and their associated fitness values, then sample the next generation $ _,i $, which contains more high-fitness individuals. To achieve this, we map the samples $ _,i $ and their fitness values $f_,i$ to a density distribution and train a diffusion model on it. Specifically, we use a function $h: ^+$ to map fitness to a fitness-derived probability density, such that $p() h[f()]$.

Diffusion models consist of two phases: a forward diffusion phase and a reverse denoising phase. In the forward diffusion phase, noise is gradually blended into the training data--a process known as diffusion. A neural network is then trained to predict the added noise given the noisy data. In the reverse phase, starting from noisy data, the trained neural network is used to denoise step by step, eventually restoring the noise-free data.

Formally, during the forward diffusion phase, the noise-free data sampled from $$ is considered at time zero, i.e., $x_0$. It is blended with noise over time according to:

 _t = , _0 + , ,

where $ (0, I^D)$, and $_t$ decreases monotonically from 1 to 0 as $t$ increases, with $_0 = 1$ and $_T = 0$. As a result, $_T (0, I^D)$ and $_0 $.
More explicitly, we henceforth use the symbols $$ and $ x_t$ to formally distinguish between genotypic parameters in the evolutionary process and parameters subjected to the diffusion model, respectively.
Thus, we consider noise-free (or denoised) data points $ x_0$ as genotypic parameters $ x_0$.

To denoise, a neural network $_$ is trained to predict the added noise by minimizing the prediction loss $L$:

 = _ L() = _ _t=1^T _ R^n p() | _( , + , , t ) - |^2.

Given the difficulty in obtaining the exact probability density $p( x)$ for the training data, diffusion models are trained by sampling data points $ x $ and time steps $t [1, T]$. Therefore, the loss function can be reformulated without explicitly using $p( x)$:

 L() = _t (0, T), , | _( , + , , t ) - |^2.

After training the model, the neural network $_$ can be used to sample new data points that follow the distribution of the training data. In the Diffusion Denoising Implicit Model (DDIM) {{cite key="song2020denoising" text="song2020denoising"}} framework, the sampling process is an iterative refinement:

 _t-1 = _t-1 ( _t - , _(_t, t) ) + 1 - _t-1 - _t^2 _(_t, t) + _t , _t,

where $_t (0, I^D)$, and $_t$ is the noise amount. By default, we use $_t=(1-_t-1)/(1-_t)1-_t/_t-1$. Starting with $_T (0, I^D)$, this iterative process generates $_0 $.

To apply this to evolutionary tasks, we aim to assign higher probabilities to high-fitness individuals during sampling. Inspired by Equation , we introduce a weighting function $h[f( x)]$ into the loss function to bias the model towards high-fitness samples:

 L_() = _t (0, T), , , h[f()] | _( , + , , t ) - |^2.

With this modified loss function, the sampled data $x_0$ will follow a combined distribution of the original data and the fitness-derived distribution, i.e., $_0 h[f(_0)] , p_(_0)$, where $p_$ represents the sample distribution.

We encapsulate this process into a function $ G$, which takes the current population $_$ and their fitness-derived density $p(_)$ to produce the new population $_+1$:

 G: ( _, , p(_) ) _+1.

This mirrors the evolutionary process: at each step, we bias the sampling distribution $p_$ with the fitness-derived probability density, effectively sampling more from high-fitness regions (selection). The inherent randomness in sampling introduces variation (mutation).

Different from our previous approach, by framing offspring generation as a generative process, we gain more control over this process. An important application is the use of conditional generation to steer evolution, including controlling population features, maintaining diversity, and even directly influencing fitness.

### Conditional, Heuristically-Adaptive ReguLarized Evolutionary Strategy through Diffusion ()

DMs provide a model-free approach for learning denoising-based generative strategies tailored to custom datasets across versatile, problem-specific domains. Once trained on statistically relevant data, they can potentially surpass traditional EAs in generating high-quality offspring genotypes. In our complementary contribution {{cite key="zhang2024diffevo" text="Zhang et al., 2024"}}, we formally connect DMs to EAs and particularly demonstrate that the backward process in DMs can be viewed as an iterative evolutionary process across generations.

Here, we introduce a paradigm shift by sustaining and evolving a heuristic population $_= _,1, _,2, , _, p__-1$ that is sampled across successive generations $=1,2,,N_$ from $p__-1$ via a heuristically refined diffusion model $_-1_$ (see ). This model is constantly refined - , trained ``online'' - on a successively acquired dataset buffer containing elite solutions of previous generations $_-1= _^< $ that have been sampled by prior versions of the DM.
In training the DM, we notably weight high-fitness data more heavily compared to low-fitness genotypes using a fitness weighting function $h[f()]$. This approach increases the probability of sampling high-quality data while still maintaining diversity in the generative process (see for details).
We then use $_+1$ as a generative model for sampling high-quality genotypic parameters $_+1 p__$ of the next generation $+1$, with successively larger fitness than the prior generations.
We thus propose a ``Heuristically Adaptive Diffusion-Model Evolutionary Strategy'' () for learning good and model-free reproductive strategies in EAs (compared to, , the Gaussian prior in CMA-ES) by training DMs on fitness-weighted datasets of genotypic data; see pseudo-code in and illustrations in .

This approach allows us to adaptively generate novel offspring parameters by refining either randomly initialized ``proto''-genotypes $_T(0,^D)$ (default), or recombined and mutated genetic material from elite solutions $i,j$ of the prior generation $$, schematically expressed as $_,i_,j+_t$ (see for details).
Notably, the latter option of initiating the generative process of the DM with recombined genetic information relates to inpainting techniques {{cite key="Lugmayr2022RePaint" doi="10.1109/CVPR52688.2022.01117" text="Lugmayr et al., 2022"}}, which aim to complete missing information in sample data. In traditional inpainting applications, missing information in masked or patched images is integrated seamlessly into the scene. Similarly, in our context, potentially conflicting parameter combinations from the genetic crossover operation (with potential effects on corresponding fitness scores) can be resolved by the DM, functioning in a manner akin to error-correction mechanisms {{cite key="Frank2019" doi="10.1016/j.jtbi.2019.02.012" text="Frank et al., 2019"}}.

Pseudo-code of (): novel generations are consecutively sampled by a heuristically refined DM. The seeds for this sampling are yet again sampled from crossover and mutation operations of the current population and from Gaussian noise to allow both adaptation of (combinations of) elite solutions and unbiased sampling by the DM. Notably, replacing the DM, $$, with a multivariate Gaussian model, , would essentially recover the CMA-ES {{cite key="hansen2001completely" text="Hansen et al., 2001"}} algorithm.

[1]
 Population size $$,
 parameter dimension $D$,
 initial STD $$,
 fitness function $f$,
 weighting function $h$,
 diffusion model $$,
 crossover ratio $N_c$,
 total evolution steps $N_g$,
 ,
 target condition .
 $N_c<$

 $_1 N(0,^ D)$

 $ $

 $ _1, _2, ..., _ _$
 $ i [1,]:
 f_i h[f(_i; )]$

 $ (_i, f_i, ) $
 Cache associated (data-point, fitness weight, )-tuples
 $_ (, )$

 $_+1 (_ | f_i, f_j)^N_c (0,^(-N_c) D)$

 $_+1 _: p_(_+1 | ^())$
 Sample next generation conditional to traits via refined denoising

Intriguingly, with DMs, we can apply techniques such as classifier-free guidance {{cite key="ho2022classifier" text="Ho et al., 2022"}} to condition the generation process. This allows us to implement an evolutionary optimizer whose search dynamics can be controlled without relying on additional reward-shaping techniques {{cite key="Andrew1999PolicyInvarianceRewardTrafo" text="Ng et al., 1999"}}. By training the DM with additional information $_i = c(_i)$, which numerically quantifies certain qualities or traits of genotypes $_i$ in their respective environments, the DM learns to associate {{cite key="Ambrogioni2023" text="Ambrogioni, 2023"}} elements in the parameter space with corresponding classifiers $_i _i$.

Technically, this is achieved by extending the input of the DM's ANN as $_(_t, t) _(_t, t, c(_t))$. The function $c()$ is a custom, not necessarily differentiable, vector-valued classifier function or a measurement of a trait of the data point $x$, or genotype $$, evaluated in the parameter space, fitness space, or even phenotype space.

During sampling, the DM's generative process can be biased towards novel high-quality data points that exhibit a particular target trait , by conditioning the iterative denoising process of the diffusion model as $_(_t, t, ^()) _0$ such that $c(_0) ^()$. This allows the DM to generate high-quality samples with the desired traits, similar to how Stable Diffusion {{cite key="rombach2022high" text="Rombach et al., 2022"}} and Sora {{cite key="brooks2024video" text="Brooks et al., 2024"}} generate realistic image or video content based on custom text prompts.

In our context, we propose using conditional sampling to gain exceptional control over a heuristic search process with an open, successively refining dataset. While the heuristic nature of the evolutionary process facilitates global optimum exploration, the successively refined DM-based generative process allows for diverse sampling of high-quality genotypic data points that may exhibit target traits defined independently from the fitness score, akin to prompting an image-generative DM with text input.

We consider this approach a ``Talk to your Optimizer'' application {{cite key="Mathews2018" doi="10.1016/j.copbio.2018.03.008" text="Mathews et al., 2018"}} and refer to this method as *Conditional, Heuristically-Adaptive Regularized Evolutionary Strategy through Diffusion* (). The pseudocode and a visualization are provided in , where deviations of from the method in the and steps are color-coded for clarity.

## Results

### Diffusion models can efficiently learn, generate, and adapt genotypic representations within heuristic evolutionary processes

In the following section, we demonstrate that probabilistic diffusion models trained ``online'' on generations of heuristically varied parameter sets can be efficiently utilized as generative models in EAs, all based on successive denoising operations.
We first apply our technique to toy problems, specifically solving the dynamic and the static cases of the *double peak* in and *Rastrigin* problem in , then we focus on Reinforcement Learning (RL) tasks {{cite key="sutton1998reinforcement" text="Sutton et al., 1998"}} in .
We contrast the performance with other EAs, demonstrating that our method is competitive.
Our approach enables the simultaneous identification of multiple optima, emphasizing diversity and exploration, while still furthering optimal solutions with high efficiency.
Furthermore, we demonstrate in the following that classifier-free guidance techniques {{cite key="ho2022classifier" text="Ho et al., 2022"}} can be effectively utilized to conditionally bias the generative process in EAs. This approach constrains the search dynamics of the underlying heuristic evolutionary processes, even within complex rugged fitness landscapes, without changing the fitness score function. The method is analogous to the use of Lagrange multipliers in differentiable optimization, serving to impose constraints that effectively guide the search even in rugged, non-differentiable fitness landscapes.

In all our investigations, we use simple feed-forward neural network architectures for our diffusion models, which typically consist of hidden layers with a number of hidden units ranging from . To improve readability, we list all simulation parameters explicitly in .

### Diffusion models provide a model-free approach that adapts readily to new problems and dynamic environments

Biological evolution is renowned for its adaptability capabilities in (slowly) changing environments {{cite key="levin2023darwin" text="Levin et al., 2023"}} {{cite key="Wagner2007" doi="10.1038/nrg2267" text="Wagner et al., 2007"}} {{cite key="Schlosser2004" text="Schlosser2004"}} {{cite key="Calabretta2003" doi="10.1016/S0303-2647(02)00140-5" text="Calabretta et al., 2003"}} {{cite key="Tusscher2011" doi="10.1371/journal.pcbi.1002208" text="Ten Tusscher et al., 2011"}} {{cite key="Wagner1996" text="Wagner et al., 1996"}}.
While being increasingly recognized in the computational literature {{cite key="power2015can" text="Power et al., 2015"}}, mainstream EAs typically focus on exploring parameter spaces for globally optimal solutions to complex and often rugged, yet generally static objective functions.

To examine the adaptive capabilities of evolutionary processes to changing environmental conditions to mimic a more biologically realistic setting, we introduced a time-dependent objective function, $f(,)$, and compare the learning capabilities of against other different mainstream EAs.
Specifically, we define $f(,)$ as

 f(,)=( ,) ,e^-(-)^22^2 + ( , + ) ,e^-(-)^22^2,

with two Gaussian peaks of STD $$ centered at $_=(1,1)$ with amplitudes that oscillate phase-shifted by $$ across generations $$ with angular velocity $$; a static double-peak problem is recovered by setting $=0$ and $=0$.

Thus, we utilize an alternating double-peak function, where one peak has a positive and the other one negative amplitude by setting . Over time, the amplitudes periodically alternate in sign, reverting the target of the maximization objective.
We apply our method and CMA-ES {{cite key="hansen2001completely" text="Hansen et al., 2001"}} both with a population size of and an initial population of standard deviation (STD) evaluating each sampled individual $_i$ in every generation $$ against $f(_i,)$; see in for more details.
The population dynamics are depicted in (B).
Traditional EAs have very different strategies in updating their generative models across generations due to their inherent inductive biases. Yet, even powerful mainstream approaches such as CMA-ES may fall short in adapting a population to changing environmental conditions after having seemingly converged on a solutions, even for simple problems as the alternating double-peak function discussed here.
In contrast, consistently identifies the periodically changing maximal fitness peak by adapting its population by sampling new offspring through an ever-refined DM; this is reflected by the respective time-dependent fitness of both approaches depicted in (C).

Thus, our method offers an efficient and model-free approach to generate high-quality genotypic data, particularly excelling in scenarios that require enhanced adaptability capabilities.
The intrinsic representative power of DMs enables reliable learning of subtle signals and correlations within arbitrary parameter sets, while their versatile sampling capabilities during the generation phase allow for precise control over the output characteristics. This combination of robust correlation learning and a flexible generative process makes particularly well suited to explore complex genotypic landscapes where traditional approaches might struggle to maintain both diversity and quality.

### Insights from developmental biology: Neutral multi-objective adaptation via conditional diffusion model evolution

Typically, EAs aim to find optima in their respective fitness landscapes by maximizing fitness scores through biologically inspired selection and mutation operations.
In rugged fitness landscapes, this approach can be exceptionally effective, enabling exploration for global solutions, a distinct advantage over many gradient-based methods that often get stuck at local optima {{cite key="Katoch2020" doi="10.1007/s11042-020-10139-6" text="Katoch et al., 2020"}} {{cite key="Sutskever2013Momentum" text="Sutskever et al., 2013"}}.
However, traditional EAs often struggle with problems that have multiple (unrelated or competing) objectives, as these can create conflicts and frustration in fitness scoring. While mitigation strategies such as problem-specific reward shaping {{cite key="Andrew1999PolicyInvarianceRewardTrafo" text="Ng et al., 1999"}} and curriculum learning techniques {{cite key="Bengio2009CurriculumLearning" doi="10.1145/1553374.1553380" text="Bengio et al., 2009"}} exist, these approaches typically demand careful customization and domain expertise. This limitation highlights the need for more robust and adaptable optimization frameworks that can naturally handle multi-objective scenarios.

We draw inspiration from developmental biology to propose an alternative approach. Recent work {{cite key="levin2023darwin" text="Levin et al., 2023"}}, suggests that biological evolution does more than just create organisms adapted to specific environments: it produces versatile problem-solving systems. These biological systems — ranging from gene networks to cells, tissues, organs, organisms, and even organismal collectives, demonstrate remarkable capacity to adapt to environmental cues or domain-specific challenges in real-time, while maintaining their overall physiological integrity {{cite key="levin2022technological" text="Levin et al., 2022"}}.
Especially during an organism's development, but also during its life time, this adaptation to environmental constraints manifests through sophisticated response mechanisms across multiple scales, while preserving core functionalities without compromising the organism's fundamental fitness. We can interpret this as a form of physiological conditioning of the multi-scale generative processes of biological systems allowing them to adjust to environmental constraints neutral to their system-level fitness. The universality of this principle suggests its applicability to mechanisms at the level of RNA and DNA.

DMs offer a particularly suitable framework for incorporating external (environmental) cues in their generative process through classifier-free guidance {{cite key="ho2022classifier" text="Ho et al., 2022"}}:
At their most basic level, DMs are trained to generate, , sample novel data $_0$ from a probability distribution $p()$ that conforms to a training dataset $= _1, , _N $. The true power of DMs, however, lies in their ability to conditionally sample novel data points $_0^(c)$ that exhibit desired target traits or features $$.
These feature vectors $$ numerically classify selected qualities of the data, which are here formally encoded via a custom, not necessarily differentiable mapping $=c()$.
Thus, through classifier-free guidance, we can explicitly steer the generative process of DMs to sample biased data points $_0^(c)$ from a conditional probability distribution $_0^(c) p(|)$, where the generated output exhibits specific desired target traits such that $=c(^(c)_0) $, see for details.

This approach forms the foundation of modern text-guided image and video generation systems {{cite key="brooks2024video" text="Brooks et al., 2024"}} {{cite key="rombach2022high" text="Rombach et al., 2022"}}. During training, the DM learns to associate {{cite key="Ambrogioni2023" text="Ambrogioni, 2023"}} data $$ with corresponding numerical conditions $=c()$. When deployed, it can generate data conforming
to these learned conditions, effectively translating abstract constraints into concrete output characteristics.

Here, we employ classifier-free guidance to constrain the genotype sampling process in our method, ensuring that resulting phenotypes meet specific target conditions in their environments. Crucially, this process operates independently of fitness scores!
We call this approach *Conditional, Heuristically-Adaptive ReguLarized Evolutionary Strategy through Diffusion* (), which, in contrast to , modifies the denoising process by incorporating target conditions into the error estimate: $_(_t, t, ^())$.
The implementation involves three key steps:
First, we associate each element $_i$ in the heuristic training data $$ with a numerical feature vector $_i=c(_i)$ that quantifies specific traits. These traits can encompass genotypic parameter qualities (see ), fitness-related metrics (), population-level characteristics (), or phenotypic traits (see ).
Second, at each generation, we train the DM on paired data $(_i, _i)$; the loss function evaluates the model's ability to denoise data $_i$ at fixated corresponding features $_i$ that are unaffected by noise.
Third, during the generative phase of a new populations, we employ custom target conditions to guide evolutionary trajectories through the parameter space. This leads to conditionally sampled individuals that increasingly exhibit the desired condition-specific traits while improving their fitness across generations.

In our first example, we apply the method to find optimal solutions to the static double-peak objective function given by with , while conditioning the generative process of the DM to predominantly sample genotypic offspring in specific quadrants of the two-dimensional plane. The results are illustrated in .
Starting from a normal distributed population , we associate individual genotypic parameters $_i=(x_i, y_i)$ with their corresponding quadrant in the parameter space:
For data points in the first quadrant $(x_i,y_i>0)$, we assign the numerical classifier value , for data points in the second and fourth quadrant $(x_j y_j<0)$, we assign , and for data points in the third quadrant $(x_k,y_k<0)$, we assign .
The process then proceeds through three sequential steps:
First, we evaluate the fitness and feature vectors for all individuals of a given generation.
Second, the DM undergoes joint training on the set of associated data and quadrant-classifiers $(_i,_i^(Qj))$.
Finally, when sampling the genotypes of the next generation, we select a particular target quadrant, $T$, to condition the generative phase of the DM by .

In (A, C, E), we present population data across consecutive generations in this double-peak environment for statistically independent evolutionary lineages. We condition the method to sample from one of three distinct regions: the first quadrant, $T=1$, the second and fourth quadrants, $T=0$, or the third quadrant, $T=3$. Snapshots of converged generations for each case are superimposed on the fitness landscape in (B,D,F).
The results demonstrate the remarkable effectiveness of conditioning on the first and third quadrants: despite both fitness peaks being the qualitatively equivalence, the method consistently converges to the peak located in the conditionally targeted quadrant. Conversely, conditioning DM-sampling on results in frustration effects, as the second and fourth quadrants lack fitness peaks.
We conclude that conditioning in serves as a powerful regularizer for genotypic exploration with DM evolution. This mechanism enables selectively biasing the evolutionary process to either explore or avoid specific regions of the parameter space, or more broadly, solutions with particular genotypic qualities, without altering the problem's fitness score. This neutral adaptation toward desired qualities is achieved elegantly through DM conditioning with classifier-free guidance techniques.
Furthermore, these conditions can be formulated flexibly and orthogonally to the optimization problem's fitness-score, without requiring differentiability. Consequently, provides an elegant approach to multi-objective optimization that eliminates the need for cumbersome reward shaping techniques {{cite key="Andrew1999PolicyInvarianceRewardTrafo" text="Ng et al., 1999"}}.

### Learning from Past Experience: DM-Based Generative Samplers Provide a More Powerful and Biologically Inspired Framework for Modular Evolutionary Processes

Biological evolution exhibits an inherent capacity to utilize existing, heuristically acquired knowledge for species adaptation in changing environments {{cite key="Frank2009a" doi="10.1111/j.1420-9101.2009.01775.x" text="Frank et al., 2009"}} {{cite key="kouvaris2017evolution" text="Kouvaris et al., 2017"}} {{cite key="watson2016can" text="Watson et al., 2016"}} {{cite key="watson2016evolutionary" text="Watson et al., 2016"}} {{cite key="power2015can" text="Power et al., 2015"}} {{cite key="Watson2014" doi="10.1111/evo.12337" text="Watson et al., 2014"}}. This capability stems from the recombination of established genetic material across evolutionary time-scales. Thus, the exploitation of previously explored solutions and their adaptation to novel contexts represents a fundamental principle of biological evolution {{cite key="Wagner2007" doi="10.1038/nrg2267" text="Wagner et al., 2007"}} {{cite key="Schlosser2004" text="Schlosser2004"}} {{cite key="Calabretta2003" doi="10.1016/S0303-2647(02)00140-5" text="Calabretta et al., 2003"}} {{cite key="Tusscher2011" doi="10.1371/journal.pcbi.1002208" text="Ten Tusscher et al., 2011"}} {{cite key="Wagner1996" text="Wagner et al., 1996"}}.
Within traditional EAs, the integration of past experience remains largely limited to heuristic information stored in the current population, or within the generative model employed by techniques such as CMA-ES for offspring sampling. Consequently, the generative process in current EAs maintains limited memory of previously explored solutions, leading to inefficiencies from either memory loss or the intrinsic inductive bias of generative models.
Generative DMs, however, can be equipped with *epigenetic memory* by preserving information about previously explored solutions. This capability can be implemented through dataset buffering or DM retraining across multiple generations. These approaches offer a model-free methodology to enhance evolutionary sampling capabilities based on past experience, while simultaneously testing new environmental hypotheses through an iteratively updated generative process.
Information holds significant value in optimization, particularly in computationally expensive tasks where maintaining reliable memory is crucial. Refining a model-free generative process via heuristically acquired dataset buffers therefore presents an efficient approach to leverage prior knowledge in evolution. This significantly improves the capacity of an evolutionary process (as modeled by and ) to navigate complex parameter spaces more effectively. Moreover, this ability to learn from past experience substantially augments the adaptability and transferability of evolutionary algorithms to changing environments.

To demonstrate this, we conduct the following experiment:
(i) utilize the static double-peak environment defined in ,
(ii) equip with a memory buffer dataset spanning the past generations, where only the lowest fitness solutions are replaced with current population data,
and (iii) implement time-dependent conditioning that alternates between the first and third quadrants in the parameter space.
We again start with an initial normal distribution population with . We then conditionally sample solutions from the first quadrant for consecutive generations using for $$ during the DM's generative process, followed by conditioning to the third quadrant for the next consecutive generations using during $$, as shown in (A). This process repeats periodically for each lineage, with DM initialization and training on the memory buffer dataset after each generation. The experiment is repeated times, with population dynamics and elite fitness-scores presented in (B,C).
The results reveal that consistently converges to the specified target peak, maintaining performance even under dynamically modified conditions during evolution. Notably, the epigenetic memory enables the evolutionary process to perform discontinuous but targeted transitions between previously visited high-fitness regions when conditions switch between . Rather than exhibiting slow continuous adaptation between peaks located at $$, we observe instantaneous repopulation of the new target peak and heuristic fade-out of the previous one. This rapid, targeted readaptation maintains consistently high fitness scores across conditioning transitions (see (C)), contrasting with the oscillatory elite fitness scores observed in the dynamically changing environment discussed in (C).
This behavior bears striking resemblance to the ecological memory described in Ref. {{cite key="power2015can" text="Power et al., 2015"}}, though achieved here through a heuristically adaptive DM.

In conclusion, our experiments demonstrate the powerful capability of generative DMs to leverage evolutionary history for enhanced optimization processes. The integration of memory components and conditioning schemes in and significantly improves the adaptive capabilities of evolutionary algorithms in dynamic environments.
Our findings extend beyond algorithmic improvements: they raise fundamental questions about unconventional memory mechanisms in biological systems. The observed parallels between DM-based evolutionary processes and biological adaptation mechanisms suggest promising new directions for understanding the principles governing both artificial and natural evolutionary systems.

### Improving on Past Experience: Conditioning for Higher Fitness Can Improve Learning Performance, but Increases Greediness

Next, we investigate the application of fitness conditioning during the DM's generative process: We can jointly train the DM on associated parameters and fitness scores $ _i, f_i=f(_i) $, conditioning the sampling process to generate offspring that potentially achieve a higher target fitness than any previously observed {{cite key="krishnamoorthy2023diffusionmodelsblackboxoptimization" text="Krishnamoorthy et al., 2023"}}, $f^(T)>_i(f_i)$.

Given that the maximum fitness or reward can not be known *a priori*, we propose sampling the target fitness for conditionally generating the next generation based on Fishers fundamental theorem of natural selection, which states that {{cite key="Fisher1930" doi="10.5962/bhl.title.27468" text="Fisher et al., 1930"}} ``The rate of increase in fitness of any organism at any time is equal to its genetic variance in fitness at that time''.
This principle on the rate of expected fitness improvement has intriguing links to inverse reinforcement learning (IRL) {{cite key="schmidhuber2020reinforcementlearningupsidedown" text="Schmidhuber, 2020"}} {{cite key="srivastava2021trainingagentsusingupsidedown" text="Srivastava et al., 2021"}}, as it can not be assumed that conditioning the DM on arbitrarily large fitness (, significantly surpassing the training data) will yield reasonable offspring parameters, especially in early stages of the evolutionary search process.

However, to avoid this algorithm to become too greedy, we here introduce two flavors of fitness sampling,
(i) Fisher-conditioning ,
and (ii) Greedy-conditioning of target fitness , where $_f$ is the mean, $f_c$ the maximum, and $_f$ the STD of the fitness scores $f_i$ of the current population.

Illustrative examples of sampling parameters conditional to target fitness values by a DM pre-trained {{cite key="krishnamoorthy2023diffusionmodelsblackboxoptimization" text="Krishnamoorthy et al., 2023"}} on the double-peak task are shown in (C).
In (A-D), we present optimization results for different configurations of and fitness-conditional applied to the inverted and truncated Rastrigin task (see ), a periodically oscillating function in the two-dimensional plane with four optima located at $|x|=|y|=3.5$. For simplicity, we henceforth refer to the inverted and truncated Rastrigin task simply as Rastrigin task.

Our findings indicate that this fitness conditioning can indeed significantly improve the learning capabilities of , which opens new avenues for exploring complex parameter spaces.
However, aiming for greater fitness increases across generations might also lead to more greedy behavior of our algorithm and thus suboptimal convergence, which we will delve into detail in the following section.

### Novelty-Conditional Sampling: A Good Regularizer for Exploration and Maintaining Diversity

Typically, EAs aim at identifying solutions with optimal fitness values in rugged parameter landscapes. However, depending on the fitness landscape, this can be highly non-trivial and requires a dedicated balance between exploration and exploitation, see for example {{cite key="HazanLevin" doi="10.1089/bioe.2022.0033" text="Hazan et al., 2022"}}.
Recent discussions, originating from developmental biology {{cite key="levin2023darwin" text="Levin et al., 2023"}} {{cite key="levin2022technological" text="Levin et al., 2022"}} suggest that biological systems operate under a different paradigm, where agents continuously explore novel situations to maintain their integrity and adapt to changing environments. This inherent drive for novelty leads to the creation of novel challenges, requiring further adaptation, and thus creating a diversification scaffold {{cite key="Levin2024SelfImprovisingMemory" doi="10.3390/e26060481" text="Levin et al., 2024"}}.

It has recently been argued {{cite key="Levin2024SelfImprovisingMemory" doi="10.3390/e26060481" text="Levin et al., 2024"}}, that the fundamental drive for novelty-biological systems could be rooted in the phenomenon of boredom: biological agents on a variety of scales will seek novel stimuli if their sensory inputs stagnate too long. This is reflected in their intrinsic drive for exploration and discovery, but not necessarily aligns with traditional optimization objectives or search strategies.
In fact, incorporating novelty {{cite key="lehman2011abandoning" text="Lehman et al., 2011"}} or a bias toward quality-diversity {{cite key="pugh2016qualitydiversity" doi="10.3389/frobt.2016.00040" text="Pugh et al., 2016"}} into optimization processes such as EAs significantly improve their performance.
These techniques reinforce search directions in novel parameter regions while penalizing (over)exploitation of already experienced solutions.
Instead of directly optimizing for novel and diverse solutions via modified fitness scores, we propose to use novelty-conditional sampling via .

We utilize a metric for diversity in the heuristic data buffer of our method, and condition the DMs generative process to sample diverse genotypes.
Specifically, we define diversity $_i$ of a single data point $_i$ similar to the non-parametric $k$-nearest-neighbor entropy estimator {{cite key="Lombardi2016KNNEntropy" doi="10.1103/PhysRevE.93.013310" text="Lombardi et al., 2016"}} as $_i=(N-k_j=k^Nd_ij)$, , as the logarithm of its mean distance in parameter space to all other data points $_j$ with a distance $d_ij=|_i-_j|$ larger than the $k$-th nearest neighbor distance $d_$ in the dataset buffer.
In practice, we use this diversity metric as a novelty condition when conditionally training during the evolutionary process, and sample novel data points with target conditions that maximize diversity by favoring large $_i$ (see for details).

We demonstrate this approach on the Rastrigin task discussed in , and show the results in (A-D), while a minimal example of the static double-peak environment can be found in . We compare fitness and diversity measures of different parametrizations of and instances, along with mainstream methods such as a simple genetic algorithm {{cite key="Ha2017blog" text="Ha et al., 2017"}} (SimpleGA) and CMA-ES {{cite key="hansen2001completely" text="Hansen et al., 2001"}}. Specifically, we utilize the method as baseline (fitness optimization without diversity condition), and use different combinations of Novelty-based conditioning and Fisher- and greedy fitness-conditioning (see ) in different instances, where we use single or multiple conditions during evolutionary optimization (snapshots of converged populations are presented in (A)).

In our simulations, we start with a narrowly distributed initial condition with , challenging the respective EAs to explore from a central valley of the fitness landscape and find the different peaks located at $|x|, |y|=3.5$ through exploration (simulation details can be found in ).
We observe from (B) that and the Novelty-conditional method excel at this task: both methods quickly and reliably identify optimal solutions in statistically independent optimization runs.
These approaches demonstrate faster convergence than CMA-ES, while the SimpleGA fails to identify the global optima and resides at the nearest locally-optimal peaks to the center.
Moreover, our methods intrinsically maintain a high level of diversity evidenced in the constantly high entropy of the parameters in the population (see (C)).
This diversity manifests through the fact that our methods can identify multiple optima in complex fitness landscapes reliably. We quantify this in (D) where we present the average number of solutions found cumulatively during a single lineageWe consider a peak in the Rastrigin problem as ``found'' during the course of a single evolutionary search, if at least independent parameter samples of a single lineage are located within a radius of around this particular peak. Cumulatively found solutions during a particular lineage can thus increase with generations if different peaks are either explored simultaneously or successively by the search procedure. for all investigated algorithms.
The results show that the vanilla and the Novelty-conditional can identify $75 The greedy fitness-conditioning solves the problem more quickly (. inset in (B)) but demonstrates slower convergence on average compared to the previous two solver configurations. The greedy exploration maintains high entropy and, unexpectedly, exhibits explorative behavior over time: as illustrated in (D), the greedy configuration, on average, initially identifies a single peak, yet despite the convergence of average fitness, the number of discovered solutions steadily increases with successive generations.
In contrast, Fisher fitness-conditioning and especially CMA-ES show limited diversity and typically converge onto one optima.

Fisher fitness-conditioning and CMA-ES demonstrate limited diversity and typically converge to a single optimum. Nevertheless, CMA-ES consistently identifies the global optimum in the Rastrigin problem, where the parameter space aligns well with the method's Gaussian generative model {{cite key="hansen2001completely" text="Hansen et al., 2001"}}: The algorithm explores the environment by adapting the covariance matrix of a multivariate Gaussian distribution (matching the search space dimension) to best fit the likelihood of the data. The EA's reproduction step is realized by sampling novel data points from this refined generative model, exploring the parameter space through successive Gaussian model adjustments.

In our Rastrigin example, the directions of the nearest local optima near the centered initial generation align with the global optima. Through expansion of the covariance matrix in a particular principal direction, $(x= y)$, CMA-ES efficiently identifies a global optima very efficiently in few generations.
However, this search strategy exhibits a strong inductive bias and can be inefficient when the search space requires complex reorientations of search directions.
We propose that deep-learning-based diffusion models provide a more flexible approach to understanding the parameter space due to the universal approximation theorem {{cite key="Hornik1989" text="Hornik et al., 1989"}}, reflected in their adaptable search strategy.

To illustrate this, we introduce a ``twisted'' variant of the Rastrigin problem. By transforming the coordinate space $$ non-linearly, we warp the peaks of the Rastrigin function along an outward spiraling pattern, where global maxima are twisted relative to the initial local optima near the center (see (E) and for details).
This geometric modification of the fitness landscape significantly impacts CMA-ES reliability, while our and methods maintain their performance despite increased complexity (see (E-H)).

In all situations presented in , using the Novelty-condition introduces a repulsive bias between parameter clusters during the DM's generative process.
As illustrated in (C,G) and (D,H), this leads to two key outcomes: accelerated exploration of high-fitness regions in the parameter space and, simultaneously, to increased population diversity.
While CMA-ES, SimpleGA, and Fisher-based converge to a single solution with limited diversity, both and particularly the Novelty-conditional (greedy) solvers maintain significantly higher diversity even after fitness convergence. That shows that a single population is capable of exploring multiple solutions at once, and that the population intrinsically explores new parameter space regions if environmental conditions are changing.
On average, the Novelty-conditional method shows increased diversity compared to corresponding non-novelty-conditional configurations.

Conditioning on novelty effectively applies neutral selection pressure, promoting population diversity while independently optimizing fitness scores.
This approach serves as an effective regularization mechanism for DM-evolution, generating diverse and novel solutions while maintaining the ability to exploit clusters of elite solutions.

### Genetically conditioning behavior: how information traverses scales

So far, we have demonstrated how the method can be applied to constrain (i) the search dynamics in the parameter-space, (ii) the fitness quality of the samples across generations, and even (iii) improve population wide diversity in a diffusion evolution optimization process.
Building upon these results, we explore its application in selectively sample genotypic parameters to achieve desired phenotypic traits.
Specifically, we explain whether we can conditionally train the DM in using both (i) genotypic representations and (ii) associated phenotypic qualities of agents in Reinforcement Learning (RL) environments {{cite key="sutton1998reinforcement" text="Sutton et al., 1998"}}. The goal is to selectively sample RL agents during an evolutionary process that exhibit specific target behaviors, notably without pretraining the DM.

Traditional RL applications aim to identify policies that enable autonomous agents to effectively navigate their environments: RL agents perceive different aspects of their environment, such as state information and a reward signal, and need to propose actions that maximize reward acquisition. The policy of an agent, , its internal decision-making machinery, is often modeled by Artificial Neural Networks (ANNs) receiving environmental states as input, and outputting high-quality actions that enable the agent to navigate its environment efficiently. The challenge thus is to identify ANN parameters that enable agents to maximize reward acquisition corresponding to high fitness scores.
This is often achieved by gradient-based RL algorithms {{cite key="schulman2017proximalpolicyoptimizationalgorithms" text="Schulman et al., 2017"}} which require careful curation of differentiable reward signals. Especially in multi-objective scenarios either cumbersome reward-shaping {{cite key="Andrew1999PolicyInvarianceRewardTrafo" text="Ng et al., 1999"}} or curriculum learning techniques {{cite key="Bengio2009CurriculumLearning" doi="10.1145/1553374.1553380" text="Bengio et al., 2009"}} are necessary to balance different reward signals, or the environment needs to be extremely general {{cite key="Silver2021" doi="10.1016/j.artint.2021.103535" text="Silver et al., 2021"}} leading to substantial computational overhead and potentially unpredictable behavior {{cite key="Bostrom2013" doi="10.1111/1758-5899.12002" text="Bostrom et al., 2013"}}. In contrast, EAs have proven highly successful to evolve slim and problem-specific ANN-based RL agent policies simply based on cumulative reward measures and often result in much more robust, transferable, and interpretable agent policies {{cite key="hartl2024neuroevolutiondecentralizeddecisionmakingnbead" text="Hartl et al., 2024"}} {{cite key="hartl2024evolutionary" text="Hartl et al., 2024"}} {{cite key="Hartl2021" doi="10.1073/pnas.2019683118" text="Hartl et al., 2021"}} {{cite key="Tang2021" text="Tang et al., 2021"}} {{cite key="Tang2020" doi="10.1145/3377930.3389847" text="Tang et al., 2020"}} {{cite key="Ha2017blog" text="Ha et al., 2017"}} {{cite key="Stanley2002" doi="10.1162/106365602320169811" text="Stanley et al., 2002"}}. As demonstrated in , proves highly effective for this purpose.

The goal of our research extends beyond evolving RL agents with high fitness. We seek to develop agents that exhibit specific target behaviors not encoded in the environment's reward signal, thus remaining neutral to the agent's fitness. Specifically, we apply classifier-free-guidance at the genotypic level of to evolve RL-agents with targeted phenotypic-behavioral traits in their respective environment.

To validate our approach on a minimal yet descriptive example, we employ the cart-pole system {{cite key="barto1983neuronlike" text="Barto et al., 1983"}}. In this system, a cart with a hinged pole moves sideways with the objective of maintaining the pole in a vertical position for as long as possible within a defined range, as illustrated in (A).
The fitness score corresponds to the total number of time steps $N_s500$ before the game termination, which occurs when either the pole-angle exceeding $_= 12^$ or the cart moving beyond the boundaries $x_= 2.4$.
The cart is controlled by an ANN (detailed in ). The network processes four input parameters, the current position, $x(s)$, velocity $ x(s)$, pole angle $(s)$, and pole angular velocity $(s)$, and its outputs determines the cart's movement direction (left or right). The task is considered solved if the RL agent consistently achieves a fitness score of $500$ across multiple episodes.

First, we evolve RL-agents with maximum fitness using , comparing its performance against mainstream methods such as CMA-ES and a SimpleGA. As ANN architecture, we chose Recurrent Neural Networks (RNN) with a different number of layers and hidden units. The results depicted in (B), demonstrate, that the method is capable of solving the problem in as little as generations, although RNNs can be tedious to train in RL applications, while both CMA-ES and the SimpleGA take longer by an order of magnitude; we used a population size of and fitness scores averaged over episodes. Notably, every implementation utilizes elitism. The absence of this feature would further widen the performance gap between our methods CMA-ES and SimpleGA method.
We expanded our comparison to include an analysis of the method, method, specifically when conditioning on producing offspring with high fitness. The results demonstrate that even when operating under Fisher conditional optimization, the performance noticeably exceeds that of the . Notably, every implementation features elitism. The absence of this feature would further widen the performance gap between our methods CMA-ES and SimpleGA would be even more significant.

Next, we focus on controlling the *resting position* $x^(r)=N_s_s=N_s-N_r^N_sx(s)$, which expresses the average position where the cart stabilizes the pole during the final steps of an episode. We conduct independent optimization trials, during which we recorded both the ANN parameters and their corresponding behavioral outcomes $ _i, x_i^(r) $.
To predict the resting position based on the RL-agent parameters, we train a denoted as $f^(r)$, such that . We aim to minimize the weighted mean-square error $h[f_i]|^(r)_i - x^(r)_i|^2$, where $h[f_i]$ serves as the weighting factor (, and ). As shown in (C), the prediction accuracy is particularly strong for agents with high fitness of $ f_i500$. Notably, these high-fitness agents demonstrate resting positions that span the complete range of $x$.
To predict the resting position from the RL-agent parameters, we train a deep ANN, $f^(r)$, such that . The training minimizes the mean-square error $h[f_i]|^(r)_i - x^(r)_i|^2$, where $h[f_i]$ serves as the weighting factor (detailed in ). As shown in (C), the prediction accuracy is particularly strong for high-fitness agents with $f_i500$.
These high-fitness agents demonstrate resting positions spanning the complete range $x$.

Using the joint database of parameters and associated behavioral data $ _i, x_i^(r) $ from earlier evaluations, we ``offline'' on this genetic database, , without utilizing the DM in any further optimization.
We then use the DM to conditionally sample novel genotypes $_$ that parameterize the behavior of RL-agents to balance the pole at specific target locations $x_c= -2, -1, 0, 1, 2 $. The results in (D) demonstrate, that the conditional sampling achieves good accuracy in biasing the corresponding RL-agents towards exhibiting the desired target behavior.

Finally, we use the method to evolve an initially randomized population of ANN parameters for cart-pole RL-agent controllers toward solutions that exhibit specific target behaviors, namely balancing the pole either at resting positions $x_c= -0.5, 0.5, 1 $.
This is achieved without modifying the reward signal, but instead using conditional training of the generative DM on the ANN parameters $_i$ and their associated mean resting positions $x_i^(r)$ measured during the evolutionary process. Offspring genotypes are then selectively generated by conditioning the DM on (see for details).

Notably, this experiment is performed independently of the database and pretrained DM discussed in (C, D). Rather, we begin with a randomized initial population and a randomly initialized DM, that is solely on parameters explored during the respectively evolving populations of cart-pole agents, , in an ``online'' mode.
 (E) shows the measured resting positions $x_i^(r)$ for the independent lineages with . These positions $x_i^(r)$ correspond to generated agents $_i$ that achieved an average fitness score of $500$ over consecutive episodes.

The generative process demonstrates clear bias in generating genotypic parameters that encode specific functional behaviors at the phenotypic level that is neutral to the agents' fitness scores.
Beyond intriguing potential biological implications (discussed below), our method enables efficient multi-objective optimization across various problem domains without requiring complex reward shaping techniques {{cite key="Andrew1999PolicyInvarianceRewardTrafo" text="Ng et al., 1999"}}.
Through classifier-free-guidance conditioning of the generative process at genotypic parameter level, we direct evolutionary search toward parameter space regions that yield desired phenotypical behaviors.
 effectively channels conditional information (specifically, desired behavior) across multiple layers of abstraction, from the generative phase at the genotypic level to actual behavior of ANN-based autonomous RL-agents at the phenotypic level in physically realistic environments. This bridging occurs through joint training of a generative model on governing genotypic parameters and their associated phenotypic traits. DMs capture the developmental layer between genotypes and phenotypes {{cite key="levin2023darwin" text="Levin et al., 2023"}} by learning how to gradually generate parameters, notably through step-wise denoising operations, that conform to conditionally encoded phenotypic traits. In essence, DMs encapsulate the computationally irreducible nature {{cite key="Wolfram2002" text="Wolfram et al., 2002"}} of the developmental process by learning how to actually compute high-quality samples through step-wise error correction mechanisms conditional to specified target features, thereby forming an associative memory of domain-specific generative processes.

## Discussion

Our work, alongside a complementary contribution {{cite key="zhang2024diffevo" text="Zhang et al., 2024"}}, establishes a connection between diffusion models (DMs) and evolutionary algorithms (EAs) through shared underlying conceptual and mathematical foundations: DMs can be viewed as evolutionary processes in disguise.
In this paper, we demonstrate that deep-learning based DMs can effectively serve as efficient generative models in EAs, enhancing genotypic recombination operations.
Rather than relying on pretraining DMs with large general datasets, we continuously refine DMs using heuristically acquired, high-quality parameters from evolutionary process. This iterative refinement of the DM's generative process, based on the most recent evolutionary evidence in biology, enables the DM to be adaptive to evolutionary changes.

DMs leverage Artificial Neural Network (ANN) to sample novel data points conforming to a target parameter distributions. Given their status as universal function approximators {{cite key="Hornik1989" text="Hornik et al., 1989"}}, ANNs excel at learning complex correlations within arbitrary datasets, making them ideal for identifying subtle correlations in parameters of evolutionary processes.
Through iterative refinement of the DM's generative process using heuristically acquired high-quality data from evolutionary processes, we propose the novel *Heuristically Adaptive Diffusion-Model Evolutionary Strategy* () method.
We contrast our method's performance with mainstream EA techniques across various numerical optimization scenarios and report significant improvements in adaptability to changing environments while maintaining reliable convergence to target solutions.

DMs augment evolutionary processes with unconventional (epigenetic) memory {{cite key="jablonka_2009_transgenerational" doi="10.1086/598822" text="Jablonka et al., 2009"}} {{cite key="jablonka_2017_the" doi="10.1098/rsfs.2016.0135" text="Jablonka et al., 2017"}}: Using elite buffer datasets collected across generations or persistent traits in constantly retrained DMs allows the generative process to utilize previously experienced information, thus enabling faster adaptation in changing environments.
This memory capability proves especially crucial when objective functions are computationally expensive. Our findings confirm that maintaining a memory buffer enhances both search result quality and diversity.

Moreover, via classifier-free-guidance techniques {{cite key="ho2022classifier" text="Ho et al., 2022"}}, we can utilize conditional sampling in DMs to directly bias the evolutionary search dynamics, steering it towards regions in the parameter space that exhibit desired target traits. This leverages multi-objective optimization without the need for complex reward shaping {{cite key="Andrew1999PolicyInvarianceRewardTrafo" text="Ng et al., 1999"}} or curricula learning techniques {{cite key="Bengio2009CurriculumLearning" doi="10.1145/1553374.1553380" text="Bengio et al., 2009"}}.
By conditioning the DM's generative phase across successive generations, we demonstrate control over:
(i) the search dynamics in the parameter-space,
(ii) sampling offspring generations with specific fitness distributions similar to inverse reinforcement learning {{cite key="schmidhuber2020reinforcementlearningupsidedown" text="Schmidhuber, 2020"}} and in addition controlling the diversity or greediness of the population,
(iii) biasing the search towards desired phenotypic traits that are neutral to the problem's fitness score, and
(iv) even to explicitly maintain population diversity through novelty- or diversity-conditioning.
This conditional sampling mirrors image- or video-generation techniques that are controlled by custom text-inputs.
Our *Conditional, Heuristically-Adaptive ReguLarized Evolutionary Strategy through Diffusion* () method introduces conditional sampling during optimization, effectively constraining search result qualities via custom control parameters defined independently to the task's objective function.
Thus, our approach represents, to the best of our knowledge, the first ``Talk to your Optimizer'' {{cite key="Mathews2018" doi="10.1016/j.copbio.2018.03.008" text="Mathews et al., 2018"}} application.

In that way, DMs demonstratively outperform the generative models of mainstream genetic algorithms in flexibility, versatility, and control over the search dynamics:
With and we can successfully solve high-dimensional complex optimization problems, and even bias the search-dynamics toward desired behavior, out-competing mainstream approaches.
Through an epigenetic dataset memory buffer, we can even dynamically condition the search behavior to revisit promising, previously experienced parameter space regions, similar to an associative memory {{cite key="Ambrogioni2023" text="Ambrogioni, 2023"}} {{cite key="Watson2014" doi="10.1111/evo.12337" text="Watson et al., 2014"}} {{cite key="power2015can" text="Power et al., 2015"}}.
Moreover, such unconventional memory properties enable specific conditioning of the generative process across evolutionary generations to actively promote novelty and diversity, as effective novelty search requires memory capability {{cite key="stanley2015greatness" text="Stanley et al., 2015"}}.
Eventually, both and solutions show remarkable diversity, particularly in reinforcement learning tasks.

Several limitations of the current approach can be extended in future work:
First, while biological evolution operates with discrete chemical building blocks, we have applied our algorithm only to continuous parameter spaces.
Although we utilized several DM architectures and observed largely architecture agnostic search dynamics with sufficiently large DM latent spaces, the balance between population size, memory buffer dataset size, training epochs, learning rate schedule, and the number of evolutionary generations between DM retraining may affect search dynamics.
High quality data proves crucial for both diversity and convergence rates.
Careful consideration is necessary to balance exploration-exploitation behavior, particularly regarding result diversity. Questions remain about whether to retrain a single DM between generations or train different DMs from scratch using updated heuristic data.
Moreover, the ratio of the active population to the total possible solutions in the parameter space needs to be explored.

Intriguingly, our methods demonstrate several aspects relevant to the emerging field of Diverse Intelligence {{cite key="levin_technological_2022" doi="10.3389/fnsys.2022.768201" text="Levin et al."}}, in which cognitive and epistemic dynamics are studied in a very wide range of embodiments and spatio-temporal scales. For example, the DM's generative process applies successive denoising steps, transforming initially random input into successively refined highly-correlated, high-quality parameter output conforming to a training dataset.
This iterative denoising process represents a perception-action cycle of genotypic parameters similar to that studied in the behavior of agents {{cite key="Vernon_EmbodiedCognition" doi="10.3389/fpsyg.2015.01660" text="Vernon et al., 2015"}} {{cite key="GORDON_The_road_towards_understanding" doi="10.1016/j.neubiorev.2021.09.034" text="Gordon et al., 2021"}} and in Neural Cellular Automata {{cite key="Mordvintsev2020" doi="10.23915/distill.00023" text="Mordvintsev et al., 2020"}} {{cite key="Li2002" doi="10.1080/13658810210137004" text="Li et al., 2002"}}, driving (, poorly adapted) genotypes towards statistically more probable (, better adapted) parameter space regions.
Furthermore, this process can demonstratively learn from experience and, through conditioning, responds to external stimuli that are orthogonal, or neutral to a fitness score.
This perspective reframes the evolutionary process as an active learning system {{cite key="watson2016can" text="Watson et al., 2016"}}.
Thus, an evolutionary process's classification as being a variational or transformational depends on the observer's perspective: individuals experience learning as transformational, refining an internal world model while maintaining their ``identity''. From an evolutionary or ecosystem perspective {{cite key="VariationalEcology_and_the_physics" doi="10.1016/j.plrev.2018.12.002" text="Ramstead et al., 2019"}}, individuals represent temporary ``experiments'', while interacting species from a transformational learning system conditional to particular environmental constraints {{cite key="watson2023collective" text="Watson et al., 2023"}} {{cite key="watson2022design" text="Watson et al., 2022"}} {{cite key="kouvaris2017evolution" text="Kouvaris et al., 2017"}} {{cite key="watson2016can" text="Watson et al., 2016"}} {{cite key="watson2016evolutionary" text="Watson et al., 2016"}} {{cite key="power2015can" text="Power et al., 2015"}} {{cite key="Watson2014" doi="10.1111/evo.12337" text="Watson et al., 2014"}}.

### A paradigm shift: Diffusion Models sample Gene-Expressions rather than Genomic Parameters

Diffusion models have recently been identified as associative memories {{cite key="Ambrogioni2023" text="Ambrogioni, 2023"}} {{cite key="Hopfield1982" doi="10.1103/PhysRev.83.34" text="Callen et al., 1951"}}, and, in a complementary work, as evolutionary algorithms {{cite key="zhang2024diffevo" text="Zhang et al., 2024"}}.
Correspondingly, evolution can be understood as a form of Hebbian-learning {{cite key="watson2023collective" text="Watson et al., 2023"}} {{cite key="kouvaris2017evolution" text="Kouvaris et al., 2017"}} {{cite key="watson2016can" text="Watson et al., 2016"}} {{cite key="watson2016evolutionary" text="Watson et al., 2016"}} {{cite key="power2015can" text="Power et al., 2015"}} {{cite key="Watson2014" doi="10.1111/evo.12337" text="Watson et al., 2014"}}.
Evolutionary learning operating at the bio-molecular level, maintaining DNA-based associative memory with self-regulatory capabilities in expressing protein sequences that constrain functionality of their host cell. This perspective presents DNA as a generative model that initializes the developmental process of an organism rather than a direct blue-print of the latter {{cite key="mitchell2024genomic" text="Mitchell et al., 2024"}} {{cite key="levin2023darwin" text="Levin et al., 2023"}} {{cite key="Friston2023Variational" doi="10.3390/e25070964" text="Friston et al., 2023"}}. In this process, genes are expressed in modular response to host-cells configuration, internal state, and environment.

Our research demonstrated that DMs, when trained on generating functional parameters conditionally to associated behavioral features, can be used to selectively evolve agent policies exhibiting targeted behavior that is neutral to the fitness score. We explicitly show this in experiments with a cart-pole environment where agents balance a pole vertically, but conditional at specific target locations: The same DM model can generate distinct control parameters for a cart-pole agent, enabling pole stabilization at different desired locations, , $x_A$, or $x_B x_A$, simply by conditioning the DM's generative denoising process on policy $A$ or $B$.
Moreover, we can smoothly transform between these policies by exchanging the respective conditions: When shifting from policy $A$ to $B$, the DM adapts the agent's controller's parameters accordingly, representing an unconventional form of behavioral control through parameter reconfiguration. This mechanism closely parallels how gene-regulatory networks dynamically reconfigure cell functionality in response to internal or external stimuli {{cite key="jaeger_bioattractors_2014" doi="10.1113/jphysiol.2014.272385" pmid="24882812" text="Jaeger et al."}} {{cite key="alon_introduction_2006" doi="10.1201/9781420011432" text="Alon et al."}} {{cite key="alon_network_2007" doi="10.1038/nrg2102" pmid="17510665" text="Alon et al."}} {{cite key="davidson_gene_2006" doi="10.1126/science.1113832" pmid="16469913" text="Davidson et al."}} {{cite key="levine_gene_2005" doi="10.1073/pnas.0408031102" text="Levine et al."}} {{cite key="kauffman_metabolic_1969" doi="10.1016/0022-5193(69)90015-0" text="Kauffman et al."}}.

Viewing this through the lens of recent interpretations of the genome as a generative model {{cite key="mitchell2024genomic" text="Mitchell et al., 2024"}} {{cite key="levin2023darwin" text="Levin et al., 2023"}} {{cite key="Friston2023Variational" doi="10.3390/e25070964" text="Friston et al., 2023"}}, we hypothesize that the DM used in our methods literally represents a lineage's evolving genome, including its ability to self-regularize and utilize gene expressions that reconfigure phenotype functionality based on environmental constraints (as demonstrated by conditions $A$ or $B$ in the above cart-pole example). This suggests that the parameters in our work do not represent genotypic representations but gene expressions encoding phenotype functionality and behavior, similar to the ways in which gene expressions encode protein sequences that control cellular behavior. The complete genome (, represent by the DM) contains much richer information, including an associative memory that is accessible when needed.
We propose that generative diffusion models are good models for self-regulatory, generative DNA, sampling gene-expressions rather than genotypic representations

Thus, we believe that our model is much closer to biology than previous evolutionary methods, by representing DNA as a generative model with associative memory, surpassing previous evolutionary methods in detail and functionality. This representation enables our evolutionary search strategy to specifically respond to external conditions and generates problem-specific parameter expressions through conditional denoising processes that are fundamentally rooted in non-equilibrium physics {{cite key="sohl2015deep" text="Sohl-Dickstein et al., 2015"}}. Such capabilities allow dynamic reconfiguration of phenotype behavior, closely mirroring biological systems' adaptability, in turn promoting intriguing technological innovations.

## Acknowledgements

We thank Sebastian Risi, Léo Pio-Lopez, Patrick Erickson, Josef Kaufmann, and Lukas Rammelmüller for helpful discussions.
BH acknowledges an APART-MINT Stipend of the Austrian Academy of Sciences.
The authors acknowledge the Tufts University High Performance Compute Cluster and the Vienna Scientific Cluster which have been utilized for the research reported in this paper.
ML gratefully acknowledges support via Grant 62212 from the John Templeton Foundation.

## Author declarations section

The authors have no conflicts to disclose.

## Data availability statement

Computational protocols and numerical data that support the findings of this study are shown in this article, and the Appendix.

## Algorithmic Details

### Fitness re-weighting with the Roulette-Wheel Method

In order to reweigh the importance of parameters $_i$ from the training dataset $= _1,_2,,_i,,_ $ during training of the diffusion models, we rely on a reweighing function $h[f_i]$ of the parameter fitness $f_i=f(_i)$.
Inspired by ``roulette-wheel selection'' {{cite key="holland1992adaptation" text="Holland et al., 1992"}}, we define the remapping function $h[f_i]$ assuming sorted fitness scores, $f_i f_i+1$, as

 h[f_i; w] = w ,_j=1^i F(f_j)_k=1^_j=1^k F(f_j),

where we introduced the relative fitness
$F(f_i)=(s(f_i-f_)/(f_i-f_))$, with selection pressure $s$. $f_$ and $f_$ are the minimum and maximum fitness values associated to the elements in current population $_= _,i $.
The weighting factor $w$ is either set to $w_=1$, leading to a normalized $h[f_i]$, or represents the fitness weights before rescaling $w_f=_i=1^|f_i|$.

In practice, we follow two paths: (i) we either reweigh the parameter loss defined in via a reweighing function $h[f_i, w_f]$, or (ii) utilize the reweighing function $h[f_i, w_]$ as a probability for selecting training data points from the dataset buffer $$.

### Blending Generative- and Heuristic Crossover with Mutations

To generate a novel generation $_+1= _+1,i $, we either rely on the **generative process** $_+1,j p(x)$ of the diffusion model $$, or perform **manual crossover** operations $_+1,k=_,l_,m$ of existing genetic material in the current population $_$; for the manual crossover, we select two parent genotypes $_,l,_,m h[f_e; w_]$ from the $N_e$ elite solutions with fitness $f_e$ larger than $(-N_e)/$ percent of the current population $_$ (see ), and chose parameters of either parent $l, m$ at random to form an offspring genotype $_+1,k$.
We sample a total number of $( - N_c)$ novel parameters from the diffusion model, and perform $N_c$ manual crossover operations; thus, the parameter $N_c$ is termed *crossover ratio*.

Additionally, we employ **mutation operations** manually for both parameters sampled by the diffusion model and from manual crossover.
To this end, we define a *mutation scale* parameter $t_$, and fully rely on the diffusion operation defined in to mutate a parameter $_t_ + 1-_t_$, with $(0,I^D)$.
Moreover, we define a *mutation ratio* $N_$ specifying the fraction of the novel generation $_+1$ that is randomly selected to be subjected to mutation via $t_$ diffusion steps.

We allow ``readaption'' of such noisy parameters at a *readaptation rate* $t_a$: to this end, we use the novel and mutated population as initial configurations for the diffusion model and perform $t_a$ denoising steps, , starting at diffusion-time $t=t_a$; Notably, $_t=0$ represent fully denoised samples while $_t=T$ samples are fully diffused.

### Symbols

All symbols used in our methods are collected in .

1.5
lp5cmX
 **Symbol** & **Definition** & **Example/Usage** lname -- continued from previous page **Symbol** & **Definition** & **Example/Usage** r*Continued on next page* l*General Parameters* $D$ & Parameter dimension & Dimension of search space $$& Generation index & $ = 1,2,,N_$ $N_$ & Total number of generations & Evolution stops at $ = N_$ $N_p$ & Population size & Number of individuals per generation $N_e$ & Elite ratio & Number of best performing individuals from population $N_c$ & Crossover ratio & Number of individuals from population for crossover $N_$ & Mutation ratio & Number of individuals from population for mutation $t_$ & Mutation scale & Number of diffusion time-steps used to mutate samples $t_a$ & Readaptation rate & Number of diffusion time-steps to readapt (de mutated samples $_I$ & Initial standard deviation & STD of initial population $s$ & Selection pressure & Sharpness of ``roulette wheel selection`` fitness reweighing in l*Population and Genome* $$& Genome variables & Individual parameter set $$& Population & Set of all genomes in a generation $_$& Population at generation $$ & $ _,1, _,2, , _,N_p $ $$ & Dataset buffer & Collection of past elite solutions l*Diffusion Model Parameters* $t$ & Diffusion time & $t = 1,2,,T$ $_t$ & State at diffusion time $t$ & Parameters during diffusion process $_t$ & Noise schedule & Controls noise level at time $t$ $$ & Random noise & $ (0,I^D)$ $_$ & Neural network & Predicts noise during denoising $$ & Generative model & Maps current to next generation l*Fitness and Conditioning* $f()$ & Fitness function & Evaluates quality of genome $h[f]$& Weighting function & Maps fitness to sampling probability $$& Condition variables & Target for conditioning $()$& Classifier function & Maps genome to condition l*Diffusion Model Architecture (typically feed-forward)* $N_$ & Number of hidden layers & - $N_$ & Number of hidden units per hidden layers & - $f_$ & Activation function of hidden units & - $_$ & Learning Rate & The learning rate used during training. $N_$ & Epochs & The number of training epochs. l*Special Functions* $p()$ & Probability density & Distribution of parameters $L()$ & Loss function & Training objective for diffusion model ## Simulation Details

 provides an overview of the simulation parameters for the results depicted in the main text. Additional remarks can be found in the text below.

l|c|c|c|c|c|c|c|c

 **Experiment** & **Solver** & $$ & $$ & $N_/$ & $N_e/$ & $N_c/$ & $N_/$ & $t_ / T$ & & 256 & 0.5 & 1 & $0.15$ & 0 & 1 & $510^-2$ & & 256 & 2 & 3 & $0.15$ & $2^-3$ & 1 & $510^-2$ & & 256 & 2 & 3 & $0.15$ & $2^-3$ & 1 & $510^-2$ & & 256 & 0.2 & 10 & $0.25$ & $0$ & 0.1 & $210^-1$ (B) & & 256 & 0.5 & 4 & 0.2 & 0.4 & 1 & 0.1 (C) & & 256 & 0.5 & 4 & 0.2 & 0.4 & 1 & 0.1 (D) & & 32 & 0.5 & 16 & 0.25 & 0.45 & 0.1 & 0.2 [1ex]

c [-2ex]

**Experiment** & $t_a$ & $s$ & $w$ & $N_$ & $N_$ & $f_$ & $_$ & $N_$ & 0 & 10 & $w_$ & 3 & 24 & Leaky-ReLU & $10^-3$ & 100 & 0 & 5 & $w_$ & 3 & 24 & Leaky-ReLU & $10^-2$ & 200 & 0 & 5 & $w_$ & 3 & 24 & Leaky-ReLU & $10^-2$ & 200 & 0 & 12 & $w_f$ & 2 & 64 & ReLU & $10^-2$ & 200 (B) & 0 & 18 & $w_$ & 4 & 32 & Leaky-ReLU & $10^-2$ & 200 (C) & 0 & 18 & $w_$ & 4 & 32 & Leaky-ReLU & $10^-2$ & 200 (D) & 0 & 8 & $w_f$ & 3 & 324 & ELU & $10^-3$ & 500 For training the diffusion model for and experiments, we use the *Adam* optimizer, a batch-size of 256, and an $L2$ weight-decay of $_L2=10^-5$ in all our simulations.

For the results depicted in , we maintain a population-size of , $k=128$, $=10$, and $=10^-8$.

## Sampling Diversity Conditions

During sampling of the diffusion model in , we need to identify target conditions that bias the generative process to bring forth novel data points $_$ with large diversity measure. These conditions are related to entropy measures {{cite key="Lombardi2016KNNEntropy" doi="10.1103/PhysRevE.93.013310" text="Lombardi et al., 2016"}} of the current population and don't have a well-defined objective target value (the diversity measure is a dynamic property of an individual in a given population rather than an objective trait at the individual level).
Thus, we sample the target conditions at every generation from a heuristic Boltzmann distribution $p_N(- E(f, ^(N)))$, with $E(f_i, ^(N)) = ^(N)_i+_0$, where we introduced the rescaled fitness $_i=1-f_i - f_f_-f_$, and transform to positive values by adding $_0=|_i(_i)+|$.
In that way, target conditions with large $_i$ are sampled with higher probability, which effectively biases the generative process of the diffusion model towards sampling novel offspring genotypes with larger diversity $__i(_i)$ than present in the current population, $_i$.

## Two-Dimensional Fitness Landscapes

### Fitness- and Diversity Conditioning for the Double-Peak Task

We used the double-peak problem as minimal toy-example for the results shown in the main text. We refer to for the definition and the main text for details.

Similar to , we here discuss the results of different and configurations on the minimal double-peak task. The results are shown in . While for this particular situation, CMA-ES and the SimpleGA converge the fastest (see averaged fitness dynamics in (B)), the Novelty-conditional instances are second in performance, even better than the fitness-conditional and the baseline algorithms. This is rooted in the fact that the fitness signal of the narrow initial population is small, and all and instances are used in a non-greedy setting with low selection pressure (see ).

Moreover, we see that the vast majority of the Novelty-conditional instances (but also to some extend the baseline solver) reliable identify and even stabilize on both peaks in the fitness landscape, see (D), while the more greedy fitness-conditional algorithms often collapse onto one solution after many generations.
In contrast, the state-of-the-art CMA-ES and SimpleGA methods basically zoom in onto one peak very quickly.

Notably, in contrast to the results discussed in , we don't use any form of mutational exploration in this setting.

### The inverse and twisted Rastrigin Task

The Rastrigin function is defined by $f(**x**)=An+ _i=1^2 [ x_i^2 -A (2 x_i )]$ with $**x**=(x_1, x_2)$; we chose $A=10$.
For the ``twisted''-Rastrigin function, we use a spiral coordinate transformation $**x** =r((+ r), (+ r))$, with polar coordinates $r=||$ and $=(x_2, x1)$, and constant $$. We evaluate $h(**x**)=f()$.
For both the Rastrigin and twisted-Rastrigin function, we evaluate use the negative function value for our optimization experiments truncate the function values for $|x_i|>4$ to $0$. In that way, we establish an oscillatory fitness landscape with four maxima located at $|x_i^*|=3.5$ for the Rastrigin function, with a maximum fitness value of $f_ 64.625$. The maxima of the twisted-Rastrigin function are correspondingly transformed.

### Grid-Based Entropy Estimate

Similar to Ref. {{cite key="zhang2024diffevo" text="Zhang et al., 2024"}}, we quantify the diversity of the solutions by
(i) dividing the 2-D plane into a grid of $101 101$ in the range $x,y$, and
(ii) counting the frequencies of all solutions of a particular generation falling into different grid cells $i$. The entropy $H$ is then evaluated as

 H=_i=1^N P_i_2 P_i,

where $P_i$ is the probability of data points being located in grid $i$. This simple and coarse method allows us to quantify entropy focusing solely on the diversity of solutions across different basins and explicitly avoiding contribution of local diversities.

## Cart-Pole Agents

In , we utilized different Artificial Neural Network (ANN) architectures to benchmark our algorithms.
More specifically, we used multilayer feed-forward (FF), recurrent- {{cite key="Rumelhart1986a" text="Rumelhart et al., 1986"}} (RNN), and recurrent gene-regulatory networks {{cite key="hartl2024evolutionary" text="Hartl et al., 2024"}} (RGRN).

For the results depicted in (B), we used RNNs with one to three hidden layers with either eight or 16 hidden units per hidden layer.

For the results depicted in (C), we used FF agent architectures with one hidden layer with four hidden units and *ReLU* activation function, $f_(x)=(x, 0)$.

For the results depicted in (E), we used an RGRN agent architecture with one hidden layer with a single hidden neuron (see Appendix A in Ref. {{cite key="hartl2024evolutionary" text="Hartl et al., 2024"}} for details).

## Cart-Pole Conditioning

In practice, we conditionally train the DM during optimization in jointly on the ANN parameters $_i$ and the associated resting position $x^(r)_i$, the resting velocity $ x^(r)_i$, and the associated fitness score $f_i$ averaged over episodes.
Thus, the vector-valued conditions for given ANN parameters $_i$ comprises .

## Bibliography

- {{cite key="darwin1959origin" text="Darwin et al., 1959"}}
- {{cite key="dawkins2016selfish" text="Dawkins et al., 2016"}}
- {{cite key="kandel_principles_2013" text="Kandel et al., 2013"}}
- {{cite key="courville2006bayesian" text="Courville et al., 2006"}}
- {{cite key="holland2000emergence" text="Holland et al., 2000"}}
- {{cite key="dayan_theoretical_2001" text="Dayan et al., 2001"}}
- {{cite key="watson2023collective" text="Watson et al., 2023"}}
- {{cite key="vanchurin2022toward" text="Vanchurin et al., 2022"}}
- {{cite key="levin2022technological" text="Levin et al., 2022"}}
- {{cite key="watson2022design" text="Watson et al., 2022"}}
- {{cite key="kouvaris2017evolution" text="Kouvaris et al., 2017"}}
- {{cite key="watson2016can" text="Watson et al., 2016"}}
- {{cite key="watson2016evolutionary" text="Watson et al., 2016"}}
- {{cite key="power2015can" text="Power et al., 2015"}}
- {{cite key="hinton1987learning" text="Hinton et al., 1987"}}
- {{cite key="baldwin2018new" text="Baldwin et al., 2018"}}
- {{cite key="vikhar2016evolutionary" text="Vikhar et al., 2016"}}
- {{cite key="goldberg1989genetic" text="Golberg et al., 1989"}}
- {{cite key="grefenstette1993genetic" text="Grefenstette et al., 1993"}}
- {{cite key="holland1992adaptation" text="Holland et al., 1992"}}
- {{cite key="Katoch2020" doi="10.1007/s11042-020-10139-6" text="Katoch et al., 2020"}}
- {{cite key="hansen2001completely" text="Hansen et al., 2001"}}
- {{cite key="Buckley2024NaturalInduction" doi="10.3390/e26090765" text="Buckley et al., 2024"}}
- {{cite key="McMillen2024Collective" doi="10.1038/s42003-024-06037-4" text="McMillen et al., 2024"}}
- {{cite key="levin2023darwin" text="Levin et al., 2023"}}
- {{cite key="mitchell2024genomic" text="Mitchell et al., 2024"}}
- {{cite key="pezzulo_2015_remembering" doi="10.1039/c5ib00221d" text="Pezzulo et al., 2015"}}
- {{cite key="pezzulo_2016_topdown" doi="10.1098/rsif.2016.0555" text="Pezzulo et al., 2016"}}
- {{cite key="LevinCollectiveIntelligence" doi="10.7551/mitpress/14642.003.0013" text="Levin et al., 2023"}}
- {{cite key="Wolfram2002" text="Wolfram et al., 2002"}}
- {{cite key="Fields2023Regulative" doi="10.1016/j.biosystems.2023.104927" text="Fields et al., 2023"}}
- {{cite key="hartl2024evolutionary" text="Hartl et al., 2024"}}
- {{cite key="Shreesha2023" doi="10.3390/e25010131" text="Shreesha et al., 2023"}}
- {{cite key="Watson2014" doi="10.1111/evo.12337" text="Watson et al., 2014"}}
- {{cite key="hebb1949organization" text="Hebb et al., 1949"}}
- {{cite key="Hopfield1982" doi="10.1103/PhysRev.83.34" text="Callen et al., 1951"}}
- {{cite key="GarciaCastillo2024" doi="10.1126/sciadv.adp2102" text="Garcia Castillo et al., 2024"}}
- {{cite key="stanley2015greatness" text="Stanley et al., 2015"}}
- {{cite key="lehman2011abandoning" text="Lehman et al., 2011"}}
- {{cite key="pugh2016qualitydiversity" doi="10.3389/frobt.2016.00040" text="Pugh et al., 2016"}}
- {{cite key="kingma2013auto" text="Kingma et al., 2013"}}
- {{cite key="gaier2020discovering" text="Gaier et al., 2020"}}
- {{cite key="bentley2022evolving" text="Bentley et al., 2022"}}
- {{cite key="Caldwell2022DeepOpt" doi="10.1007/s42979-022-01109-w" text="Caldwell et al., 2022"}}
- {{cite key="Frank2019" doi="10.1016/j.jtbi.2019.02.012" text="Frank et al., 2019"}}
- {{cite key="Frank2018" doi="10.1073/pnas.1809787115" text="Frank, 2018"}}
- {{cite key="Frank2013" doi="10.1371/journal.pbio.1001578" text="Frank et al., 2013"}}
- {{cite key="Frank2007" doi="10.1371/journal.pone.0001021" text="Frank et al., 2007"}}
- {{cite key="Wagner2014" doi="10.1098/rsif.2013.1190" text="Wagner et al., 2014"}}
- {{cite key="Wagner2011" doi="10.1016/j.tig.2011.06.002" text="Wagner et al., 2011"}}
- {{cite key="Tusscher2011" doi="10.1371/journal.pcbi.1002208" text="Ten Tusscher et al., 2011"}}
- {{cite key="Wagner1996" text="Wagner et al., 1996"}}
- {{cite key="Mordvintsev2022" doi="10.1162/isal_a_00552" text="Mordvintsev et al., 2022"}}
- {{cite key="Mordvintsev2020" doi="10.23915/distill.00023" text="Mordvintsev et al., 2020"}}
- {{cite key="Li2002" doi="10.1080/13658810210137004" text="Li et al., 2002"}}
- {{cite key="Langton1997" text="Langton et al., 1997"}}
- {{cite key="Wagner2007" doi="10.1038/nrg2267" text="Wagner et al., 2007"}}
- {{cite key="Schlosser2004" text="Schlosser2004"}}
- {{cite key="Calabretta2003" doi="10.1016/S0303-2647(02)00140-5" text="Calabretta et al., 2003"}}
- {{cite key="Stanley2002" doi="10.1162/106365602320169811" text="Stanley et al., 2002"}}
- {{cite key="najarro2022hypernca" text="Najarro et al., 2022"}}
- {{cite key="najarro2023towards" text="Najarro et al., 2023"}}
- {{cite key="chang2018neural" text="Chang et al., 2018"}}
- {{cite key="premakumar2024unexpectedbenefitsselfmodelingneural" text="Premakumar et al., 2024"}}
- {{cite key="zagal2011towards" text="Zagal et al., 2011"}}
- {{cite key="Dhariwal2021DMBeatGANs" text="Dhariwal et al., 2021"}}
- {{cite key="ho2020denoising" text="Ho et al., 2020"}}
- {{cite key="song2020denoising" text="song2020denoising"}}
- {{cite key="sohl2015deep" text="Sohl-Dickstein et al., 2015"}}
- {{cite key="rombach2022high" text="Rombach et al., 2022"}}
- {{cite key="brooks2024video" text="Brooks et al., 2024"}}
- {{cite key="ho2022classifier" text="Ho et al., 2022"}}
- {{cite key="Jumper2021" doi="10.1038/s41586-021-03819-2" text="Jumper et al., 2021"}}
- {{cite key="yan2024EmoDM" text="Yan et al., 2024"}}
- {{cite key="Higham2023" text="Higham et al., 2023"}}
- {{cite key="krishnamoorthy2023diffusionmodelsblackboxoptimization" text="Krishnamoorthy et al., 2023"}}
- {{cite key="peebles2022learninglearngenerativemodels" text="Peebles et al., 2022"}}
- {{cite key="alonso2024diffusionworldmodelingvisual" text="Alonso et al., 2024"}}
- {{cite key="zhang2024diffevo" text="Zhang et al., 2024"}}
- {{cite key="Callen1951" text="Callen1951"}}
- {{cite key="Ambrogioni2023" text="Ambrogioni, 2023"}}
- {{cite key="Andrew1999PolicyInvarianceRewardTrafo" text="Ng et al., 1999"}}
- {{cite key="sehnke2010parameter" text="Sehnke et al., 2010"}}
- {{cite key="Lugmayr2022RePaint" doi="10.1109/CVPR52688.2022.01117" text="Lugmayr et al., 2022"}}
- {{cite key="Mathews2018" doi="10.1016/j.copbio.2018.03.008" text="Mathews et al., 2018"}}
- {{cite key="sutton1998reinforcement" text="Sutton et al., 1998"}}
- {{cite key="Sutskever2013Momentum" text="Sutskever et al., 2013"}}
- {{cite key="Bengio2009CurriculumLearning" doi="10.1145/1553374.1553380" text="Bengio et al., 2009"}}
- {{cite key="Frank2009a" doi="10.1111/j.1420-9101.2009.01775.x" text="Frank et al., 2009"}}
- {{cite key="Fisher1930" doi="10.5962/bhl.title.27468" text="Fisher et al., 1930"}}
- {{cite key="schmidhuber2020reinforcementlearningupsidedown" text="Schmidhuber, 2020"}}
- {{cite key="srivastava2021trainingagentsusingupsidedown" text="Srivastava et al., 2021"}}
- {{cite key="HazanLevin" doi="10.1089/bioe.2022.0033" text="Hazan et al., 2022"}}
- {{cite key="Levin2024SelfImprovisingMemory" doi="10.3390/e26060481" text="Levin et al., 2024"}}
- {{cite key="Lombardi2016KNNEntropy" doi="10.1103/PhysRevE.93.013310" text="Lombardi et al., 2016"}}
- {{cite key="Ha2017blog" text="Ha et al., 2017"}}
- {{cite key="Hornik1989" text="Hornik et al., 1989"}}
- {{cite key="schulman2017proximalpolicyoptimizationalgorithms" text="Schulman et al., 2017"}}
- {{cite key="Silver2021" doi="10.1016/j.artint.2021.103535" text="Silver et al., 2021"}}
- {{cite key="Bostrom2013" doi="10.1111/1758-5899.12002" text="Bostrom et al., 2013"}}
- {{cite key="hartl2024neuroevolutiondecentralizeddecisionmakingnbead" text="Hartl et al., 2024"}}
- {{cite key="Hartl2021" doi="10.1073/pnas.2019683118" text="Hartl et al., 2021"}}
- {{cite key="Tang2021" text="Tang et al., 2021"}}
- {{cite key="Tang2020" doi="10.1145/3377930.3389847" text="Tang et al., 2020"}}
- {{cite key="barto1983neuronlike" text="Barto et al., 1983"}}
- {{cite key="jablonka_2009_transgenerational" doi="10.1086/598822" text="Jablonka et al., 2009"}}
- {{cite key="jablonka_2017_the" doi="10.1098/rsfs.2016.0135" text="Jablonka et al., 2017"}}
- {{cite key="levin_technological_2022" doi="10.3389/fnsys.2022.768201" text="Levin et al."}}
- {{cite key="Vernon_EmbodiedCognition" doi="10.3389/fpsyg.2015.01660" text="Vernon et al., 2015"}}
- {{cite key="GORDON_The_road_towards_understanding" doi="10.1016/j.neubiorev.2021.09.034" text="Gordon et al., 2021"}}
- {{cite key="VariationalEcology_and_the_physics" doi="10.1016/j.plrev.2018.12.002" text="Ramstead et al., 2019"}}
- {{cite key="Friston2023Variational" doi="10.3390/e25070964" text="Friston et al., 2023"}}
- {{cite key="jaeger_bioattractors_2014" doi="10.1113/jphysiol.2014.272385" pmid="24882812" text="Jaeger et al."}}
- {{cite key="alon_introduction_2006" doi="10.1201/9781420011432" text="Alon et al."}}
- {{cite key="alon_network_2007" doi="10.1038/nrg2102" pmid="17510665" text="Alon et al."}}
- {{cite key="davidson_gene_2006" doi="10.1126/science.1113832" pmid="16469913" text="Davidson et al."}}
- {{cite key="levine_gene_2005" doi="10.1073/pnas.0408031102" text="Levine et al."}}
- {{cite key="kauffman_metabolic_1969" doi="10.1016/0022-5193(69)90015-0" text="Kauffman et al."}}
- {{cite key="Rumelhart1986a" text="Rumelhart et al., 1986"}}
- {{cite key="szathmary2015toward" text="Szathm{\'a}ry et al., 2015"}}
