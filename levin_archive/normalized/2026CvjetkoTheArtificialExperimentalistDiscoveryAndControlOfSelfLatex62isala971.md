---
title: "The Artificial Experimentalist: Discovery and Control of Self-Organizing Phenomena with Autotelic Reinforcement Learning"
year: "2026"
doi: "10.1162/ISAL.a.971"
source_format: "latex"
source_path: "levin_archive\papers\2026CvjetkoTheArtificialExperimentalistDiscoveryAndControlOfSelfLatex"
quality: "ok"
quality_reasons: ""
license: "cc-by-4.0"
license_url: "https://creativecommons.org/licenses/by/4.0/"
license_source: "unpaywall"
redistribution: "public_ok"
oa_status: "hybrid"
---

# The Artificial Experimentalist: Discovery and Control of Self-Organizing Phenomena with Autotelic Reinforcement Learning


## Abstract

Existing methods for exploring cellular automata and other complex systems mostly operate in open loop: they set initial conditions, execute a full simulation, and observe the outcome, without intervening during execution. We introduce a closed-loop framework based on autotelic reinforcement learning, in which an agent autonomously samples diverse goals and learns a goal-conditioned policy to intervene in a complex system through minimal, local perturbations. We instantiate this framework on Lenia, a continuous cellular automaton known for life-like self-organizing patterns, in an agentic system we call CARL, and demonstrate three capabilities. First, CARL discovers stable solitons across a wide range of Lenia update rules at a higher rate than heuristic baselines. Second, it learns to steer the movement direction of existing solitons with few interventions, showing that CARL can control self-organizing patterns, not only create them. Third, humans can use the agents to guide solitons through maze environments in real time by specifying high-level directional commands that the agents translate into low-level interventions. Trained across diverse goals, update rules, and random initial states, the agents acquire policies that generalize zero-shot to various out-of-distribution conditions. These results suggest a path toward artificial experimentalist agents that, autonomously or with human guidance, discover and control emergent phenomena in complex systems.

 **Companion website and code available at:** https://developmentalsystems.org/carl/

## Introduction

One of the central endeavors of science is understanding complex systems at all scales of organization, from elementary physics to astronomy, from molecular biology to ecology. Two general goals drive this research: (1) explaining and discovering the diverse phenomena that emerge in complex systems, and (2) learning to control complex systems toward desired states, ideally with minimal effort. 

In biomedicine, for instance, the goal is not continuous intervention, but the restoration of healthy, self-sustaining dynamics. Rather than controlling individual components, we aim to guide systems back into stable regimes in which they can maintain their function autonomously.
However, identifying such interventions is inherently challenging, as system behavior arises from interactions across many scales. This raises a fundamental question: how can we systematically control systems whose internal dynamics are complex or only partially understood {{cite key="Levin2023DarwinsAgentialMaterial" text="Levin2023DarwinsAgentialMaterial"}} {{cite key="levin20254MultiscaleBody" doi="10.1002/bies.202400196" text="Levin et al., 2025"}}?

Computational approaches are essential for pursuing these goals, as they enable us to simulate complex systems *in silico*. Cellular automata (CAs) have long served as standard models for studying self-organization, and recent continuous extensions such as Lenia {{cite key="chanLeniaExpandedUniverse2020a" doi="10.1162/isal_a_00297" text="Chan et al."}} produce increasingly complex and life-like patterns, making them ideal testbeds for discovering and controlling emergent phenomena. Because the space of behaviors a CA can produce is vast and difficult to anticipate, researchers have developed a range of methods to explore it (see Related Work). Most of these, however, operate in open loop: parameters and initial conditions are chosen upfront, with no interaction during rollout.

This stands in contrast to how humans typically engage with complex systems: continually observing and interacting with the system in real time to form an intuition of its causal dynamics (e.g., a gardener continuously pruning, watering, and reshaping a garden as it grows). As systems grow in complexity, however, effective intervention becomes increasingly difficult. Nonlinear interactions, feedback loops, and delayed effects make human intuition prone to systematic biases, and modern challenges — particularly in biomedical, ecological, or economic contexts — quickly reach the limit of human modeling capabilities {{cite key="Tversky1974" doi="10.1007/s00018-023-04790-z" text="Levin et al., 2023"}}.

To address these gaps, we propose an autotelic reinforcement learning (RL) framework as an interaction-driven approach to translate a diversity of desired experimental outcomes into actionable, causally effective interventions in complex systems. By *autotelic*, we mean an RL agent that autonomously self-generates and learns to achieve diverse goals — the operational counterpart of these outcomes — in the considered complex system {{cite key="colasAutotelicAgentsIntrinsically2022a" doi="10.1613/jair.1.13554" text="Colas et al."}}. As a concrete instantiation, we introduce **CARL** (for *controlling **C**ellular **A**utomata with **R**einforcement **L**earning*), which learns to intervene on CAs in a closed-loop fashion, continuously observing and shaping their dynamics over time (Fig. ).

Through a series of experiments using Lenia as a testbed, we demonstrate that CARL can both discover interesting self-organizing phenomena and control their behavior, with limited interventions and in a sample-efficient manner. Moreover, CARL generalizes well to out-of-distribution scenarios, such as unseen world dynamics and action spaces. Lastly, we show that trained CARL agents can be deployed interactively, enabling humans to specify and adjust high-level goals in real time while the agents translate them into low-level interventions for controlling complex systems.

While the framework is demonstrated on Lenia, it is designed to be system-agnostic. Looking ahead, we hope to extend it to increasingly biologically grounded models. 

## Related Work

