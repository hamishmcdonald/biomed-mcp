---
title: "work"
year: ""
doi: ""
source_format: "latex"
source_path: "levin_archive\papers\0000UnknownWorkLatex"
quality: "ok"
quality_reasons: ""
---

# work


## Abstract

The work content of non-equilibrium systems in relation to a heat bath is often analyzed in terms of expectation values of an underlying random work variable. However, we show that when optimizing the expectation value of the extracted work, the resulting extraction process is subject to intrinsic fluctuations, uniquely determined by the Hamiltonian and the initial distribution of the system. These fluctuations can be of the same order as the expected work content per se, in which case the extracted energy is unpredictable, thus intuitively more heat-like than work-like. This raises the question of the `truly' work-like energy that can extracted. Here we consider an alternative that corresponds to an essentially fluctuation-free extraction. We show that this quantity can be expressed in terms of a non-equilibrium generalization of the free energy, or equivalently in terms of a one-shot relative entropy measure introduced in information theory.

The amount of useful energy that can be harvested from non-equilibrium systems not only characterizes practical energy extraction and storage, but is also a fundamental thermodynamic quantity. Intuitively, we wish to extract ordered and predictable energy, i.e., `work', as opposed to disordered random energy in the form of `heat'. The catch is that, in statistical systems, the work cost or yield of a given transformation is typically a random variable {{cite key="ReviewFluctThm" text="ReviewFluctThm"}}. This raises the question of a quantitative notion of work content that truly reflects the idea of work as ordered energy. Here we show that standard expressions for the work content {{cite key="Procaccia" text="Procaccia"}} {{cite key="Lindblad1983" text="Lindblad1983"}} {{cite key="Takara" text="Takara"}} {{cite key="Esposito" text="Esposito"}} can correspond to a very noisy and thus heat-like energy, but we also introduce an alternative that quantifies the amount of ordered energy that can be extracted. The latter can be expressed in terms of a non-equilibrium generalization of the free energy, or equivalently in terms of a one-shot relative entropy introduced in information theory. 
The work extraction problem is linked to information theory via concepts like Szilard engines, Landauer's principle, and Maxwell's demon {{cite key="LeffRexI" text="LeffRexI"}} {{cite key="LeffRexII" text="LeffRexII"}}, with recent contributions in connection to one-shot information theory {{cite key="Dahlsten" text="Dahlsten"}} {{cite key="delRio" text="delRio"}} {{cite key="Faist" text="Faist"}}. 
A direct consequence of the present investigation is that the latter is brought into a more physical setting, allowing, e.g., systems with non-trivial Hamiltonians, proof of near-optimality, as well as a connection to fluctuation theorems {{cite key="ReviewFluctThm" text="ReviewFluctThm"}}.
Similar results as in this study have been obtained independently in {{cite key="Horodecki11" text="Horodecki11"}}. See also recent results in {{cite key="Egloff" text="Egloff"}} based on ideas in {{cite key="EgloffThesis" text="EgloffThesis"}}.

The amount of work that a system can perform while it equilibrates with respect to an environment of temperature $T$ is often {{cite key="Procaccia" text="Procaccia"}} {{cite key="Lindblad1983" text="Lindblad1983"}} {{cite key="Takara" text="Takara"}} {{cite key="Esposito" text="Esposito"}} expressed as

(q,h) = kT(2)Dq G(h).

Here $q$ is the state of the system, $G(h)$ its equilibrium state, $h$ the system Hamiltonian, and $k$ Boltzmann's constant. For the simple model we employ here, $q$ is a probability distribution over a finite set of energy levels, and $D(q p) = _nq_n_2 q_n -_nq_n_2p_n$ is the relative Shannon entropy (Kullback-Leibler divergence) {{cite key="CoverThomas" text="CoverThomas"}}, and $_2$ denotes the base $2$ logarithm.

