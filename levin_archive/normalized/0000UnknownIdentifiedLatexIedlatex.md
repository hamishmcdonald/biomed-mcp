---
title: "identified"
year: ""
doi: ""
source_format: "latex"
source_path: "levin_archive/papers/0000UnknownIdentifiedLatex"
quality: "ok"
quality_reasons: ""
---

# identified

## Abstract

1.5cm1.5cm

This paper addresses the normative question of whether one should condition on the data when performing robust Bayesian analysis under partial identification. We provide an ex ante representation of the conditional Gamma-minimax criterion and show that it can violate Aumann plausibility, a set-valued generalization of the rational expectations property. Our main characterization result establishes that Aumann plausibility holds if and only if the decision maker's prior set exhibits partially identified ambiguity. The latter condition requires the prior set to equal the Aumann expectation of a random set of distributions supported on the parameter's identified sets. We interpret these results as suggesting that conditional Gamma-minimax should only be used under partially identified ambiguity. The implications for various robust Bayesian methods are discussed. 

 
 

## Introduction

The data we encounter in the world seldom allow us to make precise inferences. Missing or mismeasured data, imperfect instruments, and limited external validity can all prevent point identification of the parameter of interest []kline2023recent. A growing literature draws on the statistical decision theory of {{cite key="Wald_1950_SDT" text="Wald et al., 1950"}} to study optimal decision making under partial identification, with applications to treatment choice, evidence aggregation, and optimal pricing. In such settings, standard Bayesian analysis can be highly sensitive to the choice of prior because the data does not resolve uncertainty about unidentified features of the model []Moon_Schorfheide_ECTA_2012. We focus on the robust Bayesian approach, which addresses this issue by representing the ambiguity faced by the decision maker (DM) over the identified set of parameters using a set of priors []Giacomini_Kitagawa_Read_2025.

The use of multiple priors introduces a fundamental inconsistency that does not arise in standard Bayesian decision theory. An ex ante optimal decision rule may prescribe actions that are no longer optimal once beliefs are updated after the data realization []vidakovic2000gamma, Stoye_2012_AR. This discrepancy gives rise to two different robust Bayesian decision criteria: ex ante and conditional $$-minimax. Given some set of prior beliefs, the former selects the decision rule that minimizes worst-case ex ante expected loss, while the latter selects the action that minimizes worst-case conditional expected loss at each data realization. Although the distinction between these criteria is well-known, there is little consensus on when one criterion should be used over another. This paper addresses this gap and provides normative guidance on the choice between the two criteria based on the DM's set of priors and specified statistical model.

We first provide an ex ante representation of the conditional $$-minimax criterion. This allows us to directly compare the two forms of robust Bayes decision making through the set of joint distributions over the parameter and data space that rationalize their decisions. Ex ante $$-minimax evaluates decision rules under joint distributions obtained by combining each prior in the DM's prior set with the specified statistical model. By contrast, conditional $$-minimax can be represented as evaluating decision rules against an enlarged set of joint distributions. This provides a belief-based interpretation of why conditional $$-minimax is often viewed as the more ``conservative" criterion []christensen2026optimal. However, our representation result (Proposition ) suggests caution in applying this interpretation, as the enlarged set of joint distributions can induce marginal beliefs about the parameter that lie outside the DM's original prior set. We argue that this inconsistency is problematic because the DM's subjective ambiguity, as encoded by her prior set, should be preserved regardless of the choice of optimality criterion.

Suppose each prior in the prior set induces a common predictive distribution over the data.This condition reflects the intuition that ambiguity under partial identification arises because parameter values within the same identified set induce the same data likelihood []Giacomini_Kitagawa_ECTA_2021. The requirement that conditional $$-minimax preserve the DM's subjective ambiguity then admits an intuitive formulation as the set-valued generalization of the rational expectations property.The rational expectations property is also referred to as Bayes plausibility or the martingale property of beliefs []KG_bayesian_persuasion, bergemann2016bayes, Augenblick_Rabin_2021_QJE. The set of posterior distributions obtained by updating each prior in the DM's prior set can be be viewed as a random set in the space of probability distributions over the parameter, with randomness governed by the common prior predictive. If the Aumann expectation of this random set coincides with the DM's prior set, then the joint beliefs underlying conditional $$-minimax preserve the DM's original prior ambiguity. This condition, which we refer to as *Aumann plausibility*, reflects the rational expectations property by requiring the DM's ex ante valuation of actions to coincide with the expectation of her conditional valuation after observing the data.

Our main characterization result shows that Aumann plausibility holds if and only if the DM's prior set reflects *partially identified ambiguity* (Theorem ). Formally, we say that a prior set is partially identified if it equals the Aumann expectation of a random set of probability distributions supported on the identified sets of the parameter. The ``full ambiguity" prior set of {{cite key="Giacomini_Kitagawa_ECTA_2021" text="Giacomini et al., 2021"}} is a special case, where the random set maps to the collection of all probability distributions supported on each identified set. We illustrate how common approaches to robust Bayesian analysis, such as the KL-neighborhood and $$-contamination specifications []giacomini2019estimation, giacomini2022uncertain, can be accommodated in our setting. Our framework also allows us to extend Blackwell's theorem of informativeness to conditional $$-minimax decision making under partially identified ambiguity (Proposition ).

We view ex ante $$-minimax as the benchmark criterion for robust Bayesian analysis because it preserves both the DM's subjective prior set and statistical model. Nevertheless, conditional $$-minimax is attractive because it avoids the dynamic inconsistency of ex ante optimal rules []lim2026dynamically and is generally more computationally and analytically tractable []giacomini2019estimation, christensen2026optimal. Our results clarify when the use of conditional $$-minimax can be justified as the ``more conservative" approach relative to ex ante $$-minimax. In particular, Aumann plausibility ensures that the criterion does not implicitly introduce beliefs outside the DM's original prior set. Since partially identified ambiguity is necessary and sufficient for Aumann plausibility, we argue that conditional $$-minimax should only be used under partially identified ambiguity.

 

### Related Literature

 

This paper contributes to the literature on statistical decision making under partial identification []Stoye_2012_AR, d2021orthogonal, yata2021optimal, ishihara2021evidence, kido2022distributionally, manski2025identification, with an emphasis on robust Bayesian methods []Giacomini_Kitagawa_ECTA_2021, Giacomini_Kitagawa_Read_2025, fernandez2026robust, christensen2026optimal. In particular, we add to the discussion on the dynamic inconsistency of ex ante and conditional $$-minimax decisions []vidakovic2000gamma, kitagawa2012gamma_minimax, Stoye_2012_AR, fernandez2026robust, lim2026dynamically by identifying when conditional decision making implicitly introduces beliefs that depart from the DM's subjective ambiguity. 

We also contribute to the literature that employs random set theory to study inference under partial identification []beresteanu2008asymptotic, beresteanu2011sharp, beresteanu2012partial, molchanov2014applications, molinari2020microeconometrics, Giacomini_Kitagawa_ECTA_2021. Our results illustrate how the language of random set theory allows us to generalize properties of standard Bayesian decision theory to robust Bayesian analysis. For instance, our definition of partially identified ambiguity relies on expressing the DM's ambiguity set as the Aumann expectation of a random set of priors, and our Aumann plausibility condition extends the rational expectations property of Bayesian beliefs to the robust Bayesian setting. 

From the perspective of axiomatic decision theory, whether the DM has beliefs compatible with partially identified ambiguity can be determined from preferences over state-contingent outcomes. Partially identified ambiguity is a special case of the ambiguity that arises from generalizing subjective expected utility theory to ``smaller" domains, the axiomatic foundations of which have been studied extensively []Epstein_Zhang_ECTA_2001, Zhang_ET_2002, Kopylov_JET_2007, Lehrer_AEJ_2012, GP_EUU, Denti_Pomatto_WP_2020. Our ex ante representation of the conditional $$-minimax criterion also relates closely to the notion of rectangularity introduced by {{cite key="ES_recursive" doi="10.1016/S0022-0531(03)00097-8" text="Epstein et al., 2003"}}, which characterizes dynamic consistency under the multiple priors model of {{cite key="GS_MEU" doi="10.1016/0304-4068(89)90018-9" text="Gilboa et al., 1989"}}. 

The remainder of the paper is organized as follows. Section presents a motivating example and Section introduces the formal model. Section develops the ex ante representation of the conditional $$-minimax criterion and establishes our main characterization result for Aumann plausibility and partially identified ambiguity. Section discusses the normative implications and applications of our results, and Section concludes.

## Motivating Example

 

### Preliminaries

To illustrate the distinction between ex ante and conditional $$-minimax analysis, we first present a simple example motivated by the evidence aggregation setting of {{cite key="ishihara2021evidence" text="Ishihara et al., 2021"}}. Let $$ and $$ denote the treatment effect of a new policy in the target and study populations, respectively. The DM is deciding whether to approve the policy in the target population, so $$ is the only payoff-relevant (i.e., structural) parameter. Due to limited external validity, the two effects need not coincide, but we know that $$ lies in the identified set $IS_() = [-b, +b]$ for some known constant $b>0$. 

For simplicity, we assume throughout this section that $= -2,2 $ and $b=1$, such that $ = [-3,-1] [1,3]$ with $IS_(-2) = [-3,-1]$ and $IS_(2) = [1,3]$. Suppose the DM observes binary data $Y y_1, y_2 $ about the study population, with likelihood

 (y_1 ) = 
 p, & = -2, 1-p, & = 2,
 
 2 p 1.

