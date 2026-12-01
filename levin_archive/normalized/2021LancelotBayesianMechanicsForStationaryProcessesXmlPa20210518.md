---
title: "Bayesian mechanics for stationary processes"
year: "2021"
doi: "10.1098/rspa.2021.0518"
source_format: "xml"
source_path: "levin_archive/papers/2021LancelotBayesianMechanicsForStationaryProcesses.xml"
quality: "ok"
quality_reasons: ""
---

# Bayesian mechanics for stationary processes

## Abstract

This paper develops a Bayesian mechanics for adaptive systems. Firstly, we model the interface between a system and its environment with a Markov blanket. This affords conditions under which states internal to the blanket encode information about external states. Second, we introduce dynamics and represent adaptive systems as Markov blankets at steady state. This allows us to identify a wide class of systems whose internal states appear to infer external states, consistent with variational inference in Bayesian statistics and theoretical neuroscience. Finally, we partition the blanket into sensory and active states. It follows that active states can be seen as performing active inference and well-known forms of stochastic control (such as PID control), which are prominent formulations of adaptive behaviour in theoretical biology and engineering.

## Introduction

.Any object of study must be, implicitly or explicitly, separated from its environment. This implies a boundary that separates it from its surroundings, and which persists for at least as long as the system exists.

In this article, we explore the consequences of a boundary mediating interactions between states internal and external to a system. This provides a useful metaphor to think about biological systems, which comprise spatially bounded, interacting components, nested at several spatial scales [{{cite key="RSPA20210518C1" label="1." text="Hesp et al., 2019"}},{{cite key="RSPA20210518C2" doi="10.1098/rsif.2017.0792" pmid="29343629" label="2." text="Kirchhoff et al., 2018"}}]: for example, the membrane of a cell acts as a boundary through which the cell communicates with its environment, and the same can be said of the sensory receptors and muscles that bound the nervous system.

By examining the dynamics of persistent, bounded systems, we identify a wide class of systems wherein the states internal to a boundary appear to infer those states outside the boundary—a description which we refer to as Bayesian mechanics. Moreover, if we assume that the boundary comprises sensory and active states, we can identify the dynamics of active states with well-known descriptions of adaptive behaviour from theoretical biology and stochastic control.

In what follows, we link a purely mathematical formulation of interfaces and dynamics with descriptions of belief updating and behaviour found in the biological sciences and engineering. Altogether, this can be seen as a model of adaptive agents, as these interface with their environment through sensory and active states and furthermore behave so as to preserve a target steady state.

## Outline of paper

This paper has three parts, each of which introduces a simple, but fundamental, move.
(i)The first is to partition the world into internal and external states whose boundary is modelled with a Markov blanket [{{cite key="RSPA20210518C3" label="3." text="Pearl, 1998"}},{{cite key="RSPA20210518C4" label="4." text="Bishop, 2006"}}]. This allows us to identify conditions under which internal states encode information about external states.(ii)The second move is to equip this partition with stochastic dynamics. The key consequence of this is that internal states can be seen as continuously inferring external states, consistent with variational inference in Bayesian statistics and with predictive processing accounts of biological neural networks in theoretical neuroscience.(iii)The third move is to partition the boundary into sensory and active states. It follows that active states can be seen as performing active inference and stochastic control, which are prominent descriptions of adaptive behaviour in biological agents, machine learning and robotics.

## Related work

The emergence and sustaining of complex (dissipative) structures have been subjects of long-standing research starting from the work of Prigogine [{{cite key="RSPA20210518C5" label="5." text="Nicolis et al., 1977"}},{{cite key="RSPA20210518C6" doi="10.1098/rsta.2017.0376" pmid="29891498" label="6." text="Goldbeter, 2018"}}], followed notably by Haken’s synergetics [{{cite key="RSPA20210518C7" label="7." text="Haken, 1978"}}], and in recent years, the statistical physics of adaptation [{{cite key="RSPA20210518C8" label="8." text="Perunov et al., 2016"}}]. A central theme of these works is that complex systems can only emerge and sustain themselves far from equilibrium [{{cite key="RSPA20210518C9" label="9." text="Jeffery et al., 2019"}}–{{cite key="RSPA20210518C11" doi="10.1073/pnas.2024300118" pmid="33906948" label="11." text="Skinner et al., 2021"}}].

Information processing has long been recognized as a hallmark of cognition in biological systems. In light of this, theoretical physicists have identified basic instances of information processing in systems far from equilibrium using tools from information theory, such as how a drive for metabolic efficiency can lead a system to become predictive [{{cite key="RSPA20210518C12" doi="10.1103/PhysRevE.87.022127" pmid="23496479" label="12." text="Dunn et al., 2013"}}–{{cite key="RSPA20210518C15" label="15." text="Ueltzhöffer, 2020"}}].

A fundamental aspect of biological systems is a self-organization of various interacting components at several spatial scales [{{cite key="RSPA20210518C1" label="1." text="Hesp et al., 2019"}},{{cite key="RSPA20210518C2" doi="10.1098/rsif.2017.0792" pmid="29343629" label="2." text="Kirchhoff et al., 2018"}}]. Much research currently focuses on multipartite processes—modelling interactions between various sub-components that form biological systems—and how their interactions constrain the thermodynamics of the whole [{{cite key="RSPA20210518C16" label="16." text="Kardeş et al., 2021"}}–{{cite key="RSPA20210518C20" label="20." text="Horowitz et al., 2014"}}].

At the confluence of these efforts, researchers have sought to explain cognition in biological systems. Since the advent of the twentieth century, Bayesian inference has been used to describe various cognitive processes in the brain [{{cite key="RSPA20210518C21" doi="10.1146/neuro.2003.26.issue-1" pmid="12704222" label="21." text="Pouget et al., 2003"}}–{{cite key="RSPA20210518C25" doi="10.1007/s00422-010-0364-z" pmid="20148260" label="25." text="Friston et al., 2010"}}]. In particular, the free energy principle [{{cite key="RSPA20210518C23" doi="10.1038/nrn2787" pmid="20068583" label="23." text="Friston, 2010"}}], a prominent theory of self-organization from the neurosciences, postulates that Bayesian inference can be used to describe the dynamics of multipartite, persistent systems modelled as Markov blankets at non-equilibrium steady state [{{cite key="RSPA20210518C26" doi="10.1162/netn_a_00175" pmid="33688613" label="26." text="Friston et al., 2020"}}–{{cite key="RSPA20210518C30" doi="10.3390/e23091220" pmid="34573845" label="30." text="Friston et al., 2021"}}].

This paper connects and develops some of the key themes from this literature. Starting from fundamental considerations about adaptive systems, we develop a physics of things that hold beliefs about other things—consistently with Bayesian inference—and explore how it relates to known descriptions of action and behaviour from the neurosciences and engineering. Our contribution is theoretical: from a biophysicist’s perspective, this paper describes how Bayesian descriptions of biological cognition and behaviour can emerge from standard accounts of physics. From an engineer’s perspective, this paper contextualizes some of the most common stochastic control methods and reminds us how these can be extended to suit more sophisticated control problems.

## Notation

Let Π∈Rd×d be a square matrix with real coefficients. Let η,b,μ denote a partition of the states [[1,d]], so that
Π=[ΠηΠηbΠημΠbηΠbΠbμΠμηΠμbΠμ].
We denote principal submatrices with one index only (i.e. we use Πη instead of Πηη). Similarly, principal submatrices involving various indices are denoted with a colon
Πη:b:=[ΠηΠηbΠbηΠb].

When a square matrix Π is symmetric positive-definite we write Π≻0. ker and ⋅− respectively denote the kernel and Moore–Penrose pseudo-inverse of a linear map or matrix, e.g. a non-necessarily square matrix such as Πμb. In our notation, indexing takes precedence over (pseudo) inversion, for example,
Πμb−:=(Πμb)−≠(Π−)μb.

## Markov blankets

.This section formalizes the notion of boundary between a system and its environment as a Markov blanket [{{cite key="RSPA20210518C3" label="3." text="Pearl, 1998"}},{{cite key="RSPA20210518C4" label="4." text="Bishop, 2006"}}], depicted graphically in figure 1. Intuitive examples of a Markov blanket are that of a cell membrane, mediating all interactions between the inside and the outside of the cell, or that of sensory receptors and muscles that bound the nervous system.
Figure 1.Markov blanket depicted graphically as an undirected graphical model, also known as a Markov random field [{{cite key="RSPA20210518C4" label="4." text="Bishop, 2006"}},{{cite key="RSPA20210518C31" doi="10.1561/2200000001" label="31." text="Wainwright et al., 2007"}}]. (A Markov random field is a Bayesian network whose directed arrows are replaced by undirected arrows.) The circles represent random variables. The lines represent conditional dependencies between random variables. The Markov blanket condition means that there is no line between μ and η. This means that μ and η are conditionally independent given b. In other words, knowing the internal state μ, does not afford additional information about the external state η when the blanket state b is known. Thus blanket states act as an informational boundary between internal and external states. (Online version in colour.)

To formalize this intuition, we model the world’s state as a random variable x with corresponding probability distribution p over a state-space X=Rd. We partition the state-space of x into *external*, *blanket* and *internal* states:
x=(η,b,μ)X=E×B×I.
External, blanket and internal state-spaces (E,B,I) are taken to be Euclidean spaces for simplicity.

A Markov blanket is a statement of conditional independence between internal and external states given blanket states.

A Markov blanket is defined as
2.1(M.B.)η⊥μ∣b.
That is, blanket states are a Markov blanket separating μ,η [{{cite key="RSPA20210518C3" label="3." text="Pearl, 1998"}},{{cite key="RSPA20210518C4" label="4." text="Bishop, 2006"}}].

The existence of a Markov blanket can be expressed in several equivalent ways
2.2(M.B.)⟺p(η,μ|b)=p(η|b)p(μ|b)⟺p(η|b,μ)=p(η|b)⟺p(μ|b,η)=p(μ|b).

