---
title: "Evolutionarily stable strategies in stable and periodically fluctuating populations: The Rosenzweig–MacArthur predator–prey model"
year: "2021"
doi: "10.1073/pnas.2017463118"
source_format: "xml"
source_path: "levin_archive/papers/2021KatrinEvolutionarilyStableStrategiesInStableAndPeriodicallyFluctua.xml"
quality: "ok"
quality_reasons: ""
---

# Evolutionarily stable strategies in stable and periodically fluctuating populations: The Rosenzweig–MacArthur predator–prey model

## Abstract

Many evolutionary studies of ecological systems assume, explicitly or implicitly, ecologically stable population dynamics. Ecological analyses typically assume, on the other hand, no evolution. We study a model (using predator–prey dynamics as an example) combining ecology and evolution within the same framework. For this purpose, we use the evolutionarily stable strategies (ESSs) framework, emphasizing that evolutionary change, in general, will occur as a result of mutant strategies being able to invade a population. The significance of our contribution is to derive mathematical conditions for the existence of an ESS in a periodically limit-cycle ecological system.

## Introduction

Natural systems exhibit both ecological and evolutionary dynamics. Nevertheless, many studies focus only on either the ecological or the evolutionary dynamics, assuming the other nonchanging and fixed. There are many excellent exceptions (see, e.g., refs. {{cite key="r1" doi="10.1126/science.1193954" pmid="21273479" label="1" text="Schoener, 2011"}} and {{cite key="r2" label="2" text="Hendry, 2017"}}). Here, we study the ecological and evolutionary dynamics in both ecologically stable as well as periodically fluctuating populations of predator and prey, using the Rosenzweig–MacArthur predator–prey model ({{cite key="r3" label="3" text="Rosenzweig et al., 1963"}}) (see also refs. {{cite key="r4" doi="10.1111/j.1558-5646.1987.tb05771.x" pmid="28563763" label="4" text="Brown et al., 1987"}}{{cite key="r5" doi="10.1111/j.1558-5646.1997.tb05098.x" pmid="28565102" label="5" text="Abrams et al., 1997"}}{{cite key="r6" label="6" text="Abrams, 2001"}}{{cite key="r7" label="7" text="Cortez, 2015"}}{{cite key="r8" label="8" text="Cortez, 2018"}}–{{cite key="r9" doi="10.1007/s00285-020-01504-y" pmid="32419035" label="9" text="Dalziel et al., 2020"}}). Our overall aim is to understand under what conditions evolutionarily stable strategies (ESSs) will exist. Specifically, we focus on evolutionary stability in stable as well as periodically fluctuating ecological systems.

The concept ESS was originally coined by Maynard Smith ({{cite key="r10" label="10" text="Smith, 1972"}}) (see also Smith and Price) ({{cite key="r11" label="11" text="Maynard Smith et al., 1973"}}), as an extension of Hamilton’s ({{cite key="r12" doi="10.1126/science.156.3774.477" pmid="6021675" label="12" text="Hamilton, 1967"}}) “unbeatable strategy.” Maynard Smith ({{cite key="r10" label="10" text="Smith, 1972"}}) defined it as a strategy that, once adopted by a majority of the members of a population, cannot be overturned by any alternative strategy that is initially rare. It is essentially a Nash equilibrium that is evolutionary stable ({{cite key="r13" label="13" text="Hofbauer et al., 1998"}}). The concept of ESS was used initially in behavioral ecology and sociobiology but Lawlor and Smith ({{cite key="r14" label="14" text="Lawlor et al., 1976"}})—see also Roughgarden ({{cite key="r15" doi="10.1016/0040-5809(76)90054-x" pmid="785676" label="15" text="Roughgarden, 1976"}}) and Nowak ({{cite key="r16" label="16" text="Nowak, 2006"}})—extended its use to ecological dynamics of competing populations.

Many ecological systems are characterized by fluctuating dynamics, some of which have periodic fluctuations: the famous lemming and small rodent cycles (see, e.g., refs. {{cite key="r17" doi="10.1038/364232a0" pmid="8321318" label="17" text="Hanski et al., 1993"}}{{cite key="r18" label="18" text="Stenseth, 1999"}}–{{cite key="r19" label="19" text="Henttonen et al., 2017"}}) and the North American hare–lynx cycle (see, e.g., ref. {{cite key="r20" doi="10.1126/science.285.5430.1071" pmid="10446054" label="20" text="Stenseth, 1999"}}). The predator–prey models of the kind presented by Rosenzweig and MacArthur ({{cite key="r17" doi="10.1038/364232a0" pmid="8321318" label="17" text="Hanski et al., 1993"}}) are therefore of broad ecological interest. Several studies have analyzed these—and related—models from an ecoevolutionary perspective ({{cite key="r5" doi="10.1111/j.1558-5646.1997.tb05098.x" pmid="28565102" label="5" text="Abrams et al., 1997"}}, {{cite key="r21" label="21" text="Abrams et al., 1993"}}{{cite key="r22" label="22" text="Abrams et al., 1997"}}{{cite key="r23" pmid="16637488" label="23" text="Abrams, 2006"}}{{cite key="r24" label="24" text="Geritz et al., 1998"}}{{cite key="r25" doi="10.1007/BF02409750" pmid="8691085" label="25" text="Marrow et al., 1996"}}–{{cite key="r26" doi="10.1073/pnas.1317693111" pmid="24799689" label="26" text="Cortez et al., 2014"}}). However, no one has addressed this from an ESS perspective, particularly for the limit-cycle case. This we do in the present contribution.

