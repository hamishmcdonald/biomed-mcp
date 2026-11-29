---
title: "The scaling of goals via homeostasis: an evolutionary simulation, experiment and analysis"
year: "2023"
doi: "10.1098/rsfs.2022.0072"
source_format: "latex"
source_path: "levin_archive\papers\2023PioLopezTheScalingOfGoalsViaHomeostasisAnEvolutionaryLatex"
quality: "ok"
quality_reasons: ""
---

# The scaling of goals via homeostasis: an evolutionary simulation, experiment and analysis

## Abstract

All cognitive agents are composite beings. Specifically, complex living agents consist of cells, which are themselves competent sub-agents navigating physiological and metabolic spaces. Behavior science, evolutionary developmental biology, and the field of machine intelligence all seek an answer to the scaling of biological cognition: what evolutionary dynamics enable individual cells to integrate their activities to result in the emergence of a novel, higher-level intelligence that has goals and competencies that belong to it and not to its parts? Here, we report the results of simulations based on the TAME framework, which proposes that evolution pivoted the collective intelligence of cells during morphogenesis of the body into traditional behavioral intelligence by scaling up the goal states at the center of homeostatic processes. We tested the hypothesis that a minimal evolutionary framework is sufficient for small, low-level setpoints of metabolic homeostasis in cells to scale up into collectives (tissues) which solve a problem in morphospace: the organization of a body-wide positional information axis (the classic French Flag problem). We found that these emergent morphogenetic agents exhibit a number of predicted features, including the use of stress propagation dynamics to achieve its target morphology as well as the ability to recover from perturbation (robustness) and long-term stability (even though neither of these was directly selected for). Moreover, we observed unexpected behavior of sudden remodeling long after the system stabilizes. We tested this prediction in a biological system – regenerating planaria – and observed a very similar phenomenon. We propose that this system is a first step toward a quantitative understanding of how evolution scales minimal goal-directed behavior (homeostatic loops) into higher-level problem-solving agents in morphogenetic and other spaces.

 ## Introduction

How does the complex anatomical structure of the body form reliably from the activity of individual cells? More than emergent morphogenesis, many organisms are able to reach the same specific target morphology despite surgical injury, changes of cell size or number, organ rearrangement, genetic defects, and many other insults {{cite key="pezzulo2016top" text="Pezzulo et al., 2016"}}. How does the collective decision-making of cell groups enable regeneration, regulative, development, metamorphosis, and cancer suppression? Answers to these questions are critical to many fields, including evolutionary developmental biology, cell biology, and complexity science {{cite key="kauffman1993origins" text="Kauffman et al., 1993"}} {{cite key="roli2020emergence" text="Roli et al., 2020"}}. Beyond their importance for basic science, massive implications for transformative biomedicine rest on the ability to control the collective behavior of cells toward specific anatomical shapes. How can we best control morphogenetic systems composed of several levels of organization from cell to tissue, to achieve desired outcomes in regenerative medicine and synthetic bioengineering {{cite key="pezzulo2015re" text="Pezzulo et al., 2015"}}?

All of these questions raise the problem of understanding how the competencies of cells relate to those of the emergent tissue-level swarm, and what evolutionary dynamics enable this to occur. No individual cell knows what a finger is or how many a salamander is supposed to have, and yet when amputated, the collective will actively build until the precisely right number, size, shape, and position of the fingers is restored {{cite key="birnbaum2008slicing" text="Birnbaum et al., 2008"}}. What is the origin of the dynamics that enable a cellular collective to work toward large-scale anatomical target states which are too complex and big for individual cells to represent?

Some frameworks, motivated by cybernetics and behavior science, seek a deep symmetry among homeostatic behavior across scales and material implementations {{cite key="fields2020scale" text="Fields et al., 2020"}} {{cite key="levin2021technological" doi="10.3389/fnsys.2022.768201" text="Levin et al., 2022"}}. It has been suggested {{cite key="e24060819" doi="10.3390/e24060819" text="Fields et al., 2022"}} that evolution pivoted some of the same strategies for navigating problem spaces across metabolic, anatomical, and behavioral domains. For example (reviewed in {{cite key="levin2021bioelectric" text="Levin et al., 2021"}} {{cite key="fields2020morphological" text="Fields et al., 2020"}}), the same mechanisms using ion channels, electrical synapses, and computations via bioelectrical networks underlie problem-solving in physiological space by bacterial communities {{cite key="prindle2015ion" text="Prindle et al., 2015"}} {{cite key="yang2020encoding" text="Yang et al., 2020"}}, navigation of morphospace by a wide range of embryonic and regenerative systems {{cite key="levin2018bioelectric" text="Levin et al., 2018"}} {{cite key="harris2021bioelectric" text="Harris et al., 2021"}} {{cite key="bates2015ion" text="Bates et al., 2015"}}, and classical behavior in the 3D world by organisms with neurons and brains {{cite key="friston2010action" text="Friston et al., 2010"}} {{cite key="pezzulo2015active" text="Pezzulo et al., 2015"}}.

Traditional behavior science focuses on the cognitive capacities of an "individual": memory, perception, learning, anticipation, decision-making, goal-directed behaviour and make two assumptions. First, the body is usually conceived as a fixed structure and thus follows the mainstream paradigm that the genome codes for specific bodyplans. Second, brain structure is thought of as stable - the individuality of its neuronal cells is gone for good. Our primary experience is that of a centralized, coherent Self. For organisms like caterpillar, which undergo metamorphosis, with drastic changes of body, brain, and behavior, studies usually focus on their separate phases of life. The transitional states are usually not studied {{cite key="levin2019computational" text="Levin et al., 2019"}}.

However, all intelligences are collective intelligences. We are all made of parts that are themselves biological agents. Regenerative biology and the development of new organisms like biobots {{cite key="kamm2018perspective" text="Kamm et al., 2018"}} reveal that studies of cognition in intact bodies present just a narrow slice of a much bigger picture: that of the multi-scale interface between body and mind. Indeed, cognition is tightly linked to the physical structure of the body, from the anatomical level to the molecular and bioelectric levels that store its information {{cite key="levin2019computational" text="Levin et al., 2019"}}. And structure and function are both highly plastic. Cognition continues to function despite important changes to the body/brain and the corresponding modification of its information at the cellular, molecular, or bioelectric level {{cite key="levin2020life" text="Levin et al., 2020"}}.

In the age of regenerative medicine, and of body and mind extension via brain-machine interfaces or neural implants, it seems essential to understand how mind and body co-evolve {{cite key="tarnita2013evolutionary" text="Tarnita et al., 2013"}}, in order to explore the origin of multicellularity and the scaling of basal cognition of individual cells into larger organisms. Understanding the or algorithms that allow cells to perform goal-directed decision-making and the transition to larger selves is still poorly understood {{cite key="mathews2018body" text="Mathews et al., 2018"}} {{cite key="levin2019computational" text="Levin et al., 2019"}}. In order to integrate and advance the fields of developmental/evolutionary biology, synthetic bioengineering, machine learning, and cognitive science, it is fundamental to begin to develop computational frameworks for asking how cognitive capacities arise in agents made of parts, and how these emergent subjects of cognition scale up during evolution.

In the scale-free cognition framework {{cite key="levin2019computational" text="Levin et al., 2019"}}, we rely on ideas from control and information theory to identify multi-scale information processing principles. Earlier studies showed that individuals can be outperformed by collectives {{cite key="woolley2010evidence" text="Woolley et al., 2010"}}, and that their overall performance is dependent on several characteristics including their organisational or network structures {{cite key="mason2012collaborative" text="Mason et al., 2012"}}, the information aggregation and communication system among their individuals, and the diversity between their members {{cite key="hong2004groups" text="Hong et al., 2004"}}. These studies focused mainly on human networks and the associated wisdom of the crowd. We focus here on morphogenetic systems.

Indeed, the mechanistic and algorithmic invariance between scales of organization has enabled numerous tools and approaches from neuroscience to be ported to developmental biology {{cite key="pezzulo2015re" text="Pezzulo et al., 2015"}} {{cite key="pezzulo2021bistability" text="Pezzulo et al., 2021"}} {{cite key="adams2014optogenetics" text="Adams et al., 2014"}} resulting in novel capabilities in regeneration, cancer reprogramming, and repair of birth defects. To move this field forward, and to better understand the role of evolution, it is essential to develop quantitative, generative models that reveal what dynamics are sufficient for the scaling of competencies and their generalization to new problem spaces. Thus, we sought to create a minimal in silico system in which we could observe whether, and how, evolutionary dynamics could make the shift from cell-level metabolic goals to the much larger, body-wide goal of patterning a positional information axis. Here, we present the details and analysis of a simple artificial embryogeny system in which we provide cell-level physiological homeostasis and observe the emergence of competence to reach a target morphology (solving the classic French Flag problem {{cite key="sharpe2019wolpert" text="Sharpe et al., 2019"}}) in an entirely new problem domain: anatomical morphospace. Our data show that evolutionary forces drive the emergence of several higher-level competencies, including error-minimization to reach an anatomical goal state and robustness to perturbation. This multi-scale homeostasis is driven by shared (non-local) stress dynamics and biologically-plausible cell-cell interactions. Our analysis reveals how minimal low-level metabolic requirements can scale up into morphogenetic competency.

