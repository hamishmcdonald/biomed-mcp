# Greater than the parts: a review of the information decomposition approach to causal emergence

### Pedro A M Mediano

### Fernando E Rosas

### Andrea I Luppi

### Henrik J Jensen

### Anil K Seth

### Adam B Barrett

### Robin L Carhart-Harris

### Daniel Bor

- Author information

- Article notes

- Copyright and License information

One contribution of 17 to a theme issue ‘ Emergent phenomena in complex physical and socio-technical systems: from cells to societies ’.

Corresponding author.

#### Roles

Received 2021 Sep 15; Accepted 2022 Feb 7; Issue date 2022 Jul 11.

Published by the Royal Society under the terms of the Creative Commons Attribution License http://creativecommons.org/licenses/by/4.0/ , which permits unrestricted use, provided the original author and source are credited.

## Abstract

Emergence is a profound subject that straddles many scientific disciplines, including the formation of galaxies and how consciousness arises from the collective activity of neurons. Despite the broad interest that exists on this concept, the study of emergence has suffered from a lack of formalisms that could be used to guide discussions and advance theories. Here, we summarize, elaborate on, and extend a recent formal theory of causal emergence based on information decomposition, which is quantifiable and amenable to empirical testing. This theory relates emergence with information about a system’s temporal evolution that cannot be obtained from the parts of the system separately. This article provides an accessible but rigorous introduction to the framework, discussing the merits of the approach in various scenarios of interest. We also discuss several interpretation issues and potential misunderstandings, while highlighting the distinctive benefits of this formalism.

This article is part of the theme issue ‘Emergent phenomena in complex physical and socio-technical systems: from cells to societies’.

Keywords: synergy, emergence, information decomposition

## 1.  Introduction

Emergence is a key concept in several challenging open questions in science and philosophy, and a subject of long-standing debate. A distinctively controversial topic, research on emergence has been characterized by differing assumptions and positions—explicit and implicit—about its nature and role within science. At one extreme of the spectrum, reductionism claims that all that is ‘real’ can always be explained based on sufficient knowledge of a system’s smallest constituents, and that coarse-grained explanations are mere byproducts of our limited knowledge and/or computational ability. At the other extreme, strong forms of emergentism argue for a radical independence between layers of reality, such that some high-level phenomena are in principle irreducible to their low-level constituents.

Modern scientific practice is dominated by reductionist assumptions, at least in its overall theoretical and philosophical commitments. At the same time, the hierarchical organization and in-practice relative independence of the domains of different scientific disciplines (e.g. physics, biology) suggests that some form of emergentism remains in play. There is, therefore, a need to formulate principled, rigorous and consistent formalisms of emergence, a need that is especially pressing for those topics where strong emergentism retains intuitive appeal—such as the relationship between consciousness and the brain.

Riding on a wave of renewed philosophical investigations [ 1 , 2 ], recent work is opening a new space of discussion about emergence that is firmly within the realm of empirical scientific investigation [ 3 – 9 ]. This work is developing formal principles and analytical models, which promise to facilitate discussions among the community of interested researchers. Moreover, having a formal theory of emergence will allow scientists to formulate rigorous, falsifiable conjectures about emergence in different scenarios and test them on data.

This article presents an overview of a recently proposed formal theory of causal emergence [ 7 ] based on the framework of partial information decomposition (PID) [ 10 ]. By contrast with other proposals, this approach is primarily mereological : emergence is considered to be a property of part-whole relationships within a system, which depends on the relationship between the dynamics of parts of the system and macroscopic features of interest. In what follows, we outline the necessary mathematical background, present the core principles of the theory, and review some of its key properties and applications.

## 2.  Technical preliminaries

### (a) . An information-centric perspective on complex systems

Information theory is deeply rooted in probability theory, to the extent that the axiomatic bases of both are formally equivalent [ 11 ]. Both approaches, in turn, are illuminated by the seminal work of E. T. Jaynes on the foundations of thermodynamics [ 12 ], which proposes that probability theory can be understood as an extension of Aristotelian logic that applies to scenarios of partial or incomplete knowledge. In this context, probability distributions are to be understood as epistemic statements used to represent states of limited knowledge, and Shannon’s entropy corresponds to a fundamental measure of uncertainty.

