---
title: "BraiNCA: brain-inspired neural cellular automata and applications to morphogenesis and motor control"
year: "2026"
doi: "10.1162/ISAL.a.1033"
source_format: "latex"
source_path: "levin_archive\papers\2026PioLopezBraincaBrainInspiredNeuralCellularAutomataAndApplicatLatex"
quality: "ok"
quality_reasons: ""
license: "cc-by-4.0"
license_url: "https://creativecommons.org/licenses/by/4.0/"
license_source: "unpaywall"
redistribution: "public_ok"
oa_status: "hybrid"
---

# BraiNCA: brain-inspired neural cellular automata and applications to morphogenesis and motor control


## Abstract

Most of the Neural Cellular Automata (NCAs) defined in the literature have a common theme: they are based on regular grids with a Moore neighborhood (one-hop neighbour). They don't take into account long-range connections and more complex topologies as we can find in the brain. In this paper, we introduce BraiNCA, a brain-inspired NCA with an attention layer, long-range connections and complex topology. BraiNCAs shows better results in terms of robustness and speed of learning on the two tasks compared to Vanilla NCAs establishing that incorporating attention-based message selection together with explicit long-range edges can yield more sample-efficient and damage-tolerant self-organization than purely local, grid-based update rules. These results support the hypothesis that, for tasks requiring distributed coordination over extended spatial and temporal scales, the choice of interaction topology and the ability to dynamically route information will impact the robustness and speed of learning of an NCA. More broadly, BraiNCA provides brain-inspired NCA formulation that preserves the decentralized “local update” principle while better reflecting non-local connectivity patterns, making it a promising substrate for studying collective computation under biologically-realistic network structure and evolving cognitive substrates.

Submission type: **Full Paper** Data/Code available at: https://github.com/LPioL/BraiNCA

## Introduction

NCAs extend classical cellular automata by introducing learnable, adaptive local rules, typically implemented by Artificial Neural Networks (ANNs).

They are spatially distributed computational systems where individual cells maintain internal states and coordinate through message passing with their neighbors {{cite key="mordvintsev_growing_2020" doi="10.23915/distill.00023" text="Mordvintsev et al., 2020"}} {{cite key="hartl2025neural" text="Hartl et al., 2025"}}. The collective decision-making can give rise to system-level outcomes and NCAs excel at modeling tasks like development and regeneration {{cite key="mordvintsev_growing_2020" doi="10.23915/distill.00023" text="Mordvintsev et al., 2020"}} {{cite key="pio2023scaling" text="Pio-Lopez et al., 2023"}} {{cite key="hartl2024evolutionary" text="Hartl et al., 2024"}} {{cite key="guichard2025engramnca" text="Guichard et al., 2025"}} {{cite key="10.1145/3638529.3654150" doi="10.1145/3638529.3654150" text="Bielawski et al., 2024"}} {{cite key="pande2023hierarchical" text="Pande et al., 2023"}}, aging {{cite key="pio2025aging" text="Pio-Lopez et al., 2025"}} {{cite key="cavuoti2022adversarial" doi="10.1162/isal_a_00521" text="Cavuoti et al., 2022"}}, but can also be efficiently used as robotic controllers {{cite key="hartl2025neuroevolution" text="Hartl et al., 2025"}} {{cite key="horibe2022severe" text="Horibe et al., 2022"}} {{cite key="horibe2021regenerating" text="Horibe et al., 2021"}}. Recently, they even have shown competitive results at abstraction and reasoning tasks on challenging benchmarks like the ARC corpus {{cite key="guichard2025arcnca" doi="10.48550/ARXIV.2505.08778" text="Guichard et al., 2025"}} {{cite key="xu2025neural" text="Xu et al., 2025"}}. Overall, this architecture makes the bridge between biological principles based on the multi-competency architecture {{cite key="levin2022technological" text="Levin et al., 2022"}} {{cite key="levin2023darwin" text="Levin et al., 2023"}} {{cite key="fields2022competency" text="Fields et al., 2022"}} {{cite key="dodig2022cognition" text="Dodig-Crnkovic et al., 2022"}} {{cite key="ermentrout1993cellular" text="Ermentrout et al., 1993"}}, and modern artificial intelligence {{cite key="hartl2025neural" text="Hartl et al., 2025"}}.

Historically, NCAs are a modern extension of classical cellular automata (CA) {{cite key="kari2005theory" text="Kari et al., 2005"}} in which the discrete, hand-designed local transition rule is replaced by a learnable update function, typically implemented as a small ANN shared across all cells. Like standard cellular automata, an NCA consists of many simple units arranged on a grid that update their states over discrete time steps using only local information, yet can collectively generate rich global dynamics. 
The key difference is that the update rule is optimized from data (e.g., by gradient-based learning or evolution), allowing the system to acquire adaptive local interaction policies that realize a desired macroscopic behavior such as self-assembly, morphogenesis, or robust pattern maintenance. More formally, each cell maintains a vector-valued state and updates it by applying the same parameterized function to its own state and the states of its neighbors, commonly in a Moore neighborhood on a 2D lattice {{cite key="hartl2025neural" text="Hartl et al., 2025"}}. In widely used NCA formulations, the cell state is partitioned into visible channels (for instance, RGB plus an opacity/liveness channel) and additional hidden channels that support distributed computation, memory, and coordination during iterative development from a small seed. As described above, this paradigm has shown impressive capabilities on tasks requiring robustness and generalization in open-ended, dynamic environments, biological applications and many other sub-domains of machine learning {{cite key="hartl2025neural" text="Hartl et al., 2025"}} {{cite key="guichard2025arcnca" doi="10.48550/ARXIV.2505.08778" text="Guichard et al., 2025"}} {{cite key="xu2025neural" text="Xu et al., 2025"}}.

