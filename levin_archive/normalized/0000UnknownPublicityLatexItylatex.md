---
title: "Publicity"
year: ""
doi: ""
source_format: "latex"
source_path: "levin_archive\papers\0000UnknownPublicityLatex"
quality: "ok"
quality_reasons: ""
---

# Publicity


## Abstract

We revisit a recent puzzle about common knowledge, the ``sailboat" case {{cite key="Led2018uncommon" text="Led2018uncommon"}}, and argue that Lewisian common knowledge allows us to reconcile the pre-theoretical intuition that certain facts are ``public" in such situations, while these facts cannot be common knowledge in the classical, iterative sense. The crux of the argument is to understand Lewisian common knowledge as an account of what it means for an event to be public. We first formulate this argument informally to clarify its philosophical commitment and then propose one way to capture it formally in epistemic-plausibility models. Taken together, we take the philosophical and the formal arguments as providing evidence that Lewisian common knowledge is a plausible account of what it means for an event to be public.

 

 The various mathematical definitions of common knowledge, most prominently the iterative and fixed point definitions {{cite key="barwise1988three" text="barwise1988three"}} {{cite key="Bar89" text="Bar89"}}, have often been associated, explicitly or implicitly, with the pre-theoretical notions of something being ``public information", ``out in the open", or what ``any fool" {{cite key="mccarthy1978model" text="mccarthy1978model"}} would know. Barwise's {{cite key="barwise1988three" text="barwise1988three"}} argument that ``the fixed point is the best conceptual analysis of the pre-theoretic notion" implicitly takes the latter to be some form of publicity. Geanakoplos' early survey {{cite key="geanakoplos1994common" text="geanakoplos1994common"}} explicitly states that ``public events are the most obvious candidates for common knowledge." Similar remarks can be found in {{cite key="milgrom1981axiomatic" text="milgrom1981axiomatic"}} {{cite key="clark1981definite" text="clark1981definite"}} and in informal presentations of the characterizations of iterative common knowledge in terms of ``self-evident events" {{cite key="geanakoplos1994common" text="geanakoplos1994common"}} {{cite key="osborne1994course" text="osborne1994course"}}. This association between the pre-thereotical notion of publicity and the mathematical definitions of common knowledge is also salient outside epistemic logic and game theory, for instance, in philosophy of collective action {{cite key="gilbert1992social" text="gilbert1992social"}} {{cite key="bratman2013shared" text="bratman2013shared"}} {{cite key="blomberg2016common" text="blomberg2016common"}}, or in Chwe's work on social rituals {{cite key="chwe2013rational" text="chwe2013rational"}}. 

Many of the classical and more recent criticisms of the iterative or the fixed-point definitions of common knowledge can be diagnosed as questioning this association, c.f. {{cite key="paternotte2011being" text="paternotte2011being"}} for an overview. A common criticism is, for example, that iterative common knowledge is unattainable for resource-bounded agents due to its infinitary character {{cite key="parikh2005logical" text="parikh2005logical"}}. This fact is most worrying when one assumes that information can be public among such agents, and that iterative common knowledge should somehow capture this notion of publicity. One can similarly diagnose the ``Halpern-Moses problem" {{cite key="Hal" text="Hal"}} {{cite key="morris2014coordination" text="morris2014coordination"}} {{cite key="gonczarowski2023common" text="gonczarowski2023common"}}. The paradoxical nature of the problem is most salient when one grants, on the one hand, that successful asynchronous coordination often rests on the publicity of some relevant facts and, on the other hand, that the iterative or the fixed-point definition of common knowledge should capture the latter. 

A natural response to these worries, which we follow in this paper, is to propose an alternative account of publicity and argue that it meets some of the challenges facing the iterative or fixed-point definitions of common knowledge {{cite key="gilbert1992social" text="gilbert1992social"}} {{cite key="gilbert2007mutual" text="gilbert2007mutual"}} {{cite key="williams2023publicity" text="williams2023publicity"}}. Here we follow a suggestion made by Paternotte {{cite key="paternotte2011being" text="paternotte2011being"}} to use *Lewisian* common knowledge {{cite key="lewis1969convention" text="lewis1969convention"}} {{cite key="Cub" text="Cub"}} {{cite key="sillari2008common" text="sillari2008common"}} {{cite key="vromen2023reasoning" text="vromen2023reasoning"}} to flesh out the pre-theoretical understanding of publicity. While Paternotte provides general, philosophical arguments for understanding publicity in terms of Lewisian common knowledge, in this paper we pitch this suggestion against a structurally related ``paradox" of iterated common knowledge: Lederman's ``Sailboat" example {{cite key="Led2018uncommon" text="Led2018uncommon"}}. In doing so, we argue that Lewisian common knowledge allows us to reconcile the pre-theoretical intuition that some obvious facts are public with the observation that iterative common knowledge of these facts do not hold, even for ideal reasoners.