This perspective leads to principled and broadly applicable interpretations of information-theoretic quantities. In fact, while information theory was created to solve engineering problems in data transmission [ 13 ], modern approaches cast information quantities as measures of belief-updating in statistical inference [ 14 – 16 ]. In this view, measuring the mutual information between parts of a complex system does not require assuming one is ‘sending bits’ to the other over some channel—instead, mutual information can be seen as the strength of the evidence supporting a statistical model in which the two parts are coupled (although see [ 17 ] for an alternative discussion). Furthermore, information-theoretic tools are widely applicable in practice, spanning categorical, discrete and continuous, as well as linear and nonlinear scenarios. A variety of estimators and open-source software is available, whose diversity in terms of assumptions and requirements allows reliable calculations on a broad range of practical scenarios [ 18 – 20 ].

Together, these properties place information theory as a particularly well-suited framework to study interdependencies in complex systems, establishing information as a ‘common currency’ of interdependence that allows one to assess and compare diverse systems in a principled and substrate-independent manner [ 21 – 23 ].

### (b) . The fine art of information decomposition

Shannon’s information is particularly useful for the study of complex systems due to its decomposability. For example, the information about a variable Y provided by two predictors X 1 and X 2 , denoted by I ( X 1 , X 2 ; Y ) , can be decomposed via the information chain-rule [ 24 ] as

where I ( X 1 ; Y ) corresponds to the information provided by X 1 , and I ( X 2 ; Y | X 1 ) refers to the information provided by X 2 when X 1 is already known. Taking this idea one step further, the PID framework [ 10 ] proposes to decompose each of these terms into information atoms as follows:

where Red ( X 1 , X 2 ; Y ) represents the redundant information about Y that is contained in both X 1 and X 2 , Un ( X 1 ; Y | X 2 ) and Un ( X 2 ; Y | X 1 ) correspond to the unique information that is conveyed by X 1 or X 2 but not the other, and Syn ( X 1 , X 2 ; Y ) refers to the synergistic information that is provided by X 1 and X 2 together but not by each of them separately. For example, consider our two eyes as sources of visual information about the environment. The information that we still have when we close either eye is redundant (e.g. information about colour), while the extra information we derive from combining them (e.g. stereoscopic information about depth) is synergistic. For further reading on PID, we refer the reader to refs. [ 10 , 25 , 26 ].

### (c) . Decomposing information dynamics: From PID to Φ ID

As a final piece of mathematical background, we now show how information decomposition can be applied to the temporal evolution of a stochastic dynamical system. Let’s consider two interdependent processes sampled at times t and t ′ > t , and denote their corresponding values as X t 1 , X t 2 and X t ′ 1 , X t ′ 2 , respectively. The information that these two processes carry together from t to t ′ is given by the time-delayed mutual information (TDMI), denoted by I ( X t ; X t ′ ) where X t = ( X t 1 , X t 2 ) . By regarding X t 1 and X t 2 as predictors and the joint future state X t ′ as target, equations ( 2.1 ) and ( 2.2 ) allow us to decompose the TDMI as follows:

However, this decomposition considers the future state as a single entity and, hence, cannot discriminate between the various ways in which the predictors affect different parts of the target.

This important limitation is overcome by a finer decomposition, called integrated information decomposition ( Φ ID ) [ 27 ], which establishes information atoms not only in terms of the relationship between the predictors, but also between the targets (see figure 1 ). For example, information can be carried redundantly by X t 1 , X t 2 but received synergistically by X t ′ 1 , X t ′ 2 , which corresponds to a Φ ID atom denoted (in simplified notation) by Red → Syn .

#### Figure 1.

Schematic of the Φ ID approach to causal emergence. ( a ) Lattice of Φ ID information atoms, with atoms corresponding to causal decoupling ( G ) and downward causation ( D ) highlighted. ( b ) Relationship between system variables X t , supervenient variables V t and emergent properties (cf. equation ( 3.2 )). Images adapted from [ 7 , 27 , 28 ]. (Online version in colour.)

By considering these dynamical information atoms, Φ ID establishes a way of decomposing PID atoms into a sum of finer Φ ID atoms. In particular, each of the four PID atoms can be decomposed into four Φ ID atoms, which brings a decomposition of the TDMI into 4 × 4 = 16 distinct atoms. For more details about the interpretation of each of the Φ ID atoms, and their generalization to more than two time series, we refer the reader to refs. [ 27 , 28 ] (see figure 1 ).

## 3.  Formalizing mereological causal emergence

The first step towards using Φ ID to formalize causal emergence is to formalize the notion of supervenience . For this purpose, one says that a variable V t is supervenient on the state of the system X t if it is a (possibly noisy) function of X t . This definition implies that to have a difference in V t it is necessary for some difference in X t to occur.

