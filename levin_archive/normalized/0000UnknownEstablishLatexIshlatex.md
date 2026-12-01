---
title: "establish"
year: ""
doi: ""
source_format: "latex"
source_path: "levin_archive/papers/0000UnknownEstablishLatex"
quality: "ok"
quality_reasons: ""
---

# establish

Pavel Chigansky 
 Peter Jagers 
 Fima Klebaner 
J. Baker 
 School of Mathematics,
 Jerusalem 91905, Israel P. Jagers 
 Mathematical Sciences, 
 Chalmers University of Technology and University of Gothenburg, 
 SE-412 96 Gothenburg, Sweden F. Klebaner 
 School of Mathematics,
 Monash, VIC 3800, 
 Australia ## 
## Abstract

How long does it take for an initially advantageous mutant to 
establish itself in a resident population, and what does the
population composition look like then? We approach these questions in
the framework of the so called Bare Bones evolution model {{cite key="KleVa" text="KleVa"}}
that provides a simplified approach to the adaptive population
dynamics of binary splitting cells. As the mutant 
population grows, cell division becomes less probable,
and it may in fact turn less likely than that of residents. 

Our analysis rests on the assumption of the process starting from
resident population, with sizes proportional to a large carrying
capacity $K$. Actually, we assume carrying capacities to be
$a_1K$ and $a_2K$ for the resident and the mutant
populations, respectively, and study the dynamics for $K$. We
find conditions for the
mutant to be successful in establishing itself alongside the
resident. The time it takes turns out to be proportional to $
K$. We introduce the time of establishment through the asymptotic behaviour 
of the stochastic nonlinear dynamics describing the evolution, and
show that it is indeed $ K/ $, where $>1$ is twice
the probability of successful division of the mutant at its
appearance. Looking at the composition of the population, 
at times $ K/ +n, n _+$, we find that
the densities (i.e. sizes relative to carrying capacities) of 
both populations follow closely the corresponding two dimensional
nonlinear deterministic dynamics that starts at 
 a random point. We characterise this random initial condition
in terms of the scaling limit of the corresponding 
dynamics, and the limit of the properly scaled initial binary splitting process of the mutant. 
The deterministic approximation with random initial condition is in fact valid asymptotically
at all times $ K/ +n$ with $n $.

## Introduction

There has been much work in stochastic adaptive dynamics and evolutionary branching, see 
{{cite key="DL96" text="DL96"}}, {{cite key="Metz96" text="Metz96"}}, {{cite key="CFA" text="CFA"}}, {{cite key="CM" text="CM"}}, {{cite key="Serik" text="Serik"}}, to
mention just a few. Here we confine ourselves to a simple mathematical
model for evolution, where an established resident population is invaded by a mutant. 
From that moment on, the two populations compete for resources. At
the moment of invasion the resident, wild-type, population is assumed
to have the size near its carrying capacity $a_1 K$. Here $K$ should be
thought of as large, and $a_1>0$ is fixed. The size of the mutant
population is initially negligible as compared to $K$, since it starts
from one individual. It has a reproductive advantage over the
resident, but as its progeny grows this advantage diminishes.
 
We want to answer the question of how long it takes for a mutant to
become established, i.e. to grow to a size comparable to the host
population. And what is the population composition then? 
Already the simplified model of two competing populations we consider,
will require new mathematical techniques and lead to insightful results.
We show that the deterministic approximation with a random initial condition 
is valid for times $[ K/ ] +n$ with any fixed $n $ and a large $K$.
However, unlike in the classical case on deterministic approximation, {{cite key="Ku70" text="Ku70"}} and {{cite key="B79" text="B79"}}, 
some stochasticity remains and enters as a random initial condition. 

### The Bare Bones evolutionary model.

 
This simple but basic model of species reproducing under interaction
with their environment was introduced in {{cite key="KleVa" text="KleVa"}}. It builds upon
asexual binary splitting and evolves in discrete time. Thus, each 
individual either gets two children in the next generation or none.
However, interaction with environment and population size is allowed - in
contrast to classical stochastic approaches - but drastically condensed.
Following the idea of Malthus, populations reach sizes proportional
to available resources, and we assume that the 
the habitat is characterised by a carrying capacity, $K>0$,
thought of as large. Given the population size, individuals reproduce independently. 
 Initially only the resident, wild-type, population is present and,
 at population size $z$, the individual probability of successful splitting 
is taken to be $a_1 K/(a_1 K + z)$. Here $a_1$ is a constant, which
determines the population size at its
macroscopic (quasi-)equilibrium: when $z=a_1 K$, the probability of
splitting is $1/2$. On the average, thus, a population of this size
produces one child per individual. As a result, the population size
fluctuates around this (quasi-)steady state for what is presumably a
very long time, cf. {{cite key="JKling" text="JKling"}}.

In that stage, the population will experience its first mutation giving rise to
a new population. The new, mutant population starts from a single individual,
its ancestor. The basis of adaptive dynamics can then be said to be
furnished by the branching mechanism, which forces the new population
to either die out or else embark on exponential growth, in
which case the old resident dies out, or the two populations will
coexist for a time span that turns out to be exponential in the carrying capacity. 

Mathematically, this dynamics can be described as follows. 
The branching process starts from a pair of positive integers
$(0)=(Z_1(0),Z_2(0))$, the first component denoting
the size of the resident and the second that of the mutant population,
at time 0, when the mutation appears. We assume that the established
original population is at equilibrium at the moment of invasion $n=0$,
$Z_1(0)=[a_1K]$, and $Z_2(0)=1$. Each population
develops by binary splitting with probabilities dependent on the numbers of cells, with
transitions from generation $n$ to $n+1$ described by the recursion 

(n+1)=( Z_1(n+1),Z_2(n+1)) =(
_k=1^Z_1(n)_1 (n,k),
_k=1^Z_2(n)_2 (n,k)).

The random variables $_i(n,k) 0,2 $ are 
independent, given the preceding, and only depend upon the last
generation $(n)$, with probabilities 

( _1(n,k)=2| (n)) &=&
a_1Ka_1K+Z_1(n)+ Z_2(n), ( _2(n,k)=2| (n)) &=&
a_2Ka_2K+ Z_1(n)+Z_2(n),

