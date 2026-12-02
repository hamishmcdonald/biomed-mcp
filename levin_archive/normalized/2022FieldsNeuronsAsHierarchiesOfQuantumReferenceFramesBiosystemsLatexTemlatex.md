---
title: "Neurons as hierarchies of quantum reference frames"
year: "2022"
doi: ""
source_format: "latex"
source_path: "levin_archive\papers\2022FieldsNeuronsAsHierarchiesOfQuantumReferenceFramesBiosystemLatex"
quality: "ok"
quality_reasons: ""
license: ""
license_url: ""
license_source: "none"
redistribution: "unknown"
oa_status: ""
---

# Neurons as hierarchies of quantum reference frames

## Abstract

Conceptual and mathematical models of neurons have lagged behind empirical understanding for decades. Here we extend previous work in modeling biological systems with fully scale-independent quantum information-theoretic tools to develop a uniform, scalable representation of synapses, dendritic and axonal processes, neurons, and local networks of neurons. In this representation, hierarchies of quantum reference frames act as hierarchical active-inference systems. The resulting model enables specific predictions of correlations between synaptic activity, dendritic remodeling, and trophic reward. We summarize how the model may be generalized to nonneural cells and tissues in developmental and regenerative contexts. 

**Keywords:** Activity-dependent remodeling; Bayesian inference; Bioelectricity; Computation; Learning; Memory ## Introduction

Neurons are canonical biological information processors. Theoretical and, particularly, conceptual models of neural information processing, however, lag increasingly far behind our developing empirical understanding of neurons as electrically-excitable cells. Experimental work over the past two decades has, for example, firmly established that dendrites undergo activity-dependent remodeling {{cite key="butz:09" text="butz:09"}} {{cite key="carulli:11" text="carulli:11"}} {{cite key="hogan:20" text="hogan:20"}}, particularly alterations of spine location, density, and function {{cite key="runge:20" text="runge:20"}}, even in adult humans. This ontogenic process is functionally analogous to the evolution of structural and positional diversity of dendrites as they have adapted to a spectrum of functional roles {{cite key="wittenberg:16" text="wittenberg:16"}}, e.g. the implementation of deep learning via synaptic plasticity {{cite key="guerguiev:17" text="guerguiev:17"}} {{cite key="sardi:18" text="sardi:18"}}. Neurons are not, therefore, static structures, but rather can be regarded as undergoing continuous development throughout the life cycle. This dynamic process has significant consequences for both neuron-level and organism-level function. For example, in organisms (such as caterpillars transitioning into butterflies or moths) that exhibit drastic remodeling and reconstruction of their brains, some of their learned memories remain and survive the process {{cite key="blackiston:15" text="blackiston:15"}}. In other contexts, memories can be imprinted on newly regenerating brains from other tissues {{cite key="shomrat:13" text="shomrat:13"}} {{cite key="mcconnell:67" text="mcconnell:67"}}, underscoring the plasticity of large-scale neural structure and of the information stored within it. These effects of remodeling are not just an issue for so-called lower animals, as applications in regenerative medicine are likely to soon produce human patients in whom some portion of the brain has been replaced by the progeny of na "ive stem cells to treat degenerative disease or brain damage.

It has also been shown that subnetworks of dendrites can compute local logical operations including exclusive-or (XOR) {{cite key="gidon:20" text="gidon:20"}}. Nonetheless, the idea that dendritic trees effectively compute weighted sums, dating back to {{cite key="mp:43" text="mp:43"}}, continues not only to dominate artificial neural network (ANN) development, but also to guide biological thinking. Explicit cable-theory modeling can reproduce time-dependent signal propagation and processing in simplified representations of dendritic trees {{cite key="segev:00" text="segev:00"}}, but rapidly becomes intractable with increasing geometric complexity. Increasingly sophisticated hardware models of neurons allow exploration of phase coding, frequency modulation, and other forms of hybrid analog-digital computing {{cite key="schuman:17" text="schuman:17"}} {{cite key="tang:19" text="tang:19"}}, but are not readily mapped to biological neural networks and are not standard components of a theoretical neuroscientist's toolkit.

Conceptualizing neurons as biological wires -- even functionally sophisticated wires -- provides, moreover, no insight into the fundamental question of cognitive neuroscience: the question of how information present in the external world is encoded, via some combination of evolution, development, remodeling, and learning, into the functional architecture of a nervous system. Brains are not constructed, as ANNs are, in the absense of functional activity, nor do they ``begin learning'' from a default initial state of uniform connectivity. Brains are not ``wired up'' into some starting configuration, after which they are turned on and exposed to the world. Brains instead develop from neural primordia that are already functionally complex multicellular microenvironments. The function of the nervous system, from its earliest phylogenetic and ontogenetic role in directing morphogenesis {{cite key="fbl:20" text="fbl:20"}} to adult cognition, depends on the ability of individual neurons to negotiate this microenvironment, both structurally and functionally. The local microenvironment, with its diverse cell types, biochemical and (micro)anatomical complexity, and network of biomolecular and bioelectric signaling, is the ``world'' with which each individual neuron interacts, and is each neuron's sole source of nongenomic information. There are many interesting scenarios supporting this viewpoint; some are of the `socialization' and decision making type. For instance, assortative neural networks demonstrate collective resilience, whereby nodes of a certain degree have an affinity to team up with those of the same topological type, and thus often contribute to formation of a small world network structure {{cite key="barrat:08" text="barrat:08"}} {{cite key="sporns:10" text="sporns:10"}}. Neural network modeling of independent tasks in the prefrontal cortex in {{cite key="latham:05" text="latham:05"}}, for example, reveals how seemingly separate neuronal groups engaged in their respective tasks may sometimes be drawn into a coalition, casting votes for a stimulus, and then enacting a committee-like decision.

In line with the Free Energy Principle (FEP) and the idea of Bayesian active inference {{cite key="friston:10a" text="friston:10a"}} {{cite key="friston:13a" text="friston:13a"}} {{cite key="friston:07a" text="friston:07a"}} {{cite key="ramstead:20" text="ramstead:20"}} {{cite key="friston:19" text="friston:19"}}, individual neurons can be considered cognitive agents that minimize aggregate uncertainty about their future states (variational free energy or VFE) by actively exploring and developing predictive models of their local microenvironments. It is the joint activity of hundreds (in C. elegans {{cite key="varshney:11" text="varshney:11"}}) to tens of billions (in primates {{cite key="herculano:11" text="herculano:11"}}) of neurons within this jointly-constructed environment that encodes information sourced from the external world. Hence an adequate conceptual model of neurons as biological systems must explain how each neuron's construction of a predictive model of its local microenvironment results in the joint encoding of a predictive model of the external environment at the scale of the entire brain. The utility of FEP based models of cell sorting in morphogenesis {{cite key="friston:15" text="friston:15"}} {{cite key="kuchling:20" text="kuchling:20"}}, cortical minicolumn and local-circuit organization {{cite key="kiebel:11" text="kiebel:11"}} {{cite key="bastos:12" text="bastos:12"}} {{cite key="shipp:13" text="shipp:13"}} {{cite key="kanai:15" text="kanai:15"}} {{cite key="adams:15" text="adams:15"}}, and network and whole-brain function {{cite key="friston:13a" text="friston:13a"}} {{cite key="clark:13" text="clark:13"}} {{cite key="hohwy:13" text="hohwy:13"}} {{cite key="seth:13" text="seth:13"}} {{cite key="friston:15a" text="friston:15a"}} suggests that a scale-free conceptual framework is the right way to approach this question of functional coherence between microenvironment models constructed by individual neurons and external environment models constructed by brains. The FEP is, however, fundamentally a statement about error minimization; it is an implementation-independent principle of thermodynamics {{cite key="friston:19" text="friston:19"}}. It does not tell us anything specific about neuronal functional architecture, or about how neurons interact with either each other or the non-neuronal components of their microenvironments. 

Here we suggest that the idea of a quantum reference frame (QRF) developed within quantum information theory {{cite key="aharonov:84" text="aharonov:84"}} {{cite key="bartlett:07" text="bartlett:07"}} is usefully applied to characterize neurons both architecturally and functionally. While quantum information theory employs the formalism of standard quantum theory, it makes no scale-dependent assumptions and is applicable from sub-microscopic to cosmological scales. The formalism of QRFs, in particular, is applicable at any scale. A QRF is a physical system that assigns units of measurement, and hence an operational semantics, to each observational outcome, enabling outcomes obtained at different times or places, or with different QRFs, to be compared. Macroscopic systems such as meter sticks, clocks, gyroscopes, and the Earth with its gravitational and magnetic fields are canonical examples of QRFs. While reference frames are typically thought of as fully-specifiable abstractions in classical physics, this is not the case in quantum theory: QRFs are physical systems that encode unmeasurable but functionally relevant quantum phase information. Every QRF is, therefore, in an important sense unique. A QRF cannot, in particular, be fully specified either structurally or functionally by any finite bit string; it is ``nonfungible'' in the terminology of {{cite key="bartlett:07" text="bartlett:07"}}. Alice can, in this case, share a QRF with a distant observer Bob only by physically transferring the QRF to Bob; sending any finite description is provably insufficient. Alice can, moreover, transfer her QRF to Bob successfully only if Bob already possesses a functionally equivalent QRF {{cite key="fm:19" text="fm:19"}}; Alice cannot, for example, successfully communicate the meaning of ``1 meter'' to Bob unless Bob already has a QRF that effectively functions as a meter stick. From an information processing point of view, a QRF is a quantum computer: it outputs an outcome value that is reproducible within some fixed resolution, and that is assigned standardized units that confer an operational semantics, when given a ``raw'' measurement, or simply a physical interaction, as input.

We propose, in particular, that neurons are usefully regarded as hierarchies of QRFs. Neurons in this representation are hierarchical measurement devices that sample their surrounding cellular microenvironments at multiple scales and encode scale-specific expectations about how those microenvironments will behave. The output of a particular neuron encodes, for each cell that receives it, a specific, nonfungible representation of the transmitting neuron's local measurements. These representations are encoded in the ``units of measurement'' defined by the sending neuron's particular combination of QRFs. They impose operational semantic constraints on all downstream processing. These constraints are inherited by, and give a particular operational meaning to, the activity patterns of the neural system as a whole.

We develop this proposal using a general formalism, that of Barwise-Seligman classifiers {{cite key="barwise:97" text="barwise:97"}} organized into networks with well-defined limits and colimits (cone-cocone diagrams or CCCDs) developed in {{cite key="fg:19a" text="fg:19a"}} and applied to human cognitive architecture in {{cite key="fg:19b" text="fg:19b"}} {{cite key="fg:20" text="fg:20"}} {{cite key="fg:21" text="fg:21"}}. Barwise-Seligman classifiers are naturally interpreted as representing either logical or probabilistic constraints; hence CCCDs represent maximal collections of mutually-consistent constraints, and indeed generalize hierarchical Bayesian inference {{cite key="fg:21" text="fg:21"}}. To model neurons as hierarchies of QRFs is to represent them as 1) quantum computers that 2) implement hierarchical Bayesian inferences determined by 3) their specific three-dimensional (3d) geometries and 4) the differential signal-transduction velocities that their geometries impose. This formalism extends naturally to networks of neurons, at any scale from a local circuit -- e.g. a minicolumn -- up to an entire brain.

We begin in by briefly reviewing the implementation of QRFs by generic quantum systems {{cite key="fm:20" text="fm:20"}} {{cite key="fg:20a" text="fg:20a"}} {{cite key="fgm:21" text="fgm:21"}} and their representations by CCCDs. We then turn to biological systems, reviewing the representation of simple homeostatic setpoints as QRFs {{cite key="fl:20" text="fl:20"}} {{cite key="fgl:21" text="fgl:21"}} and extending this treatment to perisynaptic processes in neurons in . This allows us in to represent the hierarchical structures of dendrites as hierarchical QRFs that detect the states -- activity patterns -- of particular ``objects'' -- spatially-organized aggregates of presynaptic axon terminals -- in their microenvironments. We then extend this representation to neurons in , showing how the integration of signals from multiple dendritic branches implements an effectively tomographic computation. This view of neurons as state identifiers scales upwards to functional networks, the global activity of which provide coarse-grained representations of particular components of the external environment. We then briefly review in results from a variety of systems showing that with suitable spatial and temporal scaling, this model applies to electrically-excitable cells generally. We consider simulation modeling and experimental approaches suggested by this framework in .

## QRFs and their representation by CCCDs

 

### QRFs as generic representations of measurement

Information processing in biological systems has traditionally been represented as classical; despite theoretical arguments from a variety of perspectives {{cite key="schro:44" text="schro:44"}} {{cite key="HP:96" text="HP:96"}} {{cite key="bord:13" text="bord:13"}} {{cite key="tononi:15" text="tononi:15"}} {{cite key="georgiev:20" text="georgiev:20"}} and experimental evidence for the functional relevance of quantum coherence in photoreception and magnetoreception {{cite key="arndt:09" text="arndt:09"}} {{cite key="lambert:12" text="lambert:12"}} {{cite key="melkikh:15" text="melkikh:15"}}, quantum biology remains in its infancy {{cite key="marais:18" text="marais:18"}} {{cite key="cao:20" text="cao:20"}} {{cite key="brookes:17" text="brookes:17"}} {{cite key="mcfadden:18" text="mcfadden:18"}}. Motivated in part by recent analyses showing that cellular bioenergetic resources fall orders of magnitude short of those needed for fully-classical computation at macromolecular scales {{cite key="fl:21" text="fl:21"}}, here we adopt a quantum-theoretic perspective from the start. This perspective allows full use of the quantum information toolkit, including the concept of a QRF; it offers the advantages of full generality and applicability at any scale {{cite key="fgl:21" text="fgl:21"}}.

Consider an isolated, finite, bipartite system $AB$ for which the interaction $H_AB$ is weak enough and the time interval of interest short enough that considering $AB$ to be separable, i.e. having a joint state $|AB $ that factors as $|AB = |A |B $, is a good approximation. In this case, it is always possible to choose a basis in which the interaction can be written:

 
H_AB = ^k k_B T^k _i^N ^k_i M^k_i,