Models for predatory–prey interactions have played a major role within the field of ecology since the pioneering contribution by Lotka ({{cite key="r27" label="27" text="Lotka, 1910"}}, {{cite key="r28" label="28" text="Lotka, 1925"}}) and Volterra ({{cite key="r29" label="29" text="Volterra, 1926"}}) (see, e.g., ref. {{cite key="r30" label="30" text="Kingsland, 1995"}}). Depending on the choice of parameters, such models are known to accommodate equilibrium populations that are constant or fluctuating (including limit-cycle dynamics).

The biological contribution of this paper will be the theoretical question regarding the existence of ESS in periodically fluctuating populations exemplified by Rosenzweig–MacArthur predator–prey systems. Specifically, we establish sufficient conditions for the existence of ESSs in such models. We consider populations that become stable (constant) over time and periodically fluctuating populations or systems exhibiting stable limit-cycle dynamics. Extending the approach of Reed and Stenseth in ref. {{cite key="r31" doi="10.1016/s0022-5193(84)80154-x" pmid="6482470" label="31" text="Reed et al., 1984"}}, we show that ESSs occur at values of the evolutionary strategies that are local optima of certain functions of the model parameters. We identify these functions and show that they have a similar form for both stable and fluctuating populations. These results are illustrated with a concrete example.

The main mathematical contribution is that we prove Lyapunov stability through an adaptation of classical linearization arguments, variation of parameter formulas, and Floquet-type analysis. The main finding is the case of limit cycles, where we establish stability of two-dimensional limit cycles in a four-dimensional system of ordinary differential equations. Within the approach of Reed and Stenseth ({{cite key="r31" doi="10.1016/s0022-5193(84)80154-x" pmid="6482470" label="31" text="Reed et al., 1984"}}) to evolutionary games and ESS, we then show that these stability results lead to sufficient conditions for ESSs for both types of equilibrium solutions. These sufficient conditions could be of independent interest in game theory.

In section 2, we state the model and results about equilibrium solutions. Then, in section 3, we combine ecology and evolution: evolutionary strategies, an extended ecological model, and the concept of ESS are introduced. The strategies are model parameters that can be changed over time by the populations to ensure a more beneficial evolution, and the extended model includes mutant populations for predators and prey satisfying the same model equations at different (i.e., mutant) values of the strategies. An ESS is introduced as an extension of the definition of Reed and Stenseth ({{cite key="r31" doi="10.1016/s0022-5193(84)80154-x" pmid="6482470" label="31" text="Reed et al., 1984"}}) to include periodically fluctuating populations—it is a choice of evolutionary strategies for which mutant populations cannot survive in the long run. Evolution can be seen as a competition between different species and be modeled as a game ({{cite key="r13" label="13" text="Hofbauer et al., 1998"}}). An ESS is then a Nash equilibrium ({{cite key="r32" label="32" text="Maynard Smith, 1982"}}), in the sense that no population can improve their own survivability acting alone. A game can only move away from an ESS when the original populations change their strategies. An ESS is therefore a type of locally optimal evolutionary strategy for the original populations.

When time becomes large, the populations will approach limit populations, a (stable) equilibrium solution of the model. Examples of equilibrium solutions are constants (limit points) and periodic solutions (limit cycles). In sections 4 and 5, we study such solutions for the extended ecological model. We first observe that equilibrium solutions of the two-population model remain equilibrium solutions in the extended model when the mutant populations are zero. Then, we establish conditions to guarantee the (Lyapunov) stability of these solutions. Stability here means that solutions starting near an equilibrium solution will over time converge to the equilibrium solution. These results extend earlier results for models with two populations. By taking into account the dependence on the strategies in our extended model, we use the stability results and our definition of ESS to give conditions that guarantee ESS. In section 4, we give the results for equilibrium points (constant populations in the limit), and in section 5, we give the results for limit cycles (periodic limit populations). ESSs are shown to occur at values of the evolutionary strategies that are local optima of certain functions of the model parameters. These results are the main contribution of our paper. In section 4, we also discuss examples of functional dependencies that lead to an ESS: loosely speaking, if we take the predation rate to be an increasing bilinear function of the evolutionary strategies, then we find that the rate constants of prey growth and predator mortality have to be decreasing convex functions. We give a concrete example where the latter two rate constants are quadratic functions of the evolutionary strategies.

## The Ecology of Predator–Prey Models

Let x1 and y1 denote the population sizes of prey and predator, respectively. We will assume that the dynamics follow a logistic Gause-type model:ddtx1y1=x1(f1(x1)−y1φ11(x1))y1(−c1+kx1φ11(x1))=F1(x1,y1).[1]Here, the rate of predation is x1y1φ11(x1), where φ11 is given byφ11(x)=ab11+x[2]for positive constants a and b11. The quantity φ11(x)x is referred to in ecological literature as the functional response curve, with a being the saturation point and b the half-saturation constant in the sense that xφ11(x)|x=b11=a/2 ({{cite key="r33" label="33" text="Holling, 1959"}}, {{cite key="r34" label="34" text="Holling, 1959"}}). Furthermore, the predator mortality rate is given by c1y1 for c1>0, and the prey growth rate x1f1(x1) by the commonly used logistic model, wheref1(x)=r11−xK,[3]r1>0 is the rate constant and K>0 the carrying capacity of the prey population. Note that f1 is decreasing, with f1(0)=r1 and f1(K)=0.

This model goes into a long tradition of predator–prey models of the formdxdt=xF(x,y),dydt=yG(x,y),[4]first identified by Kolmogorov ({{cite key="r35" label="35" text="Kolmogorov, 1936"}}) in 1936 (see also ref. {{cite key="r36" label="36" text="Sigmund, 2007"}}). The system in Eq. **1** has been intensively studied in the literature (see, e.g., refs. {{cite key="r37" label="37" text="Cheng, 1981"}}{{cite key="r38" label="38" text="Hsu et al., 1978"}}–{{cite key="r39" label="39" text="Liou et al., 1988"}} and the references therein).