For now, we will consider a (non-degenerate) Gaussian distribution p encoding the distribution of states of the world
p(x):=N(x;0,Π−1),Π≻0,
with associated precision (i.e. inverse covariance) matrix Π. Throughout, we will denote the (positive definite) covariance by Σ:=Π−1. Unpacking (2.1) in terms of Gaussian densities, we find that a Markov blanket is equivalent to a sparsity in the precision matrix
2.3(M.B.)⟺Πημ=Πμη=0.

For example,
Π=[210121012]⇒Ση:b−1=[2111.5],Σb:μ−1=[1.5112]
Then,
p(η,μ|b)∝p(η,μ,b)∝exp⁡(−12x⋅Πx)∝exp⁡(−12[η,b]Ση:b−1[ηb]−12[b,μ]Σb:μ−1[bμ])∝p(η,b)p(b,μ)∝p(η|b)p(μ|b).
Thus, the Markov blanket condition (2.1) holds.

## Expected internal and external states

Blanket states act as an information boundary between external and internal states. Given a blanket state, we can express the conditional probability densities over external and internal states (using (2.1) and [{{cite key="RSPA20210518C32" label="32." text="Eaton, 2007"}}, proposition 3.13])1
2.4p(η|b)=N(η;ΣηbΣb−1b,Πη−1)p(μ|b)=N(μ;ΣμbΣb−1b,Πμ−1).

This enables us to associate with any blanket state its corresponding expected external and expected internal states:
η(b)=E[η∣b]=Ep(η|b)[η]=ΣηbΣb−1b∈Eμ(b)=E[μ∣b]=Ep(μ|b)[μ]=ΣμbΣb−1b∈I.

Pursuing the example of the nervous system, each sensory impression on the retina and oculomotor orientation (blanket state) is associated with an expected scene that caused sensory input (expected external state) and an expected pattern of neural activity in the visual cortex (expected internal state) [{{cite key="RSPA20210518C33" label="33." text="Parr, 2019"}}].

## Synchronization map

A central question is whether and how expected internal states encode information about expected external states. For this, we need to characterize a synchronization function σ, mapping the expected internal state to the expected external state, given a blanket state σ(μ(b))=η(b). This is summarized in the following commutative diagram:

The existence of σ is guaranteed, for instance, if the expected internal state completely determines the blanket state—that is, when no information is lost in the mapping b↦μ(b) in virtue of it being one-to-one. In general, however, many blanket states may correspond to an unique expected internal state. Intuitively, consider the various neural pathways that compress the signal arriving from retinal photoreceptors [{{cite key="RSPA20210518C34" doi="10.1016/S0896-6273(00)80700-X" pmid="10197525" label="34." text="Meister et al., 1999"}}], thus many different (hopefully similar) retinal impressions lead to the same signal arriving in the visual cortex.

## Existence

The key for the existence of a function σ mapping expected internal states to expected external states given blanket states, is that for any two blanket states associated with the same expected internal state, these be associated with the same expected external state. This non-degeneracy means that the internal states (e.g. patterns of activity in the visual cortex) have enough capacity to represent all possible expected external states (e.g. three-dimensional scenes of the environment). We formalize this in the following Lemma:

*The following are equivalent*:
(i)*There exists a function*
σ:Image⁡(μ)→Image⁡(η)
*such that for any blanket state*
b∈B
σ(μ(b))=η(b).(ii)*For any two blanket states*
b1,b2∈B
μ(b1)=μ(b2)⇒η(b1)=η(b2).(iii)ker⁡Σμb⊂ker⁡Σηb.(iv)ker⁡Πμb⊂ker⁡Πηb.

See appendix A for a proof of lemma 2.3.

—When external, blanket and internal states are one dimensional, the existence of a synchronization map is equivalent to Πμb≠0 or Πμb=Πηb=0.—If Πμb is chosen at random—its entries sampled from a non-degenerate Gaussian or uniform distribution—then Πμb has full rank with probability 1. If furthermore, the blanket state-space B has lower or equal dimensionality than the internal state-space I, we obtain that Πμb is one-to-one (i.e. ker⁡Πμb=0) with probability 1. Thus, in this case, the conditions of lemma 2.3 are fulfilled with probability 1.

## Construction

The key idea to map an expected internal state μ(b) to an expected external state η(b) is to: (1) find a blanket state that maps to this expected internal state (i.e. by inverting μ) and (2) from this blanket state, find the corresponding expected external state (i.e. by applying η):

We now proceed to solving this problem. Given an internal state μ, we study the set of blanket states b such that μ(b)=μ
2.5μ(b)=ΣμbΣb−1b=μ⟺b∈μ−1(μ)=ΣbΣμb−1μ.
Here, the inverse on the right-hand side of (2.4) is understood as the preimage of a linear map. We know that this system of linear equations has a vector space of solutions given by [{{cite key="RSPA20210518C35" doi="10.1017/S0025557200086460" label="35." text="James, 1978"}}]
2.6μ−1(μ)={ΣbΣμb−μ+(I d−ΣbΣμb−ΣμbΣb−1)b:b∈B}.
Among these, we choose
μ−(μ)=ΣbΣμb−μ.

We define a synchronization function that maps to an internal state a corresponding most likely internal state2,3
σ:Image⁡μ→Image⁡ημ↦η(μ−(μ))=ΣηbΣμb−μ=Πη−1ΠηbΠμb−Πμμ.
The expression in terms of the precision matrix is a by-product of appendix A.

Note that we can always define such σ, however, it is only when the conditions of lemma 2.3 are fulfilled that σ maps expected internal states to expected external states σ(μ(b))=η(b). When this is not the case, the internal states do not fully represent external states, which leads to a partly degenerate type of representation, see figure 2 for a numerical illustration obtained by sampling from a Gaussian distribution, in the non-degenerate (*a*) and degenerate cases (*b*), respectively.
Figure 2.Synchronization map: example and non-example. This figure plots expected external states given blanket states η(b) (in orange), and the corresponding prediction encoded by internal states σ(μ(b)) (in blue). In this example, external, blanket and internal state-spaces are taken to be one dimensional. We show the correspondence when the conditions of lemma 2.3 are satisfied (*a*) and when these are not satisfied (*b*). In the latter case, the predictions are uniformly zero. To generate these data, (1) we drew 106 samples from a Gaussian distribution with a Markov blanket, (2) we partitioned the blanket state-space into several bins, (3) we obtained the expected external and internal states given blanket states empirically by averaging samples from each bin, and finally, (4) we applied the synchronization map to the (empirical) expected internal states given blanket states. (Online version in colour.)

## Bayesian mechanics

.In order to study the time-evolution of systems with a Markov blanket, we introduce dynamics into the external, blanket and internal states. Henceforth, we assume a synchronization map under the conditions of lemma 2.3.

## Processes at a Gaussian steady state

We consider stochastic processes at a Gaussian steady-state p with a Markov blanket. The steady-state assumption means that the system’s overall configuration persists over time (e.g. it does not dissipate). In other words, we have a Gaussian density p=N(0,Π−1) with a Markov blanket (2.2) and a stochastic process distributed according to p at every point in time
xt∼p=N(0,Π−1)for anyt.
Recalling our partition into external, blanket and internal states, this affords a Markov blanket that persists over time, see figure 3
3.1xt=(ηt,bt,μt)∼p⇒ηt⊥μt∣bt.
Figure 3.Markov blanket evolving in time. We use a bacillus to depict an intuitive example of a Markov blanket that persists over time. Here, the blanket states represent the membrane and actin filaments of the cytoskeleton, which mediate all interactions between internal states and the external medium (external states). (Online version in colour.)

Note that we do not require xt to be independent samples from the steady-state distribution p. On the contrary, xt may be generated by extremely complex, nonlinear, and possibly stochastic equations of motion. See example 3.1 and figure 4 for details.
Figure 4.Processes at a Gaussian steady state. This figure illustrates the synchronization map and transition probabilities of processes at a Gaussian steady state. (*a*) We plot the synchronization map as in figure 2, only, here, the samples are drawn from trajectories of a diffusion process (3.2) with a Markov blanket. Although this is not the case here, one might obtain a slightly noisier correspondence between predictions σ(μ(bt)) and expected external states η(bt)—compared to figure 2—in numerical discretizations of a diffusion process. This is because the steady state of a numerical discretization usually differs slightly from the steady state of the continuous-time process [{{cite key="RSPA20210518C37" doi="10.1137/090770527" label="37." text="Mattingly et al., 2010"}}]. (*b*) This panel plots the transition probabilities of the same diffusion process (3.2), for the blanket state at two different times. The joint distribution (depicted as a heat map) is not Gaussian but its marginals—the steady-state density—are Gaussian. This shows that in general, processes at a Gaussian steady state are not Gaussian processes. In fact, the Ornstein–Uhlenbeck process is the only stationary diffusion process (3.2) that is a Gaussian process, so the transition probabilities of nonlinear diffusion processes (3.2) are never multivariate Gaussians. (Online version in colour.)

