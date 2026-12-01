---
title: "Goals as Emergent Autopoietic Processes"
year: "2021"
doi: "10.3389/fbioe.2021.720652"
source_format: "xml"
source_path: "levin_archive/papers/2021TomSGoalsAsEmergentAutopoieticProcesses.xml"
quality: "ok"
quality_reasons: ""
---

# Goals as Emergent Autopoietic Processes

## Abstract

While the phenomena of reaching a goal is generally represented in the framework of optimization, the phenomena of becoming of a goal is more similar to a “self-organization and emergent” rather than an “optimization and preexisting” process. In this article we provide a modeling framework for the former alternative by representing goals as emergent autopoietic structures. In order to conceptually situate our approach, we first review some of the most remarkable attempts to formally define emergence, and identify that in most cases such definitions rely on a preexisting system to be observed prior and post emergence, being thus inadequate for a formalization of emergent goals corresponding to the becoming of a systems as such (e.g. emergence of life). Next, we review how an implementation of the reaction networks framework, known as Chemical Organization Theory (COT), can be applied to formalize autopoietic structures, providing a basis to operationalize goals as an emergent process. We next revisit the definitions of emergence under the light of our approach, and demonstrate that recent taxonomies developed to classify different forms of emergence can be naturally deduced from recent work aimed to explain the kinds of changes of the organizational structure of a reaction network.

## Introduction

How can it be that simple rules of evolution at the individual level provide complex properties at a global level? Consider for example a game like chess, where the rules of the game are very simple to understand, and both the evolution of the game and the goal of it are perfectly defined by particular state configurations and transitions.

However, in order to be a good player (or in order to understand the intentions of a good player) it is necessary to not only implement configurations and transitions in our mind, but also determining which sequences of transitions drive to a winning result. The latter is an optimization process that requires an exponential amount of computation with respect to the number of movements ahead the player is willing to implement. Such optimization capacity, even for moderately large sequences of moves, cannot be directly implemented by humans. Instead, expert human players rely on concepts they create to describe the *higher level properties of the game*, so the space of possibilities can be explored in a more abstract and simpler representation of the game. These higher level properties do not describe the actual state of the game, but relational properties among the pieces which can be considered as (dis)advantageous to the player. For expert players thus, the goal of the game shifts from reaching a winning state, to reaching certain advantageous higher level relational properties, which with high confidence will unfold in a winning state.

These higher-level properties can be thought of as emergent goals, subjected to the larger winning goal, and cannot be explained in terms of the direct interactions of the entities composing the system, but as global dynamical relations. Thus, emergent properties are considered the “key ingredient that makes complex system complex” ({{cite key="B12" doi="10.1159/000094185" text="Deguet et al., 2006"}}). Notably, several emergent goals do not (at least directly) comply with a previously understood major goal. An example of this kind of goal correspond to major transitions in evolution such as the emergence of life or the emergence of language ({{cite key="B48" text="Varela, 1979"}}), where there is powerful evidence that the idea of system, expressed as chemical reactions and communication events respectively, suffers a radical change after the transition.

In order to comprehend the notion of emergent goal we must rely on sensible definitions of both emergence and goal. Goals are generally understood as an idea of the future or desired result that a person or a group of people envision, plan and commit to achieve ({{cite key="B30" doi="10.1037/0003-066X.57.9.705" text="Locke et al., 1990"}}). This line of thinking has been applied mostly to organizational and behavioural psychology, and incorporate various interesting systemic and evolutionary concepts such as resilience, adaptation, and of course emergence. However, these approaches lack of a formal framework from which models can be scientifically linked to experimental observations ({{cite key="B31" doi="10.1037/0003-066x.57.9.705" pmid="12237980" text="Locke et al., 2002"}}). Other attempts to explaining what a goal is, more related to teleology, teleonomy, and purpose, instead of starting from a priori envisioned goals, rely on the formalism of agents-based modeling or neural networks to establish a notion of goal as desired properties to be obtained in future states of their dynamics ({{cite key="B1" doi="10.1177/0725513698052000003" text="Atlan, 1998"}}; {{cite key="B32" doi="10.1016/j.neunet.2006.05.032" pmid="16949253" text="Louzoun et al., 2007"}}). However, several of these approaches rely on the properties of particular states as the defining element of what a goal is, and thus neglect non-static features which might not be properties of the states themselves, but relational properties among the states that the system visits ({{cite key="B19" doi="10.1080/03081077908960886" text="Goguen et al., 1979"}}).

One important example of such non-static kind of goal is life. Living systems are such not because they reach states having certain properties, but because of their ability to self-maintain their structure under different circumstances. Hence, the capacity for a system to reach the goal of being alive is not in its states, but in its ability to perform processes that ensure the maintainance of its self-productive structure.

Regarding emergence, there are important examples that are generally used to explain its meaning ({{cite key="B35" text="de Haan, 2006"}}; {{cite key="B58" text="B58"}}). We describe four of these examples to clarify what is commonly understood as emergence:• Flocks of birds: *hundreds of birds flying in amazing synchronicity cannot be explained from the simple rules which follow every single bird; keeping some distance while stay aligned with its nearest neighbours and avoid predators.*• Colony of ants: *Ants have simple rules of behaviour from the pheromone trail that can breath and the environment observations, but the ant colony exhibits a notable capability of organisation, exploring and exploiting their surroundings, and even deciding as a group the place in which they are going to made the colony.*• Friction: *Forces between elementary particles are conservative. However, friction emerges when considering more complex structures of matter, whose surfaces can convert mechanical energy into heat energy when rubbed against each other. Similar considerations apply to other emergent concepts in continuum mechanics such as viscosity, elasticity, tensile strength, etc.*• Stock market: *The purely self-interested actions of thousands of buyers and sellers results in complex global characteristics of economy such as shifts in activity and valuation or bubbles and crashes.*

There are various approaches to define emergence in philosophy and in various branches of science ({{cite key="B34" text="Mill, 1843"}}; {{cite key="B11" doi="10.7551/mitpress/1428.001.0001" text="Darley, 1994"}}; {{cite key="B5" doi="10.3406/intel.1997.1559" text="Bonabeau et al., 1997"}}; {{cite key="B22" text="Holland, 1998"}}; {{cite key="B24" text="Johnson, 2001"}}; {{cite key="B26" doi="10.1086/338780" text="Keith Sawyer, 2001"}}; {{cite key="B29" doi="10.1162/106454603321489518" pmid="12725681" text="Kubík, 2003"}}; {{cite key="B21" doi="10.1142/s0219525907001082" text="Hauptman, 2007"}}). Most accepted approaches to emergence rely on the fact that emergent properties cannot be directly deduced from a local point of view, but require the evolution (unfolding) of the system in a larger time-scale than the scale at which local interactions are defined, and also requires the capacity to observe the system at a global scale (in space or quantity), beyond the scale (in space or quantity) of local interactions.

Therefore, emergence is a concept that does not reside in the state of the entities, but in their space-time (and other qualia) dynamics, and in the properties of the relations driving such dynamics. Hence, we propose that emergent goals (such as life) are better explained in terms of the relational processes that constitute their dynamics of existence rather than in terms of the states they reach and the properties that can be observed for such states ({{cite key="B42" doi="10.1016/j.biosystems.2020.104314" pmid="33271251" text="Rubin et al., 2021"}}).

