---
title: "A free energy principle for generic quantum systems , Progress in Biophysics and Molecular Biology , 173: 36-59"
year: "2022"
doi: ""
source_format: "latex"
source_path: "levin_archive\papers\2022FieldsAFreeEnergyPrincipleForGenericQuantumSystemsLatex"
quality: "ok"
quality_reasons: ""
license: ""
license_url: ""
license_source: "none"
redistribution: "unknown"
oa_status: ""
---

# A free energy principle for generic quantum systems , Progress in Biophysics and Molecular Biology , 173: 36-59

## Abstract

The Free Energy Principle (FEP) states that under suitable conditions of weak coupling, random dynamical systems with sufficient degrees of freedom will behave so as to minimize an upper bound, formalized as a variational free energy, on surprisal (a.k.a., self-information). This upper bound can be read as a Bayesian prediction error. Equivalently, its negative is a lower bound on Bayesian model evidence (a.k.a., marginal likelihood). In short, certain random dynamical systems evince a kind of self-evidencing. Here, we reformulate the FEP in the formal setting of spacetime-background free, scale-free quantum information theory. We show how generic quantum systems can be regarded as observers, which with the standard freedom of choice assumption become agents capable of assigning semantics to observational outcomes. We show how such agents minimize Bayesian prediction error in environments characterized by uncertainty, insufficient learning, and quantum contextuality. We show that in its quantum-theoretic formulation, the FEP is asymptotically equivalent to the Principle of Unitarity. Based on these results, we suggest that biological systems employ quantum coherence as a computational resource and -- implicitly -- as a communication resource. We summarize a number of problems for future research, particularly involving the resources required for classical communication and for detecting and responding to quantum context switches. 

## Introduction

Since its introduction as a theory of brain function {{cite key="friston:05" text="friston:05"}} {{cite key="friston:06" text="friston:06"}} {{cite key="friston:07" text="friston:07"}} {{cite key="friston:10" text="friston:10"}}, the variational Free Energy Principle (FEP) has been extended into an explanatory framework for living systems at all scales {{cite key="friston:13" text="friston:13"}} {{cite key="friston:17" text="friston:17"}} {{cite key="ramstead:18" text="ramstead:18"}} {{cite key="ramstead:19" text="ramstead:19"}} {{cite key="kuchling:20" text="kuchling:20"}}, and shown to characterize, in its most general form, all random dynamical systems that remain measurable, and hence identifiable as persistent and separable entities, over macroscopic times {{cite key="friston:19" text="friston:19"}}. To summarize, it is shown in {{cite key="friston:19" text="friston:19"}} that any system that has a non-equilibrium steady state (NESS) solution to its density dynamics i) possesses an internal dynamics that is conditionally independent of the dynamics of its environment, and ii) will continuously ``self-evidence'' by returning its state to (the vicinity of) its NESS. The FEP is the statement that any measurable, i.e. bounded and macroscopically persistent, system will behave so as to satisfy these requirements. Self-organization, the FEP tells us, is not a rare, special case, but a ubiquitous feature of physical systems with sufficient dynamical stability to be called ``things.'' All ``things,'' in particular, self-organize Markov blankets (MBs; see {{cite key="clark:17" text="clark:17"}} for an informal review) comprising ``sensory'' states that encode incoming information and thus mediate the influence of external states on internal states, and ``active'' states that encode outgoing information and thus mediate the influence of internal states on external states. This partitioning of ``things'' into internal and MB states means that every ``thing'' can be construed as a certain kind of ``particle'' -- a particle that is in open exchange with external states via its MB. In short, the MB of any such ``particle'' underwrites conditional independence between its internal states and the external states of its environment by localizing and thereby restricting information exchange; hence, the MB can be viewed as separating internal from external states, while mediating their exchange.

As noted in {{cite key="friston:19" text="friston:19"}}, generalizing the FEP to characterize the behavior of all ``things'' substantialy weakens the traditional distinction between ``cognition'' and merely ``physical'' dynamics, and hence weakens the even deeper, pretheoretical {{cite key="scholl:00" text="scholl:00"}} distinction between ``agents'' and mere ``objects'' {{cite key="fgl:21" text="fgl:21"}}. Treating physical interaction as information exchange -- ``observation'' of the environment followed by ``action'' upon it -- redescribes the ``mechanical'' process of returning to the NESS -- as a random global (a.k.a., pullback) attractor -- in terms of inference. This can be read as ``active inference'' {{cite key="friston:10" text="friston:10"}} {{cite key="friston:13" text="friston:13"}} {{cite key="friston:17" text="friston:17"}} {{cite key="friston:19" text="friston:19"}} in which the existential integrity of the MB, and hence of the ``self'' -- ``world'' distinction {{cite key="levin:20" text="levin:20"}}, can be maintained in the face of environmental fluctuations by changing internal states (via sensory states: c.f., perception) or changing external states (via active states: c.f., action). It refocuses the discussion, in other words, from abstract trajectories (or flows) in state space to the MB itself as a concrete locus of ``identity'' in the form of persistent measurability, and hence of ``self-evidencing'' via active inference to maintain that identity.

The idea that all physical systems, including the environment at large, can be considered ``observers'' that also act on their surroundings to ``prepare'' them for subsequent observations has become commonplace in quantum theory, largely replacing the ``wave-function collapse'' postulate of traditional quantum mechanics {{cite key="vonN:55" text="vonN:55"}} with interaction-induced decoherence (i.e., dissipation of quantum coherence) as the generator of classical information {{cite key="omnes:92" text="omnes:92"}} {{cite key="zurek:98" text="zurek:98"}} {{cite key="zurek:03" text="zurek:03"}} {{cite key="schloss:03" text="schloss:03"}} {{cite key="schloss:07" text="schloss:07"}}. Indeed while quantum theory was originally developed -- and is still widely regarded -- as a theory specifically applicable at the atomic scale and below, since the pioneering work of Wheeler {{cite key="wheeler:83" text="wheeler:83"}}, Feynman {{cite key="feynman:82" text="feynman:82"}}, and Deutsch {{cite key="deutsch:85" text="deutsch:85"}}, it has, over the past few decades, been reformulated as a scale-free information theory {{cite key="nielsen:00" text="nielsen:00"}} {{cite key="hardy:01" text="hardy:01"}} {{cite key="fuchs:03" text="fuchs:03"}} {{cite key="brassard:05" text="brassard:05"}} {{cite key="chiribella:11" text="chiribella:11"}} {{cite key="masanes:11" text="masanes:11"}} and is increasingly viewed as a theory of the process of observation itself {{cite key="fuchs:13" text="fuchs:13"}} {{cite key="grinbaum:17" text="grinbaum:17"}} {{cite key="mermin:18" text="mermin:18"}} {{cite key="muller:20" text="muller:20"}} {{cite key="fg:20" text="fg:20"}} {{cite key="fgm:21" text="fgm:21"}}. This newer understanding of quantum theory fits comfortably with the generalization of the FEP, and hence of self-evidencing and active inference, to all ``things'' as outlined in {{cite key="friston:19" text="friston:19"}}, and with the general view of observation under uncertainty as inference.

In what follows, we take the natural next step from {{cite key="friston:19" text="friston:19"}}, formulating the FEP as a generic principle of quantum information theory. We show, in particular, that the FEP emerges naturally in any setting in which an ``agent" or ``particle'' deploys quantum reference frames (QRFs), namely, physical systems that give observational outcomes an operational semantics {{cite key="aharonov:84" text="aharonov:84"}} {{cite key="bartlett:07" text="bartlett:07"}}, to identify and characterize the states of other systems in its environment. This reformulation removes two central assumptions of the formulation in terms of random dynamical systems employed in {{cite key="friston:19" text="friston:19"}}: the assumption of a spacetime embedding (or ``background'' in quantum-theoretic language) and the assumption of ``objective'' or observer-independent randomness. It further reveals a deep relationship between the ideas of local ergodicity and system identifiability, and hence the idea of ``thingness'' highlighted in {{cite key="friston:19" text="friston:19"}}, and the quantum-theoretic idea of separability, i.e., the absence of quantum entanglement, between physical systems. 

Any quantum system that can be distinguished from its environment over time can, therefore, be regarded as self-organizing and self-evidencing as described in {{cite key="friston:19" text="friston:19"}}. We then show that when the FEP is taken to an asymptotic limit, it drives systems away from separability towards entanglement, and hence towards a supraclassical statistical coupling between each ``thing'' and its environment -- between the observer and the observed. In this, the FEP reproduces the Principle of Unitary, i.e. the Principle of Conservation of Information, which similarly drives all interacting systems asymptotically toward entanglement. Hence the FEP is, in an important sense, an alternative statement of the Principle of Unitarity, the most fundamental principle of quantum theory. It therefore applies to a much broader array of systems than would fall under an intuitive idea of ``thingness,'' e.g. to quantum fields, and applies in principle from the Planck scale to cosmological scales. Formulating the FEP as a generic principle of quantum information theory thus substantially expands the range of systems to which ``cognitive'' or information-processing concepts reasonably apply.

We begin by reviewing in the basic principles of quantum theory from an information-theoretic perspective, limiting the formalism to focus on the physical meaning of the theory. Using the category-theoretic {{cite key="adamek:04" text="adamek:04"}} {{cite key="awodey:10" text="awodey:10"}} formalism of Channel Theory -- developed by Barwise and Seligman {{cite key="barwise:97" text="barwise:97"}} to formalize the operational semantics of natural languages -- we develop a generic formal representation of QRFs and show how the noncommutativity of QRFs induces quantum contextuality {{cite key="kochen:67" text="kochen:67"}} {{cite key="mermin:93" text="mermin:93"}}, a nonclassical effect demonstrating the presence of entanglement between distinct physical degrees of freedom. We develop in a generic, formal description of how one quantum system identifies another quantum system as a persistent entity -- a ``thing'' -- and measures, records, and compares its states by deploying specific sequences of QRFs. This identification and measurement process depends critically on breaking thermodynamic symmetries, and therefore on system-specific flows of energy. These sections together provide a representation of generic quantum systems as observers, or in the language of Gell-Mann and Hartle {{cite key="gmh:89" text="gmh:89"}} ``information gathering and using systems'' (IGUSs), that is free of scale and spacetime embedding (i.e. ``background'') dependent assumptions. It also treats all probabilities as observer-relative. We then show in how the FEP emerges in this setting and analyze its asymptotic behavior; in particular, we consider how the FEP addresses the fundamental problem posed by quantum context switches. We conclude in by discussing the relevance of these results to a scale-independent understanding of biological systems as ``particles'' that interact with other ``particles,'' whether these are other organisms, ``objects,'' or an undifferentiated environment. We consider in particular the circumstances in which this ``particle'' nature can break down, and suggest that well-designed experiments may be expected to detect quantum context switches or violations of the Bell {{cite key="bell:64" text="bell:64"}} or Leggett-Garg {{cite key="emary:13" text="emary:13"}} inequalities, any of which indicate entanglement, by macroscopic biological systems under ordinary conditions.

## Physical interaction as information exchange

 

### What is ``quantum''?

When physical interaction is viewed as information exchange, why it is ``quantum'' becomes obvious: the fundamental quantum of information is one bit, one unit of entropy, that one system exchanges with another. One bit, one quantum of information, is the answer to one yes/no question. Planck's quantum of action $$ is then naturally regarded as the action (energy $$ time) required to obtain one bit via any physical interaction. The energy required to irreversibly obtain one bit, i.e., to receive and irreversibly record one bit, is given by Landauer's Principle as $ 2 k_B T$, with $k_B$ Boltzmann's constant and $T$ temperature {{cite key="landauer:61" text="landauer:61"}} {{cite key="landauer:99" text="landauer:99"}} {{cite key="bennett:82" text="bennett:82"}}. The (minimum) time to irreversibly obtain one bit is then $ /2 k_B T$, roughly 30 fs at 310 K. For comparison, the thermal dissipation time (in 3d space) due to time-energy uncertainty is $ /2 2 k_B T$ {{cite key="lloyd:00" text="lloyd:00"}}, roughly 50 fs at 310 K. These values define a minimal timescale for biologically-relevant, irreversible information processing, roughly the timescale of molecular-bond vibrational modes {{cite key="zwier:10" text="zwier:10"}} and an order of magnitude shorter than photon-capture timescales {{cite key="wang:94" text="wang:94"}}.

Viewing all physical interaction as information exchange -- and the bit as the fundamental ``quantum'' of information -- has the immediate consequence that interaction discretizes the state spaces of all observable degrees of freedom. Given a set of mutually-commuting, binary-valued observables, i.e., quantum operators implementing yes/no questions as described below, a discrete state space for any observed system is constructed by assigning a basis vector to each possible outcome (yes or no, +1 or -1) for each observable. These are finite-dimensional Hilbert spaces. While Hilbert spaces with either finite or infinite dimension are introduced ad hoc in traditional quantum mechanics {{cite key="vonN:55" text="vonN:55"}}, finite-dimensional Hilbert spaces emerge naturally from the process of observation in the information theory. As Fuchs puts it, infinite dimensional Hilbert spaces are, from an information perspective, merely a ``useful artifice'' permitting computation with differential equations {{cite key="fuchs:10" text="fuchs:10"}}. Hence in what follows, all Hilbert space dimensions will be finite dimensional.

### Unitarity

The fundamental axiom of quantum theory is unitarity, again introduced ad hoc in traditional treatments. If $U$ is an isolated system, its time propagator is a unitary operator:

 
_U = e^- ( / ) H_U t,

where $H_U$ is the ``internal'' Hamiltonian (i.e. energy) operator satisfying the Schr "odinger equation:

 
 ( / t) U(t) = H_U U(t) ,

where $|U(t) $ is the time-dependent state of $U$. When $H_U$ and hence $_U$ are time-invariant, solutions have the form:

 
 U(t) = e^- t U(0) ,

where $ U(0) $ is an initial ($t = 0$) state. This Eq. describes a phase rotation by $$ per unit time $t$ in the Hilbert space $_U$; the initial state $ U(0) $ is preserved ``up to'' this phase rotation. The dimension $d = (_U)$ is the number of basis vectors of $_U$ and is, by definition, the quantity (in bits) of observable information encoded by the state $ U(0) $. The number $d$ is clearly invariant under the phase rotation given by Eq. ; hence the phase rotation is not an observable. Unitary evolution as defined by Eq. is, therefore, simply evolution over time that conserves observable information. Hence, the fundamental axiom of quantum theory is not ad hoc at all: it is the Principle that observable information, like energy, is neither created nor destroyed by physical processes.

The appearance of the ``imaginary'' unit $$ in Eq. - and the use of Hilbert spaces over the complex field $$ are standard in quantum theory but are often considered a mere convenience; compelling arguments for their necessity have only been developed recently {{cite key="moretti:17" text="moretti:17"}} {{cite key="renou:21" text="renou:21"}}. They can, however, be given a straightforward interpretation: they emphasize that the phase rotation implemented by $_U$ is not an observable dynamics and that the ``external'' time $t$ in these equations is not an observable, clock-referenced time. Indeed, no classical information -- no observational outcome -- has yet been obtained in the setting defined by Eq. - . Characterizing observation as a process generating classical outcomes as a result requires an additional assumption of separability as outlined below.

### Separability and holographic encoding

Let $U$ be an isolated system as above, and let $U = AB$ be a bipartite decomposition of $U$, i.e. the Hilbert space $_U = _A _B$. At a fixed time $t$, any such bipartite decomposition can be characterized by an entanglement entropy:

 
 ( AB ) = - _i _i ^2 _2 ( _i ^2 ),

where the coefficients $_i$ are the Schmidt coefficients given by:

 
 AB = _i^m _i u_i _A v_i _B,

where the label $B$ is assigned so that $m = (_B ) (_A )$ and the $ u_i _A$ and $ v_i _B$ are orthonormal states of $A$ and $B$ respectively. The entanglement entropy $ ( AB )$ is a mutual information measure that detects quantum correlation or ``coherence'' between $A$ and $B$. If $ ( AB ) = 0$, the joint state factors as $ AB = A B $ and hence is separable; otherwise the joint state is entangled. Separable states are also called decoherent; entangled states are coherent. Heuristically, a joint state $|AB $ is separable if the individual states $|A $ and $|B $ can be determined by independent measurements. If $|AB $ is entangled, interactions with $A$ and $B$, including measurements, are no longer independent; this lack of independence can be detected {{cite key="bell:64" text="bell:64"}} and is the empirical basis for demonstrating entanglement {{cite key="aspect:82" text="aspect:82"}} as discussed in below. 

Extending Eq. to all times and all bipartite decompositions of $U$ gives a representation of the time-dependent entanglement structure of $U$. As $t $ the unitary dynamics of Eq. will drive $U$ toward maximal entanglement, i.e. $ ( AB ) (_B )$ for every bipartite decomposition $U = AB$; where, here again, $B$ is taken to be the smaller of the two systems. At maximum entanglement, the joint-state evolution can be considered a simple rotation as in Eq. .

Given a decomposition $U = AB$, the Hamiltonian can be decomposed as $H_U = H_A + H_B + H_AB$, where $H_AB$ represents the $A$-$B$ interaction. Provided $H_AB$ is weak compared to the internal interactions $H_A$ and $H_B$ and the time period of interest is short compared to timescale in which $_U$ drives the joint system to maximal entanglement, $A$ and $B$ can be considered at least approximately separable, i.e. $ ( AB ) 0$ so $ AB A B $. In this case, $ A $ and $ B $ can be considered individually well-defined, and bases can be chosen for $A$ and $B$ so that:

 
H_AB = ^k k_B T^k _i^N ^k_i M^k_i,

where $k = A$ or $B$, the $M^k_i$ are $N$ Hermitian operators with eigenvalues in $ -1,1 $, the are such that , and is an inverse measure of $k$'s thermodynamic efficiency that depends on the internal dynamics $H_k$ {{cite key="fg:20" text="fg:20"}} {{cite key="fgm:21" text="fgm:21"}} {{cite key="fm:19" text="fm:19"}} {{cite key="fm:20" text="fm:20"}}. For fixed $k$, the operators $M^k_i$ clearly must commute, i.e. $[M^k_i, M^k_j] = M^k_i M^k_j - M^k_j M^k_i = 0$ for all $i, j$; hence $H_AB$ is swap-symmetric under the permutation group $S_N$ for each $k$. The thermodynamic factor in Eq. assures compliance with Landauer's Principle, i.e., assures that the per-bit free-energy cost of classical bit erasure is paid on each cycle (see {{cite key="fg:20" text="fg:20"}} {{cite key="fgm:21" text="fgm:21"}} for discussion). As $U = AB$ is by assumption isolated, conservation of energy requires . As discussed in {{cite key="fgl:21" text="fgl:21"}}, Eq. can be written in ordinary narrative form as:

.

This formulation emphasizes what quantum theory is about: the process of obtaining information. Obtaining information from $B$ requires, in particular, that $A$ acts on $B$ by asking questions. As Wheeler {{cite key="wheeler:89" text="wheeler:89"}} puts it, ``No question? No Answer!" All inference in this framework is active inference; Eq. does not allow ``passive perception'' to be a physical process.

In contrast to classical theories of information transfer, in which physical tokens encoding bits are transmitted between observers at different locations, Eq. involves no assumptions about spacetime, objects, or motions. It is strictly topological: given separability, it identifies a boundary $$ between $A$ and $B$ at which $H_AB$ is defined. This boundary is the ``channel'' via which $A$ and $B$ exchange strings of bits, ordered by the order of the operators $M^k_i$ in Eq. . Each of these bit strings encodes one eigenvalue of $H_AB$; as $H_AB$ has units of energy, these eigenvalues are measures of the energy exchanged between $A$ and $B$ during each cycle of interaction. Any time variation of $H_AB$ is, therefore, time variation of the energy exchanged and can be written:
 
H_AB (t) = ^k (t) k_B T^k _i^N ^k_i (t) M^k_i,

where and are subject to the conditions on and given above. As noted for Eq. - above, the time $t$ in Eq. is not an observable, clock-referenced time. We will for simplicity consider $H_AB$ to be $t$-invariant; this is effectively an adiabatic assumption. An observer-specific, measurable time will be introduced in below.

Boundaries such as $$ that function as information channels are, when embedded in spacetime and constrained by general covariance, holographic screens that limit communication between the regions they separate to the bits that they encode {{cite key="hooft:83" text="hooft:83"}} {{cite key="susskind:95" text="susskind:95"}} {{cite key="bousso:02" text="bousso:02"}} {{cite key="almheiri:21" text="almheiri:21"}}. Interactions between separable systems, i.e. interactions of the form given by Eq. or can, without loss of generality, be regarded as defined at such holographic screens {{cite key="fgm:21" text="fgm:21"}} {{cite key="fm:20" text="fm:20"}} {{cite key="addazi:21" text="addazi:21"}}. The operators $M^k_i$ can, in this case, be regarded as ``preparation'' and ``measurement'' operators that alternately write and read bit values encoded on $$. The $S_N$ swap symmetry of the $M^k_i$ for each $k$ means that the bits can be prepared, and then measured, in any order and hence independently, provided preparation precedes measurement for each bit (such swaps change the ``zero point'' of the energy scale and are undetectable). The screen $$ is, as is any holographic screen, an ancillary construct, not ``part of'' either $A$ or $B$. It can be physically realized as an ancillary array of noninteracting qubits (quantum bits) with which $A$ and $B$ interact as illustrated in Fig. .

The holographic screen $$ has an obvious interpretation in the language of the FEP and active inference: it implements the MB separating $A$ from $B$ {{cite key="fm:20b" text="fm:20b"}}. ``Active'' and ``sensory'' states of the MB correspond to preparation and measurement implemented by the $M^k_i$; as the interaction $H_AB$ is perfectly symmetrical, $A$'s actions are $B$'s sensations and vice-versa. As bit strings on $$ encode energy eigenvalues, what either $A$ or $B$ ``senses'' is energy. The assumption of separability plays, in this setting, the role played by the assumption of measurability in {{cite key="friston:19" text="friston:19"}}: it guarantees that systems $A$ and $B$ have well-defined individual states. These states are at informational equilibrium; $A$ and $B$ exchange bits one-for-one. They are not, however, at thermal equilibrium, $T^A = T^B$ unless their thermodynamic efficiencies . Hence, when sampled and averaged over macroscopic times, the pure states $ A $ and $ B $ become (mixed) NESS densities $_A$ and $_B$.

### Reference frames

 

The isolation of $U = AB$ assures that the $A - B$ channel is free of classical, environmentally-induced noise. The preparation and measurement operations $M^A_i$ and $M^B_i$ that $A$ and $B$ use to communicate, however, are defined with respect to and hence depend on the bases $ u_i $ and $ v_i $ of the Hilbert spaces $_A$ and $_B$ respectively. In the qubit realization shown in Fig. , the $M^A_i$ and $M^B_i$ are $z$-spin operators and so depend on the ``choices'' of $z$ axis $z_A$ and $z_B$. Provided $A$ and $B$ are separable, and assuming that there are no ``superdeterminist'' a priori correlations, $z_A$ and $z_B$ are uncorrelated; this is the ``free choice'' assumption. Free choice is often claimed to be essential to science as a practice {{cite key="bohr:58" text="bohr:58"}} {{cite key="gisin:12" text="gisin:12"}}; if it characterizes any bounded system, consistency with quantum theory and special relativity together requires that it must characterize all such systems {{cite key="conway:09" text="conway:09"}}. Free choice of a basis introduces quantum ``noise'' that is indistinguishable, observationally, from classical noise. Suppose $B$ encodes $ $ on qubit $q$, using $z_B$ to define the ``up'' direction. If $z_A = z_B$, $A$'s measured state $ q _A = $, i.e. $A$'s probability $P_A ( ) = 1$. If, however, $z_A$ is chosen perpendicular to $z_B$, $ q _A = ( - ) / $ and $P_A ( ) = P_A ( ) = 0.5$.

The $z$ axis in Fig. is a reference frame; free choice of the $z$ axis generalizes to free choice of the reference frame for encoding each qubit on $$. While in classical physics, reference frames are typically thought of as fully-specifiable abstractions, in quantum theory reference frames must be considered physical systems -- QRFs -- that encode unmeasurable quantum phase information. A QRF cannot, therefore, be fully specified by any finite bit string; it is ``nonfungible'' in the terminology of {{cite key="bartlett:07" text="bartlett:07"}}. In the setting of Fig. , the $z$ axis deployed by a $A$ ($B$) determines how $A$ ($B$) prepares and then measures the states of the qubits composing $$. We can, in particular, consider $A$ to be isolated from $B$ during the time interval ``between'' preparation and measurement steps, an interval shorter than the natural timescale of the interaction $H_AB$. During such a short interval, we abuse the notation only slightly by writing:

 
_k: _meas _prep

where $k = A$ or $B$, i.e. by thinking of the internal propagators $_A$ and $_B$, and hence the dynamics $H_A$ and $H_B$, as computing the next preparation of the qubits on $$ from their most recent measured state. The idea of ``computation'' -- or more properly, of the physical system $A$ ($B$) implementing a computation -- is the standard notion, reviewed in {{cite key="horsman:14" text="horsman:14"}}: in brief, we can say a system $A$ implements a computation of a function $$ if an ``interpretation'' map $_$ exists such that the diagram:

 

@!C=4pc _i ^ & _i+1 _i ^_ __A & _i+1 __

commutes, i.e. $ _ = _ _A$ for every ``step'' $i i+1$, where here $ $ is a finite bit string and $i i+1$ generalizes $meas prep$ in Eq. . A QRF, e.g. a $z$ axis as in Fig. , implemented by $_A$ effectively ``chooses'' the computational basis that renders the string $ $ well-defined. This is the same choice of basis that renders the $M^A_i$ well-defined in Eq. . Hence, we can identify the interpretation map $_$ with the QRF that renders the function $$ well-defined; to simplify the notation, we will use boldface $$ to label the QRF itself. The choice of QRF $$ and hence of computational basis is functional or semantic, not physical; both $H_A$ and $H_AB$ are invariant under changes of basis for $_A$. It is worth noting explicitly that the choice of $$ is not encoded on $$ and is not observationally accessible to $B$. Indeed, the general question of whether an arbitrary system $A$ implements a QRF $$ is Turing undecidable by Rice's theorem {{cite key="rice:53" text="rice:53"}}; see {{cite key="fgm:21" text="fgm:21"}} for discussion.

As illustrated by the $z$ axes in Fig. , the role of any QRF in a measurement setting is to assure that measured values of some degree of freedom can be compared with each other and hence given an operational meaning {{cite key="fl:20" text="fl:20"}}. Meter sticks, clocks, gyroscopes, and the Earth with its gravitational and magnetic fields serve this function, and are commonplace laboratory QRFs. As described in detail in below, recognizing an external object, such as a meter stick, as a QRF and using it as such requires that the observer in question already implements a QRF for the relevant degree of freedom: an observer with no ``internal'' ability to measure and compare lengths, for example, would find a meter stick useless. All QRFs can, therefore, be considered internal functional components of, or computations implemented by, larger systems that allow measurements of, and assign operational semantics to, one or more degrees of freedom external to the implementing system {{cite key="fm:19" text="fm:19"}}. Shared operational semantics across observers requires shared QRFs. The nonfungibility of QRFs renders the question of QRF sharing in general Turing undecidable, again by Rice's theorem {{cite key="fgm:21" text="fgm:21"}}, a result consistent with the general undecidability of language sharing {{cite key="quine:60" text="quine:60"}}.

### Symmetry breaking, decoherence, and agency

 

We will be interested in what follows in quantum systems, considered to be observers, that deploy one or more distinct QRFs to measure particular subsets of the bits encoded on their boundaries/MBs, and that record the values of these bits to a memory that persists for at least one measurement cycle and hence allows comparisons of the values obtained in at least two sequential measurements. Such systems effectively decompose the holographic screen $$ into three disjoint sectors that we will label $E$ the observed environment, $F$ the unobserved environment, and $Y$ the memory sector, respectively. Equivalently, they effectively decompose the set $M^k_i$ of operators into three disjoint subsets (dropping the redundant index $k$) $M^E_i$, $M^F_j$, and $M^Y_l$, respectively, with:

 
X =_def ( M^X_i )

for each sector $X$. Assuming free choice of basis as above, this decomposition into sectors can be regarded as freely chosen. Note that as $$ is the only locus of classical information in the current formalism, any persistent classical memory must be a sector on $$ as discussed in {{cite key="fgl:21" text="fgl:21"}}.

The assignment of operators to specific sectors breaks the $S_N$ swap symmetry of $$ {{cite key="fgm:21" text="fgm:21"}}. As with choice of QRF, this is a functional or semantic symmetry breaking, not a physical symmetry breaking; the assignment of bits on $$ to distinct sectors by $H_A$ has no effect on the definition of $H_AB$ given by Eq. . Holding $H_AB$ fixed, we can vary the internal interaction $H_A$, and hence the implementation of QRFs as computations, so as to either satisfy $S_N$ symmetry or break it. Note that varying $H_A$ in this way is equivalent to varying $H_U - H_B$; such variation is undetectable at the boundary $$. This insensitivity of $$ to variation in the internal or joint dynamics of $A$ and $B$ is the core physical meaning of the holographic principle {{cite key="hooft:83" text="hooft:83"}} {{cite key="susskind:95" text="susskind:95"}} {{cite key="bousso:02" text="bousso:02"}} {{cite key="almheiri:21" text="almheiri:21"}}.

Breaking the $S_N$ swap symmetry on $$ renders the sector states $ E $, $ F $, and $ Y $, each of which corresponds to an encoded bit string, separable and hence mutually decoherent {{cite key="fgm:21" text="fgm:21"}}. As emphasized in {{cite key="zanardi:01" text="zanardi:01"}} {{cite key="zanardi:04" text="zanardi:04"}} {{cite key="dugic:06" text="dugic:06"}} {{cite key="dugic:08" text="dugic:08"}} {{cite key="torre:10" text="torre:10"}} {{cite key="harshman:11" text="harshman:11"}} among others, decoherence is always observer-relative, even when the ``observer'' is an ambient environment. Hence decoherence due to swap-symmetry breaking is decoherence relative to $A$; the change-of-basis invariance of $H_AB$ renders $A$'s sector boundaries undetectable by $B$. Given free choice of QRFs, moreover, $B$'s sector boundaries, if any, may be different from $A$'s. Mismatched sector boundaries between $A$ and $B$ generate apparent ``hidden variables'' and hence variational free energy {{cite key="friston:10" text="friston:10"}} {{cite key="friston:13" text="friston:13"}} {{cite key="friston:17" text="friston:17"}} {{cite key="friston:19" text="friston:19"}} as discussed in below. For the present purposes, what is important is that deploying a QRF sensitive to only some degrees of freedom of $$ (i.e. sensitive to only some bit values encoded on $$) breaks the swap symmetry on $$ and creates a decoherent sector as defined by Eq. .

Breaking the swap symmetry on $$ allows different sectors to have different thermodynamic efficiences, i.e. breaking swap symmetry allows breaking thermodynamic symmetry. This can be made evident by rewriting Eq. for $A$ in terms of sectors $X$ as:
 
H_AB = _X ^X k_B T^A _i i_X ^A_i M^A_i,

where $i_X$ is the set of indices of operators $M^A_i$ assigned to sector $X$. Note that this symmetry breaking does not change the total energy exchanged (i.e. the eigenvalue of $H_AB$), it only allocates the energy differently to different sectors. This allows sectors to perform different thermodynamic roles; in particular, it allows the unobserved environment sector $F$ to serve as a source of free energy to -- and a sink of waste heat from -- the observed environment sector $E$ and the memory sector $Y$ {{cite key="fg:20" text="fg:20"}} {{cite key="fgm:21" text="fgm:21"}}. The bits encoded on $F$ are, therefore, noninformative to $A$ and are traced (effectively, marginalised and averaged) over when defining information-bearing states of $A$. Mathematically, this trace operation can be viewed as implementing decoherence as discussed in {{cite key="omnes:92" text="omnes:92"}} {{cite key="zurek:98" text="zurek:98"}} {{cite key="zurek:03" text="zurek:03"}} {{cite key="schloss:03" text="schloss:03"}} {{cite key="schloss:07" text="schloss:07"}}, i.e., as implementing the sector boundary of $F$. Assigning this thermodynamic function to $F$ enables thermodynamically-expensive classical information processing of bits encoded on $E$ and $Y$, including maintaining the stability of bit values written to $Y$ as discussed in below. It therefore allows $E$ and $Y$ to have distinct semantics. 

Free choice of a decomposition of $$ into sectors with different QRF-induced semantics is indicative of agency. Hence, we can define:

 
A (nontrivial) agent is a system $A$ with an internal dynamics $H_A$ that breaks the $S_N$ swap symmetry of its boundary/MB $$.

We can consider a system with a swap-symmetric boundary as shown in Fig. a trivial agent. Trivial agents correspond to ``inert'' systems with functionally-insignificant internal states, and hence no internal information-processing capacity, as discussed in {{cite key="friston:19" text="friston:19"}}. All nontrivial agents are ``cognitive'' systems that engage in active inference.

Before proceeding to further characterize these sectors or to consider the imposition of additional structure on $E$ by further QRFs, we briefly review below the specification of QRFs using the generic formalism of Channel Theory {{cite key="barwise:97" text="barwise:97"}}. This formalism will enable characterization of the asymptotic behavior of the FEP and of context-switching as a mechanism for minimizing FEP as discussed below in below.

### Channel theory of QRFs

 

Channel Theory {{cite key="barwise:97" text="barwise:97"}} is an application of the category theory of Chu spaces, spaces of semantic relations exemplified by object -- attribute tables {{cite key="barr:79" text="barr:79"}} {{cite key="pratt:99a" text="pratt:99a"}} {{cite key="pratt:99b" text="pratt:99b"}}. Indeed Channel Theory can be regarded as defining a category $$ that is isomorphic to the category $(,K)$ (for short, $$) of Chu spaces. While conceptually simple, Channel Theory is surprisingly rich, providing both a natural representation of conditional probabilities and formal criteria for operator commutativity and quantum contextuality {{cite key="fg:19a" text="fg:19a"}} {{cite key="fg:21" text="fg:21"}} (for a logico-philosophical perspective on the properties of semantic coherence in $$, see e.g. {{cite key="collier:11" text="collier:11"}}). Furthermore, it provides an implementation-independent formal language for writing functional specifications of QRFs as computations.

The central idea of Channel Theory is that of a ``classifier'' that relates tokens in some language to types in that language. We can define a classifier as an object in $$ as follows:

A classifier $$ is a triple $ Tok(), Typ(), _ $ where $Tok()$ is a set of ``tokens'', $Typ()$ is a set of ``types'', and $_$ is a ``classification'' relating tokens to types.

The classification $_$ can, in general, be valued in any set $K$ without assumed structure (as is the case for Chu spaces); for simplicity, we will consider only binary classifications. Morphisms in $$, called ``infomorphisms'' between these objects are then given by the following:

Given two classifiers $ = Tok(), Typ(), _ $ and $ = Tok(), Typ(), _ $, an infomorphism $f: $ is a pair of maps $: Tok() Tok()$ and $: Typ() Typ()$ such that $ b Tok()$ and $ a Typ()$, $(b) _ a$ if and only if $b _ (a)$.

This last definition can be represented schematically as the requirement that the following diagram commutes:

@!C=3pc() ^ & () @-[d]^_ () @-[u]^_ & () _

An infomorphism $f: $ is, effectively, a map relating the semantic constraints imposed by the classification $_$ to those imposed by $_$.

We are, in practice, interested in collections of infomorphisms than construct complex semantic constraints out of simple ones; these will allow us to specify QRFs as hierarchies of semantic constraints. Given a finite collection $_i$ of classifiers, we can represent this construction process as a finite, commuting cocone diagram (CCD) depicting a flow of infomorphisms sending inputs to a core $$ that is the category-theoretic colimit of the underlying classifiers, i.e., is the apex of the maximally general diagram of this form over the $_i$, if a unique such maximum exists:

@C=4pc& & _1 ^f_1 _g_12 & _2 _f_2 _g_23 & _k _f_k

The cocone core $$ is itself a classifier that encodes, via the incoming infomorphisms $f_i$, the conjunction of the semantic constraints imposed by the $_i$.

There is a dual construction to this CCD, namely a commuting finite *cone diagram* (CD) of infomorphisms on the same classifiers, where all arrows are reversed. In this case the core of the (dual) channel is the category-theoretic limit of all possible downward-going structure-preserving maps to the classifiers $_i$. Hence, we can define the central idea of a finite, commuting cone-cocone diagram (CCCD) as consisting of both a cone and a cocone on a single finite set of classifiers $_i$ linked by infomorphisms as depicted below:

@C=6pc& & _1 ^f_1 _g_12^g_21 & _2 _f_2 _g_23^g_32 & _k _f_k & ^h_1 ^h_2 _h_k&

If the cores $ = $, we can also represent the CCCD as:

@C=6pc_1 _g_12^g_21 & _2 _g_23^g_32 & _k & ^h_1 ^h_2 _h_k& _1 ^f_1 _g_12^g_21 & _2 _f_2 _g_23^g_32 & _k _f_k

This diagram is naturally interpreted as reconstructing the semantics of the $_i$ via the ``combined'' representation $$. Generalizing Diagram by letting $$ be the limit of a smaller set of classifiers , we can write:

@C=6pc^_1 _g^_12^g^_21 & ^_2 _g^_23^g^_32 & ^_j & ^h^_1 ^h^_2 _h^_j& _1 ^f_1 _g_12^g_21 & _2 _f_2 _g_23^g_32 & _k _f_k

Diagram provides a natural representation of coarse-graining the semantics of $_i$ via $$ into a compressed representation . We will employ this generalization in below to specify the writing of coarse-grained records of observational outcomes to the memory sector $Y$.

Diagrams such as -- can be generalized into hierarchical networks by adding intermediate layers of classifiers and appropriate maps; when this is done, they clearly resemble artificial neural networks (ANNs), and in the ``bowtie'' form of Diagrams and , variational autoencoders (VAEs) {{cite key="fg:19a" text="fg:19a"}}. The core $$ in and can be viewed as both an ``answer'' computed by the $f_i$ from inputs to the $_i$ and, dually, as an ``instruction'' propagated by the $h_i$ (or in Diagram , the $h^_i$), to drive outputs from the $_i$ (or in Diagram , the ). Such dual input/output behavior is exactly the behavior of a QRF. We can, therefore, represent any QRF as a CCCD ``attached'' to a subset of measurement operators $M^A_k, M^A_n$ by maps that identify the binary eigenvalues of the $M^A_i$ with binary inputs to the $_i$ as illustrated in Fig. .

Thus far we have considered binary CCCDs, corresponding to Boolean ANNs or VAEs or to QRFs imposing Boolean constraints. Mapping a CCCD to an arbitrary ANN or VAE that computes some function of interest $$ just requires assigning probabilities, i.e. ``weights'' to the infomorphisms in a way that respects the Kolmogorov axioms {{cite key="fg:19a" text="fg:19a"}} {{cite key="fg:21" text="fg:21"}}. We can then treat the computed function $$ from network inputs to network outputs as an arbitrary probabilistic QRF, or as suggested by Diagram , a pair of coupled QRFs that process some ``sensory'' signal received by the $_i$ and write the result to a lower-dimensional and hence coarse-grained ``memory'' via the . A QRF so defined is naturally interpreted as performing hierarchical Bayesian inference {{cite key="fg:19a" text="fg:19a"}} {{cite key="fg:21" text="fg:21"}}; see {{cite key="fg:19b" text="fg:19b"}} {{cite key="fg:20b" text="fg:20b"}} for applications to human cognition.

To assign probabilities to infomorphisms, it is convenient to add the structure of a ``local logic'' $()$ relating subsets of tokens and types to each classifier $$ {{cite key="barwise:97" text="barwise:97"}}. To do this, we define an ``implication'' relation between subsets of types:

Two subsets $M, N Typ()$ are related by a sequent $M _ N$ if $ x Tok(), x _ M x _ N$.

Via the sequent relation, the local logic $()$ effectively arranges the types of $$ into a hierarchy; any classifier can be extended to a local logic in this way by adding types as needed. Considering all classifiers to be extended to local logics, Diagrams -- can be considered diagrams of local logics by requiring each of the infomorphisms to be a ``logic infomorphism'' that preserves the sequent structure. In general, given an information flow channel:

 _ -1 _ _ +1 

the semantic content can be extended by postulating local logics $_ = (_)$ generated by the corresponding classifiers $_$ (assumed, in principle, to be in relationship to a (regular) theory associated to the individual $_$, as specified in (cf. {{cite key="barwise:97a" text="barwise:97a"}}) and reviewed in ), so to obtain a flow of logic infomorphisms:

 _ -1 _ _ +1 

which we can take to comprise comprise a CCD as in Eq. . Logic infomorphisms are, effectively, embeddings of type hierarchies; Diagrams and can be viewed as embeddings into a ``top-level'' type hierarchy $$ that assigns an overall semantics to its inputs, followed by encodings of this top-level hierarchy into some componential representation.

The local logic $()$ defined above is Boolean. To extend the type hierarchy defined by $()$ to a hierarchical Bayesian inference, we extend $()$ to a probabilistic logic by relaxing the sequent relation to require only that if $x _ M$, there is some probability $P(N|M)$ that $x _ N$. We can then write:

M _^P N =_def P( M N)

and construct (extended, probabilistic) logic infomorphisms as above, requiring that they preserve the conditional probabilities $P( M N)$ for all subsets $M, N$ at each level of the hierarchy.As pointed out in {{cite key="allwein:04" text="allwein:04"}}, it is instructive to see that Eq. reveals how a conditional probability can be used for interpreting the logical implication ``$$''
as discussed in {{cite key="adams:98" text="adams:98"}}.
Traversing upwards in the hierarchy then imposes multiple conditioning on each ``low-level'' probability distribution; traversing downwards sequentially unpacks this conditioning. In fundamental Bayesian terms, $M$ above can be regarded as a previous event, whether observed or conjectured, and $N$ as a currently observed datum, in which case $P(M)$ becomes the prior, and $P(N)$ the evidence, that together generate a prediction. Given the likelihood $P(N M)$ as the conditional obtained from weakening the sequent via Eq. , Bayes' theorem specifies this conditional as the posterior:

P(M N) = P(N).

A brief example illustrates these principles as follows: consider arbitrary classifiers $_1^(a), , _5^(e)$ in some part of an information channel where (as in {{cite key="fg:21" text="fg:21"}}) the classifiers correspond to events $a,b,c,d,e$, respectively, together with logic infomorphisms $f_13, , f_45$ between them, in which the sequents are relaxed to conditional probabilities via Eq. :

&_1^(a) _f_13 ^f_14 & & _2^(b)_f_24 _3^(c) & & _4^(d) ^f_45 & & & & _5^(e)

Following e.g. {{cite key="cherniak:91" text="cherniak:91"}}, this particular channel then generates a joint probability distribution given by:

p(abcde) = p(a)p(b)p(c a)p(d ab)p(e d).

Putting these details within the framework of the above diagrams, a portion of a typical CCD computing a hierarchical Bayesian inference from a set of (posterior) observations $_i$ to an outcome $'$ has the form:

@C=4pc& & _1 ^p_10( ) _p_12( )& _2 _p_20( ) _p_23( ) & _k _p_k0( )

In this formal setting, the diagram commutativity of Diagrams -- , with probabilities added as in Diagram above, enforces Bayesian coherence: the probability associated with any arrow $ $ must equal the product of the probabilities associated with the arrows on any other directed path from $$ to $$.Probability spaces and conditional distributions can also be defined directly for Chu spaces as exhibited in . See {{cite key="smithe:21" text="smithe:21"}} for an alternative representation of Bayesian inference and derivation of the FEP using monodial categories and an operational formalism closely related to those employed in categorical quantum theory {{cite key="coecke:10" text="coecke:10"}}. Any pair of subsets of the $_i$ have, therefore, a well-defined joint probability distribution. As shown in {{cite key="fg:21" text="fg:21"}}, the converse is also true. Letting $_1, _2 $ and $, _1, _k$ be finite sets of classifiers, we can state the following :

 
A well-defined joint probability distribution exists over subsets $_1, _2 $ and $, _1, _k$ of classifiers if and only if the following diagram commutes:
 

@C=4pc& & & & & ^ & & _ & _1 ^f_1 & _2 _f_2 & _f_B ^g_B & _1 _g_2 & _k _g_k

that is, if and only if there exist logic infomorphisms $$, $$ and a classifier $$ such that the above diagram is a CCD.

See {{cite key="fg:21" text="fg:21"}}. The key observation is that $$ and/or $$ can only fail to exist if the joint probability distribution fails to exist.

The use of overlapping subsets of classifiers in Theorem mirrors the use of mutually-noncommuting subsets of mutually-commuting observables in the canonical definition of quantum contextuality {{cite key="kochen:67" text="kochen:67"}} {{cite key="mermin:93" text="mermin:93"}} and its extension to a purely statistical criterion of incompatibility between measurement contexts {{cite key="dzha:17b" text="dzha:17b"}} {{cite key="dzh:18" text="dzh:18"}}. How the deployment of overlapping but mutually-noncommuting subsets of QRFs implements context-switching between pairs of complementary observables -- such as position and momentum -- is discussed in below. How the FEP can drive context-switching as a component of active inference is then discussed in below.

Viewing commutativity -- and hence Bayesian coherence -- as fundamental to the definition of measurement, and hence also to the definition of preparation or action on the environment generally, suggests that the Born rule, i.e. that if a state:

 X = _i _i x_i ,

the probability of obtaining $ x_i $ as an observational outcome is:

P( x_i = _i ^2,

is a prescription for coherently assigning amplitudes $_i$ to components $ x_i $, consistent with the position advocated in {{cite key="fuchs:13" text="fuchs:13"}} {{cite key="mermin:18" text="mermin:18"}}.

## Repeated measurements and system identification

 

### Memory, time, and coarse-graining

 

The idea that a system must possess a (quasi-) NESS solution to its density dynamics -- and hence be restricted to trajectories in its classical configuration space that do not diverge exponentially over time -- in order to be observable as a ``thing'', immediately raises the issues of time as measurable duration and of memory as persistent over measurable time. As the simplest case, consider the NESS density $_E$ of the observed environment sector $E$ of some agent $A$. The agent $A$ can only detect changes in $_E$ and employ them as bases for inferences and actions if $A$ can write time-ordered records $[_E (t_A)]$ to, and subsequently read them from, the memory sector $Y$. Here $t_A$ is an $A$-specific time coordinate that must be constructed. Persistence of the memory record $[_E (t_A)]$ between writing and reading requires that it be ``protected'' from environmental noise, i.e. from ongoing events in $E$; hence if $ Y $ is the state encoding $[_E (t_A)]$, $|Y $ must vary only slowly under the action of $H_B$. In the notation of Eq. , ``protection'' occurs if the coefficients of operators $M^B_i$ acting on qubits within $Y$ all have small magnitudes. We can, therefore, distinguish two classes of actions by $A$ on its boundary/MB $$. Actions on $E$ are ``questions'' in Wheeler's {{cite key="wheeler:89" text="wheeler:89"}} sense; they provoke informative responses from $B$ that can be used to develop a generative model of $H_B$ as discussed below. Actions on $Y$ are recordings that must remain relatively stable to be useful. Stability of the memory sector $Y$ against $H_B$ is a critical resource for any system $A$ capable of responding to environmental state changes, and hence of any $A$ capable of active inference. Heuristically, this is clearly evinced in active vision, where we actively palpate the world, every 250 ms or so, to update our working memory $Y$; i.e., update our (Bayesian) beliefs about the observed environment $E$.

The Second Law tells us that protecting any state against noise requires the expenditure of free energy. Hence, any agent $A$ is faced with a fundamental thermodynamic tradeoff: maintaining the stability of $Y$ requires free energy sourced from the unobserved (traced over) environmental sector $F$. For fixed $H_AB$, and hence fixed $$, expanding $F$ to obtain more free energy for $Y$ requires shrinking $E$, i.e. ``seeing'' less of the environment. The alternative is to coarse-grain $Y$ either in time or in space, i.e. in bit-string length. Which horn of this thermodynamic trilemma a given system takes is determined by the QRFs it implements. Classical manifestation of this trade-off are seen in many guises. For example, the intimate relationship between the efficiency of information transfer afforded by compression -- as seen in minimum message length formulations of variational free energy {{cite key="MacKay:95" text="MacKay:95"}} {{cite key="Wallace:99" text="Wallace:99"}} -- through to the minimisation of statistical complexity afforded by coarse-graining and quantisation {{cite key="Smith:19" text="Smith:19"}}.

The simplest memory-write process is illustrated in cartoon form in Fig. . A state $ E $, a bit string of length $(E)$, is constructed from one-bit operators $M^E_i$ by a QRF $$. It is then written to the memory $Y$ by a QRF $$, with free energy sourced from the remainder of $$, i.e. from the unobserved sector $F$. In the simplest case, the memory capacity $(Y) = n (E) + _2 n$ where $n$ is the number of distinguishable records. The $_2 n$ labels that allow records to be distinguished can, without loss of generality, be considered to be an integer sequence of clock ticks $i i+1$, starting from $i = 1$. Hence, any memory with more than one-record capacity defines a clock $_ij$, which we will see below must, in general, be a groupoid operator {{cite key="fg:20" text="fg:20"}}.Recall that a groupoid is a category in which the objects and arrows each comprise a set (as for a `small' category), and every arrow is invertible {{cite key="weinstein:96" text="weinstein:96"}} {{cite key="brown:06" text="brown:06"}}. A groupoid generalizes the group concept in so far that the former can admit ``multiple identities'' (the objects). This clock is an internal time QRF that defines the time coordinate $t_A$.

The thermodynamic trade-off faced by $A$ is between $(E)$, $(Y)$, and the sampling time of states $ E $, which determines the length of one clock tick and hence of one unit of $t_A$. As mentioned earlier, the minimum timescale for biological systems is set by the thermal dissipation time to roughly 50 fs. Practical biological clocks run much more slowly; a clock based on Gamma-band neural activity in mammalian cortex, for example, has a sampling time of 10 -- 20 ms. The recorded record, in this case, is a sample from or average over a time ensemble $< E >$ of measured states, i.e., is a record $[ _E ]$ of a coarse-grained density. This record can be further compressed to achieve $([ _E ]) < (E)$ and hence $(Y) < n (E) + _2 n$.

With these QRFs, the memory read-compare-write cycle can be represented as in Fig. . The classical record $[ _E(i) ]$ written in the previous cycle is read by $$ at ``external'' (i.e. Eq. or ) time $t$. It is compared to the current measured state $ E(t) $ and a new record $[ _E(j) ]$ is written by $$ at $t + t$. This read-compare-write cycle advances the internal clock $_ij$ by one tick $i j$. All QRFs together with the comparison function are implemented by the internal dynamics $_A$. Formally, we can think of $_A$ as a weighted sum of ``all possible paths'' from the boundary state $ (t) $ to the boundary state $ (t + t) $ as in Eq. {{cite key="deutsch:02" text="deutsch:02"}}; see {{cite key="marciano:21" text="marciano:21"}} for discussion.

Fig. explicitly illustrates an important distinction between classical and quantum representations of dynamics and hence between classical and quantum formulations of the FEP. Classical physics assumes a spacetime embedding; hence the MB of any topologically-connected system can be associated with a spatial boundary that follows a smooth spacetime trajectory. ``Internal'' states of the system and the ``internal'' dynamics that operates on those states to maintain a NESS are spatially localized inside this boundary, and are, in particular, not exposed on the boundary. The current, quantum setting makes, in contrast, no assumptions about spacetime embedding as emphasized earlier. The boundary $$ represents a Hilbert-space decomposition, not a ``physical'' spacetime decomposition. As $$ is the only locus of classical information, ``internal'' classical states, including all classical memory records, are exposed on $$. The assumption that these exposed states are ``protected'' from $H_B$ corresponds to the classical assumption of ``self-evidencing'': that maintaining the integrity of the MB as a spatial boundary enables the maintenance of the NESS and vice-versa {{cite key="friston:19" text="friston:19"}}.

The true internal state of a quantum system $A$ is the state $ A $ that remains independently well-defined provided the joint state $ AB $ remains separable, i.e. provided the interaction $H_AB$ can be written as Eq. . This internal state is ``protected'' from $H_B$ by definition. Hence for quantum systems, ``self-evidencing'' is logically equivalent to separability. Classical memories are at risk of environmental perturbation, unless sufficient free energy is devoted to maintaining them. Quantum ``memories'' are encoded by the dynamics $_A$ and are at risk of environmental perturbation only if separability breaks down, i.e. if $ AB $ becomes entangled.

With this non-spatial understanding of the ``internal'' states of a quantum system $A$ with a classical memory, both the quantum $ A (t) A (t + t) $ and the classical $[ _E(i) ] [ _E(j) ]$ loops are internal to $A$. Hence, the (classical) integrated information $ (A) > 0$ as defined in Integrated Information Theory (IIT) {{cite key="tononi:14" text="tononi:14"}}, rendering $A$ ``conscious'' and hence an ``agent'' in the framework of IIT. Hence the notion of agency in IIT is consistent with that of Definition .

### Learning and generative models

 

Learning a generative model allowing predictions of the future behavior of $E$ is straightforward in this setting. The prediction problem can be represented as follows:

_Prior, _Posterior _Prediction where $[_E (1)], [_E (2)], [_E (k-1)]$ are previous memory records, $[_E (k)]$ is the current record, and $[_E (k+1)]$ is the not-yet-obtained next record. The prior data can be re-represented in three progressively more sophisticated ways:

 As a probability distribution over the set of possible records, a discrete set of no more than $2^(E)$ elements.
 As a probability distribution over the set of pairs $([_E (i)], [_E (i+1)])$ and hence as a discrete Markov process.
 As a map from probability distributions on records $1, 2, i$ to probability distributions on records $1, 2, i+1$ and hence as a discrete Markov kernel.

Representing the prior data by a discrete Markov kernel provides the greatest data compression, at the cost of more sophisticated processing by $_A$.

The process of updating a Markov kernel representing $A$'s prior data for $E$ can be formalized as:

 
 : ( ^A_E (i), [_E (i)] ) ^A_E (i+1),

where $$ is an operator of the form $(function, data) function^$, i.e. a learning operator. Hence any system $A$ that stores prior information using a data structure more space-efficient than an explicit linked list can be considered to be learning.

As the records $[_E (i)]$ are just bit strings and Bayesian coherence is guaranteed by the commutativity of the operators composing the QRF $$, the sequence $[_E (1)], [_E (2)], [_E (k)]$ can be represented by a ``true'' Markov kernel $_E (k)$ satisfying the following commutativity constraint:

 

_E (i) ^_E & _E (i+1) (t) ^ ^_U & (t + t) _

where as before one ``tick'' of $t_A$ corresponds to $ t$ externally and the notation $ $ indicates the state of the qubit array encoded on $$. At step $k$ in $A$'s acquisition of state information about $E$, therefore, $A$'s prediction error $Er_E$ for $E$ is:

 
Er_E (k) = d(^A_E (k), _E (k)),

where the $d$ is the metric distance on Markov kernels. This definition is independent of $$ and hence of the sources of $A$'s prediction errors.

### Identifying and measuring systems embedded in $E$

 

We have so far considered only observers $A$ that measure the states of their observed environments $E$ without decomposing $E$ into ``systems'' that have their own specific states. Such undifferentiated measurements of $E$ plausibly characterize all biological systems that interact with their environments primarily biochemically, instead of mechanically {{cite key="robbins:16" text="robbins:16"}}. A bacterium measuring an ambient salt concentration, for example, does not assign the concentration value to a specific object within the environment {{cite key="fgl:21" text="fgl:21"}}. Animals as diverse as arthropods, cephalopods, and vertebrates, however, detect and track the states of specific external ``particles'' or objects, often other animals. In terms of theoretical biology, this ability is either ancient, arising at least by the Cambrian explosion, or results from convergent evolution in multiple distinct lineages.

The question of how an observer $A$ distinguishes a system $S$ from the environment $$, in which $S$ is embedded, is central to classical cybernetics {{cite key="ashby:56" text="ashby:56"}} {{cite key="moore:56" text="moore:56"}} and, under the rubric of object persistence, to cognitive and developmental psychology {{cite key="scholl:07" text="scholl:07"}} {{cite key="fields:12" text="fields:12"}}. Here, $$ indicates the remainder of $E$ when $S$ is removed, i.e. $E = S $. While the question of how an observer distinguishes an external system from its surrounding environment, prior to -- and as a precondition for -- measuring some state of interest, is often neglected by physicists, it imposes significant thermodynamic and computational requirements on observers {{cite key="fields:18" text="fields:18"}}. Distinguishing a system from its environment requires measurement, so it is naturally formulated in the language of QRFs.

To set up some notation, we will consider any distinct, identified system $S$ to comprise two components, $S = PR$, where $P$ is the ``pointer'' component that indicates some state $ P $ (or density $_P$ of time-averaged samples of $ P $) of interest and $R$ is a ``reference'' component that by maintaining a constant state $ R $ (or constant density $_R$ of time-averaged samples of $ R $) allows $S$ to be re-identified while $ P $ varies. Identifying a laboratory apparatus by monitoring a time-invariant reference state provides an example; see Fig. .

Following the reasoning above, decomposing $E$ into disjoint components $E = PR$ is defining subsets of operators $ M^E_i = M^P_j M^R_k M^_l $ where $$ indicates disjoint union. We can then define several QRFs:

 

: P = ( M^P_j ) P , : R = ( M^R_k ) R , : = ( M^_l ) , with corresponding memory records $[_P (i)]$, $[_R (i)]$, and $[_ (i)]$. As QRFs that prepare as well as measure their assigned sectors of $$, these QRFs $$, $$, and $$ can be represented as CCCDs with the symmetric form of Diagram . The processing pathway from a given sector $X$ to its associated memory record $[_X]$ can, assuming a coarse-grained memory, be represented as a CCCD with the asymmetric form of Diagram ; the memory-read to preparation of $X$ pathway has the opposite asymmetry. Note that identifiability of $S$ requires $[_R (i)] = [_R (j)]$ for all $i, j$. Forgetting what someone looks like, for example, can lead to re-identification failure.

Measurements of $P$, $R$, and $$ are of no use unless they are recorded. As above, Markov kernels provide the most efficient data structure. The kernel must be constant to enable system identification. By analogy with Eq. , these kernels can be associated with a learning operators $_P$, $_R$, and $_$; where there is no requirement that these employ the same learning algorithm. The ``true'' Markov kernel $_E (i)$ can similarly be decomposed into components, each of which must satisfy the commutativity constraint expressed by Diagram :

 

_P ^_P (i) & _P (i+1) & _R (i) ^_R & _R (i+1) & _ (i) ^_E & _ (i+1) (t) ^ ^_U & (t+ t) _ & (t) ^ ^_U & (t+ t) _ & (t) ^ ^_U & (t+ t) _

 Hence prediction errors for $P$, $R$, and $$ can be defined as in Eq. . Failing to correctly predict $_R$ results in system-identification failure and renders concurrent observations of $_P$ meaningless.

The ``systems'' $P$, $R$, and $$ are, clearly, just subsets of outcomes obtained by measuring the qubits on $A$'s boundary/MB $$; their states are, therefore, determined by the actions of $B$'s encoding operators $M^B_i$. As $[M^B_i, M^B_j] = 0$ for all $i, j$ by definition, $R$, $P$, and $$ must all be mutually separable and hence mutually decoherent; equivalently, $$, $$, and $$ must all mutually commute. Hence, $A$ can regard $R$, $P$, and $$ as ``things'' with distinct identities and states as required by {{cite key="friston:19" text="friston:19"}}. It bears emphasis, however, that no spacetime background has been assumed in writing Eq. , in defining $$, or in defining any of the sectors $R$, $P$, or $$. The ``things'' $R$, $P$, and $$ are not, therefore, observer-independent in any sense, although observers deploying similar QRFs and able to communicate (i.e. deploying QRFs that enable mutual recognition and communication) may agree as to their states {{cite key="mermin:18" text="mermin:18"}} {{cite key="muller:20" text="muller:20"}}. The present formalism is, therefore, ``system-free'' in the sense of {{cite key="grinbaum:17" text="grinbaum:17"}} and hence represents measurements using external apparatus as fully device-independent. While device independence is implied whenever an MB is invoked {{cite key="clark:17" text="clark:17"}}, classical formulations of measurement interactions -- indeed, of perception generally -- tend nonetheless to assume differentiated external objects a priori, as Einstein's famous insistence that the Moon is there when no one is looking exemplifies {{cite key="pais:79" text="pais:79"}}; see {{cite key="marr:82" text="marr:82"}} {{cite key="palmer:99" text="palmer:99"}} {{cite key="pizlo:01" text="pizlo:01"}} for examples from perceptual psychophysics. Evolutionary considerations argue against any assumption of a priori objects or even Galilean invariances of motion {{cite key="prakash:20" text="prakash:20"}} {{cite key="singh:21" text="singh:21"}}, consistent with the background-independent approach taken here. 

### Noncommutativity and context-switching

As emphasized by Bohr almost 100 years ago {{cite key="bohr:28" text="bohr:28"}}, a finite quantum of action $$ partitions the set of all possible quantum measurement operators into a set of ``complementary'' noncommuting pairs, the most well-known being position $$ and momentum $$. These operators, as well as all other operators acting on ``systems'' with associated spacetime coordinates, correspond in the current background-free framework to QRFs acting on sectors of $$, i.e., on subsets of qubits as described above. Hence, noncommuting operators correspond to noncommuting QRFs, as formalized by Theorem .

Two QRFs $$ and $$ can fail to commute only if the underlying measurement operators fail to commute. However, as noted previously, any set of operators $M^k_i$ appearing in Eq. must all mutually commute. Switching between noncommuting QRFs $$ and $$, therefore, entails switching between a mutually-commuting operator set $M^A_i$, of which the $M^U_j$ are a subset, and a complementary mutually-commuting operator set $O^A_i$, of which the $O^V_j$ are a subset, where for at least some $i, j, [M^U_i, O^V_j] 0$. This switch implements a basis rotation on $H_AB$, leaving its dimension $N$ and its eigenvalues, the binary representations of which are the bit strings encodable on $$, both unchanged while replacing the amplitudes with amplitudes so that Eq. now reads, for $A$:

 
H_AB = ^A k_B T^A _i^N ^A_i O^A_i.

In practice, we will be primarily interested in partial basis rotations in which the $M^A_i$ and the $O^A_i$ substantially overlap, e.g. maintaining fixed sectors $F$, $$ and $R$ while switching between complementary pointer sectors as discussed below. Note that such basis rotations have no effect on $B$ or its operators, so are undetectable, in principle, by $B$.

An observer $A$ capable of switching between noncommuting QRFs must, to maintain an operable memory, implement a clock that is invariant under basis rotations on $H_AB$. If measurements made at clock ticks $i$ and $j$ do not commute, however, the corresponding clock operations will not commute; in particular $_ij _ji _ji _ij$ where $$ is operator composition. It is for this reason that the $_ij$ form a groupoid, and not a group {{cite key="fg:20" text="fg:20"}}. From a more practical perspective, noncommutativity forces $t_A$ to be unidirectional, and hence memory records to be encoded irreversibly with an accompanying expenditure of free energy. The internal clock $_ij$ thus defines $t_A$ as an entropic time, consistent with the analysis in {{cite key="rovelli:21" text="rovelli:21"}}. Any observer $A$, therefore, observes a unidirectional flow of information from $B$ and of dissipated heat to $B$; hence any observer $A$ confirms the Second Law with respect to its internal time $t_A$. As $A$ and $B$ are completely symmetric by Eq. , $B$ also confirms the Second Law with respect to $t_B$, showing that the Second Law is observer-relative and independent of the ``external'' time $t$, consistent with the analysis in {{cite key="tegmark:12" text="tegmark:12"}}.

Switching between noncommuting QRFs while holding other QRFs constant, e.g., switching between interference (position) and which-path (momentum) measurements on an interferometer identified by a fixed reference sector $R$, is switching between mutually-noncommuting but overlapping sets of mutually-commuting operators as described in Theorem and is a canonical quantum context switch {{cite key="kochen:67" text="kochen:67"}} {{cite key="mermin:93" text="mermin:93"}}. Pointer-state observables are, in particular, observables in context as defined in {{cite key="fg:21" text="fg:21"}}: the state $ P $ of any pointer sector $P$ is measured in the context of the separable joint state $ R F $, where the component $ F $ is unobserved by definition. By Theorem , two sets of pointer operators $M^U_j$ and $O^V_j$ as above, that define alternative pointer sectors $U$ and $V$ by Eq. , are mutually-commuting and hence co-deployable if and only if maps $$ and $$ exist such that the diagram:
 

@C=4pc& & & & & ^ & & _ & & U ^f_1 & ^g_1 R F _g_2 & _f_2 V &

commutes. Here, we have replaced the explicit operators in Diagram by their corresponding sectors to simplify the notation. We can equally well interpret $UF$ and $VF$ as contexts for the observation of sectors $R$ and $$: in this case switching between $U$ and $V$—with the unobserved sector $F$ held fixed yields consistent probability distributions if and only if Diagram commutes.

If Diagram fails to commute, then pointer-state observables are said to be non-co-deployable. Non-commutativity of the CCD in had been specified in in terms of non-existence of a consistently definable joint probability distribution of conditionals, such as for Diagram . This non-co-deployability of observables thus amounts to occurrence of intrinsic (quantum) contextuality in relationship to .As recalled in e.g. , `non-commutativity' is at the very heart of contextuality, as first formulated by von Neumann in terms of non-commutativity of self-adjoint operators representing measurement, with the impossibility of simultaneously measuring the eigenvalues corresponding to non-commuting operators. In summarizing the principal results of ensuing hidden variables theory, Mermin {{cite key="mermin:90" text="mermin:90"}} demonstrated the impossibility of finding a joint probability distribution for all possible observables.

We will see in below that context switching increases variational free energy (VFE) by generating Bayesian``prediction errors"; hence context-switching makes minimizing VFE and hence complying with the FEP more difficult. Deploying noncommuting QRFs against a fixed background can, however, lead to radically better generative models, as the history of technological applications of quantum theory attests. Hence, context-switching poses a fundamental challenge to any classical formulation of the FEP, and a fundamental explanadum for a quantum formulation.

## FEP for generic quantum systems

 

### Defining VFE for quantum systems

 

The FEP is a variational or least-action principle: it states that a system enclosed by an MB, and therefore having internal states that are conditionally independent of its environment, will evolve in a way that tends to minimize a VFE that is an upper bound on surprisal. Formally, the VFE $F()$, where $$ is a ``particular'' state $ = (b, )$ comprising MB $(b)$ and internal $()$ components, can be written ,

 
F() ()_Surprisal + D_KL[Q_ ( ) P( | b)]_Divergence ().

This functional as an upper bound on surprisal $() = - P()$ because the Kullback-Leibler divergence ($D_KL$) term is always non-negative. This KL divergence is between the density over external states $$, given the MB state $b$, and a variational density $Q_ ( )$ over external states parameterised by the internal state $$. If we view the internal state $$ as encoding a posterior over the external state $$, minimizing VFE is, effectively, minimizing a prediction error, under a generative model supplied by the NESS density. In this treatment, the NESS density becomes a probabilistic specification of the relationship between external or environmental states and particular (i.e. ``self'') states.

In the notation developed in and above, we can write the surprisal for a quantum system $A$ in its most general form as:

 
^A (t) = -P( (t) |A (t) )

and the corresponding evidence bound as:

 
D_KL[Q_ (t) ( B (t) ) P( B (t) | (t) ].

In the current setting, however, these expressions have little direct utility, as our effective starting point, Eq. , constrains neither $ A (t) $ nor $ B (t) $. Indeed, from a strict formal perspective, neither Eq. nor Eq. is well-defined in the current setting. The full boundary/MB state $ (t) $ is, moreover, not an observable for $A$ (or $B$), as the thermodynamic-resource sector $F$ remains unobservable by definition. We have, however, already derived in a representation of $A$'s prediction error, Eq. , which we reproduce here for reference:

 
Er_E (k) = d(^A_E (k), _E (k)).

In this expression, the timestep $k$ counts $A$'s internal clock time $t_A$ and the kernels and $_E$ are derived from observables and therefore constrained by the theory. The kernel $_E (k)$ represents the observable behavior of $$, as localized to the sector $E$, up to $t_A = k$. The kernel is $A$'s generative model of the action of the unknown dynamics on $$, also as localized to $E$. Hence $Er_E (k)$ represents $A$'s total reducible uncertainty about $B$ at $t_A = k$. It is, therefore, an upper bound on surprisal analogous, in the current setting, to $F( )$.

The operators $M^E_i$ referenced by Eq. , i.e. must, clearly, all be co-deployable. In practice, however, $E$ is as discussed above subject to context switches of the form $UR VR$ whenever $A$ switches between noncommuting pointer QRFs $$ and $$ and hence non-co-deployable operators $M^U_i$ and $M^V_i$. Hence $Er_E$ is only well-defined in the absence of context switches; in the presence of context switches the generalized uncertainty relation:

 u v /2

for pointer outcomes $u$ and $v$ can generate divergent uncertainties. Hence in practice, any system $A$ is faced with separately minimizing:

 
Er_X (k) = d(^A_X (k), _X (k)).

for each sector $X$ defined by a QRF $$. We can, therefore, formulate the FEP for generic quantum systems, taking context-switching into account, as:

 FEP: A generic quantum system $A$ will act so as to minimize $Er_X$ for each deployable QRF $$.

A trivial agent can be viewed as executing a trivial QRF, i.e. as only exercising choice of basis for writing to and reading from $$ as a whole, and so satisfies the FEP trivially.

### Sources of VFE for quantum systems

 

As noted in the Introduction, there is no source of objective randomness in the current formalism. Indeed, an observer $A$ can be regarded as certain of the states $ $, $|R $, $ P $, and $ Y $ of the observable sectors of $$ at every (external) time $t$. Uncertainty and prediction error -- and hence, VFE -- is generated in the current formalism by $A$'s in-principle ignorance of both the state $ B $ and the dynamics $_B$ of its interaction partner $B$. As the bits $A$ reads from $$ are written by $_B$, $A$'s ability to predict the future states of its observable sectors, and hence to minimize $Er_X$ for each sector $X$ via Eq. , depends on its ability to predict the behavior of $_B$ locally on each observable sector. As the thermodynamic sector $F$ is not observed, direct predictions on $F$ are not possible; the local behavior of $_B$ on $F$ can at best be predicted from its local behavior elsewhere. An animal, for example, must employ its available senses -- hence its observable sectors -- to predict the nutritional value of food.

The option space governing $A$'s ability to locally predict $_B$ is summarized in Fig. . What is important for $A$ is not the dynamic complexity or even the dimension of $_B$, both of which are unobservable in principle, but rather the dynamic complexity of the action of $_B$ on $$ (the dimension of this action is, clearly, just the dimension of $$). Here, the weak-interaction limit that allows separability between $A$ and $B$ is significant: $H_AB$ (and hence $$) must have significantly lower dimension that $H_B$ (and hence $_B$) if the weak interaction limit to is hold. The simplest case is shown in Fig. , Panel a), in which the system $B$ is a trivial agent deploying no QRFs other that the choice of basis for interactions with $$. The action of $_B$ is, in this case, limited to choice of basis, e.g., to rotating the $z$ axis $z_B$ in Fig. . As discussed in , basis rotation by $B$ generates quantum noise in the communication channel defined by $H_AB$ that is indistinguishable by $A$ from classical noise. Hence, the trivial agent $B$ in Fig. , Panel a) ``looks like'' a noise source to $A$. Emission of Hawking radiation from a black hole (BH) provides perhaps the most pure example of such a noise source; while the dimension ``inside'' the BH can be arbitrarily large (see e.g. ), the internal dynamics are uncoupled from the classical information encoded on the horizon and hence have no classical computational power. As will be discussed in below, a ``small'' trivial agent will be driven by the FEP toward entanglement with the larger system $A$.

The more interesting parts of $A$'s option space for prediction are shown in Fig. , Panel b), c), and d), in which $B$ is nontrivial. If $B$ is nontrivial, it deploys at least one QRF $$ acting on a sector $X_B$. As discussed in , $B$'s sectors must be mutually decoherent, so the action of $_B$ on $X_B$ is independent of its action elsewhere; it is this independence that makes prediction possible. If $X_B$ does not overlap any observable sector for $A$, however, $B$ will appear trivial, i.e. as a noise source, to $A$. Hence, the interesting cases are the ones in which $A$'s and $B$'s observable sectors overlap; this is the case, intuitively, in which $A$ and $B$ can ``see each other'' and hence interact in the ordinary, nontechnical sense of that term.

In Fig. , Panel b), $B$'s sector $X_B$ fully contains $X_A$. As noted above in connection with Eq. , all measure -- prepare QRFs $$ are symmetric, i.e $() = ()$. Preparation by $B$ of the bits in $X_A$ will, therefore, in general depend on bits outside of $X_A$ but within $X_B$, i.e. on bits with the remainder $X_B X_A$. The values of these bits are ``nonlocal hidden variables'' {{cite key="mermin:93" text="mermin:93"}} from $A$'s perspective; they affect what is observed on sector $X_A$ without being local to, i.e., contained within, $X_A$. Indeed, such bits may be within $F$ and hence unobservable in principle by $A$. Changes in the values of these nonlocal hidden variables are, effectively, context changes as defined in {{cite key="dzha:17b" text="dzha:17b"}} {{cite key="dzh:18" text="dzh:18"}}; probability distributions $P(X_A | )$ and $P(X_A | )$ for distinct hidden-variable states $$ and $$ may be different. The ``context-blind'' distribution $P(X_A)$ can, in this case, fail to be well-defined over time. Such failures manifest as violations of Leggett-Garg inequalities {{cite key="emary:13" text="emary:13"}}, i.e. as ``quantum hysteresis'' effects due to nonlocal (i.e. outside of $X_A$) and possibly unobservable causes. In the language of artificial intelligence or robotics, they appear as failures to solve the Frame Problem {{cite key="fg:21" text="fg:21"}}, the problem of predicting what will not change as the result of an action {{cite key="mccarthy:69" text="mccarthy:69"}}. If $X_A$ is a reference sector for $A$, Frame Problem solution failures on $X_A$ can result in failures of object re-identification {{cite key="fields:13" text="fields:13"}}. 

A situation in which $X_A$ fully contains $X_B$ presents similar issues to that in Fig. , Panel b), except here the ``hidden variables'' are in $X_A X_B$ and hence are accessible to $A$. The bits in $X_A X_B$ nonetheless contribute VFE -- effectively, noise -- to $X_A$ that is unconstrained by $X_B$. If $X_A$ and $X_B$ overlap with remainders, as in Fig. , Panel c), a similar noise contribution to $X_A$ (or on $B$'s side, to $X_B$) results. The final possibility is, clearly, that in which $X_A = X_B$ as shown in Fig. , Panel d). Here, the source of VFE is not noise, but rather differences in the computations implemented by the QRFs $$ and $$. Such differences correspond, in the notation of , to differences in the structures of the CCCDs implementing $$ and $$, e.g. differences in the ``connection weights'' if these are thought of as ANNs or VAEs. They correspond, in other words, to learning failures, e.g. due to insufficient training-set representativeness, as Eq. renders obvious. We can, therefore, represent the overall situation for any observer $A$ as:
 

consistently with Eq. above. Here ``noise'' includes VFE generated by unobserved context changes (Leggett-Garg violations or Frame Problem solution failures) as well as ``classical'' noise. 

### Asymptotic behavior of the FEP

 

Having seen how VFE is generated, we can now ask how it is minimized: how, in other words, an agent acts in accordance with the FEP. As discussed in the Introduction, the FEP in its classical form is effectively the statement that any system with sufficient stability to be a ``thing'' -- i.e. a system with a [quasi-] NESS density -- will act so as to preserve its ``thingness'' by maintaining the integrity of its MB and hence the integrity of its ``self'' as distinct from its surroundings. Comparing Eq. and , it becomes clear what this amounts to: a system ``self evidences'' by behaving in a way that minimizes noise while improving learning. This, as is well known, induces a trade-off: learning requires seeking uncertainty in order to minimize it. As emphasized in {{cite key="oudeyer:16" text="oudeyer:16"}}, successful learning requires a focus on learnable tasks and avoidance of unlearnable tasks. Hence, minimizing VFE is removing all removable noise. It does not, in practice, lead to perfect predictability of future MB states, but to best feasible predictability of future MB states. In classical FEP formulations, this becomes clearly evident in the form of a functional called expected free energy (EFE); namely, VFE expected under a posterior predictive density that is conditioned on action. In this setting, the most probable actions are those that minimise EFE and thereby resolve uncertainty or maximise information gain (a.k.a., intrinsic motivation or epistemic affordance). In short, novelty-seeking is an emergent property of any``thing", under the FEP.

We can, however, ask in the current framework how the FEP behaves asymptotically, i.e., what are the consequences for $A$ as, in the notation of Eq. , $Er_X (k) 0$ as $k $ for all observable sectors $X$. This clearly involves implementing a learning operator $_X$ for each sector $X$ that is capable of asymptotically-perfect learning: let us assume this is the case. What remains given Eq. is noise, including noise due to observed context switches. Only one mechanism for removing noise is available: that shown in Fig. , Panel d). Hence we can conclude:

 The FEP asymptotically drives alignment of QRFs across $$.