Building on this definition, a supervenient feature V t is said to exhibit causal emergence of order k if it has predictive power about the future evolution of the underlying system X t = ( X t 1 , … , X t n ) that is k th-order unique with respect to the state of each part of the system, i.e. if

The notion of k th-order unique information comes from a PID of n predictors, which generalizes the case of two predictors discussed in the previous section [ 7 , appendix A]. Intuitively, the k th-order unique information Un ( k ) ( V t ; X t ′ | X t ) is the information about X t ′ that V t has access to and no subset of k or fewer parts of X t has access to on its own (although bigger groups may). Causal emergence is, therefore, defined as the capability of some supervenient feature to provide predictive power that cannot be reduced to underlying microscale phenomena—up to order k . Put simply, emergent features have more predictive power than their constituent parts. As an example, consider a bivariate binary system in which the future depends on the parity (i.e. the XOR) of the past [ 7 , fig. 1]. The output of an XOR gate cannot be predicted from either input alone, so a suitably defined feature V t = X t 1 ⊕ X t 2 (where ⊕ denotes the XOR operator) will have greater predictive power than the parts of the system, and thus qualify as an emergent feature.

Crucially, this framework accommodates the coexistence of supervenience and the irreducible predictive power of emergence, which have been previously thought as paradoxical [ 29 , 30 ]. It does so by leveraging the temporal dimension, such that supervenience is operationalized in terms of instantaneous relationships (between the system and its observables) and emergence in terms of predictive power across time . In this context, a feature could be supervenient without being causally emergent, but not vice versa . 1

One of the main consequences of this theory is that, under relatively general assumptions [ 7 ], a system’s capability to display causally emergent features depends directly on how synergistic the system’s dynamics are. Specifically, a system X t possesses causally emergent features of order k if and only if Syn ( k ) ( X t ; X t ′ ) > 0 [ 7 , theorem 1]. Intuitively, Syn ( k ) ( X t ; X t ′ ) is the information about the future evolution that is provided by the whole system, but is not contained in any set of k or fewer predictors when considered separately from the rest.

This result has two important implications. First, the dependence of emergence on synergistic dynamics suggests one can interpret the term Syn ( k ) ( X t ; X t ′ ) > 0 as the emergence capacity of a system. Second, we can use the formal apparatus of Φ ID to decompose Syn ( k ) and distinguish two qualitatively different types of emergence:

- (i) Downward causation , where an emergent feature has unique predictive power over specific parts of the system. Technically, a supervenient feature V t exhibits downward causation of order k over a subsystem of k time series X α if Un ( k ) ( V t ; X t ′ α | X t ) > 0 .

Downward causation , where an emergent feature has unique predictive power over specific parts of the system. Technically, a supervenient feature V t exhibits downward causation of order k over a subsystem of k time series X α if Un ( k ) ( V t ; X t ′ α | X t ) > 0 .

- (ii) Causal decoupling , in which an emergent feature V t has unique predictive power not over any constituent of size k or less, but on the system as a whole. Technically, a supervenient feature V t exhibits causal decoupling of order k if Un ( k ) ( V t ; V t ′ | X t , X t ′ ) > 0 . This corresponds to ‘persistent synergies,’ involving macroscopic variables that have causal influence on other macroscopic variables, above and beyond the microscale effects.

Causal decoupling , in which an emergent feature V t has unique predictive power not over any constituent of size k or less, but on the system as a whole. Technically, a supervenient feature V t exhibits causal decoupling of order k if Un ( k ) ( V t ; V t ′ | X t , X t ′ ) > 0 . This corresponds to ‘persistent synergies,’ involving macroscopic variables that have causal influence on other macroscopic variables, above and beyond the microscale effects.

Further derivations show that a system has features that exhibit k th-order downward causation if and only if D ( k ) ( X t ; X t ′ ) > 0 , and has k th-order causally decoupled features if and only if G ( k ) ( X t ; X t ′ ) > 0 , where D ( k ) and G ( k ) are suitably defined Φ ID -based functions (see [ 7 ] for details). Moreover, the Φ ID framework shows that this taxonomy of emergent phenomena is exhaustive, as the emergence capacity of a system can be decomposed (see figure 1 ) as

In summary, these equations imply that causal emergence takes place when groups of variables influence the future of the system together, but not separately . Hence, it is not just about counting how many variables predict the system’s future state, but evaluating how they do it.

