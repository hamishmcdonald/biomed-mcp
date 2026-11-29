---
title: "pursuing"
year: ""
doi: ""
source_format: "latex"
source_path: "levin_archive\papers\0000UnknownPursuingLatex"
quality: "ok"
quality_reasons: ""
---

# pursuing

Comments on Thomason's paper on closed model structure on
 (Cat).
I couldn't resist last night and had to look through Thomason's
preprint on the closed model structure of
. The paper is really pleasant
reading -- and it gives exactly what had been lacking me in my
reflections lately on the homotopy theory of -- namely, a class
of neat monomorphisms $Y X$ which all have the property that cobase
change by these preserves weak equivalence, the so-called *Dwyer
 maps*.These Dwyer maps are not closed under retracts, so
 introduced the
 *pseudo-Dwyer
 maps* which are, and *they* are now called Dwyer maps. I
had hoped for a while that ``open immersions'' and their duals, the
``closed immersions'' (namely sieve and cosieve maps, in Thomason's
wording), have this property, and when it turned out they hadn't, I
had been at a loss of what stronger property to put instead, wide
enough however to allow for the standard factorization statements for
a map to go through. The definition of a Dwyer map is an extremely
pretty one -- it is an open immersion $Y X$ such that the induced
map from $Y$ into its closure $ Y$ should have a right
adjoint. Now this implies that $Y Y$ is aspheric, and I
suspect that this extra condition on an open immersion $Y X$ should
be sufficient to imply that it has the ``cofibration property'' above
with respect to weak equivalence. It would mean in a sense that the
given open immersion is very close to being a closed immersion too,
without however being a direct summand necessarily. The dual notion is
that of a closed immersion such that the corresponding interior
$ Y$ of $Y$ in $X$ gives a map $ Y Y$ which has
a left adjoint, or only which is ``coaspheric''. By Quillen's duality
principle, if one notion works well for pushouts, so does the
other. -- With this notion in hands, it shouldn't be difficult now to
get a closed model structure on a lot simpler than
Thomason's. Visibly, he was hampered by the standing reflex: homotopy
= semi-simplicial algebra, which caused him to pass by the detour of
the category of semi-simplicial complexes, rather than
just working in itself. I'll have to come back upon this in
part of the notes, where I intend to investigate the
homotopy properties of and elementary modelizers ,
including the existence of closed model structures.
Some comments of Thomason's at the end of his preprint, about
application to algebraic K-theory, seem to indicate that the notion of
``integration'' and ``cointegration'' of homotopy types I have been
interested in, has been studied (under the name holim and hocolim) in
the context of closed model categories by Anderson (his paper appeared
in 1978). As I am going to develop
some ideas along these lines in part on derivators, I
should have a look at what Anderson does, notably what his
assumptions on the indexing categories are. Thomason seems to believe
that the closed model structure of is essential for being able
to take homotopy limits -- whereas it is clear a priori to me that the
notion depends only on the notion of weak equivalence. Indeed, he
seems to consider the possibility of taking homotopy limits in
as the main application of his theorem, and in order to apply
Anderson's results, believes it is necessary to be able to give
concrete characterizations for ``fibrations'' and ``cofibrations'' of
his closed model structure. Now, it turns out that the case he is
interested in (for proving ``Lichtenbaum's
conjecture'') is a typical
case of *direct* homotopy limits, namely ``integration'' -- which
can be described directly in in such an amazingly simple way
(as sketched in section , p. --). Thus, I feel for this application, the
closed model structure is wholly irrelevant. As for cointegration, I
do not expect that there is a comparably simple construction of this
operation within the modelizer , but presumably there is when
taking -Gr-stacks as models (as suggested by the ``geometric''
approach to cohomology invariants, via stacks, where the operation of
``direct image'', namely cohomology precisely, is the obvious one,
whereas inverse images are more delicate to define, by an adjunction
property with respect to direct images). When working in ,
cointegration of homotopy types should be no more nor less involved
than in any closed model category say, and involve intensive recourse
to ``fibrations'' (in the sense of the closed model structure, or more
intrinsically, in the sense that base change by these should preserve
weak equivalence). Now the latter have become quite familiar to me
during my long scratchwork on cohomology properties of maps in ,
and I'll have to try to put it down nicely in part of the
notes.
Review of pending questions and topics
 (questions to ,
 including characterizing canonical modelizers)(questions
 1) to 5), including characterizing canonical
 modelizers).
The present ``part '' on asphericity structures (and their
relations to contractibility structures) turns out a lot longer than I
anticipated, and the end is not yet quite in sight! Therefore, before
pursuing, I would like to make a review of the questions along these
lines which seem to require elucidation, and then decide which I'm
going to deal with, before going over to part .
1) Whereas the relevant notions of
``morphisms'' and ``bimorphisms'' for contractibility structures seem
to me well understood, there remains a certain feeling of
uneasiness with respect to asphericity structures, which haven't got
yet a reasonable notion of morphism. Thus, I have left unanswered the
questions raised in section around the inclusion
condition
 [ f_!(M) M', ]
so it is not impossible that, while relying on the mere feeling that
the inclusion is just not reasonable and that the answer to the
specific questions are presumably negative, I am about to miss some
unexpected important fact! It seems I developed kind of a block
against checking -- maybe the answers are well-known and Tim Porter
will tell me Maybe I better leave the question for a later
moment, as it will ripen by itself if I leave it alone
2) I should at last introduce
contractors, and morphisms of such. When I set out on part
of the notes, I expected that the notion of a contractor would be one
main notion, alongside with the notion of a canonical modelizer -- it
turns out that so far I didn't have much use yet for one or the
other. Contractors can be viewed as categories generating
contractibility structures, just as aspherators are there for
generating asphericity structures. However, whereas any small category
is an aspherator, the same is definitely not so for contractors, as we
demand that every object in $C$ should be contractible, for the
homotopy structure in generated by $C$ itself. If we except
the case of a contractor equivalent to the final category (a so-called
*trivial* contractor), a contractor is a strict test category --
thus the notion appears somewhat as a hinge notion between the test
notions, and the ``pure'' homotopy notions and more specifically,
contractibility structures. Writing up some scratchnotes I got should
be a pure routine matter.
3) A lot more interesting seems to me to
try and resolve a persistent feeling of uneasiness which has been
floating, throughout the long-winded reflections on homotopy and
asphericity structures in parts and of the
notes. This is tied up with this fact, that my treatment of the main
notions, namely contractibility and asphericity, has been consistently
*non-autodual*. More specifically, when a category $M$ is
endowed with either a contractibility or an asphericity structure, it
does *not* follow that the opposite category $M$ is too in a
natural way. When defining homotopy relations and homotopism
structures (section , and
), these were autodual notions, but the notion of a
homotopy interval structure, which we used in order to pass from a
contractibility structure to the corresponding notions of
homotopy equivalence between maps and of homotopisms, is highly
non-autodual too. It breaks down altogether when $M$ is a ``pointed''
category, namely contains an object which is both initial and final --
in this case, for any homotopy interval structure on $M$, any two maps
in $M$ are homotopic, and any map is a homotopism, hence any object is
contractible!
Our initial motivation, namely understanding ``modelizers'' for
ordinary homotopy types, made it very natural to get involved in
non-autodual situations, as the homotopy category itself, and
the usual model categories for it, displays strongly non-autodual
features. (Thus, whereas the usual test categories all have a final
object, it is easy to see that a test category cannot possibly have an
initial object.) However, the homotopy and asphericity notions we then
came to develop make sense and are familiar indeed not only in the
``modelizing story'', but in any situation whatever which turns up,
giving rise to anything like a ``homology'' or a ``homotopy''
theory. To give one specific example, starting with an abelian
category , the corresponding homology theory is concerned with the
category of -valued complexes, say $
K^()$. The most basic notions here are the three homotopy
notions and two asphericity notions, namely: homotopy equivalence
between maps, homotopism, contractible objects, and quasi-isomorphisms
(= ``weak equivalences''), and acyclic (= ``aspheric'') objects. The
two first homotopy notions determine each other in the usual way, and
define the third, namely an object is contractible (or null-homotopic)
iff the map $0 X$, or equivalently $X 0$, is a homotopism. On
the other hand, if we use the mapping-cylinder construction for a map,
the set of contractible objects determines the set of homotopisms, as
the maps whose mapping cylinder is contractible. Likewise, weak
equivalences determine aspheric objects, and conversely if the mapping
cylinder construction is given. The question that now comes to mind
immediately is whether the two sets of notions, the three pure
homotopy notions (determining each other), and the two ``asphericity
notions'' (determining each other too), mutually determine each
other, as in the non-commutative set-up we have worked in so far. We
can also remark that the functor
 [ H^0 : K^() ]
visibly plays the part of the functor in the non-commutative
set-up, it gives rise moreover to the $ H^i$ functors (any
integer $i$) by composing with the iterated shift functor (where the
shift of $X$ is just the mapping cylinder of $0 X$),
thus the set of aspheric objects formally from the functor $
H^0$ (as the objects $X$ such that $ H^i(X)=0$ for all $i$),
much as in the non-commutative set-up the functor for a
contractibility structure determines the latter, and hence also the
corresponding asphericity structure.
Thus, the question arises of formulating the basic structures, namely
contractibility and asphericity structures, in an autodual way,
applying both to the autodual situation just described, and to the
non-autodual one we have been working out in the notes -- and if
possible even, in all situations met with so far where a homology or
homotopy theory of some kind of other has turned up. Of course, it is
by no means sure a priori that we can do so, by keeping first nicely
apart the two sets of notions (contractibility and asphericity),
namely defining them separately, and then showing that a
contractibility structures determines an asphericity structures, and
is determined by the latter. Maybe we'll have to define from the
outset a richer kind of structure, where both ``pure'' homotopy
notions and asphericity notions are involved. Also, the familiar
generalization of mapping cylinders, namely homotopy fibers and
cofibers, and the corresponding long exact sequences, will evidently
play an important role in the structure to be described. Now, this
again ties in with the corresponding structure of a derivator, as
contemplated in section , namely ``integration'' and
``cointegration'' of diagrams in a given category.
Definitely, this reflection is going to lead well beyond the scope of
the present part -- it relates rather to
part of the working program envisioned by the end of May
(section , p. --), and rather
belong to part of these notes, which presumably will
center around the notion of a derivator. There is however a more
technical question, and of more limited scope, which deserves some
thought and goes somewhat in the same direction, namely: how to define
(for a given contractibility or asphericity structure on $M$) an
*induced* structure on a category $M_/a$, where $a$ is in $M$?
There is a little perplexity in my mind, even when $M$ is of the type
 say, with $C$ a contractor and $a$ in $C$, taking the
canonical structure on -- because with the most evident choice
of an ``induced'' asphericity structure on $()_/a
(C_/a)$, namely the usual notion of aspheric objects, this
structure will practically never be totally aspheric
(unless we take $a$ to be a final object of $C$), hence will not be
associated to a contractibility structure -- whereas we expect that
the contractibility structure of should induce one on
$_/a$. Presumably, the ``correct'' notions of induced
structure, in the case of asphericity structure and the corresponding
notion of weak equivalence, should be considerably stronger than the
one I just envisioned, and correspond to the intuition of
``*fiberwise* homotopy types'' over the object $a$ (visualized as
a space-like object). A careful description of such induced structures
seems to me to be needed, and the natural place to be the present part
 of the notes.
4) A little reflection on semi-simplicial
homotopy notions (and their analogons when $$ is replaced by a
general test category $$) seems needed, in order to situate the
following fact: ss homotopy notions, namely for ss objects in any
category $A$, behave well with respect to *any* functor
 A B,
without having to assume that this functor commutes with finite
products, whereas in the context of homotopy structures, when have a
functor between categories endowed say with homotopy interval
structures (for instance, with contractibility structures), such a
 M N
behaves well with respect to homotopy notions only, it would seem, if
we assume beforehand it commutes with finite products (plus, of
course, that it transforms a given generating family of homotopy
intervals of $M$ into homotopy intervals of $N$). In
 [ M = (,A), N=(,B), ]
and comes from a functor which does
not commutes to finite products, neither does -- and
still is well-behaved with respect to ss homotopy
notions! It should be noted of course that the semi-simplicial
homotopy notions in $M$ can be defined, even without assuming that in
$A$ finite products exist, namely in situations when $M$ does not
admit finite products -- and hence, strictly speaking, the set-up of
section does not apply. All this causes a slightly
awkward feeling, which I would like to clarify and see what's going
on. I suspect it should be simple enough to do it here and now.
First, assume that $A$ is stable under finite products, and under
direct sums (with small indexing set say -- for what we want to do
with $$, finite direct sums even would be enough). We'll use
sums only with summands equal to a chosen final object $e$
of $A$, in order to get a functor
 [ I I_A : A, ]
where $I_A$ is the ``constant'' object of $A$ with value $I$, namely a
sum of $I$ copies of $e$ (sometimes also written $I e$). Using
this functor, we get a functor
 [ ! = (,) M =
(,A), ]
which I denote by
 [K K_A, ]
associating to any ss set the corresponding ``constant'' (relative to
$A$) ss object of $A$. On the other hand, because $A$ admits
finite products, so does $M$, which enables us to make use of the
homotopy notions developed in sections etc. Thus, if
 [=(I,_0,_1) ]
is any interval in $ !$, considering the corresponding
``$A$-constant'' interval $_A$ in $M$, we get homotopy notions in
$M$, which we may refer to as *-homotopy* (dropping the
subscript $A$). They can all be deduced from the elementary
-homotopy between maps in $M$, which is expressed in the known way,
in terms of a map in $M$
 [ h : _A X Y, ]
where $X$ and $Y$ are the source and target in $M$ of the two
considered maps, between which we want to find an elementary
-homotopy $h$. This map $h$ decomposes componentwise into
 h_n : (I_n)_A X_n Y_n,
and each $h_n$ can be interpreted, in view of the definition of $I_n$,
 h_n': I_n _A(X_n,Y_n),
provided we assume that taking products in $A$ is distributive with
respect to the sums we are taking, whence
 [ (I_n)_A X_n (I_n)_X_n = ]
Now to give $h$, or equivalently a sequence of maps $h_n$ in
 ``functorial in $n$ for variable $n$'', amounts to
giving a sequence of maps , satisfying a
corresponding compatibility relation for variable $n$. The point of
course is that (for any $I$ in $ !$ and $X,Y$ in $M$)
*the set of data . Thus, it can be taken as the formal
ingredient of a definition of ``elementary -homotopy'' between two
maps in $M$, without any assumptions whatever on the category $A$ we
start with. The standard case is the one when $I=_1$, the
``unit interval'', but never mind. The definition works just as well,
when $$ is replaced by any (let's say small) category $$
whatever. On the other hand, it is immediate that for a functor $M
N$ as above, induced by a functor $A B$, for two maps in $M$, any
elementary homotopy between them gives rise to an elementary homotopy
of their images in $N$ -- which is just the well-known fact (in case
$=$, $I=_1$) that $M N$ is compatible with
simplicial homotopy notions.
In order to fit this into the general framework of section
, let's remark that if $A$ is a full subcategory of a
category $A'$, then for a pair of maps in $M$, the elementary
-homotopies between these are the same as when considering the
given maps as maps in $M'=(,A')$, in which $M$ is embedded
as a full subcategory. Now, any (small, say) category $A$ can be
embedded canonically into $A'=$ as a full subcategory, and any
 [f:A B ]
embeds in the corresponding functor
 [f_!:, ]
hence the functor
 [:M N ]
embeds in the corresponding functor
 [':M' N', M'=(,),
N'=(,). ]
As , satisfy the required exactness properties, it
follows that the -homotopy notions in $M',N'$ can be interpreted in
terms of the notions of section , with respect to $_A$
and $_B$, defined now as (componentwise) constant objects of
 and respectively. Still, $f_!$ commutes to finite
products only if $f$ does, so we are still left with explaining why
$M' N'$ is well-behaved with respect to -homotopy
notions. Equivalently, we need only see this in the case of
 $M N$, when $A$ and $B$ are supposed to have the
required exactness properties to allow for the interpretation given
above of the -homotopy notions in terms of the formalism of section
, and when moreover $f$ (as $f_!$ above)
commutes with sums. This now is readily expressed by the relations
 &'(_A) _B , &'(_A X) '(_A) '(X),
i.e., while $'$ does *not* commute to finite products in
general, however it *does* commute to the products which enter in
the description of elementary homotopies (as these products can be
expressed in terms of direct sums in $A,B$, and $f$ commutes to
these).
These reflections suggest that the notions of homotopy interval
structures and contractibility structures may be generalized, in a way
that the underlying category need no longer be stable under finite
products nor even admit a final object; and likewise, the notion of a
morphism of such structures may be generalized, without assuming that
the underlying functor should commute with finite products. The
thought that this kind of generalization may be needed had already
occurred before in these notes, in connection with the corresponding
situation about twenty five years ago, when the notion of a site was
developed. But at present, the extension doesn't seem urgent yet, and
I better stop here this long digression!
The remaining questions possibly to deal with in part are
all concerned with modelizers. I'll try to be brief!
5) Consider an ``algebraic structure
type'', and the category $M$ of its set-theoretic realizations. I am
looking for a comprehensive set of sufficient conditions on $M$ to
ensure that $M$ is a ``canonical modelizer''. It seems natural to
assume beforehand that in $M$ (where at any rate small direct and
inverse limits must exist) internal $$'s exist, and more
generally, for $X,Y$ two objects over an object $S$ of $M$, that
$_S(X,Y)$ -- this implies that base change $S' S$ in $M$
commutes with small direct limits and a fortiori, that direct sums are
universal -- we may as well suppose them disjoint too. One feel quite
willing too to throw in the total $0$-connectedness assumption (cf. section ), and that every non-empty object has a section
over the final object. This preliminary set of conditions on an
algebraic structure species is of course highly unusual, however it is
satisfied for must ``elementary'' algebraic structures (by which I
mean $M $ for some small category $A$), as well as for
$n$-stacks or -Gr-stacks, for any $n$ between $0$ and . The hope
now is, in terms of these assumptions, to give a necessary and
sufficient condition in order that a) the ``canonical''
homotopy structure on $M$ be a contractibility structure, and moreover
b) the latter structure be ``modelizing'', by which we mean
that the associated -asphericity structure (
= usual weak equivalences) be modelizing, which will imply that for
*any* basic localizer , the corresponding -asphericity
structure is modelizing.
Even if I don't look into this question now, it'll turn up soon enough
in a similar shape, when it comes to prove modelizing properties for
categories of stacks of various kinds. The best we could hope for
would be a statement in terms of the category structure of $M$ alone,
with no assumption that $M$ be defined in terms of an algebraic
structure type. If I try to formulate anything by way of wishful
testing conjecture, what comes to mind is: is it enough that there
should exist a separating contractible interval? So the first I would
try to get an idea, is to see how to make a counterexample to
Digression
 (continued) on left
 exactness properties of f!
 functors.
In connection with the left exactness properties of a $f_!$ functor,
considered three days ago (section ), I have been befallen
by some doubts whether any subcategory of containing the
subcategory of standard simplices is strictly generating. I wrote
there (p. ) that as this is true for $$ itself, it
``follows a fortiori'' for any subcategory $A$ of containing
$$. Assuming $A$ to be full and denoting by $i$ the inclusion
functor, this is known to be equivalent (cf. remark
same page) to $i^*:$ being fully faithful, and in this
form, it doesn't look so obvious that when this is true for one full
subcategory, $A_0$ say, it should be true for any larger one $A$. This
thought had been lingering for a second while writing the ``a
fortiori'' and I then brushed it aside, because of the formulation of
being generating in terms of strict epimorphisms. Only the next day
did it occur to me that it is by no means clear that if a family of
maps $X_i X$ in a category $M$ is strictly epimorphic, any larger
family with same target $X$ should be ``a fortiori'' strictly
epimorphic too -- the ``a fortiori'' is known to apply only in the
case of the similar notions of epimorphic, or universally strictly
epimorphic, families of maps. After a little perplexity, I found the
situation was saved, in the case I was interested in, through the fact
that it was known from Giraud's article on
Mémoire 2, 1964, prop. 2.5, p. 28) that $$ and even the
smaller subcategory of simplices of dimension $ 2$, is
even generating by ``*universally* strict
epimorphisms'', a notion which is stable under enlargement of the
family of maps, as recalled above. Thus, the statement made on p. does hold true. And I just checked today that, while this
stability property by enlargement is surely not always true for a
family of maps which is strictly epimorphic, however, it *is*
true that if a full subcategory $A_0$ of a category $M$ is generating
by strict epimorphisms (or, as we'll say, is ``strictly generating''),
then so is any larger full subcategory $A$. This is seen by an easy
direct argument, in terms of the initial definition, as meaning that
for any object $X$ in $M$, the family of maps $a_i X$ with target
$X$ and source in the given subcategory ($A$ say) should be strictly
epimorphic. (For the definition of
common variants of the notion of epimorphism, see the ``Glossaire'' at
the end of chapter 1, SGA 4, vol. 1.)
It occurred also to me that (as suspected in remark ,
loc. cit.) the functor
 [i_!: ]
coming from the inclusion functor $i:$ is *not*
left exact (for another reason though than first contemplated), namely
because is known *not to be a topos* (for instance, an
epimorphism need not be *strict* (or, what amounts here to the
same, *effective*) -- as stated in the cited result of
Giraud). Indeed, we have the following
[which should belong to section !]
 Let $M$ be a -category stable under small direct limits, $A$ a
 small full subcategory, $i:A M$ the inclusion functor, hence a
 [i_!: M. ]
 If $A$ is strictly generating (i.e., $i^*:M$ fully
 faithful), then $i_!$ is left exact iff $M$ is a topos.
Indeed, the inclusion functor into of $M'$, the essential
image of $i^*$ in , admits a left adjoint ($i_!$ essentially). By
the criterion of Giraud, left exactness of this adjoint, or
equivalently of $i_!$, means that $M'$ is the category of sheaves on
$A$ for a suitable site structure on $A$, qed.
 If $M$ is *not* a topos, then $i_!$ does *not* commute to
 fibered products in of diagrams of the type
 @c@
 [baseline=(O.base),column sep=tiny,row sep=small]
 b & & c & |[alias=O]| F &
 with $b,c$ in $A$ and $F$ in , while it does
 commute to finite products, and to fibered products of any two
 objects of over an object of $A$1pt.
The ``while'' comes from prop. and prop. of section , which imply too that, if $M$ is
strictly generating and whether or not $M$ is a topos, left exactness
of $i_!$ is equivalent with commutation to fibered products of the
diagrams . Hence the corollary.
This corollary answers also the perplexity raised in remark
 (p. ), as to a hypothetical sharper version
of part , concerning fibered products. As
anticipated there, it turns out that this sharper version is not
valid, -- not without additional assumptions at any rate.
Review of questions
 (continued):
 6) Existence of test functors and
 related questions. Digression on strictly generating
 subcategories.
After this digression on exactness properties of $f_!$ functors, let's
come back to the review of those questions not yet dealt with, which
seem more or less to belong to the present part of the
notes. We had stopped two days ago with the question of
finding some simple characterization of canonical modelizers,
comparable maybe in simplicity to the characterization we found for
test categories (in part ). This question may well turn out
to be related to the following one.
6) This is the question of finding handy
existence theorems for test functors, whereas so far our attention to
test functors had been turned towards a thorough understanding of the
very notion of a test functor and its variants. I have the feeling
that, after the reflections of sections and
notably, the notion in itself is about understood now, so that time is
getting ripe for asking for existence theorems. As all modelizers we
have been meeting so far were associated to asphericity structures, it
seems reasonable to restrict to these, namely to the case of a given
modelizing asphericity structure
 [(M,M), ]
and, if need be, even restrict to the case when this structure is
associated to a contractibility structure $M$. We suppose given
moreover a test category $A$, which we may (if needed) assume to be
strict even, or even a contractor (i.e., the objects of $A$ in
are moreover contractible, for the homotopy interval structure in
 defined by all intervals coming from $A$). The question then
is whether there exists a test functor
 [A M. ]
This (under the assumptions made) just reduces to the existence
of a functor which be $M$--aspheric. Here,
 is a given basic localizer, with respect to which we got an
asphericity structure. The most important case for us surely is the
one when $=$, namely usual weak equivalence. It is
immediate indeed that an $M$--aspheric functor is equally
aspheric for the corresponding $'$-asphericity structure of $M$,
for any basic localizer $'$. Thus, if we get an
aspheric functor for , the finest basic localizer of all, we
get ipso facto an aspheric functor for any basic localizer
. (Note also that if an asphericity structure is modelizing for a
given , the corresponding $'$-structure is modelizing too,
for any $'$; and the analogous fact holds for the
notion of a test category -- namely a -test category is also a
$'$-test category, and similarly for total asphericity of
and hence for the condition of being a *strict* test category.)
In case $M$ is even endowed with a contractibility structure, we will
be interested, more specifically still, in aspheric functors factoring
not only through $M$, but even through $M$:
 [ i:A M, ]
while replacing the asphericity requirement on this functor, by the
stronger one that for any $x$ in $M$, the object $i^*(x)$ in
 be *contractible* (for the homotopy structure in
defined by homotopy intervals coming from objects in $A$, say). In
other words, we are interested in the question of existence of
*bimorphisms* of contractibility structures (in the sense of
section ) from $(M,M)$ to $(,)$. It may be
noted that in both cases (working with asphericity structures or with
the contractibility structures instead), in this existence question,
we may altogether forget $M$ itself, and consider it as an existence
question for functors from $A$ into either $M$, or $M$, with
the property that for any object $x$ in the target category $M$
or $M$, the object $i^*(x)$ in be either aspheric, or
contractible. In the second case, we may even restrict $x$ to be in
any given subcategory $C$ of $M$ generating the contractibility
structure -- and in the cases met with so far, we can find such a $C$
reduced to just one object $I$. In the case of asphericity structures,
the same holds when taking for $C$ a subcategory generating the
asphericity structure, provided however $C$ contains the image of $A$
by $i$ (which gives little hope to have $C$ restricted to just one
element!)
The interest of finding criteria for existence of -aspheric
or or more stringently still of ``c-*aspheric
 functor*'' (as we may call them) is rather evident, as it gives a
way, via $i^*$, for any homotopy type described in terms of a
``model'' $x$ in $M$, to find a corresponding model $i^*(x)$ in
. The situation would be more satisfactory still if we could find
the test functor $i$ such that the corresponding functor
 i_!: M