The quantity $(q,h)$, and the closely related cost of information erasure (Landauer's principle), is often understood as an expectation value of an underlying random work yield (see e.g. {{cite key="Procaccia" text="Procaccia"}} {{cite key="Takara" text="Takara"}} {{cite key="Shizume" text="Shizume"}} {{cite key="Piechocinska" text="Piechocinska"}}). However, this tells us very little about the fluctuations, and thus the `quality' of the extracted energy. Here we show that optimizing the expected gain leads to intrinsic fluctuations. These can be of the same order as the expected work content $(q,h)$ per se, in which case the work extraction does not act as a truly ordered energy source.
As an alternative, we introduce the *$$-deterministic work content*, which quantifies the maximal amount of energy that can be extracted if we demand to always get precisely this energy each single time we run the extraction process, apart from a small probability of failure $$. This quantity formalizes the idea of an almost perfectly ordered energy source. 

Our analysis is based on a very simple model of a system interacting with a heat bath of fixed temperature $T$. Akin to, e.g., {{cite key="Crooks98" text="Crooks98"}} {{cite key="Piechocinska" text="Piechocinska"}} {{cite key="delRio" text="delRio"}}, we model the Hamiltonian of the system as finite set of energy levels $h = (h_1,, h_N)$, and the state $q$ as a probability distribution over these. We can raise or lower the energy levels at will, which we refer to as *level transformations* (LT). (For a quantum system this would essentially correspond to adiabatic evolution with respect to some external control parameters.) Via the LTs we define what `work' is in our model. If we perform an LT that changes $h$ to $h'$, and if the system is in state $n$, then this results in a work gain $h_n-h'_n$ (or work cost $h'_n-h_n$). 
To model the thermalization, we put the system into the random state $$ described by the Gibbs distribution, $P(=n) = G_n(h)$, where $G_n(h) = e^- h_n/Z(h)$, $ = 1 / (kT)$, and $Z(h) = _ne^- h_n$ is the partition function. It is furthermore assumed that the state (regarded as a random variable) after a thermalization is independent of the state before. We combine sequences of LTs and thermalizations to construct processes. An example is given in Fig. , where we construct the analogue of isothermal reversible (ITR) processes, which serve as a building block in our analysis. As opposed to other processes we will consider, the ITRs have essentially fluctuation-free work costs.
 
 
 
 
 
Given an initial state $$ with distribution $q$, we can reproduce Eq. () within our model.
A cyclic three-step process, as described in Fig. (), gives the random work yield

W_ = kT q_-kT G_(h).
 
By taking the expectation value we obtain Eq. (). 
The positivity of relative entropy, $D(q p) 0$, can be used to show that no process can give a better expected work yield (Proposition in Appendix ).
 
 
 

How large are the fluctuations for a process that maximizes the expected work extraction, and thus achieves $(q,h)$? Equation () determines the noise of the specific process in Fig. , but it turns out that it actually specifies the fluctuations for all processes that optimize the expected work extraction. We can phrase this result more precisely as follows.
For a process $$ that operates on an initial state $$ with distribution $q$, we let $W_(,)$ denote the corresponding random work yield. We here consider cyclic processes that starts and ends in the energy levels $h$. If $(_m)_m=1^$ is a family of processes such that $_m W_(_m,) = (q,h)$, then $W_(_m,) kT q_- kT G_(h)$ in probability. (For a proof see Sec. in the Appendix.)
We can conclude that to analyze the noise in the optimal expected work extraction, it is enough to consider Eq. (). As we will confirm later, these fluctuations can be of the same order as $(q,h)$ itself.

Since the optimal expected work extraction suffers from fluctuations, a natural question is how much (essentially) noise-free energy can be extracted. We say that a random variable $X$ has the $(,)$-deterministic value $x$, if the probability to find $X$ in the interval $[x-,x+]$ is larger than $1-$. Hence, $$ is the precision by which the value $x$ is taken, and $$ the largest probability by which this fails. We define as the highest possible $(,)$-deterministic work yield among all processes that operate on the initial distribution $q$ with initial and final energy levels $h$. Next, we define the $$-deterministic work content as , i.e., we take the limit of infinite precision, thus formalizing the idea of an energy extraction that is essentially free from fluctuations.

 can be expressed in terms of the *$$-free energy*, which is defined via restrictions to sufficiently likely subsets of energy levels. Given a subset $$, we define $Z_(h) = _ne^- h_n$. We minimize $Z_(h)$ among all subsets $$ such that $q() = _nq_n > 1-$. If is such a minimizing set, then the $$-free energy is defined as $F^(q,h) = -kT Z_^*(h)$. The concept of one-shot free energy has been introduced independently in {{cite key="Horodecki11" text="Horodecki11"}}.

The distribution of fluctuations is clearly important for determining the value of . It is thus maybe not surprising that a fluctuation theorem plays an important role to show the following bound on the $$-deterministic work content

0 ^(q,h) - F^(q,h) + F(h) -kT(1-).

In other words, for small $$ we have 

^(q,h) F^(q,h) - F(h). 

In the case of completely degenerate energy levels $h = (r,,r)$, Eq. () reduces to the result in {{cite key="Dahlsten" text="Dahlsten"}}.
We obtain the lower bound in Eq. () by the process described in Fig. . 
The upper bound is obtained by a combination of a version (Lemma ) on Crook's fluctuation theorem {{cite key="CrooksTheorem" text="CrooksTheorem"}} and a work bound for LTs (Sec. in the Appendix). See also Sec. for the $$-deterministic work cost of information erasure.

One can show (Sec. ) that $-kT(1-)$ is an upper bound to the $$-deterministic work content of equilibrium systems. Equation () thus determines the value of up to an error with the size of a sufficiently probable equilibrium fluctuation. 

The above result can be reformulated in terms of an $$-smoothed relative R 'enyi $0$-entropy, defined as 
$D^_0(q p) = -_2_q()> 1-_j p_j$. 
This relative entropy was (up to some technical differences) introduced in {{cite key="Wang1" text="Wang1"}} in the context of one-shot information theory. (See {{cite key="Datta" text="Datta"}} {{cite key="Wang2" text="Wang2"}} for quantum versions.) 
One can see that 

F^(q,h)-F(h) = kT(2)D^_0q G(h).

 

An immediate question is how $(q,h)$ compares with , and with the fluctuations in the optimal expected work extraction. 
The latter we measure by the standard deviation of $W_$ in Eq. (), $(W_)= ( W_^2 - W_^2)^1/2$.
We compare how these three quantities scale with increasing system size (e.g., in number of spins, or other units).

Our first example is a collection of $m$ systems whose state distributions are independent and identical, $q^m(n_1,, n_m) = q(n_1) q(n_m)$, and which have non-interacting identical Hamiltonians, corresponding to energy levels $h^m(n_1,,n_m) = h(n_1) + + h(n_m)$. In this case $(q^m,h^m)= m(q, h)$, and $(W_^m) = kT(2)q G(h)$, where $(q r)^2 = _nq_n[_2(q_n/r_n)]^2 -D(q r)^2$. 
One can show that 
 is equal to $m(q, h)$ to the leading order in $m$ (see {{cite key="Brandao11" text="Brandao11"}} for a similar result in a resource theory framework). 
 More precisely, 

^(q^m,h^m) = & m (q,h) + kT(2)^-1()q G(h) & + o(),
 

where $o()$ is a correction term that grows slower than $$,
 and is the inverse of the cumulative distribution function of the standard normal distribution. The smaller our error tolerance $$, the more the correction term lowers the value of as compared to $(q^m,h^m)$. This expansion is proved via Berry-Esseen's theorem {{cite key="Berry" text="Berry"}} {{cite key="Esseen" text="Esseen"}}, which determines the convergence rate in the central limit theorem (see Sec. in the Appendix). 
 
 As seen from Eq. () the difference between the expected and the $$-deterministic work content only appears at the next to leading order. Hence, in these particular systems the fluctuations are comparably small, and the dominant contribution to is $(q^m,h^m)$. It appears reasonable to expect similar results for non-equilibrium systems with sufficiently fast spatial decay of both correlations and interactions, which may explain why issues concerning $$ as a measure of work content appear to have gone largely unnoticed.

A simple modification of the state distribution in the previous example results in a system with large fluctuations. With probability $1-$ (independent of $m$) the system is prepared in the joint ground state $0,, 0$, and with probability $$ in the Gibbs distribution. This results in $q^m_l_1,, l_m = (1-)_l_1,0_l_m,0 + G_l_1(h) G_l_m(h)$, and yields $(q^m, h^m) - mkT(2)(1- ) _2G_0(h)$, $(W^m_) -mkT (2)_2G_0(h)$, and . Hence, all three quantities grow proportionally to $m$.

For second case of large fluctuations we choose the distribution $q^m_l_1,,l_m = d^-m$, for a collection of $d$-level systems. For large $m$ we assume that the energy levels are dense enough that they can be replaced by a spectral density. One example is Wigner's semi-circle law, where $f^(m)(x) = 2/[ R(m)^2]$ for $|x| R(m)$. With $R(m) = d^m/2$ this is the asymptotic energy level distribution of large random matrices from the Gaussian unitary ensemble {{cite key="Mehta" text="Mehta"}}. For the semi-circle distribution 
$(q^m,h^m) R(m)$, $(W^m_) R(m)/2$, and , where $c()$ is independent of $m$.

We have here employed what one could refer to as a discrete classical model.
Relevant extensions include a classical phase-space picture, as well as a quantum setting that allows superpositions between different energy eigenstates (e.g., in the spirit of {{cite key="Janzing" text="Janzing"}} {{cite key="Horodecki11" text="Horodecki11"}} {{cite key="Brandao11" text="Brandao11"}}) and where the work-extractor can possess quantum information about the system {{cite key="delRio" text="delRio"}}. An operational approach, based on what `work' is supposed to achieve, rather than ad hoc definitions, may yield deeper insights to the question of the truly work-like energy content.

It is certainly justified to ask for the relevance of the effects we have considered here.
The evident role of fluctuations suggests that the noise in the expected work extraction should become noticeable in the same nano-regimes as where fluctuation theorems are relevant. The considerable experimental progress on the latter (see e.g. {{cite key="Liphardt02" text="Liphardt02"}} {{cite key="Collin05" text="Collin05"}} {{cite key="Toyabe10" text="Toyabe10"}}) should reasonably be applicable also to the former. Also the theoretical aspects of the link to fluctuation theorems merits further investigations.

In principle, the fluctuations in the expected work extraction can be large also outside the microscopic regime, as this only requires a sufficiently `violent' relation between the non-equilibrium state and the Hamiltonian of the system. As opposed to the expected work content, retains its interpretation as the ordered energy. It is no coincidence that this is much analogous to how single-shot information theory generalizes `standard' information theory {{cite key="Holenstein11" text="Holenstein11"}} {{cite key="Tomamichel09" text="Tomamichel09"}}. In this spirit, the present study, along with {{cite key="Dahlsten" text="Dahlsten"}} {{cite key="delRio" text="delRio"}} {{cite key="Horodecki11" text="Horodecki11"}} {{cite key="Egloff" text="Egloff"}} {{cite key="Faist" text="Faist"}}, can be viewed as the first glimpse of a `single-shot statistical mechanics'.

The author thanks L 'idia del Rio, Renato Renner, and Paul Skrzypczyk for useful comments. 
This research was supported by the Swiss National Science Foundation
through the National Centre of Competence in Research `Quantum Science
and Technology', by the European Research Council, grant no. 258932,
 and the Excellence Initiative of the German Federal and State Governments (grant ZUK 43).

Here we give a bit more background to the main motivations and goals of this project.
 

 *The standard approaches as `expectation value settings'.*--
One of the main goals of this investigation is to relate and compare the `standard' approaches to work extraction and information erasure with the single-shot setting, and to argue that the latter quantifies the useful energy content of systems in a way that is closer to our intuitive notion of work as ordered energy. 
As mentioned in the main text, the standard approaches can in some sense be regarded as `expectation value settings'. By this we mean that 
work extraction, information erasure, as well as other transformations, are often directly or indirectly analyzed in terms of expectation values, and limits on the costs of these operations are often expressed in terms of expectation 
values {{cite key="Procaccia" text="Procaccia"}} {{cite key="Shizume" text="Shizume"}} {{cite key="Piechocinska" text="Piechocinska"}} {{cite key="Kawai" text="Kawai"}} {{cite key="Horowitz" text="Horowitz"}} {{cite key="Zolfaghari" text="Zolfaghari"}} {{cite key="Takara" text="Takara"}} {{cite key="Vaikuntanathan" text="Vaikuntanathan"}}. In the quantum case, there are several investigations where work in some sense is expressed in terms of combinations of expectation values with respect to quantum states of the system (see, e.g., {{cite key="Allahverdyan" text="Allahverdyan"}} {{cite key="Maroney" text="Maroney"}} {{cite key="Alicki" text="Alicki"}} {{cite key="Sagawa" text="Sagawa"}}). In these quantum cases it is of course not clear to what extent one can (or whether one should) associate an underlying random work variable to the expectation value, unless explicit measurements are included in the model. We will not consider this issue here, but rather use an essentially discrete classical model, as detailed in Sec. . It is maybe worth to point out that the above comments are not meant to imply that work can, or generally is, treated as an observable {{cite key="Talkner" text="Talkner"}}. Rather, it is often defined in terms of differences or changes of expectation values, e.g., accumulated over a path, akin to what we do in Sec. . 

*Non-trivial Hamiltonians in the single-shot setting.*-- For a general treatment of equilibrium and non-equilibrium statistical mechanics it is certainly vital to allow systems to carry non-trivial Hamiltonians. One goal of this investigation is to incorporate this component into the single-shot analysis of work extraction and information erasure. While fairly straightforward in the standard (expectation value) setting, this is more challenging in a single-shot analysis. The main reason why the case of completely degenerate Hamiltonians is easier to handle is because then one can argue that arbitrary unitary operations (in the quantum case) or arbitrary permutations (in the classical case) come `for free' from a thermodynamic point of view, as they do not change the energy distribution of the system. This freedom opens up the entire toolbox of classical and quantum information theory, which was utilized in previous single-shot analyses {{cite key="Dahlsten" text="Dahlsten"}} {{cite key="delRio" text="delRio"}}. In the non-degenerate case it becomes less clear how to use such techniques (concepts like energy and Hamiltonians are somewhat alien to the typical information theoretic setting). The main problem is that we must account for the changes in energy induced by state transformations, as to not manipulate the overall thermodynamic balance sheet in some dubious manner. In this investigation we handle this issue by making sure that all changes of the state distribution of the system always goes towards thermal equilibrium. (We are even so brutal as to put the system directly in the equilibrium distribution at each contact with the heat bath. See Sec. .) For alternative approaches to handle non-trivial Hamiltonians in the singe-shot setting, see {{cite key="Horodecki11" text="Horodecki11"}} and {{cite key="Egloff" text="Egloff"}}.

*Work extraction and information erasure as optimization problems.*--
A further goal of this investigation is to formulate work extraction (and information erasure) as an optimization problem over a well defined physical model. In contrast to many heuristic approaches, we here formulate a model that clearly specifies the rules of the game, and we optimize over *all* processes that are allowed within this thermodynamic toy universe. Needless to say, we have to strike a balance with tractability, why we settle with a rather simple model. Section introduces this model and defines the set of processes over which we optimize. To each such process is, by construction, associated a probability distribution of possible work costs. To obtain a well defined optimization problem it is of course not enough to define the set over which to optimize; we must also specify a cost function. In our case these cost functions are functionals on the space of probability distributions. In other words, we assign a value to the probability distribution of work costs of the process, rather than to particular outcomes in each single run. (Furthermore, we do not strictly speaking minimize this cost function in the sense of finding a minimizing element, but we rather determine the infimum over all allowed processes.) Each choice of cost function potentially corresponds to a different formalization of what `work content' is supposed to be. In this investigation we compare two cost functions: the expectation value and the $(,)$-deterministic value (to be defined in Sec. ). The former case leads to standard results on work extraction and information erasure, while the latter defines the $$-deterministic work yield or cost of these tasks.

*$$-deterministic energy vs. other energy concepts.*--
As stated earlier, one of the main goals of this investigation is to characterize the essentially noise-free energy content of non-equilibrium states. It is maybe worth repeating that this study is not necessarily restricted to a nano-scale regime, but rather strives to generally define in a quantitative manner what we mean by `useful energy', irrespective of scale (although the effects certainly would be relevant in a microscopic regime). 
Moreover, in analogy with other ideal thermodynamic concepts, e.g., the Carnot efficiency, we do not here concern with questions of practical achievability, but rather regard the $$-deterministic work content as ideal quantity to which all realistic implementations can be compared. 
In this idealized setting it appears natural to capture the notion of ordered energy by demanding that the energy source always produces a predefined energy with almost perfect certainty, as we do with the $$-deterministic values. Undoubtedly there are many alternative definitions of work content that potentially could capture other relevant aspects of energy extraction. For example, in some applications it might be sufficient to know that the energy yield is beyond a given threshold energy (e.g. to drive a chemical reaction). Such a threshold quantity has been considered in {{cite key="Dahlsten" text="Dahlsten"}} {{cite key="Egloff" text="Egloff"}}. However, since it is not a priori clear that such threshold quantities do capture the idea of almost perfectly ordered energy we do not consider that approach here (see Sec. for a discussion on this, where we also discuss the possibility that the $$-deterministic work content might be close to the threshold quantities). 

Since we wish to characterize ordered energy it furthermore appears natural to focus on the regime of small failure probabilities $$. 
However, technically speaking our results are valid in the regime $0< 1-1/$ (see Corollaries and ) although the maybe more relevant aspect is that we determine the $$-deterministic work content up to an error of the size $-kT(1-)$. To go beyond our present focus of noise-free energy, it would certainly be interesting to pinpoint the exact value of the $$-deterministic work content for all $0< < 1$, i.e., we could consider different risk tolerance regimes, akin to {{cite key="Dahlsten" text="Dahlsten"}}.
However, as discussed above, the assumption of non-trivial Hamiltonians appears to prohibit a direct application of the techniques of the latter approach. To approach this question in the present optimization setting with non-trivial Hamiltonians goes beyond the tools developed in this investigation and will not be considered here. However, see recent results in {{cite key="Egloff" text="Egloff"}} that uses other techniques to combine non-trivial Hamiltonians with arbitrary success probabilities.

As a technical side remark one may note that the error bound $-kT(1-)$ goes to zero as the failure probability $$ goes to zero. This could be compared to the (at the time of writing) typical single-shot information theoretic error terms, as in {{cite key="Dahlsten" text="Dahlsten"}} {{cite key="Faist" text="Faist"}}, which are of the form $(1/)$ and thus diverge with a decreasing $$. Furthermore, $-kT(1-)$ has an interpretation as the size of a thermal equilibrium fluctuation (see Sec. ) and is thus in a thermodynamic sense `small'. However, beyond the purely aesthetic aspects, it is far from clear what significance such differences concerning error terms have in the thermodynamic setting. (In information theoretic applications, the divergent error terms are usually unproblematic.)

*Single-shot vs. the `multi-copy' iid setting.*--
As mentioned in the main text, the single-shot scenario can (like for the information-theoretic counterparts {{cite key="Holenstein11" text="Holenstein11"}} {{cite key="Tomamichel09" text="Tomamichel09"}}) be regarded as more `fundamental' than the `multi-copy' scenario of iid states and identical non-interacting Hamiltonians, in the sense that the latter can be derived form the former as a special case. The crucial question is maybe rather to what extent the more general single-shot scenario is relevant. In the multi-copy case we have seen that the $$-deterministic work content is to the leading order equal to the expected work content. (Note, however, the difference between the single-shot iid case and the expectation value setting. See Sec. .) In view of standard equilibrium statistical mechanics one could thus suspect that many realistic systems would have states and Hamiltonians close to this regime. However, one should keep in mind that we here consider *non-equilibrium* statistical mechanics, where we allow states arbitrarily far from equilibrium. There is thus no particular reason why we should assume the states to be near iid, irrespective of the structure of the underlying Hamiltonian. 

On a more broad level one can view this investigation as a step towards a better understanding of the foundations of statistical mechanics. For such a purpose it appears more satisfying with a formalism that has the capacity to handle arbitrary states and Hamiltonians; not being restricted to special cases like iid assumptions or non-interacting Hamiltonians. Furthermore, since realistic physical systems in general neither are perfectly iid nor perfectly non-interacting, this immediately spurs the question of the quality of the approximation we implicitly invoke by assuming an analysis based on a multi-copy setting. The single-shot setting can be used to answer such questions. 

*Not a study on the emergence of thermodynamics.*--
As mentioned, this investigation, together with {{cite key="Dahlsten" text="Dahlsten"}} {{cite key="delRio" text="delRio"}} {{cite key="Horodecki11" text="Horodecki11"}} {{cite key="Egloff" text="Egloff"}} {{cite key="Faist" text="Faist"}} can be regarded as the first steps toward a single-shot statistical mechanics. It is certainly a relevant question how the issues considered here relate to the countless of studies on the foundations of thermodynamics and statistical mechanics, the emergence of irreversibility, the second law, and other aspects of standard thermodynamics and statistical mechanics. As an illustrative (but very small) selection one can mention studies of emergence of thermodynamics in closed quantum systems {{cite key="GemmerMahler" text="GemmerMahler"}}, the efforts to understand the existence of canonical equilibrium states via entanglement {{cite key="Goldstein" text="Goldstein"}} {{cite key="Popescu06" text="Popescu06"}}, or the relation between entanglement and the thermodynamic arrow of time {{cite key="Partovi" text="Partovi"}} {{cite key="Jennings" text="Jennings"}}.
In contrast to these studies we do not here strive to analyze the very emergence of thermodynamics per se. We essentially put in irreversibility, the second law, and canonical thermal states by hand when we model the contact with the heat bath as replacement maps that put the system in the Gibbs distribution (see Sec. ). This investigation should rather be understood as an approach towards a more fine-tuned quantitative characterization of the consequences of the second law, where we, e.g., ask how ordered energy should be characterized in a consistent manner for arbitrary distributions and Hamiltonians. 

*To avoid confusion: Auxiliary comments on the technical scope and terminology.*-- 
For the sake of simplicity and conceptual clarity we have in the main text focused on the work extraction problem. However, due to the close relation between these two tasks, we here also treat the work cost of information erasure. Moreover, rather than assuming that these processes begin and end in the very same collection of energy levels $h$ (as we did in the main text) we allow an initial set of energy levels $h^i$ and final set of energy levels $h^f$. 
 This makes it easier to use these processes as building blocks in a composition of processes. Furthermore, for convenience, and to underline the similarities between work extraction and information erasure, we will often express the former in terms of its *work cost* rather than its work yield as we did in the main text. For example, in Sec. we introduce as the minimal expected work cost of transforming the system from the set of energy levels $h^i$ to the new levels $h^f$, assuming the initial state is distributed $q$. Hence, the expected work content, as introduced in the main text, is $(q,h) = -^(q,h,h)$. 
 
*Structure of this Appendix.*--
The structure of this Appendix is as follows. In Sec. we introduce the model we employ throughout this investigation.
In Sec. we consider a class of processes in our model that correspond to isothermal reversible processes.
We consider the expectation value as cost function for work extraction in Sec. , and for the information erasure in Sec. .
In Sec. we prove that the optimal expected work extraction has an intrinsic randomness associated to it.
Section introduces the alternative cost function, the $(,)$-deterministic value. Section defines the $$-free energy and a smooth relative R 'enyi $0$-entropy. 
These concepts are applied to $$-deterministic work extraction in Sec. , with proofs in Sec. .
Section concerns a brief clarification on the $$-deterministic work extraction from thermal equilibrium systems.
We turn to the question of the $$-deterministic work cost of information erasure in Sec. , with proofs in Sec. .
In Sec. we compare the expected work content with the $$-deterministic work content for some simple examples. We also compare the expected work content with the fluctuations in processes that achieve the optimal expected work content. 
We end with Sec. , where we make a brief comment on an alternative type of cost function, and its relation to the $$-deterministic setting.

The choice of model in this investigation is a compromise between simplicity for tractable optimization problems, and the need to capture some essential aspects of the effects of a heat bath. 
Similar types of models have bee considered in {{cite key="Crooks98" text="Crooks98"}} {{cite key="Piechocinska" text="Piechocinska"}} {{cite key="Alicki" text="Alicki"}} {{cite key="delRio" text="delRio"}}.

### Model assumptions

*The setting: Probability distributions over energy levels.*--
We assume that the system can be in a finite set of states $ 1,,N $, where $N$ is a fixed number. To each such state $n$ we associate an energy level $h_n$. In other words, the system can be found in any of the energy levels $h = (h_1,, h_N) ^N$. In general, we will view the state of the system as a random variable $$, with some probability distribution $q = (q_1,, q_N) (N)$. Here, $(N)$ denotes the probability simplex over $N$ objects

(N): = (q_1,, q_N): q_1,, q_N 0, _n=1^Nq_n =1 .

By we denote the subset of all distributions with full support, i.e., $q_n>0$ for $n= 1,,N$.

*Elementary operations: Energy level transformations and thermalizations.*-- 
Our model includes two elementary operations that allow us to change the energy levels and the state of the system, respectively. 

The first type of elementary operation allows us to change the collection of energy levels $h= (h_1,, h_N)^N$ into a new configuration $h' = (h'_1,,h'_N)^N$ of our choice. We refer to this as a *level transformation* (LT). Note that we assume that an LT always transforms an element $h^N$ to an element $h' ^N$. In particular, the underlying number of states does not change, and we do not allow `infinite energies', like $h_n = +$ or $h_n= -$. (The latter is not a particularly severe restriction as we can use limits to essentially the same effect.) The LTs do not affect the state of the system, and thus the random variable $'$ describing the state after the LT is identical to the state $$ before the transformation, i.e., $' = $. 

Via the LTs we furthermore define what `work' is in this model.
Given an LT that takes $h$ to $h'$, operating on the initial state $$, we define the *work cost* as

W := h'_-h_.

We refer to $-W$ as the *work yield* or *work gain*.

The second elementary operation changes the state of the system, and models the thermalization by a heat bath of temperature $T$. We will throughout this investigation assume that this temperature is fixed and given. The thermalization does not change the energy levels $h$, but replaces the state $$ with a new *independent* random variable $$ that is Gibbs distributed with respect to $h$, i.e., 

P(' = n) = G_n(h),

where 

G_n(h) := e^- h_nZ(h), Z(h) := _n=1^Ne^- h_n, := kT,

and where $k$ is Boltzmann's constant. 
We denote $G(h) := G_1(h),, G_N(h)$.
That $'$ is `independent' is to be understood such that if we make a sequence of thermalizations, the resulting family of random variables are all independent of each other and of the initial state. The thermalization has no work cost. 

*Processes as arbitrary combinations of elementary operations.*--
When we speak of a *process* $$ we mean a finite sequence of LTs and thermalizations (at one fixed temperature $T$). The work cost of a process $$ is defined as the sum of the work costs of all the LTs in the process. We denote the work cost of a process $$ as $W(,)$, where $$ is the initial state. We let $(h^i,h^f)$ denote the collection of all processes that starts in the energy levels $h^i$ and ends with the energy levels $h^f$.

Note that the work cost of two LTs are independent only if they are separated by a thermalization. 
 Since two consecutive LT processes can be combined into one single (adding their work costs), and since two consecutive thermalizations have the same effect as one single, we may without loss of generality regard every process in $(h^i,h^f)$ as an alternating sequence of thermalizations and LTs. If the system initially is in state $$, with distribution $q$, and if $h^0,, h^L$ is the sequence of energy level configurations, we may thus in general write the work cost of the process as 

W(,) = _l=0^L-1(h^l+1__l -h^l__l),

 where each $_l$ is an independent random variable. Here $_0 := $, and $_l$ is Gibbs distributed $G(h^l)$ for each $l 0$.

We let $(,)$ denote the final state of the process $(h^i,h^f)$ that operates on the initial state $$. 
Note that $(,)$ depends on $$ only in the case that $$ does not contain any thermalization, due to the assumed independence of subsequent states separated by thermalizations. In the case that $$ does contain a thermalization, then $(,)$ is distributed according to Gibbs distribution of the last thermalization in the process.

### Brief discussions of the model

Here we briefly consider possible physical interpretations of the elementary operations in the model, and also discuss some of the inherent limitations.

*LT's as adiabatic transformations.*--
As suggested by our use of phrases such as `energy levels' the most immediate interpretation of this model would be in terms of a quantum system. The LTs would then correspond to adiabatic passage. By this we intend Hamiltonian evolution as a closed quantum system, where the Hamiltonian depends on external parameters (e.g, classical fields) that we change by a much slower rate than the characteristic time-scales of the Hamiltonian. (We may need to take some extra care at possible level crossings.)

*Ideal complete thermalizations.*-- 
The application of the thermalization operation corresponds to turning on the interactions to a heat bath, let the system thermalize, and finally de-connect the system. Especially for small systems, it is certainly a relevant question to what extent it in practice is possible to implement such procedures in a controlled fashion. However, this investigation aims at understanding the theoretical limitations of ideal thermodynamics, and we do not consider practical issues. Moreover, like in all ideal thermodynamic considerations we do not concern ourselves with questions about kinetics. In other words, we impose no constraints on how much time can be spent on implementing the thermalization procedure (or the adiabatic transformations implementing the LT's). 
This is much in spirit with standard thermodynamic considerations where optimal efficiency (e.g. in a Carnot cycle) typically is reached only in the limit of infinitely slow operations. Under these idealized assumptions, the thermalization model we employ appears a reasonable choice.

It is maybe worth noticing that the way we model the effect of a heat bath is a special case of the detailed balance condition as employed, e.g., in {{cite key="Crooks98" text="Crooks98"}} for a derivation of the Jarzynski equality, or in {{cite key="Piechocinska" text="Piechocinska"}} for Landauer's principle. While the detailed balance condition allows a partial or gradual thermalization of the system, our model is somewhat more brutal in that it directly puts the entire system in the Gibbs distribution.

*Hidden costs of time-dependent operations?*
Our model includes time dependent transformations: the LTs as well as the connection and disconnection to the heat bath. The question is if these time-dependent operations implicitly require hidden resources for their implementations. This time-dependence could be put in contrast to the time-independent constructions of, e.g., minimal refrigerators and heat pumps {{cite key="Palao01" text="Palao01"}} {{cite key="Youssef09" text="Youssef09"}} {{cite key="Linden10" text="Linden10"}} {{cite key="Skrzypczyk11" text="Skrzypczyk11"}}. However, those schemes operate in a steady state regime, quite the opposite to the single-shot setting we consider here. 
One could imagine to `embed' our time-dependent single-shot scheme into a time-independent construction. This would require us to explicitly model the control systems that implements the time-dependence, and one potentially relevant resource would be the quality and stability of the clock that times the evolution {{cite key="Peres80" text="Peres80"}} {{cite key="Buzek" text="Buzek"}}. It does not seem unreasonable that considerations of this type could add new layers to the work extraction and information erasure problem. However, it also appears reasonable that the essence of the findings of the present investigation would remain, e.g., in some ideal limit. 

*In essence a discrete classical model.*--
If we regard our system as a quantum system, our treatment corresponds to the case that the initial density operator is diagonal in an energy eigenbasis. (Strictly speaking, we should also include an energy measurement to obtain a random variable from the underlying quantum state at each LT. However, as the state already is assumed to be diagonal in an energy eigenbasis, this is more of a technicality.) Hence, even though our model indeed can be phrased in terms of a quantum system, it in essence is a classical discrete model. As such we can neither analyze the effects of superpositions of energy levels, nor quantum correlations to an observer with a quantum memory as in {{cite key="delRio" text="delRio"}}. Such a quantum generalization is likely to require an explicit treatment of the degrees of freedom that carries the extracted energy. As a remark we note that the discrete classical setting of course allows us to investigate effects of purely classical correlations with an observer. However, to avoid further technical complications we do not consider this question here.

Isothermal reversible process takes an equilibrium configuration to another, where the work cost is given by the free energy difference of the final and initial system. These processes are generally quasi-static (i.e., at each point along the process, the system is essentially in equilibrium with the heat bath). Here we consider the counterpart of this in our model, which will serve as an important building block in the rest of this investigation.

Given an initial configuration of energy levels $h^i$ and a final set of energy levels $h^f$ we consider a path in the space of energy level configurations along which we move by incremental steps of LT processes sandwiched between thermalizations. In the limit of infinitely small steps we find that the expected work cost converges toward the free energy difference of the final and initial energy configuration. However, by an argument very similar to the weak law of large numbers, we make the observation that the work cost essentially becomes deterministic. 

Consider a bounded and sufficiently smooth path $h: [0,1]^N$, such that $h(0) := h^i$ and $h(1) := h^f$.
We make an $L$-step discretization of this path, as $h(l x)$, for $l= 0,, L-1$, where $ x = 1/L$.
Given this discretization, we construct a process that consists of the sequence of LTs that takes $h(l x)$ to $h(l+1) x$, sandwiched with thermalizations. The work cost of the process is

W(^(L),_0) = _l=0^L-1,

where $_l$ is the state of the system at the $l$-th step, which has distribution $Gh(l x)$. 

If we define

 h_n(l) := h_n(l+1) x -h_n(l x) x,

one can see that the expectation value of the work cost is 

 W(^(L),_0) = & _l=0^L-1_n=1^N h_n(l) G_nh(l x) x & _0^1_n=1^N dh_ndx e^- h_n(x)Zh(x)dx = & F(h^f)-F(h^i),

where 

F(h) = -kT Z(h)

denotes the free energy of $h$.

By using the assumed independence of the state variables $_l$, we can calculate the variance $W(^(L),_0)^2 := W(^(L),_0)^2 - W(^(L),_0)^2$, which yields

& W(^(L),_0)^2 & = _l=0^L-1_n=1^N [ h_n(l)]^2 
 G_nh(l x) x^2 & -_l=0^L-1^2 x^2.

Assuming the function $h$ to be bounded and sufficiently smooth, one can see that $W(^(L),_0)$ tends to zero as $L$. By combining this with Eq. (), and Chebyshev's inequality (see e.g. {{cite key="Gut" text="Gut"}}), it follows that 

_LP|W(^(L),_0)-F(h^f)+F(h^i)|> = 0,

for all $>0$.
In other words, $W(^(L),_0)$ converges in probability {{cite key="Gut" text="Gut"}} to the free energy difference.
We can conclude that ITR processes yield an essentially deterministic work cost.

By the above discussion we can conclude the following lemma:

Let $h^i,h^f$, and let $$ be a random variable which is distributed $G(h^i)$. Let $>0$ and $0< 1$. Then there exists a process $(h^i,h^f)$ such that

P|W(,)- F(h^f)+F(h^i)| > 1-.

In a terminology that we shall introduce later, this lemma states that for every $$ and $$, there exists a process $$ for which $F(h^f)-F(h^i)$ is an $(,)$-deterministic value of the random variable $W(,)$.

We shall here derive the minimal expected work cost (and thus the maximal expected work yield) of any process that transforms an energy level configuration $h^i$ into $h^f$, with the state of the system initially distributed as $q$. (We make no restrictions on the final state, nor its distribution.) In other words, we use the expectation value as a cost function, and we search over all elements $$ in $(h^i,h^f)$ in order to minimize $ W(,)$, where the initial state $$ is distributed $q$.
The resulting infimum can be expressed in terms of the relative Shannon entropy {{cite key="CoverThomas" text="CoverThomas"}} (also called the Kullback-Liebler divergence {{cite key="KLdiv" text="KLdiv"}})

D(q p) := _nq_n _2 q_n - _nq_n p_n,

 which in some sense measures the difference between two probability distributions $q,p(N)$. Here, $_2$ denotes the base-2 logarithm. (The relative entropy should not to be confused with the *conditional* Shannon/von Neumann entropy, as used in e.g. {{cite key="delRio" text="delRio"}}, which emerges in settings where we have access to side-information.)

Let $h^i,h^f ^N$, and let $$ be a random variable with distribution $q(N)$, then we define

^(q,h^i,h^f) :=_(h^i,h^f) W(,).

and in the special case $h:= h^i = h^f$ we define the expected work content as

(q,h):= & -^(q,h,h) = & _(h^i,h^f) -W(,).

Let $h^i,h^f ^N$, and let $q(N)$, then

^(q,h^i,h^f) = & F(h^f)-F(h^i) & -kT(2)Dq G(h^i).

Note that since $h^i^N$ it follows that $G(h^i)$ has full support, i.e., there is no $n$ for which $G_n(h^i) = 0$. Hence, $Dq G(h^i)< +$.

A direct corollary of Proposition is

(q,h) = kT(2)Dq G(h).

Within our model we can thus re-derive this well known result concerning the work content of non-equilibrium systems {{cite key="Procaccia" text="Procaccia"}} {{cite key="Lindblad1983" text="Lindblad1983"}} {{cite key="Takara" text="Takara"}} {{cite key="Esposito" text="Esposito"}}.

In the case of complete degeneracy, $h = (r,, r)$, Eq. () reduces to $(q,h) = [_2 N- H(q)]kT 2$, where $H(q) := -_n=1^Nq_n_2 q_n$ is the Shannon entropy {{cite key="CoverThomas" text="CoverThomas"}}. 

As a side remark we note that the quantity

F(q,h) := & F(h) + (2)Dq G(h) = & -(2)H(q) +_n=1^Nq_n h^i_n

can be viewed as a non-equilibrium generalization of the free energy. It is not uncommon to refer to this more general quantity as `free energy'. However, in this investigation we reserve the term `free energy' for the equilibrium quantity $F(h) = -kT Z(h)$.

[proof of Proposition ]

We first shall show that 

 W(,) & F(h^f)-F(h^i) & -kT(2)Dq G(h^i),

for all $ (h^i,h^f)$, where $$ has distribution $q$.
Define

 : = F(h^f)-F(h^i) -kTq_G_(h^i).

One can see that 

 = F(h^f)-F(h^i) -kT(2) Dq G(h^i).

Next, let $ (h^i,h^f)$. Without loss of generality we may assume that this is a sequence of alternating LTs and thermalizations, beginning with an LT. Hence, we have a sequence of sets of energy levels $h^0,h^1,,h^L$, where $h^0 := h^i$ and $h^L := h^f$. The process proceeds with an LT that takes $h^l$ to $h^l+1$, operating on the state $_l$, followed by a thermalization, resulting in the new state $_l+1$ which is distributed $G(h^l+1)$. Furthermore $_0:= $.
The work cost of this process is 

W(,) = h^1_-h^0_ + _l=1^L-1(h^l+1__l -h^l__l).

If we now make use of the general relation 

h_n = F(h)- G_n(h), 

in combination with Eqs. () and () the result is 

& W(,) - = q_ - G_(h^1) & + _l=1^L-1( G__l(h^l) - G__l(h^l+1) ).

Hence,

 W(,) - 
= & Dq G(h^1) & + _l=1^L-1DG(h^l) G(h^l+1).

Due to the fact that the relative Shannon entropy is non-negative, $D(p r) 0$, we thus find $ W (,) $. Combined with Eq. () this yields Eq. ().

Next we show that there exists a sequence of processes $(_m)_m$ with $_m (h^i,h^f)$, such that 

_m W(_m,) = & F(h^f)-F(h^i) & -kT(2)Dq G(h^i). 

 For each $m$, we 
 define $h'_n := -kT q_n$ for all $n$ such that $q_n 0$, and $h'_n := m$ otherwise. Let be the LT that takes $h^i$ to $h'$. This process has the expected work cost $ W(^(1)_m,) = kT(2) H(q) -_nq_n h^i_n$. The free energy of $h'$ is $F(h') = -kT(1 + N_0e^- m)$, where $N_0$ is the number of energy levels for which the initial distribution assigns zero probability, $q_k=0$. After the initial LT the system is thermalized, leading to a new state $'$, distributed $G(h')$. By Lemma there exists a finite process that takes $h'$ to $h^f$, and is such that $| W(^(2)_m,')-F(h^f)+F(h')| 1/m$, where $'$ is distributed $G(h')$. We let $_m$ be the concatenation of the initial LT $_m^(1)$, the thermalization, and . One can see (e.g., using Eq. ()) that $_m W(_m,) = F(h^f)-F(h^i) -kT 2Dq G(h^i)$.

To erase a system is to put it in a well defined and pre-determined state. In our model this corresponds to transforming the system into a specific selected state $s 1,,N $. According to Landauer's erasure principle {{cite key="Landauer61" text="Landauer61"}} {{cite key="Bennett82" text="Bennett82"}} {{cite key="LeffRexI" text="LeffRexI"}} {{cite key="LeffRexII" text="LeffRexII"}} {{cite key="PlenioVitelli01" text="PlenioVitelli01"}} {{cite key="Maruyama09" text="Maruyama09"}} there is a minimal work cost associated with this erasure. We shall here re-derive the `standard' work cost of erasure, via the expectation value as a cost function. 

Similarly as for the work extraction, we assume initial energy levels $h^i$, final levels $h^f$, and an initial state $$ with distribution $q$. However, in addition we require the process to put the system into the selected state $s$. Formulated like this, one realizes that the work extraction task and the information erasure task are closely related. 
The erasure problem is nothing but the work extraction setup, but with an added constraint on the final distribution of the state. 

It is a bit too strict to demand that the erasure process puts the system in state $s$ with certainty. Such a process exists within our model only if the initial distribution is $q_n = _n,s$. The reason for this is that the only method by which we can change the state of the system is by thermalizing it, in which case the system is put in the Gibbs distribution $G(h)$ for some collection of energy levels $h$. However, there exists no $h^N$ such that $G_n(h) = _n,s$. For this reason we only require the process $$ to result in final states $(,)$ such that $P(,) = s 1-$, for $>0$. After the optimization we take the limit $ 0$.
We formalize this idea in terms of the following set of operations:

Let $h^i,h^f^N$ and let $$ be distributed $q(N)$, let $s 1,, N $, and $0<<1$. Define

& ^_s(q, h^i,h^f) & := (h^i,h^f): P(,)=s 1- .

The set depends on the initial distribution $q$ only in a very weak sense. The only aspect of $q$ that matters is if $q_n = _ns$, or not. For the sake of completeness we nevertheless keep $q$ in the notation. 

Let $h^i, h^f ^N$, $q(N)$, and $s 1,,N $. Let $$ be a random variable that is distributed $q$.
Then we define

^(q,h^i,h^f,s) := _ 0^+_^_s(q,h^i,h^f) W(,).

Note that $ '>0$ implies . This in turn yields

_^_s(q,h^i,h^f) W(,) _^'_s(q,h^i,h^f) W(,).

In other words, for decreasing $$ the function $_^_s(q,h^i,h^f) W(,)$ increases monotonically. Hence, the limit $ 0$ in Eq. () is well defined (possibly with the value $+$).

Let $h^i, h^f ^N$ and $q(N)$, and $s 1,,N $. 
Then

 ^(q,h^i,h^f,s) = & h^f_s -F(h^i) & -(2)Dq G(h^i).

In the special case of $h:=h^i= h^f$ for a completely degenerate set of energy levels, $h_n:= r$, we find the expected work cost of erasure to be 

^(q,h,h,s) = kT(2)H(q),

which is a standard result concerning Landauer's erasure principle {{cite key="Piechocinska" text="Piechocinska"}} {{cite key="Landauer61" text="Landauer61"}} {{cite key="Maruyama09" text="Maruyama09"}} {{cite key="Benett03" text="Benett03"}} {{cite key="Shizume" text="Shizume"}} {{cite key="Shulman99" text="Shulman99"}} {{cite key="Alicki" text="Alicki"}}.

[proof of Proposition ]
Regarding the erasure process as an alternating sequence of LTs and thermalizations, we first distinguish the special case that the process does not contain any thermalization.
In this case the process only consists of one single LT. This LT must transform $h^i$ to $h^f$. Furthermore, an LT does not change the state of the system. Hence, for this LT to be an admissible process it follows that the initial distribution $q$ must be such that $q_s 1-$. Hence, in the limit $ 0$ we can only accept the initial distribution $q_n = _sn$. In this limit, the resulting energy cost, $h^f_s-h^i_s$, agrees with Eq. ().

We next consider the case that the process does contain at least one thermalization. Denote 
 $R: = h^f_s -F(h^i) -kT(2)Dq G(h^i)$.
First we shall prove that the left hand side of Eq. () is lower bounded by $R$. 
Let us divide $$ into two parts: The first part, $_1$, is the whole process up to the very last thermalization. We let $$ be the configuration of energy levels at this final thermalization. The second part, $_2$, consists only of the final LT that transforms $$ into $h^f$. By Proposition we know that $ W(_1,) F()-F(h^i) -kT(2)Dq G(h^i)$.
The expected work cost of $_2$ is $ W(_2,) = h^f_ - _$, where the state $$ is Gibbs distributed $G()$. 
By combining the above observations we find
 
 W(,) & = & W(_1,) + W(_2,) & & F()-F(h^i) -Dq G(h^i) & & + h^f_- _ 
 
Since we must have $G_s() 1-$. 
It follows that $_ 0 h^f_ = h^f_s$. Furthermore, $F() - _ = -kT(2)HG()$, which goes to zero as $ 0$. We can conclude that 
$_ 0_^_s(q,h^i,h^f) W(,) R$.

Next we shall find a sequence of processes $_m$ such that $_mP(_m,)=s = 1$, and $_m W(_m,) = R$. Together with the lower bound we proved above, this implies Eq. ().
 We construct each $_m$ as a concatenation of an initial LT , a thermalization, a process $_m^(2)$, and a final LT . 
 
We begin by constructing $_m^(1)$ as the LT that takes $h^i$ to a configuration of energy levels $h'$. The latter we define as $h'_n := -( q_n)/$ for all $n$ such that $q_n 0$, and $h'_n = m$ otherwise. The expected work cost of this process acting on the initial state $$ is $ W(^(1)_m,) = _nq_n(h'_n-h^i_n ) = -F(h^i) -kT(2)Dq G(h^i)$. 

Next, the system is thermalized, and we let $'$ denote the state of the system after this thermalization. Define $h''_n := -m_n,s + h^f_n$.
 By Lemma there exists a process such that $| W(^(2)_m,')-F(h'')+F(h')| 1/m$. 
Note that $F(h') = -kT ( 1 + N_0e^- m)$, where $N_0$ is the number of energy levels $k$ for which $q_k=0$. 
The final state of process is $'' := (^(2)_m,')$, which is Gibbs distributed $G(h'')$. 
 
Finally, we let $_m^(3)$ be the LT that takes $h''$ to $h^f$. This process has the expected work cost $ W(^(3)_m,'') = m G_s(h'')$. 

Combining the above results we find $| W(_m,) -R|= | W(_m^(2), ') -h^f_s + mG_s(h'')| m^-1 + |F(h'')- F(h') -h^f_s + mG_s(h'')|$. By writing out the terms explicitly, and using $_m m[1-G_s(h'')] = 0$, one can show that the right hand side of the above inequality converges to zero as $m $.
Furthermore, $P(_m,) = s = G_s(h'')$. Since $_mG_s(h'')=1$, the proposition is proved. 

Here we show that for any sequence of processes for which the expected work cost approaches the minimal value, as given by Proposition , the resulting work cost variable converges in probability to a specific function of the initial state.

In the main text (and in Sec. ) we considered a specific process (or rather limit process) that yields the optimal expected work extraction. Recall that this process proceeds by first changing the Hamiltonian $h$ to a new $h'$ such that the initial distribution $q$ becomes the Gibbs distribution of this new hamiltonian $q = G(h')$ (for the moment disregarding the special case of distributions that do not have full support). The random work cost of this initial step takes the value $F(h') - F(h) - kTq_n/G_n(h)$ with probability $q_n$. We can next find a family of processes that arbitrarily well approximates an ITR that brings back the new Hamiltonian to the original. This last step adds a random variable that converges in probability to the constant value $F(h)-F(h')$.
For this specific choice of process we can thus conclude that the work cost is clustered around the values $-kT q_n/G_n(h)$, each carrying a `cloud' of values around them. The purpose of this section is to prove that this feature is not restricted to this specific choice of process, but is generally true for any sequence of processes that achieves optimal expected work extraction.

### Convergence in probability

Recall that a sequence of random variables $X_k$ converges to $X$ in probability if for each $>0$ it is true that $_k P(|X_k-X| > ) = 0$ {{cite key="Gut" text="Gut"}}.

Given a real valued random variable $X$, the cumulative distribution function is defined as $F_X(x) := P(X x)$. The moment generating function of $X$, if it exists, is defined as $M_X(t) := e^tX = _-^e^txdF_X(x)$.

Given a random variable $X$ and a sequence of random variables $X_k$, a well known result by Curtis {{cite key="Curtis" text="Curtis"}} states that if the moment generating function $M_X_k(x)$ exists and converges pointwise to $M_X(x)$ in a neighborhood of $0$ along the real axis, then $X_k$ converge to $X$ in distribution, i.e., $F_X_k(x)$ converges to $F_X(x)$ for each $x$ where $F_X$ is continuous. This standard result is unfortunately not quite enough for our purpose. We need a generalization {{cite key="Mukherjea" text="Mukherjea"}} {{cite key="Ushakov" text="Ushakov"}} where the interval does not contain $0$. 
[{{cite key="Mukherjea" text="Mukherjea"}} {{cite key="Ushakov" text="Ushakov"}}]

Let $0< a<b$. If 

_kM_X_k(x) = M_X(x), x (a,b),

then

_kF_X_k(x) = F_X(x),

for each $x$ where $F_X$ is continuous.

Given distributions $q(N)$ and $r ^+(N)$ and a real number $>0$, $ 1$, the relative R 'enyi $$-entropy is defined as {{cite key="Renyi" text="Renyi"}}

D_(q r) := -1_2_j=1^Nq_j^r_j^-1.

Furthermore, we can let $D_1(q r):= D(q r)$, since $_ 1D_(q r) = D_1(q r)$ {{cite key="Renyi" text="Renyi"}}. It is furthermore the case that $_ 0^+D_(q r) = D_0(q r) := -_2_n:q_n>0r_n$ {{cite key="Erven" text="Erven"}}.
The quantity $D_(q r)$ is non-decreasing in $$, and furthermore non-negative, 

0 D_(q r) D_(q r), 0< .

The latter can be seen by the fact that $D_$ can be expressed in terms of the power mean (also called H "older mean). If $w(N)$, and $x =(x_1,,x_N)$ and $s 0$, then the power mean is defined as $M_s(w,x): = (_kw_kx_k^s)^1/s$ {{cite key="Bullen" text="Bullen"}}. Furthermore, $M_0(w,x) := _kx_k^w_k$. One can see that $D_(q r) = _2 M_-1(q,q/r)$, where $(q/r)_n := q_n/r_n$. Since the power mean is monotonically increasing in $s$ {{cite key="Bullen" text="Bullen"}}, Eq. () follows.

Let $h^i,h^f^N$, and let $$ be a random variable with distribution $q(N)$.
If $(_m)_m$ with $_m (h^i,h^f)$ is such that 

_m W(_m,) = & F(h^f)-F(h^i) & -kT(2)Dq G(h^i), 

then 

W(_m,) F(h^f)-F(h^i) -kTq_G_(h^i)

in probability.

In the special case $h := h^f = h^i$, we thus find that the work yield, $-W(_m,)$, converges in probability to 

W_(h,) := kT q_ - kT G_(h).

In the following we let 

 : = F(h^f)-F(h^i) -kTq_G_(h^i).

Let $(_m)_m$ be any sequence in $(h^i,h^f)$ such that 
$_m W(_m,) = F(h^f)-F(h^i)-kT(2)Dq G(h^i)$. Define 

a_m:= & W(_m,) & - F(h^f)+ F(h^i)+(2)Dq G(h^i).

Hence, $_ma_m = 0$.
Furthermore, by Eqs. () and () we know that 

a_m 
= & Dq G(h^m,1) & + _l=1^L_m-1DG(h^m,l) G(h^m,l+1),

where, for each $m$, $(h^m,l)_l=0^L_m$ is the sequence of energy level configurations in $_m$. Define the random variable 

X_m := -.

It follows that the cumulant generating function of $X_m$ is 

_2 M_X_m(t) = & -tD_1-tq G(h^m,1) & -t_l=1^L_m D_1-tG(h^m,l) G(h^m,l+1), 

where we know that $M_X_m(t)$ exists, since $X_m$ only can take a finite number of values for each $m$. By the monotonic increase of $D_$ with respect to $$ (Eq. ()), and $D_ 0$, it follows that

0 _2 M_X_m(t) -ta_m, t (0,1).

Thus

_m M_X_m(t)=1, t (0,1).

The constant $X 0$ has the moment generating function $M_X(t) 1$.
Hence, according to Proposition , Eq. () implies that $X_n$ converges in distribution to $X$. Since the cumulative distribution function of $X$ is the step function, the convergence in distribution yields 

_mP(X_m x) = 0, x < 0, 1, x > 0.
 .

(We do not care about $x=0$ as it is a point of discontinuity.)
A direct consequence of Eq. () is

_m P|W(_m,)- | > = 0, >0.

In other words, $W(_m,)$ converges in probability to $$.

In Sec. we will compare the expected work content $(q,h)$ with the fluctuations in the optimal expected work extraction. Since we just have proved that the random work yield of any family of processes that achieves the optimal expected work extraction, converges in probability to the variable

 := F(h^f)-F(h^i) -kT q_ + kT G_(h^i),

it would be very convenient to use the standard deviation of $$ (or of $W_$ in Eq. ()) for the comparison. 

Here we prove that for all sequences of processes that achieves the optimal expected work extraction, the minimal amount of noise is determined by the standard deviation of $$. 
To this end we define $(X) := $, and note that 

() = kT(2)q G(h^i)

where

(q r)^2 : = _nq_n(_2r_n)^2 - (_nq_n_2r_n)^2.

(We discus this quantity further in Sec. .)

Here we prove (Proposition ) that for all sequences of processes for which the expected work cost converges to $C(q,h^i,h^f)$, the resulting variance can in the limit not be smaller than $()$. Furthermore (Proposition ) there exists a sequence of processes that simultaneously achieves the expected work cost $C(q,h^i,h^f)$ and the variance $()$. 

To prove this we make use of the following two theorems, taken from {{cite key="Gut" text="Gut"}}.
[Theorem 10.3 in {{cite key="Gut" text="Gut"}}.]

Let $X$ and $(X_n)_n$ be random variables such that $X_n X$ in probability, and suppose that $h$ is a continuous function. Then $h(X_n) h(X)$ in probability. 

[Theorem 5.3 in {{cite key="Gut" text="Gut"}}.]

Let $X$ and $(X_n)_n$ be random variables, and suppose that $X_n X$ in probability, then 

 |X| _n |X_n|. 

Let $h^i,h^f^N$, and let $$ be a random variable with distribution $q(N)$.
If $(_m)_m$ with $_m (h^i,h^f)$ is such that 

_m W(_m,) = & F(h^f)-F(h^i) & -kT(2)Dq G(h^i), 

then 

_m W(_m,) kTq G(h^i).

By combining Eq. (), Proposition , and Theorem we can conclude that 

W(_m,)^2 ( F(h^f)-F(h^i) -kTq_G_(h^i))^2

in probability. Theorem yields

 ^2 _n W(_m,)^2 . 

(The variances $W(_m,)$ and $()$ exist, as these random variables only take a finite number of values.)
Combined with Eq. () it follows that Eq. () holds.

Let $h^i,h^f^N$, and let $$ be a random variable with distribution $q(N)$.
Then there exists a sequence of processes $(_m)_m$ with $_m (h^i,h^f)$ such that 

_m W(_m,) = & F(h^f)-F(h^i) & -kT(2)Dq G(h^i), 

and 

_m W(_m,) = kTq G(h^i).

The proof of the above proposition uses the sequence of processes constructed in the proof of Proposition (more precisely the proof of Eq. ()), with the addition that we use the fact that we always can find an approximate ITR with arbitrarily small standard deviation.

Here we construct a cost function that favors work cost variables that have a sufficiently narrow distribution, i.e, for which we are more or less certain of what the work cost will be.

Given a real-valued random variable $X$, and $0 < 1$ and $0 <+$, we say that $x$ is an $(,)$-deterministic value of $X$ if $P(|X -x| )> 1-$. 
We denote the set of all $(,)$-deterministic values of $X$ as 

_^(X) := x: P( |X-x| )> 1- .

Note that it may very well be the case $X$ does not have any $(,)$-deterministic value, or that it has more than one $(,)$-deterministic value.

As we apply this concept, the random variable $X$ will typically be the work cost of a given process, i.e., $W(,)$. The set $_^W(,)$ corresponds to work values around which the distribution is sufficiently peaked. Since our goal is to find the minimal work cost, we select the `smallest' of these sufficiently concentrated work costs, or more precisely, the infimum $ !_^W(,)$. The quantity $ !_^(X)$ will serve as the cost function that defines what, e.g., $(,)$-deterministic work content is (Sec ).
It is maybe worth pointing out that $ !_^W(,)$ is only the cost of one fixed process $$. To obtain the cost of extraction and information erasure we still need to minimize over the set of allowed processes.

In the following we establish some properties of the quantity $ !_^(X)$ that will prove useful in the subsequent derivations.

We first note that $ !_^(X) = +$ if and only if $_^(X) = $. With the assumptions $0 < <1$ and $0 <+$ it follows that $- < !_^(X)$.

The following two lemmas show that $ !_^(X)$ decreases monotonically with increasing $$ and $$.

Let $X$ be a real-valued random variable, and let $0 < ' 1$ and $0 <+$, then 

_^(X) _^'(X),

and thus 

 !_^(X) !_^'(X). 

If $ !_^(X) = +$ the lemma is trivially true. Hence, without loss of generality we assume $ !_^(X) < +$, and thus $_^(X)$ is non-empty. If $x _^(X)$, then $P(|X-x| ) 1- $. Since $ '$, this implies $P(|X-x| ) 1- '$, and thus Eq. () holds. This immediately implies Eq. ().

Let $X$ be a real-valued random variable, and let $0< 1$, and $0 '<+$, then 

 _^(X) _'^(X),

and thus 

 !_^(X) !_'^(X). 

If $ !_^(X) = + $, the lemma is trivially true. We thus assume $ !_^(X) < +$, and hence $_^(X)$ is non-empty. If $x _^(X)$, then $P(|X-x| ) 1- $. Since $ 0 ' $ it follows that $P(|X -x| ') P(|X-x| )$ for every $x$. From this we can conclude that Eq. () holds, which also proves Eq. ().

Let $X$ be a real valued random variable, and let $0 < 2$ and $0 <+$.
If there exists a real number $x$ such that 

P( |X-x| )> 1-

then

x-2 !_^(X) 

First note that Eq. () implies $_^(X) $.
Suppose there is an $x' _^(X)$ such that $|x-x'| > 2$. It follows that $ z: |z-x| z: |z-x'| = $. Hence, $P( z: |z-x| z: |z-x'| ) = P(|X-x| ) + P(|X-x'| ) > 2-2 1$, which is a contradiction. 
Thus we must conclude $|x-x'| 2$. Since this is true for all $x' _^(X)$ we can conclude that Eq. () holds.

Let $X$ and $Y$ be two independent real-valued random variables, and let $0 < < 1$ and $0 <+$. Then 

 _^(X+Y) , , , , , , _^(X) , , , _^(Y) . 

The function $Q(X,):= _sP(|X-s| )$ is sometimes referred to as Levy's concentration function {{cite key="Petrov" text="Petrov"}}. For two independent random variables $X$ and $Y$ it can be shown (see Lemma 1.11 in {{cite key="Petrov" text="Petrov"}}) that 

Q(X+Y,) .

If we assume $_^(X+Y) $ it implies that there exists a $z$ such that 
$P(|X+Y-z| )>1-$. By Eq. () we can thus conclude that 
$1- < Q(X,)$.
By the properties of the supremum, it follows that for every $>0$ there exists an $x'$ such that $Q(X,)- < P(|X-x'| )$. Since $1- <Q(X,)$ it follows that we can find a $>0$, and a corresponding $x'$, such that $1- < Q(X,)- < P(|X-x'| )$. Thus, 
$x' _^(X)$, and hence $ _^(X) $.
By an equivalent argument $ _^(Y) $.