The dynamics of xt are described by a stochastic process at a Gaussian steady-state p=N(0,Π−1). There is a large class of such processes, which includes:
—Stationary diffusion processes, with initial condition x0∼p. Their time-evolution is given by an Itô stochastic differential equation (see appendix B):
3.2dxt=(Γ+Q)(xt)∇log⁡p(xt)dt+∇⋅(Γ+Q)(xt)dt+ς(xt)dWt,=−(Γ+Q)(xt)Πxtdt+∇⋅(Γ+Q)(xt)dt+ς(xt)dWtΓ:=ςς⊤/2,Q=−Q⊤.
Here, Wt is a standard Brownian motion (a.k.a., Wiener process) [{{cite key="RSPA20210518C38" label="38." text="Rogers et al., 2000"}},{{cite key="RSPA20210518C39" label="39." text="Pavliotis, 2014"}}] and ς,Γ,Q are sufficiently well-behaved matrix fields (see appendix B). Namely, Γ is the diffusion tensor (half the covariance of random fluctuations), which drives dissipative flow; Q is an arbitrary antisymmetric matrix field which drives conservative (i.e. solenoidal) flow. Note that there are no non-degeneracy conditions on the matrix field ς—in particular, the process is allowed to be non-ergodic or even completely deterministic (i.e. ς≡0). Also, ∇⋅ denotes the divergence of a matrix field defined as (∇⋅(Γ+Q))i:=∑j(∂/∂xj)(Γ+Q)ij.—More generally, xt could be generated by any Markov process at steady-state p, such as the zig-zag process or the bouncy particle sampler [{{cite key="RSPA20210518C40" doi="10.1214/18-AOS1715" label="40." text="Bierkens et al., 2019"}}–{{cite key="RSPA20210518C42" doi="10.1080/01621459.2017.1294075" label="42." text="Bouchard-Côté et al., 2018"}}], by any mean-zero Gaussian process at steady-state p [{{cite key="RSPA20210518C43" label="43." text="Edward Rasmussen, 2004"}}], or by any random dynamical system at steady-state p [{{cite key="RSPA20210518C44" label="44." text="Arnold, 1998"}}].

When the dynamics are given by an Itô stochastic differential equation (3.2), a Markov blanket of the steady-state density (2.2) does not preclude reciprocal influences between internal and external states [{{cite key="RSPA20210518C45" doi="10.3390/e23030293" pmid="33673663" label="45." text="Biehl et al., 2021"}},{{cite key="RSPA20210518C46" doi="10.3390/e23081076" pmid="34441216" label="46." text="Friston et al., 2021"}}]. For example,
Π=[210121012],Q≡[001000−100],ς≡Id3
and
⇒d[ηtbtμt]=−[11.520.510.5−2−0.51][ηtbtμt]dt+ςdWt.
Conversely, the absence of reciprocal coupling between two states in the drift in some instances, though not always, leads to conditional independence [{{cite key="RSPA20210518C30" doi="10.3390/e23091220" pmid="34573845" label="30." text="Friston et al., 2021"}},{{cite key="RSPA20210518C36" label="36." text="Aguilera et al., 2021"}},{{cite key="RSPA20210518C45" doi="10.3390/e23030293" pmid="33673663" label="45." text="Biehl et al., 2021"}}].

## Maximum a posteriori estimation

The Markov blanket (3.1) allows us to exploit the construction of §2 to determine expected external and internal states given blanket states
ηt:=η(bt)μt:=μ(bt).
Note that η,μ are linear functions of blanket states; since bt generally exhibits rough sample paths, ηt,μt will also exhibit very rough sample paths.

We can view the steady-state density p as specifying the relationship between external states (η, causes) and particular states (b,μ, consequences). In statistics, this corresponds to a generative model, a probabilistic specification of how (external) causes generate (particular) consequences.

By construction, the expected internal states encode expected external states via the synchronization map
σ(μt)=ηt,
which manifests a form of generalized synchrony across the Markov blanket [{{cite key="RSPA20210518C47" doi="10.1103/PhysRevE.94.052216" pmid="27967088" label="47." text="Jafri et al., 2016"}}–{{cite key="RSPA20210518C49" doi="10.1038/s41598-019-42821-7" pmid="31040386" label="49." text="Palacios et al., 2019"}}]. Moreover, the expected internal state μt effectively follows the most likely cause of its sensations
σ(μt)=arg⁡maxp(ηt∣bt)for anyt.
This has an interesting statistical interpretation as expected internal states perform maximum *a posteriori* (MAP) inference over external states.

## Predictive processing

We can go further and associate with each internal state μ a probability distribution over external states, such that each internal state encodes beliefs about external states
3.3qμ(η):=N(η;σ(μ),Πη−1).
We will call qμ the approximate posterior belief associated with the internal state μ due to the forecoming connection to inference. Under this specification, the mean of the approximate posterior depends upon the internal state, while its covariance equals that of the true posterior w.r.t. external states (2.3). It follows that the approximate posterior equals the true posterior when the internal state μ equals the expected internal state μ(b) (given blanket states):
3.4qμ(η)=p(η|b)⟺μ=μ(b).

Note a potential connection with epistemic accounts of quantum mechanics; namely, a world governed by classical mechanics (σ≡0 in (3.2)) in which each agent encodes Gaussian beliefs about external states could appear to the agents as reproducing many features of quantum mechanics [{{cite key="RSPA20210518C50" doi="10.1103/PhysRevA.86.012103" label="50." text="Bartlett et al., 2012"}}].

Under this specification (3.4), expected internal states are the unique minimizer of a Kullback–Leibler divergence [{{cite key="RSPA20210518C51" doi="10.1214/aoms/1177729694" label="51." text="Kullback et al., 1951"}}]
μt=arg⁡minμDKL⁡[qμ(η)||p(η|b)],
that measures the discrepancy between beliefs about the external world qμ(η) and the posterior distribution over external variables. Computing the KL divergence (see appendix C), we obtain
3.5μt=arg⁡minμ(σ(μ)−ηt)Πη(σ(μ)−ηt).

In the neurosciences, the right-hand side of (3.5) is commonly known as a (squared) precision-weighted prediction error: the discrepancy between the prediction and the (expected) state of the environment is weighted with a precision matrix [{{cite key="RSPA20210518C24" doi="10.1038/4580" pmid="10195184" label="24." text="Rao et al., 1999"}},{{cite key="RSPA20210518C52" doi="10.1016/j.jmp.2015.11.003" pmid="28298703" label="52." text="Bogacz, 2017"}},{{cite key="RSPA20210518C53" doi="10.1098/rstb.2008.0300" pmid="19528002" label="53." text="Friston et al., 2009"}}] that derives from the steady-state density. This equation is formally similar to that found in predictive coding formulations of biological function [{{cite key="RSPA20210518C24" doi="10.1038/4580" pmid="10195184" label="24." text="Rao et al., 1999"}},{{cite key="RSPA20210518C54" doi="10.1016/j.neuron.2018.10.004" pmid="30482692" label="54." text="Chao et al., 2018"}}–{{cite key="RSPA20210518C56" doi="10.1016/j.neuron.2011.02.027" pmid="21435563" label="56." text="Daw et al., 2011"}}], which stipulate that organisms minimize prediction errors, and in doing so optimize their beliefs to match the distribution of external states.

## Variational Bayesian inference

We can go further and associate expected internal states to the solution to the classical variational inference problem from statistical machine learning [{{cite key="RSPA20210518C57" doi="10.1080/01621459.2017.1285773" label="57." text="Blei et al., 2017"}}] and theoretical neurobiology [{{cite key="RSPA20210518C52" doi="10.1016/j.jmp.2015.11.003" pmid="28298703" label="52." text="Bogacz, 2017"}},{{cite key="RSPA20210518C58" doi="10.1016/j.jmp.2017.09.004" label="58." text="Buckley et al., 2017"}}]. Expected internal states are the unique minimizer of a free energy functional (i.e. an evidence bound [{{cite key="RSPA20210518C57" doi="10.1080/01621459.2017.1285773" label="57." text="Blei et al., 2017"}},{{cite key="RSPA20210518C59" label="59." text="Beal, 2003"}}])
3.6F(bt,μt)≥F(bt,μt)F(b,μ):=DKL⁡[qμ(η)||p(η|b)]−log⁡p(b,μ)=Eqμ(η)[−log⁡p(x)]⏟Energy−H⁡[qμ]⏟Entropy.
The last line expresses the free energy as a difference between energy and entropy: energy or accuracy measures to what extent predicted external states are close to the true external states, while entropy penalizes beliefs that are overly precise.

At first sight, variational inference and predictive processing are solely useful to characterize the average internal state given blanket states at steady state. It is then surprising to see that the free energy says a great deal about a system’s expected trajectories as it relaxes to steady state. Figures 5 and 6 illustrate the time-evolution of the free energy and prediction errors after exposure to a surprising stimulus. In particular, figure 5 averages internal variables for any blanket state: In the neurosciences, perhaps the closest analogy is the event-triggered averaging protocol, where neurophysiological responses are averaged following a fixed perturbation, such a predictable neural input or an experimentally controlled sensory stimulus (e.g. spike-triggered averaging, event-related potentials) [{{cite key="RSPA20210518C62" doi="10.1167/6.4.13" pmid="16889482" label="62." text="Schwartz et al., 2006"}}–{{cite key="RSPA20210518C64" label="64." text="Luck, 2014"}}].
Figure 5.Variational inference and predictive processing, averaging internal variables for any blanket state. This figure illustrates a system’s behaviour after experiencing a surprising blanket state, averaging internal variables for any blanket state. This is a multidimensional Ornstein–Uhlenbeck process, with two external, blanket and internal variables, initialized at the steady-state density conditioned upon an improbable blanket state p(x0|b0). (*a*) We plot a sample trajectory of the blanket states as these relax to steady state over a contour plot of the free energy (up to a constant). (*b*) This plots the free energy (up to a constant) over time, averaged over multiple trajectories. In this example, the rare fluctuations that climb the free energy landscape vanish on average, so that the average free energy decreases monotonically. This need not always be the case: conservative systems (i.e. ς≡0 in (3.2)) are deterministic flows along the contours of the steady-state density (see appendix B). Since these contours do not generally coincide with those of F(b,μ) it follows that the free energy oscillates between its maximum and minimum value over the system’s periodic trajectory. Luckily, conservative systems are not representative of dissipative, living systems. Yet, it follows that the average free energy of expected internal variables may increase, albeit only momentarily, in dissipative systems (3.2) whose solenoidal flow dominates dissipative flow. (*c*) We illustrate the accuracy of predictions over external states of the sample path from *a*. At steady state (from timestep ∼100), the predictions become accurate. The prediction of the second component is offset by four units for greater visibility, as can be seen from the longtime behaviour converging to four instead of zero. (*d*) We show how precision-weighted prediction errors ξ:=Πη(ηt−σ(μt)) evolve over time. These become normally distributed with zero mean as the process reaches steady state. (Online version in colour.)
Figure 6.Variational inference and predictive processing. This figure illustrates a system’s behaviour after experiencing a surprising blanket state. This is a multidimensional Ornstein–Uhlenbeck process, with one external, blanket and internal variable, initialized at the steady-state density conditioned upon an improbable blanket state p(x0|b0). (*a*) This plots a sample trajectory of particular states as these relax to steady state over a contour plot of the free energy. The white line shows the expected internal state given blanket states, at which point inference is exact. After starting close to this line, the process is driven by solenoidal flow to regions where inference is inaccurate. Yet, solenoidal flow makes the system converge faster to steady state [{{cite key="RSPA20210518C60" doi="10.1016/S0034-4877(16)30031-3" label="60." text="Ottobre, 2016"}},{{cite key="RSPA20210518C61" doi="10.1088/0951-7715/28/7/2081" label="61." text="Rey-Bellet et al., 2015"}}] at which point inference becomes accurate again. (*b*) This plots the free energy (up to a constant) over time, averaged over multiple trajectories. (*c*) We illustrate the accuracy of predictions over external states of the sample path from the upper left panel. These predictions are accurate at steady state (from timestep ∼100). (*d*) We illustrate the (precision weighted) prediction errors over time. In orange, we plot the prediction error corresponding to the sample path in *a*; the other sample paths are summarized as a heat map in blue. (Online version in colour.)

