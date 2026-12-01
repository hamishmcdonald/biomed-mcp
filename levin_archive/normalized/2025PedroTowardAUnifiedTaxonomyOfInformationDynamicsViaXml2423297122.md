---
title: "Toward a unified taxonomy of information dynamics via Integrated Information Decomposition"
year: "2025"
doi: "10.1073/pnas.2423297122"
source_format: "xml"
source_path: "levin_archive/papers/2025PedroTowardAUnifiedTaxonomyOfInformationDynamicsVia.xml"
quality: "ok"
quality_reasons: ""
---

# Toward a unified taxonomy of information dynamics via Integrated Information Decomposition

## Abstract

Complex systems, from the human brain to the global economy, are made of multiple elements that interact dynamically, often giving rise to collective behaviors that are not readily predictable from the “sum of the parts.” To advance our understanding of how this can occur, here we present a mathematical framework to disentangle and quantify different “modes” of information storage, transfer, and integration in complex systems. This framework reveals previously unreported collective behavior phenomena in experimental data across scientific fields, and provides principles to classify and formally relate diverse measures of dynamical complexity and information processing.

How can we best characterize the plethora of dynamical phenomena that can emerge in a system of interacting components? Progress on this question seems critical to support advances in our ability to understand, predict, and control complex systems such as the central nervous system ({{cite key="r1" label="1." text="1."}}), the global climate ({{cite key="r2" doi="10.1038/s41467-019-10105-3" pmid="31201306" label="2." text="2."}}), macroeconomics ({{cite key="r3" label="3." text="3."}}), and many others.

Various one-dimensional metrics have been proposed to assess the dynamical complexity of processes (e.g. refs. {{cite key="r4" label="4." text="4."}} and {{cite key="r5" doi="10.1063/1.1530990" pmid="12675408" label="5." text="5."}}). An interesting case of this is found in the neuroscience literature, where it has been proposed that a key feature of the neural dynamics underpinning advanced cognition, flexible behavior, and even the presence of consciousness, can be captured by a single number that accounts for the brain’s ability to “integrate information.” There have been several attempts to operationalize this notion, including the various Φ measures in integrated information theory (IIT) ({{cite key="r6" doi="10.1073/pnas.91.11.5033" pmid="8197179" label="6." text="6."}}–{{cite key="r9" doi="10.1371/journal.pcbi.1011465" pmid="37847724" label="9." text="9."}}) and causal density (CD) ({{cite key="r10" doi="10.1098/rsta.2011.0079" pmid="21893526" label="10." text="10."}}). However, these measures have been shown to behave inconsistently ({{cite key="r11" doi="10.1016/s1388-2457(03)00072-5" pmid="12804672" label="11." text="11."}}–{{cite key="r13" doi="10.1103/PhysRevE.100.032305" pmid="31640038" label="13." text="13."}}), making empirical applications difficult to interpret.

In addition to one-dimensional indicators of overall dynamical complexity, alternative approaches such as transfer entropy ({{cite key="r14" doi="10.1103/PhysRevLett.85.461" pmid="10991308" label="14." text="14."}}, {{cite key="r15" doi="10.1016/j.neuroimage.2010.02.059" pmid="20202481" label="15." text="15."}}) provide complementary insights by quantifying specific types of interactions between parts of the system, such as the strength and direction of information flow or information storage. However, in recent years it has become apparent that we are missing a conceptual framework for linking indicators of global dynamical complexity, and measures of part–part interactions. For example, what is the relationship of information transfer with information storage, or with the various proposed measures of dynamical complexity? Although individual relationships have been identified [for example, between transfer entropy and causal density ({{cite key="r10" doi="10.1098/rsta.2011.0079" pmid="21893526" label="10." text="10."}}) or geometric integrated information ({{cite key="r16" doi="10.1073/pnas.1603583113" pmid="27930289" label="16." text="16."}})], a unifying mathematical account that brings together each of these different dynamical phenomena remains missing.

A promising formalism to account for such diversity is the framework of Partial Information Decomposition (PID), which demonstrates how the information that two or more sources provide about a given target can be decomposed into redundant, unique, and synergistic components ({{cite key="r17" label="17." text="17."}}). Specifically, redundancy refers to information provided simultaneously by both sources, unique information is information provided by one source but not the other, and synergy is the information conveyed by both sources together but none of them in isolation. In their seminal work, Williams and Beer demonstrated how well-known measures of information dynamics—such as transfer entropy and active information storage ({{cite key="r18" label="18." text="18."}})—are themselves not monolithic, but rather they are aggregates of these fundamental “information atoms” ({{cite key="r17" label="17." text="17."}}). Earlier approaches had already recognized the difference between synergy and redundancy ({{cite key="r19" label="19." text="19."}}–{{cite key="r26" doi="10.1016/j.neuron.2005.03.026" pmid="15882648" label="26." text="26."}}), but a single “synergy-redundancy” balance index can be difficult to interpret when synergy and redundancy coexist({{cite key="r17" label="17." text="17."}}, {{cite key="r27" doi="10.1007/s10827-013-0458-4" pmid="23820856" label="27." text="27."}}, {{cite key="r28" doi="10.1016/j.tics.2023.11.005" pmid="38199949" label="28." text="28."}}). By quantifying each information atom separately, PID overcomes this limitation—though at the cost of introducing challenges related to operationalization and scalability. Despite these challenges, PID has found successful applications across a variety of systems, from cellular automata ({{cite key="r29" label="29." text="Finn C., 2018"}}, {{cite key="r30" doi="10.3390/e20100793" pmid="33265882" label="30." text="30."}}), artificial neural networks ({{cite key="r31" doi="10.1111/cogs.12142" pmid="25039535" label="31." text="31."}}–{{cite key="r33" doi="10.1073/pnas.2408125122" pmid="40042906" label="33." text="33."}}), to socioeconomic data ({{cite key="r34" doi="10.3390/e24101387" pmid="37420406" label="34." text="34."}}), gene interactions ({{cite key="r35" doi="10.1038/s41467-020-15968-5" pmid="32350282" label="35." text="35."}}), and neuroscience ({{cite key="r28" doi="10.1016/j.tics.2023.11.005" pmid="38199949" label="28." text="28."}}). However, the PID formalism suffers from a fundamental limitation: The taxonomy of information phenomena introduced by PID is only valid in scenarios with many sources of information but only a single target variable. This prevents PID from providing a full picture of the dynamics of complex systems, where many-to-many interactions are ubiquitous.

Here, we address this critical limitation by introducing a more extensive taxonomy of information dynamics through the *Integrated Information Decomposition* framework (ΦID). This framework reveals how widely used measures of information integration, transfer, and storage are aggregates of several qualitatively distinct types of information dynamics. As proof of concept, we analyze 1,053 datasets of multivariate time-series from a wide variety of biological, physical, social, and artificial systems ({{cite key="r36" doi="10.1038/s43588-023-00519-x" pmid="38177751" label="36." text="36."}}), demonstrating that the information-dynamic phenomena identified by ΦID can have substantial empirical consequences for real-world analyses and their interpretation.

## Integrated Information Decomposition: ΦID

## Decomposing Multivariate Information.

Consider a system composed of two interdependent elements that coevolve over time. If the system’s future state depends only on the preceding state (i.e. if its dynamics are Markovian), then the total amount of information carried from past to future is known as the *time-delayed mutual information** ({{cite key="r12" doi="10.3390/e21010017" pmid="33266733" label="12." text="12."}}), and can be quantified as the mutual information between past and future states of the system:

[1]TDMI=I(Xt;Xt+1)=I(Xt1,Xt2;Xt+11,Xt+12).Above, the superscripts 1 and 2 refer to the two elements of the system, and Xt=(Xt1,Xt2) is a shorthand notation for the system’s state at time t.

One can analyze the total information flow using the PID framework, which decomposes the mutual information between multiple sources and a target variable into unique (Un), redundant (Red), and synergistic (Syn) contributions—also known as “information atoms” ({{cite key="r17" label="17." text="17."}}). However, just as the strength of PID is its capacity to account for multiple sources of information, one of its main limitations is that it is restricted to considering only a single (potentially multivariate) target. Therefore, a direct application of PID to the TDMI would have to consider the past states of the system’s elements Xt1 and Xt2 as sources and the joint future state of the system Xt+1 as target. Specifically, focusing on how information flows from past to future, this account decomposes the information provided by past states Xt1 and Xt2 about the joint future state Xt+1, as

TDMI=Red(Xt1,Xt2;Xt+1)+Un(Xt1;Xt+1|Xt2)+Un(Xt2;Xt+1|Xt1)+Syn(Xt1,Xt2;Xt+1).Here, the first term corresponds to the redundant information provided by both Xt1 and Xt2 about the joint future state of the system Xt+1; the second and third terms refer to the unique information that only the past state Xt1 provides about the joint future state Xt+1 (and likewise for Xt2); and finally, the last term accounts for the synergistic information that the two elements’ past states provide about the system’s joint future, only when they are considered together. Unfortunately, this approach neglects the fact that the parts of the system are distinct not only in the past but also in the future—in other words, it can tell where the information is coming from, but not where it is going to. One partial solution would be to consider the time-reverse of the equation above, with both future states as sources and the joint past state as target. However, this leaves unsolved the underlying problem that PID cannot provide a unified decomposition of information across multiple sources and multiple targets simultaneously.

In order to obtain an encompassing description of the system’s dynamics, one must extend the PID approach to enable multitarget information decomposition. To address this issue, our strategy is to take a temporal perspective on PID itself, focusing on how the information encoded by the PID atoms may evolve over time. For instance, information that was uniquely encoded by one element of the system in the past may become redundantly encoded by two in the future, or synergistic information may subsequently become uniquely encoded by one of the elements—and so on. This intuition suggests that when decomposing information flow between past and future in a system of two elements, there are not four, but rather 16 distinct information atoms: each corresponding to a pair of the original four PID atoms evolving from past to future. The mathematical framework that describes this set of 16 information atoms and the relationships between them constitute our key contribution, Integrated Information Decomposition (ΦID). Accordingly, we denote each ΦID atom as a pair of PID atoms: e.g., the information that was carried redundantly in the past and becomes synergistic in the future corresponds to Red→Syn; and the synergistic information in the past that becomes unique to Xt+11 in the future corresponds to Syn→Un1; and so on.

Like the original PID atoms, the ΦID atoms are structured in a lattice, depicted in Fig. 1 (for a formal derivation see *Materials and Methods*). As a generalization of PID, ΦID inherits one of its main limitations: the need to specify additional ingredients to calculate the numerical value of these atoms. Just as the PID for two sources yields an underdetermined system of 3 equations for 4 atoms ({{cite key="r17" label="17." text="17."}}), ΦID specifies a system of 15 equations for 16 atoms—and therefore for computing these atoms one must provide one extra constraint. For PID, it is often the redundancy function that provides the needed constraint to allow computation of numerical values for the information atoms. Multiple redundancy functions have been proposed, each satisfying different combinations of desiderata ({{cite key="r37" doi="10.3390/e20040297" pmid="33265388" label="37." text="37."}}–{{cite key="r41" doi="10.1103/PhysRevE.107.054133" pmid="37329048" label="41." text="41."}}) (see ref. {{cite key="r42" label="42." text="42."}} for a categorization). The same can be done for ΦID by introducing a double-redundancy function—a multitarget extension of PID’s redundancy function. Hence, just like PID admit multiple redundancy functions, so the ΦID framework does not impose a particular functional form for the double-redundancy function, and hence different functional forms can be explored. In the sequel, we adopt the minimum mutual information (MMI) notion of redundancy from PID, which we extend to ΦID. See *Materials and Methods* for formal development of these ideas, and extension to systems of more than two components.

## An Extended Taxonomy for Information Dynamics in Complex Systems.

Based on ΦID, we propose an extended taxonomy of information dynamics according to six disjoint and qualitatively distinct phenomena (Fig. 2):

**Storage**: Information that remains in the same element or set of elements (including collective effect). Comprises Red → Red, Un1 → Un1, Un2 → Un2, and Syn → Syn.

**Copy**: Information that becomes duplicated. Comprises Un1 → Red, and Un2 → Red.

**Transfer**: Information that moves between elements. Comprises Un1 → Un2 and Un2 → Un1.