### AI for Scientific Discovery

 
AI is playing a growing role in scientific discovery. It has already driven breakthroughs in domains such as protein structure prediction and combinatorial optimization {{cite key="jumperHighlyAccurateProtein2021" doi="10.1038/s41586-021-03819-2" text="Jumper et al."}} {{cite key="fawziDiscoveringFasterMatrix2022" doi="10.1038/s41586-022-05172-4" text="Fawzi et al."}}, and recent work aims to go further by automating the scientific method end-to-end, from hypotheses to publication {{cite key="luEndtoendAutomationAI2026" doi="10.1038/s41586-026-10265-5" text="Lu et al."}} {{cite key="zenilFutureFundamentalScience2026" doi="10.3389/frai.2026.1678539" text="Zenil et al."}}. A key question in these efforts is how to design agents that can autonomously decide what to investigate and how. The autotelic AI paradigm {{cite key="colasAutotelicAgentsIntrinsically2022a" doi="10.1613/jair.1.13554" text="Colas et al."}}, in which agents set their own goals and learn to achieve them, offers a natural framework for this — capturing the core loop of scientific inquiry: formulating questions and developing the skills to answer them. Population-based autotelic methods have been successfully applied in several scientific contexts, including the automated discovery of protocell behaviors {{cite key="grizouCuriousFormulationRobot2020" doi="10.1126/sciadv.aay4237" text="Grizou et al."}} and the exploration of gene regulatory networks {{cite key="etcheverryAIdrivenAutomatedDiscovery2025" doi="10.7554/eLife.92683" text="Etcheverry et al."}}.

### Cellular Automata (CAs)

 
CAs are dynamical systems consisting of grids of cells whose states are updated based on local neighborhoods. Despite their simplicity, CAs can produce remarkably complex phenomena, making them useful both as models of real-world processes (in ecology, urban development, physics) and as objects of study in their own right. In artificial life, foundational contributions include the work of {{cite key="turing1952" doi="10.1098/rstb.1952.0012" text="Turing et al., 1952"}}, {{cite key="vonNeumann1966" text="Von Neumann et al., 1966"}}, {{cite key="barricelli1963numericalI" text="Barricelli et al., 1962"}} {{cite key="barricelli1963numericalII" text="Barricelli et al., 1963"}}, {{cite key="langton1986" text="Langton et al., 1986"}}, and {{cite key="wolfram1983CAs" text="Wolfram et al., 1983"}}, who studied morphogenesis, self-replication, evolution, and complexity. CAs have recently seen a revival with prominent continuous models such as Lenia and Neural Cellular Automata {{cite key="chanLeniaBiologyArtificial2019" text="Chan et al."}} {{cite key="chanLeniaExpandedUniverse2020a" doi="10.1162/isal_a_00297" text="Chan et al."}} {{cite key="mordvintsevGrowingNeuralCellular2020" text="Mordvintsev et al."}}, and extensions incorporating mass conservation that promote evolutionary phenomena {{cite key="plantecFlowLeniaEmergentEvolutionary2025" doi="10.1162/artl_a_00471" text="Plantec et al."}} {{cite key="papadopoulosMaCEGeneralMass2025" doi="10.1162/ISAL.a.846" text="Papadopoulos et al."}}. These more expressive CAs have garnered broad interest since they give rise to a plethora of self-organizing patterns that appear increasingly life-like, resembling artificial organisms and ecosystems {{cite key="hartlNeuralCellularAutomata2025" doi="10.48550/arXiv.2509.11131" text="Hartl et al."}}.

### Automated Exploration of Cellular Automata

Over the years, many methods have been used to illuminate the range of possible CA behaviors, including random search, manual tuning, and hand-crafted heuristics. More recently, gradient-based methods have been used to optimize for specific phenomena {{cite key="mordvintsevGrowingNeuralCellular2020" text="Mordvintsev et al."}} {{cite key="miottiDifferentiableLogicCellular2025" doi="10.1162/ISAL.a.882" text="Miotti et al."}} {{cite key="hamonDiscoveringSensorimotorAgency2025" doi="10.1126/sciadv.adp0834" text="Hamon et al."}}, while diversity-driven algorithms --- including novelty search, quality-diversity, and intrinsically motivated goal exploration processes (IMGEPs) --- aim to discover a variety of distinct behaviors {{cite key="reinkeIntrinsicallyMotivatedDiscovery2020a" text="Reinke et al."}} {{cite key="etcheverryHierarchicallyOrganizedLatent2020a" text="Etcheverry et al."}} {{cite key="faldorArtificialOpenEndedEvolution2024" doi="10.1162/isal_a_00827" text="Faldor et al."}} {{cite key="khajehabdollahiExpeditionExpansionLeveraging2025" doi="10.1162/ISAL.a.901" text="Khajehabdollahi et al."}} {{cite key="michelExploringFlowLeniaUniverses2025" doi="10.1162/ISAL.a.896" text="Michel et al."}}. All of these methods, however, operate in open loop, with no ability to intervene during execution.

Some works have moved beyond this limitation. {{cite key="rainwaterSelfOrganizationPhaseTransitions" doi="10.1162/artl_a_00437" text="Rainwater et al."}} studies how external forces can impact the dynamics of Game of Life. {{cite key="kumarAutomatingSearchArtificial2025" doi="10.1162/ARTL.a.8" text="Kumar et al."}} optimize CA rules at specific checkpoints during evolution, though these are planned in advance rather than chosen reactively. {{cite key="sanchez-fiblaCooperativeControlEnvironmental2024" doi="10.1098/rsif.2024.0344" text="sanchez-fiblaCooperativeControlEnvironmental2024"}} train agents in a CA reproducing forest-fire dynamics to manage resource acquisition with environmental extremes. {{cite key="earleAutoverseEvolvableGame2024" text="Earle et al., 2024"}} train embodied agents in evolvable CA-based game environments.

## Method

 