The rest of this extended abstract is organized as follows. After briefly introducing the iterated and the Lewisian definitions of common knowledge, we sketch Lederman's Sailboat example and our philosophical argument to the effect that Lewisian common knowledge addresses it satisfactorily. We then provide a formalization of our argument in a variant of epistemic-plausibility models {{cite key="baltag2008qualitative" text="baltag2008qualitative"}} {{cite key="van2011logical" text="van2011logical"}}. Section concludes that Lewisian common knowledge constitutes a plausible account of publicity.

## Iterated and Lewisian Common Knowledge

For the present paper, only the iterative definition of common knowledge is relevant. We use its standard version: A proposition $A$ is shared knowledge in a group $G$ whenever every member of $G$ knows $A$. $A$ is level-$n+1$ shared knowledge in group $G$ whenever it is shared knowledge in $G$ that $A$ is level-$n$ shared knowledge. Taking plain shared knowledge as level $0$, iterative common knowledge of $A$ is defined as level-$n$ shared knowledge of $A$, for all $n $. 

Lewisian common knowledge differs from the iterative definition in two ways. First and foremost, despite its name, it does *not* feature higher-order knowledge, but rather generates higher-order *reasons to believe*. Second, Lewisian common knowledge requires the existence of a specific *state of affairs*, the ``basis" for common knowledge, which grounds the group members' higher-order reasons to believe. In that sense, Lewisian common knowledge has a much more ``externalist" flavor {{cite key="paternotte2011being" text="paternotte2011being"}}, since it refers to shared aspects of the informational environment {{cite key="Bar89" text="Bar89"}}, instead of referring to the members' mental states. 

We use Cubitt and Sugden's {{cite key="Cub" text="Cub"}} rendering of the Lewisian definition. Let $R_i(...)$ stand for ``$i$ has a reason to believe...". A proposition $B$ is then said to be *Lewisian common knowledge* in group $G$ whenever there exists a state of affairs $A$ such that:

 If $A$ then $R_i(A)$ for any agent $i$
 For all agents $i,j$ if $R_i(A)$ then $R_iR_j(A)$
 For any agent $i$, if $R_i(A)$ then $R_i(B)$
 For all agents $i,j$ and proposition $C$, from the fact that $R_i(A)$ implies $R_i(C)$ it follows that $R_i(R_j(A)$ implies $R_j(C))$ 

Conditions C1 to C3 encapsulate the idea that $A$ is the basis for common knowledge, or what Cubitt and Sugden call a reflexive common indicator of $B$. These conditions do most of the work in generating the infinite hierarchy of 
higher-order reasons to believe $B$. C4 states that the agents share reasoning standards.

Lewis argued informally that these conditions together entail that every member of $G$ has iterated higher-order reasons to believe $B$, which we write $r^n(B)$ following Cubitt and Sugden's {{cite key="Cub" text="Cub"}} notation. In other words, the existence of the relevant state of affairs $A$ satisfying C1 to C4 entails that both agents have a reason to believe $B$, they have a reason to believe that they have a reason to believe $B$, and so on. Lewis' argument, sometimes also called ``Lewis' Theorem," has been formalized using a variety of tools {{cite key="Cub" text="Cub"}} {{cite key="sillari2008common" text="sillari2008common"}} {{cite key="vromen2023reasoning" text="vromen2023reasoning"}}. 

## The Sailboat Case

Our goal in this paper is to provide support to the view that Lewisian common knowledge constitutes a plausible account of what it means for a proposition or a state of affairs to be public. We do so by analyzing the ``Sailboat case" devised by Lederman {{cite key="Led2018uncommon" text="Led2018uncommon"}}. Before explaining in more detail the structure of our argument, let us introduce the case.

 SAILBOAT: Roman and Columba are ideal reasoners playing in a game show.
