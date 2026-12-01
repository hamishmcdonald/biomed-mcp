---
title: "Finite Element Simulation of Ionic Electrodiffusion in Cellular Geometries"
year: "2020"
doi: "10.3389/fninf.2020.00011"
source_format: "xml"
source_path: "levin_archive/papers/2020AdaFiniteElementSimulationOfIonicElectrodiffusionInCellular.xml"
quality: "ok"
quality_reasons: ""
---

# Finite Element Simulation of Ionic Electrodiffusion in Cellular Geometries

## Abstract

Mathematical models for excitable cells are commonly based on cable theory, which considers a homogenized domain and spatially constant ionic concentrations. Although such models provide valuable insight, the effect of altered ion concentrations or detailed cell morphology on the electrical potentials cannot be captured. In this paper, we discuss an alternative approach to detailed modeling of electrodiffusion in neural tissue. The mathematical model describes the distribution and evolution of ion concentrations in a geometrically-explicit representation of the intra- and extracellular domains. As a combination of the electroneutral Kirchhoff-Nernst-Planck (KNP) model and the Extracellular-Membrane-Intracellular (EMI) framework, we refer to this model as the KNP-EMI model. Here, we introduce and numerically evaluate a new, finite element-based numerical scheme for the KNP-EMI model, capable of efficiently and flexibly handling geometries of arbitrary dimension and arbitrary polynomial degree. Moreover, we compare the electrical potentials predicted by the KNP-EMI and EMI models. Finally, we study ephaptic coupling induced in an unmyelinated axon bundle and demonstrate how the KNP-EMI framework can give new insights in this setting.

## Introduction

The most common computational models for excitable cells are those based on cable theory (Rall, {{cite key="B43" text="B43"}}; Koch, {{cite key="B30" text="B30"}}). In its standard form, the cable model is based on several simplifying assumptions, most importantly that the extracellular potential and both intracellular and extracellular ion concentrations are constant in space and time. Multi-compartmental neuron models based on cable theory are widely used within the field of neuroscience to simulate large network of interacting neurons (see e.g., Markram et al., {{cite key="B34" doi="10.1016/j.cell.2015.09.029" pmid="26451489" text="B34"}}). In such models, only synaptic interactions between neurons are considered, whereas changes in the extracellular field and extracellular ion concentrations associated with a neuron's activity are assumed to be too small to have any influence on its neighboring neurons (or itself). Although these assumptions are only approximations, the resulting models still give accurate predictions of neuronal electrodynamics in many scenarios. Indeed, concentration changes are often limited by neuronal and glial uptake mechanisms that strive toward maintaining concentrations close to basal levels.

However, there are also many scenarios that involve dramatic changes in extracellular ion concentrations. On a large spatial scale, ion concentration changes are a trademark of several pathological conditions, such as spreading depression or epilepsy (Dietzel et al., {{cite key="B12" doi="10.1002/glia.440020104" pmid="2523337" text="B12"}}; Somjen, {{cite key="B51" doi="10.1152/physrev.2001.81.3.1065" pmid="11427692" text="B51"}}; Syková and Nicholson, {{cite key="B53" doi="10.1152/physrev.00027.2007" pmid="18923183" text="B53"}}; Ayata and Lauritzen, {{cite key="B6" doi="10.1152/physrev.00027.2014" pmid="26133935" text="B6"}}). Extracellular concentration shifts will lead to changes in neuronal reversal potentials, and can thus affect the dynamical properties of the neurons (Kager et al., {{cite key="B29" doi="10.1152/jn.2000.84.1.495" pmid="10899222" text="B29"}}; Øyehaug et al., {{cite key="B39" doi="10.1007/s10827-011-0345-9" pmid="21667153" text="B39"}}; Wei et al., {{cite key="B56" doi="10.1523/JNEUROSCI.0516-14.2014" pmid="25164668" text="B56"}}). Under non-pathological conditions, concentration-dependent, electrodiffusive effects are hypothesized to be important in specific microdomains of the brain (Savtchenko et al., {{cite key="B48" doi="10.1038/nrn.2017.101" pmid="28924257" text="B48"}}). In general, the extracellular ion concentration changes resulting from a neuronal event can be expected to be largest in regions where the extracellular space is small and confined.

Similarly, there are several scenarios where the assumption of a constant extracellular potential may be questionable. For instance, ephaptic interactions have been reported to play a role for neural phenomena taking place at both small and large spatial scales (Holt and Koch, {{cite key="B26" doi="10.1023/A:1008832702585" pmid="10333161" text="B26"}}; Bokil et al., {{cite key="B9" doi="10.1523/JNEUROSCI.21-20-j0004.2001" pmid="11588203" text="B9"}}; Anastassiou et al., {{cite key="B5" doi="10.1038/nn.2727" pmid="21240273" text="B5"}}; Anastassiou and Koch, {{cite key="B4" doi="10.1016/j.conb.2014.09.002" pmid="25265066" text="B4"}}; Goldwyn and Rinzel, {{cite key="B14" doi="10.1152/jn.00780.2015" pmid="26823512" text="B14"}}; Tveito et al., {{cite key="B55" doi="10.3389/fncom.2017.00027" pmid="28484385" text="B55"}}; Han et al., {{cite key="B22" doi="10.1016/j.neuron.2018.09.018" pmid="30293822" text="B22"}}; Shifman and Lewis, {{cite key="B49" doi="10.3389/fninf.2019.00035" pmid="31214004" text="B49"}}). Ephaptic interaction (or coupling) is a coupling between neurons via the extracellular potential, which is hard or impossible to represent under the aforementioned assumption.

The olfactory nerve is one example in which variations in ion concentrations and extracellular potentials may be important. Whereas most axons in the mammalian brain are coated in an insulating layer of *myelin*, the axons in the olfactory nerve are unmyelinated and organized in tight bundles (Doucette, {{cite key="B13" doi="10.1002/ar.1092100214" pmid="6507903" text="B13"}}; Griff et al., {{cite key="B16" doi="10.1016/S0006-8993(00)02291-5" pmid="10825498" text="B16"}}). In view of the tight packing, one might expect large ion concentration variations in the extracellular space between the olfactory nerve axons. Moreover, the olfactory nerve axon arrangement will maximize any ephaptic coupling, with a potential evolutionary purpose (Lowe, {{cite key="B33" doi="10.1016/S0959-4388(03)00092-8" pmid="12965296" text="B33"}}). In addition, diffusion along extracellular ion concentration gradients can generate so-called *diffusion potentials* (Halnes et al., {{cite key="B18" doi="10.1371/journal.pcbi.1005193" pmid="27820827" text="B18"}}; Savtchenko et al., {{cite key="B48" doi="10.1038/nrn.2017.101" pmid="28924257" text="B48"}}; Solbrå et al., {{cite key="B50" doi="10.1101/261107" pmid="30286073" text="B50"}}), which may constitute an additional ephaptic effect on membrane potentials.

There are several computational studies considering ephaptic interaction in the brain. Bokil et al. ({{cite key="B9" doi="10.1523/JNEUROSCI.21-20-j0004.2001" pmid="11588203" text="B9"}}) use a simplified model based on cable theory, and find that an action potential in a single axon can evoke action potentials in neighboring axons. A more detailed model for coupling intra- and extracellular currents is the *Extracellular-Membrane-Intracellular* (EMI) model (Krassowska and Neu, {{cite key="B31" doi="10.1016/S0006-3495(94)80971-3" pmid="8075318" text="B31"}}; Ying and Henriquez, {{cite key="B57" doi="10.1109/TBME.2006.889172" pmid="17405368" text="B57"}}; Agudelo-Toro, {{cite key="B1" text="B1"}}; Agudelo-Toro and Neef, {{cite key="B2" doi="10.1088/1741-2560/10/2/026019" pmid="23503026" text="B2"}}; Tveito et al., {{cite key="B54" doi="10.3389/fphy.2017.00048" text="B54"}},{{cite key="B55" doi="10.3389/fncom.2017.00027" pmid="28484385" text="B55"}}). The EMI model incorporates explicit 3D shapes of the neuron, allowing for morphologically detailed descriptions of the neuropil. However, neither of the aforementioned frameworks explicitly model the ion concentrations and can therefore not capture ephaptic effects due to electrodiffusion, such as diffusive potentials.

The most physically detailed scheme for modeling electrodiffusion is the *Poisson-Nernst-Planck* (PNP) framework (Lopreore et al., {{cite key="B32" doi="10.1529/biophysj.108.132167" pmid="18556758" text="B32"}}; Pods et al., {{cite key="B42" doi="10.1016/j.bpj.2013.05.041" pmid="23823244" text="B42"}}; Holcman and Yuste, {{cite key="B25" doi="10.1038/nrn4022" pmid="26462753" text="B25"}}; Cartailler et al., {{cite key="B10" doi="10.1016/j.physd.2016.09.001" text="B10"}},{{cite key="B11" doi="10.1038/s41598-017-11590-6" pmid="28900187" text="B11"}}; Sacco et al., {{cite key="B47" doi="10.1016/j.apm.2016.10.053" text="B47"}}). The PNP framework is based on explicitly simulating charge relaxation processes taking place at small spatiotemporal scales (~nm and ~ns), and thus requires high resolutions in both time and space. Consequently, applications have been limited to studying dynamics at the ion channel and cell membrane level. An alternative approach is to assume that the bulk tissue is electroneutral, thus circumventing the need for explicit modeling of charge relaxation processes. Models based on the electroneutrality assumption are therefore numerically stable for coarser spatial and temporal resolutions, allowing for longer simulations on larger domains.

On this background, a series of electroneutral models for ionic electrodiffusion have been developed, both for homogenized domains (Mori et al., {{cite key="B35" doi="10.1073/pnas.0801089105" pmid="18434544" text="B35"}}; Halnes et al., {{cite key="B20" doi="10.1371/journal.pcbi.1003386" pmid="24367247" text="B20"}}, {{cite key="B18" doi="10.1371/journal.pcbi.1005193" pmid="27820827" text="B18"}}, {{cite key="B19" doi="10.1152/jn.00976.2016" pmid="28298307" text="B19"}}; Niederer, {{cite key="B37" doi="10.1371/journal.pone.0060323" pmid="23577101" text="B37"}}; Pods, {{cite key="B41" doi="10.3233/JIN-170009" pmid="28891501" text="B41"}}; Solbrå et al., {{cite key="B50" doi="10.1101/261107" pmid="30286073" text="B50"}}), and for domains including an explicit geometrical representation of the cells and of the extracellular space (Mori and Peskin, {{cite key="B36" doi="10.2140/camcos.2009.4.85" text="B36"}}). In particular, Mori and Peskin ({{cite key="B36" doi="10.2140/camcos.2009.4.85" text="B36"}}) presents a finite volume method for solving a system of equations describing cellular electrical activity accounting for both geometrical effects and ion concentration dynamics.