Let $X$ and $Y$ be two independent real-valued random variables. Let $0 < 1-$ and $0 <+$. Then 

 !_^(X) + !_^(Y) -4 !_^(X+Y).

First of all we note that the statement of the lemma is trivially true if $ !_^(X+Y) = +$. Thus, without loss of generality we assume $ !_^(X+Y) < +$. By Lemma this implies that that $ _^(X) $ and $ _^(Y) $. Thus there exist $x _^(X)$ and $y _^(Y)$. Since $X$ and $Y$ are independent it follows that 

& P(|X + Y-x-y| 2) & P(|X-x| )P(|Y-y| ) (1-)^2.

Hence, $x+y$ is an $(2 - ^2,2)$-deterministic value of $X+Y$.
By assumption $ 1-1/$ and thus $2-^2 1/2$. Lemma yields 

x+y -4 !_2^2-^2(X+Y).

Since $x _^(X)$ it follows that $ !_^(X) x$, and similarly $ !_^(Y) y$. Combined with Eq. () this yields

 !_^(X) + !_^(Y) -4 !_2^2-^2(X+Y).

Since $1 2-^2 >0$, Lemma yields $ !_2^2-^2(X+Y) !_2^(X+Y)$.
By Lemma we furthermore find $ !_2^(X+Y) !_^(X+Y)$.
By combining Eq. () with the above observations we obtain Eq. (). 