Each contestant has a single button on a console in front of him or her.
They have an unobstructed view of each other’s faces, and of an area in the
middle of the stage, where the hosts will place a sailboat. First, the hosts
will bring out a toy sailboat (the `test’) with a 100 cm mast. They will then
replace it with a sailboat chosen randomly from an array of sailboats of
various sizes. If the mast of the new sailboat is taller than the test and both
players press their respective buttons, they receive $ 1,000 each. If the mast
is not taller than the test and both press, or if only one person presses their
button, the person or people who pressed must pay the show $ 100. Today,
the mast of the chosen boat is 300 cm tall. 

 Lederman assumes that the reader will judge the following to be intuitively true in this example, which we also accept for the sake of argument in this paper. 

 It is public among Roman and Columba that the mast is larger than 100 cm. 

We write $[>100]$ for ``the mast is larger than 100 cm." Here Lederman uses a pre-theoretical notion of publicity, which stays unanalyzed in the paper. Our point here is precisely that this notion can be fleshed out in terms of Lewisian common knowledge.

Lederman argues that, even though this proposition is public, $[>100]$ is not common knowledge in the iterative sense. The argument rests on the assumption that Roman and Columbia's knowledge is inexact, that is, it has a margin of error $m$, and that this is public between them. In his words: 
[Interpresonal Ignorance] For all r, if it looks to be r cm tall to one of
the agents, then for all that agent knows, it looks to be $[r m]$ cm tall
to the other. 

In this quote, ``for all the agent knows" is capturing the notion of ``considering it possible", or ``not being ruled out by the agent's information" frequently represented by the ``diamond" operator in epistemic logic. Interpersonal ignorance thus says that for all $n$, if it looks to an agent that the mast is $n$ cm tall, then that agent considers it possible that the mast looks $n-m$ tall to the other. 
That fact is also considered to be public. The argument that they do not have common knowledge then runs like many of the classical examples or ``paradoxes" of common knowledge, most prominently the Byzantine Generals case. It builds a chain of ``Roman considers it possible that Columba considers it possible that..."

## Philosophical Argument

We now present a first version of our argument. We claim that even granting $[>100]$ is not common knowledge in the iterative sense, Lewisian common knowledge can recapture the pre-theoretical intuition that $[> 100]$ is public. In other words, a failure of iterative common knowledge of $[>100]$ is consistent with Lewisian common knowledge of that proposition. 

Three remarks are in order before proceeding. First, we start with an informal version of the argument to clarify its philosophical commitments. Second, despite us talking in terms of consistency, we do not take issue with Lederman's claim that theories associating publicity and iterative common knowledge for ideal reasoners are inconsistent with the fact that $[>100]$ is public in the Sailboat case . Our argument can, in fact, be read as adding support to that claim. Relatedly, it is worth re-emphasizing that we follow Lederman and assume that Roman or Columba are ideal reasoners. So the argument is not based on them only being able to entertain finitely many levels of knowledge or on them not forming the beliefs that they have reasons to form. The argument rests rather on the simple observation that having a reason to believe a proposition $A$ is consistent with considering $ A$ possible, i.e. not completely ruling out that $A$ might be false.

 To argue that $[>100]$ is Lewisian common knowledge in the Sailboat example we need to identify a ``basis", i.e. the reflexive common indicator $A$ that grounds the relevant higher-order reasons to believe. 
We simply take for granted that because Roman and Columba ``have an unobstructed view of each other's faces and an area in the middle of the stage, where the hosts will place a sailboat" they are in a ``shared environment" that constitutes the relevant basis $A$ for Lewisian common knowledge. We furthermore assume that $A$ can be approximately described by a proposition, so that statements of the form ``$R_i(A)$" are meaningful. This means, in other words, that we assume that conditions C1 and C2 hold for this appropriately described $A$. Finally, we assume that this $A$ entails certain other propositions, crucially with regard to the margin of errors and $[>100]$. 

 We also assume that Roman and Columba have ``shared standards of reasoning." They are ideal reasoners, and this is public between them. Standards of reasoning go, however, beyond ``mere" logical omniscience, since they also capture evidential relations and common sense, defeasible inferences that either of them can make. This should be modeled more precisely using some defeasible or nonmonotonic theories for the ``implies" and ``if... then" statements in C4, but we leave that issue aside in this paper. See, however, {{cite key="paternotte2011being" text="paternotte2011being"}} for one way to model defeasibility in Lewisian common knowledge, using probabilistic credences. 

 Let us write $[n-m,n+m]$ for the fact that the mast is at least $n-m$ cm, at most $n+m$ cm tall, with $n$ being any number and $m$ the given margin of error. We write $[n]$ for the fact that the mast is exactly $n$ cm tall. Publicity of the margins would then correspond to saying that $A$ is a reflexive common indicator for the following: 

 n i [n] R_i([n-m,n+m])

For this we need to argue that C1-C4 hold for , given the basis $A$ that we assume exists. We have already mentioned that C1, C2, and C4 hold by assumption about $A$. The fact that the margins are public then simply boils down to saying that C3 holds with $B$ being . In other words, if Roman and Columba have a reason to believe that $A$ holds, then they have a reason to believe . We find it a plausible assumption.

By ``Lewis' Theorem" we then obtain that there is iterated, higher-order reason to believe , which we write $r^n()$.
 
In particular, for every finite level $k$, we have that Roman and Columba have level-$k$ reason to believe that holds. For instance we get that:

$$R_R( n i R, C [n] R_i([n-m,n+m]))$$
$$R_C R_R ( n i R, C [n] R_i([n-m,n+m]))$$
$$R_RR_C R_R ( n i R, C [n] R_i([n-m,n+m]))$$
... and so on, where $R_R(...)$ should be read as ``Roman has a reason to believe that...", and similarly for $R_C$ and Columba. We furthermore assume that reasons to believe are sufficiently closed under logical consequence for Roman and Columba to have the corresponding (higher-order) reasons to believe every instantiation of these conditionals with specific values of $n$ and agents $R$ or $C$. We assume, for instance, that the following also holds:
$$R_R( [300] R_C([300-m,300+m]))$$
$$R_C R_R ( [300-m] R_C([300-2m,300]))$$
$$R_RR_C R_R ( [300-2m] R_C([300-3m,300-m]))$$
... and so on. 

 We also assume that the basis $A$ for Lewisian common knowledge is such that C3 holds for $B$ being $[>100]$. So we also have $r^n([>100])$. Depending on the size of the margin, there must thus be a number $k$ of iterations of $R_C R_R ...$, which we write $r_k...$, and a number $l$ such that $300-(l+m) < 100$ and for which the following two statements hold.
$$r_k ( [300-l] R_C([300-(l+m),(300-l)+m])$$ 
$$r_k (R_C[>100])$$
We now informally claim that these two statements are consistent. The first statement in the scope of $r_k$ is a conditional, and only its consequent contradicts $R_C([>100])$. As long as this consequent does *not* detach, there is no inconsistency. It would detach if we had $r_k([300-l])$, assuming that the $R_i$ operators satisfy a version of the K axiom, and taking into account the type of defeasible conditional in the scope of $r_k$. We content that Roman and Columba do not have this type of unconditional iterated reason to believe, except for 300cm, the actual size of the mast. The epistemic-plausibility model that we construct below can be seen as a way to flesh out this part of the informal argument.

Up to now our argument has been aimed at showing that even though the margins are public, it can be Lewisian common knowledge that the mast is greater than 100 cm. We now want to argue that this Lewisian common knowledge is consistent with Roman and Columba *not* having iterative common knowledge of that same fact. 

We grant for the sake of the argument that Roman and Columba consider it possible that the mast is $300-m$. They have, after all, a reason to believe that $[300-m,300+m]$. As Lederman argues, because the margins of errors are public, both consider it possible that the other has a reason to believe that $[300-2m,300]$, which in turn entails that they both consider it possible that the other considers it possible that the other has a reason to believe that $[300-3m,300-m]$, and so on. This iteration does not stop when the lower bound of the interval is below 100, so it is not common knowledge between Roman and Columba, in the iterative sense, that the mast is taller than 100 cm. 

This failure of iterative common knowledge of $[>100]$ is consistent with Lewisian common knowledge of that proposition for the simple reason that not ruling out something, say $ C$, is consistent with having a reason to believe that $C$ is, in fact, the case. Recall that we follow Lederman and assume that Roman and Columba both consider it possible that the mast is $300-m$ cm tall. This does not entail that either of them has a reason to believe $[300-m]$, or has a reason *not* to disbelieve $[300-m]$. Reasons to believe come in various strengths, and even a conclusive reason to believe might not ground absolute certainty. Roman and Columba might be quite confident in their assessment of the mast, but they are also aware of the margin of error. This means that even though the reason for $[300]$ might be the strongest piece of evidence that each has, that reason might not be strong enough to completely rule out $[300-m]$. In other words, having a reason to believe $[300]$ is perfectly consistent with not ruling out $[300-m]$. 

This point generalizes to all $[n]$, which allows the iteration of ``Roman considers it possible that Columba considers it possible that Roman..." to continue past the lower bound of 100 cm without threatening Lewisian common knowledge of $[>100]$. As we saw in the previous section, because the margins are public, Roman and Columba have a conditional reason to believe that *if* the mast *was* $300-m$ tall, then the other *would* have a reason to believe $[300-2m, 300]$. And, of course, since they consider $[300-m]$ possible, they do consider it possible that the other has a reason to believe $[300-2m, 300]$ and, by the same argument as in the previous paragraph, this is consistent with the other considering it possible that the mast is $300-2m$ cm tall. But this, so to speak, ``possible reason to believe", does not translate into an unconditional, second-order reason to believe that the other has a reason to believe $[300-2m, 300]$, and *a fortiori* that the other has a reason to believe that the mast is $300-2m$ cm tall. Each has, after all, a whole array of such possible reasons to believe, one for each number $n$ in the interval $[300-m,300+m]$. Consequently, while there is a number of iterations of ``Roman considers it possible that Columba considers it possible that..." for which the mast is less than 100 cm tall, because the consequents of the relevant conditional reasons to believe do not detach, neither at the first nor at any higher-order levels, this failure of iterated common knowledge does not clash with the Lewisian common knowledge of $[>100]$. Again, ``considering it possible" is different, and crucially much weaker than having a reason to believe.

## An epistemic-plausibility model to flesh out the philosophical argument

We now argue that the intuitions underlying our philosophical argument can be fleshed out using a variant of epistemic-plausibility models {{cite key="baltag2008qualitative" text="baltag2008qualitative"}} {{cite key="van2011logical" text="van2011logical"}}. We should emphasize at the outset that we interpret these models in a slightly non-standard way, for two reasons. First, these models and the language describing them have been developed to study the relation between knowledge and conditional beliefs, and not necessarily the reasons supporting the latter. Second, the standard semantics of conditional beliefs in epistemic-plausibility models is not well suited to handle cases where the condition is known to be false. To address this, we augment epistemic plausibility models with selection functions, a standard tool for analyzing counterfactual beliefs in belief revision {{cite key="alchourron1985logic" text="alchourron1985logic"}} and game theory {{cite key="stalnaker1996knowledge" text="stalnaker1996knowledge"}} {{cite key="halpern2001substantive" text="halpern2001substantive"}}.

Before we proceed, a further disclaimer is in order: We do *not* claim that the specific variant of epistemic-plausibility models we use provides, in general, a good account of reasons to believe or of Lewisian common knowledge, nor that it should be seen as an alternative to existing formalizations of the latter {{cite key="Cub" text="Cub"}} {{cite key="sillari2008common" text="sillari2008common"}} {{cite key="paternotte2011being" text="paternotte2011being"}} {{cite key="vromen2023reasoning" text="vromen2023reasoning"}}. In the full paper, we expand on the reasons why. Our claim is that, given the specific features and idealizations of the Sailboat case, the construction below allows us to flesh out the philosophical consistency argument in the previous section. 

 We work with a propositional modal language whose propositional variables are of the form $[n]$, for all $n $, together with a designated proposition $$ that will denote propositional tautologies. We use $p$ to designate elements of $Prop= [n] : n $. Our set of agents $A$ is simply $ , $, for Roman and Columba. The propositional language is then extended with two modalities, $R_i(|p)$ and $ K_i$, to be read ``agent $i$ has a reason to believe $$, given $p$" and ``agent $i$ knows $$." For technical reasons to be explained below, we restrict the syntax so that only propositional variables can appear as conditions in formulas of the form $R_i(|p)$:

 $$p | | | R_i A( | p) | K_i A$$

Formulas of the form $R_i(|p)$ express conditional reasons to believe. We have a subjective interpretation of these conditional reasons, such as ``$i$ has a reason to believe that, given $p$, $$ is true", as opposed to ``given $p$, $i$ has a reason to believe $$". Unconditional reasons to believe $R_i()$ are defined as $R_i(|)$. These formulas have a dual, which we will write $ R_i ( | p)$ and define as $ R_i( |p)$, and $ K_i $, defined as usual. We do not use the dual of having reasons to believe in our argument below, whereas $ K_i $ is the object-language expression of ``considering it possible" modality we introduced early on. With this in hand, we are able to define the higher-order notions that we will need below: 
 
 $r^0( | p) = _i A R_i(|p)$. Given $r^k (|p)$, we define $r^k+1( | p)$ as $_i A R_i(r^k(|p) | p)$, and $r^n ( | p)$ as $r^k( |p)$, for all $k $.
 Similarly, $ K^0_i = K_i $, and $ K^k+1_i $ as $ K_i K^k_j $ for $i j$, and $ K^n_i $ as $ K^k_i $ for all $n$.
 

 An epistemic-plausibility frame $$, given our set of agents $A$ is a tuple $ W, _i _i A$ where $W$ is a set of states and each $_i$ is a preorder, i.e., reflexive and transitive relation on $W$. The strict relations $w <_i w'$ are defined as $w _i w'$ but not $w' _i w$. The *epistemic accessibility* relation $_i$ is defined as: $w _i w'$ iff either $w _i w'$ or $w' _i w$. We write $[w]_i$ for $ w' : w _i w' $. Given our set of propositional letters $Prop = [n]: n $, a *epistemic-plausibility model* $$ is an epistemic-plausibility frame $$ together with a valuation $V: Prop (W)$ such that $V() = W$. Given an epistemic-plausibility model $$, a *selection function* for $$ is any $f: (Prop W) W$.For the construction below we only need to define conditional reason to believe, and therefore selection functions, for the case where the condition is a propositional variable of our language. Hence the syntactic restriction on $R_i( |p)$ and the definition of the selection function taking only arguments in $Prop$ instead of the full language $$. 

 Let $$ be an epistemic-plausibility model and $f$ a selection function for it. Then we set: 
 
 $, w p$ iff $w V(p)$.
 $, w R_i(|p)$ iff $max__i(||p|| [f(p, w)]_i) ||||$.
 $, w K_i $ iff $[w]_i |||| $
 
where $|||| = w : , w $ and for any $X W$, $max__i(X)= w X : $ there is no $v X$ such that $w <_i v $.

 The truth conditions for the two modal operators are spelled out using the underlying plausibility orderings $_i$. This requires some explanation.

As their name suggests, the orderings $_i$ are typically interpreted in terms of doxastic plausibility: $w _i v$ is then meant to model the fact that $i$ considers $v$ at least as plausible as $w$. Here we slightly deviate from that standard interpretation. We take $w _i v$ to model the fact that $i$ *has a reason to believe* that $v$ is at least as plausible as $w$. We take these reasons to be subjective, conclusive and normative {{cite key="mcnaughton2018motivating" text="mcnaughton2018motivating"}}. 

The conditional reason-to-believe operators are then interpreted using a combination of this plausibility ordering and the selection function. Leaving the latter aside for a moment, the semantics above yields that an agent has a reason to believe $$ conditional on $p$ whenever $$ is true in all $p$ states (compatible with $i$'s total evidence) for which $i$ has a reason to believe are maximally plausible.

The truth conditions for both the conditional reason to believe and the knowledge operators are relativized to the agent's informational environment $[w]_i$ at any given state. This environment is, in turn, defined using the plausibility orderings $_i$: the equivalence relation $_i$ generated by the connected components of $_i$ {{cite key="baltag2008qualitative" text="baltag2008qualitative"}}. Philosophically, this gives the following interpretation. All states in $[w]_i$ are those that are not excluded for the reasons to believe that $i$ has at $w$. $[w]_i$ can thus be seen as capturing $i$'s total evidence at $w$ {{cite key="williamson1997knowledge" text="williamson1997knowledge"}}.

Returning to the selection functions, they are meant to capture $i$'s conditional reasons to believe $R_i( |p)$ both in cases where $i$'s total evidence rules out the truth of $p$, and in cases where $i$'s total evidence is consistent with $p$. We define a concrete selection function below, but we could also define them using general constraints that characterize minimal revisions {{cite key="stalnaker1996knowledge" text="stalnaker1996knowledge"}}. For example, one could require that if $f(, w) = w'$ then $, w' $, or that $f(, w) = w$ whenever $, w $. The selection function below satisfies the former, but not the latter.

 We are now ready to describe the main construction that fleshes out the philosophical argument presented in the previous section. We construct a specific epistemic plausibility model that fulfills three functions. First, it describes the actual situation of Roman and Columba, where both the fact that the mast is 300 cm tall, and thus larger than 100 cm, and the margins of errors, are public. Here we capture publicity by the fact that Roman and Columba have iterated higher-order reasons to believe these propositions. Second, the model captures the fact that they both entertain the relevant chains of ``Roman considers it possible that Columba considers it possible... that the mast is $k$ cm tall", even for $k$ smaller than 100. Finally, the model also captures the fact that Roman and Columba have the relevant reasons to believe that the first two conditions would hold, counterfactually, for any $k 300$. The construction accordingly proceeds in three steps corresponding to these three functions.

Let $Prop$ and $A$ be as above. Now take $k,m $. Intuitively, $k$ will be the `center' of the `butterfly', and $m$ the margin, with $k - m > 0$. Our goal is to define inductively a *butterfly centered on $k$* as an epistemic-plausibility model $_k$. We start with the base case. 

 **Step 1: Body of the butterfly.** The *body* $_k^0$ of the butterfly, illustrated in Figure , Left, is defined as:
 
 $W^0 = w_0, w_1, w_2, w_3, w_4 $.
 $w_0 >^0_ w_1$, $w_0 >^0_ w_2$, $w_0 >^0_ w_3$, $w_0 >^0_ w_4$ 
 $V^0(k) = w_0 , V^0(k-m) = w_1, w_3 , V^0(k+m) = w_2, w_4 $, $V^0() = W^0$, and $V^0([l]) = $ for all $l k, k-m, k+m$.
 

The world $w_0$ in the body of the butterfly centered on $k$ is called its *center*. The body of the butterfly models the shared environment, i.e. the reflexive common indicator $A$ in our philosophical argument, of Roman and Columba. As we shall see below, taking $k=300$ ensures that while both know that the mast is at most $300+m$ and at least $300 -m$ tall, they have an iterated reason to believe that it is 300 cm, that is, $r^n([300])$ holds and therefore also that the mast is larger than 100 cm. 

 **Step 2: The $k$-centered butterfly.**
Suppose $_k^n$ is defined. We call a state $w$ minimal in whenever there is no state $w'$ such that $w >_i w'$ for some agent $i$. Observe that if $w$ is minimal in $_k^n$ then there is a state $w'$ such that $w' >_i w$ for $i , $. It also holds that for each such minimal state $w$, it is never the case that there are states $w'$ and $w''$ such that $w' >_ w$ and $w'' >_ w$. In other words, a minimal state $w$ is connected to other states $w'$ by the relation of a unique agent $i , $. For that reason, we can label minimal states with that unique agent $i , $, and so call them $i$-terminating. $_k^n+1$ is then constructed as follows. For each $i$-terminating state $w$ in $_k^n$, we add two additional states $v$ and $v'$ to $W^n$, and extend the relations and the valuation $V^n$ as follows. 
 
 Add all pairs $w >^n+1_j v$ and $w >^n+1_j v'$, with $j i$, to the relevant .
 Extend the valuation $V^n$ with: $V^n+1([^n(w)+m)]) = v $, $V^n+1([^n(w)-m])) = v' $, $V^n()= W^n+1$.
 
 In this definition is the inverse of the valuation function $V^n$, giving us the number $k $ that is assigned to $w$ in $_k^n$. If , we only add $v$. $_k$, the butterfly centered on $k$, is then defined as $_n _k^n$. See Figure , Right.