Among the definitions of emergence, while most definitions attempt to differentiate two layers of description (or observation), one specifying the *rules of the entities forming the system*, and another specifying the *behaviour of the system as a whole*, a small proportion of such definitions attempts at formalizing what these two layers contain, and on what operational basis these two layers can be linked. Additionally, several definitions of emergence lack of a formal definition of what a system is and what is to observe a system. Thus, a formalization of the notion of emergence where all concepts are developed in terms of objects and operations among these objects, i.e. an operationalization of the notion of emergence, would permit its proper measurement and quantification, and in this sense we could subject the concept of emergence to unambiguous scientific enquiry (for a review of the notion of operationalization of systems and its relation to synthetic biology we refer to ({{cite key="B60" doi="10.1093/bib/2.3.258" pmid="11589586" text="Wolkenhauer, 2001"}})). Such approach will be equally useful to synthetic biologists studying emergence of life and other major transitions in evolution which set up their own goal, as well as to other domains of basic and social scientists attempting to explain goals that become such *via* emergent processes.

In this article we operationalize the notion of goal by first proposing an operational notion of system, and then of goal as an emergent process within it. In particular, we propose that process based modeling, and particularly chemical organization theory (COT) allows to characterize the notion of system and the phenomenon of goal emergence in a clear way. In previous work we have developed an operational account of the notion of system using reaction networks ({{cite key="B53" doi="10.3390/systems5010011" text="Veloz et al., 2017"}}) and have shown that organizations (in the COT sense), corresponding to collections of species in a reaction network that form closed and self-maintaining sub-networks, can model systems of not only (synthetic) biological, but of diverse (and even interdisciplinary) nature ({{cite key="B52" doi="10.1007/s00285-012-0626-6" pmid="23179132" text="Veloz et al., 2014"}}; {{cite key="B56" doi="10.1007/s10699-019-09639-y" text="Veloz, 2020"}}; {{cite key="B50" doi="10.1007/s00500-020-05530-2" text="Veloz et al., 2021"}}).

Organizations implement an abstract form of autopoietic system, as they are able to persist in time through their operationally closed processes of self-production ({{cite key="B14" doi="10.1007/s11538-006-9130-8" pmid="17415616" text="Dittrich et al., 2007"}}; {{cite key="B55" text="Veloz et al., 2011"}}). Although organizations have no reference to the spatial configuration of the entities involved at the spatial level, they represent all forms of self-productive dynamics of a reaction network ({{cite key="B7" doi="10.1093/bioinformatics/btn228" pmid="18480100" text="Centler et al., 2008"}}; {{cite key="B20" doi="10.1186/1471-2105-11-307" pmid="20529264" text="Gruenert et al., 2010"}}). We propose that organizations play the role of potentially emergent systems, and that the feedback control mechanisms that allow for the self-productive processes of a particular organization represent its goal-orientated behavior. Moreover, we show the different kinds of emergent properties described in the literature ({{cite key="B18" text="Fromm, 2005"}}) can be operationally described in terms of different kinds of changes that a reaction network can undergo, i.e. changes beyond the level of states, as studied in traditional dynamical systems sense, incorporating also changes on the dynamical rules as well as at the topological level, recently introduced in ({{cite key="B54" doi="10.3390/systems5020030" text="Veloz et al., 2017"}}; {{cite key="B6" doi="10.3390/e23081039" pmid="34441179" text="Busseniers et al., 2021"}}; {{cite key="B51" text="Veloz et al., 2021"}}).

In section 2 we provide a critical review of the most remarkable attempts to operationally define emergence, and of the types of emergent properties proposed in the literature. In section 3 we introduce the COT formalism and propose that organizations provide an operational framework of goals as emergent processes, and that the different types of goals presented in the literature can be mapped to the different types of change that a reaction network can undergo. Next we summarize our approach and conclude proposing future lines of application.

## Emergence

In this section we provide a critical review of remarkable attempts to provide a formal notion of emergence. We focus on the approaches that have attempted to develop an operational formalization of the concepts applied to define emergence. Therefore, definitions of emergence which rely on concepts at the natural language level, and do not provide a way to link such concepts to operational structures are left out. To the knowledge of the authors, we provide a comprehensive account of the attempts to operationalize the concept of emergence.

For comprehensive reviews of the notion of emergence covering both operational and non-operational definitions, as well as taxonomies of emergence, we recommend ({{cite key="B12" doi="10.1159/000094185" text="Deguet et al., 2006"}}) and ({{cite key="B18" text="Fromm, 2005"}}) respectively.

## Bonabeau and Desalles Definition

*Emergence can be defined to take place at the moment when some detector finds some new feature that makes the overall description of the system simpler than it was before* ({{cite key="B5" doi="10.3406/intel.1997.1559" text="Bonabeau et al., 1997"}}).

In order to formalize the definition, they consider a detector to be any device which gives a binary response to its input. Relative complexity *C*(*S*|*D*, *T*) of a system *S*, where *D* is a set of detectors and *T* a set of available tools that allow to compute description of structures detected through *D*. Emergence happens when between time *t* and *t* + Δ*t*, two events happen:1. A detector *D*
*k* becomes activated.2. *C*
*t*+Δ*t*(*S*|*T*, *D*
1, …, *D*
*k*) < *C*
*t*(*S*|*T*, *D*
1, …, *D*
*k*−1).

Bonabeau and Desalles define emergence supported by concepts of time, detection and relative complexity. It is important to note that Bonabeau and Desalles quantifies the emergence from the reduction of complexity of the system’s description.

Bonabeau and Desalles definition of emergence does not provide a clear framework because it is not clearly operationalized what a *system* is, what are the *tools that allows to compute the structures*, what are the *detectors* and how the notion of simpler is operationalized from the previous notions. Therefore, the formalization of the definition is incomplete.

## Ronald and Sipper Definition

*Languages are used to describe a system. A designer may use one language*
*L*
1
*to describe the interactions between some set of basic elements, yet another distinct language (*
*L*
2
*) may turn out to be more useful in describing their overall behaviour. This generally happens because*
*L*
2
*has terms that refer to coherent entities which have no name in the lower language*
*L*
1
*. So the emergent process makes the new language both necessary and useful* ({{cite key="B41" doi="10.1162/106454699568755" pmid="10648952" text="Ronald et al., 1999"}}).

The latter idea of emergence is framed in a test of emergence:• *Design*: The system has been constructed by the designer by describing local elementary interactions between components in a language *L*
1.• *Observation*: The observer is fully aware of the design, but describes global behaviour and properties of the running system, over a period of time, using a language *L*
2.• *Surprise*: The language of design *L*
1 and the language of observation *L*
2 are distinct, and the causal link between the elementary interactions programmed in *L*
1 and the behaviours observed in *L*
2 is non-obvious to the observer, who therefore experiences surprise.

Ronald and Sipper definition was proposed in the context of artificial life. They gave an *emergence tag* to a wide number of artificial life phenomena which accomplish the requisites of emergence test. However, their examples are not rigorously treated.