where $a_2>0$ is the parameter, which controls the mutant equilibrium population size, and $$ is 
the interaction coefficient, assumed to satisfy
$0<<1$. The biological meaning of $$ is that cells of one
type encroach less upon the reproduction of the other cell type than do cells of the same
type. That $$ is the same in both probabilities means that influence is symmetric between the cell types. 

In the absence of mutants, the established population thus has a
critical reproduction, whereas the mutant population starts
supercritically, provided $a_2> a_1$, as is assumed throughout the paper, see below.

### Stochastic nonlinear dynamics for the evolution of the density.

Important insights into the behaviour of populations with state
dependent reproduction and large carrying capacity is provided by
their density process, {{cite key="Kleb84" text="Kleb84"}}, {{cite key="Kleb93" text="Kleb93"}}. It allows
representation of the process as having stochastic nonlinear dynamics,
which can be separated 
into a deterministic part and a random perturbation. 
This is useful not only for the mathematical analysis but also for
the biological interpretation.

The density process is the population sizes relative to $K$
$$
(n)=(X_1(n),X_2(n)):=(Z_1(n)/K,Z_2(n)/K).
$$
Note that the splitting probabilities (and hence the
offspring distributions) in are in fact
functions of the density; denoting the density state by $=(x_1,x_2)$ we see that 

(_1(n,k)=2| (n) = ) &= a_1a_1+x_1+ x_2, (_2(n,k)=2| (n) = )& =a_2a_2+ x_1+x_2.

Accordingly, the offspring mean $()= (m_1( ),
m_2( ))$ at $$ is also a function of the density

m_1() &=(_1(n,k)| (n)= )=2a_1a_1+x_1+ x_2, m_2() &=(_2(n,k)| (n)= )=2a_2a_2+ x_1+x_2.

The underlying deterministic dynamics 
 
(n+1)= ( (n)),

is determined by the function 
$()=(f_1(), f_2())$,

f_1( ) &= x_1 m_1()= a_1+x_1+ x_2, f_2() &= x_2 m_2() = a_2+ x_1+ x_2.

This can be easily seen from by writing the density process as

X_1(n+1) &= X_1(n)m_1( (n)) + K_j=1^KX_1(n)(_1(n,j)-m_1( (n))) 
 X_2(n+1) &= X_2(n) m_2((n)) + K_j=1^KX_2(n)(_2(n,j) -m_2( (n) )).

The first term on the r.h.s. of gives the deterministic dynamics , 
and the second term acts as the random perturbation, 

(n+1) =((n))+ (n+1,_n),

with 
$$
_i(n+1, )= K_j=1^K x_i(_i(n,j)-m_i()), i=1,2.
$$
These random variables have zero mean and variance $4x_ip_i()(1-p_i())$, where $p_i()$ are the splitting probabilities. 
Therefore the random noise term in is of order
$1/ K$ and the density process can indeed be viewed as generated
by a nonlinear dynamical system, perturbed by a small random disturbance.

Note that in the view of the above discussion, the trajectory of the deterministic system 
depends on $K$ through the initial condition . Similarly, the process generated by the stochastic 
dynamics , depends on $K$ through and the noise term. Whenever appropriate, we will leave 
this dependence implicit, omitting it from the notation.
 

### Deterministic dynamics 

If we neglect the small random noise in , we obtain the deterministic dynamics . 
Fixed points (solutions to $()= $) play an important role in the behaviour of such systems. The trajectories are repelled from the unstable fixed points and attracted to the stable ones. Our system, generated by the function $()$ in , has four fixed points,

&^=(0,0) & & &^=(a_1,0) & & &^ = (0,a_2) & & &^ =(1-^2, 1-^2) & & 

Since we are concerned with both populations, the relevant case is
when both coordinates of are nonnegative. This is true if the
following co-existence condition holds

a_1- a_2>0, ; ;a_2- a_1>0.

It is easy to see by examining the Jacobian matrix $ ()$, see below, that the point 
 is stable, and unstable. The points and are saddle points, 
that is, stable in one direction and unstable in another. In our theory the point 
 plays a special role due to proximity of
the initial condition $( [a_1 K] K, 1 K)$. In the absence of a mutant, $a_1$
is the stable equilibrium for the resident population, and $0$ is unstable for the mutant population. 

### The large capacity limit of the stochastic dynamics.

A rigorous treatment for neglecting small noise is given by 
the classical results in perturbation theory of dynamical systems, see
e.g. {{cite key="Ku70" text="Ku70"}}, {{cite key="B79" text="B79"}}, {{cite key="FW84" text="FW84"}}, {{cite key="Kif88" text="Kif88"}}. 
They assert that as the noise converges to zero, that is, when $K$,
the trajectory of the stochastic system converges on any bounded time interval to that of the
deterministic dynamics , started from the initial condition $(0) = _K ^K(0)$.
Namely, for an arbitrary but fixed integer $N$,

_n N |^K(n)-(n)|0.

In our setup, the initial condition turns out to be the fixed point ,
$$
(0) =_K ^K(0)=_K ( K, 1 K)= (a_1,0)=^.
$$ 
Therefore the corresponding limit trajectory is constant, $(n)=^$ for all $n=1,2,...$
Consequently, the limit fails to provide any information on the transition 
to a new coexistence equilibrium. We shall see that if such a transition occurs, it
becomes visible much later, at a time increasing with $K$, in fact, of order $ K$. 

Recently, limit theorems, capable of capturing this transition, were obtained in
{{cite key="BHKK15" text="BHKK15"}}, {{cite key="BCK16" text="BCK16"}}, {{cite key="CJK18" text="CJK18"}}, {{cite key="BCHK" text="BCHK"}}. They involve 
a time shift which grows logarithmically in $K$. 
In {{cite key="BHKK15" text="BHKK15"}} this shift is random and the process is
approximated by the trajectory of the deterministic system with a random shift. We have learnt from a referee that
a precursor to random shift theory in {{cite key="BHKK15" text="BHKK15"}} in the context of epidemic models can be found in {{cite key="Metz" text="Metz"}}, where precise conjectures were stated and later proved in an unpublished manuscript for the simple SIR epidemic model, {{cite key="Altman" text="Altman"}}, {{cite key="Mollison" text="Mollison"}}. 