where $k = A$ or $B$, the $M^k_i$ are $N$ Hermitian operators with eigenvalues in $ -1,1 $, the are such that , and ln 2 is an inverse measure of $k$'s thermodynamic efficiency that depends on the internal dynamics $H_k$ {{cite key="fm:19" text="fm:19"}} {{cite key="fm:20" text="fm:20"}} {{cite key="fl:20" text="fl:20"}}. In the form given by Eq. , the interaction can, without loss of generality, be regarded as defined at a holographic screen $$ separating $A$ from $B$; the operators $M^k_i$ can in this case be regarded as ``preparation'' and ``measurement'' operators that alternately write and read bit values encoded on $$ {{cite key="fm:20" text="fm:20"}} {{cite key="addazi:21" text="addazi:21"}}. The screen $$ can be realized as an ancillary qubit array as in Fig. . The thermodynamic factor in Eq. assures compliance with Landauer's Principle {{cite key="landauer:61" text="landauer:61"}} {{cite key="landauer:99" text="landauer:99"}} {{cite key="bennett:82" text="bennett:82"}}, i.e. assures that the per-bit free-energy cost of classical bit erasure is paid on each cycle (see {{cite key="fg:20" text="fg:20"}} {{cite key="fgl:21" text="fgl:21"}} for discussion).

Now consider $A$ to be an ``observer'' that decomposes $B$ into a ``system of interest'' $S$ and its surrounding ``environment'' $E$. As a familiar example, $S$ may be some item of laboratory apparatus and $E$ the surrounding laboratory. We suppose further that $A$ is primarily interested in the state $|P $ of some proper component $P$ of $S$, conventionally called the ``pointer'' of $S$, that is separable from the remaining proper component $R$ (the ``reference'' component), i.e. $S = PR$ and $|PR = |P |R $ over the observation times of interest. Under these conditions, repeated observations of a fixed state $|R $ of $R$ allow the identification of $S$ as a system; in our example, repeated observations of the fixed size, shape, location, etc. of an item of laboratory apparatus allow its identification over time and hence unambiguous observations of its pointer state {{cite key="fg:20a" text="fg:20a"}} {{cite key="fgm:21" text="fgm:21"}}. These repeated observations effect decoherence of $S$, and hence enforce separability of $S$ from $E$ {{cite key="fm:20" text="fm:20"}}. Nothing in the above changes when pure states $|P $ and $|R $ are replaced by densities $_P$ and $_R$, interpreted as distributions over time series of pure states, with the separability condition $_PR = _P _R$.

Assigning mutually-exclusive subsets of bits encoded on $$ to $P$, $R$, and $E$ is clearly a computational process that must be implemented by the internal interaction $H_A$ of $A$. Indeed this process is completely independent of $H_B$ or, equivalently, of the decompositional structure of $B$ {{cite key="fg:20a" text="fg:20a"}}. Tracking the states of $P$, $R$, and $E$ over time requires an adequate memory resource and a comparison function capable of detecting changes at some suitably coarse-grained resolution. As shown in {{cite key="fg:20a" text="fg:20a"}} {{cite key="fgm:21" text="fgm:21"}}, these computations can be regarded as implementing QRFs for $P$, $R$, and $E$, the functions of which can, without loss of generality, be specified by networks (formally, cocones) of Barwise-Seligman classifiers as described in below.

It is worth emphasizing here that the decomposition $B = PRE$ is not ``objective'' in any sense; the components $P$, $R$, and $E$ are defined, relative to and hence ``for'' $A$, by their respective QRFs. These QRFs can, therefore, themselves be labeled `$P$', `$R$', and `$E$' without ambiguity. Similarly, the states $|P $, $|R $, and $|E $ encoded on $$ in the basis specified by Eq. are not ``objective'' but rather defined as the domains, respectively, of the QRFs $P$, $R$, and $E$. They are, therefore, also strictly relative to $A$ (cf. the characterization of quantum states as personal in {{cite key="fuchs:13" text="fuchs:13"}} {{cite key="mermin:19" text="mermin:19"}} or as observer-relative in {{cite key="rovelli:96" text="rovelli:96"}}). The computations implemented by $P$, $R$, and $E$ result in classical, i.e. irreversible encodings of state information to $A$'s memory; therefore they require free energy as discussed in {{cite key="fg:20a" text="fg:20a"}}. This free energy can only come from $B$; hence some fraction of the bits encoded on $$ must be viewed as supplying the free energy required for computation. The values of these bits cannot, therefore, affect the computational outcomes of $P$, $R$, and $E$; they are effectively traced over. This obligate trace operation renders the outputs of $P$, $R$, and $E$ coarse-grained representations $_P$, $_R$, and $_E$ that can be viewed as probability distributions, and effectively as weighted averages, in the basis specified by Eq. , or as pure states in a ``computational basis'' with reduced dimension. The dimension reduction or coarse-graining induced by the action of any QRF, solely in consequence of its free-energy requirements, enables the construction of QRF hierarchies with distinguishable layers as discussed in the case of neurons in and below.

### Commutativity constraints on QRFs

 

A system $S$ is only useful, in practice, as a measurement apparatus if it can be identified over macroscopic time, i.e. has a stable coarse-grained reference state $_R$. ``Stability'' requires, in particular, that observing the environment $E$ cannot affect $_R$; hence the QRFs $R$ and $E$ must commute. The reference state $_R$ that allows identification of $S$ must, moreover, remain stable when the pointer component $P$ is observed; hence $R$ and $P$ must commute. Similarly $P$ must commute with $E$. These commutativity conditions are, effectively, consequences of separability: they follow directly from the assumption that $P$, $R$, and $E$ are each distinguishable from the others.

These commutativity conditions on the QRFs $P$, $R$, and $E$ can be summarized in diagrammatic form by:

_P @-->[r]^_P & ^_P & _R @-->[r]^_R & ^_R & _E @-->[r]^_E & ^_E | ^P ^_U & | ^ _P & | ^R ^_U & | ^ _R & | ^E ^_U & | ^ _E

 where $| $ is the bit string encoded on $$ by the action of $H_AB$, $_U$ is the time propagator of the joint system $U = AB$, and $_P$, $_R$, and $_E$ are Markov kernels on the state spaces of $_P$, $_R$, and $_E$, respectively. The boundary $$ functions as a Markov Blanket (MB) {{cite key="pearl:88" text="pearl:88"}} {{cite key="clark:17" text="clark:17"}} that renders the system state $|A $ conditionally independent of $|B $ at the ``microscale'' defined by $H_AB$ {{cite key="fm:20b" text="fm:20b"}}, while $_P$, $_R$, and $_E$ are effective MB states at the coarse-grained ``computational scale'' at which $A$ writes observed state information to memory. The probabilities encoded by the $_P$, $_R$, and $_E$ are posterior probabilities for $A$ from a Bayesian perspective; the task of $A$ as an observer implementing active inference {{cite key="friston:10a" text="friston:10a"}} {{cite key="friston:13a" text="friston:13a"}} {{cite key="friston:07a" text="friston:07a"}} {{cite key="ramstead:20" text="ramstead:20"}} {{cite key="friston:19" text="friston:19"}} is to learn priors, or equivalently, to implement actions on $B$, that predict $_P$, $_R$, and $_E$ as accurately as possible.

The operators $_P$, $_R$, and $_E$ are, clearly, Markovian if but only if the joint density $_PRE$ factors as $_PRE = _P _R _E$, i.e. if but only if $P$, $R$, and $E$ can be assumed to be separable. As noted above, separability can be assumed only in the limit of weak interactions and/or short observation times. Hence Markovian evolution of $P$, $R$, and $E$ is an assumption valid in this limiting case, not a fact. Evolution being Markovian corresponds, by definition, to probabilities satisfying the Kolmogorov axioms and hence to the Bell {{cite key="bell:64" text="bell:64"}} and Leggett-Garg {{cite key="emary:14" text="emary:14"}} inequalities being satisfied, not violated. Hence physically, the Markovian evolution corresponds to phase correlations being negligible, i.e. the absence of quantum entanglement or changes of ``intrinsic'' measurement context {{cite key="kochen:67" text="kochen:67"}} {{cite key="mermin:93" text="mermin:93"}} {{cite key="dzh:18" text="dzh:18"}} as discussed further below. These conditions can be summarized as observations being ``sufficiently coarse-grained'' at the computational scale to be treated as classical.

The commutativity conditions given by Eq. are instances of the general condition required to interpret any physical process as computation {{cite key="horsman:14" text="horsman:14"}}. We can, therefore, regard $_P$, $_R$, and $_E$ as encoding a ``semantic'' representation of the microscale states $ P $, $ R $, and $ E $ encoded on $$. It is with respect to this completely-general notion of semantics that hierarchies of QRFs can be considered semantic, and hence virtual machine (VM) hierarchies {{cite key="smith:05" text="smith:05"}}, in - below.

### QRFs as constraint networks

 

In recent work {{cite key="fg:19a" text="fg:19a"}} {{cite key="fg:19b" text="fg:19b"}} {{cite key="fg:20" text="fg:20"}} {{cite key="fg:21" text="fg:21"}} we have drawn extensively upon the semantically enriched Channel Theory of information flow developed in {{cite key="barwise:97" text="barwise:97"}}, outlining many examples and applications (see also in particular {{cite key="fg:20a" text="fg:20a"}} {{cite key="fgm:21" text="fgm:21"}}). Here we summarize the basic ideas, starting with that of a (Barwise-Seligman) ``classifier'' (or ``classification''), which categorically accommodates a ``context'' in terms of its constituent ``tokens'' in some language and the ``types'' to which they belong.

A classifier $$ is a triple $ Tok(), Typ(), _ $ where $Tok()$ is a set of ``tokens'', $Typ()$ is a set of ``types'', and $_$ is a ``classification'' relation between tokens and types.

Note that this definition specifies a classifier/classification as an object in the category of Chu spaces {{cite key="barr:79" text="barr:79"}} {{cite key="pratt:99a" text="pratt:99a"}} {{cite key="pratt:99b" text="pratt:99b"}} where `$_$' is realizable by a satisfaction relation valued in some set $$ having no structure assumed.

Morphisms between classifiers are specified by the following:

Given two classifiers $ = Tok(), Typ(), _ $ and $ = Tok(), Typ(), _ $, an infomorphism $f: $ is a pair of maps $: Tok() Tok()$ and $: Typ() Typ()$ such that $ b Tok()$ and $ a Typ()$, $(b) _ a$ if and only if $b _ (a)$.

This last definition can be represented schematically as the requirement that the following diagram commutes:

@!C=3pc() ^ & () @-[d]^_ () @-[u]^_ & () _

Following these definitions, Channel Theory can be represented as a category comprising classifiers as objects and infomorphisms as arrows, which can be seen to be equivalent to the category comprising Chu spaces as objects and Chu morphisms as arrows {{cite key="barwise:97" text="barwise:97"}}.

Much of the formulism of {{cite key="barwise:97" text="barwise:97"}} revolves around the idea of a distributed system in which the classifiers and infomorphisms between them function as `logical gates' as further exemplified in {{cite key="fg:19a" text="fg:19a"}} {{cite key="fg:19b" text="fg:19b"}} {{cite key="fg:20" text="fg:20"}} {{cite key="fg:21" text="fg:21"}}. Significantly instrumental in this schemata is a finite, commuting cocone diagram (CCD) depicting a flow of infomorphisms sending inputs to a core $$ that is the colimit of the underlying classifiers if such exists:

@C=4pc& & _1 ^f_1 _g_12 & _2 _f_2 _g_23 & _k _f_k

There is a dual construction to this CCD, namely a commuting finite *cone diagram* (CD) of infomorphisms on the same classifiers, where all arrows are reversed. In this case the core of the (dual) channel is the limit of all possible downward-going structure-preserving maps to the classifiers $_i$.
Hence we can define the central idea of a finite, commuting cone-cocone diagram (CCCD) as consisting of both a cone and a cocone on a single finite set of classifiers $_i$ linked by infomorphisms as depicted below:

@C=6pc& & _1 ^f_1 _g_12^g_21 & _2 _f_2 _g_23^g_32 & _k _f_k & ^h_1 ^h_2 _h_k&

Significantly, the CD functions as a ``memory-write system'' in Eq. ; this is used to represent the time-stamped ``write'' operations of a QRF in {{cite key="fg:20a" text="fg:20a"}} {{cite key="fgm:21" text="fgm:21"}}. These diagrams can be extended to obtain a ``bow tie'' diagram as below in which represents a coarse-graining of the semantics of $_i$ via $$, into a compressed representation .

@C=6pc^_1 _g^_12^g^_21 & ^_2 _g^_23^g^_32 & ^_j & ^h^_1 ^h^_2 _h^_j& _1 ^f_1 _g_12^g_21 & _2 _f_2 _g_23^g_32 & _k _f_k

Diagrams such as can be further extended into hierarchical networks by adding intermediate layers of classifiers and infomorphisms. In this way they resemble artificial neural networks (ANNs), and in the ``bowtie'' form of Diagram , they resemble variational autoencoders (VAEs) {{cite key="fg:19a" text="fg:19a"}}. The core $$ in can be viewed as both an ``answer'' computed by the $f_i$ from inputs to the $_i$ and, dually, as an ``instruction'' propagated by the $h_i$ (or in Diagram , the $h^_i$), to drive outputs from the $_i$ (or in Diagram , the ). This kind of dual input/output is precisely that of a QRF. Crucially, a ``bow tie'' diagram within the distributed systems described above, is a descriptive mechanism for broadcasting control signals to multiple recipients. The Global Neuronal Workspace, as a massively parallel, distributed system, performs precisely this function for the mammalian central nervous system {{cite key="baars:03" text="baars:03"}} {{cite key="dehaene:01" text="dehaene:01"}} {{cite key="mashour:20" text="mashour:20"}}.