The most striking observation is the nearly monotonic decrease of the free energy as the system relaxes to steady state. This simply follows from the fact that regions of high density under the steady-state distribution have a low free energy. This *overall decrease* in free energy is the essence of the free-energy principle, which describes self-organization at non-equilibrium steady state [{{cite key="RSPA20210518C23" doi="10.1038/nrn2787" pmid="20068583" label="23." text="Friston, 2010"}},{{cite key="RSPA20210518C28" doi="10.1098/rsta.2019.0159" pmid="31865883" label="28." text="Parr et al., 2020"}},{{cite key="RSPA20210518C29" label="29." text="Friston, 2019"}}]. Note that the free energy, even after averaging internal variables, may decrease non-monotonically. See the explanation in figure 5.

## Active inference and stochastic control

.In order to model agents that interact with their environment, we now partition blanket states into sensory and active states
bt=(st,at)xt=(ηt,st,at,μt).
Intuitively, sensory states are the sensory receptors of the system (e.g. olfactory or visual receptors) while active states correspond to actuators through which the system influences the environment (e.g. muscles). See figure 7. The goal of this section is to explain how autonomous states (i.e. active and internal states) respond adaptively to sensory perturbations in order to maintain the steady state, which we interpret as the agent’s preferences or goal. This allows us to relate the dynamics of autonomous states to active inference and stochastic control, which are well-known formulations of adaptive behaviour in theoretical biology and engineering.
Figure 7.Markov blanket evolving in time comprising sensory and active states. We continue the intuitive example from figure 3 of the bacillus as representing a Markov blanket that persists over time. The only difference is that we partition blanket states into sensory and active states. In this example, the sensory states can be seen as the bacillus’ membrane, while the active states correspond to the actin filaments of the cytoskeleton.

## Active inference

We now proceed to characterize autonomous states, given sensory states, using the free energy. Unpacking blanket states, the free energy (3.6) reads
F(s,a,μ)=DKL⁡[qμ(η)||p(η|s,a)]−log⁡p(μ|s,a)−log⁡p(a|s)−log⁡p(s).
Crucially, it follows that the expected autonomous states minimize free energy
F(st,at,μt)≥F(st,at,μt)at:=a(st):=Ep(at|st)[at]=ΣasΣs−1st,
where at denotes the expected active states given sensory states, which is the mean of p(at|st). This result forms the basis of active inference, a well-known framework to describe and generate adaptive behaviour in neuroscience, machine learning and robotics [{{cite key="RSPA20210518C25" doi="10.1007/s00422-010-0364-z" pmid="20148260" label="25." text="Friston et al., 2010"}},{{cite key="RSPA20210518C58" doi="10.1016/j.jmp.2017.09.004" label="58." text="Buckley et al., 2017"}},{{cite key="RSPA20210518C65" doi="10.1007/s00422-018-0785-7" pmid="30350226" label="65." text="Ueltzhöffer, 2018"}}–{{cite key="RSPA20210518C72" label="72." text="Oliver et al., 2021"}}]. See figure 8.
Figure 8.Active inference. This figure illustrates a system’s behaviour after experiencing a surprising sensory state, averaging internal variables for any blanket state. We simulated an Ornstein–Uhlenbeck process with two external, one sensory, one active and two internal variables, initialized at the steady-state density conditioned upon an improbable sensory state p(x0|s0). (*a*) The white line shows the expected active state given sensory states: this is the action that performs active inference and optimal stochastic control. As the process experiences a surprising sensory state, it initially relaxes to steady state in a winding manner due to the presence of solenoidal flow. Even though solenoidal flow drives the actions away from the optimal action initially, it allows the process to converge faster to steady state [{{cite key="RSPA20210518C60" doi="10.1016/S0034-4877(16)30031-3" label="60." text="Ottobre, 2016"}},{{cite key="RSPA20210518C61" doi="10.1088/0951-7715/28/7/2081" label="61." text="Rey-Bellet et al., 2015"}},{{cite key="RSPA20210518C73" doi="10.1007/s10955-013-0769-x" label="73." text="Lelièvre et al., 2013"}}] where the actions are again close to the optimal action from optimal control. (*b*) We plot the free energy of the expected internal state, averaged over multiple trajectories. In this example, the average free energy does not decrease monotonically—see figure 5 for an explanation. (Online version in colour.)

## Multivariate control

Active inference is used in various domains to simulate control [{{cite key="RSPA20210518C65" doi="10.1007/s00422-018-0785-7" pmid="30350226" label="65." text="Ueltzhöffer, 2018"}},{{cite key="RSPA20210518C69" label="69." text="Verbelen et al., 2020"}},{{cite key="RSPA20210518C71" doi="10.1109/LSP.2016." label="71." text="Pezzato et al., 2020"}},{{cite key="RSPA20210518C72" label="72." text="Oliver et al., 2021"}},{{cite key="RSPA20210518C74" label="74." text="Koudahl et al., 2020"}}–{{cite key="RSPA20210518C77" doi="10.3390/e21030257" pmid="33266972" label="77." text="Baltieri et al., 2019"}}], thus, it is natural that we can relate the dynamics of active states to well-known forms of stochastic control.

By computing the free energy explicitly (see appendix C), we obtain that
4.1(at,μt)minimizes(a,μ)↦[st,a,μ]K[staμ]K:=Σb:μ−1,
where we denoted by K the concentration (i.e. precision) matrix of p(s,a,μ). We may interpret (a,μ) as controlling how far particular states [s,a,μ] are from their target set-point of [0,0,0], where the error is weighted by the precision matrix K. See figure 9. (Note that we could choose any other set-point by translating the frame of reference or equivalently choosing a Gaussian steady-state centred away from zero). In other words, there is a cost associated with how far away s,a,μ are from the origin and this cost is weighed by the precision matrix, which derives from the stationary covariance of the steady state. In summary, the expected internal and active states can be seen as performing multivariate stochastic control, where the matrix K encodes control gains. From a biologist’s perspective, this corresponds to a simple instance of homeostatic regulation: maintaining physiological variables within their preferred range.
Figure 9.Stochastic control. This figure plots a sample path of the system’s particular states after it experiences a surprising sensory state. This is the same sample path as shown in figure 8*a*; however, here the link with stochastic control is easier to see. Indeed, it looks as if active states (in red) are actively compensating for sensory states (in green): rises in active states lead to plunges in sensory states and vice versa. Note the initial rise in active states to compensate for the initial perturbation in the sensory states. Furthermore, active states follow a similar trajectory as sensory states, with a slight delay, which can be interpreted as a reaction time [{{cite key="RSPA20210518C78" label="78." text="Kosinski, 2013"}}]. In fact, the correspondence between sensory and active states is a consequence of the solenoidal flow–see figure 8*a*. The damped oscillations as the particular states approach their target value of 0 (in grey) is analogous to that found in basic implementations of stochastic control, e.g. [{{cite key="RSPA20210518C79" label="79." text="Roskilly et al., 2015"}}, fig. 4.9]. (Online version in colour.)

## Stochastic control in an extended state-space

More sophisticated control methods, such as PID (proportional-integral-derivative) control [{{cite key="RSPA20210518C77" doi="10.3390/e21030257" pmid="33266972" label="77." text="Baltieri et al., 2019"}},{{cite key="RSPA20210518C80" label="80." text="Johan Åström, 1995"}}], involve controlling a process and its higher orders of motion (e.g. integral or derivative terms). So how can we relate the dynamics of autonomous states to these more sophisticated control methods? The basic idea involves extending the sensory state-space to replace the sensory process st by its various orders of motion s~t=(st(0),…,st(n)) (integral, position, velocity, jerk etc, up to order n). To find these orders of motion, one must solve the stochastic realization problem.

## The stochastic realization problem

Recall that the sensory process st is a stationary stochastic process (with a Gaussian steady state). The following is a central problem in stochastic systems theory: Given a stationary stochastic process st, find a Markov process s~t, called the state process, and a function f such that
4.2st=f(s~t)for allt.
Moreover, find an Itô stochastic differential equation whose unique solution is the state process s~t. The problem of characterizing the family of all such representations is known as the stochastic realization problem [{{cite key="RSPA20210518C81" label="81." text="Mitter et al., 1981"}}].

What kind of processes st can be expressed as a function of a Markov process (4.2)?