Because the data does not distinguish between different parameters in each $IS_()$, we write $(y )$ to denote $(y )$ whenever $ IS_()$. The DM's objective is to choose a decision rule $ : y_1, y_2 0,1 $ that rejects or approves the policy based on the observed data. 

 We consider two specifications of the DM's subjective ambiguity over the parameter space $$, represented by the following sets of priors:

 _0^F & = 2 _- + 2 _+ : _-([-3,-1]), , _+ ([1,3]) _0^R & = _0^F : _[] = 0 ,

where $()$ denotes the collection of probability measures over the corresponding space.

The first set $_0^F$ corresponds to the ``full ambiguity" specification commonly used in the literature []Giacomini_Kitagawa_ECTA_2021, christensen2026optimal. Under this specification, every prior in $_0^F$ assigns equal probability to the identified sets at $ -2,2 $, but the DM faces complete ambiguity about the conditional distribution of the target population treatment effect given $$. The second set $_0^R$ imposes the additional moment restriction that the expected treatment effect in the target population is zero. Since the DM's uniform prior over $$ implies $=0$, this restriction can also be interpreted as the belief that the external validity bias $-$ is zero on average. 

 Given an ambiguity set $_0 _0^F, _0^R $, there are two approaches to robust Bayesian analysis. The ex ante $$-minimax criterion evaluates decision rules using the worst-case belief over the set 

 = _0(d)(dy ) : _0 _0 ,

which consists of all joint distributions induced by the priors in $_0$ and the likelihood $$. 

By contrast, the conditional $$-minimax criterion evaluates decision rules separately at each data realization $y Y$ using the posterior set $_y$ obtained by updating each prior in $_0$ under $$. We show in Section that the conditional $$-minimax criterion admits an equivalent ex ante representation based on the joint belief set

 ^* & = _y(d) (dy) : _y _y , , y Y ,

where $$ is the prior predictive distribution induced by the likelihood $$ and any $_0 _0$. In our example, we have $(y_i) _ (y_i ) _0(d) = 2$ for all $_0 _0^F _0^R$ and $i 1,2 $.
 

### Full Ambiguity

We first illustrate the distinction between the two robust Bayes criteria by comparing the two sets of joint distributions induced by the full ambiguity set $_0^F$. We consider the projections of $$ and onto the space of conditional means $( _1^, _2^) (_, _)$, where either $ $ or . Under $$, Bayes rule implies that

 ( _1^, _2^): = ( p t_- + (1-p) t_+, , (1-p) t_- + p t_+ ): t_-, , t_+ [1,3] ,

where $t_-, t_+$ are the within-identified-set means over $IS_(-2)$ and $IS_(2)$, respectively. By contrast, allows posterior beliefs to be selected separately across data realizations, and the projection of is the Cartesian product

 ( _1^, _2^): ^* = [1-4p,3-4p].

Figure illustrates the difference between the projections of $$ and . When $p = 2$, the data is uninformative, so $$ requires the posterior means to coincide across data realizations, while allows them to differ. As $p$ increases, the discrepancy between the two projections diminishes, disappearing at $p=1$. The fact that can be interpreted in terms of the game underlying minimax analysis. Under ex ante $$-minimax, Nature must commit to a single pair of within-identified-set means $(t_-,t_+)$ across data realizations. By contrast, conditional $$-minimax allows Nature to select these means separately at each data realization, yielding the Cartesian product structure of the projection of . At $p=1$, each $$ generates only one possible data realization, so the two criteria coincide.

### Restricted Ambiguity

Another projection of interest is the marginalization of $$ and onto the space $()$ of beliefs over the payoff-relevant parameter. We argue that these marginals should coincide with the DM's original prior set because $_0$ represents her subjective ambiguity over $$. This holds by construction for $$ and, as we show in Section , also holds for under full ambiguity. More generally, the marginalization of is the weighted Minkowski sum

 _0^* & := _i=1^2 (,y_i) : ^*
 = _i=1^2 (y_i)_y_i, 

and we show below that $_0^*$ can contain beliefs that are not in $_0$ when $_0 = _0^R$.

Figure compares $_0^R$ and $_0^*$ through their projections onto the space of within-identified-set means. The mean-zero restriction defining $_0^R$ implies that its projection is the line segment $ (-t,t): t [1,3] $. Under $_0^*$, the Minkowski sum in permits combining posterior beliefs and that arise from different priors in $_0^R$, and the resulting marginal $2 ^1 + 2^2 _0^*$ does not necessarily satisfy the mean-zero restriction. For each $i=1,2$, let $_0^i = 2_-^i + 2_+^i _0$ denote the prior generating the posterior . By Bayes rule, the projection of $_0^*$ onto the space of within-identified-set means is 

 (__-[], __+[]) : _0^* = (-p t^1 - (1-p) t^2, , (1-p) t^1 + p t^2 ) : t^1,t^2 [1,3] .

Observe that $_0^*$ expands beyond $_0^R$ as the experiment becomes more informative. When $p= 2$, the data is uninformative and $_0^* = _0^R$. As $p$ increases, $_0^*$ introduces priors that violate the original mean-zero restriction. At $p=1$, the implied prior set coincides with the full ambiguity set $_0^F$. This contrasts with the previous subsection, where the difference between the projections of $$ and diminished as $p$ increases. The following remark illustrates that the dilation effect we observe leads to a violation of the rational expectations property. 

[Rational Expectations] 
 Suppose the DM has loss $L(, a)= -a$ and consider the always-approve rule $(y) = 1$. The $$-minimax and -minimax loss of $$ are, respectively,
 
 _ _ & = __0 _0^R __0[-] = 0 _^* ^* _^*[-] & = 2 __1 _y_1 __1[-] + 2 __2 _y_2 __2[-] = 2p -1.
 
 The ex ante $$-minimax loss coincides with the worst-case expected loss under the DM's original prior set $_0^R$. By contrast, expected conditional $$-minimax loss is strictly positive for $p>1/2$ and increasing in $p$. This is a stark violation of the rational expectations property, which requires the DM's ex ante valuation of actions to coincide with the expectation of her conditional valuation, regardless of the data's informativeness (see also Section ).

 
 Suppose the DM is deciding between the always-approve and always-reject rules. The latter yields zero loss regardless of $$. Assuming ties are broken in favor of approval, the DM approves the policy under both ex ante $$-minimax and worst-case expected loss over $_0^R$, while she rejects the policy under conditional $$-minimax when $p > 2$. The discrepancy arises because the marginalization $_0^* = 2 _y_1 + 2 _y_2$ of the joint beliefs underlying conditional $$-minimax differs from the DM's original prior set $_0^R$. Since $_0^*$ is the $$-Aumann expectation of the posterior sets, the requirement $_0^* = _0^R$ can be viewed as a natural set-valued generalization of the rational expectations property. We show in Section that this equality holds if and only if the DM's prior set exhibits partially identified ambiguity.

## Model

 

### Preliminaries

We now introduce the formal model necessary to study robust Bayesian analysis in generality. Let $ ^d$ and $Y ^m$ be Borel sets equipped with their respective Borel $$-algebras $_$ and $$, with $d,m < $. With an abuse of notation, we also use $Y$ to denote the random variable taking values in the data space $Y$. We write $()$ for the collection of Borel probability measures over the corresponding space, endowed with the weak topology. Beliefs over the parameter space are denoted $ ()$. Assume that for every $ $, the conditional distribution of $Y$ given $$ admits a density $(y )$ with respect to some $$-finite dominating measure, and that $ ( )$ is weakly continuous. 

In the classical statistical decision theory of {{cite key="Wald_1950_SDT" text="Wald et al., 1950"}}, the decision maker chooses a decision rule $: Y $, where $$ is some finite action space.We assume finiteness for expositional simplicity. All arguments below extend to compact metric spaces, such as $()$, under standard regularity conditions. We write $$ to denote the collection of all measurable decision rules. Given some loss $L: $ that is bounded and continuous at each $a $, the expected loss of a decision rule $$ at $$ under the likelihood $$ is the familiar (frequentist) risk

 R(,) :=
 _Y L(,(y)) ,(y) ,dy.

We can then associate each decision rule $$ with its risk vector $ R(,) _^$. Given a prior $_0 ()$, the Bayes risk of a decision rule aggregates the risk vector by taking its expectation under $_0$, such that

 r(_0,) := __0 = _ R(,) ,_0 (d).

Now consider the Bayesian's decision problem conditional on the realization of data. Let $_y ()$ denote the posterior induced by $(_0,)$ following the realization $y Y$. For each action $a $, its posterior expected loss is

 r_y(_0 ,a) := __ y = _ L(,a) ,_ y(d). 

The decision rule $$ can then be associated with the vector $ r_y(_0,(y)) _y Y ^Y$ of posterior losses. To aggregate the posterior losses across data realizations, let $ (Y)$ be the prior predictive distribution induced by $(_0 ,)$. A standard application of Fubini's theorem and Bayes rule then yields

 _ & = __0 ,
 
 
 
 
 

which is precisely the Bayes risk $r(_0,)$.

The preceding result highlights the well-known dynamic consistency of Bayesian decision making. A decision rule minimizes Bayes risk over $$ if and only if it minimizes posterior expected loss pointwise at $$-almost every $y Y$. Formally, this is because

 _: Y r(_0, ) = _: Y _ = _ . 