**Erasure**: Duplicated information that is pruned. Comprises Red → Un1 and Red → Un2.

**Downward causation**: Collective properties that define individual futures. Comprises Syn → Un1, Syn → Un2, and Syn → Red.

**Upward causation**: Collective properties that are defined by individuals. Comprises Un1 → Syn, Un2 → Syn, and Red → Syn.

While the downward causation mode has been discussed in the past ({{cite key="r43" doi="10.1103/PhysRevLett.116.238701" pmid="27341264" label="43." text="43."}}), upward causation and synergistic storage (Syn→Syn) have, to our knowledge, not been reported in the literature. In effect, while methods such as PID or multivariate Granger causality can effectively deal with multivariate target variables ({{cite key="r44" doi="10.1103/PhysRevE.81.041907" pmid="20481753" label="44." text="44."}}), they cannot untangle how each component of the target may be differently affected, and—more importantly—how sources may affect the target as a whole, without (or in addition to) affecting its parts. Overall, this taxonomy leads to less ambiguous and fully quantifiable descriptions of information dynamics in complex systems, in addition to grounding abstract concepts such as upward and downward causation,† and notions such as integrated information—as we discuss below.

## A Simple Example of Information Decomposition with ΦID.

As a first example of the kind of insight that Integrated Information Decomposition can provide, let us focus on the decomposition of a variable’s so-called active information storage (AIS) ({{cite key="r18" label="18." text="18."}}, {{cite key="r48" label="48." text="48."}}), which is defined as the TDMI of an individual part of the system (i.e. the mutual information between the present of one variable, Xt1, and its own future, Xt+11). To decompose AIS, consider that in PID the mutual information of a single source variable with the target is decomposed as the sum of redundancy (which is information that each source has about the target) and that source’s own unique information. Similarly, in ΦID AIS is decomposed in terms of redundancy and unique information, but now taking into account both past and future:

[2]AIS(X1)=I(Xt1;Xt+11)=Red→Red+Red→Un1+Un1→Red+Un1→Un1.Here, Red→Red corresponds to redundant information in the past of both parts that is present in the future of both parts; Red→Un1 is the redundant information in the past that is eliminated from the second element and hence is only conserved in Xt+11; and similarly for the remaining atoms.

Even with this simple example, ΦID already yields insights into the system’s information dynamics: Note that although Xt2,Xt+12 are not in this mutual information, I(Xt1;Xt+11) shares the Red→Red term with I(Xt2;Xt+12) by virtue of them being considered part of the same multivariate stochastic process. Therefore, if one uses simple mutual information as a measure of storage one may include information that is not stored exclusively in a given variable, resulting in a “double-counting” of the Red→Red atom which can lead to paradoxical conclusions: The sum of individual information storages exceeding the total information flow (TDMI).

More generally, ΦID can be used to decompose many other quantities of interest for complex systems analysis (Fig. 3). Such decompositions can help us both to understand existing measures and design new ones. In the following sections, we apply this line of reasoning and the ΦID framework to two prominent scenarios in complex systems analysis: the assessment of causal interactions between system components and the quantification of system-wide integrated information.

## Theoretical Implications

## Different Ways of Integrating Information.

Measures of integrated information, usually denoted by Φ, aim to quantify the degree to which the temporal evolution of a dynamical system depends on the interdependencies between its parts ({{cite key="r7" doi="10.1371/journal.pcbi.1000091" pmid="18551165" label="7." text="7."}}),‡ (see ref. {{cite key="r12" doi="10.3390/e21010017" pmid="33266733" label="12." text="12."}} for a review). Integrated information measures have been applied widely, most notably in the neuroscience of consciousness, but also to studies of diverse complex systems ({{cite key="r49" doi="10.48550/arXiv.1606.08313" label="49." text="49."}}–{{cite key="r51" doi="10.1063/5.0063384" pmid="35105139" label="51." text="51."}}). In this section, we investigate the concept of integrated information through the lens of ΦID.

ΦID reveals that there are multiple qualitatively different ways in which a multivariate dynamical process can integrate information—through different combinations of redundant, unique, and synergistic effects. To illustrate this, we focus on the so-called “whole-minus-sum” empirical integrated information metric ({{cite key="r52" doi="10.1371/journal.pcbi.1001052" pmid="21283779" label="52." text="52."}}), which for a simple 2-component system is calculated as§

[3]ΦWMS=I(Xt;Xt+1)−∑iI(Xti;Xt+1i).which reflects a balance between the information contained within the whole system (I(Xt;Xt+1)) and the information contained within the parts (I(Xt1;Xt+11) and I(Xt2;Xt+12)). We apply this metric to the following elementary examples of 2 binary variables (Fig. 4):

A copy transfer system, in which Xt1,Xt2,Xt+11 are i.i.d. fair coin flips, and Xt+12=Xt1 (i.e. the information of Xt1 is copied to Xt+12).

The downward XOR, in which Xt1,Xt2,Xt+12 are i.i.d. fair coin flips, and Xt+11≡Xt1+Xt2(mod2).

The parity-preserving random (PPR), in which Xt1,Xt2 are i.i.d. fair coin flips, and Xt+11+Xt+12≡Xt1+Xt2(mod2) (i.e. Xt+1 is a random string of the same parity as Xt).

Direct calculation shows that these three systems are “equally integrated:” ΦWMS=1 for all of them, which implies that the degree to which the dynamics of the whole cannot be perfectly predicted from the parts alone is equivalent ({{cite key="r12" doi="10.3390/e21010017" pmid="33266733" label="12." text="12."}}, {{cite key="r52" doi="10.1371/journal.pcbi.1001052" pmid="21283779" label="52." text="52."}}). However, a more nuanced analysis using ΦID reveals that these systems integrate information in qualitatively different ways. In effect, the integration in the copy system is entirely due to transfer dynamics (Un1→Un2); the downward XOR integrates information by transforming synergistic into unique information (Syn→Un1); and PPR due to persistent synergy in the past and future (Syn→Syn). All the other ΦID atoms in each system are zero (proofs in *SI Appendix*).

## Measures of Integrated Information Capture Multiple ΦID Atoms.

Within the IIT literature, researchers have proposed multiple measures aimed at quantifying to what extent a system is integrated as a whole, in terms of its parts influencing each other’s evolution over time ({{cite key="r53" doi="10.1371/journal.pcbi.1005123" pmid="27870846" label="53." text="53."}}). These measures, though superficially similar, are known to behave inconsistently, for reasons that are not always clear ({{cite key="r12" doi="10.3390/e21010017" pmid="33266733" label="12." text="12."}}). Here, we use ΦID to dissect and compare three existing measures of integrated information (ΦWMS, ψ, ΦG) and CD, bringing to light their similarities and differences.¶

To perform a systematic characterization, one can determine which measures are sensitive to which modes of information dynamics by calculating whether each measure is zero, positive, or negative for a system consisting of only one particular ΦID atom (Table 1; proofs in *SI Appendix*). By applying this strategy across different measures of integrated information, we find that each proposed measure captures a distinct combination of ΦID atoms: Although generally most of them capture synergistic effects and avoid (or penalize) redundant effects, they differ substantially.

The conclusion of this analysis is that these measures are not simply different approximations of a single concept of integration, but rather they are capturing intrinsically different aspects of the system’s information dynamics. While aggregate measures like these can be empirically useful, one should keep in mind that they are measuring combinations of different effects within the system’s information dynamics. Echoing the conclusions of ref. {{cite key="r12" doi="10.3390/e21010017" pmid="33266733" label="12." text="12."}}: These measures behave differently not only in practice but also in principle.

## A ΦID Account of Information Transfer.

Most methods of statistical causal discovery use the conditional mutual information# as their main building block. Here, we illustrate how the widely used transfer entropy (TE) ({{cite key="r15" doi="10.1016/j.neuroimage.2010.02.059" pmid="20202481" label="15." text="15."}}) can be decomposed in terms of ΦID, showing that it conflates qualitatively distinct effects in nonstraightforward ways. The TE from the system’s first to its second element, defined as TE(1→2):=I(Xt1;Xt+12|Xt2), can be decomposed as

[4]TE(1→2)=Syn→Red+Syn→Un2+Un1→Red+Un1→Un2.Of these, Un1→Un2 is the only “genuine” transfer term: All others correspond to redundant or synergistic effects involving both variables in past or future, which do not reflect any kind of transfer phenomena. This complicates the interpretation of TE as a fully general measure of information transfer.‖ Crucially, PID decomposition of the TE ({{cite key="r55" label="55." text="55."}}) cannot separate genuine transfer from duplication. Thanks to ΦID, we can isolate the part of TE that corresponds to genuine information transfer (Un1→Un2).

Additionally, Eq. **4** implies that the atom Syn→Red is accounted for in both TE(1→2) and TE(2→1). This has an important consequence: If one seeks to quantify the total causal influence within the system via adding up both TEs [a quantity known as unnormalized causal density (uCD) ({{cite key="r12" doi="10.3390/e21010017" pmid="33266733" label="12." text="12."}})], this may overestimate the interdependencies by double-counting this atom (Fig. 3). This overestimation is a known shortcoming of uCD, potentially exceeding the total TDMI ({{cite key="r16" doi="10.1073/pnas.1603583113" pmid="27930289" label="16." text="16."}}). ΦID reveals the reason for this overestimation (double-counting of Syn→Red), and provides a practical solution: We can correct uCD by subtracting the double-counted Syn→Red atom. Solving this problem may have important consequences in fields such as neuroscience, where the total TE of a brain region is a popular metric of hierarchical organization ({{cite key="r56" doi="10.1038/s41562-020-01003-6" pmid="33398141" label="56." text="56."}}, {{cite key="r57" doi="10.7554/eLife.88173" pmid="39022924" label="57." text="57."}}).

The decomposition of uCD via ΦID reveals another limitation of traditional causal discovery methods: They do not explicitly account for modes of information flow that involve synergy in the targets. Therefore, while these methods account for possible interactions of source variables, they neglect interactions in the targets—which are not considered jointly. As an example, take the parity-preserving system in Fig. 4: This system has zero TE and zero AIS, yet it clearly has dynamical structure (as picked up by ΦWMS). This is an example of information being carried purely in high-order effects, in a way that common measures like AIS and TE are unable to capture. More generally, we expect this to be particularly prevalent in systems with distinct micro- and macroscale behavior ({{cite key="r45" doi="10.1162/artl.2010.16.2.16204" pmid="20067405" label="45." text="45."}}, {{cite key="r46" doi="10.1371/journal.pcbi.1008289" pmid="33347467" label="46." text="46."}}, {{cite key="r58" doi="10.1103/PhysRevE.108.014304" pmid="37583178" label="58." text="58."}}).

## Popular Measures of Information Storage and Transfer Reflect Overlapping Phenomena.

We have already seen that transfer entropy is not a monolithic quantity, instead comprising four distinct types of information dynamics (Fig. 3). Crucially, observing nonzero TE is not diagnostic of which of its constituent atoms is present. This is because these four distinct atoms do not all need to be present together: The presence of any one of them will give rise to nonzero TE—and be interpreted as information transfer, despite the underlying phenomena being actually very heterogeneous. The same is also true for AIS: Nonzero AIS can also arise from any combination of four distinct ΦID atoms, and simply observing nonzero AIS will not provide insight about which phenomenon is responsible for the observed storage.

Crucially, information duplication (Un1→Red) is present in the conceptual decompositions of both TE and AIS. For AIS, Un1→Red fits the definition of “information that was present in X1 at time t, and is present in X1 also at t+1” (because at t+1 it is present in both X1 and X2). For TE, Un1→Red fits the definition of ‘information that was present in X1 at t, and is present in X2 at t+1” (because at t+1 it is present in both X1 and X2).

Since Un1→Red is sufficient for both AIS or TE, but necessary for neither, in a system without any Un1→Red it is still possible to observe both nonzero AIS and nonzero TE, and for them to be even correlated. However, an observed correlation could also be driven by presence of nonzero Un1→Red. In the extreme case of a system where the only type of information dynamics is duplication (Un1→Red), TE and AIS will be perfectly correlated: literally two names for the same phenomenon.

