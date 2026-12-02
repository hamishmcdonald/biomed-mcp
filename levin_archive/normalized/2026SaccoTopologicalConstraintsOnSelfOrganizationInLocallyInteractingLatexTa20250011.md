---
title: "Topological constraints on self-organisation in locally interacting systems"
year: "2026"
doi: "10.1098/rsta.2025.0011"
source_format: "latex"
source_path: "levin_archive\papers\2026SaccoTopologicalConstraintsOnSelfOrganizationInLocallyInteLatex"
quality: "ok"
quality_reasons: ""
license: "cc-by-4.0"
license_url: "https://creativecommons.org/licenses/by/4.0/"
license_source: "unpaywall"
redistribution: "public_ok"
oa_status: "gold"
---

# Topological constraints on self-organisation in locally interacting systems


## Abstract

All intelligence is collective intelligence, in the sense that it is made of parts which must align with respect to system-level goals. Understanding the dynamics which facilitate or limit navigation of problem spaces by aligned parts thus impacts many fields ranging across life sciences and engineering. To that end, consider a system on the vertices of a planar graph, with pairwise interactions prescribed by the edges of the graph. Such systems can sometimes exhibit long-range order, distinguishing one phase of macroscopic behaviour from another. In networks of interacting systems we may view spontaneous ordering as a form of self-organisation, modelling neural and basal forms of cognition. Here, we discuss necessary conditions on the topology of the graph for an ordered phase to exist, with an eye towards finding constraints on the ability of a system with local interactions to maintain an ordered target state. By studying the scaling of free energy under the formation of domain walls in three model systems---the Potts model, autoregressive models, and hierarchical networks---we show how the combinatorics of interactions on a graph prevent or allow spontaneous ordering. As an application we are able to analyse why multiscale systems like those prevalent in biology are capable of organising into complex patterns, whereas rudimentary language models are challenged by long sequences of outputs.

## Introduction

Self-organisation is a fascinating phenomenon observed across diverse systems in nature and technology. In biology, self-organisation of complex structures and functions, from subcellular machinery to multicellular morphogenesis, requires alignment of parts in order to navigate a problem space toward specific adaptive ends {{cite key="couzin2007collective" text="Couzin et al., 2007"}} {{cite key="watson2011optimization" text="Watson et al., 2011"}} {{cite key="levin2019computational" text="Levin et al., 2019"}} {{cite key="kriegman2020scalable" text="Kriegman et al., 2020"}} {{cite key="watson2022design" text="Watson et al., 2022"}} {{cite key="baluvska2023cellular" text="baluvska2023cellular, 2023"}} {{cite key="miller2023revised" text="miller2023revised, 2023"}}. Dynamics of this form can be viewed as a sort of autopoietic cognition, raising interesting questions about how self-organising systems navigate through configuration space given some target morphology {{cite key="stone1997spirit" text="Stone et al., 1997"}} {{cite key="deisboeck2009collective" text="Deisboeck et al., 2009"}} {{cite key="abzhanov2017old" text="Abzhanov et al., 2017"}} {{cite key="reber2021cognition" text="reber2021cognition, 2021"}} {{cite key="lyon2021reframing" text="Lyon et al., 2021"}} {{cite key="levin2022technological" text="Levin et al., 2022"}} {{cite key="pio2023scaling" text="Pio-Lopez et al., 2023"}} {{cite key="mathews2023cellular" text="Mathews et al., 2023"}} {{cite key="levin2023bioelectric" text="Levin et al., 2023"}} {{cite key="levincollective" doi="10.7551/mitpress/14642.003.0013" text="Levin et al., 2023"}} {{cite key="lagasse2023future" text="Lagasse et al., 2023"}} {{cite key="zhang2025classical" text="Zhang et al., 2025"}}. More recently, current approaches to machine learning have involved physics-inspired models such as the Hopfield network {{cite key="hopfield1982neural" text="Hopfield et al., 1982"}} {{cite key="krotov2016dense" text="Krotov et al., 2016"}} {{cite key="demircigil2017model" text="Demircigil et al., 2017"}} and spin glasses {{cite key="castellani2005spin" text="Castellani et al., 2005"}}, and energy-based {{cite key="ranzato2006efficient" text="Ranzato et al., 2006"}} or diffusion models {{cite key="yang2023diffusion" text="Yang et al., 2023"}}. In these systems, in order to maintain a pattern out of equilibrium or produce sensible data over long time spans, there must exist a `condensed' phase with long-range order. Whilst some systems---like those prevalent in biology---demonstrate remarkable abilities to organise at large-scales, other systems that also exhibit some degree of collective intelligence---such as natural language models---have much more limited capabilities {{cite key="khandelwal-etal-2018-sharp" doi="10.18653/v1/P18-1027" text="Khandelwal et al., 2018"}} {{cite key="sun-etal-2021-long" doi="10.18653/v1/2021.emnlp-main.62" text="Sun et al., 2021"}} {{cite key="zhao2021calibrate" text="Zhao et al., 2021"}} {{cite key="malkin-etal-2022-coherence" doi="10.18653/v1/2022.acl-long.565" text="Malkin et al., 2022"}} {{cite key="kwa2025measuring" text="Kwa et al., 2025"}}. Despite this, spin systems have also been used to model cellular morphogenesis {{cite key="graner1992simulation" text="graner1992simulation, 1992"}} {{cite key="chaturvedi2005multiscale" text="Chaturvedi et al., 2005"}} {{cite key="torquato2011toward" text="Torquato et al., 2011"}} {{cite key="szabo2013cellular" text="Szab{ 'o} et al., 2013"}} {{cite key="weber2016cellular" text="Weber et al., 2016"}}, suggesting the difference goes beyond the substrate of intelligence considered. This paper is motivated by the following question: what is the functional distinction between simple language models and multicellular organisms, and can generative AI harness that property to achieve long-range order? In particular, we are interested in placing explicit thermodynamic bounds on the probability of some example systems occupying such a phase, with applications to estimating their capability to self-organise.

The question of how probable ordered configurations are as the number of elements increases is equivalent to asking about the existence of a phase transition, where the ultimate energetic constraints on the existence of an ordered phase arise from the topology of the interactions between subunits of the system. A quick argument due initially to Landau--Lifshitz shows why the one-dimensional Ising model, the prototypical spin system, has no ordered phase at any temperature; their study of scaling is the technique we will employ in this paper, so we will review it here. Recall that a thermodynamically favourable change in state is one which decreases the free energy
 [
 F = E - T S.
 ]
Suppose a domain wall of perimeter $P$ forms at an arbitrary location in the chain. Using an effective Hamiltonian, calculating the free energy of the system with zero domain walls and the system with one domain wall shows that the change in free energy scales like $-T P$, meaning that forming a domain wall is always thermodynamically favourable for sufficiently large $P$. As a result, long chains are unstable under thermal fluctuations and disorder always propagates through the chain. In the thermodynamic limit there is no spontaneous magnetisation. Ising proves this by finding the partition function and calculating the mean magnetisation analytically in his celebrated 1925 paper, but the advantage of the argument of Landau and Lifshitz is that it applies generically to phase transitions in many different sorts of one-dimensional systems (though the details prove somewhat subtle) and uses a simple scaling argument. The argument to the contrary in dimension greater than one is famously due to Peierls {{cite key="peierls1936ising" text="Peierls et al., 1936"}}, where it is shown that the change in internal energy has a factor of $P$ balancing the change in entropy. This is found by computing the number of spins an `island' interacts with---which is highly dependent on the properties of the lattice. 