A final aspect of this theory worth highlighting is that it provides practical measures that are readily computable in large systems. In general, the value of the terms in equations ( 3.1 ) and ( 3.2 ) depends on a choice of redundancy function, 2 whose estimation often requires large amounts of data as system size grows. Fortunately, the Φ ID formalism of causal emergence enables the derivation of simple measures that provide sufficient criteria for emergence and are independent of the choice of redundancy function. Importantly, these measures are relatively easy to calculate, as they avoid the ‘curse of dimensionality’ since they rely only on k th-order marginals, which are much easier to estimate than the full n th-order joint distribution. This key feature allows the framework to be applicable to a wide range of scenarios, as illustrated by the applications reviewed in §5. More information about these measures can be found in [ 7 ].

## 4.  Interpretation and remarks

Having considered the main technical elements of the formalism, this section discusses some key aspects of its interpretation while clarifying some potential misunderstandings.

### (a) . Interventionist versus probabilistic causation

Some interpretations (e.g. [ 31 ]) of the presented framework place emphasis on its relation to the Granger notion of probabilistic causation, as the definition of causal emergence is based on predictive ability—as opposed to, for example, interventionist approaches to causality based on counterfactuals, as proposed by Pearl & Mackenzie [ 32 ]. However, it is important to note that the framework presented here belongs to neither the Granger nor Pearl schools of thought, and admits both kinds of causal interpretation depending on the underlying probability distribution from which the relevant quantities are computed. As a matter of fact, all the quantities described in §3 and [ 7 ] depend only on the joint probability distribution p ( X t ′ , X t ) . If this distribution is built using a conditional distribution p ( X t ′ | X t ) that is equivalent to a do() distribution in Pearl’s sense [ 32 ], and the system satisfies a few other properties, 3 then the results of Φ ID can be interpreted in an interventionist causal sense. On the other hand, if the distribution is built on purely observational data, then the decomposition obtained from Φ ID generally should be understood in the Granger-causal sense (i.e. as referring to predictive ability). In both cases, the formalism developed here applies directly, and it is only the interpretation of the findings that needs to be adapted.

It is also important to clarify that the reason why correlation between variables of a system of interest often does not imply causation is because of hidden (i.e. unobserved) variables. However, if all the relevant variables are measured, then Granger- and Pearl-type analyses coincide. Therefore, we emphasize that while some results might not have an intervention-type interpretation, this is not due to limitations of the formalism in principle but only due to limitations of measurement in practice.

### (b) . Lack of invariance under change of coordinates

A possible objection to the framework outlined here is that it critically depends on the specific partition of the underlying system, i.e. on how the parts are defined. Put differently, synergy and unique information are not invariant under changes in the way the micro-elements are construed—what is technically known as ‘change of coordinates’. 4

It is important to remark that this lack of invariance is not a bug, but rather a feature of our framework. Recall that our theory is fundamentally a mereological one—i.e. about the relationship between the whole and its parts. Therefore, it is only natural that if the parts change, quantification of the part-whole relationships observed in the system should change too. Put differently, it is reasonable to expect that a mereological account of emergence should critically depend on how the parts are defined, and that any conclusions should be able to change if those parts change.

Following on from §2, we highlight that this property aligns well with the epistemic interpretation of probabilities spearheaded by Jaynes [ 12 ]. If one embraces the idea that probabilistic descriptions are representations of states of knowledge, then it follows that the coordinates used to describe the system determine how the joint distribution ought to be marginalized—which is also part of our state of knowledge. Then, it is to be expected that changing the system’s coordinates should change any conclusions drawn from the relationship between marginals—including causal emergence.

### (c) . On the order and scale of emergence

Although most of the empirical results from Φ ID presented in the literature so far (reviewed in the next section) correspond to emergence of order k = 1 , it is important to highlight that the formalism allows us to tune the value of k to detect emergence at various spatial scales. In fact, being k th-order emergent implies that there is predictive ability related to interactions of order k + 1 or more. In this regard, it is to be noted that a k th-order emergent feature is emergent for all orders j < k , and hence increasing the order makes finding emergent features increasingly challenging. As no system of n parts can display causal emergence of n th order, 5 an interesting question is to identify the maximum k at which emergence takes place—which establishes a characteristic scale for that particular phenomenon.

