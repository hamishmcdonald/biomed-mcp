---
title: "frog"
year: ""
doi: ""
source_format: "latex"
source_path: "levin_archive/papers/0000UnknownFrogLatex"
quality: "ok"
quality_reasons: ""
---

# frog

the EPSRC grant EP/L018896/1.

## Abstract

We study a system of simple random walks on $_d,n=(_d,n,_d,n)$, the 
 $d$-ary tree of depth $n$, known as the frog model. Initially there are Pois($$) particles at
each site, independently, with one additional particle planted at some vertex $$. Initially all particles are inactive,
except for the ones which are placed at $$. Active particles perform independent simple random walk on the tree of length $ t $, referred to as the particles' lifetime. When an active particle hits an inactive particle, the
latter becomes active. The model is often interpreted as a model for a spread of an epidemic. As such, it is natural to investigate whether the entire population is eventually infected, and if so, how quickly does this happen. Let $_t$ be the set of vertices which are visited by the process (with lifetime $t$). The susceptibility $(_d,n):= t:_t=_d,n $ is the minimal lifetime required for the process to visit all sites. The cover time $(_d,n)$ is the first time by which every vertex was visited at least once, when we take $t=$. We show that there exist absolute constants $c,C>0$ such that for all $d 2$ and all $ = _n >0$ which does not diverge nor vanish too rapidly as a function of $n$, with high probability $c (_d,n) /[n (n / )] C$ and $(_d,n) 3^4 |_d,n| $. 
 [.3cm]
 Keywords: frog model, epidemic spread, rumor spread, simple random walks,
cover times, susceptibility, trees.

## Introduction and results

 We study a system of random walks known
as the *frog model*. The frog model on infinite graphs has received much attention, e.g. {{cite key="telcs1999branching" text="telcs1999branching"}} {{cite key="alves2002phase" text="alves2002phase"}} {{cite key="alves2002shape" text="alves2002shape"}} {{cite key="popov2001frogs" text="popov2001frogs"}} {{cite key="hoffman" text="hoffman"}} {{cite key="hoffman2" text="hoffman2"}} {{cite key="01" text="01"}}. The aim of this paper is to launch the investigation of the model on finite graphs with an emphasis on finite trees. 

In this paper we study the model in the case that the underlying graph $=(,)$ is some finite connected simple undirected graph. More specifically, we focus mainly on the case that $$ is the finite $d$-ary tree of depth $n$, denoted by $_d,n=(_d,n,_d,n)$. We employ the convention that the root, which throughout is denoted by $$ has degree $d$ (while the rest of the non-leaf vertices are of degree $d+1$). As we soon explain in more detail, we study some natural parameters associated with the frog model on finite graphs, which are meaningless in the infinite setup.

 The frog model on $$ with density $$ can be described as
follows. Initially there are Pois($$) particles at
each vertex of $
 $, independently (where Pois($$) is the Poisson distribution with mean $$). A site of $ $ is singled out and called its *origin*, denoted by $$ (when $$ is a tree, we do not assume that the origin is the root of the tree $$). An additional particle, denoted by $w_$, is planted at $$. This is done in order to ensure that the process does not instantly die out. All
particles are inactive (sleeping) at time zero, except for those occupying the origin. Each active particle performs a
discrete-time simple random walk (SRW) of length $ $ (for some $ $) on the vertices of $ $ (i.e. at each step, it moves to a random neighbor of its current position, chosen from the uniform distribution over the neighbor set) after which it cannot become reactivated.
We refer to $$ as the particles' *lifetime*. Up to the time a particle dies (i.e. during the $$ steps of its walk), it activates all
sleeping particles it hits along its way. From the moment an
inactive particle is activated, it performs
the same dynamics over its lifetime $ $, independently of
everything else. We denote the corresponding probability measure by $_$. Note that there is no interaction between active particles, which
means that, once activated, each active particle moves independently of everything
else. 

We now define two natural parameters for the frog model on a finite graph $$.
Note that (in contrast to the setup in which $$ is infinite) $$ there exists a finite minimal lifetime $$ (which is a function of the initial configuration of the particles and the walks they pick) for which every vertex is visited by an active particle before the process ``dies out". We define this lifetime as the *susceptibility* $()$. Another interesting quantity is the *cover time* $()$, defined as the minimal time by which every vertex is visited by at least one active particle when $=$ (i.e. when particles never die). More explicit definitions of the susceptibility and the cover time are given in . 

The $A+B 2B$ family of models, often
motivated as models for the spread of a rumor or infection, are defined by the following rule: there are type $A$ and $B$ particles occupying a graph $G$, say with densities $_A,_B>0$. They perform independent either discrete-time SRWs with holding probabilities $p_A,p_B [0,1]$ or continuous-time SRWs with rates $r_A,r_B 0$ (possibly depending on the type). When a type $B$ particle collides with a type $A$ particle, the latter transforms into a type $B$ particle.
The frog model, whose name was coined in 1996 by
Rick Durrett, can be considered as a particular case of the above dynamics in which the type $A$ particles are immobile ($p_A=1$ or $r_A=0$). Keeping the aforementioned interpretation of the model in mind, the cover time and the susceptibility are indeed natural quantities. The former is roughly the minimal time by which all individuals are infected and the latter is the minimal lifetime $$ of an individual infected by a virus, sufficient for wiping out the entire population.
In this interpretation, the more likely $()$ is to be small, the more susceptible the population is.

 In a series of papers Kesten and Sidoravicius {{cite key="kesten2005spread" text="kesten2005spread"}} {{cite key="kesten2006" text="kesten2006"}} {{cite key="kesten2008shape" text="kesten2008shape"}} studied (in the continuous-time setup) the set of vertices visited by time $t$ by a type $B$ particle in the $A+B 2B$ process when the underlying graph is the $d$-dimensional Euclidean lattice , $r_A,r_B>0$ and initially there are $B$ particles only at the origin. In particular, they proved a shape theorem for this set when $r_A=r_B$ and $_A=_B $ {{cite key="kesten2008shape" text="kesten2008shape"}} (and derived bounds on its growth in the general case {{cite key="kesten2005spread" text="kesten2005spread"}}). An analogous shape theorem for the frog model on was
proven by Alves, Machado, and Popov in discrete-time {{cite key="alves2002shape" text="alves2002shape"}} {{cite key="alves3" text="alves3"}} and by Ram ' irez
and Sidoravicius in continuous-time {{cite key="RS" text="RS"}}.

 Most of the literature on the model is focused on the case that the underlying graph on which the particles perform their random walks is $
^d$ for some $d 1$, e.g. {{cite key="alves2002phase" text="alves2002phase"}} {{cite key="alves2002shape" text="alves2002shape"}} {{cite key="popov2001frogs" text="popov2001frogs"}} {{cite key="RS" text="RS"}} (in {{cite key="GS" text="GS"}} {{cite key="dobler" text="dobler"}} {{cite key="dobler2017recurrence" text="dobler2017recurrence"}} {{cite key="ghosh" text="ghosh"}} {{cite key="rosen" text="rosen"}} the case that the particles preform walks with a drift is considered). Beyond the Euclidean setup, there has been much interest in understanding the behavior of the model in the case that the underlying graph is a $d$-ary tree, either finite or infinite (we denote the infinite $d$-ary tree by $$). More specifically, Itai Benjamini asked about the cover time and susceptibility of $_d,n$ (see Problems and below) and about the existence of a phase transition for the model on $$, as the density of walkers varies. Until recently there was no progress in neither the finite nor infinite setups, which earned the problem its reputation as a hard problem. Finally, recently Hoffman, Johnson and Junge in a sequence of dramatic papers {{cite key="hoffman" text="hoffman"}} {{cite key="hoffman2" text="hoffman2"}} {{cite key="johnson" text="johnson"}} {{cite key="hoffman3" text="hoffman3"}} showed that the frog model on $$ indeed exhibits a phase transition as the initial state
becomes more saturated with particles. Namely, below a critical density of particles it is $$ transient, and above it is $$ recurrent. Johnson and Junge {{cite key="johnson" text="johnson"}} showed that the critical density grows linearly in $d$. We believe that the frog model should exhibit such a phase transition for all non-amenable graphs. See Conjecture .

Very recently, Hoffman et al. {{cite key="hoffman" text="hoffman"}} showed that for $ Cd^2$ the frog model on $$ is strongly recurrent (i.e. that the occupation measure of the origin at even times stochastically dominates some homogeneous Poisson process). As an application they proved sharp bounds (up to a constant factor) on $(_d,n) $ for $ Cd^2$. We discuss their results in more details later on. 

The purpose of this paper is to study the frog model on finite $d$-ary trees. We study two problems presented to us by I. Benjamini {{cite key="Benjaminipc" text="Benjaminipc"}} (see also ). In these two problems we seek an estimate which holds uniformly in the identity of the origin $$. 

Show that for every $d 2$ when $=1$ there exist some $C_d, >0$ such that [_n = 0. ]

 Show that for every $d 2$ and $>0$ there exists some $f_d,: $ satisfying thatWe write $o(1)$ for terms which vanish as $n $ (or some other index, which is clear from context). We write $f_n=o(g_n)$ or $f_n g_n$ if $f_n/g_n=o(1)$. We write $f_n=O(g_n)$ and $f_n g_n $ (and also $g_n=(f_n)$ and $g_n f_n$) if there exists a constant $C>0$ such that $|f_n| C |g_n|$ for all $n$. We write $f_n=(g_n)$ or $f_n g_n$ if $f_n=O(g_n)$ and $g_n=O(f_n)$. When we have a sequence of functions $f^(n): a_n,a_n+1,,b_n $ we often suppress the dependence on $n$ from the notation and write $f(i) =O(g_i) $ (similarly, $f(i) g_i$, etc.) to indicate that there exists some $C>0$ such that for all $n$ and $a_n i b_n$ we have that $f^(n)(i) C g_i $ (resp. $(1/C)g_i f^(n)(i) C g_i $). $f_d,(n)=o(n^)$ for every $>0$ such that [_n _[(_d,n) f_d, (|_d,n|) ] = 1. ]

Deterministically, $(_d,n) n $. Conversely, $(_d,n)$ can be bounded from above by the cover time of $_d,n $ by a single SRW, which Aldous {{cite key="aldouscover" text="aldouscover"}} showed is $ n^2d^n d $. To the best of the author's knowledge, the best previously known upper bound on $(_d,n)$ is exponential in $n$, i.e. polynomial in the volume of the tree, $|_d,n| $ (see e.g. the paragraph preceding Open Question 5 in {{cite key="hoffman2" text="hoffman2"}}). In light of the aforementioned phase transition it seems plausible that the answer to both Problem and may depend on $$. Our main result, Theorem , resolves Problem by determining for all fixed $>0$ the (``typical" w.r.t. $_$) value of $(_d,n)$ up to a constant factor. In particular, it asserts that $(_d,n)$ does not exhibit a phase transition w.r.t. $$. Theorem provides an affirmative answer
to Problem . All estimates in Theorems and hold uniformly in the identity of the origin $ $.

There exist some absolute constants $C,c>0$ such that for all $>0$ and $d 2$ [ _n _[c (_d,n)/(n n) C ] = 1. ]
In fact, as long as $ _n=o(n) $ and $_n d^-n n d $ we have that
 [ _n __n[ (_d,n) c _n _n] = 1. ]
Conversely, there exist some $c',C>0$ such that for all $d 2$, if $ d^-n n^2 d _n c' n $ then
 [ _n __n[ (_d,n) C _n _n] = 1. ] 

We believe that the condition that $_n c' n $ in the last equation can be weakened to the condition that $ _n =o( n)$. Only minor adaptations to the proof are necessary in order to weaken the condition that $_n d^-n n^2 d $ to $ _n d^-n n d$.

There exists some $C>0$ such that for all $_n d^-nn^2 d$ and $d 2$ [ _n __n[ (_d,n) Cn 1, _n _n 3^3 |_d,n| ] = 1. ] 

It follows from Theorem that if $ _n^-1,1 =O( |_d,n|) $ then $$ $ (_d,n) O( |_d,n|)$. 
 
It follows from the assertion of Theorem that $(_d,n) $ does not exhibit a phase transition w.r.t. $ $. This is in contrast with the aforementioned results in {{cite key="hoffman" text="hoffman"}} {{cite key="hoffman2" text="hoffman2"}} {{cite key="johnson" text="johnson"}} {{cite key="hoffman3" text="hoffman3"}} concerning $$. Observe that the constants in Theorems and are independent of $d$ (however the term $ |_d,n|$ in the exponent in Theorem obviously depends on $d$). This is somewhat surprising. To get the correct dependence (or more precisely, lack of dependence) on $d$ we obtain estimates on the transition probabilities $p^t(,) $ for SRW on $_d,n$ which are sharp up to a constant factor, uniformly in $t$ (see Appendix ; In particular, Corollary asserts that the $L_$ mixing time of the continuous-time SRW on $_d,n$ is $ d^n-1 d$, uniformly in $d$). We believe that these estimates are of self interest.
 
 In a previous version of this paper the author posed the following problem. 
 
 Show that for every $d 2$ there exist $_1(d) _2(d)$ and some $C_d,,c_d,,_d, >0$ such that (regardless of the identity of the origin $$) [ , > _2(d), _n _[(_d,n) C_d, n^ ] = 1. ]

 < _1(d), _n _[(_d,n) > c_d,2^n^_d ] = 1.

It was suggested in that older version of this paper that $_2(d)$ might correspond to a value below which the occupation measure (for the frog model on $$) converges to 0 pointwise, while above it, the joint distribution of the number of particles at each site converges to a non-trivial invariant measure. As mentioned earlier, the existence of a related phase transition was proved recently by Hoffman et al. {{cite key="hoffman3" text="hoffman3"}}. As an application, they showed that $$ $(_d,n) C_d^-1 n n $ for $ C_0d^2$, while $(_d,n) (c_d, )$ for $ d/100$, resolving Problem .We use $C,C',C_0,C_1,$ (resp. $,, c,c',c_0,c_1, $) to denote positive absolute constants which are sufficiently large (resp. small) to ensure that a certain inequality holds. Similarly, we use $C_d,C_,d$ (resp. $c_d,c_,d$) to refer to sufficiently large (resp. small) positive constants, whose value depends on the parameters appearing in subscript. Different appearances of the same constant at different places may refer to different numeric values. Note that by our Theorems and for all fixed $$ we have that $$ [ ^-1 n n (_d,n) (C ), ]
which by the results in {{cite key="hoffman3" text="hoffman3"}} is sharp up to a constant factor for $ > C_0d^2$ and up to the value of the constant in the exponent for $ d/100$. It is interesting to note that $ (_d,n) $ is ($$) of the same order for $=d/100 $ as it is for $ = (n,d) =e^- $.

The following theorem offers two general lower bounds on the susceptibility of a regular graph. The second is defined in terms of $P$, the transition kernel of SRW on the underlying graph $G=(V,E)$ (which is clear from context). 
We denote the $t$-steps transition probability from $u$ to $v$ by $p^t(u,v):=P^t(u,v)$. 

Let $L(n,):= n -4 n- ( ,1 ) $. For every finite regular simple graph $G=(V,E) $ and all $_|V|>0$ such that $ _|V|^-1 ( |V|)^5 |V| $ we have that

__|V|[_|V| (G) L(|V|,_|V|) ] 1, |V| .

Moreover, for all $ (0,1)$ and all $_|V| |V|^-/7 $ we have that

__|V|[(G) t__|V|,(G) ] 1, |V| ,

where $t_,(G):= s: _s (1-) |V| $ and
$_t:=_v _i=0^tp^i(v,v)$. 

Theorem seems to be especially useful when $G$ is vertex-transitive (Definition ; see Conjecture for more on this point). The bound offered by is sharp up to a constant factor in the cases that $G$ is either a $d$-dimensional torus ($d 1$) of side length $n$ or a regular expander {{cite key="frogs2" text="frogs2"}}.
Proposition gives a certain extension of which yields the lower bound on $(_d,n)$ in Theorem when $_n d^-(3-)n $ for some $ (0,3] $. 

Observe that the requirement $_|V|^-1 ( |V|)^5 |V|$ ensures that $L(|V|,_|V|) |V|$. Provided that $_|V| |V|^-o(1) $, we have that $L(|V|,_|V|) (1-o(1)) |V| $. 
We conjecture that (for a regular graph $G$) as long as $|V | _|V| $, if $f(n) 1$ then [__|V|[ _|V|(G) |V| -f(|V|) ] 1, |V| . ] 

