---
title: "The Free Energy Principle induces neuromorphic development , Neuromorphic Computing and Engineering , 2: 042002"
year: "2022"
doi: "10.1088/2634-4386/aca7de"
source_format: "latex"
source_path: "levin_archive\papers\2022FieldsTheFreeEnergyPrincipleInducesNeuromorphicDevelopmentNLatex"
quality: "ok"
quality_reasons: ""
---

# The Free Energy Principle induces neuromorphic development , Neuromorphic Computing and Engineering , 2: 042002

## Abstract

We show how any system with morphological degrees of freedom and
locally limited free energy will, under the constraints of the free energy
principle, evolve toward a neuromorphic morphology that supports
hierarchical computations in which each “level” of the hierarchy enacts a
coarse-graining of its inputs, and dually a fine-graining of its outputs. Such
hierarchies occur throughout biology, from the architectures of intracellular
signal transduction pathways to the large-scale organization of perception
and action cycles in the mammalian brain. Formally, the close formal
connections between cone-cocone diagrams (CCCD) as models of quantum
reference frames on the one hand, and between CCCDs and
topological quantum field theories on the other, allow the
representation of such computations in the fully-general quantum-
computational framework of topological quantum neural networks. 

**Keywords:** Bayesian active inference; Generative model; Quantum reference frame; Tomographic measurement; Topological quantum neural network ## Introduction

The quest to understand how collections of cells form nervous systems that
give rise to cognitive capacities has driven research into computational
systems using architectures observed in neural tissues. The fundamentals of neuromorphic computing can be traced back to the work of Mead {{cite key="mead:90" text="mead:90"}}, who pioneered the implementation of very large-scale integration (VLSI) methods. These kinds of functional (neuromimetic) architectures use analog components that mimic neurobiological systems, and were conducive to solving real-world problems with high efficiency and low cost. Hybrid analog-digital systems emulating spiking neurons were also developed as an alternative to purely analog models {{cite key="dff:92" text="dff:92"}}. Since then, neuromorphic computers have evolved to further emulate the computational architectures of neurons and of functional networks of neurons (for recent reviews, see {{cite key="schuman:17" text="schuman:17"}} {{cite key="tang:19" text="tang:19"}}). As living systems, both neurons and networks of neurons implement computation, in part, using morphology; differential delays between signals, for example, can be implemented by dendritic or axonal processes of different lengths and widths. Changes in morphology also contribute to the implementation of learning; for example, growing or regressing dendritic spines facilitates or inhibits synapse formation and hence location-specific interneural communication {{cite key="butz:09" text="butz:09"}} {{cite key="carulli:11" text="carulli:11"}} {{cite key="hogan:20" text="hogan:20"}} {{cite key="runge:20" text="runge:20"}}. Spike-based and structural plasticity together implement memory-write circuits amenable to neuromorphic design {{cite key="indiveri:15" text="indiveri:15"}} (and references therein). At the network scale, activity-dependent pruning during neural development shapes both short- and long-range cortical connectivity {{cite key="shatz:90" text="shatz:90"}} {{cite key="rakic:94" text="rakic:94"}} {{cite key="petanjik:11" text="petanjik:11"}}. Hence from a biological perspective, a key feature of neuromorphic computing is that it is dynamic: changes in morphology implement changes in computation and vice-versa. This is exemplified in applications of hybrid analog/digital VLSI devices implemented as neuromorphic vision sensors that model concept-learning
in relatively simple biological neural networks, such as described in {{cite key="sandin:14" text="sandin:14"}}As reported in {{cite key="sandin:14" text="sandin:14"}}, the common honeybee stands out
as an exemplar having remarkable capabilities for conceptualizing and categorizing (the bees having $ 10^6$ neurons compared to $ 10^11$ neurons in the human brain); in particular, their ability to distinguish between ``odd'' and ``even'' numeric quantities {{cite key="howard:22" text="howard:22"}}..

Neuromorphic computing, foregrounds a separation of temporal scales
implicit in natural computation; namely, the distinction between fast
inference and slow learning; sometimes considered in the light of ``dynamics
on structure'' {{cite key="aertsen:89" text="aertsen:89"}}. However, on the neuromorphic view, structure itself is dynamic, inheriting from fast inference (e.g., activity-dependent plasticity)
and scafolding inference (e.g., cortical hierarchies and other aspects of
functional brain architectures that rest upon synaptic connections) {{cite key="parr:20" text="parr:20"}}. The use of morphology as a computing resource is not, moreover, unique to neurons. It is an ancient biological strategy, employed by plants, fungi, ameboid cells of diverse lineages, and even microbial biofilms {{cite key="nakagaki:00" text="nakagaki:00"}} {{cite key="blackison:08" text="blackison:08"}} {{cite key="baluska:10" text="baluska:10"}} {{cite key="stal:12" text="stal:12"}} {{cite key="vandenberg:12" text="vandenberg:12"}} {{cite key="muller:17" text="muller:17"}} {{cite key="yokawa:18" text="yokawa:18"}} {{cite key="murugan:21" text="murugan:21"}}. All of these systems could, therefore, be considered ``neuromorphic'' computers.

Here, we review and extend previous theoretical work suggesting that any system capable of employing morphology as a computational resource will, if given a sufficiently informative environment but locally-limited free energy, develop a ``neuron-like'' morphology. We show, in particular, that this outcome can be expected on the basis of the Free Energy Principle (FEP, {{cite key="friston:10a" text="friston:10a"}} {{cite key="friston:13a" text="friston:13a"}} {{cite key="friston:19" text="friston:19"}}) applied to systems with morphological degrees of freedom but locally-limited free energy. Locally-limited free energy restricts local measurements to a few degrees of freedom. Predictive power in this case is maximized if the environment is addressed tomographically. Morphological plasticity is a key enabler of -- and when suitably abstracted a requirement for -- tomographic measurements. As the FEP is completely scale-free, this result applies at any spatiotemporal scale, and is indeed confirmed by systems from the $$m scale of intracellular signaling pathways to the planetary scale of the internet. We suggest on this basis that morphological plasticity, even if merely simulated, is an important resource for neuromorphic computing.

In what follows, we first review, in , the basic ideas underlying the FEP, including the definition of variational free energy (VFE) and its interpretation as Bayesian surprisal, and the key concept of a Markov blanket (MB, {{cite key="pearl:88" text="pearl:88"}} {{cite key="clark:17" text="clark:17"}}) separating a time-persistent system from its environment. We show in how defining the MB of a system defines its environment, and consider the thermodynamics of the MB. We note a critical difference between current artificial computing systems and organisms: the rigid segregation in the former between free-energy exchange with the environment (via a power supply and heat exchangers) and data exchange with the environment (via I/O interfaces or APIs). We then consider MBs as measurement surfaces with locally-limited free energy resources in , and show how morphological degrees of freedom enable varying the correlations between measurement sites in nonuniform environments. This enables us to consider, in , how the FEP drives morphologically-plastic systems -- with locally-limited free energy resources -- to measure the environment's state tomographically, using measurements made at different locations to reconstruct a best predictive model of the state. We provide a fully-general physical model of this process in , employing the formalism of topological quantum neural networks (TQNNs, {{cite key="marciano:21" text="marciano:21"}}). This shows that TQNNs provide general models of neuromorphic systems. We conclude with implications, predictions, and next steps in .

## The FEP as a general physical principle

 

Since its application to brain function {{cite key="friston:05" text="friston:05"}} {{cite key="friston:06" text="friston:06"}} {{cite key="friston:07" text="friston:07"}} {{cite key="friston:10a" text="friston:10a"}}, the variational Free Energy Principle (FEP) has been extended into an explanatory framework for living systems at all scales {{cite key="friston:13a" text="friston:13a"}} {{cite key="friston:17" text="friston:17"}} {{cite key="ramstead:18" text="ramstead:18"}} {{cite key="ramstead:19" text="ramstead:19"}} {{cite key="kuchling:20" text="kuchling:20"}}. When formulated as a general principle of classical physics, it characterizes the behavior of all random dynamical systems that remain measurable, and hence identifiable as distinct, persistent entities, over macroscopic times {{cite key="friston:19" text="friston:19"}}. To summarize, it is shown in {{cite key="friston:19" text="friston:19"}} that any system that has a non-equilibrium steady state (NESS) solution to its density dynamics i) possesses an internal dynamics that is conditionally independent of the dynamics of its environment, and ii) will continuously ``self-evidence'' by returning its state to (the vicinity of) its NESS. Condition i) can be thought of as a precondition for any system to have a ``state'' that is clearly distinct from the state of its environment; it is effectively the requirement that system and environment are weakly coupled. Given weak coupling and local interactions, the joint system--environment state space can be partitioned into internal (i.e., system), external (i.e., environment) and intermediary MB states. The MB states can, in turn, be partitioned into sensory states that mediate the influence of external states on internal states and active states that mediate the influence of internal states on external states. In the language of perceptual psychology, the MB functions as an ``interface'' {{cite key="hoffman:15" text="hoffman:15"}} that encodes perceptions and actions. It is worth emphasizing that the MB states are elements of the joint system-environment state space; while the MB states are embedded in a physically-continuous spatial boundary in canonical examples such as biological cells, this is not a requirement in general. With this partitioning, Condition ii) then requires that the system behaves so as to preserve the functional integrity of its MB, i.e. that its dynamics does not diverge following a perturbation. The FEP is the statement that any measurable, i.e. bounded and macroscopically persistent, system will behave so as to satisfy these requirements.

More formally, the FEP is a variational or least-action principle stating that a system enclosed by an MB, and therefore having internal states $(t)$ that are conditionally independent of the states $(t)$ of its environment, will evolve in a way that tends to minimize a variational free energy (VFE) that is an upper bound on (Bayesian) surprisal. This free energy is effectively the divergence between the variational density encoded by internal states and the density over external states conditioned on the MB states. If $$ is a ``particular'' state $ = (b, )$, where $b(t)$ is the state of the MB, the VFE $F()$ can be written ,

 

F( ) & = _q( )[ q_ ( )- p(, b)]_ & =_q[- p(b| )- p( )]_ ! ! ! !-_q[- q_ ()]_ & =D_KL[q_ ( )|p( )]_-_q[ p(b| )]_ & =D_KL[q_ ( )||p( |b)]__ - p(b)

The VFE functional $F()$ is an upper bound on surprisal (a.k.a. self-information) $() = - P() = - p(b)$ because the Kullback-Leibler divergence term ($D_KL$) is always non-negative. This KL divergence is between the density over external states $$, given the MB state $b$, and a variational density $Q_ ( )$ over external states parameterized by the internal state $$. If we view the internal state $$ as encoding a posterior over the external state $$, minimizing VFE is, effectively, minimizing a prediction error, under a generative model supplied by the NESS density. In this treatment, the NESS density becomes a probabilistic specification of the relationship between external or environmental states and particular (i.e. ``self'') states. We can interpret the internal and active states in terms of active inference, i.e. a Bayesian mechanics {{cite key="ramstead:22" text="ramstead:22"}}, in which their expected flow can be read as perception and action, respectively. In other words, active inference is a process of Bayesian belief updating that incorporates active exploration of the environment. It is one way of reading a generalized synchrony between two random dynamical systems that are coupled via a Markov blanket.

We have recently reformulated the FEP within a scale-free, spacetime background-free quantum information theory {{cite key="ffgl:21" text="ffgl:21"}}. In this formulation, the MB is implemented by a decompositional boundary in the joint system-environment Hilbert space that functions as a holographic screen, a topological generalization {{cite key="fm:20" text="fm:20"}} {{cite key="addazi:21" text="addazi:21"}} of the original geometric construction {{cite key="hooft:83" text="hooft:83"}} {{cite key="susskind:95" text="susskind:95"}} {{cite key="bousso:02" text="bousso:02"}}. The criterion of conditional independence is implemented by the quantum-theoretic notion of joint-state separability, i.e. absence of entanglement across the holographic screen. The action of the internal system dynamics implements a quantum computation, which can be decomposed as a hierarchy of quantum reference frames (QRFs, {{cite key="aharonov:84" text="aharonov:84"}} {{cite key="bartlett:07" text="bartlett:07"}}). Decomposition into QRFs has the advantage of assigning an explicit semantics, interpretable as a system of units of measurement, to each ``thread'' of the computation. Each QRF can, in turn, be given a functional specification as a category-theoretic structure, a ``cone-cocone diagram'' (CCCD) of Barwise-Seligman {{cite key="barwise:97" text="barwise:97"}} classifiers. Such CCCDs specify semantically-interpreted information flows within distributed systems (reviewed in {{cite key="fg:19a" text="fg:19a"}} {{cite key="fgm:22" text="fgm:22"}}). In informational/logical terms a CCCD specifies ``measurement'' and ``preparation'' as dual memory read/write operations. We have employed this representation to characterize neurons as hierarchical measurement devices {{cite key="fgl:22" text="fgl:22"}} as discussed further in below. Didactically, this allows one to think of perception and action in terms of
measurement (read) and preparation (write) operators that stand in for
answers (outputs) and questions (inputs), about or from the environment as discussed below.

In either classical or quantum formulations, the FEP provides a generic theory of self-organization for physical systems with sufficient dynamical stability to be identified over time and subjected to multiple measurements, i.e. systems that can be considered ``things'' that are distinct from their surrounding environments (see especially the discussion of this point in {{cite key="friston:19" text="friston:19"}}). The MB of any such ``thing'' underwrites its conditional independence -- between its internal states and the external states of its environment -- by localizing and thereby restricting information exchange between them. Hence the FEP provides a generic characterization of physical interaction as information exchange, and a generic characterization of internal system dynamics as (Bayesian) inference {{cite key="friston:19" text="friston:19"}} {{cite key="ramstead:22" text="ramstead:22"}} {{cite key="ffgl:21" text="ffgl:21"}}.

This reading of self organisation -- sometimes referred to as self evidencing {{cite key="hohwy:16" text="hohwy:16"}} -- rests, in a foundational way, on the notion of a generative model. Technically, this generative model can be associated with the NESS density over the particular partition of systemic states described above. This density can be factorized into a likelihood (the density over particular states, given their causes; i.e., external states beyond the MB) and a prior density over particular states that are characteristic of the particle or ‘thing’ in question. The states constitute the attracting set that underwrites the NESS solution to density dynamics. In short, if there exists a MB -- defined in terms of conditional dependencies under a NESS density -- then there is a lawful description of systemic dynamics that can be cast as gradient flow on a free energy functional of a generative model. Teleologically, the generative model specifies the states to which self-organization (i.e., evidencing) are attracted; namely, the characteristic or preferred states of the ``thing'' in question. The role of a generative model will be foregrounded in what follows; simply because the structure of a generative model underwrites the dynamics and message-passing we associate with self organization.