Note that this equivalence is also of computational importance when solving for optimal decision rules, as optimizing over actions at each realization of $y$ is typically simpler than optimizing directly over functions from $Y$ to $$. 

### Robust Bayesian Analysis

The robust Bayesian approach generalizes both Bayesian and worst-case frequentist analysis by allowing the DM to specify a *set* of beliefs over the parameter space. However, unlike in the Bayesian setting, decision rules that attain the robust Bayesian analog of minimum risk do not generally coincide with the actions that minimize the robust Bayesian analog of posterior expected loss []vidakovic2000gamma, Stoye_2012_AR, Giacomini_Kitagawa_Read_2025. 

The robust generalization of the ex ante criterion induced by Bayes risk is the ex ante $$-minimax criterion, which evaluates a decision rule according to its worst-case Bayes risk over a set of priors. Let $()$ denote the collection of closed subsets of the corresponding space, and let denote the collection of closed and convex subsets. The ex ante $$-minimax risk at the ambiguity set $_0 ^c( )$ is

 _ _0 r(, ) & = _ (_0) _, 

where $(_0) ^c(( Y))$ is the set of joint distributions 

 (_0) & := (d, dy) = _0(d) (dy ) : _0 _0 . 

When $_0$ is a singleton, ex ante $$-minimax risk reduces to Bayes risk. When $_0$ is the full simplex $()$, ex ante $$-minimax reduces to frequentist minimax loss. Note that under continuous loss, restricting attention to closed and convex prior sets is without loss because replacing either $_0$ or $(_0)$ with its closed convex hull leaves the suprema in unchanged.

 
The robust analogue of the posterior expected loss criterion is conditional $$-minimax. It evaluates each action according to its worst-case expected loss over the set of posteriors $_y ^c( )$ obtained by updating each prior in $_0$. The conditional $$-minimax loss of an action $a$ after the realization $y Y$ is

 _ _0 r_y(,a) = __ y _y
 __y. 

As we formally discuss in Section , decision rules that minimize ex ante $$-minimax risk do not generally prescribe the optimal action according to at each data realization $y Y$. This means that the dynamic consistency of Bayesian decision making does not generally extend to robust Bayesian analysis, making the choice between ex ante and conditional $$-minimax criteria consequential.

### Partial Identification

 

Robust Bayesian analysis is often employed as a tool for decision making under set-identified models []Stoye_2012_AR, christensen2026optimal, fernandez2026robust, Giacomini_Kitagawa_Read_2025. As in the motivating example, the DM's subjective ambiguity arises because the data does not point identify the payoff-relevant parameter $$, and she allows for multiple conditional distributions of $$ within each identified set.