be modelizing too (assuming $M$ to be stable under small direct
limits, so that $i_!$ is defined as the left adjoint of
 i^*:M
In this case, for a homotopy type described by a model $K$ in ,
$i_!(K)$ gives a description of the same by a model in $M$.
Maybe we should remember though that even if we do not know about any
test functor from $A$ to $M$, still we always can find in three steps
a modelizing functor
 [M, ]
namely a composition
 M
where $j:B M$ is an $M$-aspheric functor from an auxiliary
small category, which we may assume to be a test category, by a mild
extra assumption on $M$ (cf. cor. p. ). The modelizing functor we thus get has the disadvantage
of not being left exact, whereas the looked-for functor $i^*$ commutes
to small inverse limits. Still, the composition is
pretty near to being left exact, it commutes to fibered products
(because $i_B$ does) which is the next best -- we can view it as a
left-exact functor from $M$ to $_/E$, where $E$ is the image in
 of the final object of $M$ (assuming $e_M$ exists).
There is another advantage still of having a test functor $i:A M$,
rather than merely using , namely it allows us to
``enrich'' the category structure of $M$, in such a way as to get
``external $$'s'' of objects of $M$, with ``values in '', by
defining, for $x,y$ in $M$, the object $(A)(x,y)$ of as
 (A)(x,y) = a_M(i(a) x,y) .
Such enriched structure, when $A=$, plays an important part in
the second part of Quillen's treatment of homotopical algebra, under
the name of (semi-)simplicial categories, especially with the notion
of (semi-)simplicial model categories, which looks quite handy
indeed. We should of course define composition of the
$(A)$'s, as required too in Quillen's set-up. This is done by
relating the $(A)$'s to the well-known internal $$'s in
$M$ -- which will show at the same time that for formula
 to make sense, we do not really have to assume $M$ be
stable under binary products, as we can interpret the products
$i(a) x$ as being taken in $M$, as well as the $$, so
as to get
 [_M(i(a) x,y) _M(i(a),
_M(x,y)), ]
 (A)(x,y) i^*(_M(x,y)),
where $i^*$ in the right hand side is interpreted as a functor
 [ i^*:M, ]
rather than $M$. (I leave to the reader the task of enlarging
the basic universe, as need may be) As $i^*$ commutes to
products, the evident composition of the internal $$'s in
$M$ gives rise to the looked-for composition of the
$(A)$'s, with the required associativity properties. Of course,
in case $M$ is stable under binary products and $$'s, which
apparently is going to be the case in all modelizing situations, there
is no need in the interpretation to introduce the
prohibitively large $M$, and we can work in $M$ throughout.
There is an important relation though on the external $(A)$'s
which we would like to be true for a satisfactory formalism, namely
 _((A)(x,y)) _M(x,y),
where $_$ just means $_(e_,)$. This is
equivalent to the requirement
 i_!(e_) e_M
(assuming a final object $e_M$ in $M$ to exist), or equivalently
 i(e_A) e_M
if we assume moreover $e_A$ to exist. Thus, it will be natural to ask
for test functors satisfying the extra condition or
 -- and when trying to construct test functors in
various situations (even without being aware of constructing test
functors, as Mr Jourdain was ``doing prose without knowing
it''), the very first thing everybody has been doing
instinctively was to write down formula , I
would bet!
The motivation for wanting to find test functors being reasonably
clear by now, what kind of existence theorems may we hope for? When
$A$ is such a beautiful test category as $$, $$ or
$$, I would expect that for practically any $M$ endowed with a
modelizing contractibility structure say, under mild restrictions
(such as the exactness assumptions which are natural in the modelizing
story), there should exist a test functor indeed. What I feel less
definite about is whether it is reasonable to expect we can find $i$
even such that $i_!$ be modelizing too, in which case we would expect
of course that the pair of equivalences of categories
 [cramped,sep=small]
 _A & _M
defined in terms of $i_!$ and $i^*$ should be quasi-inverse to each
other, and the adjunction maps deduced from those between the functors
$i_!$ and $i^*$ themselves. This in turn is equivalent with the
adjunction morphism
 F i^*i_!(F)
being a weak equivalence, for any object $F$ in . A test functor
satisfying this exacting extra property merits a name of its own, we
may call it a *perfect test functor* (or a *perfect aspheric
 functor*, when not making any modelizing assumptions on $A$ or
$M$). Thus, the existence problem of finding test functors can be
sharpened to the one of finding perfect ones. Remember though that the
most familiar test functor of all (besides the geometric realization
functor $$, namely the inclusion
 i:
giving rise to the nerve functor (introduced for the first time, I
believe, in a Bourbaki talk of mine, on passage to quotient by a
preequivalence relation in the category of schemes), is
*not* perfect. The most natural perfect test functor from
$$ into , more generally from any weak test category $A$
into , is of course $i_A$ -- the functor indeed which has been
dominating the whole modelizing picture in our reflections from the
start. In the case of $A=$, Thomason discovered another
perfect test functor, conceptually less simple surely, namely
$i_!^2$, where $$ is the ``barycentric subdivision functor''.
I suspect there must be an impressive bunch of perfect test functors
from $$ with values in more or less any given modelizer, not
only the basic one -- and the question here is to get a clear picture
of how to get them, and the same of course for test
functors which need not be perfect, including .
Next question then would be to see whether the existence theorems we
may get for $$, or its siblings $$ and $$ and the
like, still hold true for a more or less arbitrary test category, or
contractor. If so, this would be a very strong confirmation of the
feeling which has been prompting the reflections in part ,
namely that for the purpose of having ``all-purpose''-models for
homotopy types (insofar as this is feasible), any strict test
category, or any contractor at any rate, is just as good as simplices
or cubes, which people have kept working with for the last twenty-five
years. If not, it will be quite interesting indeed to come a grasp of
what the relevant extra features of $$ and the like are, and
how restrictive they are.
I doubt I will dive into these questions, still less come to a clear
picture, in the present part of the notes. Still, before leaving the
topic now, I would like to write down some hints I came upon while
doing my scratchwork on homotopy properties of
categories. When looking for functors
 [A M ]
having some specified properties (such as being a test functor, or a
perfect one, etc.), we may view this question as meaning that we are
looking for an object with specified properties in the category
 [M^A =(A,M). ]
Presumably, this category is endowed with an asphericity or
contractibility structure if $M$ is (as we assume), presumably even a
modelizing one. This reminds me that as far as the notion of weak
equivalence goes, there may be even several non-equivalent ways of
finding such structure on $M^A$, one being modelizing, whereas
another, more useful one in some respects, is not. Thus, if $M$ is of
the type , we may rewrite $M^A$ as
 [ M^A (A B) P; ]
hence we get the weak equivalence notion coming from $P$,
disregarding its product structure, which is modelizing indeed if $B$
is a test category and $A$ aspheric, hence $A B$ a test
category. The structure which should be of more relevance though for
our purpose should be a considerably finer one (namely with a smaller
set of weak equivalences), which we may visualize best
maybe by writing
 [M^A=((A,M)), ]
i.e., interpreting the dual of $M^A$ as the category of $A$-objects of
$M$, for instance (if $A=$) as the dual of the category of
ss objects of $M$. Now, Quillen has given handy conditions, in
terms of projectives of $M=N$, namely in terms of injectives of
$M$, for the category $(,N)$ of ss objects of $N$ to
be a closed model category -- hence the dual category $M^A$ will turn
out as a closed model category too, under suitable conditions
involving existence of injective objects in $M$. These conditions are
satisfied for instance when $M$ is a topos, and notably when $M$ is of
the type -- quite an interesting particular case indeed!
Assuming that $M$ is stable under both types of limits, so is $M^A$,
hence there is an initial and final object, and according to Quillen's
factorization axiom, the map from the former to the latter can be
factored through an object
 [ F:A M, ]
which is *cofibering*, and such that $F e$ is a *trivial
 fibration*. The idea is that these conditions mean more or less, at
any rate imply, that $F$ is a test functor.
I hit upon this ``way out'' while trying to construct test functors
from $$ to any elementary modelizer , in order to try and
check that is a (semi)simplicial model category in the sense
of Quillen. The intuitive idea of constructing inductively the
components $F_n$ of $F$ was simple enough, still I got stuck in some
messiness and did not try to push through this way, all the less as
this naive approach had no chance of generalizing to the case of a
more or less general test category $A$. Of course, for the time being
Quillen's theorems, about certain categories $(A,N)$ being
closed model categories, is equally restricted to the case when
$A=$, which looks as usual like a rather arbitrary
assumption. Thus, to ``test'' whether the feeling about *any*
test category more or less being ``just as good'' as $$, a
second point would be to see whether Quillen's theorems extend, which
presumably is going to be very close to the first point I raised.
I take this occasion to raise a third point -- where there is no
reason to restrict to an $M$ which is modelizing (neither was there
such reason before, when phrasing everything in terms of aspheric or
c-aspheric functors, rather than test functors). Namely,
assuming as above that for any test category or contractor
$A$, $M^A$ or $M^A$ can be endowed with an asphericity structure
or a closed model structure, or at any rate with a set of weak
equivalences, hence a localization or corresponding ``homotopy
category''. What one would expect now is that up to (canonical)
equivalence, the latter does not depend upon the choice of $A$, and
hence is the same for arbitrary $A$ as when using $$, i.e.,
simplices. This should be true at any rate for $M^A$ and when $M$
is a topos -- which means that *Illusie's derived category
 $ D_(X)$ of the category of semisimplicial sheaves on
 a topos $X$, could be constructed by using, instead of ss objects,
 $A$-objects of the category of sheaves on $X$, where $A$ is any test
 category.* This should be one of the main points to settle in part
 of the notes.
There is a slight discrepancy though between the first point, about
existence of test functors with values in $M$, depending on a given
asphericity or contractibility structure of $M$, and the second and
the third, which seem to depend only on the category structure of
$M$. This is further evidence that the set of questions raised here is
still far from being clear in my mind yet. Stating them now, however
confusingly, is a first step towards clarification!
Just still two comments about the existence questions for test
functors, before going over to the next questions in our present
review. One is that for given $A$, to prove that for rather general
modelizing $M$ there exists a test functor from $A$ to $M$, we are
reduced to the case when $M$ is of the type , where $B$ is a test
category -- namely, it is enough to take a $B$ such that there exists
a test functor $B M$. If we can even find a perfect test functor
from some $B$ to $M$, then likewise the existence question for perfect
test functors from $A$ to $M$ is reduced to the case when
$M=$. These comments may be useful for applying to the situation
Quillen's model theory, as envisioned on the previous page -- as his
criteria for $(,N)$ to be a closed model category
apply when $N$ is the dual of a topos, for instance the dual of
. The second comment is about Thomason's result concerning the
standard inclusion
 [i: , ]
which can be expressed by saying that, although $i$ itself is not a
*perfect* test functor, however, for any integer $n2$, the
composition
 [i_n=i_!^n : ]
is a perfect test functor, where $:$ is
the canonical inclusion. It is tempting to surmise that this result is
not special to $i$ alone, but that it holds for a large class, if not
all, test functors from $$ to asphericity or contractibility
modelizers. Here, denotes the $n$'th iterate of the
barycentric subdivision functor $$ (following now the notation in
Thomason's paper, which presumably is standard, while I have been
using ``Bar'' in part of the notes). Presumably, functors
analogous to $$ can be defined in any elementary modelizer ,
as suggested by the natural constructions arising in connection with
the factorization property for a closed model structure on
. Thus, possibly there is a general method in view for deducing
perfect test functors from ordinary ones. However, it definitely seems
to me that the natural place for these existence questions is in part
 of the notes, as they seem intimately related to an
understanding of the homotopy structures of elementary modelizers, and
more specifically to the closed model structures to which such
modelizers give rise in various ways.
Before proceeding, I would like to state still another afterthought to
the reflections of section , about strictly generating
subcategories of a category $M$. I recall that a family of arrows in
$M$ with same target $X$
 [u_i:X_i X ]
is called *strictly epimorphic*, if for every object $Y$ of $M$,
the corresponding map
 (X,Y) _i(X_i,Y)
is injective (which is expressed by saying that the family $(u_i)$ is
*epimorphic*), and if *moreover* the following obviously
necessary condition for an element $(f_i)$ of the product set of
 to be in the image of the map ,
is also sufficient:
 For any two indices $i,j$ (possibly equal) and any commutative
 [[sep=tiny]
 & T & X_i & & X_j & X &
 ]
 in $M$, the relation $f_iv_i=f_jv_j$ holds.
It is immediate that the condition for $(u_i)$ to be strictly
epimorphic depends only on the *sieve* $X_0$ of $X$
in $M$ (namely, the subobject of $X$, viewed as an object of
$M$) generated by the $u_i$'s -- we'll say also that this
*sieve is strictly epimorphic*. One should beware that this does
not mean of course that $X_0 X$ is epimorphic in $M$ (which
would imply $X_0=X$, i.e., that one of the $u_i$'s admits a section,
i.e., a right inverse); nor is it true that if a sieve is strictly
epimorphic, a large one should be so too -- which means that when
adding more arrows to a strictly epimorphic family, the family need
not stay str. ep.
We'll say that the family $(u_i)$ is *universally strictly
 epimorphic* if it is strictly epimorphic, i.e., the corresponding
sieve $X_0$ is, and if the latter remains so by arbitrary base change
$X' X$ in $M$, i.e., if the corresponding sieve $X'_0$ of $X'$ is
strictly epimorphic too. If the fibered products
 [X'_i = X_i_X X' ]
exist in $M$, this condition also means that the corresponding family
 [ u'_i:X'_i X' ]
is strictly epimorphic. The condition that $(u_i)$ be univ. str. epimorphic again depends only on the generated sieve, it is moreover
*stable under base change*, and equally *stable under adding
 new arrows*, i.e., replacing a sieve in $X$ by a larger one.
It should be noted that if the fibered products $X_i_X X_j$
exist in $M$, then the compatibility condition
above is equivalent to the one obtained by restricting to
 [T = X_i_X X_j, ]
with $v_i$ and $v_j$ the two projections.
Assume the indices $i$ are objects of a category $I$, and the $X_i$
are the values of a functor
 [I M, ]
and that the family of arrows $(u_i)$ turns $X$ into the direct limit
in $M$ of the $X_i$:
 [X=_i X_i, ]
then it follows immediately that the family $(u_j)$ is strictly
epimorphic.
After these terminological preliminaries, we're ready to give
the following useful statement, which is lacking in
SGA 4
Chap. I (compare loc. cit. prop. 7.2, page 47, giving part of the
story):
 Let $M$ be a -category, $A$ a small full subcategory, $i:A
 M$ the inclusion functor, hence a functor
 [i^*:M . ]
 For any object $X$ of $M$, we consider the family $F_X$ of all
 arrows in $M$ with target $X$, source in $A$1pt. The following
 conditions are equivalent:
 [label=(),font=]
 For any $X$ in $M$, the family $F_X$ is strictly epimorphic.
 For any $X$ in $M$, the family $F_X$ is universally strictly
 epimorphic.
 For any $X$ in $M$, $F_X$ turns $X$ into a direct limit of the
 composition functor $A_/X A M$, i.e.,
 [X _A_/X a. ]
 The functor $i^*$ is fully faithful.
Proof left to the reader (who may consult loc. cit. for
, so that only $$
 is left to prove).
 When the equivalent conditions above are satisfied, we'll say that
 $A$ is a *strictly generating* subcategory of $M$.
NB The notion makes sense too without assuming $A$ to be
small, nor $M$ to be a -category, by passing to a larger universe
(it is immediate for or that the
condition does not depend on the choice of the universe.)
 If $A$ is strictly generating in $M$, then so is any larger full
 subcategory $B$.
This is clear by criterion (whereas it isn't by any one
of the other two criteria!).
Review of questions (continued):
 (continued): 7) Homotopy types of finite type,
 8) test categories with boundary
 operations, 9)
 miscellaneous.
I see three more questions to review -- presumably they will be a lot
shorter than the last!
7)*Description of homotopy types
 ``of finite type'',** in terms of an elementary modelizer . In
terms of the modelizer , a natural finiteness condition on a
homotopy type is that it may be described (up to
isomorphism) as the homotopy type of a *space admitting a finite
 triangulation*. In terms of ss sets, i.e., of the modelizer
, the natural finiteness condition, suggested by the
algebraic formalism, is that the homotopy type be isomorphic to one
defined by an object *``of finite presentation'' in* ,
namely one which is a direct limit of a *finite* diagram in
, made up with simplices, i.e., coming from a diagram in
$$. It is clear that the first finiteness condition implies
the second, by using a total order on the set of vertices of the
triangulation. The converse shouldn't be hard either, using an
induction argument on the number of simplices occurring in the
diagram, and using the fact that any quotient object in
of a simplex is again a simplex, hence also a subobject of a simplex
is a union of subsimplices; from this should follow by induction that
the geometric realization of a ss set of finite presentation is
endowed with a natural compact *piecewise linear structure*, and
hence can be finitely triangulated. Presumably, one can even find a
canonical triangulation, using twofold barycentric subdivision
(again!) on any simplex. All this is surely standard knowledge, and I
don't feel like diving into technicalities on this matter, unless I am
forced to.
If we start with an arbitrary test category $A$, the notion of an
object of finite presentation in still makes sense. Indeed, in
any category $M$, stable under filtering small direct limits, we may
define objects of finite presentation as those for which the
corresponding *covariant* functor
 [Y (X,Y) ]
commutes to filtering direct limits. If $M$ is stable under some type
of finite direct limits, say under any finite direct limits, then so
is the full subcategory $M$ of objects of finite presentation of
$M$. In the case when $M=$, $A$ any small category, it is obvious
that objects of $A$, and hence finite direct limits of such, are of
finite presentation, and it is not difficult to show that the converse
equally holds. As a matter of fact $$ *can be viewed as
 the solution of the $2$-universal problem of ``adding finite direct
 limits to $A$''*.
Coming back to the case when $A$ is a test category, and hence
is modelizing, one may ask for conditions upon $A$ which ensure that
the homotopy types of finite presentation are exactly those isomorphic
to the homotopy types defined by objects of . One expects that
some stringent extra condition is needed on $A$ to ensure
this. To see this, let's take a finite group $G$, and an aspherical
topological space $E_G$ upon which $G$ operates freely, with quotient
$B_G$, a classifying space of $G$. If $G1$, the homotopy type of
$B_G$ isn't of finite type, because $B_G$ has non-vanishing cohomology
groups in arbitrarily high dimensions, as well known. We could
transpose the following construction in either or
say, but we may as well work in the modelizer $M=$, and take
any small full subcategory $A$ of $M$, containing the unit interval
but not the empty space, and stable under finite products -- which
implies that $A$ is a strict test category. We'll take $A$ large
enough to contain $E_G$, and small enough to be made up with aspheric
spaces, hence the inclusion functor
 [i: A ]
is a test functor. Now consider the quotient object *in*
 [F = E_G / G, ]
i.e., the presheaf on $A$
 [ F : T (T,E_G)/G (T,B_G), ]
where the last isomorphism comes from the fact that the object $T$ of
$A$ is aspheric and hence $1$-connected. Thus, we get
 [F i^*(B_G), ]
hence the homotopy type defined by $F$ is the homotopy type of $B_G$,
which is not of finite type, despite the fact that $F$ is of finite
presentation.
In order to ensure that the homotopy type defined by any object in
 be of finite type, it may be useful perhaps to make on $A$
the assumption that any quotient in of an object in $A$ is
isomorphic to an object in $A$, and that the set of all subobjects in
 of an object $a$ in $A$ (i.e., the set of all sieves on $a$)
is finite -- possibly too that for any two objects $a$ and $b$ of $A$,
$(a,b)$ is finite. As for the opposite inclusion, namely that any
homotopy type of finite type can be described by an object of ,
this would follow from the existence of a *perfect* test functor
from $$ into , factoring through
. Thus, the present question about finiteness conditions, seems
to be related (possibly) to the previous one about existence of
various types of test functors.
The condition for a strict test category $A$ we are looking at is
surely satisfied, besides $$, by the cubical and hemispherical
test categories $$ and $$, and surely also by any finite
products of these. I add this comment, of course, in order to ``push
through'' the point that not any more with respect to finiteness
conditions on homotopy types, than (presumably at least, for the time
being)in any other essential respect concerning the ability for
expressing basic situations and facts in homotopy or cohomology
theory, the category of simplices stands singled out by itself from
all other test categories. Nor does it seem that the ``trinity''
 [ , , ]
has this property, with the only exception so far, possibly, of the
Dold-Puppe theorem (as no other test category except these is known to
me for which a Dold-Puppe theorem in its strict form holds true
(compare reflections section )).
8)
I could make the same point in favor of more general test categories
than the trinity above, when it comes to the existence of an algorithm
for computing homology and cohomology groups, using suitable
*boundary operators*. What is meant by these is clear of course
for the three types of complexes, but then it extends in an obvious
way to multicomplexes too -- which means that for the test categories
deduced from the trinity by taking finite products, we still get an
algorithm for cohomology via boundary operators. Of course, for any
test category $A$, using a test functor (if we can find one) from one
of the three above (say) into will allow us to reduce
``computation'' of homology and cohomology invariants in terms of a
model in , to the case of the corresponding type of complexes --
hence again an algorithm (similar to the familiar one of computing the
cohomology of an object of semisimplicially, via the
nerve). But this is cheating of course! The question I want to raise
here is about existence of ``boundary operations'' *in* $A$,
similar to the familiar ones used for the three basic types of
complexes, and allowing to compute the homology and cohomology groups
of an object of in the usual way, involving suitable
*signs* $+$ or $-$ associated to the various boundary
operations. It shouldn't be hard, I feel, to pin down
exactly what is needed for getting such a formalism. The intuitive
idea behind it (suggested by the example of standard complexes and
multicomplexes) is that *such a formalism should be associated to
 cellular decompositions of $n$-cells for variable $n$*, such that
the interior of each $n$-cell should be an open cell of the
subdivision. There may of course be several $n$-cells for the same
$n$, which are not combinatorially isomorphic. When trying to express
this idea in a precise way, we are led to assume, as an extra
structure on the would-be test category $A$, a functor
 i:A
of $A$ into the category of ordered sets, such that for any $a$ in
$A$, $i(a)$ be a *finite* ordered set, whose geometric
realization (cf. section ) is an $n$-cell for suitable
$n(a)$. We assume moreover that $i(a)$ has a largest element
$e(a)$, and that the geometric realization of $i(a) e(a) $
is the bounding $(n-1)$-sphere of the $n$-cell $$:
 S^n-1,
 i(a)^* i(a) e(a) ,
which will imply the precedent condition, namely
 B^n,
as $ B^n$ can be identified to the cone over $
S^n-1$. As another condition, we need that
(4)
For any $a$ in $A$ and $x i(a)$, there
 exists $b$ in $A$ and an isomorphism
 [i(b) i(a)_/x y x
 i(a), ]
 induced by a map
 [b a ]
 in $A$.
 It is enough to make this assumption for $x$ of codimension
$1$ in $i(a)$, which will imply that it is true for any $x$. It seems
reasonable on the other hand to make the assumption that for a given
$x$, the object $b$ in , viewed as an object of
$A_/a$, is determined up to a unique isomorphism, we may call it
$a_x$, and $_x$ the canonical map of $b$ into $a$
 _x:a_x a
 [t]@c@
 ($x i(a)$, of codim. $1$ in $i(a)$, i.e., $(x)=(a)-1$).
As an extra structure, we need for any $a$ in $A$
 _a,(n=(a)).
This allows us, for any $x$ as in , to define a
signature
 (x) _a(x) +1,-1 ,
which will be $+1$ or $-1$, depending on whether in the
inclusion
 [:, ]
the orientation $(a_x)$ is induced ``à la Stokes'' by the
orientation $(a)$ of the ambient $n$-cell, or not. Having the
boundary operations with their signatures
, and the decomposition
 A = _n0 A_n,where $A_n=
 a=n$,
we get in the usual way, for any contravariant functor $K_$
from $A$ with values in an additive category, a corresponding chain
complex in this category, with components
 K_n = _a A_n K_(a),
and boundary operators defined in the usual way via
and . Applying this to the case of the category
of abelian groups, or to its dual, and to the abelianization of an
object $X$ of , we obtain a tentative way for computing the
homology and cohomology groups of the homotopy type of $A_/X$, and
similarly for any system of twisted coefficients on $X$. The question
which arises here is to write down a set of natural extra conditions
on the data, which will ensure that we do get a canonical isomorphism
between the ``homology'' and ``cohomology'' groups thus constructed,
and the usual homology and cohomology invariants of the object
$A_/X$ of . Moreover, we would like too to have conditions to
ensure that $A$ is a test category, or even a strict one.
One difficulty here, if one really wants a test category and not just
a weak one (which may not be without any problem either), is that
presumably for this, we'll need suitable *degeneracy operations*,
which may well turn out a very exacting condition indeed! The
skeptical reader may wonder, as I am just doing myself, whether there
will be any example within the set-up I propose, which does not reduce
to a finite product of test categories in our trinity.
I just spent a while trying to find some convincing example, by using
a suitable full subcategory $A_0$ of , made up with finite sets
satisfying the assumption above for $i(a)$, under some
additional assumption on $A_0$ such as stability under finite products
and under passage from $a$ to an object $a_/x$, and that $A_0$
contain the ordered set
 [I =
[baseline=(O.base),cramped,row sep=-3pt,column sep=small]
 & & |[alias=O]| &
, ]
whose geometric realization is the segment $ B^1$ with its
usual cellular decomposition. In terms of $A_0$ and introducing
``orientations'' of object of $A_0$, the idea was to define another
category $A$ (of pairs $(a,)$, with $a$ in $A_0$ and $$ an
orientation of $ a$), *stable under finite products* so that
 is totally aspheric, together with a functor
$i:A$ such that $i^*(I)$ should be
representable, and hence furnish the homotopy interval needed to
ensure that $A$ is a test category. The first idea that comes to mind,
namely define a map from $(a,)$ to $(a',')$ as merely a
map from $a$ to $a'$ in $A_0$, is nonsense unfortunately, as in the
data , the orientations will not be stable under
isomorphisms, a condition which I forgot to state before, and which is
visibly needed in order to be able to define the differential between
the $K_n$'s. If we try to define $A$ taking into account this
compatibility condition, we loose existence of products, anyhow
$i^*(I)$ isn't representable anymore, so why should it be aspheric
over the final object, so why should the functor $i$ be a test functor?
The difficulty I find in carrying through any explicit example for a
``test category with boundary operations'', except those which stem
from our trinity, is rather intriguing I feel. The question is whether
maybe in this direction, one might get at an intrinsic description of
the trinity, in terms of the rather natural structure species of a
``test category with boundary operations''. This is the second
instance where the thought arises that the three standard test
categories $$, $$ and $$ may be distinguished in
some respects -- the first instance was in relation to the Dold-Puppe
theorem.
9)*Miscellaneous residual
 questions from part One of these was about the category
$$ of simplices without degeneracies being a weak test
category (cf. section ) -- while it is definitely
*not* a test category. It seems worth while to write down a proof
for this, maybe too for the analogous statements for
 and . This reminds
me too that I never got around to introducing formally the
hemispherical test category, which presumably will be very useful when
it comes to studying stacks -- this too could be done in part
, as well as proving of course that $$ is a strict
test category indeed, or better still, a contractor. It may be fun too
constructing test functors from any one of the three basic test
categories in the trinity, to the category of complexes defined by the
two others -- six cases altogether to consider! But as I am not in the
process of writing the ``Elements d'Algèbre
Homotopique'', maybe I will skip this!
In the same section , I raised the question as to whether
the ordered set of all non-empty finite subsets of a given infinite
set, viewed as a category in the usual way for an ordered set, was a
weak test category (on page it was seen not to be a test
category, and it is immediate then that it is not totally aspheric
either). One interesting application, as noticed there, would be to
the effect that , the subcategory of defined by ordered
sets, is a modelizer (for the induced notion of weak
equivalences). Now the question arises moreover whether this
modelizing structure comes from an asphericity structure, or even from
a contractibility structure -- and the same question arises in the
more general situation described in the proposition of page
.
A last question along these lines I would like to clear up, is the
relation of total -asphericity for an asphericity structure, for
variable , when $'$. Assuming the localizers
satisfy the condition , is it true that total
-asphericity is equivalent to total $'$-asphericity -- or
equivalently, is it equivalent to total $0$-connectedness?
The review on ``pending questions and topics'' related to part
 of the notes has taken pretty much longer than
expected. It was quite useful though, to get a clearer view of what
those questions are about, and to get a feeling for what to include
and develop, and where. As I do not intend to spend my life on the
task, not even one year, it is becoming clear that I am not going to
get the whole picture of all the questions touched -- and some
presumably I am going to leave just aside, as they do not seem
indispensable for a comprehensive overall picture of what I'm
after. This seems to me to be the case for the questions
and , concerned with finiteness conditions for homotopy
types in terms of models, and with test categories with boundary
operations. At the opposite side, it seems that the questions
, part of , and , about the notion
of contractor, induced asphericity and contractibility structures on a
category $M_/a$, and ``miscellaneous'' left-overs from part
, should be dealt with in part -- whose end now
is in sight after all! On the other hand, questions ,
another part of , and , about
morphisms of asphericity structures and related problems, about an
autodual treatment of asphericity and contractibility notions, about a
handy criterion for canonical modelizers, and about existence theorems
for various kinds of test functors or aspheric functors, while I feel
that I should come at least to a considerably clear understanding of
these matters than now, the adequate place for developing such
reflection is definitely *not* in the present part ,
but belong to one or the other of the three parts still ahead in our
overall reflection on the modelizing story.
During our review, we came a number of times upon situations when the
question arose as to whether one point I like to make, namely that a
more or less arbitrary (strict) test category ``is just as good'' as
the sacrosanct test category $$, or its twin brothers
$$ and $$, is a valid one or not. I would like to list
here these situations, with a view of coming back to it later:
[label=)]
 Existence theorems for test functors (cf. section ).
 and various other categories constructed in terms of $A$,
 such as $(A,M)$, are closed model categories (under suitable
 assumptions).
 Independence of the derived category of $(A,M)$ on the
 choice of test category, notably when $M$ is a topos or the dual of
 a topos (with suitable assumptions on $A,M$).
 Possibility of expressing finite type of a homotopy type in terms of
 , for suitable test categories $A$.
 Possibility of defining boundary operations within a test category
 -- and/or getting Dold-Puppe type relations.
Before resuming more technical work with the matters left over for
part , I would like still to write down some afterthoughts,
concerning the question of boundary operations in a test category
(question in our review). It occurred to me that perhaps
it isn't such a good idea, to try at all costs to subordinate this
question to a question of cellular decompositions of spheres, however
natural this idea may be in view of the examples of the standard types
of complexes and multicomplexes. In this connection, I remember that
among my first thoughts when starting unwittingly on the modelizing
story, was that a ``test category'' $A$ (namely one such that
should be ``modelizing'') should more or less correspond to such
decompositions. Soon after it came as a big surprise that so little
was needed in fact for $A$ to merit the name of a test category -- and
that the relevant conditions had nothing to do with cellular
decompositions of this or that. The same may well turn out, when
looking for a generalization of the standard simplicial, cubical or
hemispherical chain complexes, giving rise to the homology and
cohomology invariants of a given ``complex''. The kind of set-up I
proposed in yesterday's notes, for a formalism of boundary operations
in a test category $A$, now looks to me in some respects
somewhat ``étriqué'', and I'll try another start in a
different spirit.
In order not to get involved in irrelevant technicalities, I assume
that the basic localizer is $=$ usual weak
equivalence. It seems that one basic fact for writing down
a relationship between homotopy types and ``homology types'', is the
existence of a canonical ``abelianization functor''
 _() ( ),
where is the abelian category of abelian groups, and
$_$ designates the ``derived category'' of the category
$_()$ of chain complexes of abelian groups, namely its
localization with respect to ``weak equivalences'', i.e.,
quasi-isomorphisms:
 _ = W^-1_,
where $W$ means ``quasi-isomorphisms'', i.e., maps inducing
isomorphisms for all homology groups. The most common way for defining
the canonical functor , where as usual here is
defined as , is via the test category $$, as
the composition in the bottom row of
 @c@
 [baseline=(O.base)]
 &
 &
 &
 _ &
 _ &
 _ &
 |[alias=O]| _
which is deduced from the top row by passing to the localized
categories. The subscript $$ in denotes the
category of abelian group objects in , the functor
 _ :
is the ``*abelianization functor*'' obtained by composing a
presheaf $$ with the abelianization functor
 [, X^(X). ]
We call this functor $_$ also the ``Whitehead functor'', as
its main property is expressed in *Whitehead's theorem*, namely
that it is compatible with weak equivalences (where weak equivalences
in are defined in terms of the underlying
semisimplicial sets, forgetting the addition laws). The localized
category of with respect to the latter notion of weak
equivalence is denoted by $_$, the functor
 _ _
induced by $_$ may be equally (and still more validly) be
designated by $_$. The two subscripts $$ (in $$
and in $$) refer to the fact that the notions make still a
sense when $$ is replaced by an arbitrary small category $A$,
cf. below.
The functor $$ in the top row is the well-known *Dold-Puppe
 functor*, which is an equivalence of categories. As for $i^*$, it is
defined in terms of an arbitrary test functor
 [i:, ]
which may be either the standard inclusion (which is the more commonly
used one) or the canonical functor $a_/a$, called
$i_$. The functors $i^*$ corresponding to different choices of
$i$ are of course in general non-isomorphic, however (as follows from
section ) the corresponding functor
 [:_ ]
is independent of such choice, up to canonical isomorphism.
Instead of $$, we could have worked with $$ or $$
instead, as these give rise to a Dold-Puppe functor (which is still an
equivalence), and (almost certainly, see below) to a corresponding
variant of the ``Whitehead theorem''. We thus get two other ways for
defining a canonical ``abelianization functor'' for
homotopy types, and it should be an easy and pleasant exercise to show
these three functors are canonically isomorphic, using the fact that a
product of test categories is again a test category.
 Of course, when concerned mainly with defining a functor
 we don't really need Whitehead and Dold-Puppe
 theorems -- indeed, instead of taking the functor
 [_:_, ]
 we could have taken directly (using the standard boundary operations
 between the components of a semisimplicial abelian group) the
 standard chain complex structure of (for
 $K_$ in ), without taking the trouble and
 normalizing it à la Dold-Puppe -- and it is a lot more trivial than
 either Whitehead's or Dold-Puppe's theorem, that the latter functor
 transforms weak equivalences into quasi-isomorphisms; moreover, it
 gives rise to the same functor
 __(=)
 as $_$.
Let now $A$ be *any* small category, we are interested in the
 _A _ (=)
obtained as the composition
 _A _,
where the second functor is the abelianization functor
, and the first is the canonical functor, deduced by
localization from
 i_A:, a A_/a.
We see immediately that for $A=$, the functor
reduces to up to canonical isomorphism -- and the same
of course when $A$ is either $$ or $$. In
these three cases, the functor can be factorized in a
natural way through the category
 [_A = W^-1, ]
where now $W$ stands for the set of ``weak equivalences'' in ,
defined in the same way as above in the case $A=$. The
question then arises, for any given $A$, as to whether such a
factorization can be still obtained, and how exactly.
This formulation is inspired by the description of abelianization of
homotopy types via the (slightly sophisticated diagram)
. When following the more naive approach of the remark
above, this leads us to the closely related question of defining
 via a composition
 L _,
(for a suitable functor $L$, cf. below), by passing to localizations.
Both approaches seem to me of interest. The first one, to make sense
at all as stated, relies on the existence of a canonical functor
 _A_A,
induced by the abelianization functor
 [_A:, X^(X), ]
i.e., on the *validity of Whitehead's theorem, with $$
 replaced by $A$*. This looks like an interesting question, whose
answer should be in the affirmative. At any rate, if we can find an
aspheric functor
 j:
(with respect to the standard asphericity structure of $A$), then the
answer is affirmative, as we are immediately reduced to the known case
$A$ is replaced by $$. Thus, the answer is possibly tied up
with the question of existence of test functors, which we'll deal with
presumably in part . It should be noted though that if such
a functor exists, then necessarily $A$ is aspheric,
and even totally aspheric -- a substantial restriction indeed.
More generally, let
 j:B
any aspheric functor with respect to the standard asphericity
structure of , where $B$ is any small category. The corresponding
 j^*:
then satisfies
 [(j^*)^-1()=, ]
and the corresponding functor for the localizations gives rise to a
commutative diagram
 [[baseline=(O.base),column sep=tiny]
 _A & &
 _B & |[alias=O]| &
, ]
and hence the corresponding diagram
 [column sep=tiny]
 _A & &
 _B & _= &
is commutative, where the vertical arrows are the canonical functors
. Coming back to the base $B=$ say, this shows
that can be viewed as the composition
 [ _A _
 _
 , ]
and hence it can be inserted in the commutative diagram
 @c@
 [baseline=(O.base)]
 _A & _ & _A & _ &
 |[alias=O]|
where the functor
 [_A _ ]
is induced by $j^*$. Thus, we get the wished for factorization
of via $_A$, *provided we can find an
 aspheric functor* . It should not be hard moreover
to see that the factorizing functor obtained from ,
 _A,