Most of the NCA defined in the literature have a common theme: they are based on regular grids with a Moore neighborhood (one-hop neighbour). They don't take into account long-range connections and more complex topologies as we can find in the brain. Accordingly, recent extensions of CA and NCAs replace the lattice with an arbitrary interaction graph, where each node updates from its adjacency-defined neighborhood using permutation-invariant aggregation in the spirit of graph neural networks, thereby supporting non-Euclidean substrates and heterogeneous connectivity, e.g. Graph-CA, Graph-NCA and GNCAs {{cite key="grattarola2021learning" text="Grattarola et al., 2021"}} {{cite key="gala2023n" text="Gala et al., 2023"}} {{cite key="moyo2025self" text="Moyo et al., 2025"}}. This graph formulation can naturally express long-range connections (via explicit edges) and complex topologies, while retaining the same decentralized “local rule, global behavior” principle that underlies grid-based/Vanilla NCAs. Later work extended GNCA to E(n)-equivariant GNCA formulations {{cite key="gala2023n" text="Gala et al., 2023"}}, supporting more faithful interaction modeling on continuous or spatially embedded graphs. Complementary approaches incorporate a self-organizing GNCA with the interaction graph itself adaptive by learning that can reorganize edges over time, so that information flow can change as a function of the evolving node states and thereby support history-dependent computation {{cite key="moyo2025self" text="Moyo et al., 2025"}}. Another study focused on growing the graph structure itself from a seed, effectively treating morphogenesis as the construction of a computational substrate over developmental time {{cite key="barandiaran2025growing" text="Barandiaran et al., 2025"}}. While GNCAs introduces a powerful extension to NCAs by formulating them with a graph approach, they have not been compared to Vanilla NCA on biological and motor tasks nor have explored different long-range connectivity patterns to resolve these tasks.

The proponents of brain-inspired AI argue that progress will come not only from more data or computational resources but from embedding neurobiological constraints on connectivity and organization into model design (e.g., sparse, structured, and physically grounded wiring rather than unconstrained dense graphs) {{cite key="hassabis2017neuroscience" text="Hassabis et al., 2017"}} {{cite key="li2024brain" text="Li et al., 2024"}}. Brain-inspired AI seeks to incorporate organizing principles of nervous systems—where computation emerges from constrained connectivity, distributed dynamics, and continual adaptation—rather than relying solely on generic dense architectures trained end-to-end. A recurring principle is wiring economy, which frames brain networks as optimizing function under constraints on connection length and material/energy cost {{cite key="bullmore2012economy" text="Bullmore et al., 2012"}}, motivating machine architectures that explicitly regularize or constrain connectivity instead of assuming all-to-all communication. Related work in network science formalizes how sparse long-range “shortcuts” can coexist with strong local clustering (small-world structure), improving global integration without sacrificing local specialization {{cite key="watts1998collective" text="Watts et al., 1998"}}, and connectome studies further highlight hub-like “rich-club” cores that support efficient communication across modules {{cite key="van2011rich" text="Van Den Heuvel et al., 2011"}}. Another core principle is topographic organization—classically modeled by self-organizing maps that preserve neighborhood relations in learned representations {{cite key="kohonen1982self" text="Kohonen et al., 1982"}}—and grounded in somatotopic organization observed in human cortex {{cite key="penfield1937somatic" text="Penfield et al., 1937"}}, together motivating AI architectures that embed spatial/topographic inductive biases when mapping sensory or body-related variables. For learning and inference, predictive-processing theories propose hierarchical generative models in which feedback conveys predictions and feedforward pathways transmit residual errors {{cite key="rao1999predictive" text="Rao et al., 1999"}}, and the free-energy/predictive-coding framework connects these error signals to learning and perceptual phenomena at the cortical level {{cite key="friston2016activeinference" doi="10.1016/j.neubiorev.2016.06.022" text="Friston et al., 2016"}}. 

In this paper, we introduce BraiNCA, a brain-inspired NCA with an attention layer, long-range connections and non-grid-based topologies . Building on the GNCA paradigm of learned, message passing over arbitrary graphs, BraiNCA replaces purely local aggregation with attention-weighted neighborhood integration, allowing each node to dynamically select and gate information from its neighbors as a function of context. In addition, we explicitly model long-range interactions by augmenting the underlying connectivity (e.g., via multi-hop edges or explicit long-range connections), thereby enabling information flow beyond one-hop neighborhoods as in Vanilla NCAs and better matching the heterogeneous, non-local wiring patterns characteristic of brain networks. Concretely, BraiNCA maintains node-wise hidden channels to store latent state and update history, while the attention mechanism modulates both short- and long-range messages to support flexible, state-dependent coordination across the graph. We tested this architecture on a morphogenetic task and a motor task (lunar lander). BraiNCAs shows better results in terms of speed of learning for morphogenesis, and in robustness and speed of learning for the lunar lander compared to Vanilla NCAs. This establishes that incorporating attention-based message selection together with explicit long-range connectivity and new topologies can yield more sample-efficient and robust self-organization than purely local, grid-based update rules. More broadly, BraiNCA provides a brain-inspired NCA formulation that preserves the decentralized “local update” principle while better reflecting non-local connectivity patterns, making it a promising substrate for studying collective computation under biologically-realistic network structure and self-evolving cognitive substrates. 