## Foundation for the model

Our model is based on the following background assumptions.
The first is that individual cells already have the competency to stay alive via homeostatic pursuit of metabolic resources. This is a minimal requirement for all living forms (already present in microbes, long before multicellularity), but we assume its presence (i.e., we are not here modeling the origin of life or the initial formation of the very first reproductive unit).

Second, we model two scales: a developmental phase where cells are alive and interact with each other, and an evolutionary wrapper which changes the frequency of different behavioral policies of the cells based on the fitness of the collective (how well the resulting “embryo” matches a very simple criterion: having a single, 3-valued positional information axis).

Third, our use of the term “goal” is not meant in any kind of meta-cognitive, self-aware complex sense. Goals here are synonymous with the cybernetic approach {{cite key="rosenblueth1943behavior" text="Rosenblueth et al., 1943"}} {{cite key="blac060" doi="10.1093/biolinnean/blac060" text="Heylighen et al., 2022"}}, in which certain systems can expend effort to reduce error from a specified homeostatic setpoint. Our aim is to show how such goals can scale in size and arise spontaneously in new problem spaces under evolutionary selection, given very minimal and realistic assumptions about the properties of the components.

Finally, while we do not explicitly invoke bioelectric signaling mechanisms, our cell interaction model is quite compatible with that mode of communication (spelled out in detail in {{cite key="levin2019computational" text="Levin et al., 2019"}}). We do provide the cells with gap junctions (electrochemical synapses {{cite key="mathews2017gap" text="Mathews et al., 2017"}} {{cite key="miller2017electrical" text="Miller et al., 2017"}}), through which they can share state signals. We also include a mechanism for stress signals (initially, intracellular detectors of out-of-homeostasis states) to be propagated outward from stressed cells, as predicted by the TAME framework {{cite key="levin2021technological" doi="10.3389/fnsys.2022.768201" text="Levin et al., 2022"}}.

## Related work: in silico embryogeny

The or set of of built-in behavioral and signaling policies allowing cells to cooperate and compete to reliably construct complex body pattern is still poorly understood {{cite key="mathews2018body" text="Mathews et al., 2018"}} {{cite key="levin2019computational" text="Levin et al., 2019"}}. One relevant approach is amorphous computing, which refers to systems of many identical simple processors that have limited computational power and that interact locally. Typically, such systems have more a irregular structure in contrast to the regular structure of cell networks as they are used in our study {{cite key="abelson2000amorphous" text="Abelson et al., 2000"}}. Several authors have investigated pattern formation in developmental biology using the same task we use in this article, the French flag problem. Herman and Liu solved it through the simulation of linear iterative
arrays of cells {{cite key="herman1973daughter" text="Herman et al., 1973"}}. Several other models have been developed to resolve the same problem, including a reaction-diffusion model, use of computational primitives and genetic programming {{cite key="othmer1980scale" text="Othmer et al., 1980"}} {{cite key="signes2016computational" text="Signes Pont et al., 2016"}} {{cite key="miller2003evolving" text="Miller et al., 2003"}}. Miller evolved a development program that follows a predefined grammar that connects developmental encodings to genetic programming. He used a feed-forward Boolean circuit to implement a cell program {{cite key="miller2003evolving" text="Miller et al., 2003"}}. Chavoya and Duthen used a Genetic Algorithm to evolve Cellular Automata that produced different 2D and 3D shapes {{cite key="chavoya2006using" text="Chavoya et al., 2006"}} and evolved an Artificial Regulatory Network (ARN) for cell pattern generation, resolving the French flag problem {{cite key="chavoya2007use" text="Chavoya et al., 2007"}}. The combination of neural networks and cellular automata which grow under evolutionary control is described in the work of Elmenreich and Mordvintsev {{cite key="elmenreich2011evolving" text="Elmenreich et al., 2011"}} {{cite key="mordvintsev2020growing" text="Mordvintsev et al., 2020"}}. A key difference in our work is that the artificial neural network (ANN) inside each cell here models the behavior of a gene-regulatory network and can control gap junctions to deliver the morphogen and the ability to reduce stress (homeostasis) to the other cells.

Past studies have also been developed to investigate the multi-scale interface of body and mind, notably with in Artificial Life and Soft Evolutionary Robotics {{cite key="cheney2014evolved" text="Cheney et al., 2014"}} {{cite key="pfeifer2006body" text="Pfeifer et al., 2006"}} {{cite key="muller2017morphological" text="M{ 'u}ller et al., 2017"}} {{cite key="pfeifer2014cognition" text="Pfeifer et al., 2014"}} {{cite key="bongard2011morphological" text="Bongard et al., 2011"}}. These studies model and exploit the fact that brains, like other developing organs, are not hardwired but are able to ascertain the structure of the body and adjust their functional programs accordingly. Similarly to scale-free cognition, morphological computation is about connecting the body and cognition – showing how optimal control policies span different scales, mechanisms, and problem spaces. However, to our knowledge, no prior model has explicitly investigated how cell-level metabolic competencies scale up into tissue-level morphological ones.

## Methods

### An in silico evolutionary system for the study of transitions from single-cell homeostasis to anatomical homeostasis of emergent tissue-level axial patterning

#### The general scheme of the evolutionary simulation

*General system.**
We developed an evolutionary simulation system composed of cells that forms a tissue on a 2D grid. The system is an evolutionary, agent-based, spatialized model that uses two main time-scale loops. The outside loop is an evolutionary (phylogenetic) long time-scale where genomes are mutated and agents are selected. The inner loop is a short time-scale ontogenetic loop that constructs each agent from its genome, simulates the development, and then tests the phenotype for fitness. Each agent is one cell, which has a genome that encodes some very simple metabolic processes (interacts with the other cells).

We integrated a homeostatic loop that enables it to optimize for the levels of some particular chemical (we are not trying to model the origin of life itself – we start with cells that can keep themselves alive via basic homeostasis, e.g that need to keep a level of energy superior to 0). We allow cells to attach to each other using gap junctions, to send intracellular signals and spread metabolites. These signals, and their properties – such as speed of spread, ability to propagate gap junctions, gating properties of gap junctions based on signal and cell state, etc. - are all coded by genomes through evolution. Cells don't know the origin of a given signal once it’s inside the cell; it has been suggested that this “wiping property” enables a kind of shared memory that is essential for the scaling of small agents into larger intelligences {{cite key="levin2021technological" doi="10.3389/fnsys.2022.768201" text="Levin et al., 2022"}}. The cells have a minimal memory of the past and have access to their stress and energy levels, and their states, at time $t$ and $t-1$ (see Algorithm ).

The general approach is related to cellular neural networks {{cite key="chua1988cellular" text="Chua et al., 1988"}} and more particularly to the growing neural cellular automata {{cite key="mordvintsev2020growing" text="Mordvintsev et al., 2020"}} where each cell has access to the states of its neighbours and contains a neural network to drive actions (neural networks are simply a convenient formalism for encoding cell behavioral properties, equal in power to gene-regulatory networks {{cite key="vohradsky2001neural" text="Vohradsky et al., 2001"}}). In our case, the number of cells is fixed and does not grow with time and the tissue formed by those cells has borders (i.e., it is not a torus).
 *Cell description.**
Each cell integrates an artificial neural network (representing the gene-regulatory networks and pathways operating within cells {{cite key="vohradsky2001neural" text="Vohradsky et al., 2001"}} {{cite key="vohradsky2001neurala" text="Vohradsky et al., 2001"}}) that controls the opening and closure of gap junctions in 4 directions: up, down, left, right. Artificial neural networks are commonly used to model genetic regulatory networks {{cite key="chai2014review" text="Chai et al., 2014"}}; in that line of research, the artificial neural network inside each cell can be interpreted as a genetic regulatory network controlling the metabolic processes. Each cell has one type of molecules that can go through the gap junctions depending on their openings and that will trigger different kind of genomic expression leading to three different cell states: blue, white, or red (see Figure 1). These states depend on the level of particular molecules inside the cells (red if the level of molecules is between $0$ and $5$, grey between $5$ and $10$, blue if superior to $10$) and we imposed an energy cost on state change. Each cell also has a stress molecule and an antistress counterpart that can be sent to its neighbours (see Algorithm ).