### General Framework

 
We formalize a framework based on autotelic reinforcement learning {{cite key="colasAutotelicAgentsIntrinsically2022a" doi="10.1613/jair.1.13554" text="Colas et al."}} for discovering and controlling phenomena in complex systems. In the first phase, an autotelic agent is trained to achieve a diversity of goals; in the second, the learned goal-conditioned policy serves as a high-level interface to produce self-organizing patterns and control them in real time. The framework is designed to be general, abstracting away the specifics of any particular system. Instantiating it requires defining three components: a *complex system* whose dynamics are to be studied, an *intervention space* through which a goal-conditioned RL policy can intervene in the system, and a *task specification* that defines the goals the policy must learn to achieve.
 
 We define a complex system as a tuple $(, F)$, where $$ is a state space and $F: $ is an update rule that governs the system's dynamics. At each discrete time step, the system evolves as . We make no assumptions about $F$ beyond the ability to simulate it; it may be deterministic or stochastic, continuous or discrete, and may operate over spatial grids, graphs, particle systems, or other structures.
 
 An intervention is a modification to the system state. We define an intervention function $: $, where $$ is the set of available actions. Each action $a $ produces a perturbation to the current state. The action space can optionally include a *no-op* action, leaving the system unmodified. Crucially, interventions are intended to be small relative to the system --- the agent nudges the system rather than rewriting the whole state.

 A task is defined by a goal space $$ and a goal-conditioned reward function $r: ^ T $, where denotes sequences of states of length $ T$. At the start of each training episode, a goal $g p()$ is sampled from a predefined distribution. The reward $r(^0:t, g)$ measures the degree to which the behavior of the system aligns with the goal. Importantly, goals are not limited to a single state: they can include properties of the trajectory, the system's update rules, and constraints on intervention effort (e.g., adding action costs). By conditioning on goals sampled from this rich space, a policy must generalize across diverse objectives.

 Given a complex system $(, F)$, an intervention function $$, and a task specification $(, r)$, we can train a goal-conditioned policy 

$: ^ T $ 
through episodic reinforcement learning, to maximize cumulative reward for any goal $g$ (see Algorithm ).
 
[H]

[1]

 Sample goal $g p()$ and initial state 
 
 Observe and $g$ over a time interval $ t$
 Select $a^t ( ^t- t:t, g)$
 Apply intervention: 
 Evolve system for $N$ steps: 
 Receive reward $r(^0:t+1, g)$
 
 *(Optional)* Roll out for $m = 1, , M$ to assess resulting phenomena

During inference, the goal can change dynamically $g g^t$, which enables a human user to control the complex system in real time by issuing high-level commands that the trained policy translates into low-level interventions.

### Instantiation: CARL

We instantiate CARL (Fig. ) on Lenia, a continuous generalization of Conway's Game of Life {{cite key="chanLeniaBiologyArtificial2019" text="Chan et al."}}. Lenia's simple update rules produce diverse self-organizing phenomena, making it an ideal testbed for our framework.
 
Lenia $(, F)$. The state is a grid with periodic boundary conditions. The update rule is:

 ^t+dt = _0^1
 

where $$ is a convolutional kernel, $$ is an element-wise growth function, and $dt$ is the step size.
 
The kernel is defined over a disk of radius $$, partitioned into $b = ||$ concentric rings of equal width with peak values $ = (_1, , _b)$. For a point at normalized distance $r$, the ring index is $i = ( b r , b-1)$ and the local coordinate is $r' = (b r) 1$. The unnormalized kernel is:

 (r) = _i (4 , r'(1-r'))^4
 

and the final kernel is normalized: $ = / $. The growth function maps the convolution output to $[-1, 1]$ via a Gaussian bump:

 (u) = 2 !(-2^2) - 1
 

Key phenomena of interest in Lenia are ***solitons***: localized patterns that persist and often move across the grid. We design our experiments with the intent of showing that CARL can discover new solitons and control their behavior across a range of action costs, across a diversity of update rules, and from procedurally generated initial states. To detect solitons, we apply a simple *soliton filter* inspired by prior work {{cite key="hamonDiscoveringSensorimotorAgency2025" doi="10.1126/sciadv.adp0834" text="Hamon et al."}} {{cite key="faldorArtificialOpenEndedEvolution2024" doi="10.1162/isal_a_00827" text="Faldor et al."}}: after applying the Lenia update rule for 5,000 steps without intervention, we classify the resulting state as containing a soliton if its total mass is non-zero and is below $10 Interventions over Lenia $(, )$. An action is a tuple $a^t = (x^t, y^t, ^t)$, where $(x^t, y^t)$ are spatial coordinates and indicates whether to remove mass, take no action, or add mass. 

An action
modifies all cell values within a radius $R_a$ around $(x^t, y^t)$ by $(^t M_a)$, with fixed hyperparameters $R_a$ and $M_a$. Values are clipped to $[0,1]$. In all experiments, we use $R_a = 5$ and $M_a = 0.3$ unless stated otherwise.
 
 
 

### Policy Architecture and Training

We train policies using Double Deep Q-Networks {{cite key="hasseltDeepReinforcementLearning2016" text="van Hasselt et al."}}. The network architecture is a U-Net {{cite key="ronnebergerUNetConvolutionalNetworks2015" doi="10.1007/978-3-319-24574-4_28" text="Ronneberger et al."}}, a fully convolutional network that produces dense Q-value maps over the grid for each action type (add, remove, no-op). This architecture mirrors the structure of CAs: it treats each cell locally while maintaining receptive fields large enough to perceive most or all of the grid. Similar architectures have been used in robotics {{cite key="zengLearningSynergiesPushing2018" doi="10.1109/IROS.2018.8593986" text="Zeng et al."}} {{cite key="wuSpatialActionMaps2020a" text="Wu et al."}}.
 
Observations consist of the last four Lenia grid states. Additional context --- including the goal, action cost coefficient, current episode time step, and Lenia update rule parameters --- is concatenated and provided through FiLM conditioning layers {{cite key="perezFiLMVisualReasoning2018" text="Perez et al."}}. Both trained agents (introduced below) have $$800K parameters.
 
We chose an off-policy algorithm for its sample efficiency. Full details of the hyperparameters and network architecture are provided in the code repository.

## Experiments

We demonstrate CARL through three sets of experiments. First, we show that it can create stable solitons across a wide range of Lenia update rules and from procedurally generated initial states, and that trained agents generalize zero-shot to unseen goals, update rules and modified action spaces. Second, we train another agent to steer the movement direction of existing solitons, demonstrating that CARL can not only create self-organizing patterns, but also control them. Third, we show a proof of concept that humans can interact with complex systems through CARL agents by modifying their goals in real time, by having users navigate solitons through a maze using the movement direction agent.

We invite the reader to follow experimental results on the companion website, which contains many video examples.