A related potential misunderstanding is to believe that the Φ ID framework for causal emergence only concerns predictive ability at the microscale, without establishing a proper comparison with a macroscale [ 8 ]. It is important to clarify that this approach to emergence is established in terms of supervenient macroscopic variables, which may be considered emergent depending on their dynamics and predictive power over the evolution of the system—not too dissimilar from other approaches [ 5 , 8 ]. The fact that dynamical synergy enables the existence of such emergent variables is not an assumption, but a consequence of the theory. Moreover, this result enables a powerful method to characterize emergence: unlike other theories, the Φ ID approach to causal emergence can determine the overall capability of a system to host emergent properties without the need to specify any particular macroscopic variable. Further, the ‘scale’ of emergence is tuned by the emergence order k , which sets the measures to focus on high-order interdependencies that do not play a role at scales smaller than k + 1 [ 27 ].

## 5.  Applications

Despite its recent inception, the presented framework has already proven capable of providing insights about a wide range of phenomena (see figure 2 ). In the following, we first present case studies that demonstrate how the framework aligns with paradigmatic examples of putative emergent behaviour, and then discuss recent results related to the human brain.

### Figure 2.

Example published applications of the Φ ID approach to causal emergence. Examples include ( a ) Conway’s Game of Life, ( b ) a bird flocking model, ( c ) macaque ECoG during motor control [ 7 ], ( d ) human resting-state fMRI brain activity [ 34 ] and ( e ) human fMRI during loss of consciousness [ 35 ]. Images reproduced from [ 7 , 34 , 35 ] and the Neurotycho database . (Online version in colour.)

This framework provides two approaches to assess emergence in practice: one can (i) test if a given feature of interest has emergent behaviour either directly with the definition ( equation 3.1 ) or via the practical criteria discussed at the end of §3, or one can (ii) calculate the capacity of a system to host any emergent feature by computing its dynamical synergy. The latter approach is more encompassing, but requires one to use a redundancy function (see §3) and usually scales poorly with number of parts—making its calculation in large systems very challenging. The former approach focuses on a particular feature, but circumvents those problems allowing one to deal with large systems. In the following, the case studies reviewed in §5a use the practical criteria (i.e. not requiring a choice of redundancy function), while most in §5b calculate dynamical synergy (i.e. requiring a specific redundancy function).

### (a) . Confirming intuitions: emergence in the Game of Life and bird flocks

The efficacy of the presented framework to detect emergence was demonstrated in a paradigmatic example of emergent behaviour: Conway’s celebrated Game of Life (GoL) [ 36 ]. In GoL, simple local rules determine whether a given cell of a two-dimensional grid will be ON (alive) or OFF (dead) based on the number of ON cells in its immediate neighbourhood. The simple GoL rule nevertheless results in highly complex behaviour, with recognizable self-sustaining structures—known as ‘particles’—that have been shown to be responsible for information transfer and modification [ 22 ].

To study emergence in GoL, a ‘particle collider’ was considered in which two particles are set in a colliding course, and the GoL rule is run until the board reaches a steady state [ 7 ]. The emergent feature considered, V t , was a symbolic, discrete-valued vector that encodes the type of particle(s) present in the board. The Φ ID framework (in particular, practical criteria discussed in the previous section) provided a quantitative validation that particles have causally emergent properties, in line with widespread intuition, and further analyses (validated with surrogate data methods) suggested that they may be causally decoupled with respect to their substrate.

Another demonstration of the power of the framework and practical criteria was carried out in a computational model of flocking birds [ 4 , 37 ], another often-cited example of emergent behaviour whereby the flock as a whole arises from the interactions between individuals [ 7 ]. Here, the framework showed that the centre of mass can predict its own dynamics better than what can be explained from the behaviour of individual birds (see figure 2 ).

### (b) . Causal emergence in the brain

Moving from simulations to empirical data, the Φ ID framework for causal emergence was also adopted to study how motor behaviour might be emergent from brain activity. Simultaneous electrocorticogram (ECoG) and motion capture (MoCap) data of macaques performing a reaching task were analysed, focussing on the portion of neural activity encoded in the ECoG signal that is relevant to predict the macaque’s hand position. Results indicated that the motion-related signal is an emergent feature of the macaque’s brain activity [ 7 ].

In the human brain, functional magnetic resonance imaging (fMRI) makes it possible to study non-invasively the patterns of coordinated activity that take place between brain regions. Φ ID has been recently adopted to advance the study of brain dynamics, moving beyond simple measures of time series similarity (e.g. Pearson’s correlation or Shannon’s mutual information) to ‘information-resolved’ patterns in terms of Φ ID atoms. Remarkably, analyses of human fMRI data have identified a gradient with redundancy-dominated sensory and motor regions at one end, and synergy-dominated association cortices dedicated to multimodal integration and high-order cognition at the other end [ 34 ]. Recapitulating the hierarchical organization of the human brain, the synergy-rich regions of the human brain also coincide with regions that have undergone the greatest amounts of evolutionary expansion [ 34 ].