Formally, set identification of $$ arises because distinct parameters in $$ induce the same distribution over $Y$. Given some likelihood $: (Y)$, we say that $$ set-identifies $$ up to $$ if there exists a Borel space $(, _)$ of identified parameters and a surjective measurable map $:(, _) (, _)$ satisfying 

 ()=(')
 ()=(').

The literature often refers to $ $ as the structural (i.e., payoff-relevant) parameter and $ $ as the reduced-form parameter. For each $ $, define the identified set

 IS_() := : ()= .

Note that $IS_() IS_(') = $ whenever $'$, and $ IS_() _$ partitions $$. We write $ $ to denote $() = $ whenever it is clear from context that $$ refers to the identified set $IS_()$. Since $ ()$ is constant on each $$, there exists a $_$-measurable kernel $ ( y )$ such that $ (y ()) = (y )$ for all $y Y$ and $ $. To simplify notation, we let $( ) ( ())$ whenever $() = $. 

[Canonical Reduced-Form Space] 
 Every likelihood $$ set-identifies $$ up to its canonical reduced-form space $_$, defined by $_() := ( )$ and $_ := _() (Y)$. Under this representation, each reduced-form parameter corresponds to a distinct sampling distribution, and the identified set $IS_() = : ( ) = $ corresponds to all observationally equivalent structural parameters.

It is well-known that Bayesian inference based on a single prior $ ()$ can be sensitive to the choice of prior over unidentified features of the structural parameter []Moon_Schorfheide_ECTA_2012, Kline_Tamer_QE_2016. Recent work by {{cite key="Giacomini_Kitagawa_ECTA_2021" text="Giacomini et al., 2021"}} addresses this issue by specifying a prior $_0 ()$ over the reduced-form parameters instead and considering the set of structural priors obtained by combining $_0$ with every possible conditional distribution over each identified set $$. Equivalently, this prior set is the Aumann expectation of the correspondence $ ()$ under $_0$, where $() (): () = 1 $ is the sub-simplex over $$. 

Formally, let $_$ be a random set defined on the probability space $(, _, )$, with $_[_]$ denoting its Aumann expectation. The following notion of partially identified ambiguity generalizes the full ambiguity approach of {{cite key="Giacomini_Kitagawa_ECTA_2021" text="Giacomini et al., 2021"}}. 

[Partially Identified Set] 
 A set $ ^c(())$ is partially identified by $(, )$ if there exists a measurable correspondence $_:()$ such that
 
 = _,
 
 where $_() =: _ ^c(())$, $$-almost surely. If $_ = ()$, $$-almost surely, then $$ is the full ambiguity set partially identified by $(, )$.
 
 

Recall that in Section , we considered the full and restricted ambiguity sets $_0^F$ and $_0^R$ induced by the uniform prior $_0$ over $= -2,2 $. We show below that $_0^F$ is the full ambiguity set partially identified by $(_0,)$, while $_0^R$ is not partially identified by $(_0,)$. Section provides more general examples of prior sets commonly used in robust Bayesian analysis that can be formulated within the framework of partially identified ambiguity.

 
Consider the random set $_$ defined by $_(-2)=([-3,-1])$ and $_(2)=([1,3])$. Since $$ is finite, the Aumann expectation of $_$ reduces to the Minkowski sum

 __0[_]
 &= 2([-3,-1])+2([1,3]) &= 2_-+2_+:
 _-([-3,-1]), ,
 _+([1,3])
 =_0^F,

as desired. As for the restricted ambiguity set, let $p_x$ denote the Dirac measure at $x $ and observe that $2 p_-3 + 2 p_3, 2 p_-1 + 2 p_1 _0^R$. If $_0^R$ is the $_0$-Aumann expectation of some random set, then the definition of Minkowski addition implies $2p_-3 + 2p_1 _0^R$. However, this measure violates the mean-zero restriction, a contradiction.

Robust Bayesian analysis retains many of the desirable properties of Bayesian decision theory when the likelihood $( )$ set-identifies $$ up to (a coarsening of) $$ and the prior set $_0 ( )$ is partially identified by $(_0, )$. First, as was the case with the two prior sets in Section , every prior $_0 _0$ induces the same prior predictive $() _ ( ) _0(d)$ and the following notion of consistency is satisfied.

[Consistency] 
 The likelihood $: (Y)$ is consistent with $ ( )$ if for every $, ' $,
 
 _ ( A ) , (d) & = _ ( A ) , '(d ), A . 
 

Moreover, every prior $_0 _0$ induces the same marginal distribution $_0$ over the reduced-form parameters. These two results are collected in the following lemma.

 
 Suppose $: (Y)$ set-identifies $$ up to a coarsening of $$. If $_0 ( )$ is partially identified by $(_0, )$, then $(_0, )$ is consistent and $_0 ^-1 = _0$ for all $_0 _0$. 

 See Appendix .

The random set framework also provides a natural way to formulate our set-valued generalization of the rational expectations property. Let $_Y: Y ()$ denote the posterior correspondence $_Y(y) = _y$, where $_y$ is obtained by updating $_0$ prior-by-prior under $$. Under consistency, $_Y$ defines a random set on the probability space $(Y,,)$. The Aumann plausibility condition requires the Aumann expectation of $_Y$ to equal the prior set.

[Aumann Plausibility]
Suppose $(_0,)$ is consistent, with common prior predictive distribution $$. The pair $(_0,)$ satisfies Aumann plausibility if

 _=_0.

When $_0$ is a singleton, Aumann plausibility reduces to the rational expectations property (i.e., Bayes plausibility), which says that the prior predictive expectation of posterior beliefs equals the prior under Bayesian updating []KG_bayesian_persuasion. Section provides a preference-based motivation for Aumann plausibility and its normative appeal.

[Consistency and Partial Identification]
Structural parameters within an identified set are observationally equivalent because they induce the same data likelihood. Consistency extends this observational equivalence to priors over $$, illustrating how a set-identified model gives rise to ambiguity between prior beliefs that the data cannot distinguish. To understand the informational content of consistency, suppose the DM adopts a hierarchical Bayesian model with a hyperprior supported on the prior set $_0$. Since every $_0 _0$ induces the same predictive distribution under consistency, Bayesian updating leaves the hyperprior unchanged after data realizations. In this sense, consistency captures the lack of quantifiable knowledge about the relative plausibility of priors in $_0$ that underlies the ambiguity in the multiple priors model.

## Theoretical Results

 

### Ex Ante Foundations for Conditional $$-Minimax

 

It is well known that the ex ante $$-minimax rule obtained by minimizing does not generally coincide with the conditional $$-minimax rule obtained by minimizing at each data realization $y Y$ []vidakovic2000gamma, kitagawa2012gamma_minimax, Stoye_2012_AR, fernandez2026robust, Giacomini_Kitagawa_Read_2025. However, this literature mostly focuses on counterexamples and numerical comparisons of the optimal rules under each criterion. In this section, we provide a direct comparison by constructing the joint belief set that provides an ex ante representation of the conditional $$-minimax criterion.

Suppose the likelihood $$ set-identifies $$ up to (a coarsening of) $$. As with the two ambiguity sets in the introductory example, we assume that the likelihood is consistent with the prior set $_0$, such that there exists a common prior predictive distribution $ (Y)$. The ex ante representation of conditional $$-minimax is then given by the set 

 ^*(_0) = _y(d) (dy): _y _y y . 

Formally, this is because is the rectangular hull of the set $(_0)$, in the sense of {{cite key="ES_recursive" doi="10.1016/S0022-0531(03)00097-8" text="Epstein et al., 2003"}}, with respect to the filtration generated by data realizations (see Appendix for details).

To see why this representation rationalizes conditional $$-minimax, observe that the string of equalities in the Bayesian setting can be generalized to 

 _: Y _ ^*(_0) _ &= _: Y _ ] 
 & = _ ]. 

Since the inner minimization in the final expression is precisely the conditional $$-minimax problem, any decision rule that is optimal under ex ante -minimax prescribes a conditional $$-minimax optimal action, $$-almost surely.
 

 
We can now directly compare the ex ante and conditional $$-minimax criteria through their corresponding sets $(_0)$ and of joint distributions. The following proposition characterizes their relationship and identifies the restrictions that distinguish the two criteria. This allows us to provide a belief-based interpretation of how the conditional criterion is more conservative than the ex ante criterion. For $ ( Y)$, note that we write $Y _ $ whenever $Y$ and $$ are conditionally independent under $$ given $$.Formally, this means that $(Y A ) = (Y A ())$ for every $A $, $$-almost surely.

Suppose the likelihood $$ set-identifies $$ up to a coarsening of $$ and every $_0 _0$ induces the same reduced-form marginal $_0 ()$, such that $(_0, )$ is consistent. For any $ _0$, let $( )$ denote the conditional distribution of $$ given $IS_()$. Then,

 (_0)
 & = (d,dy) = _ (dy)_0(d)_0(d) : _0_0 , ^*(_0)
 & = ^*(d,dy) = _ (dy)_0,y(d)_0(d) : _0,y_0, , , y ,

where $ _0( )$ and $(,y) _0,y( )$ are measurable kernels. Consequently,

 (_0) = ^*^*(_0): Y_^*, , , , ^*(,Y)_0 .

See Appendix .

The robust Bayesian literature often describes conditional $$-minimax as the more conservative or robust criterion []christensen2026optimal. Our result above makes this distinction explicit in terms of an adversarial Nature's set of strategies in the game underlying minimax analysis. Under ex ante $$-minimax, Nature must commit to a single conditional distribution $_0( )$ over each identified set. On the other hand, conditional $$-minimax allows Nature to select a profile $ _0,y( ) _y$ of conditional distributions that can vary across data realizations. Note that joint beliefs under both criteria preserve the reduced-form likelihood $( )$.

 [Conservatism]
 Proposition identifies two distinct ways in which conditional $$-minimax enlarges the set of joint beliefs. First, it relaxes the conditional independence restriction $Y $, allowing Nature's choice of the distribution of $$ within each identified set to depend on the data realization. Second, it can implicitly introduce prior distributions over $$ that lie outside the DM's original prior set, such that as in the introductory example with $_0 = _0^R$.
 
 We interpret the first relaxation as genuine conservatism relative to ex ante $$-minimax because it gives Nature greater flexibility without changing the empirical content of the statistical model. In particular, the reduced-form likelihood $( )$ is preserved, and the additional dependence has no testable implications because the distribution of $$ within each identified set is unidentified. By contrast, the second relaxation cannot be justified as conservatism because it introduces beliefs excluded by the DM's prior set and leads to violations of the rational expectations property.

 

### Main Equivalence Characterization

 

Recall that $_Y: Y ()$ is the random set defined by $_Y(y) = _y$, where $_y$ is the set of posteriors obtained by updating each prior in the prior set $_0$. The set of marginal beliefs over $$ in coincides with the $$-Aumann expectation of $_Y$, since

 _0^* & := ^*(,Y): ^*^*(_0) & = _Y _y() , (dy) : _y _y, , , _. 
 
Our discussion in the preceding section then implies that if $(_0, )$ satisfies Aumann plausibility, then $_0^* = _0$ and conditional $$-minimax admits a valid interpretation as a more conservative version of ex ante $$-minimax. This section proves that Aumann plausibility holds if and only if $_0$ is partially identified by $(_0,_)$ for some $_0 (_)$.

We first show that Bayesian updating preserves the structure of partially identified ambiguity. Specifically, if $_0$ is partially identified by $(_0,_)$, then the posterior set $_y$ is partially identified by $(_y,_)$, where $_y$ is the reduced-form posterior obtained by updating $_0$ under $()$. Updating therefore affects the prior set only through the reduced-form distribution, leaving the set of conditional distributions within each identified set unchanged.For this reason, {{cite key="Giacomini_Kitagawa_ECTA_2021" text="Giacomini et al., 2021"}} refer to the reduced-form prior $_0$ as the *revisable prior knowledge* and the set of conditional priors $ _0( | ) _ $ as the *unrevisable prior knowledge* for full ambiguity sets. Lemma slightly extends this observation to all partially identified prior sets.

 
 Suppose $$ set-identifies $$ up to a coarsening of $$ and $_0$ is partially identified by $(_0, )$. Let $ (Y)$ denote the corresponding prior predictive distribution. For $$-almost every $y Y$, the posterior set $_y$ is partially identified by $(_y, )$, such that
 
 _y = __y[_]. 
 
 

 See Appendix . 

The preceding lemma provides the key insight behind the sufficiency of partially identified ambiguity for Aumann plausibility. Since Bayesian updating changes only the reduced-form distribution, the law of iterated (Aumann) expectations implies that averaging the posterior sets under the prior predictive $$ recovers the original prior set $_0$. Our main characterization result establishes that the converse also holds. That is, partially identified ambiguity is not only sufficient, but also necessary for Aumann plausibility.

 
Suppose $$ is compact. If $_0 ^c( )$ and $: (Y)$ are consistent, then the following are equivalent:

 There exists some $_0 (_)$ such that $_0$ is partially identified by $(_0, _)$.
 The pair $(_0, )$ satisfies Aumann plausibility.

 See Appendix .

The necessity of partially identified ambiguity for Aumann plausibility is particularly striking because it imposes substantial restrictions on the collection of permissible prior sets, ruling out prior sets like the restricted ambiguity set $_0^R$ from the motivating example. The proof proceeds by first showing that the collection of conditional distributions over identified sets is decomposable, then uses a Castaing representation argument to construct the random set $_$ underlying the Aumann expectation representation of partially identified prior sets []Molchanov_Molinari_2018. 

From a normative perspective, Theorem establishes precisely when conditional $$-minimax can be justified as the more conservative alternative to ex ante $$-minimax. Under partially identified ambiguity, the joint belief set allows Nature greater flexibility while preserving the DM's original prior set $_0$. Conversely, without partially identified ambiguity, conditional $$-minimax implicitly introduces prior beliefs outside $_0$. We therefore argue that conditional $$-minimax should only be used under partially identified ambiguity. 

## Discussion

 

### Behavioral Interpretation of Aumann Plausibility

 

We now provide a preference-based interpretation of Aumann plausibility. Under the multiple priors model of {{cite key="GS_MEU" doi="10.1016/0304-4068(89)90018-9" text="Gilboa et al., 1989"}}, the DM's original prior set $_0$ represents her preferences over actions that depend on the structural parameter $$. The ex ante representation of conditional $$-minimax evaluates decision rules, which depend on both $$ and $Y$, under the joint belief set . A natural question is whether this extension preserves the DM's original preferences over outcomes that do not depend on the data realization.

To formalize this distinction, consider the decision problem induced by the action set $$ and loss function $L: $, assuming that $L(, a)$ is continuous and bounded at every $a $. That is, we restrict attention to constant decision rules (i.e., actions), such that losses only depend on $$. The worst-case expected losses under the original prior set $_0$ and the enlarged joint belief set are, respectively,

 _(_0)_ & = __0_0__0[L(,a)], _^*^*(_0)_^*[L(,a)] & = __0^*_0^*__0^*[L(,a)].

As we show in the following lemma, this means that $_0$ and induce identical preferences over actions if and only if Aumann plausibility holds. 

 
 Suppose $_0 ^c( )$ and $(_0,)$ is consistent. The following are equivalent:
 
 $(_0,)$ satisfies Aumann plausibility.
 For every finite action space $$ and continuous loss $L$, the $_0$-minimax and -minimax criteria induce identical preferences over $$.
 

 See Appendix .

 
In other words, Aumann plausibility is equivalent to preserving the DM's original preferences over actions. This property is normatively desirable because conditional $$-minimax can be viewed as the dynamically consistent extension of the DM's original preferences over actions to data-contingent decision rules (see Section ). Under this interpretation, the extension should preserve the DM's preferences over actions, instead of implicitly revising the preferences represented by $_0$. Hence, Lemma provides a behavioral justification for Aumann plausibility, complementing its interpretation as a set-valued generalization of the rational expectations property.

### Implications for Robust Bayesian Analysis

We have argued thus far that conditional $$-minimax should only be used under partially identified ambiguity. One way to satisfy this requirement is to adopt the full ambiguity specification of {{cite key="Giacomini_Kitagawa_ECTA_2021" text="Giacomini et al., 2021"}}. However, partially identified ambiguity also accommodates prior sets that impose additional restrictions on the conditional distributions within identified sets. This section provides two examples from the robust Bayes literature.

 We first consider the KL-neighborhood specification of {{cite key="giacomini2019estimation" text="Giacomini et al., 2019"}}. Fix a reduced-form prior $_0 ()$, a benchmark conditional distribution $q_0( ) ()$ for each $ $, and a radius $ 0$. At each $ $, define the set of conditional distributions

 _^KL := q (): D_KL(q , | , q_0( )) ,

where $D_KL$ denotes KL divergence. The corresponding prior set over $$ is

 _0^KL := __0[_^KL], _^KL() = _^KL.

Observe that $_0^KL$ consists of all structural priors that share the reduced-form marginal $_0$ and have conditional distributions that lie within the KL neighborhood of the benchmark $q_0( )$ at each identified set. It follows by definition that $_0^KL$ is partially identified by $(_0, )$. When $=0$, the prior set reduces to the benchmark prior. As $$ increases, the prior set expands, approaching the full ambiguity specification in the limit $ $ when the benchmark conditional distributions have full support on their respective identified sets.

 
As discussed in {{cite key="Giacomini_Kitagawa_Read_2025" text="Giacomini et al., 2025"}}, the above specification differs from constructing a KL neighborhood around an unconditional benchmark prior $ _0 ()$ and taking

 _0^KL : = (): D_KL( , | , _0) .

Unlike $_0^KL$, this prior set generally allows the reduced-form marginal to vary and therefore does not exhibit partially identified ambiguity. {{cite key="giacomini2019estimation" text="Giacomini et al., 2019"}} motivate their conditional KL-neighborhood specification as a way to isolate sensitivity to unrevisable prior beliefs. They also show that conditional $$-minimax rules are analytically tractable under $_0^KL$. Our characterization results provide an additional normative justification for their approach, since Theorem implies that $_0^KL$ satisfies Aumann plausibility under any likelihood that set-identifies $$ up to $$, while $ _0^KL$ does not. 

 Another common robust Bayes specification is $$-contamination []hodges1952use. Given a benchmark prior $_0 ()$, set of contamination distributions $Q ^c( )$, and $ [0,1]$, the corresponding prior set takes the form

 _0^ = (1-) _0 + Q,

where $$ controls the degree of ambiguity around the benchmark prior.

In the context of partial identification, {{cite key="giacomini2022uncertain" text="Giacomini et al., 2022"}} propose a model-averaging approach that can be interpreted as $$-contamination, where the benchmark prior comes from a single-prior model and the contamination distributions correspond to a set-identified multiple priors model. To illustrate their approach, suppose the two models share the same reduced-form prior $_0 ()$, and let $q_0( ) ()$ denote the benchmark conditional distribution within each identified set. Let $Q_= ()$ be the set of contamination distributions at each $ $. Given the set of conditional distributions 

 _^ = (1-)q_0( ) + q : q Q_ ,

we can then express the prior set as

 _0^ = (1-) _0 + __0[^1_] = __0 [_^], _^() := _^, 

where $_0 = _ q_0( )_0(d)$. Note that $=0$ corresponds to the Bayesian setting, while $=1$ reduces to the full ambiguity specification. Since $_0^$ is partially identified by $(_0, )$, our characterization result provides a normative justification for its use in conditional $$-minimax decision making.

### Value of Information

 

The preceding examples illustrate how common robust Bayesian specifications can be formulated under partially identified ambiguity. We now show that conditional $$-minimax decision making under partially identified ambiguity also preserves a fundamental property of Bayesian decision making: more informative statistical experiments are more valuable. 

Following {{cite key="Blackwell_original" text="Blackwell, 1951"}} {{cite key="Blackwell_original_2" text="Blackwell, 1953"}}, we now refer to the likelihoods $: (Y)$ as experiments. Given a prior set $_0 ^c()$ and an experiment $$ consistent with $_0$, let $_y^$ denote the posterior set obtained by prior-by-prior updating and the common prior predictive distribution. Given an action set $$ and loss $L: $, we define the value of an experiment as the expected utility (i.e., negative loss) from choosing the optimal conditional $$-minimax action at each data realization, allowing for either deterministic or randomized actions.For non-singleton $_0$, randomization can improve the DM's worst-case payoff, so we have $W__0, A,L() V__0, A,L()$, potentially with strict inequality. With singleton $_0$, both value functions coincide with the usual Bayesian value of information. 

[Value of Information]
 Given $(_0, A,L)$ and an experiment $$ consistent with $_0$, the value of $$ under deterministic and randomized actions, respectively, are 
 
 V__0, , L() & := -_^ ] W__0, ,L() & := -_^ ] ]. 
 

 Next, we define the more informative order over the collection of experiments. The definition is identical to that in the Bayesian setting, capturing the intuition that any information in $_2$ can be generated by adding noise to $_1$ whenever $_1$ is more informative than $_2$.