In {{cite key="BCK16" text="BCK16"}}, {{cite key="CJK18" text="CJK18"}}, {{cite key="BCHK" text="BCHK"}}, the shift is deterministic, and converges to a trajectory of 
, started from a random initial condition. 
While the two approaches, the random shift and the random initial condition, are related, they are not equivalent. 
The main building block in the random initial condition theory is a
certain scaling limit of the deterministic flow, which
does not appear in the random shift theory. Existence of this limit
was so far established only in the one dimensional case. 

This work is
the first such result in two dimensions. Having established it, we
can complement the ``random shift'' picture in {{cite key="BHKK15" text="BHKK15"}} with that of ``random initial condition'' for the Bare Bones model. Recently heuristics for similar random initial conditions for selective sweeps in large populations in one dimension were given in {{cite key="ML" text="ML"}}. Other stochastic approaches involving 
carrying capacity can be found in {{cite key="L05" text="L05"}}, {{cite key="L06" text="L06"}}.

## Main results

In what follows we consider the stochastic process generated by or, equivalently, 
by . As mentioned in Introduction, the resident population initially has a critical reproduction, 
and is at equilibrium, when a single mutant appears, so that . 
Even though the probability of a mutant present at any time $n$ is positive, $(X_2^K(n) >0)>0$, we do not say that it 
established itself until its numbers are proportional to its carrying capacity, in other words proportional to $K$. This can be formalized as
$$
_K X_2^K(n) >0.
$$

For example, as we have seen above for any fixed $n$ as $K$. 
This conveys that the mutant is not established by any fixed time $n$. We show however, that it may
establish itself at a time, which grows logarithmically with $K$.
More precisely, we prove that at time $[b K]$ with a certain constant $b$, 

 _K X_2^K([b K]) >0, ; ;( , , _K X_2^K([b K])<),

whereas for $0< r < b$,

_K^K([r K]) ^,

and, therefore, 
$
X_2^K ([r K]) 0,
$
in particular. 

The logarithmic order of time of the mutant's establishment can be roughly explained as follows. As the process starts near 
, the state dependent splitting probabilities can be approximated, at least initially, by their values at 
, giving probabilities of division $1/2$ and $ a_2 /( a_2+ a_1)$ for the resident and the mutant populations 
respectively. Note that due to coexistence condition , the mutant process is supercritical with mean 
$$ = a_2+ a_1 >1.$$ 
Hence it grows at the rate , and it takes time 
$$
b K+O(1), b:=
$$
for it to grow to the size 
proportional to $K$, as $K$. In fact, this heuristics is correct, and made precise in the following result, which implies both 
 and . We denote the fractional part of $x _+$ by $ x $.

 
There exist a non-degenerate scalar random variable $W 0$ and a function $()$, whose entries are positive on 
the open half-plane $ _+$, such that

^K ([b K]) - (^- _ K 0 W

) 0.

In particular, along the subsequence of exact powers $K_j = ^j$, $j$, 
$$
^K_j (b K_j) ( 0 W

).
$$
 
 
Let us now detail about the random variable $W$ and the function $()$ appearing in this theorem. 
The approximate mutant process, mentioned in the heuristic explanation above, has the same splitting probability as 
the mutant component of $(n)$ at . 
More precisely, it is a supercritical Galton-Watson binary splitting, started with a single ancestor, $Y(0)=Z_2(0)=1$, and for $n 1$
defined iteratively by

Y(n+1) = _j=1^Y(n) (n,j),
 
where the offsprings $(n,j) 0,2 $ are i.i.d. random variables with the constant splitting probability 
$((n,j) = 2)=/2$. 

It is well known that $W(n) = ^-n Y(n)$ is a non-negative martingale. As such it converges almost surely to a limit,
$$W=_n W(n),$$
which is the random variable appearing in . 

 
The function $()$ in Theorem is the limit of the $n$-fold iterated map 
along the unstable manifold of the dynamics in .

 Under the basic assumptions stated,
the limit 

()= _n ^n(^+/^n), _+ 

exists, and the convergence is uniform on compacts.

 
 1) It is easy to see that $()$ solves the Abel functional equation $()=((/))$, subject to 
$( 0)=x^$. While much is known of such equations in one dimension, in higher dimensions the 
theory is more involved.

2)
Numerical calculations indicate that $()$ is constant with respect
to the resident population component $x_1$, see Figure . 
This is consistent with the criticality of that population at the density $a_1$: 
the global stability of the monomorphic dynamics makes those perturbations shrink to 0 when $$ is iterated.

The next result describes the density process after establishment of the mutant, at times $[b K]+n$, $n= 1, 2, ...$; it shows that 
the population composition is governed by the deterministic nonlinear dynamics started at the random point,
as illustrated on Figure . Furthermore, it equally holds when $n$ is a negative integer.
Denote the random vector appearing in Theorem by
$$
(K) =(^- _ K 0 W

).
$$

 
For any $n $, 
$$
^K([b K]+n)- ^n ((K) ) 0.
$$

The next corollary to Theorem answers the question what is the probability of the successful establishment of the mutant? Since the argument is short we present it here.
It is known that $(W=0)$ is exactly the extinction probability of the Galton-Watson process $Y(n)$. It is easily calculated to be $2/-1$. But on the event $ W=0 $,
$((0,W))=((0,0))=^$. 
Since on the complimentary event $W>0$, and $_2((0,w)) >0$ for $w>0$, we have the following corollary of .
 
With probability $2(1-^-1)$ the mutant establishes itself alongside the large original population. 
 

 

## Proofs

### A preview

The proof is inspired by the observation that supercritical populations, which start from a small number of individuals 
and develop on a habitat with a large but bounded capacity, grow initially as the Galton-Watson supercritical branching 
and then follow closely a deterministic curve, determined by the underlying nonlinear dynamics. This heuristics dates back at least 
to 50's, e.g., {{cite key="Kendall56" text="Kendall56"}} and {{cite key="Whittle55" text="Whittle55"}}, and the already mentioned {{cite key="Metz" text="Metz"}}. A rigorous proof for epidemics is given in {{cite key="Mollison" text="Mollison"}}, and in a wider context the rigorous implementations are relatively recent, see 
{{cite key="BHKK15" text="BHKK15"}}, {{cite key="BCK16" text="BCK16"}} and {{cite key="CJK18" text="CJK18"}}. 