In this analysis, the synergistic information is quantified in terms of G ( k ) ( X t ; X t ′ ) (see equation ( 3.2 )) with k = 1 calculated over the joint dynamics of pairs of brain areas, 6 which corresponds to the capacity of those dynamics for causal decoupling (see §3). Therefore, the results reported in [ 34 ] indicate that causal emergence (decoupling) increases both along the cortical hierarchy of the human brain, and across the gap from non-human primates to humans.

Relatedly, there has been a long-standing debate on whether consciousness could be viewed as an emergent phenomenon enabled by the complex interactions between neurons. The framework presented here provides ideal tools to rigorously and empirically tackle this question. Moreover, causal decoupling is one of the information atoms of a putative measure of consciousness known as integrated information [ 27 ], which associates the ability to host consciousness with the extent to which a system’s information is ‘greater than the sum of its parts’ [ 38 ]. Interestingly, analysis of fMRI data showed that loss of consciousness due to brain injury corresponds to a reduction of integrated information in the brain [ 35 ]. In this way, the more nuanced view on neural information dynamics offered by Φ ID holds the promise of further insights for our understanding of consciousness as an emergent phenomenon [ 28 ].

## 6.  Conclusion

This article presents a review of how recent developments on information decomposition naturally lead to a formal theory of causal emergence. Although this mereological approach to causal emergence is one of many within a rapidly growing field, it has already shown wide applicability across diverse scientific questions. Therefore, the present review sought to bring together the technicalities of the formalism, its interpretation, and results of its practical application, so that each may inform the understanding of the other.

One special feature of this framework is how it allows practical criteria that are applicable to relatively large systems, which opens a broad range of exciting future applications. However, these tools require an explicit feature of interest, whose definition may not be clear in some scenarios of interest (e.g. in resting-state fMRI data). This limitation can be avoided by calculating the capacity of emergence of the dynamics, but the calculation of this scales poorly with the system size—making the calculation of the emergence capacity of large systems (such as highly multivariate brain data) currently unfeasible. Developing procedures to either identify emergent features, or to efficiently calculate emergent capacity in large systems are important avenues for future work.

We hope that the theoretical and empirical advances reviewed in this article may stimulate the growing scientific interest on emergence, which may lead the way towards future breakthroughs on major questions about the role of emergence in the natural world.

## Acknowledgements

We thank Joe Dewhurst, Erik Hoel and Thomas Varley for useful discussions. A.K.S. is supported by the European Research Council (grant no. 101019254), and by the Dr. Mortimer and Theresa Sackler Foundation.

## Footnotes

For example, the feature V t = f ( X t ) = X t 1 is supervenient but not emergent, as it does not predict anything above and beyond individual variables.

Multiple redundancy functions exist, and ongoing work is exploring the strengths and weaknesses of different choices. For more information, see [ 27 ] and the extensive PID literature.

Technically known as faithfulness and causal Markov conditions—see [ 33 ] for a detailed description.

As a simple example, consider the XOR gate Y = X 1 ⊕ X 2 , with X 1 , X 2 i.i.d. unbiased coin flips, and the change of coordinates ( Z 1 , Z 2 ) = ( X 1 ⊕ X 2 , X 1 ) . In this case, Syn ( X 1 , X 2 ; Y ) = 1 , while Un ( Z 1 ; Y | Z 2 ) = 1 , showing that information atoms are not invariant under changes of coordinates in general.

This mathematical fact implies that this framework does not support phenomena that are not describable by n th-order interactions.

The analysis focuses on pairs of areas because currently there is a lack of efficient estimators of G ( k ) ( X t ; X t ′ ) for three or more time series. Developing such estimators is an important avenue for future work.

## Contributor Information

Pedro A. M. Mediano, Email: pam83@cam.ac.uk.

Fernando E. Rosas, Email: f.rosas@imperial.ac.uk.

## Data accessibility

This article has no additional data.

## Authors' contributions

P.A.M.M.: Conceptualization, writing—original draft, writing—review and editing; F.E.R.: conceptualization, writing—original draft, writing—review and editing; A.I.L.: conceptualization, writing—original draft, writing—review and editing; H.J.J.: conceptualization, writing—review and editing; A.K.S.: conceptualization, writing—review and editing; A.B.B.: conceptualization, writing—review and editing; R.L.-H.C.: conceptualization, funding acquisition, writing—review and editing; D.B.: conceptualization, funding acquisition, writing—review and editing.