This realization has direct implications for both empirical and computational studies, where TE and AIS are routinely treated as independent read-outs of the system’s behavior and compared against each other ({{cite key="r59" doi="10.1016/j.celrep.2023.112844" pmid="37498741" label="59." text="59."}}–{{cite key="r61" doi="10.1371/journal.pcbi.1006957" pmid="31613882" label="61." text="61."}}). To what extent do such observations reflect genuinely different phenomena, versus two names for one and the same phenomenon? ΦID allows to disambiguate these possibilities. By isolating the Un1→Red atom, thanks to ΦID we can precisely quantify to what extent it drives the correlation between transfer entropy and active information storage.

## Applications to Empirical and Simulated Data

In this section, we showcase three applications of ΦID to simulated and real data, illustrating the capabilities of ΦID to yield new insights and solve practical problems. In each application, we calculate ΦID using the joint distribution p(Xt,Xt+1) estimated from the empirical data. As stated above, ΦID inherits PID’s limitation of requiring the additional specification of a double-redundancy function to enable the calculation of ΦID atoms. As in the case of PID, this underdetermination gives room to a range of options (see e.g. refs. {{cite key="r17" label="17." text="17."}}, {{cite key="r37" doi="10.3390/e20040297" pmid="33265388" label="37." text="37."}}, {{cite key="r62" label="62." text="62."}}, and {{cite key="r63" doi="10.1103/PhysRevE.91.052802" pmid="26066207" label="63." text="63."}}). In all examples below, we use a multitarget extension of Barrett’s MMI measure, into which many other PIDs collapse for the case of Gaussian variables ({{cite key="r63" doi="10.1103/PhysRevE.91.052802" pmid="26066207" label="63." text="63."}}). A discussion of MMI and its defining features, limitations, and applicability is presented in *SI Appendix*. For completeness, we also show that the empirical results replicate with a multitarget extension of Ince’s Common Change in Surprisal (CCS) measure ({{cite key="r62" label="62." text="62."}}) (*SI Appendix*, Figs. S1–S5).

## Why Whole-Minus-Sum Φ Can Be Negative.

ΦID can also explain certain perplexing behaviors of integrated information and dynamical complexity measures. In particular, ΦWMS can sometimes take negative values, giving rise to the counterintuitive notion of a “negatively integrated” system. This behavior has been used as an argument to discard ΦWMS as a suitable measure of integrated information ({{cite key="r16" doi="10.1073/pnas.1603583113" pmid="27930289" label="16." text="16."}}, {{cite key="r54" label="54." text="54."}}). ΦID sheds light on this paradoxical behavior, and furnishes a simple solution.

By applying ΦID to the definition of ΦWMS in Eq. **3**, one finds that ΦWMS accounts for all the synergies in the system, the unique information transferred between parts of the system and, importantly, the negative of the Red→Red atom (Fig. 3; see *SI Appendix* for details). The presence of this negative double-redundancy term shows that ΦWMS can be negative in highly redundant systems, in which Red→Red is larger than all other atoms that constitute ΦWMS. This is akin to Williams and Beer’s ({{cite key="r17" label="17." text="17."}}) explanation of the negativity of the interaction information ({{cite key="r64" label="64." text="64."}}), applied to multivariate processes. Based on this insight, one can formulate a “revised” measure of integrated information, ΦR, by adding back the double-redundancy, which includes only synergistic and unique transfer terms. In terms of mutual information, MMI-ΦR is obtained for a bipartite system as

ΦR=I(Xt;Xt+1)−∑i=12I(Xti;Xt+1i)+mini,jI(Xti;Xt+1j).We computed ΦR numerically for a simple two-node autoregressive (AR) system, mimicking the setting in ref. {{cite key="r12" doi="10.3390/e21010017" pmid="33266733" label="12." text="12."}}. The system consists of two continuous variables with dynamics such that Xt+1∼N(AXt;Σ), with A being a 2×2 matrix with all entries set to 0.4, and Σ a noise (or innovations) covariance matrix with 1s along the diagonal and a given noise correlation (c in the notation of ref. {{cite key="r12" doi="10.3390/e21010017" pmid="33266733" label="12." text="12."}}) in the off-diagonal entries. We calculated ΦWMS and ΦR with respect to the system’s stationary distribution, which can be shown to be a multivariate Gaussian. Plots of both quantities are shown in Fig. 5, and details of the computation can be found in *SI Appendix*.

As expected, ΦWMS drops below zero as synergy decreases and redundancy increases with noise correlation. However, after adding back the double-redundancy term, the revised version, ΦR, tends to 0 for high noise correlation, which is more consistent with some of the other measures highlighted in ref. {{cite key="r12" doi="10.3390/e21010017" pmid="33266733" label="12." text="12."}}, e.g. CD and Φ∗.

## Information Decomposition in Simulated Whole-Brain Activity.

To demonstrate that these empirical results also apply to more complex scenarios beyond toy models, we next analyze simulated whole-brain activity via the Dynamic Mean Field (DMF) model ({{cite key="r65" doi="10.1523/JNEUROSCI.5068-13.2014" pmid="24899711" label="65." text="65."}}). This model simulates human fMRI signals by representing cortical regions as macroscopic neural fields, whose local dynamics are described by a set of coupled differential equations. The DMF model incorporates realistic aspects of neurophysiology such as synaptic dynamics and membrane potential ({{cite key="r66" doi="10.1523/JNEUROSCI.2523-11.2012" pmid="22399758" label="66." text="66."}}–{{cite key="r68" doi="10.1016/j.neuroimage.2014.11.001" pmid="25462790" label="68." text="68."}}), and is informed by the empirical network of anatomical connections obtained from diffusion tensor imaging (DTI) - while having the advantage of being free from physiological noise confounds. We simulate the DMF equations using a DTI-based connectome obtained from the Human Connectome Project using the same model settings as ({{cite key="r69" doi="10.1038/s41598-020-74060-6" pmid="33082424" label="69." text="69."}}), and compute ΦWMS and ΦR for all pairs of brain regions.** These values were calculated for varying values of a global coupling parameter (denoted by G) and the resulting average values (over all pairs of brain regions) were then analyzed. The details of the model, the simulation procedure, and the computation of integrated information measures can be found in *SI Appendix*.

As shown in Fig. 6, for values of G close to 2, the mean firing rate of the model increases sharply. Around this point ΦWMS becomes sharply negative, which would correspond to the conceptually problematic notion of a system that is “negatively integrated.” Crucially, when the double-counting of redundancy is corrected and ΦR is used instead of ΦWMS, a different picture appears: Integration (understood as synergy plus transfer) is always positive, and it strongly increases and peaks in the region around G=2. This result aligns well with prior literature ({{cite key="r69" doi="10.1038/s41598-020-74060-6" pmid="33082424" label="69." text="69."}}, {{cite key="r70" doi="10.1016/j.cub.2018.07.083" pmid="30270185" label="70." text="70."}}) showing that the point around G=2 corresponds to the model’s optimal fit to data from awake subjects, and that a high level of integration is required for the normal operation of the brain in healthy, conscious individuals ({{cite key="r6" doi="10.1073/pnas.91.11.5033" pmid="8197179" label="6." text="6."}}).

The strong discrepancy between ΦWMS and ΦR confirms that the concerns regarding the conflation of multiple information effects highlighted throughout this article are not a mere theoretical issue but can trigger misleading interpretations in the analysis of neuroscientific data. Together, Figs. 5 and 6 show how ΦID can disambiguate between qualitatively different dynamical phenomena in time series data, and resolve theoretical difficulties of well-known measures, not only in theory but also in practical applications.

## ΦID Sheds Light on Empirical Results.

To provide an empirical demonstration of the capabilities of ΦID, we use it to study the dynamical relationship that exists between heart rate and respiration in healthy humans. This choice is motivated by the well-known influence of respiration on heart rate, which can be captured in terms of transfer entropy between respiratory volume and heart rate time series ({{cite key="r73" doi="10.1016/j.resp.2013.06.016" pmid="23811194" label="73." text="73."}}–{{cite key="r75" doi="10.3389/fphys.2020.00134" pmid="32158402" label="75." text="75."}}). Therefore, we seek to decompose this effect into its constituent information-dynamic elements.

Specifically, we analyze the *Fantasia* database ({{cite key="r76" doi="10.1152/ajpregu.1996.271.4.R1078" pmid="8898003" label="76." text="76."}}), an openly available dataset that contains data from 40 healthy subjects while watching the Disney movie “Fantasia.” Following the preprocessing pipeline outlined in ref. {{cite key="r73" doi="10.1016/j.resp.2013.06.016" pmid="23811194" label="73." text="73."}}, we extracted synchronized time series for interbeat intervals from the ECG timeseries, and detrended the respiratory volume. Using the resulting data, we calculate both the TE from heart to breath and from breath to heart, and then proceed to decompose these quantities in terms of their ΦID constituents (Fig. 7).

As expected based on previous work, the TE from breath to heart is significantly higher than from heart to breath. Crucially, our analysis reveals that this effect is driven by two distinct ΦID atoms, out of the four that comprise transfer entropy. The TE result is dominated by the Syn→Un atom, while the transfer atom itself (Un→Un) shows no significant differences. Importantly, however, Un→Red shows a significant effect in the opposite direction to the main TE result. The standard TE analysis is unable to resolve these modes of information dynamics, and thus misses the heart’s unique contribution to the heart-breath joint dynamics.

In summary, ΦID shows that the effect seen in the TE toward the heart is not pure transfer but synergistic downward causation, and that there is a smaller information duplication effect originating at the heart that is overshadowed by the former. These empirical results illustrate the type of insight that ΦID can bring beyond standard transfer entropy and Granger causality analyses.

## Explaining Empirical Results on Information Storage and Transfer.

To complement our theoretical insight about the conceptual relationship between TE and AIS, and demonstrate its empirical relevance, we analyze N=1,053 datasets of multivariate time-series from a wide variety of biological, physical, social, and synthetic systems Cliff et al. ({{cite key="r36" doi="10.1038/s43588-023-00519-x" pmid="38177751" label="36." text="36."}}) (Fig. 8*A*). A full description is available in ref. {{cite key="r36" doi="10.1038/s43588-023-00519-x" pmid="38177751" label="36." text="36."}}. Each dataset comprises up to 2,000 observations from 5 to 40 variables.

For each dataset, we compute the Gaussian ΦID decomposition between each pair of variables (X and Y), and then obtain TE from X to Y, and AIS within X, as per our decomposition (Fig. 8*B*). Thus, we obtain one value of TE and one value of AIS for each variable in each of our 1,053 datasets. Within each dataset, we correlate AIS and TE across variables, thereby obtaining a distribution of 1,053 AIS-TE correlations (Fig. 8*D*). We also obtain the partial correlation between AIS and TE within each of the 1,053 datasets, after partialling out the influence of the Un1→Red information atom, which is shared by AIS and TE. That is, within each system we quantify to what extent the relationship between AIS and TE is driven by the presence of an information atom in common. We find that across the whole set of 1,053 empirical and synthetic multivariate systems, there is on average a positive correlation between TE and AIS (mean = 0.17; Fig. 8*D*). However, this relationship is significantly diminished to near-zero (mean =−0.001) once the effect of the common information atom Un1→Red is removed (t=24.5, P<10−5).

Thus, on average there appears to be a positive relationship between traditional measures of information storage and transfer, across a wide variety of real-world and synthetic systems. However, this correlation is largely driven by the fact that both measures include information duplication (Un1→Red) as one of their components—meaning that it could be misleading to treat AIS and TE as independent, without taking into account the shared role of information duplication. Fig. 8*C* shows an example of a system where TE and AIS appear to be strongly positively correlated (ρ=0.50, P=0.02), but the correlation is entirely due to the shared role of information duplication: The two measures become clearly independent (ρ=−0.02, P=0.87) once the role of information duplication is partialled out.

To be clear, this is not to say that AIS and TE cannot be related: On the contrary, even after information duplication is partialled out we observe a broad distribution of both positive and negative correlations between AIS and TE, across the 1,053 systems under consideration. This is reasonable, since each of TE and AIS includes several information-dynamic phenomena beyond information duplication. However, without recognizing the presence of a shared atom (information duplication) in AIS and TE thanks to ΦID, an analysis like the one in Fig. 8*D* could have led to the conclusion that on average, systems that transmit more information also tend to store more information, as indicated by a positive average correlation between AIS and TE across systems. In fact, we see that such a conclusion would be misleading, due to the fact that both AIS and TE reflect information duplication. This finding is only made possible by ΦID, since the theoretical relationship between TE and AIS is invisible to traditional PID: One needs to be able to take into account multiple sources and multiple targets at the same time, as ΦID does, in order to discern the overlapping atom of information duplication.††