## BraiNCA Model

A BraiNCA consists of $N$ localized cells that are distributed on---but not restricted to---an $L M$ regular grid.

Each cell $i 1,,N $ maintains a $C$-dimensional state $_i^t^C$ across contiguous timesteps $t$, and might optionally be conditioned by environmental input $_i^t$.
Formally, the extended state $_i^t=[_i^t;_i^t]^S$ concatenates cell state $_i^t$ and conditional input $_i^t$.

The local neighborhood of cell $i$ is $_i= i_ _=0^N_i$, defining a set of $N_i$ neighboring cell states $ _k^t _k_i$; $=1,,N_i$ iterates over the local neighbors of cell $i$ (typically---but not restricted to---a Moore neighborhood), $k=i_$ represents the global grid index of cell $i$'s neighbor $i_$, and $=0$ expresses cell identity $i i_0$.

Analogously, every cell $i$ aggregates state-information $ _k^^t _k^_i$ from distant neighbors $k^=i_$ from a sparse long-range neighborhood $_i= i_ _=0^L_i$, see Fig..

Cell-state updates are formally given by

 _i^t+1=f_( _k^t _k_i, _k^^t _k^_i, _t, _t)
 

and contextualize cell-states over time $t$ by aggregating local $ _k^t _k_i$, long-range $ _k^^t _k^_i$, and (optionally) system-level feedbak $_t$ and external information $_t$ via an update function $f_()$, i.e., an ANN parametrized with parameters $$.
Both local and long-range neighborhoods are aggregated via respective attention mechanisms before being jointly processed by the state update module that employs a Gated Recurrent Unit (GRU), see Fig. .

For each cell $i$ we compute the aggregated local, $_i^t$, and long-range neighborhoods, $_i^t$, at every timestep $t$ via

a_ij^t &= f_^()([_i^t;_j^t]), 
b_ij^t &= f_^()([_i^t;_j^t]), _ij^t &= (a_ij^t)_k _i(a_ik^t), 
_ij^t &= (b_ij^t)_k^ _i(b_ik^^t), _i^t &= _k _i _ik^t _k^t, 
_i^t &= _k^ _i _ik^^t _k^^t, 

where $f_^()(),f_^()():^2S ^A$ are multilayer perceptron networks (MLPs) that operate on concatenated extended state pairs $[_i^t; _j^t]^2S$ for local, $_i$, and long-range neighbors, $_i$, respectively; 
$a_ij^t$ and $b_ij^t^A$ are pair-wise attention scores,
and $_ij^t$ and $_ij^t$ are the normalized attention weights for local and long-range neighbors, respecivelty.

The extended state information $_i^t$ along-side the aggregated local and long-range neighborhoods $_i^t$ and $_i^t$ are first combined into an interaction vector $_i^t$ before being converted into the input $_i^t$ for the downstream update function:

 _i^t = f_Z(_i^t, _i^t, _i^t),
 _i^t = f_(_i^t; _t, _t).
 

$f_Z()$ denotes a generic composition operator that combines $_i^t$, $_i^t$, and $_i^t$ into $_i^t$; the specific form of $f_Z()$ is deliberately left unspecified to maintain generality, but will be defined in the examples below.
$f_()$ is an MLP that processes the interaction vector $_i^t$, and optionally puts it in context of system-level feedback $_t$ and external input $_t$. 
While $_i^t$ may act as a residual, long-range integration is achieved via concatenation or additive combination of $_i^t$ and $_i^t$, for instance. 
In contrast, a purely local (Vanilla) NCA is recovered by omitting long-range contributions.

The state update mechanism employs a GRU followed by a feedforward refinement network, $f_$, with refinement connection to yield $_i^t_i^t+1$:

 _i^t &=& f_(_i^t, _i^t-1),
 _i^t = f_(_i^t) _i^t+1 &=& _i^t + _i^t.
 

$f_()$ represents the GRU which operates on a message input $_i^t^M$ to maintain a hidden state $_i^t^C$ across time $t$, $_i^t^C$ is the refinement update, and $_i^t+1^C$ is the updated cell state.

### Task 1: Morphogenesis

#### Problem Formulation

In the morphogenesis task, a population of $N = 256$ cells arranged on a 16×16 grid must collectively organize from random initial states into a target spatial pattern. The target pattern is a smiley face consisting of three discrete cell types: background cells, face boundary cells, and facial feature cells. We chose it as is it similar to the bioelectrical prepattern we can observe during frog embryogenesis {{cite key="vandenberg2011v" text="Vandenberg et al., 2011"}} and establishing this pattern is key in (frog) development. During simulations, each cell must autonomously determine its type based solely on interactions with neighboring cells, without access to global positional information or external supervision during the self-organization process.

The task 

the system's ability to achieve robust pattern formation through purely local interactions . Success is defined as reaching 98 cellular update steps. Training consists of repeated developmental episodes, each beginning from a random initialization, with network parameters updated via gradient descent to minimize the discrepancy between achieved and target patterns.