The main results in this paper concern when an ordered phase can exist in a self-organising system based on its interactions. We will focus on the scaling relationship between energy and entropy as it is determined by combinatorial topology. We begin in Section by presenting our argument for a large universality class of models, and deriving necessary conditions for the existence of an ordered phase in this class. In Section we analyse the one-dimensional Potts chain as a simple model system, recovering the argument given by Landau--Lifshitz in a more general setting. Section maps autoregressive models {{cite key="box1970time" text="Box et al., 1970"}} onto this one-dimensional framework and proves their inability to maintain long-range order, with a discussion of transformers following that in Section . In Section we apply these results to multiscale systems to evaluate the possibility of order in that context, based on the hierarchies built into the topology of interaction. Finally, we discuss implications of these results and future directions in Sections and . We conclude that certain systems cannot remain ordered over long ranges for all time, and suggest this no-go theorem as a source of fitness pressure for biological phenomena like stigmergy and embodiment. The key insight of our work will be that topology is the critical factor differentiating these systems. Namely, whilst cells in the human body can coordinate and organize over vast scales, forming coherent tissues and organs, language models models struggle to maintain consistency beyond their limited context windows. This disparity stems directly from the underlying topology of interactions in these systems.

## The main argument

Consider a $k$-vertex graph with $k$-by-$k$ adjacency matrix $G$ and an $n$-ary variable on each vertex. Denote each such variable as $s_i$, indexed by $i 1, , k $. The interactions between any set of spins will be given by the Hamiltonian $H$.

A windowed Hamiltonian $H$ is a Hamiltonian in which spin-spin interactions are defined only within a finite window of interaction $$.

 Without loss of generality, we will assume that the lowest energy state of any windowed Hamiltonian is zero. We will moreover assume the existence of an upper bound to the highest energy of any possible window Hamiltonian, $E^_i E^$.

We call a sum of such effective Hamiltonians a local Hamiltonian. In particular,

A local Hamiltonian is a Hamiltonian which can be decomposed into a sum of several window Hamiltonians $H=_u H_u$, all of which have the same window length $$.

For intuition's purposes, one may notice a local Hamiltonian with window size equal to one is a discrete Markov field.

Our methodology will be given by the following prescription:

 Begin with the system in one of the ordered configurations, e.g. one of the stored patterns
 Create a domain wall
 Estimate the energy gained by the system
 Find the asymptotics of the free energy as the number of domain walls increases

Computing the change in $F$ by changing the number of domain walls requires detailed knowledge of the combinatorics of the interactions on the graph. Instead we can use the structure imposed by the windows. Namely, we have regulated the length of interactions such that we need only count the number of windows containing a domain wall. This does away with the particularities of the lattice and so can be applied to systems on very generic graphs. We will explore this in the present subsection.

The most general way to consider the interaction between the elements of our system is if the interactions are represented by a graph Hamiltonian. For simplicity we will assume that the edges of the graph are fixed in time; one can easily justify this by appealing to an adiabatic approximation where the birth or death of edges is unlikely for the timescale on which observations are made.

Let $G$ be the adjacency matrix of a graph on $k$ vertices and $$ a $k$-by-$k$ matrix. A graph Hamiltonian is the Hamiltonian of a weighted directed graph; namely a Hamiltonian which can be written as
 [
 H= G
 ]
where $$ is entry-wise multiplication and $$ has as entries the coupling strengths of the system.

We will now give a recipe for computing the scaling behaviour of energy and entropy for a graph Hamiltonian system. For the sake of simplicity we will work with square planar embeddings of graphs (grid-like lattices) in the present paper. In these cases a domain wall and its perimeter can be easily defined (Figure ).

Let $H$ be a graph Hamiltonian and $P$ be the perimeter length of a domain wall. As the perimeter length increases, the number of possible configurations of domain barriers increases, increasing the entropy of the system $ S$. We say that the entropy gained scales as $f_S$ if

 S=O(f_S(P)).

We give a similar definition for energy scaling: as the perimeter length increases, the upper and lower bounds of the energy gained scale as $O(f_E^(P))$ and $O(f_E^(P))$ respectively. If $f_E^=f_E^ f_E$ we say that the energy gained scales as $f_E$, that is, $ E=O(f_E(P))$.

If we can estimate how the energy and entropy scale, we can verify the existence or non-existence of an ordered phase without knowing the exact formulae for $E(P)$ and $S(P)$, only considering how they scale as $P $.

If $O(f_S)=O(f_E)$ then there exists an ordered phase.

Suppose $O(f)=O(f_S)=O(f_E)$. Then the change in free energy is

 F= E -T S=_P O(f(P))-TO(f(P))

If we now take $T$ to zero, the change in free energy becomes increasingly positive. As such, the creation of a domain wall is unfavourable.

In this way we can rule out details of the system that could complicate the combinatorics---for example, the number of stored patterns. Let 
 [
 = (, s_-1, s_0, s_1, )
 ]
denote a ground state of the system. One may think of this state as a stored pattern or morphogenetic configuration. When there is a ground state degeneracy---that is, multiple states with zero energy exist, for instance, if a Hopfield model has $m > 1$ stored patterns---they will be enumerated as 
 [
^ = (,s^_-1,s^_0,s^_1,), 1 < m.
 ]
We can show that the number of such patterns affects neither the scaling of the entropy nor energy.

Let $H=_u H_u$. If there exist two energies $E^, E^$ which are the greatest and least non-zero energy levels of all the windowed Hamiltonians $H_u$ respectively, then at thermal equilibrium, the ability to converge to an ordered phase is independent of energy levels and window sizes.

For any $H_u$ let $_1$ the size of the smallest window and $_2$ that of the largest. The energy gained from the creation of a domain wall is bounded by

_1 P E^ E _2 PE^.

In both cases we have $E = O(P)$ so that the asymptotics of the system depend only on the perimeter length.

Let $H$ be a graph Hamiltonian with $m>1$ stored patterns. At thermal equilibrium, the ability to converge to an ordered phase is independent of $m$.

Let $B(P)$ be the number of possible configurations of domain barriers with perimeter $P$. The change in entropy due to the creation of a domain barrier can always be written as
 [
 S= = B(P) + (m-1).
 ]
In the thermodynamic limit, the term proportional to the number of barriers increases, whilst the term proportional to the number of patterns stored stays constant. As such its contribution can be ignored. 

Since neither the shape nor number of stored patterns affect the thermodynamics of the problem, and neither does the size of the interaction window, we reduce our analysis to the nearest-neighbour Ising model. Our main technical result is the following topological equivalence theorem:

All local Hamiltonians on lattices with the same combinatorial structure have asymptotically equivalent free energies.

We will show we can approximate any $H$ with the Hamiltonian of some arbitrary other model in such a way that their asymptotics are equivalent, implying that in the thermodynamic limit, the Peierls argument depends only on the perimeter length in the approximate system. Let $H = _u H_u$ be a local Hamiltonian on a planar graph $G$ with any spin $i$ coupled to $_i$ other spins. Let $H_0$ be the Hamiltonian of an arbitrary system. One knows by the Bogoliubov inequality {{cite key="notes" text="Sakthivadivel et al., 2022"}} that 
 [
F F_0 + H - H_0 _0
 ]