does not depend up to canonical isomorphism on the choice of $j$, at
least in the case when $A$ is a contractor, using the end remarks of
section (p. ) concerning products of aspheric
functors.
The question remains whether we can define for (more
or less) any small category $A$, without having to rely upon the
existence of an aspheric functor , in such
a way that it factors the canonical functor (granting
Whitehead's theorem holds for $A$), and moreover that for an aspheric
functor $j:B$, giving rise to
 [:_A_B, ]
then corresponding diagram
 [column sep=tiny]
 _A & & _B & &
should commute, where the vertical arrows are the functors
.
For defining in this general case, recalling that
 [ _, ]
we can't help it and have to use diagram and the
 [i_A:, ]
or rather ( serving only as an intermediary) the functor
 [u i^*i_A : , ]
so that can be viewed as deduced by localization of
 from the composition
 u_
 ().
One difficulty here is that $u$ does not commute to finite products,
and hence doesn't induce a functor
 [, ]
it would seem. Now this difficulty, I just noticed, can be overcome,
using the fact that $i_A$ and hence also $u$ *commutes to fibered
 products*, or, what amounts to the same, induces an *exact*
 [u_0 : _/F(_/F), ]
 [F=u(e_)=i^*(A) ]
is a suitable object in . A fortiori, $u_0$ commutes to
finite products, hence transforms abelian group objects into same,
i.e., induces
 [u_0 : (_/F), ]
on the other hand, we do have too a natural functor
 ^_!:(_/F),
defined as the left adjoint of the evident functor
 [^*:(_/F) ]
induced by the left exact functor , where $$ is the
``localization morphism of topoi''
 [:_/F _F ]
defined by the object $F$ of . We thus get a diagram
 @c@
 [baseline=(O.base)]
 &
 & & (_/F)
 &
 (_/F) & & & &
 _ & |[alias=O]|
containing above as the composition of maps in the
left-hand vertical column and in the bottom row. The lower square in
this diagram commutes (up to natural isomorphism) -- which is a
general fact surely for morphisms of topoi $f:X Y$ such that $f_!$
exists, which allows to define too a functor $f_!^$ as
 above. The upper square though doesn't look at all
commutative, too bad! The only hope left now is that the natural
compatibility arrow for this square (there is bound to be one, isn't
there!), when composed with the lower square (so as to give a
compatibility map for the composite rectangle) *should give rise
 to a weak equivalence in* , for any choice of an object
$X$ in .
It would seem to me that a reasonable functor will
exist, without an existence assumption of a test functor
, exactly in those cases when the composite rectangle
in is ``commutative up to weak equivalence''. I have
no idea whether or not this is true for any small category $A$, not
even (I confess) when there *is* an aspheric functor
 -- as a matter of fact, I don't feel like going any
further now in this direction, and trying to check anything
whatsoever.
I was a little rash in the definite statement I made about the
``exact'' assumption to make for a ``reasonable'' functor
 to exist; another seems needed still, namely that the
we obtain by composing the two arrows in the right hand vertical
column, transforms weak equivalences into same, which is needed in
order to deduce by passing to the localized
categories. When the two assumptions are satisfied, then the functor
 obtained from does factorize
 as required, and it should be clear too that it
satisfies the compatibility .
Thus, it seems there are good prospects for getting canonical functors
 [_A _A , ]
whose composition is , i.e., inserting into the
commutative diagram
 @c@
 [baseline=(O.base)]
 _A & _A & |[alias=O]|
 .
The next question then which arises is *whether the second
 vertical arrow* (namely ) *is an equivalence,
 whenever the first one is*, i.e., when $A$ is a pseudo-test
category, or whether this is true if we make some familiar extra
assumption on $A$, such as being an actual test category say.
I feel I am getting gradually back into thin air conjecturing, I
wouldn't go on too long this way! This whole $_A$ business was
just a digression, which then took me longer than expected, it doesn't
seem to have much to do with what I have been out for in this section,
namely afterthoughts about *boundary operations in a test
 category*, which are designed to gave a ``computational''
description of the canonical functor , the latter being
defined without any restriction nor difficulty for *any* small
category $A$. More accurately still, we want to describe the
composition of with the canonical functor
$_A$, namely $$, via a suitable functor
$_$, with the expectation that the latter should
factor through via the abelianization functor $_A$. In
other words, we are looking for commutative diagrams
 @c@
 [baseline=(O.base),sep=tiny]
 & & & & & & & _ & & |[alias=O]|
where all functors in the diagram, except for $K$ and $L$,
are the canonical ones familiar to us. The question then is how to
define a suitable $L$, such that the corresponding square (where
$K=L_A$) should commute up to (canonical?) isomorphism.
There *is* such an $L$, whenever we have an aspheric functor
 (where $$ may be replaced by one of its
twins), using corresponding semisimplicial chain complexes -- but, as
already remarked yesterday, taking things this way is ``cheating''!
Conceivably too, there are quite general theorems asserting that a
functor from a category say to a derived additive category
such as $$ can be lifted to the category of models (here
abelian chain complexes) it comes from, and possibly even in a way
factoring through ? I don't intend to dive into these questions
either, but rather, make a comment on a general method for
constructing certain functors
 L:_,
(maybe not in a way to give rise to a commutative diagram
), as suggested by the standard chain complexes
associated to the three types of complexes, using simplices, cubes or
hemispheres, or multicomplexes (using products of the standard test
categories). Writing
 [ (A,), ]
we remark that the standard constructions of chain complexes
associated to semisimplicial (say) complexes of abelian groups, makes
sense not only for such abelian complexes, but more generally for
*complexes with values in , $M$
say. This induces us to look more generally, for any such $M$, for a
 L_M:(A,M)_(M),
in a way *compatible with additive functors*
 [M M' ]
(in the obvious sense of the word).
Now, for any category $B$ (here $A$) one can define an
``*enveloping additive category*'' $(B)$, together with a
canonical functor
 B (B),
which is ``$2$-universal'' for all possible functors of $B$ into any
additive category $M$. More specifically, for any such $M$, the
corresponding functor ``composition with
'' is an *equivalence*
 ((B),M) (B,M).
This condition defines ``up to canonical equivalence''
-- but we'll give an explicit description in a minute. Before doing
so, let's just remark that the universal property of
implies that to give a system of functors $L_M$ as above, ``amounts to
the same'' as giving a chain complex $L_$ in $(B)$. More
accurately, the category of all systems $L_M$ (where maps are defined
in an evident way) is *equivalent* to the category
$_((B))$, where $B=A$. The functors $L$
 we are specifically interested in, are those which
are associated to some chain complex in $(A)$,
 L_(_((A))),
by the formula
 L(X) = X(L_)for any $X$ in
 $(A,)$
 [ X: (A) ]
is the *additive* functor corresponding to $X$.
We are thus led to the question: if $A$ is any small category, does
there exist a chain complex $L_$ in $(A)$, the additive
envelope of $A$, giving rise to a functor via
 and hence to a diagram , such that
the square in commutes up to isomorphism? And when
this is so, what kind of unicity statement, if any, can be made for
$L_$ (such as being unique up to chain homotopy say), and what
about the structure of the category of all pairs
$(L_,)$, where $$ is a compatibility isomorphism
making the square in commute?
We are far here from the rather narrow set-up in yesterday's notes,
and as far as existence goes, if no extra conditions are put upon
$L_$, it seems likely that for a rather large class of small
categories $A$ (if not all) it should hold true. At any rate, the
functor $L$ obtained from a functor , i.e., ``by
cheating'', is visibly associated to an $L_$. Sorry, we have to
assume that the functor $j$ factors even through $A$ itself, i.e., is
just an aspherical functor between the small categories $$ and
$A$, a much more stringent condition on $A$ to be sure -- and which
implies that there is an induced functor
 (j):()(A),
hence we get an $L_$ as the image of the canonical chain
complex $L_^$ we got in $()$.
It is time to give the promised construction of $(B)$, the
additive envelope of $B$, for any given category $B$. The obvious idea
is to enlarge the sets $(a,b)$, for $a$ and $b$ in $B$, by taking
linear combinations with coefficients in , i.e., writing
 _(B)(a,b) = ^((a,b)),
and composing these $_$ in the obvious way. This is not
quite enough though, as we still have to add new objects, namely
direct sums of objects in $B$. The most convenient way for doing so
seems by defining an object of $(B)$ to be defined by a finite set
$I$ (in the given universe), namely the indexing set for taking the
direct sum, and a map
 [ I B, ]
in other words, the new objects are just *families* of objects of
$B$
 [(b_i)_i I, ]
indexed by finite sets. We'll however denote by
 _i Ib_i
the corresponding object of $(B)$, as this will turn out to be the
direct sum indeed of the images of the $b_i$'s in $(B)$ -- but of
course we'll ignore the possible existence of direct sums in $B$
itself, when they exist, and not confuse with a direct
sum taken in $B$. Writing $$ instead of $_(B)$ for
the sake of abbreviation, the maps between objects are
defined by matrices in the obvious way
 ((a_i)_i I,(b_j)_j J) = (u_ij)_(i,j) I
 Ju_ij(a_i,b_j)=^(a_i,b_j),
while composition of maps is defined by the composition of
matrices. We thus get a new category $(B)$ and a functor
 B(B),
it is immediately checked that $(B)$ is an additive
category and that the functor has the $2$-universal
property for functors from $B$ into any additive category, stated in
yesterday's notes (p. ).
 The same construction essentially applies when considering the
 universal problem of mapping $B$ into any $k$-*additive*
 category $M$ (where $k$ is any commutative ring with unit), i.e.,
 an additive category $M$ endowed with a ring homomorphism
 [k(_M), ]
 replacing $$ by $k$ in formulas and
 . The ``abelianization'' questions touched at in
 yesterday's notes still make sense in terms of ``$k$-linearization''
 -- a notion much in the spirit of our introduction of a general
 basic localizer , as the very notion of $k$-linearization will
 give rise to a corresponding basic localizer $_k$
Let's come back to the case when $B=A$, $A$ being a small category,
and to our question about chain complexes
 [L_ _((A)) ]
giving rise to a commutative diagram (p. ), up to isomorphism. A pair
 [(L_,), ]
where $L_$ is a chain complex as above, and $$ a
compatibility isomorphism for the square in , could be
suggestively called an *abelianizator* for the small category
$A$. The question of existence, and uniqueness up to homotopy say, of
an abelianizator for $A$ seems especially relevant when $A$ is a test
category say, and hence modelizes homotopy types. In any case,
in terms of an abelianizator we get an additive functor
 L:_,
and the question arises whether this is compatible with weak
equivalences and quasi-isomorphisms; maybe even if this is not
automatic, we should insist it holds when defining the notion of an
abelianizator. When this is OK, then by passing to localizations we
deduce from a functor
 _A,
i.e., a functor as looked for in yesterday's notes,
giving rise to the commutative diagram (p. ) -- whereas commutativity of diagrams of the type
 (p. ) looks less obvious.
When $A$ is a finite product of copies taken from among
the three standard test categories $$, $$, $$,
the standard chain complex structure on multicomplexes does furnish us
with a *``canonical'' abelianizator* for $A$, which we may denote
by $L_^A$ (as we did yesterday for $A=$). This
``standard'' abelianizator has some very remarkable extra features
which I would like to pin down, which had caused our rather narrow
focus in the notes of two days ago (section ).
a)
There is a ``dimension map''
 : A .
It can be described (in the particular case above at any rate) in
terms of the intrinsic category structure of $A$, by associating to
every $a$ in $A$ the ordered set
 i(a)=
(NB not to be confused with subobjects of $a$ in , namely
sieves in $a$). This is an ordered set with a largest object (namely
$a$ itself), and which turns out to be finite (in the particular cases
considered), hence of finite combinatorial dimension (equal to the
dimension of the geometrical realization $$), and we have
 (a)= i(a).
b)
The $n$'th component $L_n$ of $L_^A=L_$ is given by
 L_n = _(a)=n a
(where the direct sum of course is taken in $(A)$ as in
 above), which makes sense when we assume (as is the
case in our example) that the map is ``finite'', i.e.,
has finite fibers. For instance, in all our ``standard'' cases, there
is just *one* object of $A$ which is of dimension $0$, and this
is also the final object.
c)
The differential operator
 d_n:L_n L_n-1
can be obtained in the following way. We have only to describe $d_n$
on each summand $a$ of $L_n$, i.e., by on each $a$ in
 A_n= a=n.
In view of , this restriction $d_n a$ can be
described as a linear combination of elements in the disjoint sum of
 [(b,a), b A_n-1 (). ]
This being clear, the non-zero coefficients which occur in
this linear combination are all $1$, and moreover the maps which
target $a$
 [b a(b A_n-1) ]
which occur with non-zero coefficient are exactly *all
 monomorphisms* from objects $b$ in $A_n-1$ into $a$. Thus, the
differential operators are known, when we know, for all monomorphisms
in $A$
 :b a, a= b+1
(the so-called *``boundary maps''*), the corresponding
coefficients
 _ 1 .
Instinct tells us, at this point, that we may get into trouble, when
trying to define (in a more or less general case) boundary operations
in such a way, because of the ambiguity in the definition of
subobjects, namely, because of possible *existence of
 isomorphisms which may not be identities*. But precisely, in the
standard cases we are copying from, *any isomorphism is an
 identity*!
d)
For describing the ``signatures'' , in one of the
``standard'' cases, we still need to remark that for any $a$ in $A$,
and the choice of the signatures will be determined by a choice of
orientations
 $_a$ an *orientation* of the $n$-cell
(a notion which could be given a purely combinatorial definition, by
induction on the dimension of a given ordered set whose geometrical
realization is a variety). We then get a the *``Stokes
 rule''*
 &&&For a boundary map $:b a$,
 $_=+1$ iff $_b$ is ``induced'' à la
 Stokes by $_a$, via the induced orientation on the boundary of
 $i(a)$ (which is the union of the images of all $i(b)$'s, for all
 boundary operations with target $a$).
Whether or not we are in a ``standard'' case, if $A$ is any category
such that for any object $a$ of $A$, the ordered set $i(a)$ of its
subobjects in $A$ is finite, and its geometrical realization is an
$n$-cell (call $n$ the ``dimension'' of $a$), and if moreover for a
given $n$, the set $A_n$ of objects with dimension $n$ is finite, and
also (to be on the safe side!) assuming that all isomorphisms are
identities, then for *any* choice of orientations
, giving rise to a system of signatures
 by the ``Stokes rule'' , the
corresponding operators do turn the family $(L_n)$
into a chain complex, namely we have the relations
 d_n-1d_n=0.
This follows immediately from the well-known anti-commutativity
property of (twofold) induction of orientation on boundaries.
Things are a little more delicate if we don't assume that isomorphisms
are identities, even if (by compensation) we should insist that two
distinct objects are never isomorphic. To define $d_n$, we then must
*choose*, for any subobject $b$ of dimension $n-1$ of an object
$a$ of dimension $n$, just *one* representative monomorphism
 of $b$. The coherence condition then needed in order
to get is that any square diagram
 [sep=tiny]
 & c & b && b' & a &
made up with such restricted boundary maps, should commute -- a
somewhat delicate condition, presumably hard to ensure, for the
choices involved for defining the ``strict'' boundary maps in $A$.
In one case as in the other, we are very close of course to the set-up
envisioned in section -- it wouldn't be hard even to fit
the case considered here into this set-up, if we make the slight extra
assumption that any map in $A$ factors into an
epimorphism-with-section, followed by a monomorphism (which is true
indeed in the ``standard'' cases), which will ensure that for varying
$a$, $i(a)$ is indeed a functor with values in , as stated in
loc. cit. But from the point of view of construction of
abelianizators, it would seem that the existence of the functor
 i:A
is irrelevant.
Our main question now, of course, is about *the chain complex
 $L_$ being an abelianizator or not*. The question is
interesting even in the standard cases, by choosing the orientations
 in a way different from the standard one. Are the
corresponding chain complexes in $(A)$ necessarily
chain-homotopic?
It just occurs to me that indeed, between the chain
complexes
 L_^ = ((L_n)_n,(d_n^)_n)
associated to all possible systems of orientations
 =(_a)_a(A)
of the various cells $i(a)$, there is a canonical *transitive
 system* of isomorphisms, by defining the isomorphism
 u_,':L_ L_'
for two different choices $,'$ of systems of orientations,
 u_,' a=_a^,' ,
 _a, _a^,' 1 ,
where the sign $_a^,'$ is equal to $+1$ or
$-!$, *according to whether $_a$ and $_a'$ are equal
 or not*. It is immediate that then is an
isomorphism componentwise, respecting degrees, and commuting to the
respective differential operators. Transitivity of the isomorphisms
 for a triple $(,','')$ is equally
immediate. This implies that by this transitive system of
isomorphisms, *we may identify all the chain complexes*
$L_^$ in $(A)$ to a single chain complex,
canonically isomorphic to each $L_^$, and which we may
just designate by $L_$. This chain complex now is defined
intrinsically in terms of the category structure of $A$ (up to
canonical isomorphism), in the ``safe'' case at any rate when every
isomorphism in $A$ is an identity, so that in the construction of
$L_^$ there enters no other choice besides
$$. Otherwise as seen above (precedent page), we must still
suitably choose the so-called ``strict'' boundary operators
, among all monomorphisms $b a$ in $A$
such that $ a= b+1$.
In the first case say (isomorphisms being identities), all conditions
considered for $A$ are stable under finite products, that's why in
terms of the three standard cases of $$, $$ and
$$, we could construct others by taking finite products. The
three standard test categories may be viewed as particularly
``economic'' of skillful ways of ``cutting out'' a suitable bunch of
cellular decompositions, and of eliminating automorphisms (by total
ordering of vertices and the like), so as to ensure: a)
that isomorphisms in $A$ are identities, b) the canonical
chain complex $L_$ in $(A)$ is an abelianizator, and
c) $A$ moreover is a strict test category, and even a
contractor. On the other hand, as all these conditions (plus the
condition of course about the $i(a)$'s representing
$n$-cells) are stable under taking products (of finite
non-empty families of categories $A_i$), hence in terms of the three
standard cases, the possibility of satisfying them too by the
``multistandard'' test categories. I wonder if there are any other
ways (up to equivalence). If we take categories such as
$$ (non-ordered simplices), we still get
contractors, but objects have non-trivial automorphisms, and if we
take categories such as (ordered simplices without
degeneracy operations, only boundary maps), it is true that
isomorphisms are identities, but the category is no longer a test
category but only a weak one.
If we do not insist on the rigidity assumption (isomorphisms are
identities), but on suitable choice of so-called ``*strict*
boundary operations'' within $A$, then it would seem after all that we
do have a lot more elbow freedom than it seemed by the end of our
reflections on that matter two days ago (cf. p. ), where
the picture of the relevant data and corresponding construction of
chain complexes was still a little confused. Let now $A$ be the
category called $A_0$ in loc. cit. We don't have to modify it in
order to introduce orientations of cells $i(a)$ as extra structure and
take account of this in defining a new notion of maps. Therefore, it
is clear that $A$ *just as it is, is a strict test category*
(presumably *not* a contractor though). There is problem of
course of isomorphisms which are not identities, and particularly of
non-trivial automorphisms -- for instance the object $I$ (playing the
part of the unit segment) has a non-trivial automorphism, the
elimination of which does not look so trivial! However, there
*is* a rather evident way of cutting out *strict* boundary
maps, in a way as to satisfy the transitivity condition of p. -- namely by taking boundary maps
$:b a$ which are *inclusions* in the strict sense,
namely the inclusion map of a *subset* of $a$, endowed with the
induced order relation.
Thus, there are many other cases still than just multi-standard test
categories for getting a canonical chain complex $L_$ in
$(A)$, and for which now the question makes sense as to whether
$L_$ is an abelianizator. In the construction above, we were
careful to assume that the full subcategory $A$ of , besides
containing $I$, was stable under finite products, so as to make sure
it comes out as a test category. The silly thing is that this
condition is not satisfied by any one among the standard test
categories -- thus, it seems reasonable to try and replace
it by a suitable substitute, such as the existence, of any two objects
$a$ and $b$ in $A$, of a cellular subdivision of
$$, made up with cells of the type
$$, and inducing on the latter the given cellular structure
of $$. The problem is now (besides getting or not an
abelianizator $L_$) *whether $A$ is at any rate a weak
 test category* (in view of the example , we can't expect
now of course to get an actual test category). Maybe I'll come back to
this later, when writing down a proof for being a weak
test category, i.e., a more general result along these lines should
come out alongside.
 I feel the canonical chain complex $L_$ in $(A)$
 constructed in this section, under suitable assumptions on the small
 category $A$, merits a name of its own. We may call it the
 *standard abelianizator* of $A$ -- but this is reasonable only
 if it turns out that in all cases when it can be constructed, it is
 an abelianizator indeed. Another convenient name may be the
 *Dold-Puppe chain complex*, as in the three standard cases, the
 standard Dold-Puppe construction of the ``normalization'' of an
 abelian complex (ss say) can be viewed as being performed in the
 ``universal'' case, namely for $A(A)$, and the
 corresponding ``full'' chain complex, namely $L_$ -- with
 this grain of salt though that we still have to enlarge $(A)$
 slightly, so as to make stable under taking direct summands
 corresponding to projectors. But then it occurs to me that the name
 of Dold-Puppe chain complex is much more suitable for the
 *result of normalization* applied to $L_$, which (if I
 got it right) is the ``new'' complex discovered by Dold-Puppe,
 together with the inverse construction, whereas $L_$ had
 already been known for ages (even if not under its universal
 disguise).
Afterthought
 (continued):
 retrospective on the ``De Rham complex with divided powers'' and on
 some wishful thinking about linearization of homotopy types and
 arbitrary ground-ring extension in homotopy types.
In the last section, as in the two preceding days, our emphasis with
abelianization of homotopy types has been to look at it in terms of
more or less arbitrary test categories and the corresponding
elementary modelizers, and even in terms of arbitrary small
categories. This has causes as spinning a kind of dream for a while,
with the Whitehead and Dold-Puppe theorems and generalized boundary
maps as our main thread. Now this reminds me of a rather different
line of thoughts tied up with abelianization, quite independently of
playing around with variable modelizers -- a question which has been
intriguing me for a very long time now, ever since I got acquainted a
little with the very notion of homotopy types, and the corresponding
homology and cohomology invariants. This is the question
of *how far a homotopy type can be expressed in terms of homology
 or cohomology invariants* (or both together), plus *some
 relevant extra structure*, the most important surely being
cup-products in cohomology (or, dually, ``interior'' operation of
cohomology on homology). Once the notion of derived
categories of various kinds had become familiar, in the early sixties,
the question would appear as expressing, or recovering, a homotopy
type, namely an object in the (highly non-abelian) ``derived
category'' , in terms of its abelianization in
$=_$, *endowed with suitable extra
 structure*. It was about clear that this extra structure had to
include, as its main non-commutative item, the fundamental group
$$, so as to allow for description of homology and cohomology
invariants with twisted coefficients. The most natural candidate for
expressing this would be the chain complex associated to the universal
covering, viewed as an object in the derived category
 _(())
of chain complexes of modules over the group ring $()$. Another
important structural item, giving rise to all cup-products with
non-twisted coefficients, is the diagonal map for the abelianization
 [L_ =_, ]
namely a map
 L_ L_ L_,
where $$ is the ``total''
left derived functor of tensor product. This map is subjected to
suitable conditions, concerning mainly commutativity and
associativity. In case of a non-$1$-connected space, i.e., $1$,
it shouldn't be hard combining the two structural items so as to get a
structure embodying at any rate cup-products with arbitrary twisted
coefficients. One key question in my mind, which I never really looked
into, was whether these two structures were enough in order to
reconstruct entirely (up to canonical isomorphism) the (pointed,
$0$-connected) homotopy type giving rise to it, and hence also any
other homotopy invariants, such as ``operations'' on cohomology and
the like, K-invariants, etc.
If I got it right, it has been known now for quite a while that even
for a $1$-connected homotopy type, so that the relevant structure
reduces to , that this is *not* quite enough for
recovering the homotopy type, maybe not even the rational homotopy
type. I believe I first got this from Sullivan, namely
that what was needed for recovering a $1$-connected
rational homotopy type was not merely (where now
$L_$ is an object of $_()$ rather than of
$_()=_$), which reduces more or less (under
suitable finiteness assumption) to knowing the rational cohomology
ring, but an anti-commutative and associative *differential graded
algebra* over $$ (giving rise to by
duality). Thus, $1$-connected rational homotopy types are expressible
as objects of the derived category defined in terms of such algebras,
and the obvious notion of quasi-isomorphism for these. To any space or
ss set, Sullivan associates a corresponding *``De Rham complex''*
with rational coefficients, in order to get a functor from rational
homotopy types to the derived category obtained from those algebras --
and (if I remember it right) this is an equivalence of categories,
provided one restricts to $1$-connected homotopy types, and
correspondingly to $1$-connected algebras. Probably somebody must have
explained to me by then (it was in 1976 more or less) why not every
eligible differential algebra could be recovered (up to isomorphism in
the derived category) by the corresponding cohomology algebra, namely
why it was not necessarily isomorphic to the latter, endowed with zero
differential operator; I am afraid I forgot it since! Also, it was
well-known by the informed people (as I was told too) that there where
obstructions against expressing the multiplicative structure in
cohomology with (say) integer coefficients, in terms of an
anti-commutative differential graded $$-algebra; so there was no
hope, I was informed, for defining something like a ``De Rham complex
with integer coefficients'' for an arbitrary topological space.
All this was very interesting indeed -- still, I found it hard to
believe that, while succeeding in constructing De Rham complexes with
rational coefficients for arbitrary spaces, by looking at the
algebraic De Rham complex on the enveloping affine space for the
various singular simplices of a space, that the same could not be
achieved with integral coefficients. Of course, the basic Poincaré
lemma for algebraic differential forms was no longer true, however
this reminded me strongly of a similar difficulty met with in
algebraic geometry, and which is overcome by working with suitable
``divided power structures'' -- as Poincaré's lemma becomes valid when
replacing usual polynomials (as coefficients for differential forms)
by ``polynomials with divided powers''. Then I got quite excited and
involved in a formalism of De Rham complexes with divided powers
for arbitrary semisimplicial sets, which took me a few
weeks to work out and alongside getting back into homotopy and
cohomology formalism again. I had the feeling that this structure, or
the technically more adequate dual ``coalgebra'' structure, might well
turn out to be the more refined version of needed for
recovering homotopy types -- or at any rate $1$-connected ones. I gave
a talk about the matter at IHES while things were still hot in my mind
-- but it doesn't seem it went really through. It doesn't seem this
structure (which was worked out independently by someone else too, I
understand) has become a familiar notion to
topologists.I'm guessing the reference is to and
 anyhow, there has been many developments since
 concerning Witt vectors, crystalline cohomology, etc. Maybe
one reason is that most topologists and homotopy theorists never
really got acquainted with the formalism of derived categories -- and
it seems that moreover, by the mid-seventies, it had even become
altogether unfashionable and ``mal vu'' to make any mention of them,
let alone work with them, also among some of the people who during
some time had been helping develop it. Now one of the main points I
was making in that talk was a somewhat delicate property of derived
categories of abelian categories, with respect to binomial
coefficients -- too bad!
I have not heard since about any work done in this direction I am
reflecting about now (somewhat retrospectively) -- namely recovering
homotopy types from their abelianization, *plus* extra
structure. For all I know, *the* relevant structure may well be
the differential algebra with divided powers structure embodied by the
De Rham complex (with a bigraduation however instead of just a
graduation), or its coalgebra version -- viewed as defining an object
of a suitable derived category. (Of course, when there is a
fundamental group $$ around, one will have to look at a slightly
more complex structure still, involving operations of $$, by
looking at the De Rham complex of the universal covering.) If it is
just the matter of describing homotopy types in terms of other models
than semisimplicial complexes, it must be admitted that the new models
are of incomparably more intricate description than the complexes!
There *is* however one feature of it which greatly struck me by
that time, and still seems to me quite intriguing, namely *that
 this structure, although definitely not ``abelian'' anymore* (due to
multiplication as well as to divided power structure), *makes a
 sense over any commutative ground ring* (or even scheme, etc.). When
this ring is $$, the ``models'' we get modelize rational homotopy
types, which was the starting point of my reflections
about seven years ago. Replacing $$ by a more general ring, this
suggests that *there might exist a notion of ``homotopy types''
 over any ground ring $k$* -- and a corresponding notion of ground
ring extension for homotopy types. For abelianizations of homotopy
types, this is particularly ``obvious'', as being just the functorial
dependence of the derived category $_(k)$ with respect to the
ground ring $k$, corresponding to ring extension in a chain
complex. For a week or two I played around with this idea, which on
the semisimplicial level tied in with expressing homotopy types of
some simple spaces (such as standard $K(,n)$ spaces and fibrations
between these) in terms of some simple *semisimplicial schemes*
(affine and of finite type over $()$), by taking $$-valued
points of these; ring extension $ k$ was interpreted in the
scheme-theoretic sense.
I didn't go on very long, as soon after I was taken by personal
matters and never took up the matter later -- and maybe it was an
altogether unrealistic or silly attempt. If I remember it right, the
idea lurking was something of this kind, that *there was a
 functor from (if not an equivalence of with)
*a suitable derived category of some category of semisimplicial
 schemes over* $()$, and that the base change intuition, as
suggested by the abelianized theory or by the subtler ``divided power
De Rham theory'', would reflect in naive base change $ k$ for
schemes.
I was then looking mainly at $1$-connected structures, but there was
an idea too that nilpotent fundamental groups might fit into the
picture, with the hope that such a group (under suitable restrictions,
finite presentation and torsion freeness say) could be expressed in a
canonical way in terms of an affine nilpotent group scheme of finite
type over $()$, by taking the integral points of the
latter. It seems (if I remember right) that this is not quite true
though -- that one couldn't hope for much better than getting a
nilpotent algebraic group scheme *over $$* -- and that one
would recover the discrete group one started with only ``up to
commensurability''. Possibly, there may be *an equivalence
 between localization of the category of nilpotent groups as above
 (with respect to monomorphisms with image of finite
 index) and affine nilpotent connected algebraic group schemes
 over $$*, or equivalently, group schemes whose underlying scheme
is isomorphic to standard affine space.
After this cascade of ``afterthoughts'' on abelianization of homotopy
types, it is time now to resume some more technical work, and get
through with this unending part , in accordance with the
short range working program I had come to four days ago (section
, p. ). I'll take up the three topics stated
there -- namely contractors, induced structures, and ``miscellaneous''
-- in that order, as reviewed previously. Thus, we'll start with
contractors. I have in mind now mainly the definition of contractors,
and a few basic facts following easily from what is already known to
us.
The first thought that comes to my mind is to define a contractor as a
category $A$ such that the set $(A)$ of all objects of $A$ is a
contractibility structure on $A$, i.e., that there exists a
contractibility structure on $A$ for which every object in $A$ is
contractible. The trouble with this definition is that it makes the
implicit assumption that $A$ is stable under finite products -- as the
notion of a contractibility structure was defined only in a category
satisfying this extra assumption (cf. section ,
). Now, this assumption is *not* satisfied by
the three standard test categories, including $$, which surely
we do want to consider as contractors! The next thought then,
suggested by this reflection, is to embed $A$ into to supply
the products which may be lacking in $A$, and demand there exist a
contractibility structure on , such that the objects in $A$ be
contractible and moreover generate; or, what amounts to the same, that
for the homotopy interval structure on defined by intervals
coming from $A$ as a generating family, the objects of $A$ are
contractible (which implies that this structure ``is'' indeed a
contractibility structure). This condition (in the more general case,
when $A$ appears as a full subcategory of any larger category $M$) has
been restated in wholly explicit terms as the *``basic
 assumption''* on a set of objects, in order that
it generate a contractibility structure (section , p. ). It is immediate that in the case when $A$ itself is
stable under finite products in the ambient category, that this
condition is intrinsic to $A$ and just amounts to the first definition
we had in mind.
Still, we will call a category $A$ satisfying the
condition with respect to the embedding
 A
a *precontractor*, as we'll expect something more still from a
contractor, which will be automatically satisfied in the particular
case when $A$ is stable under finite products. Roughly speaking, we
want to have a satisfactory relation between contractibility and
asphericity in -- we'll make this more precise below. For the
time being, let's dwell just a little more on the notion of a
precontractor.
A second thought about contractors, coming alongside with the first,
is that for any full embedding of $A$ into a larger category
 f:A M,
$f(A)$ should generate in $M$ a contractibility structure. In the
particular case when $A$ is stable under finite products (and hence
the notion of a precontractor, already defined, coincides with the
notion of a contractor), this is indeed so provided $A$ is a
(pre)contractor, and moreover $f$ commutes to finite products. When
$A$ is just assumed to be a precontractor (without an assumption about
stability of $A$ under products), we'll assume in compensation that
$M$ is stable under small direct limits, which allows to take the
canonical extension $f_!$ of $f$ to in a way commuting to
direct limits
 f_!: M,
and we can now state: *if $f_!$ commutes to finite products*
(cf. prop. , , p. ),
*then $f(A)$ generates a contractibility structure in $M$.* This
statement is true even without assuming that the functor $f$ is fully
faithful (and follows immediately from the criterion
 of p. ); however, in the particular
case when $f$ is fully faithful, we have a handy criterion (prop. , p. ) for $f_!$ to commute to finite
products, namely that $f(A)$ be a strictly generating subcategory of
$M$, or equivalently, that the functor
 f^*:M
(right adjoint to $f_!$) be fully faithful. In this case, we may
identify $M$ (up to equivalence) to a full subcategory of
containing $A$, and the fact that $f(A)$ generates a contractibility
structure in $M$ follows immediately directly (without having to rely
on existence of direct limits in $M$, nor even existence of $f_!$). To
sum up:
 Let $A$ be a small category, $M$ a category stable under
 finite products, $f:A M$ a functor, we assume $A$ is a
 *precontractor*. Then $f(A)$ generates a contractibility
 structure in $M$ in each of the following three cases:
 [label=),font=]
 $A$ stable under finite products, and $f$ commutes to these.
 There exists a functor $f_!: M$ extending $f$, and
 commuting to final object and binary products in of
 objects in $A$1pt.
 The functor $f$ is fully faithful and strictly generating.
Of course, the validity of the conclusion in either case
 or , for fixed $A$ and variable
$M$ and $f$, *characterizes* the property for $A$ of being a
precontractor, and the same for if we assume
beforehand that $A$ is stable under finite products. Thus, we may view
the proposition as the most comprehensive statement of
the meaning of this property.
 Let $A$ be a precontractor. Let be the set of contractible
 objects in for the contractibility structure generated by
 the subcategory $A$1pt, (resp. ) the
 set of aspheric (resp. locally aspheric -- cf. p. ) objects of , $h$ the homotopy structure on
 associated to the contractibility structure , i.e.,
 generated by the intervals in coming from $A$1pt. As usual,
 denotes the set of weak equivalences in -- it is
 understood here that the basic localizer $$ is
 $$ = usual weak equivalence. The following conditions on $A$
 are equivalent:
 is totally aspheric (i.e., $ A$).
 The asphericity structure on is generated by the
 contractibility structure .
 $$.
 $$.
 Any $h$-homotopism is in (i.e., is
 ``strictly compatible'' with the homotopy structure $h$,
 (cf. section ), i.e., $h
 h'=h_$).
 The homotopy structure $h$ is equal to the homotopy structure
 $h'=h_W$ associated to $W=$ (cf. section
 ).
[Proof of proposition]
 Immediate from what is known to us, via
 [
 ]
 A small category $A$ is called a *contractor* if it
 is a precontractor, and if moreover it is totally aspheric or,
 equivalently, satisfies one of the equivalent condition
 to of prop. .
Equivalently, this also means that
 A ,
i.e., every object in $A$ is contractible and locally aspheric, where
the set of ``contractible'' objects of is defined in
terms of the homotopy interval structure $h$ generated by all
intervals in coming from objects in $A$. (Thus structure is
not necessarily a contractibility structure, but it is when $A$ is a
precontractor, namely $ A$.)
The most trivial example of a contractor is the final category
$_0$, and more generally, any category equivalent to it
(NB a category equivalent to a precontractor resp. to a
contractor is again a precontractor resp. a contractor). Such a
contractor will be called *trivial*. For a trivial contractor
$A$, we get an equivalence
 [. ]
If
 [ (M,M) ]
is a contractibility structure, and $A M$ any small full
subcategory of $M$ generating the contractibility structure, then $A$
is a precontractor, hence a contractor iff $A$ is totally aspheric,
which will be the case if $A$ is stable in $M$ under binary products,
a fortiori if it is stable under finite products, i.e., contains
moreover a final object of $M$. Thus, *the contractibility
 structure of $M$ can always be generated by a full subcategory $A$
 of $M$ which is a contractor*.