We refer the reader to the concepts of a (regular) theory and local logic as introduced in (and extensively reviewed in {{cite key="fg:19a" text="fg:19a"}} {{cite key="fg:21" text="fg:21"}}) to specify the logical structure of a given situation. Basically, a local logic is a classifier with a theory, along with a subset of tokens as specified by a sequent; namely, a classification $M _ N$ of a classifier given by a pair of subsets $M,N$ of $Typ()$, such that $ x Tok(), x _ M x _ N$. In fact, any classifier generates its own natural local logic. Below, we will adopt the sequent as a `conditional' when defining probabilities.

### CCCDs implement Bayesian inferences in defined contexts

 

In general, given an information flow channel:

 _ -1 _ _ +1 

the semantic content can be extended by postulating local logics $_ = (_)$ generated by the corresponding classifiers $_$ (assumed, in principle, to be in relationship to a (regular) theory associated to the individual $_$, as specified in and reviewed in ), thus postulating a flow of logic infomorphisms:

 _ -1 _ _ +1 

which may then comprise a CCD as in Eq. .

A probabilistic interpretation of information flow in Eq. results when the sequent relation is weakened to require only that if $x _ M$, there is some probability $P(N|M)$ that $x _ N$. In effect, $_$ becomes a conditional probability that inherits the semantics of the local logic {{cite key="allwein:04a" text="allwein:04a"}} (cf. {{cite key="barwise:97a" text="barwise:97a"}}); that is, given a sequent in a classifier $$, along with its satisfaction relation satisfying:

M _ N , x (x _ M x _ N),

we can define the conditional probability as:

M _^P N := P( M N).

In fundamental Bayesian terms, $M$ above can be regarded as an unobserved (or as below, unobservable) event, and $N$ an observable datum, in which case $P(M)$ becomes the prior, and $P(N)$ the evidence, that together generate a prediction. Given the likelihood $P(N M)$ as the conditional obtained from weakening the sequent, Bayes' theorem specifies this conditional as the posterior:

P(M N) = P(N).

We introduce the idea of ``contexts'' of observation, following (see also ), by considering the following sets: i) $X$ is a set of events in a very general sense (e.g. a set of observed value combinations or atomic events); ii) $Y$ is a set of conditions (specifying objects/contents or influences; iii) $Z$ is a set of contexts (e.g. detectors, measurements, or methods); iv) $W := Y Z$, where $X, Y$ and $Z$ are taken to be subsets of some (very) large probability space. Note that here $Y$ can be decomposed as $Y = Y^+ Y^-$ (disjoint union) where $Y^+$ consists of observed objects/contents/characteristics of the context $Y$, and $Y^-$ consists of what is not observed about $Y$. Hence $W: = Y Z = (Y^+ Y^-) Z$. The classifier in question is then $ = X, W, _ $ and represents an observable in context. Among several possible interpretations for the classification relation `$_$' is valuation by the conditional probability $p(a x) = p(a b,c )$, whenever defined, for $a X, b Y$ and $c Z$ {{cite key="fg:21" text="fg:21"}} (see also below).

As a brief example, consider arbitrary classifiers $_1^(a), , _5^(e)$ in some part of an information channel where the classifiers correspond to events $a,b,c,d,e$, respectively, together with logic infomorphisms $f_13, , f_45$ between them, and where the sequents are relaxed to become conditional probabilities as above:

&_1^(a) _f_13 ^f_14 & & _2^(b)_f_24 _3^(c) & & _4^(d) ^f_45 & & & & _5^(e)

Following e.g. {{cite key="cherniak:91" text="cherniak:91"}}, this particular channel then generates a joint probability distribution given by:

p(abcde) = p(a)p(b)p(c a)p(d ab)p(e d).

As developed in detail in {{cite key="fg:21" text="fg:21"}}, the above constructions provide a formal basis for classical Bayesian inference. Specifically, the diagrams and depict channels of logic infomorphisms, when on relaxing the sequent in each case, the classifications $__$ are now explicitly realized as conditional probabilities $p_( )$, whenever these are defined. Putting the above details concerning conditionals into the diagrammatic framework reveals a typical portion of a CCD computing a hierarchical Bayesian inference from a set of (posterior) observations $_i$ to an outcome $'$, as having the form:

@C=4pc& & _1 ^p_10( ) _p_12( )& _2 _p_20( ) _p_23( ) & _k _p_k0( )

The requirement that diagrams and commute amounts to the requirement that branching ``upward'' to an overall logic $$ along any one of the $f_$, is equivalent to following the inferential sequence up to its termination, and then following the last of the $f_$ to $$. Thus the $f_$ can be seen as shortcuts to reaching $$: ``insights'' that allow the rest of the inferences in to be bypassed. The local logic $$ can be seen as the ``answer'' to the problem addresses: formally, it is the logic that solves the problem in one step. The probability that the answer is ``right'' is the product of the probabilities along . The commutativity requirement on requires, in addition, that this overall probability is conserved; hence the probability associated with each ``insight'' $f_$ must be the combined probability of the inferential steps it replaces.

 Commutativity of a CCD thus enforces inferential coherence, and the same clearly applies when the dual objects and maps of a CD are combined in constructing a CCCD as in diagram to implement a recurrent Bayesian network (see also {{cite key="fg:19b" text="fg:19b"}} where CCCDs are employed to model the interaction between bottom-up and top-down processing in visual object categorization). In contrast, non-commutativity of implies that there is no consistently definable (conditional) probability distribution across the system in question, and characterises intrinsic contextuality {{cite key="kochen:67" text="kochen:67"}} {{cite key="mermin:93" text="mermin:93"}} {{cite key="dzh:18" text="dzh:18"}} for that system .

### QRFs as memory resources

 

A QRF is only useful operationally, and hence only meaningful as a reference frame, if it can be deployed consistently over multiple episodes of observation. A meter stick or a voltmeter is, clearly, useful only if yields consistent measurements; the notion of a ``standard'' to which a device can be periodically recalibrated captures this consistency requirement operationally.

Recalling that a QRF is by definition a physical system, not merely an abstraction {{cite key="bartlett:07" text="bartlett:07"}}, the above condition can be stated as a requirement that a QRF have stable dynamics over the relevant time period, or if it is a subsystem of a larger system $A$, that it is an (or a component of an) attractor of the dynamics of $A$, i.e. of the self-interaction $H_A$. In computational language, a QRF must be a memory structure, one that is active (and hence executed as a computation) at all times, or one that is executable on demand via some higher-level control structure. We can interpret a CCD identifying $S = RP$ that is implemented by $A$ as encoding an expectation, and hence a prior probability for $A$, that bit patterns specifying $S$ will be encoded on the holographic screen $$ separating $A$ from its complement $B$. As emphasized earlier, neither the existence of this expectation not its satisfaction in practice imply that $S$ exists in any ``ontic'' sense as an observer-independent component of $B$ (cf. {{cite key="prakash:20" text="prakash:20"}}).

Operational utility and hence meaningfulness also require that a QRF write its outcomes to a classical memory in a way that allows comparison of outcomes obtained at different times. Following {{cite key="fg:20a" text="fg:20a"}} {{cite key="fgm:21" text="fgm:21"}}, we consider the transition from writing an observed pointer outcome $P_i$ with timestamp $_i$ to writing $P_k$ with timestamp $_j$ to be implemented by an operator $_ij$, the complete set of which forms a groupoid under composition. ``Timestamping'' here can be considered merely to be imposition of an order on the recorded data; a separate, observation independent clock is not assumed (cf. {{cite key="fgl:21" text="fgl:21"}} for a general discussion of time QRFs). As compliance with Eq. requires all classical data to be written on the holographic screen $$, the memory-write CD must write on $$ as shown in Fig. . Comparing previous with current data, in this case, requires reversing the arrows of the relevant memory-write CD to reconstruct the previously-written data. The comparison itself becomes a ``meta'' operation, i.e. one defined at the next-higher hierarchical level as described in the case of neurons below (cf. {{cite key="fg:19b" text="fg:19b"}} {{cite key="fg:20" text="fg:20"}} {{cite key="fg:21" text="fg:21"}} for examples from human cognitive processing).

We can, therefore, consider QRFs to provide two distinct memory resources: 1) the stable QRF itself as an executable computation, and 2) the ordered sequence of classical data accumulated by deploying the QRF to make measurements. The executable QRF is, in general, a ``quantum'' memory, as it is a quantum computation implemented by the operator $H_A$. The classical data, in contrast, are written on $$ and subject to both space and free-energy constraints. As discussed in {{cite key="fgl:21" text="fgl:21"}}, these latter memories are effectively stigmergic. Any representation of the ``self'' that is readable as a classical memory, in particular, must be written on $$, and read from $$ when recalled {{cite key="fgl:21" text="fgl:21"}}. These distinct memory resources support distinct expectations: QRFs as executable computations encode expectations about how the ``world'' faced by an agent is (or more properly, usefully can be) decomposed into identifiable ``systems'' while the classical data encode expectations about the states in which these systems will be encountered. These expectations can be represented as Markov kernels that are learned incrementally; the difference between these ``expected'' kernels and the ``true'' kernels given by Diagram provides a representation of VFE to be minimized by active inference, i.e. by exploration (novelty seeking that enlarges the ``training set'') and further learning. This definition of VFE for generic quantum systems allows a formulation of the FEP {{cite key="friston:10a" text="friston:10a"}} {{cite key="friston:13a" text="friston:13a"}} {{cite key="friston:07a" text="friston:07a"}} {{cite key="ramstead:20" text="ramstead:20"}} {{cite key="friston:19" text="friston:19"}} for such systems that is developed in detail elsewhere {{cite key="ffgl:21" text="ffgl:21"}}.

## QRFs at the macromolecular scale

 

We now turn from generalities to the specific case of mammalian cortical neurons, and show how these can be conceptualized as hierarchies of QRFs, i.e. hierarchies of physically-implemented computations, each of which can be regarded as a measurement, at a defined scale and with respect to defined units, of some aspect of its local environment. We then generalize this treatment to arbitrary cells in .

### QRFs as homeostatic setpoints

As discussed in {{cite key="fl:20" text="fl:20"}} {{cite key="fgl:21" text="fgl:21"}}, the simplest biological QRFs are switches that induce opposing behaviors whenever some parameter value is above or below some threshold value. The CheY system regulating bacterial chemotaxis provides a familiar example: local concentrations of the phosphorylated form CheY-P above or below a essentially fixed (at the relevant timescales) default concentration induce swimming or tumbling behavior, respectively {{cite key="lyon:15" text="lyon:15"}} {{cite key="micali:16" text="micali:16"}}. From a computational perspective, the CheY system implements a switch between depth-first and breadth-first search, and hence a generic mechanism for avoiding local maxima in a search space. More biologically, it implements both approach to resources and avoidance of toxins and other irritants, and hence serves as a homeostatic setpoint. Such setpoints are, from the present perspective, expectations consistent with continuing structural and functional integrity, i.e. continuing separability from the surrounding world. They can, therefore, be expected to arise in any system that maintains separability, i.e. any system to which Eq. applies.

A second familiar QRF is the default or ``resting'' membrane voltage $V^0_mem$ across any local patch of biological membrane. Fluctuations above or below this setpoint induce actions, e.g. opening or closing voltage-gated ion channels. This QRF is obviously relevant to neuron function as discussed below; at larger scales, it becomes a critical regulator of multicellular morphology; see e.g. {{cite key="levin:12" text="levin:12"}} {{cite key="levin:17" text="levin:17"}} {{cite key="levin:21a" text="levin:21a"}} and further discussion in .

Guided by these examples, it is straightforward to consider any system implementing linear threshhold or sigmoid kinetics as a QRF that switches between ``negative'' and ``positive'' responses as its input fluctuates below or above a default value (Fig. ). With the advent of two-component signaling pathways, early enough in prokaryotic evolution that they appear in all analyzed lineages {{cite key="wuichet:10" text="wuichet:10"}}, the default value becomes adjustable, i.e. context-dependent via a classical ``direct influence'' mechanism {{cite key="dzh:18" text="dzh:18"}} (but see {{cite key="basieva:11" text="basieva:11"}} for evidence that lactose-glucose interference in E. coli {{cite key="inada:96" text="inada:96"}} exhibits nonclassical contextuality). The multicomponent systems typical of eukaryotes, e.g. the Wnt {{cite key="loh:16" text="loh:16"}}, ERK {{cite key="kolch:05" text="kolch:05"}}, notch {{cite key="schwanbeck:11" text="schwanbeck:11"}}, BMP {{cite key="guo:09" text="guo:09"}} pathways and the interactions between them, introduce further, multifactorial context dependence (see e.g. {{cite key="hunter:00" text="hunter:00"}} {{cite key="adamska:15" text="adamska:15"}} for general reviews). Such systems embody expectations about the relationships between multiple, simultaneously-measured values, each effectively calibrated to an underlying standard, e.g. a molecular concentration or local value of $V_mem$.

As noted earlier, cellular-scale biochemical and bioelectric signaling pathways have traditionally been conceptualized and depicted as fully classical, with each component occupying some determinate state at all relevant times. Cellular energy budgets cannot, however, support the thermodynamic cost of classicality, even at ms timescales, indicating that quantum coherence and hence quantum computation may be significant up to timescales of seconds {{cite key="fl:21" text="fl:21"}}. Classical data can, in this case, only be encoded on intra- or intercellular boundaries as illustrated schematically in Fig. 1. ``Chunking'' the cell into functional components that process and exchange classical information or serve as classical memory structures (e.g. the genome, proteome, transcriptome, and ``architectome'' {{cite key="fl:18" text="fl:18"}}) is, effectively, identifying the boundaries at which classical information is encoded, i.e. the boundaries that function as MBs. A signal transduction pathway that measures some environmental parameter at the cell membrane and transfers a context-dependent representation of this information to the genome is, in this picture, a single quantum computation, a QRF that detects, calibrates, and reports an observational outcome. It can be treated as a black box characterized by inputs and outputs, including free energy inputs and dissipated heat outputs. We adopt this approach to characterize the functional architecture of neurons in what follows.

### The postsynaptic complex as a QRF

As discussed in {{cite key="hipolito:21" text="hipolito:21"}} {{cite key="palacios:20" text="palacios:20"}} {{cite key="peters:17" text="peters:17"}}, the MB of a single neuron includes the pre- and postsynaptic membranes that mediate interactions with other neurons, as well as the overall cell membrane that mediates interactions with the neuron's local microenvironment. Single neurons are, however, large, spatially-extended, computationally-complex structures (Fig. ); it is the need for improved models of such structures that motivates this paper. Hence we will consider how the neuron's MB is constructed from those of its components, identifying in this process sites at which intermediate steps in neuronal computations may be classically encoded.