For this system, the first quadrant is an invariant region (i.e., the populations can never become negative). Under some reasonable assumptions, the system has three limit points and up to one limit cycle. These results along with stability results are given in the next theorem (also see Fig. 1).

## Theorem 2.1 (37)

*Assume that*
x1(0)=x0∈(0,K)
*and*
y1(0)=y0∈(0,∞).(a)*Solutions*
(x1(t),y1(t))
*of*
*Eq*. **1**
*are positive and bounded*.(b)*Define*
σ=ak/c1
*and*
x^=b11/(σ−1)
*if*
σ>1. *Then*:(i)*If*
σ≤1
*or*
K≤x^, *then the critical point*
(K,0)
*is asymptotically stable and*limt→∞x1(t)=K,andlimt→∞y1(t)=0.[5](ii)*If*
x^<K≤b11+2x^, *then the critical point*
(x^,ŷ), *with*
ŷ=(r1/a)(1−x^/K)(b11+x^), *is asymptotically stable and*limt→∞x1(t)=x^,andlimt→∞y1(t)=ŷ.[6](iii)*If*
K>b11+2x^, *then*
(x^,ŷ)
*is unstable and there exists exactly one limit cycle in the first quadrant in the*
(x1,y1)
*plane*, *which is an* (*asymptotically*) *stable limit cycle*.

Further properties can be found in *SI Appendix*.

## Evolution: The Extended Ecological Model

Evolutionarily, there is a “conflict” or “arms race” between the predator and the prey regarding predation: the prey “wants” to evolve to avoid being caught by the predator, whereas the predator “wants” to be able to catch prey as efficiently as possible, even when the prey is at low abundance. However, this will come at some costs: we assume that for the prey, a decreased predation rate will lead to a reduced growth rate, whereas for the predator, an increased predation rate may lead to an increased mortality rate. A natural way to analyze this situation is through (differential) game theory and concepts like Nash equilibriums and ESS; we refer to refs. {{cite key="r13" label="13" text="Hofbauer et al., 1998"}}, {{cite key="r14" label="14" text="Lawlor et al., 1976"}}, {{cite key="r40" doi="10.1038/261459a0" pmid="934280" label="40" text="May, 1976"}}, and {{cite key="r41" doi="10.1016/0022-5193(61)90038-8" pmid="13761767" label="41" text="Lewontin, 1961"}} for more information. We will follow the simplified approach of Reed and Stenseth ({{cite key="r31" doi="10.1016/s0022-5193(84)80154-x" pmid="6482470" label="31" text="Reed et al., 1984"}}), an approach explicitly emphasizing that a new mutant will have to establish itself through competition, even though rare initially.

Let α1 and β1 represent the strategies of prey and predator, respectively. All model parameters are assumed to depend on α1 and β1, i.e., different mutations correspond to different values of the various constants in Eqs. **1**–**3**. The idea is that over time, the populations can modify their own strategies in order to increase their chances of survival.

We now make some assumptions about how the different model parameters depend on α1 and β1. We know from, e.g., studies of the hare–lynx cycle ({{cite key="r42" doi="10.1073/pnas.95.26.15430" pmid="9860985" label="42" text="Stenseth, 1998"}}) that the predator and the prey mutually “disagree” on the value of the half-saturation constant; for instance, large b and hence low predation is beneficial for the hare, while the opposite is the case for the lynx. We therefore takeb11=b(α1,β1).To simplify, we then assume that K and k are constants, whiler1=r(α1)andc1=c(β1).We assume the following reasonable constraints/tradeoffs among the parameters under evolution:dr1dα1≤0,dc1dβ1≤0,∂b11∂α1>0,and∂b11∂β1>0.[7]The interpretation is the following: an increase in b11 (which means smaller φ11) should result in both a decrease in r1 and c1. This means that a lower predation rate, which is beneficial for the prey, comes at the cost of lower prey growth rates. Lower predation rates are bad for the predators and are compensated by lower mortality rates. Thus with X1=x1y1, Eq. **1** can be written asddtX1=F1(X1,α1,β1).[8]In this paper, the strategies (i.e., the ecological parameters under evolution) do not depend on X1 or time t.

In the next step, we extend the model to include mutants. Let x1 and y1 denote the original prey and predator populations, respectively, and x2 and y2 denote the corresponding mutant populations. The extended mode then takes the formdx1dt=x1f1(x1+x2)−y1φ11(x1+x2)−y2φ12(x1+x2),[9a]dy1dt=y1−c1+kx1φ11(x1+x2)+kx2φ21(x1+x2),[9b]dx2dt=x2f2(x1+x2)−y1φ21(x1+x2)−y2φ22(x1+x2),[9c]dy2dt=y2−c2+kx1φ12(x1+x2)+kx2φ22(x1+x2),[9d]where for i,j=1,2,φij(x)=abij+x,[10]fi(x)=ri1−xK,[11]and ci,k,a,bij,ri,K are positive constants. Note that the rate of predation of yj upon xi is xiyjφij(x1+x2). Also note thatφij′(x)=−1aφij2(x),φij(x)−φkl(x)=1a(bkl−bij)φij(x)φkl(x),0≤φij(x)≤a/bij and 0≤xφij(x)≤a when x≥0, and 0≤xφij(x)′≤a/bij.

We now introduce evolutionary strategies (α1,β1), (α2,β2) for (x1,y1), (x2,y2), respectively. As before, we assume for i=1,2 thatri=r(αi),ci=c(βi),andbij=b(αi,βj),[12]and require thatdridαi≤0,dcidβi≤0,∂bij∂αi>0,and∂bij∂βj>0.[13]Note that the dependence in i,j is through αi and βj only and that the mutants and original populations satisfy the same model equations, only for different values of the strategies. With X2=x2y2, Eq. **9** can then be rewritten as follows:ddtX1X2=M(X1,X2,α1,β1,α2,β2),[14]where M denotes the right-hand side of Eq. **9**.