#### Architecture Specification

For morphogenesis, each cell maintains a 

state $_i^t=(c_i,0^t, , c_i,C-1^t)$ with $C=9$; no other input is used, , and $_i^t_i^t$. The first *three* dimensions encode a probability distribution over the three cell types via softmax transformation, serving as the cell's visible phenotype. The remaining 

dimensions constitute the hidden states 

latent memory or communication channels used for coordination and computation with 

connected cells 

For both Vanilla and long-range conditions, we choose a local Moore neighborhood $$. 
For the BraiNCA, long-range connections $$ are initialized with task-based constraints. Long-range connectivity is generated using a scale-free-inspired random procedure, with Zipf-distributed hub degree capped at a maximum of six outgoing connections per hub. Both local and long-range attention maps $_ij^t$ and $b_ij^t$, Eq. (), use a two-layer MLP (64 hidden units, GELU), respectively.
For the Vanilla NCA, long-range inputs are entirely dismissed in the interaction vector $_i^t=[_i^t;_i^t]$, c.f., Eq. (), while for the long-range case we use $_i^t=[_i^t;_i^t+_i^t]$;
here, $_i^t$ and $_i^t$ are the attention-aggregated local and long-range neighborhoods defined in Eq. ().

For both Vanilla and long-range conditions, the state update mechanism $_i^t _i^t+1$ is given by Eq. (), but using their respective interaction vectors $_i^t$.
The GRU $f_()$ has $C=9$ hidden units and the refinement MLP $f_()$ has two dense layers ($C=9$ units, intermediate GELU).

The visible phenotype $_i^t$ is decoded from the first three channels of the hidden state,
$_i,^t=(c_i0^t, c_i1^t, c_i2^t)$ as

 _i^t=_k 0,1,2 _i,^t[k], 

and the cell-type probability $p(s_i^t = k)$ for $k 0,1,2 $ is

p(s_i^t = k)=(_i,^t[k])
_k'=0^2(_i,^t[k']).

#### Training Procedure

Training employs supervised learning with cross-entropy loss, $_$, computed over all visible cell types at the final timestep of each episode:

_ = -N _i=1^N _k=0^2 [s_i^ = k] p(s_i^T = k)

where $T = 35$ denotes the final timestep and $[]$ is the indicator function, i.e., $[A]=1$ if condition $A$ is true and $0$ otherwise (so only the target class contributes at each cell). Each training episode initializes all cell states by sampling from a Gaussian distribution: 
$_i^0 (0, 0.1 )$, 

where $$ is the $C C$ identity matr$T=35$ update steps, after which the loss is computed and parameters updated via backpropagation through time using the Adam optimizer with learning rate $ = 10^-3$, $_1 = 0.9$, and $_2 = 0.999$.

Training continues for up to 5,000 episodes per run, with early stopping when accuracy reaches or exceeds the 98 #### Experimental Conditions

We evaluated four architectural variants: local neighborhood size (3×3 Moore neighborhood providing 8 neighbors per cell, versus 5×5 Moore neighborhood providing 24 neighbors) and connectivity structure (Vanilla with only local connections, versus long-range augmented with additional distant connections as described in Section 2.1.3). This yields four conditions: 3×3 Vanilla, 3×3 + Long-Range, 5×5 Vanilla, and 5×5 + Long-Range connections. Each condition was trained for 50 independent runs using random seeds 42 through 91.

### Task 2: Lunar Lander

#### Problem Formulation

The Lunar Lander task requires learning a control policy for landing a spacecraft on a designated landing pad using discrete thruster commands. The environment, provided by Gymnasium LunarLander-v3, presents a control problem where an agent receives 8-dimensional observations (horizontal and vertical position, horizontal and vertical velocity, angle, angular velocity, left leg ground contact, right leg ground contact) and must select one of four discrete actions at each timestep: no operation, fire left orientation engine, fire main engine, or fire right orientation engine (NOOP/LEFT/MAIN/RIGHT).

The objective is to maximize cumulative reward over an episode, with positive rewards for approaching the landing pad and negative rewards for fuel consumption and crashes. Episodes terminate upon landing and cumulative reward has been reached or in case of crash or when the configured time limit is reached. To increase task difficulty and test robustness, we enable environmental perturbations with wind power 5.0 and turbulence power 1.5, introducing stochastic forces on the lander. Success is defined as achieving cumulative reward of at least 260 on a single evaluation episode.

#### Architecture Specification

Each cell maintains a persistent state 
$_i^t ^C=12$, and

besides updating their state $_i^t _i^t+1$, outputs a logit whether or not to fire, $_i^t=(_i,^t,_i,^t)$.
For a grid of $L M$ distributed agents to trigger one particular system level action in the context of an external environment, every cell (1) perceives the lander's state $_t$, and (2) feeds its binary activation $_i^t=(_i^t) 0, 1 $ into a majority-vote mechanism:
we compartmentalize the grid into *four* zones, associate every zone with one of the *four* actions (NOOP/LEFT/MAIN/RIGHT), and select the system-level action from cellular activations $_i,^t$ weighted over the respective zones.

 

aggregation operates over a

Moore neighborhood $_i$, and both the grid topology and layout for long-range connections $_i$ are chosen manually, see Fig. .
Attention scores $a_ij^t$ and and $b_ij^t$, defined by Eq. (), incorporate cell states $_i^t$ *and*
cell-specific previous activations $_i^t-1$ and normalized 2D positional encodings $_i$ via the extended cell state $_i^t=[_i^t;_i^t-1; _i]^S=15$.