### Soliton Creation Task

 
Rather than searching for solitons directly — which would require defining what constitutes a soliton within the reward signal — we train CARL on a simpler proxy task: maintaining a target mass on the Lenia grid, for a given update rule and action cost. When actions are costly, the agent faces a choice between constantly intervening to hold the mass at the target, and finding a self-sustaining configuration that matches it. Action costs tip the balance toward the latter, making soliton creation an emergent byproduct of reward maximization rather than an explicit objective.

 
 

The goal space is defined as $ = $, where $$ is the set of target masses, $$ the set of action costs, and $$ the set of update rules. At the start of each episode, CARL samples a goal $g = (, c, )$ uniformly, with $ [0, 200]$, $c [0, 0.2]$, and $$ drawn from a set of training update rules. Sampling the action cost per episode rather than fixing it serves two purposes: it produces a single budget-adaptive policy that can operate across a spectrum of intervention regimes at deployment, and we speculate it also acts as an exploration mechanism during training — low-cost episodes allow the agent to freely discover viable configurations, while high-cost episodes pressure it to find self-sustaining ones. The reward at each step is:

 r = -N - c [^t 0],

where $M^t = _i,j X^t_i,j$ is the total mass of the grid at time $t$, $N$ is the total number of grid cells, and is the action type selected by the agent. The first term penalizes deviation from the target mass, while the second penalizes non-trivial interventions, weighted by the sampled action cost $c$. A single policy must therefore learn to act across diverse combinations of target masses, action costs, update rules, and initial conditions.
 

Initial states are procedurally generated by randomly applying 20 actions to an empty grid without rolling out the CA in between, producing diverse unstructured configurations. Each episode step consists of an agent's action followed by a single Lenia update step ($N_=1$). Episodes last 150 steps on a $64 64$ grid. The model is trained on $2 10^6$ episode-step transitions. The training set of update rules consists of 85 hand-selected rules supporting diverse solitons discovered by {{cite key="hudcovaVisualizingStructureLenia2025" text="Hudcov{ 'a} et al."}}.

See our companion website for a
detailed description of 

hyperparameters and included update rules.

Unless stated otherwise, 

evaluation conditions are
run for 16 episodes.

 

#### Mass tracking evaluation.

 We evaluate the agent on the Cartesian product of target masses
$ 0, 25, 50, , 400 $, action costs
$c 0, 0.05, 0.1, , 0.4 $, and all 85 training update
rules $ _$. For each triplet $(, c, )$,
we run 16 episodes, yielding a three-dimensional evaluation grid.
Both $$ and $c$ extend to twice their training range.
Fig. shows projections onto the
$(, c)$ plane, with metrics averaged over update rules.
 

 
The agent tracks the target mass reliably across most of the evaluation range (Fig. , left). Performance degrades at boundary values of $$, particularly when action costs are high. This is expected: at both extremes, the system likely lacks stable self-sustaining configurations — mass dissipates at low $$ and grows unboundedly at high $$ — forcing the agent into costly continuous intervention. The action cost also shapes the behavior as intended: when $c > 0$, the agent acts less frequently and relies more on the intrinsic dynamics of the system (Fig. , center-left).
 

#### Soliton creation.

 
We now turn to the central question: does the agent produce solitons? To test this, we take the final Lenia grid state from each evaluation episode above, roll it out for 5,000 Lenia steps without any agent intervention, and apply the soliton filter.
 
We observe that the agent produces solitons at a high rate, especially for target masses between $=100$ and $150$ (Fig. , center-right), and that the mass of created solitons correlates well with the target (Fig. , right). For very low target masses, almost no episodes yield solitons, consistent with the observation above that such masses cannot persist without constant intervention. For high targets, the agent discovers an interesting strategy: creating several independent solitons whose combined mass matches
the target. Action costs have little impact on the soliton formation rate, which decreases only slightly at very low values. However, we speculate that varying the action cost per episode was nonetheless crucial during training.
 

 