The induction steps thus extend the butterfly with two ``wings", whose function is to capture the higher-order uncertainty of Roman and Columba. Indeed, as we shall also see below, moving along each of the paths starting at $k$ generates a chain of ``Roman/Columba considers it possible that Columba/Roman considers it possible... that the mast is $l$ cm", even for $l$ smaller than 100. 

 **Step 3: The butterfly flutter.** The last step is simply to put together the $k$-centered butterflies, for all $k $, to build a flutter. These copies will be used to define the conditional beliefs. A *butterfly flutter* $$ is the disjoint union $_k _k$ of the $k$-centered butterflies for all $k $, together with a selection function $f$. 

We can now define a selection function in detail as follows: For all $w$ and $[k] Prop$, $f([k], w)$ is the center of the $k$-centered butterfly in $$. For $$, we set $f(, w)$ to be the center of the $k$-centered butterfly for the unique $k$ such that $w V([k])$. Observe that by this construction all conditional and unconditional belief statements are evaluated at the center of a butterfly. Introducing a selection function as such allows us to evaluate within epistemic plausibility models reasons to believe a proposition $A$ that is consistent with considering $ A$ possible.

 **Key facts:** Take the butterfly flutter defined above, and $w$ be the center of the butterfly centered on $300$, and let $m$ be the margin of error. The following facts capture the key points of our philosophical argument. Their proofs are elementary, so for reason of space we only sketch them here. 

 Both agents know that the mast is $300 m$ cm tall: $, w K_ ([300 -m ] [300] [300+m])$, and similarly for $$. Argument: clear by construction. 
 Both agents have an unconditional reason to believe that the mast is $300$ cm tall: $, w R_ ([300])$, and similarly for $$. Argument: $[300]$ is true at $w$, by the definition of $f$, we have $f(,w)=w$, and $w$ is maximal in $[w]_$.
 Roman and Columba have iterated higher-order reasons to believe that the mast is $300 m$ cm tall: $, w r^n_ , ([300 -m ] [300] [300+m])$. This also means $, w r^n_ , ([> 100])$. Argument: We have already seen that $f(,w)=w$ and that $w$ is maximal in $[w]_$ and $[w]_$. So at every iteration of higher-order reasons to believe the only state considered is $w$ itself.
 Roman and Columba have the corresponding counterfactual, iterated higher-order reasons to believe that the mast is $k$ cm tall for any $k $: For $i , $, we have $, w r^n(R_j([k])|[k])$. Argument: This is ensured by modifying for $k$ the argument above for 300, together with the fact that $f(k, w)$ is the center of the relevant butterfly centered on $k$ in $$. 
 $[>100]$ is not common knowledge in the iterated sense, i.e., for all $l$ such that $300-(l.m) > 0$, there is $r$ such that $, w K_i K_j^r [300-(l.m)]$. Argument: recall that $v _i v'$ is defined as $v _i v'$ or $v' _i v$. That the fact holds can then be verified by following the uppermost paths to the left and the right of the center in Figure , assuming that $k=300$. 