The use of the stress system is completely evolved as the number of molecules to be transferred is chosen by the embedded neural network. The neural network, which is identical for each cell, has $11$ inputs: the internal levels of molecules, energy at time $t$, energy at time $t-1$, stress at time $t$, stress at time $t-1$, the internal state at time $t$ and $t-1$, the size of the collective the cell is part of (number of cells of the same state connected by opened gap junctions in the tissue), the error between the size of the collective the cell is part of and how much it should size in percentage - e.g. the size of one stripe - ($|100 - [/(/3*100)]|$), the perception of the cell neighborhood (geometrical frustration or how similar the cell is to its neighbors) and a bias set at $0.5$. The 4 outputs of the ANN are: the number of molecules to send to neighbours, the number of stress molecules to send to neighbours and to be applied to the cell itself, the amount of stress-reduction molecules to send to neighbors and to be applied to the cell itself, and the opening of gap junctions in the 4 directions. The level of stress of one cell is bounded between $0$ and $100$.
 *Learning task.** The learning task is the French flag problem {{cite key="wolpert1969positional" text="Wolpert et al., 1969"}} {{cite key="wolpert2017French" text="wolpert2017French"}} (see Figure B). It was originally developed by Wolpert {{cite key="wolpert1969positional" text="Wolpert et al., 1969"}}, to formalize discussions about how spatial gradients might specify patterns of cell fates in a tissue. In this simulation, the spatial gradient that determines the cell state is the amount of molecules inside the cells. The two thresholds are 5 and 10 (if the number of molecules is superior to 10, the cell is in the blue state, between 5 and 10, it is grey, below 5, it is red).
 *From local to anatomical homeostasis.** We tied the single-cell and the anatomical homeostatic loops. Each cell has only one goal - to survive - and that corresponds to being in the appropriate state in order to receive energy (with the other members of the collective). On the other hand, the collective/tissue has a morphogenetic goal, which is to reach the French flag.

[t!]

[1]
self, Input
 self.energy(t-1) = self.energy
 self.state(t-1) = self.state
 self.stress(t-1) = self.stress
 output = self.communication()
 self.reward = Reward(self.position)
 self.energy += self.reward - 0.8
 UpdateStress()

 self.death()

[t!]

[1]
self, OutputANNMol, OutputANNStress

 :

 :
 SendMoleculeNeighbour(i, OutputANNMol)
 neighbour.molecules += OutputANNMol*self.GJ[i]*neighbour.GJ[i]
 self.molecules -=OutputANNMol*self.GJ[i]*neighbour.GJ[i]
 neighbour.UpdateState()

 self.GJStress $>$ 0
 neighbour.stress+=OutputANNStress*((self.GJStress * neighbour.GJStress))
 neighbour.stress-=OutputANNCalm*((self.GJStress * neighbour.GJStress))

 self.GJStress $>$ 0
 self.stress+=OutputANNStress
 self.stress-OutputANNAnxiolytics

 self.UpdateState()

At each step, each cell receives a reward in the form of an amount of energy which is proportional to how closely its corresponding sub-collective (corresponding to one stripe and therefore bigger that the immediate neighborhood of one cell) is reaching the appropriate anatomical goal. Each cell therefore has a reward uncertainty, because the reward depends not only on on that cell's own behavior but also on the behaviour of the (sub)collective; in other words, the reward is affected by the decisions of distant cells. Therefore, the environment of the cells is of high uncertainty. In a sense, this scheme can be understood as a problem of multi-agent reinforcement learning under reward uncertainty.

Goal-directed systems have the ability to focus on relevant information and ignore distracting information. To do so, they rely on selective attention and/or interference suppression. Selective attention would rely on top-down biasing mechanisms as proposed by Desimone and Duncan {{cite key="desimone1995neural" text="Desimone et al., 1995"}}. In our case, the top-down biasing mechanism is represented by the reward in energy that ties the two homeostatic levels. We also imposed an energy cost for communication and state changes (respectively of $0.8$ and $0.25$ per step).
 *Stress system.** Stress can be defined as three related concepts — the external and internal stimuli that cause stress, the emergency physiological and behavioral responses activated in response to those stimuli, and the pathological consequences of over-stimulation of the emergency responses {{cite key="le2007historical" text="Le Moal et al., 2007"}} {{cite key="romero2004physiological" text="Romero et al., 2004"}}. In our case, we added one more feature: a communication system that enables the diffusion of a stress molecule through the tissue to allow other cells to feel stress that was not caused by their own internal state. When the ANN makes the decision to send stress, each cell will diffuse a molecule to its neighbours that will increase equally the stress level of the stressed cell itself and its neighbours. In the same manner, the ANN can also cause the cell to send a stress-reduction molecule (functionally equivalent to an anxiolytic intervention) to the neighbouring cells that will decrease the cell stress levels (see Figure E). Evolution can choose whether or not to use this communication system.
 *Evolutionary algorithm.**
We use ES-Hyperneat {{cite key="risi2011enhancing" text="Risi et al., 2011"}} to simulate the evolutionary cycle. The fitness function is the percentage of good states the tissue has:

 fitness = (/)*100

The whole system has been coded in Python programming language, using the agent-based modeling framework Mesa {{cite key="masad2015mesa" text="Masad et al., 2015"}} and the MultiNEAT package. It is freely available on https://github.com/LPioL/scalefreecognition.
 *Parameters.**
All experiments in this article used the same parameters and have been repeated over $20$ runs. For each evolution, we used $250$ generations, a population size of $350$ individuals, a division and variance thresholds of $0.03$. The energy cost for state change is $0.25$ and at each step, cells lose $0.8$ in energy. The minimum and maximum number of species are respectively $5$ and $15$. The number of generations without improvement (stagnation) allowed for a species is $10$. The depth for the neural net is $4$ hidden layers and $3$ for the quadtree.

The available CPPN activation functions for the French flag task domain were sigmoid, Gaussian, linear, sine, and step. The band-pruning threshold for all ES-HyperNEAT experiments was set to $0.3$. The bias value for the CPPN queries is $-1$.
The cells starts with an energy levels initialized at $70$. The energy cost of communication is set à $0.8$. We also applied an energy cost to the state change for all cells set at $-0.25$.

#### Information-theoretic analysis

Information theory {{cite key="mackay2003information" text="MacKay et al., 2003"}} is a very useful tool to understand the information dynamics in complex systems. We used two information-theoretic measures to analyze the information dynamics of the results: active information storage {{cite key="lizier2012local" text="Lizier et al., 2012"}} and transfer entropy {{cite key="schreiber2000measuring" text="Schreiber et al., 2000"}}.
 *Active information storage.** The amount of information in the past of one agent that is relevant to predict its future state is defined as the information storage. In this article, we focus on the active information storage (AIS) component, which is the stored information that is currently in use for computing the next state of the agent {{cite key="lizier2012local" text="Lizier et al., 2012"}}. Formally, the AIS of an agent $Q$ is defined as the local (or unaveraged) mutual information between its semi-infinite past $q_n^(k)$ as $k $ and its next state $q_n+1$ at time step $n + 1$:

 a_Q(n+1) = _k log_2 p(q_n^(k), q_n+1)p(q_n^(k)) p(q_n+1)

$a_Q(n, k)$ represents an approximation of history length $k$. The average
over time (or equivalently weighted by the distribution of $(q_n^(k), q_n+1))$: $A_Q(k) = a_Q(n,k) $. With AIS, an agent can store information regardless of whether it is causally connected with itself {{cite key="lizier2012local" text="Lizier et al., 2012"}}.

In this article, we compute the local active information storage over the states of the cells.
 *Transfer entropy.** Transfer entropy is the information provided by the agent source about the destination’s next state that was not contained in the past of the destination agent. In this article, we use the local transfer entropy introduced by Lizier {{cite key="lizier2012local" text="Lizier et al., 2012"}}. The local transfer entropy from a source
agent $Z$ to a destination agent $Q$ is the local mutual information between the previous state of the source $z_n$ and the next state of the destination agent $q_n+1$, conditioned on the semi-infinite past of the destination $q_n^(k)$ (as $k $):

t_Z Q(n+1) = _k log_2 p(q_n+1 | q_n^(k), z_n)p(q_n+1 | q_n^(k))

Transfer entropy $T_Q(n, k)$ is the (time or distribution) average: $T_Q(k) = t_Q(n,k) $ and $t_Q(n, k)$ represents an approximation of history length $k$. While mutual information measures correlation only, the transfer entropy measures a directed and dynamic flow of information in the network of agents.

For the analysis of our information dynamics, we computed different kind of transfer entropy: the transfer entropy from stress (by discretizing it by chunks of $10$) to the states of the neighbours (blue, white, red). We computed the local transfer entropy pairwise with all the neighbours of one cell and averaged it. In the same manner, we computed the transfer entropy from the energy state to the state of the cells and conversely the transfer entropy from the state the cells to the energy state.

We also defined the transfer entropy from one stripe to another as the sum of all transfer entropy of one cell of one stripe to all cells of the other stripes computed pairwise on the time series of the internal states. Formally, we define the averaged transfer entropy over a range of source-destination pairs in the spatial locations of different stripes $S_1$ and $S_2$:

t_S_1 S_2 = _Z_i S_1^ _Q_j S_2^ t_Z_i Q_i

The transfer entropy defined for specific subsets of tissue processes is
useful in considering distributed communications across agents with specific
roles.

### Method for the planaria experiment on repatterning

#### Colony maintenance