In this paper, we present a variation of the Mori and Peskin ({{cite key="B36" doi="10.2140/camcos.2009.4.85" text="B36"}}) model and introduce a mortar-based finite element formulation of this model. Key advantages of the finite element formulation are (i) the independence of dimension: the same scheme is applicable for one-, two-, or three-dimensional domains (with zero-, one-, or two-dimensional cell membranes/interfaces); (ii) the handling of complicated interface geometries; and (iii) the straightforward use of more accurate, i.e., higher order polynomial schemes. The framework can be viewed as a combination of the EMI framework and the electroneutral *Kirchhoff-Nernst-Planck* (KNP) framework (Solbrå et al., {{cite key="B50" doi="10.1101/261107" pmid="30286073" text="B50"}}), and will henceforth be referred to as the KNP-EMI framework. Previous numerical schemes for the KNP framework are restricted to simplified 1D geometries (Halnes et al., {{cite key="B20" doi="10.1371/journal.pcbi.1003386" pmid="24367247" text="B20"}}, {{cite key="B21" doi="10.1007/978-94-017-9548-7_50" text="B21"}}; Sætra et al., {{cite key="B46" doi="10.1101/2020.01.20.912378" pmid="32348299" text="B46"}}), or components within a hybrid modeling scheme to compute extracellular dynamics (Halnes et al., {{cite key="B18" doi="10.1371/journal.pcbi.1005193" pmid="27820827" text="B18"}}, {{cite key="B19" doi="10.1152/jn.00976.2016" pmid="28298307" text="B19"}}; Solbrå et al., {{cite key="B50" doi="10.1101/261107" pmid="30286073" text="B50"}}).

The KNP-EMI framework can be viewed as an extension of the EMI framework by the explicit modeling of ion concentrations and the effects of ionic electrodiffusion. We here evaluate the effect of these extensions by comparing the KNP-EMI and EMI solutions in idealized axon domains, and find that the solutions are qualitatively similar but differ locally. However, the KNP-EMI simulations give further insights into the importance of extracellular bulk conductivities for ephaptic couplings in neural tissue: KNP-EMI simulations of idealized, unmyelinated axon bundles reveal increased extracellular bulk conductivities and, as a result, a reduced tendency toward induction of action potentials in neighboring axons.

## Methods

We present the governing equations for ionic electrodiffusion in neural tissue with a geometrically explicit representation of the cellular membranes in section 2.1 below. To take full advantage of this framework, a numerical solution scheme capable of efficiently handling three-dimensional, complicated geometries is required. We here propose a novel numerical solution scheme using a mortar finite element method (Bernardi et al., {{cite key="B7" text="B7"}}; Agudelo-Toro and Neef, {{cite key="B2" doi="10.1088/1741-2560/10/2/026019" pmid="23503026" text="B2"}}) and a two-step splitting scheme, described in section 2.2. This solution algorithm flexibly allows for arbitrary geometries and efficient solution of the separate subproblems. Our implementation of this algorithm is openly available at: https://zenodo.org/record/3492075#.XahQOhh9g5k.

## A Mathematical Framework for Electrodiffusion With Explicit Membrane Representation

## Representation of the Computational Domain

We consider *N* domains Ωin⊂ℝd (*d* = 1, 2, 3) for *n* = 1, …, *N* representing disjoint intracellular regions (physiological cells, e.g., neurons) and an extracellular region Ω*e*, and let the complete domain Ω=Ωi1∪⋯∪ΩiN∪Ωe with boundary ∂Ω. See Figure 1 (Right) for an illustration of a sample domain configuration. We denote the cell membrane associated with cell *i**n*, i.e., the boundary of the physiological cell Ωin, by Γ*n*. We assume that Γ*n* ∩ Γ*m* = ∅ for all *n*≠*m* and that Γ*n* ∩ ∂Ω = ∅ (It follows that ∂Ωin∩∂Ωe=∅ for all *n* = 1, …, *N*.). For simplicity and clarity, we present the mathematical model for one intracellular region Ωi1=Ωi with membrane Γ below. The extension to multiple intracellular regions is immediate (but notationally cumbersome).

## Intracellular and Extracellular Governing Equations

We will here derive a system of coupled, time-dependent, non-linear partial differential equations to describe ionic electrodiffusion in this domain. We consider a set of ion species *K*. Typically *K* will include sodium *Na*+, potassium *K*+, and chloride *Cl*-. For each ion species *k* ∈ *K* and each region *r* ∈ {*i, e*}, we model the *ion concentrations* [*k*]*r* : Ω*r* × (0, *T*] → ℝ (mol/m3) and the *electrical potentials* ϕ*r* : Ω*r* × (0, *T*] → ℝ (V). Conservation of ions for the bulk of each region Ω*r* stipulates that

(1)∂[k]r∂t+∇·Jrk=0inΩr,forr∈{i,e},for *t* ∈ (0, *T*]. Here, Jrk:Ωr×(0,T]→ℝd is the regional ion flux density [mol/(m2s)] of ion *k*. To proceed, we invoke the KNP assumption of bulk electroneutrality. In this case, the ion flux densities Jrk satisfy:

(2)-F∑k∈Kzk∇·Jrk=0inΩr,forr∈{i,e},where *z**k* is the valence of ion species *k* and *F* is Faraday's constant. The assumption (2) states that the total net flow of ions (weighted by the respective valences) out of any infinitesimal representative bulk volume is zero. Furthermore, we assume that the each regional ion flux density can be expressed by a Nernst-Planck equation as follows:

(3)Jrk=-Drk∇[k]r-Drkzkψ[k]r∇ϕr,inΩr,r∈{i,e}.Here, Drk denotes the effective diffusion coefficient (m2/s) of ion species *k* in the region *r*. The constant ψ = *RTF*−1 combines Faraday's constant *F*, the absolute temperature *T*, and the gas constant *R*. The ion flux density, i.e., the flow rate of ions per unit area, is thus modeled as the sum of two terms: (i) the diffusive movement of ions due to ionic gradients -Drk∇[k]r and (ii) the ion concentrations that are transported via electrical potential gradients, i.e., the ion migration -Drkzkψ-1[k]r∇ϕr where Drkψ-1 is the electrochemical mobility. This model ignores convective effects, and thus assumes that the underlying material (typically fluid) is at rest. As the potential ϕ*e* is only determined up to a constant in Equations (1–3)„ an additional constraint is required, e.g.,

(4)∫Ωeϕedx=0.By inserting (3) into (2) we recognize (from volume conductor theory) the following expression for the bulk conductivity σ*r*:

(5)σr=Fψ∑k∈KDrk[k]r(zk)2.Notably, the bulk conductivity σ*r* depends on the ion concentrations [*k*]*r* and the diffusion coefficients Drk. Electrodiffusive models without explicit modeling of the ion concentrations typically set the bulk conductivity as a independent parameter (e.g., Krassowska and Neu, {{cite key="B31" doi="10.1016/S0006-3495(94)80971-3" pmid="8075318" text="B31"}}; Bokil et al., {{cite key="B9" doi="10.1523/JNEUROSCI.21-20-j0004.2001" pmid="11588203" text="B9"}}; Tveito et al., {{cite key="B54" doi="10.3389/fphy.2017.00048" text="B54"}}).

Inserting (3) into (1) and into (2), we thus obtain a system of *N*|*K*|+*N* equations (*N*|*K*| parabolic, *N* elliptic) for the *N*|*K*|+*N* unknown scalar fields. The system remains to be closed by appropriate initial conditions, boundary conditions, and importantly interface conditions.

## Interface Conditions

We next turn to modeling the cell membrane currents and membrane potential across the interface Γ. We denote the membrane potential ϕ*M* as the jump in the electrical potential over the membrane:

(6)ϕM=ϕi-ϕeonΓ.We introduce the *total ionic current density*
*I**M* : Γ × (0, *T*) → ℝ [C/(m2s)] across the interface Γ. By definition and by conservation of total charge, we have that

(7)IM≡-F∑k∈KzkJek·ne=F∑k∈KzkJik·ni.where **n***r* denotes the boundary normal pointing out of Ω*r* for *r* ∈ {*i, e*}. Next, we assume that *I**M* consists of two components: (i) a total channel current *I*ch and (ii) a capacitive current *I*cap:

(8)IM=Ich+Icap.We further assume that the total channel current *I*ch is the sum of the ion specific channel currents Ichk:

(9)Ich=∑k∈KIchk,Ichk=Ichk(ϕM,[k]·,…).The channel currents Ichk are subject to modeling. Typical models for Ichk notably includes an synaptic input current *I*syn, leaky passive neuron, Hodgkin-Huxley etc., and will be detailed further below in section 2.1.4. On the other hand, the capacitive current *I*cap is defined over to be the capacitance *C**M* times the rate of change of the voltage (Sterratt et al., {{cite key="B52" doi="10.1017/CBO9780511975899" text="B52"}}), hence:

(10)Icap=CM∂ϕM∂t.Inserting (10) into (8) and rearranging gives the following relation for the membrane potential ϕ*M*:

(11)∂ϕM∂t=1CM(IM-Ich).It remains to specify a set of interface conditions for the specific ion fluxes Jrk·nr for *r* ∈ {*i, e*}. Here, we propose a heuristic approach via ion specific capacitive current modeling. An alternative approach is presented in Mori and Peskin ({{cite key="B36" doi="10.2140/camcos.2009.4.85" text="B36"}}). As for the total current, we assume that the capacitive current can be represented as a sum of ion-associated currents:

(12)Icap=∑k∈KIcapk.Without loss of generality, we let the ion specific capacitive current *I*cap, *r**k* in region Ω*r* at the interface Γ be some fraction αrk of the total capacitive current *I*cap:

(13)Icap,rk=αrkIcap.Specifically, we assume that:

(14)αrk=Drk(zk)2[k]r∑l∈KDrl(zl)2[l]r,and note that ∑k∈Kαrk=1 for *r* ∈ {*i, e*}. By definition of the ion currents and the expression for the capacitive current given by (8), we let the intracellular and extracellular ion fluxes across the membrane be given by:

(15)Jik·ni=Ichk+αik(IM-Ich)Fzk,-Jek·ne=Ichk+αek(IM-Ich)Fzk,for *k* ∈ *K*.

## Modeling Specific Ion Channels

The framework presented thus far allows for general representations of the ion channel current dynamics. In particular, the framework admits different choices of ion specific channel current models Ichk. An advantage of the geometrically explicit framework is that it allows for different channel currents models for individual cells and e.g., geometrically heterogeneous material properties. We here summarize two examples of ion specific channel currents: a passive membrane model (Sterratt et al., {{cite key="B52" doi="10.1017/CBO9780511975899" text="B52"}}) and the Hodgkin-Huxley model (Hodgkin and Huxley, {{cite key="B24" doi="10.1113/jphysiol.1952.sp004764" pmid="12991237" text="B24"}}).

## Passive membrane dynamics

We model the passive membrane channel current for ion species *k* as (Sterratt et al., {{cite key="B52" doi="10.1017/CBO9780511975899" text="B52"}}):