Starting from the input side, the smallest cellular-scale component is the specialized postsynaptic area, typically located on a spine morphologically. Its computational role is to contribute a positive (excitatory) or negative (inhibitory) time-dependent $V_mem$ gradient to the overall electrical activity of its local dendritic branch. Performing this function requires energetic and molecular flows in addition to $ V_mem (t)$, as illustrated in Fig. . At this level of abstraction, the presynaptic specialization at the axonal bouton is essentially equivalent, up to reversing the flow of small molecules from the cell membrane.

Making the reasonable assumption of balanced mass flows, i.e. assuming that the volume and density of the postsynaptic specialization, or in quantum terms, its Hilbert-space dimension remains constant, we can focus on information flows only, and treat the interaction between the postsynaptic specialization and its surroundings using Eq. . The boundary $$ in this case has two components, $ = $, where $$ separates the postsynaptic specialization from the external microenvironment and $$ separates it from the bulk dendritic cytoplasm. Both components support both inward sensory flows and outward active flows. As these information flows are both physically implemented and referenced to default homeostatic/allostatic setpoints, they can be considered to be implemented by QRFs. Hence they can be represented as input -- output or perception -- action flows as in Fig. . In this representation, the boundary $$ is decomposed functionally into $ = $, where $$ and $$ are ``input'' and ``output'' components respectively, each of which includes regions of both anatomical components $$ and $$. While each flow $Q$ has its own characteristic time constant as in Fig. , the cross-modulatory couplings between pathways, and hence mutual dependence between setpoints, requires that they be mutually coherent. Hence we can represent the postsynaptic specialization as executing a single QRF with a vector output and a time constant . Presynaptic specializations can be treated similarly.

As discussed in above, all classical information in the system must be encoded on $$. Hence Fig. depicts the ideal case in which the boundary component $$ encodes all output information, i.e. the computations implemented by the QRFs $X$, $Y$, and $Z$ have no classically-encoded intermediate states. In this ideal case, the free-energy cost of computation per unit time is given by the output bandwidth in bits, i.e. the area in bits of $$. Assuming a minimal thermal energy $ E_th = k_B T$, the minimum dissipation timescale is given by the time-energy uncertainty relation {{cite key="lloyd:00" text="lloyd:00"}} as $ t_diss / (2 E_th ) $ 50 fs. Neuronal energy budgets, however, are insufficient for classical encoding at this timescale; assuming 30,000 synapses per cortical neuron {{cite key="rasia:21" text="rasia:21"}} and a maximum power consumption of 250 Gbits/sec (where as a power unit 1 bit $=_def k_B T 3 10^-21$ J at $T = 310$ K) {{cite key="herculano:11" text="herculano:11"}}, each synapse could encode at most 8.3 Mbits/sec if the cell's metabolic resources were devoted entirely to synaptic encoding. In fact the bulk of neuron energy usage is devoted to action potential (AP) generation and transmission, reducing the coding capacity of synapses by up to two orders of magnitude (see {{cite key="fl:21" text="fl:21"}} {{cite key="attwell:01" text="attwell:01"}} {{cite key="sengupta:13" text="sengupta:13"}} {{cite key="georgiev:20a" text="georgiev:20a"}} for further discussion of neuronal classical encoding costs and capacity). We can expect, therefore, that individual postsynaptic specializations can realistically encode at most about 100 kbits/sec, or 100 bits per unit time at the ms scales of dendritic postsynaptic potentials. Hence the idealization of Fig. is not unrealistic from an energetic perspective, suggesting that consistent with the general considerations in {{cite key="fl:21" text="fl:21"}}, QRFs implemented at the scale of cellular compartments perform essentially pure quantum computations, i.e. employ quantum coherence as a short-term memory resource.

The form of Fig. suggests a cobordism with $$ and $$ as boundaries. If the QRFs $X$, $Y$, and $Z$ perform pure quantum computation without classical intermediate steps, we can treat them in a path-integral formalism {{cite key="deutsch:02" text="deutsch:02"}}, and hence as defining a manifold of mappings from $$ to $$. This suggests that information processing in neurons is amenable to a treatment using topological quantum field theory {{cite key="atiyah:88" text="atiyah:88"}} and the emerging theory of topological quantum neural networks {{cite key="marciano:21" text="marciano:21"}}. We defer this possibility to future work.

## Dendrites as spatially-organized QRFs

 

Dendritic branches are traditionally viewed as lossy but otherwise passive integrators of relatively slow (10s of ms) postsynaptic potentials (PSPs), though faster spike-like activations and backwards propagation of APs are also possible {{cite key="spruston:08" text="spruston:08"}}; see {{cite key="eyal:18" text="eyal:18"}} for detailed dendritic spike models. This passive view of dendritic activity renders the execution of complex logical operations like XOR {{cite key="gidon:20" text="gidon:20"}} surprising and activity-dependent remodeling {{cite key="carulli:11" text="carulli:11"}} {{cite key="hogan:20" text="hogan:20"}} {{cite key="runge:20" text="runge:20"}} mysterious. It decouples the processes required to maintain a successful synapse: learning is largely localized to the postsynaptic side, while target search and synapse formation are localized to the presynaptic side. Finally, it decouples dendritic function from the dendrite's trophic requirements. Branches that transmit only low-amplitude noise signals cannot, on the passive model, be regarded as less successful or less worthy of continued metabolic maintenance in comparison to those branches that consistently transmit high-amplitude, highly informative signals.

Dendritic branches satisfy the physical requirements for implementing QRFs and hence engaging in active inference. Viewing dendrites in this way raises two immediate questions:

 What is a dendritic branch measuring?
 What is the VFE function that a dendritic branch is minimizing?

However, while dendrites can be described as coincidence and hence activity-correlation detectors {{cite key="spruston:08" text="spruston:08"}} even on the passive view, the second of these questions is difficult to even formulate from a passive perspective. A partial answer to both questions is discussed in {{cite key="kiebel:11" text="kiebel:11"}} {{cite key="bastos:12" text="bastos:12"}}: basically, dendrites can self-organize to minimize the VFE on surprise of their presynaptic inputs, showing that postsynaptic gain is itself optimized with respect to VFE. Extending the modeling approach of the previous section to dendritic branches suggests answers to these questions that can be summarized by the hypothesis that dendritic branches identify ``objects'' with relatively small numbers of states, and execute approximately binary logic on the measured state vectors.

### Colocating consistently correlated synapses minimizes VFE

While both dendritic arborization and spine density vary with neuron type and location {{cite key="galloni:20" text="galloni:20"}} {{cite key="major:13" text="major:13"}} {{cite key="shipp:07" text="shipp:07"}} {{cite key="shipp:16" text="shipp:16"}}, both cortical and hippocampal pyramidal cells can exhibit dendritic branches with on the order of 1,000 spines and full dendritic trees with up to 30,000 spines {{cite key="rasia:21" text="rasia:21"}}. Consider such a branch, neglecting information and resource flows through the non-spine membrane to focus on flows to and from the spines as modeled in Fig. . As the magnitudes of resource flows correlate with activity and hence with the magnitude of $ V_mem$, we can further focus on the latter. In this case, we can think of the branch as ``observing'' on the order of 1,000 points of active signaling, analogous to 1,000 points of light in a visual field.

There are clearly two limiting cases for the activity observed by a branch. If every spine receives input from a distinct, independently-activated neuron, the correlation $C_ij$ between inputs $i$ and $j$ can be expected to be small, with $C_ij 0$ in the limit. If all spines receive input from a single neuron, $C_ij 1$ in the limit. Assuming roughly constant frequencies (though random phases) of presynaptic activity, the former limit yields noise with an input-frequency dependent amplitude as an output PSP from the branch; the latter yields an essentially digital signal encoding the activity of the single input neuron. An essentially constant noise signal is effectively a ``dark room'' from a VFE perspective, while a variable digital signal poses a well-defined, potentially high-information prediction problem.

Microconnectome methods {{cite key="swanson:16" text="swanson:16"}} allow, in principle, counting the numbers of presynaptic (i.e. incoming) and postsynaptic (outgoing) partners for any neuron. Measured numbers of presynaptic partners range up to 50 in C. elegans {{cite key="varshney:11" text="varshney:11"}} and from tens to several hundred in mammalian cortical cells {{cite key="velez-fort:14" text="velez-fort:14"}} {{cite key="denardo:15" text="denardo:15"}} to thousands for cerebellar Purkinje cells {{cite key="swanson:16" text="swanson:16"}}. If as estimated {{cite key="harris:15" text="harris:15"}} neocortical pyramidal cells typically receive 4 or 5 synaptic connections from each presynaptic partner, these cells may also have several thousand presynaptic partners. Such cells would be operating very close to the noise limit of $C_ij 0$ unless the activity of the presynaptic partners is already highly correlated. Perhaps significantly, most microscale connectome mapping has been achieved in sensory cortices in which highly correlated incoming information can be expected.

Following {{cite key="spruston:08" text="spruston:08"}} and considering each dendritic branch to be a coincidence detector, the fundamental problem faced by a branch is distinguishing between i) correlated signals from a given presynaptic partner, ii) ``true'' correlates from multiple partners, and iii) ``random'' correlates. We can treat this uncertainty as a VFE function, and ask how it can be minimized. For a relatively short, distal, terminal branch exhibiting all three kinds of correlates, the answer is shown in Fig. : localizing partially-correlated regular inputs to distinct, non-branched branches and moving random inputs as far as possible from branch junctions disambiguates signals from different synaptic partners, allows ``true'' correlations to be identified specifically at branch junctions, and reduces the amplitude of noise signals.

A terminal branch in an initial state similar to Fig. a has synapse-level learning and spine remodeling available as tools for moving toward a state similar to Fig. b, with trophic reward as the imposed quality function. This is active inference, with spine remodeling as the ``action'' that alters environmental input, i.e. synaptic activity, independently of synapse-level priors. Success (given enough time) can be expected if trophic reward increases with the overall informativeness of the branch's activity, i.e. if trophic reward to dendrites as functional units has the same activity-dependence as trophic reward to neurons as functional units {{cite key="butz:09" text="butz:09"}} {{cite key="mennerick:00" text="mennerick:00"}} {{cite key="faust:21" text="faust:21"}}, as studies of dendritic remodeling already suggest {{cite key="hogan:20" text="hogan:20"}} {{cite key="runge:20" text="runge:20"}}. This is mechanistically reasonable, as it transfers both the task of determining informativeness and that of adjusting trophic reward to the proximal part of the dendritic tree, and hence effectively to the soma itself. Both are, from the branch's perspective, outside of its MB and hence part of the environment.

We can, therefore, state the following:

 Prediction: Trophic reward to dendritic branches correlates with informativeness of the signal from the branch for more proximal dendritic branches, with informativeness to the soma as a limit.

What the soma needs to know is whether to fire an AP. A high-amplitude signal on a low-amplitude background, i.e. an effectively digital PSP, provides this information most efficiently. Hence we can predict that dendritic trees will remodel in the direction of maximizing digital processing.

### Branches as object detectors

A branch that has segregated its non-noise inputs into different compartments as in Fig. b is, effectively, an object detector. The object it detects is a presynaptic partner, or a spatially-localized collection of axonal processes from a presynaptic partner. It measures the detectable state of this object, its binned-average activity at some binning timescale, typically a few ms. Hence we can think of it on the model of Eq. or Fig. , with the input correlation as the reference $R$, the binned-average activity as the pointer $P$, and any background noise as the environment $E$. Hence a compartmentalized branch is a canonical collection of QRFs.

From this perspective, we can see spine remodeling within dendritic branches as a process of assembling QRFs that identify objects and hence enable measurements of their states. Spine remodeling is thus an instance of the second, relatively neglected, form of active inference: the minimization of uncertainty about the decomposition of an agent's world. A branch with maximally-ambiguous inputs as in Fig. a decomposes its world only into ``points of light''; a branch that has remodeling to approach Fig. b sees instead two objects with well-defined states that can be compared in both amplitude and time dimensions. Spine remodeling is, as are the processes of object segregation and object persistence during infant development, learning what to see, and hence learning what coherent things populate the perceived world.

## Neurons as measurement devices

 

### Dendritic geometry imposes salience

As the ``cut'' and hence the boundary imposed to render a branch ``terminal'' is moved toward the soma, the branch accumulates junctions separating sub-branches, and object-identity information is replaced by coincidence information. At each such sub-branch junction, the post-junction sector of the dendrite is faced with the task of reducing VFE by distinguishing ``true'' from ``random'' coincidences. Learning and remodeling driven by trophic reward remain the tools available for amplifying the former at the expense of the latter, thus increasing the signal-to-noise ratio and rendering signal processing effectively more digital. Hence one can expect neurons to remodel in the direction of segregating inputs to their dendritic trees in a way that maximizes true coincidences at branch junctions. To the extent that they do this, they increasingly operate as hierarchies of spatially-segregated QRFs

Dendritic geometry gives proximal synapses more influence over somatic activity than distal ones; the gating function of proximal inhibitory synapses, in particular, is well known {{cite key="spruston:08" text="spruston:08"}}. Distal signals can only be processed with high (Bayesian) precision in periods of proximal silence. Hence it is natural to think of dendritic geometry as imposing a salience gradient from proximal to distal synapses. Stereotypical differences in arborization pattern between pyramidal cells from different cortical or hippocampal layers reflect different salience assignments, with cortical cells typically giving distal inputs, and hence distal presynaptic partners, higher salience than do hippocampal cells {{cite key="spruston:08" text="spruston:08"}}; see {{cite key="deitcher:07" text="deitcher:07"}} {{cite key="mohan:15" text="mohan:15"}} {{cite key="beaulieu:18" text="beaulieu:18"}} for specific differences between cortical cells from different layers. Higher distal salience is only useful from an information processing perspective if it is low-noise, i.e. if PSPs from distal dendritic branches, e.g. from the elaborate apical tufts of Layer V cortical pyramidal cells, are (primarily) time-convolutions of true coincidence signals. As remodeling takes time, one can expect neurons that compute the same function over long periods, i.e. that are required to exhibit only slow learning, to assign the greatest salience to distal inputs.

In the spiking neurons of interest here, somatic signal integration results, given sufficient amplitude, in AP generation. While APs are relatively high-amplitude, low-noise signals, outside of myelinated axonal segments differential AP degradation can be expected to contribute to differential presynaptic signal strength. Weak presynaptic signals are weak actions on the signaling neuron's environment, and cannot be expected to yield strong confirmatory signals in return. Hence relatively weak synapses can be expected to be clustered, consistent with Fig. b.