We compare CARL against several heuristic baselines across all training update rules, with a fixed action cost of $c = 0.1$ and mass targets $ 50, 100, 150, 200 $. The baselines include: **No-op** (always selects no-op), **Random** (random action type and location), **Mass-based** (adds/removes mass toward target, placed randomly or at locations of existing mass), and **Mass-based with deadzone** (same, but only acts when mass deviates by more than 10 CARL outperforms all baselines in both the overall soliton creation rate and in the number of update rules for which at least one soliton is generated (Fig. ). The gap is particularly notable against the mass-based heuristics, which have access to the same mass information as CARL but lack spatial awareness: they cannot learn where to place mass to seed a viable pattern. The no-op baseline confirms that solitons rarely arise from random initial conditions alone, underscoring that the agent's interventions are essential.
 
 

#### Generalization

 
The results above show that CARL reliably creates solitons under training conditions. We now assess how robust this capability is by testing three axes of generalization: modified action parameters, rescaled update rule kernels, and entirely novel update rules.
 

We evaluate the agent when the action hyperparameters --- $R_a$ and $M_a$ --- are changed at test time. Importantly, the agent does not observe these hyperparameters. We fix $ = 125$ and $c = 0.1$, conditions that produce solitons reliably under training settings. The agent adapts well to combinations where $R_a M_a R_a^ M_a^$, i.e., when the integrated effect of each action matches that of the training conditions (Fig. , left), and degrades gracefully away from this curve. Performance drops to zero only for low-impact action hyperparameters, where individual actions are too weak to seed or sustain any mass on the grid.

 

We evaluate whether the agent can create solitons when the update rule kernel radius $$ is rescaled. This is a particularly challenging form of generalization: rescaling the kernel does not simply scale the emerging patterns, but can fundamentally alter their behavior due to discretization effects. The same update rule at different kernel radii can produce solitons with different shapes, sizes, movement patterns, and levels of robustness.
 
We deploy the agent across kernel radii $ 4, 6, 8, , 26 $, all training update rules, target masses $ 50, 100, 150, 200 $, and action costs $c 0.1 $. When rescaling $$, we proportionally adjust the action radius and grid size (linearly) and the target masses (quadratically), keeping the ratio between action scale, target mass, and pattern size roughly constant. This isolates the effect of rescaled dynamics on agent performance. All rescaled settings produce out-of-distribution values. Since the policy networks are fully convolutional, they can be deployed on different grid sizes without modification.
 
The agent adapts well to scaled Lenia worlds, particularly for up-scaled kernels (Fig. , right). Although performance drops compared to the training radius, the agent still creates solitons at a relatively high rate, even for kernels double or half the training size. Across all tested radii, the agent's soliton creation rate remains well above the no-op baseline and comparable to or above the best heuristic baseline evaluated at the training radius. The success rate drops more sharply for down-scaled kernels, likely due to discretization effects.

 

Finally, we deploy CARL on unseen convolutional kernels. We select *seven* convolutional kernels $$ not included in the training set, and sweep across growth function parameters $ 0.2, 0.205, , 0.4 $ and $ 0.02, 0.022, , 0.06 $ with $ 50, 100, 150, 200, 250 $ and $c = 0.1$. 
We conduct these grid searches for kernel radii $ 10, 14, 18 $, rescaling relevant hyperparameters as was done in the previous evaluation. Fig. visualizes 

the resulting space and snapshots of some discovered solitons.
 
The results show that the trained agent can efficiently map novel update rule spaces, identifying which regions of $(, )$ space support soliton formation. The agent discovers solitons across a range of unseen kernels, though the success rate varies considerably depending on the kernel --- some kernels admit large regions of soliton-supporting parameters, while others are more restrictive. This suggests that a trained CARL agent can serve as a practical tool for rapid exploration of new Lenia update rules for downstream tasks.
 

### Soliton Direction Task

To demonstrate that CARL can control self-organizing phenomena, not only create them, we train a new agent on a task where it must steer a soliton toward a target direction. Each episode lasts $200$ steps and begins with a uniformly sampled target direction, an action cost (as before), and a soliton drawn from a set of $48$ that the first experiment's agent discovered 

in 
the kernel-scaling generalization 
test ($ = 18$); we use the larger radius because solitons at smaller radii tend to move chaotically. To initialize the state, the sampled soliton is placed on the grid under its corresponding update rule and randomly rotated. A soliton's movement direction is measured by the center-of-mass displacement vector over the last four timesteps. The reward combines two terms: (1) the cosine similarity between current and target direction, and (2) a mass penalty, as in the previous task, with the target mass set to that of the initial state. We train the agent for

$10^6$
episode-step transitions.

We evaluate generalization along two axes: *solitons* and *directions*. The 48 solitons are split into 24 training and 24 holdout (stratified across $(, )$), and the unit circle of target directions is partitioned into four quadrants, of which only two opposite ones are used during training. This yields a $2 2$ generalization grid with $128$ episodes per cell.

Fig. shows the mean cosine similarity between the soliton's center-of-mass displacement and the target direction, averaged over all $200$ episode steps across the four conditions: On training solitons and training directions, the agent achieves a mean cosine similarity of $0.91 0.14$, indicating strong directional alignment. Performance degrades gracefully under generalization: to $0.81 0.14$ for unseen directions (training solitons), $0.91 0.10$ for unseen solitons (training directions), and $0.76 0.15$ when both are held out. Notably, generalization to unseen solitons within training directions is nearly lossless, suggesting that the steering policy captures direction-dependent strategies that transfer across soliton morphologies. The larger drop for holdout directions indicates that the mapping from direction to intervention pattern is only partially learned.

### Human-in-the-Loop

 We demonstrate how trained CARL agents can serve as real-time interfaces for human control. We extend the direction environment with procedurally generated mazes, where walls are regions in which cell values are fixed to zero. A soliton is placed in the maze and the user can modify the agent's goal (target direction) and action cost in real time, steering the soliton through the maze (Fig. ).

The agent has no explicit representation of the maze — it perceives only the single-channel Lenia grid, identical to its training setting. Furthermore, the agent was never trained with changing goals, yet it successfully redirects solitons multiple times within a single episode while preserving their coherent shape. Reducing the action cost makes the agent intervene more frequently and advance faster.

Although the agent performs well, several failure modes emerge. Wall collisions can cause the soliton to disintegrate or explode, though some solitons are robust to contact. High action costs can also lead to failure, as interventions become too sparse to maintain the soliton's shape after perturbations, and the agent generally cannot recover a disrupted pattern.

## Discussion

We introduce a closed-loop framework for autonomous discovery and control of self-organizing phenomena, based on autotelic RL. Rather than setting initial conditions and passively observing outcomes, a goal-conditioned policy observes the evolving complex system and applies minimal, local perturbations toward diverse self-generated goals. We instantiate the framework on Lenia as a system named CARL, which discovers solitons across a wide range of update rules and procedurally generated initial states, generalizes to out-of-distribution conditions, and can efficiently map novel update rule spaces to identify regions that support solitons. Beyond discovery, CARL agents can also learn to control solitons by steering their movement direction. Finally, we demonstrate that CARL agents can serve as real-time interfaces, enabling human users to guide solitons through maze environments with simple directional commands.

A key design choice is the use of action costs that incentivize the agent to act sparsely, reflecting the principle that effective control of self-organizing systems should work alongside the system's intrinsic dynamics, not against them. In the mass tracking task, action costs lead the agent to discover self-sustaining solitons as a side effect of reward maximization — the cheapest way to maintain a target mass is to find a configuration that maintains itself. In the steering task, they produce a similar effect: instead of continuously micromanaging the soliton's trajectory, the agent learns to apply a brief perturbation that redirects it, then withdraws, allowing the soliton to continue along the new heading unassisted.

CARL 

generalizes well
to out-of-distribution conditions across variations in goals, action spaces, and novel update rules. This suggests the policies capture transferable system dynamics rather than overfitting. As a result, trained policies can be reused and composed to solve tasks beyond their original training objective. We demonstrate this through a maze-navigation task, where a human user modifies the agent’s goal (desired movement direction), while the policy handles the low-level control 

to achieve it in real time. This compositional reuse points toward 

functional integration, where distinct capabilities can be combined to solve increasingly complex tasks.

Such integration suggests a path toward hierarchical control, where higher-level agents or processes set subgoals for lower-level controllers.
We see CARL as a step toward artificial experimentalist frameworks, where agents not only learn how to autonomously act on complex systems, but also how to structure and combine those actions --- deciding *what* to investigate through self-generated goals and *how* to achieve it.

A key limitation is that instantiating the framework requires domain expertise: the reward function, action space, and observation design all encode knowledge about what makes a given system interesting. While the mass tracking objective sidestepped the need to define solitons explicitly, it still reflects a designer's intuition about Lenia. Domain expertise is inherent to scientific inquiry, but when the goal is to uncover phenomena we cannot yet characterize or anticipate, more open-ended approaches, such as intrinsic reward signals, adaptive goal sampling policies, or automated environment and task design, could reduce this dependence and broaden the scope of discovery.

While Lenia offers favorable conditions for closed-loop control --- full observability, determinism, simple action space --- extending CARL beyond such idealized systems is challenging: especially in biomedical and bioengineering settings, dynamics are partially observed, stochastic, high-dimensional, and multiscale in nature. 
Most biomedical efforts focus on micromanaging tangible targets --- single proteins, genes, or circuits --- but many biological systems are best understood not as static objects but as persistent, self-maintaining patterns across bioelectric, mechanical, metabolic, transcriptional, anatomical, and cognitive spaces, patterns that persist, grow, move, and reshape their surroundings {{cite key="mathewsCellularSignalingPathways2023" doi="10.1016/j.patter.2023.100737" pmid="37223267" text="Mathews et al."}} {{cite key="levin20254MultiscaleBody" doi="10.1002/bies.202400196" text="Levin et al., 2025"}} {{cite key="fieldsThoughtsThinkersComplementarity2025a" doi="10.1016/j.plrev.2025.01.008" pmid="39874620" text="Fields et al."}}. 
Thus, a central problem in biomedicine is to identify which low-level interventions can produce desired system-level outcomes, such as regeneration, cancer reprogramming, or rejuvenation {{cite key="Levin2021Cancer" doi="10.1016/j.cell.2021.02.034" text="Levin et al., 2021"}} {{cite key="PioLopez2025" doi="10.1002/advs.202509872" text="Pio‐Lopez et al., 2025"}}.
In this sense, approaches like CARL point toward a new class of tools for treating self-organizing systems as programmable substrates, where high-level goals specified by the experimenter are interpreted by a layer of agents that infer multiscale interventions {{cite key="daviesSyntheticMorphologyAgential2023" doi="10.1038/s44222-022-00001-9" text="Davies et al."}}.

## Acknowledgements

We thank Barbora Hudcová for insightful discussions and guidance in navigating the Lenia Explorer dataset.
We thank members of the Flowers AI and CogSci Lab and the Levin Lab for helpful discussions.
We gratefully acknowledge support for this work provided through a sponsored research agreement with Astonishing Labs and from the Templeton World Charity Foundation, Inc. (Grant ID: TWCF-2021-20606). The opinions expressed in this publication are those of the authors and do not necessarily reflect the views of the funding agencies. The authors used generative AI tools to assist with writing the manuscript, developing experiment code and the companion website. All outputs were reviewed by the authors, who take full responsibility for the content.

## Bibliography

- {{cite key="Levin2023DarwinsAgentialMaterial" text="Levin2023DarwinsAgentialMaterial"}}  ().
- {{cite key="levin20254MultiscaleBody" doi="10.1002/bies.202400196" text="Levin et al., 2025"}} Levin, Michael (2025). The Multiscale Wisdom of the Body: Collective Intelligence as a Tractable Interface for Next-Generation Biomedicine BioEssays
- {{cite key="chanLeniaExpandedUniverse2020a" doi="10.1162/isal_a_00297" text="Chan et al."}} Chan, Bert Wang-Chak ().
- {{cite key="Tversky1974" doi="10.1007/s00018-023-04790-z" text="Levin et al., 2023"}} Levin, Michael (2023). Darwin’s agential materials: evolutionary implications of multiscale competency in developmental biology Cellular and Molecular Life Sciences
- {{cite key="colasAutotelicAgentsIntrinsically2022a" doi="10.1613/jair.1.13554" text="Colas et al."}} Colas, C{\'e}dric and Karch, Tristan and Sigaud, Olivier and Oudeyer, Pierre-Yves ().  J. Artif. Int. Res.
- {{cite key="Levin2021Cancer" doi="10.1016/j.cell.2021.02.034" text="Levin et al., 2021"}} Levin, Michael (2021). Bioelectric signaling: Reprogrammable circuits underlying embryogenesis, regeneration, and cancer Cell
- {{cite key="PioLopez2025" doi="10.1002/advs.202509872" text="Pio‐Lopez et al., 2025"}} Pio‐Lopez, Léo and Hartl, Benedikt and Levin, Michael (2025). Aging as a Loss of Goal‐Directedness: An Evolutionary Simulation and Analysis Unifying Regeneration with Anatomical Rejuvenation Advanced Science
- {{cite key="jumperHighlyAccurateProtein2021" doi="10.1038/s41586-021-03819-2" text="Jumper et al."}} Jumper, John and Evans, Richard and Pritzel, Alexander and Green, Tim and Figurnov, Michael and Ronneberger, Olaf and Tunyasuvunakool, Kathryn and Bates, Russ and {\v Z}{\'i}dek, Augustin and Potapenko, Anna and Bridgland, Alex and Meyer, Clemens and Kohl, Simon A. A. and Ballard, Andrew J. and Cowie, Andrew and {Romera-Paredes}, Bernardino and Nikolov, Stanislav and Jain, Rishub and Adler, Jonas and Back, Trevor and Petersen, Stig and Reiman, David and Clancy, Ellen and Zielinski, Michal and Steinegger, Martin and Pacholska, Michalina and Berghammer, Tamas and Bodenstein, Sebastian and Silver, David and Vinyals, Oriol and Senior, Andrew W. and Kavukcuoglu, Koray and Kohli, Pushmeet and Hassabis, Demis ().  Nature
- {{cite key="fawziDiscoveringFasterMatrix2022" doi="10.1038/s41586-022-05172-4" text="Fawzi et al."}} Fawzi, Alhussein and Balog, Matej and Huang, Aja and Hubert, Thomas and {Romera-Paredes}, Bernardino and Barekatain, Mohammadamin and Novikov, Alexander and R. Ruiz, Francisco J. and Schrittwieser, Julian and Swirszcz, Grzegorz and Silver, David and Hassabis, Demis and Kohli, Pushmeet (). Discovering Faster Matrix Multiplication Algorithms with Reinforcement Learning Nature
- {{cite key="luEndtoendAutomationAI2026" doi="10.1038/s41586-026-10265-5" text="Lu et al."}} Lu, Chris and Lu, Cong and Lange, Robert Tjarko and Yamada, Yutaro and Hu, Shengran and Foerster, Jakob and Ha, David and Clune, Jeff ().  Nature
- {{cite key="zenilFutureFundamentalScience2026" doi="10.3389/frai.2026.1678539" text="Zenil et al."}} Zenil, Hector and Tegn{\'e}r, Jesper and Abrah{\~a}o, Felipe S. and Lavin, Alexander and Kumar, Vipin and Frey, Jeremy G. and Weller, Adrian and Soldatova, Larisa and Bundy, Alan R. and Jennings, Nicholas R. and Takahashi, Koichi and Hunter, Lawrence and Dzeroski, Saso and Briggs, Andrew and Gregory, Frederick D. and Gomes, Carla P. and Rowe, Jon and Evans, James and Kitano, Hiroaki and King, Ross (). The Future of Fundamental Science Led by Generative Closed-Loop Artificial Intelligence Frontiers in Artificial Intelligence
- {{cite key="grizouCuriousFormulationRobot2020" doi="10.1126/sciadv.aay4237" text="Grizou et al."}} Grizou, Jonathan and Points, Laurie J. and Sharma, Abhishek and Cronin, Leroy (). A Curious Formulation Robot Enables the Discovery of a Novel Protocell Behavior Science Advances
- {{cite key="etcheverryAIdrivenAutomatedDiscovery2025" doi="10.7554/eLife.92683" text="Etcheverry et al."}} Etcheverry, Mayalen and {Moulin-Frier}, Cl{\'e}ment and Oudeyer, Pierre-Yves and Levin, Michael ().  eLife
- {{cite key="turing1952" doi="10.1098/rstb.1952.0012" text="Turing et al., 1952"}} Turing, Alan Mathison (1952). The chemical basis of morphogenesis Philosophical Transactions of the Royal Society of London. Series B, Biological Sciences
- {{cite key="vonNeumann1966" text="Von Neumann et al., 1966"}} Von Neumann, John and Burks, Arthur Walter (1966). Theory of self-reproducing automata
- {{cite key="barricelli1963numericalI" text="Barricelli et al., 1962"}} Barricelli, Nils Aall (1962). Numerical testing of evolution theories: part I theoretical introduction and basic tests Acta Biotheoretica
- {{cite key="barricelli1963numericalII" text="Barricelli et al., 1963"}} Barricelli, Nils Aall (1963). Numerical testing of evolution theories: part II preliminary tests of performance. symbiogenesis and terrestrial life Acta Biotheoretica
- {{cite key="langton1986" text="Langton et al., 1986"}} Langton, Christopher G (1986). Studying artificial life with cellular automata Physica D: nonlinear phenomena
- {{cite key="wolfram1983CAs" text="Wolfram et al., 1983"}} Wolfram, Stephen (1983). Cellular automata Los Alamos Science
- {{cite key="chanLeniaBiologyArtificial2019" text="Chan et al."}} Chan, Bert Wang-Chak ().  Complex Systems
- {{cite key="mordvintsevGrowingNeuralCellular2020" text="Mordvintsev et al."}} Mordvintsev, Alexander and Randazzo, Ettore and Niklasson, Eyvind and Levin, Michael (). Growing Neural Cellular Automata Distill
- {{cite key="plantecFlowLeniaEmergentEvolutionary2025" doi="10.1162/artl_a_00471" text="Plantec et al."}} Plantec, Erwan and Hamon, Gautier and Etcheverry, Mayalen and Chan, Bert Wang-Chak and Oudeyer, Pierre-Yves and {Moulin-Frier}, Cl{\'e}ment ().  Artificial Life
- {{cite key="papadopoulosMaCEGeneralMass2025" doi="10.1162/ISAL.a.846" text="Papadopoulos et al."}} Papadopoulos, Vassilis and Guichard, Etienne ().
- {{cite key="hartlNeuralCellularAutomata2025" doi="10.48550/arXiv.2509.11131" text="Hartl et al."}} Hartl, Benedikt and Levin, Michael and {Pio-Lopez}, L{\'e}o ().
- {{cite key="rainwaterSelfOrganizationPhaseTransitions" doi="10.1162/artl_a_00437" text="Rainwater et al."}} Rainwater, J. Hank ().  Artificial Life
- {{cite key="miottiDifferentiableLogicCellular2025" doi="10.1162/ISAL.a.882" text="Miotti et al."}} Miotti, Pietro and Niklasson, Eyvind and Randazzo, Ettore and Mordvintsev, Alexander ().
- {{cite key="hamonDiscoveringSensorimotorAgency2025" doi="10.1126/sciadv.adp0834" text="Hamon et al."}} Hamon, Gautier and Etcheverry, Mayalen and Chan, Bert Wang-Chak and {Moulin-Frier}, Cl{\'e}ment and Oudeyer, Pierre-Yves (). Discovering Sensorimotor Agency in Cellular Automata Using Diversity Search Science Advances
- {{cite key="reinkeIntrinsicallyMotivatedDiscovery2020a" text="Reinke et al."}} Reinke, Chris and Etcheverry, Mayalen and Oudeyer, Pierre-Yves ().
- {{cite key="etcheverryHierarchicallyOrganizedLatent2020a" text="Etcheverry et al."}} Etcheverry, Mayalen and {Moulin-Frier}, Cl{\'e}ment and Oudeyer, Pierre-Yves ().
- {{cite key="faldorArtificialOpenEndedEvolution2024" doi="10.1162/isal_a_00827" text="Faldor et al."}} Faldor, Maxence and Cully, Antoine ().
- {{cite key="khajehabdollahiExpeditionExpansionLeveraging2025" doi="10.1162/ISAL.a.901" text="Khajehabdollahi et al."}} Khajehabdollahi, Sina and Hamon, Gautier and Cvjetko, Marko and Oudeyer, Pierre-Yves and {Moulin-Frier}, Cl{\'e}ment and Colas, C{\'e}dric ().
- {{cite key="michelExploringFlowLeniaUniverses2025" doi="10.1162/ISAL.a.896" text="Michel et al."}} Michel, Thomas and Cvjetko, Marko and Hamon, Gautier and Oudeyer, Pierre-Yves and {Moulin-Frier}, Cl{\'e}ment ().
- {{cite key="kumarAutomatingSearchArtificial2025" doi="10.1162/ARTL.a.8" text="Kumar et al."}} Kumar, Akarsh and Lu, Chris and Kirsch, Louis and Tang, Yujin and Stanley, Kenneth O. and Isola, Phillip and Ha, David ().  Artificial Life
- {{cite key="sanchez-fiblaCooperativeControlEnvironmental2024" doi="10.1098/rsif.2024.0344" text="sanchez-fiblaCooperativeControlEnvironmental2024"}}  (). Cooperative Control of Environmental Extremes by Artificial Intelligent Agents Journal of The Royal Society Interface
- {{cite key="earleAutoverseEvolvableGame2024" text="Earle et al., 2024"}} Sam Earle and Julian Togelius (2024). Autoverse: An Evolvable Game Language for Learning Robust Embodied Agents
- {{cite key="hasseltDeepReinforcementLearning2016" text="van Hasselt et al."}} van Hasselt, Hado and Guez, Arthur and Silver, David ().
- {{cite key="ronnebergerUNetConvolutionalNetworks2015" doi="10.1007/978-3-319-24574-4_28" text="Ronneberger et al."}} Ronneberger, Olaf and Fischer, Philipp and Brox, Thomas ().
- {{cite key="zengLearningSynergiesPushing2018" doi="10.1109/IROS.2018.8593986" text="Zeng et al."}} Zeng, Andy and Song, Shuran and Welker, Stefan and Lee, Johnny and Rodriguez, Alberto and Funkhouser, Thomas ().
- {{cite key="wuSpatialActionMaps2020a" text="Wu et al."}} Wu, Jimmy and Sun, Xingyuan and Zeng, Andy and Song, Shuran and Lee, Johnny and Rusinkiewicz, Szymon and Funkhouser, Thomas ().
- {{cite key="perezFiLMVisualReasoning2018" text="Perez et al."}} Perez, Ethan and Strub, Florian and {de Vries}, Harm and Dumoulin, Vincent and Courville, Aaron ().
- {{cite key="hudcovaVisualizingStructureLenia2025" text="Hudcov{\'a} et al."}} Hudcov{\'a}, Barbora and Du{\v s}ek, Franti{\v s}ek and Tuccio, Marco and Hongler, Cl{\'e}ment ().
- {{cite key="Fields2025ThoughtsAndThinkers" doi="10.1016/j.plrev.2025.01.008" text="Fields et al., 2025"}} Chris Fields and Michael Levin (2025). Thoughts and thinkers: On the complementarity between objects and processes Physics of Life Reviews
- {{cite key="Mitchell2025" doi="10.1016/j.tig.2025.01.008" text="Mitchell et al., 2025"}} Mitchell, Kevin J. and Cheney, Nick (2025). The Genomic Code: the genome instantiates a generative model of the organism Trends in Genetics
- {{cite key="Hartl2025" doi="10.1016/j.tig.2025.04.002" text="Hartl et al., 2025"}} Hartl, Benedikt and Levin, Michael (2025). What does evolution make? Learning in living lineages and machines Trends in Genetics
- {{cite key="Fields2020" doi="10.1002/bies.201900228" text="Fields et al., 2020"}} Fields, Chris and Levin, Michael (2020). Scale‐Free Biology: Integrating Evolutionary and Developmental Thinking BioEssays
- {{cite key="Fields2022" doi="10.3390/e24060819" text="Fields et al., 2022"}} Fields, Chris and Levin, Michael (2022). Competency in Navigating Arbitrary Spaces as an Invariant for Analyzing Cognition in Diverse Embodiments Entropy
- {{cite key="Hartl2026Navigating" doi="10.48550/ARXIV.2601.14096" text="Hartl et al., 2026"}} Hartl, Benedikt and Pio-Lopez, Léo and Fields, Chris and Levin, Michael (2026). Remapping and navigation of an embedding space via error minimization: a fundamental organizational principle of cognition in natural and artificial systems
- {{cite key="loboLinearencodingModelExplains2014" doi="10.1098/rsif.2013.0918" pmid="24402915" text="Lobo et al."}} Lobo, Daniel and Solano, Mauricio and Bubenik, George A. and Levin, Michael (). A Linear-Encoding Model Explains the Variability of the Target Morphology in Regeneration Journal of the Royal Society, Interface
- {{cite key="daviesSyntheticMorphologyAgential2023" doi="10.1038/s44222-022-00001-9" text="Davies et al."}} Davies, Jamie A. and Levin, Michael (). Synthetic Morphology with Agential Materials Nature Reviews Bioengineering
- {{cite key="fieldsThoughtsThinkersComplementarity2025a" doi="10.1016/j.plrev.2025.01.008" pmid="39874620" text="Fields et al."}} Fields, Chris and Levin, Michael ().  Physics of Life Reviews
- {{cite key="mathewsCellularSignalingPathways2023" doi="10.1016/j.patter.2023.100737" pmid="37223267" text="Mathews et al."}} Mathews, Juanita and Chang, Alan Jaelyn and Devlin, Liam and Levin, Michael ().  Patterns