(16)Ichk(ϕM)=gLk(ϕM-Ek),where gLk is a constant leak conductivity, and *E**k* is the ion specific reversal potential, given by

Ek=RTzkFln[k]e[k]i,with valence *z**k*, Faraday's constant *F*, absolute temperature *T*, and gas constant *R*.

## Hodgkin-Huxley membrane dynamics

In order to model active membrane dynamics, we use the standard Hodgkin-Huxley membrane model (Hodgkin and Huxley, {{cite key="B24" doi="10.1113/jphysiol.1952.sp004764" pmid="12991237" text="B24"}}). The ion species under consideration are sodium Na+, potassium K+, and chloride Cl-, and the model additionally introduces three gating variables *m, h, n* associated with sodium channel activation, potassium channel activation, and potassium channel inactivation, respectively. The membrane potential ϕ*M* is then modeled by the following specialization of (11):

(17)∂ϕM∂t=1CM(IM-IchNa-IchK-IchCl),with ion specific membrane channel currents:

(18)IchNa(ϕM)=ḡNam3h(ϕM-ENa),(19)IchK(ϕM)=ḡKn4(ϕM-EK),(20)IchCl(ϕM)=ḡCl(ϕM-ECl).Here, ḡ*k* is the maximal conductivity for ion species *k*. The gating variables are governed by the following ODE:

(21)∂p∂t=αp(ϕM)(1-p)-βp(ϕM)p,for *p* ∈ {*m, h, n*}. The rate constants α*p* and β*p* take the form

(22)αp(ϕM)=p∞(ϕM)/τp,(23)βp(ϕM)=(1-p∞(ϕM))/τp,where *p*∞ is the steady state value for activation and τ*p* is the time constant.

## Initial and Boundary Conditions

We assume that initial conditions are given for all ion concentrations, both intracellularly and extracellularly:

(24)[k]r(x,0)=[k]r0(x)x∈Ωr,r∈{i,e}.Furthermore, we assume that these conditions are compatible with the assumption of bulk electroneutrality, i.e., that the initial state of the system satisfies:

(25)∑k∈Kzk[k]e0=0.In addition, we assume that an initial condition is given for the membrane potential:

(26)ϕM(x,0)=ϕM0(x),x∈Γ.Finally, a set of boundary conditions will close the system. We describe specific boundary conditions in the numerical experiments in section 2.3.

## Summary of Governing Equations

In summary, the mathematical framework for electrodiffusion with explicit geometrical representation of the cell membranes is comprised of the bulk equations (1), (2) with (3), the interface conditions (7), (11) with (6) and (9), and (15) with (14), the initial conditions (24) and (26), and additional boundary conditions. We will refer to this set of equations as the KNP-EMI framework.

## Numerical Methods

To solve the KNP-EMI framework numerically, we consider a finite difference time integration scheme, a splitting scheme, and a mortar finite element method in space. We derive the new finite element scheme and describe the splitting algorithm in the sections below.

## Weak Formulation of the Governing Equations

Multiplying (1) with test functions vrk (for *r* ∈ {*i, e*}), integration over the intracellular and extracellular domains Ω*i* and Ω*e* separately, integration by parts, and inserting (15) for the ion fluxes across the membrane, yields

(27)∫Ωi∂[k]i∂tvik-Jik·∇vikdx+1Fzk∫Γ(Ichk+αik(IM-Ich))vikds=0,(28)∫Ωe∂[k]e∂tvek-Jek·∇vekdx-1Fzk∫Γ(Ichk+αek(IM-Ich))vekds=-∫∂ΩJek·nevekds.Similarly, multiplying (2) by test functions *w**r* for *r* ∈ {*i, e*}, integration by parts and inserting (7) for the total membrane current, yields

(29)F∑k∈Kzk∫ΩiJik·∇widx-∫ΓIMwids=0,(30)F∑k∈Kzk∫ΩeJek·∇wedx+∫ΓIMweds=F∑k∈Kzk∫∂ΩJek·neweds.The zero average constraint (4) is enforced by introducing an additional unknown (a Lagrange multiplier) *c**e* ∈ ℝ along with a test function *d**e* ∈ *R* and letting

(31)∫Ωeϕededx=0.Finally, multiplying (11) by a test function *q*, and integrating over Γ yields

(32)CM∫Γ∂(ϕi-ϕe)∂tqds-∫Γ(IM-Ich)qds=0.We remark that this is a weak formulation of a set of time-dependent, non-linear equations. In particular, recall that *I*ch and Ichk depend on ϕ*M* and [*k*]*r* cf. (9) while αrk depends on [*k*]*r* cf. (14).

To solve this system numerically, we consider the following approximations.

We discretize the time derivatives in (27)–(28) and (32) using a finite difference method.

We approximate Jrk at time *t**n* by the linearized ion flux density [cf. (3)]:
Jrk≈-Drk∇[k]rn-Drkzkψ[k]in-1∇ϕin.

We evaluate αrk at time *t**n* by the previous value [cf. (14)]:
(33)αrk≈Drk(zk)2[k]rn-1∑l∈KDrl(zl)2[l]rn-1.

Moreover, we evaluate *I*ch and the discretization of (32) depending on the choice of ion channel model (cf. section 2.1.4) as follows.

For the passive model, we insert the linear relation given by (16) directly in (27)–(28) and (32). Moreover, the implicit discretization of (32) reads as:
(34)∂(ϕi-ϕe)∂t≈Δt-1(ϕMn-ϕMn-1),

at time *t**n* with ϕMn=ϕin-ϕen and Δ*t* = *t**n* − *t**n*−1.

For the Hodgkin-Huxley model, we use the following two-step splitting procedure. Consider *n* ∈ [1, …, *N*] with *t**n* − *t**n*−1 = Δ*t*, and assume that [k]rn-1 and ϕMn-1 at time step *t**n*−1 are known.

- In the first (ODE) step, we update the membrane potential ϕMn at time step *t**n* by solving the ODE system (17)–(23), with *I**M* set to zero, using 25 explicit (forward) Euler steps of size Δ*t** = Δ*t*/25.

- In the second (PDE) step, we solve for [k]rn, ϕrn and IMn (for *r* ∈ {*i, e*}) in the linear system arising from spatial discretization of (27)–(32), with *I*ch set to zero in (32), and *I*ch approximated by
(35)Ich≈Ich(ϕMn,[k]…n-1),

in (27)–(28), where ϕMn is the membrane potential solution at *t**n* from the ODE step (see section 2.2.2 for details). The implicit discretization of (32) reads as:
(36)∂(ϕi-ϕe)∂t≈Δt-1(ϕMn-ϕMn-1),

where ϕMn=ϕin-ϕen is the membrane potential solution at *t**n* from the ODE step.

The steps are repeated until global end time *t**N* is reached.

## Spatial Discretization

To numerically solve the PDE part of the governing equations defined on the domain Ω = Ω*i*∪Ω*e*, we use a mortar finite element method. We discretize each subdomain Ω*r* by a conforming mesh Tr for *r* ∈ {*i, e*}. We assume that the meshes Ti and Te match at the common interface Γ, and define a (lower-dimensional) mesh TΓ of this interface (cf. Figure 2).

Next, we introduce separate finite element spaces for approximating the unknown fields in the weak formulation (27)–(32), [*k*]*r* : Ω*r* → ℝ, ϕ*r* : Ω*r* → ℝ for *r* ∈ {*i, e*}, *I**m* : Γ → ℝ. We approximate the ion concentrations [*k*]*r* and potentials ϕ*r* using continuous piecewise linear polynomials (linear Lagrange finite elements) over the meshes Tr. These fields thus have degrees of freedom defined on the vertices of the extracellular and intracellular meshes. The Lagrange multiplier *c**e* is approximated using a single real number. Furthermore, the transmembrane current *I**M* is approximated using continuous piecewise linear polynomials over the facet mesh TΓ. We denote the finite element spaces for approximating [*k*]*r* by Vrk, the spaces for approximating ϕ*r* by *W**r* and the spaces for approximating *I**M* by *Q*. Let 〈u,v〉Ω=∫Ωuvdx. For notational simplicity, we denote the approximation of [*k*]*r* by [*k*]*r*, the approximation of ϕ*r* by ϕ*r*, and the approximation of *I**M* by *I**M* below. We here use linear polynomials for concreteness, but the formulation also applies directly for higher order polynomials.

We then solve the PDE step in the two-step splitting scheme described in section 2.2.1 as follows: given [k]rn∈Vrk and ϕMn∈Q at time step *t**n*, and the previously computed Ichk and α*k* [cf. (35) and (33)], find the ion concentrations [k]r∈Vrk, the potentials ϕ*r* ∈ *W**r*, the total transmembrane current density *I**M* ∈ *Q* at time step *t**n*+1 (and the Lagrange multiplier *c**e* ∈ ℝ) such that:

1Δt〈[k]i,vik〉Ωi-〈Jik,∇vik〉Ωi+〈αikFzkIM,vik〉Γ=1Δt〈[k]in,vik〉Ωi-〈Ichk-αikIchFzk,vik〉Γ,1Δt〈[k]e,vek〉Ωe-〈Jek,∇vek〉Ωe-〈αekFzkIM,vek〉Γ=1Δt〈[k]en,vek〉Ωe+〈Ichk-αekIchFzk,vek〉Γ-〈Jek·ne,vek〉∂Ω,F∑k∈Kzk〈Jik,∇wi〉Ωi-〈IM,wi〉Γ=0,F∑k∈Kzk〈Jek,∇we〉Ωe+〈ce,we〉Ωe+〈IM,we〉Γ=F∑k∈Kzk〈Jek·ne,we〉∂Ω,〈ϕe,de〉Ωe=0,1Δt〈ϕi-ϕe,q〉Γ-1CM〈IM,q〉Γ=1Δt〈ϕMn,q〉Γ,for all vik∈Vik, vek∈Vek, *w**i* ∈ *W**i*, *w**e* ∈ *W**e*, *d**e* ∈ ℝ and *q* ∈ *Q*. The ion flux terms on the right-hand side are replaced by appropriate boundary conditions in the subsequent sections.

To evaluate the accuracy of the numerical solutions defined over Ω*r* for *r* ∈ {*i, e*}, we use the standard *L*2 and *H*1 norms denoted by ||·||0 and ||·||1, respectively: for *u* : Ω*r* → ℝ,

||u||02=∫Ωru2dx,||u||12=∫Ωru2+∇u·∇udx.In addition, for *I* : Γ → ℝ, we define the broken *L*2-norm by summing over the *L*2-norms over the mesh cells of the interface mesh TΓ:

||I||0,Γ2=∑f∈TΓ||I|f||02.

## Implementation

The numerical scheme was implemented using a mixed dimensional framework from the FEniCS finite element library (Alnæs et al., {{cite key="B3" doi="10.11588/ans.2015.100.20553" text="B3"}}). The linear systems arising in the numerical experiments were solved using a direct (MUMPS) solver. The code is publicly available at: https://zenodo.org/record/3492075#.XahQOhh9g5k.