Let us briefly sketch the ideas. The main ingredient is the Galton-Watson branching process $(n)$,
whose components mimic the behaviour of those of $(n)$ at the moment of mutant's appearance, that is, around the equilibrium 
point . Thus its first, resident component $Y_1(n)$ is critical and starts at $[a_1K]$ and its second, mutant
component $Y_2(n)$ is supercritical with the offspring mean $$, and it starts from a single individual. 
The two processes $(n)$ and $(n)$ are constructed on the same probability space and are coupled in such a way, 
that they remain close at least until time $n_c = [_ K^c]$ with some fixed constant $c (1/2,1)$. 

Following the above heuristics the density $(n) = (n)/K =: (n)$ is approximated by gluing the linearized 
stochastic process with the deterministic nonlinear dynamics,
$$
 (n) = 
 (n) & n n_c ^n-n_c( (n_c)) & n>n_c

$$ 
where $ (n) := (n)/K$ is the density of the Galton-Watson branching. 
The assertion of Theorem follows if we show that 

0.7

 the process $ (n)$ does indeed approximate the target density $ (n)$
at time $n=[_ K]==n_1$, 

(n_1) - (n_1) 0,

 and the approximation $ (n)$ behaves asymptotically as claimed in Theorem , 

 (n_1) -
(^- _ K 0 W

) 0.

 

The main technical difficulty in proving is to control the difference $(n) - (n)$
on the time interval $[0,n_1]$, which itself grows with $K$. It turns out that the usual 
technique, based on straightforward linearization of the dynamics, does not provide bounds sharp enough in this case. 
Instead we construct a suitable coupling in Section , which involves several additional auxiliary Galton-Watson processes. 

The key to the limiting expression in is the representation 

&
^n_1-n_c ( (n_c)) = &
^n_1-n_c (^+ ^- _ K ^-(n_1-n_c)^-n_c( (n_c)-K ^ )).
 

It shows that the convergence in Theorem follows once we prove the limit of Theorem 
and check that 

^-n_c( (n_c)-K ^ )(0,W).

The random variable $W$ is the martingale limit of the supercritical branching $Y_2(n)$, cf. .
The most challenging element of the proof of this part is convergence , see Section below.
Previously, it has been proved in {{cite key="CJK18" text="CJK18"}} in dimension one, and analysis in higher dimensions, in our case two, 
requires a completely different approach. When convergence is proved, the assertion of Corollary 
follows by continuity of $()$. 

The limit in equation can be proved in a similar way: note that in this case, cf. 

&
^n_r-n_c ( (n_c)) = &
^n_r-n_c (^+ ^- _ K ^-(n_r-n_c)^-(n_1-n_r)^-n_c( (n_c)-K ^ )),
 
where, in view of ,
$$
^-(n_1-n_r)^-n_c( (n_c)-K ^ ) 0.
$$
We omit the proof of this part, which closely follows that of Theorem with obvious adjustments.

### The limit $ 
 
In this section we construct limit , by means of a convergent telescopic series. 

 

#### An auxiliary recursion in dimension one

 
Let us start with an auxiliary one dimensional quadratic recursion 

x_m,n = x_m-1,n(1+C x_m-1,n), m = 1,...,n

subject to initial condition $x_0,n=x/^n$ with $x>0$, where $C 0$ and $>1$ are constant coefficients. 
In what follows we will need the following estimate on its solution.

 There exists a finite function $:_+ _+$, such that 

x_m,n (x) ^m-n, m=1,...,n.

Let us first note that no generality will be lost if $C=1$ is assumed. Indeed, if is multiplied by $C$, 
the recursion 
$$
 x_m,n = p( x_m-1,n), m=1,...,n
$$
with $p(x)= x(1+x)$ is obtained for the rescaled sequence $ x_m,n = C x_m,n$.
Hence if holds for $ x_m,n$ with some $ (x)$, then it holds for $x_m,n$ 
with $(x) := C^-1 (Cx)$. From here on we set $C=1$. 

Since 
$
x_m,n x_m-1,n, 
$
proving the desired bound amounts to showing 

_n x_n,n<, x 0.

To this end, consider the Schr "oder functional equation 

(f(x))=s(x), x [0,)

where $s=:1/ (0,1)$ and $f(x)=- 1 2$ is the inverse of the parabola $p()$ on $_+$. 
The function $f(x)$ satisfies the following conditions 

 $f$ is continuous and strictly increasing on $[0,)$

 $f(0)=0$ and $0<f(x)<x$ for $0<x<$

 $f(x)/x s$ as $x 0+$

 $f(x)$ is concave (and therefore $f(x)/x$ is decreasing on $_+$)

 for all $ >0$ 
$$
_0^ x^2dx<.
$$

Under these conditions {{cite key="S69" text="S69"}} shows that the limit 
$$
(x):= _n s^n, x [0,)
$$
exists, solves and satisfies the following properties 

 $0<(x)<$ on $(0,)$ (nontrivial limit), $(0+)=0$

 $(x)/x$ is monotone on $(0,)$

 
$
'(0+)=1
$

 $(x)$ is invertible