### Neurons as tomographic computers

As discussed in , a QRF corresponds to a specific choice of basis for a subset of the operators $M^A_i$ deployed by an agent $A$ to measure the state of its MB, or boundary $$. We can, therefore, think of the hierarchy of QRFs implemented by a neuron's dendritic tree as a hierarchy of basis choices, with the ``low-level'' basis components corresponding to detections of correlated inputs from local clusters of synapses from single presynaptic partners and the ``high-level'' basis components corresponding to coincidences between increasingly more highly ``chunked'' aggregates of input signals. Each neuron can thus be thought of as deploying a specific hierarchy of basis vectors to measure the presynaptic activity of its environment.

Consider now a set N of neurons sampling the ``same'' environment, e.g. a set of Purkinje cells each sampling the axonal outputs of a set of cerebellar granule cells. The causal antecedents of the activity of the input neurons are clearly ``unknowns'' from the perspective of the neurons in N; the input activities can, therefore, be considered from this perspective an ensemble E of samples from an unknown, time-varying state. We can, in this case, think of N as making a set of measurements, each in a distinct basis, of the ensemble E of time-varying states.

If we think of the states in E as quantum states, then the set N of neurons can be regarded as performing quantum state tomography on E, and hence quantum process tomography on the process generating time variation in E {{cite key="nielsen:00" text="nielsen:00"}}. Quantum state tomography generalizes classical tomography by generalizing the choice of basis away from ``slices'' of a three-dimensional geometry in which the system of interest is embedded. It is expensive in terms of basis dimensionality, requiring $d^2$ basis vectors for quantum states of (binary) dimension $d$, and $ d^4$ basis vectors for processes on states of dimension $d$. This dimensional cost translates well to the case of ensembles of neural activity, since as in the case of quantum states, it is phase correlation information that the tomographic measurement aims to extract.

Viewing neural computation as tomographic provides an immediate explanation for the enormously high input and output bandwidths and apparent redundancy of neuronal architectures, which are difficult to understand on the basis of simple logic-circuit models {{cite key="harris:15" text="harris:15"}} {{cite key="luo:21" text="luo:21"}}. An input space with 100-bit states ($d$ = 100) would require $ 100^4 = 10^8$ binary dimensions for process tomography, or roughly $10^5$ neurons at 1,000 distinct presynaptic partners per neuron. Following {{cite key="johansson:07" text="johansson:07"}} and assuming $ 10^8$ minicolumns with 100 neurons each in human neocortex, analyzing a 100-bit state would require a minimum of $ 10^3$ minicolumns or $0.001 ### Scaling upwards: minicolumns to functional networks

The stereotypically layered, only sparsely interconnected minicolumns of mammalian cortex, and in particular, human neocortex, are widely viewed as computational as well as neuroanatomical units, with modeling studies increasingly suggesting that minicolumns execute Bayesian predictive coding {{cite key="bastos:12" text="bastos:12"}} {{cite key="hipolito:21" text="hipolito:21"}} {{cite key="peters:17" text="peters:17"}} {{cite key="shipp:16" text="shipp:16"}}. Extending the model outlined above, we can think of minicolumns as functionally analogous to neurons, gathering input from and sending output to other minicolumns. As does a neuron, a minicolumn ``sees'' a spatially-distributed collection of (positive or negative) excitations, spatial and temporal correlations between which are informative to the extent that they are non-random. Hence a minicolumn is faced with a coarse-grained version of the VFE minimization problem faced by neuron: that of disambiguating ``true'' coincidences from random ones. Minicolumns can be expected to functionally remodel to increase signal-to-noise ratio for the same reasons neurons can, with trophic reward from the environment as the selective criterion.

Functional networks spanning multiple cortical regions, e.g. sensory pathways, impose a higher-level hierarchical organization. Predictive coding across layers of this higher-level hierarchy have been analyzed in terms of typical connections between minicolumns in adjacent layers; see e.g. or for interlayer connection maps. Top-down connections encoding likelihood at pathway layer $i$ arise mostly from minimcolumn Layer V pyramidal cells and target minicolumn Layer III cells at pathway layer $i-1$. Reciprocally, bottom-up connections arise mainly in minicolumn Layer II at pathway layer $i$, and project to networks of Layer IV cells at pathway layer $i+1$. Hence at any level of the pathway, empirical priors are localized in minicolumn Layer III, and likelihoods (or predictions) in minicolumn Layer V. This is further analyzed in {{cite key="hipolito:21" text="hipolito:21"}} in terms of how MBs influence connectivity of microcircuits. Internal and external states are implemented by spiny stellate cells and interneurons of each minicolumn; via connections from and to these, respectively, superficial pyramidal cells of the next minicolumn become the (blanket) active states, while the deep pyramidal cells of the previous minicolumn become the (blanket) sensory states. Effectively, the minicolumns are the functional units comprising an MB of networks (either seen as e.g. a MB of MBs, or a Matryoshka of MBs). Once the MBs are functional, the overriding principle is that neurons, microcolumns and networks appear to dynamically self-organize thanks to the FEP. There are many interesting outcomes: consider for instance the visual network as composed of internal states influencing the dorsal and ventral attention networks, while the default-mode network plays the role of a sensory system mediating the influence between these former and external, sensorimotor states. Just as in the case of lower-level structures, such high-level, multi-layer processing pathways exhibit activity-dependent trophic reward and remodel as necessary to achieve it, as shown e.g. by studies of large-scale pathway remodeling following injuries that remove expected inputs {{cite key="chen:02" text="chen:02"}} (cf. {{cite key="peters:17" text="peters:17"}} {{cite key="demekas:20" text="demekas:20"}}).

Since Friston's proposal that the mammalian brain is an active-inference device {{cite key="friston:10a" text="friston:10a"}}, numerous studies have explored the implementation of active inference by large-scale networks, up to and including the global neuronal workspace {{cite key="fg:20" text="fg:20"}} {{cite key="fg:21" text="fg:21"}}. What we have shown here is that these principles extend downward to the scale of the individual synapse. Trophic rewards select for informative activity, i.e. high signal-to-noise ratios, at every scale. We can expect these considerations to generalize from neurons to non-neural cells, and from neural communication to communications between biological structures at every scale.

## Generalizing neural computation to cellular computation

 

The prior discussion was framed in the context of neurons; however, it becomes more generally applicable when we note that neurons did not appear de novo but in fact evolved slowly from other cell types which already shared many of their features (reviewed in {{cite key="fbl:20" text="fbl:20"}}). Not only are the basic molecular components of neurons (ion channels, electrical synapses, neurotransmitter machinery) already present in most cells including unicellulars, but all cells produce bioelectric gradients and comprise tissues with propagating changes in resting potential {{cite key="levin:17" text="levin:17"}}. It has been suggested that developmental bioelectricity is the evolutionary precursor to neural dynamics, and indeed that evolution speed-optimized the slow bioelectrical signaling that was first used to solve problems in morphospace (exerting anatomical control over body shape by regulating cell behaviors) before it was exapted to solve problems in 3-dimensional behavior space (by regulating muscle function) {{cite key="levin:19" text="levin:19"}} {{cite key="levin:14" text="levin:14"}}.

Consistent with this hypothesis, bioelectric signaling in non-neural cells has been implicated in control of morphogenetic decisions in embryogenesis, regeneration, and cancer {{cite key="levin:21b" text="levin:21b"}} {{cite key="bates:15" text="bates:15"}} {{cite key="harris:21" text="harris:21"}}. Recent work targeting the native ion channels and gap junctions in tissue has shown that bioelectric states can be readily modulated to predictably alter organ identity, induce regeneration of limbs, control the axial patterning of whole bodies, and repair complex structures such as craniofacial birth defects {{cite key="mathews:18" text="mathews:18"}}. Indeed, it has been suggested that parallel to the architecture of brains, non-neural bioelectricity is the medium implementing the information processing that enables collective intelligence of cellular swarms during body construction and remodeling {{cite key="levin:21c" text="levin:21c"}}.

Morphological change is a deeply computational process that relies on calibrated measurement, and hence QRFs, at multiple organizational levels. While the DNA determines the micro-level hardware that each cell gets to have (e.g., its complement of ion channels), genomes do not directly encode morphology. Instead, they specify machines that have to deploy considerable intelligence, using William James' definition of intelligence as the ability to reach the same outcome from different starting conditions and despite perturbations. The physiology of cellular collectives implements very robust problem-solving capacities by making important decisions about collective macrostates that are not defined at the level of individual cells. For example, mammalian embryos cut in half do not result in two half-embryos – the system regulates to make complete, normal bodies of monozygotic twins (regulative development). Tadpoles that are developmentally disrupted to have all of their craniofacial organs in the wrong positions still result in normal frogs after metamorphosis because the eyes, nostrils, mouth, etc. move through novel paths to get to the same invariant outcome -- a correct frog face {{cite key="vandenberg:12" text="vandenberg:12"}} {{cite key="pinet:19a" text="pinet:19a"}} {{cite key="pinet:19b" text="pinet:19b"}}. Salamanders whose arms are amputated at the shoulder or wrist regenerate precisely what is needed and then stop when a correct limb is complete. These are just a few examples of a nearly ubiquitous property of morphogenetic systems: anatomical homeostasis toward a specific pattern memory, and the ability to reach that state despite sometimes drastic, unpredictable perturbations. This degree of anatomical control requites fundamentally computational functions by cell collectives: they need to be able to measure the current state (e.g. the length of a limb, configuration of the face, etc.), remember the correct state (represent aspects of the correct target morphology), and execute a kind of means-ends analysis to reduce error by controlling cell proliferation, migration, and differentiation. Trophic reward plays a critical role in such processes: structures or bodies that are functionally insufficient to obtain nutrients and other resources from their environments do not survive.

Consistent with a functional continuity between neural and non-neural dynamics, morphogenesis shares a number of major features with behavior in addition to the reliance on bioelectric networks to implement large-scale coordination. The first is the hardware/software distinction: genomes do not encode final outcomes, they encode the structure of a system with plasticity, context-sensitivity, and the flexibility to produce different outcomes from the exact same hardware. This is why genetically wild-type flatworm cells can generate head structures appropriate to other species when their bioelectric signaling is shifted to different attractors {{cite key="emmons:15" text="emmons:15"}}, why normal skin cells liberated from frogs spontaneously self-assemble into different, motile proto-organisms (``Xenobots'') without any genomic editing {{cite key="kriegman:20" text="kriegman:20"}} {{cite key="blackiston:21" text="blackiston:21"}}, and why embryos with severe genetic defects can be bioelectrically coaxed to normal brain morphogenesis by reinforcing specific voltage patterns {{cite key="pai:18" text="pai:18"}} {{cite key="pai:15" text="pai:15"}}. Developmental bioelectric circuits also feature a kind of re-writable memory. In addition to the default voltage patterns (like the ``electric face'' {{cite key="vandenberg:11" text="vandenberg:11"}} {{cite key="pezzulo:21" text="pezzulo:21"}}), new ones can be written into tissues and maintained by the circuit, such as the two-headed planaria that result in genetically wild-type worms when a different $V_mem$ pattern memory is temporarily incepted into the tissue {{cite key="durant:17" text="durant:17"}} {{cite key="oviedo:10" text="oviedo:10"}}. These two-headed worms continue to regenerate as two-headed in perpetuity (without additional treatment) or can be bioelectrically switched back to one-headed {{cite key="durant:17" text="durant:17"}} {{cite key="durant:19" text="durant:19"}}, illustrating the stable but re-writable aspects of the information in the tissue that guides behavior.

Bioelectric signaling in all tissues, like in nervous systems, integrates information across distance to enable decisions and behavior toward adaptive outcomes in novel circumstances. This basic scheme was already discovered by evolution as far back as the time of bacterial biofilms {{cite key="koshland:83" text="koshland:83"}} {{cite key="prindle:15" text="prindle:15"}}, and is exploited very widely across the web of life from microbes to humans {{cite key="levin:21a" text="levin:21a"}}. Many aspects of cognitive neuroscience have clear parallels in developmental biology {{cite key="pezzulo:15" text="pezzulo:15"}}, suggesting that much of the reasoning in -- above applies not just to nervous systems but in fact to all cells solving problems in various spaces. Indeed, all living systems are deeply hierarchical, exhibiting aspects of basal cognition and decision-making at levels including molecular pathways {{cite key="watson:10" text="watson:10"}} {{cite key="biswas:21" text="biswas:21"}}, physiological problem-solving by cells {{cite key="emmons:19" text="emmons:19"}} {{cite key="jacob:04" text="jacob:04"}}, and tissue and organ memory {{cite key="goel:13" text="goel:13"}} {{cite key="zoghi:04" text="zoghi:04"}} {{cite key="chakra:97" text="chakra:97"}} among others.

## Conclusions and future directions

 

Neurons, networks of neurons, and biological structures generally exchange information with their environments via physical interactions interpretable in terms of measurement (or the gathering of sensory input) and manipulative action. This interpretation of biological activity forms the basis of the active-inference principle {{cite key="friston:10a" text="friston:10a"}} {{cite key="friston:13a" text="friston:13a"}} and has achieved wide currency in the biophysics, evo-devo, and neuroscience communities. We have shown here how to formulate this view of biological activity in the very general yet powerful language of quantum information theory, employing in particular the idea of a QRF as a calibrated measurement, and in the output direction, a calibrated action. These results extend the analysis of QRFs as hierarchical Bayesian systems developed in {{cite key="fg:19b" text="fg:19b"}} {{cite key="fg:20" text="fg:20"}} {{cite key="fg:21" text="fg:21"}} {{cite key="fg:20a" text="fg:20a"}}. They allow us to model processes implemented by neurons and networks of neurons, from the biomolecular pathway scale upward, as hierarchies of QRFs. This representation makes explicit where and how classical information is encoded on successive layers of MBs, enabling models that explicitly comply with energy-budget considerations. Such models require that cells employ quantum coherence as a resource for bulk computation {{cite key="fl:21" text="fl:21"}}. Hence the current framework represents neurons as explicitly quantum devices.