Our empirical analysis reveals that TE-AIS correlations are ubiquitously driven by information duplication.This insight about empirical behavior of information-dynamic measures is consistent when instead of the MMI definition of double-redundancy, we use the CCS operationalization of double-redundancy (*SI Appendix*, Fig. S4). In *SI Appendix*, we also show that across the 1,053 dynamical systems of the pyspy database, there is a strong and significant positive correlation between ΦR quantified using CCS and using MMI (Spearman’s ρ = 0.95, P<0.001; *SI Appendix*, Fig. S5), reflecting the robustness of our approach.

## Discussion

This paper introduces ΦID as a formal framework to study high-order interactions in the dynamics of multivariate complex systems, and decompose multivariate information flow into interpretable, distinct parts. This decomposition brings two important outcomes. First, it allows us to better understand and refine existing metrics of information exchange and dynamical complexity. Second, it enables systematic analyses of previously unexplored modes of information dynamics.

## Toward Multidimensional Accounts of Dynamical Complexity.

ΦID provides principled tools to inspect existing measures of information dynamics and overcome some of their shortcomings. In particular, we have shown that both the widely used transfer entropy, active information storage, and what is referred to as “integrated information” in the context of IIT are in fact aggregates of several distinct information effects, typically including transfer and synergy phenomena. In addition, our analysis shows that different measures of integrated information actually capture different ΦID atoms in various proportions, which provides a formal explanation for the heterogeneity among existing measures from ref. {{cite key="r12" doi="10.3390/e21010017" pmid="33266733" label="12." text="12."}}.

Supporting our theoretical results with practical relevance, we showed in empirical physiological data that significant differences in transfer entropy can be observed even in the absence of genuine information transfer phenomena. Likewise, our analysis based on whole-brain modeling showed how the conflation of distinct information phenomena in existing measures of integrated information can introduce substantial confusion in the results and interpretation of neuroscientific analysis. ΦID provides tools to identify the conceptual roots of these problems, and also to fix them, by tailoring measures that target the specific kinds of information dynamics one wishes to analyze.

As well as providing a taxonomy of information dynamics phenomena, ΦID establishes that there are fundamental limitations to any purported all-encompassing scalar measure of dynamical complexity, in line with Feldman and Crutchfield ({{cite key="r77" label="77." text="77."}}). The space of possible complex dynamics is, unsurprisingly, vast and complex, and while scalar measures might still have great practical value in specific contexts,‡‡ΦID clarifies that a general theory of complex systems (biological or otherwise) cannot be reduced to a single, one-size-fits-all measure, but rather needs to embrace this richness.

## Disentangling Common Dynamics of Information Storage and Transfer.

PID provided insight about TE by revealing that it can comprise synergistic information ({{cite key="r17" label="17." text="17."}}). Being able to take into account both multiple sources and multiple targets simultaneously, ΦID adds to this insight by showing that even the nonsynergistic part of TE is not a single type of information-dynamic, instead comprising pure transfer from x to y, but also Un1→Red: duplication of the information held in x. Notably, Un1→Red can also be considered as a type of information storage, being part of AIS.

This means that, while it is true that the formulation of TE “specifically eliminates information storage in the past of the target process from being mistakenly considered as having been transferred” ({{cite key="r79" doi="10.3389/fninf.2014.00001" pmid="24501593" label="79." text="79."}}), nevertheless TE still includes some form of storage. Since Un1→Red is part of TE, we can also conclude the converse: that AIS involves some form of information transfer.

## Limitations and Future Work.

Naturally, ΦID inherits many characteristics and limitations of PID. In particular, ΦID specifies the relationships between information atoms, but does not prescribe a particular functional form for them. To compute numerical values of ΦID atoms one needs a multitarget extension of PID’s redundancy function. The PID literature has proposed several valid but distinct redundancy functions, arising from different fields such as neuroscience, cryptography, or game theory, each with their own specific desiderata. While many of these formulations have been shown to agree in various empirical scenarios ({{cite key="r38" label="38." text="38."}}), some of these desiderata are mutually incompatible ({{cite key="r80" label="80." text="Rauh J., 2014"}}), suggesting that none of them is universally preferable ({{cite key="r81" label="81." text="81."}}). This implies that practitioners need to choose which PID to use based on domain knowledge and characteristics of the data and problem at hand (e.g., some PIDs are only defined for discrete data)—with the awareness that empirical results may not always generalize across different PIDs.

It is useful to contemplate the similarities between this feature of PID (which ΦID inherits) and Bayesian statistics. The empirical application of Bayesian statistics requires the specification of a prior, but there is no single prior that is universally agreed-upon for all situations: Practitioners need to choose an appropriate prior based on domain-expertise and the research question at hand, with the awareness that empirical results may not always hold when the prior changes. Further analyses can assess the degree to which results are robust to the choice of prior ({{cite key="r82" label="82." text="82."}}). In this spirit, we advocate for demonstrating that empirical findings using PID and ΦID hold across different redundancy formulations. For example, Barrett ({{cite key="r63" doi="10.1103/PhysRevE.91.052802" pmid="26066207" label="63." text="63."}}) showed that many PID formulations converge to MMI (the main one used here) in the case of Gaussian systems. Recent work also showed that the CCS measure that we use is in good agreement with at least 2 other PID formulations (IBROJA and Idep) in both real and simulated neuronal data ({{cite key="r83" doi="10.3390/e24081021" pmid="35893001" label="83." text="83."}}). Following this principle, here we showed that our empirical results could be replicated across MMI and CCS redundancies (*SI Appendix*, Figs. S1–S5), with ΦR exhibiting a correlation of 0.95 across 1,053 dynamical systems when computed with MMI or CCS. While this is no guarantee that the same results will generalize across all possible double-redundancy functions, it does demonstrate that they are not specific to one particular ΦID formulation. Going forward, the formulation of novel double-redundancy functions that satisfy different desiderata, and a thorough comparison in simulated systems (following refs. {{cite key="r12" doi="10.3390/e21010017" pmid="33266733" label="12." text="12."}} and {{cite key="r83" doi="10.3390/e24081021" pmid="35893001" label="83." text="83."}}) are important lines for future work. Likewise, future work could explore whether the ΦID framework yields dynamical insights to further clarify the desirable properties of redundancy functions, potentially helping to address some current challenges of PID.

More broadly, it is important to distinguish between the formal (mathematical) decomposition of information-theoretic quantities afforded by PID and ΦID, and the numerical values assigned to each atom based on specific data and a specific choice of redundancy function. Different PID formulations may disagree on the specific numerical values assigned to each atom, but they all share the same formal decomposition. Accordingly, our results pertaining to the formal decomposition of ΦWMS, and the demonstration that the decompositions of AIS and TE overlap (Fig. 3), only rely on the theoretical aspects of ΦID, not on the specific redundancy formulation.

ΦID is a conceptual scaffold to decompose multivariate mutual information, and the nature of the resulting decomposition critically depends on how the underlying joint distribution has been constructed. In particular, note that the ΦID framework depends only on a joint probability distribution p(Xt,Xt+1), and thus its results can be interpreted as causality in the Pearl or Granger sense, depending on whether the distribution comes from intervention or observation, respectively. If the distribution is built on observational data then the decomposition generally should be understood in the Granger-causal sense (i.e. as referring to predictive ability). Similarly, if the conditional distribution p(Xt+1|Xt) is equivalent to a do() distribution in Pearl’s sense ({{cite key="r84" label="84." text="84."}}), and the system satisfies the faithfulness and causal Markov conditions, then the results of ΦID are to be interpreted in a counterfactual causal sense. In either case, the formalism developed here applies directly.

Additionally, given that the analyses presented here are based on an empirical joint distribution p(Xt,Xt+1) directly estimated from data, the corresponding results refer to what the system does (the system’s behavior)—in contrast to how the system is structured (i.e., the underlying mechanisms that causally explain its behavior, as study e.g. in ref. {{cite key="r85" label="85." text="85."}}). Note that this limitation is not specific to ΦID or PID: It is inherent to any analysis based on observational data. Crucially, although it may be expected that high-order behavior requires the presence of underlying high-order mechanisms (e.g., dynamical laws involving beyond-pairwise interactions), this intuition is misleading. In fact, it has been shown that even in the absence of high-order mechanisms, systems can still exhibit complex high-order behaviors ({{cite key="r86" label="86." text="86."}}), and hence a complete account of higher-order phenomena needs to embrace both. By disentangling different types of information dynamics and enabling their quantification in empirical data, ΦID enhances our ability to scrutinize high-order behaviors. That being said, ΦID also can be used to investigate mechanisms, for example by constructing the joint distribution p(Xt,Xt+1) using a description of an input–output system in the form of a conditional probability p(Xt+1|Xt) and a distribution of inputs p(Xt). This usage of ΦID complements other recent approaches to study high-order mechanisms in complex systems ({{cite key="r85" label="85." text="85."}}, {{cite key="r87" label="87." text="87."}}).

Finally, it is important to note that the framework presented in this paper focuses on decomposing the mutual information in processes considered at two time points. While this captures all the information carried in Markovian systems, it might miss important phenomena in systems with non-Markovian dynamics. Given the importance of non-Markov scenarios, which naturally arise in settings with nonobservable variables, an important direction for future work is to investigate the effect of unobserved variables on the proposed decomposition. This could be done, e.g., by leveraging Taken’s embedding theorem or other methods ({{cite key="r88" label="88." text="Takens F., 1981"}}, {{cite key="r89" doi="10.1038/s41467-018-04725-4" pmid="29899335" label="89." text="89."}}).

Overall, ΦID generalizes PID to many-to-many interactions. It provides insights about widely used measures of information storage, transfer, integration, and complexity, which are consistent across different operationalizations (MMI, CCS) and across a broad range of empirical data. While ΦID inherits some inherent limitations of PID, and we look forward to future refinement, we believe that it can provide the basis for fruitful avenues of theoretical and empirical discovery.

## Materials and Methods

This section establishes the mathematical bases of our framework. The aim is to build a decomposition of the TDMI, as defined in Eq. **1**, that differentiates the role of each source and each target (possibly multivariate) variable simultaneously, as illustrated in Fig. 1*A*. By doing this, we overcome PID’s limitation of having only one single target variable and formulate a multitarget information decomposition. In the context where the sources and targets are past and future of two time-series, this formulation corresponds to identifying how the two variables change their way of carrying information over time. Thus, ΦID atoms can be represented by a matrix, where each atom corresponds to a combination of redundant, unique, or synergistic information in the past and future. In *SI Appendix*, we provide an alternative explanation of our formalism in terms of the decompositions enabled by a forward PID (where variables at time t and t+1 are sources and targets, respectively) and a backward PID (where the assignment of sources and targets is reversed). Note that throughout this section, we switch from the Red/Un/Syn notation above to the more standard (and more general) “curly bracket” notation introduced by Williams and Beer ({{cite key="r17" label="17." text="17."}}).

## Double-Redundancy Lattice.

Let us start by reviewing the construction of the redundancy lattice that is employed in PID to formalize our intuitive understanding of redundancy ({{cite key="r17" label="17." text="17."}}). This lattice is built over the set A, which for the case of two time series can be expressed as

[5]A:={{1},{2},{1,2},{{1},{2}}},which correspond to all the sets of subsets of {1,2}, where no element is contained in another.§§ Then, the lattice is built using a natural (partial) order relationship that exists between the elements of A ({{cite key="r17" label="17." text="17."}}): For α,β∈A, one says that

[6]α⪯βiffor allb∈βthere existsa∈αsuch thata⊂b.The lattice that encodes the relationship ⪯ is known as the redundancy lattice (Fig. 1*B*), and guides the construction of the four terms in the PID.