## Remark 3.1:

(i)If X^1 is an equilibrium point (stable or not) for Eq. **8**, then (X^1,0) is an equilibrium point for Eq. **14** and

M(X^1,0,α1,β1,α2,β2)=F1(X^1,α1,β1)0.(ii)If γ(t) is a periodic solution (a limit cycle) for Eq. **8**, then (γ(t),0) is a periodic solution for Eq. **14** and

M(γ(t),0,α1,β1,α2,β2)=F1(γ(t),α1,β1)0.(iii)If (α1,β1)=(α2,β2), then by Eq. **12**, ri=r(α1), ci=c(β1), and bij=b(α1,β1) for i,j=1,2, and hence (x1+x2,y1+y2) is a solution to (the nonlinear) Eq. **8**. This is consistent since now there are no mutants, and the populations should then be determined by Eq. **8** alone.

An ESS corresponds to the situation where the original population (x1,y1) cannot be invaded by mutants (x2,y2) when only small evolutionary deviations are allowed.

## Definition 3.2:

Assume we are given an asymptotically stable equilibrium point (limit cycle) X^1 to Eq. **8** with corresponding constant strategy (α^,β^). Then (α^,β^) is called an ESS if (X1,X2)=(X^1,0) is an asymptotically stable equilibrium point (limit cycle) to Eq. **14** for all constant strategies (α^,β^,α2,β2)/=(α^,β^,α^,β^) sufficiently close to (α^,β^,α^,β^).

An ESS has the Nash equilibrium-like property that if (α^,β^) does not change, mutants with strategy (α2,β2)/=(α^,β^) will never survive in the long run.

## Remark 3.3:

The ESS, as defined in *Definition 3.2*, is stable against mutations in one or both populations at the same time. Single population mutations are realized simply by letting the other mutant population be zero over time.

The issue of time scales for the ecological and evolutionary processes is important here (see, e.g., Carroll et al.) ({{cite key="r43" label="43" text="Carroll et al., 2007"}}). The approach of Reed and Stenseth ({{cite key="r31" doi="10.1016/s0022-5193(84)80154-x" pmid="6482470" label="31" text="Reed et al., 1984"}}) emphasizes the ecological interaction between the common wild-type strategy (with its corresponding phenotype) and the rare mutant strategy (with its corresponding phenotype). If the mutant strategy cannot (ecologically) invade the wild-type ecological system, there will be evolutionary stability (here in the form of ESS). If the mutant strategy can invade the wild-type ecological system, it will eventually change into a new one. The result will depend upon many features of the different populations—issues that are beyond our current discussion but are essentially addressed by Dercole et al. ({{cite key="r44" label="44" text="Dercole et al., 2003"}}), Dercole and Rinaldi ({{cite key="r45" label="45" text="Dercole et al., 2008"}}), Doebeli ({{cite key="r46" label="46" text="Doebeli, 2011"}}), and Cortez and Weitz ({{cite key="r26" doi="10.1073/pnas.1317693111" pmid="24799689" label="26" text="Cortez et al., 2014"}}). This all refers to ecological processes and time scales. The overall question being addressed in this contribution is under which conditions will we have evolutionary stability in ecologically varying (periodically fluctuating) systems.

The evolutionary processes and time scales enter in relation to how frequent new mutant strategies appear in the two populations (through the process of mutation and/or invasions)—issues outside of our current discussion. The discussion by Khibnik and Kondrashov ({{cite key="r47" label="47" text="Khibnik et al., 1997"}}) are relevant here.

## Equilibrium Points, Stability, and ESS

*SI Appendix*, Eq. **1** has three equilibrium points: (0,0), (K,0), and (x^,ŷ), whereφ11(x^)x^=c1k,[15a]ŷ=f1(x^)φ11(x^)=kc1f1(x^)x^.[15b]*Theorem 2.1* states that the equilibrium point (x^,ŷ) is asymptotically stable provided σ=akc1>1 and x^<K<b11+2x^, making the eigenvalues λ1,λ2 for Eq. **1** negative. These eigenvalues are also eigenvalues of the full system Eq. **9**.

We show in *SI Appendix* that the eigenvalues λ3 and λ4 for the Jacobi matrix dM of the full system Eq. **9** areλ3=f^2−φ^21ŷ,[16a]λ4=−c2+c1φ^12φ^11.[16b]When λ1,…,λ4 are negative at (x^,ŷ,0,0), then this point is an asymptotically stable equilibrium point for the full system Eq. **14**. We summarize this discussion in the following result.

## Lemma 4.1

*The equilibrium point*
(x^,ŷ,0,0)
*is asymptotically stable if*
σ=ak/c1>1, x^<K<b11+2x^,r2(b21+x^)<r1(b11+x^),andx^(ak−c2)<c2b12.See *SI Appendix*, *Lemma 9.5* and below in *SI Appendix* for a full proof. From this result and our definition of an ESS, we find the following conditions that guarantee an ESS when the system has a stable equilibrium point as the global attractor or omega limit point. In other words, at this ESS the original populations are nearly constant after some time.

## Theorem 4.2 (Conditions for ESS—Equilibrium Point Case)

*Assume*
*Eq*. **12**. *A constant evolutionary strategy*
(α^,β^)
*is an ESS for*
*Eq*. **14**
*if*(i)σ=akc(β^)>1*,*(ii)x^<K<b(α^,β^)+2x^,(iii)*the function*
e1(α2)=r(α2)(1−x^K)(b(α2,β^)+x^)
*has a strict local maximum at the point*
α2=α^,(iv)*the function*
e2(β2)=c(β2)b(α^,β2)(ka−c(β2))−1
*has a strict local minimum at the point*
β2=β^.

## Proof:

Note that by the definition of x^, the second inequality in *Lemma 4.1* can be written as c1b11/(ak−c1)<c2b12/(ak−c2) when ak−c2>0. The result then follows from Eq. **12**, the definition of an ESS, and *Lemma 4.1*.

Now, we consider an example where b, r, and c are given as bilinear, quadratic, and rational functions, respectively, of α and β. In this case, we use *Theorem 4.2* to find the values of the ESS. We also check that Eq. **13** is satisfied near these ESSs.

## Example 4.3:

Assume b(α,β)=Bαβ, c(β)=ak(C1(β−β0)2+C2)/1+C1(β−β0)2+C2, and r(α)=R(α−α0)2 for positive constants B,C1,C2,R,α0,β0. Then, the conditions of Theorem 4.2 are satisfied for (α^,β^), whereα^=ak−c(β^)3ak−c(β^)α0,β^=132β0+β02−3C2C11/2,under the conditionsβ02>3C2C1,1<KBα^β^akc(β^)−1<1+akc(β^).Note that α^∈(0,α0) and β^∈(0,β0). We conclude that (α^,β^) is an ESS for Eq. **14**. From a direct calculation, it now follows thatdrdα(α^)<0,dcdβ(β^)<0,d2rdα2(α^)>0,andd2cdβ2(β^)>0.In other words, the natural relations Eq. **13** hold at the ESS, and the functions r and c are convex decreasing at the ESS (Figs. 2 and 3).

Note that we need C2>0. If C2=0, then β^=β0, c(β^)=0, and dcdβ(β^)=0. However, this is unrealistic since the predator mortality rate constant c must be strictly positive. Eq. **13** is also violated. See *SI Appendix*, *Remark 9.7* for further computations on this example.

Biologically, this example may be interpreted as follows. An ESS will exist when the evolutionary strategies α1 and β1 are linked, respectively, to the logistic growth rate constant r for the prey and the mortality rate constant c for the predator, in a decreasing convex fashion, while at the same time, the predation half-loading constant b is bilinearly increasing.

## Limit Cycles, Stability, and ESS

We now find conditions for when there exist (asymptotically) stable limit-cycle solutions of Eq. **9** with the two last components x2 and y2 equal to 0. Thereafter, we will look at the parameter dependent system Eq. **14** and identify ESSs. When x2 and y2 are identically 0, our model reduces to Eq. **1**. To prove the existence of a limit cycle inside the first quadrant, both the position and the stability of the three equilibrium points (0,0), (K,0), and (x^,ŷ) play an essential role. If there exists a limit cycle inside the first quadrant, it must surround at least one equilibrium point. In our case it must surround (x^,ŷ), which lies in the first quadrant by *Theorem 2.1* if we assume that σ1=akc1>1. By the same theorem, it follows that (x^,ŷ) is a stable node or spiral if K<b11+2x^ and all phase paths inside the first quadrant end up in (x^,ŷ). In this case there cannot exist a limit cycle. If, on the other hand, K>b11+2x^, then there exists at least one limit cycle surrounding (x^,ŷ). To establish the existence of an asymptotically stable limit cycle is much harder than establishing the existence of an asymptotically stable equilibrium point, but the main ideas behind are quite similar.

In ref. {{cite key="r37" label="37" text="Cheng, 1981"}}, it has been shown that every limit cycle surrounding (x^,ŷ) is asymptotically stable. As an immediate consequence it then follows that there is at most one limit cycle in the first quadrant, since an asymptotically stable limit cycle cannot be surrounded by another asymptotically stable limit cycle. The key ingredient in the argument is the following theorem, which is taken from ref. {{cite key="r48" label="48" text="Perko, 2001"}} (Corollary, p. 216) and adjusted to our notation and assumptions.

## Theorem 5.1

*Let*
γ(t)=(x(t),y(t))
*be a periodic solution of*
*Eq*. **1**
*of period*
T, *and assume that the right-hand side of*
*Eq*. **1**, F1, *is continuously differentiable*. *Then*, γ(t)
*is an* (*asymptotically*) *stable limit cycle if*∫0T∇⋅F1(γ(s))ds<0.[17]

## Remark 5.2:

The condition in Eq. **17** in Theorem 5.1 plays a similar role for limit cycles in R2 as checking the eigenvalues to determine the stability of equilibrium points. It is derived by a topological argument that makes it possible to compute the sign of the generalized eigenvalues for the limit cycle of Eq. **1**.

In our case, this condition, which has been checked in ref. {{cite key="r37" label="37" text="Cheng, 1981"}}, reads,∫0Tx(s)f1′(x(s))−y(s)φ11′(x(s))ds=∫0Tx(s)f1′(x(s))+1aφ11(x(s))f1(x(s))ds−∫0T1aφ11(x(s))x′(s)ds=∫0Tx(s)(f1′(x(s))+1aφ11(x(s))f1(x(s)))ds<0.[18]Here, we used that φ11′=−φ112a and xyφ11(x)=xf1(x)−x′. Moreover, the last integral in the second line equals Φ(x(T))−Φ(x(0)) for a Φ satisfying Φ′=φ11 and hence is 0 by the periodicity of x.

Based on the discussion in this section for Eq. **1**, we are going to identify conditions under which the solution Γ(t)=(x(t),y(t),0,0) is an asymptotically stable limit cycle for Eq. **9**. To be more precise, we show strong Lyapunov stability for Γ(t) by looking at it as a perturbation of the asymptotically stable limit cycle γ(t) for Eq. **1**. We follow the same strategy as is used for proving the stability of equilibrium points for a nonlinear system, i.e., one studies first the stability of the linearized system and then uses the variation of parameter formula and Floquet-type arguments to conclude for the nonlinear system.

We have the following result.

## Lemma 5.3