There is a rather comprehensive theory of stochastic realization for the case where st is a Gaussian process (which occurs, for example, when xt is a Gaussian process). This theory expresses st as a linear map of an Ornstein–Uhlenbeck process [{{cite key="RSPA20210518C39" label="39." text="Pavliotis, 2014"}},{{cite key="RSPA20210518C82" label="82." text="Lindquist et al., 2015"}},{{cite key="RSPA20210518C83" doi="10.1137/0323050" label="83." text="Lindquist et al., 1985"}}]. The idea is as follows: as a mean-zero Gaussian process, st is completely determined by its autocovariance function C(t−r)=E[st⊗sr], which by stationarity only depends on |t−r|. It is well known that any mean-zero stationary Gaussian process with exponentially decaying autocovariance function is an Ornstein–Uhlenbeck process (a result sometimes known as Doob’s theorem) [{{cite key="RSPA20210518C39" label="39." text="Pavliotis, 2014"}},{{cite key="RSPA20210518C84" doi="10.2307/1968873" label="84." text="Doob, 1942"}}–{{cite key="RSPA20210518C86" label="86." text="Rey-Bellet, 2006"}}]. Thus if C equals a finite sum of exponentially decaying functions, we can express st as a linear function of several nested Ornstein–Uhlenbeck processes, i.e. as an integrator chain from control theory [{{cite key="RSPA20210518C87" label="87." text="Kryachkov et al., 2010"}},{{cite key="RSPA20210518C88" label="88." text="Zimenko et al., 2018"}}]
4.3st=f(st(0))dst(0)=f0(st(0),st(1))dt+ς0dWt(0)dst(1)=f1(st(1),st(2))dt+ς1dWt(1)⋮⋮⋮dst(n−1)=fn−1(st(n−1),st(n))dt+ςn−1dWt(n−1)dst(n)=fn(st(n))dt+ςndWt(n).

In this example, f,fi are suitably chosen linear functions, ςi are matrices and W(i) are standard Brownian motions. Thus, we can see st as the output of a continuous-time hidden Markov model, whose (hidden) states st(i) encode its various orders of motion: position, velocity, jerk etc. These are known as generalized coordinates of motion in the Bayesian filtering literature [{{cite key="RSPA20210518C89" doi="10.1016/j.neuroimage.2008.03.017" pmid="18450479" label="89." text="Friston, 2008"}}–{{cite key="RSPA20210518C91" doi="10.1155/2010/621670" label="91." text="Friston et al., 2010"}}]. See figure 10.
Figure 10.Continuous-time Hidden Markov model. This figure depicts (4.3) in a graphical format, as a Bayesian network [{{cite key="RSPA20210518C3" label="3." text="Pearl, 1998"}},{{cite key="RSPA20210518C31" doi="10.1561/2200000001" label="31." text="Wainwright et al., 2007"}}]. The encircled variables are random variables—the processes indexed at an arbitrary sequence of subsequent times t1<t2<…<t9. The arrows represent relationships of causality. In this hidden Markov model, the (hidden) state process s~t is given by an integrator chain—i.e. nested stochastic differential equations st(0),st(1),…,st(n). These processes st(i),i≥0, can, respectively, be seen as encoding the position, velocity, jerk etc, of the process st.

More generally, the state process s~t and the function f need not be linear, which enables to realize nonlinear, non-Gaussian processes st [{{cite key="RSPA20210518C89" doi="10.1016/j.neuroimage.2008.03.017" pmid="18450479" label="89." text="Friston, 2008"}},{{cite key="RSPA20210518C92" doi="10.1093/brain/awab085" pmid="33704439" label="92." text="Parr et al., 2021"}},{{cite key="RSPA20210518C93" doi="10.1137/19M1258116" label="93." text="Gomes et al., 2020"}}]. Technically, this follows as Ornstein–Uhlenbeck processes are the only stationary Gaussian Markov processes. Note that stochastic realization theory is not as well developed in this general case [{{cite key="RSPA20210518C81" label="81." text="Mitter et al., 1981"}},{{cite key="RSPA20210518C89" doi="10.1016/j.neuroimage.2008.03.017" pmid="18450479" label="89." text="Friston, 2008"}},{{cite key="RSPA20210518C93" doi="10.1137/19M1258116" label="93." text="Gomes et al., 2020"}}–{{cite key="RSPA20210518C95" doi="10.1080/17442508208833211" label="95." text="Frazho, 1982"}}].

## Stochastic control of integrator chains

Henceforth, we assume that we can express st as a function of a Markov process s~t (4.2). Inserting (4.2) into (4.1), we now see that the expected autonomous states minimize how far themselves and f(s~t) are from their target value of zero
4.4(at,μt)minimizes(a,μ)↦[f(s~t),a,μ]K[f(s~t)aμ].

Furthermore, if the state process s~t can be expressed as an integrator chain, as in (4.3), then we can interpret expected active and internal states as controlling each order of motion st(i). For example, if f is linear, these processes control each order of motion st(i) towards their target value of zero.

## PID-like control

PID control is a well-known control method in engineering [{{cite key="RSPA20210518C77" doi="10.3390/e21030257" pmid="33266972" label="77." text="Baltieri et al., 2019"}},{{cite key="RSPA20210518C80" label="80." text="Johan Åström, 1995"}}]. More than 90% of controllers in engineered systems implement either PID or PI (no derivative) control. The goal of PID control is to control a signal st(1), its integral st(0), and its derivative st(2) close to a pre-specified target value [{{cite key="RSPA20210518C77" doi="10.3390/e21030257" pmid="33266972" label="77." text="Baltieri et al., 2019"}}].

This turns out to be exactly what happens here when we consider the stochastic control of an integrator chain (4.4) with three orders of motion (n=2). When f is linear, expected autonomous states control integral, proportional and derivative processes st(0),st(1),st(2) towards their target value of zero. Furthermore, from f and K one can derive integral, proportional and derivative gains, which penalise deviations of st(0),st(1),st(2), respectively, from their target value of zero. Crucially, these control gains are simple by-products of the steady-state density and the stochastic realization problem.

Why restrict ourselves to PID control when stochastic control of integrator chains is available? It turns out that when sensory states st are expressed as a function of an integrator chain (4.3), one may get away by controlling an approximation of the true (sensory) process, obtained by truncating high orders of motion as these have less effect on the dynamics, though knowing when this is warranted is a problem in approximation theory. This may explain why integral feedback control (n=0), PI control (n=1) and PID control (n=2) are the most ubiquitous control methods in engineering applications. However, when simulating biological control—usually with highly nonlinear dynamics—it is not uncommon to consider generalized motion to fourth (n=4) or sixth (n=6) order [{{cite key="RSPA20210518C92" doi="10.1093/brain/awab085" pmid="33704439" label="92." text="Parr et al., 2021"}},{{cite key="RSPA20210518C96" doi="10.1162/NETN_a_00018" pmid="29417960" label="96." text="Friston et al., 2017"}}].

It is worth mentioning that PID control has been shown to be implemented in simple molecular systems and is becoming a popular mechanistic explanation of behaviours such as bacterial chemotaxis and robust homeostatic algorithms in biochemical networks [{{cite key="RSPA20210518C77" doi="10.3390/e21030257" pmid="33266972" label="77." text="Baltieri et al., 2019"}},{{cite key="RSPA20210518C97" doi="10.1016/j.cels.2019.08.010" pmid="31563473" label="97." text="Chevalier et al., 2019"}},{{cite key="RSPA20210518C98" doi="10.1073/pnas.97.9.4649" pmid="10781070" label="98." text="Yi et al., 2000"}}]. We suggest that this kind of behaviour emerges in Markov blankets at non-equilibrium steady state. Indeed, stationarity means that autonomous states will look as if they respond adaptively to external perturbations to preserve the steady state, and we can identify these dynamics as implementations of various forms of stochastic control (including PID-like control).

## Discussion

.In this paper, we considered the consequences of a boundary mediating interactions between states internal and external to a system. On unpacking this notion, we found that the states internal to a Markov blanket look as if they perform variational Bayesian inference, optimizing beliefs about their external counterparts. When subdividing the blanket into sensory and active states, we found that autonomous states perform active inference and various forms of stochastic control (i.e. generalizations of PID control).

## Interacting Markov blankets

The sort of inference we have described could be nuanced by partitioning the external state-space into several systems that are themselves Markov blankets (such as Markov blankets nested at several different scales [{{cite key="RSPA20210518C1" label="1." text="Hesp et al., 2019"}}]). From the perspective of internal states, this leads to a more interesting inference problem, with a more complex generative model. It may be that the distinction between the sorts of systems we generally think of as engaging in cognitive, inferential, dynamics [{{cite key="RSPA20210518C99" doi="10.1371/journal.pcbi.1000211" pmid="18989391" label="99." text="Friston, 2008"}}] and simpler systems rest upon the level of structure of the generative models (i.e. steady-state densities) that describe their inferential dynamics.

## Temporally deep inference

This distinction may speak to a straightforward extension of the treatment on offer, from simply inferring an external state to inferring the trajectories of external states. This may be achieved by representing the external process in terms of its higher orders of motion by solving the stochastic realization problem. By repeating the analysis above, internal states may be seen as inferring the position, velocity, jerk, etc of the external process, consistently with temporally deep inference in the sense of a Bayesian filter [{{cite key="RSPA20210518C91" doi="10.1155/2010/621670" label="91." text="Friston et al., 2010"}}] (a special case of which is an extended Kalman–Bucy filter [{{cite key="RSPA20210518C100" doi="10.1115/1.3662552" label="100." text="Kalman, 1960"}}]).

## Bayesian mechanics in non-Gaussian steady states