It drives any observer $A$, in particular, to match any context switches by its interaction partner $B$ in order to maintain QRF alignment. Let us now consider, therefore, a situation in which all QRFs deployed by $A$ and $B$ are aligned as in Fig. d), and in which all of $A$'s QRFs have learned the local behavior of $_B$ on their sectors perfectly. The local behavior of $_B$ on some shared sector $X$ is determined by $B$'s QRF $$. This QRF $$ is, however, a quantum computation; as such, it encodes nonfungible -- not finitely classically encodable -- information as shown in {{cite key="bartlett:07" text="bartlett:07"}}. The future behavior of $$ can, therefore, only be perfectly predicted by $$ itself, that is:
 
Er_X 0 = 

If $A$ and $B$ are separable, the consequent in Eq. violates the no-cloning theorem {{cite key="wooters:82" text="wooters:82"}}: it demands that the internal quantum state $ B_X (t) $, the time (external $t$) evolution of which implements $$, be replicated exactly in $A$. Hence, if Eq. holds, $A$ and $B$ cannot be separable. Therefore we have:

 If $AB$ is isolated, the FEP asymptotically drives the joint state $ AB $ to entanglement.

The claim that isolated systems are driven to entanglement is familiar from our initial discussion of bipartite interactions in : all isolated systems are driven to entanglement by unitary evolution. Separability is a special case, an approximation that holds only under conditions of weak interactions and short observation times. Hence, we can, finally, conclude:

 The FEP is, asymptotically, the Principle of Unitarity.

The FEP is, in other words, asymptotically equivalent to the first axiom of quantum theory. Any quantum system, therefore, must behave in accord with the FEP; doing so is simply approaching entanglement with its environment as required by the Principle of Unitarity. The FEP is therefore, consistent with the results obtained in {{cite key="friston:19" text="friston:19"}}, a fundamental, generic physical principle. Conversely, the Principle of Unitarity -- the principle that observable information is conserved -- can now be seen as a fundamental principle of cognitive science.

As an example of the FEP in action, let us return to the situation in which a ``small'' trivial system $B$ interacts with a larger, nontrivial system $A$ considered above. The only freedom $B$ has in this case is freedom of basis choice for reading and writing from $$. From $B$'s perspective, any basis choice that is misaligned with $A$'s basis choice generates noise. The FEP will, therefore, drive $B$ to align its choice of basis -- $z$ axis in Fig. -- with that of $A$. This basis alignment, however, leaves $B$ entangled with $A$. This is not surprising. When a photon, for example, interacts with an atom, it is completely absorbed and loses its identity as a ``thing''; its state becomes irreversibly entangled with that of the atom with which it interacts. 

We can develop this result more formally as follows, noticing that a preparation operation by $$ followed by a measurement operation by $$ can be described by a CCCD in the form of Diagram , with the classifiers $_i$ identified with the bits comprising sector $X$ that are prepared and then measured. The question of asymptotic behavior is then the question of whether this CCCD is symmetric, i.e. whether the cores $C^ = D^$ in Diagram . We approach this by considering the Markov kernels and $_X$, the difference between which defines the error $Er_X$ (via Eq. ) that the FEP asymptotically sends to zero. 

As shown in , following , every category $$ whose arrows form a set $K$ embeds fully as a subcategory into $$. There is, therefore, an induced mapping $: $ realizing $()$ as an embedded subcategory of $$ that consists of some objects of the latter, together with all of the arrows between them (for background on such embeddings, see e.g. {{cite key="adamek:04" text="adamek:04"}} {{cite key="awodey:10" text="awodey:10"}}).

Now we recall the direct association between Markov kernels and conditional probabilities, and apply the above embedding to the category $$ of conditional probabilities, following mainly {{cite key="culbertson:13" text="culbertson:13"}} {{cite key="culbertson:14" text="culbertson:14"}} (cf. {{cite key="giry:82" text="giry:82"}} {{cite key="lawvere:62" text="lawvere:62"}}). Objects of $$ consist of countably generated measurable spaces $(, _)$, and arrows of $$ between two such objects, having the form:

: (, _) (, _).