## Defining the MB defines the environment

 

### Informative versus uninformative sectors

The partitioning of ``everything'' into ``system'' and ``environment'' (where in Eq. the MB is considered part of the system) built into the FEP formalism has the immediate consequence that every system, by definition, interacts with exactly one other system, its environment. The formalism is, moreover, completely symmetric: the system maintains a well-defined, conditionally-independent state if and only if its environment does as well. We can, indeed, think of system and environment as comprising a generative adversarial network (GAN), with each side adapting, as its resources allow, to the other's actions {{cite key="kfl:22" text="kfl:22"}}. This symmetry is particularly manifest in the quantum formalism, which is a completely general representation of two systems (i.e. components of a bipartite Hilbert-space decomposition) open to interaction exclusively with each other.

This exclusive coupling of system to environment has two consequences, both of which have been explored more explicitly within the quantum formalism {{cite key="ffgl:21" text="ffgl:21"}}; see also {{cite key="fm:20" text="fm:20"}} {{cite key="fg:20a" text="fg:20a"}} {{cite key="fgm:21" text="fgm:21"}} for further discussion. First, all (thermodynamic) free energy acquired by the system from, and all waste heat dissipated by the system to, its environment must traverse the MB. The MB (or in the quantum formulation, the holographic screen $$), is thus partitioned into ``informative'' (or ``observed'') and ``uninformative'' (or ``unobserved'') sectors as shown in Fig. . The function of the uninformative sector is purely thermodynamic; formally, it exchanges the free energy required to support irreversible classical computation {{cite key="landauer:61" text="landauer:61"}} {{cite key="landauer:99" text="landauer:99"}} {{cite key="bennett:82" text="bennett:82"}}.

The second consequence of the system--environment decomposition is that the system of interest $S$ has no access to the decompositional, or in quantum terms entanglement, structure of its environment $E$. Any `objects'' detected by $S$ in $E$ are in fact sectors of mutually correlated components of the state of the MB, or in the quantum formulation, sectors of mutually correlated bits encoded on the screen $$ {{cite key="ffgl:21" text="ffgl:21"}} {{cite key="fm:20" text="fm:20"}} {{cite key="fg:20a" text="fg:20a"}} {{cite key="fgm:21" text="fgm:21"}}. The informative sector of the MB can, therefore, be thought of as implementing an applications programming interface (API) between $S$ and $E$. Read and write operations to this API are implemented by the internal dynamics of $S$ (respectively, $E$). In the quantum formulation, these are implemented by QRFs that effectively define the ``data structures'' encoded on each face of $$.

### Learning is learning a message-passing structure

 

On the classical view of the Bayesian mechanics entailed by the FEP, the minimization of VFE can be usefully considered at different timescales. For example, optimizing the states or activities of a biological or artificial neural network (BNN or ANN) is distinct from optimizing the connections or weights; which is distinct from optimising the structure of the neural network per se. These three aspects of VFE minimization map neatly to the distinction between inference, learning and model selection (a.k.a., structure learning), respectively. We start with this observation because, to anticipate the discussion in below, the structure just is the computational architecture in question and thereby specifies the nature of the message-passing entailed by inference and learning. Morphology in three-dimensional (3d) physical space is an implementation resource for computational architecture, as 3d layout in VLSI exemplifies.

On this view, the structure or morphology of any ``thing'' is subject to the same imperatives as the message-passing; namely to maximize morphological or model evidence (or minimize the associated VFE bound). This can be cast as structure learning in radical constructivism {{cite key="tenenbaum:11" text="tenenbaum:11"}} {{cite key="salakhutdinov:13" text="salakhutdinov:13"}} {{cite key="tervo:16" text="tervo:16"}} or Bayesian model selection in statistics {{cite key="friston:11" text="friston:11"}}. The implication here is that any morphology must be a ‘good’ model of how its sensory states are caused by external states. This is just an expression of the good regulator theorem from early formulations of self organization in cybernetics {{cite key="conant:70" text="conant:70"}} {{cite key="seth:14" text="seth:14"}}. In other words, statistical correlations beyond the MB must be installed in the generative model, in terms of sparse coupling (i.e., message-passing) among internal states (which themselves are ``things'' equipped with MBs). So what kind of structures, architectures or morphology might one expect to find in things that are good models of their external milieu?

If morphology maximizes model evidence, then the models implicit in any morphology should comply with Occam's principle -- or Jaynes maximum entropy principle {{cite key="jaynes:57" text="jaynes:57"}} {{cite key="sakthivadivel:22" text="sakthivadivel:22"}} -- in virtue of having minimal complexity. This follows from the fact that log evidence (i.e., negative surprisal) is accuracy minus complexity. Equation shows that complexity is the degree of belief updating incurred by message-passing. Technically, complexity is the KL divergence between posterior and prior, before and after belief updating. In short, a ``good'' model is that which provides an accurate account but is as simple as possible. In turn, this requires the right kind of ``coarse graining'' or compression {{cite key="schmidhuber:10" text="schmidhuber:10"}}, to provide an accurate explanation for impressions on the sensory part of the holographic screen implemented by the MB. So, what kind of coarse graining might emerge in a universe that features probabilistic structure?

This explanation can only be in terms of ``things'' and their lawful relationships as described below. At this point, one can conjecture that things -- and the (space-time) background that describes their relationships in
a parsimonious fashion -- would feature in the structure of generative models or morphology. This is evinced in a compelling way by neuroanatomy, which speaks to a distinction between ``what'', ``where'' and ``when'' in carving the sensorium at its joints. For example, one of the most celebrated aspects of brain connectivity is the separation of dorsal and ventral streams that are thought to encode ``where'' and ``what'' attributes of visual objects, respectively {{cite key="ungerleider:94" text="ungerleider:94"}}. The argument here is that knowing ``what'' something is does not tell you where it is and vice versa. This statistical independence translates into a morphological separation between the dorsal and ventral streams. This separation minimizes complexity and thereby maximizes the efficiency of (variational) measure-message passing and belief updating in terms of statistical, algorithmic and thermodynamic complexity costs {{cite key="winn:05" text="winn:05"}} {{cite key="friston:17" text="friston:17"}}. Similar arguments can be made for a separation of ``what'' and ``when'' {{cite key="friston:16" text="friston:16"}}; in the sense that knowing ``what'' something is does not tell you ``when'' it was ``there''.

This kind of coarse graining (c.f., carving nature at its joints) is ubiquitous in statistics and physics, where it emerges in the guise of mean field approximations; namely, factorizing a probability density into conditionally independent factors {{cite key="parr:20" text="parr:20"}} {{cite key="yedida:05" text="yedida:05"}} {{cite key="dauwels:07" text="dauwels:07"}} {{cite key="zhang:18" text="zhang:18"}} {{cite key="parr:19" text="parr:19"}}. Indeed, variational free energy and message passing are defined under a mean field approximation to a posterior density {{cite key="winn:05" text="winn:05"}} {{cite key="beal:03" text="beal:03"}}. Another important structural or morphological feature of ‘good’ generative models is their deep or hierarchical structure, with an implicit separation of scales in the genesis of -- or explanation for -- sensory impressions.

The common theme here is a morphology underwritten by the sparsity or absence of message-passing on some factor graph. This foregrounds the imperatives for shielding or sequestering various internal states from other internal states, which brings us back to MBs; however, these are internal MBs that define an internal morphology or message-passing structure. One might conjecture that much of biological self-organization is concerned with isolation and shielding, as a necessary part of internal autopoiesis (e.g., the role of enzymes and catalysts, gap junctions, and many other highly controllable mechanisms for setting up signaling paths and boundaries {{cite key="mathews:17" text="mathews:17"}} {{cite key="yamashita:18" text="yamashita:18"}} {{cite key="naphade:15" text="naphade:15"}} {{cite key="wang:10" text="wang:10"}}. This occurs at all scales, from subcellular organelles that partition
biophysical and chemical reactions to nascent organ compartment
boundaries, to the dynamics that guide which members of a swarm pass
messages to which others {{cite key="turner:11" text="turner:11"}} {{cite key="deisboeck:09" text="deisboeck:09"}} {{cite key="couzin:09" text="couzin:09"}} {{cite key="shapiro:95" text="shapiro:95"}} {{cite key="shapiro:98" text="shapiro:98"}}.

In this respect, morphogenetic self-organization, seen as a pattern formation, requires each individual cell (and/or its progeny) to occupy its own place in the final morphology, and autopoietic self-assembly results only when each cell successfully detects local patterning signals as predicted by its own generative model {{cite key="kuchling:20" text="kuchling:20"}} {{cite key="friston:15" text="friston:15"}}. Morphological development thus implies a pre-determined patterning to which a cell ensemble converges -- the so-called Target Morphology {{cite key="pezzulo:15" text="pezzulo:15"}} {{cite key="pezzulo:16" text="pezzulo:16"}} {{cite key="pezzulo:15" text="pezzulo:15"}}. Note that this is an essentially classical statement; it assumes the existence of effectively-classical boundaries and hence distinctions between cells. If each cell minimizes VFE then it infers its correct location and its function within the ensemble {{cite key="kuchling:20" text="kuchling:20"}} {{cite key="friston:15" text="friston:15"}} {{cite key="palacios:20" text="palacios:20"}}. Examples in the case of neurons include assortative neuronal migration towards groups with very close or identical node degrees {{cite key="barrat:08" text="barrat:08"}} {{cite key="sporns:10" text="sporns:10"}} and amalgamation of groups with a common stimulus, following which they `cast a vote' to decide on how to proceed collectively {{cite key="latham:05" text="latham:05"}}. More generally, the Good Regulator Theorem again applies when each cell, by evidencing its own existence, can vouch inferentially for the same model as the one of the local group in which it is accommodated. In this way, the cell contributes to the eventual release of effective signaling by the ensemble to other formations. This is a basis for a theoretical framework of autopoiesis expressed in terms of VFE minimization, and hence active inference {{cite key="friston:15" text="friston:15"}}.

A final consideration -- afforded by the classical FEP -- is that the same Bayesian mechanics must apply in a scale-free fashion {{cite key="friston:19" text="friston:19"}} {{cite key="palacios:20" text="palacios:20"}} {{cite key="parr:20a" text="parr:20a"}} {{cite key="dacosta:21" text="dacosta:21"}}. In other words, Markov blankets of Markov blankets (i.e., things composed of things) must evince the same kind of message-passing. For example, the intracellular components of a single cell must have the right morphology to maintain the cell's MB (e.g., a cell surface). Similarly, the ensemble of cells that constitute a multicellular structure must be so structured to maintain the MB of the tissue or organ in question (e.g., a somatic cell on its endothelial surface) {{cite key="fgl:21" text="fgl:21"}} {{cite key="levin:19" text="levin:19"}}. In a similar vein, this implies that the message-passing between Markov blankets (e.g., cells and organs through to conspecifics and cultures) must (look from the outside as if they) comply with the same free energy minimizing imperatives. This translates into efficient communication at the level of intracellular communication, through to languages with minimal algorithmic complexity. In short, message-passing between ‘things’ should incur the minimum amount of belief updating, while communicating as accurately as possible. In what follows, we will see these themes re-emerge, both in terms of biological intelligence and quantum information theory. The semi-classical limit of a TQNN model, in particular, constructs generalizations with the shortest possible trajectories and the maximum topological information as discussed in .

### Object identification by QRFs

From the perspective of an observer $S$, ``things'' are located in the environment $E$. As is obvious from the definition of an MB, however, $S$ cannot ``see'' $E$; $S$ can only detect encodings on its MB $$. A ``thing'' for $S$ is, therefore, a cluster of bits on $$ with high mutual information and hence high joint predictability. Recognizing a ``thing'' -- determining that some bits have high mutual information -- requires multiple measurements. In particular, any ``thing'' $X$ can be considered to have two components, a ``reference'' component $R$ that maintains a constant (up to measurement resolution and relevant coarse-graining) state (or state density or expectation value), and a ``pointer'' component $P$ with a time-varying state that $S$ considers ``the state of interest of $X$ {{cite key="ffgl:21" text="ffgl:21"}} {{cite key="fm:20" text="fm:20"}} {{cite key="fg:20a" text="fg:20a"}} {{cite key="fgm:21" text="fgm:21"}}. Ordinary items of laboratory apparatus provide a canonical example, as shown in Fig. ; one can only identify a voltmeter or an oscilloscope if most of their state variables -- size, shape, brand name, etc. -- remain fixed while the ``pointer'' variables vary to indicate some measured value {{cite key="fields:18" text="fields:18"}}.

Measurements of the states of $R$ and $P$ can, without loss of generality, be regarded as implemented by QRFs {{cite key="ffgl:21" text="ffgl:21"}} {{cite key="fm:20" text="fm:20"}} {{cite key="fg:20a" text="fg:20a"}} {{cite key="fgm:21" text="fgm:21"}}. A QRF is simply a physical system with which a measurement is enacted; such a system is a quantum reference frame because, being physical, it must at some suitable scale be regarded as a quantum system, and at that scale it encodes unmeasurable, and hence unencodable or ``nonfungible'' {{cite key="bartlett:07" text="bartlett:07"}} quantum phase information. Such systems are intrinsically semantic: they report not just values, but also units of measurement that render such values mutually comparable. Even a non-standardized QRF such as the length of one's arm defines a unit of measurement, although an idiosyncratic one. Hence repeated observations, which must determine at minimum the state of $R$ and are therefore measurements, are intrinsically semantic: they are actions on the world that yield mutually-comparable, and hence actionable observational outcomes.

In a quantum theoretic formulation, measurement and its dual, state preparation, have the same formal representation; a ``preparation'' process is just a measurement reversed in time. A QRF is, therefore, a preparation device as well as a measurement device: one can prepare a 0.75 m board with a meter stick, just as one can measure a 0.75 m board. Preparation is an action on the environment; preparation and measurement together constitute interaction. Indeed any physical interaction can be considered a sequence of alternating preparation and measurement steps, as shown in detail in {{cite key="ffgl:21" text="ffgl:21"}}. This duality is preserved in the classical formulation, but remains implicit (i.e., perception as time-reversed action and vice versa). As we have pointed out, the dual character of preparation and measurement as enacted by QRFs allows their representation, in full generality, by category-theoretic structures; namely, the CCCDs of classifiers in {{cite key="barwise:97" text="barwise:97"}}, as constructed in {{cite key="fg:19a" text="fg:19a"}} {{cite key="fgm:22" text="fgm:22"}}. This representation has been extensively applied in computer science as reviewed in {{cite key="fg:19a" text="fg:19a"}}; we prove its generality in the present setting in {{cite key="fgm:22" text="fgm:22"}}, to which we refer for formal definitions and details. Such structures have the form:

@C=6pc_1 _g_12^g_21 & _2 _g_23^g_32 & _k & ^h_1 ^h_2 _h_k& _1 ^f_1 _g_12^g_21 & _2 _f_2 _g_23^g_32 & _k _f_k

where the $_i$ are Barwise-Seligman classifiers and $$, also a classifier, is the category-theoretic limit of the outgoing maps $h_i$ and the colimit of the incoming maps $f_i$. The diagram shown in Eq. is required to commute, i.e. all directed sequences of maps from any node to any other node are equivalent. The construction developed in {{cite key="fgm:22" text="fgm:22"}} further places these diagrams within the context of general graph (e.g. ANN) networks; in particular, the form of Diagram clearly suggests a variational auto-encoder (VAE).

Structures of the form of Diagram , provided that they all mutually commute, can be assembled into hierarchies of the form:

 

 at (0,0) $_1$;
 at (-2,-2) $_11$;
 at (-0.7,-2) $_21$;
 at (0.6,-2) $$;
 at (2,-2) $_m1$;
 [thick, ->] (-1.7,-2) -- (-1.1,-2);
 [thick, ->] (-0.4,-2) -- (0.2,-2);
 [thick, ->] (0.9,-2) -- (1.5,-2);
 at (-1.6,-1) $f_11$;
 at (0,-1) $f_21$;
 at (1.5,-1) $f_m1$;
 [thick, ->] (-1.9,-1.7) -- (-0.3,-0.2);
 [thick, ->] (-0.7,-1.7) -- (-0.1,-0.2);
 [thick, ->] (1.6,-1.7) -- (0,-0.2);
 at (5.5,0) $_2$;
 at (3.5,-2) $_12$;
 at (4.8,-2) $_22$;
 at (6.1,-2) $$;
 at (7.5,-2) $_m2$;
 [thick, ->] (3.8,-2) -- (4.4,-2);
 [thick, ->] (5.1,-2) -- (5.7,-2);
 [thick, ->] (6.4,-2) -- (7,-2);
 at (3.9,-1) $f_12$;
 at (5.5,-1) $f_22$;
 at (7,-1) $f_m2$;
 [thick, ->] (3.6,-1.7) -- (5.2,-0.2);
 [thick, ->] (4.8,-1.7) -- (5.4,-0.2);
 [thick, ->] (7.1,-1.7) -- (5.5,-0.2);
 at (9,-1) $$;
 at (12,0) $_m$;
 at (10,-2) $_1m$;
 at (11.3,-2) $_2m$;
 at (12.6,-2) $$;
 at (14,-2) $_mm$;
 [thick, ->] (10.3,-2) -- (10.9,-2);
 [thick, ->] (11.6,-2) -- (12.2,-2);
 [thick, ->] (12.9,-2) -- (13.5,-2);
 at (10.4,-1) $f_1m$;
 at (12,-1) $f_2m$;
 at (13.5,-1) $f_mm$;
 [thick, ->] (10.1,-1.7) -- (11.7,-0.2);
 [thick, ->] (11.3,-1.7) -- (11.9,-0.2);
 [thick, ->] (13.6,-1.7) -- (12,-0.2);
 at (6,2) $$;
 [thick, ->] (0.2,0.2) -- (5.8,1.9);
 [thick, ->] (5.4,0.3) -- (6,1.8);
 [thick, ->] (11.6,0.2) -- (6.2,1.9);
 at (7.5,1) $$;
 at (1.8,1) $_1$;
 at (5.2,1) $_2$;
 at (10.5,1) $_m$;

where here we have suppressed the outgoing arrows for ease of illustration. Such diagrams represent simultaneous actions by multiple QRFs, or alternatively, the construction of a functionally more complex QRF from simpler QRFs. Failure of commutativity prevents such assembly, and can be interpreted as indicating quantum (or ``true'') contextuality; we do not pursue this here, but refer to {{cite key="ffgl:21" text="ffgl:21"}} {{cite key="fg:21" text="fg:21"}} for extensive discussion.

Diagram clearly resembles a dendritic tree. It is this generic functional form that allows the representation of neurons as hierarchies of QRFs {{cite key="fgl:22" text="fgl:22"}}. We will show in what follows that ``neuromorphic'' structures of this form follow as a consequence of the FEP whenever two conditions are met: the existence of morphological degrees of freedom and the constraint of locally-limited (thermodynamic) free energy. Before proceeding to show this, we briefly consider two examples.

### The environment in practice: ANNs and neurons

 

The idea that any system interacts with ``its environment'' as a whole follows immediately from the concept of an MB or a holographic screen, which renders the environment a ``black box'' of indeterminate internal structure {{cite key="ashby:56" text="ashby:56"}} {{cite key="moore:56" text="moore:56"}}. This is counter-intuitive, as we tend to regard our own interactions as interactions with specific, identified objects. In fact, our interactions are with, or more properly via, QRF-identified sectors of our MBs as described above. To see this in a simpler case, it is useful to consider the ``environments'' of two relevant systems, a node in a conventional ANN and a biological neuron.

It is commonplace to think of an ANN as interacting with training and test sets of, for example, images that have a spatial (here 2d) structure. This, however, is an anthropomorphism; the ANN in fact interacts with sets of finitely-encoded and therefore rational numbers. We can consider a node in a layered, feedforward ANN to have the following structure:

 

 [thick] (0,0) circle [radius=0.7];
 [thick] (-0.3,-0.3) to [out=0,in=180] (0.3,0.3);
 [thick, ->] (0.8,0) -- (1.5,0);
 at (1.8,0) $o$;
 [thick, ->] (-3,1.5) -- (-0.8,0.2);
 [thick, ->] (-3,1) -- (-0.8,0.1);
 at (-2,0.2) $$;
 at (-2,0) $$;
 at (-2,-0.2) $$;
 [thick, ->] (-3,-1) -- (-0.8,-0.1);
 [thick, ->] (-3,-1.5) -- (-0.8,-0.2);
 at (-3.5,1.5) $x_1$;
 at (-3.5,1) $x_2$;
 at (-3.5,0.2) $$;
 at (-3.5,0) $$;
 at (-3.5,-0.2) $$;
 at (-3.5,-1) $x_n-1$;
 at (-3.5,-1.5) $x_n$;
 at (2,2) $ _i $;
 [thick, -] (-2.6,2) -- (1.2,2);
 [thick, ->] (-2.6,2) -- (-2.6,-1.2);
 [thick, ->] (-2.4,2) -- (-2.4,-0.7);
 at (-2,1.6) $$;
 [thick, ->] (-1.7,2) -- (-1.7,0.5);
 [thick, ->] (-1.5,2) -- (-1.5,0.7);

where here $ x_i $ is the set of input values from upstream nodes, $ _i $ is the set of training (backpropagated error) values, and the rational number $o$ is the output. The ``sensed environment'' of this node, i.e. the sensed state $s$ of its MB, is the ordered pair $( x_i , _i )$; the ``acted-upon environment'' of the node, i.e. the action state $a$ of its MB, is the rational number $o$.

Note that drawing the node as Diagram imposes on it a ``morphological'' degree of freedom, namely its layout on the 2d Euclidean surface of the page. This, in turn, imposes orders onto the sets $ x_i $ and $ _i $, making them vectors with the obvious metric. This morphological degree of freedom is not, however, intrinsic to the node; it appears nowhere in a mathematical specification of the function that the node computes, nor does it characterize the (completely abstract) sets $ x_i $ or $ _i $ or the number $o$. This absence of morphology is, more than absence of hierarchical structure or spiking (which neurons can lack), what renders a node in an ANN non-neuromorphic. Nodes in ANNs are non-neuromorphic because they are amorphic; they have no morphology. The same clearly applies to the CCCDs depicted in Diagrams and , which as formal specifications of computations are abstract descriptions of semantically- interpreted information flow.

Implementing an ANN as hardware gives it a morphology: the 3d morphology of the hardware. It also confers a resource requirement for thermodynamic free energy; hence it adds a thermodynamic sector to its MB. This exposure to energetic exchange with the environment renders the implemented ANN a ``thing'' in the language of the FEP. How the implemented ANN behaves, i.e. how it regulates its energetic exchange with its environment, determines whether it will persist over time. This regulation of energy exchange in service of persistence, or survival, is the core meaning of embodiment. The ever-present possibility of dysregulation is what renders embodiment ``precarious'' {{cite key="weber:00" text="weber:00"}}.

Let us now consider a neuron, which is by definition embodied and therefore has a morphology. A neuron's sensed environment (as represented by the MB state $s$) is, like the sensed environment of any other system, defined by the sensory structures that it deploys. In the case of a neuron, these are mostly post-synaptic specializations, including clusters of post-synaptic receptors and channels as depicted in {{cite key="fgl:22" text="fgl:22"}}, Fig. 4a, b; we will focus on these at the expense of more uniformly distributed biochemical and bioelectric sensors. The neuron's sensed environment is then the set $ s_i $ of activations detected by these post-synaptic specializations. The neuron's acted-upon environment is, similarly, the set $ a_i $ of activations generated by its pre-synaptic specializations, again ignoring more uniformly-distributed pumps, secretory systems, etc. These sets $ s_i $ and $ a_i $ comprise the neuron's MB. Perception and action are linked together by the dynamics on the internal states, which are supported by all internal degrees of freedom of the cell, including genome, mitochondria and other organelles, cytoskeletal network, etc.; these internal dynamics implement the cell's generative model. Hence while it is commonplace to think of a neuron as ``detecting pressure'' or ``exciting a muscle'' these descriptions are possible only from a larger, tissue-scale perspective. From the neuron's own perspective, it is acting to regulate the bioelectrochemical gradients it detects as state variations of $ s_i $. See {{cite key="kiebel:11" text="kiebel:11"}} for a worked example of dendritic self organization, in terms
of structure learning, using the minimization of VFE to implement model
selection in terms of dendritic spines. In this example, the morphology of
the dendritic tree aligns itself with the temporal sequence of presynaptic
inputs that itself depends upon morphology of the neuropil {{cite key="branco:10" text="branco:10"}}. However,
at no point does the (synthetic) neuron ``know'' its morphology.

Both inputs to and outputs from a neuron are organized spatially by its morphology. However, the neuron itself cannot detect or represent its morphology, though local changes in morphology are locally detectable, e.g. by differential strain on the cytoskeleton. Hence the neuron's inputs and outputs remain, for the neuron itself, only sets without structure. The overall function of the neuron, and hence the values of its outputs, depend however on its computational (i.e. message-passing) architecture and hence on its morphology. It is the role of morphology in determining function -- and hence action on the environment -- that the FEP explains {{cite key="fgl:22" text="fgl:22"}}.

## MBs with morphological degrees of freedom

 

The state $b$ of the MB, or of the screen $$, and in particular the state $(s, a)$ of its informative sector, has thus far been considered a state in some arbitrary (e.g. Hilbert) state space. In particular, no positional (e.g. ordinary Euclidean 3d spatial) degrees of freedom have been assumed. We now add to the MB states, as a parameter, an ancillary ``morphological'' degree of freedom $$ that, as we will see, in naturally interpretable as a spatial degree of freedom. This ancillary degree of freedom is ancillary in the sense of having no effect on the total system--environment information exchange across the boundary $$; in the purely-topological notation of Fig. , the interaction $H_SE$ does not depend on $$. As we show below, however, $S$'s QRFs partition $$ into sectors that are ``localized'' in the space defined by $$. Hence $$ usefully parameterizes $H_SE$ in a way that a neuron can take advantage of by varying its morphology to selectively deploy its QRFs to specific sectors of $$. We can, therefore, regard $H_SE$ as depending locally on $$; this will be made explicit in below when we assign spatial coordinates to the input states of a TQNN.

We further assume that the states $| $ of $$ (here adopting the Dirac notation for states) are vectors and hence provide a distance measure $ | ^ $. This effectively ``geometrizes'' the states $b$ by assigning to each a ``location'' $$ and allowing ``distances' between states to be calculated. In this way $$ plays the role of the 2d geometry of the page in Diagram ; it allows the states $b$ to be placed in an ordered array with the dimension of $$. From a physical perspective, the simplest geometrization of $$ represents the space of MB states $b$ as a 2d array of qubits (it hence considers a minimal binary encoding of the states $b$ and implements each bit with a quantum bit, e.g. a spin degree of freedom), and positions each qubit in a voxel of volume $2 x 2 x 2 c t$ as shown in Fig. , where $ x$ is the minimal ``grain size'' of space, $ t$ is the minimal time to encode one bit, and $c$ is the minimal speed of ``causal'' classical information transfer. If $ x$ and $ t$ are the Planck length and time, respectively, this reproduces the idea of a ``stretched horizon'' subject to the original, geometric holographic principle, which encodes information at the maximum density given by the Bekenstein bound {{cite key="hooft:83" text="hooft:83"}} {{cite key="susskind:95" text="susskind:95"}} {{cite key="bousso:02" text="bousso:02"}}. For biological systems at temperature $T 310$K, $ t 50$ fs and $ x 1$ , and $c$ is the speed of bond-vibration waves in macromolecules {{cite key="fl:21" text="fl:21"}}, a scale roughly 25 orders of magnitude larger than the minimum set by quantum theory.

In order to model neurons, we will assume that $$ has an ``embedding'' dimension in addition to the ``2+1'' space + time structure shown in Fig. . As we will see in below, the interpretation of this extra dimension depends on the QRFs available to measure it.

Our two principal assumptions can now be stated:

 The state $(s, a)$ of the informative sector of the MB/screen $$ is non-uniform in $$. Parameterizing $H_AB$ with $$ therefore reveals local structure in $H_AB$.
 The free energy available via the uninformative sector of the MB/screen $$ is sufficiently limited that only a ``few'' cycles of classical computation can be performed on each bit in the informative sector.

We will, for simplicity, also assume that the state of the uninformative sector has two components, each with a uniform state. This allows us to treat thermodynamic exchange with the environment as an interaction with ``hot'' and ``cold'' heat baths that supply free energy and exhaust waste heat, respectively.

Qualitatively, Assumption 1 assures that the informative sector of $E$ is potentially interesting to $S$, while Assumption 2 limits $S$'s ability to ``make sense'' of $E$ by performing predictive computations. These assumptions thus keep $S$ in a regime of finite VFE, avoiding the ``prefect prediction'' limit of VFE $ 0$ that, as we show in {{cite key="ffgl:21" text="ffgl:21"}}, corresponds to loss of separability (i.e. to an approach to quantum entanglement) between $S$ and $E$.