Our first step in building the foundations of ΦID is to build a *product lattice* over A×A, in order to extend the notion of redundancy from PID to the case of multiple source and target variables (here Xt1, Xt2 and Xt+11, Xt+12 respectively). Intuitively, ΦID is the “product” of two complementary single-target PIDs, one decomposing the information carried by the past about the future, and the other decomposing the information carried by the future about the past (Fig. 1*A*). To formalize this intuition, we extend Williams and Beer’s ({{cite key="r17" label="17." text="17."}}) notation, and denote sets of sources and targets using their indices only with an arrow going from past to future. Hence, the nodes of the product lattice are denoted as α→β for α,β∈A.

A natural partial ordering relationship can be established over the product lattice as follows:

[7]α→β⪯α′→β′iffα⪯α′andβ⪯β′.This relationship establishes a lattice structure,¶¶ which for the case of a bipartite system consists of 16 nodes (Fig. 1*C*).

## Redundancies and Atoms.

The other ingredient in the PID recipe—besides the redundancy lattice—is a *redundancy function*, I∩, that quantifies the amount of “overlapping” information about the target that is common to a set of sources α∈A ({{cite key="r17" label="17." text="17."}}). The redundancy function in a PID, I∩α, encompasses the following terms in the case of two source variables:

I∩{1}{2} is the information about the target that is in either source,

I∩{i} is the information in source i, and

I∩{12} is the information that is in both sources when considered together.

This subsection extends the notion of overlapping information to the multitarget setting.

For a given α→β∈A×A, the overlapping information that is common to sources α and can be seen in targets β is denoted as I∩α→β and referred to as the *double-redundancy function*. Here, we assume that the double-redundancy function satisfies two axioms:

Axiom 1 (compatibility): If α={α1,⋯,αJ} and β={β1,⋯,βK} with α,β∈A and αj,βk nonempty subsets of {1,⋯,N}, then the following cases can be reduced to the redundancy of PID or the mutual information:##I∩α→β=Red(Xα1,⋯,XαJ;Yβ1)ifK=1,Red(Yβ1,⋯,YβK;Xα1)ifJ=1,I(Xα1;Yβ1)ifJ=K=1.

Axiom 2 (subset equality): If α={α1,⋯,αJ}, β={β,⋯,βK}, and α′={α1,⋯,αJ,αJ+1}, then [8]I∩α′→β=I∩α→βifαJ⊆αJ+1. Likewise, if β′={α1,⋯,βK,βK+1} with βK⊆βK+1 then I∩α→β′=I∩α→β.

Intuitively, the first axiom guarantees that any double-redundancy function in ΦID reduces to a PID-type redundancy function when evaluated in certain atoms. The second encapsulates the basic desideratum that the double-redundancy does not change by adding sources and targets that are already considered, implying that one does not need to define them over combination of atoms beyond what is covered by the product lattice.

By exploiting these two axioms, one can define “atoms” that belong to each of the nodes via the Moebius inversion formula. Concretely, the ΦID *atoms*I∂α→β are defined as the quantities that guarantee the following condition for all α→β∈A×A:

[9]I∩α→β=∑α′→β′⪯α→βI∂α′→β′.In other words, I∂α→β corresponds to the information contained in node α→β and not in any node below it in the lattice. These are analogues to the redundant, unique, and synergistic atoms in standard PID, but using the product lattice as a scaffold. By inverting this relationship, one can find a recursive expression for calculating I∂ as

[10]I∂α→β=I∩α→β−∑α′→β′≺α→βI∂α′→β′.With all the tools at hand, we can deliver the promised decomposition of the TDMI in terms of atoms of integrated information, as established in the next definition.

Definition 1The Integrated Information Decomposition (ΦID) of a system with Markovian dynamics is the collection of atoms I∂ defined from the redundancies I∩ via Eq. **10**, which satisfy

[11]TDMI=I(X;Y)=∑α,β∈AI∂α→β.In this way, the ΦID of two time series gives 16 atoms that correspond to the lattice shown in Fig. 1*C*, which are computed via a linear transformation over the 16 redundancies. Importantly, Axioms 1 and 2 allow us to compute all the I∩ terms once a single-target PID redundancy function Red(·) has been chosen with the sole exception of I∩{1}{2}→{1}{2}. (This can be verified directly by studying the coefficients of the linear system of equations that relate redundancies and atoms.) All this is summarized in the following result.

Proposition 1**(15-for-free).** Axioms 1 and 2 provide unique values for the 16 atoms of the product lattice after one defines i) a single-target redundancy function Red(·), and ii) an expression for I∂{1}{2}→{1}{2}.

Therefore, in the same way as in PID the definition of Red(·) gives 3 other terms (unique and synergy) as side-product, *Proposition* 1 shows that in ΦID the addition of the double-redundancy function I∂{1}{2}→{1}{2} gives the 15 other terms for free. In *SI Appendix*, we describe ΦID extensions of two common PID redundancy functions (Ince’s CCS ({{cite key="r62" label="62." text="62."}}) and Barrett’s MMI ({{cite key="r63" doi="10.1103/PhysRevE.91.052802" pmid="26066207" label="63." text="63."}}) measures), which we use for all numerical examples in this paper.

Note also that ΦID is formally calculated on a joint distribution p(Xt,Xt+1) as observed on data. There are multiple ways one can obtain such distribution: Indeed, one could conceivably take the transition probabilities p(Xt+1|Xt) of a system of interest and consider any input distribution p(Xt), and use the basic rules of probability to obtain p(Xt,Xt+1). One could also choose an arbitrary p(Xt+1) and use Bayes rule to obtain the joint. One important caveat, naturally, is that one cannot choose any arbitrary p(Xt)
*and*
p(Xt+1), since they need to be consistent with the system’s dynamics. Here, our approach is to use the stationary distribution p(Xt,Xt+1) of the system, which by construction is consistent with the system’s dynamics.

## Library of 1,053 Multivariate Time-Series Systems.

ref. {{cite key="r36" doi="10.1038/s43588-023-00519-x" pmid="38177751" label="36." text="36."}} assembled a curated library of 1,053 multivariate time-series, including both real-world systems and synthetic ones, openly available at: https://doi.org/10.5281/zenodo.7118947. Each dataset comprises between 5 and 40 time-series, each between 100 and 2,000 time-points in length. A summary is provided in *SI Appendix*.

## Supplementary Material

Appendix 01 (PDF)

## Acknowledgments

We thank Julian Sutherland for valuable discussions. We are also grateful to Cliff et al. for making available the *pyspy* dataset. P.A.M.M. was supported by the Wellcome Trust (grant No. 210920/Z/18/Z). F.E.R. was supported by the Ad Astra Chandaria Foundation, and by the European Union’s H2020 research and innovation programme under the Marie Skłodowska-Curie grant agreement No. 702981. A.I.L. was supported by a Gates Cambridge Scholarship. A.K.S. is funded by European Research Council Advanced Grant 101019254. A.K.S. and A.B.B. acknowledge support from the Dr. Mortimer and Theresa Sackler Foundation. For the purpose of open access, the author has applied a CC BY public copyright license to any Author Accepted Manuscript version arising from this submission.

## Author contributions

P.A.M.M. and F.E.R. designed research; P.A.M.M., F.E.R., and A.I.L. analyzed data; and P.A.M.M., F.E.R., A.I.L., R.L.C.-H., D.B., A.K.S., and A.B.B. wrote the paper.

## Competing interests

The authors declare no competing interest.

## Footnotes

This article is a PNAS Direct Submission.

*In non-Markovian systems the corresponding quantity is known as *excess entropy* ({{cite key="r5" doi="10.1063/1.1530990" pmid="12675408" label="5." text="5."}}). Information decomposition in non-Markovian systems will be covered in a subsequent publication.

†The relation between ΦID and causal emergence ({{cite key="r45" doi="10.1162/artl.2010.16.2.16204" pmid="20067405" label="45." text="45."}}) can be found in refs. {{cite key="r46" doi="10.1371/journal.pcbi.1008289" pmid="33347467" label="46." text="46."}} and {{cite key="r47" doi="10.1098/rsta.2021.0246" pmid="35599558" label="47." text="47."}}.

‡The parts typically being chosen so as to have the weakest informational link between them.

§The only possible partition of a 2-component system is its minimum-information partition.

¶We provide definitions of each measure in *SI Appendix*—for details, see section 2.2 of ref. {{cite key="r12" doi="10.3390/e21010017" pmid="33266733" label="12." text="12."}} and the original refs. {{cite key="r7" doi="10.1371/journal.pcbi.1000091" pmid="18551165" label="7." text="7."}}, {{cite key="r16" doi="10.1073/pnas.1603583113" pmid="27930289" label="16." text="16."}}, and {{cite key="r54" label="54." text="54."}}.

#Or linear variants of it, to which our conclusions also apply.

‖Similar concerns about TE have been raised in ref. {{cite key="r43" doi="10.1103/PhysRevLett.116.238701" pmid="27341264" label="43." text="43."}}.

**The analysis focuses on pairs of regions only for convenience, as the theory applies to systems of any size.

††If PID told us that all the TE is due to synergistic effects, then we can also infer that any correlation with AIS is not due to information duplication. However, if a correlation between AIS and TE were present and any nonsynergistic TE were present, then even PID would not be enough to disentangle the contribution of Un1→Red to any observed AIS-TE correlation.

‡‡For example, measures that accurately discriminate between neural configurations corresponding to conscious and unconscious states in a particular experimental paradigm ({{cite key="r78" doi="10.1126/scitranslmed.3006294" pmid="23946194" label="78." text="78."}}).

§§For a case of N variables, then A is the set of antichains on the lattice (P({1,...,N}),⊆), discussed in ref. {{cite key="r17" label="17." text="17."}}. We focus on the bivariate case for clarity, although the ΦID formalism developed here can be applied to any N.

¶¶A proof of this is provided in *SI Appendix*.

##Here, we use the shorthand notation Xα:=(Xi1,⋯,XiK) for α={i1,⋯,iK}.

## Contributor Information

Pedro A. M. Mediano, Email: p.mediano@imperial.ac.uk.

Fernando E. Rosas, Email: f.rosas@sussex.ac.uk.

## Data, Materials, and Software Availability

Previously published data were used for this work ({{cite key="r36" doi="10.1038/s43588-023-00519-x" pmid="38177751" label="36." text="36."}}, {{cite key="r76" doi="10.1152/ajpregu.1996.271.4.R1078" pmid="8898003" label="76." text="76."}}).

## Supporting Information

## References