These arrows are Markov kernels assigning to each $x $, and each measurable set $Q _$, the probability of $Q$ given $x$, denoted here by $(Q x)$, whenever defined.
We can also write this as $p_(Q, x)$, the (regular) conditional probability determined by the arrow $$, `regular' in so far that $$ is conditioned on points rather than on measurable sets in $_$. As arrows given by Eq. specify a Markov process, they comprise a semigroup, and therefore a set. Hence, we obtain a full embedding $ $, where the (arrow) set $K$ is identified with a set of conditional probabilities $K = p_(S, x) [0,1]$.In a similar way, Abramsky in {{cite key="abramsky:12" text="abramsky:12"}} shows that the Dirac-von Neumann formulation of quantum mechanics can be conveniently represented in the category $$. Using the fact that $$ and the Channel Theory category $$ are isomorphic categories with respect to their respective objects and arrows, we can summarize as follows:

The category $$ embeds fully into $$ with classification $_$ realized by the conditional probability $p_( )$ (the Chu space valuation/satisfaction relation) whenever this is defined.

Without loss of generality, we can assume the CCD in Diagram to be a diagram in this embedded subcategory (for a survey of probability spaces and Bayesian belief networks in terms of the categories $$ and $$, see ).

We can now proceed to consider the asymptotic behavior of the FEP, in particular the conditions under which $ _X - ^A_X 0$ for an arbitrary system $A$ and sector $X$ (with QRF $$), in the setting where $A$ interacts with some $B$ and the joint system $AB$ is isolated. To make sense of the formal difference $_A - _B$, that is, to make sense of the difference between two arrows in $$, we can use the metric distance on Markov kernels as in Eq. . This distance is then manifestly the difference between the conditional probabilities $p__A( ) - p__B( )$, in the way the corresponding Markov kernels determine these as described above. As discussed previously, this is a difference in the (conditional) probabilities of observable behavior in sectors. Thus, $ _A - _B 0$ is interpreted as the metric distance $d(_A,_B) 0$ in the asymptotic limit.

With the labeling by $A,B$, let us return to which we adopt to provide two separate CCDs as specified by denoted by $_A$ and $_B$. The asymptotic limit $ 0$ of the metric distance of the kernels determining the difference of the conditionals (hence $ 0$ in the asymptotic limit) provides the sense in which the diagrams $_A$ and $_B$, along with their respective colimits $('_A)$ and $('_B)$, can be identified in this limit (or in the notation of Diagram , the cores $C^$ and $D^$ as required above become identical).

## Discussion

 

### High-level overview

 

While much of the foregoing has been technical, it is conceptually straightforward. To briefly review, the classical FEP as developed in {{cite key="friston:19" text="friston:19"}} considers the joint environment-agent system as a random dynamical system that possesses an attracting set. By placing particular constraints on the coupling among systemic states (e.g., with sparse coupling in flow operators or stochastic differential equations), one can partition the joint state space into external, internal and blanket (MB) states. In turn, the blanket states are partitioned into sensory states that mediate the influence of external states on internal states and active states that mediate the influence of internal states on external states. Crucially, this particular partition imposes conditional independence between internal and external states, given the blanket states. The final move in the classical FEP is to induce a variational density $Q_ ( )$ over external states that is parameterised by internal states. It is then fairly straightforward to show that the expected flow of internal (and active) states can be expressed as a gradient flow on a variational free energy. This free energy is effectively the divergence between the variational density encoded by internal states and the density over external states conditioned on the blanket states. This licences an interpretation of internal and active states in terms of active inference, or a Bayesian mechanics, in which their expected flow can be read as perception and action, respectively. In other words, active inference is a process of Bayesian belief updating that incorporates active exploration of the environment.

Reformulating the FEP within quantum information theory allows us to drop the assumption of an observer-independent spacetime background characterized by (continuous) frames of reference that can be specified to infinite precision, and also to drop the assumption of randomness. In the quantum formulation, the blanket states are implemented by a holographic screen separating the interacting systems $A$ and $B$. The screen is the (topological) locus of the interaction $H_AB$; ``sensory'' and ``active'' states of the classical MB become incoming and outgoing encodings of bits on the screen. The interaction is symmetrical across the screen: the reciprocal exchange between ``internal'' $A$ and ``external'' $B$ systems takes the form of answers and questions (formulated as Hermitian operators $M^k_i$), where questions correspond to classical action (mediated by active states) and answers correspond to classical perception (mediated by sensory states). There is, crucially, no assumption that $A$ and $B$ share preparation and measurement bases; basis mismatches between $A$ and $B$ generate quantum noise that is ``perceived'' as classical noise.

An ``agent'' in the quantum formalism is a system that deploys quantum reference frames -- effectively, concepts that identify persistent objects and their time-varying states -- when interacting with its environment. Deploying distinct QRFs breaks the thermodynamic symmetry of the screen for each agent, redirecting energy flows within each agent to fund processing and recording memory records of some bits while others -- those in the ``thermodynamic'' sector $F$ -- remain necessarily unobserved. Thus the quantum formalism explicitly enforces a distinction that the classical formalism leaves implicit: that between observed and unobserved parts of the environment. Mismatches between QRFs deployed by two interacting agents generate noise and prediction errors, including incorrect Frame Problem solutions and failures to correctly re-identify objects.

In the classical setting, agents ``self-evidence'' by maintaining their nonequilibrium steady-states or, equivalently, the integrity of their MBs. From a mathematical point of view, this is maintaining their identities (in the sense of being independently well-defined) as systems. In the quantum setting, being independently well-defined is being separable from -- not entangled with -- the environment; hence ``self-evidencing'' is maintaining separability. The FEP identifies self-evidencing with the minimization of Bayesian prediction error: to``be" is to be capable of successful predictions; sometimes described as ``predicting yourself into existence". Minimizing prediction error is, in the quantum setting, minimizing the difference between two Markov kernels. As in the classical setting, noise and errors due to insufficient learning must both be minimized, a process that requires trade-offs between the two.

The classical and quantum formulations of the FEP differ in their asymptotic behavior, i.e., as total prediction error is driven toward zero. A classical ``perfect predictor'' achieves maximal classical correlation and hence maximal behavioral synchrony with its environment; it becomes a ``perfect regulator'' in the sense of the good regulator theorem {{cite key="conant:70" text="conant:70"}}. In a quantum setting, perfect prediction entails shared QRFs between interaction partners and hence entanglement; a quantum ``perfect regulator'' becomes indistinguishable from the environment it is predicting. While this difference in asymptotic behaviors is a formal, mathematical outcome, it can be traced to a difference in fundamental assumptions. The classical formalism assumes a spacetime background, and hence can rely on separation in space to distinguish between systems. The quantum formalism is background free: space is simply an observable, represented by a QRF that a system may or may not deploy. It can, therefore, play no ``ontic'' role in maintaining distinctions between systems. This reflects the general role of (``physical'' 3d) space in quantum field theories: space is there to enforce separability (see {{cite key="addazi:21" text="addazi:21"}} for a general discussion of this point from a gauge-theoretic perspective).

Both classical and quantum formulations of the FEP engender a fundamental form of epistemic solipsism, in the sense that the coupling between internal and external systems precludes the states of one from ever ``knowing'' the states of the other. While this seems counter-intuitive, it is a straightforward consequence of the use of vector spaces to represent physical states. Vector-space product operators -- the classical Cartesian product or the Hilbert-space tensor product -- are by definition associative (equivalently, dynamic operators such as Hamiltonians are additive); product decompositions are, therefore, undetectable across decompositional boundaries in any vector space {{cite key="fields:16" text="fields:16"}}. This sense of epistemic solipsism does not, as Fuchs emphasizes {{cite key="fuchs:10" text="fuchs:10"}}, in any way suggest ontic or metaphysical solipsism. Both classical and quantum formulations of the FEP -- indeed, any theory of measurement or observation -- requires two interacting systems, observer and observed. The idea of a metaphysically solipsist theory of observation is self-contradictory. 

### Summary of results

 

We have obtained three results in this paper:

 Given the standard free-choice assumption, the intuitive idea of an ``agent'' or IGUS can be fully formulated within background-independent, scale-free quantum information theory.
 The FEP can be given a quantum-theoretic formulation that renders it applicable to generic quantum systems.
 When formulated as a generic principle of quantum information theory, the FEP is asymptotically equivalent to the Principle of Unitarity.

Result 1) places the long-standing practice of treating generic quantum systems as ``observers'' on a firm theoretical foundation. It allows a formal specification, in the language of QRFs, of exactly what systems a given observer is capable of recognizing and what states of those systems it is capable of measuring. Such specifications require no ``ontic'' assumptions of observer-independent systems; hence they are compliant with a device-independent theoretical strategy. Result 1) also provides a formal definition of an ``agent'' in the context of the free-choice assumption, and provides a generic language -- the category-theoretic language of Channel Theory -- for specifying the semantics assigned by an agent to an observational outcome. Finally, Result 1) shows how semantics arise from thermodynamic symmetry breaking on a holographic screen, and provides a formal mechanism for quantifying energy flows that enable classical computation and classical memory encoding.

Result 2) extends the range of applicability of the FEP to generic quantum systems independently of spacetime background or scale-dependent assumptions. Quantum fields, black holes, and other spatially-distributed or topologically-defined systems can, therefore, be regarded as Bayesian observers and, if free choice is assumed, as Bayesian agents. Result 2) therefore makes clear the sense in which generic quantum systems can be regarded as ``users'' of quantum information theory, as proposed under the rubric of QBism {{cite key="fuchs:13" text="fuchs:13"}} {{cite key="mermin:18" text="mermin:18"}} {{cite key="fuchs:10" text="fuchs:10"}}. Indeed Result 2) renders QBism a consequence of quantum information theory, not an interpretation.

Result 3) shows that the FEP is compliant with the Principle of Unitarity and, conversely, that unitary evolution is compliant with the FEP. It allows us, in particular, to understand quantum context-switching as both a source of prediction errors and a strategy for reducing prediction errors. Result 3) also allows us to view separability as a resource for classical communication and computation that is analogous to entanglement as a resource for quantum communication and computation. Hence, it allows us to consider trade-offs between these resources by systems that maintain approximate separability while also employing shared entanglement. Such systems have been studied in the abstract, and can potentially exceed the computational power of Turing machines (e.g. can solve the Halting problem as shown in {{cite key="ji:21" text="ji:21"}}). Result 3) suggests that (some) biological systems may have this capability, as discussed further in below. 

### Applications to biological cognition

 

In addition to the results listed above, the current framework has a variety of more specifically biological consequences, some of which have been discussed already in {{cite key="fgl:21" text="fgl:21"}}. It predicts, for example, that moving in ordinary 3d space does not require a QRF for Euclidean space and hence, does not require an experience of space. From a classical perspective, this is certainly true; as evidenced e.g. by place and grid cells in mammalian brains {{cite key="moser:15" text="moser:15"}} {{cite key="stachenfeld:17" text="stachenfeld:17"}} {{cite key="whittington:19" text="whittington:19"}} that appear to encode a coarse-grained representation of location, head-direction etc., in various frames of reference. This coarse graining endorses another prediction; namely, that actionable classical encodings are coarse-grained. Any system that encodes information irreversibly is, therefore, faced with a choice that its computational architecture must resolve: the trade-off between preserving information in memory and losing information due to coarse graining. On a classical FEP account, this coarse graining is mandated by the minimization of VFE, which can be expressed as complexity minus accuracy. Classically, complexity corresponds to the KL divergence between posterior and prior beliefs as in Eq. . This relative entropy clearly depends upon the degree of discretisation or coarse graining afforded by the dimensionality of internal states. Effectively, this KL divergence scores the computational and thermodynamic cost of belief updating that is mitigated by coarse graining or, in quantum terms, devoting memory resources to the results computed by only some QRFs, possibly in a context-sensitive fashion {{cite key="lloyd:13" text="lloyd:13"}}.

The ubiquity of context-dependent effects leads to another prediction: living systems in complex environments will evolve context and attention switching systems. On a classical view, this entails the identification of context (cf. the role of pointers) in a hierarchical generative model, where high level states contextualise the processing of lower level states. This immediately introduces the notion of MBs or holographic screens in the joint space of an agent's internal states, i.e. a notion of modularity supported by shared memory. This is gracefully accommodated by the channel theory of QRFs as developed in . Indeed, much work in the classical field of active inference rests upon optimising the hierarchical structure of deep generative models, via various free energy minimizing processes {{cite key="davis:03" text="davis:03"}} {{cite key="george:09" text="george:09"}} {{cite key="friston:17a" text="friston:17a"}} {{cite key="friston:17b" text="friston:17b"}}. This is especially true for generative models of navigation and language {{cite key="mackay:95b" text="mackay:95b"}} {{cite key="teh:06" text="teh:06"}} {{cite key="friston:20" text="friston:20"}} that are almost universally based upon quantisation or discretisation of state spaces. The attendant Boolean logic that arises from the imposition of Boolean constraints by QRFs may have important practical applications, as demonstrated by recent work in active vision and scene construction {{cite key="parr:17" text="parr:17"}} that rests upon a generative model of the sensory (visual) consequences of visually foraging a scene with multiple objects. Active inference in this context can be seen as an inversion of a generative model that maps from causes (external objects), to consequences (sensory states) (cf. {{cite key="pizlo:01" text="pizlo:01"}}).

The inversion of generative models for active vision is extremely difficult and ill-posed due to its computational complexity. These models have to accommodate all the natural physical laws of motion and optics (e.g., occlusion). The inversion of these models corresponds to the measurement operators that mediate belief updating. In a classical setting, this can be massively finessed by coarse graining the problem and applying Boolean operators. For example, if one object is near and another object is far, an agent will see the near object. Quantising or coarse graining the internal (i.e. generative) model along these lines reduces the likelihood mapping to a set of relatively simple Boolean operators that could be cast as measurement operators in a quantum-theoretic context. At present, when these operators are encoded on standard classical computers for simulation, they are effectively implemented with enormous tensors. Reading and writing these tensors into working memory dwarfs the actual compute time and renders active vision schemes of this sort computationally and thermodynamically inefficient. One might imagine that a combination of quantum computing {{cite key="feynman:82" text="feynman:82"}} {{cite key="nielsen:00" text="nielsen:00"}} and neuromorphic engineering {{cite key="mead:90" text="mead:90"}} {{cite key="tang:19" text="tang:19"}} may be able to parallel the efficiency of human vision.

There are, in addition, certain technical problems that are resolved in moving from a classical to a quantum FEP formulation of active inference that go beyond a commitment to unitary processes and binary measurement operators. These include problems entailed by assuming reference frames that can be specified to infinite precision. In formalising the asymptotic behaviour of belief updating in the absence of random fluctuations in the classical formalism, for example, one has to deal with differential entropies that are ill-defined for very precise conditional densities, e.g. Dirac Delta functions. One workaround is to use Jaynes' limiting density of discrete points (LDDP) {{cite key="jaynes:57" text="jaynes:57"}}, which brings us back to where we started, namely finite dimensional Hilbert spaces and discrete state spaces.

Finally, from a more philosophical perspective, the framework presented here is consistent with {{cite key="fgl:21" text="fgl:21"}} {{cite key="levin:20" text="levin:20"}} {{cite key="friston:20a" text="friston:20a"}} in supporting a panpsychist perspective on questions of agency, sentience, and cognition. As our Definition of agency illustrates, traditional binary categorizations of entities into those having agency, sentience, and cognition and those lacking them are replaced here by continua of ``interestingness'' along these dimensions. Definition assumes free choice, in particular of measurement basis. The Conway-Kochen theorem {{cite key="conway:09" text="conway:09"}} states that if any physical system is assumed to have free choice, then all physical systems must be assumed to have free choice. ``Free choice'' in this case means behavior that is not determined by (cannot be fully predicted given) the events in the system's past lightcone. Determination of behavior by events in the past lightcone is local determinism; such local determinism is fundamentally inconsistent with the global determinism implied by unitarity {{cite key="fields:13a" text="fields:13a"}}. Hence what is interesting is the extent of choice. As emphasized in {{cite key="friston:19" text="friston:19"}}, interesting choices are implemented by internal processes. An electron, for example, has internal states -- its charge and mass are not states of its MB -- but they are invariant, and so do not implement choices. The internal states of rocks are not invariants -- changes in water content or radioactive decay can occur -- but they do not, in general, implement interesting choices from our human perspective. Interesting choices require interesting sensations and actions, and hence significant internal energy flows as discussed above. They require differential use of thermodynamic resources to deploy multiple QRFs that probe the observable environment in different ways. Systems, including organisms, clearly do this to different extents; even among humans, the extent of variation is striking. Consonant with a broadly-construed enactivism {{cite key="maturana:80" text="maturana:80"}} {{cite key="varela:91" text="varela:91"}} {{cite key="anderson:03" text="anderson:03"}} {{cite key="froese:09" text="froese:09"}}, we view such active exploration of the environment -- hence, active inference -- as indicating cognition and intelligence. 

### Predictions and open questions

 

The results obtained here suggest that the field of quantum biology is far larger than has so far been explored; indeed they suggest that all biological systems are properly considered quantum systems and can be expected to employ quantum coherence as an information processing resource. This suggestion is of course not novel, having been explored by many authors from philosophical, theoretical, and increasingly over the past two decades, empirical perspectives {{cite key="schrodinger:44" text="schrodinger:44"}} {{cite key="wigner:61" text="wigner:61"}} {{cite key="penrose:89" text="penrose:89"}} {{cite key="hameroff:96" text="hameroff:96"}} {{cite key="tegmark:00" text="tegmark:00"}} {{cite key="davies:04" text="davies:04"}} {{cite key="hameroff:04" text="hameroff:04"}} {{cite key="arndt:09" text="arndt:09"}} {{cite key="lambert:12" text="lambert:12"}} {{cite key="melkikh:15" text="melkikh:15"}} {{cite key="brookes:17" text="brookes:17"}} {{cite key="mcfadden:18" text="mcfadden:18"}} {{cite key="marais:18" text="marais:18"}} {{cite key="cao:20" text="cao:20"}} {{cite key="kim:21" text="kim:21"}}. We have, however, shown here that it follows from general principles: quantum systems with sufficiently complex internal information flows can be expected to exhibit active inference, and hence to behave like organisms. Indeed, quantum systems that do not display evident intelligence -- quantum systems that are trivial agents -- become an unusual special case. Conversely, the results obtained here suggest that the concepts of active inference, agency, Bayesian satisficing, and cognition are applicable to generic quantum systems, and hence to physical systems across the board. This turns the traditional question of the emergence of intentionality {{cite key="polanyi:68" text="polanyi:68"}} {{cite key="rosen:86" text="rosen:86"}} {{cite key="ellis:05" text="ellis:05"}} on its head: by making agency a generic expectation, it makes the ``merely physical'' the special case demanding explanation. It thus suggests that the traditional division between agency and mechanism is a hindrance, not a help, in the task of understanding the natural world.

We make, in particular, the following predictions:

 The internal, molecular-scale dynamics of both prokaryotic and eukaryotic cells implement quantum information processing, i.e., make essential use of quantum coherence as a computational and memory resource. This is consistent with recent results showing that the free energy budgets of biological systems across known phylogeny are orders of magnitude short of the resources required for purely classical computation at the molecular scale {{cite key="fl:21" text="fl:21"}}.
 Interacting biological systems trade off separability against entanglement and hence classical against quantum communication. Interactions between biological systems from the molecular scale upwards can be expected to display quantum contextuality and violations of the Bell and Leggett-Garg inequalities.

These predictions remain largely untested, both for reasons of technical difficulty and due to a still-pervasive traditional view of macroscopic systems as ontically classical. The mechanistic role of entanglement -- even in relatively well-established systems such as light harvesting -- remains subject to considerable debate {{cite key="marais:18" text="marais:18"}} {{cite key="cao:20" text="cao:20"}} {{cite key="kim:21" text="kim:21"}}. Quantum context switching has been detected in human subjects {{cite key="cervantes:18" text="cervantes:18"}} {{cite key="basieva:19" text="basieva:19"}}, but whether it is properly considered ``quantum'' or merely ``quantum-like'' remains open to question {{cite key="khrennikov:15" text="khrennikov:15"}}. Neither Bell nor Leggett-Garg inequality violations have been conclusively demonstrated with biological systems.

Setting technical difficulties aside, we suggest that coherence effects in biological settings may be systematically overlooked due to being dismissed as ``noise'' or ``random coincidence.'' Thermal noise in biological settings is well characterized; general environmental variation, including effects of signaling by other cells or organisms, is less straightforwardly modeled or controlled. Experimental designs that explicitly test for coherence effects will, we expect, be required to test the above predictions. Focused theoretical support for such designs is therefore necessary. 

Interactions involving multiple agents remain an open theoretical as well as experimental-design problem. In the bipartite setting employed for the technical analysis above, every agent interacts with its entire surrounding, whether the bits transferred by this interaction are observed and processed or not (i.e. whether they are included in sector $E$ or $F$). This does not change in a multi-party setting; each agent still interacts with its entire surround, identifying other agents (or not) via specific QRFs. The ubiquitous assumption that inter-agent communication is classical, made in domains as disparate as cell-cell interaction and human natural language use, becomes problematic in this setting. As discussed in , shared QRFs are required for fully-shared, counterfactual-supporting semantics, but they induce entanglement (see also the discussion of this point in {{cite key="fgm:21" text="fgm:21"}}). The extent of shared semantics is not readily observable in living systems. In a fully classical setting, generalised synchronisation (a.k.a., synchronisation of chaos) emerges when two free energy minimising `partners' observe each other {{cite key="frith:15" text="frith:15"}}. ``Perfect prediction'' of the partner's behavior may result, driven by classical learning of a shared generative model, implicitly resolving the hermeneutics problem in the communication context {{cite key="frith:13" text="frith:13"}} {{cite key="frith:15a" text="frith:15a"}}. Recognizing a particular communication partner, in this case, requires invoking a particular generative model, the correct model to predict that partner's behavior {{cite key="isomura:19" text="isomura:19"}}. Such classical synchronization is not, however, robust against perturbation; altering one agent's model does not ``automatically'' alter the other, as would be expected if the models, i.e. the QRFs implemented by the two agents were entangled. Both theoretical and experimental characterization of relevant QRFs will be required to assess the extent to which classical communication can be considered purely classical, and detemine where and how quantum coherence contributes to in-practice successful shared semantics.

Darwinian evolution can be viewed as a process of variation and selection of QRFs, and hence as an instance of the multiple-agents problem in which semantics is only partially shared. Evolution can be given a natural description in the framework of the classical FEP {{cite key="friston:13" text="friston:13"}} {{cite key="campbell:16" text="campbell:16"}} {{cite key="fl:20a" text="fl:20a"}} {{cite key="fl:20b" text="fl:20b"}}. Variation and selection have been advanced as a model of decoherence under the rubric of quantum Darwinism {{cite key="zurek:03" text="zurek:03"}} {{cite key="zurek:09" text="zurek:09"}}; see {{cite key="campbell:10" text="campbell:10"}} for a discussion from the perspective of universal Darwinism. The selection mechanism invoked by quantum Darwinism, however, assumes QRF sharing by multiple agents {{cite key="fields:10" text="fields:10"}}; see {{cite key="fgm:21" text="fgm:21"}} {{cite key="fm:20" text="fm:20"}} for discussion. While the present results allow any evolutionary system coupled to a larger environment to be viewed as a Bayesian agent implementing active inference, a fully-satisfactory account of variation and selection within a quantum framework remains to be developed. 

Additional theoretical work is also needed to understand the relationships among the many distinct models of quantum contextuality that have been put forward, often with the use of quite different formal tools (e.g. {{cite key="abramsky:11" text="abramsky:11"}} {{cite key="abramsky:12a" text="abramsky:12a"}} {{cite key="popescu:14" text="popescu:14"}} {{cite key="adlam:21" text="adlam:21"}}). The question of ``context'' is deeply tied up with that of what is to be regarded as the ``environment'' or ``surrounding'' of any given system. This is a particularly critical question at the cellular level, where multiple signaling modalities with different spatial ranges and temporal characteristics are present. Models that explicitly characterize the ``spaces'' in which cells and multicellular systems operate -- e.g. the space of potential morphologies, or that of potential messages from interaction partners -- and that consider constraining effects of one space on another both within and between scales will be needed to understand the roles of context, and of context switching, in biological systems.

In closing, we hope that we have shown to readers familiar with the FEP and the active inference framework that quantum effects are worth considering both theoretically and in experimental design. For readers not familiar with the classical FEP but literate in quantum theory (or vice versa), we hope this paper has gone some way to contextualizing your QRFs in sense-making via Markov blankets and their underlying holographic screens.

## Conflict of Interest Statement

The authors declare that the research was conducted in the absence of any commercial or financial relationships that could be construed as a potential conflict of interest.

## Funding

The work of C.F. is supported in part by the Emerald Gate Foundation. K.J.F. is supported by funding for the Wellcome Centre for Human Neuroimaging (Ref: 205103/Z/16/Z) and the Canada-UK Artificial Intelligence Initiative (Ref: ES/T01279X/1). M.L. gratefully acknowledges support by the Guy Foundation Family Trust (103733-00001), the John Templeton Foundation (62212), and the Elisabeth Giauque Trust.

Friston KJ. A theory of cortical responses. Philos Trans R Soc Lond B, Biol Sci 2005;360:815--36.

Friston KJ, Kilner J, Harrison L. A free energy principle for the brain. J Physiol Paris 2006;100:70--87.

Friston KJ, Stephan KE. Free-energy and the brain. Synthese 2007;159:417--58.

Friston KJ. The free-energy principle: a unified brain theory? Nat Rev Neurosci 2010;11:127--38.

Friston KJ. Life as we know it. J R Soc Interface 2013;10:20130475.

Friston KJ, FitzGerald T, Rigoli F, Schwartenbeck P, Pezzulo G. Active inference: a process theory. Neural Comput 2017;29:1--49.

Ramstead MJ, Badcock PB, Friston KJ. Answering Schrödinger’s question: a free-energy formulation. Phys Life Rev 2018;24:1--16.

Ramstead MJ, Constant A, Badcock PB, Friston KJ. Variational ecology and the physics of sentient systems. Phys Life Rev 2019;31:188--205.

Kuchling F, Friston K, Georgiev G, Levin M. Morphogenesis as Bayesian inference: A variational approach to pattern formation and control in complex biological systems. Phys Life Rev 2020;33:88--108

Friston K. A free-energy principle for a particular physics. Preprint arxiv:1906.10184 (2019).

Clark A. How to knit your own Markov blanket: Resisting the Second Law with metamorphic minds. In: Metzinger T, Wiese
W (eds), Philosophy and Predictive Processing: 3. Frankfurt am Main: MIND Group, 2017.

Scholl BJ, Tremoulet PD. Perceptual causality and animacy. Trends Cogn Sci 2000;4:299--309.

Fields C, Glazebrook JF, Levin M. Minimal physicalism as a scale-free substrate for cognition and consciousness. Neurosci Cons 2021;7:niab013.

Levin M. Life, death, and self: fundamental questions of primitive cognition viewed through the lens of body plasticity and synthetic organisms. Biochem Biophys Res Comm 2020;564:114--133.

Von Neumann J. The Mathematical Foundations of Quantum Mechanics. Princeton, NJ: Princeton University Press, 1955.