The latter definition relies on the differences between languages as the principal feature of emergence recognition, which can in principle be formalized. However, the definition lacks an operational specification of what a system is, or a formal definition of language. Indeed, since formal languages exist we could constrain ourselves to a formal representation such as for example logic in the sense of model theory ({{cite key="B15" text="Ebbinghaus et al., 1999"}}). However, in such a case we would need to properly define what a difference between languages is, so a surprise can be properly identified.

## Nils Baas Definition

A notable attempt to formalize emergence is due to Baas ({{cite key="B2" doi="10.3406/INTEL.1997.1558" text="Baas et al., 1997"}}). He argues that emergent properties refer to the observer, instead of the system which is observed. The framework proposed by Baas is the following:

Let *S* be a system composed by a family of agents, Obs be a set of observation mechanisms and Int be a set of interactions between agents.

Observation mechanisms measure properties on which the interactions might depend. Interactions among agents over time generate a new system of agents:*S*
2 = *R*(*S*, Obs, Int)

Which is the result of the interactions. This could be a stable pattern or a dynamically interacting system. We call *S*
2 an emergent structure which may be subjected to new observational mechanisms Obs′. This leads to:

Definition

*P* is an emergent property ⇔ *P* ∈ Obs′(*S*
2) and *P*∉Obs′(*S*).

The observational mechanism may be internal or external to the family of agents.

Baas purposes the above definition and also gives a number of examples (in physics and mathematics principally) in which his definition is applicable. The definition is based in the notion of observations, interactions, and properties, which are already operationalized in the examples treated by the author. However, when trying to explore emergence in domains where such notions are not properly formalized the application of this definition becomes difficult.

## Vince Darley Definition

*A phenomenon is emergent if the amount of computation,*
*s*(*n*)*, required to produce it cannot be reduced by any deeper understanding or shortcuts of any kind* ({{cite key="B11" doi="10.7551/mitpress/1428.001.0001" text="Darley, 1994"}})

In this approach, Darley proposes a formal tool to compare properties: how much computation is needed for verifying a property given a system with *n* agents. Therefore, we consider this approach to emergence fully operational because the entities required in the definition of emergence are mapped to entities that can be computed and thus can be formally defined.

He proposes two scenarios: The first as he called *deeper understanding*, is the knowledge that we have for expressing properties (called *symmetries* in his approach) of the system, and it is assumed to need an amount of computation *u*(*n*) to be produced. The second is *s*(*n*), the optimal amount of computation needed by a simulation to reproduce the property. If *u*(*n*) ≥ *s*(*n*), then the property is emergent.

For Darley, the amount of computation is the measure of complexity of the property to be measured in the system, Since his comparison is quantitative, then there are properties *more emergent* than others, in fact he defines an emergence ratio u(n)s(n)to characterize the *emergence* of the property.

This definition is interesting, but it is vague in some respects. First, the notion of *deeper understanding* is ad-hoc as it relies in the definition of symmetries of the system, which will vary in representation according to the kind of system being studied. Second, the notion of *optimal simulation* is not clearly defined. Indeed, the author refers to it as *God’s simulation*, which is useful from a conceptual perspective, but not for scientific purposes.

## Aleš Kubík Definition

Let us consider a multi agent system composed of the environment and some agents. Basic emergence then refers to a property of the system that can be produced by interactions of its agents (components) with each other and with the environment and cannot be produced by summing behaviors of individual agents in the environment ({{cite key="B29" doi="10.1162/106454603321489518" pmid="12725681" text="Kubík, 2003"}}).

Kubík definition of emergence relies on the language to a multiagent systems (MAS), and developed within the framework of grammars. Grammars in this context can be used to represent properties of agents by means of the vocabulary, words refer to agents or environmental configurations of properties, and grammar rules reflect the possible interactions occurring in the model ({{cite key="B10" text="Csuhaj-Varjú et al., 2018"}}). In this sense this framework is fully operational because the system and the measurement of properties is formally defined.

Indeed, the notion of emergence is inspired in the idea that different grammars, when writing in the same tape, can produce words and languages that cannot be obtained by any of the grammars in isolation.

Since MAS can be represented by grammars, he formalizes the behaviour of agents as grammars and define a *superimposition operation* over the agents’ languages which can be interpreted as *the sum of conditions the agents can bring about in the environment if they act individually in the environment*. If there exist a word in the language of the MAS system which is not in the superimposition of the languages of the agents, then the grammar system has the property of *basic emergence*.

One drawback of this definition is that the superimposition operation might be extremely hard to compute, as it relies on the reachability of words which is known to be a computationally hard problem ({{cite key="B44" doi="10.1145/2893582.2893585" text="Schmitz, 2016"}}). Moreover, some emergent behaviour can be identified within the superimposition operator. For example, the ability of a cell to self-produce is not beyond the actions that its components perform. It only requires the proper activation of the metabolic pathways so the self-production is reached.

## Taxonomies of Emergence and the Four Types of Roles

Interestingly, different kinds of emergence have been defined for systems with more complex features such as changing environment or evolutionary interactions. Those complexifications about the way the system is defined have been utilized to define taxonomies of forms of emergence. Fromm in ({{cite key="B18" text="Fromm, 2005"}}) has summarized the various taxonomies developed by big figures in science and philosophy such as David Chalmers ({{cite key="B8" text="Chalmers, 2002"}}), Stephen Wolfram ({{cite key="B59" doi="10.1016/0167-2789(84)90245-8" text="Wolfram, 1984"}}), and Yaneer Bar-Yam ({{cite key="B3" doi="10.1002/cplx.20029" text="Bar-Yam, 2004"}}). In addition, he proposes its own taxonomy encompassing the other taxonomies, by considering four classes which can implement different kinds of feedback mechanisms. He explains his taxonomy in a more intuitive way as follows:

The classification (of emergence) can also be seen from a different perspective, if it is specified in terms of constrained generating processes or roles: type I corresponds to fixed roles, type II to flexible roles, type III to the appearance of new roles and the disappearance of old ones, type IV to the opening of a whole new world of new roles. Another classification possibility is to use different levels of prediction: intentional emergence of type I is predictable, weak emergence of type II is predictable in principle (though not in every detail), multiple emergence of type III is chaotic or not predictable at all, strong emergence of type IV is not predictable in principle.

We summarize the two emergence taxonomies in Table 1.

Fromm’s taxonomy can be better understood in terms of how the unfolding dynamics of the system, included the changes of the rules and entities involved in it, drive to emergent properties where the roles of the entities might be slightly to completely different from the roles they can play in the fixed dynamics, i.e. when rules are not added or eliminated and applied the same way.

Namely, when roles remain fixed, the unfolding dynamics can be predicted and thus we are in a situation where the structure of the system does not suffer any modification. When roles can change within certain constrains, the dynamical prediction becomes reduced by the flexibility of the rules (e.g. stochastic dynamics), but the structures underlying the description of the model remain unchanged. When roles are unconstrained in their change, but the changes are moderate, we have a very limited capacity to predict the dynamics of a given initial state because the structure is constantly changing, indeed, the dynamics in the traditional sense of dynamical systems is unpredictable, as the state might change chaotically. However, at an abstract level we might still identify regions of the phase space which are active, e.g. identifying which agents will be active without knowing in which way. When roles change in unconstrained and radical way, we loose the capacity to predict the dynamics of the model not only at the state but also at the structural level because the information with which the model begins becomes completely different as the dynamics unfolds.