Apart from these two examples, the most interesting examples of
contractors are of course the three standard test categories
$$, $$ and $$, and also their finite
products. Note that the notion of a precontractor or of a contractor
is clearly stable under finite products.
 Let $A$ be a precontractor, assume $A$ non-trivial, i.e.,
 non-equivalent to the final category. Then $A$ contains a separating
 interval, and hence it is a (strict) test category if
 $A$ is tot. asph., i.e., is a contractor.
 As any object of $A$ has a section (over $e_$), it follows
 immediately that any non-empty object of has a section too,
 hence *any non-empty subobject of $e_$ is equal to
 $e_$*. This implies that for any interval
 [=(I,_0,_1) ]
 in , either is separating, i.e.,
 $(_0,_1)$ is the empty object of , or
 $_0=_1$. If no interval coming from $A$ was separating,
 this then would just mean that any two sections (over $e_$) of
 an object $I$ of $A$ are equal. By the definition of the homotopy
 structure in generated by these intervals, this would imply
 that any homotopism in is an isomorphism, and hence that any
 contractible object for this structure is isomorphic to the final
 object $e_$. As by assumption on $A$ all objects of $A$ are
 contractible, this would mean that $A$ is trivial, which is against
 our assumptions, qed.
 Let $(M,M)$ be a contractibility structure.
 [label=),font=]
 The following conditions are equivalent (and will be
 expressed by saying that this given contractibility structure is
 *trivial*):
 [label=(),font=]
 Two maps in $M$ which are homotopic are equal.
 Any homotopism in $M$ is an isomorphism.
 Any homotopy interval in $M$ is ``trivial'', i.e., any two
 homotopic sections of an object of $M$ are equal.
 Any contractible object of $M$ is a final object, i.e., $M$
 is just the set of all final objects of $M$.
 Any two sections of a contractible object are equal.
 Assume the contractibility structure $M$
 non-trivial, i.e., there exists an interval
 [=(I,_0,_1) I M,
 _0_1. ]
 Then for any small category $A$ and any functor
 [i:A M ]
 factoring through $M$, the interval $i^*()$ in is
 separating. Hence if (for a given basic localizer
 ) $i$ is totally -aspheric (cf. theorem
 cor. p. ), hence
 $i^*(I)$ is totally aspheric in , then $A$ is a -test
 category. In particular, if $A$ is totally -aspheric and $i$
 is $M$--aspheric, then $A$ is a strict -test category.
 Part is a tautology in terms of section
 . For part , to prove that $i^*()$
 is separating, we only have to check that for any $a$ in $A$, the
 two compositions
 [[cramped,sep=huge]
 a i^*(e_M) e_
 &
 i^*(I)
 ]
 are distinct, or what amounts to the same by the definition of
 $i^*$, that the compositions
 [[cramped,sep=small]
 i_!(a) x e_M
 &
 I
 ]
 are distinct. As $x$ is in $M$, it has a section over $e_M$, so
 it is enough to check that the compositions with $e_M x$ are
 distinct, which just means that $_0_1$, qed.
 1) Part of the
 corollary replaces cor. on page , which
 is a little monster of incongruity (as I just discovered) -- namely,
 two of the assumption on made there (namely that be a
 multiplicative interval, and $I C$) are useless if we assume
 just $I$ contractible, moreover the awkward separation assumption
 made there just reduces by the trivial argument above to the
 assumption $_0_1$!
 2) It should be noted that the
 homotopy structure on envisioned in th. of
 section (p. ) is *not* defined as in
 the present section, in terms of intervals in coming from
 $A$ (call this structure $h$), but as
 [ h' = h_ ]
 defined in terms of intervals in $$; this depends a priori
 on the choice of , as it has to because th. gives a criterion for the functor $i$ to be $M$--aspheric
 which does depend on . (It surely won't be the same if we take
 $==$ usual weak equivalence, or $=()$ hence
 $=(A)$ and the condition that $i$ be
 $M$--aspheric is always satisfied!) However, let's assume
 $A$ to be totally -aspheric and every object of $A$ has a
 section (over the final object $e_$ of ) or, what amounts
 to the same, every ``non-empty'' object of has a section --
 we'll say in this case $A$ is *``strictly totally
 -aspheric''* (compare section , p. ,
 in the particular case $=$, and with replaced by
 an arbitrary topos). Let's assume moreover that satisfied
 . In this case, the homotopy structure $h'=h_$ does
 not depend on the choice of , namely it is the so-called
 ``canonical homotopy structure''
 [h'' = h_ ]
 of the (strictly totally $0$-connected) category (cf. section ), which in the special case of a category
 can also be defined as the homotopy structure $h_$
 associated to $_A$, where is the coarsest basic
 localizer satisfying , i.e.,
 [=. ]
 The proof of this fact $h'=h''$, i.e.,
 [h_ = h_ (=h_) ]
 is essentially the same as for the similar prop. (section
 , p. ). The condition on ,
 i.e., $$ clearly implies
 [h_ h__A, ]
 and to get the opposite inequality, for which we'll use the
 assumption on $A$, we only have to prove that for any $0$-connected
 object $K$ of , any two sections are ($h'=h_$)-homotopic,
 a fortiori (as $h h'$ by the assumption of total
 -asphericity of $A$) it is enough to prove they are
 $h$-homotopic. Now this follows from lemma , p. , applied to $=$, $C=A$.
The preceding reflections thus prove the following
afterthought to theorem of section :
 Let $(M,M)$ be a contractibility structure, $A$ a small
 category, $i:A M$ a functor factoring through $M$. Let
 moreover be a basic localizer satisfying
 . We assume $A$ *strictly totally
 -aspheric*, i.e., totally -aspheric and moreover any
 object of $A$ has a section (over $e_$).
 [label=),font=]
 The homotopy structure $h_$ on is equal to the
 canonical homotopy structure $h_$ defined by $0$-connected
 intervals, and equal also to the homotopy structure $h$ defined by
 intervals coming from $A$:
 h=h_=h_.
 In what follows, we assume endowed with this homotopy
 structure, and denote by the set of all contractible object
 in . We equally endow with its canonical
 -asphericity structure, and $M$ with the -asphericity
 structure associated to its contractibility structure $M$. With
 these conventions:
 [label=),font=,start=2]
 The following conditions on $i$ are equivalent, where
 [i^*:M ]
 is the functor defined as usual in terms of $i$:
 [label=(),font=]
 $i^*$ is compatible with the homotopy structures (cf. criteria on pages --), which can be
 expressed also by
 [i^*(M) ]
 (a condition independent from , in view of
 .
 $i$ is -aspheric, i.e.,
 [M_ (i^*)^-1(A_) ]
 (where $M_$ and $A_$ are the sets of
 -aspheric objects in $M$ and in ).
 (For a given full subcategory $C$ of $M$ generating the
 contractibility structure $M$):
 [i^*(C) A_ = ]
 Assume these conditions hold, and moreover that the
 contractibility structure of $M$ is non-trivial. Then $A$ is a
 strict -test category.
 Part has been proved in remark
 above, and in view of th. , p. , the equivalence of and
 is clear, hence also the equivalence with
 by applying loc. cit. to instead
 of . Part now follows from prop. cor. .
 Under the conditions of above, if
 $M$ is -modelizing, then $i$ is a -test functor, and
 induces an *equivalence*
 [_M, _M^-1 M _A,
 ^-1. ]
Vertical and horizontal topoi
 (afterthought on
 terminology).
Yesterday's notes have proceeded very falteringly, to my surprise,
while everything seemed ready for smooth sailing. A number of times,
after going on for a page or two ``following my nose'' (as they say in
German), or for half a page, it turned out it just wasn't right that
way and I would feel quite stupid and put the silly pages away as
scratchpaper and have another start. There wouldn't have been any
point dragging the poor reader (if there is still one left)
along on my stumbling path, where it was a matter merely of getting
some technical adjustments right. Maybe it is just that attention was
distracted, perhaps precisely through this (partly mistaken, and
anyhow not too inspiring) feeling that everything was kind of cooked
already, and what was left to do was just swallow! What came out in
the process was that finally things were not so clear yet in my mind
as I thought they were. It is a frequent experience that whenever one
wants to go ahead too quickly, one finds oneself dispersing stupidly a
hell of a lot of energy
There occurred to me some inadequacies with terminology. One is about
the property of certain categories (contractor or precontractors for
instance) that every object of $A$ has a section (over $e_$),
which can be viewed also as a property of the topos $=$,
namely that any ``non-empty'' object of the topos has a section. This
is immediately seen (for any given topos ) to imply the property
that the final object $e_$ has only the two trivial subobjects,
the ``empty'' and the ``full'' one -- or equivalently, that any
subtopos of the topos is either the empty of the full one, -- a
property, too of obvious geometric significance. In case of a topos of
the type , one immediately sees the two properties are equivalent
-- but this is not true for an arbitrary topos: for
instance the classifying topos $B_G$ of a discrete group $G$ has the
second property, but visibly not the first unless $G$ is the unit
group. (I recall that the category of sheaves on $B_G$ is the category
 of sets on which $G$ operates.) I feel both properties for a
topos merit a name. The first (every sheaf has a section) can be
viewed as the strongest conceivable (I would think) global asphericity
property for a topos, as far as $ H^1$ goes at any rate, as the
$ H^1$ of $X$ with coefficients in *any* group object will
be zero. (But I confess I didn't try and look if any precontractor,
say, is aspheric) The second property (every subtopos is
trivial) comes with a rather different flavor, it suggests the image
of just one ``point'' -- and as a matter of fact, the étale topos of a
scheme, say has this property iff it is reduced to a point. Such a
topos may called ``punctual'' (not to be confused though with some
other meanings suggested by this word, such as being equivalent to the
topos defined by a one-point topological space, namely being
equivalent to ) or ``atomic'' (which has rather unpleasant
connotations though nowadays!), or maybe ``vertical'' (this image is
suggested by the $B_G$ above) -- the ``base'', i.e., the final object
of being very ``small'' (in terms of harboring subobjects), so
the inner structure is expressed like a kind of tower, related (in the
case of $B_G$) to the ``Galois tower'' of subgroups of $G$ The
corresponding notion of a ``horizontal'' topos is visibly the one when
 admits the subobjects of the final object as a generating
family. In terms of these definitions, a topos is horizontal and
vertical iff it is either the ``empty'' or the ``final'' (or
``one-point'') topos. This brings to mind that in the notion of
verticality, we should exclude the ``empty'' topos (which formally
satisfies the condition -- every sheaf has a section). This brings to
my attention too that I certainly do not want to consider an empty
category $A$ (defining the ``empty'' topos ) as a precontractor,
although formally (in terms of yesterday's definition) it is. Thus, I
suggest I'll introduce the following
 A topos is called *vertical* if it is not an ``empty'' topos
 (i.e., the category of sheaves on it is not equivalent to the final
 category $_0$), and if moreover any open subtopos is either
 the ``empty'' or the ``full'' one (hence the same for any subtopos,
 whether open or not). A small category $A$ is called vertical, if
 the associated topos (with category of sheaves )
 is, or equivalently, if $A$ is non-empty and any object
 of $A$ has a section (over $e_$). A topos is called
 *horizontal* if the family of all subobjects of the final
 object in the category of sheaves is generating.
For instance, the topos associated to a topological space is
horizontal -- in particular, an ``empty'' topos is horizontal. A topos
is both horizontal and vertical iff it is a ($2$-)final topos, i.e.,
equivalent to the topos defined by a one-point topological space
(i.e., the category of sheaves is equivalent to ).
The property of verticality, I feel, is of interest in its own right,
as exemplified notably by lemma p. (which
we used yesterday), and the related proposition of section
 (p. ). It does not seem at all subordinated
to notions such as total asphericity or total $0$-connectedness, and
goes in an entirely different direction -- thus, the terminology
``*strictly* totally aspheric'' (or totally $0$-connected), which
I still used yesterday (hesitatingly, I should say), is definitely
inadequate. I would rather say ``totally aspheric (or totally
$0$-connected) *and* vertical''.
Another point is about the terminology of *totally aspheric* and
*locally aspheric* objects in a category (with respect to
a given basic localizer ), introduced in section
(p. ), and still used yesterday. This terminology does not
seem inadequate by itself, I introduced it because it struck me as
suggestive (and the notions it refers to do deserve a name, in order
to be at ease). The trouble here is that it conflicts with another
possible meaning, in accordance with the principle insisted upon
forcefully in the reflections of section -- namely that
for objects or arrows in , or within a category , the
terminology used for naming properties for these should be in
accordance with the terminology used for the corresponding topoi or
maps of topoi. Now, we do have already the notions of a locally
aspheric and totally aspheric topos, which therefore should imply
automatically the meaning of these notions for an object of
(which was done satisfactorily months ago), or for an object of a
category . But in the latter case, there is definitely conflict
with the terminology introduced on p. . This conflict has
not manifested itself yet in any concrete situation, while the
unorthodox terminology has been used quite satisfactorily a number of
times. Therefore, I would like to keep it, as long as I am not forced
otherwise.
We were faced yesterday with three different homotopy
structures $h,h',h''$ on a category , for a given small category
$A$, which make sense for any $A$, and which in case $A$ is a
contractor all coincide. The exact relationship between these
structures in more general cases has remained somewhat confused, and
in order to dispel the resulting feeling of uneasiness, I took finally
the trouble today to write it out with some case. One of these
structures, $h'$, depends on the choice of a basic localizer ,
whereas the two others don't
I was interrupted in my notes by visiting friends arriving in close
succession -- then since yesterday I have been busy mainly with letter
writing. Now, I am ready to take up the thread where I left it --
namely some afterthoughts to the reflections of section
on contractors.
First an afterthought to the afterthoughts! I had introduced the name
``*vertical* topos'' for a topos admitting only the two trivial
open subtopoi (page ), whereas the stronger property that
every ``non-empty'' sheaf has a section remained unnamed (which is no
real drawback as long as we are restricting to topoi of the type
, where indeed the two notions coincide). Now, the latter
property can be viewed as the property that every sheaf $F$ *such
 that $F e$ be epimorphic*, should admit a section. It is this
last property which does merit to ``be viewed as the strongest
conceivable asphericity property for a topos'' as I commented on it
last Friday (p. ). After I had written this down as a kind
of selfevidence, a doubt turned up though and I qualified the comment
by added ``as far as $ H^1$ goes at any rate, as the $
H^1$ with coefficients in *any* group object will be zero''. I
didn't pause then to see if the doubt was founded -- quite evidently
it isn't, except for $ H^0$, as it is clear by the usual shift
argument, using embedding of an abelian sheaf into an injective one,
that if for given $k$ (here $k=1$) $ H^k(X,F)=0$ for any
abelian sheaf $F$, then the same holds for $ H^n$ with any
$n k$ -- i.e., the global cohomological dimension of $X$ is
$<k$. This implies that any small vertical category (a fortiori any
*precontractor*) is aspheric, provided it is $0$-connected,
indeed its cohomology variants with values in *any* sheaf of
coefficients (not necessarily commutative as far as $ H^1$
goes) are trivial.
The property for a topos $X$, with category of sheaves
, that any object $F$ in covering the final object
$e_$ should have a section, can be expressed by saying that the
latter is a *projective* object in the category . Following
the principle to use the same names for properties of a topos, and
corresponding properties of the final sheaf on it, we may call a topos
with the above property a *projective topos*. Thus, the
``non-empty'' topoi such that every ``non-empty'' sheaf has a section,
are exactly the topoi which are both vertical and projective.
Here is the promised ``exact relationship'' between the three standard
homotopy structures $h,h',h''$ on , where $A$ is any small
category (cf. end of section , p. ):
 @c@
 [baseline=(O.base),row sep=small,column sep=large]
 &
 h'
 &
 h''
 & h |[alias=O]| h_ !, ;A & h_ & h__A=h_ &
where is a given basic localizer. Above each one of the three
conditional inequalities between homotopy structures $h,h',h''$ I
wrote the natural assumption on $A$ or validating it, and in
the diagram I have recalled the definition of the three homotopy
structures. Apropos the description $h=h_ !, ;A$, the notation
used here is $h_M,A$ when $M$ is a category stable under finite
products and $A$ a full subcategory, for designating the homotopy
structure on $M$ generated by intervals in $M$ coming from
$A$. Apropos $h''=h_$, I recall the notation $h_M$ for
designating the canonical homotopy structure on a category $M$
satisfying suitable conditions (section ). Also, I recall
 [ =. ]
The diagram implies that if $$, i.e.,
satisfies , and if moreover $A$ is vertical and totally
-aspheric, then all three homotopy structures coincide. Also,
taking $=$, we see that $h=h''$ if $A$ is vertical and
totally $0$-connected, which is lemma of p. for $$, $A$.
From it follows of course that if $A$ is a
contractor, then (for any satisfying ) the three
homotopy structures $h, h', h''$ on $$ coincide. In case the
contractor $A$ is not trivial, hence $A$ is a strict test
category and is -modelizing, it follows that is
even a *canonical modelizer* (with respect to ), i.e.,
defined in terms of the -asphericity structure associated to the
``canonical'' homotopy structure $h''=h_$ on (cf. prop. p. ). These, for the
time being, together with the modelizers and , are the
main examples we got of canonical modelizers. Presumably, stacks
should give another sizable bunch of canonical modelizers, not of the
type .
We still have to say a word about morphisms between contractors $A,
B$. The first thing that comes to my mind is that this should be a
 f:A B
such that the corresponding functor
 f^*:
should be compatible with the homotopy structures, which can be
expressed, as we know, in manifold ways, the most natural one here
being the following two
 f^*(B)
 f^*() ,
which are both implied by the apparently weaker one
 f^*(B) A_
and equivalently still, as $ A_
A_$ (where is a basic localizer satisfying
), to the condition
 f^*(B) A_ ( ).
Thus, the condition for $f$ to be a ``morphism of contractors'' just
boils down to the long familiar *-asphericity* of $f$, and
implies the following relation, apparently stronger than
:
 B_=(f^*)^-1(A_).
This comes almost as a surprise (after a four day interruption in
contact with the stuff!) -- but it occurs to me now that we got
already a more general statement with prop. of
section (p. ), which includes the
situation when instead of $f:A B$, we got a functor
 f:A ,
(which need not factor through $B$), or equivalently a functor
 f_!:
commuting with small direct limits, or equivalently still, a functor
$f^*$ in opposite direction, commuting with small inverse limits, but
in the last two cases with the extra condition that $f_!(A)
$. We may want to extend the notion of morphism of contractors
to include this situation, hence expressed by the two following
conditions on a functor $f$ or $f_!$ ,
or on the pair $(f_!,f^*)$ of adjoint functors
 f_!(A) & f^*(B) &.
However, in order for this notion to be stable under composition, we
should strengthen the first of the relations into
 f_!(),
which follows automatically whenever $f_!$ commutes to finite products
(cf. section ), but may not follow from
in general, even in the case when $f$ factors through $B$, i.e., in
the case we start with a functor $f:A B$. Thus, we
get *two* plausible notions of a morphism of contractors, neither
of which implies the other, and I feel unable to predict which one
will prove the more useful. As far as terminology goes, it seems
reasonable to reserve the name ``morphism of contractors'' to the
first notion, as the second is adequately characterized as a
*bimorphism* between the contractibility structures
$(,)$ and $(,)$ defined by the contractors $A$
and $B$ (cf. section ).
Sketch of proof of
 Delta-f being a weak test
 category -- and perplexities about its being
 aspheric!
Next point on my provisional program is induced structures
(asphericity of contractibility structures) on a category $M_/a$,
when one is given on $M$ -- but finally I decided to skip this, as
there was no urgent need for clarifying this and I am not writing a
treatise, thanks Gods! I felt more interested writing down the proof
that the category of standard ordered simplices without
degeneracies is a weak test category, as announced months ago, in
section . It then seemed to come out rather
simply, but I didn't keep notes of the proof I thought I found, which
caused me spending now a day or two feeling a little stupid, as the
stuff was resisting while I felt it shouldn't! It did come out in the
end I guess -- and still I feel a little stupid, with the impression
of having bypassed definitely some very simple argument which had
presented itself as a matter of evidence by the end of March. On the
other hand, I was led to reflect on some other noteworthy features of
the situation, so I don't feel I altogether have been loosing my time.
There are four main variants of categories of standard simplices,
inserting into a diagram
 @c@
 [baseline=(O.base)]
 & &
 |[alias=O]|
where denotes the category of non-ordered standard
simplices $_n$, and where the exponent $f$ in and
 denotes restriction to maps which are injective,
namely compositions of boundary maps (plus symmetric in the
non-ordered case). I recall that $$ and are
contractors, wheres and are not even test
categories. We'll see however that is a *weak* test
category, and presumably the same kind of argument should apply to
prove that is a weak test category too. On the other
hand, from the point of view of the modelizing story, the main common
property of the four functors in should be
asphericity. However, I checked this for $$ and $$ only, as
this was all I needed for getting the desired result on . As
a matter of fact, $$ is even better than being aspheric, it is a
*morphism of contractors*; more precisely still, for any object
$E$ in , namely essentially a finite non-empty set,
choosing one point $a$ in $E$, one easily constructs an elementary
homotopy for from the identity map to the constant map
defined by . I do not know on the other hand whether
$$ defines a bimorphism between the canonical contractibility
structures on and , namely whether
$_!$ transforms contractible elements into contractible ones
(which would be clear if we knew that $_!$ commutes to finite
products).
We'll come back upon proof of asphericity of $$, and show at
once how this implies that is a weak test category, or
equivalently, that the canonical functor
 [i_ : ]
is aspheric, for the canonical asphericity structure on . (I
should have noted that the asphericity statements are meant here in
the strongest possible sense, namely with respect to $==$
usual weak equivalence.) Now, for any $_n$ in , the
 [ i_(_n) _/_n ]
is canonically isomorphic to the category associated to the ordered
set of all non-empty subsets of $_n$, hence we get a canonical
isomorphism
 i_ i(),
 i:
is the standard test functor, associating to any non-ordered simplex
$E$ the category associated to the ordered set of all non-empty
subsets of $E$. We know already (section ) that
$ i$ is aspheric, i.e., $ i^*$ transforms aspheric
objects of into aspheric ones, hence the same holds for its
composition with the aspheric functor $$, hence also for
$i_$, qed.
Thus, we are left with proving that $$ is aspheric, i.e., that
the categories
 _/^*(_n)
are aspheric. Now, let's denote by the category
deduced from by adding an initial object $$
(which we may view as being the empty simplex), which defines an
``open subcategory'' $U$, namely as sieve in , in such a
way that appears as the ``closed subcategory'', i.e.,
cosieve in complementary to $U$. One immediately
checks that the category is canonically isomorphic
 ()^n+1 U^n+1,
where $U^n+1$ is the open subcategory defined by the initial object
of the ambient category $()^n+1$. Now, asphericity of
 and hence of follows from
the following two lemmas:
 The category is aspheric.
 Let $(X_i,U_i)_i I$ be a finite non-empty family of pairs
 $(X_i,U_i)$, where $X_i$ is a small category, $U_i$ an open
 subcategory. We assume that for any $i$ in $I$, $X_i$ and the closed
 complement $Y_i$ of $U_i$ in $X_i$ are aspheric. Let $X$ be the
 product of the $X_i$'s, $U$ the products of the $U_i$'s,
 then ($X$ and) $X U=Y$ are aspheric too.
Proof of lemma by an immediate
induction, we are reduced to the case when $I$ has just two elements,
$I= 1,2 $, but then $X U$ can be viewed as the union of the
two closed subcategories $X_1 Y_2$ and $X_2 Y_1$, whose
intersection is $Y_1 Y_2$. As all three categories are aspheric
(being products of aspheric categories), it follows by the well-known
Mayer-Vietoris argument that so is $X U$, qed.
Thus, we are left with proving that is aspheric. Somewhat
surprisingly, that's where I spent a number of hours not getting
anywhere and feeling foolish! There is a very simple heuristic
argument though involving the standard calculation of the cohomology
invariants of any semisimplicial ``complex'', in terms of the standard
boundary operations: if we admit that the same calculations are valid
when working with semisimplicial ``face complexes'', i.e., objects of
, then it is enough to apply this to the final object of
 (including for computation of the non-commutative
$ H^1$ with constant coefficients) to get asphericity of
. As a matter of fact, this argument would give directly
asphericity of $$, bypassing altogether the categories
 and lemmas and .
Apparently, I got a block against the down-to-earth computational
approach to cohomology via semisimplicial calculations, and have been
trying to bypass it at all price -- and not succeeding! Then,
curiously enough, when finding no other way out than look at those
boundary operations and try to understand what they meant (something I
remember vaguely have been doing once ages ago!), this brought me back
again to the abelianization story of sections and
, and to a more comprehensive way for looking at
``abelianizators'', and get an existence and unicity statement for
these. (At any rate, for a suitably strengthened version of these.)
This seems to me of independent interest, and worth being written down
with some care.
When writing down (in sections and ) some
rambling reflections about ``abelianization'' and ``abelianizators'',
there has been a persistent feeling of uneasiness, which I kept
pushing aside, as I didn't want to spend too much thought on this
``digression''. This uneasiness had surely something to do with the
way abelianization (of an object $X$ say of an elementary modelizer
) was handled, so that it was designed in a more or less
exclusive way for embodying information about the ``homology
structure'' of the homotopy type modelized by $X$, or
equivalently, to describe its cohomology invariants with arbitrary
*constant* coefficients. Now, among the strongest reflexes I
acquired in the past while working with cohomology, was systematically
to look at coefficients which are arbitrary sheaves (abelian say), and
to view constant or locally constant coefficients as being just
particular cases. This reflex has been remaining idle, not to say
repressed, during nearly all of the reflections of the last four
months, due to the fact that in the whole modelizing story woven
around weak equivalence, there was a rather exclusive emphasis on
constant and locally constant coefficients, disregarding any other
coefficients throughout. Probably, while reflecting on abelianization,
a more or less underground reminiscence must have been around of the
semisimplicial boundary operators having a meaning for computing
cohomology of ``something'', with coefficients in arbitrary sheaves --
and also that to get it straight, one had to be careful not to get
mixed up in the variances. But I just didn't want to dive into all
this again if I could help it -- and now it is getting clear, after a
day or two of feeling silly, that it can't be helped, and I'll have to
write things down at last, however ``well-known'' they may be.
Let $A$ be a small category. In section we defined an
``abelianizator'' for $A$ to be a chain complex $L_$ in the
additive envelope $(A)$ of the category $A$ opposite to $A$,
satisfying a suitable condition of commutativity (in the diagram
 of p. ), and endowed with a mild extra
structure $$, expressing this commutativity. The function of an
abelianizator in loc. cit. was essentially to allow for a
simultaneous ``computational'' description of the homology structure
of the homotopy types stemming from a variable object $X$ in , or
equivalently, to describe cohomology of such $X$ (as an object of a
suitable derived category say, to get it at strongest) with
coefficients in any (*constant*) ring or abelian
group. Introducing by an independent symbol the opposite category
 B=A,
I want now to establish a relationship between this property or
function of a chain complex $L_$ in $(B)$, involving
objects in and their abelianizations in , with an
apparently different one, in terms of a variable object of
(*not* this time!), namely expressing *cohomology
 of $B$* (i.e., of the topos defined by $B$) with
coefficients in an *arbitrary* abelian presheaf $F$ on $B$, i.e.,
an arbitrary object of . I will first describe this
property of (possible) function of a chain complex in $(B)$,
forgetting for the time being the category $A=B$ and the homotopy
types defined by objects $X$ in . Once this property is well
understood, it will be time to show it implies the previous one
relative to $A$ and objects of , and presumably is even
equivalent with it.
First, we'll have to interpret the category $(B)$, which was
constructed somewhat ``abstractly'' in section (as the
solution of a universal problem stated in section ), as a
full subcategory of the category of abelian presheaves on
$B$. It will be useful to keep in mind the following diagram of
canonical functors
 @c@
 [baseline=(O.base)]
 B &
 (B) & |[alias=O]|
where $_B$ is the canonical inclusion, $_B$ is the
abelianization functor, $_B$ the composition of the two, and
$_B$ the *additive* functor factoring $_B$, in virtue
of the universal property of $(B)$. This functor is defined up to
canonical isomorphism, and the lower triangle of is
commutative, up to a given commutativity isomorphism. Also, we'll use
the composition of the following sequence of canonical equivalences of
categories:
 = (B,) (B,) ((B),)
 ((B),),
i.e., a canonical equivalence of category
 ((B),),
 F F,
which is a particular case of
 (B,M) ((B),M),
where $M$ is any additive category. If $F$ is an abelian presheaf on
$B$, i.e., an object in the left-hand side of , we'll
denote by
 F: (B)
the corresponding additive functor. Now, this functor can be
interpreted very nicely in terms of the functor $_B$ in
, by the canonical isomorphism of abelian groups
 F(L) _(_B(L),F),
functorial with respect to the pair $(F,L)$ in
$(B)$. This formula in turn implies easily that
the functor $_B$ is *fully faithful*. Thus, we can
interpret $(B)$ as the full subcategory of whose objects
are all finite direct sums (in ) of objects of the type
$_B(b)$, with $b$ in $B$. In terms of this interpretation,
$_B$ is just an inclusion functor, and on the other hand, for
$F$ in the ambient category , $ F$ is just the
restriction to the subcategory $(B)$ of the contravariant functor
on represented by $F$.
This situation is the exact ``additive'' analogon of the situation of
$B$ embedded in as a full subcategory, the functor on $B$
defined by an object $F$ of being the restriction to $B$ of
the contravariant functor on represented by $F$, i.e., an
object of $F(b)$ or $ F(b)$ can (often advantageously) be
interpreted as a map in , $b F$. Moreover, the fact that
 [_B^*: F F: (b,) ]
is an equivalence (in fact, an isomorphism even), is paralleled by the
equivalence , which can likewise be interpreted as
$_B^*$, or more accurately as the canonical factorization of the
purely set-theoretic $_B^*:((B),)$
through $((B),)$
The objects $L$ of the full subcategory $(B)$ of have a
very strong common property, namely they are *projectives*, and
they are of *finite presentation* (``small'' in Quillen's
terminology), namely for variable $F$ in , the functor
 [F _(L,F) ]
commutes with filtering direct limits. Both properties are immediate,
and they nearly characterize the objects in $(B)$ -- more
accurately, it is immediately checked that the projectives of finite
presentation in are exactly those which are isomorphic to
*direct factors* of objects in $(B)$. It shouldn't be hard to
check that the full subcategory of made up with the
projectives of finite presentation can be identified up to equivalence
to the ``Karoubi envelope'' of the category $(B)$ (obtained by
formally adding images of projectors), or equivalently, can be
described as the solution of the $2$-universal problem defined by
sending $B$ into categories which are, not only additive, but moreover
stable under taking images of projectors (i.e., endomorphisms $u$ of
objects, such that $u^2=u$).
We'll henceforth identify $(B)$ to a full subcategory
of (by replacing the solution of the universal problem,
constructed in section , by the essential image in
 say), and rewrite simply as
 F(L) (L,F),
the $$ being taken in , category of abelian presheaves on
$B$. Accordingly, if $L_$ is a chain complex in $(B)$,
hence in , the corresponding *cochain* complex $
F(L_)$ in can be interpreted as
 F(L_) ^(L_,F),
where the symbol means taking $$'s componentwise.
What we're after here is to find a *fixed* chain complex
$L_$ in $(B)$, such that for *any* abelian presheaf
$F$ on $B$, the cochain complex in should be
isomorphic (in the derived category of cochain
complexes in with respect to quasi-isomorphisms) to the
``integration'' of $F$ over the topos , i.e., to $
R_B(F)$:
 ^(L_,F) R_B(F)(),
namely to the total right derived functor $ R_B$ (taken
for the argument $F$) of the ``sections'' functor
 _B(F) _B F.
Now, using the fact that the components of the chain complex
$L_$ are projective, hence for $i>0$ (any
$n$, any $F$), we get at any rate a canonical isomorphism in
, or in $$:
 ^(L_,F) R(L_,F),
i.e., an interpretation of as a ``hyperext''. Now,
let's remember that $ R_B(F)$ (as on any topos) can be
interpreted equally as
 R_B(F) R(_B,F),
where $_B$ denotes the constant presheaf on $B$ with value
$$. Thus, the wished-for isomorphism will follow
most readily from a corresponding isomorphism in $_()$
between $L_$ and $_B$. But using again the fact that the
components of $L_$ are projective, we see that to give a map in
the derived category of $L_$ into $_B$ amounts to the same
as to give an *augmentation*
 L__B,
and the map is an isomorphism in $_()$
iff the augmentation turns $L_$
into a (projective) *resolution* of $_B$.
We now begin to feel in known territory again! Let's call
``*integrator*'' on $B$ any projective resolution of $_B$, and
let's call the integrator ``*special*'' (by lack of a more
suggestive name) if its components $L_n$ are in $(B)$, or what
amounts to the same, if it can be viewed as a chain complex in
$(B)$, endowed with the extra structure . Of
course, $_B$ is no longer in $(B)$ in general, and therefore
the data has to be interpreted as a map $L_0_B$
external to $(B)$, or equivalently (via ) as
an object
 _B(L_0) = ^(I_0),
where $I_0$ is the set of indices used in order to express $L_0$ as
the direct sum in of elements of $B$. We know, by the
general principles of homological algebra, that any two integrators
must be chain homotopic, hence, if they are special, as $(B)$ is a
full additive subcategory of , they must be chain homotopic in
$(B)$.
As for existence of integrators, it follows equally from general
principles, as we know that has ``enough projectives''
(which is a very special feature indeed of , coming from the
fact that the topos has enough projectives, namely the objects
of $B$). It isn't clear though that there exists a special
integrator, because when trying inductively to construct the
resolution $L_$ of $_B$ with components in $(B)$, it
isn't clear that the kernel of $L_n L_n-1$ is ``of finite type'',
namely is isomorphic to a quotient of an object of $(B)$ (or,
equivalently, is a quotient of a projective of finite
presentation). If we take for instance $B$ to be the one-object
groupoid defined by a group $G$, an integrator on $B$ is just a
resolution of the constant $G$-module $$ by projective
$$-modules, and the integrator is special off the components
are even free modules of finite type -- I doubt such a resolution
exists unless $G$ itself is finite. This example seems to indicate
that the existence of a special integrator for $B$ is a very strong
condition on $B$, of the nature of a (homological) finiteness
condition. Maybe this condition, more than most others, singles out
the three standard test categories and their finite products, from
arbitrary test categories (even strict ones and contractors).
Even in case a strict integrator doesn't exist for $B$, there is
a rather evident way out to get ``the next best'' in terms of
computations, namely replacing the very much finitely restricted
category $(B)$ by a larger category
 (B)
deduced from $B$ by adding, not merely finite direct sums (and linear
combinations of maps), but equally infinite ones. The construction can
be given ``formally'' as in section , and it can be
checked that this category satisfies the obvious $2$-universal
property with respect to functors
 [f:B M ]
from $B$ to infinitely additive categories $M$ (namely additive
categories stable under direct sums), and functors $M M'$ which are
not merely additive, but commute to small direct sums. Moreover, it is
checked that the category $(B)$ thus constructed embeds by a
fully faithful functor into as indicated in
, and hence can be identified up to equivalence to a
full subcategory of . The formulas and
 are still valid, when $L$ is in $(B)$ only
instead of $(B)$. The objects of $(B)$ in are
still projective (as direct sums of projectives), but of course no
longer of finite presentation. In compensation, any element in
 is now a quotient of an object in $(B)$. As a
consequence, the projectives in can be characterized as the
direct factor of objects of $(B)$, and presumably the full
subcategory of made up with all projectives can again be
described (up to equivalence) as the Karoubi envelope of $(B)$,
or equivalently, as the solution of the $2$-universal problem of
sending $B$ into infinitely additive karoubian categories (karoubian =
every projective has an image, i.e., corresponds to a direct sum
decomposition). We may call an integrator $L_$ for $B$ with
components in $(B)$ ``*quasi-special*''. We did just what
was needed in order to be sure now that there always exist
quasi-special integrators; moreover, these integrators are unique up
to chain homotopy in $(B)$. The interpretation
of the augmentation structure on $L_$ is still
valid in the quasi-special case, with the only difference that now the
indexing set $I_0$ need not be finite anymore.
Yesterday I introduced the notion of an *integrator* for any
small category $B$, to be just a projective resolution of $_B$ in
the category of all abelian presheaves on $B$, where $_B$
denotes the constant presheaf with value $$. Such an object in
$_()$ exists, due to the existence of sufficiently
many projectives in , and it is unique up to homotopism of
augmented chain complexes, which encourages us to denote it by a
canonizing symbol, namely
 L_^B _B.
As will become clear in the sequel, $L_^B$ can be viewed as
embodying *homology properties* of $B$, i.e., of the topos
associated to $B$ (whose category of sheaves of sets is ). The
way we hit upon it though was in order to obtain a ``computational''
way for computing *cohomology* of $B$ (i.e., of the associated
topos) with coefficients in any abelian presheaf $F$ in , by a
canonical isomorphism
 R _B(F) ^(L_^B,F)
in the derived category , where denotes
the cochain complex obtained by applying $$ componentwise. Passing
to the cohomology groups of both members, this gives rise to
 H^i(B,F) H^i ^(L_^B,F).
The designation ``computational'' takes a rather concrete meaning,
when we choose $L_^B$ to have its components in the infinitely
additive envelope $(B)$ of $B$, which (as we saw yesterday) can
be viewed as a full subcategory of , made up with projectives,
and such that any object in is quotient of an object coming
from $(B)$; this ensures that there exist indeed integrators
which are ``*quasi-special*'', i.e., are made up with objects of
$(B)$, and hence can be interpreted as chain complexes of this
additive category. Thus, any component $L_n$ can now be written, in an
essentially canonical way, as
 L_n = _i I_n ^(b_i) ,
 (b_i)_i I_n
is a family of objects of $B$ indexed by $I_n$ (NB for
simplicity of notations, we assume the $I_n$'s mutually disjoint,
otherwise we should write the general object in the family
 $b_i^n$ rather than $b_i$). Thus, the $n$'th
component of the cochain complex of the second member of
 can be explicitly written as
 ^n(L_^B,F) = (L_n^B,F) _i I_n F(b_i),
and the coboundary operators between these components can be made
explicit in a similar way, by means of (possibly infinite) matrices,
whose entries are $$-linear combinations of maps from some $b_i^n$
to some $b_j^n-1$ ($i I_n$, $j I_n-1$). We feel a little
happier still when the direct sums yielding the
components $L_n$ are finite, i.e., the sets $I_n$ are finite, which
also means that $L_^B$ can be interpreted as a chain complex in
the additive envelope $(B)$ of $B$, as contemplated in the first
place -- in which case the integrator will be called
``*special*''.
The formula immediately generalizes when $F$ is
replaced by a complex of presheaves $F^$, with degrees bounded
from below (NB as the notation indicates, the differential
operator is of degree $+1$), to
 R_B(F^) ^(L_^B,F^),
where now the left-hand side designates hypercohomology of $B$ (i.e.,
of the corresponding topos), viewed as an objects of the right derived
category of the category of abelian groups, and where
 designates the double complex obtained by
taking $$'s componentwise, or more accurately, the object in
 defined by the associated simple complex.
An interesting special case of is obtained when
starting with a complex of abelian groups $K^$ bounded from
below, i.e., defining an object of the right derived category
, and taking
 F^=K_B^=p_B^*(K^),
the corresponding *constant complex of presheaves* on $B$, which
may be viewed equally as the inverse image of $K^$ by the
projection
 p_B:B_0(),
which geometrically interprets as the canonical morphism of the topos
associated to $B$ to the final (or ``one-point'') topos. The second
member of can be rewritten componentwise, using the
adjunction formula for the pair $(p_!,p^*)$ (where the
qualifying $B$ is omitted now in the notation $p$):
 [(L_n,p^*(K^m))(p_!(L_n),K^M), ]
so that can be rewritten as
 R _B(K_B^)
 ^(p_B!(L_^B),K^),
where this time the $$'s in the right-hand side of
 are taken in , not in .
This formula very strongly suggests to view the chain complex of
abelian groups
 p_B!(L_^B),
which is in fact a complex of projective (hence free) abelian groups
defined up to chain homotopy, as embodying the global homology
structure of $B$ (or of the corresponding topos), more accurately
still, as embodying the homology structure of the corresponding
homotopy type. It is easily seen that the corresponding object of
$_$ depends covariantly on $B$ when $B$ varies in the
category , so that we get a functor
 [ _ , ]
which in view of (an isomorphism functorial not only
with respect to $K^$, but equally with respect to $B$) factors
through the localization of , thus yielding a canonical
which deserves to be called the *abelianization functor*, from
homotopy types to ``abelian homotopy types''. This cannot be of course
anything else (up to canonical isomorphism) but the functor
 of section (p. ), but
obtained here in a wholly ``intrinsic'' way, without having to pass
through the particular properties of a particular test category such
as $$ or one of its twins. One possible way to check this
identity would be by proving that an isomorphism is
valid when replacing (for a given $B$ in and $K^$ in
) the chain complex by the corresponding
one deduced from the map defined p. (via
the diagram on p. ), and checking moreover
that an object $_$ of is known up to canonical
isomorphism, when we know the corresponding functor
 K^ _(_,K^)
on . Presumably, this latter statement holds when replacing
 by any abelian category, but I confess I didn't sit down to
check it, nor do I remember having seen it stated somewhere -- as I
don't remember either having seen anywhere a comprehensive treatment
about the relationship between homology and cohomology. So maybe my
present reflections do fill a gap, or at any rate give some
indications as to how to fill it
I played around some yesterday and today with the formalism of
integrators, notably with respect to maps
 [ f:B' B ]
between small categories, and the corresponding *integration
 functor*
 [ f_!: B' , ]
and its left derived functor $ Lf_!$. Thus, the chain
complex in
 L_^B'/B
 L_^f f_!(L_^B'),
which has projective components (and even is a chain complex in
$(B)$ resp. in $(B)$, if $L_^B'$ is quasi-special
resp. is special), and is defined up to chain homotopism, embodies
the relative homology properties of $B'$ over $B$, i.e., of $f$, in
much the same way as embodies the global homology
properties of $B$ (i.e., of $B$ over one point). When the functor $f$
is ``coaspheric'', i.e., the functor
 [f:B' B ]
between the opposite categories is aspheric, then $L_^B'/B$
is again an integrator on $B$, and the converse should hold too
provided we take the meaning of ``coaspheric'' and ``aspheric'' with
respect to a suitable basic localizer $=_^$ --
presumably, we'll come back upon this in part or part
 of the notes. For the time being, it seems more
interesting to give now the precise relationship between the notion of
an *integrator* for $B$, and the notion of an
*abelianizator* for the dual category $A=B$, introduced in
section .
*Remarks.** 1) It is a familiar fact that when
working in Cech-flavored contexts, such as general topoi, or étale
topoi for schemes and the like, one has throughout and from the start
a good hold upon *cohomology* notions, whereas it is a lot more
subtle to squeeze out adequate homology notions, which (to my
knowledge) can be carried through only indirectly via cohomology, and
using suitable finiteness and duality statements within the cohomology
formalism. Historically however, homology was introduced before
cohomology via cellular decompositions of spaces, with a more direct
appeal to geometric intuition. This preference for homology rather
than cohomology seems to be still prevalent among most homotopy
theorists, who have a tendency to view a topological space (however
wild it may be) as being no more no less than its singular complex. A
comprehensive statement establishing, in a suitable wide enough
context, essential equivalence between the two viewpoints, seems to be
still lacking, as far as I know -- although a fair number
of partly overlapping results in this direction are known, among the
oldest being the relevant ``universal coefficients formulæ'' relating
homology and cohomology (reducing all to a formula of the type
 or above), or Cartan's old seminar
on Leray's sheaf theory, introducing singular homology with
coefficients in a sheaf and proving that on a topological variety,
this was (up to dimension shift and twist by the twisted integers)
essentially the same as singular cohomology (with coefficients in
sheaves too). It is not sure that an all-inclusive statement of
equivalence between homology and cohomology (in those situations when
such equivalence is felt hold indeed) does at all exist -- at any
rate, according to what kind of coefficients one wants to consider,
and what kind of extra structures one is interested in when dealing
with homology and cohomology invariants, it seems that each of the two
points of view has an originality and advantages of its own and cannot
be entirely superseded by the other. From the contexts I have been
mainly working in, there definitely was no choice, namely cohomology
(including non-commutative one) was the basic data, while sheaves and
their generalizations (such complexes of sheaves, or stacks) were the
coefficients. I don't remember of any moment where I would have paused
and asked myself *why* in most contexts where I was working in
(whose common denominator was topoi), there wasn't any direct hold on
anything like homology invariants. The reason for this inertness of
mine, probably, is that the cohomology formalisms I hit upon were
self-contained enough, so as to leave no regret for the absence of a
homology formalism, or at any rate of a more or less direct
description of it independently of cohomology. Another reason, surely,
is that I didn't have too much contact with topologists and
homotopists and their everyday tools, such as Steenrod operations,
homology of the symmetric group, and the like. This question of ``why
this reluctance of homology to show forth'' has finally surfaced only
during these very last days, when the answer for it (or one possible
answer at any rate) is becoming evident: namely, that *for a
 general topos*, embodied by a category of sheaves (of sets) ,
*there are not enough projectives in , and not even enough
 projectives in $$*, the category of abelian sheaves. It
is becoming apparent (what surely everybody has known ages) that in
technical terms, *doing ``homology'' is working with projectives,
 while doing ``cohomology'' is working with injectives*. As there are
enough injectives in $$ but not enough projectives,
cohomology is around and homology not, period!
There is however a rather interesting class of topoi admitting
sufficiently many projective sheaves of sets, and hence
sufficiently many projective abelian sheaves -- namely the topoi
 defined in terms of small categories $B$. They include the
topoi which can be described in terms of semisimplicial complexes and
the like, and can be viewed equally as the topoi which are ``closest
to algebra'' or ``purely algebraic'' in a suitable sense -- for
instance, definable directly in terms of arbitrary presheaves, without
any reference to the notion of site and of localization. (The
intuition of localization remaining however and indispensable guide
even in the so-called ``algebraic'' set-up.) Moreover, the morphisms
which arise most naturally among such topoi, namely those associated
 [f:B' B ]
in , besides the traditional adjoint pair $(f^*,f_*)$ of functors
between sheaves of sets, gives rise equally to a functor
 f_!:B'
left adjoint to $f^*$ (i.e., $f^*$ commutes to small inverse limits,
not only to small direct limits and to finite inverse limits),
inserting in a triple of mutually adjoint functors (from left to
right)
 (f_!,f^*,f_*).
The functors $f^*$ and $f_*$ induce corresponding adjoint functors on
abelian sheaves (due to the fact that they commute to finite
products), $f^*$ and $f_*$, whereas $f_!$ does not in
general transform group objects into group objects; however, as
$f^*$ commutes to small inverse limits, it does admit again a
left adjoint $f_!$, so as to give again a triple
 (f_!,f^*,f_*)
of mutually adjoint functors. Now, whereas the derived functors
 [
 ]
of $f^*$ and $f_*$ have been extensively used in the
every-day cohomology formalism of topoi, the existence in certain
cases (such as the one we are interested in here) of a functor
$f_!$ and of its left derived functor
 $ L f_!$ or $ Lf_!: ^-(B')
 ^-(),$
seems to me to have been widely overlooked so far, except in extremely
particular cases such as inclusion of an open subtopos; at any rate, I
have been overlooking it till lately, when it came to my attention
through the writing of these notes. (Namely, first in
connection with my reflections on derivators (cf. section
), and now in connection with the reflections on
abelianization.) In view of my reflections on derivators, I would like
to view the functor as an operation of
``integration'', whereas the traditional functor
 Rf_* : ^+(B') ^+()
is viewed as ``cointegration'' (which I prefer to my former way of
calling it an ``integration''). The first should be viewed as
expressing *homology* properties of the map $f$ in (or
between the corresponding topoi), just as the latter expresses
*cohomology* properties of $f$. This does check with the
corresponding qualifications ``integration'' -- ``cointegration'' --
as well as with the intuition, when $B$ is reduced to a point,
identifying the first to a kind of direct sum (= integration), whereas
the latter is viewed as a kind of direct product (=
*co*integration). The idea behind the terminology will go through
maybe when looking at the particular case when $B'$ is a sum of copies
of $B$, namely a product of $B$ by a discrete category $I$, and
 [f : B'=B I B ]
the projection.
The point I want to make here, mainly to myself, is that in the
present context *when -- or
*equivalently stated, that the homology properties of $f$ are
 just as meaningful and deserving close attention, as the cohomology
 properties*, which so far have been the only ones I have been
looking at. Presumably, when following this recommendation, a few
unexpected facts and relationships should come out, such as various
``duality'' relationships between homology properties of $f$, and
cohomology properties of the map $f$ between the opposite
categories. (This is suggested by some of the scratchwork I made on
derivators and cohomology properties of maps in .) The only
trouble is that such change or broadening of emphasis as I am now
suggesting will require a certain amount of extra attention, which I
am not too sure to be willing to invest in the subject, namely
algebraic topology. Thus presumably, my main emphasis will remain with
cohomology, rather than homology. I am no longer convinced though that
this point of view is technically more adequate than the dual one.
2) All the reflections of yesterday's
notes as well as today's can be extended, when replacing throughout
abelian presheaves by presheaves of $k$-modules, and
additive envelopes by $k$-linear ones, where $k$ is any given
commutative ring. Of course, the category and its various
derived categories will have to be replaced accordingly by the
category of $k$-modules etc. The same holds for the
relationship I am going to write down between integrators for $B$ and
abelianizators for $A=B$. For simplicity of notations, I am going
to keep the exposition in the -framework I have started with, and
leave the necessary adjustments to the reader.
Abelianization VI: The abelian integration operation
 Lf!ab defined by a map
 $f$ in (f in (Cat) (versus abelian
 cointegration
 Rf*).
Finally with yesterday's non-technical reflections on homology versus
cohomology, it was getting prohibitively late, and there could be no
question to deal with the relationship between integrators (for $B$)
and abelianizators (for $B=A$). Also, I feel I should give some
``computational'' details about the functor $f_!$ associated to
 [f:B' B, ]
 [f_!:B' , ]
which is a lot less familiar to me than its right adjoint and
biadjoint $f^*$ and $f_*$. One way to get a ``computational hold''
upon it is by noting that $f_!$ commuting to small direct limits
and a fortiori being right exact, and moreover any object $F'$ in
$B'$ being a cokernel of a map between ``*special
 projectives*'' in $B'$, i.e., between objects in
$(B')$, namely inserting into an exact sequence
 [L_1' d L_0' F' 0 ]
the functor $f_!$ (via its values on any $F'$ say) is
essentially known, when we know its restriction to the subcategory
$(B')$, as we'll get a corresponding exact sequence in
 [f_!(L_1') f_!(L_0') f_!(F') 0, ]
describing $f_!(F')$ as a cokernel of a map $f_!(d)$
corresponding to a map in $(B')$. The relevant fact now is that
we have a commutative diagram of functors (up to can. isomorphism as
usual)
 @c@
 [baseline=(O.base)]
 (B') &
 B' (B) & |[alias=O]|
where the horizontal arrows are the canonical inclusion
functors, and $(f)$ is the ``tautological'' extension of $f:B'
 B$ to the infinitely additive envelopes, defined computationally
 (f)(L') _i I^f(b_i')
for an object of $(B')$ written canonically as
 L'=_i I^(b_i').
Here, for an object $b$ in a small category $B$, we denote by the more
suggestive symbol the abelianization $_B(F)$ of an
object $F$ of , and accordingly of $F$ is an object $b$ in
$B$. The fact that is equally an expression for
$f_!$ follows immediately from commutation of $f_!$ to
small direct sums, and from the canonical isomorphism
 f_!(^F') ^(f_!(F')),
i.e., commutation up to canonical isomorphism of the diagram
 @c@
 [baseline=(O.base)]
 B' &
 B' & |[alias=O]|
the verification of which is immediate. (For a generalization to
sheaves endowed with arbitrary ``algebraic structures'' and taking
free objects, see SGA 4 I 5.8.3,
p. 30.)
Of course, and imply that
$f_!$ maps $(B')$ into $(B)$, and induces the
tautological extension $(f)$ of $f$ to the additive
envelopes. Thus, and can be inserted
into a beautiful commutative diagram (up to canonical isomorphism)
 @c@
 [baseline=(O.base),column sep=small]
 B' & &
 (B') & &
 (B') & &
 B' B & &
 (B) & &
 (B) & &
 & & & B' & & & & & & |[alias=O]| & & &
 .
The formula (or equivalently, ) can
be viewed as giving a computational description of the left derived
 Lf_!:^-(B') ^-().
Indeed, by general principles of homological algebra, for
any small category $B$, from the fact that $(B)$ is made up
with projective objects of and that any object in
is isomorphic to a quotient of an object in this subcategory, it
follows that
 ^-() W_B^-1^-((B)),
i.e., the left derived category is equivalent with the
category obtained by localizing, with respect to the set $W_B$ of
homotopy equivalences, the category of differential
complexes in the additive category $(B)$, with degrees bounded
from above (the differential operator being of degree $+1$, according
to my preference for cohomology notation, sorry!). An object of
 may thus be viewed as being essentially the same as a
differential complex in $(B)$ with degrees bounded from above,
and given ``up to homotopism''. The similar description holds for
, and in terms of these descriptions, the
``integration functor'' (in the abelian context) can
be described by
 Lf_!(L_') = (L_'),
i.e., by applying componentwise the tautological extension
$(f)$ of $f$ to the differential complexes in
$(B')$. This very concrete description applies notably to the
 L_^B'/B L_^f f_!(L_^B')
introduced yesterday, whenever a (quasi-special) integrator
$L_^B'$ for $B'$ has been chosen. Applying this to the case
of the map
 [p_B:B_0, ]
we get (for a given integrator $L_^B$ for $B$) an explicit
description of the abelianization of the homotopy type of $B$ in terms
of the chain complex $p_B!(L_^B)$ in , with the
$n$'th component given by
 (L_^B/)_n = ^(I_n),
where $I_n$ is the set of indices used for describing $L_n^B$ as the
direct sum of objects of the type .
Returning to the case of a general map $f:B' B$, maybe I should
still write down the formula generalizing or
 of yesterday's notes (pages and
), relating $L_^B'/B$ to the cohomology properties
of the map $f$, i.e., to cointegration relative to $f$. The
formula expresses cointegration $ Rf_*$ with
coefficients coming from downstairs, namely $f^*(K^)$, where
$K^$ is any differential complex in with degrees
bounded from below (thus defining an object in ). The
relevant formula issee section , bottom of
 p. , for corrections to this formula and
 Rf_*(f^*(K^)) ^(L_^B'/B,K^),
an isomorphism in , where
designates the double complex in obtained by applying
$$ componentwise, more accurately the associated simple complex,
and where $$ is the internal $$ in the category ,
namely the (pre)sheaf of additive homomorphisms of a given abelian
(pre)sheaf ($L_n$ say) into another ($K^m$ say). The proof of
 is essentially trivial, it is just the computational
interpretation, in terms of using projective resolutions, of the
adjunction formula ``localized on $B$
 Rf_*( Lf^*(K^)) R(
 Lf_!(_B'), K^),
which is a particular case of the more general ``adjunction formula''
 Rf_*( R(F_', Lf^*(K^))
 R( Lf_!(F'_),K^),
valid for
 [ $F_'$ in ,
 ]
 following from by taking
$F_'=_B'$.
 We may view , and its particular case
 or , as the main formula
 relating the *homology* and *cohomology* invariants for a
 map $f$ in , or equivalently, the (abelian) *integration*
 and *cointegration* operations defined by $f$. It now occurs to
 me that this formula, and the variance formalism in which it
 inserts, is valid more generally whenever we have a map $f$ between
 two ringed topoi, such that $f_!$ exists for sheaves of sets, hence
 there exists too a corresponding functor $f_!^$ for
 sheaves of modules. The fact that we have been restricting to the
 case of the constant sheaves of rings defined by $$ isn't
 relevant, and (in the case of topoi defined by objects in ,
 hence with sufficiently many projective sheaves of sets) the
 formalism of the subcategories $(B)$ and $(B)$ in
 can be generalized equally to arbitrary sheaves of rings
 on $B$. At present, I don't see though any striking particular case
 where this generalization would seem useful.
Abelianization VII: Integrators
 ((for
 Aop) are abelianizators
 ((for
 A).
We now focus attention upon the pair of mutually dual small categories
 (A,B),
and recall the equivalence of section following from the
universal property of $(B)$
 = (A,) ((A),),
which we parallel with the formula of section
 (p. ), which reads when replacing in it $B$
by $A$
 [((A),) ]
this immediately suggests a canonical equivalence of categories
 (A) (A),
following immediately indeed from the $2$-universal properties of
these categories. We complement by the similar
 F F:
 ((B),), B=A,
where $$ denotes the category of infinitely additive
functors between two infinitely additive categories. In view of the
emphasis lately on chain complexes in $(B)$ rather than in
$(B)$, in order to reconstruct say the derived category
$_()$ of chain complexes in , and get existence
of ``integrators'' with components in $(B)$ (whereas there may
be none with components in $(B)$), it is formula
rather than which is going to be relevant for our
homology formalism. Using , we get a canonical
biadditive pairing
 (B) ,
which visibly is exact with respect to the first factor, and which we
may equally interpret as a functor
 L L: (B) (,),
where $$ denotes the category of *exact* (hence additive)
functors from an abelian category to another one.
It can be shown that the pairing can be extended
canonically to a pairing
commuting to small direct limits in each variable, and identifying
(up to equivalence) each left hand factor to the category
of functors from the other functor to which commute with small
direct limits (much in the same way as the corresponding relationship
between and , with being replaced by ), and
the accordingly the functor is equally fully
faithful, and extends to a fully faithful functor from to
$(,)$, inducing in fact an equivalence between
 and the full subcategory $_!(,)$ of
$(,)$ made up by all functors $$ which
commute to small direct limits. But for what we have in mind at
present, these niceties are not too relevant yet it seems -- all what
matters is that an object $L$ of $(B)$ defines an exact functor
 [ L :, ]
depending functorially on $L$, in an infinitely additive way. Thus, as
noted in section (but where $(B)$ was replaced by
the smaller category $(B)$, which has turned out insufficient for
our purposes), whenever we have a chain complex $L_$ in
$(B)$, we get a corresponding functor
 L_:_
from to the category of chain complexes of , which is
moreover an *exact* functor. Generalizing slightly the
terminology introduced in section , where we restricted to
chain complexes with components in $(B)$ rather than in $(B)$,
we'll say that $ L_$ is an *abelianizator for
 $A$*, if the following diagram commutes up to isomorphism:
 @c@
 [baseline=(O.base)]
 & _A & &
 _ & |[alias=O]|
 .
More accurately, an abelianizator is a pair $( L_,)$,
where $$ is an isomorphism of functors $$ making
the diagram commute. Here, I like to view the abelianization functor
 _
as the one described directly in section via integrators
of arbitrary modelizing objects in , without any reference to an
auxiliary test category such as $$ or the like.
The point of is that via an ``abelianizator'' for
$A$, we want to be able to give a) a *simultaneous* handy
expression, in terms of ``computable'' chain complexes in ,
of abelianization of homotopy types modelized by a
variable object $X$ in , and b) we want that the chain
complex in expressing abelianization of $X$, should be
expressible in terms of the ``tautological abelianization'' $_A(X)
= ^(X)$ of $X$ itself, by a formula moreover which should make
sense functorially with respect to an arbitrary abelian presheaf,
i.e., an object $F$ in .
The main fact I have in view here is that whenever the chain complex
$L_$ in $(B)$ is endowed with an augmentation
 L__B
turning it into a resolution of $_B$, i.e., into a (quasi-special)
*integrator* for $B$, then ipso facto $L_$ is an
abelianizator for $A$, the commutation isomorphism $$ being
canonically defined by the augmentation .
Some comments, before proceeding to a proof. Presumably, the converse
of our statement holds too -- namely that the natural functor we'll
get from quasi-special integrators for $B$ to abelianizators
$(L_,)$ for $B$ is an equivalence (even an isomorphism!)
between the relevant categories. I don't feel like pursuing this --
the more relevant fact here, whether or not a converse as contemplated
holds, is that we can pin down at any rate a special class of
abelianizators for $A$, namely those which come from (quasi-special)
integrators for $B$, and these abelianizators are defined up to chain
homotopism in $(B)$. In this sense, *we get an existence
 and unicity statement for abelianizators in $A$*, as strong as we
possibly could hope for. In practical terms, it would seem, *an
 abelianizator for $A$ will be no more no less than just a
 (quasi-special) integrator for $B$, namely a
 projective resolution of $_B$ in , whose components
 satisfy a mild extra assumption besides being projective*.
Here, I am struck by a slight discrepancy in terminology, as we would
rather have a correspondence
 [
 & &
 ]
and the same for ``special'' integrators and abelianizators. As I
still feel that the general appellation of an ``integrator'' for
*any* projective resolution of $_B$ is adequate (without
insisting that the components should be in $(B)$), this kind of
forces us to extend accordingly still the notion of an abelianizator
for $A$. This does make sense, using the pairing
(which we had dismissed as an ``irrelevant nicety for the time
being''!), and the corresponding equivalence
 _!(, ),
where the index $!$ denotes the full subcategory of $$ made up
with functors commuting to small direct limits. It is immediate that
projective objects in give rise to objects in $_!$
which are *exact* functors from to , and I'll have to
check that the converse also holds. If so, a chain complex in
 with projective components can be interpreted as being just
an *arbitrary exact functor commuting to small sums*
 [ _, ]
(never minding whether or not it can be described ``computationally''
in terms of objects in $(B)$ or in $(B)$!) -- which is all
that is needed in order to complete the diagram , and
wonder if it commutes up to isomorphism! And the most natural
statement here is that this is indeed so whenever this functor, viewed
as a chain complex in the abelian category
 _!(,),
is a (projective) resolution of the canonical object $_B$
of the category , coming from the object $_B$ of
the left-hand side of . Now, this functor is just the
familiar ``direct limit'' functor
 _B _B : (B,)
which can be equally interpreted as
 _B p_A! : ,
namely (abelian) ``integration'' with respect to the map in
 [p_A:A_0. ]
Thus, ultimately, *abelianizators for $A$* (or what we may call
``standard abelianizators'', if there should turn out to be any
others, and that they are worth looking at) *turn out to be no
 more, no less than just a projective resolution, in the category
 eq:102.12* of functors from to commuting with
 small direct limits, of the most interesting object in the category,
 namely the functor
 p_A! _B : .
We are far indeed from the faltering reflections of section
, about computing homology and cohomology of homotopy
models described in terms of test categories deduced some way or other
from cellular decompositions of spheres!
It has been over three weeks now I haven't been working on the
notes. Most part of this time was spent wandering in the Pyrenees with
some friends (a kind of thing I hadn't been doing since I was a boy),
and touring some other friends living the simple life around there, in
the mountains. I was glad to meet them and happy to wander and breathe
the fresher air of the mountains -- and very happy too after two weeks
to be back in the familiar surroundings of my home amidst the gentle
hills covered with vineyards Yesterday I resumed mathematical
work -- I had to spend the day doing scratchwork in order to get back
into it, now I feel ready to go on with the notes. I'll have to finish
in the long last with that abelianization story I got into
unpremeditatedly -- which turns out to be essentially the same thing
as some systematics about (commutative) cohomology and homology, in
the context of ``models'' in , or in a category (with $A$
is ). We were out for proving a statement about ``integrators''
for a small category $B$ being ``abelianizators'' for the dual
category $A=B$. The proof I had in mind for this is somewhat
indirect via cohomology, and follows the proof I gave myself a very
long time ago (in case $A$), that the usual semi-simplicial
boundary operations do give the correct (topos-theoretic) cohomology
invariants for any object $X$ in (i.e., any semisimplicial
set), for any locally constant coefficients on $A_/X$. The idea was
to replace $A_/X$ by the dual category
$(A_/X)=X$ (which, according to a nice result of
Quillen, has a homotopy type canonically isomorphic to the one defined
by $A_/X$), and use the canonical functor
 [f = (p_X) : (A_/X) A B, ]
which is a cofibration with discrete fibers, and hence gives rise, for
any abelian presheaf $F$ on the category $C$ upstairs, to an
isomorphism
 [ R (C,F) R(B,f_*(F)) ]
(due to $ Rf_*(F) f_*(F)$, as $f_*$ is exact,
due to the fact that $f$ is a cofibration with discrete fibers). We'll
get Quillen's result about the isomorphism $C C$ in , for
any object $C$ in , very smoothly in part , as a result
of the asphericity story of part . However, I now realize
that the proof of the fact about abelianizators via Quillen's result
and cohomology is rather awkward, as what we're after now is typically
a result on homology, not cohomology -- and I was really turning it
upside down in order to fit it at all costs into the more
familiar (to me) cohomology pot! Therefore, I'm not going to write out
this proof, as ``the'' natural proof is going to come out by itself,
once we got a good conceptual understanding of homology, cohomology
and abelianization, in the context of ``spaces'' embodies by objects
of . Thus, I feel what is mainly needed now is an overall review
of the relevant notions and facts along these lines -- most of which
we've come in touch with before, be it only ``en passant''.
Before starting, just an afterthought on terminology. It occurred to
me that the name of an ``integrator'' (for $A$), for a projective
resolution of the constant abelian presheaf $_A$ in , is
inaccurate -- as it was meant to suggest that its main use is for
allowing computation, for an arbitrary abelian presheaf (or complex of
such presheaves) $F$ on $A$, of $ R(A,F)$, which we were
thinking of by that time as the ``integration'' of $F$ over $A$ (or
over the associated topos). But it has turned out that for the sake of
coherence with a broader use of the notions of ``integration'' and
``cointegration'' (compare section ), the appropriate
designation of $ R(A,F)$ is ``*co*integration'' of
$F$ over $A$, not integration. Therefore, the appropriate designation
for a projective resolution $L_^A$ of $_A$, allowing
computational expression of cointegration, is ``cointegrator'' (for
$A$) rather than ``integrator''. On the other hand, in terms of the
dual category $B=A$, it turns out that such $L_^A$ allows
computational expression of *integration* (i.e., homology) over
$B$, and therefore it seems adequate to call $L_^A$ also an
*``integrator'' for $B$*. Moreover, it turns out that such an
integrator for $B$ is equally an ``abelianizator'' for $B$, i.e., it
allows simultaneous computation of the ``abelianizations'' of the
homotopy types defined by arbitrary objects $X$ in , in terms of
the abelianization $_A(X)=^(X)$ of $X$ (cf. sections
 and ) -- and possibly the converse holds
too. Whether this is so or not, there doesn't seem at present much
sense to bother about abelianizators which do not come from
integrators, while the latter have the invaluable advantage (besides
mere existence) of being unique up to homotopism. Thus, in practical
terms, it would seem that abelianizators (for a given small category
$B$) are no more no less than just integrators (for the same $B$,
i.e., cointegrators for $A=B$) -- and I would therefore suggest to
simply drop the designation ``abelianizator'' for the benefit of the
synonym ``integrator'', which fits more suggestively into the pair of
dual notions integrator---cointegrator.
Overall review on abelianization
 (1): Case of
 pseudo-topoi.
I'll have after all to give a certain amount of functorial ``general
non-sense'' which I've tried to bypass so far.

### Pseudo-topoi and adjunction equivalences.

In what follows, ordinary capital letters as $A,B,$ will
generally denote small categories (mostly objects in ), whereas
round capital letters $,,$ will denote -categories
which may be ``large'', for instance $=$, $=$,
etc. For two such categories $,$, we denote by
 _!(,), ^!(,)
the full subcategories of the functor category $(,)$,
made up with all functors which commute with small direct or inverse
limits respectively. This notation is useful mainly in case
and are stable under small direct resp. inverse limits, in
which case the same holds true for the corresponding category
, because as a full subcategory of
$(,)$ (where direct resp. inverse limits exist and are
computed componentwise) it is stable under direct resp. inverse
limits. Thus, the inclusion functors
 _!(,) (,),
 ^!(,) (,)
commute with direct resp. inverse limits, i.e., those limits in the
categories are computed equally componentwise.
The canonical inclusion
 [ (,) ]
factors into a fully faithful inclusion functor
 ^!(,).
Let's recall the non-trivial useful result:
 Assume the -category is stable under small direct
 limits, and admits a small full subcategory $A$ which is
 ``generating for monomorphisms'', i.e., any monomorphism $i:X Y$
 in such that $(Z,i):(Z,X)(Z,Y)$ is bijective
 for any $Z$ in $C$, is an isomorphism. Then the fully faithful
 functor is an equivalence, i.e., any functor
 [ ]
 that commutes with small inverse limits is representable.
For a proof, see SGA 4 I 8.12.7.
 If satisfies the assumptions above, then is equally
 stable under small *inverse* limits.
For the sake of brevity, we'll say that a -category
satisfying the assumptions of prop. is a
*pseudo-topos* (as these conditions are satisfied for any
topos). We get at once the
 Let $,$ be two pseudo-topoi. Then a functor from $$
 to $$ (resp. from $$ to ) has a
 right adjoint (resp. a left adjoint) iff it
 commutes to small direct limits (resp. to small inverse
 limits). Thus, taking right and left adjoints we get two
 equivalences of categories, quasi-inverse to each other
 _!(,)^!(,),
 and the two members of are canonically equivalent
 to the category
 ^!!(,; )
 of functors
 [ ]
 which commute with small inverse limits with respect to either
 variable (the other being fixed1pt),
 being viewed as a full subcategory of $(,
 )$.
 1) The first-hand side of
 is tautologically isomorphic to the category
 (as for any two -categories we have
 the tautological isomorphism
 (_!( P, Q)) ^!( P,
 Q)
 thus, the equivalence can be seen more
 symmetrically as an equivalence
 ^!(,)^!(,scrA),
 both categories being equivalent to using the
 equivalence for the second, and the corresponding
 equivalence for for the first, plus the tautological
 isomorphism
 ^!(, ^!(,))
 ^!!(, ; ),
 for any three -categories $,,$.
 2) When is a topos,
 any -category stable under small inverse limits, then we may
 interpret the category as the category of
 *-valued sheaves* on the topos (defined by) . When
 and are both topoi, then the equivalence
 states that -valued sheaves on can be
 identified with -valued sheaves on , and both may be
 identified with set-valued ``bi-sheaves'' on $$. In
 case the topoi , are defined respectively by
 -sites $A$, $B$ (not necessarily small ones), these
 bisheaves can be interpreted in a rather evident way as bisheaves on
 $A B$, namely functors
 [A B ]
 which are sheaves with respect to each variable (the other being
 fixed). It is easy to check that the category of all such bisheaves
 is again a topos, and that the latter is a $2$-product of the two
 topoi , in the $2$-category of all topoi -- it plays
 exactly the same geometrical role as the usual product for two
 topological spaces

### Abelianization of a pseudo-topos.

Let be a pseudo-topos, and let's denote by
the category of abelian group-objects in . It is immediate that
the forgetful functor
commutes with small direct limits (and that such limits exist in
$$, whereas they exist in by cor. above) -- thus, we may expect that this functor admits a left
adjoint. When so, this will be denoted by
 _ : ,
we'll write also
 [(X)=^(X) ]
when no confusion may arise. The abelianization functor exists for
instance when is a topos, in this case it is well-known that
$$ is not only an additive category, but an *abelian*
category with small filtering direct limits which are exact, and a
small generating subcategory. This in turn ensures, as well-known too,
that any object of $$ can be embedded into an injective one,
and from this follows (cf. SGA 4
I 7.12) that $$ admits also a
small full subcategory which is *co*generating with respect to
epimorphisms, in other words that $$ is not only an abelian
pseudo-topos, but that the dual category $()$ is a
pseudo-topos too. Conversely (kind of), without assuming to be
a topos, if we know some way or other (but this may be hard to check
directly) that $()$ is a pseudo-topos, then it follows
from cor. above that the abelianization functor
$_$ exists, and this in turn implies that $$ is a
pseudo-topos, i.e., admits a small full subcategory which is
generating with respect to monomorphisms (as we see by taking such a
full subcategory $A$ in , and the full subcategory in
$$ generated by $_(A)$).
Let now be an *additive* -category, which is
moreover a *pseudo-cotopos*, i.e., the dual category $$
is a pseudo-topos. Using twice the corollary above,
for the pair of pseudotopoi $(,)$ and
$(,)$, we get the sequence of equivalences of
categories
 [_!(,)^!(,)
^!(,) _!(,), ]
where the second equivalence of categories comes from the fact that
any functor
 [f: ]
from an *additive* category to a category , which
commutes with finite products, factors canonically through
$$. We are interested now in the composite
equivalence
 _!(,)_!(,),
defined under the only assumption that is additive and the
categories , $$ and $$ are pseudotopoi
(without having to assume the existence of the abelianization functor
$_$). This equivalence is functorial for variable additive
pseudo-cotopos , when we take as ``maps'' $'$
functors which commute to small direct limits (a fortiori, these are
right exact and hence additive). In case $$ itself is among
the eligible 's, i.e., is a pseudo-cotopos (not only
pseudotopos), we may say that *$$ $2$-represents the
 $2$-functor $_!(,)$* on the $2$-category
of all additive pseudo-cotopoi and functors between these commuting to
small direct limits. As we noticed above, the assumption just made
implies that $_$ exists. On the other hand, assuming merely
existence of $_$ (besides being a pseudo-topos), which
implies that $$ is equally a pseudotopos as we say above,
it is readily checked that the equivalence can be
described as
 F F_ : _!(,)
 _!(,).
Thus, we get the
 Let be a pseudotopos such that the abelianization functor
 exists (2pt for instance a
 topos). Then $$ is a pseudotopos and an additive
 category. Moreover, for any additive category which is a
 pseudo-cotopos, the functor is an equivalence of
 categories.
 Let be a pseudotopos such that $$ is
 a pseudotopos (2pt for instance, is a
 topos). Then the abelianization functor $_$ exists,
 and this functor is $2$-universal for functors from into
 -categories which are both additive and are pseudotopoi
 (maps between these being functors which commute with small
 direct limits).
By duality, using , we can restate the equivalence
 F F : ^!(,)
 ^!(,),
valid provided is a pseudo-topos, $_$ exists, and
 is an additive category which is moreover a pseudotopos.
Take for instance $=$, the category of abelian groups, i.e.,
 [=, ]
then as already noticed above the left hand side of
is canonically equivalent with
$$ is additive; on the other hand, by prop. applied to the pseudotopos $$ we get
 [ ^!(,) (
^!(,)), ]
and hence an equivalence
 ^!(,),
 F(X(X,F)),
valid whenever is a pseudotopos such that $_$
exists. When is a topos, this corresponds to the familiar fact
that an abelian group object in the category of sheaves (of sets) on a
topos, can be interpreted equally as a sheaf on the topos with values
in the category of abelian groups.

### Interior and exterior operations

 $_
$ and $_$tensorZ and
 HomZ.
In the first place, I want to emphasize the basic tensor product
operation
 (F,G) F_ G :
between abelian group objects of the pseudotopos , defined as
usual argumentwise as the solution of the universal problem, expressed
by the ``Cartan isomorphism''
 _(F G, H) _(F,G ; H),
where we dropped the subscript $$ in the tensor product, and where
$_$ or simply $$ denotes the set of maps $F G H$
which are ``biadditive'' in the usual sense of the word. Thus, the
existence of just means, by definition,
that for any pair $(F,G)$ of objects in , the functor in
$H$
 [H (F,G;H) ]
is representable. It is clear that this functor commutes with small
inverse limits, hence by prop. it is representable,
provided we know that is a pseudo-cotopos (for instance,
when is a topos, in which case the existence of tensor
products is anyhow a familiar fact). The familiar Bourbaki
construction of a tensor product amounts on the other hand to viewing
$F G$ as a quotient of $_(F G)=^(F G)$ by
suitable ``relations'', i.e., as the cokernel of a map in
 [L_1 L_0=_(F G), ]
where, as a matter fact, $L_1$ can be described as
 [L_1=_(F F G) _(F G
G). ]
Thus, if we know beforehand that cokernels exist in
(which would indeed follow from being a pseudotopos, but
may be checked more readily in terms of suitable exactness properties
of directly), plus the existence of course of $_$, the
tensor product functor exists. (On the other hand,
no use is made here of the assumption that be a pseudotopos.)
Let's assume the tensor product functor exists. Then
it is readily checked it is associative and commutative up to
canonical isomorphisms, giving rise to the usual compatibilities. If
moreover $_$ exists, we readily get the canonical isomorphism
 _(X Y)^(X Y)
 _(X) _(Y) (
 ^(X)^(Y)),
compatible of course with the commutativity and associativity
isomorphisms for the operations $$ and $$. If on the
other hand admits moreover a final object (as it does if
 is a pseudotopos and hence stable under small direct limits),
 _ _(e) = ^(e)
is a two-sided unit for the tensor product operation.
In what follows, we are interested in categories of the type
 ^ _!(,), _
 ^!(,)
where now is assumed to be a fixed pseudotopos, and
and are *additive* categories, being
moreover a pseudo-cotopos, a pseudotopos. We assume moreover
that $_A$ exists, and hence the categories can be
interpreted up to equivalence, via and
 _!(, ), ^!(,).
Let's remark that the dual of a category of one of the types
 (or equivalently, ) is
isomorphic to a category of the other type, more accurately, by
 _!(,)^!(,),
i.e., $(^)_$, with $=$. In
case is a topos, the objects of the second category
$_$ in (or equivalently, in
) can be interpreted as *-valued
 sheaves* on the topos , whereas the object of the first,
, may be called, correspondingly, *cosheaves on
 . Thus, in virtue of ,
-valued cosheaves on can be interpreted as
$scrN=$-valued sheaves on , the corresponding categories
of cosheaves and sheaves being however *dual* to each other. In
the next subsection , when $=$, we'll
interpret moreover -valued cosheaves on (or on $A$, as
we'll call them equivalently) as -valued *sheaves* on the
(topos associated to the) dual category $B=A$, and in this context
the difference between the categories of cosheaves and of sheaves
(which for the time being appear as categories *dual* to each
other) will disappear altogether, provided we allow the ground topos
 to change (from $=$ to the ``dual'' topos
$=$).
In terms of the expressions of the category of
``cosheaves'' and ``sheaves'' we are interested in, we want now to
define an external operation of the fixed category on those
categories, using the tensor product operation in
. What is needed visibly for this end is that for fixed $F$,
the functor
 G F G
from to itself should commute with small direct limits --
hence composing it with a functor $L$ in $_!(,)$ will
yield a functor in the same category, which will be the looked-for
external tensor product $F L$, i.e.,
 (G) = L(F G),
which we may write more suggestively as
 G * (F L) = (G F) * L,
with the notation
 H * L L(H),
which will be convenient mainly in the context of the next
subsection (when is of the type ).
The exactness property needed for the functor is
equivalent with the property that for any object $H$ in , the
 [G (F G,H) (F,G;H) ]
from $$ to commute with small inverse limits. As
 is a pseudotopos (prop. ), this is
equivalent by prop. with this functor being
representable. By definition of $$, we get
 [(F,G;H)_(G, _(F,H)), ]
where the object
 _(F,H)
is taken in the category of presheaves $$ (cheating a
little with universes here). To sum up, the condition we want
for just boils down to the representability of the
abelian group objects in $$, for
any two objects $F,G$ in , i.e., essentially to the existence
of ``internal $$'s'' in the category (endowed with the
tensor product $_$), satisfying the familiar Cartan
isomorphism formula
 (F G,H) (G,(F,H)).
To sum up, what is needed for a nice formalism of interior and
exterior tensor products and $$'s for ``sheaves'' and
``presheaves'' on the pseudotopos , are the following assumptions
on :
[label=)]
 Tensor products and corresponding internal $$'s exist in
 the abelianization functor $_$ exists,
the latter assumption being needed in order to feel at ease with the
equivalence between the categories of sheaves and
cosheaves, and their ``abelianized'' interpretations
.
Under these assumptions, we define the exterior tensor product
operation of upon a category of cosheaves
 (F,L) F L,
by formula (which may be written also under the form
). This operation has the obvious associativity
 F(G L) (F G) L,
and moreover the unit $_$ for the internal tensor product in
 operators on as the identity functors,
i.e.,
 _ L L.
Using the tautological duality relation between
categories of cosheaves (with values in ) and categories of
sheaves (with values in $=$), we deduce accordingly an
associative and unitary operation of on any category of the
type $_$, namely -valued sheaves on . This
operation is most conveniently denoted by the $$ symbol
 (F,K) (F,K): __,
its explicit description in terms of $K$, viewed as a functor
 [K: ]
 (F,L)(G)=K(G F)
for $K$ in $_$, $F$ and $G$ in . This may be written
more suggestively as
 (G, (F,L)) (G F, K),
similar to , where we use the notation $$
(non-bold!) in analogy to for
denoting $K(H)$, namely
 (H,K) K(H).
If confusion is feared, we may put a subscript $$ in all $$'s
and $$'s just introduced, as well as in the internal and external
tensor product operations $$, $*$, $$.
 Take for instance
 [=, ]
 by prop. (compare ). By this
 equivalence, the $$ in is just the usual
 $$ set corresponding to the category structure of (the
 $$ endowed moreover with the structure of abelian group, coming
 from the fact that is an additive category), whereas
 formula shows that the ``external'' $$
 in this case is nothing but the usual internal $$ as
 contemplated in . This I hope will convince the
 reader of the adequacy of the notation used (in case of exterior
 operation of abelian sheaves on -valued sheaves), and of the
 convention . We would like to give a similar
 justification for the notations
 used in connection with operation of abelian sheaves on -valued
 emphcosheaves, by interpreting this as the internal tensor product
 operation in , for suitable choice of . This I am afraid
 cannot be done for an arbitrary satisfying our
 assumptions, even when is a topos and even when it is of the
 special type , as I do not know of any such that
 ^.
 However, in case $=$, introducing the dual category
 $B=A$ and $=$, we get (see below)
 ^ _
 =,
 hence we do get a canonical isomorphism provided
 $A=B$ say and hence $=$. Let's look at any rate at the
 simplest case, namely when $A$ is a final object in , hence
 can be identified with , and with , the
 identification between the categories and $_!(,)$
 being obtained (we hope!) by associating to every object $L$ in ,
 the functor
 [F L F: . ]
 This being so, the external operation of on
 $_!$ can be interpreted (using this identification) as
 the interior tensor product operation in . On the other hand, the
 operation $*$ of is equally interpreted as nothing
 but the tensor product in , which justifies the notation
 suggesting a tensor product. It would be nice checking corresponding
 compatibilities for a general object $A$ in satisfying
 $A=A$, namely a direct sum of one-object categories $A_i$ defined
 each in terms of a *commutative* monoid $M_i$ -- I didn't work
 it out myself, sorry!
 It should be noted that the relationship between the two exterior
 $$'s in and is essentially
 the same as between the two exterior tensor-type operations
 and , $(F,K)$ designating an
 object in and $(F,K)$ an -valued sheaf on ,
 just as $F*L$ designates an object in and $F L$ an
 -valued cosheaf on ; the graphical device of
 *bold-facing*
 the symbol $$ (used for sheaves) corresponds to the device of
 *circling* the symbol $*$ (used for cosheaves). With this
 luxury of explanations, I hope the notations introduced here are
 getting through
Review (2): duality
 equivalences for ``algebraic'' topoi and abelian topoi.
Let's go on with the overall review of abelianization.

### Duality for topoi of the type

Ahat, and tentative generalizations.
The main fact, it seems, which will give rise to duality statements
for topoi of the type is the following, rather familiar one:
 Let $A$ be a small category, a -category stable under
 small direct limits,
 _A:A
 the canonical inclusion functor. Then the following functor is an
 equivalence of categories:
 F F_A: _!(,) (A,).
As I am at a loss to give a reference for this standard fact of
category theory, I'll give in guise of a proof the indication that a
quasi-inverse functor for is given by the familiar
construction
 i i_! : (A,)_!(,),
where for any functor
 [i:A, ]
the functor
 [i_!: ]
is defined by the formula
 i_!(F) = _$a$ in $A_/F$ i(a).
It is readily checked (and we have already used a number of times)
that this functor admits a right adjoint
 i^*:, i^*(x)=(a (i(a),x)),
and hence $i_!$ commutes to small direct limits, i.e., is in
$_!(,)$, hence .
 If is a pseudotopos, then by prop. above
 and by corollary of prop. (p. ) the functor
 i i^*: (A,) ^!(,)
 (which in any case is fully faithful) is equally an equivalence of
 categories.
The equivalence of prop. can be interpreted by saying that the canonical
functor from $A$ to is *$2$-universal*,
for functors of $A$ into -categories stable under small direct
limits, taking as ``maps'' between such categories functors which
commute to small direct limits. Thus, the -category may
be viewed as ``the'' category deduced from $A$ by adding arbitrary
direct limits (disregarding the direct limits which may perchance
already exist in $A$).
Taking the duals of the two members of , we get an
equivalent statement of prop. :
 Let be a -category stable under small inverse
 limits. Then the functor
 F _A : ^!(,) (A,)
 is an equivalence of categories.
In terms of the topos
 [=, ]
we may interpret the left-hand side of as the
category of -valued *cosheaves* on this topos, which by
prop. can be interpreted (up to equivalence) as the
category of functors from $A$ to . Dually, the left-hand side of
 can be viewed as the category of -valued
*sheaves* on the topos , which (via the right-hand side) can
be interpreted up to equivalence as the category of functors
$A$, i.e., as the category of -valued
*presheaves* on $A$. As $A$ endowed with the coarsest
(``chaotic'') site structure is a generating site for the topos ,
the equivalence may be viewed as a particular case
of the familiar fact, according to which (up to equivalence) the
category of -valued sheaves on a topos can be constructed in
terms of -valued sheaves on any -site defining this
topos. (When the site structure is chaotic, then those sheaves are
just arbitrary -valued presheaves.)
Assume now that the -category is stable under *both*
types of small limits (direct and inverse). Then applying
 for $(A,)$ and for
$(B,)$ where $B=A$, we get an equivalence
 _A^:_!(,) ^!(,),
i.e. (as announced in yesterday's notes, p. ), we get:
 Let $A$ be a small category, $B=A$ the dual category, any
 -category stable under small direct and inverse limits. Then
 the category of -valued *cosheaves* on the topos
 is equivalent to the category of -valued
 *sheaves* on the topos .
This equivalence, defined up to unique isomorphism, is deduced from
the diagram of canonical equivalences
 @c@
 [commutative diagrams/every diagram,baseline=(O.base)]
 (A) at (-3.5cm,0) [l]$_!(,)()^$;
 (B) at (3.5cm,0) [r]$()_^!(,)$;
 (O) at (-1.2cm,-1.2cm) $(A,)$;
 (P) at (1.2cm,-1.2cm) $(B,)$;
 (A) edge node $$ (O)
 (B) edge node[swap] $$ (P);
 (O) to (P);
and depends upon the choice of a quasi-inverse of the second vertical
equivalence in (which choice can be made, via the
dual of , via the choice of small inverse limits in
).
 It is felt that the way we got the equivalence via
 , the role of $A$ and $B$ in it is symmetric. To
 give a more precise statement, consider the equivalence deduced from
 by passing to the dual categories of the two
 members -- using the tautological isomorphisms of
 page , we get an equivalence
 (_A^)' : ^!((),)
 _!(,),
 this equivalence is *canonically quasi-inverse to the
 equivalence $_B^$ in opposite direction*, associated to
 the pair $(B,=)$ instead of $(A,)$.
In the rest of this subsection , we'll elaborate on
some particular cases of the equivalence between
cosheaves and sheaves.
**Case case:105.1**1).
 Assume $=$,
then by prop. (p. ) the right-hand side
of is canonically equivalent to itself,
hence we get an equivalence
 _!(,).
If we want to keep track of the symmetry aspect described in the
remark above, we may consider the functor as being
deduced from a canonical ``pairing'' between the categories
 _A : ,
which is an object in
 [_!!(,; ), ]
i.e., which commutes to small direct limits in each variable. (For
this interpretation, compare the dual statement contained in formula
 of page -- and note that
, being an equivalence, commutes to small direct
limits, i.e., is in a category $_!(, _!(,))$.)
This pairing gives rise, in a symmetric way, to the
functor (which is an equivalence) *and* to a
 _!(,)
which (it turns out) is none other (up to canonical isomorphism) than
 with $B$ replaced by $A$ (and hence $A$ replaced by
$B$), and therefore is equally and equivalence. *Thus, the
 pairing eq:105.42* between the two topoi and
 has the remarkable property that it defines an equivalence of each
 of these topoi with the category of (set-valued)
 cosheaves on the other. I do not know of any other example of a
pair of topoi related in such a remarkable way, which we may express
by saying that the two topoi are ``*dual*'' to each other.
We still have to give an explicit expression for the pairing
, plus a convenient notation. I'll write
 _A(F,G) F * G
and I'll use the canonical equivalence (valid for any pair of small
categories $A,B$ -- not necessarily dual to each other -- and any
-category stable under direct limits), deduced by twofold
application of prop. , plus the tautological
isomorphism similar to p. :
 _!!(,;) (A B,),
 F F(_A_B),
which shows that is known up to canonical
isomorphism when we know its restriction to the full subcategory
$A B=A A$, identifying as usual an object $a$ of $A$ to
its image in , and similarly for $B$. If $b$ is an object of $A$,
we'll denote by $b$ the same object viewed as an object of
$A=B$. With these conventions (including ) we get
the nice formula
 a * b = _A(b,a) ( ; = _B(a,b)),
which has the required symmetry property -- which, for general objects
$F$ in and $G$ in , can be stated as a bifunctorial
isomorphism
 F * G G * F,
where the operation $*$ in the first member refers to the pair $(A,B)$,
and in the second to the pair $(B,A)$.
From we easily deduce the more general formula for
$F*G$, when either $F$ or $G$ is in $A$ resp. $B$, namely
 a * G G(a), F * b F(b).
 We are mainly interested here in abelianization and (commutative)
 homology and cohomology, and hence in sheaves and cosheaves with
 values in additive (even abelian) categories, we are not going to
 use for the time being the relationship between and
 just touched upon. We could elaborate a great deal more on it, for
 instance introducing a canonical pairing (more accurately, a
 bi-sheaf) with opposite variance to
 (or what amounts to the same, canonical functors adjoint to each
 [,), ]
 deduced (via the equivalence dual to
 [^!!(,;) (A
 B,)) ]
 from the co-pairing
 [A B=B A ]
 [(b,a)(b,a)(). ]
 The two pairings and can be
 given a common interpretation as $$-sets in a suitable category
 [=(A), ]
 which is the union of the two full subcategories and
 $$ (which may be interpreted as deduced from $A$ by
 adjoining respectively small direct and small inverse limits to it)
 intersecting in the common subcategory $A$, the $$-sets in the
 two directions between an object $F$ of and an object $G$
 of $$ (corresponding to an object $G$ of ) being given
 respectively by the pairings and
 .
 The full relationship between these pairings is most conveniently
 expressed, it seems, by the composition law of maps in $(A)$,
 and associativity for this law. The symmetry of the situation with
 respect to the pair $(A,B)$ is expressed by the canonical
 isomorphism of categories
 [(A)(B) (). ]
**Case case:105.2**2).
 Of direct relevance for the abelianization story
is the particular case of the equivalence , obtained
by taking
 [=. ]
Using formula (page ) for the pair
$(,)$ and formula for in guise of
, we get the canonical equivalence
 _!(,),
which should be viewed as the ``abelian'' analogon of the equivalence
 above (corresponding to the case
$=$). This equivalence again may be viewed as described (in
analogy to ) by a canonical pairing
which commutes to small direct limits in each variable, i.e., can be
viewed as an object in the category of ``abelian bi-cosheaves''
 _!!(,;),
and gives rise simultaneously to the equivalence ,
and to the symmetric equivalence
 _!(,)
of the category of abelian sheaves on with the category of
abelian cosheaves on (which is just with $A$
replaced by $B$, up to canonical isomorphism at any rate).
Using the equivalence
 _!!(,;) (A B,)
(which is a particular case of the evident abelian analogon of the
equivalence ), we see that the pairing
 is described, up to canonical isomorphism, by its
composition with
 [(a,b) (_(a),_(b)): A B
, ]
and the latter, as is readily checked, is given by
 _A(a) *_ _B(b) ^((b,a))
where we have written $_A$ instead of $_$ for brevity and
accordingly for $B$, and where the pairing is
denoted by the symbol $*_$, in analogy with the notation $*$ in
, the index $$ being added in order to avoid
confusion with the non-abelian case (and the index
being dropped when no such confusion is to be feared). The formula
 can be written, with different notations
 ^(a) *_ ^(b) ^((b,a))
Comparing with the similar formula , this suggests
the generalization
 _A(F) *_ _B(G) ^(F*G),
or with the exponential notation
 ^(F) *_ ^(G) ^(F*G),
valid for $F$ in and $G$ in . As both members
of commute with small direct limits in each
variable, the formula follows from the particular
case , in view of the equivalence of categories
.
*Remarks.**1)
 In order to appreciate the significance of the pairing
, we may forget altogether about the non-additive
categories and , and view as a
remarkable ``duality'' relationship between two additive
-categories, stable under small direct limits, say and
, endowed with a ``pairing''
 [in
 $_!!(,;)$, ]
giving rise to two functors which are *equivalences*
 [ _!(,),
_!(,), ]
identifying each of , to the category of ``abelian
cosheaves'' on the other. In the particular case ,
$=$ and $=$ with $B=A$, each of these
categories is even an ``abelian topos'' by which I mean an abelian
category stable under small filtering direct limits, with the
latter being *exact*, and moreover admitting a small
generating subcategory. (These categories are sometimes called,
somewhat misleadingly, ``Grothendieck categories''. Of course, an
``abelian topos'' is by no means a category which is a topos, besides
being abelian!) There are many other examples of dual pairs of abelian
topoi. One evident generalization is by taking
 [=A_k,=B_k, ]
where $k$ is any commutative ring, and $A_k A_$
is the category of presheaves of $k$-modules on $A$, or equivalently,
of objects in endowed with a structure of a $k$-module -- and
accordingly for the notation $B_k$. Indeed, the generalities
 and in yesterday's notes about
abelian sheaves and cosheaves, as well as today's, could be developed
replacing throughout abelian group objects and additive categories by
$k$-module objects and $k$-linear categories. In case $k$ is not
supposed commutative, one still should get a duality pairing
 [A_k B_k, ]
where $k$ denotes the ring opposite to $k$ (i.e., a duality pairing
between presheaves on $A$ of right $k$-modules, and copresheaves on
$A$ of left $k$-modules), given in terms of $*_$ in
 by the formula
 [M *_k N = (M*_ N)^, ]
where in the right-hand side $P=M*_N$ is viewed as a
bi-$k$-module via the right and left $k$-module structures on $M$ and
$N$ respectively and bifunctoriality of $*_$, and where for any
bimodule $P$, we write
 [P^ P /
sub-$$-module generated by elements of
 the type $s.x-x.s$ for $x$ in $P$ and $s$ in
 $k$. ]
I confess I didn't do the checking that this does give rise indeed to
a duality pairing as desired. When $A=B=$ final category, then the
pairing above is just the pairing given by usual tensor product
 [(M,N) M_k N ]
between right and left $k$-modules, which is immediately checked to be
dualizing indeed. More generally, posing
 [=(k), Q=, ]
it is immediately checked that for any additive category
stable under small direct limits, we get a canonical
equivalence
 [_!(,) (k),
F F(k), ]
where $(k)$ denotes the category of objects $L$ of
 endowed with a structure of a ``left $k$-module in '',
i.e., a ring homomorphism $k_(L)$, $k$ denotes $k$
viewed as a right $k$-module, and $F(k)$ is viewed as an object
of $(k)$ via the operations of $k$ on it coming from
left multiplication of $k$ upon $k$. A quasi-inverse equivalence
is obtained by associating to an object $L$ in $(k)$
the functor
 [M M_k L: (k). ]
Dually, we get an equivalence (if stable under small inv. limits)
 [^!(,) (k),
F F(k), ]
where $k$ denotes $k$ viewed as a left $k$-module, so that the
*contravariant* functor $F$ transforms the endomorphisms of
$k$ (obtained by *right* operation of $k$ on $k$ via
right multiplication) into a *left* operation of $k$ on
$F(k)$; the quasi-inverse is given by the familiar $_k$
operation, it associates to the left $k$-module $L$ in the
 [M _k(M,L): . ]
Comparing the two pairs of equivalences, we get the
equivalence
 _!(scrP,) ^!(,),
valid when is stable under both (small) direct and inverse
limits, and which should be viewed as an abelian analogon of the
equivalence .
2)
 It is well-known that an abelian topos is
equivalent to a category , for a suitable ring $k$ (not
necessarily commutative) iff it admits an object $L$ which is
a) generating, and
b) ``*ultraprojective*'',
i.e., the functor $X(L,X)$ commutes to small direct
limits. The condition (for an object of an
*abelian* category stable under small direct limits or
equivalently, under small direct sums) is equivalent with $L$ being:
b) projective,
and b) of
``*finite presentation*'', i.e., the functor $X(L,X)$
commutes with small filtering direct limits. This observation suggests
one common feature of all the examples of abelian duality pairings
considered so far, namely that the abelian topoi under consideration
in the pairing *have a small set of ultraprojective
 generators*. I don't know if a structure theory of such categories
(which are the abelian analogons for topoi equivalent to topoi of the
special type , with $A$ in ) has been worked out yet. I
didn't do it at any rate -- but the natural thing to expect is that
these abelian topoi (which we may call ``*algebraic*''
ones, just as an ordinary topos equivalent to one of the type
may be called ``algebraic'', which equally means that the set of
ultraprojective objects in it is generating) are exactly those
equivalent to a category of the type
 [(P,), ]
where $P$ is any *small additive* category, and where $$
denotes the category of additive functors from one additive category
to another. Instead of assuming $P$ small, we may as well take $P$
merely ``essentially small'', i.e., equivalent to a small category,
with the benefit that for a given , there is a canonical choice
of an additive category $P$ together with an equivalence
 [(P,), ]
namely by taking
 [P =
[t]@l@
 full subcategory of made up with all
 ultraprojective in .
 ]
As we saw earlier, in case $=$, $P$ is nothing but the
abelian Karoubi envelope of the category $A$, namely the Karoubi
envelope of the additive category $(A)$ (cf. sections
 and ). Another choice for $P$ in this case
would be just $(A)$ itself, whose objects are more amenable to
computations.
Associating to any small category $P$ the
algebraic abelian topos $(P,)$ should be viewed of
course as the abelian analogon of $A$, associating to a
small category $A$ the corresponding algebraic topos. It merits a
notation of its own, say
 [P (P,), ]
and as in the non-additive case, we get a canonical inclusion functor
 [_P:P P ]
which is additive. (Its composition with the canonical functor
$P P$ is the canonical inclusion
previously denoted by $_P$ too from $P$ to $P$.) Next
thing we'll expect, in analogy to prop. , is that for
any additive category stable under small direct limits, the
following canonical functor is an equivalence of categories:
 _!(P,) (P,),
 F F_P.
The proof, via construction of a quasi-inverse functor, should be
about the same as for prop. , which should go through
once we get the abelian analogon of the well-known fact in , that
any object $F$ in can be recovered as a direct limit in
 of objects of $A$, according to $A_/F$ as an indexing
category -- which makes us expect that we get too:
 [F _$a$ in $P_/F$ a
(). ]
From we get as in cor. ,
passing to the dual categories, the dual equivalence
 [^!(P,) (P,), ]
valid if is an additive category stable under small inverse
limits. Hence, if is additive and stable under both types of
limits, the equivalence
 _!(P,) ^!(Q,),
between abelian cosheaves on $P$ and abelian sheaves in
$Q$, with values in the same additive category (in analogy to
). In the particular case $=$, this then
gives rise to the equivalence
 [Q _!(P,) ]
and to the corresponding pairing
 [P Q ]
which is a duality, namely induces an equivalence between each abelian
topos $P$, $Q$ and the category of abelian
cosheaves on the other.
We may call an abelian topos ``*reflexive*'' if it can be
inserted in a pair $(,)$ of dually paired abelian topoi --
where , or the ``dual'' of , is defined up to equivalence in
terms of as $_!(,)$, the category of cosheaves on
 with values in . Thus, it seems that a sufficient condition
for reflexivity is ``algebraicity'' of , namely the existence of
a small generating family made up with ultraprojective
objects. (NB In the non-abelian case, it is well-known that a
topos is ``algebraic'', i.e., equivalent to a topos ,
iff it admits such a generating family -- and as we saw in
, as a consequence of for
$=$, such a topos is indeed ``reflexive''.) I wouldn't be
too surprised if this sufficient condition for reflexivity turned out
to be necessary too, at any rate if we want a property stronger still
than reflexivity, namely validity of a duality equivalence
 for sheaves and cosheaves with values in
an arbitrary additive -category stable under small direct and
inverse limits, satisfying (for varying ) suitable compatibility
assumptions.
3)
 With respect to this duality equivalence
, I am a little unhappy still, as I do not
see how to get (for a general dual pair , of abelian
topoi) a functor i one direction or the other between the two
categories
 [_!(,),^!(,), ]
in terms of just the duality pairing. The same perplexity holds in the
non-abelian case. This is one of the reasons that make me feel that I
haven't yet a thorough understanding of the duality formalism I am
developing here, except in the ``algebraic'' case (granting for the
latter that the tentative theory just outlined for algebraic
*abelian* topoi is indeed correct).
4)
 To finish with the comments on the (pre-homological)
duality formalism for algebraic topoi and algebraic abelian topoi, I
still would like to add that the category $(A)$ (union of
and $$, with $B=A$) introduced in (cf. remark on page ) admits also an abelian analogon. In the
non-abelian case still, the simplest way to construct the category
$(A)$, is via an equivalent category canonically embedded in the
category $(,)$ as a strictly full subcategory
(``strict'' referring to the fact that with any object it contains all
isomorphic ones), namely the union $(A)$ of the
(strictly full) subcategories $_!(,)$
(equivalent to ) and the subcategory of representable functors
(equivalent to $$). The intersection of these two categories
contains of course $A$ (embedded in $(,)$ by
associating to $a$ in $A$ the functor $G G(a)$ from
$=(A,)$ to ), but in general need not be quite
equivalent to $A$ -- it turns out to be the ``Karoubi envelope'' of
$A$, obtained by adjoining to $A$ formally images (or equivalently,
coimages) of projectors in $A$. The more immediate interpretation of
this intersection, is that it is equivalent to the dual category of
the category of ultraprojective objects in (and the latter can
be viewed as $(B)$, but formation of the Karoubi envelope up to
equivalence commutes to taking dual categories). All these
constructions immediately extend to the abelian set-up, starting with
a small *additive* category $P$, instead of $A$.
After this endless procession of remarks, which are really digressions
for what we're after (namely abelianization and duality in the context
of small categories as homotopy models), it is time to resume our main
line of thought in this subsection, namely looking at interesting
particular cases for the general duality relation .
**Case case:105.3**3).
 This is the case when is an *additive* category,
stable under both types of small limits. If we assume moreover that
 and $$ are both pseudotopoi, using the equivalences
 and (p. ),
 may be interpreted as an equivalence
 _!(,) ^!(,),
interpreting -valued cosheaves on the abelian topos in
terms of -valued sheaves on the dual abelian topos , as
anticipated in a more general situation in the remark above (cf. formula on page ). There,
however, the assumption that and/or $$ should be
pseudotopoi didn't seem to come in at all, so we expect this condition
to be irrelevant indeed. This will of course follow, if the same holds
for (hence by duality for ), namely
that the canonical functor
 _!(,)_!(,),
 F F_A,
is an equivalence, under the only assumption that the additive
category is stable under small direct limits (without assuming
that be a pseudotopos). The line of thought of the remark
 above suggests a way for proving this, via an
equivalence
 _!(,)((A),),
 F F j_A,
 [j_A: (A) ]
is the canonical inclusion functor (cf. section ). This,
and the dual equivalence (deduced from , taking
$=$)
 ^!(,)
 ((A),),
valid for any additive category stable under small inverse limits,
will immediately imply an equivalence by a direct
argument as in the remark above, without passing through the
non-abelian case . At any rate,
implies that is an equivalence, as is seem by
looking at the commutative diagram
 @c@
 [baseline=(O.base),row sep=small,column sep=-1em]
 & _!(,) & _!(,) & &
 (A,) & |[alias=O]| ((A),) &
where the two right-hand arrows are equivalences, which implies that
one of the two left-hand arrows is an equivalence iff the other is.
Thus, for getting and without
extraneous assumptions on , we are left with proving
. Now, writing
 [=, P=(A), ]
we do have indeed an equivalence
 [ P (P,), ]
as seen from taking $=$ (which satisfies the
extra assumptions). So we may as well prove in the
more general case when $P$ is any small additive category and
is defined as $P$, namely prove the equivalence
 of page above, as I don't expect
the particular case at hand here to be any simpler. The suggestion for
a proof there there seems convincing, I guess I should check it works
during some in-between scratchwork
Review (3): A formulaire for the
 basic integration and cointegration operations * and Hom.
subsection E)A
 formulaire around the basic operations * and Hom.
**subsec:106.E**E) A formulaire around the
 basic operations $*$ and $$. I would like to dwell a
little more still on the duality formalism weaving around formula
 (p. ), stating that for two given small
categories $A$ and $B$ dual to each other
 [B=A, A=B, ]
and any -category stable under both types of small
limits, -valued *cosheaves* on may be interpreted as
-valued *sheaves* on the dual topos . This
identification preserves variance (i.e., is an
*equivalence* of categories, not an antiequivalence:
 ()^ = _!(,)
 ^!((),) =
It should not be confused with the tautological interpretation of
-valued cosheaves on as $$-valued sheaves on the
*same* topos, an identification *reversing variance*, as
expressed by the canonical antiequivalence between the corresponding
categories -- an anti-isomorphism even (reflecting its tautological
nature):
 _!(,) ^!((),),
 (()^) .
In the latter formula, the basic topos remains the same in
both sides, it is the category of values that changes from to
the dual one $$, whereas in formula =
, it is the opposite. In terms of the tautological
formula (a particular case of formula
 p. ), the not-so-tautological formula
relating cosheaves and sheaves can be reformulated as a formula in
terms of sheaves only (due to our preference for sheaves rather than
cosheaves):
 ^!(,) ^!(,),
 () B_,
namely -valued sheaves on the topos can be interpreted as
sheaves on the dual topos with values in the dual category $$,
this interpretation *reversing variances*. In the homology and
cohomology formalism which is to follow, due to habits of long
standing, I prefer systematically to take as coefficients
*sheaves* rather than cosheaves -- hence rule out cosheaves in
favor of sheaves via . From this point of view the
relevant basic duality statement is rather than
.
On the *cosheaves* side, yesterday's diagram of
equivalences gives a fourfold description of cosheaves on the topos
 with values in an *abelian* category stable under
small direct limits. We could still enlarge this diagram, by including
in it a fifth category equivalent to the four others,
 [((A),), ]
the category of infinitely additive functors from the infinitely
additive envelope of $A$ into $M$ (cf. section p. for description of the category $(A)$). Rather than
writing down the larger diagram here, I'll write down the dual
enlarged one, for the dual topos and for various expressions
of the category of *sheaves* on this topos, with values in a
category stable this time under small inverse limits:
 @c@
 [commutative diagrams/every diagram,baseline=(E.base)]
 (A) at (0,1.2cm) ;
 (B) at (-3.2cm,0) ;
 (C) at (2.2cm,0) $(B,)$;
 (D) at (-3.2cm,-1.2cm) $((B),)$;
 (E) at (1.5cm,-1.2cm) $((B),)$;
 (A) edge node $$ (C)
 (B) edge node $$ (A)
 (B) edge node[swap] $$ (D)
 (D) edge node $$ (E)
 (E) edge node $$ (C);
where $$ denotes the category of ``infinitely
multiplicative'' functors from one additive category stable under
infinite products to another. Recalling for the extreme right term of
 that $B=A$, we see that this term is
*identical* to the corresponding term in the diagram (even the
enlarged one) -- hence, if is stable under
both types of limits, the ten categories occurring altogether in the
two diagrams are mutually equivalent (as a matter of fact, there are
nine only which are mutually different). It may be noted that there is
still another pair of corresponding terms in the two diagrams for
which the equivalence between them may be viewed as tautological,
 [((A),) ((B),), ]
due to the tautological equivalence of categories
 [(B) (B) = (A). ]
As emphasized in yesterday's notes, the canonical pairing (deduced
from by taking $=$)
 (F,G) F*_ G,
deserves special attention, giving rise to an equivalence between each
of the mutually dual abelian topoi , with the
category of abelian cosheaves on the other
 _!(,),
 _!(,)
(cf. and page
). It should be kept in mind that besides this duality
pairing between two abelian topoi, there is important
extra structure in this abelianized duality context,
embodied by the *tensor product structure* on both abelian topoi
 and , as contemplated in section
, in a somewhat more general context. Corresponding
to this extra structure on say, we saw that this category of
abelian sheaves ``operates'' covariantly (by an operation denoted by
$_$ or simply $$) on any category of -valued
cosheaves on , and contravariantly (by an operation denoted by
$_$ or simply $$, if no confusion may arise) on any
category of -valued sheaves on , where , are
additive categories, stable under small direct resp. inverse
limits. The latter operation (cf. page )
 (L,K) _(L,K) : ()
involving sheaves, will be used in the sequel ``tel
quel'', its
definition is of a tautological character, independent of duality. As
for the former operation involving cosheaves, we may view it via the
duality relation as an operation of on
-valued *sheaves* on the dual abelian topos , and
this operation will be denoted by the same symbol $_$:
 (L,M') L_ M' :
 .
Replacing $A$ by $B$ in , we get an operation of
 (M,L') M _ L' :
 .
Whenever convenient, we'll allow ourselves to write $L' M$
instead of $M L'$ (which doesn't seem to lead to any trouble),
and will henceforth (unless special need should arise) drop the
subscripts $$.
Thus, for a given category $$ of -valued sheaves on
, there is a twofold operation on this category, namely
 itself operates (the operation defined by $L$ in
depending contravariantly on $L$) as well as the dual abelian topos
 (the operation defined by $L'$ in depending
covariantly on $L'$), being any additive category stable under
small inverse and direct limits (in order to ensure existence of both
types of operations). I would like to dwell a little more on this
twofold structure, as I don't feel to have understood it thoroughly
yet. It is this second operation mainly which hasn't become really
familiar yet, still less its relationship to the first, more
familiar operation is understood. I'll have to play around
a little more with it for being really at ease. It's worth the while,
as the $$ and corresponding $$ operation is the key operation
for expressing cohomology of (with coefficients in $K$), where the
$$ and corresponding $*$ operation is the key for expressing
homology of (with coefficients in $M$, where $K$ and $M$ are
the sheaves occurring in and
respectively).
A typical special case is the one when $A$ is the final category,
hence $B=A$ and $ $, in which case
 and are the two familiar exterior
operations of on any additive category stable under the two
types of small limits
 [ (L,X) _(L,X): , ]
 [ (X,L) X_ L:, ]
each one of these two operations being deducible from the other by the
usual device of replacing by the dual category
$$. When $=$, these are just the usual internal
$=$ and tensor product operations. This very particular case
shows at once that we shouldn't expect in general the operations
$_(L,-)$ of and $- * L'$ of upon
 to commute up to isomorphism -- we shouldn't expect, for a
given $L$ in or a given $L'$ in the commutation
relation to hold, except when this object is ``projective of finite
presentation'', i.e., is a direct factor of an object of $(A)$
resp. of $(B)(A)$. Another fact becoming evident by
this particular case, is that whereas it is true that in the
equivalence
 [ _!(,) ]
a projective object $L'$ in gives rise to a functor
$$ which is *exact* (besides commuting to small
direct limits) -- and even to a functor commuting to small inverse
limits if $L'$ is ultraprojective, i.e., projective and of finite
presentation -- the converse to this (as contemplated on page
) does *not* hold true. Indeed, in the particular case
$A=_0$, when $L'$ is just an object in , the exactness
property envisioned, i.e, exactness of the functor $M
M_ L'$ from to itself, only means that $L'$ is a
*flat* $$-module (i.e., torsion-free), which does *not*
imply that it is projective (i.e., free).
The feeling I had earlier today, that the familiar looking
operation $(L,K)$ of abelian sheaves on
upon -valued ones ( an additive category stable under
small inverse limits) was well-understood, whereas the less familiar
one $M*L'$ in was not, turns out to be mistaken. In
computational terms, and writing $F$ for $K$ in and
$M$ in , the three basic data
 [
 ]
should surely be interpreted as just functor
 F:A,
 L:A,
 L':B=A,
and the practical question of ``computing'' $(L,F)$ or $F
L'$ thus amounts to describing, directly in terms of these data, the
corresponding objects in as again a functor
 [(L,F) F L':A. ]
It would seem that neither of the two can be expressed in simplistic
computational terms, via the data . I feel I have to
come to terms with this fact and get as close as I can to an explicit
expression of both. The point I want to make first, is that this
question of expressing $(L,F)$, or of expressing the operation
$F L'$, is essentially the same, via replacement of by
$$, and mere interchange of $A$ and $B$. More accurately,
passing from $F$ to the corresponding functor $F$ between the dual
categories, we may view the data as being functors
 F:B,
 L':B,
 L:A i.e., a set of data like , with $(A,)$ replaced
by the dual pair $(B,)$. This being understood, we have the
tautological isomorphisms
 (L,F) F L & (F L') (L',F) &
where the first members involve operations relative to the pair
$(A,)$, the second members operations relative to the dual pair
$(B,)$. This makes very clear, it seems to me, that the
operations $$ and $$ may
be viewed as the same type of operation, simply viewed with two
different pairs of spectacles -- one being $(A,)$, the other the
dual pair $(B,)$. Thus, if we got a good understanding of one of
the two operations, embodied by a comprehensive
formulaire for it, by just
dualizing we should get just as good a formulaire and corresponding
comprehension for the dual operation.
Now, it is clear indeed that it is the operations
 which is closer to my experience, it
makes sense however, independently of any duality statements, in the
vastly more general context of topoi (or even only pseudotopoi
satisfying some mild extra conditions, cf. section
) instead of just , provided we make on
the mild extra assumption of being a pseudotopos, needed in this more
general context in order to ensure equivalence between the category
$_$ of -valued sheaves, and the category
 (compare p. ). What I should do then is, first to write down a basic
``formulaire'' for the $$ operation in this general and familiar
context, then see how it can be used for clarifying the computational
puzzle raised on the previous page, in the case of the $$
operation, and finally dualize the formulaire and computational
insight, for getting a hold on the dual operation $$.
We'll need too the $$ operation (non-bold-face) of
 p. (L,F) (L,F) : _
with values in , not $_$, where $(L,F)$ denotes the
value on $L$ of the functor
 [ F : ]
defined by $F$, $F$ being viewed for the time being as an object in
:
 F:.
(In case $=$, we get the description of
$F$ by taking the restriction of to the subcategory
$A$ of .)
In the following formulaire, $L$, $L'$ are objects in $$,
$F$ is an object in $_$, where is an additive
category stable under small inverse limits, which moreover is assumed
to be a pseudotopos (i.e., admits a small set of objects generating
with respect to monomorphisms, and is stable under small direct
limits) in case the topos is not equivalent to a category
. We denote by
 [X^(X), ]
the abelianization functor, which in the case $=$ is just
``componentwise abelianization'', i.e.,
 [^(X)(a)=^(X(a)) ]
We recall that the constant sheaf $_$ on with value
$$ can be also described as
 _=^(e),
where $e$ is the final object of , and that the *sections*
functor on is defined as
 _(F) F(e);
in case $=$, this can equally be interpreted as the inverse
limit functor for the functor $A$ defined by $F$:
 _(F) _A F(a).
We are now ready to give a basic formulaire for the operations $$
and $$, and their relations to the abelianization functor and to
the sections functor (i.e., to inverse limits, in case $=$).
 1.1
 @r@rl@
 3ex. &
 @r@
 a')
 &
 @l@
 (^(X),F) F(X) (^(X),F) (Y F(X Y):)
 3ex. &
 @r@
 b')
 &
 @l@
 (L',(L,F)) (L' L,F) (L',(L,F)) (L' L,F)
 3ex. &
 @r@
 c) c')
 &
 @l@
 (_,F)_(F) (_,F) F
 & & (L,F)_(L,F) 6ex. &
 @r@
 $$ e') $$
 &
 @l@
 The functor $L(L,F):$ commutes to small inverse limits Similar statement as e) for $L(L,F):_$.
 .
**Comments on the formulaire I have
limited myself to chose canonical isomorphisms
( to ) and exactness
properties ( and )
which seem to me the most relevant for what follows. Other exactness
and variance properties are commutation of the functors
 [F(L,F):_
F(L,F):__ ]
to small inverse limits, and compatibility of formation of $(L,F)$
and $(L,F)$ with functors
 [u:' ]
commuting to small inverse limits. As for formulæ for varying topos
, corresponding to a morphism of topoi, we'll come back upon this
in a later section, in relation with the homology and cohomology
invariants of maps in . Also, I am completely disregarding here
compatibilities between canonical isomorphisms (surely the reader
won't complain about this). All this as far as omissions are
concerned.
As for the formulas included in , the
three basic ones, including all others in a more or less formal way,
are the circled ones ,
 and . The properties
 and jointly can be
viewed as the characterization up to canonical isomorphism, for fixed
$F$, of the operation $(L,F)$, i.e., of the functor
 [ F: L(L,F): , ]
factoring the functor
 [F: ]
via the abelianization functor $_A:X ^(X)$. In terms of
a), the formula b) can be viewed as essentially the definition of
$(L,F)$ via $(-,F)$, more specifically we get
 (L,F)(X) (^(X),(L,F))
 (^(X) L, F).
Taking $L=^(X)$ and using
 [^(X) ^(Y) ^(X Y) ]
( page ), gives
, whereas follows
via applied to both members, from associativity of the
operation $$. Formula is the
particular case of for $X=e$, in the same way
 follows from
. Formula follows
from , and the
 [_ L L. ]
The exactness property is equivalent to the
similar exactness statement for the functors
 [L(L,F)(X)(^(X) L,F), ]
for $X$ in , and thus reduces to with
$L$ replaced by .
I would like now to come back to the question of ``computation'' of
$(L,F)$ and $(L,F)$. We may for this end assume to be
described by a *site* $A$ -- which, in case the ``topology'' on
$A$ defining the site structure is the chaotic one, brings us back to
the particular case $=$ we are mainly interested in at
present. Accordingly, we'll consider the objects $F$ in $_$
as being functors
 F:A
satisfying the standard exactness properties for sheaves (with respect
to the given site structure on $A$). In terms of ,
this is just the composition of the functor with the
canonical functor
 A=A^,
associating to an object $a$ in $A$ the presheaf represented by it, in
the most common case when this presheaf is a sheaf for any
choice of $a$, otherwise we take the sheaf associated to it. In the
first case (which we may reduce to if we prefer, by suitable choice of
the site $A$ for given topos ) the functor is
fully faithful and moreover and embedding, therefore, we'll identify
an object $a$ in $A$ with the corresponding object in . Thus, the
description of $$ in terms of $$ may be
interpreted, from this point of view, as a formula with $X=a$ in $A$,
i.e., as describing the sheaf $(L,F)$ as a functor on
$A$. Accordingly, the question of describing the sheaf $(L,F)$
is reduced to the question of describing the objects $(L',F)$ in
, for $L'=^(X) L$. Thus, the main question here is to
give a ``computational'' description of the object $(L,F)$ in
, for $L$ in $$ and $F$ in $_$, i.e., $F$
and $L$ being sheaves on $A$
 F:A,
 L:A.
The rule of the game here is to do so, using just
 in case of $X=a$ in $A$, and the exactness
property .
It seems most convenient here to introduce again the additive envelope
$(A)$ of the category $A$, which we'll assume to be small in what
follows, and the canonical additive functor
 :(A),
extending the functor
 [a^(a):A. ]
For a given $F$ , it follows from formula
 that the composition
 [ F:(A)
 ]
is just the canonical extension $(F)$ of $F$ to $(A)$,
whose value on the general object
 [x = _i I _A(a_i)
 ]
of $(A)$ (where $_A(a)=^(a)$ as an object in
$(A)$) is just
 (F)(x)=_i IF(a_i).
Now, it is easily checked that for any object $L$ in $$,
i.e., any sheaf $L:A$, we have a canonical isomorphism in
 L _$(x,u)$ in $(A)_/L$ (x)
(compare with the similar isomorphism on page ). Using
, we deduce from this the
expression
 (L,F)= F(L) _$(x,u)$ in
 $(A)_/L$ (F)(x),
which in an evident way is functorial in $L$ for variable $L$.
This is about the best which can be done in general, it seems to me,
by way of ``computational'' expression of $(L,F)$ in terms of $F$
and $L$ given as in . Of course, the symbol
$(A)_/L$ is relative to the canonical functor
$$ , which is a full embedding in
case the site structure on $A$ is the chaotic one, i.e.,
$=$. In computational terms, this category is rather
explicit, an object of the category is just a pair
 [(x,u)=((a_i)_i I, (u_i)_i I) ]
where $I$ is a finite indexing set, $(a_i)_i I$ a family of
objects of $A$, and for $i$ in $I$, $u_i$ is an element of $L(a_i)$ --
I'll leave to the reader the description of maps between such
objects. The value of $(F)(x)$ is given by
above.
 The expression of $(L,F)= F(L)$
 makes sense, provided only the additive category is stable
 under small inverse limits, without having to assume that be
 a pseudotopos. This makes us suspect that the functor
 [ :
 ^!(,)_ ]
 is an equivalence ( p. ) without this
 extra assumption, provided is an actual topos (not only a
 pseudotopos as in loc. cit.). Indeed, we get a reasonable candidate
 for a quasi-inverse functor
 [F
 F:_^!(,). ]
 The only point still to check, with defining
 $ F$ for given $F$ in $_$, is that we get a
 functorial isomorphism
 [ F(^(a)) F(a) ]
 for $a$ in $A$. In case $=$, this follows from the fact
 that is fully faithful, hence $(A)_/L$ for
 $L=^(a)$ admits a final object -- hence the limit
 is the value of $(F)$ on the latter, namely
 $F(a)$.
I feel the little program on the $$ and $$ operations, as
contemplated on page , is by now completed; all we've got
to do still is to dualize to get corresponding results for $*$ and
$$. It's just a matter of essentially copying the formulaire
, which I'll do for the sake of getting
more familiar with the more unusual operations $*$ and $$. Now
of course, we'll have to restrict to the case $=$, and use
the interpretation of the data $F$, $L'$ as functors
on $A$ and on $A$ with values in and respectively,
where now is an additive category stables under small
*direct* limits. By duality, the ``sections'' or ``inverse
limits'' functor $_A$ (or ``cointegration'') is
replaced by the direct limit functor $_A$ (or
``integration''). With this in mind, we get the following
transcription of :
 1.15
 @r@rl@
 3.2ex. &
 @r@
 a) a')
 &
 @l@
 F*^(b) F(b) F^(b)(a F(a b)
 _$(x,)$ in $ Aa
 b$ F(x))
 3.2ex. &
 @r@
 b) b')
 &
 @l@
 3.2ex. &
 @r@
 c) c')
 &
 @l@
 F*_ _A F & &F*L' _A F L' 6.2ex. &
 @r@
 e) $$ e') $$
 &
 @l@
 The functor $$ commutes to small direct limits Similar statement as e) for $$.
 .
**Comments.** This formulaire doesn't look wholly
symmetric to , due to the fact that we gave
 in a somewhat more general context than topoi of the
type only. This accounts for the letter $X$ or $Y$ in
 (designating there an arbitrary object of )
being replaced by a small letter $a$ or $b$ (designating objects in
$A$), which allows the dualization to be done. A slight trouble then
occurs when $A$ is not stable under binary products $a b$, these
products are only in not in $A$, which accounts for the
slightly more complicated formula of
 in comparison to ,
whose more explicit form, in the present context of data as in
, would be
 (^(a),F)(b F(a
 b)_$(x,)$ in $A_/a b$
 F(x)).
Accordingly, the symbol $a b$ (``sum'') in
 denotes the element $(a
b)$ of $()$ and can be identified with the *sum* of
$a$ and $b$ in the category $A$ whenever the sum exists in
$A$. Accordingly, the category $ Aa b$, dual to
$B_/a b$, can be described as
 Aa b=
 [t]@l@
 category of all triples $(x,u,v)$, with $x$ in $A$ and $u:a x$, $v:b x$ maps in $A$,
the maps in this category from $(x,u,v)$ to $(x',u',v')$ being just
maps $x x'$ ``compatible'' with the pairs $=(u,v)$ and
$'=(u',v')$ in the obvious way.
 1)
 An interesting particular case (although admittedly a little strange
 looking in our modelizing context!) is the one when $A$ is an
 additive category, hence stable under both binary sum and product
 operation, the two operations being canonically isomorphic, and
 written as $a b$. In this case, comparison of
 and shows that for a given
 object $a$ in $A$, hence $a$ in $B$, the operation
 $(^(a),-)$ on is canonically isomorphic to the
 operation $-^(a)$. This immediately extends to a
 canonical isomorphism
 (L,F) F L
 where we have denoted by
 L L: (A) (A)=(B)
 the canonical antiequivalence between $(A)$ and $(B)$. In
 case $A$ is the final category, namely an additive category reduced
 to the zero object, and if we take moreover $=$,
 is the familiar formula of linear algebra, valid
 when $L$ is a free $$-module of finite type. It should be noted
 that $A$ being stable under binary products, it follows that
 $(A)$ is stable under tensor products, and similarly for
 $(B)$, and that the equivalence is compatible
 with tensor products. The relation is about the
 only relationship I could think of between the two types of
 operations upon a given category .
 2) There are still two other, more trivial operations on a
 category , of a similar nature to the two operations $$
 and $*$ considered so far. The more familiar one is componentwise
 tensor product
 (L,F) L F: ,
 defined by
 [L F ,(a) = L(a) F(a), ]
 where the second member denotes external tensor product of the
 abelian group $L(a)$ with the object $F(a)$ of (defined when
 is additive and stable under small direct limits). The
 other, deduced from by duality
 (L',F)(L',F) :
 is defined when the additive category is stable under small
 inverse limits, and can be equally described as taking external
 $$'s componentwise
 [(L',F)(a) = (L'(a),F(a)). ]
 These operations make sense too when is replaced by an
 arbitrary topos , being replaced by the category of
 abelian cosheaves on . It doesn't seem worthwhile here to dwell
 on them, as they don't seem to be so relevant for the homology and
 cohomology formalism we want to develop in the next sections. I like
 to point out, though, that in the cohomology formalism of ringed
 topoi the tensor product operation and the derived
 operation $$ on the relevant derived
 categories $_$ play an important role, and it is likely
 therefore that in a more extensive development of the homology and
 cohomology formalism within the context of topoi and maps in
 , the same will hold for the dual operation
 too.
 The reader who may feel confused by the manifold use of the symbol
 $$ should notice that there is no possibility of confusion
 reasonably between and (p. ), as the argument $L'$ in is in
 , whereas the argument $L$ in is in an
 altogether different category . In the case when $A$ is the
 final category say, hence $A=B$, and a confusion might arise, the
 two operations turn out to be actually the same (up to canonical
 isomorphism). A similar remark applies to the fear of confusion
 between the kindred operations $$ and $$. I daresay I
 devoted a considerable amount of attention on terminology and
 notation around the abelianization story -- and it does seem that a
 pretty coherent formalism is emerging indeed.
Review (4): Case of
 general ground ring k.
subsection
 F)Extension of ground ring from Z to k (k-linearization).
**subsec:107.F**F) Extension of ground ring
 from $$ to $k$ ($k$-linearization).
I would like still to make a quick review of the main facts and
formulas of the last two sections, replacing throughout the ground
ring $$ by an arbitrary *commutative* ring $k$, and additive
categories and additive functors between these, by
$k$-additive categories and $k$-additive functors. This will allow us
to check that the conceptual and notational set-up we got so far
extends smoothly to $k$-linearization.
Let's recall that a *$k$-additive category*
is an additive category endowed with the extra structure given by a
homomorphism of commutative rings
 k(_),
where the second member denotes the (commutative) ring of all
endomorphisms of the identity functor of to itself. Defining
accordingly the notion of *$k$-additive functor* between two
$k$-additive categories $$, $'$, we'll denote by
 _k(,')(,')
the full subcategory of $(,')$ made up with such
functors. Thus, we get a canonical fully faithful inclusion
 _k(,') _(,')
 (,').
Wed defined accordingly the categories $_k!$, $_k^!$ as
full subcategories of , and the category
 [_k(,;) (,;) ]
the full subcategory of $(,)$ made up with
*$k$-bilinear* functors, namely functors $k$-additive in each
argument (in case $k=$, this is the
category denoted previously by $$), and similarly for the
notations $_k!!$ and $_k^!!$.
It should be noted that for a given additive category , there is
a ``best'' choice for endowed it with a $k$-linear structure, in such
a way that any $k'$-linear structure just corresponds to ``ground ring
restriction'' with respect to suitable (well-defined) ring
homomorphism
 [k' k; ]
we just take the ``tautological'' linear structure with
 [k=(_), ]
and the identity.
If $A$ is any small category, we'll denote by
 = A_k (A,)
the category of objects in endowed with a structure of
$k$-module, i.e., the category of presheaves on $A$ with values in the
category of $k$-modules (in the given basic universe
). This is of course a $k$-additive category, which for $k=$
reduces to the category of additive presheaves on $A$:
 [ A_ . ]
We have, for a homomorphism of commutative rings
 [k k', ]
a corresponding functor between additive topoi
 A_k',
 F F_k k' = (a F(a)_k k'),
by which we may interpret if we wish, in a rather evident way the
$k'$-linear topos $A_k'$ as deduced from the $k$-linear one
 by ``ground ring extension'' $k k'$, namely as the
solution of a $2$-universal problem with respect to categories
$_k!(,)$, where is a $k'$-additive category
stable under small direct limits. The $k$-abelianization functor
 , X k^(X)( ; (a
 k^(X(a))))
or $_,k$, is defined as the composition
 [ A_ = , ]
where the first functor is the familiar abelianization
$X ^(X)$, and the second is ground ring extension for
$ k$. If is any $k$-additive category stable under small
direct limits, gives rise to a functor which is an
equivalence of categories $F(X F(k^(X)))$
 _k!(,)_!(,) ( ;
 (A,)),
where the second equivalence is the familiar one of prop. (p. ), independent of any abelian
assumptions. Dually, we get an equivalence
 _k^!((),) ((),)
 ( ; (A,)),
where is any $k$-additive category stable under small inverse
limits. From and replacing in
 $A$ by the dual category $B=A$, and assuming the
$k$-additive category is stable under both types of small
limits, we get the duality equivalence
 _k!(,) _k^!(,) ( ;
 (A,)).
This may be viewed as giving two alternative descriptions, by the two
members of , of the category
 [ = (B=A,) ]
of -valued presheaves on $B$ (defined without any use of the
$k$-additive structure of ). The left-hand side interpretation
, via -valued $k$-additive cosheaves
on the $k$-additive topos , gives rise to the operations $*_k$
and $_k$ of upon (operations previously denoted
by $*$ and $$ when $k=$ and no confusion would arise from
dropping subscripts), and similarly the interpretation by right-hand
side of , via -valued $k$-additive sheaves on
the $k$-additive topos , gives rise to the operations $_k$
and $_k$ of upon . Replacing in this comment $A$
by $B$, hence by , namely in terms of operations upon the
category of -valued sheaves on the topos (or -valued
presheaves on $A$), we get the mutually dual pair of operations
 (F,L')& F*_kL' : , (F,L')& F_kL' :
 (L,F)& _k(L,F) : , (L,F)& _k(L,F) : .
The operations are ruled by formulaire
 (with subscripts $k$ added), whereas the operations
 are ruled by formulaire with
subscripts (see moreover for the latter comments on page ,
and formula for ; they
are valid provided the additive category is stable under small direct
resp. inverse limits. Moreover, we get a ``computational'' expression
of $_k(L,F)$ by a formula extending which we'll
still have to write down, and correspondingly for $F*_kL'$ (by a dual
formula, which we forgot to include in the previous section). To do
so, we have to introduce still
 _k(A),
the $k$-additive envelope of $A$, which may be described (beside by
the familiar $2$-universal property in the context of $k$-additive
categories and functors from $A$ into these) as the full subcategory
of generated by finite sums of objects of the type $k^(a)$
with $a$ in $A$ -- i.e., the general object of $_k(A)$ may be
 [_i Ik^(a_i), ]
where $(a_i)_i I$ is any finite family of objects of $A$. When
the finiteness condition on $I$ is dropped, we get a larger full
subcategory
 _k(A),
which may also be interpreted as ``the'' solution of the $2$-universal
problem of sending $A$ into categories which are $k$-additive and
moreover infinitely additive, i.e., stable under small direct
sums. Enlarging the subcategories and
 of by adjoining all objects of
 isomorphic to direct factors of objects in the
considered subcategory, we get to (strictly) full subcategories of
 containing the latter, which may be interpreted as being just
the subcategory $()$ of *projective* objects of
 when starting with , and as the subcategory
$()$ of *ultraprojective* objects, namely objects
projective and of finite presentation, when starting with
. These may be equally interpreted as the

## Abstract

Karoubi envelops of the categories and
, deduced from these formally by adjoining images
(=coimages) of projectors (or equivalently, as $2$-universal solutions
of the $2$-universal problem of sending the given category
 or into ``karoubian
categories'', namely categories stable under images (=coimages) of
projectors, with maps between these being functors commuting to those
images or coimages of projectors):

 ()(_k(A)),
 ()(_k(A)).

Accordingly, these two categories may be equally described, directly
in terms of $A$, as the solutions of the two $2$-universal problems,
obtained from mapping $A$ into $k$-additive karoubian categories,
which in the first case (corresponding to $()$) are
moreover assume infinitely additive.

To sum up the situation, we get in a diagram of four
remarkable full subcategories , ,
, which may be interpreted (as well as
itself) as the solutions of five corresponding ``$k$-additive''
$2$-universal problems, in terms of sending $A$ into $k$-additive
categories satisfying suitable extra exactness assumptions (namely
being karoubian for the two categories in , being
infinitely additive for the two categories $_k(A)$ and its
Karoubi envelope $()$, and being stable for small direct
limits in case of ). Including equally the non-additive
categories $A$ and and the functors $A_k(A)$,
$$, we get a seven term diagram of canonical functors
between categories of presheaves upon $A$:

 @c@
 [baseline=(O.base),sep=small]
 A & & _k(A) &
 ()_k(A) & _k(A) &
 ()_k(A) & & & |[alias=O]|
 ,
 .

where the five categories in the two intermediate lines are
$k$-additive as well as all functors between them in the diagram,
which are moreover fully faithful. For any $k$-additive
category stable under small direct limits, taking cosheaves on
 with values in , and their restrictions to the six other
categories in the diagram , we get a transposed
seven term diagram as follows, part of which reduces to the four term
diagram (p. ) in case $k=$:

 @c@
 [baseline=(O.base),sep=small]
 _!(,) & & _k!(,) &
 _k((),)
 &
 _k(_k(A),) & _k((),) &
 _k(_k(A),) & & |[alias=O]| (A,)
 ,
 .

where the meaning of the symbols used (such as index $k$, suffixes
``add'' or ``addinf'' and ``kar'') for qualifying $$ and denoting
various full subcategories of $$ categories, is clear from the
explanations given previously. Replacing $A$ by $B$ and
$_!(,)$ by , we get a diagram
``dual'' to (containing the five-term diagram
 (p. ) in case $k=$), which we'll not
write out here, valid for any $k$-additive category stable
under small inverse limits. When is a $k$-additive category
stable under both types of small limits, then the last term of the
diagram is equal to the last term of the dual one,
hence a system of fourteen mutually equivalent categories (compare p. , when we considered ten among them only!), expressing as
many ways for interpreting the notion of an -valued copresheaf on
$A$, i.e., an object of $(A,)$ (which is one among the
fourteen).

Let's comment a little on the significance of the various five
$k$-additive categories appearing in . The largest
one is there precisely as the all-encompassing category of
$k$-additive presheaves, where to carry through all kinds of
$k$-linear constructions between presheaves on $A$. The significance
of the (second largest) subcategory $()$, made up with all
projective objects of , comes mainly from homological algebra
and emphasis upon replacing objects of by projective
resolutions; these are chain complexes in $()$, which may
be viewed as being defined (by any given object in ) ``up to
chain homotopy''. More sweepingly still, we get from general
principles the canonical equivalence of categories

 ^-() K^-(()),

where designates the ``derived category bounded from
above'' of a given *abelian* category (defined in
terms of differential operators with degree $+1$, and
quasi-isomorphisms between complexes with degrees bounded from above),
whereas $ K^-$ designates localization of the category of
differential complexes with degrees bounded from above of a given
*additive* category, localization being taken with respect to
homotopisms.

As any object of $()$ is a direct factor of an object in
$_k(A)$, and hence, any object in is isomorphic to a
quotient of an object in $_k(A)$, it follows again from general
principles that the categories in are equally
equivalent to $ K^-(_k(A))$, hence

 ^-() K^-(())
 K^-(_k(A)).

The advantage of $_k(A)$ over $()$ is that its
objects, and maps between objects, are more readily described in
computational terms, just working with small direct sums of objects of
the type $k^(a)$ (with $a$ in $A$), and corresponding matrices, with
entries in free $k$-modules $k^((a,b))$. Thus, if we call
*cointegrator* (with coefficients in $k$) *for* $A$ any
projective resolution of the constant presheaf $k_A$ with value $k$,
and denote such object by $L_k^A$, we may view $L_k^A$ as an object
determined up to unique isomorphism, either in $
K^-(())$, or in $ K^-(_k(A))$ -- and it is
the latter interpretation which looks the most convenient. Objects in
the first category, namely complexes with degrees bounded from above
and projective components, which happen to be in the first (i.e.,
components are in $_k(A)$, i.e., are direct sums of objects of
the type $k^(a)$) may be called ``*quasi-special*'' (extending
the terminology previously used for cointegrators and integrators, in
case $k=$). We'll call them *special* if the components are
even in $_k(A)$. The category $_k(A)$ and its Karoubi envelope
$()$ may be viewed both as embodying *finiteness
 conditions*, and similarly for the two corresponding $ K^-$
categories, which are of course equivalent:

 K^-(()) K^-(_k(A)),

and presumably the canonical functor from to
 is fully faithful, under suitable coherence
conditions at any rate

Review (5): Homology and
 cohomology (absolute
 case).
Since last Monday, namely for about one week, I have been mainly taken
by a rather dense sequence of encounters and events, the center of
which has been the unexpected news of my granddaughter Ella's death at
the age of nine, by a so-called health accident. I resumed some
mathematical pondering last night. Today, I got a short letter from
Ronnie Brown, mainly with the announcement of the loss of his son
Gabriel, twenty years old, which occurred about the same time by a
climbing accident. It is a good thing that Ronnie felt like telling me
in a few words about this, while we have never yet seen each other and
our letters so far have been restricted to mathematics, with maybe
sometimes some personal comments about his or my own involvement in
mathematics. It is through these, surely, that a mutual sympathy has
come into being, not merely motivated by a common interest in
mathematics -- and this sympathy I feel has been the main force giving
life to our correspondence while mathematically speaking more than
once it has been rather a ``dialogue de
sourds''. (This is due mainly to
my illiteracy homotopy in theory, and to my reluctance to get really
involved in any ``technical'' matters, until I am really forced to by
what I am just doing.)

I want now to go on with the overall review on ``abelianization'' and
its relation to the homology and cohomology formalism for small
categories, serving as models for homotopy types.

### Homology and cohomology (absolute case).

My aim is to give a perfectly dual treatment of cohomology and
homology, which is one main reason why I have to take as coefficients
for both, not merely usual abelian presheaves on a given small
category $A$, or sheaves of $k$-modules for a given ring $k$, but more
generally sheaves with values in any abelian category , stable
under small direct or inverse limits (according as to whether we are
interesting in taking homology, or cohomology invariants). It will
then turn out that homology of $A$ for -valued presheaves (or
complexes of such) is ``the same'' as cohomology of the dual category
$B$, with coefficients in the corresponding $$-valued ones.

As I am a lot more familiar with cohomology, it is by this I'll begin
again. Here, as in the case of an arbitrary topos , the
cohomology invariants $ H^i(,F)$ with values in an abelian
sheaf $F$ may be viewed as being just the invariants
 in the category of all abelian sheaves, where
$_$ is the constant sheaf on with value $$. The
similar fact holds when $F$ is any sheaf of modules over a sheaf of
rings $_$ on , with $_$ being replaced by
$_$ in the interpretation above:
 [ H^i(,F) ^i__(_, F), ]
which is often quite useful in the cohomology formalism. We are going
to restrict here to the case of a constant sheaf of rings, defined by
a fixed commutative ring $k$, which will allow us to play around as
announced with the duality relation between $A$ and $B=A$, provided
moreover we take more general coefficients still, namely (pre)sheaves
with value in a given $k$-additive category stable under the
relevant limits. (Presumably, the case of a locally constant
commutative sheaf of rings could be dealt with too, but we'll not dive
into this here!) Another important (and by now familiar?) conceptual
point is that, rather than the 's which give only partial
information, we are interested in the object they come from (as the
``cohomology objects''), namely the objects $
R_(L,F)$ in a suitable derived category. In the present
case when is the topos associated to the small category $A$,
hence the category of -modules has sufficiently many projective
(namely direct sums of sheaves of the type $_^(a)$ with
$a$ in $A$), the $ R_(L,F)$ may be computed, taking a
projective resolution $L_$ of $L$, by the formula
 [ R_(L,F) _^(L_,F) ]
(an isomorphism in say), and similarly when replacing $L$
and $F$ by arguments $L_$ and $F^$ in and
of the category of -modules. As a result, we get a pairing,
computable here using projective resolutions of the argument
$L_$:

 (L_,F^)
 R_(L_,F^) : ^-()^+()
 ^+,

where $k$ is a commutative ring and is endowed with a
structure of $k$-algebra. Using $_$ and its total derived
functor, we get likewise

 (L_,F^)
 R_(L_,F^) : ^-()^+()
 ^+(),

with
 [ R_(L_,F^)
_^(_,F^), ]
where $_$ is a projective resolution of $L_$, and
 stands for the simple complex associated to
the double complex obtained by taking $$'s
componentwise (and we have the similar formula of course for the
$$'s and $ R$'s non-bold-faced).

Taking $L_=$ (or any resolution of ), the $
R$ invariant reduces to the total derived
functor $ R$ of the sections functor

 R_(,F^) R_(F^)

(whereas $ R_(,F^) F^$ of
course), which in turn allows to give the following familiar
expression of $ R$ in terms of $ R$:

 R_(L_,F^)
 R_( R_(L_,F^)),

coming from the similar isomorphism
$___$. All this is standard
cohomology formalism, valid on an arbitrary ringed topos
$(,)$, except for the possibility of computing $$ and
$$ by taking *projective resolutions of the first argument*
(rather than injective ones of the second), which is special to the
case when $=$, to which we'll now restrict.

Let now $A$ be a fixed small category, $k$ a fixed commutative ring,
 a $k$-additive category, stable under small inverse limits. We
want to define a total derived functor of the functor

 (L,F) _k(L,F): ,

which should be a functor

 (L_,F^) _k(L_,F^) :
 ^-() ^+() ^+(),

and similarly

 (L_,F^)_k(L_,F^) :
 ^-() ^+() ^+().

For this, in order for to be defined, we better assume
 to be an *abelian* category, hence is abelian
too. Of course, we'll write

 _k^i(L_,F^) &=
 H^i(_k(L_,F^)), _k^i(L_,F^) &=
 H^i(_k(L_,F^)),

these global and local may be viewed as ``external''
's, as contrarily to the familiar case, the components of the
two arguments $L_$ and $K^$ are not in the same category
-- just as the $_k$ in and the corresponding

 _k:

has arguments in the two different categories and .

As we don't know about the existence of enough injective
in , the only way for defining the pairings ,
 is now by using projective resolutions of the first
argument, writing

 _k(L_,F^) &=
 _k^(_,F^), _k(L_,F^) &=
 _k^(_,F^)

where $_$ is a projective resolution of $L_$ in
. As the latter is defined up to chain homotopy, it follows that
for fixed $L_$ and $F^$, the second members of
 are defined up to chain homotopy, i.e., they may be
viewed as objects in $ K^+()$ and $ K^+()$
respectively. They are defined as such, even without assuming
to be abelian and hence and to be
defined. When we make this assumption, in order to check that the
formulæ do define pairings as in
and , we still have to check that for a
quasi-isomorphism
 [F^ (F') ]
in , the corresponding maps between $_k$ and $_k$ are
quasi-isomorphisms too. This will follow immediately, provided we
check that for fixed *projective* $L$ in and variable
$F$ in , the functors
 [F_k(L,F)
F_k(L,F) ]
from to and respectively are exact. Now,
this is clear for $_k$ when $L$ is of the type $k^(a)$, hence
$(L,F) F(a)$, hence it follows when $L$ is a small direct
sum of objects $k^(a_i)$, hence
 [_k(L,F) = _i F(a_i), ]
provided we make on the mild extra assumption that *a
 small direct product of epimorphisms is again an epimorphism*. As
any projective object of is a direct factor of a small direct
sum as above, the exactness result we want then follows, hence the
looked-for pairing . The same argument will hold for
$_k$, provided we check exactness of the functors
 [F _k(k^(a),F)=(b F(a b)). ]
Here it seems we get into trouble when $A$ is not stable under binary
products -- in this case there is little chance that the functor above
be exact, even when restricting to the case $=_k $,
hence $=$ and $L$, $F$ have values in the same category
(namely presheaves of $k$-modules). This may seem strange, as we know
(and recalled above) that in this standard case there is no problem
for defining a pairing $_k$. The
point here is that, whereas a reasonable $$ can be defined
indeed, it *cannot* be computed in terms of a projective
resolution of the first argument as in ; or
equivalently, that for projective $L$ it is not necessarily true that
 [_k^i(L,F)=0 ]
this in turn relates to the observation that, contrarily to what
happens for the notion of injective sheaves of modules (on an
arbitrary topos), it is not true that the property for a sheaf of
modules to be projective is stable under localization (even for
a constant sheaf of rings $k$ on a topos ). Indeed, the
localization of $k^(a)$ with respect to $A_/b$ (with $a$ and $b$
in $A$) is $k^(a')$ where $a'$ is $a b$ viewed as an object in
$A_/b$, and for any sheaf of $k$-modules $F$ on $A_/b$ we have
 [_A_/a^i(k^(a'),F) = H^i(A_/a'=a b,F), ]
which need not be zero for $i>0$. If it was, this would imply that
$a b$ is $k$-acyclic (rather, that its connected components
are), a rather strong property indeed when $a b$ is not in
$A$

Thus, when $A$ is not stable under binary products, it doesn't seem
that there exists a pairing as I expected, except
(possibly) when there are enough injectives in -- a case I do
not wish to examine for the time being, as I am mainly interested now
in a formalism using projective resolutions instead of injective
ones. Anyhow, for the purpose of subsuming the cohomology functor
$_A$ under the $_k$ formalism, by formula

 _A(F^) = _k(k_A,F^)
 _k^(L_^A,F^),

where

 L_^A k_A

is a projective resolution of $k_A$, it is the pairing $_k$ and
not $_k$ which is the relevant one. Let's recall that a
projective resolution is called a
*cointegrator* (for the category $A$, with coefficients in $k$),
as by formula it allows indeed to express
``cointegration'' of any -valued presheaf or complex of such
presheaves (with degrees bounded from below).

Thus, for the time being we just got the pairing $_k$ in
, and the corresponding functor

 F^ _A(F^) : ^+() ^+(),

and not the pairing $_k$ in , and
hence no formula (p. ) relating the two
-- which makes me feel a little silly! I'll have to come back upon
this later. At present, let's dualize what we got, assuming now that
 is a $k$-additive abelian category stable under small
*direct* limits, and such that *a small direct sum of
 monomorphisms in . We then get a
pairing

 (F_,L'_) F_ _k L'_ :
 ^-()^-() ^-(),

defined by the formula (dual to )

 F_ _k L'_ F_ *_k '_,

where in the second member $'_$ is a projective resolution
of $L_$ in ($B=A$ being of course the dual category
of $A$), and the $*_k$ denotes the simple complex associated to the
double complex obtained by applying $*_k$ componentwise. Using the
composite equivalence

 F_(F_): (^-())
 ^+(()) ^+(), we get the tautological duality isomorphism

 (F__k L'_) _k(L'_,
 (F_)),

where the expression $_k$ in the first member is relative to the
pair $(A,)$, whereas the expression $_k$ in the second is
relative to the dual pair $(B,)$. Symmetrically, we get

 (_k(L_,F^)) L_ _k
 (F_),

which is essentially the inverse isomorphism of ,
but for the pair $(B,)$ instead of $(A,)$.

We still should dualize the functor $_A$
(defined by ), which we do, recalling that
$_A$ is just the inverse limit functor $_A$,
which is dual to the direct limit functor $_A$, thus,
``integration'' of -valued presheaves is just (at least morally)
the total left derived functor of the latter, and may be denoted by

 L_A,

while using for $_A$ the equivalent notation, dual to

 R_A = _A.

I am not wholly happy, though, with the purely algebraic flavor of
these notations, not really suggestive of the manifold geometric
intuitions surrounding the familiar homology and
cohomology notations $ H_$ and $ H^$. This
flavor is at least partially preserved, it seems to me, in the
notation $_A$ (because of the geometric intuition tied with the
sections functor), whereas there is not yet a familiar geometric
notion of a ``cosections functor''. As we would like to have the
duality symmetry reflected as perfectly as possible in the notation, I
am going to use the notations

 ^(A,F^) &=
 R_A(F^)
 ;( ;=_A(F^))
 : ^+() _(A,F_) &=
 L_A(F_) : ^-().

 .

With these notations, the duality isomorphisms
(,) take the form (as announced):

 (^(A,F^)) &
 _(B,(F^)) (_(A,F_)) &
 ^(B,(F_)),

 .

where the first members are defined in terms of cohomology resp. homology invariants with respect to the pair $(A,)$ resp. $(A,)$, whereas the second members denote homology resp. cohomology invariants with respect to the dual pairs $(B,)$
resp. $(B,)$.

 This perfect symmetry, or rather essential identity, between
 ``homology'' or ``integration'' and ``cohomology'' or
 ``cointegration'', is obtained here at the price of working with
 presheaves with values in rather general abelian categories,
 subjected to some simple exactness properties. It should be
 remembered moreover that for the time being, has not
 been defined as the total right derived functor of the sections of
 inverse limits functor, therefore the notations
 and are somewhat misleading. To feel really at
 ease, we should still work out conditions that ensure that
 has enough injectives and that $_k$ can be defined also using
 such resolutions -- in which case we'll expect too to have a
 satisfactory formalism for the $_k$ functor.

Review (6): A further step in
 linearization: coalgebra structures
 P->PkP in
 (Cat).
I still did a little scratchwork last night, about the question of
existence of enough injectives or projectives in a category
 [ = (A,), ]
where is a $k$-additive abelian category. Introducing the
small $k$-additive category
 [P=_k(A), ]
and remembering the canonical equivalence
 [=(A,) _k(P,), ]
the question just stated may be viewed as a particular case of the
same question for a category of the type

 _k(P,),

where now $P$ is *any* small $k$-additive category. (Compare with
the reflections on pages , .) It is immediate
that in exist all types of (direct or inverse) limits
which exist in , and they are computed ``componentwise'' for each
argument $a$ in $P$ -- from this follows that if is abelian,
so is .

 Assume the $k$-additive category is stable under small
 direct limits, and is abelian, and that any object of is
 isomorphic to the quotient of a projective object. Then the same
 holds for . Assume moreover that any projective object $x$ of
 is $k$-flat, i.e., the functor
 [U U_k x : _k ]
 is exact, i.e., transform monomorphisms into monomorphisms. Then for
 any projective object $F$ in , the functor
 [L' F *_k L' : Q () ]
 is exact, i.e. (as it is known to commute to small direct
 limits), it transforms monomorphisms into monomorphisms.

 Here, the operation $*_k$ (similar to a tensor product) is defined
 as in the non-additive set-up (with , $Q$ being
 replaced by , ) reviewed in section , and
 follows from the canonical equivalence of categories

 _k!(Q, )

 (this is formula of page
 with $P,$ replaced by $Q,$). It should be
 noted that the assumptions made in prop. are the
 weakest possible for the conclusions to hold (for any $k$-additive
 small category $P$), as these conclusions, in case $P =$ final
 category, just reduce to the assumptions.

Here is the outline of a proof of prop. . Using only
stability of under small direct limits (besides
$k$-additivity) we define a canonical $k$-biadditive pairing

 P ,

 (L,x) L x
 (a L(a)_k x)

(NB I recall that $P$ is defined as
 [P = _(P,)_k(P,_k), ]
here we interpret an object of $P$ is a $k$-additive functor
 [L:P_k ;( ;) ]
The relevant fact here for objects of of the type $L_k
x$ is

 _(L_kx,F) & _(x,_k(L,F)) & _P(L, (x,F)),

where in the second term,
 [_k(L,F) ]
is defined in a way dual to $F*_k L'$ (cf. comments above), using the
equivalence (dual to above)

 _k^!((P),),

which is defined only, however, when is stable under small
inverse limits (hence the first isomorphism in
makes sense only under this extra assumption); on the other hand, in
the third term in
 [(x,F) (a_(x,F(a)) ]
and the isomorphism between the first and third term in
 makes sense and is defined without any extra
assumption on .

We leave to the reader to check (where one is
readily reduced to the case when $L$ is an object $a$ in $P$, using
the commutation of the three functors obtained
$(P)_k$ with small inverse limits). It follows, when
 is abelian:

Assume now that any object of is quotient of a projective
one, and let $F$ be any object in . Formula
for $L=a$ in $P$ reduces to the down-to-earth formula

 _(a_kx,F)(x,F(a)).

Now, let for any $a$ in $P$
 [x_a F(a) ]
be an epimorphism in , with $x_a$ projective. From
 we get a map
 [a_kx_a F ]
in , hence a map
 [ = _ a_kx_a F, ]
it is easily seen that this is epimorphic (because the maps $x_a
F(a)$ are), and is projective as a direct sum of projective
objects. This proves the first statement in prop. . For the second statement, we'll use the formula

 (L_k) *_k L' (L *_k L') *_k x

for $L$ in $P$, $L'$ in $Q$, and $x$ in -- for
the proof, we may reduce to the case when $L$ is in $P$, $L'$ in
$Q=P$, say $L=a$ and $L'=b$, in which case both members identify
with $_P(b,a)_k x$. To prove that for $F$ projective,
$L' F*_kL'$ takes monomorphisms into monomorphisms, using that
$F$ is a direct factor of objects of the type $a_k x$ with $a$
in $P$ and $x$ in , we are reduced to the case $F=a_kx$,
in which case by the functor reduces to
 [L' L'(a)_kx, ]
which is again exact by the assumption that any projective object in
 (and hence $x$) is $k$-flat.

 It is not automatic that a projective object in a $k$-additive
 abelian category be $k$-flat -- take for instance $k=$ and
 $=__p$, where $_p$ is a finite prime field, then
 all objects in are projective, whereas only the zero objects
 are -flat.

We leave to the reader to write down the dual statement of prop. , concerning injectives in a category , where
now is a $k$-additive abelian category stable under small
inverse limits, and possessing sufficiently many injectives (hence the
same holds in ), and assuming eventually that these injectives $x$
are ``$k$-coflat'', i.e.,
 [U_k(U,x) : _k ]
is exact (i.e., transforms monomorphisms in $_k$ into
epimorphisms in ), which implies that for $F$
injective in $P$, the functor
 [L_k(L,F) : P ]
is exact.

To sum up, we get the

 Let $P$ be any small $k$-additive category, and let be a
 $k$-additive category which satisfies the following assumptions:
 [label=),font=]

 is abelian, and stable under small inverse limits,

 has ``sufficiently many injectives'',

 injective objects of are $k$-coflat,

 any product (with small indexing family) of
 epimorphisms in is an epimorphism.

 Consider the $k$-biadditive pairing

 (L,F)_k(L,F) : P .

 This pairing admits a total right derived functor

 (L_,F^)_k(L_,F^) :
 ^-(P) ^+() ^+(),

 which can be computed using either projective resolutions of
 $L_$, or injective resolutions of $F^$, or both
 simultaneously.

We have a dual statement, concerning the pairing

 (F,L') F*_kL': Q ,

giving rise to a total left derived functor

 (F_,L_') F__k L_' :
 ^-() ^-(Q) ^-(),

using projective resolutions of either $F_$, or $L_'$,
or both. Here, is a $k$-additive category satisfying the
properties dual to to above,
i.e., such that $=$ satisfies the properties stated in
the corollary. We have the evident duality relations between the two
kinds of operations $_k$ and $_k$, embodied by the formulæ
 and of page ,
where the categories , , , etc. are replaced by
$P$, , , etc. (where the etc.'s refer to
replacement of $A$ by $B=A$ and of $P$ by $Q=P$).

Next question is to extend the $_k$ formalism to a $_k$
formalism (and similarly from $_k$ to $_k$), as envisioned
yesterday. To do so, in the wholly $k$-additive set-up we are now
working in, we still need (in case of $_k$ an
(``interior'') tensor product structure on $P$ (and dually for
$$, requiring a tensor product structure on $Q$), so as
to give rise to a $k$-biadditive pairing

 (L,F)_k(L,F): P,

(and dually,

 (F,L') F_kL' : Q

for which we want to take the total right derived functor $_k$
(or dually, the total left derived functor $_k$). As we say
yesterday, though, taking projective resolutions of $L$ will not do
(except in very special cases, such as $P=_k(A)$ with $A$ in
 stable under binary products), because for $L$ projective in
$P$, the functor
 [F_k(L,F): ]
has little chance to be exact. Taking injective resolutions of
$F_$, however, we expected *would* do in ``reasonable''
cases -- here the question is whether for $F$ injective, the functor
 [L_k(L,F) (a_k(L_ka,F)) :
(P) ]
is exact (where $L_ka$ denotes the given tensor product within
$P$), i.e., whether the functors (for $F$ in , $a$ in
$P$)

 L_k(L_ka,F) : (P)

transform monomorphisms of $P$ into epimorphisms of . When
 satisfies the conditions dual to
 in the
corollary, hence $L_k(L,F)$ is exact when $F$ in
is injective, exactness of above will follow
from exactness of
 [L L_ka : P P. ]
Now, this latter exactness holds in the case we are interesting in
mainly, when $P=_k(A)$ and hence
$P(A,_k)$ and when tensor product for
presheaves on $A$ is defined as usual, componentwise -- then the
objects of $_k(A)=P$ correspond to $k$-flat presheaves, hence
tensor product by these is exact. Thus:

 Assume satisfies the conditions of corollary
 above, let $A$ be any small category and
 $P=_k(A)$. Then the pairing
 [_k: ]
 (cf. page ) admits
 a total right derived functor $_k$
 , which may be computed using
 injective resolutions of the second argument $F^$ in
 $_k(L_,F^)$ (but not, in general, by
 using projective resolutions of $L_$), i.e.,

 _k(L_,F^)
 _k^(L_,^),

 where is an injective resolution of $F^$
 (i.e., a complex in with degrees bounded from below
 and injective components, endowed with a quasi-isomorphism
 $F^^$).

Applying now $_A$ to both members of , and
using the similar isomorphism for $_k$ (valid by cor. , we get the familiar formula

 _k(L_,F^)^(_k(L_,F^)),

(where in accordance with , we wrote
instead of $_A$), where however $F^$ is now a complex of
presheaves with values in a $k$-additive category (satisfying
the conditions dual to to in
cor. ), not just a presheaf of $k$-modules.

Replacing by a category satisfying the assumptions of
cor. , we get likewise a total left derived
functor

 (F_,L_') F_k L_' : ^-()
 ^-() ^-(),

which can be defined using projective resolutions of the first
argument $F_$ (but not by using projective resolutions of
$L_'$), giving rise to the isomorphism (dual to
)

 F_ _k L_' _(F_ _k
 L_').

The duality relationship between $_k$ and $_k$ can be
expressed by two obvious formulæ, similar to and
 for $_k$ and $_k$, which we leave to
the reader.

 1) If we want to consider
 ``multiplicative structure'' in the purely ``$k$-linear'' set-up,
 where the data is a small $k$-additive category $P$, rather than a
 small category $A$ (giving rise to $P=_k(A)$), and corresponding
 cohomology and homology operations $_k$ and $_k$, not
 only $_k$ and $_k$, the natural thing to do, it seems, is
 to introduce a ``*diagonal map*''

 P P_k P,

 where the tensor product in the second member can be defined in a
 rather evident way (as solution of the obvious $2$-universal problem
 in terms of $k$-biadditive functors on $P P$), which will give
 rise in the ``usual'' way to a tensor product operation in both
 $P$ and $Q$ (where $Q=P$). We'll come
 back upon this later, I expect. This structure
 will be the $k$-linear analogon of the
 usual diagonal map

 A A A

 for a small category $A$, giving rise by $k$-linearization to
 [_k(A)_k(A A) _k(A)_k_k(A), ]
 namely a structure of type . It just
 occurred to me, through the reflections of these last days, that the
 ``coalgebra structure'' may well turn out
 (taking $k=$) to be the more sophisticated structure than a usual
 coalgebra structure (cf. p. ), needed
 in order to grasp ``in linear terms'' the notion of a homotopy type,
 possibly under restrictions such as $1$-connectedness, as pondered
 about in section . This looks at any rate a more
 ``natural'' object than the De Rham complex with divided powers,
 referred to in loc. cit., and is more evidently adapted to our
 point of view of using small categories as models for homotopy
 types. The greater sophistication, in comparison to De Rham type
 complexes, lies in this, that here the objects serving as models
 (whether small categories, or small additive categories endowed with
 a diagonal map) are objects in a *$2$-category*, whereas
 De Rham complexes and the like are just objects in ordinary
 categories, without any question of taking ``maps between
 maps''. This feature implies, ``as usual'' (or in duality rather to
 familiar situations with tensor product functors) that the
 (anti)commutative and associative *axioms* familiar from linear
 algebra (in the case of usual $k$-algebras or $k$-coalgebras),
 should be replaced by commutativity and associativity *data*,
 namely given isomorphisms (not identities) between two natural
 functors
 [P P_k P, P P_k P _k P ]
 deduced from . The axioms now will be more
 sophisticated, they will express ``coherence conditions'' on these
 data -- one place maybe where this is developed somewhat, in the
 context of diagonal maps , might be
 Saavedra's thesis.; see also in
 particular
 (The more familiar case, when starting with a tensor product
 operation on a category, together with associativity and/or
 commutativity data, has been done with care by various
 mathematicians, including Mac Lane, Bénabou, Mme Sinh Hoang Xuan,
 and presumably it should be enough to ``reverse arrows'' in order to
 get ``the'' natural set of coherence axioms for a diagonal map
 ). The ``intriguing feature'' with the
 would-be De Rham models for homotopy types (cf. p. ,
 ), namely that the latter make sense over any
 commutative ground ring $k$, not only , with corresponding notion
 of ring extension $k k'$, carries over to structures of the type
 . Indeed, for any $k$-additive category
 $P$, it is easy to define a $k'$-additive category
 [P_kk', ]
 for instance as the solution of the obvious $2$-universal problem
 corresponding to mapping $P$ $k$-additively into $k'$-additive
 categories, or more evidently by taking the same objects as for $P$,
 but with
 [_P'(a,b) = _P(a,b)_k k'. ]
 Thus, any ``coalgebra structure in ''
 over the ground ring $k$, gives rise to a similar structure over
 ground ring $k'$.

 Of course, among the relevant axioms for the diagonal functor
 , is the existence of unit objects in
 $P$ and $Q$, which may be viewed equally as
 $k$-additive functors (defined up to unique isomorphism)
 [P_k, P_k, ]
 playing the role I would think of ``augmentation'' and
 ``coaugmentation'' in the more familiar set-up of ordinary
 coalgebras. Denoting these objects by $k_P$ and $k_Q$ respectively
 (in analogy to the constant presheaves $k_A$ and $k_B$ on $A$ and
 $B$), $(k_P,-)$ now allows expression of cohomology or
 cointegration, and $-_k(k_Q)$ allows expression of homology
 or integration (for complexes in say). ``Constant
 coefficients'' on $P$, i.e., in $P$ may now be defined, as
 objects in $P$ of the type
 [U_k k_P, ]
 where $U$ is in $_k$, i.e., is any $k$-module, and hence we get
 homology and cohomology invariants with coefficients in any such $U$
 (or complexes of such), and surely too cup and cap products
 Also, quasi-isomorphisms of structure
 (with units) can now be defined in an evident way, hence a derived
 category which merits to be understood, when $k=$, in terms of
 the homotopy category . I wouldn't expect of course that for any
 small category $A$, the abelianization $(A)$ together with its
 diagonal map allows to recover the homotopy type, unless $A$ is
 $1$-connected. As was the case visibly for De Rham complexes, if we
 hope to recover general homotopy types (not only $1$-connected
 ones), we should work with slightly more sophisticated structures
 still, involving a group (or better still, a groupoid)
 and an operation of it on a structure of type
 (embodying a universal covering).

 Here I am getting, though, into thin air again, and I don't expect
 I'll ponder much more in this direction and see what comes out. The
 striking fact, however, here, is that quite unexpectedly, we get
 further hold and food for this thin-air intuition (which came up
 first in relation to De Rham structures with divided powers), that
 there may be a reasonable (and essentially just one such) notion of
 a ``homotopy type over the ground ring $k$'' for any commutative
 ring $k$, reducing for $k=$ to usual homotopy types, and giving
 rise to base change functors
 [(k)(k') ]
 for any ring homomorphism $k k'$. And I wonder whether this might
 not come out in some very simplistic way, in the general spirit of
 our ``modelizing story'', without having to work out in full a
 description of homotopy types by such sophisticated models as
 De Rham complexes with divided powers, or coalgebra structures in
 , and looking up maybe the relations between these. (How by all
 means hope to recover a De Rham structure from a stupid structure
 ???)

 2) The condition
 in corollary is needed in order to ensure that
 a derived functor $_k(L_,F^)$ may be defined
 using *projective* resolutions of $L_$, whereas
 conditions , ensure that a
 functor $_k$ may be defined using *injective* resolutions
 of $F^$. It is a well-known standard fact of homological
 algebra that in case both methods work (namely here, when all four
 assumptions are satisfied) that the two methods yield the same
 result, which may equally be described by resolving simultaneously
 the two arguments. (NB condition is
 needed anyhow for $_k$ to be defined and for being an
 abelian category, which allows to define .) Our
 preference goes to the first method, which in case $P=_k(A)$ and
 $L=k_A$, conduces to computation of cohomology
 $_A(F^)$ in terms of a ``cointegrator'' $L_^A$
 on $A$. However, when it comes to introducing the variant
 $_k$, this method breaks down, as we saw, it is the other one
 which works. We thus get a satisfactory formalism of $_k$ and
 $_k$ (including formula relating them via
 ) using only assumptions
 .

 3) If we want to extend the
 $_k$ formalism to the set-up when the data $A$ is replaced by
 a $k$-additive category $P$ endowed with a diagonal map as in remark
 , the proof on page shows that what is
 needed is exactness of the functor $L L a$
 from $P$ to $P$, for any $a$ in $P$ -- which is a
 ``flatness'' condition on $a$. It is easily checked that his
 condition is satisfied provided $_P(b,a)$ is a flat $k$-module,
 for any $b$ in $P$ (more generally, an object $M$ in $P$ is
 flat for the tensor product structure in $P$, provided $M(b)$
 is flat for any $b$ in $P$). Thus, there will be a satisfactory
 $_k$ theory provided the $k$-modules $_P(b,a)$, for $a,b$
 in $P$, are $k$-flat. It is immediately checked that this also means
 that any projective object $L$ in $P$ is ``$k$-flat'' (with
 respect to external tensor product $U U_k L :
 _k P$, as in prop. ), or
 equivalently still, that this holds when $L$ is any object $a$ in
 $P$. In case $P=_k(A)$, when any object of $P$ is a finite sum
 of objects $k^(x)$ with $x$ in $A$, the modules $(b,a)$ for
 $b,a$ in $L$ are finite sums of modules of the type
 $(k^(y),k^(x))=k^((y,x))$, and hence are projective,
 not only flat. It would seem that in the general case of $P$ endowed
 with a diagonal map, the ``natural'' assumption to make in order to
 have everything come out just as nicely as when $P$ comes from an
 $A$, is that the $k$-modules $_P(b,a)$ (for $a,b$ in $P$) should
 be projective, not only flat. Flatness however seems to be all that
 is needed in order to ensure that when $L$ in $P$ is
 projective (hence $L(a)$ is flat for any $a$ in $P$) and $F$ in
 is injective, then the objects $_k(L,F)$ and
 $_k(L,F)$ in and respectively are
 injective. This implies that for a $k$-additive functor
 [u:' ]
 between categories , $'$ satisfying the assumptions of
 cor. , and $u$ commuting moreover to small
 inverse limits (and hence to formation of $_k(L,F)$), we get a
 canonical isomorphism

 R u (_k(L_,F^))
 _k(L_, Ru^P(F^)),

 where
 [u^P: P_' ]
 denotes the extension of $u$, and $ Ru$, $ Ru^P$ are
 the right derived functors. When $u$ is exact, we may replace
 $ Ru$, $ Ru^P$ by $u$, $u^P$ (applied componentwise to
 complexes, without any need to take an injective resolution
 first). There is a formula as with $_k$
 replaced by $_k$, which I skip, as well as the dual formulas.