All authors gave final approval for publication and agreed to be held accountable for the work performed therein.

## Conflict of interest declaration

We declare we have no competing interests.

## Funding

F.E.R. is supported by the Ad Astra Chandaria foundation. P.A.M.M. and D.B. are funded by the Wellcome Trust (grant no. 210920/Z/18/Z). A.I.L. is funded by the Gates Cambridge Trust.

## References

- 1. Cunningham B. 2001. 
The reemergence of ‘emergence’. Philos. Sci.
68, S62-S75. ( 10.1086/392898) [ DOI ] [ Google Scholar ]

- 2. Bedau MA, Humphreys PE. 2008. 
Emergence: contemporary readings in philosophy and science. Cambridge, MA: MIT Press. [ Google Scholar ]

- 3. Graben PB, Barrett A, Atmanspacher H. 2009. 
Stability criteria for the contextual emergence of macrostates in neural networks. Netw.: Comput. Neural Syst.
20, 178-196. ( 10.1080/09548980903161241) [ DOI ] [ PubMed ] [ Google Scholar ]

- 4. Seth AK. 2010. 
Measuring autonomy and emergence via Granger causality. Artif. Life
16, 179-196. ( 10.1162/artl.2010.16.2.16204) [ DOI ] [ PubMed ] [ Google Scholar ]