As we have seen in Sec. , the minimal expected work cost of the extraction process can be expressed in terms of the generalized free energy $F(q,h)$, or equivalently, the relative Shannon entropy. In the $$-deterministic setting, the roles of these measures are, as we shall see in Sec. , taken over by two other quantities: the $$-free energy and a smoothed relative R 'enyi $0$-entropy.

Given a distribution $q(N)$, and an event $ 1,, N $ we denote the probability of the event $$ with respect to $q$ as

q():= _nq_n.
 

Let $h^N$ and $ 1,, N $. We define 
the truncated partition function with respect to $$ as

Z_(h) := _ne^- h_n. 

Given $0 < 1$, and $q(N)$ we define the $$-free energy as 

F^(q,h) := -_: q()>1-Z_(h)

In other words, we make the free energy as large as possible by finding the smallest partition function truncated to a sufficiently likely event. Since the underlying set is finite, the infimum can be replaced by a minimum, i.e., there exists a sufficiently likely subset subset such that $F^(q,h) = -kT Z_^*(h)$. Note that the concept of one-shot free energy has been introduced independently in {{cite key="Horodecki11" text="Horodecki11"}}.

The `standard' relative R 'enyi $0$-entropy (see e.g. {{cite key="Erven" text="Erven"}}) between two distributions $q$ and $p$ over $ 1,,N $ is defined as

D_0(q p) := -_2_j: q_j>0p_j,

where we sum $p$ only over the support of $q$. 
We can obtain an $$-smoothed relative R 'enyi $0$-entropy in a manner very similar to how we defined the $$-free energy; we sum $p$ over the `best' sufficiently likely support: 

Let $q,p(N)$ and $0 < 1$. We define

D^_0(q p) := -_2_: q()> 1-p().

Up to some purely technical differences concerning the smoothing, this entropy measure was introduced in {{cite key="Wang1" text="Wang1"}}. (See also {{cite key="Datta" text="Datta"}} {{cite key="Wang2" text="Wang2"}} for related measures in the quantum setting.) 

The relative entropy $D_0^$ and the $$-free energy are related as 

F^(q,h) = F(h) + (2)D^_0q G(h).

In what follows we shall switch freely between $F^$ and $D^_0$ without comment.

Let $h^N$, $0<' 1$, and $q(N)$, then

F^'(q,h) F^(q,h).

Let be such that $F^'(q,h) = -kT Z_^*(h)$. Hence,
$q(^*) >1-' 1-$. Thus, $Z_^*(h) _q()> 1-Z_(h) $.

Let $h ^N$, and $q(N)$. Then the function $ F^(q,h)$ is left-continuous on $(0,1]$.