We will show in the coming section that this classification can be directly formalized in terms of reaction network processes.

## Reaction Networks, COT and Emergence

A reaction network is defined by a pair (M,R), where M={a,b,…} is a set of molecular species, and R⊆Pm(M)×Pm(M) is a set of reactions, where Pm(M) denotes the set of multisets of M. For example, in the reaction network of Figure 1, reaction *r*
5 = *s*
4 → *s*
4 represents a self-reproduction process of species *s*
4, reaction *r*
6 = *s*
1 + *s*
4 → *s*
4 represents the destruction of species *s*
1 out of the interaction of species *s*
1 and *s*
4, and *r*
3 = *s*
1 + *s*
3 → 2*s*
1 + *s*
3 represents the reproduction of species *s*
1 catalized by *s*

Recently, reaction networks have been proposed as a framework to represent systems of diverse, and even interdisciplinary, nature ({{cite key="B53" doi="10.3390/systems5010011" text="Veloz et al., 2017"}}). Species play the role of the fundamental interacting entities. These can be not only of physical, but of cognitive, memetic, or cultural nature. Reactions play the role of transformative processes, which change certain collections of species into other collections of species. Interestingly, the transformation pathways that can be built upon the set of reactions allow to define *organizations*, which correspond to sub-networks under which pathways that leave invariant the structure can occur. When these pathways can be reached and fixated from a certain initial condition, we (externally) observe that the reaction network *self-organizes*. Indeed, Dittrich in ({{cite key="B14" doi="10.1007/s11538-006-9130-8" pmid="17415616" text="Dittrich et al., 2007"}}) developed Chemical Organization Theory (COT) upon a theorem showing that for every fixed point of a reaction network, its active part, i.e. the species with concentration higher than a minimum (concentration threshold) value, form a sub-network that is an organization.

Therefore, the reaction network (M,R) is not intended to represent a priori a system in this approach, but a universe of possible interactions. Systems correspond to sub-networks that are persistent enough to be observed as an individual unit over time, i.e. organizations ({{cite key="B53" doi="10.3390/systems5010011" text="Veloz et al., 2017"}}).

Interestingly, organizations form a hierarchy of sub-networks in the reaction network that represent all possible structures that can be persistent in time, and thus can be considered as the *emergent systems* that can possibly be observed in a time-scale which is much larger than the time-scale of the interactions ({{cite key="B53" doi="10.3390/systems5010011" text="Veloz et al., 2017"}}) (*see*
Figure 1 right).

There are various mathematical properties that on the one hand facilitate their computation and on the other hand provide conceptual tools to understand the inner workings of self-organization. We will not dig in the details of the theory, but refer the interested reader to ({{cite key="B54" doi="10.3390/systems5020030" text="Veloz et al., 2017"}}; {{cite key="B49" text="Veloz et al., 2018"}}) and references therein.

COT complements a solid and actively growing theoretical framework to study the dynamics of a reaction networks at both quantitative and qualitative level. Reaction networks can be studied using difference, stochastic or differential equations and a vast amount of literature is devoted to complement these approaches with structural analysis of the network ({{cite key="B16" doi="10.1042/bj2860313" pmid="1530563" text="Fell, 1992"}}; {{cite key="B57" text="Wilkinson, 2006"}}).

## Closed Reaction Networks

Since COT concerns with the sub-networks of a reaction network, it is relevant to establish some notation to provide clear definitions. For each r∈R, let supp(*r*) to be the set of reactants of *r*, and let prod(*r*) the set of products of *r*.

Consider a set of species X⊆M. Since not all reactions are such that supp(*r*) ⊆ *X*, we define RX as the set of reactions r∈R such that supp(*r*) ⊆ *X*, and is named the set of reactions associated to *X*. Therefore, (X,RX) is a sub-network of (M,R) associated to *X*.

For notational simplicity we extend the support and product definitions as followssuppRX=∪r∈RXsuppr,prodRX=∪r∈RXprodr.

A crucial feature in COT is the notion of closed set. We say a set *X* is closed if and only if prod(RX)⊆X. The defining feature of closed sets is that there is no qualitative novelty in their dynamics. Therefore, it is not complicated to deduce that the long term dynamics of a (finite) reaction network tends to a closed set.

Closed sets form a hierarchy within the reaction network that can be embedded in a lattice. From here, several computational and structural properties have been developed in recent years. We will not dig further on the structural properties of closed sets but refer to ({{cite key="B49" text="Veloz et al., 2018"}}) for further analysis.

## Processes, Autopoiesis and Organizations

In order to comprehend the dynamics of a reaction network, we must equip the reaction network with a way to calculate the occurrence of the reactions. A *process* represents the occurrence of reactions over an interval of time. Thus, a process specifies a *collective transformation of species* in the reaction network over a timeframe ({{cite key="B53" doi="10.3390/systems5010011" text="Veloz et al., 2017"}}).

The stoichiometric matrix **S** encodes how many species are consumed and produced by all the reactions in the rection network (M,R). Given a set X⊆M we denote the reduced stoichiometric matrix of the subnetwork (X,RX) by **S**
*X*.

Since the stoichiometric description counts the total amount of produced and consumed species by the reactions, a process **v** is represented by a vector in which its *i*-th coordinate **v**[*i*] specifies number of times (or the rate at which) ri∈R occurs.

In addition, the state of a reaction network is represented by a vector **x**
*t* of non-negative coordinates, where **x**
*t*[*j*] counts the number (or concentration) of species of type *s*
*j* in the reaction network, *j* = 1, …, *m*, at time *t*. In discrete dynamics, we have that the state **x**
*t*+Δ*t*(**v**) of the reaction network associated to a *current* state **x**
*t* and a process **v** occurring between the time-step *t* and *t* + Δ*t* is given by the following equation:xt+Δtv=xt+Sv.
(1)

Equation 1 provides a formal description for the change of the number of species driven by a process **v**.

COT is concerned with processes that are self-producing in closed sub-networks. Such processes entail all possible forms of autopoietic organization of a reaction network and thus they represent the *cognitive domain* of the sub-network when viewed as a system ({{cite key="B48" text="Varela, 1979"}}; {{cite key="B33" text="Maturana et al., 2012"}}). Self-production is achieved by a process where all consumed species are produced by the reactions in it. Formally, let **v** be a non-null process. We say *X* is weak-self-maintaining with respect to **v** if and only if **x**
*t*+Δ*t*[*j*] ≥**x**
*t*[*j*], *j* = 1, …, *m*. If, additionally, **v** satisfies **v**[*i*] > 0 if and only if ri∈RX, we say *X* self-maintaining.

For a weak-self-maintaining set *X*, there exists a process that induces non-negative production of all the species consumed by the process. However, such process might not execute all the reactions in RX. The latter is not useful for a realistic self-maintainance criteria because we expect that for every reaction that can happen then it should happen at some point. Hence, for self-maintaining sets, the process that leads to non-negative production is demanded to trigger every reaction in RX at some positive rate. Therefore, self-maintaining sets entail the parts of the reaction network where realistic self-sustainable processes, at a quantitative level of description can occur.