Our goal here has been to develop a framework for building detailed models of specific neuronal cell types in specific environments; these will be pursued in future work. Even at the current abstract level, however, we are able to predict generically that dendritic trees will remodel in the direction of maximal informativeness, with trophic reward as the selection criterion. While this prediction is generally supported by the phenomenology of dendritic remodeling {{cite key="hogan:20" text="hogan:20"}} {{cite key="runge:20" text="runge:20"}}, it is specifically testable by correlating measures of branch level activity and branch level active transport. As branch level remodeling is now known to be involved in neurodegenerative conditions {{cite key="hogan:20" text="hogan:20"}} {{cite key="runge:20" text="runge:20"}}, an understanding of the relations between architecture, computation, and trophic reward at this scale may be useful in ameliorating these conditions.

From a more general perspective, treating neurons in explicitly quantum-theoretic terms introduces new possibilities for mathematical modeling, e.g. with topological field theory as discussed in . Neuroscience and computer science have both benefitted from the abstraction of neurons to sum-threshold units connected in layered ANNs. As interest in and tractable architectures for quantum computing continue to develop, we may expect a comparable, but considerably deeper, connection between biological and artificial computing systems.

## Acknowledgements

ML gratefully acknowledges funding from the Guy Foundation and the Finding Genius Foundation.

## Conflict of interest

The authors declare no competing, financial, or commercial interests in this research.

999

Butz M, W "org "otter F, van Ooyen A. 2009 Activity-dependent structural plasticity. Brain Res. Rev. 60, 287--305.

Carulli, D.; Foscarin, S.; Rossi, F. 2011 Activity-dependent plasticity and gene expression modifications in the adult CNS. Front. Mol. Neurosci. 4, 50.

Hogan, M.K.; Hamilton, G. F.; Horner, P .J. 2020 Neural stimulation and molecular mechanisms of plasticity and regeneration: A review. Front. Cell. Neurosci. 14, 271.

Runge K; Cardoso C; de Chevigne A. 2020 Dendritic spine plasticity: Function and mechanisms. Front. Synaptic Neurosci. 12, 36.

Wittenberg, G. M.; Wang, S. S.-H. 2016. Evolution and scaling of dendrites. In (G. Stuart, N. Spuston and M. H ''auser , eds.) Dendrites. Oxford University Press, Oxford UK.

Guerguiev, J; Lillicrap, T. P., Richards, B. A. 2017. Towards deep learning with segregated dendrites. eLife 6:e22901, 37 pages.

Sardi, S.; Vardi, R.; Goldental, A.; Tugendhaft, Y.; Uzan, H.; Kanter, I. 2018 Dendritic learning as a paradigm shift in brain learning. ACS Chem. Neurosci. 9, 1230--1232.

Blackiston, D.; Shomrat, T.; Levin, M. 2015 The stability of memories during brain remodeling: A perspective. Commun. Integr. Biol. 8, e1073424.

Shomrat, T.; Levin, M. 2013 An automated training paradigm reveals long-term memory in planarians and its persistence through head regeneration. J. Expt. Biol. 216, 3799--3810.

McConnell, J. V. 1967 A Manual of Psychological Experimentation on Planarians. Journal of Biological Psychology (Publisher), Ann Arbour, USA.

Gidon, A.; Zolnik, T.A.; Fidzinski, P.; Bolduan, F.; Papoutsi, A.; Poirazi, P.; Holtkamp, M.; Vida, I.; Larkum, M. E. 2020 Dendritic action potentials and computation in human layer 2/3 cortical neurons. Science 367, 83--87.

McCulloch, W. S.; Pitts, W. 1943 A logical calculus of the ideas immanent in nervous activity. Bull. Math. Biophys 5, 115--133.

Segev, I; London, M. 2000 Untangling dendrites with quantitative models. Science 290, 744--750.

Schuman, C.D.; Potok, T. E.; Patton, R. M.; Birdwell, D.; Dean, M. E.; Rose, G. S.; Plank, J. S. 2017 A survey of neuromorphic computing and neural networks in hardware. Preprint arxiv:1705.06963v1 [cs.NE].

Tang, J.; Yuan, F.; Shen, X.; Wang, Z.; Rao, M.; He. Y.; Sun, Y.; Li, X.; Zhang, W.; Li, Y.; Gao, B.; Qian, H.; Bi, G.; Song, S.; Yang, J.; Wu, H. 2019 Bridging biological and artificial neural networks with emerging neuromorphic devices: Fundamentals, progress, and challenges. Adv. Mater. 31, 1902761.

Fields, C.; Bischof, J.; Levin, M. 2020 Morphological coordination: A common ancestral function unifying neural and non-neural signaling. Physiology (Bethesda) 35, 16--30.

Barrat, A.; Barth 'elemy, M.; Vespignani, A. 2008 Dynamical processes on complex networks. Cambridge University Press, Cambridge UK.

Rubinov, M.; Sporns, O. 2010 Complex network measures of brain connectivity: Uses and interpretations. NeuroImage 52, 1059--1069.

Latham, P.; Dayan, P. 2005 Touch 'e: the feeling of choice. Nature Neuroscience 8(4), 408--409.

Friston, K. J. 2010 The free-energy principle: A unified brain theory? Nature Reviews Neuroscience 11, 127--138.

Friston, K. J. 2013 Life as we know it. Journal of The Royal Society Interface 10, 20130475.

Friston, K. J.; Stephan, K. E. 2007 Free-energy and the brain Synthese 159(3), 417--458

Ramstead, M.J.D.; Friston, K. J.; Hip 'olito, I. 2020 Is the free energy principle a formal theory of semantics? From variational density dynamics to neural and phenotypic representations. Entropy 22, 889.

Friston, K. J. 2019 A free energy principle for a particular physics. Preprint arxiv:1906.10184 [q-bio.NC]. https://arxiv.org/abs/1906.10184

Varshney, L. R.; Chen, B. L.; Paniagua, E.; Hall, D. H.; Chklovskii, D. B. 2011 Structural properties of the Caenorhabditis elegans neuronal network. PLoS Comp. Biol. 7, e1001066.

Herculano-Houzel, S. 2011 Scaling of brain metabolism with a fixed energy budget per neuron: Implications for neuronal activity, plasticity and evolution. PLoS One 6, e17514.

Friston, K.; Levin, M.; Sengupta, B.; Pezzulo, G. 2015 Knowing one’s place: A free-energy approach to pattern
regulation. J. R. Soc. Interface 12, 20141383.

Kuchling, F.; Friston, K.; Georgiev, G.; Levin, M. 2020 Morphogenesis as Bayesian inference: A variational
approach to pattern formation and control in complex biological systems. Phys. Life Rev. 33, 88--108.

Kiebel, S. J., Friston, K, J. 2011 Free energy and dendritic self-organization. Frontiers in Systems Neuroscience 5, 80 (13 pp).

Bastos AM; Usrey WM; Adams RA; Mangun GR; Fries P; Friston KJ. 2012 Canonical microcircuits for predictive coding. Neuron 76, 695--711.

Shipp, S., Adams, R. A., Friston, K. J. (2013). Reflections on agranular architecture: Predictive coding in the motor cortex. Trends in Neuroscience 36, 706–716.

Kanai, R., Komura, Y., Shipp, S., Friston, K. (2015). Cerebral hierarchies: Predictive processing, precision and the pulvinar. Philosophical Transactions of the Royal Society B 370, 20140169.

Adams, R. A., Friston, K. J., Bastos, A. M. (2015). Active inference, predictive coding and cortical architecture. In M. F. Casanova, I. Opris (Eds.), Recent advances in the modular organization of the cortex (pp. 97–121). Berlin: Springer.

Clark A. 2013 Whatever next? Predictive brains, situated agents, and the future of cognitive science. Behav Brain Sci 36, 181--204.

Hohwy J. 2013 The predictive mind. Oxford University Press, Oxford, UK.

Seth AK. 2013 Interoceptive inference, emotion, and the embodied self. Trends Cogn Sci 17(11), 565--573.

Friston KJ, Rigoli F, Ognibene D, Mathys C, FitzGerald T, Pezzulo G. 2015 Active inference and epistemic value. Cognit Neurosci 6, 187--214.

Aharonov, Y.; Kaufherr, T. 1984 Quantum frames of reference. Phys. Rev. D 30, 368--385.

Bartlett, S.D.; Rudolph, T.; Spekkens, R.W. 2007 Reference frames, superselection rules, and quantum information. Rev. Mod. Phys. 79, 555--609.

Fields, C.; Marcian `o, A. 2019 Sharing nonfungible information requires shared nonfungible information. Quant. Rep. 1, 252--259.

Barwise, J.; Seligman, J. 1997 Information Flow: The Logic of Distributed Systems (Cambridge Tracts in Theoretical Computer Science 44). Cambridge University Press, Cambridge, UK.

Fields, C.; Glazebrook, J. F. 2019 A mosaic of Chu spaces and Channel Theory I: Category-theoretic concepts and tools. *J. Expt. Theor. Artif. intell.* 31, 177--213.

Fields, C.; Glazebrook, J. F. 2019 A mosaic of Chu spaces and Channel Theory II: Applications to object identification and mereological complexity. *J. Expt. Theor. Artif. intell.* 31, 237--265.

Fields, C.; Glazebrook, J. F. 2020 Do Process-1 simulations generate the epistemic feelings that drive Process-2 decision making? Cogn. Proc. 21, 533--553.

Fields, C.; Glazebrook, J. F. 2021 Information flow in context-dependent hierarchical Bayesian inference. *J. Expt. Theor. Artif. intell.* in press (doi: 10.1080/0952813X.2020.1836034).

Fields, C.; Marcian `o, A. 2019 Holographic screens are classical information channels. Quant. Rep. 2, 326--336.

Fields, C.; Glazebrook, J. F. 2020 Representing measurement as a thermodynamic symmetry breaking. Symmetry 12, 810.