and therefore that if $H$ and $H_0$ are asymptotically equivalent then $F F_0$. As the perimeter length increases we have $E = O(P)$ and $E_0 = O(P_0)$ by Lemma . If the combinatorics of the lattices are the same---namely, if the set of $_i$ is equal on both lattices---then we can take $P = P_0$. The change in the energy is computed by the Hamiltonian of the new configuration, implying $H - H_0 0$. By Lemma , the probability of any disorder occurring is asymptotically the same in both systems, so that the change in free energies is also asymptotically equivalent. The claim follows.

 The *capacity* for self-organisation in any system on a graph $G$---that is, the existence or non-existence of a phase transition---is equivalent to that of a nearest-neighbour Ising model on the same graph, with
 [
 H_0 = -J _i,j s_i s_j
 ]
 and two stored patterns 
 
 ^1 = (1, 1, 1, , 1) ^2 = (-1, -1, -1, , -1).
 

An important remark is that we do not claim the phase transitions are the same. Naturally they will differ in general, for instance if there are more stored patterns in one system than the other. It is the existence of a phase transition from the topology of the lattice which we study.

## Stored patterns in the windowed Potts model

With this in hand, we can study our first model system: the one-dimensional Potts model. The Potts model is a variant of the Ising model whose state vectors are richer than simply binary numbers. In particular, one can encode data in a Potts chain by choosing different spin configurations, recalling the discussion in the Introduction. It is a suitable model to describe stored images or other configurations of multiply-valued variables. 

Let $n$ be a finite positive number. A Potts chain $$ is a $$-indexed set of $n$-ary integer symbols; that is, a chain of spins $s_i$ indexed by $i $, where each $s_i$ can assume any integer value in $ 1, , n $. 

It follows from Theorem that it is sufficient to consider the scaling of $$ to establish the existence of an ordered phase. In the same fashion of Landau--Lifshitz, it can be shown that local Hamiltonians in dimension one do not converge to a prescribed ordered state, since the formation of a domain wall always `interrupts' the pattern.

Let $H$ be a one-dimensional local Hamiltonian with $m > 1$ stored patterns. At non-zero temperature the formation of a domain wall is thermodynamically favourable. 

Suppose that our Potts chain starts out in the first ground state or pattern, $ = ^1$. If
 [
 F = E - T S < 0,
 ]
so that the free energy of the system decreases upon the formation of a domain barrier, then the formation of a domain barrier is thermodynamically favourable. It is immediate that any differs from some other by at least one change in spin. In a sequence of length $L$ there are $L-1$ possible places where a domain wall can appear, and at each such place we may obtain one of the $m-1$ other patterns saved. As such the change in entropy of the system is
 [
 S = [(m-1)(L-1)].
 ]
Upon the formation of a domain barrier, the windowed Hamiltonians that intersect it will have non-zero, positive energy. By assumption the energy is bounded, and no more than $$ windows can be affected by a domain wall, from which we obtain
 [
 0 E E^.
 ]
The change in free energy is 
 [
 F E^ - T [(m-1)(L-1)].
 ]
Assume $T > 0$. As $L$ increases, the right hand side of the equation eventually becomes negative.

## Autoregressive models

We begin this section by recalling in Figure the motivation stated in the introduction: contrasting the generation of textual features with the generation of morphological features, we would like to understand how the self-organising nature of text is constrained by the topology of the interactions between subunits generating that text. 

We will now discuss a similar result as the one in the previous subsection, for autoregressive models. An autoregressive model is formed when values of a sequence are regressed against previous values of that sequence. Here it will be defined as an estimator of some conditional probability distribution; namely, that of a sequence of observations of some data at step $i$, given a history of observations until $i-1$.

Let $ s_1,, s_i-1 $ be a random $n$-ary sequence of length $i-1$. Given a window (also called context) of length $$, an order $$ autoregressive model computes 
 [
P(s_i s_i-1, s_i - )
 ]
as a probability vector over $ 1, , n $ by generating samples of $s_i$ according to some random process on window states.

Such a function is called an $()$ model in particular. As shorthand we will denote the estimator whose output is $v$ when given a sequence $ s_i-1, s_i - $ as $M$: 
 [
v M(s_i s_i-1, s_i - ).
 ]
The function $M$ has the type of a conditional probability distribution. We further write
 [
P(s_i = c) = M(s_i = c s_i-1, s_i - )
 ]
for the $c$-th component of $v$.

To fit this in the discussion of patterns and long-range order in spin chains, we find the following theorem useful. We will set the convention that if $u - < 1$ then the window is empty at that index, and that conditioning on the empty set is the same as taking unconditional probability.

 
 A unique local Hamiltonian with window length $$ can be associated to any $()$ model.

 
 Let $M$ be our autoregressive model, and $s_i-1,,s_i-$ our input sequence. The probability that the next observed spin in the sequence is equal to $c$ is
 [
 P(s_i = c) = M(s_i = c s_i-1, s_i - ).
 ]
 Suppose we assign an energy to each possible $c$ with a scalar function $E 1, , n $ and constant weight $ 0$, such that
 [
 E_c = - P(s_i = c) + c 1 n .
 ]
 Set the constant in such a way that the lowest energy state has energy equal to zero. Now define a windowed Hamiltonian
 [
 H_u(s_u) = - M(s_u|s_u-1,,s_u - )+
 ]
 for any $u$ in $ 1, , i $ so that the probability of any $u$-th token occurring before $i$ is conditioned on the window preceding it. The full local Hamiltonian is the sum 
 [
 H=_u H_u(s_u)
 ]
 in an obvious way.
 

By Theorem , the generation of samples by an autoregressive model can now be seen as sampling from a Boltzmann distribution over sequences.

We close this subsection with the following conclusion. The free energy can be calculated by $F = E - ^-1 S$ as usual. By Theorem , autoregressive models are one-dimensional systems described by a local Hamiltonian. The following corollary is then a consequence of the scaling argument in Theorem . 

 For any finite $$, an autoregressive model is unable to converge to a single stored pattern. 

## Transformers and attention

An interesting question to ask is what these results imply for the organisational capabilities, and hence intelligence, of large language models. Most state-of-the-art language models of today are decoder-only transformer architectures (see e.g. {{cite key="lin2022survey" text="Lin et al., 2022"}}), meaning that to predict the next word (or token) they perform autoregression on all the previous elements of text---in other words, they are autoregressive at inference-time. Indeed, transformers can be described as spin collectives {{cite key="ramsauer2020hopfield" text="Ramsauer et al., 2021"}} {{cite key="millidge2022universal" text="Millidge et al., 2022"}} {{cite key="krotov2023new" text="Krotov et al., 2023"}}, with training dynamics under asynchronous updates behaving like a spin chain evolving under Glauber dynamics and text generation being sampling from the corresponding equilibrium distribution, just as we have modelled autoregression by a spin chain here. A consequence of the results in is a fundamental limitation on the coherence of a simple version of a large language model for long sequences of outputs---and hence an explanation for limitations observed in papers such as {{cite key="kwa2025measuring" text="Kwa et al., 2025"}}.

 Causally-masked attention in a decoder-only model has no ordered phase. 

 Let $s ^k$ be the configuration of the network, $X$ a matrix of $m$ stored patterns $(^1, , ^m)$ with any $(X)_ = ^ = (s_1, , s_k)$ and $X_i = ^_i = s_i$, and $$ a constant scalar. Now $X$ is a $k$-by-$m$ matrix of $n$-ary variables. One knows (see e.g. {{cite key="ramsauer2020hopfield" text="Ramsauer et al., 2021"}}) the standard attention algorithm with the identity matrix for weights is a modern Hopfield network with an exponential potential function {{cite key="demircigil2017model" text="Demircigil et al., 2017"}}. The asynchronous updates maximise the probability of a Gibbs distribution, where the energy $ E(s)$ of a configuration, $- P(s) + $, is
 
 - &(_=1^m ( _i=1^k X_i s_i)) + 2_i=1^k s_is_i &+ m + 2(_ | X_ |)^2.
 
 With a causally-masked positional encoding from $i-$ to $i$, the expression at $i$ with context length $$ becomes
 
 - &(_=1^m ( _j=i-^i X_j s_j)) + 2_j=i-^i s_js_j &+ m + 2(_ | X_ |)^2.
 
 This can easily be seen as an expression for a local Hamiltonian in a particular $()$ model; it follows from Theorem that we can apply Theorem to the transformer, completing the proof of the statement. 

For simplicity we have used no mapping in an associative space, however the result generalises readily to those cases by the results in {{cite key="ramsauer2020hopfield" text="Ramsauer et al., 2021"}}. 

More sophisticated large language models employ multi-headed attention algorithms {{cite key="vaswani2017attention" text="Vaswani et al., 2017"}}, where different attention heads in the decoder are attenuated to different classes of relationship. However, even in attention with heads for long-range dependencies, a maximum context length is imposed as a hyperparameter for reasons of computational cost (see e.g. the implementations in the review {{cite key="phuong2022formal" text="Phuong et al., 2022"}}). Whilst the algorithm itself is more sophisticated, and allows better performance when applied to two-dimensional data ( e.g. images), the coherence of a sequence of text is constrained by context length, which is a realistic and necessary-to-consider constraint given hardware. This limitation is shown empirically by the fact that the length of tasks which modern large language models are able to perform is still finite {{cite key="kwa2025measuring" text="Kwa et al., 2025"}}, despite engineering pushing this limit further and further.

More discussion on this will be given at the end of .

## Large hierarchical systems on graphs

In many systems of interest there are hierarchical interactions, i.e. effective interactions between subgraphs. Many multiscale systems in biology and physics exhibit complex patterns consisting of pockets of regularity assembled into structures with global irregularity, such as tissues with different morphogenetic features assembled out of their constituent cells {{cite key="thomson1988morphogenesis" text="Thomson et al., 1988"}} {{cite key="engler2009multiscale" text="Engler et al., 2009"}} {{cite key="levin2012morphogenetic" text="Levin et al., 2012"}} {{cite key="chan2017coordination" text="Chan et al., 2017"}} {{cite key="kuchling2020morphogenesis" text="Kuchling et al., 2020"}} {{cite key="mcmillen2024collective" text="McMillen et al., 2024"}}, functional networks in the brain consisting of regions specialised to process certain sorts of information {{cite key="balduzzi2008integrated" text="Balduzzi et al., 2008"}} {{cite key="kanwisher2010functional" text="Kanwisher et al., 2010"}} {{cite key="johnson2011interactive" text="Johnson et al., 2011"}} {{cite key="ramstead2021neural" text="Ramstead et al., 2021"}}, and self-assembling molecules in active matter situations {{cite key="sanchez2012spontaneous" text="Sanchez et al., 2012"}} {{cite key="haxton2013hierarchical" text="Haxton et al., 2013"}} {{cite key="whitelam2015hierarchical" text="Whitelam et al., 2015"}} {{cite key="doncom2017dispersity" text="Doncom et al., 2017"}} {{cite key="mcgivern2020active" text="McGivern et al., 2020"}}. In this section we will investigate the interplay between the scaling of free energy at one level of a hierarchy and that of another, when the topology of the graph organises those levels meaningfully, to quantify when such patterns are possible. We will complement the results in previous sections by showing that systems lacking hierarchical structure may be limited in their ability to form complex patterns.

Recall that a clique is a (non-empty) complete induced subgraph. Suppose there exist $ > 1$ independent cliques in $G$, with $n_1, , n_$ vertices respectively, and each $n_i > 2$. There will be a macrostate associated to each clique giving the magnetisation of that subgraph. We will argue that there are ways for local order but global disorder to exist in systems with cliques. Since the effective behaviour of the system, i.e. the properties of the cliques, is often a meaningful experimental variable (and hence a useful macrostate), this says organising a system hierarchically can create interesting order phenomena. In particular, we want to show there can exist `hierarchical behaviours', where each clique individually is a coherent phase, but that phase varies from clique to clique.

