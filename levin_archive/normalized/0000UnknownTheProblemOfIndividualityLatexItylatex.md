---
title: "The Problem of Individuality"
year: ""
doi: ""
source_format: "latex"
source_path: "levin_archive/papers/0000UnknownTheProblemOfIndividualityLatex"
quality: "ok"
quality_reasons: ""
---

# The Problem of Individuality

1.5

## Abstract

We consider a variation of the Wyner--Ziv 
problem pertaining to lossy compression
of individual sequences using finite--state encoders and decoders.
There are two main results in this paper. The first characterizes the
relationship between the performance 
of the best $M$--state encoder--decoder
pair to that of the best block code of size $$ for every input sequence, 
and shows that the loss of the latter 
relative to the former (in terms of both 
rate and distortion) never exceeds the order of $( M)/$,
independently of the input sequence.
Thus, in the limit of large $M$, the 
best rate--distortion performance of every infinite
source sequence can be approached universally 
by a sequence of block codes (which are also
implementable by finite--state machines). 
While this result assumes an asymptotic regime
where the number of states is fixed,
and only the length $n$ of the input sequence grows without
bound, we then consider the case where the
number of states $M=M_n$ is allowed to grow concurrently with $n$.
Our second result is then about the critical growth rate of $M_n$ such
that the rate--distortion performance of 
$M_n$--state encoder--decoder pairs can still be matched
by a universal code. We show that this critical 
growth rate is of $M_n$ is linear in $n$.

 Index Terms: Finite--state machines, 
individual sequences, side information, block
codes, universal coding, Wyner--Ziv problem.

## Introduction