On a classical view, these assumptions express the FEP in terms of
maximizing accuracy (Assumption 1), while minimizing the complexity cost
of belief updating (Assumption 2). In machine learning, a failure to minimize
complexity leads to overfitting {{cite key="sengupta:18" text="sengupta:18"}} that can be read as the perfect
prediction limit (c.f., quantum entanglement).

We can now develop our main result, showing in below that given limited free energy, the FEP imposes a hierarchy on the structure of computation over the informative state $(s, a)$ that, when parameterized by the morphological degree of freedom $$, becomes a tomographical computation defined over effectively ``spatial'' measurements and producing effectively ``spatial'' actions. This computation represents the informative sector of $E$ as comprising ``objects'' that interact ``causally'' against a spatially-extended background $$ of non-objects. We then show in that this action of the FEP can be captured in full generality in the formalism of TQNNs, making explicit that ``space'' is emergent from connection topology. In this formalism, the role of the spatial embedding (i.e. of $$) is to enforce a coarse-graining in which the ``objects'' detected by $S$ are separable and hence statistically conditionally independent. This is exactly the role of ``space'' in quantum field theories {{cite key="addazi:21" text="addazi:21"}}. It allows the mean-field assumption that allows us, as discussed above ( ) in the classical setting, to talk about objects as persistent entities with their own MBs.

## Tomographic measurements minimize VFE

 

### ``Objects'' as sectors in $E$

We have previously demonstrated the converse of our desired result: that if the bits encoded on a sector $X = RP$ of $$ have sufficient mutual information to satisfy the logical criteria (e.g. as encoded by a CCCD) implemented by some QRF $ = $ over some macroscopic time interval $$ -- and in partcular, if the measured state density $_R$ of $R$ remains fixed throughout $$ -- then $X$ will appear to the observer $S$ to be an ``object'' or ``persistent thing'' during $$. In particular, the state $|RP $ (or density $_RP$) will appear to be decoherent from (i.e. not entangled with and hence conditionally independent from) the remainder of $$ {{cite key="ffgl:21" text="ffgl:21"}} {{cite key="fm:20" text="fm:20"}} {{cite key="fg:20a" text="fg:20a"}} {{cite key="fgm:21" text="fgm:21"}}. Decoherence corresponds, classically, to conditional independence {{cite key="zurek:03" text="zurek:03"}} {{cite key="schloss:07" text="schloss:07"}}. It is what makes ``thingness'' and behavioral predictability possible.

Assumption 1 above states that $E$ contains potentially-detectable objects; stated more carefully, Assumption 1 states that $$ includes sectors that encode bits with significant mutual information. These sectors present $S$ with opportunities for predictability, i.e., for local (on $$) reduction of VFE. Our question is then: what computational (i.e. message-passing) structure can take advantage of ``islands'' of predictability to minimize VFE while remaining within the free-energy constraint imposed by Assumption 2?

### Hierarchical measurements optimize the accuracy/complexity cost tradeoff

While pure quantum (i.e. unitary) computation costs no free energy, Landauer's Principle imposes a cost of $ k_B T$, with $ >$ ln2 and $k_B$ and $T$ Boltzmann's constant and temperature, respectively, on classical bit erasure and hence on classical memory updating {{cite key="landauer:61" text="landauer:61"}} {{cite key="landauer:99" text="landauer:99"}} {{cite key="bennett:82" text="bennett:82"}}. Assumption 2, therefore, effectively limits the writing of classical memories. Recording previous measurement outcomes for comparison with future ones is, therefore, the energetically-limited step in computing predictions. Markov kernels with rational matrix elements provide, for a given (finite) measurement resolution, the most efficient representation of prior measurement outcomes and hence of prior probability distributions {{cite key="ffgl:21" text="ffgl:21"}}. Hence the fundamental energetic tradeoff faced by any VFE-minimizing system -- that is, any system compliant with the FEP -- is a tradeoff between the resolution with which both prior and posterior probabilities are encoded and the predictive power that they provideBasically, for any sector $X$ defined by a QRF $$, a generic ($k$-)time-stamped quantum system $A$ confronts the task 
of minimizing prediction error $Er_X(k)$ given by 
$$
Er_X(k) = d(^A_X(k), _X(k))
$$
where and $_X(k)$ denote Markov kernels derived from observables, and $d$ is the metric distance between kernels. The FEP in this case asserts
that a generic quantum system will act so as to minimize $Er_X$ for each deployable QRF $$ (for details, see )..

The optimal solution to the above tradeoff is, obviously, to only encode probabilities that actually contribute to predictive power. Hence we can expect the FEP to drive systems toward identifying and processing input data from only those sectors of their MBs that encode bits with high mutual information, i.e. high redundancy or high error-correction capacity; we will see this also for TQNNs below. Biologically, this corresponds to the (phylogenetic) evolution or (ontogenetic) development of systems with sensory structures and processing pathways specialized to the detectable affordances of their ecological niches {{cite key="fl:20a" text="fl:20a"}} {{cite key="fl:20b" text="fl:20b"}}. Indeed, many authors have cast natural selection
as, implicitly or explicitly, a VFE minimizing process in terms of natural
Bayesian model selection or structure learning {{cite key="campbell:16" text="campbell:16"}} {{cite key="ramirez:17" text="ramirez:17"}} {{cite key="daCosta:20" text="daCosta:20"}} {{cite key="vanchurin:22" text="vanchurin:22"}} {{cite key="frank:12" text="frank:12"}} {{cite key="sella:05" text="sella:05"}}.

Sectors of high mutual information induce a connection topology on $$, with these sectors as the open sets. This topological structure breaks the exchange symmetry of bit ``positions'' (i.e., values of $$) on $$. This symmetry breaking corresponds to a choice of basis for the Hamiltonian $H_SE$; again see {{cite key="ffgl:21" text="ffgl:21"}} {{cite key="fm:20" text="fm:20"}} {{cite key="fg:20a" text="fg:20a"}} {{cite key="fgm:21" text="fgm:21"}} for details. Under the FEP, the local action of the internal dynamics $H_S$ on each such sector implements a QRF that alternately measures and acts on the bits encoded by that sector. The action of this QRF can, without loss of generality {{cite key="fgm:22" text="fgm:22"}}, be specified by a CCCD as shown in Fig. .

A limit/colimit and infomorphisms from/to it exist over any mutually-commuting subset of the CCCDs specifying actions of QRFs on $$ . Hence any mutually-commuting subset of the CCCDs can be hierarchically composed as components of a larger CCCD that processes their combined outputs, as shown in Diagram . This larger CCCD specifies the action of a QRF that can be thought of as alternately measuring and preparing the states of the component QRFs in the hierarchy. Indeed, this larger QRF induces a single topological quantum field theory (TQFT, {{cite key="atiyah:88" text="atiyah:88"}}) on the collection of sectors measured/prepared by the component QRFs {{cite key="fgm:22" text="fgm:22"}}; we will pursue the consequences of this in below.

Whenever any of the component CCCDs specify (the component QRFs implement) nonlinear processes, e.g., logical AND or XOR, hierarchical decomposition implements coarse-graining. The FEP will drive any system toward such coarse-graining provided the loss of predictive power at the component level is compensated for by a gain of predictive power at the higher level. This will be the case whenever the sectors spanned by the combined CCCD/QRF encode significant mutual information about each other, i.e., in any situation in which there are information relations between sectors and hence apparent ``interactions'' between the ``objects'' that the sectors represent to $S$. The FEP, in other words, will drive any system to discover ``macro variables'' that characterize and ``emergent causality'' {{cite key="hoel:13" text="hoel:13"}} {{cite key="hoel:17" text="hoel:17"}} between its identified sectors.

Teleologically speaking, while scientists have only recently developed
reliable tools with which to quantitatively track the causal power of diferent
levels of a system {{cite key="hoel:20" text="hoel:20"}} {{cite key="hoel:18" text="hoel:18"}} {{cite key="albantakis:17" text="albantakis:17"}} {{cite key="hoel:16" text="hoel:16"}} {{cite key="cliff:17" text="cliff:17"}} {{cite key="wibral:14" text="wibral:14"}} {{cite key="wang:12" text="wang:12"}} {{cite key="lizier:11" text="lizier:11"}}, biological life forms emerging under realistic
temporal and energy (metabolic) constraints have always faced selection
pressure to estimate causality of meso-scale ``objects'' in their Umwelten. It is
essential for survival that an agent spends its precious resources attempting
to affect or communicate with (or track) the features of its environment that
make a diference, which requires them to coarse-grain their experience into
models in which the massive stream of sensory information and potential
activities (at all scales) is cut up into convenient ``objects that do things'' for
the purposes of efficient action. Living beings cannot afford a ``Laplace's
daemon'' (micro-reductionist) view of cause and efect, and the pressure to
form models that acknowledge causal potency of higher levels is baked in
from the very beginning of the evolution of life.

Biological spiking (e.g., mammalian cortical) neurons are canonical examples of such hierarchical, coarse-graining measurement/preparation systems, with dendritic trees implementing hierarchical measurement and axonal branches implementing hierarchical preparation, namely, action on the surrounding environment {{cite key="fgl:22" text="fgl:22"}}. Convolution of post-synaptic potentials at dendritic branch points implement nonlinearities including logical AND and XOR {{cite key="gidon:20" text="gidon:20"}}. Gating of action potentials implements similar nonlinearities. These functions are, indeed, precisely the features that most distinguish neurons from simplified models such as Diagram , and precisely the features that most neuromorphic computing models seek to replicate or at least emulate {{cite key="schuman:17" text="schuman:17"}} {{cite key="tang:19" text="tang:19"}}.

### Hierarchical QRFs as tomographic computers

 

As discussed in above, the relationship between computational structure and morphology examplified by neurons should characterize any system subject to the FEP. We are now in a position to see why. When the morphological degree of freedom $$ is given the structure of a vector space, it provides a distance measure $ | ^ $ as discussed in above; however, we have given no interpretation of this distance. Hierarchical decomposition provides such an interpretation: if sectors of high mutual information are regarded as ``locations'' on $$ -- and hence open sets in the connection topology are regarded as simply-connected ``areas'' in the induced geometry -- then mutual information between sectors provides a natural distance measure. A hierarchy of QRFs, in this case, induces a hierarchy of distances on $$ that are encoded by the values of the morphological degree of freedom $$.

Note that the distance measure $ | ^ $ is a formal description of $$ applicable to any interaction $H_SE$ in which at least one of the interacting systems, which we by convention label $S$, has an internal dynamics $H_S$ of sufficient complexity to implement a QRF hierarchy. This does not imply that $S$ itself is capable of measuring the distance $ | ^ $. Indeed we have explicitly assumed that $H_SE$ does not depend on $$. The system $S$ will be capable of perceiving ``space'' and thus of measuring distance only if it implements a QRF for spatial measurements. While vertebrates, cephalopods, and some arthropods appear capable of perceiving space, this is not necessary for acting in space (as perceived by us), and the vast majority of organisms, including perhaps all unicells, may lack spatial QRFs altogether {{cite key="fgl:21" text="fgl:21"}}.

Following the reasoning deployed in , let us consider what a system $S$ implementing hierarchies of QRFs, but having no spatial QRFs perceives. The bits encoded by a high mutual-information sector $s_i$ of the informative sector $(s, a)$ of $$ are written by the action of $E$ on that sector. We can think of them, therefore, as outcomes of measurements of basis vectors of the effective Hilbert space $_$ of the MB $$; this is depicted in Fig. , with the $M^S_i$ as single-qubit (e.g., $z$-spin $s_z$) measurement operators. Hence, we can view each of $S$'s QRFs as measuring a projection or ``slice'' of $_$ as shown in Fig. .

Measurements that (partially) reconstruct the state of some system by measuring independent projections of that system are tomographic measurements; the (typically hierarchical) process of reconstructing the total state is tomographic reconstruction. Hence QRFs acting on sectors are implementing tomographic measurements of the state of $$, and hierarchies of QRFs are computing a tomographic reconstruction of the state of $$.

By analogy with tomographic reconstruction from image planes as implemented by PET or fMRI brain-imaging systems, we can think of these slices as having two spatial dimensions as depicted in Fig. . The ``depth'' dimension (horizontal in Fig. ) is, in this case, notionally perpendicular to the 2d ``surface'' of $$. This depth dimension can, therefore, be identified with the embedding dimension of $$ assumed in above.