Dugesia japonica were maintained in Poland Spring water at 20°C, fed calf liver paste once a week and cleaned twice a week, as described in {{cite key="oviedo2008establishing" text="Oviedo et al., 2008"}}. Animals were starved for one week prior to usage in amputation and pharmacological treatment experiments and were not fed for the duration of all experiments.

#### Animal manipulation

Cutting of planaria was performed on a cooling plate using scalpel fragments. For generating headless animals, pre-tail fragments were cut by placing a cut at the pharynx opening and another cut narrowly above the tail tip. For tracking tail regeneration, animals were cut halfway between the head and tail. For tracking regeneration along the A/P axis, animals were either decapitated narrowly by cutting just below the auricles, cut halfway between the base of the head and the top of the pharynx, or cut directly at the top of the pharynx. To track regeneration of internal tissue a puncture wound was induced using square glass capillaries of a 0.7 mm2 inner diameter (VitroCom, Mountain Lakes, NJ) directly posterior to the pharynx opening. A fine paintbrush was used to remove the cut tissue from the middle of the animal.

#### Pharmacological Treatments

Headless worms were produced through transient pharmacological treatment of freshly cut pre-tail fragments in 18 $$M U0126 dissolved in DMSO (Sigma). No more than 40 fragments were treated per 10 cm petri dish. Fragments were incubated in U0126 for 3 days at 20°C before washing out the drug solution. At 14 days post amputation, the fragments were scored for regenerative phenotype.

#### Scoring of Repatterned Phenotypes

Headless animals were maintained in individual wells of 12-well plates and their phenotypes were scored weekly for the duration of the experiment. Any significant changes in morphology, such as head regeneration, fissioning, or ectopic tissue development were noted. Time of repatterning was determines once one eye was visible in the forming head structure. Worms were labelled as “Polarity Flip” when a headless worm fissioned and a head regenerated at the posterior wound site. Worms were labelled as “Dorsal/Ventral repatterning” when an outgrowth of tissue occurred in the D/V plane of the headless worm. Worms were labelled as “Lateral growth” when significant changes in morphology occurred with growth on the lateral area of the animal, resulting in stable morphology which did not produce a head.

## Computational results

We analyzed a number of experiments performed with this system, tracking key physiological parameters over time in each experiment (see Figures), including gap junctional communication, stress levels, and cell types as a function of position. We focused on the most biological evolved tissue: the one where stress is used as an instructive signal and increases and decreases in function of the homeostasis of the tissue.

### The tissue minimizes error for reaching the target morphology

We first tested the ability of the cellular collective to solve the French flag problem, that is to organize the two-dimensional tissue into a 1-dimensional axis of positional information with respect to cell type identity. Each cell received energy according to is location on the tissue, and its energy reward was proportional to how well the other cells of one stripe of the French flag were resolving the French flag pattern (in other words, evolution gives partial credit for imperfect primary axial patterning, selecting for embryos with optimal morphogenesis). The cell colors in all figures represent cell fate, as in the original definition of the problem in which an embryo must spontaneously pattern itself into 3 ordered regions of cell fate {{cite key="wolpert1969positional" text="Wolpert et al., 1969"}}. All cells started in the blue state (homogeneous tissue corresponding to an un-patterned nascent blastoderm) and had to dynamically cooperate with, and send the appropriate signals to their neighbours, to solve the problem. The fitness function was computed for $100$ steps, defining the time course of development in this virtual embryo.

We observed that the ANN inside each cell evolved, and that this system was able to solve the problem (see Figure ). A typical tissue behavior had the following features. First, the regions corresponding to future grey and red stripes began to be stressed and then it was mainly the red stripe that was stressed. All gap junctions were open, the upper and right gap junctions were fully open and the low and left gap junctions were half open. The gap junction states weighted the flow of molecules so that the stream from right to left and right to left were equal as was also the case for the streams in the vertical axis. The diffusion of molecules from left to right occurred because the cells of the blue stripes acted as a reservoir of molecules and the cells decided to send more or fewer molecules to their neighbours depending on the dynamics.

In the representative example we show here, the stress increased at $55$ steps and it then decreased as the French flag morphogenetic problem was resolved. At $90$ steps, the tissue reached $95.1 Thus, the tissue learned to minimize error between its current state and the target morphology during its lifetime in order to stay alive; by doing so, the tissue - starting from a homogeneous state - resolved the French flag problem. We conclude that this minimal system shows how cell behaviors (that can be tuned by evolution or learning) enable the collective to harness individual metabolic homeostatic loops (the pursuit of energy) toward a global patterning goal.

### The tissue is robust to perturbation

The cells had learned error-minimization in order to reach the anatomical goal, but did they follow a hardwired plan that could only enable a feed-forward emergent pattern, or had they in fact acquired an ability for homeostasis that would allow the tissue to reach the target morphology in case of perturbations beyond the ab initio morphogenesis?

To determine the degree of plasticity of this process, in this next set of simulations, we perturbed the tissue by artificially changing at $110$ steps the states of the last two columns of the red stripe to grey cells. The cells had never been evolved on more than $100$ steps. However, after the perturbation at $110$ steps, the tissue corrected the red stripe in $10$ steps and a few blue cells appeared in the grey stripe (see Figure ). The stress increased and decreased in parallel to the perturbation and its resolution, as it did to resolve of the French flag problem. This capacity is similar to that observed in biological systems, many of which are able to regain normal morphology despite a wide range of perturbations {{cite key="pezzulo2016top" text="Pezzulo et al., 2016"}}. The system tried to get rid of the blue cells left in the grey stripe. At $200$ steps, the tissue reached $95.1 Thus, we conclude that even though we did not specifically reward for anything other than one self-organizing property, in fact what the cells were able to do was repair to that setpoint from multiple starting configurations.

### The tissue maintains allostasis in adulthood

We discovered that the tissue can resolve the French flag problem and is robust to perturbation, but does the tissue reach long-term survival and maintenance of an adult phase ? To answer this question, we performed simulations running for $1000$ steps. We observed that the tissue maintained its morphology during the whole lifetime. In addition, at $1000$ steps, the morphology was even better than in the developmental phase, with the tissue reaching $96.3 Interestingly, the cells had never been evolved over a period of time greater than $100$ steps – there was no selection pressure for long-term stability or survival. However, they were able to maintain the tissue more than $10$ times longer than their initial developmental period (the only aspect on which they were evolved). We were also surprised to find they also learned allostasis (following the definition of McEwen and Wingfield {{cite key="mcewen2003concept" text="McEwen et al., 2003"}}: allostasis is the process of maintaining stability (homeostasis) through change in both environmental stimuli and physiological mechanisms). In this simulation, the tissue changed regularly as it tried to get rid of remaining, inappropriately-located blue cells; sometimes this remodeling process took the collective a sufficient distance from the French flag target morphology to activate homeostatic mechanisms which then drove it back to normal, allowing long-term maintenance and survival of the tissue.

Thus, we conclude that long-term stable survival does not need to be specifically selected for, as intrinsic dynamics and emergent anatomical regenerative capacity are enough to maintain order through an adult phase. Homeostasis is an active process which is mirrored in this case by the level of stress that increases and decreases with the distance between the tissue and the target morphology.

### Stress: different use-cases

The morphogenetic process exhibits interesting stress dynamics, consistent with the proposals {{cite key="levin2021technological" doi="10.3389/fnsys.2022.768201" text="Levin et al., 2022"}} that homeostatic loops are driven by stress as a reflection of delta from setpoint, and that complex setpoints such as tissue-level morphogenetic patterns could arise from cells sharing stress information to optimize plasticity and coordinate in more complex problem spaces. Thus, we next studied the functional role of stress in the emergent morphogenesis we observed.

#### Evolution exploits stress as an instructive signal to reach the target morphology

We first sought to determine whether stress was instructive or merely a byproduct of the various dynamics. To answer this question, we simulated a loss-of-function of the stress system in the tissue (e.g., as the action of an anxiolytic drug), which forcibly reduced the level of stress to $0$ during the whole lifetime of the embryo (see Figure).

The dynamics of the gap junctions were similar in this anxiolytic experiment as they were when stress was used (see Figure ). However, we observed that at $90$ steps, the tissue reached only $82.8 These experiments reveal that anatomical homeostasis is not reached nor maintained during the lifetime of the cells without stress. In contrast, when the stress is available to the cells, at $90$ steps, the tissue reaches $95,1 Thus, we conclude that the ability to use the stress mechanism is functionally exploited by cells to implement morphogenesis and survival of development.

#### Stress is instructive but only at particular levels