Kelso J. S., Dynamic Patterns: The Self-Organization of Brain and Behavior (MIT Press, 1995).2.Runge J., et al. , Inferring causation from time series in Earth system sciences. Nat. Commun.
10, 2553 (2019).3.Dosi G., Roventini A., More is different … and complex! The case for agent-based macroeconomics. J. Evol. Econ. 29, 1–37 (2019).4.Grassberger P., Toward a quantitative theory of self-generated complexity. Int. J. Theor. Phys.
25, 907–938 (1986).5.Crutchfield J. P., Feldman D. P., Regularities unseen, randomness observed: Levels of entropy convergence. Chaos Interdiscip. J. Nonlinear Sci.
13, 25–54 (2003).6.Tononi G., Sporns O., Edelman G., A measure for brain complexity: Relating functional segregation and integration in the nervous system. Proc. Natl. Acad. Sci. U.S.A.
91, 5033–5037 (1994).7.Balduzzi D., Tononi G., Integrated information in discrete dynamical systems: Motivation and theoretical framework. PLoS Comput. Biol.
4, 1–18 (2008).8.Oizumi M., Albantakis L., Tononi G., From the phenomenology to the mechanisms of consciousness: Integrated information theory 3.0. PLoS Comput. Biol.
10, e1003588 (2014).9.Albantakis L., et al. , Integrated information theory (IIT) 4.0: Formulating the properties of phenomenal existence in physical terms. PLoS Comput. Biol.
19, e1011465 (2023).10.Seth A. K., Barrett A. B., Barnett L., Causal density and integrated information as measures of conscious level. Philos. Trans. R. Soc. A Math. Phys. Eng. Sci.
369, 3748–3767 (2011).11.van Walsum A. M. v. C., et al. , A neural complexity measure applied to MEG data in Alzheimer’s disease. Clin. Neurophysiol. 114, 1034–1040 (2003).12.Mediano P., Seth A., Barrett A., Measuring integrated information: Comparison of candidate measures in theory and simulation. Entropy
21, 17 (2019).13.Rosas F. E., Mediano P. A., Gastpar M., Jensen H. J., Quantifying high-order interdependencies via multivariate extensions of the mutual information. Phys. Rev. E
100, 032305 (2019).14.Schreiber T., Measuring information transfer. Phys. Rev. Lett.
85, 461 (2000).15.Bressler S. L., Seth A. K., Wiener-granger causality: A well established methodology. NeuroImage
58, 323–329 (2011).16.Oizumi M., Tsuchiya N., Amari S. I., Unified framework for information integration based on information geometry. Proc. Natl. Acad. Sci. U.S.A.
113, 14817–14822 (2016).17.https://arxiv.org/abs/1004.251518.Lizier J., The Local Information Dynamics of Distributed Computation in Complex Systems (University of Sydney, 2010).19.Gat I., Tishby N., Synergy and redundancy among brain cells of behaving monkeys. Adv. Neural Inf. Process. Syst.
11, 111–117 (1998).20.Panzeri S., Schultz S. R., Treves A., Rolls E. T., Correlations and the encoding of information in the nervous system. Proc. R. Soc. Lond. Ser. B Biol. Sci.
266, 1001–1012 (1999).21.Brenner N., Strong S. P., Koberle R., Bialek W., Steveninck R.R.d.R.v., Synergy in a neural code. Neural Comput.
12, 1531–1552 (2000).22.Reich D. S., Mechler F., Victor J. D., Independent and redundant information in nearby cortical neurons. Science
294, 2566–2568 (2001).23.Nirenberg S., Latham P. E., Decoding neuronal spike trains: How important are correlations?
Proc. Natl. Acad. Sci. U.S.A.
100, 7348–7353 (2003).24.Schneidman E., Bialek W., Berry M. J., Synergy, redundancy, and independence in population codes. J. Neurosci.
23, 11539–11553 (2003).25.Latham P. E., Nirenberg S., Synergy, redundancy, and independence in population codes, revisited. J. Neurosci.
25, 5195–5206 (2005).26.Puchalla J. L., Schneidman E., Harris R. A., Berry M. J., Redundancy in the population code of the retina. Neuron
46, 493–504 (2005).27.Timme N., Alford W., Flecker B., Beggs J. M., Synergy, redundancy, and multivariate information measures: An experimentalist’s perspective. J. Comput. Neurosci.
36, 119–140 (2014).28.Luppi A. I., Rosas F. E., Mediano P. A., Menon D. K., Stamatakis E. A., Information decomposition and the informational architecture of the brain. Trends Cogn. Sci.
28, 352–368 (2024).29.Finn C., Lizier J. T., “Quantifying information modification in cellular automata using pointwise partial information decomposition” in Artificial Life Conference Proceedings (MIT Press, 2018), pp. 386–387.30.Rosas F., Mediano P., Ugarte M., Jensen H., An information-theoretic approach to self-organisation: Emergence of complex interdependencies in coupled dynamical systems. Entropy
20, 793 (2018).31.Beer R. D., Williams P. L., Information processing and dynamics in minimally cognitive agents. Cogn. Sci.
39, 1–38 (2015).32.Tax T. M., Mediano P. A. M., Shanahan M., The partial information decomposition of generative neural network models. Entropy
19, e19090474 (2017).33.Makkeh A., et al. , A general framework for interpretable neural learning based on local information-theoretic goal functions. Proc. Natl. Acad. Sci. U.S.A.
122, e2408125122 (2025).34.Varley T. F., Intersectional synergies: Untangling irreducible effects of intersecting identities via information decomposition. Entropy
24, 1387 (2022).35.Cang Z., Nie Q., Inferring spatial and signaling relationships between cells from single cell transcriptomic data. Nat. Commun.
11, 1–13 (2020).36.Cliff O. M., Bryant A. G., Lizier J. T., Tsuchiya N., Fulcher B. D., Unifying pairwise interactions in complex dynamics. Nat. Comput. Sci.
3, 883–893 (2023).37.Finn C., Lizier J. T., Pointwise partial information decomposition using the specificity and ambiguity lattices. Entropy
20, 297 (2018).38.Rosas F. E., Mediano P. A., Rassouli B., Barrett A. B., An operational information decomposition via synergistic disclosure. J. Phys. A Math. Theor.
53, 485001 (2020).39.Makkeh A., Gutknecht A. J., Wibral M., Introducing a differentiable measure of pointwise shared information. Phys. Rev. E
103, 032149 (2021).40.Kolchinsky A., A novel approach to the partial information decomposition. Entropy
24, 403 (2022).41.van Enk S. J., Pooling probability distributions and partial information decomposition. Phys. Rev. E
107, 054133 (2023).42.Gutknecht A. J., Makkeh A., Wibral M., From Babel to Boole: The logical organization of information decompositions. Proc. R. Soc. A
481, 20240174 (2025).43.James R. G., Barnett N., Crutchfield J. P., Information flows? A critique of transfer entropies
Phys. Rev. Lett.
116, 238701 (2016).44.Barrett A. B., Barnett L., Seth A. K., Multivariate Granger causality and generalized variance. Phys. Rev. E
81, 041907 (2010).45.Seth A. K., Measuring autonomy and emergence via Granger causality. Artif. Life
16, 179–196 (2010).46.Rosas F. E., et al. , Reconciling emergences: An information-theoretic approach to identify causal emergence in multivariate data. PLoS Comput. Biol.
16, e1008289 (2020).47.Mediano P. A., et al. , Greater than the parts: A review of the information decomposition approach to causal emergence. Philos. Trans. R. Soc. A
380, 20210246 (2022).48.Lizier J. T., Prokopenko M., Zomaya A. Y., Local measures of information storage in complex distributed computation. Inf. Sci.
208, 39–54 (2012).49.Mediano P. A. M., Farah J. C., Shanahan M., Integrated information and metastability in systems of coupled oscillators. arXiv [Preprint] (2016). 10.48550/arXiv.1606.08313 (Accessed 2 September 2025).50.Aguilera M., Di Paolo E., Integrated information in the thermodynamic limit. Neural Netw.
114, 136–146 (2019).51.Mediano P. A., et al. , Integrated information as a common signature of dynamical and information-processing complexity. Chaos Interdiscip. J. Nonlinear Sci.
32, 013115 (2022).52.Barrett A. B., Seth A. K., Practical measures of integrated information for time-series data. PLoS Comput. Biol.
7, 1–18 (2011).53.Tegmark M., Improved measures of integrated information. PLoS Comput. Biol.
12, e1005123 (2016).54.https://arxiv.org/abs/1401.097855.https://arxiv.org/abs/1102.150756.Deco G., Vidaurre D., Kringelbach M. L., Revisiting the global workspace orchestrating the hierarchical organization of the human brain. Nat. Hum. Behav.
5, 497–511 (2021).57.Luppi A. I., et al. , A synergistic workspace for human consciousness revealed by integrated information decomposition. eLife
12, RP88173 (2024).58.Barnett L., Seth A. K., Dynamical independence: Discovering emergent macroscopic processes in complex dynamical systems. Phys. Rev. E
108, 014304 (2023).59.Müller E. J., et al. , The non-specific matrix thalamus facilitates the cortical information processing modes relevant for conscious awareness. Cell Rep.
42, 112844 (2023).60.Varley T. F., Sporns O., Schaffelhofer S., Scherberger H., Dann B., Information-processing dynamics in neural networks of macaque cerebral cortex reflect cognitive state and behavior. Proc. Natl. Acad. Sci. U.S.A.
120, e2207677120 (2023).61.Li M., et al. , Transitions in information processing dynamics at the whole-brain network level are driven by alterations in neural gain. PLoS Comput. Biol.
15, e1006957 (2019).62.Ince R. A. A., Measuring multivariate redundant information with pointwise common change in surprisal. Entropy
19, e01591 (2017).63.Barrett A. B., Exploration of synergistic and redundant information sharing in static and dynamical Gaussian systems. Phys. Rev. E
91, 052802 (2015).64.McGill W. J., Multivariate information transmission. Psychometrika
19, 97–116 (1954).65.Deco G., et al. , How local excitation-inhibition ratio impacts the whole brain dynamics. J. Neurosci.
34, 7886–7898 (2014).66.Deco G., Jirsa V. K., Ongoing cortical activity at rest: Criticality, multistability, and ghost attractors. J. Neurosci.
32, 3366–3375 (2012).67.Deco G., et al. , Resting-state functional connectivity emerges from structurally and dynamically shaped slow linear fluctuations. J. Neurosci.
33, 11239–11252 (2013).68.Hansen E. C., Battaglia D., Spiegler A., Deco G., Jirsa V. K., Functional connectivity dynamics: Modeling the switching behavior of the resting state. NeuroImage
105, 525–535 (2015).69.Herzog R., et al. , A mechanistic model of the neural entropy increase elicited by psychedelic drugs. Sci. Rep.
10, 17725 (2020).70.Deco G., et al. , Whole-brain multimodal neuroimaging model using serotonin receptor maps explains non-linear functional effects of LSD. Curr. Biol.
28, 1–10 (2018).71.Luppi A. I., et al. , Whole-brain modelling identifies distinct but convergent paths to unconsciousness in Anaesthesia and disorders of consciousness. Commun. Biol.
5, 384 (2022).72.Friston K. J., Mechelli A., Turner R., Price C. J., Nonlinear responses in fMRI: The Balloon model, Volterra kernels, and other hemodynamics. NeuroImage
12, 466–477 (2000).73.Nemati S., et al. , Respiration and heart rate complexity: Effects of age and gender assessed by band-limited transfer entropy. Respir. Physiol. Neurobiol.
189, 27–33 (2013).74.Pini N., et al. , “Lagged transfer entropy analysis to investigate cardiorespiratory regulation in newborns during sleep” in Biostec-Biosignals (Scitepress, 2019), pp. 139–146.75.de Abreu R. M., et al. , A transfer entropy approach for the assessment of the impact of inspiratory muscle training on the cardiorespiratory coupling of amateur cyclists. Front. Physiol.
11, 134 (2020).76.Iyengar N., Peng C., Morin R., Goldberger A. L., Lipsitz L. A., Age-related alterations in the fractal scaling of cardiac interbeat interval dynamics. Am. J. Physiol. Regul. Integr. Comp. Physiol.
271, R1078–R1084 (1996).77.Feldman D. P., Crutchfield J. P., Measures of statistical complexity: Why?
Phys. Lett. A
238, 244–252 (1998).78.Casali A. G., et al. , A theoretically based index of consciousness independent of sensory processing and behavior. Sci. Transl. Med.
5, 198ra105 (2013).79.Wibral M., Lizier J. T., Vögler S., Priesemann V., Galuske R., Local active information storage as a tool to understand distributed neural information processing. Front. Neuroinf.
8, 1 (2014).80.Rauh J., Bertschinger N., Olbrich E., Jost J., “Reconsidering unique information: Towards a multivariate information decomposition” in IEEE International Symposium on Information Theory (IEEE, 2014), pp. 2232–2236.81.James R. G., Emenheiser J., Crutchfield J. P., Unique information via dependency constraints. J. Phys. A Math. Theor.
52, 014002 (2018).82.Berger J. O., Robust Bayesian analysis: Sensitivity to the prior. J. Stat. Plan. Inference
25, 303–328 (1990).83.Kay J. W., Schulz J. M., Phillips W. A., A comparison of partial information decompositions using data from real and simulated layer 5b pyramidal cells. Entropy
24, 1021 (2022).84.Pearl J., Mackenzie D., The Book of Why: The New Science of Cause and Effect (Basic Books, 2018).85.Battiston F., et al. , The physics of higher-order interactions in complex systems. Nat. Phys.
17, 1093–1098 (2021).86.Rosas F. E., et al. , Disentangling high-order mechanisms and high-order behaviours in complex systems. Nat. Phys.
18, 476–477 (2022).87.Battiston F., et al. , Networks beyond pairwise interactions: Structure and dynamics. Phys. Rep.
874, 1–92 (2020).88.Takens F., “Detecting strange attractors in turbulence” in Dynamical Systems and Turbulence, Rand D., Young L.-S., Eds. (Springer, 1981), pp. 366–381.89.Wilting J., Priesemann V., Inferring collective dynamical states from widely unobserved systems. Nat. Commun.
9, 1–7 (2018).

## Associated Data

## Supplementary Materials

Appendix 01 (PDF)