In a series of papers from the late 
seventies until the mid--eighties, Ziv
{{cite key="Ziv78" text="Ziv78"}},{{cite key="Ziv80" text="Ziv80"}},{{cite key="Ziv84" text="Ziv84"}}, and Ziv and Lempel {{cite key="ZL78" text="ZL78"}},{{cite key="LZ86" text="LZ86"}}
have developed a theory of universal compression of
individual sequences using finite--state machines (FSM's). 
In particular, the work {{cite key="Ziv78" text="Ziv78"}}
focuses on universal, fixed--rate, (almost) 
lossless compression of individual sequences
using finite--state encoders and decoders, 
which was then further developed to the
well--known Lempel--Ziv algorithm {{cite key="ZL78" text="ZL78"}},{{cite key="LZ86" text="LZ86"}}.
In {{cite key="Ziv80" text="Ziv80"}}, the framework of {{cite key="Ziv78" text="Ziv78"}} was extended to
lossy compression, and in {{cite key="Ziv84" text="Ziv84"}}, the results 
of {{cite key="Ziv78" text="Ziv78"}} were extended in another
direction, pertaining to almost lossless compression 
in the presence of an (individual) side
information sequence at the decoder, namely, 
an analogue to Slepian--Wolf coding {{cite key="SW73" text="SW73"}} 
for individual sequences.

In this work, we take yet another step in this 
direction and further generalize this model setting,
of universal coding for individual sequences using
finite--state encoders and decoders, to that of
lossy compression in the presence of side 
information at the decoder, in other words,
Wyner--Ziv (W--Z) coding {{cite key="WZ76" text="WZ76"}} for individual sequences. 
Also, unlike the fixed--rate codes assumed in
{{cite key="Ziv78" text="Ziv78"}},{{cite key="Ziv80" text="Ziv80"}},{{cite key="Ziv84" text="Ziv84"}}, here our model allows variable--rate
coding, which give rise to considerably more flexibility. 
On the other hand, in our model,
the side information sequence at the decoder
is assumed to be generated from 
the individual source sequence (to be compressed) via a known
memoryless channel, in contrast to {{cite key="Ziv84" text="Ziv84"}}, 
where it is modelled as another individual sequence. Furthermore, our model
setting can also be viewed as an 
extension of the setting of universal finite--state denoising
of individual sequences corrupted by stochastic noise (cf. {{cite key="WOSVW05" text="WOSVW05"}}, 
{{cite key="OWWSM04" text="OWWSM04"}} and references therein): The denoising problem is actually
a special case of this W--Z model, where the coding rate is zero.

There are two main results in this paper. The first result 
is a characterization of the
relationship between the 
performance of the best $M$--state finite--state encoder--decoder
pair (for a given input sequence) 
to that of the best block code of size $$ for every input sequence,
and it shows that the loss of the latter
relative to the former (in terms of both rate and distortion) 
is of the order of $( M)/$,
independently of the input sequence.
Thus, in the limit of large $M$, the best 
rate--distortion performance of every infinite
source sequence can be approached universally 
by a sequence of block codes (which are also
implementable by finite--state machines). One of the interesting features
of these universal codes is that they require no binning, as opposed to
the well--known W--Z code in classical in the probabilistic case {{cite key="WZ76" text="WZ76"}}. 
We also extend this result to
framework of successive refinement coding 
(cf. e.g., {{cite key="EC91" text="EC91"}}, {{cite key="Rimoldi94" text="Rimoldi94"}}, {{cite key="SM04" text="SM04"}}),
where there are two encoders and two decoders (all of which are 
finite--state machines):
The first encoder transmits a relatively 
coarse description to the first decoder,
which has access also to a certain side information stream. The second encoder sends
a refinement code, to another decoder that has access also to the first compressed bitstream,
as well as to another side information sequence. This is setup is in analogy
to a recent study on successive refinement coding for the W--Z
problem for probabilistic memoryless sources {{cite key="SM04" text="SM04"}}.
However, in contrast to {{cite key="SM04" text="SM04"}}, where a certain Markov
structure had to be assumed regarding the source 
and the two side information processes, here no such structure is needed.
Also, unlike in {{cite key="SM04" text="SM04"}}, here the extension to multiple stages is straghtforward.

Returning to the single--stage coding model, we next relax
the assumption that the number of states is fixed, independently of
the length $n$ of the input data. In other words,
we examine an asymptotic regime that allows the number of states 
$M=M_n$ to grow concurrently with $n$, and we investigate
the critical growth rate of $M_n$ such
that the rate--distortion performance of 
$M_n$--state encoder--decoder pairs can still be matched
by a universal code (in a sense to be made precise later on).
Our second result is that this critical growth rate of $M_n$ is linear in $n$, in the sense
that if $M_n=n^$, universal achievability is guaranteed for all $ < 1$, but
not for $ > 1$. In other words, $=1$ is the critical value of $$.

In this context, it is interesting to go back, for a moment, to the lossless case without
side information and to consider the performance of the well--known Lempel--Ziv algorithm in
that respect. By examining the converse to the coding theorem (Theorem 1) in {{cite key="ZL78" text="ZL78"}},
which states that the best compression achievable by an FSM with $M$ states is lower
bounded by a quantity the behaves roughly like $c (c/4M^2)$ where $c$ is the number of
distinct phrases in the input sequence.
Since the length of the LZ code is about $c c$, the gap, $c(4M^2)$, would
be relatively negligible only as long as $ M$ would 
be very small compared to $ c ( n)$, which
is guarateed to be the case when $$ is very small ($ << 1$). 
It, therefore, turns out that there is
a gap between the best that can be done by a universal code, where $$ can be
chosen arbitrarily clode to unity, and the performance of the LZ algorithm in that respect.

The outline of this paper is as follows. In Section 2, we define
the problem and establish notation conventions. Section 3 is devoted
to the derivation of the first result described above, pertaining to a
fixed number of states. Finally, Section 4 focuses on the critical growth
rate of the number of states. The extension of the results of Section 3
to successive refinement coding is deferred to the Appendix, for the sake
of continuity between Sections 3 and 4 which are both about single--stage codes.

## Notation and Problem Formuation

Throughout the paper, random variables will be denoted by capital
letters, specific values they may take will be denoted by the
corresponding lower case letters, and their alphabets, as well as some
other sets, will be denoted by calligraphic letters. Similarly, random
vectors, their realizations, and their alphabets, will be denoted,
respectively, by capital letters, the corresponding lower case letters,
and calligraphic letters, all superscripted by their dimensions. For
example, the random vector $Y^n=(Y_1,,Y_n)$, ($n$ -- positive
integer) may take a specific vector value $y^n=(y_1,,y_n)$
in , the $n$th order Cartesian power of $$, which is 
the alphabet of each component of this vector. For $i j$
($i$, $j$ -- positive integers), $x_i^j$ will denote the segment
$(x_i,,x_j)$, where for $i=1$ the subscript will be omitted.

Let $=(x_1,x_2,)$, 
$x_i$, $i=1,2,$, with $||=<$,
be an infinite input sequence (to be compressed) and let $=(y_1,y_2,)$, $y_i$, 
$i=1,2,$, with $||=<$, be a 
corresponding side--information sequence
generated by a given discrete memoryless channel (DMC)

P(y_1,,y_n|x_1,,x_n)=_i=1^n P(y_i|x_i), n=1,2,.

When the sequence $$ is sequentially 
fed into a variable--rate finite--state encoder
$=(,f,g)$, this encoder generates 
an infinite sequence of binary strings of variable length,
$=(u_1,u_2,)$, while going through 
an infinite sequence of states $s_1,s_2,$
according to

u_i&=&f(s_i,x_i), s_i+1&=&g(s_i,x_i), i=1,2,

where the initial state
$s_1$ is assumed to be a certain fixed member of $$. 
At the same time and in a similar manner, the finite--state decoder 
$=(',f',g')$
sequentially maps 
$$ and $$ to an infinite reproduction 
sequence $_1,_2,$, $_i$, 
$i=1,2,$, with $||=<$,
using the recursion

_i-d&=&f'(s_i',u_i,y_i), i=d+1,d+2, s_i+1'&=&g'(s_i',u_i,y_i), i=1,2,.

where $d$ (positive integer) is the encoding--decoding 
delay, and the initial state
$s_1'$ is assumed to be a certain fixed member of $'$. 
It is assumed that at each time instant $i$, 
when the decoder is at state $s_i'$, it is able 
to isolate the current input codeword $u_i$ from the following codewords
of the compressed bitstream, 
$u_i+1,u_i+2,$.To this end, it would
make sense to assume that the dependence of $u_i$
on $s_i'$ is only via a part of the decoder state
information that is independent of the (random) 
SI sequence, e.g., $s_i''$, which is updated
according to $s_i+1''=g''(s_i'',u_i)$.
To this end, 
we allow a prefix code $(s')$ associated
with each $s''$ (with the option that for some $s' '$,
$(s')$ may be empty, in which case, the decoder idles).
For every $u(s')$, let $L(u)$ denote
the length of $u$ (in bits). We then assume that the Kraft inequality

_u(s')2^-L(u) 1

holds for all $s''$. Note that the above discussion continues to
apply when single codewords are replaced by 
$$--vectors, $u^$, formed by
concatenating $$ (legitimate) codewords successively. In this case,
let denote the supercode formed by all $ u^ $
that originate from state $s'$. Clearly, since the components of $u^$
can be identified recursively, the supercode satisfies the Kraft inequality
as well w.r.t. the length function $L(u^)=_i=1^ L(u_i)$.

For a given single--letter distortion measure $:^+$,
let $(x^n,,)$ denote the expected distortion 
$n_i=1^nE(x_i,_i)$
associated with the encoding and decoding $x^n$ by $(,)$,
where the expectation is w.r.t. the DMC.
Now, define

_M,d(x^n,R)= (x^n,,)

where the minimum is over all encoder--decoder
pairs $ (,) $ having no more than 
$M$ states each, with delay no longer than $d$, and which satisfy
the rate constraint:

_i=1^n L(u_i) nR.

While the optimum $(,)$ for 
achieving $_M,d(x^n,R)$ depends, in general,
on $x^n$, we
are interested in a universal algorithm 
(independent of $x^n$) that `competes' with the best
$M$--state encoder--decoder pair $(,)$,
and eventually approaches the operational (finite--state) W--Z distortion--rate function,
which we define as:

(,R) _d_M_n _M,d(x^n,R).

Note that the order of the limits is first over $M$ and then over $d$. This is because
given $M$, the delay $d$ cannot be arbitrarily large. To implement a finite--state machine
with delay $d$, such a system must store the $d$ most recent inputs, which requires the
number of states to be at least exponential in $d$, namely, the maximum possible delay for
a given $M$, which we shall denote by $d_M$, is proportional to $ M$. A somewhat stronger
notion of the operational finite--state W--Z distortion--rate function is then given by

^*(,R) _M_n _M,d_M(x^n,R).

Obviously, .

## Long Block Codes are as Good as FSM's

We start by defining the informational W--Z distortion--rate function 
(as opposed to the operational definitions of eqs. (), ())
in the following manner:
Let $n$ and $ < n$ be two given positive integers,
assume, without essential loss of generality, that $$ divides $n$,
and let us chop the sequence $x^n$ into $$--blocks,
$ x_i+1^(i+1) _i=0^n/-1$. Now, let $P(a^)$,
$a^=(a_1,,a_)^$,
denote the empirical probability (relative frequency)
of the $$--vector $a^$
along $x^n$, i.e.,

P(a^l)=n_k=0^n/-1
1 x_i+1^(i+1)=a^ and for any $b^=(b_1,,b_)^$, let

P(a^,b^)=
P(a^)P(b^|a^)=
P(a^)_i=1^ P(b_i|a_i),

where $ P(b_i|a_i) $ are the single--letter transition probabilities associated with the
DMC ().
Let $(X^,Y^)$ designate random
$$--vectors jointly distributed according to 
$ P(a^,b^), a^^, b^^ $,
and define the $$--th order informational 
W--Z distortion--rate function of the source $X^$
w.r.t. the SI $Y^$ as follows:

_X^|Y^(R)=_U,h E(X^,h(Y^,U))

where the minimum is over all functions $ h $ from 
 to , and
over all RV's $ U $ that: (i) take on values 
in an alphabet $$ of size $||^+1$, (ii)
satisfy the Markov relation $U X^ Y^$, and
(iii) satisfy the inequality

H(U) R.

Our main result in this section relates the 
operational W--Z distortion--rate function,
for finite $M$ and $d$, to the $$--th order
informational distortion--rate function associated with the empirical distribution of $x^n$,
as defined above:
 

For every positive integers $n$ and $$ such that $$ divides $n$:

_M,d(x^n,R) 
_X^|Y^(R+)-
_d,

where $__x,(x,)$.

Note that the rate--redundancy, $(2 M)/$, 
depends on the number of states whereas the
distortion redundancy, $_d/$, depends only the delay. 
However, referring to relationship between $d$ and $M$ (cf. the last paragraph of Section 2),
the distortion--redundancy term $_d/$,
is also bounded by a quantity proportional to $( M)/$, like the
rate--redundancy.

Defining now the informational W--Z distortion--rate function of the infinite sequence $$ as

_|(R)__n_X^|Y^(R),

we have the following corollary to Theorem ,
which means that long block codes are asymptotically sufficiently good to attain the
asymptotic performance of general finite--state codes:

For every $$,

_|(R)^*(,R) 
_|(R^+) _R' R_|(R').

Observe that, by monotonicity, 
$_|(R^+)=_|(R)$ 
(hence the two inequalities become equalities) for every $R 0$,
with the possible exception of a countable set of points.
Corollary follows from Theorem 1 
in a simple manner: For any given $R'> R$,
Theorem 1 implies that 
$_M,d_M(x^n,R)_X^|Y^(R')-_d_M/$ 
for all sufficiently large $$.
Taking first, the limsup as $n$, next the limsup as $$, then 
the limit as $M $, and finally, the limit $R' R$, gives the right inequality.
The left inequality follows from the fact that a block code of length $$ is implementable
by an FSM with states (cf. ) thus
$_X^|Y^(R)_^,d_^(x^n,R)$, 
and the result is obtained
by taking first the limsup over $n$ and then the limsup over $$ at both sides of this
inequality. 

We now turn to the proof of Theorem .

 Proof. For a given combination of an $M$--state
encoder and an $M$--state decoder $(,)$, consider
the joint probability distribution

P(a^,c^,s,s')=n_i=0^n/-1
1 x_i+1^i+=a^,
u_i+1^i+=c^,
s_i+1=s,s_i+1'=s' ,

for every
$a^^$, $s$, $s''$, and $c^^(s')$.
Note that $_i-d+1^i-d+$ depends (deterministically) only on
$y_i+1^i+$, $u_i+1^i+$, and $s_i+1'$.
Let us denote then 
$_i-d+1^i-d+=
h(y_i+1^i+,u_i+1^i+,s_i+1')$,
and assuming that $ > d$, 
let $_i+1^i-d+ 
h'(y_i+1^i+,u_i+1^i+,s_i+1')$
be defined simply by truncating the first $d$ components of 
$h(y_i+1^i+,u_i+1^i+,s_i+1')$.
Now, define

P(a^,b^,c^,^-d,s,s')&=&
P(a^,c^,s,s')P(b^|a^)
1 ^-d=h'(b^,c^,s') &=&P(a^,c^,s,s')[_i=1^ P(b_i|a_i)]
1 ^-d=h'(b^,c^,s') , 

for every $b^^$, and .
Let $(X^,Y^,U^,^-d,S,S')$ designate a random
vector that is distributed according to this joint probability mass function.
Now, accoding to the rate constraint:

nR&&_i=1^n L(u_i) &=&_i=0^n/-1 L(u_i+1^i+) &=&_s''_c^^(s') 
P(c^,s')L(c^) &&_s''_c^^(s') 
P(c^,s')P(c^|s')

where the last step follows from the postulate that 
$ L(c^), c^^(s') $ satisfy the Kraft inequality
for each $s'$. It follows then that
$H(U^|S') R$. Therefore,

 R &&H(U^|S') &=&H(U^,S')-I(S';U^) &&H(U^,S')-H(S') &&H(U^,S')- M.

Next, observe that 
$u_i+1^i+$ depends solely on $s_i+1$ and
$x_i+1^i+$ but not on $y_i+1^i+$, and so, 
$U^ (X^,S) Y^$ is a Markov chain.
But since $S X^ Y^$ is also a 
Markov chain (due to the DMC), then so is
$(U^,S) X^ Y^$. In addition, .
It therefore follows that

nE(x^n,^n)
&&E(X^-d,^-d) &&[E(X^,^)-d_]

where is defined by concatenating with a
random $d$--vector in 
that is an arbitrary function of $(Y^,U^,S')$.
Next, observe that

 R&& H(U^,S')- M &&H(U^,S,S')-2 M,

that is,

H(U^,S,S')(R+),

and the Markovity of the chain $(U^,S) X^ Y^$ implies
Markovity of $(U^,S,S') X^ Y^$.
Moreover, for the purpose of deriving 
a lower bound, let us also allow $h$ to depend on $S$
too, i.e., . 
We now have the following lower bound to $_M,d(x^n,R)$:

_M,d(x^n,R) _U^,S,S'h 
 E(X^,h(Y^,U^,S,S'))-d_

where the minimum is subject to the constraints:

H(U^,S,S')(R+)

and

(U^,S,S') X^ Y^ 

Now, observe that in this minimization problem 
$U^$, $S$, and $S'$ appear always
together. Let us define then $U (U^,S,S')$ and 
further reduce this expression by taking the minimum of
the distortion over all $(U,h)$ subject 
to the constraints 
$H(U) (R+2 M/)$, 
and $U X^ Y^$,
which is $_X^|Y^(R+2 M/)$
by definition.
This completes the proof of the Theorem .
$$

We now describe a (universal) block coding 
scheme that asymptotically (for large $$) achieves
$_|(R)$ and hence also 
 (for almost all values of $R$):
Given $x^n$, compute its $$--th order empirical
distribution, $ P(a^), a^^ $ (which is $P(X^)$), and
find the RV $U$ and the function $h$ that achieve $_X^|Y^(R)$. 
The (stochastic) encoder applies the channel 
$P(U|X^)$ to every $$--vector 
$x_i+1^i+$ and then performs
entropy coding according to the marginal of $U$, 
after transmitting a header that describes
the entropy coding rule of the optimum $U$ 
(which depends only on the marginal of $U$)
and the function $h$, which together require no more than
$ (n/+1)^^$ bits, 
which is log of the number of different
empirical distributions of
superletters formed by $$--vectors). The decoder first decodes the header, 
then $U$, and
finally, reconstructs the source by applying . 
The rate is upper bounded by

n +
[H(U)+1] R++n(+1)

where we have used the fact that $H(U) R$. Clearly, if $$ is
large and $n >> ^$, this is arbitrarily close to $R$. The distortion
$_X^|Y^(R)$ is maintained by definition.

Note that complexity of this scheme is mostly in 
the optimization over $h$ and $U$,
which is not negligible, but is a 
function of $$ only. This is in contrast to the 
schemes proposed in {{cite key="Ziv80" text="Ziv80"}},{{cite key="Ziv84" text="Ziv84"}}, which require an 
exhaustive search over sets of sequences of length
$n (>> ^)$, namely, complexity that 
grows exponentially with $n$. The stochastic
encoder $X^ U$ 
can also be implemented deterministically, but then the encoding 
complexity will be exponential in $n$:
Select independently at random a set of $M=2^(n/)[I(X^;U)+]$
vectors $U^n(i)$, $i=1,,M$. Given $x^n$, 
find a jointly typical vector $U^n(i)$
(in the superalphabet of $$--vectors),
and transmit it using 
$(n/)[I(X^;U)+] (n/)[H(U)+]$ bits
plus a (relatively small) header that describes the 
type class of $x^n$, from which the decoder 
can also figure
out $h$ on its own.
By the Markov lemma, with high probability,
$(U,X^,Y^)$ will be jointly typical 
and hence will satisfy 
the distortion constraint.

 Discussion. Three comments are in order:

 [1.]
When $$ emerges from a discrete memoryless source (DMS), rather than 
being an individual sequence, it is well known that the distortion--rate
function is the classical W--Z distortion rate function for that DMS,
$_X|Y^WZ(R)$. Clearly, 
by analyzing the performance of block codes (rather than FSM's) on the given DMS,
using the same tecnique as above, one can show that

_X|Y^WZ(R)=
_ 1_X^|Y^(R),

where now $X^$ designates a random $$--vector from the source.
This is true because for both sides of this equality, we have a direct
theorem and a converse theorem.
 [2.]
In view of item no. 1 above and our direct thoerem, we have actually shown
that it is possible to approach the W--Z rate--distortion function 
(of both a DMS and an individual sequence) without binning.
 [3.]
The above result extends to a model of scalable coding (successive
refinement), in analogy to {{cite key="SM04" text="SM04"}}. The details and the discussion appear in the Appendix.

## Universalilty and the Critical Growth Rate of $M$

In the previous section, we have considered
a reference class of encoders and decoders 
with a fixed number of states, $M$, and a fixed delay, $d$, and
we have shown that the (operative) rate--distortion 
function w.r.t. this class can be approached by
using (sufficiently long) block codes. 
In this section, we address a somewhat different question,
pertaining to a regime that allows both the 
number of states and the delay to grow with 
$n$, the length of the input sequence $x^n$. That is, $M=M_n$ and $d=d_n$.
For the sake of simplicity, we will be `generous' with
regard to the delay, allowing it to be maximum, namely, $d_n=d_M_n$, 
and then we focus on the following question: What is the
highest growth rate of $M_n$ as a function of $n$, below which
it is still possible to universally attain (in a 
sense to be defined soon), using any general block code for $n$--sequences, 
the performance of the best
encoder--decoder with $M_n$ states and delay $d_M_n$?

For the sake of convenience, in this section, 
instead of confining ourselves to either rate--distortion
functions or distortion--rate functions, we will treat 
rate and distortion in a more symmetric fashion
by defining achievable pairs $(R,)$ in the spirit of
the definitions in Section 1: 
Given $x^n$, a pair $(R,)$ is said to be $M_n$-- achievable
if there exists an $M_n$--state encoder $=(,f,g)$ and a 
$M_n$--state decoder $=(',f',g')$, with overall
delay not exceeding $d_n=d_M_n$, such that $_i=1^n L(u_i) nR$ 
and $_i=1^n E(x_i,_i) n$.
Referring to the previous definitions, given $x^n$, the pair 
$(R,_M_n,d_M_n(x^n,R))$ is always $M_n$--achievable.

While the definition of an achievable pair $(R,)$ allows the 
choice of an encoder--decoder that depends on $x^n$, 
we now define the notion of a universally achievable
pair $(R,)$: A pair $(R,)$ is said to 
be universally achievable w.r.t. $ M_n _n 1$
if for every $ > 0$, $ > 0$, 
and $n$ sufficiently large, there exists
an encoder--decoder that achieves rate less than 
or equal to $R+$ and distortion less than
or equal to $+$ for every $x^n$ 
for which $(R,)$ is $M_n$--achievable.

Let us assume, from now on, that $M_n$ 
grows asymptotically linearly with some power of $n$,
that is, $_n 
( M_n)/ n = $, where $$ is a certain
positive real. In this section, we are interested 
in the critical value of $$ below which
universal achievability of every pair 
$(R,)$ is guaranteed, but above this critical
value, there exist pairs $(R,)$ that are not universally achievable.

The following two theorems tell us that this 
critical value is $=1$, in other words, the
critical asymptotic growth rate of $M_n$ is linear.

 (Direct Theorem): If $ < 1$, 
then every $(R,)$ is universally
achievable.

 Proof. Assume, for the sake of simplicty and
without essential loss in generality, that $M_n=n^$, $ < 1$, and
consider the following mechanism for an encoding $x^n$: 
The encoder examines all possible pairs $ (,) $
with $M_n$ states, on the given $x^n$, 
and computes the coding rate and the expected
distortion (w.r.t. the randomness of the 
known channel from $x^n$ to $y^n$). If it
finds an encoder--decoder pair $(^*,^*)$ that achieves a 
specified rate--distortion pair $(R,)$, it first transmits a header
with the description of and then 
encodes $x^n$ using (if it does
find such an encoder then $(R,)$ 
is not $M_n$--achievable in the first place).
The decoder, after decoding the index of the 
decoder , uses this decoder to
produce the reproduction based 
on $y^n$ and the remaining part of the bitstream.
Obviously, the distortion associated with such an 
encoder is the same as that of 
$(^*,^*)$, namely, less than 
or equal to $$. The rate is the same as that of
$(^*,^*)$ (which means less than or 
equal to $R$) plus the rate associated with
the header. Thus, it remains to show that 
the normalized redundancy associated with the header
goes to zero as $n$ whenever 
$ < 1$. To this end, we now evaluate the number of
bits necessary to describe the decoder with . 

First, observe that for each $s_i''$, 
$u_i$ may take values in a prefix code $(s_i')$,
which can be described by a tree. As each such tree contains
at most $$ leaves, and there 
are $(k-1)!$ different trees with $k$ leaves, the total
number of possible trees is 
$K=_k=1^ (k-1)!$, thus the description of each such
tree takes $ K $ bits, and since 
such a tree should be specified for every
$s''$ this takes $M_n K $ 
bits altogether. Next, the function
$f'$ should be described. As there are no more 
than functions $ f' $
for every possible tree, the description 
of $f'$ takes $ M_n$ bits.
Similarly, the description of $g'$ requires 
at most $ M_n M_n$ bits.
Thus, the total number of bits associated with the header 
is then $O(n^ n)$, which when normalized by $n$ (to get
the redundancy per source symbol), 
tends to zero as $n $, since $$ is assumed
strictly less than unity. 
This completes the proof of the Theorem.
$$

For the converse part, we will make 
the additional assumptions that $=$,
$$ is a group with an addition operation 
(modulo $$), and that the distortion
function $(x,)$ depends on $x$ and $$ 
only via their difference $x-$ 
(w.r.t. the group arithmetic). 
We will then denote $_0(x-)=(x,)$, 
where $_0:^+$.

 

(Converse Theorem): Under 
the assumptions of the last paragraph,
if $ > 1$ there exist pairs
$(R,)$ that are not universally
achievable.

 Discussion. An alternative question with regard to
universality w.r.t. FSM's with a growing number of states, 
which is closer in spirit to the results of Section 3,
could have been the following: What is
the critical growth rate of $M_n$ that still allows 
$_M_n,d_M_n(x^n,R)$ to be achievable by a universal
code for all $x^n$? This definition is seemingly stronger because
it appears to give rise to `adaptation' of the distortion to the given $x^n$
rather than making a commitment to a fixed distortion level $$, regardless
of $x^n$. However, it is easy to see that both our direct theorem and
converse theorem are suitable for this definition too, and therefore,
so is the conclusion regarding the linear critical rate of $M_n$.
The direct part would be the same, but with $(^*,^*)$ being
defined as the encoder--decoder pair that achieves
$_M_n,d_M_n(x^n,R)$, or alternatively,
$R_M_n,d_M_n(x^n,)$, the $M_n$--state rate--distortion function,
defined in a dual manner.
Regarding the converse, as we demonstrate
in the proof of Theorem below, for every given $> 1$,
there is a pair $(R,)$
which is $M_n$--achievable for certain sequences, and hence
$_M_n,d_M_n(x^n,R) $, or, equivalently,
$R_M_n,d_M_n(x^n,) R$. But no single encoder performs
even close to 
$R_M_n,d_M_n(x^n,)$ simultaneously for all these sequences.

 Proof of Theorem . Assume, again, that $M_n=n^$. 
We will now show that for $ > 1$, there
exists a rate--distortion pair $(R,)$ 
which is not universally achievable. For a given
$$, let 

()= H(Z): E_0(Z) ,

where $H(Z)$ is the entropy of an RV $Z$ taking on values in $$.
Let $R_X|Y^WZ()$ denote the W--Z rate--distortion
function of the memoryless uniform source $X$ with side information
$Y$ (generated by the given DMC $P(y|x)$) w.r.t. $$. For a given
$$, and a
given $ > 1$, let 
 
R=-1

and select $$
to be sufficiently small such that

R=-1 < 
R_X|Y^WZ() R_X()=-(),

where $R_X()$ is the ordinary rate--distortion function (without side information) of the
memoryless uniform source $X$ w.r.t. $$.
We wish to show that for such a choice of $R$ and $$,
there exists a set of sequences $ x^n $ 
for each of which $(R,)$ is $M_n$--achievable, but
on the other hand, there is no single code 
that simultaneously achieves $(R,)$ for all
sequences in this set.

For the above choice of $R$ and $$, 
consider a random process defined as follows.
Let $m$ be the
the solution to the equation

2^Rm =m,

and assume that this solution is integer. Further, let $$ be a 
set of $2^mR$ $m$--vectors $= _1 ,,_2^mR $,
$_i,^m$, $i=1,,2^mR$. 
Assuming that $m$ divides $n$ (i.e., $2^mR$ is integer), let $x^n$ be formed
by concatenatingg $n/m$ $m$--vectors $ x^m(i), i=1,,n/m $, where 

x^m(i)=u^m(i)+z^m(i), i=1,,n/m,

$u^m(i)$ is an arbitrary member of $$,
and $z^m(i)^m$ is a vector of
i.i.d. random variables, each component of which is 
distributed according to the distribution
$P^*$ on $$ which achieves $()$. 
Now, we further assume that $$ is a 
good code
for the additive memoryless 
channel $X=U+Z$, where $U$ designates the channel input at rate $R$, 
$Z P^*$ is the memoryless noise, and $X$ 
stands for the channel output. Since $R$ is assumed less than the capacity of
this channel, given by $C=R_X()=-(D)$,
then such a good code exists. This means that upon observing
$x^m(i)$, one can identify $u^m(i)$ correctly with high probability, 
provided that $m$ is large. 

Consider next a block code of length $m$ operating on $x^n$ as follows: 
For every $i=1,,n/m$,
the encoder first decodes $u^m(i)$ from $x^m(i)$, 
and then transmits a description of the
decoded version, say ,
using $||=mR$ bits. The decoder, in
turn, reconstructs 
(without using the side information). Since
 with high probability, 
then the distortion between $x^m(i)$ and ,
is about $$, because the noise 
$z^m(i)$ is distributed according to $P^*$, whose
$_0$--moment does not exceed $$.
This means that the pair $(R,)$ is essentially achievable by
a (non--universal) block code of size $m$.

Now, since the set of typical input $m$--vectors to the
block code is of size that is of 
the exponential order of $2^m[R+()]$,
this block code can be implemented by an FSM with with essentially no 
more than $m2^m[R+()]$ states. This can be done by
constructing an (incomplete) $$--ary
context--tree with $2^m[R+()]$ leaves, corresponding
to the various typical sequences, where 
the state set is the set of nodes plus the leaves
of this incomplete tree.
Thus, the number of states 
as a function of $n$ is given by

M_n && m2^m[R+()] && [m2^mR]^[1+()/R] &=&n^1+()/R &=&n^.

This means that we have shown that for 
the above choice of $R$ and $$, the pair
$(R,)$ is $n^$--achievable 
for every $x^n$ that is typical to the above 
defined process.

We now argue that no block--code of length $n$ can attain $(R,)$
simulatenously for all typical 
sequences of the process (), and for
all `good' channel codes $ $, which
yield error probability less than 
$2^-m[E_r(R)-]$, where $E_r(R)$ is the random
coding error exponent {{cite key="Gallager68" text="Gallager68"}}
of the channel $X=U+Y$ w.r.t. the uniform random coding
input distribution, and $(0,E_r(R))$ 
is arbitrary.Such a code may
harm the rate (beyond $R$) and the distortion (beyond $$)
only for fraction $2^-m[E_r(R)-]$ of the $m$--segments.
Furthermore, we show that even $(R_X|Y^WZ()-,)$,
for arbitrarily small (but fixed) 
$ > 0$, cannot be simultaneously attained
for all those sequences (recall that $R_X|Y^WZ() > R$).

Let us denote the set of all the typical 
$u$--sequences by $$, i.e., $$ is the 
set of all sequences $ u^n $ whose segments $ u^m(i) $ form a code 
(for the channel $X=U+Y$) whose error probability, $P_e(u^n)$,
is below $2^-m[E_r(R)-]$, and observe that

 ^c = u^n: P_e(u^n) > 2^-m[E_r(R)-] E P_e(U^n) 2^-m[E_r(R)-] 
2^-mE_r(R) 2^-m[E_r(R)-]
=2^-m,

where the first inequality follows from the Chebychev inequality.
Now, assume conversely, that there exists a source code that does 
achieve $(R_X|Y^WZ()-,)$ 
for all $x^n$ induced by all $u^n$ and all
typical $z^n$--sequences, namely, sequences for which (a very high fraction
of) the $m$-segments $ z^m(i) $ are $P^*$--typical.
Then, we have

||_u^n EL(u^n+Z^n) 
 n[R_X|Y^WZ()-]

and

||_u^n E(u^n+Z^n,^n) n,

and so, for every $ 0$,

||_u^n [EL(u^n+Z^n)+
 E(u^n+Z^n,^n)]
 n[R_X|Y^WZ()-+],

where the inner expectations are w.r.t. the uniform distribution over
all typical $z$--sequences.
Consider now a random selection of 
the $2^Rm=n/m$ members of $$
independently and with uniform distribution over .
On the one hand, this induces the uniform distribution over ,
for which we know, by the converse to the W--Z
rate--distortion theorem, that either

^n_u^n E(u^n+Z^n,^n) n,

or

^n_u^n EL(u^n+Z^n) nR_X|Y^WZ(),

where the inner expectations over $Z^n$ are as before (note that 
as $U^n$ is uniformly distributed then so is $X^n=U^n+Z^n$ regardless
of $Z^n$, which is independent).
It then follows that there exists 
$ 0$ (which is bounded independently of $n$) such that

^n_u^n 
[EL(u^n+Z^n)+
 E(u^n+Z^n,^n)]
 n[R_X|Y^WZ()+].

To see why this is true, let us denote
$n'^-n_u^nE(u^n+Z^n,^n)$, 
and then the left--hand side of eq. () is lower bounded by
$n[R_X|Y^WZ(')+']$. Now, if $' $, then
eq. () clearly holds for $=0$. Else, if $' > $, it obviously holds for

&=&R_X|Y^WZ()-R_X|Y^WZ(')'- &&R_X|Y^WZ(0)-R_X|Y^WZ()-0 &=& H(X|Y)-R_X|Y^WZ()

where the inequality follows from the convexity of
the Wyner--Ziv rate--distortion function 
{{cite key="WZ76" text="WZ76"}}, . Therefore, in either case, the 
value of $$ that satisfies eq. () is bounded independently
of $n$ (for $ > 0$).
For this value of $$, we then have

&& _u^n ^c
[EL(u^n+Z^n)+
 E(u^n+Z^n,^n)] &=& _u^n
[EL(u^n+Z^n)+
 E(u^n+Z^n,^n)]- & &_u^n 
[EL(u^n+Z^n)+
 E(u^n+Z^n,^n)] &&n^n[R_X|Y^WZ()+]-
n||[R_X|Y^WZ()-+] &&n^n[R_X|Y^WZ()+]-
n^n[R_X|Y^WZ()-+] &=&n^n.

On the other hand, assuming that $_x_0(x)=_ < $,
and that $_x^nL(x^n) nL$ for some finite $L > 0$ (otherwise, long
codewords would be better
transmitted uncompressed plus an extra bit to tell that
they are uncompressed), then we have

_u^n ^c
[EL(u^n+Z^n)+
 E(u^n+Z^n,^n)]
&&n|^c|(L+_) &=& ^c n^n(L+_) &&n2^-m^n(L+_).

Comparing now the right--most sides 
of eqs. () and (), we get
$ (L+_)2^-m$, 
which is a contradiction for all large
$n$ (and $m$) since $ > 0$ was assumed a
constant (and $$ is bounded). Thus, we have disproved
the existence of a code that achieves 
$(R,)$ simulateneously for all typical sequences
of the process described above. This completes the proof.

## Appendix

A.
 0

 Extending the Results of Section 3 to Successive Refinement Codes

Consider a two--stage coding scheme with a successive refinement structure.
The first stage is as in Section 3. In the second stage, 
there is an additional finite--state encoder $'$ 
that transmits a refining description $=(v_1,v_2,)$
of variable--length binary strings (similarly as $$),
and an additional finite--state decoder $'$ that
has access to both $$ and $$ as 
well as to another SI sequence $=(z_1,z_2,)$.
It is assumed that 

P(y^n,z^n|x^n)=_i=1^nP(y_i,z_i|x_i), n=1,2,

More precisely, the description of the second stage is as follows:
When the sequence $$ is sequentially
fed into a variable--rate finite--state encoder
$'=(,p,g)$, this encoder generates
an infinite sequence of binary strings of variable length,
$=(v_1,v_2,)$, while going through
an infinite sequence of states $t_1,t_2,$
according to

v_i&=&p(t_i,x_i), t_i+1&=&q(t_i,x_i), i=1,2,

where the initial state
$t_1$ is assumed to be a certain fixed member of $$.
At the same time and in a similar manner, 
the second--stage finite--state decoder
$'=(',p',q')$
sequentially maps
$$, $$ and $$ to an infinite reproduction
sequence $_1,_2,$, using
the recursion

_i-d'&=&p'(t_i',u_i,v_i,z_i), i=d'+1,d'+2, t_i+1'&=&q'(t_i',u_i,v_i,z_i), i=1,2,.

where $d'$ (positive integer) is the 
second--stage encoding--decoding delay, and the initial state
$t_1'$ is assumed to be a certain fixed member of $'$.
Similarly to the model of variable--rate coding of the first stage, 
it is assumed that at each time instant $i$,
when state decoder is at state $t_i'$ 
and readsThe second stage decoder can keep
a copy of $s_i''$ of footnote no. 2 as it has access to $ u_i $ as well.
the current first--stage codeword $u_i$, it is able
to isolate the current input codeword $v_i$ from the following codewords
of the compressed bitstream, $v_i+1,v_i+2,$. To this end,
we allow a prefix code $'(t',u)$ associated
with each 
$t''$ and $u(s')$. 
For every $v'(t')$, let $L'(v)$ denote
the length of $v$ (in bits). We then assume that the Kraft inequality

_v'(t',u)2^-L'(v) 1

holds for all $t''$, $u(s')$. 
Again, this discussion continues to
apply when single codewords are replaced by
$$--vectors, $v^$, formed by
concatenating $$ (legitimate) codewords successively. In this case,
let $[']^(t',u^l)$ denote the supercode formed by all $ v^ $
that originate from $(t',u^l)$. Clearly, since the components of $v^$
can be identified recursively, the supercode satisfies the Kraft inequality
as well w.r.t. the length function $L'(v^)=_i=1^ L'(v_i)$.

Let $'(x^n,,)$ denote the expected distortion
$nE'(x^n,^n)
n_i=1^nE'(x_i,_i)$
associated with the second--stage encoding and decoding of $x^n$ by 
$(,)$ and
$(',')$,
where the expectation is w.r.t. the DMC's. 
For a given $x^n$ and rate pair $(R, R)$,
a distortion pair $(D_1,D_2)$ is said to 
be $(M,d,d')$--achievable if there exist
encoder--decoders
$(,)$ and
$(',')$, having no more 
than $M$ states each, with first--stage delay not
exceeding $d$, second--stage delay not exceeding $d'$, and which satisfy the
rate constraints:

_i=1^n L(u_i)&&nR _i=1^n L'(v_i)&&n R

and

(x^n,,)&&D_1 '(x^n,',')&&D_2

Let $_M,d,d'(x^n,R, R)$ denote 
the set of distortion pairs $(D_1,D_2)$ that are
$(M,d,d')$--achievable for $x^n$. 

While the definition of $_M,d,d'(x^n,R, R)$ is operational,
we next define an informational achievable 
region $_X^|Y^,Z^(R, R)$
(with $X^$ being distributed according to 
the empirical distirbution of $$--vectors)
as follows: $(D_1,D_2) _X^|Y^,Z^(R, R)$ iff 
there exist random variables $U,V$ that satisfy the Markov relation
$(U,V) X^ (Y^,Z^)$ and functions $h$ and $h'$
such that

E(X^,h(Y^,U))&& D_1 E'(X^,h'(Z^,U,V))&& D_2 H(U)&& R H(V|U)&& R

In the theorem below, which is an extension of Theorem ,
$_X^|Y^,Z^(R, R)-(,')$ means the set
$ (D_1-,D_2-'): (D_1,D_2) 
_X^|Y^,Z^(R, R) $.

:
For every positive integers $n$ and $$ such that $$ divides $n$:

_M,d,d'(x^n,R, R)
_X^|Y^,Z^(R+, R+
)
-(_d,_'d').

where $_'_x,'(x,)$. 

 Proof.
The first stage is as before.
As for the second stage, similarly to (), () and (), we have

 R && H(V^|U^,T') && H(V^,T'|U^,S,S',T') && H(V^,T,T'|U^,S,S')- M

Also, $(U^,V^) (X^,S,S',T,T') (Y^,Z^)$ is a
Markov chain. Again, since 
$(S,S',T,T') X^ (Y^,Z^)$ is also
a Markov chain, then so is 
$(U^,S,S',V^,T,T') X^ Y^ Z^$.
The reconstructed output 
is a function of $(U^,V^,T',Z^)$
which is a special case of a function of 
$(U^,S,S',V^,T,T',Z^)$ and the
distortion at the second stage is then lower 
bounded by $E'(X^,^)-
_'d'/$ as before.
Hence, defining $U=(U^,S,S')$ and $V=(V^,T,T')$, 
we have found RV's $(U,V)$
and functions $h$ and $h'$ that satisfy the conditions for 
$(D_1-_d/,D_2-_'d'/)$ being in 
$_X^|Y^,Z^(R+2 M/, R+
2 M/)$ provided that 
$(D_1,D_2)_M,d,d'(x^n,R, R)$.
$$

The achievability is conceptually simple. Again, the first stage is as before. 
The second stage is a conditional version of 
the first where both encoder and decoder
have access to the already decoded $U$.

Finally, a few comments are in order, in addition to the comments made
at the Discussion of Section 3:

 [1.]
While in {{cite key="SM04" text="SM04"}} there is no apparent way to generalize the results to
more than two stages (unless the SI's are identical), 
here the extension is straightforward.
 [2.]
Unlike in {{cite key="SM04" text="SM04"}}, here there is no need for the Markov structure $X Z Y$.
 [3.]
The alphabet sizes required for $U$ 
and $V$ are $|| ^+3$ and
$|| ^ ||+1$.

## Acknowledgement

Neri Merhav would like to thank Tsachy Weissman for useful discussions
at the early stages of this work.

AA

T. M. Cover and J. A. Thomas, Elements of Information Theory,
John Wiley & Sons, 1991.

W. H. R. Equitz and T. M. Cover, ``Successive refinement of information,'' 
 IEEE Trans. Inform. Theory /,
vol. IT--37, no. 2, pp. 269--275, March 1991.

R. G. Gallager, Information Theory and Reliable Communication,
J. Wiley & Sons, 1968.

A. Lempel and J. Ziv, ``Compression of two--dimensional data,''
 IEEE Trans. Inform. Theory, vol. IT--32, no. 1, pp. 2--8, January 1986.

B. Rimoldi, ``Successive refinement of information: characterization of 
achievable rates,''
 IEEE Trans. Inform. Theory /,
vol. IT--40, no. 1, pp. 253--259, January 1994.

E. Ordentlich, T. Weissman, M. J. Weinberger, 
A. Somekh--Baruch, and N. Merhav,
``Discrete universal filtering through incremental parsing,'' Proc. 2004 Data Compression Conference (DCC `04), 
pp. 352--361, Snowbird, UT, March 2004.

D. Slepian and J. K. Wolf, ``Noiseless 
coding of correlated information sources,''
 IEEE Trans. Inform. Theory, vol. IT--19, pp. 471--480, 1973.

Y. Steinberg and N. Merhav, ``On successive refinement for
the Wyner--Ziv problem,''
 IEEE Trans. Inform. Theory, vol. 50, 
no. 8, pp. 1636--1654, August 2004.

T. Weissman, E. Ordentlich, G. Seroussi, S. Verd 'u, and M. J. Weinberger,
``Universal discrete denoising: known channel,'' 
 IEEE Trans. Inform. Theory, vol. 51, no. 1, pp. 5--28, January 2005.

A. D. Wyner and J. Ziv, ``The rate--distortion function for source 
coding with side information at the decoder,''
 IEEE Trans. Inform. Theory /,
vol. IT--22, no. 1, pp. 1--10, January 1976.

J. Ziv, ``Coding theorems for individual sequences,'' 
 IEEE Trans. Inform. Theory /,
vol. IT--24, no. 4, pp. 405--412, July 1978.

J. Ziv, ``Distortion--rate theory for individual sequences,'' 
 IEEE Trans. Inform. Theory /,
vol. IT--26, no. 2, pp. 137--143, March 1980.

J. Ziv, ``Fixed--rate encoding of individual sequences with side 
information'',
 IEEE Transactions on Information Theory /,
vol. IT--30, no. 2, pp. 348--452, March 1984.

J. Ziv and A. Lempel, ``Compression of individual sequences via 
variable-rate coding,''
 IEEE Trans. Inform. Theory /,
vol. IT--24, no. 5, pp. 530--536, September 1978.

## Bibliography

- {{cite key="Ziv78" text="Ziv78"}}  ().
- {{cite key="Ziv80" text="Ziv80"}}  ().
- {{cite key="Ziv84" text="Ziv84"}}  ().
- {{cite key="ZL78" text="ZL78"}}  ().
- {{cite key="LZ86" text="LZ86"}}  ().
- {{cite key="SW73" text="SW73"}}  ().
- {{cite key="WZ76" text="WZ76"}}  ().
- {{cite key="WOSVW05" text="WOSVW05"}}  ().
- {{cite key="OWWSM04" text="OWWSM04"}}  ().
- {{cite key="EC91" text="EC91"}}  ().
- {{cite key="Rimoldi94" text="Rimoldi94"}}  ().
- {{cite key="SM04" text="SM04"}}  ().
- {{cite key="Gallager68" text="Gallager68"}}  ().