Fields, C.; Glazebrook, J. F.; Marcian `o, A. 2021 Reference frame induced symmetry breaking on holographic screens. Symmetry 13, 408.

Fields, C; Levin, M. 2020 How do living systems create meaning? Philosophies 5, 36.

Fields, C.; Glazebrook, J. F.; Levin, M. 2021 Minimal physicalism as a scale-free substrate for cognition and consciousness. Neurosci. Cons. 7(2), niab013.

Schr "odinger, E. 1944 What is Life? Cambridge, UK: Cambridge University Press.

Hameroff, S.; Penrose, R. 1996 Orchestrated reduction of quantum coherence in brain microtubules: A model for consciousness Math. Comput. Simul. 40, 453--480. (doi: 10.1016/0378-4754(96)80476-9)

Bordonaro, B.; Ogryzko, V. 2013 Quantum biology at the cellular level -- Elements of the research program. BioSystems 112, 11--30. (doi: 10.1016/j.biosystems.2013.02.008)

Tononi, G.; Koch, C. 2015 Consciousness here, there and everywhere? Philos. Trans. R. Soc. B 215, 216--242.

Georgiev, D.D. 2020 Quantum information theoretic approach to the mind-brain problem. Prog. Biophys. Mol. Biol. 18, 16--32.

Arndt M. T.; Juffmann, T.; Vedral, V. 2009 Quantum physics meets biology. HFSP J. 3, 386--400. (doi: 10.2976/1.3244985)

Lambert, N.; Chen, Y.-N.; Cheng, Y.-C.; Li C.-M.; Chen, G.-Y.; Nori, F. 2012 Quantum biology. Nat. Phys. 9, 10--18. (doi: 10.1038/NPHYS2474)

Melkikh, A. V.; Khrennikov, A. 2015 Nontrivial quantum and quantum-like effects in biosystems: Unsolved questions and paradoxes. Prog. Biophys. Mol. Biol. 119, 137--161. (doi: 10.1016/j.pbiomolbio.2015.07.001)

Marais, A. et al. 2018 The future of quantum biology. J. R. Soc. Interface 15, 20180640. (doi: 10.1098/rsif.2018.0640)

Cao, J. et al. 2020 Quantum biology revisited. Science Adv. 6 eaaz4888 (doi: 10.1126/sciadv.aaz4888)

Brookes J. C. 2017 Quantum effects in biology: Golden rule in enzymes, olfaction, photosynthesis and magnetodetection. Proc. R. Soc. A 473, 20160822.

McFadden J, Al-Khalili J. 2018 The origins of quantum biology. Proc. R. Soc. A 474, 20180674.

Fields, C.; Levin, M. 2021 Metabolic limits on classical information processing by biological cells. BioSystems 209, 104513.

Addazi, A.; Chen, P.; Fabrocini, F.; Fields, C.; Greco, E.; Lulli, M.; Marcian `o, A.; Pasechnik, R. 2021 Generalized holographic principle, gauge invariance and the emergence of gravity `a la Wilczek. Front. Astron. Space Sci. 8, 563450. (doi: 10.3389/fspas.2021.563450)

Landauer, R. 1961 Irreversibility and heat generation in the computing process. IBM J. Res. Dev. 5, 183--195.

Landauer, R. 1999 Information is a physical entity. Physica A 263, 63--67.

Bennett, C.H. 1982 The thermodynamics of computation. Int. J. Theor. Phys. 21, 905–940.

Fuchs, C. A.; Schack, R. 2013 Quantum-Bayesian coherence. Rev. Mod. Phys. 85, 1693--1715.

Mermin, N. D. 2019 Making better sense of quantum mechanics. Rep. Preg. Phys. 82, 012002.

Rovelli, C. 1996 Relational quantum mechanics. Int. J. Mod. Phys. 35, 1637--1678.

Pearl, J. 1988 Probabilistic Reasoning in Intelligent Systems: Networks of Plausible Inference. San Mateo CA: Morgan Kaufmann.

Clark A. 2017 How to knit your own Markov blanket: Resisting the second law with metamorphic minds. In (T. Wetzinger and W. Wiese, eds.) *Philosophy and Predictive Processing* 3, 19pp. Frankfurt am Mainz Mind Group.

Fields, C.; Marcianò, A. 2020 Markov blankets are general physical interaction surfaces. Phys. Life Rev. 33, 109--111.

Bell, J. S. 1964 On the Einstein--Podolsky--Rosen paradox. Physics 1, 195--200.

Emary, C.; Lambert, N.; Nori, F. 2014 Leggett–Garg inequalities. Rep. Prog. Phys. 77, 039501.

Kochen, S.; Specker, E.P. 1967 The problem of hidden variables in quantum mechanics. J. Math. Mech. 17, 59--87.

Mermin, D. 1993 Hidden variables and the two theorems of John Bell. Rev. Mod. Phys. 65, 803--815.

Dzharfarov, E.N.; Kon, M. 2018 On universality of classical probability with contextually labeled random variables.
 J. Math. Psych. 85, 17--24.

Horsman C; Stepney S; Wagner RC; Kendon V. 2014 When does a physical system compute? Proc. R. Soc. A 470, 20140182.

Smith, J. E.; Nair, R. 2005 The architecture of virtual machines. IEEE Comp. 38(5), 32--38.

Barr, M. 1979 *-Autonomous Categories, with an Appendix by Po Hsiang Chu; Lecture Notes in Mathematics 752; Springer: Berlin, Germany.

Pratt, V. 1999 Chu spaces. In School on Category Theory and Applications (Coimbra 1999); Volume 21 of Textos Mat. S 'er. B; University of Coimbra: Coimbra, Portugal, pp. 39--100.

Pratt, V. 1999 Chu spaces from the representational viewpoint. Ann. Pure Appl. Log. 96, 319--333.

Baars, B. J.;Franklin, S. 2003 How conscious experience and working memory interact. Trends in Cognitive Science 7, 166--172.

Dehaene, S.; Naccache, L. 2001 Towards a cognitive neuroscience of consciousness: Basic evidence and a workspace
framework. Cognition 79, 1--37.

Mashour, G. A.;Roelfsema, P.; Changeux, J.-P.; Dehaene, S. 2020 Conscious processing and the Global Neuronal Workspace hypothesis. Neuron 105, 776--798.

Allwein, G.; Moskowitz, I.S.; Chang, L.-W. 2004 A New Framework for Shannon Information Theory. Technical Report A801024 Naval Research Laboratory, Washington, DC, USA, 17p.

Barwise, J. 1997 Information and impossibilities. Notre Dame Journal of Formal Logic 38(4), 488--515.

Cherniak, E. 1991 Bayesian networks without tears. AI Magazine 12(4), 50--63.

Prakash, C.; Fields, C.; Hoffman, D. D.; Prentner, R.; Singh, M. 2020 Fact, fiction, and fitness. Entropy 22, 514.

Fields C, Friston K, Glazebrook JF, Levin M 2021 A free energy principle for generic quantum systems. In review (available as arxiv:2112.15242 [quant-ph]).

Lyon, P. 2015 The cognitive cell: Bacterial behavior reconsidered. Front. Microbiol. 6, 264.

Micali, G.; Endres, R.G. 2016 Bacterial chemotaxis: Information processing, thermodynamics, and behavior.
 Curr. Opin. Microbiol. 30, 8--15.

Levin, M. 2012 Morphogenetic fields in embryogenesis, regeneration, and cancer: Non-local control of complex patterning. Biosystems 109, 243--261.

Levin, M.; Pezzulo, G.; Finkelstein, J. M. 2017 Endogenous bioelectric signaling networks: Exploiting voltage gradients
for control of growth and form. Annu. Rev. Biomed. Eng. 19, 353--387.

Srivastava, P.; Kane, A.; Harrison, C.; Levin, M. 2021 A meta-analysis of bioelectric data in cancer, embryogenesis, and regeneration. Bioelectricity 3, 42--67.

Wuichet, K.; Cantwell, B. J.; Zhulin, I. B. 2010 Evolution and phyletic distribution of two-component signal transduction systems. Curr. Opin. Microbiol. 13, 219--225.

Basieva, I; Khrennikov, A; Ohya, M; Yamato, O. 2011 Quantum-like interference effect in gene expression: glucose-lactose destructive interference. Syst. Synth. Biol. 5, 59--68.

Inada, T; Kimata, K; Aiba, H. 1996 Mechanism responsible for glucose-lactose diauxie in Eschericha coli challenge to the cAMP model. Genes Cell 1, 293--301.

Loh, K. M.; van Amerongen, R.; Nusse, R. 2016 Generating cellular diversity and spatial form: Wnt signaling and the evolution of multicellular animals. Dev. Cell. 38, 643--655.

Kolch, W. 2005 Coordinating ERK/MAPK signaling through scaffolds and inhibitors. Nat. Rev. Mol. Cell Biol. 6, 827--838.

Schwanbeck, R.; Martini, S.; Bernoth, K.; Just, U. 2011 The notch signaling pathway: molecular basis of cell context dependency. Eur Cell Biol 90(6-7), 572--581.

Guo, X.; Wang, X.-F. 2009 Signaling cross-talk between TGF-$$/BMP and other pathways. Cell Res. 19, 71--88.

Hunter, T. 2000 Signaling and beyond. Cell 100, 113--127.

Adamska, M. 2015 Developmental signalling and emergence of animal multicellularity. In: Evolutionary Transitions to Multicellular Life, edited by Ruiz-Trillo I, Nedelcu AM. Dordrecht: Springer, pp. 425--450

Fields, C.; Levin, M. 2018 Multiscale memory and bioelectric error correction in the cytoplasm-cytoskeleton-membrane system. WIRES Syst. Biol. Med. 10, e1410.

Hip 'olito, I; Ramstead, M. J. D.; Convertino, L.; Bhat. A.; Friston, K.; Parr, T. 2021 Markov blankets in the brain. Neuroscience and Biobehavioral Reviews 125, 88--97.

Palacios, E. R.; Razi, A.; Parr, T.; Kirchoff, M.; Friston, K. 2020 On Markov blankets and hierarchical self-organization. J. Theoretical Biology 486, 110089.

Peters, A.; McEwen, B. S.; Friston, K. 2017 Uncertainty and stress: why it causes diseases and how it can be mastered by the brain. Progress in Neurobiology 156, 164--188.

Spruston, N. 2008 Pyramidal neurons: Dendritic structure and synaptic integration. Nat. Rev. Neurosci. 9, 206--221.

Rasia-Filho, A. A.; Guerra, K. T. K.; V 'asquez, C. E.; Dall'Oglio, A.; Reberger, R.; Jung, C. R.; Calcagnotto, M. E. 2021 The subcortical-allocortical-neocortical continuum for the emergence and morphological heterogeneity of pyramidal neurons in the human brain. Front. Synapt. Neurosci. 13, 616607.

Lloyd, S. 2000 Ultimate physical limits to computation. Nature 406, 1047--1054.

Attwell, D.; Laughlin S. B. 2001 An energy budget for signaling in the grey matter of the brain. J. Cereb. Blood Flow Metab. 21, 1133--1145

Sengupta, B.; Stemmler, M. B.; Friston, K. J. 2013 Information and efficiency in the nervous system: A synthesis.
 PLoS Comput Biol 9(7), e1003157.

Georgiev, D; Kolev, S; Cohen, E; Glazebrook, JF. 2020 Computational capacity of pyramidal neurons in the cerebral cortex. Brain Research 1748, 147069.

Deutsch, D. 2002 The structure of the multiverse. Proc. R. Soc. A 458, 2911--2923.

Atiyah, M. 1988 Topological quantum field theory. Pub. Math. IH `ES 68, 175--186.

Marcian `o, A.; Chen, D.; Fabrocini, F.; Fields, C.; Greco, E.; Gresnigt, N.; Jinklub, K.; Lulli, M., Terzidis, K.; Zappala, E. 2021 Deep neural networks as the semi-classical limit of quantum neural networks. Preprint arxiv:2007.00142v2 [cond-mat.diss-nn]. https://arxiv.org/abs/2007.00142

Eyal, G.; Verhoog, M. B.; Testa-Silva, G.; Deitcher, Y.; Benavides-Piccione, R.; DeFelipe, J.; de Kock, C. P.J.; Mansvelder, H. D.; Segev, I. 2018 Human cortical pyramidal neurons:from spines to spikes via models. Front. Cellular Neurosci. 12, 181.

Galloni, A. R.; Laffere, A.; Rancz, E. 2020 Apical length governs computational diversity of layer 5 pyramidal neurons.
 eLife 9, e55761.

Major, G; Larkum, M. E.; Schiller, J. 2013 Active properties of neocortical pyramidal neuron dendrites. Annu. Rev. Neurosci. 36, 1--24.

Shipp, S. 2007 Structure and function of the cerebral cortex. Curr. Biol. 17, R443--R449.

Shipp, S. 2016 Neural elements for predictive coding. Front. Psychol. 7, 1792.

Swanson, L. W.; Lichtman, J. W. 2016 From Cajal to connectome and beyond. Annu. Rev. Neurosci. 39, 197--216.

V 'elez-Fort, M.; Rousseau, C. V.; Niedworok, C. J.; Wickersham, I. R.; Rancz, E. A.; Brown, A. P. Y.; Strom, M.; Margrie, T. W. 2014 The stimulus selectivity and connectivity of Layer Six principal cells reveals cortical microcircuits underlying visual processing. Neuron 83, 1431--1443.

De Nardo, L. A.; Berns, D. C.; DeLoach, K.; Luo, L. 2015 Connectivity of mouse somatosensory and prefrontal cortex examined with trans-synaptic tracing. Nat. Neurosci. 18, 1687--1697.

Harris, K. D.; Shepherd, G. M. G. 2015 The neocortical circuit: Themes and variations. Nat. Neurosci. 18, 170--181.

Mennerick S, Zorumsky CF. 2000 Neural activity and survival in the developing nervous system. Mol. Neurobiol. 22, 41--54.

Faust TE, Gunner G, Schafer DP. 2021 Mechanisms governing activity-dependent synaptic pruning in the developing mammalian CNS. Nature Rev. Neurosci. 22, 657--673.

Deitcher Y.; Eyal G.; Kanari L.; et al. 2007 Comprehensive morpho-electronic analysis shows 2 distinct classes of L2 and L3 pyramidal neurons in human temporal cortex. Cereb. Cortex 27, 5398--5414.

Mohan, H.; Verhoog, M. B.; Doreswamy, K. K.; et al. 2015 Dendritic and axonal architecture of individual pyramidal neurons across layers of adult human neocortex. Cereb. Cortex 25, 4839--4853.

Beaulieu-Laroche, L; Toloza, E. H. S.; van der Goes, M. S. et al. 2018 Enhanced dendritic compartmentalization in human cortical neurons. Cell 175, 643--651.

Nielsen, M. A.; Chuang, I. L. 2000 Quantum Computation and Quantum Information. New York, Cambridge University Press.

Luo, L. 2021 Architectures of neuronal circuits. Science 373, eabg7285.

Johansson, C.; Lansner, A. 2007 Towards cortex sized artificial neural systems. Neural Networks 20, 48--61.

Chen, R.; Cohen, L. G.; Hallett, M. 2002 Nervous system reorganization following injury. Neuroscience 111, 761--773.

Demekas, D.; Parr, T.; Friston, K. J. 2020 An ivestigation of the free energy principle for emotional recognition. Frontiers in Computational Neuroscience 14, 30.

Levin, M. 2019 The computational boundary of a ``self'': Developmental bioelectricity drives multicellularity and scale-free cognition. Front. Psychol. 10, 1688.

Levin, M. 2014 Endogenous bioelectrical networks store non-genetic patterning information during development and regeneration. J. Physiol. 592, 2295--2305.

Levin, M. 2021 Bioelectric signaling: Reprogrammable circuits underlying embryogenesis, regeneration, and cancer. Cell 184, 1971--1989.

Bates, E. 2015 Ion channels in development and cancer. Annu. Rev. Cell. Devel. Biol. 31, 231--247.

Harris, M. P. 2021 Bioelectric signaling as a unique regulator of development and regeneration. Development 148, dev180794.

Mathews, J.; Levin, M. 2018 The body electric 2.0: Recent advances in developmental bioelectricity for regenerative and synthetic bioengineering. Curr. Opin. Biotechnol. 52, 134--144.

Levin, M. 2021 Life, death, and self: Fundamental questions of primitive cognition viewed through the lens of body plasticity and synthetic organisms. Biochem. Biophys. Res. Commun. 564, 114--133.

Vandenberg, L. N.; Adams, D. S.; Levin, M. 2012 Normalized shape and location of perturbed craniofacial structures in the Xenopus tadpole reveal an innate ability to achieve correct morphology. Devel. Dyn. 241, 863--878.

Pinet, K.; McLaughlin, K. A. 2019 Mechanisms of physiological tissue remodeling in animals: Manipulating tissue, organ, and organism morphology. Devel. Biol 451, 134--145.

Pinet, K.; Deolankar, M.; Leung, B.; McLaughlin, K. A. 2019 Adaptive correction of craniofacial defects in pre-metamorphic Xenopus laevis tadpoles involves thyroid hormone-independent tissue remodeling. Development 146, dev175893.

Emmons-Bell, M.; Durant, F.; Hammelman, J.; Bessonov, M.; Volpert, V.; Morokuma, J.; Pinet, K.; Adams, D. S.; Pietak, A.; Lobo, D.; Levin, M. 2015 Gap junctional blockade stochastically induces different species-specific head anatomies in genetically wild-type Girardia dorotocephala flatworms. Int. J. Mol. Sci. 16, 27865--27896.

Kriegman, S.; Blackiston, D.; Levin, M.; Bongard, J. 2020 A scalable pipeline for designing reconfigurable organisms. Proc. Natl. Acad. Sci. USA 117, 1853--1859.

Blackiston, D.; Lederer, E.; Kriegman, S.; Garnier, S.; Bongard, J.; Levin, M. 2021 A cellular platform for the development of synthetic living machines. Sci. Robot. 6, eabf1571.

Pai, V. P.; Pietak, A.; Willocq, V.; Ye, B.; Shi, N.-Q.; Levin, M. 2018 HCN2 Rescues brain defects by enforcing endogenous voltage pre-patterns. Nat. Comms. 9, 998.

Pai, V. P.; Lemire, J. M.; Par 'e, J.-F.; Lin, G.; Chen,Y.; Levin, M. 2015 Endogenous gradients of resting potential instructively pattern embryonic neural tissue via Notch signaling and regulation of proliferation. J. Neurosci 35, 4366--4385.

Vandenberg, L. N.; Morrie, R. D.; Adams, D. S. 2011 V-ATPase-dependent ectodermal voltage and pH regionalization are required for craniofacial morphogenesis. Devel. Dyn. 240, 1889--1904.

Pezzulo, G.; Lapalme, J.; Durant, F.; Levin, M. 2021 Bistability of somatic pattern memories: Stochastic outcomes in bioelectric circuits underlying regeneration. Phil. Proc. R. Soc. B 376, 20190765.

Durant F.; Morokuma, J.; Fields, C.; Williams, K.; Adams, D. S.; Levin, M. 2017 Long-term, stochastic editing of regenerative anatomy via targeting endogenous bioelectric gradients. Biophys. J. 112, 2231--2243.

Oviedo, N. J.; Morokuma, J.; Walentek, P.; Kema, I. P.; Gu, M. B.; Ahn, J.-M.; Hwang, J. S.; Gojobori, T.; Levin, M. 2010 Long-range neural and gap junction protein-mediated cues control polarity during planarian regeneration. Devel. Biol. 339, 188--199.

Durant, F.; Bischof, J.; Fields, C.; Morokuma, J.; LaPalme, J.; Hoi, A.; Levin, M. 2019 The role of early bioelectric signals in the regeneration of planarian anterior/posterior polarity. Biophys. J. 116, 948--961.

Koshland, D. E. 1983 The bacterium as a model neuron. Trends Neurosci 6, 133--137.

Prindle, A.; Liu, J.; Asally, M.; Ly, S.;Garcia-Ojalvo, J.; S "uel, G. M. 2015 Ion channels enable electrical communication in bacterial communities. Nature 527, 59--63.

Pezzulo, G.; Levin, M. 2015 Re-membering the body: Applications of computational neuroscience to the top-down control of regeneration of limbs and other complex organs. Integr. Biol. (Cambridge) 7, 1487--1517.

Watson, R. A.; Buckley, C. L.; Mills, R.; Davies, A. 2010 In Artificial Life Conference XII. (Odense, Denmark, 2010), pp. 194--201.

Biswas, S.; Manicka, S.; Hoel, E.; Levin, M. 2021 Gene regulatory networks exhibit several kinds of memory: Quantification of memory in biological and random transcriptional networks. iScience 24, 102131.

Emmons-Bell, M., Durant, F.; Tung, A.; Pietak, A.; Miller, K.; Kane, A.; Martyniuk, C. J.; Davidian, D.; Morokuma, J.; Levin, M. 2019 Regenerative adaptation to electrochemical perturbation in planaria: A molecular analysis of physiological plasticity. iScience 22, 147--165.

Jacob, E. B.; Aharonov, Y.; Shapira, Y. 2004 Bacteria harnessing complexity. Biofilms 1, 239--263.

Goel, P.; Mehta, A. 2013 Learning theories reveal loss of pancreatic electrical connectivity in diabetes as an adaptive response. PLoS One 8, e70366.

Zoghi, M. 2004 Cardiac memory: Do the heart and the brain remember the same? J. Interv. Card. Electrophysiol. 11, 177--182.

Chakravarthy, S. V.; Ghosh, J. 1997 On Hebbian-like adaptation in heart muscle: A proposal for `cardiac memory'. Biol. Cybern. 76, 207--215.