For brevity, and without loss of generality, we will assume the coupling constants $J$ are uniform across the graph. We will need the following observation before we prove our main theorem in this section. Recall that Boltzmann's formula $S = k W$ denotes by $W$ the multiplicity of a macrostate. A clique is positively (negatively) magnetised if all spins in the clique have value $+1$ ($-1$). We will begin with $$ positively magnetised cliques. If the number (denote it $r$) of `flipped' ( i.e. uniformly changed) cliques is a macrostate, then the multiplicity is the number of ways to arrange $r$ distinguished cliques out of the total $$ cliques. As such, we have 
 [
S = k r.
 ]

 Take any of the $$ cliques. There exist parameter regimes where individual cliques may change from positive to negative magnetisation. For that temperature, take any individual $n_i$-clique and consider a spin within it. If the coupling of every spin in the clique is greater than $2 n_i$ then the clique remains uniformly magnetised.

Flipping $r$ cliques from positive to negative magnetisation takes an energy of $_=1^r 2Jn_i_$ where $$ indexes cliques flipped, and has an entropy of the logarithm of $$ choose $r$. The full change in free energy is 
 [
 F = _=1^r 2Jn_i_ - Tr!( - r)!
 ]
so that the scaling behaviour of $r$ flips is 
 [
 F O(r) - TO(r - r r + r),
 ]
where we have obtained the approximation of the entropy from $ r ^r / r!$ and Stirling's formula. Clearly if (up to some constant)
 [
T > - r + 1
 ]
then $ F < 0$. Hence there exist temperatures for which it is favourable for some number $r$ of entire cliques to change. Fix such a $T$. Within an $n_i$-clique there are $n_i$ ways to flip a single spin. This takes energy $2J$. If we have $2J > T n_i$, then there is no domain wall within the clique.

By minding constants in the $O(r)$ terms above we show the hypothesis can be attained---namely, that there exist values of $T$ for which the inequality is satisfied.

 Let $n_$ be an integer greater than zero denoting the number of vertices in the largest clique. There exists a non-empty critical temperature range of hierarchical behaviour.

 From the theorem above we have 
 [
 n_i > T > 2J _=1^r n_i_ r - r r + r.
 ]
 We also know that 
 [
 r n_ _=1^r n_i_
 ]
 and
 [
 n_i n_,
 ]
 so it suffices to take 
 [
 n_ > T > 2J r n_r - r r + r.
 ] 
 It follows that
 [
 n_ > T > - r + 1 n_.
 ]
 Since the upper bound is a strictly decreasing function of $n_$ with a singularity at one, and the lower bound is a linear function of $n_$, they intersect for some sufficiently small slope, before which the inequality is satisfied. We conclude that there exist $, r$ for which the set of satisfactory $T$ is non-empty. In particular, this occurs whenever
 [
 r > n_^n_e.
 ]