The treatment from this paper extends easily to non-Gaussian steady states, in which internal states appear to perform approximate Bayesian inference over external states. Indeed, any arbitrary (smooth) steady-state density may be approximated by a Gaussian density at one of its modes using a so-called Laplace approximation. This Gaussian density affords one with a synchronization map in closed form4 that maps the expected internal state to an approximation of the expected external state. It follows that the system can be seen as performing approximate Bayesian inference over external states—precisely, an inferential scheme known as variational Laplace [{{cite key="RSPA20210518C101" doi="10.1016/j.neuroimage.2006.08.035" pmid="17055746" label="101." text="Friston et al., 2007"}}]. We refer the interested reader to a worked-out example involving two sparsely coupled Lorenz systems [{{cite key="RSPA20210518C30" doi="10.3390/e23091220" pmid="34573845" label="30." text="Friston et al., 2021"}}]. Note that variational Laplace has been proposed as an implementation of various cognitive processes in biological systems [{{cite key="RSPA20210518C25" doi="10.1007/s00422-010-0364-z" pmid="20148260" label="25." text="Friston et al., 2010"}},{{cite key="RSPA20210518C52" doi="10.1016/j.jmp.2015.11.003" pmid="28298703" label="52." text="Bogacz, 2017"}},{{cite key="RSPA20210518C58" doi="10.1016/j.jmp.2017.09.004" label="58." text="Buckley et al., 2017"}}] accounting for several features of the brain’s functional anatomy and neural message passing [{{cite key="RSPA20210518C53" doi="10.1098/rstb.2008.0300" pmid="19528002" label="53." text="Friston et al., 2009"}},{{cite key="RSPA20210518C70" doi="10.1007/s00429-012-0475-5" pmid="23129312" label="70." text="Adams et al., 2013"}},{{cite key="RSPA20210518C99" doi="10.1371/journal.pcbi.1000211" pmid="18989391" label="99." text="Friston, 2008"}},{{cite key="RSPA20210518C102" doi="10.1098/rstb.2005.1622" pmid="15937014" label="102." text="Friston, 2005"}},{{cite key="RSPA20210518C103" doi="10.3389/fpsyg.2012.00478" pmid="23133435" label="103." text="Pezzulo, 2012"}}].

## Modelling real systems

The simulations presented here are as simple as possible and are intended to illustrate general principles that apply to all stationary processes with a Markov blanket (3.1). These principles have been used to account for synthetic data arising in more refined (and more specific) simulations of an interacting particle system [{{cite key="RSPA20210518C27" doi="10.1098/rsif.2013.0475" pmid="23825119" label="27." text="Friston, 2013"}}] and synchronization between two sparsely coupled stochastic Lorenz systems [{{cite key="RSPA20210518C30" doi="10.3390/e23091220" pmid="34573845" label="30." text="Friston et al., 2021"}}]. Clearly, an outstanding challenge is to account for empirical data arising from more interesting and complex structures. To do this, one would have to collect time-series from an organism’s internal states (e.g. neural activity), its surrounding external states, and its interface, including sensory receptors and actuators. Then, one could test for conditional independence between internal, external and blanket states (3.1) [{{cite key="RSPA20210518C104" label="104." text="Pellet et al., 2008"}}]. One might then test for the existence of a synchronization map (using lemma 2.3). This speaks to modelling systemic dynamics using stochastic processes with a Markov blanket. For example, one could learn the volatility, solenoidal flow and steady-state density in a stochastic differential equation (3.2) from data, using supervised learning [{{cite key="RSPA20210518C105" label="105." text="Tzen et al., 2019"}}].

## Conclusion

.This paper outlines some of the key relationships between stationary processes, inference and control. These relationships rest upon partitioning the world into those things that are internal or external to a (statistical) boundary, known as a Markov blanket. When equipped with dynamics, the expected internal states appear to engage in variational inference, while the expected active states appear to be performing active inference and various forms of stochastic control.

The rationale behind these findings is rather simple: if a Markov blanket derives from a steady-state density, the states of the system will look as if they are responding adaptively to external perturbations in order to recover the steady state. Conversely, well-known methods used to build adaptive systems implement the same kind of dynamics, implicitly so that the system maintains a steady state with its environment.

## Supplementary Material

Click here for additional data file.

## Bibliography