*Assume*
σ=ak/c1>1
*and*
b11+2x^<K. *Then*, *the limit cycle*
Γ(t)=(x(t),y(t),0,0)
*will be asymptotically stable if*∫0T1b21+x(s)1−x(s)Kr2b21+x(s)−r1b11+x(s)ds<0,and∫0Tak−c2b12+x(s)x(s)−c2b12ak−c2ds<0.The proof is given in *SI Appendix*. We then show for which choices of parameters we can have an ESS. By *Definition 3.2* and the discussion in this section, we have the following conditions.

## Theorem 5.4 (Conditions for ESS—The Limit-Cycle Case)

*Assume*
*Eq*. **12***. A constant strategy*
(α^,β^)
*is an ESS for*
*Eq*. **14**
*if*(i)σ=akc(β^)>1,(ii)b(α^,β^)+2x^<K,(iii)*the function*e1(α2)=1T∫0T1b(α2,β^)+x(s)1−x(s)K×r(α2)b(α2,β^)+x(s)−r(α^)b(α^,β^)+x(s)ds*has a strict local maximum at the point*
α2=α^, *and at the same time*(iv)*the function*e2(β2)=1T∫0Tak−c(β2)b(α^,β2)+x(s)x(s)−c(β2)b(α^,β2)ak−c(β2)ds*has a strict local maximum at the point*
β2=β^.

## Proof:

The proof follows from *Lemma 5.3* and the fact that e1(α^)=0=e1(β^) by definition.

With this result, we have given conditions that will ensure the existence of an ESS in a periodically fluctuating population (exhibiting a limit cycle). This is an important contribution of this paper. With empirically derived functions r(α),c(β),b(α,β), we can now give the ESS values of α and β. It is, however, beyond the current contribution to do so.

## Red Queen Type of Continued Evolution or Stasis

Our analysis is related to the issue of Red Queen type of continued evolutionary evolution of stasis (cf. Van Valen) ({{cite key="r49" label="49" text="Van Valen, 1973"}}); see also Schaffer and Rosenzweig ({{cite key="r50" doi="10.1016/0040-5809(78)90008-4" pmid="741394" label="50" text="Schaffer et al., 1978"}}) and Rosenzweig et al. ({{cite key="r51" label="51" text="Rosenzweig et al., 1987"}}). In *Example 4.3*, we have assumed that both the predator and the prey have equal influence on the determination of the overall half-saturation parameter b. For this system, we find that evolution will lead to an ESS without evolutionarily fluctuating dynamics. If the two interacting species (the predator and prey) had asymmetric influence on the overall half-saturation constant, this might not be the case [see, e.g., Nordbotten and Stenseth ({{cite key="r52" doi="10.1073/pnas.1525395113" pmid="26831108" label="52" text="Nordbotten et al., 2016"}})]. A further analysis of this would indeed be worthwhile. The contributions by Dercole and coworkers ({{cite key="r44" label="44" text="Dercole et al., 2003"}}, {{cite key="r45" label="45" text="Dercole et al., 2008"}}), Doebeli ({{cite key="r46" label="46" text="Doebeli, 2011"}}), and Cortez and Weitz ({{cite key="r26" doi="10.1073/pnas.1317693111" pmid="24799689" label="26" text="Cortez et al., 2014"}}) are all important stepping stones in such further analysis.

## Discussion

We establish conditions that guarantee stability of equilibrium solutions of the extended ecological model. This model has four equations, and, for periodic solutions, such a result appears to be previously undescribed. We prove full Lyapunov stability of the periodic solutions. The proof relies on an adaptation of classical linearization arguments, variation of parameter formulas, as well as Floquet-type analysis. The approach of Reed and Stenseth in ref. {{cite key="r31" doi="10.1016/s0022-5193(84)80154-x" pmid="6482470" label="31" text="Reed et al., 1984"}} to evolutionary games and ESS is extended to include fluctuating populations. ESSs are then shown to occur at values of the evolutionary strategies that are local optima of certain functions of the model parameters. We identify these functions and express them in a similar way for both stable and fluctuating populations. A concrete example to illustrate our results is given. Mathematically, these results are obtained from the abovementioned stability results, and our characterizations of ESSs seem to be previously undescribed and could be of independent interest in game theory.

The concept of ESSs was developed with a stable ecological setting in mind. However, typically ecological systems vary in time, often with more or less periodic fluctuations. Predator–prey systems are such examples. If we are to link ecology and evolution, we must allow for varying ecological population fluctuations. With this contribution, we have extended the ESS concept to be applicable for periodically fluctuating ecological systems.

The application of ESS to ecology is similar to the “adaptive dynamics” approach in that it models the time evolution of populations. See Dieckmann et al. ({{cite key="r53" label="53" text="Dieckmann et al., 2007"}}); see also Kang and Fewell ({{cite key="r54" label="54" text="Kang et al., 2015"}}). The “adaptive dynamics” approach focuses on how strategies evolved under changing ecological conditions. The ESS approach, on the other hand, focuses on finding the unbeatable fixed strategy within a population. To our knowledge, it has not been shown before that such unbeatable ESS strategies do exist when the ecological system exhibits a periodically fluctuating dynamics. With this contribution, we derive the mathematical conditions for such fixed ESSs to exist when the ecological system exhibits limit cycle-type dynamics.

By extending the approach presented by Reed and Stenseth ({{cite key="r31" doi="10.1016/s0022-5193(84)80154-x" pmid="6482470" label="31" text="Reed et al., 1984"}}), it furthermore becomes clear that evolution occurs through the ecological process of a variant type being able to invade an ecological system (or population) when it is at its stable state—be this a stable equilibrium or a limit cycle. Whenever such ecological invasion occurs (i.e., the wild type is not an ESS), evolution will occur—and the ecology of the system changes. This emphasizes the interlinkages between ecology and evolution: it is a matter of realizing both that “nothing in biology makes sense except in the light of evolution” ({{cite key="r55" label="55" text="Dobzhansky, 1973"}}) as well as “very little in evolution makes sense except in the light of ecology” ({{cite key="r56" label="56" text="Townsend et al., 2008"}}).