Omn `es R. Consistent interpretations of quantum mechanics. Rev Mod Phys 1992;64:339--382.

Zurek WH. Decoherence, einselection and the existential interpretation (the rough guide). Phil Trans R Soc A 1998;356:1793--1821.

Zurek WH. Decoherence, einselection, and the quantum origins of the classical. Rev Mod Phys 2003;75;715--775.

Schlosshauer M. Decoherence, the measurement problem, and interpretations of quantum mechanics. Rev Mod Phys 2003;76:1267--1305.

Schlosshauer M. Decohenece and the Quantum to Classical Transition. Springer, Berlin, 2007.

Bassi A, Lochan K, Satin S, Singh TJ, Ulbricht H. Models of wave-function collapse, underlying theories, and experimental tests. Rev Mod Phys 2013;85:471--527.

Landsman NP. Between classical and quantum. In: Butterfield J, Earman J. (eds.), HandBook of the Philosophy of Science: Philosophy of Physics. Elsevier, Amsterdam, Netherlands, 2007, pp. 417--553.

Cabello A. Interpretations of quantum theory: A map of madness. Preprint arxiv:1509.04711v1, 2015.

Wheeler JA. Law without law. In: Wheeler JA, Zurek W (eds), Quantum Theory and Measurement. Princeton, NJ: Princeton University Press, 1983, pp. 182--213.

Feynman RP. Simulating physics with computers. Int J Theor Phys 1982;21:467--488.

Deutsch D. Quantum theory, the Church-Turing principle and the universal quantum computer. Proc R Soc A 1985;400: 97--117.

Nielsen MA, Chuang IL. Quantum Computation and Quantum Information. New York: Cambridge University Press, 2000.

Hardy L. Quantum theory from five reasonable axioms. Preprint arxiv:quant-ph/0101012v4 (2001).

Fuchs CA. Quantum mechanics as quantum information, mostly. J Mod Opt 2003;50:987--1023.

Brassard G. Is information the key? Nat Phys 2005;1:2--4.

Chiribella G, D'Ariano GM, Perinotti P. Informational derivation of quantum theory. Phys Rev A 2011;84:012311.

Masanes L, M "uller MP. A derivation of quantum theory from physical requirements. New J Phys 2011:13;063001.

Fuchs C, Schack R. Quantum Bayesian coherence. Rev Mod Phys 2013;85:1693--1715.

Grinbaum A. How device-independent approaches change the meaning of physical theory. Stud Hist Phil Mod Phys 2017;58:22--30.

Mermin ND. Making better sense of quantum mechanics. Rep Prog Phys 2018;82:012002.

M "uller MP. Law without law: from observer states to physics via algorithmic information theory. Quantum 2020;4:301.

Fields C, Glazebrook JF. Representing measurement as a thermodynamic symmetry breaking. Symmetry 2020;12:810.

Fields C, Glazebrook JF, Marcian `o A. Reference frame induced symmetry breaking on holographic screens. Symmetry 2021;13:408.

Aharonov Y, Kaufherr T. Quantum frames of reference. Phys Rev D 1984;30:368--385.

Bartlett SD, Rudolph T, Spekkens RW. Reference frames, super-selection rules, and quantum information. Rev Mod Phys 2007;79:555--609.

Ad 'amek J, Herrlich H, Strecker GE. Abstract and Concrete Categories: The Joy of Cats. New York: Wiley, 2004. Available at http://katmat.math.uni-bremen.de/acc (Accessed May 26, 2019)

Awodey S. Category Theory. (Oxford Logic Guides, 62). Oxford, UK: Oxford University Press, 2010.

Barwise J, Seligman J, Information Flow: The Logic of Distributed Systems (Cambridge Tracts in Theoretical Computer Science, 44). Cambridge, UK: Cambridge University Press, 1997.

Kochen S, Specker EP. The problem of hidden variables in quantum mechanics. J Math Mech 1967;17:59--87.

Mermin D. Hidden variables and the two theorems of John Bell. Rev Mod Phys 1993;65:803--815.

Gell-Mann M, Hartle JB. Quantum mechanics in the light of quantum cosmology. In Zurek W (ed) Complexity, Entropy, and the Physics of Information. Boca Raton, FL: CRC Press, 1989; pp. 425--458.

Bell JS. On the Einstein-Podolsky-Rosen paradox. Physics 1964;1:195--200

Emary C, Lambert N, Nori F. Leggett-Garg inequalities. Rep Prog Phys 2013;77:016001.

Landauer R. Irreversibility and heat generation in the computing process. IBM J Res Devel 1961;5:183--195.

Landauer R. Information is a physical entity. Physica A 1999;263:63--67.

Bennett CH. The thermodynamics of computation. Int J Theor Phys 1982;21:905--940.

Lloyd S. Ultimate physical limits to computation. Nature 2000;406:1047--1054.

Zweir MC, Chong LT. Reaching biological timescales with all-atom molecular dynamics simulations. Curr Opin Pharmacol 2010;10:745--752.

Wang Q, Schoenlein RW, Peteanu LA, Mathies RA, Shank CV. Vibrationally coherent photochemistry in the femtosecond primary event of vision. Science 1994;266:422--424.

Fuchs C. QBism, the Perimeter of quantum Bayesianism. Preprint arxiv:1003.5209, 2010.

Moretti V, Oppio M. Quantum theory in real Hilbert space: How the complex Hilbert space structure emerges from Poincar 'e symmetry. Rev Math Phys 2017;29:17500021.

Renou M-O, Trillo D, Weilenmann M, Thinh LP, Tavakoli A, Gisin N, Ac 'in A, Navascu 'es M. Quantum physics needs complex numbers. Preprint arxiv:2101.10873, 2021.

Baez JC. Getting to the bottom of Noether's theorem. Preprint arxiv:2006.14741, 2020.

Kauffman LH. Eigenforms and quantum physics. Cybernet Human Knowing 2011;18:111--121.

Aspect A, Grangier P, Roger G. Experimental realization of the Einstein-Posolsky-Rosen gedankenexperiment: A new violation of Bell's inequalities. Phys Rev Lett 1982;49:91--94.

Fields C, Marcian `o A. Sharing nonfungible information requires shared nonfungible information. Quant Rep 2019;1: 252--259.

Fields C, Marcian `o A. Holographic screens are classical information channels. Quant Rep 2019;2;326--336.

Wheeler JA. Information, physics, quantum: The search for links. In Zurek W (ed) Complexity, Entropy, and the Physics of Information. Boca Raton, FL: CRC Press, 1989; pp. 3--28.

't Hooft G. Dimensional reduction in quantum gravity. In Ali A, Ellis J, Randjbar-Daemi S. (eds) Salamfestschrift. Singapore: World Scientific, 1993, pp. 284--296.

Susskind L. The world as a hologram. J Math Phys 1995;36:6377--6396.

Bousso R. The holographic principle. Rev Mod Phys 2002;74:825--874.

Almheiri A, Hartman T, Maldacena J, Shaghoulian E, Tajdini A. The entropy of Hawking radiation. Rev Mod Phys 2021;93:035002.

Addazi A, Chen P, Fabrocini F, Fields C, Greco E, Lulli M, Marcian `o A, Pasechnik R. Generalized holographic principle, gauge invariance and the emergence of gravity `a la Wilczek. Front Astron Space Sci 2021;8:563450.

Fields C, Marcian `o A. Markov blankets are general physical interaction surfaces. Phys Life Rev 2020;33:109--111.

Bohr N. Atomic Physics and Human Knowledge. New York: Wiley, 1958.

Gisin N. Non-realism: Deep thought or a soft option? Found Phys 2012;42:80--85.

Conway JH, Kochen S. The strong free will theorem. Notices AMS 2009;56(2):226--232.

Horsman C, Stepney S, Wagner RC, Kendon V. When does a physical system compute? Proc R Soc A 2014;470:20140182.

Rice HG. Classes of recursively enumerable sets and their decision problems. Trans Am Math Soc 1953;74:358--366.

Fields C, Levin M. How do living systems create meaning? Philosophies 2020;5:36.

Quive WVO. Word and Object. Cambridge, MA: MIT Press, 1960.

Zanardi, P. Virtual quantum subsystems. Phys Rev Lett 2001;87:077901.

Zanardi P, Lidar DA, Lloyd S. Quantum tensor product structures are observable-induced. Phys Rev Lett 2004;92:060402.

Dugi 'c M, Jekni 'c J. What is ``system'': Some decoherence-theory arguments. Int J Theor Phys 2006;45:2249--2259.

Dugi 'c M, Jekni 'c-Dugi 'c J. What is ``system'': The information-theoretic arguments. Int J Theor Phys 2008;47:805--813.

De la Torre AC, Goyeneche D, Leitao L. Entanglement for all quantum states. Eur J Phys 2010;31:325--332.

Harshman NL, Ranade KS. Observables can be tailored to change the entanglement of any pure state. Phys Rev A 2011;84:012303.

Barr M. *-Autonomous Categories, with an Appendix by Po Hsiang Chu (Lecture Notes in Mathematics 752). Springer: Berlin, Germany, 1979.

Pratt V. Chu spaces. In School on Category Theory and Applications (Coimbra 1999); Volume 21 of Textos Math.
S 'er. B. University of Coimbra: Coimbra, Portugal, 1999, pp. 39--100.

Pratt V. Chu spaces from the representational viewpoint. Ann Pure Appl Logic 1999;96:319--333.

Fields C, Glazebrook JF. A mosaic of Chu spaces and Channel Theory I: Category-theoretic concepts and tools. J Expt Theor Artif Intell 2019;31:177--213.

Fields C, Glazebrook JF. Information flow in context-dependent hierarchical Bayesian inference. J Expt Theor Artif Intell 2021; in press (doi: 10.1080/0952813X.2020.1836034).

Collier J. Information, causation and computation. In G. D. Crnkovic and M. Burgin (eds.) Information and Computation: Essays on Scientific and Philosophical Foundations of Information and Computation (World Scientific Series in Information Studies Vol 2). World Scientific Press. Hackensack, NJ, 2011, pp. 89-105.

Fields C, Glazebrook JF. A mosaic of Chu spaces and Channel Theory II: Applications to object identification and mereological complexity. J Expt Theor Artif Intell 2019;31:237--265.

Fields C, Glazebrook JF. Do Process-1 simulations generate the epistemic feelings that drive Process-2 decision making? Cogn Proc 2020;21:533--553.

Barwise J. Information and impossibilities. Notre Dame J Formal Logic 1997;38(4):488--515.

Cherniak E. Bayesian networks without tears. AI Mag 1991;12(4):50--63.

Allwein, G. A qualititative framework for Shannon Information theories. In NSPW '04: Proceedings of 2004 Workshop on New Security Paradigms (Nova Scotia, Canada, September 20-23, 2004). New York: ACM, 2004, pp. 23--31.

St. Clere Smithe T. Compositional active inference I: Bayesian lenses, statistical games. Preprint arxiv:2109.04461 [math.ST], 2021.

Coecke B. Quantum picturalism. Contemp Phys 2010;51:59--83.

Adams EW. A Primer of Probabilistic Logic. Chicago: University of Chicago Press, 1998.

Dzhafarov EN, Cervantes VH, Kujala JV. Contextuality in canonical systems of random variables. Phil Trans R Soc A 2017;375:20160389.

Dzharfarov EN, Kon M. On universality of classical probability with contextually labeled random variables.
J Math Psych 2018;85:17--24.

MacKay DJC, Peto LCB. A hierarchical Dirichlet language model. Nat Lang Engin 1995;1,289--308.

Wallace CS, Dowe, DL. Minimum message length and Kolmogorov complexity. Computer J 1999;42:270--283.

Smith R, Schwartenbeck P, Parr T, Friston KJ. An active inference approach to modeling structure learning: Concept learning as an example case. Front Comput Neurosci 2020;14:41.

Weinstein A. Groupoids: Unifying internal and external symmetry. Notices Am Math Soc 1996;43:744--752.

Brown R. Topology and Groupoids. www.groupoids.org.uk, Deganwy, UK, 2006.

Deutsch D. The structure of the multiverse. Proc R Soc A 2002;458:2911--2923.

Marcian `o, A.; Chen, D.; Fabrocini, F.; Fields, C.; Greco, E.; Gresnigt, N.; Jinklub, K.; Lulli, M., Terzidis, K.; Zappala, E. Deep neural networks as the semi-classical limit of quantum neural networks. Preprint arxiv:2007.00142v2 [cond-mat.diss-nn].

Oizumi M, Albantakis L, Tononi G. From the phenomenology to the mechanisms of consciousness: Integrated Information Theory 3.0. PLoS Comp Biol 2014;10:e1003588.

Robbins RJ, Krishtalka L, Wooley JC. Advances in biodiversity: Metagenomics and the unveiling of biological dark matter. Stand Genom Sci 2016:11:69.

Ashby WR. Introduction to Cybernetics. Chapman and Hall, London, UK, 1956.

Moore EF. Gedankenexperiments on sequential machines. In Shannon CW, McCarthy J (eds) Autonoma Studies. Princeton University Press, Princeton, NJ, USA, 1956, pp. 129--155.

Scholl BJ. Object persistence in philosophy and psychology. Mind Lang 2007;22:563--591.

Fields C. The very same thing: Extending the object token concept to incorporate causal constraints on
individual identity. Adv Cognit Psychol 2012;8:234--247.

Fields C. Some consequences of the thermodynamic cost of system identification. Entropy 2018;20:797.

Pais A. Einstein and the quantum theory. Rev Mod Phys 1979;51:863--914.

Marr D. Vision. Freeman, San Francisco, CA, 1982.

Palmer S. Vision Science: Photons to Phenomenology. MIT Press, Cambridge, MA, 1999.

Pizlo Z. Perception viewed as an inverse problem. Vis Res 2001;41:3145--3161.

Prakash C, Fields C, Hoffman DD, Prentner R, Singh M. Fact, fiction, and fitness. Entropy 2020;22:514.

Prakash C, Stephens KD, Hoffman DD, Prentner R, Singh M, Fields C. Fitness beats truth in the evolution of perception. Acta Biotheor 2021;69: 319--341.

Bohr N. The quantum postulate and the recent development of atomic theory. Nature 1928;121:580--590.