- {{cite key="RSPA20210518C1" label="1." text="Hesp et al., 2019"}} Hesp, Ramstead, Constant et al. (2019).
- {{cite key="RSPA20210518C2" doi="10.1098/rsif.2017.0792" pmid="29343629" label="2." text="Kirchhoff et al., 2018"}} Kirchhoff, Parr, Palacios et al. (2018). The Markov blankets of life: autonomy, active inference and the free energy principle J. R. Soc. Interface
- {{cite key="RSPA20210518C3" label="3." text="Pearl et al., 1998"}} Pearl (1998).
- {{cite key="RSPA20210518C4" label="4." text="Bishop et al., 2006"}} Bishop (2006).  Pattern recognition and machine learning
- {{cite key="RSPA20210518C5" label="5." text="Nicolis et al., 1977"}} Nicolis, Prigogine (1977).  Self-organization in nonequilibrium systems: from dissipative structures to order through fluctuations
- {{cite key="RSPA20210518C6" doi="10.1098/rsta.2017.0376" pmid="29891498" label="6." text="Goldbeter et al., 2018"}} Goldbeter (2018). Dissipative structures in biological systems: bistability, oscillations, spatial patterns and waves Phil. Trans. R. Soc. A
- {{cite key="RSPA20210518C7" label="7." text="Haken et al., 1978"}} Haken (1978).  Synergetics: an introduction nonequilibrium phase transitions and self-organization in physics, chemistry and biology
- {{cite key="RSPA20210518C8" label="8." text="Perunov et al., 2016"}} Perunov, Marsland, England (2016). Statistical physics of adaptation Phys. Rev. X
- {{cite key="RSPA20210518C9" label="9." text="Jeffery et al., 2019"}} Jeffery, Pollack, Rovelli (2019).
- {{cite key="RSPA20210518C10" doi="10.1063/1.4818538" pmid="24089735" label="10." text="England et al., 2013"}} England (2013). Statistical physics of self-replication J. Chem. Phys.
- {{cite key="RSPA20210518C11" doi="10.1073/pnas.2024300118" pmid="33906948" label="11." text="Skinner et al., 2021"}} Skinner, Dunkel (2021). Improved bounds on entropy production in living systems Proc. Natl Acad. Sci. USA
- {{cite key="RSPA20210518C12" doi="10.1103/PhysRevE.87.022127" pmid="23496479" label="12." text="Dunn et al., 2013"}} Dunn, Roudi (2013). Learning and inference in a nonequilibrium Ising model with hidden nodes Phys. Rev. E
- {{cite key="RSPA20210518C13" doi="10.1103/PhysRevLett.124.050601" pmid="32083919" label="13." text="Still et al., 2020"}} Still (2020). Thermodynamic cost and benefit of memory Phys. Rev. Lett.
- {{cite key="RSPA20210518C14" doi="10.1103/PhysRevLett.109.120604" pmid="23005932" label="14." text="Still et al., 2012"}} Still, Sivak, Bell et al. (2012). Thermodynamics of prediction Phys. Rev. Lett.
- {{cite key="RSPA20210518C15" label="15." text="Ueltzhöffer et al., 2020"}} Ueltzhöffer (2020).
- {{cite key="RSPA20210518C16" label="16." text="Kardeş et al., 2021"}} Kardeş, Wolpert (2021).
- {{cite key="RSPA20210518C17" doi="10.1088/1367-2630/abc5c6" label="17." text="Wolpert et al., 2020"}} Wolpert (2020). Minimal entropy production rate of interacting systems New J. Phys.
- {{cite key="RSPA20210518C18" doi="10.1103/PhysRevLett.125.200602" pmid="33258647" label="18." text="Wolpert et al., 2020"}} Wolpert (2020). Uncertainty relations and fluctuation theorems for Bayes nets Phys. Rev. Lett.
- {{cite key="RSPA20210518C19" doi="10.1209/0295-5075/125/40005" label="19." text="Crooks et al., 2019"}} Crooks, Still (2019). Marginal and conditional second laws of thermodynamics EPL (Europhys. Lett.)
- {{cite key="RSPA20210518C20" label="20." text="Horowitz et al., 2014"}} Horowitz, Esposito (2014). Thermodynamics with continuous information flow Phys. Rev. X
- {{cite key="RSPA20210518C21" doi="10.1146/neuro.2003.26.issue-1" pmid="12704222" label="21." text="Pouget et al., 2003"}} Pouget, Dayan, Zemel (2003). Inference and computation with population codes Annu. Rev. Neurosci.
- {{cite key="RSPA20210518C22" doi="10.1016/j.tins.2004.10.007" pmid="15541511" label="22." text="Knill et al., 2004"}} Knill, Pouget (2004). The Bayesian brain: the role of uncertainty in neural coding and computation Trends Neurosci.
- {{cite key="RSPA20210518C23" doi="10.1038/nrn2787" pmid="20068583" label="23." text="Friston et al., 2010"}} Friston (2010). The free-energy principle: a unified brain theory? Nat. Rev. Neurosci.
- {{cite key="RSPA20210518C24" doi="10.1038/4580" pmid="10195184" label="24." text="Rao et al., 1999"}} Rao, Ballard (1999). Predictive coding in the visual cortex: a functional interpretation of some extra-classical receptive-field effects Nat. Neurosci.
- {{cite key="RSPA20210518C25" doi="10.1007/s00422-010-0364-z" pmid="20148260" label="25." text="Friston et al., 2010"}} Friston, Daunizeau, Kilner et al. (2010). Action and behavior: a free-energy formulation Biol. Cybern.
- {{cite key="RSPA20210518C26" doi="10.1162/netn_a_00175" pmid="33688613" label="26." text="Friston et al., 2020"}} Friston, Fagerholm, Zarghami et al. (2020).
- {{cite key="RSPA20210518C27" doi="10.1098/rsif.2013.0475" pmid="23825119" label="27." text="Friston et al., 2013"}} Friston (2013). Life as we know it J. R. Soc. Interface
- {{cite key="RSPA20210518C28" doi="10.1098/rsta.2019.0159" pmid="31865883" label="28." text="Parr et al., 2020"}} Parr, Da Costa, Friston (2020). Markov blankets, information geometry and stochastic thermodynamics Phil. Trans. R. Soc. A
- {{cite key="RSPA20210518C29" label="29." text="Friston et al., 2019"}} Friston (2019).
- {{cite key="RSPA20210518C30" doi="10.3390/e23091220" pmid="34573845" label="30." text="Friston et al., 2021"}} Friston, Heins, Ueltzhöffer et al. (2021). Stochastic Chaos and Markov blankets Entropy
- {{cite key="RSPA20210518C31" doi="10.1561/2200000001" label="31." text="Wainwright et al., 2007"}} Wainwright, Jordan (2007). Graphical models, exponential families, and variational inference Found. Trends Mach. Learn.
- {{cite key="RSPA20210518C32" label="32." text="Eaton et al., 2007"}} Eaton (2007).  Multivariate statistics: a vector space approach
- {{cite key="RSPA20210518C33" label="33." text="Parr et al., 2019"}} Parr (2019).
- {{cite key="RSPA20210518C34" doi="10.1016/S0896-6273(00)80700-X" pmid="10197525" label="34." text="Meister et al., 1999"}} Meister, Berry (1999). The neural code of the retina Neuron
- {{cite key="RSPA20210518C35" doi="10.1017/S0025557200086460" label="35." text="James et al., 1978"}} James (1978). The generalised inverse Math. Gaz.
- {{cite key="RSPA20210518C36" label="36." text="Aguilera et al., 2021"}} Aguilera, Millidge, Tschantz et al. (2021).
- {{cite key="RSPA20210518C37" doi="10.1137/090770527" label="37." text="Mattingly et al., 2010"}} Mattingly, Stuart, Tretyakov (2010). Convergence of numerical time-averaging and stationary measures via Poisson equations SIAM J. Numer. Anal.
- {{cite key="RSPA20210518C38" label="38." text="Rogers et al., 2000"}} Rogers, Williams (2000).  Diffusions, Markov processes, and martingales, volume 1: foundations
- {{cite key="RSPA20210518C39" label="39." text="Pavliotis et al., 2014"}} Pavliotis (2014).  Stochastic processes and applications: diffusion processes, the Fokker-Planck and Langevin equations
- {{cite key="RSPA20210518C40" doi="10.1214/18-AOS1715" label="40." text="Bierkens et al., 2019"}} Bierkens, Fearnhead, Roberts (2019). The Zig-Zag process and super-efficient sampling for Bayesian analysis of big data Ann. Stat.
- {{cite key="RSPA20210518C41" doi="10.1214/16-AAP1217" label="41." text="Bierkens et al., 2017"}} Bierkens, Roberts (2017). A piecewise deterministic scaling limit of lifted Metropolis–Hastings in the Curie–Weiss model Ann. Appl. Probab.
- {{cite key="RSPA20210518C42" doi="10.1080/01621459.2017.1294075" label="42." text="Bouchard-Côté et al., 2018"}} Bouchard-Côté, Vollmer, Doucet (2018). The bouncy particle sampler: a nonreversible rejection-free Markov chain Monte Carlo method J. Am. Stat. Assoc.
- {{cite key="RSPA20210518C43" label="43." text="Edward et al., 2004"}} Edward Rasmussen (2004).
- {{cite key="RSPA20210518C44" label="44." text="Arnold et al., 1998"}} Arnold (1998).  Random dynamical systems
- {{cite key="RSPA20210518C45" doi="10.3390/e23030293" pmid="33673663" label="45." text="Biehl et al., 2021"}} Biehl, Pollock, Kanai (2021). A technical critique of some parts of the free energy principle Entropy
- {{cite key="RSPA20210518C46" doi="10.3390/e23081076" pmid="34441216" label="46." text="Friston et al., 2021"}} Friston, Da Costa, Parr (2021). Some interesting observations on the free energy principle Entropy
- {{cite key="RSPA20210518C47" doi="10.1103/PhysRevE.94.052216" pmid="27967088" label="47." text="Jafri et al., 2016"}} Jafri, Singh, Ramaswamy (2016). Generalized synchrony of coupled stochastic processes with multiplicative noise Phys. Rev. E
- {{cite key="RSPA20210518C48" doi="10.1016/j.physd.2006.12.004" label="48." text="Cumin et al., 2007"}} Cumin, Unsworth (2007). Generalising the Kuramoto model for the study of neuronal synchronisation in the brain Physica D
- {{cite key="RSPA20210518C49" doi="10.1038/s41598-019-42821-7" pmid="31040386" label="49." text="Palacios et al., 2019"}} Palacios, Isomura, Parr et al. (2019). The emergence of synchrony in networks of mutually inferring neurons Sci. Rep.
- {{cite key="RSPA20210518C50" doi="10.1103/PhysRevA.86.012103" label="50." text="Bartlett et al., 2012"}} Bartlett, Rudolph, Spekkens (2012). Reconstruction of Gaussian quantum mechanics from Liouville mechanics with an epistemic restriction Phys. Rev. A
- {{cite key="RSPA20210518C51" doi="10.1214/aoms/1177729694" label="51." text="Kullback et al., 1951"}} Kullback, Leibler (1951). On information and sufficiency Ann. Math. Stat.
- {{cite key="RSPA20210518C52" doi="10.1016/j.jmp.2015.11.003" pmid="28298703" label="52." text="Bogacz et al., 2017"}} Bogacz (2017). A tutorial on the free-energy framework for modelling perception and learning J. Math. Psychol.
- {{cite key="RSPA20210518C53" doi="10.1098/rstb.2008.0300" pmid="19528002" label="53." text="Friston et al., 2009"}} Friston, Kiebel (2009). Predictive coding under the free-energy principle Phil. Trans. R. Soc. B
- {{cite key="RSPA20210518C54" doi="10.1016/j.neuron.2018.10.004" pmid="30482692" label="54." text="Chao et al., 2018"}} Chao, Takaura, Wang et al. (2018). Large-scale cortical networks for hierarchical prediction and prediction error in the primate brain Neuron
- {{cite key="RSPA20210518C55" doi="10.1016/j.neuron.2013.09.009" pmid="24139048" label="55." text="Iglesias et al., 2013"}} Iglesias, Mathys, Brodersen et al. (2013). Hierarchical prediction errors in midbrain and basal forebrain during sensory learning Neuron
- {{cite key="RSPA20210518C56" doi="10.1016/j.neuron.2011.02.027" pmid="21435563" label="56." text="Daw et al., 2011"}} Daw, Gershman, Seymour et al. (2011). Model-based influences on humans’ choices and striatal prediction errors Neuron
- {{cite key="RSPA20210518C57" doi="10.1080/01621459.2017.1285773" label="57." text="Blei et al., 2017"}} Blei, Kucukelbir, McAuliffe (2017). Variational inference: a review for statisticians J. Am. Stat. Assoc.
- {{cite key="RSPA20210518C58" doi="10.1016/j.jmp.2017.09.004" label="58." text="Buckley et al., 2017"}} Buckley, Kim, McGregor et al. (2017). The free energy principle for action and perception: a mathematical review J. Math. Psychol.
- {{cite key="RSPA20210518C59" label="59." text="Beal et al., 2003"}} Beal (2003).
- {{cite key="RSPA20210518C60" doi="10.1016/S0034-4877(16)30031-3" label="60." text="Ottobre et al., 2016"}} Ottobre (2016). Markov chain Monte Carlo and irreversibility Rep. Math. Phys.
- {{cite key="RSPA20210518C61" doi="10.1088/0951-7715/28/7/2081" label="61." text="Rey-Bellet et al., 2015"}} Rey-Bellet, Spiliopoulos (2015). Irreversible Langevin samplers and variance reduction: a large deviation approach Nonlinearity
- {{cite key="RSPA20210518C62" doi="10.1167/6.4.13" pmid="16889482" label="62." text="Schwartz et al., 2006"}} Schwartz, Pillow, Rust et al. (2006). Spike-triggered neural characterization J. Vis.
- {{cite key="RSPA20210518C63" doi="10.1523/JNEUROSCI.10-03-00826.1990" pmid="2319304" label="63." text="Sayer et al., 1990"}} Sayer, Friedlander, Redman (1990). The time course and amplitude of EPSPs evoked at synapses between pairs of CA3/CA1 neurons in the hippocampal slice J. Neurosci.: Off. J. Soc. Neurosci.
- {{cite key="RSPA20210518C64" label="64." text="Luck et al., 2014"}} Luck (2014).  An introduction to the event-related potential technique
- {{cite key="RSPA20210518C65" doi="10.1007/s00422-018-0785-7" pmid="30350226" label="65." text="Ueltzhöffer et al., 2018"}} Ueltzhöffer (2018). Deep active inference Biol. Cybern.
- {{cite key="RSPA20210518C66" doi="10.1016/j.jmp.2020.102348" label="66." text="Millidge et al., 2020"}} Millidge (2020). Deep active inference as variational policy gradients J. Math. Psychol.
- {{cite key="RSPA20210518C67" doi="10.3389/frai.2020.509354" pmid="33733195" label="67." text="Conor et al., 2020"}} Conor Heins, Berk Mirza, Parr et al. (2020). Deep active inference and scene construction Front. Artif. Intell.
- {{cite key="RSPA20210518C68" label="68." text="Lanillos et al., 2020"}} Lanillos, Pages, Cheng (2020).
- {{cite key="RSPA20210518C69" label="69." text="Verbelen et al., 2020"}} Verbelen, Lanillos, Buckley et al. (2020).  Active inference: first international workshop, IWAI 2020, co-located with ECML/PKDD 2020, Ghent, Belgium, September 14, 2020, proceedings
- {{cite key="RSPA20210518C70" doi="10.1007/s00429-012-0475-5" pmid="23129312" label="70." text="Adams et al., 2013"}} Adams, Shipp, Friston (2013). Predictions not commands: active inference in the motor system Brain Struct. Funct.
- {{cite key="RSPA20210518C71" doi="10.1109/LSP.2016." label="71." text="Pezzato et al., 2020"}} Pezzato, Ferrari, Corbato (2020). A novel adaptive controller for robot manipulators based on active inference IEEE Rob. Autom. Lett.
- {{cite key="RSPA20210518C72" label="72." text="Oliver et al., 2021"}} Oliver, Lanillos, Cheng (2021).
- {{cite key="RSPA20210518C73" doi="10.1007/s10955-013-0769-x" label="73." text="Lelièvre et al., 2013"}} Lelièvre, Nier, Pavliotis (2013). Optimal non-reversible linear drift for the convergence to equilibrium of a diffusion J. Stat. Phys.
- {{cite key="RSPA20210518C74" label="74." text="Koudahl et al., 2020"}} Koudahl, Vries (2020).
- {{cite key="RSPA20210518C75" doi="10.1016/j.neuron.2011.10.018" pmid="22078508" label="75." text="Friston et al., 2011"}} Friston (2011). What is optimal about motor control? Neuron
- {{cite key="RSPA20210518C76" label="76." text="Sancaktar et al., 2020"}} Sancaktar, van Gerven, Lanillos (2020).
- {{cite key="RSPA20210518C77" doi="10.3390/e21030257" pmid="33266972" label="77." text="Baltieri et al., 2019"}} Baltieri, Buckley (2019). PID control as a process of active inference with linear generative models Entropy
- {{cite key="RSPA20210518C78" label="78." text="Kosinski et al., 2013"}} Kosinski (2013). A literature review on reaction time Clemson Univ.
- {{cite key="RSPA20210518C79" label="79." text="Roskilly et al., 2015"}} Roskilly, Mikalsen (2015).  Marine systems identification, modeling and control
- {{cite key="RSPA20210518C80" label="80." text="Johan et al., 1995"}} Johan Åström (1995).
- {{cite key="RSPA20210518C81" label="81." text="Mitter et al., 1981"}} Mitter, Picci, Lindquist (1981).
- {{cite key="RSPA20210518C82" label="82." text="Lindquist et al., 2015"}} Lindquist, Picci (2015).  Linear stochastic systems: a geometric approach to modeling, estimation and identification
- {{cite key="RSPA20210518C83" doi="10.1137/0323050" label="83." text="Lindquist et al., 1985"}} Lindquist, Picci (1985). Realization theory for multivariate stationary gaussian processes SIAM J. Control Optim.
- {{cite key="RSPA20210518C84" doi="10.2307/1968873" label="84." text="Doob et al., 1942"}} Doob (1942). The Brownian movement and stochastic equations Ann. Math.
- {{cite key="RSPA20210518C85" label="85." text="Chen et al., 2014"}} Chen Wang, Uhlenbeck (2014).
- {{cite key="RSPA20210518C86" label="86." text="Rey-Bellet et al., 2006"}} Rey-Bellet (2006).
- {{cite key="RSPA20210518C87" label="87." text="Kryachkov et al., 2010"}} Kryachkov, Polyakov, Strygin (2010).
- {{cite key="RSPA20210518C88" label="88." text="Zimenko et al., 2018"}} Zimenko, Polyakov, Efimo et al. (2018).
- {{cite key="RSPA20210518C89" doi="10.1016/j.neuroimage.2008.03.017" pmid="18450479" label="89." text="Friston et al., 2008"}} Friston (2008). Variational filtering NeuroImage
- {{cite key="RSPA20210518C90" doi="10.1016/j.neuroimage.2008.02.054" pmid="18434205" label="90." text="Friston et al., 2008"}} Friston, Trujillo-Barreto, Daunizeau (2008). DEM: a variational treatment of dynamic systems NeuroImage
- {{cite key="RSPA20210518C91" doi="10.1155/2010/621670" label="91." text="Friston et al., 2010"}} Friston, Stephan, Li et al. (2010). Generalised filtering Math. Probl. Eng.
- {{cite key="RSPA20210518C92" doi="10.1093/brain/awab085" pmid="33704439" label="92." text="Parr et al., 2021"}} Parr, Limanowski, Rawji et al. (2021). The computational neurology of movement under active inference Brain
- {{cite key="RSPA20210518C93" doi="10.1137/19M1258116" label="93." text="Gomes et al., 2020"}} Gomes, Pavliotis, Vaes (2020). Mean field limits for interacting diffusions with colored noise: phase transitions and spectral numerical methods Multiscale Model. Simul.
- {{cite key="RSPA20210518C94" doi="10.1080/17442508908833550" label="94." text="Tayor et al., 1989"}} Tayor, Pavon (1989). On the nonlinear stochastic realization problem Stoch. Stoch. Rep.
- {{cite key="RSPA20210518C95" doi="10.1080/17442508208833211" label="95." text="Frazho et al., 1982"}} Frazho (1982). On stochastic realization theory Stochastics
- {{cite key="RSPA20210518C96" doi="10.1162/NETN_a_00018" pmid="29417960" label="96." text="Friston et al., 2017"}} Friston, Parr, de Vries (2017). The graphical brain: belief propagation and active inference Netw. Neurosci.
- {{cite key="RSPA20210518C97" doi="10.1016/j.cels.2019.08.010" pmid="31563473" label="97." text="Chevalier et al., 2019"}} Chevalier, Gómez-Schiavon, Ng et al. (2019). Design and analysis of a proportional-integral-derivative controller with biological molecules Cell Syst.
- {{cite key="RSPA20210518C98" doi="10.1073/pnas.97.9.4649" pmid="10781070" label="98." text="Yi et al., 2000"}} Yi, Huang, Simon et al. (2000). Robust perfect adaptation in bacterial chemotaxis through integral feedback control Proc. Natl Acad. Sci. USA
- {{cite key="RSPA20210518C99" doi="10.1371/journal.pcbi.1000211" pmid="18989391" label="99." text="Friston et al., 2008"}} Friston (2008). Hierarchical models in the brain PLoS Comput. Biol.
- {{cite key="RSPA20210518C100" doi="10.1115/1.3662552" label="100." text="Kalman et al., 1960"}} Kalman (1960). A new approach to linear filtering and prediction problems J. Basic Eng.
- {{cite key="RSPA20210518C101" doi="10.1016/j.neuroimage.2006.08.035" pmid="17055746" label="101." text="Friston et al., 2007"}} Friston, Mattout, Trujillo-Barreto et al. (2007). Variational free energy and the Laplace approximation NeuroImage
- {{cite key="RSPA20210518C102" doi="10.1098/rstb.2005.1622" pmid="15937014" label="102." text="Friston et al., 2005"}} Friston (2005). A theory of cortical responses Phil. Trans. R. Soc. B
- {{cite key="RSPA20210518C103" doi="10.3389/fpsyg.2012.00478" pmid="23133435" label="103." text="Pezzulo et al., 2012"}} Pezzulo (2012). An active inference view of cognitive control Front. Psychol.
- {{cite key="RSPA20210518C104" label="104." text="Pellet et al., 2008"}} Pellet, Elisseeff (2008). Using Markov blankets for causal structure learning J. Mach. Learn. Res.
- {{cite key="RSPA20210518C105" label="105." text="Tzen et al., 2019"}} Tzen, Raginsky (2019).
- {{cite key="RSPA20210518C106" label="106." text="Horn et al., 2012"}} Horn (2012).  Matrix analysis
- {{cite key="RSPA20210518C107" label="107." text="Rogers et al., 2000"}} Rogers, Williams (2000).  Diffusions, Markov processes and martingales: volume 2: Itô calculus
- {{cite key="RSPA20210518C108" label="108." text="Øksendal et al., 2003"}} Øksendal (2003).  Stochastic differential equations: an introduction with applications
- {{cite key="RSPA20210518C109" label="109." text="Graham et al., 1977"}} Graham (1977). Covariant formulation of non-equilibrium statistical thermodynamics Z. Phys. B Condens. Matter
- {{cite key="RSPA20210518C110" doi="10.1007/BF02183738" label="110." text="Eyink et al., 1996"}} Eyink, Lebowitz, Spohn (1996). Hydrodynamics and fluctuations outside of local equilibrium: driven diffusive systems J. Stat. Phys.
- {{cite key="RSPA20210518C111" doi="10.1088/0305-4470/37/3/L01" label="111." text="Ao et al., 2004"}} Ao (2004). Potential in stochastic differential equations: novel construction J. Phys. A: Math. Gen.
- {{cite key="RSPA20210518C112" doi="10.1063/1.4803847" label="112." text="Qian et al., 2013"}} Qian (2013). A decomposition of irreversible diffusion processes without detailed balance J. Math. Phys.
- {{cite key="RSPA20210518C113" label="113." text="Ma et al., 2015"}} Ma, Chen, Fox (2015).
- {{cite key="RSPA20210518C114" label="114." text="Barp et al., 2021"}} Barp, Takao, Betancourt et al. (2021).
- {{cite key="RSPA20210518C115" label="115." text="Chaudhari et al., 2018"}} Chaudhari, Soatto (2018).
- {{cite key="RSPA20210518C116" doi="10.1007/s42519-020-00120-9" label="116." text="Dai et al., 2020"}} Dai, Zhu (2020). On large batch training and sharp minima: a Fokker–Planck perspective J. Stat. Theory Pract.
- {{cite key="RSPA20210518C117" doi="10.1016/0040-6031(94)02143-C" label="117." text="Aoki et al., 1995"}} Aoki (1995). Entropy production in living systems: from organisms to ecosystems Thermochim. Acta
- {{cite key="RSPA20210518C118" doi="10.1214/aop/1176992362" label="118." text="Haussmann et al., 1986"}} Haussmann, Pardoux (1986). Time reversal of diffusions Ann. Probab.
- {{cite key="RSPA20210518C119" label="119." text="Risken et al., 1996"}} Risken, Frank (1996).  The Fokker-Planck equation: methods of solution and applications
- {{cite key="RSPA20210518C120" label="120." text="120."}}  ().