In continuous dynamics, the state vector is a function of time **x**(*t*) = (*x*
1(*t*), …, *x*
*m*(*t*)), where *x*
*j*(*t*) encodes the number of species *s*
*j* at time *t*. In this case, Eq. 1 becomesxt˙=Svxt,
(2)With initial conditions specified by **x**(*t*
0), and **v** is a function of the state of the vector (and possibly other parameters).

Chemical Organization Theory ({{cite key="B14" doi="10.1007/s11538-006-9130-8" pmid="17415616" text="Dittrich et al., 2007"}}) introduced the crucial notion of organization to link the stoichiometric analysis with the continuous dynamics.

Definition 1*X*
*is an organization if and only if*
*X*
*is closed and self-maintaining.*Organizations entail a structural and stoichiometric form of persistence. From here, it is possible to link the notion of organization with the dynamics of a reaction network. Before doing so, a few definitions must be introduced:

Definition 2*Let*
PM
*be the power set of*
M
*,*
*ϵ*
*be a concentration threshold, and*
ϕt:R≥0m→PM,xt↦ϕxt≡si∈M:xit>ϵ.
(3)*For a state*
x(t)∈R≥0m
*, the set*
ϕx(t)
*is the*
**abstraction**
*of*
**x**(*t*)*. For a given set of species*
X⊆M
*, a state*
x(t)∈R≥ϵm
*is an*
**instance**
*of*
*X*
*if and only if its abstraction equals*
*X*
*.*The notions of abstraction encodes the set of species which are active enough (concentration above a threshold) to be considered active in the dynamics. An instance is the reverse notion, indicating whether or not a particular state has for abstract a certain set of a species. Both notions allow for connecting the representations of the reaction network with the dynamical system (2).Organizations represent the abstractions of stable instances:

Theorem 1*If*
**x**
*is a fixed-point of the ODE* (2)*, i.e.,*
**Sv**(**x**) = **0**
*, then the abstraction*
*ϕ*(**x**) *is an organization* ({{cite key="B14" doi="10.1007/s11538-006-9130-8" pmid="17415616" text="Dittrich et al., 2007"}})*.*Fixed points are the most simple stable behavior of a dynamical system ({{cite key="B45" text="Strogatz, 2018"}}). Theorem 1 provides a necessary condition for a set of species to form a sub-network with a stable behavior. In ({{cite key="B36" doi="10.1142/s0219525911002895" text="Peter et al., 2011"}}), the latter result is extended to most stable behaviors, including periodic orbits and limit cycles. In addition, various other studies explore the relations between organizations and stable dynamical behaviour in different kinds of systems ({{cite key="B37" doi="10.1007/978-3-642-18123-8_25" text="Peter et al., 2010"}}; {{cite key="B27" doi="10.1371/journal.pone.0045772" pmid="23071525" text="Kreyssig et al., 2012"}}; {{cite key="B28" doi="10.1093/bioinformatics/btu453" pmid="25161236" text="Kreyssig et al., 2014"}}; {{cite key="B52" doi="10.1007/s00285-012-0626-6" pmid="23179132" text="Veloz et al., 2014"}}; {{cite key="B56" doi="10.1007/s10699-019-09639-y" text="Veloz, 2020"}}; {{cite key="B42" doi="10.1016/j.biosystems.2020.104314" pmid="33271251" text="Rubin et al., 2021"}}; {{cite key="B50" doi="10.1007/s00500-020-05530-2" text="Veloz et al., 2021"}}).

## Organizations as Emergent Goals

In the COT approach, we start from a set of relevant entities, which can be of any nature (physical, cognitive, economic, etc.), and from a set of rules that specify how combinations of these entities transform into new combinations. In this sense, the COT approach resembles various other system approaches based on inputs and outputs ({{cite key="B17" text="Fishwick, 2007"}}), and it is indeed mathematically equivalent to a Petri Net model ({{cite key="B39" pmid="7584354" text="Reddy et al., 1993"}}). However, in our approach the species and entities forming the reaction network do not represent a system and/or its environment, but a universe of transformative interactions. Therefore, no entity or structure within the reaction network is in advance assumed to be a system.

Since it is widely acknowledged that a system must hold some form of identity that allows to conceive it as an structurally independent entity within the universe of interactions ({{cite key="B48" text="Varela, 1979"}}), and that such independent identity must be stable enough so it can be subjected to observational procedures to be recognized as such ({{cite key="B19" doi="10.1080/03081077908960886" text="Goguen et al., 1979"}}), we propose that an adequate notion of system is a subnetwork (X,RX) such that *X* is an organization ({{cite key="B53" doi="10.3390/systems5010011" text="Veloz et al., 2017"}}). Therefore, systems in our approach are conceived as organizations that *emerge from the universe of interactions specified by the reaction network*, similarly to what Maturana and Varela proposed in their theory of autopoiesis ({{cite key="B48" text="Varela, 1979"}}; {{cite key="B33" text="Maturana et al., 2012"}}; {{cite key="B38" doi="10.1007/s11084-012-9297-y" pmid="23054553" text="Razeto-Barry, 2012"}}).

In consequence, our notion of system incorporates a basic form of emergent goal which is *to be a system*. The latter view is in accordance with the statement *the purpose of a system is what it does* or POSIWID, made famous by Stafford Beer in the early days of cybernetics ({{cite key="B4" doi="10.1108/03684920210417283" text="Beer, 2002"}}). Since every goal must be reached and persist in order to be observed, and must be the result of the local actions that can possibly occur, we propose that beyond the fundamental notion of goal described above, different kinds of goals can be operationalized by giving further specifications of the feedback mechanisms that underlie the organization’s operation ({{cite key="B6" doi="10.3390/e23081039" pmid="34441179" text="Busseniers et al., 2021"}}).

For example, note that when a self-maintaining process is applied to the reaction network none of the species decreases its amount (by definition). Hence, some species maintain their amount, i.e. they have production equal to zero, and other species increase their amount, i.e. they are overproduced as a positive feedback mechanism within the self-maintaining process. In particular, regular metabolic networks are expected to optimize the overproduction of biomass, and economic systems are expected to optimize the overproduction of money or value. Hence, the overproduction of one or many species, or some overproduction trade-off, can be easily specified, in operational terms, as a goal in the COT framework.

Another class of goal that can be easily operationalized is reaching or maintaining the occurrence of certain reactions or processes within certain levels. The latter implies that interactions tend to maintain some relative frequency, indicating that certain events remain happening within a certain range. The latter requires a the existence of negative feedback mechanism within the processes happening in the reaction network.

Another class of goals can be operationalized in terms of properties of a given module of the network. Namely, we might not want specify constrains for species or reactions, but for sub-networks of the organization. Recall that organizations form a hierarchy, thus an organization might contain several organizations, and such organizations contain other structures that are relevant for the self-maintaining behaviour ({{cite key="B49" text="Veloz et al., 2018"}}). In particular, COT is equipped with various notions for decomposing a reaction network into parts which are dynamically independent, meaning that the productive processes can be disentangled into groups which do not affect each other, and thus contain independent feedback mechanisms. This idea is particularly interesting because it allows to infer some aspects related to the evolution of the reaction network when it is perturbed ({{cite key="B54" doi="10.3390/systems5020030" text="Veloz et al., 2017"}}).

In addition to operationalizing the relation between feedback mechanisms and emergence, we can show how our operationalization is compatible with the definitions of emergence reviewed in section 2. Indeed, note that a system correspond to an organization. Thus, and differently to most emergence definitions, we do not need to specify further this concept.