## Comparison With EMI Framework

In the numerical experiments comparing the KNP-EMI and the EMI models, the EMI model is discretized using the mortar finite element formulation as presented in Tveito et al. ({{cite key="B55" doi="10.3389/fncom.2017.00027" pmid="28484385" text="B55"}}).

## Computational Models and Parameters

We consider two model set-ups for testing the presented methodology (Model A and B), a model (Model C) for comparing simulation results between the KNP-EMI and EMI frameworks, and a model for studying ephaptic coupling (Model D). The model set-ups are described in detail here. The model parameters are given in Table 1, unless otherwise stated in the text. We assume that all axons in each simulation have the same membrane channel current *I*ch. We denote the spatial coordinates in this and subsequent sections by (*x, y, z*).

## Model A: One Axon With a Passive Membrane Model

For Model A, we consider a two-dimensional domain Ω=Ωi∪Ωe=[0,6.0·10-5]×[0,6.0·10-5] m, with one intracellular domain (cell) Ωi=[6.0·10-6,5.6·10-5]×[2.8·10-5,3.4·10-5] m. We mesh this domain by dividing the domain into *n* × *m* rectangles, with Δ*x* = 6.0·10−5/*n* and Δ*y* = 3.0·10−5/*m*, and dividing each rectangle into two triangles by a diagonal, for a series of Δ*x* = Δ*y* = 2.0·10−6, 1.0·10−6, 5.0·10−7, 2.5·10−7 m. We model *I*ch using the passive model, as described in section 2.1.4, and prescribe a synaptic input *I*syn of the form

(37)Isyn=gsynH(x)et-t0α(ϕM-ENa),where α is the synaptic time constant, *H*(*x*) = {1 for *x* ∈ *Z* and 0 elsewhere} for an interval *Z*. We let *Z* = [5.0 · 1.0−5, 1.0 · 10−5] m, and set *t*0 = 0, gsyn=1.25·103 S/m2. At the exterior boundary ∂Ω, we apply the boundary condition

(38)Jek·ne=0,at∂Ω,describing that no ions can leave or enter the system.

## Model B: One Axon With a Passive Membrane Model and Non-physical Parameters

To evaluate the numerical accuracy of the mortar finite element scheme presented in section 2.2, we construct an analytical solution using the method of manufactured solutions (Roache, {{cite key="B45" text="B45"}}). In particular, we let the analytical solution to (1)–(15) be given by:

(39)[Na]ie=0.7+0.3sin(2πx)sin(2πy)exp(-t),inΩi,[Na]ee=1.0+0.6sin(2πx)sin(2πy)exp(-t),inΩe,[K]ie=0.3+0.3sin(2πx)sin(2πy)exp(-t),inΩi,[K]ee=1.0+0.2sin(2πx)sin(2πy)exp(-t),inΩe,[Cl]ie=1.0+0.6sin(2πx)sin(2πy)exp(-t),inΩi,[Cl]ee=2.0+0.8sin(2πx)sin(2πy)exp(-t),inΩe,ϕie=cos(2πx)cos(2πy)(1+exp(-t)),inΩi,ϕee=cos(2πx)cos(2πy),inΩe,with the passive model *I*ch = ϕ*M* and with *I*syn = 0. We assume that the parameter values all equal one: Cm=Dik=Dek=F=G=R=1, and that *K* = {Na+, K+, Cl−}. We consider a two-dimensional domain Ω = Ω*i*∪Ω*e* = [0, 1] × [0, 1], with one intracellular domain Ω*i* = [0.25, 0.75] × [0.25, 0.75]. The domain is meshed as for Model A (cf. section 2.3.1) for a series of *n* = *m* = 8, 16, 32, 64, 128, 256. In the numerical experiments for this test case, we initially let Δt=164·10-5, and then quarter the timestep in each series. The errors are evaluated at t=264·10-5.

## Model C: Multiple Axons With a Passive Membrane Model

For Model C, we define three different two-dimensional domains: (C1) a domain with one intracellular region (cell), (C2) a domain with two intracellular regions with a distance of 4.0·10−6m in the *y*-direction between the cells, and (C3) a domain with two intracellular regions with a distance of 1.0·10−5m in the *y*-direction between the cells. More precisely, we let

**Model C1:**
Ω=Ωi∪Ωe=[0,1.2·10-4]×[0,1.2·10-4] m, Ωi=[3.5·10-5,8.5·10-5]×[5.7·10-5,6.3·10-5] m.

**Model C2:**
Ω=Ωi1∪Ωi2∪Ωe=[0,1.2·10-4]×[0,1.2·10-4] m, with two cells Ωi1=[3.5·10-5,8.5·10-5]×[5.2·10-5,5.8·10-5] m and Ωi2=[3.5·10-5,8.5·10-5]×[6.2·10-5,6.8·10-5] m.

**Model C3:** Ω as in Model C2 but with Ωi1=[3.5·10-5,8.5·10-5]×[4.9·10-5,5.5·10-5] m and Ωi2=[3.5·10-5,8.5·10-5]×[6.5·10-5,7.1·10-5] m.

The ion channel currents Ichk are modeled using the passive model described in section 2.1.4. The synaptic input current model (37) is applied with gsyn=1.25·103 S/m2, *t*0 = 0, and with *Z* = [3.5·10−5, 4.0·10−5] m for Model C1, Z1=[6.0·10-5,6.5·10-5] m for Model C2, and Z2=[5.5·10-5,6.0·10-5] m for Model C3. At the exterior boundary ∂Ω, we apply the boundary condition (38). In order to compare the KNP-EMI and the EMI framework, we set the bulk conductivity σ*r* in the EMI model by (5) with initial values [k]r0 for the ion concentration [*k*]*r*. Note that σ*r* will generally change over time.

## Model D: Axon Bundle With Active Hodgkin-Huxley Membrane Model

For Model D, we consider a domain Ω=Ωi1∪⋯∪Ωi9∪Ωe=[0,4.0·10-4]·[0,1.4·10-6]×[0,1.4·10-6] m, where 9 cuboidal cells of size 3.9·10−4 × 2.0·10−7 × 2.0·10−7 m are placed uniformly throughout Ω (cf. Figure 1). The distance between the cells is 1.0·10−7 m. The domain is meshed as in section 2.3.1 with Δ*y* = Δ*z* = 1.0·10−7 m and Δ*x* = 1.25·10−6 m. The ion channel currents are modeled using the Hodgkin-Huxley model as described in section 2.1.4. An action potential is induced every 20 ms throughout the simulations by applying the synaptic input current model (37) with *g*syn = 40 S/m2, α = 0.002 s, and *t*0 = 0, 0.02, 0.04 s. We ran two sets of simulations: (1) stimulating, i.e., applying the synaptic current to the membrane of, the middle axon only (axon A in Figure 1), and (2) stimulating the 8 axons around axon A (axons B,C in Figure 1). At the exterior boundary, we apply the boundary condition (38).

## Results

We here present results from numerical experiments using the KNP-EMI framework and the numerical method presented above. We start by assessing the accuracy (Model A and B) and performance (Model A and D) of the numerical method. Next, we compare the KNP-EMI and EMI frameworks in idealized 2D axons (Model C), before we finally investigate ephaptic coupling in unmyelinated axons bundles (Model D). Note that the values in this section are given in physiologically reasonable units for the sake of readability; i.e., the results have been converted from the SI base units, e.g., seconds to milliseconds.

## Numerical Verification and Accuracy

To evaluate the numerical accuracy and convergence of the proposed numerical approach, we consider two sets of experiments. First, we examine the convergence of the model under mesh refinement by visual inspection. Second, we perform a formal convergence analysis for a smooth test case with manufactured solution.

## Inspection of Convergence Under Mesh Refinement

The extracellular potential and sodium (Na+) concentration of Model A for four different mesh resolutions are shown at *t* = 10 ms in Figure 3. The system quickly (after 3 ms) reaches a semi-steady state where the membrane potential does not change notably over time, but there is a slow exchange of sodium (Na+) and potassium (K+) ions due to the leak currents. The extracellular sodium concentration does not appear to change visibly under mesh refinement, and the extracellular potential seems to reach a converged state for the finest mesh resolution. More precisely, the mean relative difference (over time) between the solutions for the finest mesh (Δ*x* = 0.25) and the coarser mesh resolutions Δ*x* = 2.0, Δ*x* = 1.0, and Δ*x* = 0.5 are 4.8·10−5, 4.6·10−6, and 1.6·10−6 for [Na]*e*, respectively, and 2.0·10−2, 2.3·10−3, and 4.3·10−4 for ϕ*e*, respectively, at the point (4, 31). We conclude the differences between the solutions are small and decreasing, indicating convergence of the method.

## Convergence Rates of Numerical Solutions

Using Model B, we analyzed the rates of convergence for the approximations of all solution variables under refinement in space and time. Based on properties of the approximation spaces and the time discretization, the optimal theoretical rate of convergence is 1 in the *H*1-norm and 2 in the *L*2-norm and the broken *L*2-norm. Our numerical findings (Table 2) are in agreement with the theoretically optimal rates. We observe second order convergence in the *L*2-norm for the approximation of the extracellular and intracellular concentrations and potentials, and first order convergence in the *H*1-norm. For the transmembrane ionic current *I**M*, we observe a convergence rate of 1.5 in the broken *L*2-norm. The loss of convergence of ~0.5 for *I**M* is likely due to a lack of smoothness of the interface in the test domain.

## Effect of Boundary Conditions

To examine whether the size of the extracellular space (ECS) affects the solution near the axon, we consider Model C1 with both the default size of the ECS (120 × 120 μm) and with an extended ECS (240 × 240 μm). The axon is placed in the same position in both cases. The two cases do not differ substantially in the extracellular Na+ concentrations or the extracellular potentials near the axon (Figure 4). The maximal difference between the default model and the model with extended extracellular space, measured 2μm above the axon at *t* = 10 ms, for ϕ*e* and [Na]*e* are 6.33·10−3 mV and 5.72·10−6 mM, respectively.

## Numerical Performance

To evaluate the performance and scalability of the implementation of the presented framework, we consider an additional set of experiments measuring the memory usage and CPU timings for simulations of Model A (2D) and D (3D). We observe that the memory usage increases sublinearly with the system size: increasing the system size by a factor of four for Model A leads to an increase in memory of a factor 1−3 (Table 3). We observe that the CPU time for the simulations grows superlinearly with the system size: increasing the system size by a factor of four for Model A leads to an increase in total simulation time of a factor 3−5 (Table 3). This behavior is expected as the linear systems are solved using a direct solver. The total simulation time is dominated by the cost of finite element assembly and linear solves (70–94%). For small system sizes, the time required for finite element assembly is comparable to that of the linear solves. However, for larger system sizes, and especially in 3D, the linear solution time dominates the total simulation cost.

## Comparison of the KNP-EMI and EMI Frameworks in Idealized Axons

The KNP-EMI framework extends the EMI framework by explicitly modeling the ionic concentrations and incorporating ionic electrodiffusion. A key question is when and to what extent the solutions from the two (KNP-EMI and EMI) frameworks differ. To compare the two frameworks, we consider three models (Model C1, C2, and C3) and compare the corresponding solution of the KNP-EMI equations (the KNP-EMI solution) with the solution of the EMI equations (the EMI solution).

We first consider the extracellular potential resulting from stimulating a single axon (Model C1) using the KNP-EMI and EMI frameworks (Figure 5). We observe that the KNP-EMI and EMI solutions are qualitatively very similar: an extracellular potential difference of ~0.12 mV along the length of the axon develops in both (Figures 5A–C).

Next, we compare the extracellular potentials resulting from stimulating two neighboring axons (Model C2 and C3) using the KNP-EMI and the EMI frameworks (Figure 6). The two models differ by the distance between the axons. For Model C2, we again observe that the KNP-EMI and EMI solutions match closely, but differ locally. The maximal difference between the extracellular potential solutions is 0.016 mV (Figures 6A–C). For Model C3, we observe the analogous behavior, but note that the extracellular field is weaker than for Model C2 (Figures 6D–F).

## Ephaptic Coupling in Unmyelinated Axon Bundles

We now turn to explore the effect of ephaptic coupling in an idealized axon bundle with 9 axons using the KNP-EMI framework. We consider two sets of simulations using Model D: (1) stimulating, i.e., applying the synaptic current to the membrane of, the middle axon only (axon A, Figure 1), and (2) stimulating the 8 axons around axon A (axons B,C, Figure 1).

## Electrodiffusion Effects in Unmyelinated Axon Bundles

To investigate ephaptic coupling, we first apply a synaptic current to stimulate the cell membrane of the middle axon of the axon bundle (axon A, Figure 1, Model D). The synaptic current induces a series of action potentials in axon A and also induces substantial changes in the surrounding extracellular potential (Figures 7A,B). The extracellular potential fluctuations further spread to axon B. However, the ephaptic effect on the membrane potential in axon B is relatively small (1–2 mV), and is not sufficient to reach the threshold for inducing an action potential (Figure 7C).

The ephaptic effect is stronger if we simultaneously stimulate the cell membranes of all eight peripheral axons (axons B–C). Again, we observe a series of action potentials in the eight stimulated axons. Moreover, the combined ephaptic currents have a pronounced excitatory effect on axon A, but again fail to induce an action potential there (Figure 7D).

The difference between the EMI and KNP-EMI simulations are due to the time evolution of the intracellular and extracellular ion concentrations, accounted for by the KNP-EMI model but not by the EMI model. For each action potential fired, the Nernst potential will change due to alterations in the ionic concentrations using the KNP-EMI framework (Figure 8), whereas in the EMI framework the Nernst potential is constant.

Our predictions differ from those made in a similar study by Bokil et al. ({{cite key="B9" doi="10.1523/JNEUROSCI.21-20-j0004.2001" pmid="11588203" text="B9"}}), who found that a single active neighbor can induce action potentials in all nearby axons. We hypothesize that the main explanation for these differences is that the bulk conductivities differ between the two studies. Here, in the KNP-EMI framework, the bulk conductivities are functions of the ion concentrations [cf. (5)]. Using realistic values for the intra- and extracellular ion concentrations, we obtained bulk conductivities values of σ*i*≈2.01μS/μm and σ*e*≈1.31 S/m. In contrast, Bokil et al. set the bulk conductivities as free parameters, with σ*i* = 1S/m and σ*e* = 0.1S/m as the corresponding effective bulk conductivities in the EMI model. Tveito et al. ({{cite key="B55" doi="10.3389/fncom.2017.00027" pmid="28484385" text="B55"}}) found that the ephaptic current was inversely proportional to σ*e*, which suggests that the ephaptic current was more than seven times stronger in Bokil et al. ({{cite key="B9" doi="10.1523/JNEUROSCI.21-20-j0004.2001" pmid="11588203" text="B9"}}) than here.

In light of this, we repeated the simulations of the EMI model using the lower effective bulk conductivity values (σ*i* = 1 S/m and σ*e* = 0.1S/m). In this case, simultaneous stimulation of the 8 peripheral axons (B–C) induced an action potential in axon A (Figure 7F). Stimulation of axon A alone did not induce an action potential in the 8 peripheral axons (Figure 7E).

## Discussion

We have presented a finite element-based numerical method for a revised mathematical model of ionic electrodiffusion with explicit geometrical representation of the extracellular space, the intracellular space and the cell membrane. Our numerical scheme is based on the mortar finite element method and is capable of efficiently handling complex geometries in one, two, or three spatial dimensions. Our numerical investigations demonstrate that the scheme is accurate and yields optimal convergence rates in the relevant norms.

Further, we compared the KNP-EMI framework and the EMI framework by computationally studying (i) extracellular fields surrounding passive idealized axons, and (ii) membrane potentials in a bundle of unmyelinated axons under Hodgkin-Huxley membrane mechanisms. The potentials predicted by the two frameworks are essentially identical during the first period (~5 ms) of the simulations, but the predictions later differ due to changes in ion concentrations (only accounted for by the KNP-EMI framework). We note that the strongest ephaptic coupling is due to changes in the Nernst potentials (ionic ephaptic coupling), and not via extracellular potentials (electric ephaptic coupling).

The predictions of ephaptic coupling made in this study differs from those made by Bokil et al. ({{cite key="B9" doi="10.1523/JNEUROSCI.21-20-j0004.2001" pmid="11588203" text="B9"}}) using cable theory. This discrepancy is likely due to differences in the extracellular bulk conductivities. Indeed, an important difference between geometrically explicit frameworks (e.g., PNP, EMI, and KNP-EMI) and homogenized frameworks (e.g., cable theory) is the interpretation of the bulk conductivities σ*i* and σ*e*. In homogenized frameworks based on volume-conductor theory, the bulk conductivity σ is interpreted as the tissue average, i.e., the effective bulk conductivity for currents propagating over distances in brain tissue (Holt and Koch, {{cite key="B26" doi="10.1023/A:1008832702585" pmid="10333161" text="B26"}}; Pettersen and Einevoll, {{cite key="B40" doi="10.1529/biophysj.107.111179" pmid="17921225" text="B40"}}; Reimann et al., {{cite key="B44" doi="10.1016/j.neuron.2013.05.023" pmid="23889937" text="B44"}}). Importantly, this tissue-averaged bulk conductivity is smaller than the actual conductivity of the extracellular solution, largely due to the fact that the extracellular space only constitutes about 20% of the total tissue volume. On the other hand, in the KNP-EMI framework, the bulk conductivities are defined in terms of the local ion concentrations and will thus vary consistently across the domain.

The KNP-EMI framework is comparable to the PNP framework (Lopreore et al., {{cite key="B32" doi="10.1529/biophysj.108.132167" pmid="18556758" text="B32"}}; Pods et al., {{cite key="B42" doi="10.1016/j.bpj.2013.05.041" pmid="23823244" text="B42"}}; Holcman and Yuste, {{cite key="B25" doi="10.1038/nrn4022" pmid="26462753" text="B25"}}; Cartailler et al., {{cite key="B10" doi="10.1016/j.physd.2016.09.001" text="B10"}},{{cite key="B11" doi="10.1038/s41598-017-11590-6" pmid="28900187" text="B11"}}; Sacco et al., {{cite key="B47" doi="10.1016/j.apm.2016.10.053" text="B47"}}) as both frameworks can account for the explicit morphology of neural tissue (Noguchi et al., {{cite key="B38" doi="10.1016/j.neuron.2005.03.015" pmid="15944129" text="B38"}}; Biess et al., {{cite key="B8" doi="10.1103/PhysRevE.76.021922" pmid="17930080" text="B8"}}). The difference between the frameworks is in the way that the electrical potential ϕ is computed. In the more physically detailed PNP framework, ϕ is computed from the Poisson equation ∇2ϕ = −ρ/ϵ, where ρ is the charge density and ϵ is the permittivity of the medium. In neural tissue, the charge relaxation time, i.e., the typical time-scale that ρ varies on, is in the order of 1 ns, and most of the local net charge density is resolved in nanometer thick layers surrounding neuronal membranes (Grodzinsky, {{cite key="B17" text="B17"}}; Gratiy et al., {{cite key="B15" doi="10.1111/ejn.13534" pmid="28177156" text="B15"}}). Hence, simulations on the PNP framework requires a spatiotemporal resolution smaller than nanoseconds and nanometers, and become unstable otherwise. In contrast, the KNP-EMI framework circumvents the need for explicit modeling of charge accumulation near the membrane by assuming bulk electroneutrality, so that all net charge is associated as a membrane charge and not resolved spatially; that is, the membrane interface conditions (6)–(15) ensure that the mesh elements bordering the membrane contain the charges consistent with the membrane potential, regardless of mesh size. The electroneutrality condition has been shown to be a good approximation on spatiotemporal scales larger than micrometers and microseconds (Pods, {{cite key="B41" doi="10.3233/JIN-170009" pmid="28891501" text="B41"}}; Solbrå et al., {{cite key="B50" doi="10.1101/261107" pmid="30286073" text="B50"}}), and the application of it results in a more numerically stable framework for coarser time and space resolutions, allowing for longer simulations on larger domains. The differences between the PNP framework and (bulk-) electroneutral frameworks, such as KNP have been discussed extensively in previous works (Mori and Peskin, {{cite key="B36" doi="10.2140/camcos.2009.4.85" text="B36"}}; Pods, {{cite key="B41" doi="10.3233/JIN-170009" pmid="28891501" text="B41"}}; Solbrå et al., {{cite key="B50" doi="10.1101/261107" pmid="30286073" text="B50"}}).

An example of a phenomenon where large ion concentration changes in brain tissue build up over time, is (cortical) spreading depression. During spreading depression, the extracellular K+ concentration can change from a basal level of 3–5 mM to peak values at tens of mM over a period of several minutes (Somjen, {{cite key="B51" doi="10.1152/physrev.2001.81.3.1065" pmid="11427692" text="B51"}}). As such, we advocate that the KNP-EMI model would be suitable for studying cellular level aspects of spreading depression computationally. However, for simulations of longer duration (>50 ms), the membrane mechanism model should be chosen carefully. The Hodgkin-Huxley formalism used in this paper to describe the membrane mechanisms does not account for the effect of ion pumps and co-transporters, which generally will strive to restore concentrations to baseline. As a consequence, the concentration changes taking place in our simulations are likely overestimates of what could be expected in a real biological system. Adding ion pumps and co-transporters to the membrane model would be relatively straightforward (Hübel and Dahlem, {{cite key="B27" doi="10.1371/journal.pcbi.1003941" pmid="25474648" text="B27"}}; Hübel et al., {{cite key="B28" doi="10.1371/journal.pcbi.1003551" pmid="24784149" text="B28"}}).

In conclusion, the KNP-EMI framework presented in this paper allows for detailed computational studies of the interplay between ion movement, membrane mechanisms and electrical potential in healthy neural tissue and under pathological conditions. The computational expense of KNP-EMI simulations compared to, e.g., homogenized models calls for further research into efficient and scalable solution methods.

## Data Availability Statement

The datasets analyzed for this study are publicly available and can be found at the following source: https://zenodo.org/record/3492075#.XahQOhh9g5k.

## Author Contributions

AE, AS, GE, GH, and MR designed the study, derived the mathematical model and numerical method, and wrote the manuscript. AE and AS developed the software implementation and performed the numerical experiments.

## Conflict of Interest

The authors declare that the research was conducted in the absence of any commercial or financial relationships that could be construed as a potential conflict of interest.

## Acknowledgments

We thank Klas Pettersen (NORA) and Cécile Daversin-Catty (Simula Research Laboratory) for useful discussions.

## Footnotes

**Funding.** This project has received funding from the European Research Council (ERC) under the European Union's Horizon 2020 research and innovation programme under grant agreement 714892 (Waterscales), and from the Research Council of Norway (BIOTEK2021 Digital Life project DigiBrain, project 248828).

## References

Agudelo-Toro A. (2012). Numerical simulations on the biophysical foundations of the neuronal extracellular space (Ph.D. thesis), Niedersächsische Staats-und Universitätsbibliothek Göttingen, Göttingen, Germany.Agudelo-Toro A., Neef A. (2013). Computationally efficient simulation of electrical activity at cell membranes interacting with self-generated and externally imposed electric fields. J. Neural Eng. 10:026019
10.1088/1741-2560/10/2/026019Alnæs M. S., Blechta J., Hake J., Johansson A., Kehlet B., Logg A., et al. (2015). The FEniCS project version 1.5. Archiv. Numer. Softw. 3, 9–23. 10.11588/ans.2015.100.20553Anastassiou C. A., Koch C. (2015). Ephaptic coupling to endogenous electric field activity: why bother?
Curr. Opin. Neurobiol. 31, 95–103. 10.1016/j.conb.2014.09.002Anastassiou C. A., Perin R., Markram H., Koch C. (2011). Ephaptic coupling of cortical neurons. Nat. Neurosci. 14:217. 10.1038/nn.2727Ayata C., Lauritzen M. (2015). Spreading depression, spreading depolarizations, and the cerebral vasculature. Physiol. Rev. 95, 953–993. 10.1152/physrev.00027.2014Bernardi C., Maday Y., Patera A. T. (1993). Domain decomposition by the mortar element method, in Asymptotic and Numerical Methods for Partial Differential Equations With Critical Parameters. NATO ASI Series (Series C: Mathematical and Physical Sciences), Vol. 384, eds Kaper H. G., Garbey M., Pieper G. W. (Dordrecht: Springer; ), 384.Biess A., Korkotian E., Holcman D. (2007). Diffusion in a dendritic spine: the role of geometry. Phys. Rev. E
76:021922. 10.1103/PhysRevE.76.021922Bokil H., Laaris N., Blinder K., Ennis M., Keller A. (2001). Ephaptic interactions in the mammalian olfactory system. J. Neurosci. 21:RC173. 10.1523/JNEUROSCI.21-20-j0004.2001Cartailler J., Schuss Z., Holcman D. (2017a). Analysis of the Poisson-Nernst-Planck equation in a ball for modeling the voltage-current relation in neurobiological microdomains. Phys. D Nonlin Phenom. 339, 39–48. 10.1016/j.physd.2016.09.001Cartailler J., Schuss Z., Holcman D. (2017b). Electrostatics of non-neutral biological microdomains. Sci. Rep. 7:11269. 10.1038/s41598-017-11590-6Dietzel I., Heinemann U., Lux H. (1989). Relations between slow extracellular potential changes, glial potassium buffering, and electrolyte and cellular volume changes during neuronal hyperactivity in cat. Glia
2, 25–44. 10.1002/glia.440020104Doucette J. R. (1984). The glial cells in the nerve fiber layer of the rat olfactory bulb. Anat. Rec. 210, 385–391. 10.1002/ar.1092100214Goldwyn J. H., Rinzel J. (2016). Neuronal coupling by endogenous electric fields: cable theory and applications to coincidence detector neurons in the auditory brain stem. J. Neurophysiol. 115, 2033–2051. 10.1152/jn.00780.2015Gratiy S. L., Halnes G., Denman D., Hawrylycz M. J., Koch C., Einevoll G. T., et al. (2017). From Maxwell's equations to the theory of current-source density analysis. Eur. J. Neurosci. 45, 1013–1023. 10.1111/ejn.13534Griff E. R., Greer C. A., Margolis F., Ennis M., Shipley M. T. (2000). Ultrastructural characteristics and conduction velocity of olfactory receptor neuron axons in the olfactory marker protein-null mouse. Brain Res. 866, 227–236. 10.1016/S0006-8993(00)02291-5Grodzinsky F. (2011). Fields, Forces, and Flows in Biological Systems. London; New York, NY: Garland Science; Taylor & Francis Group.Halnes G., Mäki-Marttunen T., Keller D., Pettersen K. H., Andreassen O. A., Einevoll G. T. (2016). Effect of ionic diffusion on extracellular potentials in neural tissue. PLoS Comput. Biol. 12:e1005193. 10.1371/journal.pcbi.1005193Halnes G., Mäki-Marttunen T., Pettersen K. H., Andreassen O. A., Einevoll G. T. (2017). Ion diffusion may introduce spurious current sources in current-source density (CSD) analysis. J. Neurophysiol. 118, 114–120. 10.1152/jn.00976.2016Halnes G., Østby I., Pettersen K. H., Omholt S. W., Einevoll G. T. (2013). Electrodiffusive model for astrocytic and neuronal ion concentration dynamics. PLoS Comput. Biol. 9:e1003386. 10.1371/journal.pcbi.1003386Halnes G., Østby I., Pettersen K. H., Omholt S. W., Einevoll G. T. (2015). An electrodiffusive formalism for ion concentration dynamics in excitable cells and the extracellular space surrounding them, in Advances in Cognitive Neurodynamics (IV). Advances in Cognitive Neurodynamics, ed Liljenström H. (Dordrecht: Springer; ), 353–360. 10.1007/978-94-017-9548-7_50Han K.-S., Guo C., Chen C. H., Witter L., Osorno T., Regehr W. G. (2018). Ephaptic coupling promotes synchronous firing of cerebellar Purkinje cells. Neuron
100, 564–578. 10.1016/j.neuron.2018.09.018Hille B. (2001). Ion Channels of Excitable Membranes. Vol. 507. Sunderland, MA: Sinauer.Hodgkin A. L., Huxley A. F. (1952). A quantitative description of membrane current and its application to conduction and excitation in nerve. J. Physiol. 117, 500–544. 10.1113/jphysiol.1952.sp004764Holcman D., Yuste R. (2015). The new nanophysiology: regulation of ionic flow in neuronal subcompartments. Nat. Rev. Neurosci. 16:685. 10.1038/nrn4022Holt G., Koch C. (1999). Electrical interactions via the extracellular potential near cell bodies. J. Comput. Neurosci. 6, 169–184. 10.1023/A:1008832702585Hübel N., Dahlem M. A. (2014). Dynamics from seconds to hours in Hodgkin-Huxley model with time-dependent ion concentrations and buffer reservoirs. PLoS Comput. Biol. 10:e1003941. 10.1371/journal.pcbi.1003941Hübel N., Schöll E., Dahlem M. A. (2014). Bistable dynamics underlying excitability of ion homeostasis in neuron models. PLoS Comput. Biol. 10:e1003551. 10.1371/journal.pcbi.1003551Kager H., Wadman W. J., Somjen G. G. (2000). Simulated seizures and spreading depression in a neuron model incorporating interstitial space and ion concentrations. J. Neurophysiol. 84, 495–512. 10.1152/jn.2000.84.1.495Koch C. (1999). Biophysics of Computation: Information Processing in Single Neurons. 1st Edn. New York, NY: Oxford University Press.Krassowska W., Neu J. C. (1994). Response of a single cell to an external electric field. Biophys. J. 66, 1768–1776. 10.1016/S0006-3495(94)80971-3Lopreore C. L., Bartol T. M., Coggan J. S., Keller D. X., Sosinsky G. E., Ellisman M. H., et al. (2008). Computational modeling of three-dimensional electrodiffusion in biological systems: application to the node of Ranvier. Biophys. J. 95, 2624–2635. 10.1529/biophysj.108.132167Lowe G. (2003). Electrical signaling in the olfactory bulb. Curr. Opin. Neurobiol. 13, 476–481. 10.1016/S0959-4388(03)00092-8Markram H., Muller E., Ramaswamy S., Reimann M. W., Abdellah M., Sanchez C. A., et al. (2015). Reconstruction and simulation of neocortical microcircuitry. Cell
163, 456–492. 10.1016/j.cell.2015.09.029Mori Y., Fishman G. I., Peskin C. S. (2008). Ephaptic conduction in a cardiac strand model with 3D electrodiffusion. Proc. Natl. Acad. Sci. U.S.A. 105, 6463–6468. 10.1073/pnas.0801089105Mori Y., Peskin C. (2009). A numerical method for cellular electrophysiology based on the electrodiffusion equations with internal boundary conditions at membranes. Commun. Appl. Math. Comput. Sci. 4, 85–134. 10.2140/camcos.2009.4.85Niederer S. (2013). Regulation of ion gradients across myocardial ischemic border zones: a biophysical modelling analysis. PLoS ONE
8:e60323. 10.1371/journal.pone.00603232+Øyehaug L., Østby I., Lloyd C. M., Omholt S. W., Einevoll G. T. (2012). Dependence of spontaneous neuronal firing and depolarisation block on astroglial membrane transport mechanisms. J. Comput. Neurosci. 32, 147–165. 10.1007/s10827-011-0345-9Pettersen K. H., Einevoll G. T. (2008). Amplitude variability and extracellular low-pass filtering of neuronal spikes. Biophys. J. 94, 784–802. 10.1529/biophysj.107.111179Pods J. (2017). A comparison of computational models for the extracellular potential of neurons. J. Integr. Neurosci. 16, 19–32. 10.3233/JIN-170009Pods J., Schönke J., Bastian P. (2013). Electrodiffusion models of neurons and extracellular space using the Poisson-Nernst-Planck equations-numerical simulation of the intra- and extracellular potential for an axon model. Biophys. J. 105, 242–254. 10.1016/j.bpj.2013.05.041Rall W. (1977). Core conductor theory and cable properties of neurons, in Handbook of Physiology, Chapter 3, eds Kandel E., Brookhardt J., Mountcastle V. M. (Bethesda, MD: American Physiological Society; ), 39–97.Reimann M. W., Anastassiou C. A., Perin R., Hill S. L., Markram H., Koch C. (2013). A biophysically detailed model of neocortical local field potentials predicts the critical role of active membrane currents. Neuron
79, 375–390. 10.1016/j.neuron.2013.05.023Roache P. J. (1998). Verification and Validation in Computational Science and Engineering, Vol. 895. Albuquerque, NM: Hermosa.Sætra M. J., Einevoll G. T., Halnes G. (2020). An electrodiffusive, ion conserving Pinsky-Rinzel model with homeostatic mechanisms. bioRxiv. 10.1101/2020.01.20.912378Sacco R., Airoldi P., Mauri A. G., Jerome J. W. (2017). Three-dimensional simulation of biological ion channels under mechanical, thermal and fluid forces. Appl. Math. Model. 43, 221–251. 10.1016/j.apm.2016.10.053Savtchenko L. P., Poo M. M., Rusakov D. A. (2017). Electrodiffusion phenomena in neuroscience: a neglected companion. Nat. Rev. Neurosci. 18:598. 10.1038/nrn.2017.101Shifman A. R., Lewis J. E. (2019). Elfenn: a generalized platform for modeling ephaptic coupling in spiking neuron models. Front. Neuroinform. 13:35. 10.3389/fninf.2019.00035Solbrå A., Wigdahl B. A., van den Brink, Jonas Anders M.-S. T E. G, Geir H. (2018). A Kirchhoff-Nernst-Planck framework for modeling large scale extracellular electrodiffusion surrounding morphologically detailed neurons. PLoS Comput. Biol. 14:e261107. 10.1101/261107Somjen G. G. (2001). Mechanisms of spreading depression and hypoxic spreading depression-like depolarization. Physiol. Rev. 81, 1065–1096. 10.1152/physrev.2001.81.3.1065Sterratt D., Graham B., Gillies A., Willshaw D. (2011). Principles of Computational Modelling in Neuroscience. Cambridge: Cambridge University Press; 
10.1017/CBO9780511975899Syková E., Nicholson C. (2008). Diffusion in brain extracellular space. Physiol. Rev. 88, 1277–1340. 10.1152/physrev.00027.2007Tveito A., Jæger K. H., Kuchta M., Mardal K.-A., Rognes M. E. (2017a). A cell-based framework for numerical modeling of electrical conduction in cardiac tissue. Front. Phys. 5:48
10.3389/fphy.2017.00048Tveito A., Jæger K. H., Lines G. T., Paszkowski Ł., Sundnes J., Edwards A. G., et al. (2017b). An evaluation of the accuracy of classical models for computing the membrane potential and extracellular potential for neurons. Front. Comput. Neurosci. 11:27. 10.3389/fncom.2017.00027Wei Y., Ullah G., Schiff S. J. (2014). Unification of neuronal spikes, seizures, and spreading depression. J. Neurosci. 34, 11733–11743. 10.1523/JNEUROSCI.0516-14.2014Ying W., Henriquez C. S. (2007). Hybrid finite element method for describing the electrical response of biological cells to applied fields. IEEE Trans. Biomed. Eng. 54, 611–620. 10.1109/TBME.2006.889172

## Associated Data

## Data Availability Statement

The datasets analyzed for this study are publicly available and can be found at the following source: https://zenodo.org/record/3492075#.XahQOhh9g5k.

## Bibliography

- {{cite key="B1" text="B1"}}  (2012). Agudelo-Toro A. (2012). Numerical simulations on the biophysical foundations of the neuronal extracellular space (Ph.D. thesis), Niedersächsische Staats-und Universitätsbibliothek Göttingen, Göttingen, Germany.
- {{cite key="B2" doi="10.1088/1741-2560/10/2/026019" pmid="23503026" text="B2"}}  (2013). Agudelo-Toro A., Neef A. (2013). Computationally efficient simulation of electrical activity at cell membranes interacting with self-generated and externally imposed electric fields. J. Neural Eng. 10:026019
10.1088/1741-2560/10/2/026019
- {{cite key="B3" doi="10.11588/ans.2015.100.20553" text="B3"}}  (2015). Alnæs M. S., Blechta J., Hake J., Johansson A., Kehlet B., Logg A., et al. (2015). The FEniCS project version 1.5. Archiv. Numer. Softw. 3, 9–23. 10.11588/ans.2015.100.20553
- {{cite key="B4" doi="10.1016/j.conb.2014.09.002" pmid="25265066" text="B4"}}  (2015). Anastassiou C. A., Koch C. (2015). Ephaptic coupling to endogenous electric field activity: why bother?
Curr. Opin. Neurobiol. 31, 95–103. 10.1016/j.conb.2014.09.002
- {{cite key="B5" doi="10.1038/nn.2727" pmid="21240273" text="B5"}}  (2011). Anastassiou C. A., Perin R., Markram H., Koch C. (2011). Ephaptic coupling of cortical neurons. Nat. Neurosci. 14:217. 10.1038/nn.2727
- {{cite key="B6" doi="10.1152/physrev.00027.2014" pmid="26133935" text="B6"}}  (2015). Ayata C., Lauritzen M. (2015). Spreading depression, spreading depolarizations, and the cerebral vasculature. Physiol. Rev. 95, 953–993. 10.1152/physrev.00027.2014
- {{cite key="B7" text="B7"}}  (1993). Bernardi C., Maday Y., Patera A. T. (1993). Domain decomposition by the mortar element method, in Asymptotic and Numerical Methods for Partial Differential Equations With Critical Parameters. NATO ASI Series (Series C: Mathematical and Phys
- {{cite key="B8" doi="10.1103/PhysRevE.76.021922" pmid="17930080" text="B8"}}  (2007). Biess A., Korkotian E., Holcman D. (2007). Diffusion in a dendritic spine: the role of geometry. Phys. Rev. E
76:021922. 10.1103/PhysRevE.76.021922
- {{cite key="B9" doi="10.1523/JNEUROSCI.21-20-j0004.2001" pmid="11588203" text="B9"}}  (2001). Bokil H., Laaris N., Blinder K., Ennis M., Keller A. (2001). Ephaptic interactions in the mammalian olfactory system. J. Neurosci. 21:RC173. 10.1523/JNEUROSCI.21-20-j0004.2001
- {{cite key="B10" doi="10.1016/j.physd.2016.09.001" text="B10"}}  (2016). Cartailler J., Schuss Z., Holcman D. (2017a). Analysis of the Poisson-Nernst-Planck equation in a ball for modeling the voltage-current relation in neurobiological microdomains. Phys. D Nonlin Phenom. 339, 39–48. 10.1016/j.physd.2016.09.001
- {{cite key="B11" doi="10.1038/s41598-017-11590-6" pmid="28900187" text="B11"}}  (). Cartailler J., Schuss Z., Holcman D. (2017b). Electrostatics of non-neutral biological microdomains. Sci. Rep. 7:11269. 10.1038/s41598-017-11590-6
- {{cite key="B12" doi="10.1002/glia.440020104" pmid="2523337" text="B12"}}  (1989). Dietzel I., Heinemann U., Lux H. (1989). Relations between slow extracellular potential changes, glial potassium buffering, and electrolyte and cellular volume changes during neuronal hyperactivity in cat. Glia
2, 25–44. 10.1002/glia.440020
- {{cite key="B13" doi="10.1002/ar.1092100214" pmid="6507903" text="B13"}}  (1984). Doucette J. R. (1984). The glial cells in the nerve fiber layer of the rat olfactory bulb. Anat. Rec. 210, 385–391. 10.1002/ar.1092100214
- {{cite key="B14" doi="10.1152/jn.00780.2015" pmid="26823512" text="B14"}}  (2016). Goldwyn J. H., Rinzel J. (2016). Neuronal coupling by endogenous electric fields: cable theory and applications to coincidence detector neurons in the auditory brain stem. J. Neurophysiol. 115, 2033–2051. 10.1152/jn.00780.2015
- {{cite key="B15" doi="10.1111/ejn.13534" pmid="28177156" text="B15"}}  (2017). Gratiy S. L., Halnes G., Denman D., Hawrylycz M. J., Koch C., Einevoll G. T., et al. (2017). From Maxwell's equations to the theory of current-source density analysis. Eur. J. Neurosci. 45, 1013–1023. 10.1111/ejn.13534
- {{cite key="B16" doi="10.1016/S0006-8993(00)02291-5" pmid="10825498" text="B16"}}  (2000). Griff E. R., Greer C. A., Margolis F., Ennis M., Shipley M. T. (2000). Ultrastructural characteristics and conduction velocity of olfactory receptor neuron axons in the olfactory marker protein-null mouse. Brain Res. 866, 227–236. 10.1016/S
- {{cite key="B17" text="B17"}}  (2011). Grodzinsky F. (2011). Fields, Forces, and Flows in Biological Systems. London; New York, NY: Garland Science; Taylor & Francis Group.
- {{cite key="B18" doi="10.1371/journal.pcbi.1005193" pmid="27820827" text="B18"}}  (2016). Halnes G., Mäki-Marttunen T., Keller D., Pettersen K. H., Andreassen O. A., Einevoll G. T. (2016). Effect of ionic diffusion on extracellular potentials in neural tissue. PLoS Comput. Biol. 12:e1005193. 10.1371/journal.pcbi.1005193
- {{cite key="B19" doi="10.1152/jn.00976.2016" pmid="28298307" text="B19"}}  (2017). Halnes G., Mäki-Marttunen T., Pettersen K. H., Andreassen O. A., Einevoll G. T. (2017). Ion diffusion may introduce spurious current sources in current-source density (CSD) analysis. J. Neurophysiol. 118, 114–120. 10.1152/jn.00976.2016
- {{cite key="B20" doi="10.1371/journal.pcbi.1003386" pmid="24367247" text="B20"}}  (2013). Halnes G., Østby I., Pettersen K. H., Omholt S. W., Einevoll G. T. (2013). Electrodiffusive model for astrocytic and neuronal ion concentration dynamics. PLoS Comput. Biol. 9:e1003386. 10.1371/journal.pcbi.1003386
- {{cite key="B21" doi="10.1007/978-94-017-9548-7_50" text="B21"}}  (2015). Halnes G., Østby I., Pettersen K. H., Omholt S. W., Einevoll G. T. (2015). An electrodiffusive formalism for ion concentration dynamics in excitable cells and the extracellular space surrounding them, in Advances in Cognitive Neurodynamics
- {{cite key="B22" doi="10.1016/j.neuron.2018.09.018" pmid="30293822" text="B22"}}  (2018). Han K.-S., Guo C., Chen C. H., Witter L., Osorno T., Regehr W. G. (2018). Ephaptic coupling promotes synchronous firing of cerebellar Purkinje cells. Neuron
100, 564–578. 10.1016/j.neuron.2018.09.018
- {{cite key="B23" text="B23"}}  (2001). Hille B. (2001). Ion Channels of Excitable Membranes. Vol. 507. Sunderland, MA: Sinauer.
- {{cite key="B24" doi="10.1113/jphysiol.1952.sp004764" pmid="12991237" text="B24"}}  (1952). Hodgkin A. L., Huxley A. F. (1952). A quantitative description of membrane current and its application to conduction and excitation in nerve. J. Physiol. 117, 500–544. 10.1113/jphysiol.1952.sp004764
- {{cite key="B25" doi="10.1038/nrn4022" pmid="26462753" text="B25"}}  (2015). Holcman D., Yuste R. (2015). The new nanophysiology: regulation of ionic flow in neuronal subcompartments. Nat. Rev. Neurosci. 16:685. 10.1038/nrn4022
- {{cite key="B26" doi="10.1023/A:1008832702585" pmid="10333161" text="B26"}}  (1999). Holt G., Koch C. (1999). Electrical interactions via the extracellular potential near cell bodies. J. Comput. Neurosci. 6, 169–184. 10.1023/A:1008832702585
- {{cite key="B27" doi="10.1371/journal.pcbi.1003941" pmid="25474648" text="B27"}}  (2014). Hübel N., Dahlem M. A. (2014). Dynamics from seconds to hours in Hodgkin-Huxley model with time-dependent ion concentrations and buffer reservoirs. PLoS Comput. Biol. 10:e1003941. 10.1371/journal.pcbi.1003941
- {{cite key="B28" doi="10.1371/journal.pcbi.1003551" pmid="24784149" text="B28"}}  (2014). Hübel N., Schöll E., Dahlem M. A. (2014). Bistable dynamics underlying excitability of ion homeostasis in neuron models. PLoS Comput. Biol. 10:e1003551. 10.1371/journal.pcbi.1003551
- {{cite key="B29" doi="10.1152/jn.2000.84.1.495" pmid="10899222" text="B29"}}  (2000). Kager H., Wadman W. J., Somjen G. G. (2000). Simulated seizures and spreading depression in a neuron model incorporating interstitial space and ion concentrations. J. Neurophysiol. 84, 495–512. 10.1152/jn.2000.84.1.495
- {{cite key="B30" text="B30"}}  (1999). Koch C. (1999). Biophysics of Computation: Information Processing in Single Neurons. 1st Edn. New York, NY: Oxford University Press.
- {{cite key="B31" doi="10.1016/S0006-3495(94)80971-3" pmid="8075318" text="B31"}}  (1994). Krassowska W., Neu J. C. (1994). Response of a single cell to an external electric field. Biophys. J. 66, 1768–1776. 10.1016/S0006-3495(94)80971-3
- {{cite key="B32" doi="10.1529/biophysj.108.132167" pmid="18556758" text="B32"}}  (2008). Lopreore C. L., Bartol T. M., Coggan J. S., Keller D. X., Sosinsky G. E., Ellisman M. H., et al. (2008). Computational modeling of three-dimensional electrodiffusion in biological systems: application to the node of Ranvier. Biophys. J. 95,
- {{cite key="B33" doi="10.1016/S0959-4388(03)00092-8" pmid="12965296" text="B33"}}  (2003). Lowe G. (2003). Electrical signaling in the olfactory bulb. Curr. Opin. Neurobiol. 13, 476–481. 10.1016/S0959-4388(03)00092-8
- {{cite key="B34" doi="10.1016/j.cell.2015.09.029" pmid="26451489" text="B34"}}  (2015). Markram H., Muller E., Ramaswamy S., Reimann M. W., Abdellah M., Sanchez C. A., et al. (2015). Reconstruction and simulation of neocortical microcircuitry. Cell
163, 456–492. 10.1016/j.cell.2015.09.029
- {{cite key="B35" doi="10.1073/pnas.0801089105" pmid="18434544" text="B35"}}  (2008). Mori Y., Fishman G. I., Peskin C. S. (2008). Ephaptic conduction in a cardiac strand model with 3D electrodiffusion. Proc. Natl. Acad. Sci. U.S.A. 105, 6463–6468. 10.1073/pnas.0801089105
- {{cite key="B36" doi="10.2140/camcos.2009.4.85" text="B36"}}  (2009). Mori Y., Peskin C. (2009). A numerical method for cellular electrophysiology based on the electrodiffusion equations with internal boundary conditions at membranes. Commun. Appl. Math. Comput. Sci. 4, 85–134. 10.2140/camcos.2009.4.85
- {{cite key="B37" doi="10.1371/journal.pone.0060323" pmid="23577101" text="B37"}}  (2013). Niederer S. (2013). Regulation of ion gradients across myocardial ischemic border zones: a biophysical modelling analysis. PLoS ONE
8:e60323. 10.1371/journal.pone.0060323
- {{cite key="B38" doi="10.1016/j.neuron.2005.03.015" pmid="15944129" text="B38"}}  (2005). Noguchi J., Matsuzaki M., Ellis-Davies G. C., Kasai H. (2005). Spine-neck geometry determines NMDA receptor-dependent Ca2+ signaling in dendrites. Neuron
46, 609–622. 10.1016/j.neuron.2005.03.015
- {{cite key="B39" doi="10.1007/s10827-011-0345-9" pmid="21667153" text="B39"}}  (2012). Øyehaug L., Østby I., Lloyd C. M., Omholt S. W., Einevoll G. T. (2012). Dependence of spontaneous neuronal firing and depolarisation block on astroglial membrane transport mechanisms. J. Comput. Neurosci. 32, 147–165. 10.1007/s10827-011-034
- {{cite key="B40" doi="10.1529/biophysj.107.111179" pmid="17921225" text="B40"}}  (2008). Pettersen K. H., Einevoll G. T. (2008). Amplitude variability and extracellular low-pass filtering of neuronal spikes. Biophys. J. 94, 784–802. 10.1529/biophysj.107.111179
- {{cite key="B41" doi="10.3233/JIN-170009" pmid="28891501" text="B41"}}  (2017). Pods J. (2017). A comparison of computational models for the extracellular potential of neurons. J. Integr. Neurosci. 16, 19–32. 10.3233/JIN-170009
- {{cite key="B42" doi="10.1016/j.bpj.2013.05.041" pmid="23823244" text="B42"}}  (2013). Pods J., Schönke J., Bastian P. (2013). Electrodiffusion models of neurons and extracellular space using the Poisson-Nernst-Planck equations-numerical simulation of the intra- and extracellular potential for an axon model. Biophys. J. 105,
- {{cite key="B43" text="B43"}}  (1977). Rall W. (1977). Core conductor theory and cable properties of neurons, in Handbook of Physiology, Chapter 3, eds Kandel E., Brookhardt J., Mountcastle V. M. (Bethesda, MD: American Physiological Society; ), 39–97.
- {{cite key="B44" doi="10.1016/j.neuron.2013.05.023" pmid="23889937" text="B44"}}  (2013). Reimann M. W., Anastassiou C. A., Perin R., Hill S. L., Markram H., Koch C. (2013). A biophysically detailed model of neocortical local field potentials predicts the critical role of active membrane currents. Neuron
79, 375–390. 10.1016/j.n
- {{cite key="B45" text="B45"}}  (1998). Roache P. J. (1998). Verification and Validation in Computational Science and Engineering, Vol. 895. Albuquerque, NM: Hermosa.
- {{cite key="B46" doi="10.1101/2020.01.20.912378" pmid="32348299" text="B46"}}  (2020). Sætra M. J., Einevoll G. T., Halnes G. (2020). An electrodiffusive, ion conserving Pinsky-Rinzel model with homeostatic mechanisms. bioRxiv. 10.1101/2020.01.20.912378
- {{cite key="B47" doi="10.1016/j.apm.2016.10.053" text="B47"}}  (2017). Sacco R., Airoldi P., Mauri A. G., Jerome J. W. (2017). Three-dimensional simulation of biological ion channels under mechanical, thermal and fluid forces. Appl. Math. Model. 43, 221–251. 10.1016/j.apm.2016.10.053
- {{cite key="B48" doi="10.1038/nrn.2017.101" pmid="28924257" text="B48"}}  (2017). Savtchenko L. P., Poo M. M., Rusakov D. A. (2017). Electrodiffusion phenomena in neuroscience: a neglected companion. Nat. Rev. Neurosci. 18:598. 10.1038/nrn.2017.101
- {{cite key="B49" doi="10.3389/fninf.2019.00035" pmid="31214004" text="B49"}}  (2019). Shifman A. R., Lewis J. E. (2019). Elfenn: a generalized platform for modeling ephaptic coupling in spiking neuron models. Front. Neuroinform. 13:35. 10.3389/fninf.2019.00035
- {{cite key="B50" doi="10.1101/261107" pmid="30286073" text="B50"}}  (2018). Solbrå A., Wigdahl B. A., van den Brink, Jonas Anders M.-S. T E. G, Geir H. (2018). A Kirchhoff-Nernst-Planck framework for modeling large scale extracellular electrodiffusion surrounding morphologically detailed neurons. PLoS Comput. Biol.
- {{cite key="B51" doi="10.1152/physrev.2001.81.3.1065" pmid="11427692" text="B51"}}  (2001). Somjen G. G. (2001). Mechanisms of spreading depression and hypoxic spreading depression-like depolarization. Physiol. Rev. 81, 1065–1096. 10.1152/physrev.2001.81.3.1065
- {{cite key="B52" doi="10.1017/CBO9780511975899" text="B52"}}  (2011). Sterratt D., Graham B., Gillies A., Willshaw D. (2011). Principles of Computational Modelling in Neuroscience. Cambridge: Cambridge University Press; 
10.1017/CBO9780511975899
- {{cite key="B53" doi="10.1152/physrev.00027.2007" pmid="18923183" text="B53"}}  (2008). Syková E., Nicholson C. (2008). Diffusion in brain extracellular space. Physiol. Rev. 88, 1277–1340. 10.1152/physrev.00027.2007
- {{cite key="B54" doi="10.3389/fphy.2017.00048" text="B54"}}  (2017). Tveito A., Jæger K. H., Kuchta M., Mardal K.-A., Rognes M. E. (2017a). A cell-based framework for numerical modeling of electrical conduction in cardiac tissue. Front. Phys. 5:48
10.3389/fphy.2017.00048
- {{cite key="B55" doi="10.3389/fncom.2017.00027" pmid="28484385" text="B55"}}  (2017). Tveito A., Jæger K. H., Lines G. T., Paszkowski Ł., Sundnes J., Edwards A. G., et al. (2017b). An evaluation of the accuracy of classical models for computing the membrane potential and extracellular potential for neurons. Front. Comput. Ne
- {{cite key="B56" doi="10.1523/JNEUROSCI.0516-14.2014" pmid="25164668" text="B56"}}  (2014). Wei Y., Ullah G., Schiff S. J. (2014). Unification of neuronal spikes, seizures, and spreading depression. J. Neurosci. 34, 11733–11743. 10.1523/JNEUROSCI.0516-14.2014
- {{cite key="B57" doi="10.1109/TBME.2006.889172" pmid="17405368" text="B57"}}  (2007). Ying W., Henriquez C. S. (2007). Hybrid finite element method for describing the electrical response of biological cells to applied fields. IEEE Trans. Biomed. Eng. 54, 611–620. 10.1109/TBME.2006.889172