[More Informative]
 An experiment $_1: (Y_1)$ is more informative than $_2: (Y_2)$ if there exists a kernel $k:Y_1 (Y_2)$ such that
 
 _2 (B )=_Y_1 k(B y_1) _1( dy_1 ), B Y_2, , , .
 

When the prior set $_0$ is a singleton, Blackwell's theorem of informativeness says that the more informative and value function orders are equivalent. The following proposition extends this result to the setting of partially identified ambiguity, where the key step is to reformulate the problem in the Bayesian setting using the reduced-form parameters. As a result, our results admit relatively simple proofs and are different in spirit to much of the existing work that extends Blackwell's theorem to decision making under ambiguity []celen_blackwell, renou_blackwell, li_zhou_blackwell, wang_blackwell. 

 
 
 For any $_1:(Y_1)$ and $_2:(Y_2)$ that set-identify $$ up to a coarsening of $$, the following are equivalent:
 
 $_1$ is more informative than $_2$.
 $V__0, A,L(_1) V__0, A,L(_2)$ for every $(, L)$ and $_0$ partially identified by some $(_0,)$.
 $W__0, A,L(_1) W__0, A,L(_2)$ for every $(, L)$ and $_0$ partially identified by some $(_0,)$.
 
 Moreover, the inequalities hold with equality for singleton $$.

See Appendix .

The above result establishes that Blackwell's ordering of statistical experiments is preserved under conditional $$-minimax with partially identified ambiguity, regardless of whether the DM can randomize over actions. This includes the KL-neighborhood and $$-contamination specifications discussed above. More broadly, Proposition complements our earlier characterization of Aumann plausibility by illustrating how conditional $$-minimax retains desirable properties of Bayesian decision theory under partially identified ambiguity.
 

## Conclusion

 

This paper studies the distinction between ex ante and conditional $$-minimax criteria in robust Bayesian analysis. By providing an ex ante representation of conditional $$-minimax through the joint belief set , we characterize the additional beliefs implicit in conditional decision making. We then introduce Aumann plausibility as the set-valued generalization of the rational expectations property and show that it holds if and only if the DM's prior set exhibits partially identified ambiguity. We interpret this result as suggesting that conditional $$-minimax should only be used under partially identified ambiguity. We further show that common robust Bayesian specifications, including KL-neighborhoods and $$-contamination, can be accommodated within this framework, and that conditional $$-minimax preserves Blackwell's ordering of statistical experiments under partially identified ambiguity. Together, these results provide normative guidance for the use of conditional $$-minimax in robust Bayesian decision making under partial identification.

 
section
section
section

## Rectangularity

 

The distinction between the ex ante and conditional $$-minimax criteria is closely related to the notion of *rectangularity* introduced by {{cite key="ES_recursive" doi="10.1016/S0022-0531(03)00097-8" text="Epstein et al., 2003"}}. Consider the two-period filtration $ _t _t=0^2$ on $ Y$, where $_0$ is trivial, $_1 = (Y)$, and $_2 = _ $. This filtration represents the information structure of our decision problem, where the DM first observes the data and subsequently learns the true parameter. 

Given a set of joint beliefs $ ( Y)$, let $M()$ denote its set of marginal distributions over $Y$, and let $_y$ denote the set of conditional distributions over $$ given the realization of $y$.

[Rectangularity]
A set of joint beliefs $( Y)$ is rectangular with respect to $ _t _t=0^2$ if

 = q_y(d) (dy) : M(), , q_y_y y ,

where $y q_y$ is a measurable probability kernel.

Rectangularity therefore requires that any marginal distribution over $Y$ can be combined with any measurable selection of conditional beliefs from the corresponding posterior sets. Now consider the joint belief set $(_0)$ defined in that corresponds to the ex ante $$-minimax criterion. Let $M$ denote the set of prior predictive distributions induced by $_0$ and the likelihood $$, such that

 M (dy) = _ (dy)_0(d) : _0 _0 .

Note that $M$ is a singleton whenever $(_0, )$ is consistent. The smallest set rectangular with respect to $ _t $ that contains $(_0)$ is its *rectangular hull*, which is given by 

 ^*(_0) := _y(d) (dy): _y _y, , M , , y (_0). 

As in the motivating example of Section , the key distinction is that $(_0)$ requires posterior beliefs across data realizations to arise from a common prior $_0 _0$, while allows them to arise from different priors.