Having seen the importance of stress mechanisms among cells, we next wanted to know if the stress system featured a window of optimality: is too much stress bad for this process, as it is for real biological systems? Thus, we artificially induced a very high stress (compared to what is needed and used during the French flag resolution) at the locations of the grey stripe at $110$ steps of the simulation (see Figure ). With this excess stress, we simulated an environmental stressor that is not adaptively informative about the current situation of the tissue as it had already reached a version of the French flag compatible with survival (e.g. the cells receive enough energy). Stress decreased immediately without to change the states of the cells. At steps 140, a line of blue cells appeared in the grey stripe. It seems that stress was only instructive at specific concentrations inside the cells, and then, blue cells appeared in the grey stripe. Stress transformed the cells close to the borders of the stripes into reservoirs of molecules, and by accumulating molecules, they became blue. It seems the cells evolved by making stress instructive only at specific levels as it had no effect during those last $30$ steps and it kept decreasing.

We conclude that evolution used stress as a communication system using a particular encoding, here the level of stress is instructive and have effects on the cell behavior only at specific concentrations.

#### Evolution exploits the stress system but anxiolytics do not always impact anatomical homeostasis

Evolution finds more than one way to solve a problem. Here, we analyzed the counterexamples – the individuals that can solve the problem without the use of stress. We found that in $10$ evolutions that achieved a fitness score superior to $90 Why does biological evolution use stress - does the use of the stress system in our simulation increases the adaptive responses of the organisms in more complex scenarios ? In order to answer this question, we tested the 10 virtual evolved tissue achieving a fitness score superior to $90 In summary, we found that the stress system is not always needed to resolve the French flag problem during development. Anatomical homeostasis without stress is possible on the French flag problem but exploiting spatial propagation of stress information seems to increase adaptive fitness by improving performance in scenarios where the normal process of morphogenesis can be impacted by external perturbations. As has been suggested {{cite key="levin2021technological" doi="10.3389/fnsys.2022.768201" text="Levin et al., 2022"}}, stress is an ideal parameter for evolution to exploit as a representation of the error in homeostatic contexts, and the drive to reduce stress could then implement “grow and remodel until complete” in regenerative settings {{cite key="levin2021technological" doi="10.3389/fnsys.2022.768201" text="Levin et al., 2022"}}.

### Information-theoretic analysis of the dynamics of the anatomical homeostasis

To truly understand how cellular collective behavior solves morphogenetic problems, and to derive efficient interventions for biomedical contexts, it is essential to understand what the cells are saying to each other: what information is available to groups of cells, and how its propagation through the tissue enable the cohesion of multiple competent agents into an emergent individual at a higher level of organization that achieves a morphogenetic goal. Thus, we next applied information-theoretic measures to analyze the dynamics of the tissue during anatomical homeostasis. We computed the local active information and local transfer entropy for the original simulation without any perturbation (see Figure ). We also computed the transfer entropy from one stripe to another to understand if one sub-collective could drive the information dynamics and ultimately the anatomical homeostasis (see Figure ).

The transfer entropy from stress of one agent to its neighbour started to increase in the tissue at timestep $55$. Then we wave an important increase at timestep $59$ in the locations of the grey and red stripes. This correlates with the increase of stress in the same spatial locations. The overall transfer entropy was almost $300$ bits at this timestep (see Figure C). Then, the transfer entropy decreased and reached a steady-state around $0$. The black squares represent negative local transfer entropy, meaning that the cells receive information from the stress that is misleading for predicting their next state. We also compared the transfer entropy from stress of one cell to its own state and found it to be much less important than the transfer entropy from the stress of one cell to the states of its neighbours (see Figure C). This suggests the key signaling mode for the stress is paracrine, not autocrine.

The dynamics of the local active information storage on the cell states of the cells followed a different dynamics. When transfer entropy was increasing, we could observe several spatially located negative local active information storage among the spatial locations of the grey and red stripes (see Figure A). At $55$, $59$ and $60$ timesteps, the AIS was mainly negative, after which it would increase gradually for the grey until it reached the steady-state (see Figure A and B). For the red stripe, AIS was also globally decreasing and then we observed an important increase around $70$ steps, the cells could predict better their future state from the past memory. Concurrently, the stress is decreasing. The local AIS of the blue stripe was $0$ all along the dynamics as the cell never changed their states. Thus, stress is increasing concurrently with a decrease in local active information storage in the tissue as seen in Figure B) or in other words when the memory in the past is not effective to predict the future. This is compatible with the definition of stressors as unpredictable and/or uncontrollable stimuli {{cite key="levine1991id" text="Levine et al., 1991"}}.

We also computed the average local transfer entropy from one stripe to another, from the cells corresponding to the spatial locations of the red stripe to the grey and conversely (see Figure D). This averaged transfer entropy was $0$ at each time step for the blue to red and grey stripes and oppositely. With a time window of $k=4$, before $60$ steps, the tissue change seemed driven by the red stripe as we have a peak of $250$ bits of transfer entropy from the red stripe to the grey. Just after $60$ steps, it became the opposite, transfer entropy was much higher from the grey stripe to the red with a peak around $450$ bits of information suggesting that it was now the grey stripe that was driving the change in the states. The 'organizer' region seemed to change over time: embryonic regions take turns driving the large-scale process.

Finally, we computed the average of the local transfer entropy from energy to the state of one cell for the whole tissue and conversely from the cell state to energy (see Figure A). The first peak we observed around $55$ steps corresponded to the transfer entropy from energy to states. The information flow came from the anatomical homeostatic loop then the two transfer entropies overlapped after $60$ steps, and at the same moment the averaged energy of all stripes was increasing or stopped decreasing (see Figure B). In our scheme, the information was first driven by the anatomical loop, and the energy that was needed for single-cell survival was controlled by this loop.

We conclude that stress was very informative in the state changes of direct neighbours of one cell. Stress was increasing concurrently with a decrease in local active information storage in the tissue as seen in Figure B) similarly to biological system where stressors are defined as an unpredictable stimuli. In our scheme, evolution used the stress system as a communication system that was activated when the memory in the past was not effective for predicting the future. There was a wave of information flow from red to grey stripes, and it seems that the larger anatomical homeostasis loop came first in terms of information flow from energy to differentiation state. Taken together, these analyses reveal the dynamics of the information flow in the tissue, we observed an emergent behavior when the "organizer" region change over time, stress is used as a communication system with the neighbours, and the higher level of homeostasis (anatomical homeostasis) came first in the dynamics suggesting that top-down information is key to manipulate the dynamics of the tissue.

## Experimental results on repatterning of planaria

The sudden remodeling of cell fates after a long period of apparently quiescent, stable pattern in our model (see Figure ) predicts that something similar may occur in biological systems. Might some phenotypes that seem complete in fact need to be followed out for much longer to observe the true dynamic? We indeed found this to be the case {{cite key="bischof2021formation" text="Bischof et al., 2021"}}, with planarian flatworms {{cite key="cebria2018rebuilding" text="Cebri{ `a} et al., 2018"}} regenerating after exposure to U0126, a blocker of ERK/MAP Kinase signaling which plays an important role in many model systems of regeneration {{cite key="owlarn2017generic" text="Owlarn et al., 2017"}} {{cite key="tasaki2011erk" text="Tasaki et al., 2011"}} {{cite key="umesono2013molecular" text="Umesono et al., 2013"}} {{cite key="yun2014sustained" text="Yun et al., 2014"}}. Several studies have shown that ERK inhibition immediately following amputation leads to the formation of headless animals {{cite key="owlarn2017generic" text="Owlarn et al., 2017"}} {{cite key="tasaki2011erk" text="Tasaki et al., 2011"}} {{cite key="umesono2013molecular" text="Umesono et al., 2013"}}. The headless animals that regenerate after ERK inhibition had previously been assumed to have reached a terminal, stable morphology {{cite key="owlarn2017generic" text="Owlarn et al., 2017"}}. However, monitoring the headless animals for 18 weeks, we observed a remarkable phenotype in which some of the headless animals suddenly began to repattern, with some regaining a wild-type single-headed morphology.