Regarding Bonabeau and Dessalles definition (section 2.1), we can model a detector as any operator (functional) over the species state (and/or the process being applied to the system as explained above), and emergence is activated when such operator reaches a given value. For example, for the case of self-maintainance, the operator corresponds to the very self-maintainance condition, i.e, when **v** is such that **x**
**v**[*j*] ≤ **x**[*j*] for all *j*, and **v**[*i*] > 0 for all *i*.

For Ronald and Sipper definition (section 2.2), we note that the reactions in a reaction network, which is the language *L*
1 of the local interactions, corresponds to multiset operations, which are equivalent to *n*-dimensional vectors, i.e. linear algebraic operators of rank 1. Properties in COT rely instead on the sub-networks (X,RX), which correspond to rank |RX|=k linear operators. Such language gap is similar to the change of expressivity that one encounters between propositional and first or higher order logics ({{cite key="B23" doi="10.1137/0216051" text="Immerman, 1987"}}). Indeed, all transitions of a reaction network can be written as propositional logic formulas, while the verification of self-maintainance of a particular process relies on the *for all* logical operator, as it demands a condition to be fulfilled for all the coordinates of the state vector, regardless of the size of the reaction network. Hence, the verification of self-maintainance entails a propositional to first order logic gap. Moreover, the identification of a self-maintaining reaction network requires to verify the *existence* of a flux vector holding the latter first order logical condition, so the property of *being an organization* corresponds to an even larger expressivity gap, between propositional and second order logics ({{cite key="B7" doi="10.1093/bioinformatics/btn228" pmid="18480100" text="Centler et al., 2008"}}).

Regarding Baas’ definition (section 2.3), it is interesting to note that *S*
2 consists of the emergent organizations. Indeed, organizations appear as the result of the low level dynamics, i.e. the reactions, forming a landscape of stable reaction networks, where interactions are not any longer possible between species only, but between organizations. The emergence of a new layer of representation emerging from the level of reactions to the level of organizations is part of our ongoing research, but the core of this idea has been discussed previously in ({{cite key="B37" doi="10.1007/978-3-642-18123-8_25" text="Peter et al., 2010"}}; {{cite key="B49" text="Veloz et al., 2018"}}).

Regarding Darley’s definition (section 2.4), it is possible to explain his definition by noting that in order to obtain the long-term dynamics of a reaction network it is necessary to run a simulation for enough time so we can confidently say that the network has passed the transient and settled in some particular attractor. However, COT allows to identify in an abstract way the possible long-term behaviours by means of linear programming computations which identify the self-maintaining sets ({{cite key="B7" doi="10.1093/bioinformatics/btn228" pmid="18480100" text="Centler et al., 2008"}}). Hence, we could think of the algorithm that identifies organizations as the *deeper understanding* of the dynamics, and the dynamical simulation as the actual production of the emergent property.

Regarding Kubík’s definition (section 2.5), we are in partial disagreement with the idea that emergence can not be reached by the addition of behaviours of the parts, as the notion of organization relies on a linear algebraic operation, which is in ultimate terms the addition of vectors ({{cite key="B25" doi="10.1016/s0022-0000(69)80011-5" text="Karp et al., 1969"}}). However, there is an aspect of reaction networks that is compatible with the idea of non-additive behaviour. Namely, two organizations X1,X2⊂M have *synergy* when there exist a reaction in RX1∪X2 which is not in RX1∪RX2 ({{cite key="B49" text="Veloz et al., 2018"}}). Therefore COT allows to observe Kubik’s kind of emergent behaviour, but such behaviour is non-additive from a local perspective of *X*
1 and *X*
2, while it remains additive within the perspective of the full reaction network (M,R).

## Towards the Modeling of Types of Emergence

Note that our notion of emergent goal, and the discussion of how it compares to the other definitions of emergence, assumes implicitly that we are in a non-changing environment, in the sense that the rules for the happening of the reactions remain static, and there is no addition or disappearance of species or reactions over time. Hence, our analysis is valid so far for type I emergence only (*see*
Table 1). In order to provide an account of emergent goals for the other types of emergence we must allow for the possibility to dynamically modify the structure and behavioural rules of the reaction network. Thus, we are going to explain in more detail how we can frame such changes in COT and how that relate to other types of goal emergence.

In COT we identify three fundamentally different notions of context, which are used to identify three different types of change ({{cite key="B54" doi="10.3390/systems5020030" text="Veloz et al., 2017"}}). The first context corresponds the sub-network *X*, which determines what entities and interactions we consider, and thus the potentiality for a sub-network to be an organization. The second context operates within the first type of context, and specifies what processes **v** that are allowed to occur, and how they occur. The second context determines whether a sub-network is self-maintaining, i.e. if a self-maintaining process identified at the structural level is allowed by the rules for the happening of reactions ({{cite key="B37" doi="10.1007/978-3-642-18123-8_25" text="Peter et al., 2010"}}), and thus an organization. The third context specifies the actual state of the reaction network in terms of how many species of each kind are at a particular time. Usually, the second type of context is a function of the third type of context, and of some other parameters of the reaction network such as kinetic rates. The latter specification rules the time-evolution of the reaction network from an initial state.

In the case of deterministic dynamics it is enough to know the initial state to derive all future states of the system when the second and third context are fixed. In stochastic dynamics it is also required to know what are the sources and extents of stochastic variation to provide a complete account of the evolution of the state over time. Note that in the third type of context is where the usual notion of perturbation of dynamical system analysis lies on ({{cite key="B45" text="Strogatz, 2018"}}).

Thus, when the three contexts are determined, we are able to simulate the system and know if the system is able reach the emergent goal of becoming persistent in time. Furthermore, we can check if the dynamics hold further behavioral properties beyond persistence such as resistance to state perturbations (stability analysis), or optimization of a certain functional related to the state and process values ({{cite key="B16" doi="10.1042/bj2860313" pmid="1530563" text="Fell, 1992"}}; {{cite key="B17" text="Fishwick, 2007"}}). Therefore, most properties pertinent to the analysis of dynamical systems apply to type I emergence according to ({{cite key="B18" text="Fromm, 2005"}}).

Interestingly, the remaining three types of emergence developed by ({{cite key="B18" text="Fromm, 2005"}}) can be directly related to changes of the first and second context described above. Namely, emergence of type II is described as flexible roles, which in our setting corresponds to changing the second type of context, i.e. changes in the way processes occur and thus in the way species play different roles within the self-productive dynamics, in the absence of changes at the first type of context (structural changes). For example, for two self-maintaining process vectors, a given species can be and be not overproduced respectively. The latter has deep impact in the self-maintaining dynamics and in relation to the production of other species ({{cite key="B51" text="Veloz et al., 2021"}}). Emergence of type III corresponds to the appearance and disappearance of roles. For a role to appear or disappear we require a change in the structure of reactions, with the possible appearance of new species, or the disappearance of current ones. This is exactly what it is specified by the first type of context specified above. In particular, the decomposition theorem in COT can be applied to understand what parts of the reaction network will be affected by such structural perturbation and whether or not it will remain as an organization after the structural perturbation ({{cite key="B54" doi="10.3390/systems5020030" text="Veloz et al., 2017"}}). A better picture of the latter is to think of sustained changes of first and second type over time, emulating ontogeny or systems with evolvabilty ({{cite key="B47" doi="10.1145/1462153.1462156" text="Valiant, 2009"}}), so the reaction network will constantly suffer structural and behavioural changes, while remaining as an organization, and thus without loosing its identity ({{cite key="B33" text="Maturana et al., 2012"}}). Finally, emergence of type IV is the opening of a whole new world of roles, which in our case corresponds to a strong combination of types of change of first and second kind so that the reaction network after change becomes a completely different structure. This correspond to phenomena such as major transitions in evolution [?]nd is understood in