As shown by {{cite key="ES_recursive" doi="10.1016/S0022-0531(03)00097-8" text="Epstein et al., 2003"}}, rectangularity restores dynamic consistency between ex ante and conditional decision making. In particular, we can replicate the argument from the Bayesian case, since

 _: Y _ ^*(_0) _ &= _: Y _ M _ ] & = _ M _ ], 

and the conditional $$-minimax rule minimizes the integrand of the final expression at every $y Y$. This means that any conditional $$-minimax rule is ex ante optimal under -minimax. We can therefore interpret the joint belief set as providing the ex ante foundations of the conditional $$-minimax criterion.

We remark that the robust Bayes literature often refers to the joint prior set $(_0)$ as rectangular without specifying the underlying filtration. This terminology can be misleading, since rectangularity is defined relative to a filtration. In particular, $(_0)$ is rectangular with respect to the filtration $ _t _t=0^2$, where $_0$ is trivial, $_1=()$, and $_2=_$. However, rectangularity with respect to this filtration does not imply rectangularity with respect to $ _t _t=0^2$, which is the relevant information structure with data realizations. In fact, it follows from {{cite key="Ellis_GEB_2018" text="Ellis, 2018"}} that under a full support likelihood, no joint prior set can be rectangular with respect to both $ _t _t=0^2$ and $ _t _t=0^2$ unless $_0$ is a singleton.

## Omitted Proofs

 

0
A.

### Proof of Lemma 
 

Suppose $_0$ is partially identified by $(_0, )$, such that $_0 = __0[_]$. We first show that $_0 ^-1 = _0$ for any $_0 _0$. Fix some $_0 _0$. By definition of Aumann expectations, there exists a measurable selection $ _$ satisfying

 _0(A) = _ _(A) , _0(d), A _.

Since $_ ^c(( ))$ $_0$-almost surely, $_() _ ^-1() = 1$. For any $B _$, $ B$ implies $IS_() ^-1(B)$, while $ B$ implies $IS_() ^-1(B) = $. That is, $_ ^-1(B) = 1_B()$ for $_0$-almost every $$. Plugging into the above expression for $_0$, we obtain

 _0 ^-1(B) = _ _( ^-1(B) ) _0(d) = _ 1_B() , _0(d) = _0(B).

Next, we show that the pair $(_0, )$ is consistent. For any $A $ and $_0 _0$, 

 _ (A ) , _0 (d) & = _ (A ()) , _0(d) & = _ (A ) , (_0 ^-1)(d) & = _ (A ) , _0(d), 

where the last equality follows from the previous result. Since the final term does not depend on the choice of $_0 _0$, we have that $$ and $_0$ are consistent, as desired. $$
 

### Proof of Proposition 

As for the first equality, recall from that

 (_0) & (d, dy) = _0(d) (dy ) : _0 _0 & = (d, dy) = (dy ()) _ _0(d ) _0(d) : _0 _0 & = (d,dy) = _ (dy)_0(d)_0(d) : _0_0 ,

where the last step holds by noting that $_0(d ) _0(d IS_()) = 0$ whenever $() $. 

For the second equality, let $_y$ denote the reduced-form posterior given $y Y$. Since every $_0 _0$ induces the same $_0$, Bayes rule implies

 _y = _ _0(d)_y(d) : _0_0 for $$-a.e. $y$. Then, it follows from that 

 ^*(_0)
 & = _y(d)(dy) : _y_y, , , y & = _ _0,y(d) (dy) _y(d) : _0,y_0, , , y & = _ (dy)_0,y(d)_0(d) : _0,y_0, , , y ,

where the last step follows from the fact that $(dy) _y(d) = (dy ) _0(d)$.

It remains to prove the final characterization of $(_0)$. Since is the rectangular hull of $(_0)$, we immediately have $(_0) ^*^*(_0): Y _^* , , , ^*(,Y) _0 $. As for the reverse inclusion, consider any satisfying the two restrictions, and let $_0 ^*(,Y) _0$. By , every posterior in $_y$ induces the same reduced-form posterior $_y$, and every satisfies

 ^*( ^-1(d ) ,dy) = _y(d)(dy) = _0(d)(dy).

This means that the joint priors in preserve the structural likelihood $( )$, with . Together with $Y _^* $, this implies 

 ^*(dy) = ^*(dy , ()) = ^*(dy () ) = (dy ()) = (dy ), 

in which case , as desired. $$

### Proof of Lemma 

 Fix $y Y$. For any $_0 _0$, there exists a measurable selection $ _$ with $_() = 1$ satisfying $_0(A) = _ _(A) _0(d)$ for all $A _$. Since $_y _0$, any measurable selection of $_$ under $_0$ remains a valid measurable selection under $_y$.
 

Define the predictive density $m(y) _ (y ) _0(d)$, such that $(dy) = m(y) dy$. For $$-almost every $y$, the posterior update of $_0$ is given by

 _y(A) m(y) _A (y ) _0(d) & = m(y) _ _A IS_() (y ) , _(d) , _0( d) & = m(y) _ (y ) _(A) , _0(d) & = _ _(A) , _y(d)

for all $A _$. This implies that $_y __y[_]$, and thus $_y __y[_]$.
 
Conversely, consider arbitrary $ = _ _ , _y(d) __y[_]$ such that $_ _ _()$, $_y$-almost surely. Fix some measurable selection $ ^0_$ and define

 _ = 
 _ & (y ) > 0 ^0_ & 
 

Note that over $S_y : (y ) > 0 $, the measures $_y$ and $_0$ have the same null sets. This means that $ _ _$, $_0$-almost surely, in which case $ _0 _ _ , _0(d) _0$. From above, we know that the Bayesian update of $ _0$ satisfies

 _y(A) = _ _(A) , _y(d) & = _S_y _(A) , _y(d) & = _S_y _(A) , _y(d) = _ _(A) , _y(d) = (A)

for all $A _$. It follows that $ = _y _y$, allowing us to conclude that $_y __y[_]$, and thus $_y = __y[_]$, as desired. $$
 

### Proof of Theorem 
 
($1. 2.$) Let $ _$. Denote the support function corresponding to any $ ^c( )$ by 

 h_(f) _ _ f() , (d), f C_b(),

where $C_b()$ denotes the collection of continuous and bounded $f: $. 

Since $_0$ is partially identified by $(_0, )$, there exists a measurable correspondence $_: ()$ such that $_0 = __0[_]$. Because support functions commute with Aumann expectations for random sets that are almost surely convex []Molchanov_Molinari_2018, it follows that

 __0 _0 _ f() , _0(d) h__0(f) & = h_ __0[_] (f) = __0 .

By Lemma , we know $_y = __y[_]$ for $$-almost every $y Y$. The same argument implies

 __y _y _ f() , _y(d) h_ _y(f) = h___y[_] (f) = __y . 

Consider the joint probability space $( Y, _ , Q)$, where $Q(d, dy) _0() (dy ) = _y(d) (dy)$ by Bayesian updating. Over this joint probability space, we have

 __0 _0 _ f() , _0(d) & = __0 = _Q __y _Y _ f() _y(d) & = __y = _Q.

Now consider any $ = _Y _y , (dy) _$, such that $y _y$ is a measurable selection of the posterior correspondence. We see that for any $f C_b()$, 

 _ f() , (d) & = _Y ( _ f() , _y(d) ) (dy) & _Y ( __y _y _ f() , _y(d) ) (dy) & = _Q ] & = _Q & = __0 _0 _ f() , _0(d).

The Hahn–Banach separation theorem then implies $ _0$, and thus $_ _0$.

Now fix any $_0 _0$. The posterior updates 
$_y$ of $_0$ are in $_Y$, $$-almost surely, so there exists a measurable selection $y _y$ of the posterior correspondence such that $_0 = _Y _y , d$. This implies $_ _0$, so we have that $_ = _0$, as desired. 

(2. $$ 1.) Let $() ( ) (Y)$, such that the canonical reduced-form parameter space is given by $ _ = ()$. By weak continuity of $$, $$ is a separable metric, $$ is a continuous surjection, and the identified sets $IS_() ^-1()$ are closed. 

For any measurable $w: [0,1]$ and $, ' ()$, define the mixture

 _w ' (w ) + ( (1-w) ) ',