By looking at the effective behaviour of the graph we consider the statistical properties of cliques to be like those of individual spins. When those cliques themselves form cliques, we have complete induced subgraphs on an effective graph and can make this argument again (see Figure for an example of what is meant).

This section demonstrates that whenever we have cliques at some level, there can be interesting hybridised behaviours where local order may exist but the system may be globally disordered. This recapitulates observations of multiscale phenomena in biology and physics, where for some parameter regimes there is coherence at one level ( e.g. the tissues constituting an individual organ) and non-uniformity at another ( e.g. the differing organs in a body). It also shows that there can be order within a window of a transformer---if the attention heads have the right relationships---but is consistent with a lack of global coherence for all spins. 

## Applications and limitations

There are a number of compelling applications and important limitations of these results; we will discuss them here. 

Whilst a simplification, the fixed window models the practical context length limitations that real systems face. As the context increases, it becomes computationally infeasible to predict the next token---and only the last few words are fed as input to the model. Intuitively, this leads the model to completely forget what is left outside of its input window, placing constraints on how coherent the model is able to be over long periods of time. This will be a useful observation in . On the other hand, we have neglected to consider newly emerging strategies for expanding context or making the context window dynamic, such as those highlighted in {{cite key="wang2024beyond" text="Wang et al., 2024"}}. We hope to study these in the future. 

Theorem is best applicable to systems falling under the Landau theory of equilibrium phase transitions. Many interesting non-equilibrium systems fall outside this regime, suggesting future directions which generalise these results to the kind of non-equilibrium free energies considered in stochastic thermodynamics {{cite key="qian2001relative" text="Qian et al., 2001"}} {{cite key="seifert2012stochastic" text="Seifert et al., 2012"}} {{cite key="hohenberg2015introduction" text="Hohenberg et al., 2015"}} {{cite key="seifert2018stochastic" text="Seifert et al., 2018"}} {{cite key="lucarini2020response" text="Lucarini et al., 2020"}} {{cite key="zakine2023minimum" text="Zakine et al., 2023"}}. However, in certain situations the same scaling relationships are respected and simply become dynamic in time or localised in space {{cite key="hohenberg1977theory" text="Hohenberg et al., 1977"}} {{cite key="marro2005nonequilibrium" text="Marro et al., 2005"}}, meaning the results generalise readily to those cases. At criticality and out-of-equilibrium, finite-size effects become relevant to the computations of critical exponents {{cite key="notes" text="Sakthivadivel et al., 2022"}}, but not to reasoning about the existence of phase transitions. Similarly, uniformity in coupling strength (as in Theorem ) and window length (as in Theorem ) can be assumed when studying asymptotics, since the only quantities of interest are the upper and lower bounds on the change in energy (as in Lemma ).

## Conclusions and future directions

In this paper, we have developed a scaling argument extending Peierls' argument, which can be used to reason about the possibility of spontaneous order in systems with local interactions.

Biological systems are known to exploit the complex, hierarchical structures formed by cells in multicellular organisms to enable self-organisation and problem-solving in anatomical, physiological, and gene expression spaces, as well as the three-dimensional space of conventional behaviour and linguistics {{cite key="fields2022competency" text="Fields et al., 2022"}} {{cite key="levin2023darwin" text="Levin et al., 2023"}}. Many recent discussions have focussed on the similarities and differences in the dynamics that allow evolved, engineered, and hybrid systems to bind their parts towards efficient navigation to large-scale goals---a capability which is ultimately a defining feature of ``life'' {{cite key="mcshea2013machine" text="McShea et al., 2013"}} {{cite key="bongard2021living" text="Bongard et al., 2021"}} {{cite key="watson2022design" text="Watson et al., 2022"}} {{cite key="barwich2024rage" text="Barwich et al., 2024"}} {{cite key="zhang2025classical" text="Zhang et al., 2025"}}. 

In stark contrast, we have demonstrated that current natural language processing algorithms lack the necessary topology for self-organisation. This limitation explains their inability to generate long and coherent text that matches the complexity and consistency of biological systems. The key insight of our results is that topology is the critical factor differentiating these systems. Whilst cells in the human body can coordinate and organise over large scales, forming coherent tissues and organs, language models struggle to maintain consistency beyond their limited context windows. This disparity stems directly from the underlying topology of interactions in these systems.