## Data Availability Statement

Previously published data were used for this work ({{cite key="r36" doi="10.1038/s43588-023-00519-x" pmid="38177751" label="36." text="36."}}, {{cite key="r76" doi="10.1152/ajpregu.1996.271.4.R1078" pmid="8898003" label="76." text="76."}}).

## Bibliography

- {{cite key="r1" label="1." text="1."}}  (1995). Kelso J. S., Dynamic Patterns: The Self-Organization of Brain and Behavior (MIT Press, 1995).
- {{cite key="r2" doi="10.1038/s41467-019-10105-3" pmid="31201306" label="2." text="2."}}  (2019). Runge J., et al. , Inferring causation from time series in Earth system sciences. Nat. Commun.
10, 2553 (2019).
- {{cite key="r3" label="3." text="3."}}  (2019). Dosi G., Roventini A., More is different … and complex! The case for agent-based macroeconomics. J. Evol. Econ. 29, 1–37 (2019).
- {{cite key="r4" label="4." text="4."}}  (1986). Grassberger P., Toward a quantitative theory of self-generated complexity. Int. J. Theor. Phys.
25, 907–938 (1986).
- {{cite key="r5" doi="10.1063/1.1530990" pmid="12675408" label="5." text="5."}}  (2003). Crutchfield J. P., Feldman D. P., Regularities unseen, randomness observed: Levels of entropy convergence. Chaos Interdiscip. J. Nonlinear Sci.
13, 25–54 (2003).
- {{cite key="r6" doi="10.1073/pnas.91.11.5033" pmid="8197179" label="6." text="6."}}  (1994). Tononi G., Sporns O., Edelman G., A measure for brain complexity: Relating functional segregation and integration in the nervous system. Proc. Natl. Acad. Sci. U.S.A.
91, 5033–5037 (1994).
- {{cite key="r7" doi="10.1371/journal.pcbi.1000091" pmid="18551165" label="7." text="7."}}  (2008). Balduzzi D., Tononi G., Integrated information in discrete dynamical systems: Motivation and theoretical framework. PLoS Comput. Biol.
4, 1–18 (2008).
- {{cite key="r8" doi="10.1371/journal.pcbi.1003588" pmid="24811198" label="8." text="8."}}  (2014). Oizumi M., Albantakis L., Tononi G., From the phenomenology to the mechanisms of consciousness: Integrated information theory 3.0. PLoS Comput. Biol.
10, e1003588 (2014).
- {{cite key="r9" doi="10.1371/journal.pcbi.1011465" pmid="37847724" label="9." text="9."}}  (2023). Albantakis L., et al. , Integrated information theory (IIT) 4.0: Formulating the properties of phenomenal existence in physical terms. PLoS Comput. Biol.
19, e1011465 (2023).
- {{cite key="r10" doi="10.1098/rsta.2011.0079" pmid="21893526" label="10." text="10."}}  (2011). Seth A. K., Barrett A. B., Barnett L., Causal density and integrated information as measures of conscious level. Philos. Trans. R. Soc. A Math. Phys. Eng. Sci.
369, 3748–3767 (2011).
- {{cite key="r11" doi="10.1016/s1388-2457(03)00072-5" pmid="12804672" label="11." text="11."}}  (2003). van Walsum A. M. v. C., et al. , A neural complexity measure applied to MEG data in Alzheimer’s disease. Clin. Neurophysiol. 114, 1034–1040 (2003).
- {{cite key="r12" doi="10.3390/e21010017" pmid="33266733" label="12." text="12."}}  (2019). Mediano P., Seth A., Barrett A., Measuring integrated information: Comparison of candidate measures in theory and simulation. Entropy
21, 17 (2019).
- {{cite key="r13" doi="10.1103/PhysRevE.100.032305" pmid="31640038" label="13." text="13."}}  (2019). Rosas F. E., Mediano P. A., Gastpar M., Jensen H. J., Quantifying high-order interdependencies via multivariate extensions of the mutual information. Phys. Rev. E
100, 032305 (2019).
- {{cite key="r14" doi="10.1103/PhysRevLett.85.461" pmid="10991308" label="14." text="14."}}  (2000). Schreiber T., Measuring information transfer. Phys. Rev. Lett.
85, 461 (2000).
- {{cite key="r15" doi="10.1016/j.neuroimage.2010.02.059" pmid="20202481" label="15." text="15."}}  (2011). Bressler S. L., Seth A. K., Wiener-granger causality: A well established methodology. NeuroImage
58, 323–329 (2011).
- {{cite key="r16" doi="10.1073/pnas.1603583113" pmid="27930289" label="16." text="16."}}  (2016). Oizumi M., Tsuchiya N., Amari S. I., Unified framework for information integration based on information geometry. Proc. Natl. Acad. Sci. U.S.A.
113, 14817–14822 (2016).
- {{cite key="r17" label="17." text="17."}}  (2010). Williams P. L., Beer R. D., Nonnegative decomposition of multivariate information. arXiv [Preprint] (2010). https://arxiv.org/abs/1004.2515.
- {{cite key="r18" label="18." text="18."}}  (2010). Lizier J., The Local Information Dynamics of Distributed Computation in Complex Systems (University of Sydney, 2010).
- {{cite key="r19" label="19." text="19."}}  (1998). Gat I., Tishby N., Synergy and redundancy among brain cells of behaving monkeys. Adv. Neural Inf. Process. Syst.
11, 111–117 (1998).
- {{cite key="r20" doi="10.1098/rspb.1999.0736" pmid="10610508" label="20." text="20."}}  (1999). Panzeri S., Schultz S. R., Treves A., Rolls E. T., Correlations and the encoding of information in the nervous system. Proc. R. Soc. Lond. Ser. B Biol. Sci.
266, 1001–1012 (1999).
- {{cite key="r21" doi="10.1162/089976600300015259" pmid="10935917" label="21." text="21."}}  (2000). Brenner N., Strong S. P., Koberle R., Bialek W., Steveninck R.R.d.R.v., Synergy in a neural code. Neural Comput.
12, 1531–1552 (2000).
- {{cite key="r22" doi="10.1126/science.1065839" pmid="11752580" label="22." text="22."}}  (2001). Reich D. S., Mechler F., Victor J. D., Independent and redundant information in nearby cortical neurons. Science
294, 2566–2568 (2001).
- {{cite key="r23" doi="10.1073/pnas.1131895100" pmid="12775756" label="23." text="23."}}  (2003). Nirenberg S., Latham P. E., Decoding neuronal spike trains: How important are correlations?
Proc. Natl. Acad. Sci. U.S.A.
100, 7348–7353 (2003).
- {{cite key="r24" doi="10.1523/JNEUROSCI.23-37-11539.2003" pmid="14684857" label="24." text="24."}}  (2003). Schneidman E., Bialek W., Berry M. J., Synergy, redundancy, and independence in population codes. J. Neurosci.
23, 11539–11553 (2003).
- {{cite key="r25" doi="10.1523/JNEUROSCI.5319-04.2005" pmid="15917459" label="25." text="25."}}  (2005). Latham P. E., Nirenberg S., Synergy, redundancy, and independence in population codes, revisited. J. Neurosci.
25, 5195–5206 (2005).
- {{cite key="r26" doi="10.1016/j.neuron.2005.03.026" pmid="15882648" label="26." text="26."}}  (2005). Puchalla J. L., Schneidman E., Harris R. A., Berry M. J., Redundancy in the population code of the retina. Neuron
46, 493–504 (2005).
- {{cite key="r27" doi="10.1007/s10827-013-0458-4" pmid="23820856" label="27." text="27."}}  (2014). Timme N., Alford W., Flecker B., Beggs J. M., Synergy, redundancy, and multivariate information measures: An experimentalist’s perspective. J. Comput. Neurosci.
36, 119–140 (2014).
- {{cite key="r28" doi="10.1016/j.tics.2023.11.005" pmid="38199949" label="28." text="28."}}  (2024). Luppi A. I., Rosas F. E., Mediano P. A., Menon D. K., Stamatakis E. A., Information decomposition and the informational architecture of the brain. Trends Cogn. Sci.
28, 352–368 (2024).
- {{cite key="r29" label="29." text="Finn et al., 2018"}} Finn C. (2018). Finn C., Lizier J. T., “Quantifying information modification in cellular automata using pointwise partial information decomposition” in Artificial Life Conference Proceedings (MIT Press, 2018), pp. 386–387.
- {{cite key="r30" doi="10.3390/e20100793" pmid="33265882" label="30." text="30."}}  (2018). Rosas F., Mediano P., Ugarte M., Jensen H., An information-theoretic approach to self-organisation: Emergence of complex interdependencies in coupled dynamical systems. Entropy
20, 793 (2018).
- {{cite key="r31" doi="10.1111/cogs.12142" pmid="25039535" label="31." text="31."}}  (2015). Beer R. D., Williams P. L., Information processing and dynamics in minimally cognitive agents. Cogn. Sci.
39, 1–38 (2015).
- {{cite key="r32" label="32." text="32."}}  (2017). Tax T. M., Mediano P. A. M., Shanahan M., The partial information decomposition of generative neural network models. Entropy
19, e19090474 (2017).
- {{cite key="r33" doi="10.1073/pnas.2408125122" pmid="40042906" label="33." text="33."}}  (2025). Makkeh A., et al. , A general framework for interpretable neural learning based on local information-theoretic goal functions. Proc. Natl. Acad. Sci. U.S.A.
122, e2408125122 (2025).
- {{cite key="r34" doi="10.3390/e24101387" pmid="37420406" label="34." text="34."}}  (2022). Varley T. F., Intersectional synergies: Untangling irreducible effects of intersecting identities via information decomposition. Entropy
24, 1387 (2022).
- {{cite key="r35" doi="10.1038/s41467-020-15968-5" pmid="32350282" label="35." text="35."}}  (2020). Cang Z., Nie Q., Inferring spatial and signaling relationships between cells from single cell transcriptomic data. Nat. Commun.
11, 1–13 (2020).
- {{cite key="r36" doi="10.1038/s43588-023-00519-x" pmid="38177751" label="36." text="36."}}  (2023). Cliff O. M., Bryant A. G., Lizier J. T., Tsuchiya N., Fulcher B. D., Unifying pairwise interactions in complex dynamics. Nat. Comput. Sci.
3, 883–893 (2023).
- {{cite key="r37" doi="10.3390/e20040297" pmid="33265388" label="37." text="37."}}  (2018). Finn C., Lizier J. T., Pointwise partial information decomposition using the specificity and ambiguity lattices. Entropy
20, 297 (2018).
- {{cite key="r38" label="38." text="38."}}  (2020). Rosas F. E., Mediano P. A., Rassouli B., Barrett A. B., An operational information decomposition via synergistic disclosure. J. Phys. A Math. Theor.
53, 485001 (2020).
- {{cite key="r39" doi="10.1103/PhysRevE.103.032149" pmid="33862718" label="39." text="39."}}  (2021). Makkeh A., Gutknecht A. J., Wibral M., Introducing a differentiable measure of pointwise shared information. Phys. Rev. E
103, 032149 (2021).
- {{cite key="r40" doi="10.3390/e24030403" pmid="35327914" label="40." text="40."}}  (2022). Kolchinsky A., A novel approach to the partial information decomposition. Entropy
24, 403 (2022).
- {{cite key="r41" doi="10.1103/PhysRevE.107.054133" pmid="37329048" label="41." text="41."}}  (2023). van Enk S. J., Pooling probability distributions and partial information decomposition. Phys. Rev. E
107, 054133 (2023).
- {{cite key="r42" label="42." text="42."}}  (2025). Gutknecht A. J., Makkeh A., Wibral M., From Babel to Boole: The logical organization of information decompositions. Proc. R. Soc. A
481, 20240174 (2025).
- {{cite key="r43" doi="10.1103/PhysRevLett.116.238701" pmid="27341264" label="43." text="43."}}  (2016). James R. G., Barnett N., Crutchfield J. P., Information flows? A critique of transfer entropies
Phys. Rev. Lett.
116, 238701 (2016).
- {{cite key="r44" doi="10.1103/PhysRevE.81.041907" pmid="20481753" label="44." text="44."}}  (2010). Barrett A. B., Barnett L., Seth A. K., Multivariate Granger causality and generalized variance. Phys. Rev. E
81, 041907 (2010).
- {{cite key="r45" doi="10.1162/artl.2010.16.2.16204" pmid="20067405" label="45." text="45."}}  (2010). Seth A. K., Measuring autonomy and emergence via Granger causality. Artif. Life
16, 179–196 (2010).
- {{cite key="r46" doi="10.1371/journal.pcbi.1008289" pmid="33347467" label="46." text="46."}}  (2020). Rosas F. E., et al. , Reconciling emergences: An information-theoretic approach to identify causal emergence in multivariate data. PLoS Comput. Biol.
16, e1008289 (2020).
- {{cite key="r47" doi="10.1098/rsta.2021.0246" pmid="35599558" label="47." text="47."}}  (2022). Mediano P. A., et al. , Greater than the parts: A review of the information decomposition approach to causal emergence. Philos. Trans. R. Soc. A
380, 20210246 (2022).
- {{cite key="r48" label="48." text="48."}}  (2012). Lizier J. T., Prokopenko M., Zomaya A. Y., Local measures of information storage in complex distributed computation. Inf. Sci.
208, 39–54 (2012).
- {{cite key="r49" doi="10.48550/arXiv.1606.08313" label="49." text="49."}}  (2016). Mediano P. A. M., Farah J. C., Shanahan M., Integrated information and metastability in systems of coupled oscillators. arXiv [Preprint] (2016). 10.48550/arXiv.1606.08313 (Accessed 2 September 2025).
- {{cite key="r50" doi="10.1016/j.neunet.2019.03.001" pmid="30903946" label="50." text="50."}}  (2019). Aguilera M., Di Paolo E., Integrated information in the thermodynamic limit. Neural Netw.
114, 136–146 (2019).
- {{cite key="r51" doi="10.1063/5.0063384" pmid="35105139" label="51." text="51."}}  (2022). Mediano P. A., et al. , Integrated information as a common signature of dynamical and information-processing complexity. Chaos Interdiscip. J. Nonlinear Sci.
32, 013115 (2022).
- {{cite key="r52" doi="10.1371/journal.pcbi.1001052" pmid="21283779" label="52." text="52."}}  (2011). Barrett A. B., Seth A. K., Practical measures of integrated information for time-series data. PLoS Comput. Biol.
7, 1–18 (2011).
- {{cite key="r53" doi="10.1371/journal.pcbi.1005123" pmid="27870846" label="53." text="53."}}  (2016). Tegmark M., Improved measures of integrated information. PLoS Comput. Biol.
12, e1005123 (2016).
- {{cite key="r54" label="54." text="54."}}  (2014). Griffith V., A principled infotheoretic ’-like measure. arXiv [Preprint] (2014). https://arxiv.org/abs/1401.0978.
- {{cite key="r55" label="55." text="55."}}  (2011). Williams P. L., Beer R. D., Generalized measures of information transfer. arXiv [Preprint] (2011). https://arxiv.org/abs/1102.1507.
- {{cite key="r56" doi="10.1038/s41562-020-01003-6" pmid="33398141" label="56." text="56."}}  (2021). Deco G., Vidaurre D., Kringelbach M. L., Revisiting the global workspace orchestrating the hierarchical organization of the human brain. Nat. Hum. Behav.
5, 497–511 (2021).
- {{cite key="r57" doi="10.7554/eLife.88173" pmid="39022924" label="57." text="57."}}  (2024). Luppi A. I., et al. , A synergistic workspace for human consciousness revealed by integrated information decomposition. eLife
12, RP88173 (2024).
- {{cite key="r58" doi="10.1103/PhysRevE.108.014304" pmid="37583178" label="58." text="58."}}  (2023). Barnett L., Seth A. K., Dynamical independence: Discovering emergent macroscopic processes in complex dynamical systems. Phys. Rev. E
108, 014304 (2023).
- {{cite key="r59" doi="10.1016/j.celrep.2023.112844" pmid="37498741" label="59." text="59."}}  (2023). Müller E. J., et al. , The non-specific matrix thalamus facilitates the cortical information processing modes relevant for conscious awareness. Cell Rep.
42, 112844 (2023).
- {{cite key="r60" doi="10.1073/pnas.2207677120" pmid="36603032" label="60." text="60."}}  (2023). Varley T. F., Sporns O., Schaffelhofer S., Scherberger H., Dann B., Information-processing dynamics in neural networks of macaque cerebral cortex reflect cognitive state and behavior. Proc. Natl. Acad. Sci. U.S.A.
120, e2207677120 (2023).
- {{cite key="r61" doi="10.1371/journal.pcbi.1006957" pmid="31613882" label="61." text="61."}}  (2019). Li M., et al. , Transitions in information processing dynamics at the whole-brain network level are driven by alterations in neural gain. PLoS Comput. Biol.
15, e1006957 (2019).
- {{cite key="r62" label="62." text="62."}}  (2017). Ince R. A. A., Measuring multivariate redundant information with pointwise common change in surprisal. Entropy
19, e01591 (2017).
- {{cite key="r63" doi="10.1103/PhysRevE.91.052802" pmid="26066207" label="63." text="63."}}  (2015). Barrett A. B., Exploration of synergistic and redundant information sharing in static and dynamical Gaussian systems. Phys. Rev. E
91, 052802 (2015).
- {{cite key="r64" label="64." text="64."}}  (1954). McGill W. J., Multivariate information transmission. Psychometrika
19, 97–116 (1954).
- {{cite key="r65" doi="10.1523/JNEUROSCI.5068-13.2014" pmid="24899711" label="65." text="65."}}  (2014). Deco G., et al. , How local excitation-inhibition ratio impacts the whole brain dynamics. J. Neurosci.
34, 7886–7898 (2014).
- {{cite key="r66" doi="10.1523/JNEUROSCI.2523-11.2012" pmid="22399758" label="66." text="66."}}  (2012). Deco G., Jirsa V. K., Ongoing cortical activity at rest: Criticality, multistability, and ghost attractors. J. Neurosci.
32, 3366–3375 (2012).
- {{cite key="r67" doi="10.1523/JNEUROSCI.1091-13.2013" pmid="23825427" label="67." text="67."}}  (2013). Deco G., et al. , Resting-state functional connectivity emerges from structurally and dynamically shaped slow linear fluctuations. J. Neurosci.
33, 11239–11252 (2013).
- {{cite key="r68" doi="10.1016/j.neuroimage.2014.11.001" pmid="25462790" label="68." text="68."}}  (2015). Hansen E. C., Battaglia D., Spiegler A., Deco G., Jirsa V. K., Functional connectivity dynamics: Modeling the switching behavior of the resting state. NeuroImage
105, 525–535 (2015).
- {{cite key="r69" doi="10.1038/s41598-020-74060-6" pmid="33082424" label="69." text="69."}}  (2020). Herzog R., et al. , A mechanistic model of the neural entropy increase elicited by psychedelic drugs. Sci. Rep.
10, 17725 (2020).
- {{cite key="r70" doi="10.1016/j.cub.2018.07.083" pmid="30270185" label="70." text="70."}}  (2018). Deco G., et al. , Whole-brain multimodal neuroimaging model using serotonin receptor maps explains non-linear functional effects of LSD. Curr. Biol.
28, 1–10 (2018).
- {{cite key="r71" doi="10.1038/s42003-022-03330-y" pmid="35444252" label="71." text="71."}}  (2022). Luppi A. I., et al. , Whole-brain modelling identifies distinct but convergent paths to unconsciousness in Anaesthesia and disorders of consciousness. Commun. Biol.
5, 384 (2022).
- {{cite key="r72" doi="10.1006/nimg.2000.0630" pmid="10988040" label="72." text="72."}}  (2000). Friston K. J., Mechelli A., Turner R., Price C. J., Nonlinear responses in fMRI: The Balloon model, Volterra kernels, and other hemodynamics. NeuroImage
12, 466–477 (2000).
- {{cite key="r73" doi="10.1016/j.resp.2013.06.016" pmid="23811194" label="73." text="73."}}  (2013). Nemati S., et al. , Respiration and heart rate complexity: Effects of age and gender assessed by band-limited transfer entropy. Respir. Physiol. Neurobiol.
189, 27–33 (2013).
- {{cite key="r74" label="74." text="Pini et al., 2019"}} Pini N. (2019). Pini N., et al. , “Lagged transfer entropy analysis to investigate cardiorespiratory regulation in newborns during sleep” in Biostec-Biosignals (Scitepress, 2019), pp. 139–146.
- {{cite key="r75" doi="10.3389/fphys.2020.00134" pmid="32158402" label="75." text="75."}}  (2020). de Abreu R. M., et al. , A transfer entropy approach for the assessment of the impact of inspiratory muscle training on the cardiorespiratory coupling of amateur cyclists. Front. Physiol.
11, 134 (2020).
- {{cite key="r76" doi="10.1152/ajpregu.1996.271.4.R1078" pmid="8898003" label="76." text="76."}}  (1996). Iyengar N., Peng C., Morin R., Goldberger A. L., Lipsitz L. A., Age-related alterations in the fractal scaling of cardiac interbeat interval dynamics. Am. J. Physiol. Regul. Integr. Comp. Physiol.
271, R1078–R1084 (1996).
- {{cite key="r77" label="77." text="77."}}  (1998). Feldman D. P., Crutchfield J. P., Measures of statistical complexity: Why?
Phys. Lett. A
238, 244–252 (1998).
- {{cite key="r78" doi="10.1126/scitranslmed.3006294" pmid="23946194" label="78." text="78."}}  (2013). Casali A. G., et al. , A theoretically based index of consciousness independent of sensory processing and behavior. Sci. Transl. Med.
5, 198ra105 (2013).
- {{cite key="r79" doi="10.3389/fninf.2014.00001" pmid="24501593" label="79." text="79."}}  (2014). Wibral M., Lizier J. T., Vögler S., Priesemann V., Galuske R., Local active information storage as a tool to understand distributed neural information processing. Front. Neuroinf.
8, 1 (2014).
- {{cite key="r80" label="80." text="Rauh et al., 2014"}} Rauh J. (2014). Rauh J., Bertschinger N., Olbrich E., Jost J., “Reconsidering unique information: Towards a multivariate information decomposition” in IEEE International Symposium on Information Theory (IEEE, 2014), pp. 2232–2236.
- {{cite key="r81" label="81." text="81."}}  (2018). James R. G., Emenheiser J., Crutchfield J. P., Unique information via dependency constraints. J. Phys. A Math. Theor.
52, 014002 (2018).
- {{cite key="r82" label="82." text="82."}}  (1990). Berger J. O., Robust Bayesian analysis: Sensitivity to the prior. J. Stat. Plan. Inference
25, 303–328 (1990).
- {{cite key="r83" doi="10.3390/e24081021" pmid="35893001" label="83." text="83."}}  (2022). Kay J. W., Schulz J. M., Phillips W. A., A comparison of partial information decompositions using data from real and simulated layer 5b pyramidal cells. Entropy
24, 1021 (2022).
- {{cite key="r84" label="84." text="84."}}  (2018). Pearl J., Mackenzie D., The Book of Why: The New Science of Cause and Effect (Basic Books, 2018).
- {{cite key="r85" label="85." text="85."}}  (2021). Battiston F., et al. , The physics of higher-order interactions in complex systems. Nat. Phys.
17, 1093–1098 (2021).
- {{cite key="r86" label="86." text="86."}}  (2022). Rosas F. E., et al. , Disentangling high-order mechanisms and high-order behaviours in complex systems. Nat. Phys.
18, 476–477 (2022).
- {{cite key="r87" label="87." text="87."}}  (2020). Battiston F., et al. , Networks beyond pairwise interactions: Structure and dynamics. Phys. Rep.
874, 1–92 (2020).
- {{cite key="r88" label="88." text="Takens et al., 1981"}} Takens F. (1981). Takens F., “Detecting strange attractors in turbulence” in Dynamical Systems and Turbulence, Rand D., Young L.-S., Eds. (Springer, 1981), pp. 366–381.
- {{cite key="r89" doi="10.1038/s41467-018-04725-4" pmid="29899335" label="89." text="89."}}  (2018). Wilting J., Priesemann V., Inferring collective dynamical states from widely unobserved systems. Nat. Commun.
9, 1–7 (2018).