## Conclusion

With the aim of providing an operational account of the notion of emergent goal, we reviewed the most remarkable attempts to operationally define emergence, and found that, even though the notion of emergent property is well captured (either by means of representational reduction of complexity, surprise, change of language, new observational mechanisms, etc.), they assume in advance the existence of a system that is going to be observed or represented prior and post the happening of the emergent property, and thus lack an operational description of how systems become as such. The latter makes difficult to operationalize the very configuration of a system as a form of goal emergence. For this reason we started with an operationalization of the notion of becoming a system as an emergent goal. Particularly, COT allows to determine systems as emergent autopoietic processes operating on a reaction network, so-called organizations, and following the POSIWID approach ({{cite key="B4" doi="10.1108/03684920210417283" text="Beer, 2002"}}) we consider the notion of organization to be the basis of emergent goals. This idea simplifies in various ways the problems encountered in understanding both the notion of emergence and of goal. Particularly, the problem of observation is reduced to the ability of the system to persist, and the problem of specifying the goal is reduced to our ability to define a certain feature (that can be operationalized as a functional over the reaction networks dynamics) in the actual system. We next explained how the types of change that a reaction network can undergo allow to operationalize the different forms of emergence described in the literature. The operational basis of COT that allows to link types of change of a reaction network with its structural stability and thus with potential emergent goals, opens various venues for future work. For example, it is necessary to advance further on the relation between modular structural properties of the reaction network and its behaviour ({{cite key="B54" doi="10.3390/systems5020030" text="Veloz et al., 2017"}}; {{cite key="B51" text="Veloz et al., 2021"}}), as well as establishing concrete models of the specific feedback mechanisms that are specified in the more complex forms of emergence ({{cite key="B18" text="Fromm, 2005"}}). As a simple example of the latter, the typical negative feedback mechanism found in Lotka-Volterra systems can be modeled by three reactions as follows:r1:→s1,r2:s1+s2→2s2,r3:s2→.

Indeed, *s*
2 will tend to grow fast until it is close to deplete *s*
1 and then it will stabilize in an oscillatory way towards a stable regime coupled with the way *s*
1 enters in the system.

Therefore, the creation and fixation of feedback mechanisms in environments where multiple entities not only interact in different ways, but also entities and interactions can disappear, be modified, or appear, can be operationally identified by computing the organizations of a changing reaction network where reactions and species appear and disappear ({{cite key="B6" doi="10.3390/e23081039" pmid="34441179" text="Busseniers et al., 2021"}}).

We believe that reaction network modeling approach to systems might be useful to formalize several not-well understood notions in systems theory and of complex systems in general. The latter will contribute to develop methods for interdisiciplinary and transdisciplinary identification, framing, and solutions of this century problems.

## Bibliography