By understanding the crucial role of topology in enabling self-organisation, we can begin to envision new architectures for natural language processing and biologically-inspired computing that might better emulate the self-organising capabilities of biological systems. The inability for autoregressive large language models to maintain states of long-range order resembles the tangential speech or derailment in formal thought disorder, such as that found in schizophrenia and other forms of psychosis {{cite key="kircher2018formal" text="Kircher et al., 2018"}}, lending a complementary aspect to the `hallucinations' seen in current large language models. Proposed therapeutic approaches to formal thought disorder involve refining the articulated thought in conversation or written ( i.e. diagrammatic) form under the guidance of a psychotherapist {{cite key="palmier2017cognitive" text="Palmier-Claus et al., 2017"}}, suggesting that interacting with an environment is a way to enforce coherence of information. This further suggests that an embodied world model, extending the system in space and time by its interactions with an environment, can be leveraged to maintain coherence. We hypothesise this explains why stigmergy and other forms of extracellular signalling arise in biological systems, which is known to enhance the ability for a collective system to order itself {{cite key="theraulaz1999brief" text="Theraulaz et al., 1999"}} {{cite key="marsh2008stigmergic" text="Marsh et al., 2008"}} {{cite key="giuggioli2013stigmergy" text="Giuggioli et al., 2013"}} {{cite key="gloag2015bacterial" text="Gloag et al., 2015"}} {{cite key="heylighen2016stigmergy" text="Heylighen et al., 2016"}} {{cite key="sims2023stigmergic" text="Sims et al., 2023"}} and has been used in robot design and control for this feature {{cite key="holland1999stigmergy" text="Holland et al., 1999"}} {{cite key="valckenaers2007mas" text="Valckenaers et al., 2007"}} {{cite key="boldini2024stigmergy" text="Boldini et al., 2024"}}. Indeed, human brains are also unable to maintain the coherence of generated text past certain lengths of time due to energy constraints on neural processing, but have tools to cope with this, such as memory aids and cues in the environment. 

Throughout we have assumed that the free energy is minimised. For some systems the equilibration time is sufficiently long that in the interest of practicality one would be interested in relaxing this assumption---for example, when the energy landscape is very rugged. One calls such systems spin-glasses {{cite key="castellani2005spin" text="Castellani et al., 2005"}}.

Studying the phase transitions of glassy systems can be challenging even for relatively simple glasses, such as Hopfield networks {{cite key="amit1987statistical" text="Amit et al., 1987"}} {{cite key="mezard2017mean" text="M{ 'e}zard et al., 2017"}} or the Edwards--Anderson model {{cite key="edwards1975theory" text="Edwards et al., 1975"}}. In forthcoming work we will give similar estimates constraining the existence of phases with frozen disorder by the topology of the underlying lattice.

## Bibliography

- {{cite key="couzin2007collective" text="Couzin et al., 2007"}} Couzin, Iain D (2007). Collective minds Nature
- {{cite key="watson2011optimization" text="Watson et al., 2011"}} Watson, Richard A and Buckley, Christopher L and Mills, Rob (2011). Optimization in ``self-modeling'' complex adaptive systems Complexity
- {{cite key="levin2019computational" text="Levin et al., 2019"}} Levin, Michael (2019). The computational boundary of a ``self'': Developmental bioelectricity drives multicellularity and scale-free cognition Frontiers in Psychology
- {{cite key="kriegman2020scalable" text="Kriegman et al., 2020"}} Kriegman, Sam and Blackiston, Douglas and Levin, Michael and Bongard, Josh (2020). A scalable pipeline for designing reconfigurable organisms Proceedings of the National Academy of Sciences
- {{cite key="watson2022design" text="Watson et al., 2022"}} Watson, Richard A and Levin, Michael and Buckley, Christopher L (2022). Design for an individual: Connectionist approaches to the evolutionary transitions in individuality Frontiers in Ecology and Evolution
- {{cite key="baluvska2023cellular" text="baluvska2023cellular, 2023"}}  (2023). Cellular and evolutionary perspectives on organismal cognition: From unicellular to multicellular organisms Biological Journal of the Linnean Society
- {{cite key="miller2023revised" text="miller2023revised, 2023"}}  (2023). A revised central dogma for the 21st century: All biology is cognitive information processing Progress in Biophysics and Molecular Biology
- {{cite key="stone1997spirit" text="Stone et al., 1997"}} Stone, Jonathon R (1997). The spirit of {D'A}rcy {T}hompson dwells in empirical morphospace Mathematical Biosciences
- {{cite key="deisboeck2009collective" text="Deisboeck et al., 2009"}} Deisboeck, Thomas S and Couzin, Iain D (2009). Collective behavior in cancer cell populations Bioessays
- {{cite key="abzhanov2017old" text="Abzhanov et al., 2017"}} Abzhanov, Arhat (2017). The old and new faces of morphology: The legacy of {D'A}rcy {T}hompson's `theory of transformations' and `laws of growth' Development
- {{cite key="reber2021cognition" text="reber2021cognition, 2021"}}  (2021). Cognition in some surprising places Biochemical and Biophysical Research Communications
- {{cite key="lyon2021reframing" text="Lyon et al., 2021"}} Lyon, Pamela and Keijzer, Fred and Arendt, Detlev and Levin, Michael (2021). Reframing cognition: Getting down to biological basics Philosophical Transactions of the Royal Society B
- {{cite key="levin2022technological" text="Levin et al., 2022"}} Levin, Michael (2022). Technological approach to mind everywhere: An experimentally-grounded framework for understanding diverse bodies and minds Frontiers in Systems Neuroscience
- {{cite key="pio2023scaling" text="Pio-Lopez et al., 2023"}} Pio-Lopez, L{\'e}o and Bischof, Johanna and LaPalme, Jennifer V and Levin, Michael (2023). The scaling of goals from cellular to anatomical homeostasis: An evolutionary simulation, experiment and analysis Interface Focus
- {{cite key="mathews2023cellular" text="Mathews et al., 2023"}} Mathews, Juanita and Chang, Alan Jaelyn and Devlin, Liam and Levin, Michael (2023). Cellular signaling pathways as plastic, proto-cognitive systems: Implications for biomedicine Patterns
- {{cite key="levin2023bioelectric" text="Levin et al., 2023"}} Levin, Michael (2023). Bioelectric networks: The cognitive glue enabling evolutionary scaling from physiology to mind Animal Cognition
- {{cite key="levincollective" doi="10.7551/mitpress/14642.003.0013" text="Levin et al., 2023"}} Levin, Michael (2023). Collective Intelligence of Morphogenesis as a Teleonomic Process Evolution ``On Purpose'': Teleonomy in Living Systems
- {{cite key="lagasse2023future" text="Lagasse et al., 2023"}} Lagasse, Eric and Levin, Michael (2023). Future medicine: From molecular pathways to the collective intelligence of the body Trends in Molecular Medicine
- {{cite key="zhang2025classical" text="Zhang et al., 2025"}} Zhang, Taining and Goldstein, Adam and Levin, Michael (2025). Classical sorting algorithms as a model of morphogenesis: Self-sorting arrays reveal unexpected competencies in a minimal model of basal intelligence Adaptive Behavior
- {{cite key="hopfield1982neural" text="Hopfield et al., 1982"}} Hopfield, John J (1982). Neural networks and physical systems with emergent collective computational abilities Proceedings of the National Academy of Sciences
- {{cite key="krotov2016dense" text="Krotov et al., 2016"}} Krotov, Dmitry and Hopfield, John J (2016). Dense associative memory for pattern recognition Advances in Neural Information Processing Systems
- {{cite key="demircigil2017model" text="Demircigil et al., 2017"}} Demircigil, Mete and Heusel, Judith and L{\"o}we, Matthias and Upgang, Sven and Vermet, Franck (2017). On a model of associative memory with huge storage capacity Journal of Statistical Physics
- {{cite key="castellani2005spin" text="Castellani et al., 2005"}} Castellani, Tommaso and Cavagna, Andrea (2005). Spin-glass theory for pedestrians Journal of Statistical Mechanics: Theory and Experiment
- {{cite key="ranzato2006efficient" text="Ranzato et al., 2006"}} Ranzato, Marc'Aurelio and Poultney, Christopher and Chopra, Sumit and Le Cun, Yann (2006). Efficient learning of sparse representations with an energy-based model Advances in Neural Information Processing Systems
- {{cite key="yang2023diffusion" text="Yang et al., 2023"}} Yang, Ling and Zhang, Zhilong and Song, Yang and Hong, Shenda and Xu, Runsheng and Zhao, Yue and Zhang, Wentao and Cui, Bin and Yang, Ming-Hsuan (2023). Diffusion models: A comprehensive survey of methods and applications ACM Computing Surveys
- {{cite key="khandelwal-etal-2018-sharp" doi="10.18653/v1/P18-1027" text="Khandelwal et al., 2018"}} Khandelwal, Urvashi and
 He, He and
 Qi, Peng and
 Jurafsky, Dan (2018). Sharp Nearby, Fuzzy Far Away: How Neural Language Models Use Context Proceedings of the 56th Annual Meeting of the Association for Computational Linguistics
- {{cite key="sun-etal-2021-long" doi="10.18653/v1/2021.emnlp-main.62" text="Sun et al., 2021"}} Sun, Simeng and
 Krishna, Kalpesh and
 Mattarella-Micke, Andrew and
 Iyyer, Mohit (2021). Do Long-Range Language Models Actually Use Long-Range Context? Proceedings of the 2021 Conference on Empirical Methods in Natural Language Processing
- {{cite key="zhao2021calibrate" text="Zhao et al., 2021"}} Zhao, Zihao and Wallace, Eric and Feng, Shi and Klein, Dan and Singh, Sameer (2021). Calibrate before use: Improving few-shot performance of language models International Conference on Machine Learning
- {{cite key="malkin-etal-2022-coherence" doi="10.18653/v1/2022.acl-long.565" text="Malkin et al., 2022"}} Malkin, Nikolay and
 Wang, Zhen and
 Jojic, Nebojsa (2022). Coherence boosting: When your pretrained language model is not paying enough attention Proceedings of the 60th Annual Meeting of the Association for Computational Linguistics
- {{cite key="kwa2025measuring" text="Kwa et al., 2025"}} Kwa, Thomas and West, Ben and Becker, Joel and Deng, Amy and Garcia, Katharyn and Hasin, Max and Jawhar, Sami and Kinniment, Megan and Rush, Nate and Von Arx, Sydney and others (2025). Measuring {AI} ability to complete long tasks
- {{cite key="graner1992simulation" text="graner1992simulation, 1992"}}  (1992). Simulation of biological cell sorting using a two-dimensional extended {P}otts model Physical Review Letters
- {{cite key="chaturvedi2005multiscale" text="Chaturvedi et al., 2005"}} Chaturvedi, Rajiv and Huang, Chengbang and Kazmierczak, Bogdan and Schneider, T and Izaguirre, Jesus A and Glimm, Tilmann and Hentschel, H George E and Glazier, J A and Newman, S A and Alber, M S (2005). On multiscale approaches to three-dimensional modelling of morphogenesis Journal of the Royal Society Interface
- {{cite key="torquato2011toward" text="Torquato et al., 2011"}} Torquato, Salvatore (2011). Toward an {I}sing model of cancer and beyond Physical Biology
- {{cite key="szabo2013cellular" text="Szab{\'o} et al., 2013"}} Szab{\'o}, Andr{\'a}s and Merks, Roeland M H (2013). Cellular {P}otts modeling of tumor growth, tumor invasion, and tumor evolution Frontiers in oncology
- {{cite key="weber2016cellular" text="Weber et al., 2016"}} Weber, Marc and Buceta, Javier (2016). The cellular {I}sing model: A framework for phase transitions in multicellular environments Journal of The Royal Society Interface
- {{cite key="peierls1936ising" text="Peierls et al., 1936"}} Peierls, Rudolf E (1936). On {I}sing's model of ferromagnetism Mathematical Proceedings of the Cambridge Philosophical Society
- {{cite key="box1970time" text="Box et al., 1970"}} Box, George E P and Jenkins, Gwilym M (1970). Time Series Analysis: Forecasting and Control
- {{cite key="notes" text="Sakthivadivel et al., 2022"}} Sakthivadivel, Dalton A R (2022). Magnetisation and mean field theory in the {I}sing model SciPost Physics Lecture Notes
- {{cite key="lin2022survey" text="Lin et al., 2022"}} Lin, Tianyang and Wang, Yuxin and Liu, Xiangyang and Qiu, Xipeng (2022). A survey of transformers AI Open
- {{cite key="ramsauer2020hopfield" text="Ramsauer et al., 2021"}} Hubert Ramsauer and Bernhard Sch{\"a}fl and Johannes Lehner and Philipp Seidl and Michael Widrich and Lukas Gruber and Markus Holzleitner and Thomas Adler and David Kreil and Michael K Kopp and G{\"u}nter Klambauer and Johannes Brandstetter and Sepp Hochreiter (2021). {H}opfield Networks is All You Need International Conference on Learning Representations
- {{cite key="millidge2022universal" text="Millidge et al., 2022"}} Millidge, Beren and Salvatori, Tommaso and Song, Yuhang and Lukasiewicz, Thomas and Bogacz, Rafal (2022). Universal {H}opfield networks: A general framework for single-shot associative memory models International Conference on Machine Learning
- {{cite key="krotov2023new" text="Krotov et al., 2023"}} Krotov, Dmitry (2023). A new frontier for {H}opfield networks Nature Reviews Physics
- {{cite key="vaswani2017attention" text="Vaswani et al., 2017"}} Vaswani, Ashish and Shazeer, Noam and Parmar, Niki and Uszkoreit, Jakob and Jones, Llion and Gomez, Aidan N and Kaiser, {\L}ukasz and Polosukhin, Illia (2017). Attention is all you need Advances in Neural Information Processing Systems
- {{cite key="phuong2022formal" text="Phuong et al., 2022"}} Phuong, Mary and Hutter, Marcus (2022). Formal algorithms for transformers
- {{cite key="thomson1988morphogenesis" text="Thomson et al., 1988"}} Thomson, Keith Stewart (1988). Morphogenesis and Evolution
- {{cite key="engler2009multiscale" text="Engler et al., 2009"}} Engler, Adam J and Humbert, Patrick O and Wehrle-Haller, Bernhard and Weaver, Valerie M (2009). Multiscale modeling of form and function Science
- {{cite key="levin2012morphogenetic" text="Levin et al., 2012"}} Levin, Michael (2012). Morphogenetic fields in embryogenesis, regeneration, and cancer: non-local control of complex patterning Biosystems
- {{cite key="chan2017coordination" text="Chan et al., 2017"}} Chan, Chii J and Heisenberg, Carl-Philipp and Hiiragi, Takashi (2017). Coordination of morphogenesis and cell-fate specification in development Current Biology
- {{cite key="kuchling2020morphogenesis" text="Kuchling et al., 2020"}} Kuchling, Franz and Friston, Karl and Georgiev, Georgi and Levin, Michael (2020). Morphogenesis as {B}ayesian inference: A variational approach to pattern formation and control in complex biological systems Physics of Life Reviews
- {{cite key="mcmillen2024collective" text="McMillen et al., 2024"}} McMillen, Patrick and Levin, Michael (2024). Collective intelligence: A unifying concept for integrating biology across scales and substrates Communications Biology
- {{cite key="balduzzi2008integrated" text="Balduzzi et al., 2008"}} Balduzzi, David and Tononi, Giulio (2008). Integrated information in discrete dynamical systems: motivation and theoretical framework PLoS Computational Biology
- {{cite key="kanwisher2010functional" text="Kanwisher et al., 2010"}} Kanwisher, Nancy (2010). Functional specificity in the human brain: a window into the functional architecture of the mind Proceedings of the National Academy of Sciences
- {{cite key="johnson2011interactive" text="Johnson et al., 2011"}} Johnson, Mark H (2011). Interactive specialization: A domain-general framework for human functional brain development? Developmental Cognitive Neuroscience
- {{cite key="ramstead2021neural" text="Ramstead et al., 2021"}} Ramstead, Maxwell and Hesp, Casper and Tschantz, Alexander and Smith, Ryan and Constant, Axel and Friston, Karl (2021). Neural and phenotypic representation under the free-energy principle Neuroscience \& Biobehavioral Reviews
- {{cite key="sanchez2012spontaneous" text="Sanchez et al., 2012"}} Sanchez, Tim and Chen, Daniel T N and DeCamp, Stephen J and Heymann, Michael and Dogic, Zvonimir (2012). Spontaneous motion in hierarchically assembled active matter Nature
- {{cite key="haxton2013hierarchical" text="Haxton et al., 2013"}} Haxton, Thomas K and Whitelam, Stephen (2013). Do hierarchical structures assemble best via hierarchical pathways? Soft Matter
- {{cite key="whitelam2015hierarchical" text="Whitelam et al., 2015"}} Whitelam, Stephen (2015). Hierarchical assembly may be a way to make large information-rich structures Soft Matter
- {{cite key="doncom2017dispersity" text="Doncom et al., 2017"}} Doncom, Kay E B and Blackman, Lewis D and Wright, Daniel B and Gibson, Matthew I and O'Reilly, Rachel K (2017). Dispersity effects in polymer self-assemblies: a matter of hierarchical control Chemical Society Reviews
- {{cite key="mcgivern2020active" text="McGivern et al., 2020"}} McGivern, Patrick (2020). Active materials: Minimal models of cognition? Adaptive Behavior
- {{cite key="wang2024beyond" text="Wang et al., 2024"}} Wang, Xindi and Salmani, Mahsa and Omidi, Parsa and Ren, Xiangyu and Rezagholizadeh, Mehdi and Eshaghi, Armaghan (2024). Beyond the Limits: A Survey of Techniques to Extend the Context Length in Large Language Models Proceedings of the Thirty-Third International Joint Conference on Artificial Intelligence
- {{cite key="qian2001relative" text="Qian et al., 2001"}} Qian, Hong (2001). Relative entropy: Free energy associated with equilibrium fluctuations and nonequilibrium deviations Physical Review E
- {{cite key="seifert2012stochastic" text="Seifert et al., 2012"}} Seifert, Udo (2012). Stochastic thermodynamics, fluctuation theorems and molecular machines Reports on Progress in Physics
- {{cite key="hohenberg2015introduction" text="Hohenberg et al., 2015"}} Hohenberg, Pierre C and Krekhov, Alexei P (2015). An introduction to the {G}inzburg--{L}andau theory of phase transitions and nonequilibrium patterns Physics Reports
- {{cite key="seifert2018stochastic" text="Seifert et al., 2018"}} Seifert, Udo (2018). Stochastic thermodynamics: From principles to the cost of precision Physica A: Statistical Mechanics and its Applications
- {{cite key="lucarini2020response" text="Lucarini et al., 2020"}} Lucarini, Valerio and Pavliotis, Grigorios A and Zagli, Niccol{\`o} (2020). Response theory and phase transitions for the thermodynamic limit of interacting identical systems Proceedings of the Royal Society A
- {{cite key="zakine2023minimum" text="Zakine et al., 2023"}} Zakine, Ruben and Vanden-Eijnden, Eric (2023). Minimum-action method for nonequilibrium phase transitions Physical Review X
- {{cite key="hohenberg1977theory" text="Hohenberg et al., 1977"}} Hohenberg, Pierre C and Halperin, Bertrand I (1977). Theory of dynamic critical phenomena Reviews of Modern Physics
- {{cite key="marro2005nonequilibrium" text="Marro et al., 2005"}} Marro, Joaquin and Dickman, Ronald (2005). Nonequilibrium phase transitions in lattice models
- {{cite key="fields2022competency" text="Fields et al., 2022"}} Fields, Chris and Levin, Michael (2022). Competency in navigating arbitrary spaces as an invariant for analyzing cognition in diverse embodiments Entropy
- {{cite key="levin2023darwin" text="Levin et al., 2023"}} Levin, Michael (2023). Darwin’s agential materials: Evolutionary implications of multiscale competency in developmental biology Cellular and Molecular Life Sciences
- {{cite key="mcshea2013machine" text="McShea et al., 2013"}} McShea, Daniel W (2013). Machine wanting Studies in History and Philosophy of Science Part C: Studies in History and Philosophy of Biological and Biomedical Sciences
- {{cite key="bongard2021living" text="Bongard et al., 2021"}} Bongard, Joshua and Levin, Michael (2021). Living things are not (20th century) machines: updating mechanism metaphors in light of the modern science of machine behavior Frontiers in Ecology and Evolution
- {{cite key="barwich2024rage" text="Barwich et al., 2024"}} Barwich, Ann-Sophie and Rodriguez, Matthew James (2024). Rage against the what? The machine metaphor in biology Biology \& Philosophy
- {{cite key="kircher2018formal" text="Kircher et al., 2018"}} Kircher, Tilo and Br{\"o}hl, Henrike and Meier, Felicitas and Engelen, Jennifer (2018). Formal thought disorders: From phenomenology to neurobiology The Lancet Psychiatry
- {{cite key="palmier2017cognitive" text="Palmier-Claus et al., 2017"}} Palmier-Claus, Jasper and Griffiths, Robert and Murphy, Elizabeth and Parker, Sophie and Longden, Eleanor and Bowe, Samantha and Steele, Ann and French, Paul and Morrison, Anthony and Tai, Sara (2017). Cognitive behavioural therapy for thought disorder in psychosis Psychosis: Psychological, Social and Integrative Approaches
- {{cite key="theraulaz1999brief" text="Theraulaz et al., 1999"}} Theraulaz, Guy and Bonabeau, Eric (1999). A brief history of stigmergy Artificial Life
- {{cite key="marsh2008stigmergic" text="Marsh et al., 2008"}} Marsh, Leslie and Onof, Christian (2008). Stigmergic epistemology, stigmergic cognition Cognitive Systems Research
- {{cite key="giuggioli2013stigmergy" text="Giuggioli et al., 2013"}} Giuggioli, Luca and Potts, Jonathan R and Rubenstein, Daniel I and Levin, Simon A (2013). Stigmergy, collective actions, and animal social spacing Proceedings of the National Academy of Sciences
- {{cite key="gloag2015bacterial" text="Gloag et al., 2015"}} Gloag, Erin S and Turnbull, Lynne and Whitchurch, Cynthia B (2015). Bacterial stigmergy: an organising principle of multicellular collective behaviours of bacteria Scientifica
- {{cite key="heylighen2016stigmergy" text="Heylighen et al., 2016"}} Heylighen, Francis (2016). Stigmergy as a universal coordination mechanism {I}: Definition and components Cognitive Systems Research
- {{cite key="sims2023stigmergic" text="Sims et al., 2023"}} Sims, Ric and Yilmaz, {\"O}zlem (2023). Stigmergic coordination and minimal cognition in plants Adaptive Behavior
- {{cite key="holland1999stigmergy" text="Holland et al., 1999"}} Holland, Owen and Melhuish, Chris (1999). Stigmergy, self-organization, and sorting in collective robotics Artificial Life
- {{cite key="valckenaers2007mas" text="Valckenaers et al., 2007"}} Valckenaers, Paul and Saint Germain, Bart and Verstraete, Paul and Van Brussel, Hendrik (2007). {MAS} coordination and control based on stigmergy Computers in Industry
- {{cite key="boldini2024stigmergy" text="Boldini et al., 2024"}} Boldini, Alain and Civitella, Martina and Porfiri, Maurizio (2024). Stigmergy: from mathematical modelling to control Royal Society Open Science
- {{cite key="amit1987statistical" text="Amit et al., 1987"}} Amit, Daniel J and Gutfreund, Hanoch and Sompolinsky, Haim (1987). Statistical mechanics of neural networks near saturation Annals of Physics
- {{cite key="mezard2017mean" text="M{\'e}zard et al., 2017"}} M{\'e}zard, Marc (2017). Mean-field message-passing equations in the {H}opfield model and its generalizations Physical Review E
- {{cite key="edwards1975theory" text="Edwards et al., 1975"}} Edwards, Samuel Frederick and Anderson, Phil W (1975). Theory of spin glasses Journal of Physics F: Metal Physics