## Bibliography

- {{cite key="butz:09" text="butz:09"}}  ().
- {{cite key="carulli:11" text="carulli:11"}}  ().
- {{cite key="hogan:20" text="hogan:20"}}  ().
- {{cite key="runge:20" text="runge:20"}}  ().
- {{cite key="wittenberg:16" text="wittenberg:16"}}  ().
- {{cite key="guerguiev:17" text="guerguiev:17"}}  ().
- {{cite key="sardi:18" text="sardi:18"}}  ().
- {{cite key="blackiston:15" text="blackiston:15"}}  ().
- {{cite key="shomrat:13" text="shomrat:13"}}  ().
- {{cite key="mcconnell:67" text="mcconnell:67"}}  ().
- {{cite key="gidon:20" text="gidon:20"}}  ().
- {{cite key="mp:43" text="mp:43"}}  ().
- {{cite key="segev:00" text="segev:00"}}  ().
- {{cite key="schuman:17" text="schuman:17"}}  ().
- {{cite key="tang:19" text="tang:19"}}  ().
- {{cite key="fbl:20" text="fbl:20"}}  ().
- {{cite key="barrat:08" text="barrat:08"}}  ().
- {{cite key="sporns:10" text="sporns:10"}}  ().
- {{cite key="latham:05" text="latham:05"}}  ().
- {{cite key="friston:10a" text="friston:10a"}}  ().
- {{cite key="friston:13a" text="friston:13a"}}  ().
- {{cite key="friston:07a" text="friston:07a"}}  ().
- {{cite key="ramstead:20" text="ramstead:20"}}  ().
- {{cite key="friston:19" text="friston:19"}}  ().
- {{cite key="varshney:11" text="varshney:11"}}  ().
- {{cite key="herculano:11" text="herculano:11"}}  ().
- {{cite key="friston:15" text="friston:15"}}  ().
- {{cite key="kuchling:20" text="kuchling:20"}}  ().
- {{cite key="kiebel:11" text="kiebel:11"}}  ().
- {{cite key="bastos:12" text="bastos:12"}}  ().
- {{cite key="shipp:13" text="shipp:13"}}  ().
- {{cite key="kanai:15" text="kanai:15"}}  ().
- {{cite key="adams:15" text="adams:15"}}  ().
- {{cite key="clark:13" text="clark:13"}}  ().
- {{cite key="hohwy:13" text="hohwy:13"}}  ().
- {{cite key="seth:13" text="seth:13"}}  ().
- {{cite key="friston:15a" text="friston:15a"}}  ().
- {{cite key="aharonov:84" text="aharonov:84"}}  ().
- {{cite key="bartlett:07" text="bartlett:07"}}  ().
- {{cite key="fm:19" text="fm:19"}}  ().
- {{cite key="barwise:97" text="barwise:97"}}  ().
- {{cite key="fg:19a" text="fg:19a"}}  ().
- {{cite key="fg:19b" text="fg:19b"}}  ().
- {{cite key="fg:20" text="fg:20"}}  ().
- {{cite key="fg:21" text="fg:21"}}  ().
- {{cite key="fm:20" text="fm:20"}}  ().
- {{cite key="fg:20a" text="fg:20a"}}  ().
- {{cite key="fgm:21" text="fgm:21"}}  ().
- {{cite key="fl:20" text="fl:20"}}  ().
- {{cite key="fgl:21" text="fgl:21"}}  ().
- {{cite key="schro:44" text="schro:44"}}  ().
- {{cite key="HP:96" text="HP:96"}}  ().
- {{cite key="bord:13" text="bord:13"}}  ().
- {{cite key="tononi:15" text="tononi:15"}}  ().
- {{cite key="georgiev:20" text="georgiev:20"}}  ().
- {{cite key="arndt:09" text="arndt:09"}}  ().
- {{cite key="lambert:12" text="lambert:12"}}  ().
- {{cite key="melkikh:15" text="melkikh:15"}}  ().
- {{cite key="marais:18" text="marais:18"}}  ().
- {{cite key="cao:20" text="cao:20"}}  ().
- {{cite key="brookes:17" text="brookes:17"}}  ().
- {{cite key="mcfadden:18" text="mcfadden:18"}}  ().
- {{cite key="fl:21" text="fl:21"}}  ().
- {{cite key="addazi:21" text="addazi:21"}}  ().
- {{cite key="landauer:61" text="landauer:61"}}  ().
- {{cite key="landauer:99" text="landauer:99"}}  ().
- {{cite key="bennett:82" text="bennett:82"}}  ().
- {{cite key="fuchs:13" text="fuchs:13"}}  ().
- {{cite key="mermin:19" text="mermin:19"}}  ().
- {{cite key="rovelli:96" text="rovelli:96"}}  ().
- {{cite key="pearl:88" text="pearl:88"}}  ().
- {{cite key="clark:17" text="clark:17"}}  ().
- {{cite key="fm:20b" text="fm:20b"}}  ().
- {{cite key="bell:64" text="bell:64"}}  ().
- {{cite key="emary:14" text="emary:14"}}  ().
- {{cite key="kochen:67" text="kochen:67"}}  ().
- {{cite key="mermin:93" text="mermin:93"}}  ().
- {{cite key="dzh:18" text="dzh:18"}}  ().
- {{cite key="horsman:14" text="horsman:14"}}  ().
- {{cite key="smith:05" text="smith:05"}}  ().
- {{cite key="barr:79" text="barr:79"}}  ().
- {{cite key="pratt:99a" text="pratt:99a"}}  ().
- {{cite key="pratt:99b" text="pratt:99b"}}  ().
- {{cite key="baars:03" text="baars:03"}}  ().
- {{cite key="dehaene:01" text="dehaene:01"}}  ().
- {{cite key="mashour:20" text="mashour:20"}}  ().
- {{cite key="allwein:04a" text="allwein:04a"}}  ().
- {{cite key="barwise:97a" text="barwise:97a"}}  ().
- {{cite key="cherniak:91" text="cherniak:91"}}  ().
- {{cite key="prakash:20" text="prakash:20"}}  ().
- {{cite key="ffgl:21" text="ffgl:21"}}  ().
- {{cite key="lyon:15" text="lyon:15"}}  ().
- {{cite key="micali:16" text="micali:16"}}  ().
- {{cite key="levin:12" text="levin:12"}}  ().
- {{cite key="levin:17" text="levin:17"}}  ().
- {{cite key="levin:21a" text="levin:21a"}}  ().
- {{cite key="wuichet:10" text="wuichet:10"}}  ().
- {{cite key="basieva:11" text="basieva:11"}}  ().
- {{cite key="inada:96" text="inada:96"}}  ().
- {{cite key="loh:16" text="loh:16"}}  ().
- {{cite key="kolch:05" text="kolch:05"}}  ().
- {{cite key="schwanbeck:11" text="schwanbeck:11"}}  ().
- {{cite key="guo:09" text="guo:09"}}  ().
- {{cite key="hunter:00" text="hunter:00"}}  ().
- {{cite key="adamska:15" text="adamska:15"}}  ().
- {{cite key="fl:18" text="fl:18"}}  ().
- {{cite key="hipolito:21" text="hipolito:21"}}  ().
- {{cite key="palacios:20" text="palacios:20"}}  ().
- {{cite key="peters:17" text="peters:17"}}  ().
- {{cite key="lloyd:00" text="lloyd:00"}}  ().
- {{cite key="rasia:21" text="rasia:21"}}  ().
- {{cite key="attwell:01" text="attwell:01"}}  ().
- {{cite key="sengupta:13" text="sengupta:13"}}  ().
- {{cite key="georgiev:20a" text="georgiev:20a"}}  ().
- {{cite key="deutsch:02" text="deutsch:02"}}  ().
- {{cite key="atiyah:88" text="atiyah:88"}}  ().
- {{cite key="marciano:21" text="marciano:21"}}  ().
- {{cite key="spruston:08" text="spruston:08"}}  ().
- {{cite key="eyal:18" text="eyal:18"}}  ().
- {{cite key="galloni:20" text="galloni:20"}}  ().
- {{cite key="major:13" text="major:13"}}  ().
- {{cite key="shipp:07" text="shipp:07"}}  ().
- {{cite key="shipp:16" text="shipp:16"}}  ().
- {{cite key="swanson:16" text="swanson:16"}}  ().
- {{cite key="velez-fort:14" text="velez-fort:14"}}  ().
- {{cite key="denardo:15" text="denardo:15"}}  ().
- {{cite key="harris:15" text="harris:15"}}  ().
- {{cite key="mennerick:00" text="mennerick:00"}}  ().
- {{cite key="faust:21" text="faust:21"}}  ().
- {{cite key="deitcher:07" text="deitcher:07"}}  ().
- {{cite key="mohan:15" text="mohan:15"}}  ().
- {{cite key="beaulieu:18" text="beaulieu:18"}}  ().
- {{cite key="nielsen:00" text="nielsen:00"}}  ().
- {{cite key="luo:21" text="luo:21"}}  ().
- {{cite key="johansson:07" text="johansson:07"}}  ().
- {{cite key="chen:02" text="chen:02"}}  ().
- {{cite key="demekas:20" text="demekas:20"}}  ().
- {{cite key="levin:19" text="levin:19"}}  ().
- {{cite key="levin:14" text="levin:14"}}  ().
- {{cite key="levin:21b" text="levin:21b"}}  ().
- {{cite key="bates:15" text="bates:15"}}  ().
- {{cite key="harris:21" text="harris:21"}}  ().
- {{cite key="mathews:18" text="mathews:18"}}  ().
- {{cite key="levin:21c" text="levin:21c"}}  ().
- {{cite key="vandenberg:12" text="vandenberg:12"}}  ().
- {{cite key="pinet:19a" text="pinet:19a"}}  ().
- {{cite key="pinet:19b" text="pinet:19b"}}  ().
- {{cite key="emmons:15" text="emmons:15"}}  ().
- {{cite key="kriegman:20" text="kriegman:20"}}  ().
- {{cite key="blackiston:21" text="blackiston:21"}}  ().
- {{cite key="pai:18" text="pai:18"}}  ().
- {{cite key="pai:15" text="pai:15"}}  ().
- {{cite key="vandenberg:11" text="vandenberg:11"}}  ().
- {{cite key="pezzulo:21" text="pezzulo:21"}}  ().
- {{cite key="durant:17" text="durant:17"}}  ().
- {{cite key="oviedo:10" text="oviedo:10"}}  ().
- {{cite key="durant:19" text="durant:19"}}  ().
- {{cite key="koshland:83" text="koshland:83"}}  ().
- {{cite key="prindle:15" text="prindle:15"}}  ().
- {{cite key="pezzulo:15" text="pezzulo:15"}}  ().
- {{cite key="watson:10" text="watson:10"}}  ().
- {{cite key="biswas:21" text="biswas:21"}}  ().
- {{cite key="emmons:19" text="emmons:19"}}  ().
- {{cite key="jacob:04" text="jacob:04"}}  ().
- {{cite key="goel:13" text="goel:13"}}  ().
- {{cite key="zoghi:04" text="zoghi:04"}}  ().
- {{cite key="chakra:97" text="chakra:97"}}  ().