- {{cite key="B1" doi="10.1177/0725513698052000003" text="Atlan et al., 1998"}} Atlan (1998). Intentional Self-Organization. Emergence and Reduction: Towards a Physical Theory of Intentionality Thesis Eleven
- {{cite key="B2" doi="10.3406/INTEL.1997.1558" text="Baas et al., 1997"}} Baas, Emmeche (1997). On Emergence and Explanation Intellectica
- {{cite key="B3" doi="10.1002/cplx.20029" text="Bar-Yam et al., 2004"}} Bar-Yam (2004). A Mathematical Theory of Strong Emergence Using Multiscale Variety Complexity
- {{cite key="B4" doi="10.1108/03684920210417283" text="Beer et al., 2002"}} Beer (2002). What Is Cybernetics Kybernetes
- {{cite key="B5" doi="10.3406/intel.1997.1559" text="Bonabeau et al., 1997"}} Bonabeau, Desalles (1997). Detection and Emergence Intellectica
- {{cite key="B6" doi="10.3390/e23081039" pmid="34441179" text="Busseniers et al., 2021"}} Busseniers, Veloz, Heylighen (2021). Goal Directedness, Chemical Organizations, and Cybernetic Mechanisms Entropy
- {{cite key="B7" doi="10.1093/bioinformatics/btn228" pmid="18480100" text="Centler et al., 2008"}} Centler, Kaleta, di Fenizio et al. (2008). Computing Chemical Organizations in Biological Networks Bioinformatics
- {{cite key="B8" text="Chalmers et al., 2002"}} Chalmers (2002). Varieties of Emergence
- {{cite key="B10" text="Csuhaj-Varjú et al., 2018"}} Csuhaj-Varjú, Dassow, Kelemen et al. (2018).  Grammar Systems: A Grammatical Approach to Distribution and Cooperation
- {{cite key="B11" doi="10.7551/mitpress/1428.001.0001" text="Darley et al., 1994"}} Darley (1994). Emergent Phenomena and Complexity Artif. Life.
- {{cite key="B12" doi="10.1159/000094185" text="Deguet et al., 2006"}} Deguet, Demazeau, Magnin (2006). Elements about the Emergence Issue A Surv. Emergence Definitions ComPlexUs
- {{cite key="B14" doi="10.1007/s11538-006-9130-8" pmid="17415616" text="Dittrich et al., 2007"}} Dittrich, Di Fenizio (2007). Chemical Organisation Theory Bull. Math. Biol.
- {{cite key="B15" text="Ebbinghaus et al., 1999"}} Ebbinghaus, Flum (1999).  Finite Model Theory
- {{cite key="B16" doi="10.1042/bj2860313" pmid="1530563" text="Fell et al., 1992"}} Fell (1992). Metabolic Control Analysis: A Survey of its Theoretical and Experimental Development Biochem. J.
- {{cite key="B17" text="Fishwick et al., 2007"}} Fishwick (2007).  Handbook of Dynamic System Modeling
- {{cite key="B18" text="Fromm et al., 2005"}} Fromm (2005). Types and Forms of Emergence
- {{cite key="B19" doi="10.1080/03081077908960886" text="Goguen et al., 1979"}} Goguen, Varela (1979). Systems and Distinctions; Duality and Complementarity Int. J. Gen. Syst.
- {{cite key="B20" doi="10.1186/1471-2105-11-307" pmid="20529264" text="Gruenert et al., 2010"}} Gruenert, Ibrahim, Lenser et al. (2010). Rule-based Spatial Modeling with Diffusing, Geometrically Constrained Molecules BMC bioinformatics
- {{cite key="B21" doi="10.1142/s0219525907001082" text="Hauptman et al., 2007"}} Hauptman (2007). Moshe Sipper Emergence of Complex Strategies in the Evolution of Chess Endgame Players ACS
- {{cite key="B22" text="Holland et al., 1998"}} Holland (1998).  Emergence from Chaos to Order
- {{cite key="B23" doi="10.1137/0216051" text="Immerman et al., 1987"}} Immerman (1987). Languages that Capture Complexity Classes SIAM J. Comput.
- {{cite key="B24" text="Johnson et al., 2001"}} Johnson (2001).  Emergence: The Connected Lives of Ants, Brains, Cities
- {{cite key="B25" doi="10.1016/s0022-0000(69)80011-5" text="Karp et al., 1969"}} Karp, Miller (1969). Parallel Program Schemata J. Comp. Syst. Sci.
- {{cite key="B26" doi="10.1086/338780" text="Keith et al., 2001"}} Keith Sawyer (2001). Emergence in Sociology: Contemporary Philosophy of Mind and Some Implications for Sociological Theory AJS
- {{cite key="B27" doi="10.1371/journal.pone.0045772" pmid="23071525" text="Kreyssig et al., 2012"}} Kreyssig, Escuela, Reynaert et al. (2012). Cycles and the Qualitative Evolution of Chemical Systems PloS one
- {{cite key="B28" doi="10.1093/bioinformatics/btu453" pmid="25161236" text="Kreyssig et al., 2014"}} Kreyssig, Wozar, Peter et al. (2014). Effects of Small Particle Numbers on Long-Term Behaviour in Discrete Biochemical Systems Bioinformatics
- {{cite key="B29" doi="10.1162/106454603321489518" pmid="12725681" text="Kubík et al., 2003"}} Kubík (2003). Toward a Formalization of Emergence Artif. Life
- {{cite key="B30" doi="10.1037/0003-066X.57.9.705" text="Locke et al., 1990"}} Locke, Latham (1990).  A Theory of Goal Setting & Task Performance
- {{cite key="B31" doi="10.1037/0003-066x.57.9.705" pmid="12237980" text="Locke et al., 2002"}} Locke, Latham (2002). Building a Practically Useful Theory of Goal Setting and Task Motivation: A 35-year Odyssey Am. Psychol.
- {{cite key="B32" doi="10.1016/j.neunet.2006.05.032" pmid="16949253" text="Louzoun et al., 2007"}} Louzoun, Atlan (2007). The Emergence of Goals in a Self-Organizing Network: A Non-mentalist Model of Intentional Actions Neural Networks
- {{cite key="B33" text="Maturana et al., 2012"}} Maturana, Varela (2012).  Autopoiesis and Cognition: The Realization of the Living
- {{cite key="B34" text="Mill et al., 1843"}} Mill (1843).  Systems of Logic
- {{cite key="B35" text="de et al., 2006"}} de Haan (2006). How Emergence Arises Ecol. Complex.
- {{cite key="B36" doi="10.1142/s0219525911002895" text="Peter et al., 2011"}} Peter, Dittrich (2011). On the Relation Between Organizations and Limit Sets in Chemical Reaction Systems Adv. Complex Syst.
- {{cite key="B37" doi="10.1007/978-3-642-18123-8_25" text="Peter et al., 2010"}} Peter, Veloz, Dittrich (2010). Feasibility of Organizations–A Refinement of Chemical Organization Theory with Application to P Systems
- {{cite key="B38" doi="10.1007/s11084-012-9297-y" pmid="23054553" text="Razeto-Barry et al., 2012"}} Razeto-Barry (2012). Autopoiesis 40 Years Later. A Review and a Reformulation Origins Life Evol. Biospheres
- {{cite key="B39" pmid="7584354" text="Reddy et al., 1993"}} Reddy, Mavrovouniotis, Liebman (1993). Petri Net Representations in Metabolic Pathways Proc. Int. Conf. Intell. Syst. Mol. Biol.
- {{cite key="B41" doi="10.1162/106454699568755" pmid="10648952" text="Ronald et al., 1999"}} Ronald, Sipper, Capcarrère (1999). Design, Observation, Surprise! A Test of Emergence Artif. Life
- {{cite key="B42" doi="10.1016/j.biosystems.2020.104314" pmid="33271251" text="Rubin et al., 2021"}} Rubin, Veloz, Maldonado (2021). Beyond Planetary-Scale Feedback Self-Regulation: Gaia as an Autopoietic System Biosystems
- {{cite key="B44" doi="10.1145/2893582.2893585" text="Schmitz et al., 2016"}} Schmitz (2016). The Complexity of Reachability in Vector Addition Systems ACM SigLog News
- {{cite key="B45" text="Strogatz et al., 2018"}} Strogatz (2018).  Nonlinear Dynamics and Chaos with Student Solutions Manual: With Applications to Physics, Biology, Chemistry, and Engineering
- {{cite key="B47" doi="10.1145/1462153.1462156" text="Valiant et al., 2009"}} Valiant (2009). Evolvability J. ACM (Jacm)
- {{cite key="B48" text="Varela et al., 1979"}} Varela (1979).  Principles of Biological Autonomy
- {{cite key="B49" text="Veloz et al., 2018"}} Veloz, Bassi, Maldonado et al. (2018). On the Existence of Synergies and the Separability of Closed Reaction Networks
- {{cite key="B50" doi="10.1007/s00500-020-05530-2" text="Veloz et al., 2021"}} Veloz, Flores (2021). Toward Endosymbiosis Modeling Using Reaction Networks Soft Comput.
- {{cite key="B51" text="Veloz et al., 2021"}} Veloz, Maldonado, Bussseniers et al. (2021). An Analytic Framework for Systems Resilience Based on Reaction Networks
- {{cite key="B52" doi="10.1007/s00285-012-0626-6" pmid="23179132" text="Veloz et al., 2014"}} Veloz, Razeto-Barry, Dittrich et al. (2014). Reaction Networks and Evolutionary Game Theory J. Math. Biol.
- {{cite key="B53" doi="10.3390/systems5010011" text="Veloz et al., 2017"}} Veloz, Razeto-Barry (2017). Reaction Networks as a Language for Systemic Modeling: Fundamentals and Examples Systems
- {{cite key="B54" doi="10.3390/systems5020030" text="Veloz et al., 2017"}} Veloz, Razeto-Barry (2017). Reaction Networks as a Language for Systemic Modeling: On the Study of Structural Changes Systems
- {{cite key="B55" text="Veloz et al., 2011"}} Veloz, Reynaert, Rojas-Camaggi et al. (2011). A Decomposition Theorem in Chemical Organizations ECAL
- {{cite key="B56" doi="10.1007/s10699-019-09639-y" text="Veloz et al., 2020"}} Veloz (2020). The Complexity–Stability Debate, Chemical Organization Theory, and the Identification of Non-classical Structures in Ecology Foundations Sci.
- {{cite key="B57" text="Wilkinson et al., 2006"}} Wilkinson (2006).  Stochastic Modelling for Systems Biology
- {{cite key="B58" text="B58"}}  ().
- {{cite key="B59" doi="10.1016/0167-2789(84)90245-8" text="Wolfram et al., 1984"}} Wolfram (1984). Universality and Complexity in Cellular Automata Physica D: Nonlinear Phenomena
- {{cite key="B60" doi="10.1093/bib/2.3.258" pmid="11589586" text="Wolkenhauer et al., 2001"}} Wolkenhauer (2001). Systems Biology: The Reincarnation of Systems Theory Applied in Biology Brief. Bioinformatics