The notion of ``depth'' and hence the embedding dimension of $$ has, in addition, a second interpretation in terms of time; it can be identified with the total time required to process the inputs from a particular sector through the multiple layers of a hierarchical QRF. This means we can think of the embedded morphology of $S$ in two complementary ways: the morphology both ``extends into'' the state space being measured (i.e., into $_$) and ``wraps around'' the hierarchical computational structure, conferring a spatial (or space-like) structure on computational (or message-passing) time. This dual aspect of embedding is evident in neurons, which both extend into their (3d) environments and require more time to process distal inputs than proximal ones. In consequence, distal signals are degraded in time resolution and lower in amplitude, rendering time resolution (relative to some proximal standard) and amplitude (relative to some proximal standard) alternative interpretations of the embedding dimension. As discussed in {{cite key="fgl:22" text="fgl:22"}}, neurons also perform state tomography in time, measuring multiple temporal replicates of input activity patterns to reconstruct the relatively slowly-varying state of the (individual neuron's) environment as a whole.

Perhaps the most celebrated examples of spatiotemporal encoding in the
brain are the characteristic responses of the hippocampus; variously read in
terms of encoding space—with place and (hierarchically superordinate) grid
cells—or, tellingly, as having a key role in memory and the encoding of time
{{cite key="milner:68" text="milner:68"}} {{cite key="oKeefe:71" text="oKeefe:71"}} {{cite key="buzsaki:90" text="buzsaki:90"}} {{cite key="oKeefe:93" text="oKeefe:93"}} {{cite key="buzsaki:98" text="buzsaki:98"}} {{cite key="burgess:00" text="burgess:00"}} {{cite key="burgess:02" text="burgess:02"}} {{cite key="davis:03" text="davis:03"}} {{cite key="dragoi:06" text="dragoi:06"}} {{cite key="sejnowski:06" text="sejnowski:06"}} {{cite key="burgess:07" text="burgess:07"}} {{cite key="wittner:07" text="wittner:07"}} {{cite key="moser:08" text="moser:08"}} {{cite key="buzsaki:13" text="buzsaki:13"}} {{cite key="bush:15" text="bush:15"}} {{cite key="stachenfeld:17" text="stachenfeld:17"}} {{cite key="barron:20" text="barron:20"}}. From the current perspective, the very existence of place cells—and
perhaps receptive fields more generally—speak exactly to the course
graining of the brain’s implicit explanations for its sensorium. And, crucially,
how neuronal computations leverage, or are scafolded by, the morphology
of neurons and the connectomes which they are embedded. This is manifest
at many levels empirically; ranging from the emergence of late waveforms
in event-related potential research attributed to deep hierarchical
processing {{cite key="garrido:07" text="garrido:07"}}; through to temporal gradients as we pass from the back
(visual) brain to the front ascending both hierarchal depth and temporal
scales {{cite key="hasson:08" text="hasson:08"}} {{cite key="kiebel:08" text="kiebel:08"}} {{cite key="cocchi:16" text="cocchi:16"}} {{cite key="wang:16" text="wang:16"}} and indeed the functional anatomy of the hippocampus {{cite key="pezzulo:14" text="pezzulo:14"}}. The d 'enouement of this analysis suggests that space and time are
perceptual constructs that supervene on the ordinal structure and
scheduling of message-passing on neuronal architectures with a certain
morphology -- a morphology that is apt to explain sensory exchange with the
environment, as it is actively queried through (what we perceive as)
navigation {{cite key="kaplan:18" text="kaplan:18"}} {{cite key="friston-buz:16" text="friston-buz:16"}}.

What we have said so far here suggests a rather consequential hypothesis: that the translational, rotational, and boost symmetries of spacetime -- hence the Poincar 'e group and Special Relativity -- are consequences, for any observer $S$, of the independence of the Hilbert space of $$ from the ancillary coordinate $$. Observing these symmetries requires identifying, via specific QRFs, objects as sectors on $$. Symmetries of motion are, therefore, consequences of the conservation by $S$ of object identity through time, something that follows immediately from defining, for each object, a reference component $R$ with fixed $_R$. Hence they are, effectively, consequences of the structure of $H_S$ as a quantum computation. We will pursue this remarkable hypothesis elsewhere; we turn now to the construction of TQNNs as models of neuromorphic computation.

## TQNNs as general neuromorphic systems

 

We show in {{cite key="fgm:22" text="fgm:22"}} how any sequence of measurements by some fixed QRF on some fixed sector(s) of a boundary $$ induces a TQFT on that sector (or those sectors). A TQFT on a boundary $$ can be thought of as encoding all possible smooth transformations (e.g. all possible Feynman paths) from some initial configuration $_ in$ of $$ to some final configuration $_ out$. With a suitable choice of basis, such TQFTs can be implemented by TQNNs {{cite key="marciano:21" text="marciano:21"}} {{cite key="fgm:22" text="fgm:22"}}. These generalize conventional quantum ANNs {{cite key="farhi:18" text="farhi:18"}} {{cite key="beer:20" text="beer:20"}} by allowing the number and organization of ``layers'' to be indeterminate. We start by clarifying this peculiar, novel quantum feature of TQNNs, which stands at the forefront of the implementation of TQFTs in machine learning.

TQNNs implement computations on quantum states of the Hilbert space associated to the boundary sectors $$, and can be expanded on the spin-network basis {{cite key="marciano:21" text="marciano:21"}} {{cite key="fgm:22" text="fgm:22"}}. Spin-networks are in turn supported on 1-complexes (graphs or loops) embedded on the boundary sectors $$, and are colored by certain irreducible representations (irreps) of whatever symmetry describes the system. Note that this embedding requires $$ to have, or be extended to have, spatial (i.e., $$) degrees of freedom. The relevant symmetry is then either individuated by some Lie group or by some quantum group, namely a non-trivial Hopf-algebra {{cite key="baianu:09" text="baianu:09"}}. TQNNs are then represented as superpositions of the basis elements on the boundary sector $$. Spin-networks provide an orthonormal basis, but is worth reminding that loop states as well span the Hilbert space of quantum states over $$, and that a unitary transform exists {{cite key="RS" text="RS"}} that connects the two classes of states. The dynamical evolution of the TQNN is then described by TQFT transition amplitudes between $_ in$ and $_ out$, which are supported on $2$-complexes interpolating the TQNN's $1$-complexes {{cite key="marciano:21" text="marciano:21"}} {{cite key="fgm:22" text="fgm:22"}}. The role of symmetry, as customary in any (effective) quantum field theory, is crucial in recovering the dynamics, as it dictates the interaction among different TQNNs/quantum states embedded on the boundary sectors $_ in$ and $_ out$. The superposition principle induces a summation over an infinite set of interpolating $2$-complexes, supporting virtually fluctuating TQNNs, namely the sum over all the possible evolutions of colored quantum states. The superposition principle also forces to sum over all the possible colours, i.e., all possible assignments of irreps of the symmetry group appropriate to describe a certain physical data set. Topological changes in the graph's connectivity can be induced, starting from a maximal graph, by solely considering the sum over the irreps. This is due to the fact that assigning a vanishing irrep to a link of a graph corresponds to removing that link from the graph. Then all the interpolating topologies can be obtained summing over all the compatible irreps and intertwiner quantum numbers assigned respectively to the graph nodes and links.

The minimal number of spatial (i.e., $$) dimensions required to embed $1$-complex (graph and/or loop) degrees of freedom in a boundary manifold $$ is $2$, but a 2d spatial embedding does not allow linking and knotting (i.e., entangling) of these states to take place, which instead requires at least $3$ spatial dimensions. A larger number of Hausdorff dimensions is also achievable, and this would induce an encoding of higher-dimensional topological features depending of the number of dimensions of the ambient space.

Inspecting the dynamics within the framework of the $BF$ formalism, just taking into account $BF$ Lagrangians, we can easily convince ourselves that topological $BF$ theory can be accomplished: in $(1+1)$-dimensions resorting to the Jackiw-Teitelboim gravity {{cite key="ja:85" text="ja:85"}} {{cite key="tei:83" text="tei:83"}}, either for a $SO(2,1)$ or for a $SO(3)$ gauge symmetry, in $(2+1)$-dimensions, considering either the topological Einstein-Hilbert action, without accounting for the cosmological constant, or a double Chern-Simons theory, the quantization of which has been proved in {{cite key="gre:22" text="gre:22"}} to be equivalent to the Turaev-Viro {{cite key="tu:92" text="tu:92"}} {{cite key="tu:94" text="tu:94"}} quantization of the Einstein-Hilbert action with cosmological constant, and in $(3+1)$-dimensions, producing the topological Ooguri {{cite key="o:92" text="o:92"}} and Crane-Yetter {{cite key="cra:93" text="cra:93"}} {{cite key="cra:97" text="cra:97"}} models. That different realizations that can be recovered shows that dynamics is affected by the number of dimensions, even when considering simplified topological theories described by kinetic $BF$ actions.

Having considered a mathematical framework in which functorial evolutions of graphs are supported on $2$-complexes, of which graphs are slices of co-dimension $1$, and having embedded both the structures respectively in boundary space sectors $$ and bulk spaces, of which $$ are slices, it is natural to be convinced that ``spatially'' organized data, localized on the $$ sectors, are analyzed hierarchically, in the space or parameter (respectively, in the Euclidean and Lorentzian signature case) flow that induces the slicing of the bulk. This simple consideration has profound consequences since it ensures that TQNNs are ``neuromorphic'' in a relevant sense. In general, boundary states can be thought as holographic states embedded in lower dimensional projections of the bulk. Boundary states may then encode information about the local curvature when quantum group irreps are considered. For instance, if the irreps that are considered participate in the evaluation of the partition function of the double Chern-Simons theory in $3$-dimensions, i.e., the Turaev-Viro model endowed with $SU_q(2)$ irreps, the cosmological constant provides the curvature of the faces that belong to the polyhedra dual to the lattice structure. 

We can cast the previous framework in terms of CCCDs, as models of QRFs. Since data are organized spatially, as quantum boundary states/TQNNs are embedded in auxiliary spaces, the boundary sectors $$, CCCDs automatically turn out to be hierarchical in their representations. This implies an orientation for the convolution of CCCD, the inputs of which, thus, are not all processed by one only combinatoric criterion extended to the whole system. The auxiliary spatial degree of freedom participates in the coarse-graining. Because of the proven hierarchical structure, local correlations turn out to be more informative than distant ones, as correlations are suppressed spatially, in inverse powers of the distances involved in the auxiliary spaces. This is a relevant feature for this framework, and involves a confrontation among possible alternative scenarios for coarse-graining: the renormalization group flow `a la Wilson versus the Kadanov group --- see e.g. {{cite key="LMZ" text="LMZ"}}. Within the TQNN framework accounted for here, an invariance under coarse-graining of the simplicial tessellation of the space slices of the manifolds emerges, unless one involves a more refined and theoretically challenging extra geometrical renormalization group flow construction --- see e.g. the Ricci flow renormalization group approach of {{cite key="LuMa" text="LuMa"}}. A paradigmatic example is once again provided by the Turaev-Viro model, which is invariant under refinement of the triangulations. This is not true, for instance, for the Ponzano-Regge model {{cite key="po:68" text="po:68"}}, which instantiates the spin-foam/$BF$ like quantization of the Einstein Hilbert action. 

It is crucial to notice, in order to make our considerations in this paper sharper, that the dynamics of TQNNs is instantiated by quantum curvature constraints proper of TQFTs in a way that is equivalent to imposing the FEP on the system. The imposition at the quantum level of the curvature constraints amounts indeed to an extremization of the classical action of either the TQFTs or the effective QFTs describing the specific systems at hand. Indeed, within the semiclassical limit, a constraint that imposes the limitation of the free energy in computational tasks is automatically recovered, imposing tight requirements to the efficiency of TQNN algorithms. Efficiency, which can be modeled as a cost per link in either the TQNN or the CCCD picture, then corresponds to a path minimization for the $2$-complexes structures intertwining among the boundary states. A detailed analysis of the link between the FEP and the semiclassical limit of TQNNs, which is relevant to unveil generalization in deep-learning systems (DNNs), will be addressed elsewhere.

Finally, in concluding this section we emphasize that we have established TQNNs as a general framework for neuromorphic computation. Notoriously, this is not the case for standard classical DNNs, which rather constitute a less general framework, corresponding to a specific (semi-classical) limit of TQNNs.

## Conclusion

 

The results reviewed here show how any system with morphological degrees of freedom and locally limited free energy will, under the constraints imposed by the FEP, evolve toward a neuromorphic morphology that supports hierarchical computations in which each ``level'' of the hierarchy enacts a coarse-graining of its inputs, and dually a fine-graining of its outputs. Such hierarchies occur throughout biology, from the architectures of intracellular signal-transduction pathways to the large-scale organization of perception and action processing in the mammalian brain. The close formal connections between CCCDs as models of QRFs on the one hand, and between CCCDs and TQFTs on the other, allow the representation of such computations in the fully-general quantum-computational framework of TQNNs.

One practical implication of the above analysis -- that inherits from the distinction between states and parameters of a generative model -- is a fundamental distinction between biomimetic computation on Turing machines and neuromorphic computing. From a classical perspective, optimizing the states of a neural network can be read as inference, while optimizing the model parameters (i.e., connection weights in an ANN) corresponds to learning at a slow timescale. In the biomimetic schemes, the connection weights or model parameters are generally stored in working memory in the form of tensors to compute the messages that are passed along nodes of a factor graph to instantiate inference at a fast timescale. However, in practice, the vast majority of compute time (and, thermodynamic expenditure) is taken by reading and writing the connectivity tensors from memory. This means that the arguments based upon minimizing the complexity of generative models only provide a lower bound on the thermodynamics of belief updating {{cite key="landauer:61" text="landauer:61"}} {{cite key="bennett:03" text="bennett:03"}} {{cite key="jarzynski:97" text="jarzynski:97"}} {{cite key="crooks:07" text="crooks:07"}} {{cite key="still:12" text="still:12"}}. This lower bound that can only be realized if the connection weights are physically realized as in neuromorphic architectures. This may be an important motivation that goes beyond biomimetic aspirations {{cite key="sengupta:18" text="sengupta:18"}}, especially in applications such as edge computing (e.g., surveillance drones).

A further pragmatic perspective on recent trends in the machine learning is
afforded by the notion of hierarchical computation. In virtue of the fact that
these entail a local minimization of variational free energy (with locally
limited thermodynamic free energy), efficient computing on deep networks
should conform to these local constraints. Indeed, this is apparent in the
move away from backpropagation schemes to local energy-based schemes
{{cite key="scellier17" text="scellier17"}}. This is nicely illustrated by the comparative analyses of
backpropogation with predictive coding implementations of deep learning
{{cite key="millidge:20" text="millidge:20"}} {{cite key="marino:21" text="marino:21"}} {{cite key="salvatori:21" text="salvatori:21"}}. In the current setting, hierarchical predictive coding can be
regarded as an implementation of VFE minimization, under hierarchical
generative models {{cite key="friston:08hier" text="friston:08hier"}}.

More generally, the above results offer some directions for future research.
The first is understanding how the pressures that result in neuromorphic
architectures impact evolutionary developmental biology, which seeks to
determine the origin of specific nervous system patterns {{cite key="randel:15" text="randel:15"}} {{cite key="jekely:15" text="jekely:15"}} {{cite key="keijzer:13" text="keijzer:13"}}. More than
looking backwards, however, this kind of work can drive advances in both
bio-hybrid (biorobotics, chimeric) and software-based AI. A variety of
hybrots, organoids, and biobots are being created {{cite key="clawson:22" text="clawson:22"}} {{cite key="sole:19" text="sole:19"}} {{cite key="macia:17" text="macia:17"}} as a way to
escape the fact that all of Earth’s biological forms are basically an N = 1
example of evolution (barring advances in exobiology). The inclusion of
neural (and non-neural bio-electrical) components in these synthetic beings,
often made in the absence of any genetic change {{cite key="kriegman:21" text="kriegman:21"}} {{cite key="blackiston:21" text="blackiston:21"}} {{cite key="levin:21c" text="levin:21c"}} {{cite key="kriegman:20" text="kriegman:20"}}, will help test predictions of generic laws driving the structure and function of the body-wide communication system. Similarly, these principles could of use in
designing unconventional and traditional connectionist computational
systems, as well as help drive the discovery of interventions guiding cell
behavior in regenerative medicine settings {{cite key="pezzulo:15" text="pezzulo:15"}}.

## Acknowledgements

K.J.F is supported by funding for the Wellcome Centre for Human
Neuroimaging (Ref: 205103/Z/16/Z), a Canada-UK Artificial Intelligence
Initiative (Ref: ES/T01279X/1) and the European Union’s Horizon 2020
Framework Programme for Research and Innovation under the Specific
Grant Agreement No. 945539 (Human Brain Project SGA3). M.L. gratefully acknowledges funding from the Guy Foundation and the Finding Genius Foundation. A.M. wishes to acknowledge support by the Shanghai Municipality, through the grant No. KBH1512299, by Fudan University, through the grant No. JJH1512105, the Natural Science Foundation of China, through the grant No. 11875113, and by the Department of Physics at Fudan University, through the grant No. IDH1512092/001.

## Conflict of interest

The authors declare no competing, financial, or commercial interests in this research.

999

Mead, C. 1990 Neuromorphic electronic systems. Proc. IEEE 78(10), 169--1636.

DeYong, M.; Findley; R.; Fields, C. 1992 The design, fabrication, and test of a new VLSI hybrid analog-digital neural processing element. IEEE Trans. Neural Netw. 3(3), 363--374.

Schuman, C.D.; Potok, T. E.; Patton, R. M.; Birdwell, D.; Dean, M. E.; Rose, G. S.; Plank, J. S. 2017 A survey of neuromorphic computing and neural networks in hardware. Preprint arxiv:1705.06963v1 [cs.NE].

Tang, J.; Yuan, F.; Shen, X.; Wang, Z.; Rao, M.; He. Y.; Sun, Y.; Li, X.; Zhang, W.; Li, Y.; Gao, B.; Qian, H.; Bi, G.; Song, S.; Yang, J.; Wu, H. 2019 Bridging biological and artificial neural networks with emerging neuromorphic devices: Fundamentals, progress, and challenges. Adv. Mater. 31, 1902761.

Butz M, W "org "otter F, van Ooyen A. 2009 Activity-dependent structural plasticity. Brain Res. Rev. 60, 287--305.

Carulli, D.; Foscarin, S.; Rossi, F. 2011 Activity-dependent plasticity and gene expression modifications in the adult CNS. Front. Mol. Neurosci. 4, 50.

Hogan, M.K.; Hamilton, G. F.; Horner, P .J. 2020 Neural stimulation and molecular mechanisms of plasticity and regeneration: A review. Front. Cell. Neurosci. 14, 271.

Runge K; Cardoso C; de Chevigne A. 2020 Dendritic spine plasticity: Function and mechanisms. Front. Synaptic Neurosci. 12, 36.

Indiveri, G.; Liu, S.-C. 2015 Memory and information processing in neuromorphic systems. Proc.IEEE 10(10), 1--17.

Shatz, C. J. 1990 Impulse activity and the patterning of connections during CNS development. Neuron 5, 745--756.

Rakic, P.; Bourgeois, J. P.; Goldman-Rakic, P. S. 1994 Synaptic development of the cerebral cortex: Implications for learning, memory and mental illness. Prog. Brain Res. 102, 227--243.

Petanjik, C.; Juda, M.; imi 'c, G.; Kostovi 'c, I. 2011 Extraordinary neoteny of synaptic spines in the human prefrontal cortex. Proc. Natl. Acad. Sci. USA 108, 13281--13286.

Sandin, F.; Khan, A. I; Dyer, A. G.: Amin, A. H. H. M.; Indiveri; G.; Chicca, E.; Osipov, E. 2014 Concept learning in neuromorphic vision systems: what can we learn from insects? J. of Software Engin. Appl. 7, 387--395.

Howard, S. R.; Greentree, J.; Avargu `es-Weber,A.: Garcia, J. E.;Greentree, A. D; Dyer, A. G. 2022 Numerosity categorization by parity in an insect and simple neural network. Front. Ecol. Evol. 10, 805305.

Aertsen, A.M., et al. 1989 Dynamics of neuronal firing correlation: Modulation of ``effective connectivity''. J. Neurophysiol. 61(5), 900--917.

Parr, T., Sajid, N., Friston, K. J. 2020 Modules or mean-fields? Entropy 22(5), 552.

Nakagaki, T.; Yamada, H.; Toth, A. 2000 Maze-solving by an amoeboid organism. Nature 407, 470.

Blackison, D. J., Casey, E. S., Weiss, M. R. 2008 Retention of memory through metamorphosis: can a moth remember what it learned as a caterpillar? PLoS One 3(3):e1736.

Baluka, F., Lev-Yadun, S., Mancuso, F. 2010 Swarm intelligence in plant roots. trends Ecol. Evol. 25(12):682-683.

Stal, L. J. 2012 Cyanobacterial mats and stromatolites. In: B.A. Whitton (ed.), Ecology of Cyanobacteria II: Their Diversity in Space and Time, Springer, pp. 65--125.

Vandenberg, L. N., Adams, D. S., Levin, M. 2012 Normalized shape and location of perturbed craniofacial structures in the Xenopus tadpole reveal an innate ability to achieve correct morphology. Devel. Dyn. 241(5):863--878.

M "uller, V. C., Hoffmann, M. 2017 What Is morphological computation? On how the body contributes to cognition and control. Artif. Life 23(1):1--24.

Yokawa, K., Baluka, F. 2018 Sense of space: Tactile sense for exploratory behavior of roots. Comm. Integr. Biol. 11, 1--5.

Murugan NJ, Kaltman, DH, Jin, PH, Chien, M, Martinez R, Nguyen, CQ, Kane, A, Novak R, Ingber DE, Levin M. 2021 Mechanosensation mediates long-range spatial decision-making in an aneural organism. Adv. Mater. 2021, 2008161.

Friston, K. J. 2010 The free-energy principle: A unified brain theory? Nature Reviews Neuroscience 11, 127--138.

Friston, K. J. 2013 Life as we know it. Journal of The Royal Society Interface 10, 20130475.

Friston, K. J. 2019 A free energy principle for a particular physics. Preprint arxiv:1906.10184 [q-bio.NC]. https://arxiv.org/abs/1906.10184

Pearl, J. 1988 Probabilistic Reasoning in Intelligent Systems: Networks of Plausible Inference. San Mateo CA: Morgan Kaufmann.

Clark A. 2017 How to knit your own Markov blanket: Resisting the second law with metamorphic minds. In (T. Wetzinger and W. Wiese, eds.) *Philosophy and Predictive Processing* 3, 19pp. Frankfurt am Mainz Mind Group.

Marcian `o, A.; Chen, D.; Fabrocini, F.; Fields, C.; Greco, E.; Gresnigt, N.; Jinklub, K.; Lulli, M., Terzidis, K.; Zappala, E. 2022 Quantum neural networks and topological quantum field theories. Neural Networks 153, 164--178.

Friston KJ. A theory of cortical responses. Philos Trans R Soc Lond B, Biol Sci 2005;360:815--36.

Friston KJ, Kilner J, Harrison L. A free energy principle for the brain. J Physiol Paris 2006;100:70--87.

Friston KJ, Stephan KE. Free-energy and the brain. Synthese 2007;159:417--58.

Friston KJ, FitzGerald T, Rigoli F, Schwartenbeck P, Pezzulo G. Active inference: a process theory. Neural Comput 2017;29:1--49.

Ramstead MJ, Badcock PB, Friston KJ. Answering Schr "odinger’s question: a free-energy formulation. Phys Life Rev 2018;24:1--16.

Ramstead MJ, Constant A, Badcock PB, Friston KJ. Variational ecology and the physics of sentient systems. Phys Life Rev 2019;31:188--205.

Kuchling F, Friston K, Georgiev G, Levin M.2020 Morphogenesis as Bayesian inference: A variational approach to pattern formation and control in complex biological systems. Phys Life Rev 33, 88--108.

Hoffman, D. D., Singh, M., Prakash, C. 2015 The interface theory of perception Psychon. Bull. Rev. 22,
1480--1506.

Ramstead MJ, Sakthivadivel DAR, Heins C, Koudahl M, Millidge B, Da Costa L, Klein B, Friston KJ 2022 On Bayesian mechanics: A physics of and by beliefs. Preprint arxiv:2205.11543 [cond-mat.stat-mech].

Fields C, Friston K, Glazebrook JF, Levin M 2021 A free energy principle for generic quantum systems. Prog. Biophys. Mol. Biol. in press (doi: 10.1016/j.pbiomolbio.2022.05.006; preprint available as arxiv:2112.15242 [quant-ph]).

Fields, C.; Marcian `o, A. 2019 Holographic screens are classical information channels. Quant. Rep. 2, 326--336.

Addazi, A.; Chen, P.; Fabrocini, F.; Fields, C.; Greco, E.; Lulli, M.; Marcian `o, A.; Pasechnik, R. 2021 Generalized holographic principle, gauge invariance and the emergence of gravity `a la Wilczek. Front. Astron. Space Sci. 8, 563450.

't Hooft G. Dimensional reduction in quantum gravity. In Ali A, Ellis J, Randjbar-Daemi S. (eds) Salamfestschrift. Singapore: World Scientific, 1993, pp. 284--296.

Susskind L. The world as a hologram. J Math Phys 1995;36:6377--6396.

Bousso R. The holographic principle. Rev Mod Phys 2002;74:825--874.

Aharonov Y, Kaufherr T. Quantum frames of reference. Phys Rev D 1984;30:368--385.

Bartlett SD, Rudolph T, Spekkens RW. Reference frames, super-selection rules, and quantum information. Rev Mod Phys 2007;79:555--609.

Barwise, J.; Seligman, J. 1997 Information Flow: The Logic of Distributed Systems (Cambridge Tracts in Theoretical Computer Science 44). Cambridge University Press, Cambridge, UK.

Fields, C.; Glazebrook, J. F. 2019 A mosaic of Chu spaces and Channel Theory I: Category-theoretic concepts and tools. *J. Expt. Theor. Artif. intell.* 31, 177--213.

Fields, C.; Glazebrook, J. F.; Marcian `o, A. (2022) Sequential measurements, topological quantum field theories, and topological quantum neural networks. Preprint arxiv:2205.13184 [quant-ph].

Fields, C.; Glazebrook, J. F.; Levin, M. 2022 Neurons as hierarchies of quantum reference frames. BioSystems 219: 104714.

Hohwy, J. 2016 The self-evidencing brain. No ^us 50(2), 259--285.

Kuchling, F.; Fields, C.; Levin, M. 2022 Metacognition as a consequence of competing evolutionary time scales. Entropy 24, 601.

Fields, C.; Glazebrook, J. F. 2020 Representing measurement as a thermodynamic symmetry breaking. Symmetry 12, 810.

Fields, C.; Glazebrook, J. F.; Marcian `o, A. 2021 Reference frame induced symmetry breaking on holographic screens. Symmetry 13, 408.

Landauer, R. 1961 Irreversibility and heat generation in the computing process. IBM J. Res. Dev. 5, 183--195.

Landauer, R. 1999 Information is a physical entity. Physica A 263, 63--67.

Bennett, C.H. 1982 The thermodynamics of computation. Int. J. Theor. Phys. 21, 905–940.

Tenenbaum, J.B., et al. 2011 How to grow a mind: Statistics, structure, and abstraction. Science 331(6022), 1279--1285.

Salakhutdinov, R., Tenenbaum, J. B., Torralba, A. 2013 Learning with hierarchical-deep models. IEEE Trans Pattern Anal Mach Intell 35(8), 1958--1971.

Tervo, D.G., Tenenbaum, J. B., Gershman, S. J. 2016 Toward the neural implementation of structure learning. Curr. Opin. Neurobiol. 37, 99--105.

Friston, K., Penny, W. 2011 Post hoc Bayesian model selection. NeuroImage 56(4), 2089--2099.

Conant, R. C., Ashby, W. R. 1970 Every Good Regulator of a system must be a model of that system. Int. J. Systems Sci. 1(2), 89--97.

Seth, A. K. 2014 The cybernetic Bayesian brain: from interoceptive inference to sensorimotor contingencies. In: T. Metzinger & J. M. Windt (Eds). Open MIND. Frankfurt am Main: MIND Group, Ch. 35.

Jaynes, E. T. 1957 Information theory and statistical mechanics. Phys. Rev. Ser. II, 106(4), 620--630.

Sakthivadivel, D.A.R. 2022 A constraint geometry for inference and integration. Preprint arXiv:2203.08119.

Schmidhuber, J. 2010 Formal theory of creativity, fun, and intrinsic motivation (1990-2010). IEEE Trans. Autonom. Mental Devel. 2(3), 230--247.

Ungerleider, L.G., Haxby, J. V. 1994 ``What'' and ``where'' in the human brain. Curr. Opin. Neurobiol. 4(2), 157--165.

Winn, J. Bishop, C. M. 2005 Variational message passing. J. Mach. Learn. Res. 6, 661--694.

Friston, K., Parr, T., de Vries, B. 2017 The graphical brain: Belief propagation and active inference. Netw. Neurosci. 1(4), 381--414.

Friston, K., Buzsaki, G. 2016 The functional anatomy of time: What and when in the brain. Trends Cogn. Sci. 20(7), 500--511.

Yedidia, J.S.,Freeman, W. T., Weiss, Y. 2005 Constructing free-energy approximations and generalized belief propagation algorithms. IEEE Trans. Inform. Th. 51(7), 2282--2312.

Dauwels, J. 2007 On variational message passing on factor graphs. In IEEE International Symposium on Information Theory, 2007.

Zhang, C. et al. 2018 Advances in variational inference. IEEE Trans. Pattern Anal. Mach. Intell. 41(8), 2008--2026.

Parr, T., et al., 2019 Neuronal message passing using mean-field, Bethe, and marginal approximations. Sci. Rep. 9(1), 1889.

Beal, M.J. 2003 Variational Algorithms for Approximate Bayesian Inference. PhD. Thesis, University College London.

Mathews, J.; Levin, M. 2017 Gap junctional signaling in pattern regulation: Physiological network connectivity instructs growth and form. Dev. Neurobiol. 77(5), 643--673.

Yamashita, Y. M.; Inaba, M.; Buszczak, M. 2018 Specialized intercellular communications via cytonemes and nanotubes. Annu. Rev. Cell Devel. Biol. 34, 59--84.

Naphade, S., et al. 2015 Brief reports: Lysosomal cross-correction by hematopoietic stem cell-derived macrophages via tunneling nanotubes. Stem Cells 33(1), 301--309.

Wang, X., et al. 2010 Animal cells connected by nanotubes can be electrically coupled through interposed gap-junction channels. Proc. Natl. Acad. Sci. USA 107(40), 17194--17199.

Turner, J.S. 2011 Termites as models of swarm cognition. Swarm Intell. 5(1), 19--43.

Deisboeck, T. S.; Couzin, I. D. 2009 Collective behavior in cancer cell populations. Bioessays 31(2), 190--197.

Couzin, I. D. 2009 Collective cognition in animal groups. Trends Cogn. Sci. 13(1), 36--43.

Shapiro, J. A. 1995 The significances of bacterial colony patterns. Bioessays 17(7), 597--607.

Shapiro, J.A. 1998 Thinking about bacterial populations as multicellular organisms. Annu. Rev. Microbiol. 52, 81--104.

Friston, K.; Levin, M.; Sengupta, B.; Pezzulo, G. 2015 Knowing one’s place: A free-energy approach to pattern
regulation. J. R. Soc. Interface 12, 20141383.

Pezzulo, G.; Levin, M. 2015 Re-membering the body: Applications of computational neuroscience to the top-down control of regeneration of limbs and other complex organs. Integr. Biol. (Cambridge) 7, 1487--1517.

Pezzulo, G.; Levin, M. 2016 Top-down models in biology: Explanation and control of complex living systems above the molecular level. J. R. Soc. Interface 13, 2016.0555.

Harris, A. K. 2018 The need for a concept of shape homeostasis. Biosystems 173, 65--72.

Palacios, E. R.; Razi, A.; Parr, T.; Kirchoff, M.; Friston, K. 2020 On Markov blankets and hierarchical self-organization. J. Theor. Biol. 486, 110089.

Barrat, A.; Barth 'elemy, M.; Vespignani, A. 2008 Dynamical processes on complex networks. Cambridge University Press, Cambridge UK.

Rubinov, M.; Sporns, O. 2010 Complex network measures of brain connectivity: Uses and interpretations. NeuroImage 52, 1059--1069.

Latham, P.; Dayan, P. 2005 Touch 'e: the feeling of choice. Nature Neuroscience 8(4), 408--409.

Parr, T., Da Costa, L., Friston, K. 2020 Markov blankets, information geometry and stochastic thermodynamics. Philos. Trans. A Math. Phys. Eng. Sci. 378(2164), 20190159.

Da Costa, L. et al. 2021 Bayesian mechanics for stationary processes. Proc. Math. Phys. Eng. Sci. 477(2256), 20210518.

Fields, C.; Glazebrook, J. F.; Levin, M. 2021 Minimal physicalism as a scale-free substrate for cognition and consciousness. Neurosci. Cons. 7(2), niab013.

Levin, M. 2019 The computational boundary of a ``self'': Developmental bioelectricity drives multicellularity and scale-free cognition. Front. Psychol. 10, 1688.

Fields, C. 2018 Some consequences of the thermodynamic cost of system identification. Entropy 20, 797.

Fields, C.; Glazebrook, J. F. 2022 Information flow in context-dependent hierarchical Bayesian inference. *J. Expt. Theor. Artif. intell.* 34, 111--142.

Ashby, W.R. Introduction to Cybernetics. London: Chapman and Hall, 1956.

Moore, E. F. Gedanken experiments on sequential machines. In: Shannon, C. W.; McCarthy, J. (Eds.) Autonoma Studies. Princeton, NJ: Princeton University Press, pp. 129–155.

Weber, A., Varela, F. 2000 Life after Kant: Natural Purposes and the Autopoietic Foundations of Biological Individuality. Phenomenol. Cogn. Sci. 1, 97--125.

Kiebel, S. J.; Friston, K. J. 2011 Free energy and dendritic self-organization. Front. Syst. Neurosci. 5, 80.

Branco, T.; Clark, B. A.; Hausser, M. 2010 Dendritic discrimination of
temporal input sequences in cortical neurons. Science 329(5999), 1671--1675.

Fields, C.; Levin, M. 2021 Metabolic limits on classical information processing by biological cells. BioSystems 209, 104513.

Sengupta, B., K. Friston 2018 How robust are deep neural networks? Preprint arxiv:1804.11313.

Zurek, W. H. 2003 Decoherence, einselection, and the quantum origins of the classical. Rev. Mod. Phys. 75, 715--775.

Schlosshauer M. 2007 Decohenece and the Quantum to Classical Transition. Springer, Berlin.

Fields, C., Levin, M. 2020 Integrating evolutionary and developmental thinking into a scale-free biology. BioEssays 42, 1900228.

Fields, C., Levin, M. 2020 Does evolution have a target morphology? Organisms 4, 57--76.

Campbell, J. O. 2016 Universal Darwinism as a process of Bayesian inference. Front. Syst. Neurosci. 10, 49.

Ramirez, J. C.; Marshall, J. A. R. 2017 Can natural selection encode Bayesian priors? J. Theor. Biol. 426, 57--66.

Da Costa, L., et al. 2020 Natural selection finds natural gradient. Preprint arXiv:2001.08028.

Vanchurin, V., et al. 2022 Toward a theory of evolution as multilevel learning. Proc. Natl. Acad. Sci. USA 119(6), e2120037119.

Frank, S. A. 2012 Natural selection V. How to read the fundamental equations of evolutionary change in terms of information theory. J. Evol. Biol. 25(12), 2377--2396.

Sella, G.; Hirsh, A. E. 2005 The application of statistical physics to evolutionary biology. Proc. Natl. Acad. Sci. USA 102(27), 9541--9546.

Atiyah, M. 1988 Topological quantum field theory. Pub. Math. IH `ES 68, 175--186.

Hoel, E. P., Albantakis, L., Tononi, G. 2013 Quantifying causal emergence shows that macro can beat micro.
 Proc. Natl. Acad. Sci. USA 110, 19790--19795.

Hoel, E. P. 2017 When the map is better than the territory. Entropy 19, 188.

Hoel, E.; Levin, M. 2020 Emergence of informative higher scales in biological systems: A computational toolkit for optimal prediction and control. Commun. Integr. Biol. 13(1), 108--118.

Hoel, E.P. 2018 Agent above, atom below: How agents causally emerge from their underlying microphysics. In: Wandering Towards a Goal: How Can Mindless Mathematical Laws Give Rise to Aims and Intention?. A. Aguirre,
B. Foster, and Z. Merali (Eds.) Springer International Publishing: Cham, pp. 63--76.

Albantakis, L., et al. 2017 What caused what? An irreducible account of actual causation. Preprint arXiv:1708.06716.

Hoel, E.P., et al. 2016 Can the macro beat the micro? Integrated information across spatiotemporal scales. Neurosci. Cons. 2016, niw012.

Clif, O.M., et al. 2017 Quantifying long-range interactions and coherent structure in multi-agent dynamics. Artif. Life 23(1), 34--57.

Wibral, M., et al. 2014 Local active information storage as a tool to understand distributed neural information processing. Front. Neuroinform. 8, 1.

Wang, X.R., et al. 2012 Quantifying and tracing information cascades in swarms. PLoS One 7(7), e40084.

Lizier, J.T., et al. 2011 Multivariate information-theoretic measures reveal directed information structure and task relevant changes in fMRI connectivity. J. Comput. Neurosci. 30(1), 85--107.

Gidon, A.; Zolnik, T.A.; Fidzinski, P.; Bolduan, F.; Papoutsi, A.; Poirazi, P.; Holtkamp, M.; Vida, I.; Larkum, M. E. 2020 Dendritic action potentials and computation in human layer 2/3 cortical neurons. Science 367, 83--87.

Milner, B.; Corkin, S; Teuber, H. L. 1968 Further analysis of the hippocampal amnesic syndrome: Fourteen year follow-up study of H.M. Neuropsychologia 1968(6), 215--234.

O'Keefe, J.; Dostrovsky, J. 1971 The hippocampus as a spatial map. Preliminary evidence from unit activity in the freely-moving rat. Brain Res. 34(1), 171--175.

Buzs 'aki, G.; Chen, L. S.; Gage, F. 1990 Spatial organization of physiological activity in the hippocampal region: Relevance to memory formation. Prog. Brain Res. 83, 257--268.

O'Keefe, J.; Recce, M. L. 1993 Phase relationship between hippocampal place units and the EEG theta rhythm. Hippocampus 3(3), 317--330.

Buzs 'aki, G. 1998 Memory consolidation during sleep: a neurophysiological perspective. J. Sleep Res. 7 Suppl. 1, 17--23.

Burgess, N., et al. 2000 Predictions derived from modelling the hippocampal role in navigation. Biol. Cybern. 83(3), 301--312.

Burgess, N.; Maguire, E. A.; O'Keefe, J. 2002 The human hippocampus and spatial and episodic memory. Neuron 35(4), 625--641.

Davis, M. H.; Johnsrude, I. S. 2003 Hierarchical processing in spoken language comprehension. J. Neurosci. 23(8), 3423--3431.

Dragoi, G.; Buzs 'aki, G. 2006 Temporal encoding of place sequences by hippocampal cell assemblies. Neuron 50(1), 145--157.

Sejnowski, T. J.; Paulsen, O. 2006 Network oscillations: Emerging computational principles. J. Neurosci. 26(6), 1673--1676.

Burgess, N.; Barry, C.; O'Keefe, J. 2007 An oscillatory interference model of grid cell firing. Hippocampus 17(9), 801--812.

Wittner, L., et al. 2007 Three-dimensional reconstruction of the axon arbor of a CA3 pyramidal cell recorded and filled in vivo. Brain Struct. Funct. 212(1), 75--83.

Moser, E.I.; Kropf, E.; Moser, M. B. 2008 Place cells, grid cells, and the brain's spatial representation system. Annu. Rev. Neurosci. 31, 69--89.

Buzs 'aki, G.; Moser, E. T. 2013 Memory, navigation and theta rhythm in the hippocampal-entorhinal system. Nature Neurosci. 16(2), 130--138.

Bush, D., et al. 2015 Using grid cells for navigation. Neuron 87(3), 507--520.

Stachenfeld, K.L.; Botvinick, M. M.; Gershman, S. J. 2017 The hippocampus as a predictive map. Nature Neurosci. 20(11), 1643--1653.

Barron, H.C.; Auksztulewicz, R.; Friston, K. 2020 Prediction and memory: A predictive coding account. Prog. Neurobiol. 192, 101821.

Garrido, M.I., et al. 2007 Evoked brain responses are generated by feedback loops. Proc. Natl. Acad. Sci. USA 104(52), 20961--20966.

Hasson, U., et al. 2008 A hierarchy of temporal receptive windows in human cortex. J. Neurosci. 28(10), 2539--2550.

Kiebel, S.J.; Daunizeau, J.; Friston, K. 2008 A hierarchy of time-scales and the brain. PLoS Comput. Biol. 4, e1000209.

Cocchi, L., et al. 2016 A hierarchy of timescales explains distinct effects of local inhibition of primary visual cortex and frontal eye fields. eLife 5, e15252.

Wang, X.-J.; Kennedy, H. 2016 Brain structure and dynamics across scales: In search of rules. Curr. Opin. Neurobiol. 37, 92--98.

Pezzulo, G., et al. 2014 Internally generated sequences in learning and executing goal-directed behavior. Trends Cogn. Sci. 18(12), 647--657.

Kaplan, R.; K.J. Friston, K. J. 2018 Planning and navigation as active inference. Biol Cybern. 112(4), 323--343.

Friston, K.; Buzs 'aki, G. 2016 The functional anatomy of time: What and when in the brain. Trends Cogn. Sci. 20, 500--511.

Farhi, E., Neven, H. 2018 Classification with quantum neural networks on near-term processors. Preprint arXiv:1802.06002.

Beer, K., Bondarenko, D., Farrelly, T., Osborne, T. J., Salzmann, R., Scheiermann, D. 2020 Training deep quantum neural networks. Nature Comm 11(1), 1--6.

Baianu, I.; Glazebrook, J. F.; Brown, R. 2009 Algebraic topology foundations of supersymmetry and symmetry breaking in quantum field theory and quantum gravity: A review. Symmet. Integra. Geom. Meth. Applic. (SIGMA) 5, 051.

Rovelli, C.; Smolin, L. 1995 Spin networks and quantum gravity. Phys. Rev. D 52, 5743--5759. 

Jackiw, R. 1985 Lower dimensional gravity. Nucl. Phys. B 252, 343--356.

Teitelboim, C. 1983 Gravitation and hamiltonian structure in two spacetime dimensions. Phys. Lett. B 126, 41--45.

Gresnigt, N. Marciano, A. and Zappala, A. 2022 On the dynamical emergence of $SU_q (2)$ from the regularization of $2+1D$ gravity with cosmological constant. Preprint arXiv:2201.01726 [gr-qc].

Turaev, V.G. and Viro, O.Y. 1992 State sum invariants of 3-manifolds and quantum 6j-symbols. Topology 31(4), 865--902.

Turaev, V.G. 1994 Quantum Invariants of Knots and $3$-manifolds. de Gruyer, New York.

Ooguri, H. 1992 Topological lattice models in four dimensions. Mod. Phys. Lett. A 7, 2799--2810.

Crane, L.; Yetter, D. 1993 A Categorial construction of $4-D$ topological quantum field theories. In: Quantum Topology, L. Kauffman and R. Baadhio (Eds.) World Scientific, Singapore, pp. 120--123. 

Crane, L.; Kauffman, L.; Yetter, D. 1997 State-sum Invariants of $4$-Manifolds I. J. Knot Theor. Ramifications 6, 177--234. 

Lulli, M.; Marciano, A.; Zappala, E. 2022 In preparation.

Lulli, M.; Marciano, A.; Shan, X. 2021 Stochastic quantization of general relativity `a la Ricci-flow.
Preprint arXiv:2112.01490 [gr-qc].

Ponzano, G.; Regge, T. 1968 Semiclassical limit of Racah coefficients. In: Spectroscopy and Group Theoretical Methods in Physics, F. Bloch (Ed.) North-Holland, Amsterdam.

Bennett, C.H. 2003 Notes on Landauer's principle, reversible computation, and Maxwell's Demon. Stud. Hist. Phil. Sci. B 34(3), 501--510.

Jarzynski, C. 1997 Nonequilibrium equality for free energy differences. Phys. Rev. Lett. 78(14), 2690--2693.

Crooks, G.E. 2007 Measuring thermodynamic length. Phys. Rev. Lett. 99(10), 100602.

Still, S., et al. 2012 Thermodynamics of prediction. Phys. Rev. Lett. 109(12), 120604.

Scellier, B.; Bengio, Y. 2017 Equilibrium propagation: Bridging the gap between energy-based models and backpropagation. Front. Comput. Neurosci. 11, 24.

Millidge, B.; Tschantz, A.; Buckley, C. L. 2020 Predictive coding approximates backprop along arbitrary computation graphs. Preprint arXiv:2006.04182.

Marino, J. 2021 Predictive coding, variational autoencoders, and biological connections. Neural Comput. 34(1), 1--44.

Salvatori, T., et al. 2021 Reverse differentiation via predictive coding. Preprint arXiv:2103.04689.

Friston, K. 2008 Hierarchical models in the brain. PLoS Comput. Biol. 4(11), e1000211.

Randel, N., et al. 2015 Inter-individual stereotypy of the Platynereis larval visual connectome. eLife 4, e08069.

Jekely, G.; Keijzer, F.; Godfrey-Smith, P. 2015 An option space for early neural evolution. Philos. Trans. R. Soc. Lond. B Biol. Sci. 370(1684), 2015.0181.

Keijzer, F.; van Duijn, M.; Lyon, P. 2013 What nervous systems do: Early evolution, input-output, and the skin brain thesis. Adapt. Behav. 21(2), 67--85.

Clawson, W. P.; Levin, M. 2022 Endless forms most beautiful: Teleonomy and the bioengineering of chimeric and synthetic organisms. Biol. J. Linnean Soc. in press.

Sole, R.; Moses, M.; Forrest, S. 2019 Liquid brains, solid brains. Philos. Trans. R. Soc. Lond. B Biol. Sci. 374(1774), 20190040.

Macia, J.; Vidiella, B; Sole, R. V. 2017 Synthetic associative learning in engineered multicellular consortia. J. R. Soc. Interface 14(129), 20170158.

Kriegman, S., et al. 2021 Kinematic self-replication in reconfigurable organisms. Proc. Natl. Acad. Sci. USA 118(49), e2112672118.

Blackiston, D.; Lederer, E.; Kriegman, S.; Garnier, S.; Bongard, J.; Levin, M. 2021 A cellular platform for the development of synthetic living machines. Sci. Robot. 6, eabf1571.

Levin, M. 2021 Life, death, and self: Fundamental questions of primitive cognition viewed through the lens of body plasticity and synthetic organisms. Biochem. Biophys. Res. Commun. 564, 114--133.

Kriegman, S.; Blackiston, D.; Levin, M.; Bongard, J. 2020 A scalable pipeline for designing reconfigurable organisms. Proc. Natl. Acad. Sci. USA 117, 1853--1859.

## Bibliography

- {{cite key="mead:90" text="mead:90"}}  ().
- {{cite key="dff:92" text="dff:92"}}  ().
- {{cite key="schuman:17" text="schuman:17"}}  ().
- {{cite key="tang:19" text="tang:19"}}  ().
- {{cite key="butz:09" text="butz:09"}}  ().
- {{cite key="carulli:11" text="carulli:11"}}  ().
- {{cite key="hogan:20" text="hogan:20"}}  ().
- {{cite key="runge:20" text="runge:20"}}  ().
- {{cite key="indiveri:15" text="indiveri:15"}}  ().
- {{cite key="shatz:90" text="shatz:90"}}  ().
- {{cite key="rakic:94" text="rakic:94"}}  ().
- {{cite key="petanjik:11" text="petanjik:11"}}  ().
- {{cite key="sandin:14" text="sandin:14"}}  ().
- {{cite key="howard:22" text="howard:22"}}  ().
- {{cite key="aertsen:89" text="aertsen:89"}}  ().
- {{cite key="parr:20" text="parr:20"}}  ().
- {{cite key="nakagaki:00" text="nakagaki:00"}}  ().
- {{cite key="blackison:08" text="blackison:08"}}  ().
- {{cite key="baluska:10" text="baluska:10"}}  ().
- {{cite key="stal:12" text="stal:12"}}  ().
- {{cite key="vandenberg:12" text="vandenberg:12"}}  ().
- {{cite key="muller:17" text="muller:17"}}  ().
- {{cite key="yokawa:18" text="yokawa:18"}}  ().
- {{cite key="murugan:21" text="murugan:21"}}  ().
- {{cite key="friston:10a" text="friston:10a"}}  ().
- {{cite key="friston:13a" text="friston:13a"}}  ().
- {{cite key="friston:19" text="friston:19"}}  ().
- {{cite key="pearl:88" text="pearl:88"}}  ().
- {{cite key="clark:17" text="clark:17"}}  ().
- {{cite key="marciano:21" text="marciano:21"}}  ().
- {{cite key="friston:05" text="friston:05"}}  ().
- {{cite key="friston:06" text="friston:06"}}  ().
- {{cite key="friston:07" text="friston:07"}}  ().
- {{cite key="friston:17" text="friston:17"}}  ().
- {{cite key="ramstead:18" text="ramstead:18"}}  ().
- {{cite key="ramstead:19" text="ramstead:19"}}  ().
- {{cite key="kuchling:20" text="kuchling:20"}}  ().
- {{cite key="hoffman:15" text="hoffman:15"}}  ().
- {{cite key="ramstead:22" text="ramstead:22"}}  ().
- {{cite key="ffgl:21" text="ffgl:21"}}  ().
- {{cite key="fm:20" text="fm:20"}}  ().
- {{cite key="addazi:21" text="addazi:21"}}  ().
- {{cite key="hooft:83" text="hooft:83"}}  ().
- {{cite key="susskind:95" text="susskind:95"}}  ().
- {{cite key="bousso:02" text="bousso:02"}}  ().
- {{cite key="aharonov:84" text="aharonov:84"}}  ().
- {{cite key="bartlett:07" text="bartlett:07"}}  ().
- {{cite key="barwise:97" text="barwise:97"}}  ().
- {{cite key="fg:19a" text="fg:19a"}}  ().
- {{cite key="fgm:22" text="fgm:22"}}  ().
- {{cite key="fgl:22" text="fgl:22"}}  ().
- {{cite key="hohwy:16" text="hohwy:16"}}  ().
- {{cite key="kfl:22" text="kfl:22"}}  ().
- {{cite key="fg:20a" text="fg:20a"}}  ().
- {{cite key="fgm:21" text="fgm:21"}}  ().
- {{cite key="landauer:61" text="landauer:61"}}  ().
- {{cite key="landauer:99" text="landauer:99"}}  ().
- {{cite key="bennett:82" text="bennett:82"}}  ().
- {{cite key="tenenbaum:11" text="tenenbaum:11"}}  ().
- {{cite key="salakhutdinov:13" text="salakhutdinov:13"}}  ().
- {{cite key="tervo:16" text="tervo:16"}}  ().
- {{cite key="friston:11" text="friston:11"}}  ().
- {{cite key="conant:70" text="conant:70"}}  ().
- {{cite key="seth:14" text="seth:14"}}  ().
- {{cite key="jaynes:57" text="jaynes:57"}}  ().
- {{cite key="sakthivadivel:22" text="sakthivadivel:22"}}  ().
- {{cite key="schmidhuber:10" text="schmidhuber:10"}}  ().
- {{cite key="ungerleider:94" text="ungerleider:94"}}  ().
- {{cite key="winn:05" text="winn:05"}}  ().
- {{cite key="friston:16" text="friston:16"}}  ().
- {{cite key="yedida:05" text="yedida:05"}}  ().
- {{cite key="dauwels:07" text="dauwels:07"}}  ().
- {{cite key="zhang:18" text="zhang:18"}}  ().
- {{cite key="parr:19" text="parr:19"}}  ().
- {{cite key="beal:03" text="beal:03"}}  ().
- {{cite key="mathews:17" text="mathews:17"}}  ().
- {{cite key="yamashita:18" text="yamashita:18"}}  ().
- {{cite key="naphade:15" text="naphade:15"}}  ().
- {{cite key="wang:10" text="wang:10"}}  ().
- {{cite key="turner:11" text="turner:11"}}  ().
- {{cite key="deisboeck:09" text="deisboeck:09"}}  ().
- {{cite key="couzin:09" text="couzin:09"}}  ().
- {{cite key="shapiro:95" text="shapiro:95"}}  ().
- {{cite key="shapiro:98" text="shapiro:98"}}  ().
- {{cite key="friston:15" text="friston:15"}}  ().
- {{cite key="pezzulo:15" text="pezzulo:15"}}  ().
- {{cite key="pezzulo:16" text="pezzulo:16"}}  ().
- {{cite key="palacios:20" text="palacios:20"}}  ().
- {{cite key="barrat:08" text="barrat:08"}}  ().
- {{cite key="sporns:10" text="sporns:10"}}  ().
- {{cite key="latham:05" text="latham:05"}}  ().
- {{cite key="parr:20a" text="parr:20a"}}  ().
- {{cite key="dacosta:21" text="dacosta:21"}}  ().
- {{cite key="fgl:21" text="fgl:21"}}  ().
- {{cite key="levin:19" text="levin:19"}}  ().
- {{cite key="fields:18" text="fields:18"}}  ().
- {{cite key="fg:21" text="fg:21"}}  ().
- {{cite key="ashby:56" text="ashby:56"}}  ().
- {{cite key="moore:56" text="moore:56"}}  ().
- {{cite key="weber:00" text="weber:00"}}  ().
- {{cite key="kiebel:11" text="kiebel:11"}}  ().
- {{cite key="branco:10" text="branco:10"}}  ().
- {{cite key="fl:21" text="fl:21"}}  ().
- {{cite key="sengupta:18" text="sengupta:18"}}  ().
- {{cite key="zurek:03" text="zurek:03"}}  ().
- {{cite key="schloss:07" text="schloss:07"}}  ().
- {{cite key="fl:20a" text="fl:20a"}}  ().
- {{cite key="fl:20b" text="fl:20b"}}  ().
- {{cite key="campbell:16" text="campbell:16"}}  ().
- {{cite key="ramirez:17" text="ramirez:17"}}  ().
- {{cite key="daCosta:20" text="daCosta:20"}}  ().
- {{cite key="vanchurin:22" text="vanchurin:22"}}  ().
- {{cite key="frank:12" text="frank:12"}}  ().
- {{cite key="sella:05" text="sella:05"}}  ().
- {{cite key="atiyah:88" text="atiyah:88"}}  ().
- {{cite key="hoel:13" text="hoel:13"}}  ().
- {{cite key="hoel:17" text="hoel:17"}}  ().
- {{cite key="hoel:20" text="hoel:20"}}  ().
- {{cite key="hoel:18" text="hoel:18"}}  ().
- {{cite key="albantakis:17" text="albantakis:17"}}  ().
- {{cite key="hoel:16" text="hoel:16"}}  ().
- {{cite key="cliff:17" text="cliff:17"}}  ().
- {{cite key="wibral:14" text="wibral:14"}}  ().
- {{cite key="wang:12" text="wang:12"}}  ().
- {{cite key="lizier:11" text="lizier:11"}}  ().
- {{cite key="gidon:20" text="gidon:20"}}  ().
- {{cite key="milner:68" text="milner:68"}}  ().
- {{cite key="oKeefe:71" text="oKeefe:71"}}  ().
- {{cite key="buzsaki:90" text="buzsaki:90"}}  ().
- {{cite key="oKeefe:93" text="oKeefe:93"}}  ().
- {{cite key="buzsaki:98" text="buzsaki:98"}}  ().
- {{cite key="burgess:00" text="burgess:00"}}  ().
- {{cite key="burgess:02" text="burgess:02"}}  ().
- {{cite key="davis:03" text="davis:03"}}  ().
- {{cite key="dragoi:06" text="dragoi:06"}}  ().
- {{cite key="sejnowski:06" text="sejnowski:06"}}  ().
- {{cite key="burgess:07" text="burgess:07"}}  ().
- {{cite key="wittner:07" text="wittner:07"}}  ().
- {{cite key="moser:08" text="moser:08"}}  ().
- {{cite key="buzsaki:13" text="buzsaki:13"}}  ().
- {{cite key="bush:15" text="bush:15"}}  ().
- {{cite key="stachenfeld:17" text="stachenfeld:17"}}  ().
- {{cite key="barron:20" text="barron:20"}}  ().
- {{cite key="garrido:07" text="garrido:07"}}  ().
- {{cite key="hasson:08" text="hasson:08"}}  ().
- {{cite key="kiebel:08" text="kiebel:08"}}  ().
- {{cite key="cocchi:16" text="cocchi:16"}}  ().
- {{cite key="wang:16" text="wang:16"}}  ().
- {{cite key="pezzulo:14" text="pezzulo:14"}}  ().
- {{cite key="kaplan:18" text="kaplan:18"}}  ().
- {{cite key="friston-buz:16" text="friston-buz:16"}}  ().
- {{cite key="farhi:18" text="farhi:18"}}  ().
- {{cite key="beer:20" text="beer:20"}}  ().
- {{cite key="baianu:09" text="baianu:09"}}  ().
- {{cite key="RS" text="RS"}}  ().
- {{cite key="ja:85" text="ja:85"}}  ().
- {{cite key="tei:83" text="tei:83"}}  ().
- {{cite key="gre:22" text="gre:22"}}  ().
- {{cite key="tu:92" text="tu:92"}}  ().
- {{cite key="tu:94" text="tu:94"}}  ().
- {{cite key="o:92" text="o:92"}}  ().
- {{cite key="cra:93" text="cra:93"}}  ().
- {{cite key="cra:97" text="cra:97"}}  ().
- {{cite key="LMZ" text="LMZ"}}  ().
- {{cite key="LuMa" text="LuMa"}}  ().
- {{cite key="po:68" text="po:68"}}  ().
- {{cite key="bennett:03" text="bennett:03"}}  ().
- {{cite key="jarzynski:97" text="jarzynski:97"}}  ().
- {{cite key="crooks:07" text="crooks:07"}}  ().
- {{cite key="still:12" text="still:12"}}  ().
- {{cite key="scellier17" text="scellier17"}}  ().
- {{cite key="millidge:20" text="millidge:20"}}  ().
- {{cite key="marino:21" text="marino:21"}}  ().
- {{cite key="salvatori:21" text="salvatori:21"}}  ().
- {{cite key="friston:08hier" text="friston:08hier"}}  ().
- {{cite key="randel:15" text="randel:15"}}  ().
- {{cite key="jekely:15" text="jekely:15"}}  ().
- {{cite key="keijzer:13" text="keijzer:13"}}  ().
- {{cite key="clawson:22" text="clawson:22"}}  ().
- {{cite key="sole:19" text="sole:19"}}  ().
- {{cite key="macia:17" text="macia:17"}}  ().
- {{cite key="kriegman:21" text="kriegman:21"}}  ().
- {{cite key="blackiston:21" text="blackiston:21"}}  ().
- {{cite key="levin:21c" text="levin:21c"}}  ().
- {{cite key="kriegman:20" text="kriegman:20"}}  ().
