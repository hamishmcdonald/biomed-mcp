---
title: "attempting"
year: ""
doi: ""
source_format: "latex"
source_path: "levin_archive/papers/0000UnknownAttemptingLatex"
quality: "ok"
quality_reasons: ""
---

# attempting

part by the U. S. Army
 June 7, 2020; revised 
[section]
 We study several extensions of the notion of perfect graphs to $k$-uniform hypergraphs.
 One main definition extends to hypergraphs the notion of perfect graphs based on coloring. Let $G$ be a $k$-uniform hypergraph.
A coloring of a $k$-uniform hypergraph $G$ is proper if it is a coloring of the $(k-1)$-tuples with
elements in $V(G)$ in such a way that no edge of $G$ is a monochromatic
$K_k^k-1$.
A $k$-uniform hypergraph $G$ is $C_$-perfect if 
for every induced subhypergraph $G'$ of
$G$ we have:
 if $X V(G')$ with $|X|<k-1$, then 
there is a proper $((G')-k+2)$-coloring of $G'$ (so $(k-1)$-tuples are
colored) that
restricts to a proper $((G')-k+2)$-coloring of $lk_G'(X)$ (so
$(k-|X|-1)$-tuples are colored).
Another main definition is the following: 
A $k$-uniform hypergraph $G$ is hereditary perfect (or, briefly, $H$-perfect) if all links of sets of $(k-2)$ vertices
are perfect graphs. 
The notion of $C_$ perfectness is not closed under complementation (for $k>2$) and we define $G$ to be doubly perfect if both $G$ and its complement are $C_$ perfect.
We study doubly-perfect
hypergraphs: In addition to
perfect graphs nontrivial doubly-perfect graphs consist of a restricted interesting class of 3-uniform hypergraphs, and within this class we give a complete characterization of doubly-perfect $H$-perfect hypergraphs. 
## Introduction
The purpose of this paper is to study some extensions of the notion of perfect graphs to $k$-uniform hypergraphs, $k>2$.
We start with basic notation and terminology regarding hypergraphs
followed by basic definitions and properties of perfect graphs.
Denote by $K^p_q$ the complete $p$-uniform hypergraph on $q$ vertices.
Let $G$ be a $k$-uniform hypergraph.
The complement
$G^c$ of $G$ is the $k$ uniform hypergraph such that a $k$-subset $X$ of
$V(G)$ is a hyperedge of $G^c$ if and only if $X$ is not a hyperedge of $G$.
For $X V(G)$ we denote by $G[X]$ the $k$-uniform hypergraph
induced by $G$ on $X$, and by $lk_G(X)$ the $(k-|X|)$-uniform
hypergraph with vertex set $V(G) X$ and such that $Y E(G(X))$ if
and only if $X Y E(G)$ (this is the link of $X$).
Observe that $lk_G^c(X)=lk_G^c(X)$. We denote by
$(G)$ the maximum size of $X V(G)$ such that
$G[X]$ is a complete $k$-uniform hypergraph, and by
$(G)$ the maximum size of $X V(G)$ such that
$G^c[X]$ is a complete $k$-uniform hypergraph.
A graph $G$ is perfect if for every induced subgraph $H$ of $G$, $ (H)=(H)$. The Weak Perfect Graph Theorem Lov72
asserts that $G$ is perfect iff its complement $G^c$ is perfect. The Strong Perfect Graph Theorem CRST06 asserts
that $G$ is perfect iff $G$ is
a Berge graph, namely neither $G$ nor $G^c$ contains an induced cycle of odd length greater than 3. The class of perfect graphs
is a remarkable class of graphs with profound connections in mathematics, theoretical computer science and optimization. 
There is also a rich area of graph theory devoted to the study of graphs with forbidden induced subgraphs, and perfect graphs
play a central role in this study. 
Our purpose here is to propose several extensions of the notion of perfect graphs to $k$-uniform hypergraphs, $k>2$.
Our main definition extends to hypergraphs the notion of perfect graphs based on coloring.
Let $G$ be a $k$-uniform hypergraph.
A coloring of $G$ is proper if it is a coloring of the $(k-1)$-tuples with
elements in $V(G)$ in such a way that no edge of $G$ is a monochromatic
$K_k^k-1$.
A $k$-uniform hypergraph is $C_$-perfect if 
for every induced subhypergraph $G'$ of
$G$ we have:
 if $X V(G')$ with $|X|<k-1$, then 
there is a proper $((G')-k+2)$-coloring of $G'$ (so $(k-1)$-tuples are
colored) that
restricts to a proper $( (G')-k+2)$-coloring of $lk_G'(X)$ (so
$(k-|X|-1)$-tuples are colored).
In Section s:coloring 
we show that a weaker coloring
property which resembles the Berge property for graphs suffices for $C_$-perfectness.
Define next $G$ to be $C_$-perfect if its complement $G^c$ is $C_$-perfect. Now, call
$G$ doubly perfect if $G$ is both $C_$-perfect and $C_$-perfect. 
We study the class of doubly-perfect hypergraphs in Section s:co. 
A $k$-uniform hypergraph is clique friendly if
every set of $k+1$ vertices contains either $k+1$ edges or at most two edges.
It follows easily from the definition that $C_$-perfect hypergraphs are clique friendly and this implies that
if $G$ is a doubly-perfect hypergraph which is neither complete nor
empty, then $k 3$. Moreover, for $k=3$ to be doubly perfect $G$ must be
 a cocycle, namely every 4 vertices span an even number of edges. 
 An equivalent definition of cocycles which we rely on in Section s:co is the following: for a graph $G$ we write $co(G)$ to be 
 the 3-uniform hypergraph whose edges correspond to triples of vertices of $G$ that span an odd number of edges. 
 Every 3-uniform cocycle $C$ can be written 
 as $co(G)$ for some graph $G$. 
A $k$-uniform hypergraph $G$ is $H$-perfect (or hereditary perfect) if the link $lk_G(X)$
of every set $X$ of $k-2$ vertices is a perfect graph. 
A $k$-uniform hypergraph is $H_$-perfect if it is $H$-perfect and
clique friendly.
In Section s:coloring we also prove that $H_$-perfect hypergraphs are $C_$-perfect. (The converse is not true.) 
Examples of $H_$-perfect (hence also $C_$-perfect) hypergraphs include $k$-partite hypergraphs,
simple hypergraphs and hypergraphs of
$k$-cliques of perfect graphs.
In Section s:co
we also give a full description of
doubly-perfect hypergraphs which are also $H$-perfect. 
Our notion of doubly-perfect hypergraphs is closely related (and yet not identical)
to Simonyi's notion of
``entropy splitting hypergraphs'' Sim95. This is also discussed in Section s:co. 
Our concluding Section s:o discusses other related notions of perfectness and possible connections.
We note that a different notion of perfectness for hypergraphs was pioneered by Voloshin Vol95,Vol02
and further studied by Bujt 'as and Tuza BujTuz09.
Seeking hypergraph analogs of
perfect graphs fits the ‘high-dimensional combinatorics’ programme of Linial {{cite key="Lin08" text="Lin08"}} {{cite key="Lin18" text="Lin18"}}. 
 Perfect hypergraphs and proper colorings
 s:coloring
 Basic properties of $C_$ perfect hypergraphs
 theorem tetra
 Let $G$ be a $C_$-perfect $k$-uniform hypergraph with $|V(G)|=k+1$.
 Let $X V(G)$ with $|X|<k-1$, and suppose
 that $lk_G(X)$ is a clique. Then $G$ is a clique.
 Consequently, every $C_$-perfect hypergraph is clique friendly.
 Suppose $G$ is not a clique, and so $(G)=k$. Let
 $a,b,c V(G) X$. 
 Since $G$ is $C_$-perfect,
 there exists a proper $2$-coloring of $G$ (so the $(k-1)$-tuples are colored)
 that restricts to a proper $2$-coloring of the complete graph with vertex set
 $ a,b,c $ (so the vertices are colored), a contradiction.
 This proves .
 theorem CFwtetra
 Let $G$ be a clique-friendly $k$-uniform hypergraph with $|V(G)|=k+1$.
 Let $X V(G)$ with $|X|<k-1$, and suppose
 that $lk_G(X)$ is a clique. Then $G$ is a clique.
 Suppose $G$ is not a clique. Then $|E(G)|<k+1$. Since $lk_G(X)$ is a clique,
 and $|V(G)|-|X| 3$, we have that $|E(G)| 3$, contrary to the fact
 that $G$ is clique friendly.
 This proves .
 If $G$ is clique friendly then for every $X V(G)$ with
 $|X|<k-1$, and every clique $K$ in $lk_G(X)$, we have that
 $K X$ is a clique of $G$. Consequently,
 $(lk_G(X)) (G)-|X|$.
First we prove the first statement.
 Induction on $|X|$.
 Let $K$ be a clique in $lk_G(X)$. 
 Assume first that $X= x $. By , $K x $ is a clique of
 $G$, as required.
 Now let $x X$; write $X'=X x $.
 Then $K$ is a clique in $lk_G(x)(X')$, and so
 inductively $K X'$ is a clique in $lk_G(x)$.
 But also, as we have seen in the base case of the induction,
 $(K X') x $ is a clique in $G$, as required. This proves the
 first statement.
 To prove the second statement, let $K$ be a clique in $lk_G(X)$ of size
 $(lk_G(X)$. We have proved that $K X$ is a clique of $G$,
 and consequently $(G) (lk_G(X))+|X|$.
 This proves .
Now tetra and imply:
 If $G$ is $C_$-perfect then for every $X V(G)$ with $|X|<k-1$, $(lk_G(X)) (G)-|X|$.
 Berge is perfect
A $k$-uniform hypergraph is Berge if
for every induced subhypergraph $G'$ of $G$ we have:
 If $X V(G')$ with $|X|=k-2$, then 
there is a proper $((G')-k+2)$-coloring of $G'$ (so $(k-1)$-tuples are
colored) that
restricts to a proper $((G')-k+2)$-coloring of $lk_G'(X)$ (so
$(k-|X|-1)$-tuples are colored).
A $k$-uniform hypergraph is Berge2 if $G$ and $G^c$ are 
clique friendly, and for every induced subhypergraph $G'$ of $G$ we have:
 If $X V(G')$ with $|X|<k-1$, and
every clique of $G'$ containing $X$ has size $k$,
there is a proper 2-coloring of $G'$ (that
restricts to a proper 2-coloring of $lk_G'(X)$).
 If $X V(G')$ with $|X|<k-1$, and every stable set
 of $G'$ containing $X$ has size $k$, then 
there is a proper $(G')-|X|$-coloring of $G'$ (that
restricts to a proper $((G')-|X|)$-coloring of $lk_G'(X)$).
 If a $k$-uniform hypergraph is Berge2, then it is $H_$-perfect.
 Let $G$ is a Berge2 $k$-uniform hypergraph.
 Since $G$ is clique friendly,
 it is enough to prove that $G$ is $H$-perfect. Let $X V(G)$ with
 $|X|=k-2$. We need to prove that $lk_G(X)$ is a perfect graph.
 By the strong perfect graph theorem, it is enough to prove that
 for every $Y V(G) X$,
 If $(lk_G(X)[Y])=2$, then $lk_G(X)[Y]$ is $2$-colorable, and
 If $(lk_G(X)[Y])=2$, then $lk_G(X)[Y]$ is
 $(lk_G(X)[Y])$-colorable.
 Thus let $Y V(G) X$. Suppose first that
 $(lk_G(X)[Y])=2$. Since $G$ is clique friendly, 
 implies that every clique of $G[X Y]$ containing $X$ has size
 $|X|+2=k$. Now it follows from the
 first bullet in the definition of Berge2 that there is a proper
 2-coloring of $G[X Y]$, that
 restricts to a proper 2-coloring of $lk_G[X Y](X)=lk_G(X)[Y]$, as
 required.
 Now suppose that $(lk_G(X)[Y])=2$. Since $G^c$ is clique friendly,
 implies that every stable set of $G[X Y]$ containing $X$ has size
 $|X|+2=k$. Now it follows from the
 second bullet in the definition of Berge2 that there is a proper
$(G[X Y])-|X|$-coloring of $G[X Y]$, that
 restricts to a proper $((G[X Y])-|X|)$-coloring of
 $lk_G[X Y](X)=lk_G(X)[Y]$. By 
 applied in $G[X Y]$,
 we have that $(lk_G[X Y](X))=(G[X Y])-|X|$,
 and we deduce that $lk_G(X)[Y]$ is $(lk_G(X)[Y])$-colorable.
 This proves .
 t:berge
A $k$-uniform hypergraph $G$ is Berge iff it is $C_$-perfect.
Clearly if $G$ is $C_$-perfect, then $G$ is Berge.
 Thus we assume that $G$ is Berge and show that $G$ is $C_$-perfect.
 Since being Berge and being $C_$-perfect are both closed under taking
 induced subhypergraphs, it is enough to prove that:
If $X V(G)$ with $|X| k-2$, then 
there is a proper $((G)-k+2)$-coloring of $G$ (so $(k-1)$-tuples are
colored) that
restricts to a proper $((G)-k+2)$-coloring of $lk_G(X)$ (so
$(k-|X|-1)$-tuples are colored).
Let $X V(G)$. 
If $|X|=k-2$, the statement follows immediately from the first bullet in the
definition of Bergeness. So we may assume that $|X|<k-2$.
Order the vertices of $V(G)$ as $v_1, , v_n$ so that
$X= v_1, v_|X| $.
Let $Y V(G)$ with $|Y|=k-2$ 
and let $i$ be maximum such that
 $v_i Y$.
 Let $R(Y)=lk_G(Y)[v_i+1, , v_n]$.
Then $R(Y)$ is a graph.
 Since $|Y|=k-2$, the first bullet of the definition of Bergeness implies that
there is a proper $((G)-k+2)$-coloring $c_Y$ of $G$ (so $(k-1)$-tuples are
colored) that
restricts to a proper $((G)-k+2)$-coloring of $lk_G(Y)$ (so
vertices are colored). Since $R(Y)$ is a subgraph of
$lk_G(Y)$, the coloring $c_Y$ is also a coloring of $R(Y)$.
Let $Z$ be a ($k-1$)-tuple of vertices of $G$, and let $Y$ be the $(k-2)$-initial
segment of $Z$. Define $c(Z)=c_Y(Z Y )$.
We show that $c$ is proper.
Let $F E(G)$, and let $Y$ be the initial $(k-2)$-segment of $F$.
Then $F Y$ is an edge $ab$, say, of $R(Y)$ and so
$c_Y(a) c_Y(b)$. But now $c(Y a ) c(Y b )$, and
so $F$ is not a monochromatic $K_k^k-1$ in $c$. 
Next we show that $c$ restricts to a proper coloring of $lk_G(X)$.
Let $F E(lk_G(X))$, let $Z$ be the initial $(k-2-|X|)$-segment of
$F$, and let $Y=X Z$.
Then $|F Z|=2$, say $F Z= a,b $. Since
 $X= v_1, v_|X| $,
 it follows that $c(Z a )=c_Y(a)$ and $c(Z b )=c_Y(b)$.
 But $ab$ is an edge of $R(Y)$ and so
$c_Y(a) c_Y(b)$. Consequently, $c(Z a ) c(Z b )$, and
therefore $F$ is not a monochromatic $K_k-|X|^k-1-|X|$ in $c$ when viewed as a
coloring of $lk_G(X)$. This proves that $G$ is $C_$-perfect.
We now prove:
 t:main
An $H_$-perfect hypergraph is $C_$-perfect.
 Let $G$ be an $H_$-perfect $k$-uniform hypergraph. 
 By it is enough to prove that $G$ is Berge.
 We need to show that for every induced subhypergraph $G'$ of
$G$ we have
If $X V(G')$ with $|X|=k-2$, then 
there is a proper $((G')-k+2)$-coloring of $G'$ (so $(k-1)$-tuples are
colored) that
restricts to a proper $((G')-k+2)$-coloring of $lk_G'(X)$ (so
$(k-|X|-1)$-tuples are colored).
 Let $G'$ be an induced subhypergraph of $G$, and let $X V(G')$ with
 $|X|=k-2$. 
 Order the vertices of $V(G)$ as $v_1, , v_n$ so that
$X= v_1, v_|X| $.
Let $Y V(G')$ with $|Y|=k-2$ 
and let $i$ be maximum such that
 $v_i Y$.
 Let $R(Y)=lk_G'(Y)[v_i+1, , v_n]$.
 Then $R(Y)$ is a graph.
 Moreover, $lk_G'(Y)$ is an induced subgraph of $lk_G(Y)$,
 and therefore $R(Y)$ is an induced subgraph of 
$lk_G(Y)[v_i+1, , v_n]$.
 Since $|Y|=k-2$ and $G$ is $H_$-perfect (and therefore $H$-perfect),
 we have that $lk_G(Y)$ is a perfect graph. It follows that $R(Y)$ is a
 perfect graph. Consequently, $R(Y)$ has a proper
 $(R(Y)) (lk_G'(Y))$-coloring
 $c_Y$. Since $G$ is $H_$-perfect (and
 therefore
 clique friendly) it follows that $G'$ is clique-friendly, and so
 $(lk_G'(Y)) (G')-k+2$.
Let $Z$ be a ($k-1$)-tuple of vertices of $G'$, and let $Y$ be the $(k-2)$-initial
segment of $Z$. Define $c(Z)=c_Y(Z Y )$.
We show that $c$ is proper.
Let $F E(G')$, and let $Y$ be the initial $(k-2)$-segment of $F$.
Then $F Y$ is an edge $ab$, say, of $R(Y)$ and so
$c_Y(a) c_Y(b)$. But now $c(Y a ) c(Y b )$, and
so $F$ is not a monochromatic $K_k^k-1$ in $c$. 
Since $lk_G'(X)=R(X)$, and the restriction of $c$ to $R(X)$ is $c_X$,
it follows that $c$ restricts to a proper coloring of $lk_G'(X)$.
This proves
that $G$ is Berge. Now follows from .
To summarize we have:
 $H_$-perfect $$ Berge $ C_$-perfect,
 and $C_$-perfect $$ Berge.
### Proper coloring and Ramsey numbers
A well-known equivalent definition Lov72 of perfect graphs (at the heart of the alternative proof of the Weak Perfect Graph
Theorem given in {{cite key="Gas96" text="Gas96"}}) is the
following key fact:
A graph $G$ is perfect if and only if for every induced subgraph $G'$ of
$G$ we have that $(G')(G') |V(G')|$.
We mention yet another related notion of perfect hypergraphs.
Denote by $R_s(k)$ the minimum integer such that for every $n R_s(k)$ in
every $s$-coloring of $K^k-1_n$ there is a monochromatic $K^k-1_k$.
Then $R_s(2)=s+1$, and $G$ is perfect if
$|V(G')| < R_(G') (G')(2)$
for every induced subgraph $G'$ of $G$.
 Definition of $R$-perfect:
A $k$ uniform hypergraph $G$ is $R$-perfect if $|V(G)|<R_((G)-k+2)((G)-k+2)(k)$,
and this property holds for all induced subhypergraphs and links.
$R$-perfect graphs are weakly perfect. We do not know if every weakly perfect graph is $R$-perfect, and not
even if every $H_ $-perfect hypergraph is $R$-perfect.
The connection to proper coloring is seen by the following proposition
(which implies that doubly-perfect hypergraph graphs are $R$-perfect).
 Let $G$ be a $k$-uniform hypergraph. If
 ]
 $G$ admits a proper coloring with $(G)-k+2$ colors
 and its complement $G^c$ admits a proper coloring
 with $ (G)-k+2$ coloring 
 e:ram
 |V(G)|<R_((G)-k+2)((G)-k+2)(k).
Let $c^G$ be the $((G)-k+2)$-coloring of $K^k-1_[V(G)]$ 
and let $c^G^c$ be the $((G)-k+2)$-coloring of $K^k-1_[V(G)]$.
For every $(k-1)$-tuple $e$ let $c(e)=(c^G(e),c^G^c(e))$.
Then $c$ is a coloring of $K^k-1_[V(G)]$ with $((G)-k+2)((G)-k+2)$ colors.
It remains to show that there is no monochromatic $K^k-1_k$ in $c$.
 Suppose that $Y V(G)$ is a monochromatic $K^k-1_k$ in $c$.
 If $Y E(G)$, then the coloring is not monochromatic in
 the first coordinate, and if 
 $Y E(G)$, then the coloring is not monochromatic
 in the second coordinate, a contradiction. This proves .
 The class of $k$-uniform hypergraphs described by property [PC] for all induced subhypergraphs (but not necessarily links),
 and the class of $R$-perfect hypergraphs are both self-complementary classes that again, for $k=2$
 consist of the class of perfect graphs.
 A few examples of $H_$-perfect hypergraphs
In this subsection we list a few constructions that yield $H_$-perfect $k$-uniform
hypergraphs.
First, a disjoint union of two $H_$-perfect hypergraphs is $H_$-perfect.
Simple 3-uniform hypergraphs are
$H_$-perfect, and so are tripartite 3-uniform hypergraphs.
More generally $k$-uniform hypergraphs, in which no two edges share more than $k-2$ vertices, are $H_$-perfect
and so are $k$-partite $k$-uniform hypergraphs.
A simple induction gives another natural family:
 Let $G$ be a $H_$- perfect $k$-uniform hypergraph, and let $H$ be the hypergraph of cliques
 of size $r$ ($r>k$) in $G$. Then
 $H$ is $H_$-perfect.
 Remark: The class of graphs $ P_k$ for which the hypergraphs of cliques 
of size $k$
are $H_$-perfect seems an interesting extension of the class of perfect graphs.
 $H_$-perfect triangulated spheres
Recall that $k$-partite $k$-uniform hypergraphs are $H_$-perfect.
The converse is far from being true: indeed, simple hypergraphs
are $H_$-perfect and they can have arbitrary large chromatic number NesRod79.
Here is an especially nice class of $H_$-perfect hypergraphs.
 Let $G$ be an $r$-uniform hypergraph whose edges form a triangulation of an $(r-1)$-dimensional sphere other than $K_r+1^r $.
 Then if $G$ is $H_$-perfect it is
 $r$-partite. 
For $r=3$ this is a reformulation of Ore's theorem for planar graphs. The general case
follows from known high dimensional extensions of Ore's theorem
that asserts that if all links of $(r-3)$-faces of an $(r-1)$-dimensional sphere $S$ are even cycles then
the graph of $S$ is $r$-colorable.
See, e.g., GooOni78 (mainly for $r=4$), Jos02 (for arbitrary dimensions), 
and references in these papers.
## Perfect cocycles
 s:co
 $H$-perfect cocycles
A graph whose cocycle is doubly perfect yet not $H$-perfect since $lk_co(G)(v) C_7$.
Let $G$ be a graph. An unordered triple $ x,y,z V(G)$
is $G$-odd if $|E(G[ x,y,z ])|$ is odd. 
We denote by $co(G)$ the $3$-uniform hypergraph with
vertex set $V(G)$ and such that 
$ x,y,z E(co(G))$ if and only $ x,y,z $ is $G$-odd.
Hypergraphs in $co(G)$ are called 3-cocycles or two-graphs ( Sei76).
Note that every cocyle and every complement of a cocycle is
clique friendly. Moreover, by doubly perfect 3-uniform
hypergraphs are cocycles. 
We start with two observations.
 Let $G$ be a graph. Then
 $co(G)^c=co(G^c)$.
 For $X V(G)$, $co(G)[X]=co(G[X])$.
 A $3$-cocycle is $H$-perfect if and only if it is both
 $H_$-perfect and $H_$-perfect.
 In particular, if a $3$-cocycle is $H$-perfect, then it is doubly perfect.
 Let $F$ be an $H$-perfect $3$-cocycle. Then $F^c$ is $H$-perfect.
 By $F^c$ is a cocycle.
 Then both $F$ and $F^c$ are clique friendly. It follows that $F$ and $F^c$ are both
 $H_$-perfect, and therefore
 $F$ is both $H_$-perfect and $H_$-perfect.
 Now by both $F$ and $F^c$ are
 $C_$-perfect, and therefore $F$ is doubly perfect.
The goal of this section is to describe graphs $G$ for which
$co(G)$ is $H$-perfect, and to
study the larger class of graphs $G$ for which $co(G)$ is doubly perfect.
For a graph $G$ and a vertex $v V(G)$ we denote by $N_G(v)$ the set
of neighbors of $v$, and by $M_G(v)$ the set of non-neighbors of $v$.
Note that $v N_G(v) M_G(v)$. When there is no danger of
confusion we omit the subscript $G$. Let $v V(G)$.
We define the graph $G^+(v)$ as follows.
$V(G^+(v))=V(G) v $ and
$xy E(G^+(v))$ if and only if one of the following statements holds:
 $x,y N_G(v)$ and $xy E(G)$
 $x,y M_G(v)$ and $xy E(G)$
 $x N(v)$, $y M(v)$ and $xy E(G)$.
Note that $G^+(v)=lk_co(G)(v)$.
 Let $G$ be a graph.
 Then for every $v V(G)$ we have
 $ (G^+(v)) (co(G))-1$, and
 $(G^+(v)) (co(G)-1$.
 By .2 it is enough to prove the first statement.
 Let $K$ be a clique in $G^+(v)$. Then by 
 $K v $ is a clique in $co(G)$, 
and so $(G^+(v)) (co(G)-1)$.
This proves .
 Let $G$ be a graph such that $co(G)$ is perfect.
Then for every $v V(G)$ the graph $G^+(v)$ is 
 $(co(G))-1$-colorable.
 This follows immediately from the definition of perfection applied with
 $X= v $.
Repeating the proof of we also deduce the converse
 (Maria: of course what I should do is rephrase in such a way
that this follows, but I didn't want to make changes in Section 1 at this point).
 Let $G$ be a graph such that for every $v V(G)$ the graph $G^+(v)$ is 
 $(co(G))-1$-colorable, and the graph $(G^+(v))^c$ is 
 $(co(G))-1$-colorable. The $co(G)$ is perfect.
 allows us to strengthen further:
 Let $G$ be a graph such that for every $v V(G)$ the graph $G^+(v)$ is 
perfect. The $co(G)$ is perfect.
Next we define a family of graphs that we call ``pre-odd-holes''.
A pair $(G,v)$ where $G$ is a graph with an even number $ 6$ of vertices,
and $v V(G)$ is a
 pre-odd-hole centered at $v$ if there exists an even integer $k$ such that
$V(G) v $ can be partitioned into $k$ disjoint non-empty subsets
$P_1, , P_k$
and the edges of $G$ are as follows. 
 $N_G(v)=_i P_i$.
 For every $i$, $G[P_i]$ is a path with vertices $p_1^i, , p_n_i^i$
 in order.
 If $i j$ and $i=j 2$ then there are no edges between $P_i$ and
 $P_j$.
 If $i j 2$ and $|i-j| 1 k$, then every vertex of
 $P_i$ is adjacent to every vertex of $P_j$.
 If $k>2$, $j=i+1$, or $i=k$ and $j=1$ then $p_n_i^i$ is non-adjacent to
 $p_1^j$ and all the other edges between $P_i$ and $P_j$ are present.
 If $k=2$, then $p_n_1^1$ is non-adjacent to $p_1^2$,
 $p_1^1$ is non-adjacent to $p_n_2^2$, and all the other edges between
 $P_1$ and $P_2$ are present.
.
A pair $(G,v)$ is a pre-odd-antihole centered at $v$ if $(G^c,v)$ is a
pre-odd-hole centered at $v$.
We say that a graph $G$ is a pre-odd-hole if $(G,v)$ is a pre-odd-hole
centered at $v$ for some $v V(G)$; a pre-odd-antihole is defined
similarly.
A net is a graph with vertex set $ x_1,x_2,x_3,y_1,y_2,y_3 $ where
$ x_1,x_2,x_3 $ is a triangle, and for $i=1,2,3$ $x_i$ is the unique
neighbor of $y_i$. An antinet is the complement of a net.
For a graph $G$ and an induced subgraph $H$ of $G$,
we say that $v V(H)$ is a center for $H$
if $v$ is complete to $V(H)$, and an anticenter for $H$ if
$v$ is anticomplete to $H$.
We say that $G$ is pure if
 No odd hole of $G$ has a center.
 No odd antihole of $G$ has a center.
 No odd hole of $G$ has an anticenter.
 No odd antihole of $G$ has an anticenter.
 No induced subgraph of $G$ is a pre-odd-hole.
 No induced subgraph of $G$ is a pre-odd-anti-hole.
We prove:
 $co(G)$ is $H$-perfect if and only if $G$ is
 pure.
 By 
 the Strong Perfect Graph theorem,
 it is enough to prove that $G$ is pure if and only if for every $v V(G)$,
 the graph $G^+(v)$ is Berge.
Let us say that $v V(G)$ is pure if all of the following hold.
 $v$ is not a center for an odd hole of $G$. 
 $v$ is not a center for an odd antihole of $G$.
 $v$ is not an anticenter for an odd hole of $G$.
 $v$ is not an anticenter for an odd antihole of $G$. 
 $(H,v)$ is not a pre-odd-hole with center $v$ for any induced subgraph
 $H$ of $G$.
 $(H,v)$ is not a pre-odd-antihole with center $v$ for any induced
 subgraph $H$ of $G$.
Cleary $G$ is pure if and only if every vertex of $G$ is pure.
We show that for $v V(G)$ the graph $G^+(v)$ is Berge if and only if $v$
is pure.
 Let $v V(G)$, write
 $N=N_G(v)$ and $M=M_G(v)$.
 Suppose $C$ is an odd hole in $G^+(v)$ with vertices
 $c_1,, c_2t+1,c_1$ in cyclic order.
 If $V(C) N$, then $v$ is a center for $C$, and if
 $V(C) M$, then $v$ is a an anticenter for $C$.
Now assume that $C$ meets both $N$ and $M$.
 Let $ A,B = N,M $.
 Note that
 if $x$ and $y$ are two consecutive vertices of $C$, and they are both
 in $A$ or both in $B$, then 
 $xy E(G)$,
 if $x$ and $y$ are two consecutive vertices of $C$, and $x A$ and
 $y B$, then $xy E(G)$
 if $x,y$ are non-consecutive vertices of $C$, and they are both
 in $A$ or both in $B$, then 
 $xy E(G)$,
 if $x,y$ are non-consecutive vertices of $C$, and $x A$ and $y B$,
 then $xy E(G)$.
A sector of $C$ is the vertex set of a maximal path of $C$ that is contained in $M$ or in $N$. Thus for some even integer $k$, the set
$ c_1, , c_2t+1 $ can be partitioned into sectors
$P_1, , P_k$ where
$ c_1, , c_2t+1 N=_i P_i$.
Now it is easy to check that $G[ v,c_1, , c_2t+1 ]$ is 
a pre-odd-hole centered at $v$.
Conversly, if $(H,v)$ is a pre-odd-hole centered at $v$, then traversing
the paths $P_1, , P_k$ (from the defintion of a pre-odd-hole) in order
we obtain and odd hole in $G^+(v)$.
This show that $G^+(v)$ contains an odd hole if and only
if $v$ fails to satisfy
one of the odd-numbered conditions for being pure.
Applying this to $G^c$, we deduce that
$G^+(v)$ contains an odd antihole if and only if $v$ fails to satisfy
one of the even-numbered conditions for being pure.
Thus we showed that $v$ is pure if and only if $G^+(v)$ is Berge.
Since $G$ is pure if and only if every vertex of $G$ is pure, this proves .
In view of we deduce
 $G$ is pure if and only if $co(G)$ is both $H_$-perfect and
 $H_$-perfect. In particular, if
 $G$ is pure, then $co(G)$ is doubly perfect.
 Doubly-perfect cocycles
We present many examples of graphs $G$ such that $co(G)$ is not doubly perfect.
The class of graphs $G$ for which $co(G)$ is doubly perfect is closed under induced subgraphs
and hence it can be described in terms of forbidden induced subgraphs. However, our examples
suggest that such a description could be out of reach.
Start with a triangle-free graph $H$ with chromatic number $ (H) >3$.
Next, add a new vertex $v$ adjacent to an arbitrary subset $A V(H)$. Consider now the graph
$G$ obtained from $H+v$ by the following operation: for every edge $e=(x,y)$ where
$x A$ and $y V(H) A$, $e E(G)$ iff $e E(H)$. For all other edges
$e E(G)$ iff $e E(H)$. (In other words, we switch between edges and nonedges between $A$ and $V(H)
 A$.)
 $co(G)$ is not $C_$-perfect.
We need two claims. 
Let $v V(G)$. Then $lk_co(G)(v) =H$
A triple $ v,a,b $ belongs to $co(G)$ if it has an odd number of edges from $G$.
If $a$ and $b$ are both in $A$ or in $V(H) A$ this occurs iff $ab$ is an edge in $H$.
If $a A$ and $b V(H) A$ this occurs iff $ab$ is not an edge of $G$ and hence is an edge in $H$.
$ (co (G))=4$.
Since $lk_co(G)(v) =H$, there is not even $K_4^3$ in $co(G)$ that includes the vertex $v$. $co (G)$ and $co(H)$ restricted to
all other vertices coincide and it is easy to verify that $co(H)$ contains no $K_5^3$ when $H$ is triangle-free.
To conclude the proof of triangle-free
we note that a proper coloring of pairs of vertices of $co (G)$ with $t$ colors restricts to a proper vertex coloring of $H$
with $t$ colors, and since
 $(H) >3 = (co(G))-1$, we deduce that $co(G)$ is not $C_$-perfect.
 Simonyi's characterization of entropy splitting hyperhraphs
Now we describe a notion of perfect hypergraphs 
which is closely
related to (and yet interestingly different from) our notion of doubly-perfect hypergraphs.
In CKLMS90 Csisz 'ar, K "orner, Lov 'asz, Marton, and Simonyi gave a characterization of perfect graphs in
terms of the equality case of certain subadditivity inequality (by K "orner) involving graph entropy.
Gabor Simonyi Sim95 studied cases of equality for an extended entropic inequality for $k$-uniform hypergraphs. This led to the
the class of entropy splitting hypergraphs giving an extension of the notion of perfectness to uniform hypergraphs.
Both these papers are related to K "orner's important notion of
graph entropy Kor73 and subsequent works by K "orner and Longo, and K "orner and Marton.
As proved by Simonyi, for $k>3$ only complete and edgeless hypergraphs have the entropy splitting property.
For $k=3$ entropy-splitting hypergraphs is a restricted class of 3-uniform hypergraphs and
below are several equivalent characterizations of this class:
 enumerate
 On every four vertices they have an even number of edges and, in addition, they do not contain a special
 hypergraph on 5 vertices as an induced subhypergraph. This special hypergraph is (in our language) $co(C_5)$,
 the cocycle defined by the five length cycle.
 These 3-uniform hypergraphs can be obtained by starting with a single edge on three vertices
 and applying two operations (any number of times in any order):
 a) taking the complementary 3-uniform hypergraph
 b) duplicating a vertex.
 Here, duplicating a vertex $v$ consists of introducing a new vertex $v'$
 that appears in an edge $v'xy$ iff $vxy$ is also an edge. (The two vertices $v$ and $v'$ do not appear together in any edge.)
 The class of cocycles of cographs. (We recall that cographs are graphs that can be obtained from a single vertex graph
 by repeated applications of disjoint union and taking complements. Equivalently they are the class of graphs
 with no induced path on four vertices.)
 Entropy splitting 3-uniform hypergraphs have a ``leaf-pattern'' representation defined as follows:
 Given a tree with all its inner (non-leaf) vertices labeled with 0 or 1 (in an arbitrary manner),
 the leaf-pattern of this labeled tree is the following 3-uniform hypergraph.
 Its vertices are the leaves of the tree and three leaves, $x,y,z$ form an edge iff the unique common
 point of the three paths $x-y, y-z, x-z$ is labeled with 1.
 enumerate
The equivalence of the classes given by the first and second items requires work
and it turned out that this equivalence goes back to a 1984 paper by Gurvich Gur84. 
It follows that entropy-splitting 3-uniform hypergraphs form a subclass of $H$-perfect 3-uniform cocycles
(and hence also of doubly perfect 3-uniform hypergraphs). It is easy to see that cographs are pure. The first four
obstruction to purity contain holes or antiholes, and therefore contain paths on four vertices.
The last two require a little more analysis, but it is still true
that they contain four-verex paths.
$C_5$ is pure simply because all obstruction to purity have at least 6 vertices.
Therefore the 5-vertex hypergraph $co(C_5)$ is an $H$-perfect cocycle and it is not an entropy splitting hypergaph. 
 Remark: Gabor
Simonyi pointed out to us also a direct inductive argument that entropy-splitting hypergraphs are doubly perfect.
 Connections, problems, and other notions of perfectness
 s:o
 Vertex colorings and $$-boundedness
The families of hypergraphs described in this paper are closed under induced subhypergraphs and therefore can be described
in terms of forbidden induced subhypergraphs. The study of families of
graphs described in terms of forbidden induced subgraphs is
a rich part of graph theory and extensions for uniform hypergraphs are of interest.
In our definitions we replaced vertex coloring for perfect graphs with proper
colorings of sets of $(k-1)$ vertices but it is of interest to also examine vertex colorings. 
 A family of $k$-uniform hypergraphs is $$-bounded if for some
 function $f$ the vertices of every hypergraph $G$
 in the family can be covered by $f( (G))$ independent sets.
 A family of $k$-uniform hypergraphs is -bounded if the family of its complements are $$-bounded
 or , in other words, if for some
 function $f$ the vertices of every hypergraph $G$
 in the family can be covered by $f( (G))$ cliques.
 For graphs ($k=2$) this notion was studied starting with works of Gy 'arf 'as and others,
 see ScoSey20 for a recent survey. For example, it is known
 that the class of graphs with no odd holes is $$-bounded.
 Problem: Are $H_$-perfect (or even $C_$-perfect) $k$-uniform hypergraphs -bounded?
 (Equivalent formulation: Are $H_$-perfect hypergraphs $$-bounded?)
As we already mentioned, $H_$-perfect hypergraphs are not $$-bounded since
simple hypergraphs that can have arbitrary large chromatic number are $H_$-perfect.
It is easy to see (directly) that doubly-perfect 3-hypergraphs are $$-bounded with $f(m)=m-1$.
Indeed if $ (G)=t$ then for a vertex $v$ $ (lk_G(v))=t-1$ and therefore the vertices of $lk_G(v)$
can be covered by $t-1$ independent sets. Now, since $G$ is a cocycle
these independent sets remain independent in $G$ and
adding $v$ to
one of them describes $V(G)$ as the union of $t-1$ independent set.
The class of $$-bounded $k$-uniform hypergraphs
with $f(m)=m-k+2$ seems another interesting extension of perfect graphs.
The strongest form of $$-boundedness that we can have for $k$-uniform hypergraphs is with
$f(n)= n/(k-1) $,
and the restricted class of $$-bounded $k$-uniform hypergraphs
with $f(n)= n/(k-1) $ is yet another extension
of perfect graphs worthy of study.
 Analogs for chordal graphs and for interval graphs
A different avenue for perfect hypergraphs could start with various high dimensional
extensions from the literature for chordal graphs. One definition is that a $k$-uniform
hypergraph $G$ is ``chordal''
if its clique complex $C(G)$ is $(k-1)$-Leray, meaning that $H_i(K)=0$ for every $i k-1$ and
every induced subcomplex $K$ of $C(G)$. (Here, the clique complex $C(G)$ of a hypergraph $G$ 
is the simplicial complex on the vertices of $G$ whose faces correspond to sets of vertices that span a complete hypergraph.)
This definition of chordality coincided with the
definition of chordal graphs for $k=2$, namely
the homological condition simply asserts that the graph has no induced cycles with more than three edges.
Certain refinements of this notion were considered in ANS16,Adi17. A very different notion
of ``chordal hypergraphs'' was defined by Voloshin in his book Vol09 Chapter 8.
 It is known, AKMM02 that
 if $G$ is a $k$-uniform chordal hypergraph (according to the definition above)
 then it is -bounded,
 in other words if $= (G)$ then $G$ can be covered by $f(,k)$ cliques.
An interesting larger class of hypergraphs extending the class of graphs with no odd holes
would allow $(k-1)$-dimensional homological cycles provided they are $k$-partite.
We do not know if -boundedness still holds.
(Imposing this condition both for $G$ and its complement leads again to the class
of perfect graphs for $k=2$.)
A special case of chordal $k$-uniform hypergraphs (which motivated their definition)
are those represented by collections of convex sets in $R^k-1$. Given such a collection we consider the hypergraph where
vertices correspond to sets of the collection, and edges correspond to $k$ sets with non-empty intersection. 
When $k=2$ we obtain the class of interval graphs.
 The Hadwiger--Debrunner property
Another notion worth considering 
is the following:
Consider the class of $k$-uniform hypergraphs $G$ with the following property (that we call the $HD_r$-property): 
If $H$ is an induced subhypegraph of $G$ and if $p$ and $q$, $V(H) p > q k$, are integers satisfying
 p(r-1)<(q-1)r,
and if every set of $p$ vertices, contains a complete subhypergraph of size $q$
then $V(G)$ can be covered by $p-q+1$ cliques.
 Wagner conjectured (see Eck03) that every $k$-uniform hypergraph has the $HD_k$ property, and we are mainly
 interested in the case that $r=k-1$.
 Perfect graphs are graphs with the $H_1$-property.
 A proof of the $HD_k-1$-property
 for $k$-uniform hypergraphs associated with families of convex sets in $R^k-1$ goes back to Hadwiger and Debrunner HD57. 
 Voloshin's C-perfectness
A different notion of perfectness for hypergraphs was pioneered by Voloshin Vol95,Vol02
and further studied by Bujt 'as and Tuza BujTuz09. Voloshin considered colorings of hypergraphs $G$ where
no edge is multicolored (or rainbow). He defined $ (G)$ as the maximum number of colors in such
a coloring. Clearly, $ (G) (G)$, 
and $G$ is perfect according to Voloshin if for every induced subhypergraph $H$,
$ (H)= (H)$. 
 Is there a homological description of perfect graphs?
We mentioned that chordal graphs have a simple homological description: $G$ is chordal if and only if for every induced subgraph $H$ of $G$, $H_i(C(H))=0$, for every $i>0$, where $C(H)$ is the clique complex of $H$. 
It is an interesting question if a similar homological definition exists for perfect graphs. 
 *Acknowledgment We are thankful to Gabor Simonyi, Vitaly Voloshin and an anonymous
referee for helpful remarks. We thank
the referee especially for detecting several mistakes in an earlier version of the paper. 
 Adi17 K. Adiprasito, Toric chordality, J. Math. Pures Appl. 108 (2017), 783--807. 
 ANS16 K. Adiprasito, E. Nevo, A. Samper,
 Higher chordality: from graphs to complexes. Proc. Amer. Math. Soc. 144 (2016), 3317--3329.
 AKMM02 N. Alon, G. Kalai, J. Matousek, and R. Meshulam,
 Transversal numbers for hypergraphs arising in geometry, Adv. Appl. Math. 29 (2002), 79--101. 
 BujTuz09 C. Bujt 'as and Z. Tuza, C-perfect hypergraphs, J. Graph theory 64 (2009), 132--149.
 CRST06 M. Chudnovsky, N. Robertson, P. Seymour, R. Thomas,
 The strong perfect graph theorem, Annals of Mathematics,
 164 (2006), 51--229. 
 CKLMS90 I. Csisz 'ar, J. K "orner, L. Lov 'asz, K. Marton, G. Simonyi, Entropy splitting for
antiblocking corners and perfect graphs, Combinatorica, 10 (1990), 27--40.
 Eck03 J. Eckhoff, A Survey of Hadwiger-Debrunner $(p,q)$-problem, Discrete and
Computational Geometry, The Goodman-Pollack Festschrift Algorithms
and Combinatorics, 25 (2003), 347--377.
 Gas96 G. S. Gasparian, 
Minimal imperfect graphs: A simple approach
 Combinatorica 16(1996), 209--212.
 GooOni78
 J. E. Goodman and H. Onishi, Even Triangulations of $S^3$ and the Coloring of Graphs,
 Trans. of the Amer. Math. Soc. 246 (1978) 501--510.
 Gur84 V. A. Gurvich, Some properties and applications of complete edge-chromatic graphs and
hypergraphs, Soviet Math. Dokl. 30 (1984), 803--807.
 HD57 H. Hadwiger and H. Debrunner, "Uber eine Variante zum Helly‘schen Satz, Arch. Math. 8
(1957), 309--313.
 Jos02
 M. Joswig, Projectivities in simplicial complexes and colorings of simple polytopes, Math. Z., 240 (2002), 243--259.
 Kor73 J. K "orner, Coding of an information source having ambiguous alphabet and the
entropy of graphs, in: Transactions of the 6th Prague Conference on Information
Theory, 1971, Academia, Prague, (1973), 411--425.
 Lin08 N. Linial, What is high-dimensional combinatorics, Lecture at Random-Approx., August 2008,
 https://www.cs.huji.ac.il/ nati/PAPERS/random_approx_08.pdf.
 Lin18 N. Linial, Challenges of high-dimensional combinatorics,
 lecture at
 Laszlo Lov 'asz 70th birthday conference, Budapest July
 2018. http://www.cs.huji.ac.il/ nati/PAPERS/challenges-hdc.pdf .
 L. Lov 'asz,
 Normal hypergraphs and the perfect graph conjecture
 Disc. Math., 2 (1972), 253-267.
 NesRod79 J. Nesetril and V. R "odl,
 A short proof of the existence of highly chromatic hypergraphs without short cycles J. Combin. Theory Ser. B,
 27 (1979) 225--227
 Rod77 V. R "odl, On the chromatic number of subgraphs of a
given graph, Proc. Amer. Math. Soc. 64 (1977), 370--371.
 ScoSey20 A. Scott and P.D. Seymour, a survey of $$-boundedness, preprint.
 Sei76 J. J. Seidel, A survey of two-graphs. In: Colloquio Internazionale sulle
 Teorie Combinatorie (Proceedings, Rome, 1973), Vol. I,(1976), pp. 481--511.
 Sim95 G. Simonyi, Entropy splitting hypergraphs, J. Combin. Theory Ser. B, 66 (1996),
 310--323.
 Vol95 V. I. Voloshin, On the upper chromatic number of a hypergraph, Australasian
J. Combinatorics 11 (1995), 25--45.
 Vol02 V. I. Voloshin, Coloring Mixed Hypergraphs: Theory, Algorithms and
Applications, Fields Institute Monograph, American Mathematical Society,
Providence, RI, 2002.
 Vol09 V. I. Voloshin, Introduction to Graph and Hypergraph Theory
Nova Science Publishers, New York, 2009.

## Bibliography

- {{cite key="Lin08" text="Lin08"}}  ().
- {{cite key="Lin18" text="Lin18"}}  ().
- {{cite key="Gas96" text="Gas96"}}  ().