Facts 1 to 5 together flesh out the philosophical argument that we developed in Section . They show that iterative higher-order reasons to believe that $[>100]$ is consistent, now in the precise, logical sense of the term, with, first, a failure of iterative common knowledge of that same proposition and, second, the relevant iterative, higher-order counterfactual reasons to believe that we described in Section . The fact that these counterfactual reasons to believe are consistent with $[>100]$ at $w$ shows that they do not detach.

## Conclusion

We have argued both philosophically and formally that understanding publicity in terms of Lewisian common knowledge allows one to give a satisfactory analysis of the Sailboat example. The crux of the philosophical argument is the fact that having a reason to believe in a proposition $A$ is consistent with considering it possible that $A$ is false. This allows Lewisian common knowledge of $[>100]$ to hold even when iterative common knowledge of that proposition fails. The formal construction in Section makes this intuition concrete by modeling, respectively, reasons to believe using plausibility orderings and knowledge using their connected components. 

We should emphasize that these arguments should not be read as criticism of, or proposal to ``replace" the iterative or fixed-point definitions of common knowledge with its Lewisian counterpart. These definitions have been extremely helpful in a number of areas, in particular for understanding the type of ``back-and-forth" reasoning underlying game-theoretical solution concepts {{cite key="perea2012epistemic" text="perea2012epistemic"}} {{cite key="sep-epistemic-game" text="sep-epistemic-game"}}. What the argument suggests is that Lewisian common knowledge is perhaps better suited than iterative common knowledge to capture precisely the pre-theoretical notion of publicity, and that this should be taken into account when analyzing concrete cases that involve the latter. Of course, there remain numerous other cases where this view should be put to test: e.g. the classical Byzantine generals example, the Halpern-Moses problem, the consecutive numbers example, or philosophical accounts of collective agency that rely on iterative common knowledge. Other logical framework could be used to represent those cases, for instance the ones developed in {{cite key="baltag2018some" text="baltag2018some"}} or in {{cite key="van2021wanted" text="van2021wanted"}} {{cite key="bilkova2024bisimulation" text="bilkova2024bisimulation"}} We leave those for future work, but conjecture that Lewisian common knowledge would prove illuminating in those cases too. 