Changing the variable in to $y=f(x)$, we get
$$
(y)=s(p(y)), y _+,
$$
and, inverting, we obtain the conjugacy 
$$
p(y) = ^-1( (y)).
$$ 
Hence 
$$
x_n,n = p^n(x/^n) = ^-1(^n (x/^n)) ^-1(x '(0+)) = ^-1(x).
$$
In particular, and, therefore also , hold. 

#### Properties of $()$.

Let us summarize some relevant properties of the function $()$, which governs the deterministic dynamics in . 
Since $f_1()-x_1$ and $f_2()-x_2$ change signs across the lines $x_1+ x_2 =a_1$ and $ x_1 + x_2 =a_2$ respectively, as shown at the phase portrait Figure , the coexistence equilibrium is globally stable. The local behaviour around the unstable fixed point is determined 
the Jacobian of $()$ at ,

A:= D ( ^)
=
 1 2 & -2 0 & 
, ; ; = m_2(^)= a_2+ a_1 .

To study perturbations around it will be convenient to consider the translation 

():= (^+)-^,

with $()=$ and Jacobian $D ,()=A$. 
In particular, existence of the limit follows from that of $_n ^n()$.

Note that for $x_1 [x^_1, )$ and $x_2 [0,x^_2]$, formulas for the entries of the function 
$()$ and the configuration of the fixed points imply 
$$
f_1( ) = a_1+x_1+ x_2 2x^_1a_1a_1+x^_1+ x^_2=x^_1 

$$
and 
$$
f_2() = a_2+ x_1+ x_2 2x_2^a_2a_2+ x_1^+ x_2^=x_2^.
$$
Hence the subset $ E := [x^_1, ) [0,x^_2]^2_+$ is forward invariant under $()$, namely, 
$( E) E$.
Then by the subset 
$$
E = [x^_1-a_1, ) [0,x^_2] _+
$$ 
is forward invariant under $()$. 
 
In what follows, $ | |$ stands for the $_$ norm for vectors and 
the corresponding operator norm for matrices. 
In particular, the matrix $A$ defined in satisfies $ |A |= >1$.
The linear subspace $E_0 = ^2: x_2=0 $ is invariant under $A$ and 

_ E_0 | |= 1 2.

Below $C$, $C_1$, etc. stand for constants, which depend only on $a_1$, $a_2$ and $$
and whose values may change from line to line. 

The first coordinate of $()$ can be written as 

g_1() = & 2a_1 +x_1+ x_2-a_1 = 2a_1 +x_1+ x_2
-
2a_1 +x_1+ x_2 = &
 1 2 x_1 ( 
1
- 2a_1 +x_1+ x_2 )
- 2 x_2(1-
2a_1 +x_1+ x_2
),

and, similarly, 

g_2() = x_2(1- a_2 + a_1+ x_2+ x_1 ). 

Hence $()$ has the form 

() = (I-B())A 

where matrix $B()$ satisfies the bound

 |B() | C | |, E

with a constant $C$.
Similar calculation also shows that for $, E$

g()-g() = (A+F(,))(-)

where matrix $F(,)$ satisfies 

 |F(,) | C ( | | | |).

These formulas and the bound from Lemma give the following growth estimate.

For any $ _+$ and all $n$ large enough, 

 |^m(/^n) | ( | |) ^m-n, m=1,...,n

with a finite function $(r)$, $r 0$.

For any $ _+$ and all $n$ large enough $/^n E$ and, since $E$ is invariant, 
for all $m$. Hence by , the sequence $_m,n=^m(/^n)$ satisfies 

 |_m+1,n | = & | (_m,n) | = |
(I-B(_m,n))A _m,n
 | & | I-B(_m,n) | |A | |_m,n | |_m,n | (1+C |_m,n |).

By induction $ |_m,n | x_m,n$, where $x_m,n$ solves subject to $x_0,n= | |/^n$, 
and the claim follows from Lemma .

#### Proof of Theorem 

We will argue that the increments of are absolutely summable, uniformly over compacts in $ _+$. 
Let $n$ be large enough so that $/^n E$ and therefore, by invariance, for all $m 1$.
Consider the array 
$$
^m(/^n+1) - ^m-1(/^n), m=1,...,n.
$$
For $m=1$, due to , 

 (/^n+1)- /^n = , & A /^n+1- /^n-B(/^n+1)A /^n+1 = &
^-n( A/ -I) + ^-2n _n =: ^-n + ^-2n _n,

where $ E_0$ and, in view of , $_n$ is a sequence of vectors, whose norm is bounded 
uniformly in $n$.
Both vectors $$ and $_n$ depend continuously on $$, which is omitted from the notations.

For $m 1$, implies 

& 
^m+1(/^n+1) - ^m(/^n) = ^m (/^n+1) - ^m-1(/^n) = &
(A + F(^m (/^n+1),^m-1(/^n)))(^m (/^n+1)-^m-1(/^n))

and, letting $
F_m,n := F(^m (/^n+1),^m-1(/^n)) 
$
, we get

^n+1(/^n+1) - ^n(/^n) = 
 _m=1^n
(A + F_m,n)
 (^-n + ^-2n _n).

 
Since $ |A |=$, by virtue of and 

&
 |
 _m=1^n
(A + F_m,n)
 ^-2n _n 
 | 
^-2n |_n | _m=1^n ( |A |+ |F_m,n |) &
^-2n C_1 _m=1^n (+ C ( |^m (/^n+1) | |^m-1(/^n) |)) &
^-2nC_1 _m=1^n (+ C_2 ^m-n)= 
^- nC_1 _m=1^n (1+ C_2 ^m-n-1) C_3^- n,

where constants $C_j$'s depend continuously on $ |x |$.

Let us now bound the remaining term in . To this end, observe that

_m=1^n(A + F_m,n) = & _m=2^n(A + F_m,n) F_1,n + &
_m=3^n(A + F_m,n) F_2,n A + & 
_m=4^n(A + F_m,n) F_3,n A^2 + + & (A + F_n,n)F_n-1,nA^n-2 + F_n,n A^n-1 + A^n.

Since $ E_0$ and $E_0$ is invariant under $A$, we have $ |A^k | (1/2)^k | |$ due to
. Therefore for all $k=0,...,n-2$

&
 |_m=k+2^n(A + F_m,n) F_k+1,n A^k |
 &
(1/2)^k | | |_m=k+2^n(A + F_m,n) F_k+1,n | &
C_1 (1/2)^k |F_k+1,n | _m=k+2^n( |A | + |F_m,n |) &
 C_2 (1/2)^k | |^k-n _m=k+2^n( + C | |^m-n) &
 C_3 (1/2)^k _m=k+2^n(1 + C_4^m-n) &
 C_3 (1/2)^k ( C_4_m=k+2^n ^m-n ) C_5 (1/2)^k ,

where all $C_j$'s depend continuously on $$.
Consequently
$$
 | _m=1^n
(A + F_m,n)
 ^-n 
 | C_6 ^-n.
$$
Plugging this and into yields 
$$
 |^n+1(/^n+1) - ^n(/^n) | C_7 ^-n,
$$ 
where $C_7$ depends continuously on $$. This implies that converges as $n$, uniformly on compacts. 
Existence of the limit $()$ in now follows from , and Theorem is proved. 

 

### The main approximation

In this section we construct the random variable $W$ and prove 
convergence . To this end, let $U(n,j)$ and $V(n,j)$ be i.i.d.
random variables distributed uniformly over the unit interval $[0,1]$ and define $_1(n,j)$ and $_2(n,j)$ in 
as 

_1(n,j)= , & 2 1 U(n,j) a_1K+Z_1(n)+ Z_2(n) , _2(n,j) = , & 2 1 V(n,j) a_2K+ Z_1(n)+ Z_2(n) .

Define Galton-Watson branching process $(n)$ with components 

Y_1(n+1) =& _j=1^Y_1(n) 2 1 U(n,j) 1 2 , Y_2(n+1) =& _j=1^Y_2(n) 2 1 V(n,j) 12 ,

subject to $Y_1(0) = [a_1 K]$ and $Y_2(0) = 1$, and the corresponding density process $(n)=(n)/K$. 
Note that $Y_2(n)$ coincides in distribution with the process defined in 
and 

^-n Y_2(n)W.

Finally, for a fixed constant $c ( 1 2,1]$ define 
$$
n_c(K) := [_ K^c] = .
$$ 
In particular, $n_1(K) = [b K] = $, cf. Theorem . 

 As explained in Section , the limit follows from and .

#### Proof of 

Since 
$
 Y_1(n)=[a_1 K] 
$
and 
$
 (Y_1(n)) n a_1K
$ we have
 
 ( Y_1(n_c)-a_1 K )^2 a_1 K _ K^c

and hence for any $c ( 1 2,1)$, 

^-n_c ( Y_1(n_c)- a_1 K ) 0.

This along with implies , and in view of 
representation , the limit in follows 
by the continuous mapping theorem and the uniform convergence in .

#### Proof of 
Since 
$$
 |(n_1) - (n_1) | , 
 |(n_1)-^n_1-n_c ((n_c)) |+ 
 |^n_1-n_c ((n_c))- ^n_1-n_c((n_c)) |
$$
it suffices to prove that

 |(n_1)-^n_1-n_c ((n_c)) | 0

and 

 |^n_1-n_c ((n_c))- ^n_1-n_c( (n_c)) | 0.

 

Let us first prove .
Recall that the density process $(n)=(n)$ solves ,
$$
(n) = ((n-1)) + 1 K (n),
$$
and hence the difference $(n) := (n)-^n-n_c ((n_c))$ satisfies 
$$
(n) = ((n-1)) -((n-1)-(n-1)) +
 1 K (n), n> n_c
$$
subject to $(n_c)=0$. A direct calculation shows that the Jacobian of $()$ is bounded
$$
 := _ ^2_+ |D , () |_ (, 2],
$$ 
Hence $()$ is $ $-Lipschitz on $_+^2$ with respect to $_$ norm and 
$$
 |(n) | , |(n-1) |+ 1 |(n) |.
$$
Let $:= _ > 1$, then 

 |(n_1) | & 
 1 K _j=n_c^n_1 ^ , n_1-j |(j) | &
 1 K (n_1-n_c)^n_1-n_c _j n_1 |(j) | 
C K^(1-c) - 1 2_K^1-c 0,

where convergence holds if $c$ is chosen close enough to $1$. 
This proves . 

To check ,
write 

&
 |^n_1-n_c ((n_c))- ^n_1-n_c((n_c)) |= &
 | ^n_1-n_c (^+^- _ K ^-(n_1-n_c) ^-n_c((n_c)-K^) ) &
 -^n_1-n_c (^+^- _ K ^-(n_1-n_c) ^-n_c((n_c)-K^) )
 |.

Since, by and , the sequence converges 
to $(0,W)$ in probability and, by Theorem , the sequence converges uniformly on compacts to $()$, it suffices to show that 
$$
^-n_c |(n_c)-(n_c) |0,
$$
that is,

K^-c|Z_j(n_c)-Y_j(n_c)| 0, j=1,2,
 
where $c ( 1 2, 1)$ has been already fixed in the previous calculations. 
We prove for $j=2$, omitting the similar proof for the case $j=1$.

To this end, choose arbitrary constants 
$$
_1, _1u, _2 (c,1) ( 1 2 ,1), 
$$
and, using the same random variables $U(n,j)$ and $V(n,j)$ as in , define two 
additional auxiliary Galton-Watson branching processes $(n)$ and $(n)$ with the entries 

& 
L_1(n) = _j=1^L_1(n-1)2 1 U(n,j) 1 2 r^-_K , L_1(0)=[a_1K], &
U_1(n) = _j=1^U_1(n-1)2 1 U(n,j) 1 2 r^+_K , U_1(0)=[a_1K],

where 
$$
r^-_K := a_1+ a_1(1+ K^_1u-1)+ K^_2-1 < 1

 
r^+_K := 2a_1 a_1+ a_1(1- K^_1-1) > 1,
$$
and 

& 
L_2(n) = _j=1^L_2(n-1)2 1 V(n,j) 12 ^-_K , L_2(0)=1, &
U_2(n) = _j=1^U_2(n-1)2 1 V(n,j) 12 ^+_K , U_2(0) =1,

where 
$$
^-_K = a_2+ a_1 (1+K^_1u-1) +K^_2-1< 

^+_K = a_2+ a_1 (1-K^_1-1)>.
$$
 
Define the exit times

^1 
&
= n: Z_1(n) a_1 (K-K^_1 ) ,
 ^1u 
&
= n: Z_1(n) a_1 (K+K^_1u ) , 
 ^2 
&
= n: Z_2(n) K^_2 .

The random variable 
$
 = ^1 ^1u ^2 
$ 
is a coupling time for the above processes, in the sense that
$$
(L_2(n) Y_2(n) U_2(n))=1, 
$$ 
and 
$$
 n L_2(n) Z_2(n) U_2(n) .
$$
Hence 
$$
|Z_2(n) - Y_2(n)| 
 (U_2(n) - L_2(n))
+ |Z_2(n) - Y_2(n)|.
$$
Convergence for $j=2$ holds, if we show that 

K^-c(U_2(n_c) - L_2(n_c)) 0,

and 

 ( < n_c)0,

since $ K^-c|Z_2(n) - Y_2(n)| < n $ for any $>0$.

 The limit in holds, since 

&
K^-c (U_2(n_c)- L_2(n_c)) 
 (^+_K/)^n_c-(^-_K/)^n_c (^+_K/)^n_cn_c
 & C , |K^_1-1+K^_1u-1+K^_2-1| 
(1+ O(K^_1-1))^_ K^c_ K^c 0.

It is left to prove . Since 
$$
( < n_c) (^1 <n_c) + (^1u <n_c) + (^2 <n_c),
$$
it suffices to check that each of the exit times, c.f. , 

^1() & = n: Z_1(n) a_1 (K-K^ ) , ^1u() & = n: Z_1(n) a_1 (K+K^ ) , 
 ^2 () & = n: Z_2(n) K^ ,

satisfy 

&
(^1() n_c ) 0, &

(^1u() n_c ) 0, &

(^2() n_c ) 0, 

for any $ ( c , 1)$. 
To this end, we can reuse the auxiliary processes $(n)$ and $(n)$, defined above, with appropriately chosen 
parameters $_1$, $_1u$ and $_2$.
Define exit times

^2 &= n: U_2(n) K^_2 , ^1u &= n: U_1(n) a_1(K+K^_1u) , ^1 &= n: L_1(n) a_1(K-K^_1) .

To prove , we can choose $_1 = _1u=_2 = $.
By construction, 
$$
 ^2() <n_c ^2< n_c ,$$
and therefore 

&
(^2() < n_c) (^2<n_c) = (_n n_cU_2(n) K^_2) = &
((_K^+)^-n_c_n n_cU_2(n)(_K^+)^-n_cK^_2) &
(_n n_c(_K^+)^-n U_2(n)(_K^+)^-n_cK^_2) 
(_K^+)^n_cK^-_2 C K^c-_2 0,
 
where $$ holds by Doob's inequality , applied to the martingale $(_K^+)^-n U_2(n)$.

To prove , let us choose $c < _1u=_2 < _1=$. 
By construction, 
$$
 ^1u() < n_c ^1u<n_c ,
$$ and since 
the process $[a_1K]-L_1(n)$ is a submartingale, 

&
(^1()<n_c) (^1<n_c) = (_n n_cL_1(n) a_1 (K-K^_1)) = & 
(_n n_c([a_1K] -L_1(n)) a_1 K^_1 -1) C K^-_1 |[a_1K]-L_1(n_c)|
 &
C K^-_1 | [a_1K] - L_1(n_c)|
+
C K^-_1,

where $$ is another variant of Doob's inequality and $$ 
holds by the Jensen inequality. 
The first term satisfies

&
 K^-_1 |[a_1K]- L_1(n_c)|
= 
 K^-_1 [a_1K] |1- (r^-_K)^n_c| &
 C_1 K^1-_1 |1- (1- K^_1u-1- a_1K^_2-1)^n_c| & C_2 K^1-_1 (K^_1u-1+K^_2-1) n_c C_3 
 (K^_1u-_1 + K^_2-_1 ) _ K 0,

where the convergence holds by the choice $_1u=_2<_1$. 
The second term satisfies
$$
K^-_1 K^-_1 a_1 K n_c (r^-_K)^n_c C K^ 1 2-_1_ K 
0.
$$

Finally, to prove , let us choose $c< _2 = _1 < _1u=$, then 

&
(^1u()< n_c ) (^1u< n_c) = (_n n_cU_1(n) a_1 (K+K^_1u)) &
(_n n_c((r^+_K)^-n U_1(n) -[a_1K] ) 
[a_1K] ((r^+_K)^-n_c-1)+a_1(r^+_K)^-n_cK^_1u ) &
C_1 K^-_1u |(r^+_K)^-n_c U_1(n_c) -[a_1K]| C_2 K^-_1u &
C_3 K^-_1u a_1K n_c (r^+_K)^2n_c C_4 K^ 1 2-_1u_ K^c0,

where $$ holds since $_1u > _1$ and we used Doob's inequality as before. 
This verifies and, in turn, for $j=2$. 
The proof for $j=1$ is done similarly and follows. This completes the proof of .

We are grateful to referees for comments and suggestions that lead to improvement of the paper.

27
[1]#1
[1]#1
URL 
 urlstyle
 [1]DOI #1
 DOI 
 
[2][]#2

Altmann M (1993) Limits of stochastic epidemics in large populations,
 unpublished manuscript

Baker J, Chigansky P, Hamza K, Klebaner FC (2018) Persistence of small noise
 and random initial conditions. Adv in Appl Probab 50(suppl. A):67--81,
 ,
 ://doi.org/10.1017/apr.2018.71

Barbour AD (1980) Density dependent Markov population processes. In:
 Biological growth and spread (Proc. Conf., Heidelberg, 1979), Springer,
 Berlin-New York, Lecture Notes in Biomath., vol 38, pp 36--49

Barbour AD, Hamza K, Kaspi H, Klebaner FC (2015) Escape from the boundary in
 Markov population processes. Adv in Appl Probab 47(4):1190--1211,
 ,
 ://doi.org/10.1239/aap/1449859806

Barbour AD, Chigansky P, Klebaner FC (2016) On the emergence of random initial
 conditions in fluid limits. J Appl Probab 53(4):1193--1205,
 ,
 ://doi.org/10.1017/jpr.2016.74

Champagnat N, M 'el 'eard S (2011) Polymorphic evolution sequence and
 evolutionary branching. Probab Theory Related Fields 151(1-2):45--94,
 ,
 ://doi.org/10.1007/s00440-010-0292-9

Champagnat N, Ferriare R, Ben Arous G (2002) The canonical equation of adaptive
 dynamics: A mathematical view. Selection 2(1-2):73--83

Chigansky P, Jagers P, Klebaner FC (2018) What can be observed in real time
 PCR and when does it show? J Math Biol 76(3):679--695,
 ,
 ://doi.org/10.1007/s00285-017-1154-1

Dieckmann U, Law R (1996) The dynamical theory of coevolution: a derivation
 from stochastic ecological processes. J Math Biol 34(5-6):579--612,
 ,
 ://doi.org/10.1007/s002850050022

Freidlin MI, Wentzell AD (1984) Random perturbations of dynamical systems,
 Grundlehren der Mathematischen Wissenschaften [Fundamental Principles of
 Mathematical Sciences], vol 260. Springer-Verlag, New York,
 ,
 ://doi.org/10.1007/978-1-4684-0176-9, translated from
 the Russian by Joseph Sz "ucs

Jagers P, Klebaner FC (2011) Population-size-dependent, age-structured
 branching processes linger around their carrying capacity. J Appl Probab
 48A(New frontiers in applied probability: a Festschrift for S ren
 Asmussen):249--260, ,
 ://doi.org/10.1239/jap/1318940469

Kendall DG (1956) Deterministic and stochastic epidemics in closed populations.
 In: Proceedings of the Third Berkeley Symposium on Mathematical
 Statistics and Probability, 1954--1955, vol. IV, University of
 California Press, Berkeley and Los Angeles, pp 149--165

Kifer Y (1988) Random perturbations of dynamical systems, Progress in
 Probability and Statistics, vol 16. Birkh "auser Boston, Inc., Boston, MA,
 ,
 ://doi.org/10.1007/978-1-4615-8181-9

Klebaner FC (1984) On population-size-dependent branching processes. Adv in
 Appl Probab 16(1):30--55, ,
 ://doi.org/10.2307/1427223

Klebaner FC (1993) Population-dependent branching processes with a threshold.
 Stochastic Process Appl 46(1):115--127, ,
 ://doi.org/10.1016/0304-4149(93)90087-K

Klebaner FC, Sagitov S, Vatutin VA, Haccou P, Jagers P (2011) Stochasticity in
 the adaptive dynamics of evolution: the bare bones. J Biol Dyn 5(2):147--162,
 ,
 ://doi.org/10.1080/17513758.2010.506041

Kurtz TG (1970) Solutions of ordinary differential equations as limits of pure
 jump Markov processes. J Appl Probability 7:49--58, ,
 ://doi.org/10.2307/3212147

Lambert A (2005) The branching process with logistic growth. Ann Appl Probab
 15(2):1506--1535, ,
 ://doi.org/10.1214/105051605000000098

Lambert A (2006) Probability of fixation under weak selection: A branching
 process unifying approach. Theoretical Population Biology 69(4):419 -- 441,
 ,
 ://www.sciencedirect.com/science/article/pii/S0040580906000116

Martin G, Lambert A (2015) A simple, semi-deterministic approximation to the
 distribution of selective sweeps in large populations. Theoretical Population
 Biology 101:40 -- 46, ,
 ://www.sciencedirect.com/science/article/pii/S0040580915000143

Metz JA, Geritz SA, Meszena G, Jacobs FJ, Van Heerwaarden JS (1996) Adaptive
 dynamics: a geometrical study of the consequences of nearly faithful
 reproduction. In: van Strien S, Verduyn Lunel S (eds) Stochastic and spatial
 structures of dynamical systems, A'dam, North-Holland, pp 183--231

Metz JAJ (1978) The epidemic in a closed population with all susceptibles
 equally vulnerable; some results for large susceptible populations and small
 initial infections. Acta Biotheoretica 27(1):75--123,
 , ://doi.org/10.1007/BF00048405

Mollison D (ed) (1995) Epidemic models: their structure and relation to data,
 vol 5. Cambridge University Press

Sagitov S, Mehlig B, Jagers P, Vatutin V (2013) Evolutionary branching in a
 stochastic population model with discrete mutational steps. Theoretical
 Population Biology 83:145 -- 154,
 ,
 ://www.sciencedirect.com/science/article/pii/S0040580912000913

Seneta E (1969) On Koenigs' ratios for iterates of real functions. J Austral
 Math soc 10:207--213

Shiryaev AN (1996) Probability, Graduate Texts in Mathematics, vol 95, 2nd edn.
 Springer-Verlag, New York, ,
 ://doi.org/10.1007/978-1-4757-2539-1, translated from
 the first (1980) Russian edition by R. P. Boas

Whittle P (1955) The outcome of a stochastic epidemic---a note on Bailey's
 paper. Biometrika 42:116--122

## Bibliography

- {{cite key="KleVa" text="KleVa"}}  ().
- {{cite key="DL96" text="DL96"}}  ().
- {{cite key="Metz96" text="Metz96"}}  ().
- {{cite key="CFA" text="CFA"}}  ().
- {{cite key="CM" text="CM"}}  ().
- {{cite key="Serik" text="Serik"}}  ().
- {{cite key="Ku70" text="Ku70"}}  ().
- {{cite key="B79" text="B79"}}  ().
- {{cite key="JKling" text="JKling"}}  ().
- {{cite key="Kleb84" text="Kleb84"}}  ().
- {{cite key="Kleb93" text="Kleb93"}}  ().
- {{cite key="FW84" text="FW84"}}  ().
- {{cite key="Kif88" text="Kif88"}}  ().
- {{cite key="BHKK15" text="BHKK15"}}  ().
- {{cite key="BCK16" text="BCK16"}}  ().
- {{cite key="CJK18" text="CJK18"}}  ().
- {{cite key="BCHK" text="BCHK"}}  ().
- {{cite key="Metz" text="Metz"}}  ().
- {{cite key="Altman" text="Altman"}}  ().
- {{cite key="Mollison" text="Mollison"}}  ().
- {{cite key="ML" text="ML"}}  ().
- {{cite key="L05" text="L05"}}  ().
- {{cite key="L06" text="L06"}}  ().
- {{cite key="Kendall56" text="Kendall56"}}  ().
- {{cite key="Whittle55" text="Whittle55"}}  ().
- {{cite key="S69" text="S69"}}  ().