Take an $(0,1]$. We know that there exists a set such that $F^(q,h) = -kT Z_^*(h)$. By definition $q(^*)>1-$. Hence, there exists an $$ such that $q(^*)> 1->1-$.
As a consequence, is also a minimizing set for $F^(q,h)$, i.e., $F^(q,h)= -kT Z_^*(h)$. Moreover, this is true for all $ (1-q(^*),]$. Hence, for each $$ there exists a left neighborhood to $$, where $F^(q,h)$ is constant. This proves the lemma.

One may wonder why we have defined $F^(q,h)$ as $_q()>1-F_$ and not $_q() 1-F_$, i.e., why a strict inequality rather than just an inequality? This is due to technicalities concerning the proofs of the upper bounds in Propositions and (via Lemmas , , and ). This also the reason why we similarly define $_^$ in terms of a strict inequality.

In Secs. and we minimized the expectation value of the work cost variable for the given task. Instead of using the expectation value as the cost function, we here use the cost function $ !_^$ introduced in Sec. . In other words, we demand that the random work cost variable, or work yield variable, have a very high degree of predictability.

Let $h^i,h^f^N$, $q(N)$, and let $$ be a random variable with distribution $q$. Let $,$ be such that $0 < < 1$ and $0 <+$. Define the $(,)$-deterministic cost of work extraction as

^_,(q,h^i,h^f) := & _(h^i,h^f)_^W(,) = & _(h^i,h^f) !_^W(,).

 
Furthermore, define the $$-deterministic work cost of work extraction as

^_(q,h^i,h^f) : = _ 0^+^_,(q,h^i,h^f). 

 

The two lines in Eq. () merely reflects the fact that it is a matter of convenience whether we wish to view the problem as finding the infimum of the set of all $(,)$-deterministic values generated by all allowed processes, $_(h^i,h^f)_^W(,)$, or whether we wish to view it as a minimization of the cost function $ !_^$ over the set of processes $(h^i,h^f)$.

By combining the first line of Eq. () in the above definition, with Eq. () in Lemma , and Eq. () in Lemma , we obtain the following:

For fixed $q(N)$, and $h^i,h^f^N$, the quantity increases monotonically with decreasing $$, as well as with decreasing $$.

As we would expect, the work cost thus increases if we demand a lower risk of failure (smaller $$), or if we require a higher precision in the extraction (smaller $$). Note that a direct consequence of the monotonicity of in $$ is that the limit in Eq. () is well defined. 

Let $h^i,h^f^N$, $q(N)$, and let $$ be a random variable with distribution $q$. Let $,$ be such that $0 < < 1$ and $0 <+$. We define the $(,)$-deterministic work content of $q$ relative to $h$ as

^_(q,h): = & -^_,(q,h,h) = & _(h^i,h^f)_^-W(,),

 and the $$-deterministic work content as

^(q,h): = 
-^_(q,h,h).
 

Let $h^i,h^f^N$, and $q(N)$. Let $0< 1-$, and $0< < +$. Then

& F(h^f)- F^(q,h^i) +(1-) -6 & ^_,(q,h^i,h^f) & F(h^f)- F^(q,h^i). 

The proof of Proposition is presented in Sec. .
Note that due to Eq. () we have 

 F(h^f)- F^(q,h^i) = & F(h^f)-F(h^i) & -kT(2)D^_0q G(h^i),
 
 
 which puts Eq. () in a form more similar to the results concerning the expected work extraction in Proposition .

Let $h^N$, $q(N)$, and let $$ be a random variable with distribution $q$. Let $$ be such that $0 < 1-$, then 

0 ^(q,h)- F^(q,h)+F(h) -kT(1-).

As considered in more detail in Sec. , the quantity $-kT(1-)$ is the largest $$-deterministic work that can be extracted from a thermal equilibrium state.

If we in Corollary take the special case of a completely degenerate set of energy levels, we find .
Here $H_0^(q)$ is a smoothed R 'enyi $0$-entropy, defined as $H_0^(q) := _q()>1-_2||$. Up to technical differences this is essentially the result obtained in {{cite key="Dahlsten" text="Dahlsten"}}. Apart from a difference in terms of the choice of smoothing, the result in {{cite key="Dahlsten" text="Dahlsten"}} is stated in terms of a smoothed R 'enyi $1/2$-entropy, rather than the smoothed R 'enyi $0$-entropy we use. However, results in, e.g., {{cite key="RennerWolf" text="RennerWolf"}} suggest that these entropies can be substituted at the cost of error terms constant in the system size. A perhaps more relevant difference is that {{cite key="Dahlsten" text="Dahlsten"}} does not employ the same type of cost function as we do here, but rather the type of threshold function briefly described in Sec. .

The proof idea of the lower bound in Prop. is to decompose the total process into two parts, where the first part is the initial LT of the process, and where the second part (if any) begins with a thermalization. We proceed by finding a lower bound on the work cost for a single LT.
 In Sec. we prove a variant of Crook's fluctuation theorem to find a similar bound for any process that operates on an equilibrium distribution. In Sec. we combine these two bounds to obtain the lower bound in Eq. (). To obtain the upper bound in Prop. we construct a sequence of processes for which the $$-deterministic work cost converges to the upper bound.

Let $h^i,h'^N$, and let $$ be a single LT that takes $h^i$ to $h'$. Let $$ be distributed $q(N)$. Let $w$ be an $(,)$-deterministic value of $W(,)$, then