- 5. Hoel EP, Albantakis L, Tononi G. 2013. 
Quantifying causal emergence shows that macro can beat micro. Proc. Natl Acad. Sci. USA
110, 19 790-19 795. ( 10.1073/pnas.1314922110) [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 6. Klein B, Hoel E. 2020. 
The emergence of informative higher scales in complex networks. Complexity
2020, 1-12. ( 10.1155/2020/8932526) [ DOI ] [ Google Scholar ]

- 7. Rosas FE, Mediano PA, Jensen HJ, Seth AK, Barrett AB, Carhart-Harris RL, Bor D. 2020. 
Reconciling emergences: an information-theoretic approach to identify causal emergence in multivariate data. PLoS Comput. Biol.
16, e1008289. ( 10.1371/journal.pcbi.1008289) [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 8. Varley T, Hoel E. 2021. 
Emergence as the conversion of information: a unifying theory. Preprint ( https://arxiv.org/abs/2104.13368 )

- 9. Barnett L, Seth AK. 2021. 
Dynamical independence: discovering emergent macroscopic processes in complex dynamical systems. Preprint ( https://arxiv.org/abs/2106.06511 )

- 10. Williams PL, Beer RD. 2010. 
Nonnegative decomposition of multivariate information. Preprint ( https://arxiv.org/abs/1004.2515 )

- 11. Jizba P, Korbel J. 2020. 
When Shannon and Khinchin meet Shore and Johnson: equivalence of information theory and statistical inference axiomatics. Phys. Rev. E
101, 042126. ( 10.1103/PhysRevE.101.042126) [ DOI ] [ PubMed ] [ Google Scholar ]

- 12. Jaynes ET. 2003. 
Probability theory: the logic of science. Cambridge, UK: Cambridge University Press. [ Google Scholar ]

- 13. Shannon CE. 1948. 
A mathematical theory of communication. Bell Syst. Tech. J.
27, 379-423. ( 10.1002/bltj.1948.27.issue-3) [ DOI ] [ Google Scholar ]

- 14. Ince RA, Giordano BL, Kayser C, Rousselet GA, Gross J, Schyns PG. 2017. 
A statistical framework for neuroimaging data analysis based on mutual information estimated via a Gaussian copula. Hum. Brain Mapp.
38, 1541-1573. ( 10.1002/hbm.23471) [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 15. Barnett L, Bossomaier T. 2012. 
Transfer entropy as a log-likelihood ratio. Phys. Rev. Lett.
109, 138105. ( 10.1103/PhysRevLett.109.138105) [ DOI ] [ PubMed ] [ Google Scholar ]

- 16. Cliff OM, Prokopenko M, Fitch R. 2016. 
An information criterion for inferring coupling of distributed dynamical systems. Front. Rob. AI
3, 71. ( 10.3389/frobt.2016.00071) [ DOI ] [ Google Scholar ]

- 17. Barbosa LS, Marshall W, Streipert S, Albantakis L, Tononi G. 2020. 
A measure for intrinsic information. Sci. Rep.
10, 1-9. ( 10.1038/s41598-019-56847-4) [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 18. Lizier JT. 2014. 
JIDT: an information-theoretic toolkit for studying the dynamics of complex systems. Front. Rob. AI
1, 11. ( 10.3389/frobt.2014.00011) [ DOI ] [ Google Scholar ]

- 19. James RG, Ellison CJ, Crutchfield JP. 2018. 
‘dit’: a Python package for discrete information theory. J. Open Source Softw.
3, 738. ( 10.21105/joss) [ DOI ] [ Google Scholar ]

- 20. Novelli L, Wollstadt P, Mediano P, Wibral M, Lizier JT. 2019. 
Large-scale directed network inference with multivariate transfer entropy and hierarchical statistical testing. Netw. Neurosci.
3, 827-847. ( 10.1162/netn_a_00092) [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 21. Crutchfield JP, Feldman DP. 2003. 
Regularities unseen, randomness observed: levels of entropy convergence. Chaos
13, 25-54. ( 10.1063/1.1530990) [ DOI ] [ PubMed ] [ Google Scholar ]

- 22. Lizier JT. 2012. 
The local information dynamics of distributed computation in complex systems. Berlin, Germany: Springer Science & Business Media. [ Google Scholar ]

- 23. Rosas F, Ntranos V, Ellison CJ, Pollin S, Verhelst M. 2016. 
Understanding interdependency through complex information sharing. Entropy
18, 38. ( 10.3390/e18020038) [ DOI ] [ Google Scholar ]

- 24. Cover TM, Thomas JA. 1999. 
Elements of information theory. Hoboken, NJ: John Wiley & Sons. [ Google Scholar ]

- 25. Wibral M, Priesemann V, Kay JW, Lizier JT, Phillips WA. 2017. 
Partial information decomposition as a unified approach to the specification of neural goal functions. Brain Cogn.
112, 25-38. ( 10.1016/j.bandc.2015.09.004) [ DOI ] [ PubMed ] [ Google Scholar ]

- 26. Timme NM, Lapish C. 2018. 
A tutorial for information theory in neuroscience. eNeuro
5, 1-40. ( 10.1523/ENEURO.0052-18.2018) [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 27. Mediano PA, Rosas F, Carhart-Harris RL, Seth AK, Barrett AB. 2019. 
Beyond integrated information: a taxonomy of information dynamics phenomena. Preprint. ( https://arxiv.org/abs/1909.02297 )

- 28. Luppi AI, Mediano PA, Rosas F, Harrison DJ, Carhart-Harris RL, Bor D, Stamatakis EA. 2021. 
What it is like to be a bit: an integrated information decomposition account of emergent mental phenomena. Neurosci. Conscious.
2021, niab027. ( 10.1093/nc/niab027) [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 29. Bedau MA. 1997. 
Weak emergence. Philos. Perspect.
11, 375-399. ( 10.1111/0029-4624.31.s11.17) [ DOI ] [ Google Scholar ]

- 30. Bedau M. 2002. 
Downward causation and the autonomy of weak emergence. Principia: Int. J. Epistemol.
6, 5-50. [ Google Scholar ]

- 31. Dewhurst J. 2021. 
Causal emergence from effective information: neither causal nor emergent?
Thought: J. Philos.
10, 158-168. ( 10.1002/tht3.v10.3) [ DOI ] [ Google Scholar ]

- 32. Pearl J, Mackenzie D. 2018. 
The book of why: the new science of cause and effect. New York, NY: Basic Books. [ Google Scholar ]

- 33. Koller D, Friedman N. 2009. 
Probabilistic graphical models: principles and techniques. Cambridge, MA: MIT Press. [ Google Scholar ]

- 34. Luppi AI et al. 2020. 
A synergistic core for human brain evolution and cognition. BioRxiv .

- 35. Luppi AI et al. 2020. 
A synergistic workspace for human consciousness revealed by integrated information decomposition. BioRxiv .

- 36. Conway J. 1970. 
The game of life. Sci. Am.
223, 4. [ Google Scholar ]

- 37. Reynolds CW. 1987. 
Flocks, herds and schools: a distributed behavioral model, vol. 21. New York, NY: ACM. [ Google Scholar ]

- 38. Balduzzi D, Tononi G. 2008. 
Integrated information in discrete dynamical systems: motivation and theoretical framework. PLoS Comput. Biol.
4, e1000091. ( 10.1371/journal.pcbi.1000091) [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

## Associated Data

This section collects any data citations, data availability statements, or supplementary materials included in this article.

### Data Availability Statement

This article has no additional data.