Both attention maps $f_^()$ and $f_^()$ are two-layer MLPs (64 hidden units, GELU activation), respectively. 

We consider four different BraiNCA conditions: either a $33$ or $55$ Moore Neighborhood $_i$, with or without long-range connections $_i$, respectively; 
the case without long-range connections is again referred to as Vanilla NCA. The long-range

conditions concatenate cell state, local aggregate, and long-range contribution into 

vector
$_i^t=[_i^t; ; _i^t; ; _i^t]$, c.f., Eq. (), while the Vanilla NCA simply uses $_i^t= [_i^t; ; _i^t; _i^t=]$.

 

The full per-cell RNN input, $_i^t=[_i^t; _t; _t-1]^M$, appends observation $_t$ 
and previous global action $_t-1$, with $M=53$ in our case. 

At each NCA substep, the following sequence is applied for each cell: 
First, the GRU's transient state $_i^t$ is updated according to Eq. ().
Second, the refinement output $_i^t=f_(_i^t)$ is split into two readout heads, one implementing the state update $_i^t_i^t+1=W_C ,_i^t$ and the other one providing the per-cell action logit $_i^t=(_i,^t,_i,^t)=f_(_i^t) ^2$; $W_C$ 

is an linear 

and $f_()$

is a two-layer MLP 
. 

The learning architecture is identical across conditions; only spatial topology and
long-range wiring differ.

#### Spatial action selection

Rather than producing a single global action vector, we distribute action selection spatially across the cellular grid using four dedicated action regions (NOOP, LEFT, MAIN, RIGHT) similarly to brain regions involved in motor control. In the Vanilla configuration, the 16×16 grid ($N=256$) is partitioned into four quadrants, and each action logit is read from its corresponding quadrant. In the T-shape topology, we partitioned four distinct 8×8 quandrants too arranged in a T-shaped pattern, and each action logit is read from the corresponding zone (see Fig. ). 

This spatial distribution serves multiple purposes. First, it creates a naturally interpretable mapping between spatial patterns of neural activity and behavioral outputs, analogous to motor cortex organization in biological brains where the spatial layout of neurons reflects the spatial organization of motor outputs. Second, it introduces an inductive bias that different regions of the network may specialize for different action computations, potentially facilitating learning through functional modularity. Third, the explicit spatial-action mapping with the T-shape topology may reduce the search space for effective policies by constraining the network to explore action representations that are already aligned with the task structure. 

Action selection uses a softmax-weighted mean of the fire logit within the region/quadrant. More specifically, at each environment timestep $t$, the NCA executes $n_=3$ internal updates. After these updates, each cell $i$ produces two logits:
$_i^t=(_i,^t,_i,^t)$.
From these two logits, we compute the cell's fire probability:
$w_i^t=((_i,^t,_i,^t))_$.
For each action region $r ,,, $,
let $_r$ be the set of cells in that region. The region logit is:

L_r^t=_i_r w_i^t ,_i,^t
_i_r w_i^t+, =10^-8.

This yields four environment-action logits

^t=[L_^t,L_^t,L_^t,L_^t].

Action selection then uses a 4-way categorical policy:

(a_t=r _t) &= (^t)_r, r & ,,, .

The sampled action is mapped directly to the Gym action index
$ 0,1,2,3 ! ! ,,, $,
executed in the environment, and then rebroadcast as one-hot previous-action memory
$_t$ for the next 

#### Training Procedure

Learning employs the REINFORCE policy gradient algorithm with entropy regularization {{cite key="williams1992simple" text="Williams et al., 1992"}}. Each training episode proceeds as follows. The environment and NCA are reset to initial states (cell states initialized to zeros). At each environment step, the current observation is broadcast to all cells, the NCA executes $n_$ internal updates, action proposals are aggregated and an action is sampled from the policy distribution, and the action is executed in the environment yielding a reward and next observation. 
This continues until episode termination (landing or timeout).

The policy gradient loss is computed as:

_ = -_t=0^T (a_t _t) ,_t - _t=0^T(_t).

where $_t$ is the discounted return from timestep $t$ (optionally normalized),
$ = 0.99$, and $$ is the entropy coefficient. 
During training, Gaussian noise $ (0, 0.125)$ is added to the action logits.
Network parameters are updated with Adam (learning rate $10^-3$, weight decay $10^-4$) and gradient clipping.
Training continues for up to 10,000 episodes with early stopping when evaluation
performance reaches or exceeds the success threshold.

#### Long-Range Connectivity Variants

Unlike the morphogenesis task where long-range links are random scale-free connections, the Lunar Lander long-range connections are structured by the spatial topology of the action zones. In both topologies the connections use a patch-based scheme: a 3$$3 patch of cells is defined at the center of each motor zone (LEFT, RIGHT, MAIN; NOOP is excluded from long-range wiring), and each patch cell receives attention-weighted signals from randomly sampled cells in the patches of the other motor zones. Each source patch cell draws 6 random targets per other zone, giving 12 long-range neighbors per connected cell.

#### Experimental Conditions

We evaluated four conditions with identical learning architecture and action aggregation (Vanilla NCA, Vanilla+Long-Range, T-Shape, T-Shape+Long-Range). Each condition was trained for around $1000$ independent runs.