## Supplementary Material

Supplementary File

## Bibliography

- {{cite key="r1" doi="10.1126/science.1193954" pmid="21273479" label="1" text="Schoener et al., 2011"}} Schoener (2011). The newest synthesis: Understanding the interplay of evolutionary and ecological dynamics Science
- {{cite key="r2" label="2" text="Hendry et al., 2017"}} Hendry (2017).  Eco-evolutionary Dynamics
- {{cite key="r3" label="3" text="Rosenzweig et al., 1963"}} Rosenzweig, MacArthur (1963). Graphical representation and stability conditions of predator-prey interaction Am. Nat.
- {{cite key="r4" doi="10.1111/j.1558-5646.1987.tb05771.x" pmid="28563763" label="4" text="Brown et al., 1987"}} Brown, Vincent (1987). Coevolution as an evolutionary game Evolution
- {{cite key="r5" doi="10.1111/j.1558-5646.1997.tb05098.x" pmid="28565102" label="5" text="Abrams et al., 1997"}} Abrams, Matsuda (1997). Prey adaption as a cause of predator-prey cycles Evolution
- {{cite key="r6" label="6" text="Abrams et al., 2001"}} Abrams (2001). Modelling the adaptive dynamics of traits involved in inter- and intraspecific interactions: An assessment of three methods Ecol. Lett.
- {{cite key="r7" label="7" text="Cortez et al., 2015"}} Cortez (2015). Coevolution-driven predator-prey cycles: Predicting the characteristics of eco-coevolutionary cycles using fast-slow dynamical systems theory Theor. Ecol.
- {{cite key="r8" label="8" text="Cortez et al., 2018"}} Cortez (2018). Genetic variation determines which feedbacks drive and alter predator–prey eco-evolutionary cycles Ecol. Monogr.
- {{cite key="r9" doi="10.1007/s00285-020-01504-y" pmid="32419035" label="9" text="Dalziel et al., 2020"}} Dalziel, Thomann, Medlock et al. (2020). Global analysis of a predator-prey model with variable predator search rate J. Math. Biol.
- {{cite key="r10" label="10" text="Smith et al., 1972"}} Smith (1972).  On Evolution
- {{cite key="r11" label="11" text="Maynard et al., 1973"}} Maynard Smith, Price (1973). The logic of animal conflict Nature
- {{cite key="r12" doi="10.1126/science.156.3774.477" pmid="6021675" label="12" text="Hamilton et al., 1967"}} Hamilton (1967). Extraordinary sex ratios Science
- {{cite key="r13" label="13" text="Hofbauer et al., 1998"}} Hofbauer, Sigmund (1998).  Evolutionary Games and Population Dynamics
- {{cite key="r14" label="14" text="Lawlor et al., 1976"}} Lawlor, Smith (1976). The coevolution and stability of competing species Am. Nat.
- {{cite key="r15" doi="10.1016/0040-5809(76)90054-x" pmid="785676" label="15" text="Roughgarden et al., 1976"}} Roughgarden (1976). Resource partitioning among competing species—A coevolutionary approach Theor. Popul. Biol.
- {{cite key="r16" label="16" text="Nowak et al., 2006"}} Nowak (2006).  Evolutionary Dynamics
- {{cite key="r17" doi="10.1038/364232a0" pmid="8321318" label="17" text="Hanski et al., 1993"}} Hanski, Turchin, Korpimäki et al. (1993). Population oscillations of boreal rodents: Regulation by mustelid predators leads to chaos Nature
- {{cite key="r18" label="18" text="Stenseth et al., 1999"}} Stenseth (1999). Population cycles in voles and lemmings: Density dependence and phase dependence in a stochastic world Oikos
- {{cite key="r19" label="19" text="Henttonen et al., 2017"}} Henttonen, Gilg, Ims et al. (2017). Ilkka hanski and small mammals: From shrew metapopulations to vole and lemming cycles Ann. Zool. Fenn.
- {{cite key="r20" doi="10.1126/science.285.5430.1071" pmid="10446054" label="20" text="Stenseth et al., 1999"}} Stenseth (1999). Common dynamic structure of Canada lynx populations within three climatic regions Science
- {{cite key="r21" label="21" text="Abrams et al., 1993"}} Abrams, Matsuda, Harada (1993). Evolutionary unstable fitness maxima and stable fitness minima of continuous traits Evol. Ecol.
- {{cite key="r22" label="22" text="Abrams et al., 1997"}} Abrams, Matsuda (1997). Fitness minimization and dynamic instability as a consequence of predator-prey coevolution Evol. Ecol.
- {{cite key="r23" pmid="16637488" label="23" text="Abrams et al., 2006"}} Abrams (2006). Adaptive change in the resource-exploitation traits of a generalist consumer: The evolution and coexistence of generalists and specialists Evolution
- {{cite key="r24" label="24" text="Geritz et al., 1998"}} Geritz, Kisdi, Meszéna et al. (1998). Evolutionary singular strategies and the adaptive growth and branching of the evolutionary tree Evol. Ecol.
- {{cite key="r25" doi="10.1007/BF02409750" pmid="8691085" label="25" text="Marrow et al., 1996"}} Marrow, Dieckmann, Law (1996). Evolutionary dynamics of predator prey systems: An ecological perspective J. Math. Biol.
- {{cite key="r26" doi="10.1073/pnas.1317693111" pmid="24799689" label="26" text="Cortez et al., 2014"}} Cortez, Weitz (2014). Coevolution can reverse predator-prey cycles Proc. Natl. Acad. Sci. U.S.A.
- {{cite key="r27" label="27" text="Lotka et al., 1910"}} Lotka (1910). Contribution to the theory of periodic reaction J. Phys. Chem.
- {{cite key="r28" label="28" text="Lotka et al., 1925"}} Lotka (1925).  Elements of Physical Biology
- {{cite key="r29" label="29" text="Volterra et al., 1926"}} Volterra (1926). Variazioni e fluttuazioni del numero d’individui in specie animali convivent [in Italian] Mem. Acad. Lincei Roma
- {{cite key="r30" label="30" text="Kingsland et al., 1995"}} Kingsland (1995).  Modeling Nature: Episodes in the History of Population Ecology
- {{cite key="r31" doi="10.1016/s0022-5193(84)80154-x" pmid="6482470" label="31" text="Reed et al., 1984"}} Reed, Stenseth (1984). On evolutionarily stable strategies J. Theor. Biol.
- {{cite key="r32" label="32" text="Maynard et al., 1982"}} Maynard Smith (1982).  Evolution and the Theory of Games
- {{cite key="r33" label="33" text="Holling et al., 1959"}} Holling (1959). The components of predation as revealed by a study of small mammal predation of the European pine sawfly Can. Entomol.
- {{cite key="r34" label="34" text="Holling et al., 1959"}} Holling (1959). Some characteristics of simple types of predation and parasitism Can. Entomol.
- {{cite key="r35" label="35" text="Kolmogorov et al., 1936"}} Kolmogorov (1936). Sulla teoria di volterra della lotta per l’existenza [in Italian] Giornale dell’Istituto Italiano degli Attuari
- {{cite key="r36" label="36" text="Sigmund et al., 2007"}} Sigmund (2007). Kolmogorov and population dynamics Kolmogorov’s Heritage in Mathematics
- {{cite key="r37" label="37" text="Cheng et al., 1981"}} Cheng (1981). Uniqueness of a limit cycle for a predator-prey system SIAM J. Math. Anal.
- {{cite key="r38" label="38" text="Hsu et al., 1978"}} Hsu, Hubbell, Waltman (1978). Competing predators SIAM J. Appl. Math.
- {{cite key="r39" label="39" text="Liou et al., 1988"}} Liou, Cheng (1988). On the uniqueness of a limit cycle for a predator-prey system SIAM J. Math. Anal.
- {{cite key="r40" doi="10.1038/261459a0" pmid="934280" label="40" text="May et al., 1976"}} May (1976). Simple mathematical models with very complicated dynamics Nature
- {{cite key="r41" doi="10.1016/0022-5193(61)90038-8" pmid="13761767" label="41" text="Lewontin et al., 1961"}} Lewontin (1961). Evolution and the theory of games J. Theor. Biol.
- {{cite key="r42" doi="10.1073/pnas.95.26.15430" pmid="9860985" label="42" text="Stenseth et al., 1998"}} Stenseth (1998). From patterns to processes: Phase and density dependencies in the Canadian lynx cycle Proc. Natl. Acad. Sci. U.S.A.
- {{cite key="r43" label="43" text="Carroll et al., 2007"}} Carroll, Hendry, Reznick et al. (2007). Evolution on ecological time-scales Funct. Ecol.
- {{cite key="r44" label="44" text="Dercole et al., 2003"}} Dercole, Irisson, Rinaldi (2003). Bifurcation analysis of a prey-predator coevolution model SIAM J. Appl. Math.
- {{cite key="r45" label="45" text="Dercole et al., 2008"}} Dercole, Rinaldi (2008).  Analysis of Evolutionary Processes: The Adaptive Dynamics Approach and Its Applications
- {{cite key="r46" label="46" text="Doebeli et al., 2011"}} Doebeli (2011).  Adaptive Diversification
- {{cite key="r47" label="47" text="Khibnik et al., 1997"}} Khibnik, Kondrashov (1997). Three mechanisms of red queen dynamics Proc. Roy. Soc. Lond.
- {{cite key="r48" label="48" text="Perko et al., 2001"}} Perko (2001).  Differential Equations and Dynamical Systems
- {{cite key="r49" label="49" text="Van et al., 1973"}} Van Valen (1973). A new evolutionary law Evol. Theor.
- {{cite key="r50" doi="10.1016/0040-5809(78)90008-4" pmid="741394" label="50" text="Schaffer et al., 1978"}} Schaffer, Rosenzweig (1978). Homage to the red queen. I. Coevolution of predators and their victims Theor. Popul. Biol.
- {{cite key="r51" label="51" text="Rosenzweig et al., 1987"}} Rosenzweig, Brown, Vincent (1987). Red queens and ESS: The coevolution of evolutionary rates Evol. Ecol.
- {{cite key="r52" doi="10.1073/pnas.1525395113" pmid="26831108" label="52" text="Nordbotten et al., 2016"}} Nordbotten, Stenseth (2016). Asymmetric ecological conditions favor red-queen type of continued evolution over stasis Proc. Natl. Acad. Sci. U.S.A.
- {{cite key="r53" label="53" text="Dieckmann et al., 2007"}} Dieckmann, Brännström, HilleRisLambers et al. (2007). The adaptive dynamics of community structure Mathematics for Ecology and Environmental Sciences
- {{cite key="r54" label="54" text="Kang et al., 2015"}} Kang, Fewell (2015). Co-evolutionary dynamics of a social parasite-host interaction model: Obligate versus facultative social parasitism Nat. Resour. Model.
- {{cite key="r55" label="55" text="Dobzhansky et al., 1973"}} Dobzhansky (1973). Nothing in biology makes sense except in the light of evolution Am. Biol. Teach.
- {{cite key="r56" label="56" text="Townsend et al., 2008"}} Townsend, Begon, Harper (2008).  Essentials of Ecology