such that $( _w ')(d) = w(()) (d) + (1-w(()) '(d)$. We first show that the prior set $_0$ must be closed under this mixture operation with $$-dependent weights.

 
 For any $A $, define $w_A() (A )$. If $_0, _0' _0$, then $_0 _w_A '_0 _0$. 

 Let $_y$ and $_y'$ denote the posterior updates of $_0, _0'$ given $y$. Since $ 1_A(y) _y + 1_A^c(y) _y'$ is a measurable selection of the random set $_Y$ induced by the posterior sets, 
 
 _0'' _Y ( 1_A(y) _y + 1_A^c(y) _y' ) , (dy) _ = _0,
 
 where the last equality holds by assumption of Aumann plausibility. For any $D _$,
 
 _0''(D) & = _A _y(D) , (dy) + _A^c _y'(D) , (dy) & = _D (A ) , _0(d) + _D (A^c ) , _0'(d) & = _D ( w_A )() , _0(d) + _D ( (1-w_A) )() , _0'(d) & = (_0 _w_A '_0 ) (D).
 
 Since our choice of $D$ was arbitrary, we have that $_0 _w_A '_0 = _0'' _0$, as desired.

The preceding lemma tells us that the prior set $_0$ is closed under mixtures using likelihood-induced weights. We define the general collection of measurable weights that preserve membership in $_0$ as

 w : [0,1] : _0 _w '_0 _0, , , , _0, _0' _0 .

The following lemma gathers some basic closure properties about $$.

 
 The following are true:
 
 $w $ implies $1-w $.
 $w, w' $ implies $ww' $.
 $$ is convex.
 If $u,v,w $, then $wu + (1-w) v $.
 If $w_n $ and $w_n w$ pointwise on $$, then $w $.
 

 The first result follows from observing that $_0 _1-w _0' = _0' _w _0$. Next, observe 
 
 (_0 _w _0') _w' _0'
 & = w'(_0 _w _0') + (1-w')_0' & = w'(w_0+(1-w)_0')+(1-w')_0' & = ww'_0+(w'(1-w)+1-w')_0' & = ww'_0+(1-ww')_0' & = _0 _ww' _0',

 so we see that $_0 _w w' _0' = ( _0 _w '_0) _w' '_0$. The second result then follows because $_0 _w '_0 _0$. Convexity of $$ holds because
 
 _0 _ w + (1-) w' '_0 & = ( ( w + (1-) w') ) _0 + ( ( 1 - ( w + (1-) w') ) ) '_0 & = ( ( w ) _0 + (1 - (w )) '_0 ) + (1-) ( ( w' ) _0 + (1 - (w' )) '_0 ) & = (_0 _w '_0) + (1-) (_0 _w' '_0), 
 
 and $ (_0 _w '_0) + (1-) (_0 _w' '_0) _0$ by convexity of $_0$. 

 As for the fourth property, observe that for any $u,v,w $, 
 
 (_0 _u _0') _w (_0 _v _0')
 & = w(_0 _u _0') + (1-w)(_0 _v _0') & = w(u_0+(1-u)_0') + (1-w)(v_0+(1-v)_0') & = (wu+(1-w)v)_0 + (w(1-u)+(1-w)(1-v))_0' & = (wu+(1-w)v)_0 + (1-wu-(1-w)v)_0' & = _0 _wu+(1-w)v _0'.
 
 Since $_0 _u _0', _0 _v _0' _0$, it follows that $wu+(1-w)v $. Finally, $$ inherits weak closedness from $_0$ because $ f , d( _w_n ') f , d( _w ')$ for any $f C_b()$ by dominated convergence.

Define the set $ B _ : 1_B $. We know from taking $A = Y$ in Lemma that $1 $, which implies $ $. The first and second properties in Lemma imply that $$ is closed under complements and finite intersections. Weak closedness then implies $$ is closed under countable intersections, allowing us to conclude that $$ is a $$-algebra. The following lemma establishes that $$ is the collection of all Borel sets $_$.

 
 For any $B _$, we have $ 1_B $. That is, $ = _$.

 Note that the desired result holds if $ : (A )>c $ for every $A $ and $c [0,1)$ since $ (Y)$ and $Y$ is Polish []Aliprantis_Border_2006. Recall from Lemma that $w_A() = (A ) $ for any $A $, in which case it suffices to show that $ 1_ w > c $ for any $ w $ and $c [0,1)$. 
 
 We proceed via a standard polynomial approximation argument. Define $z 2 $, and consider the polynomial 
 
 F(x) = 3x^2 - 2x^3 = x( 1-(1-x)^2) + (1-x)x^2.
 
 Taking $w = z$, $u = 1- (1-z)^2$, and $v = z^2$, since we know that $w,u,v $, Lemma implies $F(z) $. Applying the same argument recursively, we obtain $F^n(z) $ for every $n 1$, where $F^n$ denotes the $n$-fold composition of $F$.

 It is easy to verify that $F(x)$ has three fixed points $x 0, 2, 1 $, where $2$ is unstable while $0,1$ are stable. Since $F$ maps $[0,1]$ into itself, repeated iterations converge to one of the three fixed points, such that
 
 _n F^n(x)
 =
 
 0 & x < 1/2, 1/2 & x = 1/2, 1 & x > 1/2.
 
 
 Since $z()>1/2$ if and only if $ w()>c$, weak closedness of $$ implies $ 1_ w>c + 2 1_ w=c $. We know $$ is closed under multiplication from Lemma , which implies $( 1_ w>c + 2 1_ w=c )^n = 1_ w>c + 2^n 1_ w=c $ for any $n 1$. Since Lemma also tells us that $$ is closed under pointwise convergence, we can conclude that $ 1_ w>c $, as desired. 

For any $B _$, the above lemma and the definition of $$ implies $_0 _ 1_B '_0 _0$ for all $_0, _0' _0$. Define $_0 _0 ^-1$ and $'_0 '_0 ^-1$ as the corresponding reduced-form priors, and observe that 

 1 & = (_0 _ 1_B '_0)() & = _ 1_B(()) , _0(d) + _ 1_B^c(()) , '_0(d) & = _0(B) + '_0(B^c).

Since our choice of $B$ was arbitrary, we have $_0 = '_0$. That is, every $_0 _0$ induces the same reduced form marginal $_0 = _0 ^-1$. 

 
 Define the set of measurable probability kernels $q: ()$ induced by $_0$ as

 = q : () : _ q( ) , _0(d) _0 , , , , q(IS_() ) = 1, , , _0 .

These are the conditional distributions of $_0 _0$ given the identified set $IS_()$. We say that a collection of probability kernels $$ is decomposable if for any $q,q' $ and $B _$, we have $ 1_B q + 1_B^c q' $. 

 
 $$ is decomposable. 

 Suppose $q,q' $ induce $_0,_0'$. Observe that for any $B _$,

 _ ( 1_B q + 1_B^c q' ) _0(d)
 & = _ 1_B() q( ) , _0(d) + _ 1_B^c() q'( ) , _0(d) & = ( 1_B ) _ q( ) , _0(d) + ( 1_B^c ) _ q'( ) , _0(d) & = ( 1_B )_0 + ( 1_B^c )_0'.

The final term equals $_0 _ 1_B '_0$, which we know by Lemma is in $_0$. We thus have that $ 1_B q + 1_B^cq' $, as desired. 

 

 

Because every prior in $_0$ has the reduced-form marginal $_0$, the existence of regular conditional distributions implies that $$ is non-empty. It is also easy to see that $$ inherits the convexity of $_0$. Moreover, $$ is closed under convergence in $_0$-probability by a standard bounded convergence argument.Any convergent sequence $ q^n $ admits a $_0$-a.s. convergent subsequence. Since the identified sets are closed, the limiting kernel remains supported on the corresponding identified sets. By the Bounded Convergence Theorem, the induced priors $_ q^n( ) , _0(d)$ converge weakly, so closedness of $_0$ implies that the limiting kernel belongs to $$. We therefore have that $$ is non-empty, closed, convex, and decomposable. 

The remainder of the proof constructs a correspondence $_:()$ satisfying the conditions in Definition , such that $_0=__0[_]$. We use a Castaing representation argument analogous to that of Theorem 2.1.10 of {{cite key="Molchanov_2017" text="Molchanov et al., 2017"}} (see also Theorem 2.10 in {{cite key="Molchanov_Molinari_2018" text="Kitagawa et al., 2012"}}). Since $$ is a separable metric, the space $L^0__0(())$ of measurable maps from $$ to $()$ (identified up to $_0$-almost sure equality), is separable under convergence in $_0$-probability.

Because $ C$ is a subset of the separable metric space $L^0__0(())$, it admits a countable dense subset. By convexity of $ C$, we can take the rational convex hull of this dense subset to obtain a countable dense collection $ q^n _n1 C$ that is closed under rational convex combinations. Define the correspondence

 _() q^n():n1 ,

where the closure is taken under weak convergence in $()$. The correspondence is measurable because it is the pointwise closure of a countable family of measurable kernels. Moreover, $_$ has closed and convex values because $ q^n _n1$ is closed under rational convex combinations. Finally, since each $q^n$ is supported on $IS_()$ $_0$-almost surely and $IS_()$ is closed, we have $_() ^c( )$, $_0$-almost surely. 

 The measurable selections of $_$ coincide with $$.

 Suppose $q$ is a measurable selection of $_$. Recall that $()$ is a separable metric under weak convergence. Let $d$ denote a metric that induces this topology, and define
 
 n_k () n 1 : d( q( ) , q^n( )) < k , k 1,
 
 which is measurable and finite almost surely. 
 
 Recall from Lemma that $$ is decomposable. For each $k,m 1$, define
 
 q^k,m ( ) _n=1^m 1_ n_k () = n q^n( ) + 1_ n_k() > m q^1( ).
 
 Since $ n_k() = n $ for $n = 1 , , m$ and $ n_k () > m $ form a finite measurable partition of $$, repeated applications of decomposability implies that $q^k,m $. Moreover, we have 
 
 _m q^k,m ( ) = q^n_k()( ), _0
 
 because $n_k()$ is finite $_0$-almost surely. Closedness of $$ then implies $q^n_k()( ) $. Since 
 
 d ( q^n_k() ( ), q( ) ) < k, _0,
 
 we have $q^n_k() q$ in $_0$-probability as $k $, and closedness of $$ implies $q $. 
 

 Conversely, fix some $q $. By density of $ q^n $, there exists some sequence $ q^n_s _s 1$ that converges to $q$ in $_0$-probability. There then exists a subsequence that almost surely converges to $q$, such that $q( ) _()$, $_0$-almost surely. Hence, $q$ is a measurable selection of $_$, as desired. 

By definition of $ C$, integrating any kernel in $ C$ against $_0$ yields a prior in $_0$. Conversely, since every prior in $_0$ has reduced-form marginal $_0$, the existence of regular conditional distributions implies that every prior in $_0$ can be obtained by integrating some kernel in $ C$ against $_0$. We then have 

 _0 & = _ q( ) , _0(d) : q = __0,

where the last equality holds by definition of Aumann expectations. $$

### Proof of Proposition 
 
Fix the reduced-form parameter space $$. The fact that the inequalities in the latter two statements hold with equality for singleton $$ follows from Theorem , since $_1, _2$ set-identify $$ up to a coarsening of $$ and $_0$ is partially identified by $(_0, )$.
 
($1. 2.)$ Suppose the prior set $_0$ is partially identified by $(_0,)$ and consider experiments that set-identify $$ up to a coarsening of $$. By Lemma , the posterior sets satisfy $_y^ = __y^[_]$, where $_y^$ is the reduced-form posterior induced by $_0$ and $$. Define the worst-case conditional expected loss

 (a,)__ _ __ [L(,a) ],

where $_ = _()$ for all $ $. 

By the Aumann expectation representation of $_y^$, we can rewrite the value function as

 V__0, A,L() & = -_^,

which coincides with the value function $V_ _0 , , $ in the standard Bayesian setting with action set $$, state space $$, prior $_0 ()$, and loss $(a,)$. The desired equivalence then follows from Blackwell's original theorem, which says $_1$ is more valuable than $_2$ if and only if $V_ _0 , , (_1) V_ _0 , , (_2)$ for all $(, , _0)$.

$(1. 3.)$ The proof proceeds as in the proof of $1 2$, but now we define the worst-case conditional expected loss as

 (, ) __ _ _ ].

The value function with randomized actions can then be rewritten as

 W__0, , L() = - _^ .

Because $(,)$ is bounded over $( )$ and Blackwell's original theorem extends to the case when the action set is a Polish space []JET_blackwell_infinite, the desired result follows. $$

### Proof of Lemma 

Sufficiency of Aumann plausibility is immediate since it implies $_0^* = _0$. As for necessity, suppose the $_0$-minimax and -minimax criteria induce identical preferences for every loss $L$ and finite action space $$. Recall that we denote the support function corresponding to each $ ^c( )$ by $h_(f) = _ _ f , d$ for any $f C_b()$. Since $_0^*$ is the marginalization of , we know that $_0^* _0$, and thus $h__0() h__0^*()$. If this inequality always holds with equality, the Hahn-Banach separation theorem implies $_0 = _0^*$, so $(_0, )$ satisfies Aumann plausibility.

Now suppose, for a contradiction, there exists some $f C_b()$ at which $h__0 (f) < h__0^* (f)$. Choose some $c $ satisfying $h__0 (f) < c < h__0^* (f)$. Consider the action space $ = a,b $ and loss $L(,a) = f()$ and $L(, b) = c$. Under $_0$-minimax, we have

 __0 _0 __0 = h__0(f) < c = __0 _0 __0 ,

so action $a$ is preferred to action $b$. Under -minimax, we have

 _^* ^*(_0) _^* = h__0^*(f) > c = _^* ^*(_0) _^* ,

so action $b$ is preferred to action $a$. This yields a contradiction, since we have by assumption that the $_0$-minimax and -minimax criteria induce identical preferences over $$. $$

## Bibliography

- {{cite key="Wald_1950_SDT" text="Wald et al., 1950"}} Wald, Abraham (1950). Statistical decision functions Breakthroughs in Statistics: Foundations and Basic Theory
- {{cite key="Stoye_2012_AR" text="Stoye et al., 2012"}} Stoye, J{\"o}rg (2012). New perspectives on statistical decisions under ambiguity Annu. Rev. Econ.
- {{cite key="yata2021optimal" text="Yata et al., 2021"}} Yata, Kohei (2021). Optimal decision rules under partial identification arXiv preprint arXiv:2111.04926
- {{cite key="ishihara2021evidence" text="Ishihara et al., 2021"}} Ishihara, Takuya and Kitagawa, Toru (2021). Evidence aggregation for treatment choice arXiv preprint arXiv:2108.06473
- {{cite key="manski2025identification" text="Manski et al., 2025"}} Manski, Charles F (2025). Identification and statistical decision theory Econometric Theory
- {{cite key="christensen2026optimal" text="Christensen et al., 2026"}} Christensen, Timothy and Moon, Hyungsik Roger and Schorfheide, Frank (2026). Optimal decision rules when payoffs are partially identified Review of Economic Studies
- {{cite key="fernandez2026robust" text="Aradillas Fern{\'a}ndez et al., 2026"}} Aradillas Fern{\'a}ndez, Andr{\'e}s and Montiel Olea, Jos{\'e} Luis and Qiu, Chen and Stoye, J{\"o}rg and Tinda, Serdil (2026). Robust Bayes Treatment Choice with Partial Identification Econometric Theory
- {{cite key="montiel2026decision" text="Montiel Olea et al., 2026"}} Montiel Olea, Jos{\'e} Luis and Qiu, Chen and Stoye, J{\"o}rg (2026). Decision theory for treatment choice problems with partial identification Review of Economic Studies
- {{cite key="chamberlain2000econometric" text="Chamberlain et al., 2000"}} Chamberlain, Gary (2000). Econometric applications of maxmin expected utility Journal of Applied Econometrics
- {{cite key="armstrong2022robust" text="Armstrong et al., 2022"}} Armstrong, Timothy B and Koles{\'a}r, Michal and Plagborg-M{\o}ller, Mikkel (2022). Robust empirical Bayes confidence intervals Econometrica
- {{cite key="giacomini2019estimation" text="Giacomini et al., 2019"}} Giacomini, Raffaella and Kitagawa, Toru and Uhlig, Harald (2019). Estimation under ambiguity
- {{cite key="vilfort2026headline" text="Vilfort et al., 2026"}} Vilfort, Vod (2026). Headline estimation with multiple research designs arXiv preprint arXiv:2609.01943
- {{cite key="vidakovic2000gamma" text="Vidakovic et al., 2000"}} Vidakovic, Brani (2000). $\Gamma$-minimax: a paradigm for conservative robust Bayesians Robust bayesian analysis
- {{cite key="Giacomini_Kitagawa_Read_2025" text="Giacomini et al., 2025"}} Giacomini, Raffaella and Kitagawa, Toru and Read, Matthew (2025). Robust Bayesian Analysis for Econometrics Advances in Economics and Econometrics: Twelfth World Congress
- {{cite key="Molchanov_Molinari_2018" text="Kitagawa et al., 2012"}} Kitagawa, Toru (2012). Estimation and inference for set-identified parameters using posterior lower probability Manuscript, UCL
- {{cite key="molinari2020microeconometrics" text="Molinari et al., 2020"}} Molinari, Francesca (2020). Microeconometrics with partial identification Handbook of econometrics
- {{cite key="Giacomini_Kitagawa_ECTA_2021" text="Giacomini et al., 2021"}} Giacomini, Raffaella and Kitagawa, Toru (2021). Robust Bayesian Inference for Set-Identified Models Econometrica
- {{cite key="ES_recursive" doi="10.1016/S0022-0531(03)00097-8" text="Epstein et al., 2003"}} Larry G. Epstein and Martin Schneider (2003). Recursive multiple-priors Journal of Economic Theory
- {{cite key="GS_MEU" doi="10.1016/0304-4068(89)90018-9" text="Gilboa et al., 1989"}} Itzhak Gilboa and David Schmeidler (1989). Maxmin expected utility with non-unique prior Journal of Mathematical Economics
- {{cite key="Denti_Pomatto_WP_2020" text="Denti et al., 2020"}} Denti, Tommaso and Pomatto, Luciano (2020). Model and Predictive Uncertainty: A Foundation for Smooth Ambiguity Preferences Working Paper
- {{cite key="lim2026dynamically" text="Lim et al., 2026"}} Lim, Cheaheon and Park, Yechan (2026). Dynamically Consistent Statistical Decisions arXiv preprint arXiv:2607.10519
- {{cite key="Hayashi_2011_TD" text="Hayashi et al., 2011"}} Hayashi, Takashi (2011). Context dependence and consistency in dynamic choice under uncertainty: the case of anticipated regret Theory and decision
- {{cite key="giacomini2022uncertain" text="Giacomini et al., 2022"}} Giacomini, Raffaella and Kitagawa, Toru and Volpicella, Alessio (2022). Uncertain identification Quantitative Economics
- {{cite key="Blackwell_original" text="Blackwell, 1951"}} David Blackwell (1951). Comparison of experiments Proceedings of the Second Berkeley Symposium on Mathematical Statistics and Probability
- {{cite key="Blackwell_original_2" text="Blackwell, 1953"}} David Blackwell (1953). Equivalent comparisons of experiments The Annals of Mathematical Statistics
- {{cite key="Ellis_GEB_2018" text="Ellis, 2018"}} Andrew Ellis (2018). On dynamic consistency in ambiguous games Games and Economic Behavior
- {{cite key="Molchanov_2017" text="Molchanov et al., 2017"}} Molchanov, Ilya (2017). Theory of random sets