## Acknowledgements

 The authors would like to thank the anonymous reviewers of TARK for helpful comments and suggestions, as well as the participants of the CELIA project meeting 2025. Financial support of the DFG-GACR project CELIA (RO 4548/13-1) is gratefully acknowledged.

## Bibliography

- {{cite key="Led2018uncommon" text="Led2018uncommon"}}  ().
- {{cite key="barwise1988three" text="barwise1988three"}}  ().
- {{cite key="Bar89" text="Bar89"}}  ().
- {{cite key="mccarthy1978model" text="mccarthy1978model"}}  ().
- {{cite key="geanakoplos1994common" text="geanakoplos1994common"}}  ().
- {{cite key="milgrom1981axiomatic" text="milgrom1981axiomatic"}}  ().
- {{cite key="clark1981definite" text="clark1981definite"}}  ().
- {{cite key="osborne1994course" text="osborne1994course"}}  ().
- {{cite key="gilbert1992social" text="gilbert1992social"}}  ().
- {{cite key="bratman2013shared" text="bratman2013shared"}}  ().
- {{cite key="blomberg2016common" text="blomberg2016common"}}  ().
- {{cite key="chwe2013rational" text="chwe2013rational"}}  ().
- {{cite key="paternotte2011being" text="paternotte2011being"}}  ().
- {{cite key="parikh2005logical" text="parikh2005logical"}}  ().
- {{cite key="Hal" text="Hal"}}  ().
- {{cite key="morris2014coordination" text="morris2014coordination"}}  ().
- {{cite key="gonczarowski2023common" text="gonczarowski2023common"}}  ().
- {{cite key="gilbert2007mutual" text="gilbert2007mutual"}}  ().
- {{cite key="williams2023publicity" text="williams2023publicity"}}  ().
- {{cite key="lewis1969convention" text="lewis1969convention"}}  ().
- {{cite key="Cub" text="Cub"}}  ().
- {{cite key="sillari2008common" text="sillari2008common"}}  ().
- {{cite key="vromen2023reasoning" text="vromen2023reasoning"}}  ().
- {{cite key="baltag2008qualitative" text="baltag2008qualitative"}}  ().
- {{cite key="van2011logical" text="van2011logical"}}  ().
- {{cite key="broome2005does" text="broome2005does"}}  ().
- {{cite key="alchourron1985logic" text="alchourron1985logic"}}  ().
- {{cite key="stalnaker1996knowledge" text="stalnaker1996knowledge"}}  ().
- {{cite key="halpern2001substantive" text="halpern2001substantive"}}  ().
- {{cite key="mcnaughton2018motivating" text="mcnaughton2018motivating"}}  ().
- {{cite key="jongh2009preference" text="jongh2009preference"}}  ().
- {{cite key="dietrich2013reason" text="dietrich2013reason"}}  ().
- {{cite key="williamson1997knowledge" text="williamson1997knowledge"}}  ().
- {{cite key="perea2012epistemic" text="perea2012epistemic"}}  ().
- {{cite key="sep-epistemic-game" text="sep-epistemic-game"}}  ().
- {{cite key="baltag2018some" text="baltag2018some"}}  ().
- {{cite key="van2021wanted" text="van2021wanted"}}  ().
- {{cite key="bilkova2024bisimulation" text="bilkova2024bisimulation"}}  ().