w F(h')- F^(q,h^i) -.

We first note that with probability $q_j$ the work cost of the single LT is $h'_j -h^i_j$. 
Define $ := j 1,, N : |h'_j-h^i_j -w| $. 
Since $w$ is an $(,)$-deterministic value of $W(,)$ it means, by definition, that $q()>1-$.

F(h') & -_je^- h'_j & -_j e^- h^i_j - (+w) = & +w -_j e^- h^i_j & + w + F^(q,h^i).

Crook's theorem {{cite key="CrooksTheorem" text="CrooksTheorem"}} relates the probability distribution of the entropy production, or work cost, of a process and its reversal. We shall here derive a slight variation of Crook's theorem within our model. Since the thermalization in our model is a special case of the detailed balance condition, it is maybe not particularly surprising that we can derive Crook's theorem. (Note, e.g., that a similar type of model, based on detailed balance, was employed in {{cite key="Crooks98" text="Crooks98"}} to derive the Jarzynski equality {{cite key="Jarzynski" text="Jarzynski"}}.) The reason for this derivation is more on a technical level; we need a particular version that fits well within our framework.

Given a process $(h^i,h^f)$ we define the process as the reversal of the sequence of thermalizations and LTs in $$. To be more precise, let $$ is a sequence of alternating thermalizations and LTs along a sequence of energy level configurations $(h^0,h^1,,h^L-1, h^L)$, with $h^0 := h^i$ and $h^L:=h^f$. Then is the sequence of alternating thermalizations and LTs along the sequence $(h^,0,, h^,L-1) := (h^L,h^L-1,, h^1, h^0)$. Hence $h^,l = h^L-l$. 

 In the following lemma we assume that the forward process $$ operates on an initial state that is Gibbs distributed $G(h^i)$. Similarly, the reversed process operates on the initial state , which has the Gibbs distribution $G(h^f)$. Note that should not be confused with the final state $(,^i)$. These are not necessarily equal, and may not have the same distribution (unless $$ ends with a thermalization). Similarly, $(^,^f)$ does not necessarily have to have the same distribution as .

Let $h^i,h^f ^N$, let $ (h^i,h^f)$, and $ >0$. 
Denote $ F := F(h^f)-F(h^i)$.
 Then, for all $w$,

e^ (w- F)e^- & P |W(,^i) -w | P |W(^,^f) +w | & e^ (w- F)e^ ,

where is distributed $G(h^i)$, and is distributed $G(h^f)$. 

Consider a specific path $ := (n_0,, n_L-1) 1,, N ^ L$ of the forward process $$, i.e., initially the system is in state $n_0$, next in state $n_1$, etc. The work cost of this path is $w_ := _l=0^L-1(h^l+1_n_l- h^l_n_l)$.
 Analogously, the work cost of a path $ = (m_0,, m_L-1) 1,, N ^ L$ of the reversed process is
 
 w^_ := _l=0^L-1(h^, l+1_m_l- h^,l_m_l).
 
 Let us now define the operation
 $()_l := n_L-l-1$, for $l= 0,,L-1$, 
which is a bijection on $ 1,, N ^ L$. 

 With these definitions, one can check that
 
 
 w^_ = -w_().
 
 Let us again consider the work cost $w_$ of the path $$ of the forward process. By using Eq. () it follows that

w_ = & F(h^L)-F(h^0) - _l=0^L-1 G_n_l(h^l+1) & +_l=0^L-1G_n_l(h^l) .

Furthermore, the probability to get path $$ in the forward process $$ is $P() := _l=0^L-1G_n_l(h^l)$.
Hence, we can rewrite Eq. () as 

P() = e^(w_ - F) _l=0^L-1 G_n_l(h^l+1). Let us define the set of paths 

A := 1,,N ^ L: |w_ -w | .

In other words, $A$ consists of those paths for which the work cost of the forward process differs at most $$ from $w$. Hence, using Eq. (), this results in 

& P(|W(,^i)-w| ) & = _ AP() & = _ Ae^(w_ - F) _l=0^L-1 G_n_l(h^l+1).

Utilizing the defining condition in Eq. (), i.e., $w- w_ w + $, yields the inequalities

 e^(w - F - ) & P(|W(,^i)-w| )
 _ A _l=0^L-1 G_n_l(h^l+1) & e^(w - F+ ).
 

Let us now define the set $B$ of paths such the reversed process gives a work cost that differs at most $$ from $-w$.

B := 1,,N ^ L: |w^_ + w | .

By Eq. () and the fact that $ ()$ is a bijection it follows that $(B)= A$.

The probability of a path $$ of the reversed process is 

^() 
= & _l=0^L-1G_m_l(h^L-l) = & _l'=0^L-1G_()_l'(h^l'+1).

(Note that .)

By construction of the set $B$, we can conclude that

& P(|W(^,^f) + w| ) & = _ B_l=0^L-1G_()_l(h^l+1) & = _ A_l=0^L-1G__l(h^l+1).

Inserting the above equation into Eq. () yields the statement of the lemma.

Let $h^i,h^f ^N$, let $ (h^i,h^f)$, and let $0< <1$ and $0 < <+$. If $$ is distributed $G(h^i)$ then 

 !_^W(,) (1-) +F(h^f) -F(h^i) -.

 

### )

Without loss of generality the process $$ can be regarded as an alternating sequence of LT processes and thermalizations, beginning with an LT that takes $h^i$ to some configuration of energy levels $h'$. (We can let $h' = h^i$.) We let denote this initial LT of the process. Next, the system is thermalized, and the remaining part of the process is denoted . 
The process begins in the state $'$ which is distributed $G(h')$. Since and are separated by a thermalization, it follows that $W(^(1),^i)$ and $W(^(2),')$ are independent.
Furthermore, by assumption $0 1-1/$, and $0<<+$. Hence, by Lemma we find that

 !_^W(,^i) & !_^W(^(1),^i) & + !_^W(^(2),') -4.

 
We know from Lemma that

 !_^W(^(1),^i) F(h')- F^(q,h^i)-.

Since starts in the Gibbs distribution $G(h')$, Corollary yields

 !_^W(^(2),') (1-) +F(h^f) -F(h') -.

Combining the above inequalities yields the lower bound in Eq. ().

### )

To prove the upper bound in Proposition we shall here construct an explicit family of processes whose $(,)$-deterministic work values approach the bound. 

However, shall first prove a lemma. In the proof of this lemma make use of Lemma , which can be rephrased as asserting the existence of a process $ (h^i,h^f)$, such that $F(h^f)- F(h^i)$ is an $(,)$-deterministic value of $W(,)$, where $$ is distributed $G(h^i)$. 

Let $h^i,h^f^N$ and let $0< 1$, $0<<+$, and $0< < 1$. Let have the distribution $q(N)$. Then there exists a $(h^i,h^f)$ and a $w $, such that $w$ is an 
 an $(,)$-deterministic value of $W(,^i)$, and
 
 
 w + F(h^f)-F^(q,h^i).
 

As noted in Sec. there exists a such that $F^(q,h^i) = -kT_j ^*e^- h^i_n$. Due to the strict inequality, $q(^*) >1-$, there exists a number $1> r>0$ such that $q(^*) rq(^*) > 1-$.
We construct a process $$ as a concatenation of a process , a thermalization, and a process .
Let $E$, and let be the LT that takes $h^i$ to the new configuration of energy levels $h'$, defined by 

h'_k := h^i_k & & k ^*, h^i_k+ E & & k ^*. 
.

As seen, $W(^(1),^i)$ takes the value $0$ with probability $q(^*)$. Next we thermalize the system, thus putting it in a state $'$ distributed $G(h')$. 

By Lemma we know that there exists a process , such that $F(h^f)-F(h')$ is an $(1-r,)$-deterministic value of $W(^(2),')$.
Since $W(^(1),^i)$ and $W(^(2),')$ are independent it follows that $P|W(^(1),^i) + W(^(2),') -F(h^f)+F(h') | > q(^*)r > 1-$.
Hence, $w = F(h^f)-F(h')$ is an $(,)$-deterministic value of $W(,^i)$.
Note that $F(h')$ is a monotonically increasing function in increasing $E$, and $_E +F(h') = F^(q,h^i)$. Hence, for each $ >0$ there exists an $E$ such that $-F(h') -F^(q,h^i)$. 
For such a choice of $E$, the corresponding process $$ thus have $w = F(h^f)-F(h')$ as an $(,)$-deterministic value of $W(,^i)$, which moreover satisfies Eq. ().

[Proof of the upper bound in Eq. ().]
By Lemma we can conclude that there exists a sequence of processes $_m (h^i,h^f)$ and a sequence of real numbers $w_m$, such that $w_m$ is an $(,)$-deterministic value of $W(_m,)$, and $w_m m + F(h^f)-F^(q,h^i)$. This proves the upper bound in Eq. ().

Let $h^N$. A direct consequence of Corollary is that 

^G(h),h -kT(1-) .

In other words $-kT(1-)$ is an upper bound to the $$-deterministic work content of a system that is in equilibrium with a heat bath of temperature $T$. 
(Note that Eq. () implies that the upper bound in Corollary is not sharp for all initial distributions and configurations of energy levels.) Corollary furthermore provides a lower bound:

^G(h),h -kT _G_(h)>1-G_(h).

This lower bound implies that with suitable configurations of energy levels $h$ we can extract $$-deterministic work arbitrarily close to the upper bound in Eq. (). (For example, if we let one energy level, $1$ say, be sufficiently much lower in energy than all others, we can have $G_1(h)>1-$ with $G_1(h)$ arbitrarily close to $1-$.)

Note that the above statement can be rephrased as the probability of success of the extraction being exponentially small in the extracted energy. This is in agreement with the standard fluctuation theorems, where thermal fluctuations can violate the macroscopic notion of the second law, but with a probability that is exponentially small in the size of the violation {{cite key="ReviewFluctThm" text="ReviewFluctThm"}}. 

From Sec. we know that the expected work content of the equilibrium is zero. Hence, the gain in the successful case in the $$-deterministic work extraction has to be compensated by a corresponding loss in the unsuccessful case. (In the specific process used in the proof of Lemma the cost of failure approaches infinity.) 

Like for the expected erasure cost in Sec. , we do not require the erasure process to establish the selected state $s$ perfectly, but rather allow an error that in the end is taken to zero.

Let $h^i,h^f^N$, let $$ be a random variable with distribution $q(N)$, and let $s 1,,N $. Let $0 < < 1$ and $0 <+$. Define the $(,)$-deterministic work cost of erasure as

 & ^_,(q,h^i,h^f,s) & := _ 0^+ _^_s(q,h^i,h^f) _^W(,) & = _ 0^+_^_s(q,h^i,h^f) !_^W(,),

 
and the $$-deterministic work cost of erasure as

^_(q,h^i,h^f,s) := _ 0^+ ^_,(q,h^i,h^f,s).

Analogously as for the definition of the expected work cost of erasure, Def. in Sec. , the quantity $ _^_s(q,h^i,h^f) _^W(,)$ increases monotonically with decreasing $$. Hence, the limit $ 0$ in Eq. () is well defined.

As a direct consequence of Eq. () in Lemma and Eq. () in Lemma it follows that, for a fixed $$, the quantity $ _^_s(q,h^i,h^f) _^W(,)$ decreases monotonically with increasing $$, as well as with increasing $$. This remains true in the limit $ 0$. We can thus conclude:

For fixed $q(N)$, $h^i,h^f^N$, and $s 1,,N $ the quantity increases monotonically with decreasing $$, as well as with decreasing $$.

Due to the monotonicity of with respect to $$, the limit $ 0$ in Eq. () is well defined.

Let $h^i,h^f^N$, and let $q (N)$. Let $0 < 1-$, $0<<+$, and $s 1,, N $. 
Then

 & h^f_s - F^(h^i) + (1-) -8 & ^_,(q,h^i,h^f,s) & h^f_s - F^(h^i).

Let $h^N$, $q(N)$, and let $$ be a random variable with distribution $q$. Let $$ be such that $0 < 1-$, then 

 (1-) ^_(q,h,h,s) -h_s +F^(h) 0.

As a special case of Corollary it follows that the $$-deterministic work cost of erasure for the case of a completely degenerate set of energy levels is bounded as $ kT(1-) ^_(q,h,h,s) -kTH_0^(q) 0$. 

The proof idea of the lower bound in Proposition is to divide the total erasure process into two parts. The first part is almost the entire process apart from the very last LT. For the first part we can apply our results on work extraction in Proposition to find a bound on the work cost. We next observe that the very last LT is very constrained by the requirement that the system with high probability should end up in state $s$. This leads to a bound on the work cost. To prove the upper bound in Proposition we define a specific sequence of processes for which the $$-deterministic erasure cost converge to the upper bound in Proposition .

### )

Let $h^i,h^f^N$, let $$ be a random variable distributed $q(N)$, and let $s 1,, N $. Let $0 < < 1-$, and $0<<+$. 
Then

 !_^W(,) & h^f_s - F^(q,h^i) -8 & + , 
 

for all .

First we note that Eq. () is trivially true for processes $$ such that $ !_^W(), = +$. Hence, without loss of generality we may in the following restrict to processes $$ is such that $ !_^W(), < +$. Since $$ can be regarded as an alternating sequence of LTs and thermalizations, we can distinguish two cases: $$ contains no thermalization, and thus effectively consists only of a single LT, or $$ contains at least one thermalization.

In the first case $$ consists only of a single LT. Hence, this LT must transform $h^i$ to $h^f$. Since an LT does not change the distribution of the state, we must have $q_s 1-$. Since $< 1-1/ <1/2$ it means that $q_s > 1/2$. Hence, any subset $ 1,,N $, with $q()>1- 1/2$ *must* contain $s$. Moreover, since $<$ implies $q_s 1- > 1-$, it is enough if $ = s $ for $q() > 1-$ to hold. One can thus realize that $F^(q,h^i) = -_q()>1-_ne^- h^i_n = h^i_s$. Furthermore, since $q_s 1- > 1- > 1/2$, it follows that $h^f_s-h^i_s$ is an $(,)$-deterministic value of $W()$. By Lemma , we thus have $h^f_s-h^i_s -2 !_^W(),$. We can conclude that the inequality in Eq. () is satisfied.

The second case is that the process contains at least one thermalization. We may thus decompose $$ into two parts.
The first part, , is the entire process up to (and including) the last thermalization. This thermalization is done with respect to some set of energy levels $h'$ and leads to the state $'$, which is distributed $G(h')$. The second part, , consists only of a single LT that takes $h'$ to $h^f$. Due to the thermalization at the end of , it follows that $W(^(1),)$ and $W(^(2),')$ are independent. Since $ !_^W(^(1),) + W(^(2),') < +$, by assumption, it follows by Lemma that 
$ !_^W(^(1),) < +$. Hence, there exists a $w $ such that 

P|W(^(1),)-w| > 1-.

Let us now consider the process . Since it follows that $h'$ must be such that $G_s(h') 1-$, which we can rewrite as

h'_s -(1-)+ F(h').

Note that due to the assumption $ >0$ there exists a $h'^N$ that satisfies this condition. 

Furthermore, $P W(^(2),') = h^f_s-h'_s 1-$.
 By combining this observation with Eq. () we find (using the independence of $W(^(1),)$ and $W(^(2),')$) that

& P|W(,) -w -h^f_s + h'_s| & P|W(^(1),)-w| PW(^(2),')= h^f_s-h'_s > & (1-)(1-).

The conditions $0 < < 1- 1/$ implies $0< + - 1/2$. 
This enables us to apply Lemma to the above inequality, with the result 

w + h^f_s-h'_s -2 !_^ + -W(),.

Since $ + - $
 it follows by Lemma , that 

w + h^f_s-h'_s -2 !_^W(,).

Since $w$ is an $(,)$-deterministic value of $W(^(1),)$ we can conclude that $ !_^W(^(1),) w$. Since $ 1- 1/$, Proposition yields 

 !_^W(,) & h^f_s - F^(q,h^i) -h'_s & + F(h')+ (1-) -8.

By combining this with Eq. () we find Eq. ().

[Proof of the lower bound in Eq. ().]
The lower bound in Eq. () follows from Lemma if we first take the infimum over all processes in , then take the limit $ 0$.

### Proof of the upper bound in Eq. ( 
 

Let $h^i,h^f^N$, let $$ be a random variable with distribution $q(N)$, and let $s 1,, N $. Let $0 < < 1$, $0<<+$, $0<<1$. Then there exists a and $w$ such that $w$ is an $(,)$-deterministic value of $W(,)$, and

w & + h^f_s + (1-) & -F^(-)/(1-)(q,h^i).

 
We construct $$ as a concatenation of a process , a thermalization, and a process . 

We begin by constructing the process .
For a given real number $E$, define $h'_s := h^f_s-E$ and $h'_n := h^f_n$ for all $n s$. 
Let us choose 

 E := ( -1) +( e^ h^f_s _n se^- h^f_n).

This choice yields $G_s(h') = 1-$ and

F(h') = -E + h_s^f + (1-).

Define $ := (-)/(1-)$. By the assumptions on $$ and $$ it follows that $0< < 1$. 
By Lemma we thus know that there exist a process and an $(,)$-deterministic value $w^(1)$ of $W(^(1),)$ such that 

w^(1) + F(h')-F^(q,h^i).

We next turn to the process , and let it be the LT that takes $h'$ to $h^f$. For this process $W(^(2),') = h^f_' -h'_' = E_s,'$, where $'$ is Gibbs distributed $G(h')$. Furthermore, $P W(^(2),')= E = G_s(h') = 1-$.

Let the total process $$ be a concatenation of , followed by a thermalization, and the process . Due to the thermalization, $W(^(1),)$ and $W(^(2),')$ are independent, and thus 
$ P|W(,) -w^(1) -E| 
 P|W(^(1),) -w^(1) | PW(^(2),') = E > 1-$.
Hence, $w : = w^(1) +E$ is an $(,)$-deterministic value of $W(,)$. By combining this with the inequalities in Eqs. () and () we find the statement of the lemma.
 
 

[Proof of the upper bound in Eq. ().]
Let $_m := 1/m$ and let $_m :=/m$ for each $m$ with $m 2$. By Lemma we know that for each $m$ there exists a process $_m^_m_s(q,h^i,h^f)$ and $w_m$ such that $w_m$ is an $(,)$-deterministic value of $W(_m,)$, and satisfies the inequality

w_m & m + h^f_s + (1-m) & -F^(1-m^-1)/(1- m^-1)(q,h^i).

Note that $(1-m^-1)/(1- m^-1)$ increases monotonically to $$ for increasing $m$. Hence, by the left-continuity of $F^$ with respect to $$, Lemma , it follows that $_mF^(1-m^-1)/(1- m^-1)(q,h^i) = F^(q,h^i)$. Thus, the right hand side of Eq. () converges to $h^f_s -F^(q,h^i)$, which is the upper bound of Eq. (). Furthermore $_m$ goes to zero as $m$ increases, which thus proves the upper bound of Eq. ().

Here we compare the expected work extraction with the $$-deterministic work extraction for some simple examples. For the sake of simplicity we focus on the work yield quantities $(q,h)$ and , rather than the more general work cost quantities and . We will furthermore consider the fluctuations (as described in Sec. ) in the optimal expected work extraction.
To quantify the size of these fluctuations we use the standard deviation of the work yield variable $W_ : = W_(h,)$ as defined by Eq. (). In other words, we measure the size of the fluctuation by

(W_) := W_^2 - W_ ^2.

 As we have already discussed in Sec. , this quantity gives the minimal standard deviation for any sequence of processes that achieves the maximal extracted work.

Similarly as $(q,h)$ is directly related to the relative Shannon entropy, the quantity $(W_)$ can be related to an analogous quantity.
Given a random variable $X$ with distribution $q(N)$, the relative Shannon entropy between $q$ and another distribution $r(N)$ can be expressed as $D(q r) = _2[q(X)/r(X)]$, i.e., as an expectation value of the random variable $_2[q(X)/r(X)]$.
In an analogous manner we define the standard deviation of the random variable $_2[q(X)/r(X)]$ as

(q r) := (_2r(X))^2 - _2r(X)^2 

(This is the same quantity as we defined in Sec. .)
By combining Eqs. () and () we find that

(W_) = kT(2)q G(h).

In the following we shall compare how $(q,h)$, $(W_)$, and scale with the system size. For this purpose we will in the following consider systems that consist of $m$ `units' of some type (qubits, spins, etc). For each number $m$ we shall have an initial distribution $q^m$ and a collection of energy levels $h^m$. We compare the three quantities $(q^m,h^m)$, $(W^m_)$, and , in terms of their scalings in $m$. (Define $W^m_ := W_(q^m,h^m)$.) More precisely, we compare the leading order terms of these quantities in the limit of large $m$.

For these comparisons we use the asymptotic equivalence. Two functions $f(m)$ and $g(m)$ are asymptotically equivalent (with respect to $m +$) denoted $f(m) g(m)$, if $_m +[f(m)/g(m)] = 1$.
This means that $f$ and $g$ have the same leading order. 

We will also make use of an expansion up to the next to leading order in increasing $m$.
Let $c_1$ and $c_1$ be constants, and $g_1$ and $g_2$ functions such that $g_2 = o(g_1)$ (where the latter means that $_m +[g_2(m)/g_1(m)]=0$), and suppose that

f(m) = c_1 g_1(m) + c_2g_2(m) + o g_2(m).

Then we say that we have a next to leading order expansion of $f$. In our case we will use $g_1(m): = m$ and $g_2(m) := $. (For a more general introduction to the notion of asymptotic expansions, see e.g. {{cite key="Copson" text="Copson"}}.)

We begin with an example where the fluctuations in the expected work extraction in some sense are small.

Consider $m$ copies of a system. These copies are independent and identical both in terms of their state distributions as well as their Hamiltonians. More precisely, we assume that the distribution $q^m$ of the totality of the $m$ systems is a product distribution, i.e., $q^m_l_1,, l_m = q_l_1 q_l_m$, for some single-system distribution $q$. We will denote this $m$-fold product distribution as $q^ m$. We furthermore assume that the systems do not interact, and that all of them have the same Hamiltonian. In terms of our model, this means that set of energy levels $h^m$ for the total system can be written $h^m_l_1,,l_m = h_l_1 + + h_l_m$, for some single-system set of energy levels $h$. We denote this $m$-fold direct sum by $h^ m$.
Note that the Gibbs distribution corresponding to such a collection of identical non-interacting Hamiltonians is a product distribution, $G(h^ m) = G(h)^ m$.

Due to the additivity of the relative Shannon entropy, the expected work content is

(q^ m,h^ m) = mkT(2) Dq G(h).

Hence, the expected work content grows proportionally to the system size $m$.

Next, we determine the size of the fluctuations in the expected work extraction in terms of the quantity $(W_^m)$. By using the fact that

(q_aq_b r_ar_b)^2 = (q_a r_a)^2 + (q_b r_b)^2,

one finds 

(W_^m) = kT(2) q G(h).

Hence, as anticipated, the fluctuations only grow at the order of $$.

We furthermore wish to determine how scales with $m$.
For sufficiently small $$ we know from Corollary that this reduces to the question of how $D^_0q^ m G(h)^ m $ scales with $m$. 
In Proposition (in Sec. below) we determine the next to leading order of the latter quantity, which yields

^(q^ m,h^ m) = & mkT(2)Dq G(h) & + kT(2)^-1()q G(h) & + o().

Here denotes the inverse of the cumulative distribution function of the standard normal distribution $(x) := _-^x e^-x^2/2dx/$.
Hence, to the leading order, the $$-deterministic work content is the same as the expected work content. The difference only shows up at the next to leading order, where the work yield is lowered by $kT(2)^-1()q G(h)$. Note that for $<1/2$, and for $ 0$.

A consequence of Eq. () is that 

_m m^(q^ m,h^ m) = kT(2)Dq G(h).

This can alternatively be obtained as a special case of the asymptotic rate of interconversion of quantum states that was proved in {{cite key="Brandao11" text="Brandao11"}} in a resource theory framework.

### _0$

Here we determine the asymptotic expansion in $m$ of $D^_0(q^ m r^ m)$ up to the next to leading order. (See {{cite key="Tomamichel09" text="Tomamichel09"}} {{cite key="Holenstein11" text="Holenstein11"}} for leading order expansions for conditional entropies.) Note also very recent results in {{cite key="Tomamichel12" text="Tomamichel12"}} concerning second order expansions of quantum entropies.

In classical information theory the concept of relative entropy typical sequences is introduced. This concept stems from the asymptotic equipartition property {{cite key="CoverThomas" text="CoverThomas"}}, which in turn essentially is an application of the law of large numbers. As described in Sec. 11.8 of {{cite key="CoverThomas" text="CoverThomas"}}, a sequence $(n_1,, n_m) 1,, N ^ m$ is called relative entropy typical if $D(q r) - _2[q(n_1) q(n_m)/ r(n_1) r(n_m)] D(q r) +$. One can attempt to determine the expansion using this construction. Properties 2 and 3 in Theorem 11.8.2 in {{cite key="CoverThomas" text="CoverThomas"}} yields the upper bound, and Lemma 11.8.1 in {{cite key="CoverThomas" text="CoverThomas"}} the lower bound in 

nD(q r) - n < & D^_0(q^ n r^ n) < & -_2(1-2) + nD(q r) + n.

With these bounds one can prove that $_ 0_n nD^_0(q^ n r^ n) = D(q r)$. However, they are not strong enough to show that $D^_0(q^ n r^ n) nD(q r)$ for fixed $$. As a second attempt, one can construct two sets of sequences (the ones in Def. ) that are related to the central limit theorem rather than the law of large numbers. Via the central limit theorem one can use these two sets to prove that the leading order in the expansion is $D^_0(q^ n r^ n) nD(q r)$. However, since this is not quite enough for our purposes we will not consider this proof here. To obtain also the next to leading order in the expansion, we take one step further, so to speak, and use Berry-Esseen's theorem, which bounds the rate of convergence in the central limit theorem.

We let $(y) := _-^ye^-x^2/2/dx$ denote the cumulative distribution function of the standard normal distribution.
Due to Berry {{cite key="Berry" text="Berry"}} and Esseen {{cite key="Esseen" text="Esseen"}} we know the following:
[Berry-Esseen {{cite key="Berry" text="Berry"}} {{cite key="Esseen" text="Esseen"}}]
Let $Y_1,, Y_m$ be iid random variables such that $ := Y$ exists, exists, with $>0$, and $ := |Y-|^3 <+$.
Then,

| P( y) -(y)| ^3,

for all $y $.

Note that $C$ is a positive constant, independent of $y$ and independent of the distribution of $Y$. The exact value of this constant is to date not known, but there exist bounds {{cite key="Korolev" text="Korolev"}} (see also, e.g., chapter 7 in {{cite key="Gut" text="Gut"}}). 

Given a random variable $X$ with distribution $q$, and given another distribution $r$, we define (analogous to $(q r)$ in Eq. ()) the quantity

(q r) := |_2r(X)- _2r(X)|^3.

The following definition specifies two sets of sequences that take the role of the set of typical sequences described above. Note though, that in the way we will use these two sets, only one of them will correspond to typical sequences, while the other set actually will correspond to very atypical sequences.

Let $q (N)$ and $r ^+(N)$ be such that $(q r)>0$. For $m_+$ and $x$ define

 ^m_x := & (n_1,,n_m) 1,, N ^ m: & 2^x + m <r(n_1) q(n_m)r(n_m) ,

where $: = D(q r)$ and $:= (q r)$.
We furthermore denote the complementary set as

^m_x := & 1,, N ^ m ^m_x = & (n_1,,n_m) 1,, N ^ m: & r(n_1) q(n_m)r(n_m) 2^x + m .

A direct application of Berry-Esseen's inequality, with the choice $Y_l = _2[q(X_l)/r(X_l)]$, with $X_l$ iid distributed $q$, yields

Let $q (N)$ and $r ^+(N)$ be such that $(q r)>0$. Let $m_+$. Then

|q^ m(_y^m) -1+(y)| ^3, y,

|q^ m(_x^m) -(x)| ^3, x,

where $: = D(q r)$, $:= (q r)$, and $:=(q r)$.

The general aim of this section is to prove the next to leading order expansion of $D^_0(q^ m r^ m)$ as in Eqs. () and ().
The proof is split into three parts: Lemmas , , and Proposition .
The general idea is to construct sequences of upper and lower bounds to $D^_0(q^ m r^ m)$.
The lower bounds will be obtained from a sequence of sets $_y(m)^m$ such that $q^ m(_y(m)^m)>1-$. In other words $_y(m)^m$ is sufficiently likely with resect to $q^ m$, and thus 
 $D^_0(q r) = -_2_q^ m()>1-r^ m() -_2 r^ m(^m_y)$. 
Furthermore, the sequence is such that $q^ m(_y(m)^m) 1-$, and $_y(m)^m$ thus becomes a set of typical sequences for small $$. 

Concerning the upper bounds we note that the definition $D^_0(q r) = -_2_q^ m()>1-r^ m()$ suggests that a method to obtain an upper bound is to search among sets $'$ with $q^ m(')<1-$, i.e., among less likely sets. As it so happens, we achieve the upper bound via a sequence of very *atypical* sets $_x(m)^m$ in the sense that $q^ m(_x(m)^m) $. 

As a side remark we note that for similar proofs for the smooth conditional max-entropy (albeit in the quantum case) {{cite key="Tomamichel09" text="Tomamichel09"}} an upper bound can be obtained via Fannes' inequality {{cite key="Fannes" text="Fannes"}}. There is indeed an analogue of Fannes' inequality for the relative Shannon entropy. However, the resulting upper bound appears not to be strong enough to establish the next to leading order expansion coefficient. This is the reason why we rather use the sets $_x(m)^m$.

Let $q (N)$ and $r ^+(N)$ be such that $(q r)>0$,
and let $1> >0$. Then 

D^_0(q^ m r^ m) & > & mD(q r) + y & & -_2,
 
for all pairs $y , m_+$ such that 

 > ^3 + (y),
 
where $:= (q r)$ and $:=(q r)$.

Let $m _+$ and $y$. By the defining properties of the set $_y^m$ in Def. , it follows that

 r^ m(^m_y) < & 2^-y - m q^ m(^m_y) & 2^-y - m ,

where the second inequality is due to Eq. () in Lemma .
Let us now restrict the pair $m _+$ and $y$ such that $ > ^3 + (y)$. By Eq. () in Lemma it follows that 

q^ m(^m_y) 1- (y) -^3 >1-.

Hence, we can conclude that 

_: q^ m()>1-r^ m() r^ m(^m_y).

Since $1-(y) + ^3>0$ the statement of the lemma follows.

Let $q (N)$ and $r ^+(N)$ be such that $(q r)>0$,
and let $1> >0$. Then 

 
 D^_0(q^ m r^ m) & & mD(q r) + x & & -_2,
 
for all pairs $x, m _+$ such that 

(x) > + ^3,
 
where $:= (q r)$ and $:=(q r)$.

The proof is similar in spirit to the proof of Lemma 11.8.1 in {{cite key="CoverThomas" text="CoverThomas"}}.

Let $ 1,, N ^ m$ be such that $q^ m()>1-$.
By Eq. () in Lemma , the set $_x^m$ satisfies $q^ m(_x^m) (x)-^3$, for all pairs $x$ and $m_+$.
Consequently 

q^ m(^m_x) > (x)- -^3.

By combining this with the defining condition for the set it follows that

 r^ m() & & r^ m(^m_x) & & 2^-x - mq^ m( ^m_x) & > & 2^-x - m,

where $ = D(q r)$.
Assuming $(x)> +^3$, we can take the logarithm of both sides of the above inequality, and obtain the bound in Eq. () by taking the infimum of $_2r^ m()$ over all $$ such that $q^ m()>1-$.

Let $q (N)$ and $r ^+(N)$, and let $1>>0$. Then

_mD^_0(q^ m r^ m)m = D(q r) 

and

_mD^_0(q^ m r^ m)-mD(q r) = ^-1()(q r).

Eqs. () and () implies that we have obtained the next to leading order expansion

D^_0(q^ m r^ m) = & mD(q r) + ^-1()(q r) & + o().

We separate the two cases $(q r)=0$ and $(q r) 0$.

Case $(q r)=0$: We first make a general observation concerning the properties of $$ and $D$. Given $q' (N)$ and $r' ^+(N)$ it follows that $(q' r')=0$ if and only if there is a constant $1 c>0$ such that $r'_n = cq'_n$, for all $n$ in the support of $q'$. In this case it furthermore follows that $D(q' r') = -_2c$, and $D(q' r') D^_0(q' r') D(q' r') -_2(1-)$.
Since $(q^ m r^ m)^2 = m(q r)^2$, it follows that $(q r)=0$ if and only if $(q^ m r^ m) = 0$.
By the above comments it follows that $mD(q r) D^_0(q^ m r^ m) mD(q r) -_2(1-)$. This yields Eq. (). Furthermore, 
one can see that Eq. () holds trivially in this case.

Case $(q r) 0$: Let us choose $y$ in Lemma as

y(m) := ^-1( - ^3 - m).

For sufficiently large $m$ we have $1> - ^3 - m>0$, and $y(m)$ thus well defined.
Furthermore, . Hence, for sufficiently large $m$ the conditions of Lemma are satisfied, and we find

D^_0(q^ m r^ m) > & mD(q r) & -_2 & + ^-1( - ^3 - m).
 
 
Let us choose $x$ in Lemma as

x(m) := ^-1( + ^3 + m).

For sufficiently large $m$ it is the case that $1> + ^3 + m>0$. Hence, $x(m)$ is well defined for sufficiently large $m$. Furthermore $x(m) = + ^3 + m > + ^3$. Hence, the condition of Lemma is satisfied, and we can conclude that

D^_0(q^ m r^ m) & mD(q r) +_2(m) & + ^-1( + ^3 + m). 
 
 
By combining Eqs. () and () one can prove the limits () and ().

Note that if Eq. () is combined with Eq. () it follows that $ q^ m(_y(m)^m) 1-$. Hence, for small $$ the family of sets $_y(m)^m$ becomes typical.
Similarly, Eq. () with Eq. () yields $q^ m(_x(m)^m) $. Hence the family $_x(m)^m$ becomes atypical.

At first sight it might seem as the expectation value setting and the single-shot setting with iid states and non-interacting identical Hamiltonians describes the very same thing. However, this is not quite the case, and here we briefly point out the main difference. 

The expected work cost $ W(,)$ can be obtained as a sample average, i.e., we repeat the process (assuming access to an iid source of the system) and take the average of the recorded work costs. 
An alternative to this `serial' procedure would be to consider a `parallel' implementation on $K$ iid copies of the initial distribution, where we naturally associate non-interacting and identical Hamiltonians to this collective system. On this system we record one collective work cost of the process, and divide the resulting work cost by $K$, thus obtaining a sample average to approximate the true expectation value. Apart from the division by $K$, this appears identical to what we did in Sec. . Indeed, the initial distribution and the Hamiltonian are of course the very same. However, apart from question of what exactly it is we optimize, there is one significant difference. Namely, that in the single-shot iid case we allow arbitrary *collective* processes over the different copies of the systems, while in the parallel implementation of the expectation value setting we are restricted to *iid processes* , where $$ is a single-copy process. In other words, in the single-shot iid setting we have much more freedom in the optimization procedure than we do in the corresponding expectation value case, as we can span a much larger class of processes. Although at first maybe tempting, we should thus not naively identify the expectation value setting with the iid single-shot case.

As before we consider a collection of $m$ systems, e.g. $m$ $d$-level systems. For each $m$ we let $h^m^d^m$ be the set of energy levels of the total system. For each $m$ we choose a specific state $x(m) 1,, d^m $. (This could be, e.g., the ground state of $h^m$.) In the following we shall assume that $h^m$ and $x(m)$ are chosen such that 

_m G_x(m)(h^m) = 0.

Note that this is not a particularly strict condition.
For example, consider the special case of a collection of $m$ non-interacting systems with identical Hamiltonians, i.e., $h^m = h^ m$, for $h^d$. For a specific element $s 1,,d $, we let $x(m) := (s,,s)$, in which case 
$G_x(m)(h^ m) = G_s(h)^m$. Since $G_s(h)<1$ (due to the fact that $h ^d$) it follows that $_m G_x(m)(h^ m) = 0$. Hence, in this case, the condition () is always satisfied. (In the following we do not assume $h^m = h^ m$, but only the condition ().)

Turning to the initial distribution $q^m$, we let $0 1$ be independent of $m$ and define

q^m_l := (1-)_l,x(m) + G_l(h^m). 

In other words, with probability $1-$ the system is in state $x(m)$, and with probability $$ the system is Gibbs distributed. A direct calculation yields

(q^m, h^m) - (1- ) _2G_x(m)(h^m),

where we have made use of the assumption $_m G_x(m)(h^m) = 0$ (and hence $_m [ -_2G_x(m)(h^m)] = +$). Similarly, one finds 

(W^m_) = & q^m G(h^m) & - _2G_x(m)(h^m).

In the special case $ = 1/2$ we thus find that $(q^m,h^m)$ and $(W^m_)$ scale identically.

Let us now instead chose $ := $ for a sufficiently small $>0$, and compare the above with .
By definition $D^_0q^m G(h^m)
= -_2_q^m(^m)> 1-_l ^m G_l(h^m)$,
 where $q^m(^m) := _l ^mq^m_l$. Assuming $ 1/2$, the condition $q^m(^m)> 1-$ and the choice $ = $ implies that $x(m) ^m$, due to the construction of $q^m$. Furthermore, since $h^m ^d^m$ it follows that $G_x(m)(h^m) > 0$. Hence, $q_x(m)(h^m) = 1- + G_x(m)(h^m) > 1-$.
We can conclude that $x(m)$ must be an element in , and that no other level has to be an element. Hence, $ x(m) $ is the minimizing set, and thus $D^_0(q^m,h^m) = -_2 G_x(m)(h^m)$.

Furthermore, due to the relation
$0 ^(q^m,h^m) -kT(2)D^_0q^m G(h^m) -kT(1-)$, it follows that 

 ^(q^m,h^m) -kT(2)_2G_x(m)(h^m).

We obtain the special case mentioned in the main text if we consider a collection of non-interacting identical systems, $h^m = h^ m$, and $x(m) = (s,, s)$. In this case $(q^m, h^m) - (1-)mkT(2) _2G_s(h)$, $(W^m_) -mkT(2) _2G_s(h)$, and . Hence, a linear scaling in $m$ for all three cases.

As before, we consider $m$ $d$-level systems, but with a maximally mixed distribution of its initial state, i.e., $q^m_l_1,,l_m := d^-m$ for all $l_1,, l_m$.
 For the sake of simplicity, and without loss of generality, we may shift the set of energy levels such that $_l_1,,l_m h^m(l_1,, l_m) =0$.
In this case we have 

(q^m,h^m) = -kTm(d) -F(h^m).

By Eqs. () and () it follows that 

^2(W^m_) = d^-m_l_1,,l_m(h^m_l_1,,l_m)^2.
 
Note that Eq. () does not contain any factor $kT$, since the factor $kT$ in Eq. () is canceled by a corresponding factor from the Gibbs distribution.

Since all states are equally likely, the minimization in the definition of $D^_0$ is much simplified, as the condition $q^m()>1-$ reduces to $||> (1-)d^m$.
As a consequence

& D^_0q^m G(h^m) = -(2) F(h^m) & -_2_ ||> (1-)d^m e^- h^m_l_1,,l_m .

Moreover, if we sort the energy levels in a non-decreasing order $h^m_1 h^m_2 $, the above minimum is obtained if we remove sufficiently many of the levels of lowest energy. More precisely, 

D^_0q^m G(h^m) = & -(2)F(h^m) & -_2_s=S+1^d^m e^- h^m_s,

where $S$ is the largest integer such that $ d^m > S$.

To simplify the calculations we will in the following make an assumption on the family of energy levels $ h^m_n _n=1^d^m$ and how they depend on $m$. Namely, for a sufficiently well behaved functions $g$ (we will in fact only use $x$, $x^2$, and $e^- x$) we assume that 

d^m_n=1^d^mg(h^m_n) _-^+ g(x)f^(m)(x)dx,
 
where $f^(m)(x) 0$ and $_-^+f^(m)(x)dx = 1$. (Or similarly, with modified limits of the summation and integration.)
In other words, we assume that in the limit of large $m$ the collection of energy levels can be replaced with a spectral density function. 

Applying this to Eq. () yields

(q^m,h^m) kT_-^+ e^- x f^(m)(x)dx,
 
and similarly for Eq. ()

^2(W^m_) _-^+ x^2 f^(m)(x)dx.
 
Next we consider the $$-deterministic work content. 
If we let $F^(m)(x) = _-^xf^(m)(x)dx$ denote the cumulative distribution function, then the condition $ d^m > S$ can be reformulated as $ = F^(m)(S)$. Assuming $F^(m)$ to be invertible we thus find $S = F^(m)^-1()$. Hence, Eq. () reduces to 

& D^_0q^m G(h^m) & (2)_-^ e^- x f^(m)(x)dx & -(2) _F^(m)^-1()^+ e^- x f^(m)(x)dx.

#### The flat distribution

As a simple example we consider the case of a flat distribution of the energy levels.
For $a(m)>0$ we define

f^(m)(x) := 2a(m), & |x| a(m), 0, & |x|> a(m).
.

With this choice in Eq. () we find

(q^m,h^m) a(m)

and

(W^m_) a(m).

Furthermore, since $F^(m)^-1() = (2-1)a(m)$ it follows that 

D^_0q^m G(h^m) & 2 a(m) + (1 -e^-2 a(m) ) & - (1-e^-2 (1-)a(m)).

For $ 1-1/$ we can now use the fact that $0 ^(q^m,h^m) -kT(2)D^_0q^m G(h^m) -kT(1-)$ which yields

^(q^m,h^m) 2 a(m).

#### Wigner distribution

Let $R(m)>0$ and define

f^(m)(x) := R(m)^2R(m)^2 -x^2, & |x| R(m), 0, & |x|> R(m).

 .

By, e.g., Eq. 9 in Sect. 4.3.3.1 of {{cite key="HandbIntegr" text="HandbIntegr"}}, it follows that the above semi-circle law
 has the variance $_-^+x^2f^(m)(x)dx = R(m)^2/4$. Hence

(W^m_) 2R(m).

Furthermore

(q^m,h^m) & I_1(m), I_1(m) = & _-1^1e^- R(m)y1 -y^2dy.

We determine upper and lower bounds to this integral, which gives us the asymptotic behavior.
On the interval $[-1,1]$ it is the case that $e^- R(m)y e^ R(m)$, which yields the upper bound $I_1(m) e^ R(m)$.
Next, we determine a lower bound. To this end we we define the function

g(y) := y+1, & -1 y 0, 0, & .
.

We have $1 -y^2 g(y)$, for $|y| 1$. 
Hence

I_1(m) e^ R(m)^2 R(m)^2(1 - [1+ R(m)] e^- R(m)
 ).

Combining the upper and lower bound we thus find 

(q^m,h^m) R(m).

Similarly as for $$ we determine the asymptotic behavior of via upper and lower bounds. 
With $F(x) := _-1^x1 -y^2dy$, it follows that $F^(m)(z) = Fz/R(m)$, and thus $F^(m)^-1() = R(m)F^-1()$.
We let 

 ^(q^m,h^m) & I_1(m) - I_2(m) I_2(m) := & _F^(m)^-1()^R(m) f^(m)(x)e^- xdx 

and find $I_2(m) (1- )e^- R(m)F^-1()$.

We again use the function $g$ to get a lower bound. Note that we here assume $ < 1/2$.

I_2(m) & e^- R(m)F^-1() R(m) .

We can conclude that 

^(q^m,h^m) c()R(m).

where $c() := 1+F^-1()$.
Note that for sufficiently small $$ we have 

(4 )^2/3 c() (4 )^2/3.

In this investigation we have focussed on the expectation value and the $(,)$-deterministic value as cost functions. Clearly one could imagine other constructions.
Here we briefly point out one particular alternative, related to {{cite key="Dahlsten" text="Dahlsten"}}. 

Given a real-valued random variable $X$, we can ask for the smallest upper bound to $X$ that is violated with probability smaller than $$; a very likely upper bound, so to speak. More precisely

^(X):= x:P(X x)>1- .

It is straightforward to see that 

 + !^_(X) ^(X).

Analogous to and we can use as a cost function to define

^_(q,h^i,h^f) := _(h^i,h^f)^W(,).

This quantity is closely related to the approach in {{cite key="Dahlsten" text="Dahlsten"}}.
In words, is a kind of threshold quantity that asks for the minimal bound on the work cost that is violated with a probability at most $$. Hence, we allow the work cost to be smaller than the value . This is to be compared with the $$-deterministic value, where we require the extracted work to essentially precisely take the value , i.e., we neither allow larger nor smaller costs. Due to the threshold nature of it is not clear how noisy an extraction process that yields the optimal value could be. (Analogous to what we did in Sec. for the optimal expected work extraction, we could ask for the noise properties of processes that achieve .) The problem is that the distribution of the work cost potentially could have a tail extending far below the threshold, which corresponds to some degree of unpredictability of this energy source. 

By Eq. () we can conclude that 

^_(q,h^i,h^f) ^_(q,h^i,h^f).

One could speculate whether has almost the same value as in general thermodynamic models. (Whether they have the same value in the particular model we employ here is not clear.) The intuition is that we could `waste' energy in order to make the work cost variable more concentrated.
More precisely, imagine that we have found a process $$ such that $PW(,) w>1-$, for some $w$. Conditioned on the case that $W< w$, i.e., that the work cost is *less* than $w$, one could imagine to make an additional dissipation of size $w-W$. By this, all the weight of the probability distribution below $w$ is `shuffled' into a single peak at $w$. This would make $w$ into an $$-deterministic value. However, this `wasting of energy' is conditional, i.e., the choice of process depends on the actual value of $W$ (as opposed to the processes generally considered in this investigation, which do not depend on the values of the random work variables per se). The analysis of such conditional processes would reasonably entail an explicit modeling of the control mechanisms that implements these conditional processes (regarding the conditional process as an unconditional process on a larger system). In view of Landauer's principle, we should not expect the resetting of this control mechanism to come for free. The question is, what does it cost us to `waste' energy? Another way to phrase the very same question would be to focus on the system that carries the extracted energy (which we do not model explicitly in this investigation). The `shuffling' of the work value described above, corresponds to a many-to-one map on the states of the energy reservoir, which again is an erasure process.
Loosely speaking, the question whether coincides with or not, can be rephrased as the question whether the removal of the excess energy matches the cost of its own erasure. There are certainly many cases where systems appear to have this `self-erasure' property. When the typical energy scale is much larger than $kT$, one can imagine scenarios when the system on a short time-scale more or less perfectly relaxes to some meta-stable state, thus implementing the above mentioned concentration of the distribution. The question is what happens in the general case. Since the model we use in this investigation does not include an explicit energy reservoir, we leave this as an open question.

99

 C. Jarzynski, Equalities and Inequalities: Irreversibility and the second law of thermodynamics at the nanoscale. Annu. Rev. Condens. Matter Phys. 2, 329 (2011). 
 I. Procaccia and R. D. Levine, Potential work: A statistical-mechanical approach for systems in disequilibrium. J. Chem. Phys. 65, 3357 (1967).
 G. Lindblad, Non-Equilibrium Entropy and Irreversibility (Reidel, Lancaster, 1983).
 K. Takara, H.-H. Hasegawa, and D. J. Driebe, Generalization of the second law for a transition between nonequilibrium states. Phys. Lett. A 375, 88 (2010).
 M. Esposito and C. Van den Broeck, Second law and Landauer principle far from equilibrium. Euro. Phys. Lett. 95, 40004 (2011).
 H. S. Leff and A. F. Rex, Maxwell's Demon: Entropy, Information, Computing (Taylor and Francis, 1990).
 H. S. Leff and A. F. Rex, Maxwell's Demon 2: Entropy, Classical and Quantum Information, Computing (Taylor and Francis, 2002).
 O. Dahlsten, R. Renner, E. Rieper, and V. Vedral, Inadequacy of von Neumann entropy for characterizing extractable work. New Journal of Physics, 13, 053015 (2011).
 L. del Rio, J. berg, R. Renner, O. Dahlsten, and V. Vedral, The thermodynamic meaning of negative entropy. Nature 474, 61 (2011).
 P. Faist, F. Dupuis, J. Oppenheim, and R. Renner, A quantitative Landauer's principle, arXiv:1211.1037 (2012).
 M. Horodecki and J. Oppenheim, Fundamental limitations for quantum and nano thermodynamics. arXiv:1111.3834 (2011).
 D. Egloff, O. Dahlsten, R. Renner, and V. Vedral, Laws of thermodynamics beyond the von Neumann regime. arXiv:1207.0434 (2012).
 D. Egloff, Master's thesis, ETH Zurich (2010).
 T. M. Cover and J. A. Thomas, Elements of Information Theory, 2nd Ed. (Wiley, Hoboken, 2006).
 K. Shizume, Heat generation required by information erasure. Phys. Rev. E 52, 3495 (1995). 
 B. Piechocinska, Information erasure. Phys. Rev. A 61, 062314 (2000).
 G. E. Crooks, Nonequilibrium Measurements of free energy differences for microscopically reversible markovian systems. J. Stat. Phys. 90, 1481 (1998).
 G. E. Crooks, Entropy production fluctuation theorem and the nonequilibrium work relation for free energy differences. Phys. Rev. E 60, 2721 (1999). 
 L. Wang, R. Colbeck, and R. Renner, Simple channel coding bounds. IEEE International Symposium on Information Theory, ISIT 2009, 1804 (2009).
 N. Datta, Min- and max-relative entropies and a new
entanglement monotone. IEEE Trans. Inf. Theor. 55, 2816 (2009).
 L. Wang and R. Renner, One-shot classical-quantum capacity and hypothesis testing. Phys. Rev. Lett. 108, 200501 (2012).
 F. G. S. L. Brand ao, M. Horodecki, J. Oppenheim, J. M. Renes, and R. W. Spekkens, The resource theory of quantum states out of thermal equilibrium. arXiv:1111.3882 (2011).
 A. C. Berry, The accuracy of the gaussian approximation to 
 the sum of independent variates. Trans. Amer. Math. Soc. 49, 122 (1941).
 C.-G. Esseen, On the Liapunoff limit of error in the theory of probability. Ark. Mat. Astr. o. Fys. 28A, 1 (1942). 
 M. L. Mehta, Random Matrices (Elsevier, 2004).
 D. Janzing, P. Wocjan, R. Zeier, R. Geiss, and Th. Beth, Thermodynamic cost of reliability and low temperatures: Tightening Landauer's principle and the second law.
 Int. J. Theor. Phys. 39, 2717 (2000).
 J. Liphardt, S. Dumont, S. B. Smith, I. Jr Tinoco, and C. Bustamante, 
Equilibrium information from nonequilibrium measurements in an experimental test of Jarzynski's equality. Science 296, 1832 (2002).
 D. Collin, F. Ritort, C. Jarzynski, S. B. Smith, I.Jr Tinoco, and C. Bustamante, Verification of the Crooks fluctuation theorem and recovery of RNA folding free energies.
 Nature 437, 231 (2005).
 S. Toyabe, T. Sagawa, M. Ueda, E. Muneyuki, and M. Sano, Experimental demonstration of information-to-energy conversion and validation of the generalized Jarzynski equality. Nature Physics, 6, 988 (2010).
 T. Holenstein and R. Renner, On the randomness of independent experiments. IEEE Trans. Inf. Theor., 57, 1865 (2011). 
 M. Tomamichel, R. Colbeck, and R. Renner, A fully quantum asymptotic equipartition property. IEEE Trans. Inf. Theor., 55, 5840 (2009).
 R. Kawai, J. M. R. Parrondo, and C. Van den Broeck, Dissipation: The phase-space perspective. Phys. Rev. Lett. 98, 080602 (2007).
 J. Horowitz and C. Jarzynski, Illustrative example of the relationship between dissipation and the relative entropy. Phys. Rev. E. 79, 021106 (2009).
 P. Zolfaghari, S. Zare, and B. Mizra, Generalized relation between relative entropy and dissipation for nonequilibrium systems. Phys. Rev. E 82, 052104 (2010).
 S. Vaikuntanathan and C. Jarzynski, Modeling Maxwell's demon with a microcanonical Szilard engine. Phys. Rev. E 83, 061120 (2011).
 A. E. Allahverdyan, R. Balian, and Th. M. Nieuwenhuizen, 
Maximal work extraction from finite quantum systems. Europhys. Lett. 67, 565 (2004).
 O. J. E. Maroney, Generalizing Landauer's principle Phys. Rev. E 79, 031105 (2009).
 R. Alicki, M. Horodecki, P. Horodecki, and R. Horodecki, Thermodynamics of quantum information systems - Hamiltonian description. Open Syst. Inf. Dyn. 11, 205 (2004).
 T. Sagawa and M. Ueda, Minimal energy cost for the thermodynamic information processing: measurement and information erasure Phys. Rev. Lett. 102, 250602 (2009).
 P. Talkner, E. Lutz, and P. H "anggi, Fluctuation theorems: Work is not an observable, Phys. Rev. E 75, 050102(R) (2007).
 J. Gemmer, M. Michel , and G. Mahler, Quantum Thermodynamics: Emergence of thermodynamic behavior within composite quantum systems, Lecture notes in physics 784 (Springer, 2010). 
 S. Goldstein, J. L. Lebowitz, R. Tumulka, and N. Zangh `i, Canonical Typicality, Phys. Rev. Lett. 96, 050403 (2006).
 S. Popescu, A. J. Short, and A. Winter, Entanglement and the foundations of statistical mechanics, Nature Physics 2, 754 (2006).
 M. H. Partovi, Entanglement versus Stosszahlansatz: Disappearance of the thermodynamic arrow in a high-correlation environment, Phys. Rev. E 77, 021110 (2008).
 D. Jennings and T. Rudolph, Entanglement and the thermodynamic arrow of time, Phys. Rev. E 81, 061130 (2010).
 J. P. Palao, R. Kosloff, and J. M. Gordon, Quantum thermodynamic cooling cycle. Phys. Rev. E 64, 056130 (2001).
 M. Youssef, G. Mahler, and A.-S. F. Obada, Quantum optical thermodynamic machines: Lasing as relaxation. Phys. Rev. E 80, 061129 (2009).
 N. Linden, S. Popescu, and P. Skrzypczyk, How small can thermal machines be? The smallest possible refrigerator Phys. Rev. Lett. 105, 130401 (2010).
 P. Skrzypczyk, N. Brunner, N. Linden, and S. Popescu, The smallest refrigerators can reach maximal efficiency. J. Phys. A: Math. Theor. 44, 492002 (2011).
 A. Peres, Measurement of time by quantum clocks. Am. J. Phys. 48, 552 (1980).
 V. B uzek, R. Derka, and S. Massar, Optimal quantum clocks. Phys. Rev. Lett. 82, 2207 (1999).
 A. Gut, Probability: A Graduate Course, Springer Texts in Statistics (Springer, New York , 2005).
 S. Kulback and R. A. Liebler, On information and sufficiency Ann. Math. Stat. 22, 79 (1951). 
 R. Landauer, Irreversibility and heat generation in the computing process. IBM J. Res. Develop. 5, 183 (1961).
 C. H. Bennett, The thermodynamics of computation - a review. Int. J. Theor. Phys. 21, 905 (1982).
 M. B. Plenio and V. Vitelli, The physics of forgetting: Landauer's erasure principle and information theory. Contemporary physics 42, 25 (2001).
 K. Maruyama, F. Nori, and V. Vedral, Colloquium: The physics of Maxwell's demon and information. Rev. Mod. Phys. 81, 1 (2009).
 C. H. Bennett, Notes on Landauer's principle, reversible
computation, and Maxwell's Demon. Stud. Hist. Phil. Mod. Phys. 34, 501 (2003).
 L. J. Shulman and U. V. Vazirani, in Proc. 31st Annu. ACM Symp. Theory Comput. (eds J. S. Vitter, L. Larmore, and T. Leighton) 322 (Association for Computing Machinery, 1999).
 J. H. Curtis, A note on the theory of moment generating functions Ann. Math. Statist. 13, 430 (1942).
 A. Mukherjea, M. Rao, and S. Suen, A note on moment generating functions Statist. Prob. Lett. 76, 1185 (2006).
 N. G. Ushakov and V. G. Ushakov, On convergence of moment generating functions Statist. Prob. Lett. 81, 502 (2011).
 A. R 'enyi, On measures of entropy and information. Proc. Fourth Berkeley Symp. on Math. Statist. and Prob. 1, 547 (1961).
 T. van Erven and P. Harremo "es, R 'enyi divergence and majorization. International Symposium on Information Theory (ISIT) 2010, 1335 (2010).
 P. S. Bullen, Handbook of Means and their Inequalities, Mathematics and its applications Vol. 560 (Kluwer, Dordrecht, 2003).
 V. V. Petrov, Limit Theorems of Probability Theory (Clarendon Press, Oxford, 1995).
 R. Renner and S. Wolf, Smooth R 'enyi entropy and applications. Proc. ISIT 2004 (2004).
 C. Jarzynski, Nonequilibrium equality for free energy differences. Phys. Rev. Lett. 78, 2690 (1997).
 E. T. Copson, Asymptotic Expansions, Cambridge Tracts in Mathematics and Mathematical Physics No. 55 (Cambridge Univ. Press, London, 1965).
 M. Tomamichel and M. Hayashi, A Hierarchy of information quantities for finite block length analysis of quantum tasks. arXiv:1208.1478 (2012). 
 V. Yu. Korolev and I. G. Shevtsova, On the upper bound for the absolute constant in the Berry-Esseen inequality. Theor. Prob. Appl. 54, 638 (2010). 
 R. Alicki and M. Fannes, Continuity of quantum conditional information J. Phys. A: Math. Gen. 37, L55 (2004).
 A. Jeffrey, Handbook of Mathematical Formulas and Integrals, 3rd Ed. (Academic Press, Amsterdam, 2004).

## Bibliography

- {{cite key="ReviewFluctThm" text="ReviewFluctThm"}}  ().
- {{cite key="Procaccia" text="Procaccia"}}  ().
- {{cite key="Lindblad1983" text="Lindblad1983"}}  ().
- {{cite key="Takara" text="Takara"}}  ().
- {{cite key="Esposito" text="Esposito"}}  ().
- {{cite key="LeffRexI" text="LeffRexI"}}  ().
- {{cite key="LeffRexII" text="LeffRexII"}}  ().
- {{cite key="Dahlsten" text="Dahlsten"}}  ().
- {{cite key="delRio" text="delRio"}}  ().
- {{cite key="Faist" text="Faist"}}  ().
- {{cite key="Horodecki11" text="Horodecki11"}}  ().
- {{cite key="Egloff" text="Egloff"}}  ().
- {{cite key="EgloffThesis" text="EgloffThesis"}}  ().
- {{cite key="CoverThomas" text="CoverThomas"}}  ().
- {{cite key="Shizume" text="Shizume"}}  ().
- {{cite key="Piechocinska" text="Piechocinska"}}  ().
- {{cite key="Crooks98" text="Crooks98"}}  ().
- {{cite key="CrooksTheorem" text="CrooksTheorem"}}  ().
- {{cite key="Wang1" text="Wang1"}}  ().
- {{cite key="Datta" text="Datta"}}  ().
- {{cite key="Wang2" text="Wang2"}}  ().
- {{cite key="Brandao11" text="Brandao11"}}  ().
- {{cite key="Berry" text="Berry"}}  ().
- {{cite key="Esseen" text="Esseen"}}  ().
- {{cite key="Mehta" text="Mehta"}}  ().
- {{cite key="Janzing" text="Janzing"}}  ().
- {{cite key="Liphardt02" text="Liphardt02"}}  ().
- {{cite key="Collin05" text="Collin05"}}  ().
- {{cite key="Toyabe10" text="Toyabe10"}}  ().
- {{cite key="Holenstein11" text="Holenstein11"}}  ().
- {{cite key="Tomamichel09" text="Tomamichel09"}}  ().
- {{cite key="Kawai" text="Kawai"}}  ().
- {{cite key="Horowitz" text="Horowitz"}}  ().
- {{cite key="Zolfaghari" text="Zolfaghari"}}  ().
- {{cite key="Vaikuntanathan" text="Vaikuntanathan"}}  ().
- {{cite key="Allahverdyan" text="Allahverdyan"}}  ().
- {{cite key="Maroney" text="Maroney"}}  ().
- {{cite key="Alicki" text="Alicki"}}  ().
- {{cite key="Sagawa" text="Sagawa"}}  ().
- {{cite key="Talkner" text="Talkner"}}  ().
- {{cite key="GemmerMahler" text="GemmerMahler"}}  ().
- {{cite key="Goldstein" text="Goldstein"}}  ().
- {{cite key="Popescu06" text="Popescu06"}}  ().
- {{cite key="Partovi" text="Partovi"}}  ().
- {{cite key="Jennings" text="Jennings"}}  ().
- {{cite key="Palao01" text="Palao01"}}  ().
- {{cite key="Youssef09" text="Youssef09"}}  ().
- {{cite key="Linden10" text="Linden10"}}  ().
- {{cite key="Skrzypczyk11" text="Skrzypczyk11"}}  ().
- {{cite key="Peres80" text="Peres80"}}  ().
- {{cite key="Buzek" text="Buzek"}}  ().
- {{cite key="Gut" text="Gut"}}  ().
- {{cite key="KLdiv" text="KLdiv"}}  ().
- {{cite key="Landauer61" text="Landauer61"}}  ().
- {{cite key="Bennett82" text="Bennett82"}}  ().
- {{cite key="PlenioVitelli01" text="PlenioVitelli01"}}  ().
- {{cite key="Maruyama09" text="Maruyama09"}}  ().
- {{cite key="Benett03" text="Benett03"}}  ().
- {{cite key="Shulman99" text="Shulman99"}}  ().
- {{cite key="Curtis" text="Curtis"}}  ().
- {{cite key="Mukherjea" text="Mukherjea"}}  ().
- {{cite key="Ushakov" text="Ushakov"}}  ().
- {{cite key="Renyi" text="Renyi"}}  ().
- {{cite key="Erven" text="Erven"}}  ().
- {{cite key="Bullen" text="Bullen"}}  ().
- {{cite key="Petrov" text="Petrov"}}  ().
- {{cite key="RennerWolf" text="RennerWolf"}}  ().
- {{cite key="Jarzynski" text="Jarzynski"}}  ().
- {{cite key="Copson" text="Copson"}}  ().
- {{cite key="Tomamichel12" text="Tomamichel12"}}  ().
- {{cite key="Korolev" text="Korolev"}}  ().
- {{cite key="Fannes" text="Fannes"}}  ().
- {{cite key="HandbIntegr" text="HandbIntegr"}}  ().