To quantify this phenomenon, we defined repatterning as any morphology change occurring after 4 weeks post-cutting. In headless animals observed from when they were cut until their death (n=181), 22 Anatomically, the observed repatterning fell into 4 different categories. The most common repatterning type was single-headed repatterning where a normal wild-type morphology was regained (61 When headless animals repatterned to form a new head, the pigmentation of the round anterior end began to lighten and the tissue flattened out, forming a structure resembling a blastema (Figure E). Once the blastema formed, first one eyespot appeared (Figure E-ii) and then the second one formed with a few days delay (Figure E-iii), along with the head reshaping to regain the typical morphology (Figure E-iv and v). Animals were stained using synapsin antibodies to visualize the regrowth of the underlying brain tissue at intervals during the repatterning process. This showed that early brain repatterning occurred via the formation of a cluster of neural tissue at the anterior rounding of the ventral nerve cord (Figure F-i). Brain structures formed progressively from there, first in an apparently unorganized manner (Figure F-ii), before expanding and reforming into a well-organized brain resembling that of a normal animal (Figure F iii-v). While the repatterning process resembles normal head regeneration in its progression, the timeframe was distinctly slower than normal head regeneration {{cite key="cebria2002dissecting" text="Cebri{ `a} et al., 2002"}}, taking up to 25 days from the first observation of changes at the anterior to a fully formed head.

## Discussion

One of the key open questions in evolutionary developmental biology, as well as basal cognition {{cite key="e24060819" doi="10.3390/e24060819" text="Fields et al., 2022"}} {{cite key="levin2019computational" text="Levin et al., 2019"}}, is how single-cell capacities (competency in physiological and metabolic spaces) scale up to enable systems to solve problems in morphogenetic space (anatomical homeostasis), such as axial polarity and body-wide positional information axes. Because intelligence can be defined as competency in navigating arbitrary problem spaces, and all agents are fundamentally composites of other parts, it is important to understand how evolutionary forces and generic dynamics {{cite key="goodwin1982development" text="Goodwin et al., 1982"}} {{cite key="goodwin2000life" text="Goodwin et al., 2000"}} {{cite key="newman2019inherency" text="Newman et al., 2019"}} work together to scale up collectives and pivot their simple homeostatic properties into more complex capabilities. Here, we presented an evolutionary simulation of the scaling of goals from cell-level metabolism to embryo-wide axial positional information. This system is a model of multi-scale homeostasis that illustrates how cells can join into collectives that solve problems in new spaces. We found that evolution was able to use the shared stress system to coordinate across space and time, and developed error-minimization and homeostatic capacities (robustness to perturbation). The resulting tissue was found to be robust to external perturbation, using stress was both instructive for initial morphogenesis and necessary for long-term survival.

While maintaining allostasis, the tissue also tried to get rid of the blue cells after development, taking the collective temporarily away from the French flag target morphology, to then allow homeostatic mechanisms to drive it back to normal (resulting in long-term maintenance and survival of the tissue, it corresponds in the TAME framework to delayed gratification - the ability to not get trapped in a local minima). This ability to move away from the goal in order to reach a better solution later (following not only minimum-distance paths) is an important capability of some cognitive systems. Degrees of this kind of “delayed gratification” in cybernetic systems enable more sophisticated behavior, along the continuum from simple “roll downhill” mechanisms to complex problem-solving systems {{cite key="levin2021technological" doi="10.3389/fnsys.2022.768201" text="Levin et al., 2022"}}. Interestingly, neither of these things were directly selected for during the evolutionary cycle, revealing how some capabilities of multi-scale homeostatic systems can emerge as a kind of “free lunch”, without direct selection pressure {{cite key="davies2022synthetic" text="Davies et al., 2022"}} {{cite key="kauffman1993origins" text="Kauffman et al., 1993"}}.

Our analysis reveals the emergent functional connections between the single-cell and the anatomical homeostatic loops. Each cell has one goal, to survive and it corresponds to be in the appropriate state in order to receive energy (with the other members of the collective), e.g. navigating in a 1-dimensional metabolic continuous space but by discretizing it: the new emergent problem space solutions has three instances (blue, red, white) corresponding to different cell fates along a positional information axis. On the other hand, the collective/tissue has a morphogenetic goal, the French flag and it is simultaneously navigating a problem space of $3^n$ instances (n: number of cells).

The observation that planarians are capable of recovering a wild-type bodyplan by spontaneously triggering a regeneration-like process, after maintaining a stable abnormal morphology for long periods of time, poses interesting questions about how abnormal morphologies are first maintained and how they are eventually detected to trigger correction. In other organisms there is some evidence that remodeling of tissues to fit new morphologies can be part of regeneration, such as the remodeling of transplanted tail tissue into a limb in amphibia {{cite key="farinella1956transformation" text="Farinella-Ferruzza et al., 1956"}}. The repatterning reported here is distinct from previous studies where it was shown that general injury signals can induce regeneration in headless animals {{cite key="owlarn2017generic" text="Owlarn et al., 2017"}}, as here there is no triggering injury of any kind. The newly demonstrated ability to mount a regenerative response without any injury to trigger it is consistent with the idea that a missing tissue response (MTR) may not be necessary for regeneration to occur {{cite key="tewari2018cellular" text="Tewari et al., 2018"}} and that subtle internal dynamics may be sufficient to initiate change long after the process appears to have reached a stable point. Our finding that the spontaneous repatterning is slower than normal regeneration is also consistent with other examples of regeneration in the absence of the MTR {{cite key="tewari2018cellular" text="Tewari et al., 2018"}}. The timepoint at which repatterning starts appears to be stochastic within the population. The observation of sudden initiation of repatterning in a seemingly quiescent tissue raises a key question: what process in the tissue serves as a “clock” that enables remodeling at a particular time frame? It must be distinct from the on-going and obvious morphogenetic processes because remodeling initiates suddenly, on a background of constant cell identity distributions.

Recently, Chou et al found a dynamic in bacterial biofilms similar to the clock and wavefront model describing somitogenesis {{cite key="chou2022segmentation" text="Chou et al., 2022"}}. Interestingly, they observed that nitrogen stress response in the biofilm can form a complex pattern of concentric rings – revealing that already at the time of social microbes, spatial distribution of stress responses occurred. Their results show that the development of bacterial biofilm collectives is driven by an oscillatory process that can locally amplify nitrogen stress responses, such that spores may develop in different areas of the biofilm even under a more abundant nutrient environment (not only in the starved interior of the biofilm). Interestingly, in our model, we observe a similar behavior with a subtle oscillatory stress response of the cells in different areas of the tissue (see Figures B and Figure A) allowing the formation of the French flag configuration. We found that the pattern generated by the stress response in our simulated tissue defines spatial regions where cells differentiate into the different stripes, a similar mechanism we can find in the biofilm when various strains of bacteria differentiate into spores. This behavior is similar to somitogenesis where a homogenous tissue becomes segmented (transcriptionally and anatomically). In our simulation and in the biofilm, stress seems to play a key role and convey an information leading to differentiation of the cells and bacteria similarly to the clock and wavefront model. Thus, similar (conserved) dynamics could be relevant across bacterial, metazoan, and in silico minimal models of the scaling of spatial patterning from single-cell metabolic and stress dynamics.

The communication system is fundamental for collective intelligence. In our scheme, communication is mediated via the gap junctions, a well-known system for coordinating physiological and morphogenetic activity which has also been proposed to be an essential complement to enhancing collectivity {{cite key="palacios2009heterotypic" text="Palacios-Prado et al., 2009"}} {{cite key="mathews2017gap" text="Mathews et al., 2017"}} {{cite key="levin2019computational" text="Levin et al., 2019"}}. In our simulation, three types of molecules can be exchanged: the morphogen, the stress molecule and its counterpart, the "anxiolytics". In our simulation, stress plays a key role. Stress is an ambiguous and transdisciplinary concept we can find from material science to physiology and ecology {{cite key="parker1999stress" text="Parker et al., 1999"}} {{cite key="romero2004physiological" text="Romero et al., 2004"}} {{cite key="zimmerman2004calculation" text="Zimmerman et al., 2004"}}, encompassing different meanings: certain stimuli can be stressors; the emergency responses to the stressor is defined as the stress response; and the chronic stress is the over-stimulation of the emergency responses {{cite key="romero2004physiological" text="Romero et al., 2004"}}. In addition, the definition of these 3 concepts are mutually-dependent. A stimulus that initiates a stress response is a stressor, but the physiological or behavioral response is considered a stress response if it is initiated in response to a stressor. One solution has been to define stressors as stimuli that disrupt or threaten to disrupt homeostasis {{cite key="chrousos1992concepts" text="Chrousos et al., 1992"}}, but the concept of homeostasis has its own limitations {{cite key="schulkin2003rethinking" text="Schulkin et al., 2003"}}. A more general definition is that stressors are unpredictable and/or uncontrollable stimuli {{cite key="levine1991id" text="Levine et al., 1991"}}. Interestingly, this last definition fits with the use of the stress system in our simulation. Stress was increasing concurrently with a decrease in local active information storage in the tissue as seen in Figure B. In our scheme, evolution used the communication system as a stress system that was activated when the memory in the past was not effective for predicting the future. This relates to the active inference framework and the free-energy principle, both of which that have recently been developed to integrate homeostasis and allostasis {{cite key="corcoran2020allostatic" text="Corcoran et al., 2020"}}, as applied to morphogenetic systems {{cite key="pio2022active" text="Pio-Lopez et al., 2022"}} {{cite key="kuchling2019morphogenesis" text="Kuchling et al., 2019"}}.

Network structure is key to collective intelligence {{cite key="chmait2016factors" text="Chmait et al., 2016"}} {{cite key="schreiber2000measuring" text="Schreiber et al., 2000"}} {{cite key="liu2013physarum" text="Liu et al., 2013"}}. It has been shown that flat, fully-connected, network structures provide the most efficiency for collective to resolve a task since that type of structure maximizes the aggregation of information received from the members of the collective {{cite key="chmait2016factors" text="Chmait et al., 2016"}}. However, this kind of network is very costly as it necessitates $n(n-1)$ connections and is probably not biologically realistic. Indeed, in most cell networks, cells are only connected to their near neighbours. The stress system can be seen as another communication system and could play a role in changing the network structure to a flat (fully-connected) structure, at least for some part of the network and thus facilitating information aggregation (see {{cite key="mcmillen2021beyond" text="McMillen et al., 2021"}} for a review of non-local cell communication modalities).

One purpose of these kinds of simulations is to develop protocols that could enable robotics and machine learning approaches to benefit from the kind of robustness and problem-solving ability that is observed in biology. In AI, the fact that all intelligences are collective intelligences has not been emphasized {{cite key="levin2021technological" doi="10.3389/fnsys.2022.768201" text="Levin et al., 2022"}}, but there are recent attempts for swarm robotics and deep learning to develop new methods based on collective intelligence {{cite key="mordvintsev2020growing" text="Mordvintsev et al., 2020"}} {{cite key="ha2021collective" text="Ha et al., 2021"}}. Deep learning has started to integrate the approach with adversarial networks with two networks working together {{cite key="goodfellow2020generative" text="Goodfellow et al., 2020"}}. Artificial collective intelligence is usually studied from the point of view of swarm intelligence or human society {{cite key="kennedy2006swarm" text="Kennedy et al., 2006"}} {{cite key="mulgan2018artificial" text="Mulgan et al., 2018"}} {{cite key="rubenstein2014programmable" text="Rubenstein et al., 2014"}} but morphogenetic systems present several characteristics lacking in swarms: a (growing) grid network architecture, the informational wiping property (cells don't know the origin of a given signal), or a different communication system closer to the information processing of a cellular automata that can only communicate with its direct neighbours. This work is one step toward integrating the scaling of cognition findings into artificial intelligence by demonstrating dynamics that can lead to desired emergent properties across scales.

Lastly, it is interesting to consider the relevance of this system for basal cognition {{cite key="lyon2006biogenic" text="Lyon et al., 2006"}} {{cite key="lyon2021reframing" text="Lyon et al., 2021"}}. It has been argued that body patterning and behavioral control seems to share a common origin, not only via the mechanisms of ion channels and neurotransmitters, but also via the evolutionary pivot of solving problems from physiological to morphogenetic and ultimately 3D behavioral spaces {{cite key="fields2020morphological" text="Fields et al., 2020"}} {{cite key="e24060819" doi="10.3390/e24060819" text="Fields et al., 2022"}}. Indeed, several somatic tissues exhibit evidence of learning and basal cognition, including cardiac {{cite key="zoghi2004cardiac" text="Zoghi et al., 2004"}}, bone {{cite key="turner2002bone" text="Turner et al., 2002"}} and pancreatic tissues {{cite key="goel2013learning" text="Goel et al., 2013"}}, in addition to the large literature on learning and decision-making in microbes and other unicellular organisms {{cite key="siccardi2016boolean" text="Siccardi et al., 2016"}} {{cite key="watson2010associative" text="Watson et al., 2010"}} {{cite key="stockwell2015yeast" text="Stockwell et al., 2015"}} {{cite key="prentice2016directional" text="Prentice-Mott et al., 2016"}} {{cite key="barvitenko2018integration" text="Barvitenko et al., 2018"}} {{cite key="gabalda2018recurrence" text="gabalda2018recurrence, 2018"}}. These capacities are very old {{cite key="lindsay1876mind" text="Lindsay et al., 1876"}} {{cite key="bose1906plant" text="Bose et al., 1906"}} and the molecular apparatus of higher cognition (ion channels, neurotransmitters and synaptic mechanisms) was already present in our unicellular ancestors {{cite key="baluvska2016having" text="baluvska2016having, 2016"}}. Brains and neurons have been speed-optimized by evolution from other cell types {{cite key="torday2016evolution" text="Torday et al., 2016"}}. Somatic cells did not lose their cognitive repertoire and computational capabilities during their transitions to multicellularity and in becoming part of metazoan swarms (bodies): they scaled them to pursue larger anatomical goals {{cite key="pezzulo2015re" text="Pezzulo et al., 2015"}}. The symmetry between development/regeneration and traditional cognition is not simply an emergent result of hardwired processes, but the emergent result of a very plastic, context-dependent system that achieves invariant patterning outcomes under uncertainty. Biological systems have remarkable capacities to achieve the same morphogenetic outcomes despite a range of perturbations, such as different starting conditions, different numbers and sizes of cells, and various interventions (reviewed in {{cite key="pezzulo2016top" text="Pezzulo et al., 2016"}} {{cite key="levin2022collective" text="Levin et al., 2022"}}). We simulated the transitions from single-cell homeostasis to anatomical homeostasis using stress in this work, we tested the hypothesis that a minimal evolutionary framework is sufficient for small, low-level setpoints of metabolic homeostasis in cells to scale up into collectives (tissues) which solve a problem in morphospace (see Figure ). These transitions take place in a continuum from body patterning to cognition, we propose that evolution pivoted the collective intelligence of cells during morphogenesis of the body into traditional behavioral intelligence by scaling up the goal states at the center of homeostatic processes. This work is a first step towards a quantitative understanding of the scaling of cognition.

## Acknowledgements

We thank Hananel Hazan, Benjamin Levin, and Santosh Manicka for helpful discussions, and Julia Poirier for assistance with the manuscript. LPL thanks Antoine and Isabelle Lopez and Flagey 10 for the general support. We gratefully acknowledge the support of Grant 62212 from the John Templeton Foundation. The opinions expressed in this publication are those of the author(s) and do not necessarily reflect the views of the John Templeton Foundation.

## Bibliography

- {{cite key="pezzulo2016top" text="Pezzulo et al., 2016"}}
- {{cite key="kauffman1993origins" text="Kauffman et al., 1993"}}
- {{cite key="roli2020emergence" text="Roli et al., 2020"}}
- {{cite key="pezzulo2015re" text="Pezzulo et al., 2015"}}
- {{cite key="birnbaum2008slicing" text="Birnbaum et al., 2008"}}
- {{cite key="fields2020scale" text="Fields et al., 2020"}}
- {{cite key="levin2021technological" doi="10.3389/fnsys.2022.768201" text="Levin et al., 2022"}}
- {{cite key="e24060819" doi="10.3390/e24060819" text="Fields et al., 2022"}}
- {{cite key="levin2021bioelectric" text="Levin et al., 2021"}}
- {{cite key="fields2020morphological" text="Fields et al., 2020"}}
- {{cite key="prindle2015ion" text="Prindle et al., 2015"}}
- {{cite key="yang2020encoding" text="Yang et al., 2020"}}
- {{cite key="levin2018bioelectric" text="Levin et al., 2018"}}
- {{cite key="harris2021bioelectric" text="Harris et al., 2021"}}
- {{cite key="bates2015ion" text="Bates et al., 2015"}}
- {{cite key="friston2010action" text="Friston et al., 2010"}}
- {{cite key="pezzulo2015active" text="Pezzulo et al., 2015"}}
- {{cite key="levin2019computational" text="Levin et al., 2019"}}
- {{cite key="kamm2018perspective" text="Kamm et al., 2018"}}
- {{cite key="levin2020life" text="Levin et al., 2020"}}
- {{cite key="tarnita2013evolutionary" text="Tarnita et al., 2013"}}
- {{cite key="mathews2018body" text="Mathews et al., 2018"}}
- {{cite key="woolley2010evidence" text="Woolley et al., 2010"}}
- {{cite key="mason2012collaborative" text="Mason et al., 2012"}}
- {{cite key="hong2004groups" text="Hong et al., 2004"}}
- {{cite key="pezzulo2021bistability" text="Pezzulo et al., 2021"}}
- {{cite key="adams2014optogenetics" text="Adams et al., 2014"}}
- {{cite key="sharpe2019wolpert" text="Sharpe et al., 2019"}}
- {{cite key="rosenblueth1943behavior" text="Rosenblueth et al., 1943"}}
- {{cite key="blac060" doi="10.1093/biolinnean/blac060" text="Heylighen et al., 2022"}}
- {{cite key="mathews2017gap" text="Mathews et al., 2017"}}
- {{cite key="miller2017electrical" text="Miller et al., 2017"}}
- {{cite key="abelson2000amorphous" text="Abelson et al., 2000"}}
- {{cite key="herman1973daughter" text="Herman et al., 1973"}}
- {{cite key="othmer1980scale" text="Othmer et al., 1980"}}
- {{cite key="signes2016computational" text="Signes Pont et al., 2016"}}
- {{cite key="miller2003evolving" text="Miller et al., 2003"}}
- {{cite key="chavoya2006using" text="Chavoya et al., 2006"}}
- {{cite key="chavoya2007use" text="Chavoya et al., 2007"}}
- {{cite key="elmenreich2011evolving" text="Elmenreich et al., 2011"}}
- {{cite key="mordvintsev2020growing" text="Mordvintsev et al., 2020"}}
- {{cite key="cheney2014evolved" text="Cheney et al., 2014"}}
- {{cite key="pfeifer2006body" text="Pfeifer et al., 2006"}}
- {{cite key="pfeifer2014cognition" text="Pfeifer et al., 2014"}}
- {{cite key="bongard2011morphological" text="Bongard et al., 2011"}}
- {{cite key="chua1988cellular" text="Chua et al., 1988"}}
- {{cite key="vohradsky2001neural" text="Vohradsky et al., 2001"}}
- {{cite key="vohradsky2001neurala" text="Vohradsky et al., 2001"}}
- {{cite key="chai2014review" text="Chai et al., 2014"}}
- {{cite key="wolpert1969positional" text="Wolpert et al., 1969"}}
- {{cite key="wolpert2017French" text="wolpert2017French"}}
- {{cite key="desimone1995neural" text="Desimone et al., 1995"}}
- {{cite key="le2007historical" text="Le Moal et al., 2007"}}
- {{cite key="romero2004physiological" text="Romero et al., 2004"}}
- {{cite key="risi2011enhancing" text="Risi et al., 2011"}}
- {{cite key="masad2015mesa" text="Masad et al., 2015"}}
- {{cite key="mackay2003information" text="MacKay et al., 2003"}}
- {{cite key="lizier2012local" text="Lizier et al., 2012"}}
- {{cite key="schreiber2000measuring" text="Schreiber et al., 2000"}}
- {{cite key="oviedo2008establishing" text="Oviedo et al., 2008"}}
- {{cite key="mcewen2003concept" text="McEwen et al., 2003"}}
- {{cite key="levine1991id" text="Levine et al., 1991"}}
- {{cite key="bischof2021formation" text="Bischof et al., 2021"}}
- {{cite key="owlarn2017generic" text="Owlarn et al., 2017"}}
- {{cite key="tasaki2011erk" text="Tasaki et al., 2011"}}
- {{cite key="umesono2013molecular" text="Umesono et al., 2013"}}
- {{cite key="yun2014sustained" text="Yun et al., 2014"}}
- {{cite key="goodwin1982development" text="Goodwin et al., 1982"}}
- {{cite key="goodwin2000life" text="Goodwin et al., 2000"}}
- {{cite key="newman2019inherency" text="Newman et al., 2019"}}
- {{cite key="davies2022synthetic" text="Davies et al., 2022"}}
- {{cite key="farinella1956transformation" text="Farinella-Ferruzza et al., 1956"}}
- {{cite key="tewari2018cellular" text="Tewari et al., 2018"}}
- {{cite key="chou2022segmentation" text="Chou et al., 2022"}}
- {{cite key="palacios2009heterotypic" text="Palacios-Prado et al., 2009"}}
- {{cite key="parker1999stress" text="Parker et al., 1999"}}
- {{cite key="zimmerman2004calculation" text="Zimmerman et al., 2004"}}
- {{cite key="chrousos1992concepts" text="Chrousos et al., 1992"}}
- {{cite key="schulkin2003rethinking" text="Schulkin et al., 2003"}}
- {{cite key="corcoran2020allostatic" text="Corcoran et al., 2020"}}
- {{cite key="pio2022active" text="Pio-Lopez et al., 2022"}}
- {{cite key="kuchling2019morphogenesis" text="Kuchling et al., 2019"}}
- {{cite key="chmait2016factors" text="Chmait et al., 2016"}}
- {{cite key="liu2013physarum" text="Liu et al., 2013"}}
- {{cite key="mcmillen2021beyond" text="McMillen et al., 2021"}}
- {{cite key="ha2021collective" text="Ha et al., 2021"}}
- {{cite key="goodfellow2020generative" text="Goodfellow et al., 2020"}}
- {{cite key="kennedy2006swarm" text="Kennedy et al., 2006"}}
- {{cite key="mulgan2018artificial" text="Mulgan et al., 2018"}}
- {{cite key="rubenstein2014programmable" text="Rubenstein et al., 2014"}}
- {{cite key="lyon2006biogenic" text="Lyon et al., 2006"}}
- {{cite key="lyon2021reframing" text="Lyon et al., 2021"}}
- {{cite key="zoghi2004cardiac" text="Zoghi et al., 2004"}}
- {{cite key="turner2002bone" text="Turner et al., 2002"}}
- {{cite key="goel2013learning" text="Goel et al., 2013"}}
- {{cite key="siccardi2016boolean" text="Siccardi et al., 2016"}}
- {{cite key="watson2010associative" text="Watson et al., 2010"}}
- {{cite key="stockwell2015yeast" text="Stockwell et al., 2015"}}
- {{cite key="prentice2016directional" text="Prentice-Mott et al., 2016"}}
- {{cite key="barvitenko2018integration" text="Barvitenko et al., 2018"}}
- {{cite key="gabalda2018recurrence" text="gabalda2018recurrence, 2018"}}
- {{cite key="lindsay1876mind" text="Lindsay et al., 1876"}}
- {{cite key="bose1906plant" text="Bose et al., 1906"}}
- {{cite key="baluvska2016having" text="baluvska2016having, 2016"}}
- {{cite key="torday2016evolution" text="Torday et al., 2016"}}
- {{cite key="levin2022collective" text="Levin et al., 2022"}}
- {{cite key="ford2017cellular" text="Ford et al., 2017"}}
- {{cite key="dent2017microtubules" text="Dent et al., 2017"}}
- {{cite key="bulcha2019persistence" text="Bulcha et al., 2019"}}
- {{cite key="koch2017plasticity" text="Koch et al., 2017"}}
- {{cite key="sogabe2019pluripotency" text="Sogabe et al., 2019"}}
- {{cite key="morgan1901regeneration" text="Morgan et al., 1901"}}
- {{cite key="lyon2015cognitive" text="Lyon et al., 2015"}}
- {{cite key="dexter2019complex" text="Dexter et al., 2019"}}
- {{cite key="gagliano2018plants" text="Gagliano et al., 2018"}}
- {{cite key="nilsonne2011learning" text="Nilsonne et al., 2011"}}
- {{cite key="koshland1983bacterium" text="Koshland Jr et al., 1983"}}
- {{cite key="morimoto1991short" text="Morimoto et al., 1991"}}
- {{cite key="sarto2016bake" text="Sarto-Jackson et al., 2016"}}
- {{cite key="vandenberg2012normalized" text="Vandenberg et al., 2012"}}
- {{cite key="pinet2019mechanisms" text="Pinet et al., 2019"}}
- {{cite key="pezzulo2019bistability" text="Pezzulo et al., 2019"}}
- {{cite key="blackiston2008retention" text="Blackiston et al., 2008"}}
- {{cite key="hepper1992embryonic" text="Hepper et al., 1992"}}
- {{cite key="blackiston2015stability" text="Blackiston et al., 2015"}}
- {{cite key="best1962maze" text="Best et al., 1962"}}
- {{cite key="ungar1967transfer" text="Ungar et al., 1967"}}
- {{cite key="miller1977memory" text="Miller et al., 1977"}}
- {{cite key="bedecarrats2018rna" text="B{\'e}d{\'e}carrats et al., 2018"}}
- {{cite key="sullivan2016neurotransmitter" text="Sullivan et al., 2016"}}
- {{cite key="mclaughlin2018bioelectric" text="McLaughlin et al., 2018"}}
- {{cite key="liu2017coupling" text="liu2017coupling, 2017"}}
- {{cite key="mcnamara2020bioelectrical" text="McNamara et al., 2020"}}
- {{cite key="sundelacruz2009role" text="Sundelacruz et al., 2009"}}
- {{cite key="levin2014molecular" text="Levin et al., 2014"}}
- {{cite key="hernandez2014alteration" text="Hern{\'a}ndez-D{\'\i}az et al., 2014"}}
- {{cite key="tseng2010induction" text="Tseng et al., 2010"}}
- {{cite key="buchanan1922control" text="Buchanan et al., 1922"}}
- {{cite key="cook2014membrane" text="Cook et al., 2014"}}
- {{cite key="manicka2019cognitive" text="Manicka et al., 2019"}}
- {{cite key="balazsi2011cellular" text="Bal{\'a}zsi et al., 2011"}}
- {{cite key="sole2016synthetic" text="Sol{\'e} et al., 2016"}}
- {{cite key="boyle2017expanded" text="Boyle et al., 2017"}}
- {{cite key="muller2011few" text="M{\'u}ller et al., 2011"}}
- {{cite key="lobo2014linear" text="Lobo et al., 2014"}}
- {{cite key="posfai2016controllability" text="P{\'o}sfai et al., 2016"}}
- {{cite key="gao2014target" text="Gao et al., 2014"}}
- {{cite key="muller2017morphological" text="M{\'u}ller et al., 2017"}}
- {{cite key="eisenstein2013aneural" text="Eisenstein et al., 2013"}}
- {{cite key="levin2017endogenous" text="Levin et al., 2017"}}
- {{cite key="cebria2018rebuilding" text="Cebri{\`a} et al., 2018"}}
- {{cite key="oviedo2003allometric" text="Oviedo et al., 2003"}}
- {{cite key="cebria2002dissecting" text="Cebri{\`a} et al., 2002"}}