The argument in the proof of Theorem is inspired from those of Theorems 2 and 4.4 in {{cite key="SN" text="SN"}}. It is possible to extend Theorem to the case that $G$ is non-regular. Adapting the argument from Theorem 4.3 in {{cite key="SN" text="SN"}} gives

 (0,1), c_>0, _[ (G) c_ |V| ] [-c'_ r_*^2|V|^] , 

where $r_*:=_u,v V (v) $. This is meaningful as long as $r_* |V|^-0.5$ for some $ >0$. We do not prove .The details involved in the translation of (1.2) in {{cite key="SN" text="SN"}} to above are similar to the ones involved in the translation of Theorems 2 and 4.4 in {{cite key="SN" text="SN"}} to Theorem above. 

We note that for every regular graph $G=(V,E)$ we have that $t_,0(G) C ^-2^2| V| $ (e.g. ), which is tight up to a constant factor as can be seen by considering the $n$-cycle, $_n $, for which $t_,1/2(_n) c ^-2^2| V| $. Theorem 1 in {{cite key="frogs2" text="frogs2"}} asserts that there exist $c_1,C_1>0$ such that $_n _[ c_1 ^2 (_n) /^2 n C_1]=1$, for all fixed $>0$ (see for more details on this point). We conjecture that the cycle is in some sense extremal (up to degree dependence). For further details see 3.3 in {{cite key="frogs2" text="frogs2"}}. 

Let $K_n$ be the complete graph on $n$ vertices. Let $(_n)_n $ be such that $_n _n n = $. Then

 (0,1), _n __n[(1-)_n^-1 n (K_n) (1+)_n^-1 n ]=1. 
Moreover, there exists some $C>1 $ such that for every $(_n)_n $ such that $ _n _n 2 $ 

 _n __n[ (K_n) C _n^-1 n ]=1,
 
while if $ _n _n 2 $ then 

 _n __n[ (K_n) C __n n ]=1.
 

In light of Theorem and Proposition , it follows that $K_n$ is the regular graph with asymptotically the smallest susceptibility. This is consistent with the fact that
 $K_n$ is the regular graph with asymptotically the smallest cover time {{cite key="feige" text="feige"}} and also the asymptotically smallest social connectivity time in the random walks social network model {{cite key="SN" text="SN"}} (see ).

Observe that the dependence of $(K_n)$ on $_n^-1$ is linear. As the number of particles is concentrated around $_n n$ (provided that $_n n 1 $) it follows from that the total number of steps performed by the particles when their lifetime is taken to be $(K_n)$, is roughly $n n$, the coupon collector time. 

### Organization of the paper

In we present an explicit construction of the frog model and give more detailed definitions of $(G)$ and $(G)$. In we present two key auxiliary results concerning SRW on $_d,n$, the $d$-ary tree of depth $n$. In - we prove Theorems -, respectively. In we prove our general lower bounds on the susceptibility (Theorem ). In we prove the lower bound on $(_d,n) $ from Theorem . In we analyze the model on the complete graph and prove Proposition . In we derive sharp heat kernel and hitting time estimates for SRW on $_d,n$, which are then used in order to prove the two key results from . 

### Related models and further questions

 

In {{cite key="SN" text="SN"}} Benjamini and the author study the following model for a social network, called the random walks social network model, or for short, the *SN model*. Given a graph $G=(V,E)$, consider Poisson($|V|$) walkers performing independent lazy simple random walks on $G$ simultaneously, where the initial position of each walker is chosen independently w.p. proportional to the degrees.
When two walkers visit the same vertex at the same time they are declared to be
acquainted. The social connectivity time, $(G)$, is defined as the first time by which there
is a path of acquaintances between every pair of walkers. The main result in {{cite key="SN" text="SN"}} is that when the maximal degree of $G$ is $d$, then $c |V| (G) C_d ^3 |V|$ $ $. Moreover, $(G)$ is determined up to a constant factor in the cases that $G$ is a regular expander or a $d$-dimensional torus ($d 1$) of side length $n$. 

Note that in the SN model all walkers are initially activated and we are not requiring the sequence of times at which some walkers met along a certain path of acquaintances to be non-decreasing. Hence one should expect the SN model to evolve much faster than the frog model, in a sense that (when $$ is fixed), for many graphs $[(G) ] [(G) ]$ (one reason is the fact that $(G) (G)$). We note that this fails when $G$ is either the complete graph, or a regular expander. In these cases both terms are of order $ |V|$ (the expander case is in fact quite involved).

However, in many examples, even when $[(G) ] [(G) ]$, it is still the case that $[(G) ]$ and $[(G) ]$ are of the same order, and several techniques from {{cite key="SN" text="SN"}} can be applied successfully to the frog model. Namely, the same technique used in {{cite key="SN" text="SN"}} to prove general lower bounds on $(G)$ are used in the proof of Theorem . Moreover, the analysis of the two models on expanders and on $d$-dimensional tori ($d 1$) are similar (in all of these cases $(G)$ and $(G)$ are $$ of the same order, {{cite key="frogs2" text="frogs2"}} {{cite key="SN" text="SN"}}).

In light of the above discussion the following conjecture is natural.
[Benjamini] There exist some $C_d,,>0$ such that for every sequence of finite connected graphs $G_n=(V_n,E_n)$ with $|V_n| $ we have that $_n _[(G_n) C_d, ^ |V_n| ]=1$.
 
We suspect that one can take above $=2$ and $C_,d=C ^-2d^2 $ for some absolute constant $C>0$. Moreover, we suspect that for regular or vertex-transitive $G$, one can even take above, respectively, $C_,d=C ^-2d$ or $C_,d=C ^-2$ for some absolute constant $C>0$ (cf. ). 

 

We say that a bijection $:V V$ is an automorphism
of a graph $G=(V,E)$ if $ u , v E $ iff $ (u) , (v) E$. A graph $G$ is said to be *vertex-transitive* if the action of its automorphisms group, $(G)$, on its vertices is transitive (i.e. $ (v): (G) =V $ for all $v$).

Let $G=(V,E)$ be a finite connected vertex-transitive graph.
Consider the cover time of $G$ by $m$ particles performing independent SRWs, each starting at a random initial position chosen from the uniform distribution on $V$ independently (where the cover time is defined as the first time by which every vertex is visited by at least one of the particles). Denote it by $_m $. Then as long as $ |V| 1 $ we have that [_[(G)] [_ |V| ] t_(G), ]
where $t_(G):= s:2s/_s ^-1 |V| $ and
$_t:=_v _i=0^tp^i(v,v)$. 

Finally, we conjecture that in the above setup $(G) $ is concentrated around its mean (i.e. for a sequence of finite connected vertex-transitive graphs of diverging sizes $G_n=(V_n,E_n)$ and $_n |V_n| $ $, for all $>0$ we have that $__n[|(G_n)__n[(G_n)] -1| ] 0 $ as $n $).

Recall that $_[(G)] t_(G) $ by Theorem (when $$ does not tend to 0 too rapidly). We note that under transitivity the inequality $_[(G)] [_2 |V| ] $ is fairly easy.

In the $A+B 2B$ model, even when $p_A<1$, one can consider the case in which the $B$ particles have lifetime $t$ and initially only the particles at some vertex $ $ are of type $B$ (where an additional $B$ particle is planted at $$). One can then define the susceptibility in an analogous manner, where the corresponding quantity is the minimal lifetime of a $B$ particle required so that every vertex is visited by a type $B$ particle. Alternatively, one can consider the minimal lifetime required so that all particles are transformed into part $B$ particles before the process dies out. We strongly believe that all of the results presented in this paper can be transferred into parallel results for the case $p_A<1$ (recall that $p_A=1$ is the frog model). Moreover, we also believe that the corresponding versions of Conjectures and are true also in the case of $p_A<1$.

In {{cite key="SN2" text="SN2"}} it is shown that the SN model on infinite graphs exhibits the following dichotomy. For transitive amenable graphs for every particle density a.s. every pair of particles eventually have a path of acquaintances between them. For non-amenable graphs of bounded degree there is always a (strictly positive) critical particle density above which the aforementioned behavior holds a.s. and below which it a.s. fails.

Let $G$ be a connected non-amenable graph of bounded degree. Then there exists some $_>0$ such that for all $ > _$ (resp. $< _ $) the frog model on $G$ is $_$ a.s. recurrent (resp. transient). 
 

### Notation

Let $G=(V,E)$ be some finite graph. For SRW on a graph $G$, the *hitting time* of a set $A V$ is $T_A:= t 0 :X_t A $. Similarly, $T_A^+:= t 1 : X_t A $. When $A= x $ is a singleton, we instead write $T_x$ and $T_x^+$. Let $P$ be the transition kernel of SRW on $G$. We denote by $p^t(u,v):=P^t(u,v)$ the $t$-steps transition probability from $u$ to $v$. We denote by $_u$ the law of the entire walk, started from vertex $u $. We denote the stationary distribution by $$. The same definitions apply when we consider an arbitrary Markov chain on a finite or countable state space, rather than SRW.
 

Consider the frog model on $G=(V,E)$ with particle density $$ and lifetime $$. We denote the collection of vertices which are visited by an active particle before the process corresponding to lifetime $$ dies out by $_$. Denote the collection of particles whose initial position belongs to a set $U V $ (resp. is $v V$) by $_U$ (resp. $_v$). Then $(|_v|-1_v = )_v:v V $ are i.i.d. $()$. Denote the collection of all particles by $=(V)$. Denote the range of the length $$ walk picked (in the sense of ) by a particle $w$ by $_(w)$. We denote the union of the ranges of the length $$ walks picked by the particles belonging to some set of particles $ $ by $_() $. Denote the union of the ranges of the length $$ walks picked by the particles whose initial positions lie in $U V $ (resp. is $v$) by $_(U):=_( _U)$ (resp. $_(v):=_( _v)$). For every event $A$ we denote its complement by $A^c$. 

The distance $ (x,y)$ between vertices $ x
$ and $ y $ is the number of edges along a shortest path from $ x $ to $ y $. Vertices
are said to be neighbors if they belong to a common edge. We denote $[k]:= 1,2,,k $ and $]k[:= 0,1,,k $. We denote the cardinality of a set $A$ by $|A|$. By abuse of notation, for a finite tree $=(V,E)$ we write $||$ and $v $ instead of $|V|$ and $v V$, respectively. 
We write *w.p.* as a shorthand for ``with probability".

 We denote the $d$-ary tree of depth $n$ by $_d,n=(_d,n,_d,n)$ (when $d$ and $n$ are clear from context we write $(,)$). We denote its root by $$. Denote by $_i$ the $i$th level of the tree and the leaf set by $$. For $x _d,n$ we denote the distance of $x$ from the root and from the leaf set, respectively, by [|x|:=(x,) (i.e. $x _|x|$) | x |:=n-|x|=(x,). ] 
The root induces the following partial order, $$, on $_d,n$.
We write $x y$ if the (unique) path from $y$ to the root goes through $x$. If $x y$ we say that $x$ is the $(x,y)$th *ancestor* of $y$. If $x y$ and $(x,y)=1$, we say that $x$ is the *parent* of $y$. We denote the $i$th ancestor of a vertex $x$ by $ $. For $x,y _d,n$ we denote by $x y $ their first common ancestor (the vertex $z$ such that $z x$, $z y$ and $|z|$ is maximal). The *induced tree* at $x $, denoted by $_x$, is the induced tree on the set of $ y:x y $. For $x _d,n$ and $| _x| t |_d,n| $ we denote by $_x(t)$ the smallest induced tree $_y $ such that $y x$ and $|_y| t$. Note that $_x(t) $ is uniquely defined! 
We reserve the term ``induced tree" for trees of the form $_x$ as these are the only type of subtrees we shall consider.
 

Apart from $_d,n$ we also consider some of its induced trees and the infinite $d$-regular tree $:=(V(),E()) $. When referring to some tree $$ other than $_d,n$, we write $_i()$ and $()$ for the $i$th level and the leaf set of $ $, respectively. We denote the law of SRW on a tree $$ (other than $_d,n$) started from vertex $v $ by $_v^$ and similarly, denote the transition probabilities of such a walk by $P_^t(,) $. 

## A formal construction of the model

In this section we present a formal construction of the frog model. In particular the susceptibility and cover time are defined explicitly in . Also, in what comes we shall frequently refer to ``the walk picked by a certain particle". This notion is explained in the below construction. We also recall the notion of Poisson thinning, which is used repeatedly throughout the paper.

Clearly, in order for the susceptibility to be a random variable, the probability space should support the model simultaneously for all particle lifetimes. In order to establish the fact that the laws of $()$ and $() $ are stochastically decreasing in $$,
 below we show that it can be taken to support the model simultaneously also for all particle densities. As this is a fairly standard construction, most readers may wish to skim this subsection. 

 We denote the set of $()$ (or $1+()$ for the origin) frogs occupying vertex $v$ at time 0 by $_v= w_1^v, w_|_v|^v $. We can assume that at time 0 there are infinitely many particles occupying each site $v$, $_v:= w_i^v:i $ (where $w_i^v$ is referred to as the $i$-th particle at $v$), but only the first $|_v|$ of them are actually involved in the dynamics of the model. We may think of each particle $w_i^v _v $ as first *picking* an infinite SRW $(S_t^v,i)_t _+$ according to $_v$ and only in the case that $i |_v| $ and $v $ is visited by some active particle, say at time $s$ (for the first time), does $w_i^v$ actually performs the first $$ steps of the SRW it picked (i.e. its position at time $s+t$ is $S_t^v,i$ for all $t ] [$). 

Let $G=(V,E)$ be a graph. A *walk* of length $k$ in $G$ is a sequence of $k+1$ vertices $(v_0,v_1,,v_k)$ such that for all $0 i <k$ or $ v_i , v_i+1 E $. Let $_k$ be the collection of all walks of length $k$ in $G$. We say that $w_i^v _v$ *picked* the path $=(_0,,_k) _k$ if $S_t^i,v=_t $ for all $t ]k[ $. For each $ _k $ let $X_$ denote the number of particles in $__0 $, other than the particle planted at the origin, which picked the walk $$. For a walk $=(_0,,_k) _k$ for some $k 1$, we denote $p():=_i=0^k-1P(_i,_i+1) $. By Poisson thinning, we have that for every fixed $k$, the joint distribution of $(X_ )_ _k$ (under $_$) is that of independent Poisson random variables with $_[X_]= p()$ for all $ _k$. 

 

 
 Consider a collection $((M_v(s))_s 0)_v $ of homogeneous Poisson processes on $_+$ with rate $1$ and a collection of simple random walks on $ $, $ (S^v,i_t)_t _+:v , i $, where for all $i $ and $x$, the walk picked by the $i$th particle in $_x$ is $ (S^x,i_t)_t _+$. We take the walks and the Poisson processes to be jointly independent. We take $|_u^| :=M_u()+1_u=$, where $_u^$ denotes the set of particles involved in the dynamics, whose initial position is $u$, when the density is taken to be $$. We take $_u^$ to be the collection of the first $|_u^|$ particles in $_u$. When clear from context, we omit the superscript $$ and write $_u$. From this construction it is clear that the laws of $()$ and $() $ are stochastically decreasing in $$ (since if $ < ' $, then for all $u$ we have that $ _u^ _u^' $).
 

 For $ x,y () $ such that $ x y $ and $ $ let

 _(x,y) := j : S_j^x,i = y i |_x| (where $ = $). The *activation time* of $x$ (and also of $_x$) w.r.t. lifetime $$ is 

_(x) := _(x_0,x_1)++_(x_m-1,x_m) ,

where the infimum is taken over all finite sequences $x_0=, x_1,
, x_m-1,x_m=x$ such that $ x_i () $ for all $i$. The event
$_(x)=$ is precisely the event that (for lifetime $$) site $x$ is never visited by an
active particle, while when finite, $_(x)$ is the first time at which vertex $x$ is visited by an active particle (for lifetime $$). The *cover time* and *susceptibility* of $$ can be defined as

():=_v _(v) ():= :_v _(v)< . 

## Key auxiliary results concerning SRW on $d$-ary trees

In this section we state two key auxiliary results concerning SRW on $_d,n $. Recall that $ |y |$ is the distance of $y$ from the leaf set $$. Recall that $x y$ is the common ancestor of $x$ and $y$ which is closest to $$. Recall that for a tree $$ its leaf set is denoted by $()$. Recall that $_x(m)$ the smallest induced tree $_y $ such that $y x$ and $|_y| m$. Observe that if $ |y | k $ then $_y(d^k)$ is of depth $k$.

Part (i) of the following proposition assets that for every set $A$ of size at least $ (d^k) $ which is a subset of the leaf set of some fixed induced subtree (of $_d,n$) of depth $k n $, the probability that a walk of length $t [d^k-1,d^k] $ with initial state inside this subtree will terminate at this induced subtree and will visit $ ( t/_d (dt)) $ vertices of $A$ is bounded from below uniformly in $k,t,A$ and in the initial position of the walk inside the induced subtree.

 Let $R_t:= X_i : 0 i t $. Let $k n$. Let $t [d^k-1,d^k]$. Denote [g(t):= t/_d (dt). ] There exist $c,c_0,c'>0$ such that the following hold for all $d 2$ and $n M$.

 
 

For every $ (0,1)$, $y _d,n$, $t [d^k-1,d^k] $ such that [d^ |y |-1+8 |y | t d^n ] and $A (_y(d^k))$ of size $|A| d^k $, for all $z _y$ we have that

 
& _z[|R_t A |>c' g(t) X_t _y(t) ] c^2.

 

Let $k i n $ and $x,y _n-i$ be such that $32 |x y | d^k$. Let $t [32 |x y |,d^k]$. Let $_y,k^1,,_y,k^d^i-k $ be the collection of all induced subtrees of $_y$ of depth $k$. Then for all $z _x$ we have that 

 
 
& _z[_ [d^i-k] |R_t _y,k^ |> c'g(t) X_t _y ] c_0td^2 |x y |- |y |-1.

 

In the following remark we present a minor variant of the previous proposition which is needed for the proof of Theorem . We omit its proof to avoid repetitions. 

Only minor adaptations to the proofs of and are needed in order to show that in the setup of
 [_z[|R_t A |>c' g(t) X_i _y(d^k) i t ] c^2 ]
and in the setup of if $ u $ is the parent of $x y$ then
 [_z[_ [d^i-k] |R_t _y,k^ |> c'g(t) X_t _y T_ u>t ] c_0td^2 |x y |- |y |-1. ] 

We make two comments concerning Proposition which may assist the reader.

In the setup of (i), by Lemma and the fact that $d^k-1 t d^k $ we have that $_z[X_t _y(d^k)] 1$. It is intuitively clear that $|R_t A |$ and $1_X_t _y(d^k) $ are positively correlated (this is established in the proof of Proposition ). Hence if $E$ is the event that $|R_t A |>c' g(t)$ and $D$ is the event that the walk reached the root of $_y(d^k)$ and afterwards reached its leaf set by time $4t$ then by Lemma $ _z[ D ] 1 $ and [_z[E X_t _y(d^k) ] _z[E ] _z[E D ] _z[E D ]. ] This shows that w.l.o.g. we can assume that at time 0 the initial distribution is the uniform distribution over the leaf set of $_y(d^k)$ (since on $D$, once the leaf set of $_y(d^k)$ is hit after its root is visited, the walk has the uniform distribution on the leaf set of $_y(d^k)$, and at least $t/4$ remaining steps by time $t$). This means that the expected time the walk spends in $A$ by time $t$ is $ t d^k t $. Since the expected number of returns by time $t$ to each leaf that is visited by time $t$ (resp. $t-$) is by Lemma $ _d (dt)$ (resp. $ _d = _d (dt)$) it is not hard to deduce that $[|R_t A | ] t/_d(dt)$.

 To conclude the argument from this point we use the Paley-Zygmund
inequality together with the estimate $[|R_t |^2 ] ( [|R_t | ])^2 [t/_d(dt)]^2 $, where the first inequality holds by general considerations, while the estimate $[|R_t | ] t/_d (dt) $ is again derived from Lemma in a similar manner to the derivation of $[|R_t A | ] t/_d(dt)$. For the actual details see the proof of part (i). 

The term $td^- |x y |+1 $ in corresponds to the (order of the) probability that a walk starting from $x$ reaches $x y$ by time $t/4$, while the term $ d^- |x y |+ |y |$ corresponds to the (order of the) probability that starting from $x y$ a walk of length $ t/4$ will reach the leaf set of $_y$. Thus with probability $ td^- |x y |+1 d^- |x y |+ |y | $ the walk reaches the leaf set of $_y$ by time $t/2$. Thus follows from via the Markov property by noting that the restriction that $t d^k-1$ in is not needed when initially the walk starts from the uniform distribution on $(_y(d^k)) $ (nor when $=1$, i.e. $A=(_y(d^k))$).

The following corollary shall be central in the proofs of Theorems and . Its part (ii) asserts that for particle density $/2$ if the set of activated sites at time 0 contains at least a quarter of the leaf set and satisfies a certain spatial homogeneity condition, then the set of initially activated particles cover the entire graph in $s=s_n,:= C_1 $ steps $
$. The spatial homogeneity condition is that inside each of the $d^n-k $ induced subtrees of depth $k:= _d s $ (i.e. the induced subtrees whose roots belongs to $_n-k$) initially there are at least $d^k/4$ activated sites.

Part (ii) is used to argue in part (iii) that by splitting the particles into two independent sets of density $/2$, if the collection of vertices which are activated by the first set of particles satisfies the spatial homogeneity condition, we can use the second set of particles to activate the rest of the vertices. This is similar to a standard technique from percolation theory called sprinkling. 

Part (i) asserts that if inside an induced tree $_y$ of depth $k$ the set of activated vertices $B$ is of size at least $C_2 ^-1 |_d,n|$, then the collection of all leafs of $_y$ visited by a particle in $_B$ by time $s$ is of size at least $d^k/4 $ with probability at least $1-2|_d,n|^-4 $. In fact, part (i) asserts that this is the case even if we replace $_B$ by the particles in $_B$ whose length $s$ walk terminates at $_y$. 

There exist absolute constants $C_1,C_2 , C_3(d)>0 1$ such that the following hold for all $d 2 $ and $>0$. Let $o $. Denote $s=s_n:= C_1 $ and $k:= _d s $. Let $y=$ be the $k$th ancestor of $o$. Assume that $$ and $n$ are such that $1 s d^n$.

 Let $B (_y) $ be of size $|B| C_2 ^-1 |_d,n| $. At each $b B $ there are initially $( /2) $ (independently for different vertices) particles performing simultaneously independent SRWs of length $s$ on $_d,n$. Denote by $D$ the collection of leafs in $( _y) $ visited by at least one particle (from the aforementioned collection) whose length $t$ walk terminated inside $_y$. Then the probability that $|D| <d^k/4 $ is at most $2|_d,n|^-4 $, for all $n C_3(d)$. 

Let $m:=d^n-k$. Let be the collection of all induced subtrees (in $_d,n$) of depth $k$. For all $i [m]$ let $A_i (^i)$ be of size $|A_i| d^k/4$. Let $A=_i [m]A_i $. If at each $a A $ there are initially $( /2) $ (independently for different vertices) particles performing simultaneously independent SRWs of length $s $ on $_d,n$, then the probability that there is some leaf which is not visited by any of the walks is at most $|_d,n|^-4$. Let $_s$ be the set of activated vertices when the particle lifetime is $s$. In the notation of part (ii) let $ $ be the event that $|_s (^i)| d^k/4 $ for all $i [m]$. Then [_[(_d,n) > s ] _/2[^c ]+|_d,n|^-4. ]
 

Using Remark , only minor adjustments to the proof of part (i) of Corollary are required in order to show that its assertion remains valid if each particle is killed upon escaping the tree $_y$. 

If in part (i) of Corollary we make no assumption on $|B|$, then the same proof shows that for some $c>0$ the probability that $|D| < 4,_ds $ is at most $ c e^-c |B|$.

## Proof of Theorem 

Below we write $ $ instead of $_d,n$.
In this section we show that there exist some $C, c>0$ such that for all $d 2$, as long as $ _n c n $ and $_n d^n n^2 d $ we have that

_n __n[ (_d,n) C _n _n ] = 1.
 
 The proof of the existence of some $c>0$ such that $_n __n[ (_d,n) c _n _n] = 1$ for all $d 2$ and all $_n=o(n) $ such that $_n d^n n d $ 
is deferred to . 

Let $C_1>0$ be as in Corollary . As in Corollary let

s=s(n,):= C_1 k=k(n,,d):= _d s .

### Reducing to the case that the process starts at a leaf

The following lemma asserts that it suffices to consider the case that $ $ (where $$ is the initial position of $$). We note that is useful as long as $C_1 _n _n 16 n $, which is the case (provided that $C_1$ is taken to be sufficiently large) by our assumption that $_n < c n $.

Let $_^v$ be the distribution of the frog model when $=v$, where $$ is the initial position of the planted particle $$. Let $u=u_n $. Then for all $t(n,_n)$ 

_n _v _d,n __n^v[ (_d,n) t(n,_n) +8n ] _n __n^u[ (_d,n) t(n,_n) ]. 

*Proof.* For observe that $_v ^v[ 8n]=o(1)$ [__n^v[ (_d,n)> t(n,_n) +8n ] __n^u[ (_d,n)> t(n,_n) ] ] [+ ^v[ 8n]. ] 

### Notation, definitions and exposition of our proof strategy

 
Let $_s$ be the set of activated vertices when the particles' lifetime is $s$. As in part (iii) of Corollary let $ $ be the event that $|_s (^i)| d^k/4 $ for all $i [m]$. By part (iii) of Corollary to prove it suffices to show that $_/2[^c ]=o(1) $. Recall that the idea behind this reduction is that we may split the particles into two independent sets of density $/2$, with the planted particle belonging to the first set. If the event $$ happens w.r.t. the first set of particles, then by part (ii) of Corollary the particles from the second set of particles, whose initial positions are the ones activated by the first set of particles, will together activate the rest of the vertices. For notational convenience we shall show that $_[^c ]=o(1) $ (ignoring the $1/2$ term). As the theorem is proved for a large range of $$ there is no loss in replacing $/2$ by $$. 
 
 
 
Let be the collection of all $m=d^n-k $ induced subtrees (in $_d,n$) of depth $k$. We denote the root of by $x_i _n-k $ (i.e. ). We label the trees from right to left ( being the rightmost). 

Recall that by Lemma we may assume that $ $ (i.e. that the initial position of $$ is a leaf). By symmetry we may further assume that $ ( ^1)$. Let $z_0=x_1$ be the root of , i.e. $_z_0=^1$. Denote the $i$th ancestor of $z_0$ by $z_i:= $ for all $i [n-k]$ (i.e. $z_1$ is the parent of $z_0$, $z_2$ is the parent of $z_1$, etc. and $z_n-k= $). Then $z_i _n-k-i$ and each of its children contains $d^i-1 $ trees from . We label the children of $z_i $ by $y_i^0,y_i^1,,y_i^d-1 $ so that $z_i-1=y_i^0$ and for all $i [n-k]$, $j ]d-1[$ and $jd^i-1 < (j+1)d^i-1 $.

 

We employ a recursive divide and conquer approach. Namely, we analyze the set of activated vertices of $_z_i$ for each $i [n-k]$ by exploiting the earlier analysis of $_z_i-1= _y_i^0$ and the fact that $_y_i^0 $ is isomorphic to $_y_i^j$ for all $j [d-1]$. To set up the recursion we first need a couple of definitions. We first recall some notation.

Recall that we denote the collection of particles whose initial position belongs to a set $U V $ (resp. is $v V$) by $_U$ (resp. $_v$). Recall that we denote the range of the length $$ walk picked (in the sense of ) by a particle $w$ by $_(w)$. Recall that we denote the union of the ranges of the length $$ walks picked by the particles belonging to some set of particles $ $ by $_() $. Denote the union of the ranges of the length $$ walks picked by the particles whose initial positions lie in $U V $ (resp. is $v$) by $_(U):=_( _U)$ (resp. $_(v):=_( _v)$). When $=s$, where $s$ is as in , we omit it from the subscript and write $(w),(),(U)$ and $(v) $. 

Let $B_i$ be the collection of leafs of which are activated before the process dies out, when the particles' lifetime is $s$. We say that is *conquered* if $|B_i| d^k/4$. We say that a tree $_x$ is *conquered* if the tree is conquered for all $i$ such that .
 
Observe that the event $ $ is the event that $_d,n$ is conquered. One difficulty that arises when attempting to set up the recursion is that possibly the tree $_z_i $ was conquered with the assistance of some particles which originally lie outside of $_z_i$. It seems possible to overcome this difficulty using Poisson thinning and the FKG inequality (namely, that functions which are non-decreasing w.r.t. the point configuration associated with a Poisson random measure are positively correlated). Instead, we define a refined notion of conquering a tree which avoids this complication. 

Before giving that definition we need the following two auxiliary definitions.

For $i [m]$ (where $m=d^n-k$) let $_i$ be the collection of all particles such that the length $s$ walk they picked ends at (where as above are all the induced subtrees of $_d,n$ of depth $k$). 

 Recall that $ |v | $ is the distance of $v$ from $$. Recall that $x y$ is the common ancestor of $x$ and $y$ which is closest to the leaf set. 

We say that a vertex $v ^j $ for some $j [m] $ is *good* for lifetime $s$ if
there exist a collection of sites $v_0 = ,v_1,,v_+1=v $ and a collection of particles $w_0 _v_0 ,w_1 _v_1,,w_ _v_$ (i.e. for all $i ] $v_0,,v_ $ all lie in the last $k$ levels of $_v $.
 For all $i []$ we have that $ |v_i v_i+i' |$ is non-decreasing w.r.t. $i' ] -i [$ and that also $ |v_i v_i-i' |$ is non-decreasing w.r.t. $i' ] i [$.

 For all $i ] [$ we have that $v_i+1 (w_i) $ (i.e. $v_i+1$ is visited by $w_i$). For all $i ] [$ unless $w_i=w_$ (which is possible only for $i=0$) $w_i _:^ _v _$. That is, for all $i ] [$ the length $s$ walk of $w_i $ ends at the last $k$ levels of $_v $. 

Observe that (iii) implies that all of the vertices $v_0 ,v_1,,v_+1 $ got activated. Conditions (i), (ii) and (iv) imply that this is done using particles from $ __v $ such that the length $s$ walk they picked begins and terminates in the last $k$ levels of $_v $. This avoids the aforementioned complication in setting up the recursion. 

We now define the notion of *internally conquering a tree* which is a key concept in our divide and conquer approach.

We say that (where $j [m]$) is *internally conquered* if the collection $ D^j $ of leafs of which are good for lifetime $s$ satisfies
 [|D^j | d^k/4. ]
We say that $_z_i$ is *internally conquered*, if is internally conquered for all $j [d^i] $ (i.e. all $d^i$ induced subtrees of depth $k$ which are subtrees of $_z_i$ are internally conquered).

The usefulness of the last two definitions is demonstrated by Lemma .

Loosely speaking, we now give a simple condition which ensures that a certain gets internally conquered w.p. at least $1-2||^-4$. In practice, we only use this estimate for . Let [r=r(n,):= C_2 ^-1 || , ] where $C_2$ is as in Corollary . We take $C_1$ from the definition of $s$ to be sufficiently large so that $c's/_d s>r$ (where $c'>0$ is as in part (ii) of Proposition ). 

For every $i [m]$, every set $D ^i $ such that $|D| r $ satisfies that [ |(_D _i) (^i) | d^k/4 ] w.p. at least $1-2| |^-4$, provided that $n$ is sufficiently large. 

This follows immediately from part (i) of Corollary .

### The base case

By replacing the particle density $$ by $/2$ we may assume that at time 0 there is a set $D ^1 $ of size at least $r$ which is activate.

Split the particles into two independent sets of the same density (with $$ belonging to the first set). It suffices to show that the dynamics corresponding only to the first set of particles satisfies that $$ at least $r$ vertices of are activated before this process dies out. As before, instead of showing this for particle density $/2$ we show this for density $$.

 First expose $(w_) ^1 $. By Lemma $|(w_) ^1| $ $$. We now expose $(_(w_) ^1 _1) $. Denote $U_1:=(w_) (_(w_) ^1 _1) $. Conditioned on $|(w_) ^1|> $, by Remark we get that $$ $|U_1| r$.
 

Assume that initially there is a set $D ^1 $ of size at least $r$ which is activate. Then
the probability that does not get internally conquered is at most $2| |^-4$.

This follows at once from Lemma .

$$ $|(w_) ^1| $.
 

By $$ $ $ does not reach level $n-k $ by time $s^3/4$ (or any other time which is $o(s)$), where as above $k= _d s $. Thus by a straightforward coupling argument it suffices to show that the size of the range of SRW by time $s^3/4$ on $_d,k$ is $$ at least $$. The claim now follows by applying with $n=k $ and $t=s^3/4$. 

 

Let $(X_t)_t=0^$ be a SRW on some graph $G$. Let $R(t)= X_i:i [t] $ be the range of its first $t$ steps. Then for all $s,t', $ and $x V$ we have 

_x[|R(st')| ] (_v V _x[|R(t')| ])^s.

In particular, for $G=_d,n$ we have that for all $x _d,n$ and all $t d^n-1 $ that

_x[|R(t)| t^2/3 ] (-c_0t^1/4).

For apply the Markov property $s-1$ times at times $it'$ for $i [s-1]$. Equation follows from by picking $s= t^1/4 $, $t'= t^3/4 $ and noting that by the results from we have that $ _x _d,n _x[|R( t^3/4 )| t^2/3 ] $ is bounded away from 1, uniformly in $t$. 

### The recursion step

We are now in the position to start the recursion.

Let $D^$ be as in Definition . Consider the case that initially the set of activated vertices is $U_1 ^1 $ and $|U_1 | r$. Let $p_j=p_j(n,d,)$ be the probability that for all $i ]j[ $ we have that $_z_i$ is not internally conquered.
Then for all $0 j <n-k$ we have that
 [p_j+1 d p_j +(d-1)||^-4. ] 

Before proving Proposition we explain how it implies the assertion that $_[^c ]=o(1)$. Indeed, by Lemma we have that $p_0 2| |^-4 $. It follows by induction that $p_j 2 | |^-4 _i=1^j+1d^i$ and thus $p_n-k | |^-3 $. Finally, using Lemma we may indeed assume that initially the collection of activated vertices is some set $U_1 ^1 $ such that $|U_1 | r$.

Before proving Proposition we need the following definition.

For $i [m]$ let [_i:= w _i : |(w) ^i | c's/ _d s , ] be the collection of all particles in $_i$ such that the intersection of the range of their length $s$ walks with is of size at least $c' s/ _d s$, where $c'>0$ is as in part (ii) of Corollary .

*Proof of Proposition 
Let $i [n-k]$ and $D ( _z_i-1)$ be so that [|D | d^k4| :^ _z_i-1 |=d^k+i-14 . ] Let $j [d-1]$. Let $_D,y_i^j:=|_D (_:^ _y_i^j _ )| $ be the number of particles whose initial position is in $D$ which picked a length $s$ walk ending at one of the trees , whose range contains at least $c's/_d s r$ vertices of . Recall that we may choose $C_1$ from the definition of $s$ so that $c's/_d s r$. By part (ii) of Proposition (which is applicable, provided that $ c$ and $C_1$ are chosen so that $s 32 n$), provided that $C_1$ is taken to be sufficiently large and that $n$ is sufficiently large, we have that $_D,y_i^j $ has a Poisson distribution whose mean is at least 

 |D| ( c_0 sd^-(i+k+1)) c_0 d^-2 s 4 || 

 (for some $ c_0,c_0>0$, where in the last inequality we have used the assumption that $ c n $ and hence $ s n ( n/) n $), and so we have that 

_[_D,y_i^j=0] ||^-4.
 
 Let $D^$ be as in Definition . Denote the set of leafs of $_z_i$ which are good for lifetime $s$ by [G_i:=_:^ _z_i D^. ]

The set $G_j
$ is independent of the walks picked by the particles in $_ _z_j $ and also of the particles in $_ _z_j $ whose length $s$ walk terminates outside $_z_j$.

 Note that $G_j $ is a random set which is measurable w.r.t. the $$-algebra generated by $(w_) $ and $(__:^ _z_j ^ (_:^ _z_j _ ) )$. Using this, the lemma follows from Poisson thinning. 

We condition on the event that $_z_j$ is internally conquered.
Conditioned on the identity of $G_j$ being a certain (fixed) set of size at least $d^k4| :^ _z_j | $ (as implied by $_z_j$ getting internally conquered), it follows from together with a union bound that w.p. at least $1-(d-1)||^-4$, for all $ [d-1]$ there is some such that $_G_j _a_ $ is non-empty. 

By the definition of the $_i$'s and the choice of constants (used to argue that $c's/ _d s r$), if this occurs for $ _y_j+1^ $ for some $ [d-1] $, then there is some which contains at least $r$ sites which are good for lifetime $s$. By Lemma this is precisely what is needed in order to apply the recursion, as the tree $_y_j+1^$ is isomorphic to $_y_j+1^0=_z_j$ and on the aforementioned event, there is some induced subtree of $_y_j+1^$ of depth $k$ that has at least $r$ vertices which are activated using particles from $__z_j $.We need to have at some induced subtree of $_y_j+1^$ of depth $k$ at least $r$ vertices which are activated, as this is part of the assumption we had for the case $j=0$ in the statement of Proposition . 

Applying the recursion on each of the $d-1$ trees $_y_j+1^$ (where $ [d-1]$) we get that the conditional probability of $_z_j+1 $ not getting internally conquered (conditioned on $_z_j $ getting internally conquered) is by a union bound at most $(d-1)||^-4+(d-1)p_j$. This concludes the proof. 

 

## Proof of Theorem 

We employ some of the definitions and notation from the proof of Theorem . As opposed to the proof of Theorem , here we consider walks of increasing lengths. Recall that for $x _d,n$ and $| _x| t |_d,n| $ we denote by $_x(t)$ the smallest induced tree $_y $ such that $y x$ and $|_y| t$.
Let $s:= C_1 ,k:= _d s ,m:=d^n-k,r:= C_2 ^-1 || ,$ and $z_0,,z_n-k=, (y_i^j)_i [n-k],j ]d-1[ $ be as in the proof of Theorem .
 

 As in the proof of Theorem , we may assume that $ ( ^1) $ (using an analog of for the cover time instead of the susceptibility; Namely, using the fact that $$ hits the leaf set by time $8n$ $$). We say that a tree (where $i [m]$) is *conquered by time* $t$ if at least $d^k/4$ of its leafs are activated by time $t$. Here and throughout this section, time is measured w.r.t. the entire process, not w.r.t. a walk of a particular particle. We say that a tree $_x$ is *conquered by time* $t$ if is conquered by time $t$ for all $i$ such that . 

Similarly to the proof of Theorem , the cover time is the time at which the last leaf is activated.
 Much like in the proof of Theorem , using part (ii) of Corollary it suffices to analyze the time it takes to conquer $_d,n$. Like in the proof of Theorem , the idea behind this is that we can split the particles into two independent sets of equal density, use the first set to conquer $_d,n$ and then use the second set to activate the rest of the leafs. Again, for the sake of notational convenience we still refer to the particle density as $$ rather than $/2$. 

We consider in the proof below a modified dynamics. As in the proof of Theorem , we may assume that at time 0 there is a set $D ^1 $ of size at least $r$ which is activated.

Below $(s_i)_i=0^_*$ will be an increasing sequence of sizes (of some induced trees) while $(t_i)_i=0^_*$ will be an increasing sequence of times ($_*$ shall be defined shortly). Let $s_0:=s $ and $t_0:=2s $. We define recursively [t_:=t_03^ s_+1:= s_ t_ Md^4 || , || = s_ C_13^ (n/ ) Md^4 d , || , ] for some constant $M>0$ to be determined later. By monotonicity w.r.t. the particle density it suffices to prove the theorem in the case that $ _n c n$. Observe that (provided that $n$ is sufficiently large) for all $$ we have, 

s_ 3^ _i=1^i 3^8 ^2 .

To see this, observe that for all $1 < _* $ we have that [_3 s_=_3 s_-1+2+2 _3 ( c_2(d) (n/ ) ) _3 s_-1+2. ]
(where the last inequality holds for sufficiently large $n$).
Denote $_*:= :s_:=|| $. Note that $8 _*^2 _3 || $ and so $_* 3 $. Consequently [t__* t_0 3^3 . ] 

 We consider
the dynamics in which for all $i ]_*-1 [ $, once an activated particle leaves $_(s_i )$ before time $t_i$, it is frozen up to time $t_i$, at which time it continues its walk. We may think of the (infinite) walk picked by each particle in the aforementioned *frozen model* as the same one it picks in the original model, but in the frozen model, the walk is delayed in the case the particle leaves $_(s_i )$ before time $t_i$ for some $i$. Note that (in the aforementioned coupling) the cover time for the frozen frog model
 is at least as large as the cover time of the original model. 

Assuming that at time 0 there is a set $D ^1 $ of size at least $r$ which is activated, for all $0 i _* $ let $_i $ be the probability that the frozen frog model does not satisfy conditions (1) and (2) below. 

 For every the set of leafs of which were activated by time $t_i$ is of size at least $d^k/4$.

For every the collection of particles whose initial position belongs to the set of leafs of which were activated by time $t_i$ is of size at least $ d^k/8$.

 Denote the event that (1) and (2) hold (for $i$) by $A_i$. Since $t__* t_0 3^3 $ it suffices to show that $__*=o(1) $ in order to deduce that $$ $_d,n$ is conquered by time $t_0 3^3 $. 

Denote the depth of $_(s_i ) $ by $_i $.
We will prove the following recursion 

_i+1 d^_i+1-_i(||^-4+_i). 

For the induction basis we argue that (possibly by increasing the constant $C_1$ if necessary)

_0 2||^-4. 

This follows from the analysis in from the proof of Theorem together with Remark .Here we use the fact that for each single particle, the additional requirement of not escaping $_(s_0)$ by time $t_0$ (or doing so only after activating at least $c' s/_ds$ leafs of $_(s_0)$) changes all relevant probabilities regarding that particle only by a constant factor. 

Combining with we get that $__* 1/| |$ which concludes the proof. We now prove
 . 

We condition on the event $A_j$ and bound from above the probability $_[A_j+1^c A_j ] $. To conclude the induction step it suffices to show that 

_[A_j+1^c A_j ] (d^_j+1-_j -1) [||^-4+_j] .
 

On the event $A_j$, at time $t_j$ there are at least $c_0' |_(s_j ) | $ activated particles which are either inside $_(s_j) $ or at the parent of the root of $_(s_j) $ (these are the particles which are unfrozen at time $t_j$). Consider the collection of $d^_j+1-_j ( t_M d^4 ||)^1/2$ induced subtrees of $_(s_j+1)$ of size $|_(s_j)| $. Denote them by $_j+1^0=_(s_j),_j+1^1,,_j+1^d^_j+1-_j-1 $. Using the definition of $s_j+1$ and part (ii) of Proposition in conjunction with Remark , for each $ [d^_j+1-_j-1]$, the probability of each single activated particles at time $t_j$ (out of the $ c_0' |_(s_j ) |$ activated particles at that time, conditioned on $A_j$) of visiting at least $r $ distinct vertices of at least one by time $2t_j$ (without escaping $_(s_j+1) $ before doing so) is at leastThe applicability of part (ii) of Proposition follows from the assumption that $ c n$ and so $t_ 32 n$ for all $$, provided that $C_1$ is sufficiently large). [ c_0t_jd^-2_j+1+_j+1 c_0t_jd|_(s_j)||_(s_j+1)|^-2 c_0M ^-1 ||/|_(s_j)|, ] 
where the second inequality follows from the definition of $s_j$.

Pick $M$ so that $(c_0' |_(s_j ) |) ( c_0M ^-1 ||/|_(s_j)|) 32 || $. By Chernoff's bound, it follows that on the event $A_j$, for each $ [d^_j+1-_j-1]$ the probability that there is at least one activated particle at time $t_j$ that visits at least $r $ distinct vertices of at least one by time $2t_j$ is at least $1-||^-4$. As there are $t_j$ time units between time $2t_j$ and $t_j+1=3t_j$ this allows one to perform the recursion step. 

The proof of is concluded similarly to the proof of Theorem by a union bound over all $_j+1^1,,_j+1^d^_j+1-_j-1 $, using the aforementioned estimate obtained from the application of Chernoff's bound and using the recursion for $i=j$ on each of these $d^_j+1-_j-1 $ trees.

## Lower bounds on the susceptibility

The approach taken here is borrowed from {{cite key="SN" text="SN"}}. We start with some notation and auxiliary calculations.
Fix some graph $G=(V,E)$. Consider the frog model on $G$ with parameter $$. Let $A V$. Denote
 [e_u,v(s):=_i=0^sp^i(u,v) m_A(s):=_u Ae_u,u(s). ]
Let $Y_a(t)$ be the number of particles not occupying $a$ at time 0, other than the planted particle $w_ $, which visit vertex $a$ by time $t$, if at time 0 all of the vertices are activated. In the notation of , if the index of the planted walker at $$ is 1, then [Y_a(t):=| (i,v) (V a ) : i |_v| a S_j^v,i: j [t] ,(i,v) (1,) |. ] Let $F_t $ be the collection of vertices visited by $$ by time $t$. Clearly $|F_t| t+1 $. Let $Z_a(t):=1_Y_a(t)=0$. Observe that 
 [(G) > t:_v V F_t Z_v(t)>0 . ]

By Poisson thinning 

Y_a(t) (_a(t)), _a(t):= _v V a _v[T_a t], 
for all $a V$ and $t$. Note that if $G$ is regular then by reversibility $_v[T_a t] e_v,a(t)=e_a,v(t) $ for all $v$ and $t$ and hence

_a(t) = _v V a _v[T_a t] _v V a e_a,v(t) = [t+1-e_a,a(t)] t .
 
 When $G$ is regular we also have that $_v[T_a t] e_v,a(2t)e_a,a(t) e_v,a(2t)m_A(t) = e_a,v(2t)m_A(t) $ for all $a A ,v V$ and $t>0$.
Whence for all $a A$ and $t>0$

_a(t) m_A(t) _v V a e_a,v(2t) 2 t/m_A(t).

Similarly, for $G=_d,n$ for all $a A $ and $t>0$ by reversibility we have that
 

_v[T_a t] e_v,a(2t)e_a,a(t) e_a,v(2t)m_A(t), 

for all $v V$. 
Whence for $a A $ as in we have 

_a(t) 2 t/m_(t).

Consider the case that $G=(V,E)$ is a finite regular graph and $A V $ is arbitrary or that $G=_d,n $ and $A $. In the above notation, let [ Z_A(t):=_a A Z_a(t) Z_a(t):=1_Y_a(t)=0, ]
 [_t(A):= 2/m_A(t),1 p_A(t):=_a,b A:a b_a[T_b < t]. ]

 For every $a A $, $>0$ and $t $ we have that $_[Z_a(t)] e^- t _t(A)$. 
 For every $>0$ and $t $ we have that 

 [ _[Z_A(t) 2 _[Z_A(t)] ] _[Z_A(t)]+4(e^2 tp_A(t)-1). ]
 For every $s>0$ and $t $ there exists $B_s A $ such that 
 
 |B_s| 1+st^2 p_B_s(t) _a,b B_s:a be_a,b(t) < st.

In particular, 

_[Z_B_s(t)] e^ t _t(B_s(t)) (1+st^2) e^ t _t(A), 

_[Z_B_s(t) 2 _[Z_B_s(t)]] < _[Z_B_s(t)] +4(e^2/s-1).

For $_[Z_a(t)] e^- t _t(A)$ use -. Before proving part (2) we need an auxiliary calculation. Denote the collection of particles, other than $$, whose initial position is neither $a$ nor $b$, which picked a path which reaches both $a$ and $b$ by time $t$ by

Y_a,b(t):=&| (i,v) (V a,b ) & : i |_v| a,b S_j^v,i: j [t] ,(i,v) (1,) |.

Let $Y_a(t) $ and $Y_b(t)$ be as in the previous page. Then by Poisson thinning we have that $W_1:=Y_a(t)-Y_a,b(t),W_2:=Y_b(t)-Y_a,b(t) $ and $W_3:=Y_a,b(t) $ are independent Poisson random variables. Thus

 _[Z_a(t)Z_b(t)]_[Z_a(t)]_[Z_b(t)]=_[W_1+W_2+W_3=0]_[W_1+W_3=0]_[W_2+W_3=0] =e^_[W_3] e^2 tp_A(t), 
where in the last inequality we have used the fact that (under $_$) for all $u A$ and $s 1 $ the number of particles that have $u$ as the $s$th position of the walk they picked [A_u(s):=| (i,v) V:i |_v| u S_s^v,i ,(i,v) (1,) | ] has a Poisson distribution with mean $ $ (in the regular case it equals $$, while for the tree the inequality follows since $u$ is a leaf, as can be seen by increasing the density of particles at each site $w$ site to be $ (w)$ and observing that generally, starting at each vertex $w$ with a random number of particles which is distributed as $( (w))$, independently of the rest of the vertices, is by Poisson thinning a stationary measure when the particles perform simultaneously independent SRWs) and thus [_[W_3]= _[Y_a,b(t)] _s=1^t _[ A_a(s)]_a[T_b t-s ]+_[ A_b(s)]_b[T_a t-s ]) 2 t p_A(t). ]

 

We now prove part (2). We will show that
 [_ (Z_A(t)) _[Z_A(t)]+ (_[Z_A(t)])^2(e^2 tp_A(t)-1), ] which by Chebyshev's inequality implies that
 [_[Z_A(t) 2 _[Z_A(t)] ] 4(Z_A(t))(_[Z_A(t)])^2 _[Z_A(t)]+4(e^2 tp_A(t)-1), ]
as desired. Indeed
 $_ (Z_A(t)) _[Z_A(t)]+ $, where $:=_a b A (Z_a(t),Z_b(t)) $. By we have that $ (_[Z_A(t)])^2(e^2 tp_A(t)-1)$. 

 We now prove the existence of the set $B_s$ from part (3). Note that $_b A a e_a,b(t) t$ for every $a A$ and so

 b A a : e_a,b(t) 1/(st) | st^2.
 
Hence we obtain a set $B_s$ satisfying by systematically deleting some vertices from $A$ in a naive manner as follows: At each stage $r$, if the current set is $A_r$ and there is some $a=a(r) A_r$ such that $ b A_r a : e_a,b(t) st $ then we set [A_r+1:=A_r b A_r a : e_a,b(t) st . ] Denote the set obtained at the end of this procedure by $B_s$. Since for all $a,b$ we have that $e_a,b(t)=e_b,a(t)$ (when $G=_d,n $ this follows from the fact that $A $) we get that $a(r) A(s) $ for every $s r $. Using , it is easy to see that this implies that $|B_s| |A|/ (1+st^2) $ and that $e_a,b(t) < st $ for all $a b B_s$. Finally, we note that and are simple consequences of and parts (1) and (2).

*Proof of Theorem We first prove . Let $F_i $ be the collection of sites visited by $$ by time $i$. Recall that $$ may depend on $|V|$. However, we suppress this dependence from the notation.
Set $k:= ^-1 ( |V| -4 |V| - ( ,1 ) ) $. Recall that in the setup of $ ^-1 ( |V|)^5 |V| $. Hence we have that $|F_k| k+1 |V|$, with the last inequality holding for all sufficiently large $|V|$. We may assume that $ |V| $ as otherwise there is nothing to prove.
 Applying Proposition with $A=V F_k $, $t=k$ and $s:= |V|$ yields that (by ) $_[Z_B_s(k)] sk^2 e^ k |V| $ and so (by ) [_[Z_B_s(t) = 0] 1/ |V|+(e^2/s-1) 1/ |V|+(e^2/ |V|-1) , ] which tends to 0 as $|V| $. This concludes the proof of .

 We now prove . Let $ (0,1)$. Recall that $t_,(G):= s: m_V(s) (1-) |V| $, where 
$m_V(t)=_v _i=0^tp^i(v,v)$. We seek to show that $_[(G) < t_,(G) ] _|V| $ for some $_n $ such that $_n 0$ as $n $, provided that $=_|V| |V|^-/11$.

We first note that we may assume that $ < |V| $ since otherwise we have that $t_,=1$ (so there is noting to prove). 
 We apply Proposition with $A=V F_t $ (with $F_t$ as above), [t= t_,(G)-1 s:= |V|^/28t^2 . ] Observe that by assumption on $$ we have that $|F_t| t+1 |V|/2 $.
 As mentioned earlier, for every regular graph $G=(V,E)$ we have that $t_,0(G) C ^-2^2|V| $ (e.g. ), and thus by the assumption that $ |V|^-/11 $ we have that $/ s 0$ as $|V| $. Note that by the definition of $t_,(G)$ and our choice of parameters $2 t/m_V(t) (1-) |V| $. Thus $_[Z_B_s(t)] st^2 e^ 2 t/m_V(t) |V|^/2 $. Hence by [_[Z_B_s(t) =0] |V|^-/2+(e^2/s-1) , ] which tends to 0 as $|V| $. 

### Proof of the lower bound on $(_d,n

)$

We first give a short proof for the case that $_n^-1 d^(3 - )n $ for some fixed $>0$. In the notation of Proposition , by we have that $m_() _d (d) $ for all $ $ such that $ d^n $. Then for some choice of $c>0$ we have that $t=t(n,,_n):= c _n^-1 n ( _n^-1 n)$ satisfies $2_n t/m_(t) ( 4 d )n $ for all sufficiently large $n$.

 As before, let $F_t$ be the set of vertices visited by $$ by time $t$. The proof in the case where $_n^-1 d^(3 - )n $ is concluded by applying part (3) of Proposition , with $A= F_t $, $t$ as above and $s=d^n/3$. With these choices we have that $|A| > d^n$, $|B_s(t)| 2st^2 d^ n $, $__n[ Z_B_s(t)] |B_s(t)| e^-2_n t/m_(t) d^ n d^- n/4=d^3 n/4 $ and (by ) [__n[ Z_B_s(t)=0] __n[ Z_B_s(t)] +(e^_n/s-1) =o(1) . ]

 

We now consider the general case $_n d^n n d $ and $_n =o(n) $. By the previous case we can assume that $_n^-1 d^n/4 $. We shall reduce the problem to the following.

Let $d<s nd^n$.
Consider a random walk $( X_i)_i 0 $ on $$ (the leaf set of $_d,n$) which follows the following role. At each step it moves to a random leaf (chosen uniformly at random) with probability $2s$. Otherwise, if its current position is $x$ it moves to $y$ with probability $_x[X_T_^+=y]$, where $(X_i)_i 0 $ is SRW on $_d,n$. Let $_ $ be the cover time (i.e. the first time by which every leaf is visited by the walk at least once). Denote expectation w.r.t. $:= ( X_i)_i 0 $ by $$ and its distribution by $ $. Then the following hold

 $_x,y _x[T_y] d^n_d s$. Conversely, if $x,y$ are two leafs whose graph distance w.r.t. $_d,n$ is at least $n$ (i.e. $ |x y | n/2$) then $ _x[T_y] d^n_d s$ (uniformly over all such $x,y$).
 $[_] d^nn s $.
 $_/[_] 1 $ in probability as $n $.
 There exists some $c_0>0$ such that the number of times that the walk $$ moves to a random leaf chosen uniformly at random before time $_$ is $$ at least $c_0 s^-1 nd^n s$. 
 

Let $t'=t'(n,_n):= c ' _n^-1 n ( _n^-1 n)$ for some $c' >0$ to be determined later.
Before proving Proposition we first explain how it implies the assertion that $(_d,n) t' $ $$. 
We will show that if initially all particles are activated and each particle walks for $t'$ steps, then $$ some leaf will not be visited by any particle.

 
 Recall that conditioned on the total number of particles being $m$, each particle, other than $$, starts at a random vertex picked (independently) uniformly at random. In particular, the first leaf it visits has the uniform distribution on the leaf set (i.e. starting from the uniform distribution on the vertex set, the hitting distribution of the leaf set is the uniform distribution on $$). Thus we may assume that each particle starts at a random leaf chosen (independently) uniformly at random. Indeed, when a particle reaches the leaf set it has at most $t'$ remaining steps to perform by time $t'$. Increasing the number of remaining steps to be precisely $t'$ can only increase the probability that every leaf is visited by some particle by time $t'$. 

Similarly, observe that assuming that the initial position of $$ is a leaf can only increase the chance that all leafs are visited by some particle. Hence we may assume that the initial position of $$ is a leaf. By symmetry, we may assume further that its initial position is chosen uniformly at random from $$. 

Next, we argue that by the concentration of the Poisson distribution we may assume that there are $ 2 _n d^n $ particles (as increasing the number of particles can only increase the probability that every leaf is visited by time $t'$) each picking its initial position to be a leaf chosen uniformly at random. 

We now further increase the number of particles to $ 8 _n d^n $ (each particle still starts independently at some leaf chosen uniformly at random), but now each particle performs a random number of steps, which is geometrically distributed with mean $2t'$. We may do so as each particle has probability at least $1/2$ of performing at least $t'$ steps, and so $$ at least $ 2 d^n $ particles will walk for at least $t'$ steps. 

We may further increase the duration of their walks by making the number of visits to the leaf set of each walk (rather than the total number of steps of a walk) be geometrically distributed with mean $2t'$. For our purposes we may (and shall) omit all steps in which a particle is not at the leaf set, to obtain a new walk on the leaf set. 
Observe that we may sample the walk $( X_i)_i 0 $ from Proposition with $s=t'$ by concatenating together such walks. By part (iv) of Proposition the number of such walks one has to concatenate until every leaf is visited at least once is $$ at least $ c_0 (t')^-1n d^n t' 8 _n d^n $, where the last inequality holds (by the choice of $t'$ and some algebra) provided that $c'$ is taken to be sufficiently small. Hence $ 8 _n d^n $ such particles $$ do not visit every leaf. 
 

### Proof of Proposition 

We first note that part (ii) follows from part (i) via Matthew's method (e.g. ; For $[_] d^nn s$ use with $A$ being a collection of $d^ n/2 $ leaves whose $ n/2 $th ancestors are all distinct). Combining (i) and (ii) we get that $[_] _x,y_x[T_y] $, which by a classic result of Aldous {{cite key="covercon" text="covercon"}} implies (iii). Part (iv) in turn follows by combining parts (ii) and (iii) (this is left as an exercise). It remains to prove part (i). 

Denote the transition matrix of $:= ( X_i)_i=0^$ by $ P $. The chain $$ is transitive (i.e. for all $x,y $ there exists a bijection $: $ such that $(x)=y $ and for all $a,b $ we have that $ P (a, b)= P ( (a), (b)) $). In particular, its stationary distribution is the uniform distribution on $$. Let $Z_a,b:=_i 0 ( P^i (a, b)-d^-n) $. It is classical () that

 _x[T_y]=d^n(Z_y,y-Z_x,y)=d^n_i 0 ( P^i (y, y)- P^i (x, y)) 
(where the last equality follows from the fact that by transitivityTransitivity is used to argue that $| P^2i (a, b)-d^-n| | P^2i (a, a)-d^-n| $ for all $i$ (e.g. ) for all $a,b $ we have [ _i 0 | P^i (a, b)-d^-n| _i 0 | P^2i (a, b)-d^-n| _i 0 | P^2i (a, a)-d^-n| _i 0 ^i < , ] where $$ is the second largest eigenvalue of $ P^2$). Let $$ be the first time at which the walk moves to a random position chosen uniformly at random. We couple $ $ with SRW on $_d,n$, $(X_i)_i=0^$, by time $-1$ in an obvious manner. Namely, we let $ X_i $ be the location of the $i$th visit of $(X_i)_i=0^$ to $$ for $i < $, where $$ is independent of $(X_i)_i=0^$. Let $N(a) $ be the number of visits of $ $ to $a$ by time $-1 $.

 Then $ (2s) $ and by the memoryless property of the Geometric distribution and the Markov property (used in the second equality) we get that
 [_i 0 ( P^i (y, y)- P^i (x, y))=_y[N(y)]-_x[N(y)]= _x[ T_y > ] _y[N(y)]. ]
Using , to conclude the proof it remains to show that
 
 _y[N(y)] _d s, 
and that for every pair of leafs $x,y $ such that $ |x y | n/2 $ we have that $_x[ < T_y ] $ is (uniformly) bounded away from 0. We first verify that for such $x,y $ indeed $_x[ < T_y ] 1 $. 

Using network reductions it is not hard to verify that for SRW on $_d,n$ we have that the effective resistance $x y $ is $2 |x y | $ and so $_x[T_y] d^n |x y | $, uniformly for all $x y $.Implicitly, we are using the fact that by symmetry, $_x[T_y]=_y[T_x]= 2_x[T_yx] $ for all $x,y $, where $T_yx$ is the commute-time from $x$ to $y$ (i.e. the time to hit $y$ and then return to $x$; Indeed, in general the expectation of the commute-time from $x$ to $y$ can be written in terms of the effective resistance between $x$ and $y$, e.g. ). 

Using the Markov property $-1$ times in conjunction with Markov's inequality we get that (for SRW on $_d,n$) $_x[T_y >2 _a,b _a[T_b] ] 2^- $ for all $ $ and hence for all $x,y$ such that $ |x y |$ we have that $_x[T_y^2] _a,b (_a[T_b])^2$ and so $_x[T_y^2] (_x[T_y])^2$. It follows from the Paley-Zygmund inequality that $_x[T_y> c_0 d^n n] c_1>0 $ for some absolute constants $c_0,c_1>0$. It is easy to see that this implies that starting from $x$ for some $c_0',c_1'>0$ the probability that the number of returns to the leaf set prior to $T_y$ is at least $c_0' d^n n$ is at least $c_1'$. In particular, (using $s nd^n$ and the aforementioned coupling) the walk $( X_i)_i 0 $ satisfies that started from $x$ the probability that $ T_y $ is bounded from below (uniformly in all $x,y $ with $ |x y | n/2$).

We now prove . 
 As we later verify, since $$ is independent of $(X_i)_i 0 $ (in the aforementioned coupling) it suffices to show that for all $t 1$ we have that
 
 M(t):= _y[ t] _d (dt)+d^-nt. 
By we have for SRW on $_d,n$ that $A(t):=_y[ t] _d(dt)+d^-nt$ for all $t 1$. Thus for all $t 1$ 
 [M(t) A(t) _d (dt)+d^-nt . ]
Using the fact that the total amount of time that SRW on $_d,n$ starting from $$ spends at $$ by time $t$ is highly concentrated around its mean (this follows from the decomposition from the proof of ) which is $ t/4$ (see the paragraph following for a justification of this lower bound), it is not hard to verify that for all $t 1 $ 
 [M(t) A(8t) _d(dt)+d^-nt . ]
Finally, using the independence of $ $ and $(X_i)_i 0$ we get that
 [_y[N(y)]= _=1^_y[ = ] M( ) _=1^_y[ = ] _d (d )+ _=1 ^_y[ = ]d^-n _d s , ]
where we used $ A(t) M(t) A(8t) $.
 
 
 

## The frog model on the complete graph

Recall that in the coupon collector problem (e.g. ) there are $n$ coupons labeled by $[n]$. At each step a coupon is picked from the uniform distribution on $[n]$. 
If $_i$ is the first time at which $i$ different coupons were collected, then for all $1 i < n $ the distribution of $_i:=_i+1 - _i $ is Geometric with parameter $n$. Moreover, $_0,_1,,_n-1$ are independent. The coupon collector time is defined to be $_n$. It is concentrated around time $n n $.

 It is not hard to see that for all $i<n/6$ we have that the probability that $_3i-_i> 4i $ decays exponentially in $i$. Similarly, if $<1/10$ is fixed then there exists some $C'>0$ such that the probability that $_ (1-/6)n -_ n/100 >C'n | | $ decays exponentially in $n$.

We note that the same remains true if at each step the next coupon is picked from the uniform distribution over $[n] $ (the only difference is that now the marginal distribution of each $_i$ is Geometric with parameter $n-1$ for $i 1$). 

### Proof for Proposition 
Let $(_n)_n $ be such that $_n _n n = $. We first show that
 [ (0,1), _n __n[(1-)_n^-1 n (K_n) (1+)_n^-1 n ]=1. ]

Fix $= _n >0$ and $ (0,1/10)$. Let $$ be the density of particles. Recall that $_i$ is the collection of particles occupying site $i$ at time $0$ and that for $B [n]$ the collection of particles which initially occupy $B$ is denoted by $_B:=_b B_b $. Label the vertex set by $[n]$ such that $=1 $. 

 Observe that by symmetry assuming that all of the $( n)$ particles in $_[n] $ start from vertex $1$, and are thus activated at time $0$, can only increase the probability that $(K_n) <(1-) ^-1 n $. To see this, observe that when a particle is activated in the usual setup, moving this particle to site $1$ does not change the law of $(K_n)$ (as it does not change the law of the identity of the vertices activated by this particle).

By the concentration of the Poisson distribution around its mean we have that $$ $|_[n]| (1+/2) n $. The claim that $$ $(K_n) (1-) ^-1 n $ now follows from the solution to the coupon collector problem and the fact that for all $ (0,1/10)$ [[(1-) ^-1 n] [(1+/2) n] < (1-4 )n n. ] 

 We now show that $$ $(K_n) (1+) ^-1 n $. Consider the case that the lifetime of the particles is [s_n:= ^-1 (1+) n . ] 
For some constant $C>0$ to be determined later, we set [M=M(,):=C | | . ]
We now consider a dynamics in which the particles in $_1$ are initially active and have lifetime $s_n $ while the rest of the particles have lifetime $M$. Crucially, in the variant of the frog model we now consider, if a particle $w'$ is activated by a particle $w$, then $w'$ begins its walk only once the particle $w$ has finished performing its walk (which is either of length $s_n$ or of length $M$, depending on whether $w _1 $ or not). We think of $_1$ as the $0$th generation. We think of the particles they activated during their length $s_n$ walks as the first generation. Similarly, for all $i 1$ we think of the particles activated by the particles from the $i$th generation (during their length $M$ walk) as the $(i+1)$th generation. 

Denote the $i$th generation by $ _i$ and set $:=_i 1 _i$. We will later argue that if we let the particles in $ $ perform additional $s_n-M $ steps (so that the total number of steps they perform is $s_n$) then $$ every vertex is visited by some particle in $ $. As we later explain in more detail, by a coupon collector argument this boils down to arguing that $$ $(s_n-M) | | (1+c )n n $ for some constant $c>0$. By the concentration of the Poisson distribution this in turn boils down to arguing that $$ the vertices which are visited by the above dynamics (i.e. the initial positions of the particles in $$) is $$ of size at least $(1-c' )n $ for some small $0<c'<1$ (below we call this set $U$). In order to do so we now describe the evolution of this model as an exploration process. The set $_A_i$ below is the $i$th generation in the above interpretation.
 

Stage 1: Let $A_0= 1 $. First expose the first $s_n $ steps of the walk of each $w _1=_A_0$. Let $D_1$ be the union of the ranges of those walks. Set $U_1:= 1 =A_0 $ and $A_1:=D_1 U_1$. 

Stage 2: Expose the first $M$ steps of each $w _ A_1$. Denote the union of the ranges of these walks by $D_2$. Set $U_2:=U_1 A_1 = A_0 A_1 $ and $A_2:= D_2 U_2 $. 

Stage $i+1$: As long as $A_i $ is non-empty continue as in stage 2. Namely, expose the first $M$ steps of each $w _A_i$. Denote the union of the ranges of these walks by $D_i+1$. Set $U_i+1:=U_i A_i = _j=0^i A_j $ and $A_i+1:= D_i+1 U_i+1 $. 

Let $i_*:= i:A_i = $ be the first stage $i$ at which no new vertices (i.e. ones not belonging to $U_i $) were discovered by the length $M$ walks of the particles in $_A_i $.
Let $U$ be the set of all vertices that are activated by the above dynamics. Crucially, the set $U$ does not change as a result of the convention that each particle begins its walk only after the particle which activated it has finished performing its walk (of length $s_n$ for generation 0 or length $M$ for the rest of the particles). However, with this convention we have that $U=U_i_*$.
We will show that $$ we have that 

|U 1 |>(1-/6)n |_U 1 | (1-/6)|U 1 | >(1-/3)n .

We first explain how this implies the conclusion that $(K_n) s_n $ $ $. Indeed this follows by letting the particles in $_U 1 $ perform additional $s_n-M$ steps and arguing that when both inequalities in hold (using $ < 1/10$) for sufficiently large $n$ we have that [(s_n-M)|_U 1 | (s_n-M) [(1-/3)n] (1+/6)n n, ] and so by comparison with the coupon collector problem, $$ the particles in $_U 1 $ will together cover the graph in these additional $s_n-M$ steps. 

We first treat the case that . In this case, it is easy to see that by the above discussion and by the concentration of the Poisson distribution around its mean, $$ we have that $|A_1|>n/100$ and that $|_A_1| >(1-/6) |A_1|$. Recall that in the coupon collector problem the probability that $_ (1-/6)n -_ n/100 >C'n | | $ decays exponentially in $n$.
 Thus $C$ in the definition of $M=C | |$ is taken to be sufficiently large then $$ (the randomness is over $|A_1|$) [[(1-/6) |A_1|] M > C'n | | ] and so $$ $|A_1 A_2|>(1-/6)n $. Using again the concentration of the Poisson distribution, we also have that $|_A_2| >(1-/6)|A_2|$ $$. This implies when . 

We now consider the case that and $ n $. 
 Note that $$ $|A_1|> ^-1 n$ and (as before) $|_A_1 | (1-/6) |A_1| $. Let $j^*:= j : |A_j| n/100 $. We now argue that if $C$ from the definition of $M$ is taken to be sufficiently large then $$ the following hold (1) $j^* _2 n$, (2) $|A_1| |A_2| 4|A_3| 2^-(j^*+1)|A_j^*|$ and (3) for all $i j^*$ we have $|_A_i | (1-/6) |A_i|$. Once this is established, the proof of is concluded in a similar fashion to the case that .

 To see that (1)-(3) indeed hold $$ observe that (2) implies (1) and that conditioned on $|A_1|> ^-1 n$, $|_A_1 | (1-/6) |A_1| $ and 
 on $|A_1| |A_2| 4|A_3| 2^-(i+1)|A_i|<n/100$ we have that the probability that $|A_i+1|<2 |A_i| $ is exponentially small in $ |A_i| 2^i |A_1| 2^i-1 n $ (because in the coupon collector problem for all $k<n/6$ we have that the probability that $_3k-_k> 4k $ decays exponentially in $k$). Conditioned further also on $|A_i+1| 2 |A_i|$, the probability that $|_A_i+1 | < (1-/6) |A_i+1|$ is exponentially small in $ |A_i+1| 2^i n$. Thus the probability that there is some $i<j^*$ which violets the conditions $|A_i+1| 2 |A_i| $ and $|_A_i+1 | (1-/6) |A_i+1|$ is $o(1)$.

We now treat the case that $ n $. In fact, we shall treat the case that $ 1 $. In this case, we may replace $M$ with $ M=1$ in the above analysis (this makes a difference if $ n $, and then possibly $M > (1+) ^-1 n $). Fix some $ (0,1/10)$.
Let . 

 Much as before, we have that $$ the following hold (1) , (2) $|A_1| |A_2| 2^2^2|A_3| ()^j^*+1|A_^*|$ and (3) for all $i ^*$ we have $|_A_i | (1-/6) |A_i|$. Conditioned on this, we pick an arbitrary collection $A A_^* $ of size $ C_0 ^-1 n | | $. By the concentration of the Poisson distribution, $$ $|_A|> C_0 n | |$. We expose the first step of the particles in $_A$ and denote by $J$ the collection of vertices visited by at least one particle from $_A$ during their first step. By the analysis of the coupon collector problem, provided that $C_0$ is taken to be sufficiently large, we have that $$ $|J A | (1-/6)n$ and (as before) $|_J A | (1-/6) |J A |$. From here the proof is concluded as before.

We now prove . Fix $=1/20$. Observe that in the regular frog model the time until all of the vertices in $U=_i=1^j^* A_i $ are activated is at most $s_n+j^*M $. It follows from the above analysis that $$ we have that $(K_n) 2 s_n + j^*M 2 s_n + M _2 n $. This concludes the proof when $ 2 $. 

Now consider the case that $>2$. By monotonicity it suffices to consider the case that $ $. Using the same reasoning as above one can show that in the above notation (if $C$ in the definition of $M=C | |$ is taken to be sufficiently large) we have that $$ the following hold (1) $j^* _ n$, (2) $|A_1| |A_2| ^2|A_3| |A_j^*|^j^*+1$ and (3) for all $i j^*$ we have $|_A_i | (1-6) |A_i|$. Thus as above $(K_n) 2 s_n + j^*M 2s_n + M _ n $.
 

## Acknowledgements

The author would like to thank Itai Benjamini for suggesting the problems studied in this paper and for many useful discussions. The author would also like to thank Matthew Junge and Tobias Johnson for helpful discussions. Finally the
author would like to express his gratitude to the anonymous referee for suggesting improvements to the presentation of this work. 

## Appendix: Transition probabilities, hitting-times and range growth estimates for SRW on finite $d$-ary trees

In this section we develop some auxiliary results concerning SRW on $_d,n $. We start by giving some results concerning the distribution of the hitting time of the root (which can be used to study the hitting time distribution of an arbitrary $y _d,n$ starting from any vertex in $_y$). We later give some sharp estimates on $p^t(x,y)$ and then use them to study the range of SRW on $_d,n$.
 

We start by recalling some notation and introducing some further notation which shall be used throughout the section.
Fix some $n,d$. Recall that $$ is the root of $_d,n=(_d,n,_d,n)$, $_i$ is its $i$th level and $$ is its leaf set. Recall that the distances of $v _d,n$ from the root and from the leaf set are denoted, respectively, by $|v|$ and $ |v |$. 

Let $(X_s)_s=0^$ be SRW on $_d,n $. Let $Y_s:=|X_s|$. Then $(Y_s)_s=0^$ is a birth and death chain on $]n[:= 0,1,,n $ with transition matrix $Q(0,1)=1=Q(n,n-1)$ and $Q(i,i-1)=(d+1)^-1=1-Q(i,i+1)$ for $i [n-1]$. Denote its law starting from state $i$ by $_i^]n[$, the corresponding expectation by $_i^]n[ $ and its stationary distribution by $$, where 

&_0:=2|_d,n|=d 2d(d^n-1), & _n:=2|_d,n|=d^n 2d(d^n-1) (1/4,1/2], 
 & _j:=|_j|(d+1)2|_d,n|=(d^2-1)d^j2d(d^n-1) 1 j <n.

Elementary considerations involving effective-resistance and network reductions (e.g. ) show that for all $i ]n-1[$,
 
 q_i:= _i^]n[[T_0<T_n]=d^-i-d^-n1-d^-n _[ T_^+ < T_ ]=q_1= d^-1-d^-n1-d^-n.

 Let $o $. In the above notation we have that
 
 _v _d,n_v[T_]=_o[T_] = (d-1)^2-d-1n O(1).

*Proof:* Observe that if $v _i $ then by symmetry $_v[T_]=_i^]n[[T_0] =_j=0^i-1 _j+1^]n[[T_j]$. Hence $_v _d,n_v[T_]=_n^]n[[T_0] =_j=0^n-1 _j+1^]n[[T_j]$. Using the general formula [_j+1^]n[[T_j]= j+1,j+2,,n (j)Q(j,j+1)=(j)Q(j,j+1)-(j)Q(j,j+1) ] for the expected crossing time of an edge in a birth and death chain (e.g. ) and the identities $(j)Q(j,j+1)=d(j) =(d-1)d^j $ for $j=0$ while $(0)Q(0,1)=2(d^n-1)d-1 $ and $|(j)Q(j,j+1)-d-1| d^-(j+1) $ for $j>0$ while $(0)Q(0,1)=1$ (which follow from ) we have that [ _j=0^n-1 _j+1^]n[[T_j]-O(1)=_j=0^n-1(d-1)d^j-d-1= (d-1)^2-d-1n - O(1). ] 

 We give an alternative proof involving the Doob's transform corresponding to conditioning on $T_^+<T_^+$, as we shall later use the fact that this transform exhibits a bias towards the root (see below for a precise statement). By the Markov property and symmetry we have that $_[T_^+ T_^+ > T_ ]=_[T_ T_^+ > T_ ]+_o[T_] $. Thus 
 [d-1=2|_d,n|/d=_[T_^+]=_[T_^+ 1_ T_^+ < T_ ]+_[T_^+ 1_ T_^+ > T_ ] ]
 [=_[ T_^+ < T_ ]_[T_^+ T_^+ < T_ ]+_[ T_^+ > T_ ](_[T_ T_^+ > T_ ]+_o[T_] ). ]
By $_[ T_^+ < T_ ]=q_1=d-O(d^-n) $. Thus to prove it suffices to show that

_[T_ T_^+ > T_ ]=_0^]n[[T_n T_0^+ > T_n ] = d-1n - O(1).

Using the Doob's transform (e.g. ) we get that conditioned on $T_0^+ < T_n^+$ the chain $(Y_i)_i _+ $ exhibits a bias towards $0$. More precisely, for every $j ]n[$, $ i [n-1]$ and $s 1$ we have that
 

 & _j^]n[[Y_s+1=i-1 Y_s=i, s T_0^+ < T_n^+] & =q_i-1(d+1)q_i= d(1-d^i-n-1)(d+1)(1-d^i-n) d+1.

 
Thus conditioned on $T_0^+ < T_n^+ $ we have that $Y_ i,T_0^+ +d+1 i,T_0^+ $ is a super-martingale. By optional stopping $_1^]n[[T_0^+ T_0^+ < T_n ] d-1 $ and so

_[T_^+ T_^+ < T_ ] = _0^]n[[T_0^+ T_0^+ < T_n ] 1+d-1=d-1 .

Using the aforementioned formula for the expected crossing time of an edge in a birth and death chain,
 [ _[T_ ]= _0^]n[[T_n]=n+ _i=1^n1-d^-(k-1)d-1 =d-1n-O(1). ]
 Since the number of visits to $$ prior to $T_$ (starting from $$) follows a Geometric distribution with mean $1/_[T_^+ > T_ ]$ using Wald's identity we get that 
 [ _[T_ ] - _[T_ T_^+ > T_ ] = _[T_^+ T_^+ < T_ ]_[T_^+ < T_ ] _[T_^+ > T_ ]=O(1/d) . ]
Combining the last two equations yields . 

The following lemma asserts that the law of the hitting time of the root $$ starting from the leaf set is in some sense similar to the Geometric distribution of mean $ d^n-1$. Equations and will not be used in what come. We prove them as we think they are interesting in their own right. 

 For every $v _d,n$ and $i $, 
 
 
 _v[T_ 16id^n-1] 2^-i .

 Conversely, there exist some $c,c'>0$ such that
 
 
 , 16n t d^n-1, ctd^-(n-1) _v _d,n _v[T_ t] td^-(n-1) .

 
 
 , t 16 n, (-ctd^-(n-1)) _v _d,n _v[T_ t] (-c'td^-(n-1)) .

Moreover, there exists some $C_1>0$ such that for all $v $
 
 
_t _v[T_ = t] C_1d^-(n-1) ,

while for all $C_2>0$ there exists some $c_1>0$, depending only on $C_2$, such that for every $v $ and all $t$ such that $16n t C_2 d^n-1$ and $t-n $ is even we have that
 
 
 _v[T_ = t] c_1d^-(n-1) .

We first prove . By $_v _d,n_v[T_] 8d^n-1 $. Hence by Markov's inequality $_v _d,n_v[T_ 16d^n-1] 1/2 $. Averaging over $(X_16jd^n-1)_j=1^i $ and applying the Markov property $i$ times yields [_v _d,n_v[T_ 16id^n-1] ( _v _d,n_v[T_ 16d^n-1] )^i 2^-i. ] 
We now prove .
First, observe that it suffices to consider the case that $v=o $ (by symmetry, any leaf achieves the minimum). Consider the aforementioned birth and death chain $(Y_s)_s=0^$ started from state $n$. The excursions from $n$ to itself can be partitioned into ones during which the chain does not visit 0 and ones in which it does. Let $_i$ be the length of the $i$th excursion of the former type and let [ Z:=T_0- s<T_0:Y_s=n ] be the length of the journey from $n$ to 0 in the first excursion of the latter type. Denote the number of excursions of the former type prior to $T_0$ by [U:=| 0<s<T_0 :Y_s=n |. ] By , [_n^]n[[Z>4n] _0^]n[[T_n>4n] e^-c_3n. ] Let $t 16n$ and $:= t/8 $. Let $S_:=_i=1^ _i $. Using the fact that for all $i$ we have that $_n^]n[[_i] d-1 4$ (cf. ) and $_n^]n[[e^ _i]< $ for some $>0$ we get that [_n^]n[ _n^]n[ e^-c_4 e^-c_4t/8. ] By , Bonferroni inequality and the fact that $= t/8 d^n-1/8$ we have that [_n^]n[[U ] q_n-1-2q_n-1^2 0.5 q_n-1 c_5 t d^-(n-1). ] Finally,
 [_o[T_ t] _n^]n[ ] [ =_n^]n[[U ]_n^]n[_n^]n[[Z 4n] ctd^-(n-1). ]
Conversely, as $_i 2$ for all $i$, if we write $m:= 2 $ we have that [_o[T_ t] _n^]n[ mq_n-1 td^-(n-1). ] The proof of is similar to that of , using the fact that the law of $U $ under $_n^]n[ $ is Geometric with parameter $q_n-1$. It is left as an exercise.

We now prove . Let $v $. The law of $T_$ starting from $v$ is the same as the law of $T_0$ starting from $n$ in the birth and death chain $(Y_i)_i=0^$, where $Y_i:=|X_i|$. We treat the case that $n$ is even. The case that $n$ is odd is analogous and is left as an exercise.

By Proposition the law of $T_0/2 $ is a convolution of Geometric distributions, one of which is of parameter $ d^-(n-1)$. Since the probability of the mode of a convolution is at most the probability of the mode of each term in the convolution, it follows that the mode of $T_0$ has probability at most $ d^-(n-1)$.

We now show that for all $C_2 1 $ there exists some $c_1>0$ (depending only on $C_2$) such that for all $16n t C_2 d^n-1 $ such that $t-n$ is even we have that $_v[T_=t] c_1 d^-(n-1) $. Denote the mode of $T_$ by $m_*$. Let $t n$ mod 2. By Proposition $_o[T_ = t] $ is non-decreasing in $t$ for $t m_*$ (such that $t n$ mod 2) and non-increasing for $t m_*$ (such that $t n$ mod 2). Thus for $ t 16 n$ such that $t n$ mod 2 if $t m_*,C_2d^n-1 $ then by [_o[T_ = t] t_o[T_ t] t( c_1t/d^n-1 ) =2 c_1 d^-(n-1) , ] where $ c_1 $ may depend on $C_2$ (in practice $m_* = O(d^n-1) $ and so $ c_1$ need not depend on $C_2$), while if $t > m_*$ then for all $i $ 
 [ _o[T_ = t] i _o[t T_ < t+2i] . ]
Substituting $i= C_3 d^n-1 $ for some ($C_3$ sufficiently large in terms of $C_2$) and applying concludes the proof.

Before obtaining estimates on the transition probabilities we need two additional lemmas.

Consider SRW on $_d,n$. Let $_i:=T__n-i$. Let [M_t:= i: _i t = |X_i |:i t ]
 be the maximal distance of the walk from $$ by time $t$.

The following simple lemma describes the way in which we shall derive heat kernel estimates for SRW on $_d,n$. 

Consider SRW on $_d,n$. For every $t $ and $x,y _d,n$,

p^t(y,x) = _i |x y |_y[ |X_t|=|x| , M_t=i]d^-(i- |x |).
 
 

p^2t(x,x) _j |x | _x[| X_2t |=|x|, M_t=j]d^ |x |-j. 

*Proof:*
Consider the walk started from $y$. Recall that $$ is the $$th ancestor of $y$. Let $i |y |$. Denote $z_i:=y_i- |y | _n-i$. If $M_t=i |y | $, then $T_z_i t$ and $ X_s:s t _z_i$. If in addition $X_t _n-j $ for some $j i$, then by symmetry $X_t$ is equally likely to be at each of the $d^i-j $ vertices of $_i-j(_z_i) $. This clearly implies . For observe that similar reasoning yields that for $j |x | $, & _x[ X_2t=x | X_2t |=|x|, M_t=j] & = _: , jd^ |x |-_x[ M_2t= | X_2t |=|x|, M_t=j] d^ |x |-j. 
Recall that $$ is the stationary distribution of $(Y_s)_s=0^$, where $Y_s:=|X_s|$. 

Consider SRW on $_d,n$. For all $0 i j n$ and $t j-i $ we have that 

 y _i, _y[X_t _j ] _y[T_>t]+ 4 _j _y[T_ t]. 

Let $f(t):=t^-3/2[2d/(d+1)^2]^t$. Let $y _d,n$. Then

_u P^2t(y,u)/(u) Cf(t)+d^- |y |. 
 

We first prove . We may assume $t-(j-i)$ is even, as otherwise $_y[X_t _j ]=0$. Since the $L_$ distanceThe $L_$ distance of a distribution $$ from $$ is $ | - |_,:= _x|(x)-1 |$. If $_^t$ denotes the law of the chain at time $t$ when the initial distribution is $$, then $ |_^t - |_, $ is non-increasing. from $$ is non-increasing in time [_0 n_s 0/_ =_0 n_s 0/_ = 1/_n 4. ]
Averaging over $T_$ and applying the Markov property, we get that

& _y[X_t _j ]-_y[T_>t] _y[T_ t,X_t _j ] 
 & _y[T_ t] _s 0
 & _y[T_ t]_j[_0 n_s 0/_ ] 4_j _y[T_ t] .

 
We now prove . Clearly,

P^2t(y,u)=_y[X_2t=u,T_>2t]+_y[X_2t=u,T_ 2t]. 
 By we have that $_y[X_2t=u,T_>2t] C f(t) $. We now bound $_y[X_2t=u,T_ 2t]$.

Given $T_ 2t $ and that $M_T_ =j |y |$ (where $M_$ is as in Definition ), we have that $X_T_ $ has the uniform distribution over $(_y_j- |y |)$ and is independent of $T_$ (conditioned on $M_T_ =j$). Using the fact that the $L_$ distance from the stationary is non-increasing in time, by averaging over $T_$ and $M_T_ $ and applying the triangle inequality we get that [_u V _y[X_2t=u,T_ 2t]/(u) 1/|(_y)|=d^- |y |. ]This, in conjunction with
 and , concludes the proof of .

Let $ $ be the infinite $d$-ary tree. Let $_d+1^$ be the $(d+1)$-regular tree.The only difference between $ $ and $_d+1^ $ is that the degree of the root of the former is $d$ while that of the latter is $d+1$. Let $(Z_i)_i=0^$ (resp. $( Z_i)_i=0^$) be a SRW on $$ (resp. $_d+1^$). Denote the corresponding distributions, starting from vertex $z$ by $_z^$ and $_z^_d+1^$, respectively, and the corresponding transition kernels for time $i$ by $P_i^_d$ and $P_i^_d+1^$, respectively. Then 

_y,u _d,n _y[X_2t=u,T_>2t] _z,u _z^[Z_2t=u] d _z _z^[Z_2t=z] Cf(t). 

*Proof of Indeed the first inequality follows by a straightforward coupling argument. The last inequality is well-known (e.g. ). We now prove the middle inequality. Let $v$ be an arbitrary vertex in $_d+1^$. Then [_z,u _z^[Z_2t=u] d _z,u _z^_d+1^[ Z_2t=u] ] [= d _v^_d+1^[ Z_2t=v] d _z _z^[Z_2t=z], ]
where the equality follows from the fact that $_d+1^$ is vertex-transitive and hence () $_x,yP_2t^_d+1^(x,y) =P_2t^_d+1^(v,v) $ and the two inequalities are left as an exercise.Hint: we may think of $$ as a subgraph of $_d+1^ $ and couple $(Z_i)_i=0^$ with $( Z_i)_i=0^$ starting from the same vertex, such that whenever $ Z_i $ is in $$ we have that $ Z_i=Z_i$. 

 

 
Consider SRW on $_d,n=(_d,n,_d,n)$. There exist some absolute constants $c,c_1,C$ such that for all $u,v _d,n $ all $1 k n$ and all $t [d^k-1,d^k] $ we have that 
 
 
c_1p^t(u,v)(v) d^-k+d^-(k-1) (-c td^-(k-1) ).

Conversely, for every $u _d,n, v $, $ 1, | u v | k n $ and $ t [d^k-1,d^k] $ 

 
CP^t(u,v) [d^-k+ d^-(k-1) (-c' td^-(k-1) )] 1_t- |u | 

Finally, there exists some absolute constants $C_1,C_2,c_0>0$ such that for all $t C_1d^n-1 d $, 
 
_u,v _d,n : , t-( |u |- |v | ) |(v)/|_d,n|-1| C_2 [- c_0t d^-(n-1) ] . 
 
In particular, for every $v $ and every $t 1 $ we have that
 
 
_i=0^t p^i(v,v) _d (dt) + t d^-n. 
 

For our purposes, we shall only need to apply when $u,v $. We could not find a reference even for this case. We prove the more general case as we find this tail estimate to be of self interest.

Observe that SRW on $_d,n$ has period 2. This is the reason for the form of the normalization in . However, it follows straightforwardly from Lemma that the $L_$ mixing time of both rate 1 continuous-time and discrete-time lazy (obtained by replacing $P$ by $ (I+P)$) SRWs on $_d,n$ is $ d^n-1 d $ (uniformly in $d$). We record this observation in Corollary , although it will not be used in what comes.

Similar reasoning as in shows that
for every $u _d,n, v $ and $ t [16 | u v |,d^ | u v |-1] $ such that $t- |u |$ is even, we have that $P^t(u,v) d^ | u v | d^ | u |-1+td^ | u v |-1$. 

*Proof of Lemma 
We first prove . It is standard that $_x,y p^2t(x,y)(y) =_x p^2t(x,x)(x)$, for all $t 0 $ (e.g. ). Since $_x,y p^t(x,y)(y) $ is non-increasing in $t$ it suffices to consider even times and the case $u=v=:x$. Let $k n$ and $d^k-1 t d^k$. By we only need to treat the case that $k > |x |$. Recall that by 
 [p^2t(x,x) _j |x | _x[X_2t =x, M_t=j] = _j |x | _x[| X_2t |=|x|, M_t=j]d^ |x |-j. ]
We shall now show that the sum is dominated by the contribution coming from the terms corresponding to $j k-1,k $. We first argue that we may ignore all $j > k +C _d t $ in the above sum as by we have that $_x[M_t k +C _d t ] t^2$. 

Denote the $(j- |x |)$-th ancestor of $x$ by $z_j:=x_j- |x | _n-j $. Then by (applied to $_z_j $ instead of $_d,n$) for every $ |x | < j<k$ we have that

 _x[M_t = j-1 ] & _x[M_t < j ] =_x[T_z_j>t] & _x[T_z_j>(16 d^j )16d ^j-1] 2^- 16d^j .

Using and the fact that $d^k-1 t d^k $ we get that for $j k + C _d t $ we have [_x[ X_2t _|x| M_t=j] _n-j^]n[[T_n>t]+ 4 _|x| _n-j^]n[[T_n t]=(4+o(1)) _|x|. ] This together with , , and the estimate $_|x| =( (x)d^- |x |) $ yield

& cp^2t(x,x) _j = |x | ^ k+ C _d t , n _x[M_t=j] _x[| X_2t |=|x| M_t=j]d^ |x |-j
 & (4+o(1)) _|x| ( _j = |x | ^k-2 2^- 16d^j d^ |x |-j+_j=k-1^ k+ C _d t , n _x[M_t=j]d^ |x |-j ) & C' _|x| _x[M_t=k-1] d^ |x |-k+1, d^ |x |-k & C (x) d^-(k-1)(-c td^-(k-1) ),d^-k . 

This concludes the proof of .
We now prove . 

Fix some $u _d,n , v $. 
Now fix some $ | u v | k n $ and some $ d^k-1 t d^k$. For simplicity, we assume that $t$, $ |u |$ and $n$ are even. Using it is not hard to show that there exist some $,'>0$ such that [_u[M_t/2=k=M_t ] ' _u[M_t/2 =k] . ] 
 [_u[M_t/2=k-1=M_t ] ' _u[M_t =k-1] (-c' td^-(k-1) ). ]
Let $i k-1,k $. Using the fact that (by a standard coupling argument) for all $ $ the conditional distribution of $(Y_s)_s =0^$ started from $n-i$, conditioned on $T_n-i-1> $, stochastically dominates its unconditional distribution (used in the second inequality below), by averaging over $T__n-i $ (used in the first inequality) and over $T_n $ (used in the penultimate inequality) we get that

 & _u[|X_t |=n M_t/2=i=M_t ] _s t/2: , s-i _u[|X_t |=n T__n-i=s,T__n-i-1>t ] & _s t/2: , s-i _u[|X_t |=n T__n-i=s ] = _ t/2: , -i _n-i^]n[[Y_=n] & _n-i^]n[[T_n t/2 ] _ 0_n^]n[[Y_2=n] c_2, 

where we have used the fact that $_i^]n[[Y_2=i]$ is non-increasing in $$ for all $i$ (this is true for every reversible Markov chain, e.g. ) and hence $_ 0_n^]n[[Y_2=n]=_ _n^]n[[Y_2=n]=2_n$. Finally, since $d^k-1 t d^k $ we get that

P^t(u,v) & _i=k-1^k _u[M_t/2=i=M_t ]_u[|X_t |=n M_t/2=i=M_t ]d^-i & d^-(k-1)(-c' td^-(k-1) ),d^-k .

We now prove . Fix some $t 2s:= C_3d^n-1 d $. By conditioning on $X_1 $ (when $t$ is odd) it suffices to consider the case that $t$ is even. We may therefore consider the SRW whose transition kernel is $P^2$. It is not hard to verify that on each of its two irreducibility classes its stationary distribution is $ (v):=(v)/|_d,n| $. By $ _v p^2s(v,v) (v) 1$. Let $ $ be the largest non-unit eigenvalue of $P^2$ (all of its eigenvalues lie in $[0,1]$ and two of them equal $1$ as it has 2 irreducibility classes). Let $t_^(1) $ and $t_^(2)$ be the total-variation mixing times of the walk corresponding to $P^2$ on its two irreducibility classes (in practice, these two mixing times are close to one another). Let $t_ = t_^(1),t_^(2) $. By reversibility $1- t_ $ (e.g. ). We argue that $ t_ _x _x[T_] d^n-1$ (where $_x[T_]$ is defined w.r.t. SRW on $_d,n$). This follows from a standard coupling argument (e.g. ) in which two walks (starting from levels of the same parity) are coupled so that after the first time they reach the same level at some time (which occurs typically in $ n$ steps) both walks are always at the same level. Thus they collide once reaching the root. Thus the hitting time of the root can be used to bound the coupling time (the time until the two walks collide in the aforementioned coupling) from above, which by the coupling characterization of the total-variation distance implies that $t_ _x _x[T_]$, as claimed (e.g. ). Thus $ 1- _x _x[T_] d^-n+1. $ By Poincar 'e inequality (applied to the walk corresponding to $P^2$) together with the estimates $ _v p^2s(v,v) (v) 1$ and $=1-(1-) e^-(1-) $, we get that for all $i 0$ [ _v | p^2(s+i)(v,v) (v) -1| _v | p^2s(v,v) (v) -1| ^i ^i [- c_0i d^-(n-1) ]. ] Finally, by reversibility $_v | p^2(s+i)(v,v) (v) -1| = _v,u: |u |- |v | | p^2(s+i)(v,u) (u) -1|$ (e.g. ) for all $i,s 0$. 

Consider continuous-time with exit rate 1 from each vertex. Denote its distribution at time $t$ started from $x$ by $_t^x()$ and let $() :=2 |_d,n| $ be its stationary distribution. Let $_():= t: _x,y |_t^x(y)/(y) - 1| $ be its $$ $L_$ mixing time. Then there exists $C 1 $ such that for all $d 2 $ and $n$ we have that $C _(1/e)/(d^n-1 d) C $.

We first note that $_x,y |_t^x(y)/(y) - 1|=_x _t^x(x)/(x) - 1 $ (e.g. ).
If $(X_i)_i = 0^$ is a discrete-time SRW on $_d,n $ and $(N(t))_t 0 $ is an independent homogeneous rate 1 Poisson process on $_+$, then $(X_N(t))_t 0$ is a continuous-time SRW on $_d,n $. It follows that $_t^x(x)= _i 0[N(t)=2i]p^2i(x,x)$. The claim that $C_(1/e) d^n-1 d $ now follows from , together with the estimate $|_(1/e) - _()| d^n-1 | | $ for all $$, which follows from the Poincar 'e inequality (cf. the proof of ). We now prove that $_(1/e) C d^n-1 d $. Let $t $. Since $P^2i(x,x) $ is decreasing in $i$ ()
 [_4t^x(x) P^2t(x,x) [N(4t) 2 t, N(4t) ]+ [N(4t) <2 t] ] [ P^2t(x,x) [ N(4t) ] + (e/4)^-2t (2+ )P^2t(x,x) + (e/4)^-2t , ]
where we have used the estimates $[N(4t) <2 t] (e/4)^-2t $ () and $| [ N(4t) ]- | t^-1/2$.In fact, using Poisson thinning, one can generate $(N(s))_s 0$ by sampling a rate 2 Poisson process $(M(s))_s 0$ and then keeping each point independently w.p. $1/2$. Hence for all $s 0$ we have that $[ N(s) ]=[ M(s)=0 ]+ [ M(s)>0 ]= (1+ e^-2s) $. The claim that $_(1/e) C d^n-1 d$ now follows by by substituting above $t=C d^n-1 d$ and noting that $2(x)=(x)/|_d,n|$.
 
*Proof of Proposition 
We begin with the proof of . Fix $k,t,A$ and $y$ as in . We first argue that there exist $C_1,c_1>0$ such that
 
 

 
 , 8 |y | +d^ |y |-1 t d^n, c_1 g(t) _y[|R_t |] C_1g(t). 

 Clearly, it suffices to consider the case that $y $ and that $d^ |y |-1 t d^n$. Let $y $. For every leaf $v $ and $s 0$ let [e_v(s):=_i=0^s p^i(y,v)=_i=0^s p^i(v,y), ] [a(s):=_i=0^s p^i(y,y) _d (ds) p_v(s):=_y[T_v s], ] where the estimate $a(s) _d (ds) $ follows from Lemma . As $e_v(r)=_i=0^r _y[T_v = i]a(r-i)$ (used in the second and third inequalities below), for all $v $ and $r $ we have 
 [1+_d t a(t) p_v(t) a(t) 1+_d t , ]
 Using the fact that $_v e_v(s)=_y[| i:i s, , X_i |]= ( s)$ (as it is at most $s$ and by the paragraph following is at least $s _n s/4 $, where as before $$ is the stationary distribution of $(|X_j|)_j=0^$) summing over $v $ concludes the proof of .

We now prove . 
Again, it suffices to consider the case that $z (_y)$. Let $z (_y)$. We argue that 
 [ s_1,s_2 1, _z[|R_t | s_1+s_2] _z[|R_t | s_1]_z[|R_t | s_2]. ]
To see this, let $(j):= i:|R_i |=j $. Then given that $(s_1) t $, in order that also $(s_1+s_2) t $ the walk, which at time $(s_1)$ is at some leaf, has to visit $s_2$ new leafs in $t-(s_1) t $ steps.
Thus $_z[|R_t | j 4 _z[|R_t |] ] 4^-j $ for all $j 1$. In particular, 
 [_z[|R_t A |^2] _z[|R_t |^2 ] C_2 (_z[|R_t |])^2 C_3 g^2(t). ] 
We now argue that $|R_t A |$ and $ 1_X_t _y(d^k) $ are positively correlated and that $_z[|R_t A |] g(t) $. Using the fact that $_z[X_t _y(d^k)] 1 $, which follows from the choice $t d^k$ in conjunction with , this implies that

_z[|R_t A | 1_X_t _y(d^k)] & _z[|R_t A |]_z[X_t _y(d^k)] g(t).

 

This implies by the Paley-Zygmund
inequality (e.g. ). 

For the first inequality in we argue that the walk conditioned on $X_t _y(d^k)$, denoted by $( X_)_=0^$, can be coupled with the unconditional walk $( X_)_=0^$, both started from $z ( _y)$, such that (1) $| X_| | X_| $ for all $$ and (2) whenever $| X_| = | X_| $ and $X_ _y(d^k) $ we have that $X_= X_ $. In fact, the same remains true when the walk conditioned on $ |X_t | k $ takes the role of either $(X_)_=0^t$ or of $( X_)_=0^t$ in the previous statement (and the other walk playing the same role it previously had). We leave this as an exercise. Hence in order to prove it remains to verify that indeed $_z[|R_t A |] g(t)$.

 By Lemma with probability at least $c_6>0$ the walk reaches the root of $_y(d^k)$ and then by time $t/2$ returns to $(_y(d^k)) $ before escaping $_y(d^k)$. On this event, the expected number of visits to $(_y(d^k)) $ between time $t/2$ and time $t$ is at least $c_7 t$. By symmetry, on the aforementioned event, every $v (_y(d^k)) $ has the same contribution to the aforementioned mean. Using the same reasoning as in the proof of , it follows that $_z[T_v t] d^k_d (dt) $ for every $v (_y(d^k))$. This concludes the proof of by summing over all $v A$.
We now prove .

In the setup of part (ii), by Lemma for all $z _x $ and $32i t d^i-1 $ we have

_z[T_(_y)<t/2] & _z[T_x y <t/4] _x y[T_(_y)<t/4] & td^- |x y |+1 d^ |y |- |x y | = td^-(2 |x y |- |y |-1).

 Conditioned on $T_(_y)=s t/2 $ and on that $X_s _y,k^$ we have that $X_s$ is uniformly distributed on the leaf set of $_y,k$. The proof of can now be completed using the Markov property and similar calculations to the ones from the proof of in order to show that for all $s t/2$ and all $$ we have that, given that $T_(_y)=s $ and that $X_s _y,k^$, the expected number of leafs of $ _y,k^$ visited by the walk by time $t$ is $ g(t) $, while its second moment is $ g^2 (t)$. 

*Proof of Corollary 
We first prove part (i). Denote the collection of particles occupying $B$ at time 0 whose position at time $s$ is in $_y$ by $'_B:= w_1,,w_|'_B| $. Since (by Lemma ) each particle has chance at least $c_0>0$ to be at $_y $ at time $s$, by Poisson thinning, if $C_2$ is taken to be sufficiently large, then the probability that $|'_B| 4 |_d,n | $ is at most $|_d,n |^-4$. 
Let $(_i(j))_j=0^s $ be the walk performed by $w_i$. Denote [J_i:= _i(j):j ]s[ (_y) F_i:=_j:j [i] J_i . ] Then $F_i F_i-1$ is the set of ``new" leafs of $_y$ discovered by $w_i$. Let $U_i$ be the event that $|F_i | d^k/4$ or $|F_i F_i-1| cs/ _d s $,
 for some $c>0$ to be determined later (where $F_0:=$). Denote $Z_i:=1_U_i 1_|'_B| i$. Observe that conditioned on $1_|'_B| i $ we have that either $|F_i-1 | d^k/4$ and then also $|F_i| d^k/4 $ and so $Z_i=1$, or $|F_i-1 | < d^k/4$ and then by with $ =3/4 $ we have that the probability that $|F_i F_i-1| cs/ _d s $ (and hence $Z_i=1$) is bounded from below. It follows that we can pick some $c'>0$ such that for all $i $ [ c'1_|'_B| i ] $$. It follows that conditioned on $|'_B|= > C_2c_04 |_d,n | $, the distribution of $_i [] Z_i$ stochastically dominates the $(,c')$ distribution. Hence if $C_2 128/(c_0c')$ and $n$ is sufficiently large so that $ c d 32 |_d,n | $ then $ c' > 32 |_d,n | 4_d sc s$. Thus by Chernoff's bound [ Z_i _d scs 4 |'_B|= ]< |_d,n |^-4, > C_2c_04 |_d,n | . ] The proof of part (i) is concluded by noting that on the event $_i [|'_B|] Z_i > _d scs 4 $, it must be the case that $|F_|'_B|| d^k/4 $ (and recalling that the probability that $|'_B| 4 |_d,n | $ is at most $|_d,n |^-4$). 

 We now prove part (ii). After reaching level $n-k$, conditioned on being at $(^i)$ (for some $i [d^n-k]$) the walk is equally likely to be at each leaf of and hence is in $A_i$ w.p. $|A_i|/d^k 1/4 $ (where this inequality holds by assumption). Let $u $. By starting from $u$ the walk has probability bounded from below to reach level $n-k$ and then return to the leaf set by time $s/2$. On this event the expected number of visits to $A$ between time $s/2$ and $s$ is at least $(2 _n) _i |A_i|d^k s $ (where $$ is as in ) and so

_u[| i [s] :X_i A | ] s.

Observe that if $a A $ then by reversibility (and the fact that $a,u $)

_i [s] P^i(u,a)=_i [s] P^i(a,u) _a[T_u s]_i ]s[ P^i(u,u) _a[T_u s] _d s .

 Denote by $Y_u$ the number of particles from $A$ which visit $u$ by time $s$. Then by Poisson thinning $Y_u$ has a Poisson distribution whose mean $_u$ is by and [_u:=2 _a A_a[T_u s] c_1 _a A_i [s] P^i(u,a)_d s ] [ = c_1_u[| i [s] :X_i A | ] _d s c_2 s _d s 5 |_d,n |, ] 
where the last inequality holds provided that $C_1$ is sufficiently large. The proof is concluded by applying a union bound over $$ (noting that $e^-5 |_d,n ||| |_d,n|^-4$). 

We now prove part (iii). We first note that if $ _s $, then deterministically we must have that $_s= _d,n$. That is, the last vertex to be activated must be a leaf. We partition the particles into two independent sets of density $/2$ and include the planted particle $$ in the first set. First consider the dynamics only w.r.t. the first set (as if the second set of particles does not exist) in the case that the particle lifetime is $s$. Observe that this dynamics is exactly the frog model with particle density $/2$. 

Now consider the dynamics only w.r.t. the particles from the second set (as if the first set of particles does not exist), where initially the activated particles are the ones whose initial position is one which is visited by at least one particle from the first set of particles in the aforementioned dynamics of the particles from the first set. Consider the case that the event $$ occurs w.r.t. the dynamics of the particles from the first set (the probability of this event is $_/2[] $). Then we may apply part (ii) to the second set of particles to conclude the proof (using the aforementioned observation that it suffices that all leafs are activated). 

## Appendix B - Hitting times in birth and death chains

A classical result of Karlin and McGregor {{cite key="karlin" text="karlin"}} is that for a continuous-time birth and death chain on $]n[:= 0,1,,n $ the law of the hitting time of the end-point $0$ starting from the other end-point $n$ is a convolution of Exponential distributions, whose parameters are the minuses of the eigenvalues of the generator of the process killed at $0$. This was rediscovered by Keilson {{cite key="keilson" text="keilson"}}. The discrete-time case is due to Fill {{cite key="Fill" text="Fill"}}. In discrete-time the Exponentials are replaced by Geometric distributions, provided that the eigenvalues of the restriction of the transition matrix to $[n]= 1,2,,n $ are all positive. Miclo showed that it suffices that all of the aforementioned eigenvalues will be non-negative. He also gave an extremely elegant generalization of this result to arbitrary reversible Markov chains. 

The next proposition asserts that if $K(i,i)=0$ for all $i 0 $ then essentially one does not have to require the eigenvalues to be non-negative. 

Let $K$ be the transition matrix of a birth and death chain on $]n[:= 0,1,,n $ such that $K(i,i)=0$ for all $i [n] $. If $n$ is even (resp. odd) then

 The eigenvalues of the restriction of $I-K^2$ to $ 2,4,,n $ (resp. $ 2,4,,n-1 $), denoted by $_1,_2, ,_n/2$ (resp. $_1',_2', ,_2'$) all lie in $(0,1]$.
 The law of $T_0/2$ (resp. $ (T_0-1)$) started from $n$ is a convolution of $n/2$ (resp. $2 $) Geometric distributions with parameters $_1,_2, ,_n/2$ (resp. $_1',_2', ,_2'$). In particular, it is log-concave and unimodal.
 $1/_1 _2[T_0]= (2)P^2(2,0) $ (resp. $1/_1' _2[T_0]= (2)P^2(2,0) $), where $(i)$ is the sum of the edge weights of the two edges incident to $i$.

 

As mentioned above Fill showed that for a discrete-time birth and death chain on $]n[$ whose transition matrix $K$ is such that all of the eigenvalues of the restriction of the Laplacian $I-K$ to $[n]$ all lie in $(0,1]$, the law of $T_0$ starting from $n$ is a convolution of Geometric distributions, whose parameters are the aforementioned eigenvalues. In particular, since the Geometric distribution (with every parameter) is log-concave and the class of log-concave distributions is closed under convolutions, it follows that $T_0$ is log-concave (starting from $n$) under the aforementioned eigenvalue condition. Finally, every log-concave distribution is unimodal. We now reduce the general case to this case. We only treat the case that $n$ is even, as the case it is odd is completely analogous. 

Now, if $n$ is even and $K(i,i)=0$ for all $i ]n[ $ then instead of $K$ we can consider $ K$ the restriction of $K^2$ to $D:= 0,2, n $. Observe that because $K(x,x)=0$ for all $x [n]$ we have that $ K$ is a birth and death chain on $ 0,2, n $ (after relabeling each state $2i$ by $i$).

We now verify that all of the eigenvalues of the restriction of $ K $ to $ 2,4,,n $ are non-negative. Clearly all of the eigenvalues of $I- K$ lie in $[0,1] $. Denote them by $0=_1 < _2 _2+1 1 $. By the interlacing eigenvalues Theorem the eigenvalues of the restriction of $I- K$ to $ 2,4,,n $, denoted by $_1<_2 _n/2$, satisfy that $ _i _i _i+1 $ for all $i [n/2]$ and also that $_1>0 $ (since the restriction of $ K $ to $ 2,4,,n $ is strictly sub-stochastic). In particular, $_n/2 1 $. This establishes the non-negativity of the eigenvalues of the restriction of $ K $ to $ 2,4,,n $. 

 Let $ T_0 $ (resp. $T_0$) be the hitting time of $0$ w.r.t. $K^2 = K $ (resp. $K$) starting from $n$. Then $ T_0=T_0/2 $. Applying Fill's result to $ K$ concludes the proof of part (2). 

We now prove part (3). The identity $ _2[T_0]=_2[ T_0]= (2)P^2(2,0) $ follows from a general formula for expected crossing times of an edge in birth and death chains in terms of bottleneck ratios (e.g. ). The law of $ T_0$ under both $_2$ and $_$, where $(2i):=(2i)1_i>0 (2)+(4)+ +(n)$, is a mixture of Geometric distributions with parameters $0<_1<_2 _n/2$. For $_ $ this is a standard result in the theory of complete monotonicity (e.g. ). For $_2$ this follows from that for $_$ via Kac's formula which asserts that $_2[ T_0=t]_2[ T_0] =_ $ (e.g. ). 

Finally, it follows that there exists some convex combination $0 p_1,,p_n/2 1 $ such that $_i p_i=1$ and $_2[ T_0]=_i p_i/_i 1/_1$.

## Bibliography

- {{cite key="telcs1999branching" text="telcs1999branching"}}  ().
- {{cite key="alves2002phase" text="alves2002phase"}}  ().
- {{cite key="alves2002shape" text="alves2002shape"}}  ().
- {{cite key="popov2001frogs" text="popov2001frogs"}}  ().
- {{cite key="hoffman" text="hoffman"}}  ().
- {{cite key="hoffman2" text="hoffman2"}}  ().
- {{cite key="01" text="01"}}  ().
- {{cite key="frogs2" text="frogs2"}}  ().
- {{cite key="hoffman3" text="hoffman3"}}  ().
- {{cite key="stochastic" text="stochastic"}}  ().
- {{cite key="kesten2005spread" text="kesten2005spread"}}  ().
- {{cite key="kesten2006" text="kesten2006"}}  ().
- {{cite key="kesten2008shape" text="kesten2008shape"}}  ().
- {{cite key="alves3" text="alves3"}}  ().
- {{cite key="RS" text="RS"}}  ().
- {{cite key="GS" text="GS"}}  ().
- {{cite key="dobler" text="dobler"}}  ().
- {{cite key="dobler2017recurrence" text="dobler2017recurrence"}}  ().
- {{cite key="ghosh" text="ghosh"}}  ().
- {{cite key="rosen" text="rosen"}}  ().
- {{cite key="johnson" text="johnson"}}  ().
- {{cite key="Benjaminipc" text="Benjaminipc"}}  ().
- {{cite key="aldouscover" text="aldouscover"}}  ().
- {{cite key="SN" text="SN"}}  ().
- {{cite key="feige" text="feige"}}  ().
- {{cite key="SN2" text="SN2"}}  ().
- {{cite key="covercon" text="covercon"}}  ().
- {{cite key="karlin" text="karlin"}}  ().
- {{cite key="keilson" text="keilson"}}  ().
- {{cite key="Fill" text="Fill"}}  ().