Di Biagio A, Don `a P, Rovelli C. The arrow of time in operational formulations of quantum theory. Quantum 2021;5;520.

Tegmark M. How unitary cosmology generalizes thermodynamics and solves the inflationary entropy problem. Phys Rev D 2012;85:123517.

Sulis W. Contextuality in neurobehavioural and collective intelligence systems. Quantum Reports 2021;3: 592--614.

Mermin D. Simplified unified form for the major no-hidden variables theorem. Phys Rev Lett 1990; 65: 3373--3376.

McCarthy J, Hayes PJ. Some philosophical problems from the standpoint of artificial intelligence. In Michie D,
Meltzer, B. (eds.) Machine intelligence, Vol. 4). Edinburgh University Press, Edinburgh, 1969, pp. 463--502.

Fields C. How humans solve the frame problem. J Expt Theor Artif Intell 2013;25:441--456.

Gottlieb J, Lopes M, Oudeyer P-Y. Motivated cognition: Neural and computational mechanisms of curiosity, attention, and intrinsic motivation. In: Kim S-Y, Reeve J, Bong M. (Eds) Recent Developments in Neuroscience Research on Human Motivation (Advances in Motivation and Achievement, Vol. 19), Emerald Group Publishing Limited, Bingley, UK, 2016, pp. 149--172.

Wooters WK, Zurek WH. A single quantum cannot be cloned. Nature 1982;299:802--803.

Pratt V. Types as Processes, via Chu spaces. Elect Notes Theor Comp Sci 1997;7:227--247.

Pratt V. Broadening the denotational semantics of linear logic. Elect Notes Theor Comp Sci 1996;3: 155--166.

Culbertson J, Sturtz K. Bayesian machine learning via category theory. Preprint arXiv:1312.1445v1[math.CT], 2013.

Culbertson J, Sturtz K. A categorical foundation for Bayesian probability. Appl Categor Struct 2014;22(4): 647--662.

Giry M. A categorical approach to probability theory. In: Banaschewski B. (ed) Categorical Aspects of Topology and Analysis. (Lecture Notes in Mathematics, vol 915). Springer, Berlin, 1982, pp. 68--85.

Lawvere WF. The category of probabilistic mappings. Unpublished seminar notes, (1962) available at https://ncatlab.org/nlab/files/lawvereprobability196.pdf (Accessed 10 Dec 2021).

Abramsky S. Big toy models: Representing physical systems as Chu spaces. Synthese 2012;186:697--718.

Conant RC, Ashby WR. Every good regulator of a system must be a model of that system. Int J Syst Sci 1970;1(2):89--97.

Fields C. Building the observer into the system: Toward a realistic description of human interaction with the world. Systems 2016;4:32.

Ji Z, Natarajan A, Vidick T, Wright J, Yuen H. MIP* = RE. Comms ACM 2021;64(11):131--138.

Moser MB., Rowland DC, Moser EI. Place cells, grid cells, and memory. Cold Spring Harbor Perspect Biol 2015;7:a021808.

Stachenfeld KL, Botvinick MM, Gershman SJ. The hippocampus as a predictive map. Nat Neurosci 2017;20:1643--1653.

Whittington JC, Muller TH, Mark S, Chen G, Barry C, Burgess N, Behrens TE. The Tolman-Eichenbaum Machine: Unifying space and relational memory through generalisation in the hippocampal formation. Preprint bioRxiv:770495, 2019.

Lloyd K, Leslie DS. Context-dependent decision-making: A simple Bayesian model. J R Soc Interface 2013;10:20130069.

Safron A. An Integrated World Modeling Theory (IWMT) of consciousness: Combining integrated information and global neuronal workspace theories with the Free Energy Principle and active inference framework; Toward solving the Hard Problem and characterizing agentic causation. Front Artif Intell 2020;3:30.

Davis MH, Johnsrude IS. Hierarchical processing in spoken language comprehension. J Neurosci 2003;23:3423--3431.

George D, Hawkins J. Towards a mathematical theory of cortical micro-circuits. PLoS Comput Biol 2009;5:e1000532.

Friston KJ, Lin M, Frith CD, Pezzulo G, Hobson JA, Ondobaka S. Active inference, curiosity and insight. Neural Comput 2017;29:2633--2683.

Friston KJ., Rosch, R, Parr T, Price C, Bowman H. Deep temporal models and active inference. Neurosci Biobehav Rev 2017;77:388--402.

MacKay DJ. Free-energy minimisation algorithm for decoding and cryptoanalysis. Electron Lett 1995;31:445--447.

Teh YW, Jordan MI, Beal MJ, Blei DM. Hierarchical Dirichlet processes. J Am Statist Assoc2006;101:1566--1581.

Friston KJ, Parr T, Yufik Y, Sajid N, Price CJ, Holmes E. Generative models, linguistic communication and active inference. Neurosci Biobehav Rev 2020;118:42--64.

Parr T, Friston KJ. The active construction of the visual world. Neuropsychologia 2017;104:92--101.

Mead C. Neuromorphic electronic systems. Proc IEEE 1990;78:1629--1636.

Tang J, Yuan F, Shen X, Wang Z, Rao M, He Y, Sun Y, Li X, Zhang W, Li Y, Gao B, Qian H, Bi G, Song S, Yang J, Wu H. Bridging biological and artificial neural networks with emerging neuromorphic devices: Fundamentals, progress, and challenges. Adv Mater 2019;31:1902761.

Jaynes ET. Information Theory and Statistical Mechanics. Phys Rev (Series II) 1957;106:620--630.

Friston KJ, Wiese W, Hobson JA. Sentience and the origins of consciousness: From Cartesian duality to Markovian monism. Entropy 2020;22:516.

Fields C. A whole box of Pandoras: Systems, boundaries and free will in quantum theory. J Expt Theor Artif Intell 2013;25:291--302.

Maturana H, Varela FJ. Autopoiesis and Cognition: The Realization of the Living. Boston Stud Phil Sci 42. D. Reidel, Dordrecht, 1980.

Varela F, Thompson E, Rosch, E. The Embodied Mind: Cognitive Science and Human Experience. MIT Press, Cambridsge, MA, 1991.

Anderson ML. Embodied cognition: A field guide. Artif Intell 2003;149:91--130.

Froese T, Ziemke T. Enactive artificial intelligence: Investigating the systemic organization of life and mind.
Artif Intell 2009;173:466--500.

Schr "odinger E. What Is Life?. Cambridge University Press, Cambridge, UK, 1944.

Wigner EP. Remarks on the mind-body question. In: Good IJ (ed.), The Scientist Speculates. London: Heinemann, 1961, pp. 284--302.

Penrose R. The Emperor’s New Mind. Oxford University Press, Oxford, 1989.

Hameroff S, Penrose R. Orchestrated reduction of quantum coherence in brain microtubules: A model for consciousness. Math. Comput. Simul. 1996;40:453--480.

Tegmark M. Importance of quantum decoherence in brain processes. Phys. Rev. E 2000;61:4194--4206.

Davies PCW. Does quantum mechanics play a non-trivial role in life? BioSystems 2004;78:69--79.

Hameroff S, Tuszynski, J. Quantum states in proteins and protein assemblies: The essence of life? In: Abbott D, Bezrukov SM, Der A, S 'anchez A. (eds) Fluctuations and Noise in Biological, Biophysical, and Biomedical Systems II SPIE, Bellingham, WA, 2004, pp. 27--41.

Arndt M, Juffmann T, Vedral V, Quantum physics meets biology. HFSP J 2009;3:386--400.

Lambert N, Chen Y-N, Cheng Y-C, Li C-M, Chen G-Y, Nori F. Quantum biology. Nat. Phys. 2012;9:10--18.

Melkikh AV, Khrennikov A. Nontrivial quantum and quantum-like effects in biosystems: Unsolved questions and paradoxes. Prog. Biophys. Mol. Biol. 2015;119:137--161.

Brookes JC. Quantum effects in biology: Golden rule in enzymes, olfaction, photosynthesis and magnetodetection. Proc. R. Soc. A 2017;473:20160822.

McFadden J, Al-Khalili J. The origins of quantum biology. Proc. R. Soc. A 2018;474:20180674.

Marais A, Adams B, Ringsmuth AK, Ferretti M, Gruber MJ, Hendrikx R, et al. The future of quantum biology. J. R. Soc. Interface 2018;15:20180640.

Cao J, Cogdell RJ, Coker DF, Duan H-G, Kleinekath "ofer U, Jansen TLC, et al. Quantum biology revisited. Sci. Adv. 2020;6:eaaz4888.

Kim Y, Bertagna F, D'Souza EM, Heyes DJ, Johannissen LO, Nery ET. Quantum biology: An update and perspective. Quant Rep 2021;3:1--48.

Polanyi M. Life's irreducible structure. Science 1968;160:1308--1312.

Rosen R. On information and complexity. In Casti JL, Karlqvist A. (eds) Complexity, Language, and Life: Mathematical Approaches. Springer, Berlin, 1986; pp. 174--196.

Ellis GFR. Physics, complexity, and causality. Nature 2005;435:743.

Fields C, Levin M. Metabolic limits on classical information processing by biological cells. BioSystems 2021;209:104513.

Cervantes VH, Dzhafarov EN. Snow Queen is evil and beautiful: Experimental evidence for probabilistic
contextuality in human choices. Decision 2018;5(3):193--204.

Basieva I, Cervantes VH, Dzhafarov EN, Khrennikov A. True contextuality beats directs influences in human decision making. J Expt Psychol General 2019;148:1925--1937.

Khrennikov A. Quantum-like modeling of cognition. Front Phys 2015;3:77.

Basieva I, Khrennikov A, Ohya M, Yamato O. Quantum-like interference effect in gene expression: glucose-lactose destructive interference. Syst Synth Biol 2011;5:59--68.

Friston K, Frith C. A Duet for one. Conscious Cogn 2015;36:390--405.

Frith C, Wentzer T. Neural Hermeneutics. In Kaldis B. (ed) Encyclopedia of Philosophy and the Social Sciences. SAGE Publications, Thousand Oaks, CA, 2013, pp. 657--659.

Friston KJ, Frith CD. Active inference, communication and hermeneutics. Cortex 2015;68:129--143.

Isomura T, Parr T, Friston K. Bayesian filtering with multiple internal models: Toward a theory of social intelligence. Neural Comput 2019;31:2390--2431.

Campbell JO. Universal Darwinism as a process of Bayesian inference. Front Syst Neurosci 2016;10:49.

Fields C, Levin M. Integrating evolutionary and developmental thinking into a scale-free biology. BioEssays 2020;42:1900228.

Fields C, Levin M. Does evolution have a target morphology? Organisms 2020;4:57--76.

Zurek WH. Quantum Darwinism. Nature Physics 2009;5:181--188.

Campbell JO. Quantum Darwinism as a Darwinian process. Preprint arxiv:1001.0745 [physics.gen-ph], 2010.

Fields C. Quantum Darwinism requires an extra-theoretical assumption of encoding redundancy. Int J Theor Phys 2010;49:2523--2527.

Abramsky S, Brandenburger, A. The sheaf-theoretic structure of non-locality and contextuality. New J Phys 2011;13:113036.

Abramsky S, Hardy L. Logical Bell inequalities. Phys Rev A 2012; 85(6):062114.

Popescu S. Non-locality beyond quantum mechanics. Nat Phys 2014;10:264--270.

Adlam E. Contextuality, fine-tuning and teleological explanation. Preprint arxiv:2110.15898v1[quant-ph], 2021.

## Bibliography

- {{cite key="friston:05" text="friston:05"}}  ().
- {{cite key="friston:06" text="friston:06"}}  ().
- {{cite key="friston:07" text="friston:07"}}  ().
- {{cite key="friston:10" text="friston:10"}}  ().
- {{cite key="friston:13" text="friston:13"}}  ().
- {{cite key="friston:17" text="friston:17"}}  ().
- {{cite key="ramstead:18" text="ramstead:18"}}  ().
- {{cite key="ramstead:19" text="ramstead:19"}}  ().
- {{cite key="kuchling:20" text="kuchling:20"}}  ().
- {{cite key="friston:19" text="friston:19"}}  ().
- {{cite key="clark:17" text="clark:17"}}  ().
- {{cite key="scholl:00" text="scholl:00"}}  ().
- {{cite key="fgl:21" text="fgl:21"}}  ().
- {{cite key="levin:20" text="levin:20"}}  ().
- {{cite key="vonN:55" text="vonN:55"}}  ().
- {{cite key="omnes:92" text="omnes:92"}}  ().
- {{cite key="zurek:98" text="zurek:98"}}  ().
- {{cite key="zurek:03" text="zurek:03"}}  ().
- {{cite key="schloss:03" text="schloss:03"}}  ().
- {{cite key="schloss:07" text="schloss:07"}}  ().
- {{cite key="bassi:13" text="bassi:13"}}  ().
- {{cite key="landsman:07" text="landsman:07"}}  ().
- {{cite key="cabello:15" text="cabello:15"}}  ().
- {{cite key="wheeler:83" text="wheeler:83"}}  ().
- {{cite key="feynman:82" text="feynman:82"}}  ().
- {{cite key="deutsch:85" text="deutsch:85"}}  ().
- {{cite key="nielsen:00" text="nielsen:00"}}  ().
- {{cite key="hardy:01" text="hardy:01"}}  ().
- {{cite key="fuchs:03" text="fuchs:03"}}  ().
- {{cite key="brassard:05" text="brassard:05"}}  ().
- {{cite key="chiribella:11" text="chiribella:11"}}  ().
- {{cite key="masanes:11" text="masanes:11"}}  ().
- {{cite key="fuchs:13" text="fuchs:13"}}  ().
- {{cite key="grinbaum:17" text="grinbaum:17"}}  ().
- {{cite key="mermin:18" text="mermin:18"}}  ().
- {{cite key="muller:20" text="muller:20"}}  ().
- {{cite key="fg:20" text="fg:20"}}  ().
- {{cite key="fgm:21" text="fgm:21"}}  ().
- {{cite key="aharonov:84" text="aharonov:84"}}  ().
- {{cite key="bartlett:07" text="bartlett:07"}}  ().
- {{cite key="adamek:04" text="adamek:04"}}  ().
- {{cite key="awodey:10" text="awodey:10"}}  ().
- {{cite key="barwise:97" text="barwise:97"}}  ().
- {{cite key="kochen:67" text="kochen:67"}}  ().
- {{cite key="mermin:93" text="mermin:93"}}  ().
- {{cite key="gmh:89" text="gmh:89"}}  ().
- {{cite key="bell:64" text="bell:64"}}  ().
- {{cite key="emary:13" text="emary:13"}}  ().
- {{cite key="landauer:61" text="landauer:61"}}  ().
- {{cite key="landauer:99" text="landauer:99"}}  ().
- {{cite key="bennett:82" text="bennett:82"}}  ().
- {{cite key="lloyd:00" text="lloyd:00"}}  ().
- {{cite key="zwier:10" text="zwier:10"}}  ().
- {{cite key="wang:94" text="wang:94"}}  ().
- {{cite key="fuchs:10" text="fuchs:10"}}  ().
- {{cite key="moretti:17" text="moretti:17"}}  ().
- {{cite key="renou:21" text="renou:21"}}  ().
- {{cite key="baez:20" text="baez:20"}}  ().
- {{cite key="kauffman:11" text="kauffman:11"}}  ().
- {{cite key="aspect:82" text="aspect:82"}}  ().
- {{cite key="fm:19" text="fm:19"}}  ().
- {{cite key="fm:20" text="fm:20"}}  ().
- {{cite key="wheeler:89" text="wheeler:89"}}  ().
- {{cite key="hooft:83" text="hooft:83"}}  ().
- {{cite key="susskind:95" text="susskind:95"}}  ().
- {{cite key="bousso:02" text="bousso:02"}}  ().
- {{cite key="almheiri:21" text="almheiri:21"}}  ().
- {{cite key="addazi:21" text="addazi:21"}}  ().
- {{cite key="fm:20b" text="fm:20b"}}  ().
- {{cite key="bohr:58" text="bohr:58"}}  ().
- {{cite key="gisin:12" text="gisin:12"}}  ().
- {{cite key="conway:09" text="conway:09"}}  ().
- {{cite key="horsman:14" text="horsman:14"}}  ().
- {{cite key="rice:53" text="rice:53"}}  ().
- {{cite key="fl:20" text="fl:20"}}  ().
- {{cite key="quine:60" text="quine:60"}}  ().
- {{cite key="zanardi:01" text="zanardi:01"}}  ().
- {{cite key="zanardi:04" text="zanardi:04"}}  ().
- {{cite key="dugic:06" text="dugic:06"}}  ().
- {{cite key="dugic:08" text="dugic:08"}}  ().
- {{cite key="torre:10" text="torre:10"}}  ().
- {{cite key="harshman:11" text="harshman:11"}}  ().
- {{cite key="barr:79" text="barr:79"}}  ().
- {{cite key="pratt:99a" text="pratt:99a"}}  ().
- {{cite key="pratt:99b" text="pratt:99b"}}  ().
- {{cite key="fg:19a" text="fg:19a"}}  ().
- {{cite key="fg:21" text="fg:21"}}  ().
- {{cite key="collier:11" text="collier:11"}}  ().
- {{cite key="fg:19b" text="fg:19b"}}  ().
- {{cite key="fg:20b" text="fg:20b"}}  ().
- {{cite key="barwise:97a" text="barwise:97a"}}  ().
- {{cite key="allwein:04" text="allwein:04"}}  ().
- {{cite key="adams:98" text="adams:98"}}  ().
- {{cite key="cherniak:91" text="cherniak:91"}}  ().
- {{cite key="smithe:21" text="smithe:21"}}  ().
- {{cite key="coecke:10" text="coecke:10"}}  ().
- {{cite key="dzha:17b" text="dzha:17b"}}  ().
- {{cite key="dzh:18" text="dzh:18"}}  ().
- {{cite key="MacKay:95" text="MacKay:95"}}  ().
- {{cite key="Wallace:99" text="Wallace:99"}}  ().
- {{cite key="Smith:19" text="Smith:19"}}  ().
- {{cite key="weinstein:96" text="weinstein:96"}}  ().
- {{cite key="brown:06" text="brown:06"}}  ().
- {{cite key="deutsch:02" text="deutsch:02"}}  ().
- {{cite key="marciano:21" text="marciano:21"}}  ().
- {{cite key="tononi:14" text="tononi:14"}}  ().
- {{cite key="robbins:16" text="robbins:16"}}  ().
- {{cite key="ashby:56" text="ashby:56"}}  ().
- {{cite key="moore:56" text="moore:56"}}  ().
- {{cite key="scholl:07" text="scholl:07"}}  ().
- {{cite key="fields:12" text="fields:12"}}  ().
- {{cite key="fields:18" text="fields:18"}}  ().
- {{cite key="pais:79" text="pais:79"}}  ().
- {{cite key="marr:82" text="marr:82"}}  ().
- {{cite key="palmer:99" text="palmer:99"}}  ().
- {{cite key="pizlo:01" text="pizlo:01"}}  ().
- {{cite key="prakash:20" text="prakash:20"}}  ().
- {{cite key="singh:21" text="singh:21"}}  ().
- {{cite key="bohr:28" text="bohr:28"}}  ().
- {{cite key="rovelli:21" text="rovelli:21"}}  ().
- {{cite key="tegmark:12" text="tegmark:12"}}  ().
- {{cite key="mermin:90" text="mermin:90"}}  ().
- {{cite key="mccarthy:69" text="mccarthy:69"}}  ().
- {{cite key="fields:13" text="fields:13"}}  ().
- {{cite key="oudeyer:16" text="oudeyer:16"}}  ().
- {{cite key="wooters:82" text="wooters:82"}}  ().
- {{cite key="culbertson:13" text="culbertson:13"}}  ().
- {{cite key="culbertson:14" text="culbertson:14"}}  ().
- {{cite key="giry:82" text="giry:82"}}  ().
- {{cite key="lawvere:62" text="lawvere:62"}}  ().
- {{cite key="abramsky:12" text="abramsky:12"}}  ().
- {{cite key="conant:70" text="conant:70"}}  ().
- {{cite key="fields:16" text="fields:16"}}  ().
- {{cite key="ji:21" text="ji:21"}}  ().
- {{cite key="moser:15" text="moser:15"}}  ().
- {{cite key="stachenfeld:17" text="stachenfeld:17"}}  ().
- {{cite key="whittington:19" text="whittington:19"}}  ().
- {{cite key="lloyd:13" text="lloyd:13"}}  ().
- {{cite key="safron:20" text="safron:20"}}  ().
- {{cite key="davis:03" text="davis:03"}}  ().
- {{cite key="george:09" text="george:09"}}  ().
- {{cite key="friston:17a" text="friston:17a"}}  ().
- {{cite key="friston:17b" text="friston:17b"}}  ().
- {{cite key="mackay:95b" text="mackay:95b"}}  ().
- {{cite key="teh:06" text="teh:06"}}  ().
- {{cite key="friston:20" text="friston:20"}}  ().
- {{cite key="parr:17" text="parr:17"}}  ().
- {{cite key="mead:90" text="mead:90"}}  ().
- {{cite key="tang:19" text="tang:19"}}  ().
- {{cite key="jaynes:57" text="jaynes:57"}}  ().
- {{cite key="friston:20a" text="friston:20a"}}  ().
- {{cite key="fields:13a" text="fields:13a"}}  ().
- {{cite key="maturana:80" text="maturana:80"}}  ().
- {{cite key="varela:91" text="varela:91"}}  ().
- {{cite key="anderson:03" text="anderson:03"}}  ().
- {{cite key="froese:09" text="froese:09"}}  ().
- {{cite key="schrodinger:44" text="schrodinger:44"}}  ().
- {{cite key="wigner:61" text="wigner:61"}}  ().
- {{cite key="penrose:89" text="penrose:89"}}  ().
- {{cite key="hameroff:96" text="hameroff:96"}}  ().
- {{cite key="tegmark:00" text="tegmark:00"}}  ().
- {{cite key="davies:04" text="davies:04"}}  ().
- {{cite key="hameroff:04" text="hameroff:04"}}  ().
- {{cite key="arndt:09" text="arndt:09"}}  ().
- {{cite key="lambert:12" text="lambert:12"}}  ().
- {{cite key="melkikh:15" text="melkikh:15"}}  ().
- {{cite key="brookes:17" text="brookes:17"}}  ().
- {{cite key="mcfadden:18" text="mcfadden:18"}}  ().
- {{cite key="marais:18" text="marais:18"}}  ().
- {{cite key="cao:20" text="cao:20"}}  ().
- {{cite key="kim:21" text="kim:21"}}  ().
- {{cite key="polanyi:68" text="polanyi:68"}}  ().
- {{cite key="rosen:86" text="rosen:86"}}  ().
- {{cite key="ellis:05" text="ellis:05"}}  ().
- {{cite key="fl:21" text="fl:21"}}  ().
- {{cite key="cervantes:18" text="cervantes:18"}}  ().
- {{cite key="basieva:19" text="basieva:19"}}  ().
- {{cite key="khrennikov:15" text="khrennikov:15"}}  ().
- {{cite key="basieva:11" text="basieva:11"}}  ().
- {{cite key="frith:15" text="frith:15"}}  ().
- {{cite key="frith:13" text="frith:13"}}  ().
- {{cite key="frith:15a" text="frith:15a"}}  ().
- {{cite key="isomura:19" text="isomura:19"}}  ().
- {{cite key="campbell:16" text="campbell:16"}}  ().
- {{cite key="fl:20a" text="fl:20a"}}  ().
- {{cite key="fl:20b" text="fl:20b"}}  ().
- {{cite key="zurek:09" text="zurek:09"}}  ().
- {{cite key="campbell:10" text="campbell:10"}}  ().
- {{cite key="fields:10" text="fields:10"}}  ().
- {{cite key="abramsky:11" text="abramsky:11"}}  ().
- {{cite key="abramsky:12a" text="abramsky:12a"}}  ().
- {{cite key="popescu:14" text="popescu:14"}}  ().
- {{cite key="adlam:21" text="adlam:21"}}  ().