For both tasks, we measured success rate (proportion of runs achieving performance threshold within training budget), episodes to success (number of training episodes required to first reach threshold, computed only for successful runs), and convergence variance (standard deviation of episodes-to-success across successful runs). For Lunar Lander specifically, we also recorded best evaluation reward (maximum reward achieved on evaluation episodes during training).

## Results

### Long-range connections and size of neighborhood integration increase accuracy and speed of learning on the morphogenetic task

We evaluated convergence using survival analysis on episodes-to-success, treating unsuccessful runs as right-censored at 10,000 episodes. Across the four morphogenetic conditions (3$$3 Vanilla, 3$$3 Long-Range, 5$$5 Vanilla, and 5$$5 Long-Range), all runs reached the success criterion (100 These results demonstrate that both architectural modifications---long-range connections and larger grid sizes---contribute independently and synergistically to improved learning efficiency (see Figure ).

### Somatotopic topology increase robustness and speed of learning

 

We evaluated four NCA architectures on the LunarLander task: (1) Vanilla (baseline, $n=1300$), (2) Long-Range with quadrant-patch connections ($n=1250$), (3) T-Shape Vanilla with T-shaped topology but no long-range connections ($n=1279$), and (4) T-Shape + Long-Range, combining the T-shaped topology with quadrant-patch long-range connections ($n=1344$) (see Figure ).

Across conditions, success rates were $84.3 The higher success rates and speed of learning in the T-Shape conditions highlight the benefits of the somatotopic regionalization and topology. In all conditions, action selection is spatially aggregated, but T-Shape explicitly partitions the grid into four zones (LEFT, RIGHT, MAIN, NOOP), mirroring the spatial-functinal relationshipp with the lunar lander. This is similar to the somatotopic organization in motor cortex like spatial-functional relationships {{cite key="schieber2001constraints" text="Schieber et al., 2001"}}. This spatial specialization appears to yield more robust task performance and faster speed of learning relative to standard Vanilla, suggesting that NCA regionalization and new topologies contribute to improved learning. Interestingly on this task, the long-range connections present a negative effect on robustness and speed of learning compared to the Vanilla condition. One possible reason may be the simplicity of the patch organization of the long-range connection and future studies will explore the learning of the optimal connectivity for a BraiNCA.

We can conclude that new architectural modifications, e.g. topology with a spatial/functional organization improve robustness and learning speed.

## Discussion

In this paper, we introduce BraiNCA, an NCA model equipped with an attention layer, long-range connections, and a novel topology design. BraiNCA replaces purely local aggregation with attention-weighted neighborhood integration, allowing each node to dynamically select and gate information from its neighbors and long-range ones based on contextual relevance. Beyond this, we explicitly model long-range interactions by augmenting the underlying connectivity (e.g., through multi-hop edges or dedicated long-range connections), enabling information flow that extends beyond one-hop (Moore) neighborhoods as in Vanilla NCAs. And to further capture spatial–functional relationships reminiscent of neural architectures like in somatotopy, we introduce a new T-shaped topology that mimics structured, spatially grounded connectivity patterns for the lunar lander task. This design departs from the standard grid topology traditionally used in NCAs, offering a more expressive substrate to emulate heterogeneous and functionally specialized wiring, such as those observed in biological systems. We benchmark the BraiNCA architecture on two tasks, morphogenesis and motor control experiments. 
BraiNCAs learn faster and show improved robustness compared to Vanilla NCAs in the two tasks.

The morphogenetic experiment suggests that long-range information increases survival in development and morphogenesis. Cells benefited from long-range signalling in our framework via two mechanisms, long-range connections and increase in neighborhood integration 

 -- both found in biology:

 (i) Tunneling nanotubes (TNTs), for example, can form

 cytoplasmic bridges for long-range, directed communication and have been reported to reach distances up to 300 µm {{cite key="ariazi2017tunneling" text="Ariazi et al., 2017"}}.

(ii) Gap-junction–coupled cell networks provide a natural substrate for multi-hop propagation of ionic and small-molecule signals, allowing 
 locally sensed perturbations

to influence a larger neighborhood or distant cells. Bioelectrical networks may allow long-range communication during morphogenesis {{cite key="levin2014endogenous" text="Levin et al., 2014"}} {{cite key="levin2021bioelectric" text="Levin et al., 2021"}}.

Mechanistically, long-range information can act like a supervisory layer: it stabilizes attractor states in gene regulatory networks, coordinates timing across fields of cells, and aligns growth with target morphology. These observations motivate a view in which developmental control is implemented not only by diffusible morphogen gradients or local gradients, but also by intercellular communication architectures that can transmit state information across multiple cells/neighbors and across many different tissues. In particular, this kind of long-range coordination may be especially critical during periods of rapid proliferation or remodeling, when local noise is high and the cost of developmental error rises.

The current model imposes a fixed long-range (and multi-hop) topology, and thus puts an inductive bias on the BraiNCA model. Future work will be dedicated to employ developmental principles to ``grow'' a per-cell long-range affinity matrix across the entire multicellular grid alongside the typical cell-state updates that govern NCA dynamics. This will enable a joint development of morphology and long-range connectivity akin to a virtual organism with a plastic digital nervous system. More broadly, BraiNCA provides brain-inspired NCA formulation that preserves the decentralized “local update” principle while better reflecting non-local connectivity patterns, making it a promising substrate for studying collective computation under biologically-realistic network structure and evolving cognitive substrates.

## Acknowledgements

We thank members of the Levin Lab for helpful discussions. 
We gratefully acknowledge support for this work provided through a sponsored research agreement with Astonishing Labs and from the Templeton World Charity Foundation, Inc. (Grant ID: TWCF-2021-20606). The opinions expressed in this publication are those of the authors and do not necessarily reflect the views of the funding agencies.

## Bibliography

- {{cite key="mordvintsev_growing_2020" doi="10.23915/distill.00023" text="Mordvintsev et al., 2020"}} Alexander Mordvintsev and Ettore Randazzo and Eyvind Niklasson and Michael Levin (2020). Growing Neural Cellular Automata Distill
- {{cite key="hartl2025neural" text="Hartl et al., 2025"}} Hartl, Benedikt and Levin, Michael and Pio-Lopez, L{\'e}o (2025). Neural cellular automata: applications to biology and beyond classical AI Physics of Life Reviews
- {{cite key="pio2023scaling" text="Pio-Lopez et al., 2023"}} Pio-Lopez, L{\'e}o and Bischof, Johanna and LaPalme, Jennifer V and Levin, Michael (2023). The scaling of goals from cellular to anatomical homeostasis: an evolutionary simulation, experiment and analysis Interface Focus
- {{cite key="hartl2024evolutionary" text="Hartl et al., 2024"}} Hartl, Benedikt and Risi, Sebastian and Levin, Michael (2024). Evolutionary implications of self-assembling cybernetic materials with collective problem-solving intelligence at multiple scales Entropy
- {{cite key="guichard2025engramnca" text="Guichard et al., 2025"}} Guichard, Etienne and Reimers, Felix and Kvalsund, Mia and Lepper{\o}d, Mikkel and Nichele, Stefano (2025). Engramnca: a neural cellular automaton model of memory transfer Artificial Life Conference Proceedings 37
- {{cite key="10.1145/3638529.3654150" doi="10.1145/3638529.3654150" text="Bielawski et al., 2024"}} Bielawski, Kameron and Gaylinn, Nate and Lunn, Cameron and Motia, Kevin and Bongard, Joshua (2024). Evolving Hierarchical Neural Cellular Automata Proceedings of the Genetic and Evolutionary Computation Conference
- {{cite key="pande2023hierarchical" text="Pande et al., 2023"}} Pande, Ritu and Grattarola, Daniele (2023). Hierarchical neural cellular automata Artificial Life Conference Proceedings 35
- {{cite key="pio2025aging" text="Pio-Lopez et al., 2025"}} Pio-Lopez, L{\'e}o and Hartl, Benedikt and Levin, Michael (2025). Aging as a Loss of Goal-Directedness: An Evolutionary Simulation and Analysis Unifying Regeneration with Anatomical Rejuvenation Advanced Science
- {{cite key="cavuoti2022adversarial" doi="10.1162/isal_a_00521" text="Cavuoti et al., 2022"}} Cavuoti, Lorenzo and Sacco, Francesco and Randazzo, Ettore and Levin, Michael (2022). Adversarial Takeover of Neural Cellular Automata
- {{cite key="hartl2025neuroevolution" text="Hartl et al., 2025"}} Hartl, Benedikt and Levin, Michael and Z{\"o}ttl, Andreas (2025). Neuroevolution of decentralized decision-making in N-bead swimmers leads to scalable and robust collective locomotion Communications Physics
- {{cite key="horibe2022severe" text="Horibe et al., 2022"}} Horibe, Kazuya and Walker, Kathryn and Berg Palm, Rasmus and Sudhakaran, Shyam and Risi, Sebastian (2022). Severe damage recovery in evolving soft robots through differentiable programming Genetic Programming and Evolvable Machines
- {{cite key="horibe2021regenerating" text="Horibe et al., 2021"}} Horibe, Kazuya and Walker, Kathryn and Risi, Sebastian (2021). Regenerating soft robots through neural cellular automata European Conference on Genetic Programming (Part of EvoStar)
- {{cite key="guichard2025arcnca" doi="10.48550/ARXIV.2505.08778" text="Guichard et al., 2025"}} Guichard, Etienne and Reimers, Felix and Kvalsund, Mia and Lepperød, Mikkel and Nichele, Stefano (2025). ARC-NCA: Towards Developmental Solutions to the Abstraction and Reasoning Corpus
- {{cite key="xu2025neural" text="Xu et al., 2025"}} Xu, Kevin and Miikkulainen, Risto (2025). Neural cellular automata for arc-agi Artificial Life Conference Proceedings 37
- {{cite key="levin2022technological" text="Levin et al., 2022"}} Levin, Michael (2022). Technological approach to mind everywhere: an experimentally-grounded framework for understanding diverse bodies and minds Frontiers in systems neuroscience
- {{cite key="levin2023darwin" text="Levin et al., 2023"}} Levin, Michael (2023). Darwin’s agential materials: evolutionary implications of multiscale competency in developmental biology Cellular and Molecular Life Sciences
- {{cite key="fields2022competency" text="Fields et al., 2022"}} Fields, Chris and Levin, Michael (2022). Competency in navigating arbitrary spaces as an invariant for analyzing cognition in diverse embodiments Entropy
- {{cite key="dodig2022cognition" text="Dodig-Crnkovic et al., 2022"}} Dodig-Crnkovic, Gordana (2022). Cognition as morphological/morphogenetic embodied computation in vivo Entropy
- {{cite key="ermentrout1993cellular" text="Ermentrout et al., 1993"}} Ermentrout, G Bard and Edelstein-Keshet, Leah (1993). Cellular automata approaches to biological modeling Journal of theoretical Biology
- {{cite key="kari2005theory" text="Kari et al., 2005"}} Kari, Jarkko (2005). Theory of cellular automata: A survey Theoretical computer science
- {{cite key="grattarola2021learning" text="Grattarola et al., 2021"}} Grattarola, Daniele and Livi, Lorenzo and Alippi, Cesare (2021). Learning graph cellular automata Advances in Neural Information Processing Systems
- {{cite key="gala2023n" text="Gala et al., 2023"}} Gala, Gennaro and Grattarola, Daniele and Quaeghebeur, Erik (2023). E (n)-equivariant graph neural cellular automata arXiv preprint arXiv:2301.10497
- {{cite key="moyo2025self" text="Moyo et al., 2025"}} Moyo, Tofara and Chiurunge, Panashe and Mazusa, AI (2025). Self-Organizing Dynamic Graph Neural Cellular Automata for History-Dependent Computation
- {{cite key="barandiaran2025growing" text="Barandiaran et al., 2025"}} Barandiaran, Matias and Stovold, James (2025). Growing Reservoirs with Developmental Graph Cellular Automata Artificial Life Conference Proceedings 37
- {{cite key="hassabis2017neuroscience" text="Hassabis et al., 2017"}} Hassabis, Demis and Kumaran, Dharshan and Summerfield, Christopher and Botvinick, Matthew (2017). Neuroscience-inspired artificial intelligence Neuron
- {{cite key="li2024brain" text="Li et al., 2024"}} Li, Guoqi and Deng, Lei and Tang, Huajin and Pan, Gang and Tian, Yonghong and Roy, Kaushik and Maass, Wolfgang (2024). Brain-inspired computing: A systematic survey and future trends Proceedings of the IEEE
- {{cite key="bullmore2012economy" text="Bullmore et al., 2012"}} Bullmore, Ed and Sporns, Olaf (2012). The economy of brain network organization Nature reviews neuroscience
- {{cite key="watts1998collective" text="Watts et al., 1998"}} Watts, Duncan J and Strogatz, Steven H (1998). Collective dynamics of ‘small-world’networks nature
- {{cite key="van2011rich" text="Van Den Heuvel et al., 2011"}} Van Den Heuvel, Martijn P and Sporns, Olaf (2011). Rich-club organization of the human connectome Journal of Neuroscience
- {{cite key="kohonen1982self" text="Kohonen et al., 1982"}} Kohonen, Teuvo (1982). Self-organized formation of topologically correct feature maps Biological cybernetics
- {{cite key="penfield1937somatic" text="Penfield et al., 1937"}} Penfield, Wilder and Boldrey, Edwin (1937). Somatic motor and sensory representation in the cerebral cortex of man as studied by electrical stimulation. Brain: A journal of neurology
- {{cite key="rao1999predictive" text="Rao et al., 1999"}} Rao, Rajesh PN and Ballard, Dana H (1999). Predictive coding in the visual cortex: a functional interpretation of some extra-classical receptive-field effects Nature neuroscience
- {{cite key="friston2016activeinference" doi="10.1016/j.neubiorev.2016.06.022" text="Friston et al., 2016"}} Karl Friston and Thomas FitzGerald and Francesco Rigoli and Philipp Schwartenbeck and John O'Doherty and Giovanni Pezzulo (2016). Active inference and learning Neuroscience \& Biobehavioral Reviews
- {{cite key="vandenberg2011v" text="Vandenberg et al., 2011"}} Vandenberg, Laura N and Morrie, Ryan D and Adams, Dany Spencer (2011). V-ATPase-dependent ectodermal voltage and pH regionalization are required for craniofacial morphogenesis Developmental Dynamics
- {{cite key="williams1992simple" text="Williams et al., 1992"}} Williams, Ronald J (1992). Simple statistical gradient-following algorithms for connectionist reinforcement learning Machine learning
- {{cite key="schieber2001constraints" text="Schieber et al., 2001"}} Schieber, Marc H (2001). Constraints on somatotopic organization in the primary motor cortex Journal of neurophysiology
- {{cite key="ariazi2017tunneling" text="Ariazi et al., 2017"}} Ariazi, Jennifer and Benowitz, Andrew and De Biasi, Vern and Den Boer, Monique L and Cherqui, Stephanie and Cui, Haifeng and Douillet, Nathalie and Eugenin, Eliseo A and Favre, David and Goodman, Spencer and others (2017). Tunneling nanotubes and gap junctions--their role in long-range intercellular communication during development, health, and disease conditions Frontiers in molecular neuroscience
- {{cite key="levin2014endogenous" text="Levin et al., 2014"}} Levin, Michael (2014). Endogenous bioelectrical networks store non-genetic patterning information during development and regeneration The Journal of physiology
- {{cite key="levin2021bioelectric" text="Levin et al., 2021"}} Levin, Michael (2021). Bioelectric signaling: Reprogrammable circuits underlying embryogenesis, regeneration, and cancer Cell
