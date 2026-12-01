---
title: "Appearance and suppression of Turing patterns under a periodically forced feed"
year: "2023"
doi: "10.1038/s42004-022-00800-6"
source_format: "xml"
source_path: "levin_archive/papers/2023BrigittaAppearanceAndSuppressionOfTuringPatternsUnderA.xml"
quality: "ok"
quality_reasons: ""
---

# Appearance and suppression of Turing patterns under a periodically forced feed

## Abstract

Turing instability is a general and straightforward mechanism of pattern formation in reaction–diffusion systems, and its relevance has been demonstrated in different biological phenomena. Still, there are many open questions, especially on the robustness of the Turing mechanism. Robust patterns must survive some variation in the environmental conditions. Experiments on pattern formation using chemical systems have shown many reaction–diffusion patterns and serve as relatively simple test tools to study general aspects of these phenomena. Here, we present a study of sinusoidal variation of the input feed concentrations on chemical Turing patterns. Our experimental, numerical and theoretical analysis demonstrates that patterns may appear even at significant amplitude variation of the input feed concentrations. Furthermore, using time-dependent feeding opens a way to control pattern formation. The patterns settled at constant feed may disappear, or new patterns may appear from a homogeneous steady state due to the periodic forcing.

## Introduction

Pattern formation in biological systems is a complex phenomenon with many open questions, not only on the biochemical machinery but also on the general dynamics of such phenomena. The multiplex environmental ties that determine the development of organisms (changes in pH, mechanical stress, light intensity, etc.) deserve particular attention. How can such dynamic conditions lead to relatively static, stationary patterns (e.g., homeostasis, reproduction within a population, etc.)? As a start, in 1952, Alan Turing proposed a concept for generating stationary patterns (spots, stripes) from a uniform state by coupling chemical reactions of chemical species to their diffusion{{cite key="CR1" label="1." text="Turing, 1952"}}. He also suggested that this approach can serve as a simple model of morphogenesis. The proposed two-variable model exhibits stationary pattern formation if the diffusivity of the two chemical species differs from each other, and there is initially a small inhomogeneity (perturbation) in the system. The experimental realization of such Turing patterns within a simple reaction network remained challenging and dormant for longer than had been expected. This was because it turned out that the ratio between the diffusivities should be at least greater than one order of magnitude for the generation of sustained stationary patterns in chemical systems.

The first experimental demonstration of sustained chemical Turing patterns was made using the chlorite–iodide–malonic acid (CIMA) reaction{{cite key="CR2" doi="10.1103/PhysRevLett.64.2953" pmid="10041855" label="2." text="Castets et al., 1990"}}. In the CIMA reaction, the iodide and chlorite ions drive the activatory and inhibitory processes. The critical issue of the pattern formation is the relatively slower diffusion of the activator than the inhibitor, which results from the reversible complex formation between the iodide, iodine, and starch (a very low mobility macromolecule). The reaction was performed in a two-sided-fed gel strip reactor (TSFR) with constant continuous feeding of the reagents and resulted in a row of equally spaced standing spots{{cite key="CR2" doi="10.1103/PhysRevLett.64.2953" pmid="10041855" label="2." text="Castets et al., 1990"}}. These pioneering results opened the way for the experimental study of Turing pattern formations, which is still at the forefront of non-equilibrium self-organization{{cite key="CR3" doi="10.1126/science.261.5118.192" pmid="17829275" label="3." text="Lee et al., 1993"}}–{{cite key="CR12" label="12." text="12."}}. Additionally, in the last three decades, it has been a widely accepted viewpoint in developmental biology that the pattern formations observed on the skin of animals (e.g., *Felidae*, fish) can be understood and described by the original Turing mechanism{{cite key="CR13" label="13." text="13."}}–{{cite key="CR19" doi="10.1016/j.gde.2012.11.013" pmid="23276682" label="19." text="Marcon et al., 2012"}}. To prove this, several attempts have been made in vivo to understand and control fish skin pigmentation{{cite key="CR20" doi="10.1038/376765a0" pmid="24547605" label="20." text="Kondo et al., 1995"}}–{{cite key="CR27" doi="10.1126/science.1252960" pmid="25082703" label="27." text="Raspopovic et al., 2014"}}.

In most experimental, numerical, and analytical studies related to the generation of stationary Turing patterns, constant experimental conditions and parameters, including the inflow rate of reagents, have been used. However, in real biological systems, the parameters of the systems are not stationary. There is always a periodic change (forcing) on various parameters (e.g., temperature, illumination, the concentration of the chemical substances) having various time periods (diurnal, seasonal, yearly) dictated by the environment and biochemical cycle of the organisms. These parameter changes are much greater than the effect of fluctuations (e.g., thermal) against which the Turing systems are stable. Since the Turing mechanism plays a central role in pattern formation in biological systems{{cite key="CR13" label="13." text="13."}}–{{cite key="CR19" doi="10.1016/j.gde.2012.11.013" pmid="23276682" label="19." text="Marcon et al., 2012"}}, it is important to address whether periodic changes in one or more parameters can destabilize and/or alter the morphology of the formed pattern. Another interesting question is whether the periodic forcing of parameters can facilitate the generation of a stable pattern.

Some aspects of global periodic forcings and Turing pattern formation dynamics have been demonstrated recently by the periodic illumination of the light-sensitive chlorine-dioxide–iodine–malonic acid (CDIMA) reaction, which is the core part of the CIMA reaction{{cite key="CR28" doi="10.1103/PhysRevE.63.026101" pmid="11308536" label="28." text="Dolnik et al., 2001"}}–{{cite key="CR34" doi="10.1063/1.2214167" pmid="17014248" label="34." text="Yang et al., 2006"}}. The experiments demonstrated that periodic illumination might suppress the patterns, especially at a frequency equal to the frequency of autonomous oscillations in a well-stirred reactor{{cite key="CR28" doi="10.1103/PhysRevE.63.026101" pmid="11308536" label="28." text="Dolnik et al., 2001"}}. The detailed exploration of the spatially resonant forcing and the non-resonant case revealed entrained and oscillating patterns{{cite key="CR33" doi="10.1103/PhysRevE.71.066217" pmid="16089859" label="33." text="Míguez et al., 2005"}}. It was also demonstrated, both experimentally and theoretically, that using periodic masks to control the spatial period of the illumination can produce a superlattice Turing pattern{{cite key="CR34" doi="10.1063/1.2214167" pmid="17014248" label="34." text="Yang et al., 2006"}}. All these observations have been made under global forcing, where the whole spatially distributed system was forced by illumination of the part of the applied reactor where patterns could develop. Recently, time-dependent temperature control of the boundary has been suggested theoretically as a way to control the formation of Turing patterns{{cite key="CR35" doi="10.1098/rspa.2020.0356" label="35." text="Van Gorder, 2020"}}.

Here we will show the effect of a different external parameter: the sinusoidal modulation of the inflow rate of one of the reagents in a Turing system, which generates a periodic change in the feed concentration. This periodic forcing can destabilize the pattern generated by a constant inflow rate and generate stationary patterns from the no-pattern regime, depending on the average inflow rate and its amplitude (Fig. 1). To support our experimental findings, we performed numerical simulations of the corresponding reaction−diffusion (RD) equations with a periodic forcing and a semi-analytic linear stability analysis of the system.Fig. 1Concept of controlling Turing patterns by periodic forcing.Different initial patterns can be stabilized at constant feed concentrations (**a**). During the continuous periodic forcing of the input feed concentration of one reactant drastically different pattern forms in the system (**b**).

## Results and discussion

## Experimental findings

The experiments were performed in a two-sided-fed open gel reactor, where the separated chemicals diffuse into the hydrogel from two tanks (A, B) placed on the opposite sides of the gel (Fig. 2a){{cite key="CR36" label="36." text="36."}}. This configuration creates counter-concentration gradients of the chemicals, and the reactions only take place in a tiny region inside the gel, parallel to the feed surfaces. The experiments were started from a steady state by applying constant inflow rates of the reagents in both tanks, thus creating constant (feed-) concentrations on both sides of the gel. The control parameter in the experiments was the feed concentration of the malonic acid (MA) in tank A ([MA]0), which could be tuned by changing the inflow rate of this reagent.Fig. 2Periodic forcing of the feed concentration of MA in experiments.The sketch of the experimental system (**a**). Disappearance of stationary Turing spots induced by the periodic forcing of the feed concentration of the MA. The initial [MA]0,basis = 7.00 mM was modulated with ±100% amplitude and a time period of 10 min (**b**). Generation of stationary Turing spots induced by the periodic forcing of the feed concentration of the MA. The initial [MA]0,basis = 3.90 mM was modulated with ±50% amplitude and a time period of 10 min (**c**). The appearance and locking of stationary Turing spots induced by the periodic forcing of the feed concentration of the MA. The initial [MA]0,basis = 3.50 mM was modulated with ±50% amplitude and a time period of 5 min (**d**). In figures **b**–**d**: (i) change of the concentration of the MA in the tank ([MA]0) during the whole experiment. (ii)–(iv) Snapshots of the stabilized behavior with constant [MA]0 before the forcing (1), periodic [MA]0 during the forcing (2), and constant [MA]0 after the forcing (3).

First, to explore the general dynamical behavior of the chemical system, we carried out experiments using constant feed concentrations of the reagents. In this set of experiments, only the inflow rate of the MA was changed (but it was fixed through each experiment). We observed the following states by increasing the feed concentration of MA (for a detailed diagram, see Supplementary Fig. S1). When the [MA]0 was below 4 mM, no pattern formation was observed. At 4 mM, bistability was found between the homogeneous no-pattern state and Turing spots. Above this value, stationary spot patterns with a hexagonal symmetry appeared, as shown in Supplementary Fig. S1b. As [MA]0 was further increased, the formation of stationary stripes and spatiotemporal waves could be observed. Above [MA]0 = 10 mM, the waves disappeared, and the gel showed no pattern formation. The bistability between the homogeneous state and Turing spots is quite narrow and sensitive to the small differences in the actual gel thickness that naturally varies a bit (~0.1 to 0.2 mm) from experiment to experiment. The boundaries between the regimes of spots and mixed spots-stripes were also sensitive to minor disturbances, inhomogeneities in the gel. However, we detected real bistability between the Turing structures (spots, mixed spots-stripes) and the waves, i.e., the overlap of the regimes of these dynamical behaviors between [MA]0 = 5.5 and 7.5 mM. Our observations correspond to the results reported earlier by De Kepper and his coworkers{{cite key="CR37" doi="10.1088/0031-8949/1996/T67/009" label="37." text="Rudovics et al., 1996"}}.

A typical experiment applying the periodic forcing had three stages. First, we created constant feed concentrations for all reagents, including MA. Secondly, once the corresponding state (which could be homogeneous or patterned) was stabilized (~1 h), the periodic forcing was applied. This was implemented in a sinusoidal modulation of the inflow rate of the MA in one tank. Lastly, after the emergence of the state corresponding to the periodic forcing (~1 h), the periodic forcing was switched off, and a new state was developed, which, in several circumstances, differed from the initial one (before the periodic forcing), even though the same inflow rate was applied for the MA. Here we present nontrivial cases, where the periodic forcing induces quasi-stabilized behaviors, which have a time-independent characteristic wavelength.

During our investigation, we explored several characteristic scenarios in the experiments. In the first case (Fig. 2b, Supplementary Fig. S2, and Supplementary Movie 1), the sinusoidal forcing on [MA]0 was switched on after the hexagonal spot pattern had already been settled at a constant 7 mM of [MA]0. A large-amplitude modulation on [MA]0, where the concentration of MA in the tank varied between 0 and 14 mM, entirely and quickly suppresses the Turing pattern. After eliminating the forcing, the system returns quickly to the original patterned state. That is a clear sign of the robust nature of Turing patterns in this RD system. In the second case (Fig. 2c, Supplementary Fig. S3, and Supplementary Movie 2), the sinusoidal forcing on [MA]0 was switched on when the RD system in the gel showed a homogeneous no-pattern state at 3.9 mM of [MA]0. This value is slightly below the critical value where patterns appear spontaneously in the gel due to the Turing bifurcation. A moderate amplitude sinusoidal forcing, where [MA]0 varied between 1.95 and 5.85 mM, induced the formation of a hexagonal spot pattern. The periodic forcing maintained the pattern, and the pattern disappeared when the constant inflow rate of MA was used again. As the transition from the homogeneous state to the spot patterned state is generically subcritical, bistability between the homogeneous and the patterned state is expected, but it is difficult to observe it experimentally{{cite key="CR37" doi="10.1088/0031-8949/1996/T67/009" label="37." text="Rudovics et al., 1996"}}. Our findings show that the sinusoidal forcing can facilitate and stabilize the pattern formation. The third scenario was observed at lower [MA]0 (3.5 mM), where the RD system in the gel showed no pattern. The hexagonal spot pattern formed after the modulation was applied, and the [MA]0 varied between 1.75 and 5.25 mM. Contrary to the previous case, the patterned state remained stable even after switching off the periodic forcing (Fig. 2d, Supplementary Fig. S4, and Supplementary Movie 3). In this case, the color contrast of the forming pattern was smaller than in the previous cases, thus pictures were recorded with enhanced contrast. The appearance of the black zone at the bottom of Fig. 2d and Supplementary Movie 3 is the result of the prompt mixing of the inlet solutions in the tank in front of the gel. This is naturally visible due to the applied camera settings; however, the mixing was immediate and did not cause any unwanted gradients in the gel during this experiment.

The amplitude and period of the forcing of the above experiments were selected using the following considerations: (i) the forcing frequency should fit the inherent frequency of the unperturbed spatiotemporal oscillations; (ii) the forcing frequency should fit the response time of the system to variations in the boundary conditions; (iii) the tank damps the forcing, which is significant when the forcing period is shorter than the residence of the stirred tank reactor{{cite key="CR38" doi="10.1021/acsomega.1c04269" pmid="34963922" label="38." text="38."}}. Swinney and coworkers found that the typical period of oscillations in the CIMA reaction near a Hopf bifurcation is between 9 and 60 s{{cite key="CR39" doi="10.1063/1.468684" label="39." text="Ouyang et al., 1995"}}. According to our experiences and the published data in the literature{{cite key="CR40" label="40." text="40."}}, the patterns in the CIMA reactions respond relatively rapidly, within a few minutes, to variations in the boundary conditions. The period was chosen to be higher than the residence time of tank A (that is 2–3 min), otherwise, the tank itself (and also the gel) would have been damped the forcing. Also, it should have been shorter than 40–60 min that is typically enough for the pre-stabilization of the patterns, because in such a case the forcing would have resulted in two alternating behaviors instead of one quasi-stabilized one. Thus, we have arbitrarily chosen *T* = 5 and 10 min in the discussed regime. Based on the numerical simulations (see the next chapter), we made experiments with forcing amplitudes of 50% and 100% of the initial [MA]0. The simulations suggested that the regime of the interesting forcing-induced phenomena is not limited to a very narrow range of amplitude, so in the experiments, we stuck to the values of 50% and 100% of the initial [MA]0 and made systematic screenings varying the initial [MA]0.

## Numerical simulations

In a TSFR, Turing patterns form in a layer perpendicular to gradients imposed by the boundary conditions. The size of our reactor in the perpendicular dimensions is significantly larger than in the direction of the gradient. The effect of the gradient in forming Turing patterns in the CIMA reaction has been studied experimentally{{cite key="CR37" doi="10.1088/0031-8949/1996/T67/009" label="37." text="Rudovics et al., 1996"}},{{cite key="CR41" doi="10.1016/0167-2789(96)00072-3" label="41." text="Dulos et al., 1996"}} and theoretically{{cite key="CR40" label="40." text="40."}},{{cite key="CR42" doi="10.1051/jphys:01988004903054100" label="42." text="Boissonade, 1988"}}. These studies pointed out that in the inherently three-dimensional system, the strong anisotropy forms quasi-two-dimensional patterns. Therefore, reduced two-dimensional simulations show reasonable qualitative agreement with the experimental observations{{cite key="CR43" doi="10.1126/science.251.4994.650" pmid="17741380" label="43." text="Lengyel et al., 1991"}}. This does not mean that a three-dimensional effect cannot occur under some conditions, as numerical simulations made in parameter gradients show the possibility of forming different patterns at different locations along the gradients{{cite key="CR44" doi="10.1016/0378-4371(92)90261-N" label="44." text="Borckmans et al., 1992"}},{{cite key="CR45" doi="10.1103/PhysRevE.58.4485" label="45." text="Setayeshgar et al., 1998"}}. We have not observed clear signs of three-dimensional effects in our experiments. Therefore, we choose to use reduced two-dimensional modeling, where the feeding from the boundary is described by parameters that appear in the partial differential equation (PDE, Eq. (1)).

The other issue that must be considered is the level of description of the actual chemistry. Quantitative modeling of the CIMA reaction could be made by the nine-variable model of Lengyel and coworkers{{cite key="CR46" doi="10.1021/ja953938e" label="46." text="Lengyel et al., 1996"}} or at least by a five-variable version{{cite key="CR43" doi="10.1126/science.251.4994.650" pmid="17741380" label="43." text="Lengyel et al., 1991"}}. A chemically reasonable simplification of these detailed models to a two-variable one was proposed by Lengyel and Epstein{{cite key="CR43" doi="10.1126/science.251.4994.650" pmid="17741380" label="43." text="Lengyel et al., 1991"}}. This model shows the structure of a general activator-inhibitor system and allows the numerical and analytical study of pattern formation.

To support our experimental findings, we performed numerical simulations applying the periodic forcing to the parameter *a* (which is the feed concentration and connected to the experimental [MA]0) in the Lengyel−Epstein model{{cite key="CR4" doi="10.1073/pnas.89.9.3977" pmid="11607288" label="4." text="Lengyel et al., 1992"}}. The phenomenon can be described by the following extended set of PDEs for the non-dimensional concentration of iodide (*u*) and chlorite (*v*):1\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \frac{\partial u}{\partial t}=a+A\sin \frac{2{{{{{\rm{\pi }}}}}}}{T}t-u-\frac{4{uv}}{1+{u}^{2}}+{\nabla }^{2}u∂u∂t=a+Asin2πTt−u−4uv1+u2+∇2u2\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \frac{\partial v}{\partial t}=\sigma \left(b\left(u-\frac{{uv}}{1+{u}^{2}}\right)+{c\nabla }^{2}v\right)∂v∂t=σbu−uv1+u2+c∇2vwhere *A* and *T* are the amplitude and the time period of the periodic forcing of the feed concentration, respectively, and we impose periodic boundary conditions. We note that when *A* = 0, the model equation corresponds to the original system described by Lengyel and Epstein. In the numerical simulations, first, we explored the effect of constant *a* on the pattern structure (Supplementary Fig. S5). We used 1.9 for the value of parameter *b* obtained from the estimation using experimental data (for the details of the estimation, see the section “Methods”). We found that starting from a homogeneous initial state, Turing pattern formation occurs between *a* = 23 and *a* = 27 from spots to stripes, while below *a* = 23 and above *a* = 27, stationary homogeneous patterns and homogeneous oscillations exist, respectively. This finding is in good agreement with the results of our analytical investigation and experiments (in experiments, the Turing pattern exits between *a* ~ 23 and *a* ~ 54). However, once the patterns have been settled, they persist for a wide range of parameters in the numerical model. Accordingly, we observed bistability between the homogeneous state and Turing spots and also between Turing spots and stripes (Supplementary Fig. S6), but the experimental observation of the latter one is unlikely{{cite key="CR47" doi="10.1142/S0218127402005881" label="47." text="Borckmans, 2002"}}.

The extended numerical model developed here could capture the experimentally observed pattern transition stages once the periodic forcing was applied. The stationary spotted pattern generated at constant feed concentration could be erased by applying a high amplitude periodic forcing (Fig. 3a and Supplementary Movie 4). Once the forcing was switched off, the original Turing pattern emerged. When the periodic forcing started from the no-pattern stage, moderate small amplitude modulation of the feed concentration could induce the Turing pattern. After switching off the forcing, the produced pattern was locked (Fig. 3b and Supplementary Movie 5). It should be noted that once the forcing was on, the generated pattern exhibited pulsation, so this pattern is not stationary in a strict sense; however, the corresponding wavenumber (wavelengths) did not change during the modulation of the feed concentration. Phase diagrams showing the period and amplitude range of forcing-induced behaviors are presented for both above cases (Supplementary Fig. S7).Fig. 3Periodic forcing of the feed concentration a in numerical simulations.Disappearance of stationary Turing spots induced by the periodic forcing of the feed concentration *a*. The initial *a* = 24 was modulated with an amplitude of 15 and a time period of 1 (**a**). The appearance and locking of stationary Turing spots induced by the periodic forcing of the feed concentration *a*. The initial *a* = 22 was modulated with an amplitude of 6 and a time period of 1 (**b**). In figures **a** and **b**: (i) change of the feed concentration *a* during the whole simulation. (ii)–(iv) Snapshots of the pattern generated with constant *a* before the forcing (1), periodic forcing of *a* (2), and constant *a* after the forcing (3). The following parameter set was used: *σ* = 8, *b* = 1.9, *c* = 1.5, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \triangle x=\triangle y=1.25\times {10}^{-1}△x=△y=1.25×10−1 (grid spacing), and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \triangle t=3.124\times {10}^{-4}△t=3.124×10−4 (time step). The length of the simulation domain and the simulation time were 50 × 50 and 600, respectively. All parameters are dimensionless.

In simulations, we could not produce the no-pattern—pattern—no-pattern transition observed in experiments. One plausible explanation of this finding can be the limited power of the kinetic equations used in the Lengyel−Epstein model. This was introduced to reproduce the Turing pattern formation in the case of a constant set of parameters, including the feed concentration of the reagents. The chemical mechanism of the Turing pattern formation can be much more complicated, which is not perfectly captured in the Lengyel−Epstein model when a periodic forcing is introduced. However, the numerical simulations revealed other types of pattern transitions, namely the transition from the stationary stripes to no-pattern regime and going back to stripes (Supplementary Fig. S8a and Supplementary Movie 6) and the transition from striped-spotted pattern to spotted one (Supplementary Fig. S8b and Supplementary Movie 7).

## Linear stability analysis

To gain more understanding of the experimentally and numerically observed dynamics we performed linear stability analysis, which provides general information about the stability of the different states of the system against small perturbations. Here we will discuss the results of a semi-analytic approach to understanding the linear stability of uniform oscillatory states. Although a fully analytic treatment is desirable, we remark that the model seems to evade the application of such approaches. In particular, we attempted to apply the sufficient condition for instability given in ref. {{cite key="CR48" doi="10.1098/rspa.2020.0003" label="48." text="Van Gorder, 2020"}} to our model equation. However, it was observed that certain wavenumbers *k* fail to satisfy the corresponding inequality. This fact has led us to employ a semi-analytic approach.

In our investigation, we perform the linear stability analysis on the uniform oscillatory solution for the system in Eqs. (1) and (2). Here, we fix the parameters as *a* = 22, *σ* = 8, *b* = 1.9, and *c* = 1.5. It should be noted that the Hopf bifurcation point and the Turing bifurcation point with respect to *a* (i.e., at fixed *σ*, *b,* and *c*) are approximately located at *a* = 26.88 and *a* = 22.07, respectively. First, we numerically obtain the uniform periodic solution (Fig. 4a and b where Fig. 4a shows one period of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {u}_{{\rm {p}}}\left(t\right)upt and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {v}_{{\rm {p}}}\left(t\right)vpt). In Fig. 4, we set \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 u\left(0\right)=a/5u0=a/5, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 v\left(0\right)=1+{a}^{2}/25v0=1+a2/25, *A* = 6, and *T* = 1. Then \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {u}_{{\rm {p}}}\left(t\right)upt and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {v}_{{\rm {p}}}\left(t\right)vpt are obtained as the large-time behavior of Eqs. (1) and (2), using a step size \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \triangle t=T/N,△t=T/N, where *N* takes the value 10,000. Using \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {u}_{{\rm {p}}}\left(t\right)upt and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {v}_{{\rm {p}}}\left(t\right)vpt, we then construct the matrix **P**(*k*), which satisfies3\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {}^{{\rm {t}}}(\delta {u}^{(k)}(T),\,\delta {v}^{(k)}(T))={{{{{\bf{P}}}}}}(k){}^{{\rm {t}}}(\delta {u}^{(k)}(0),\,\delta {v}^{(k)}(0))t(δu(k)(T),δv(k)(T))=P(k)t(δu(k)(0),δv(k)(0))where t*w* means the transpose of the vector *w*. **P**(*k*) is a linearized Poincare map for a period *T*, which shows the time evolution of the perturbation with the wavenumber *k* imposed to a uniform oscillatory solution. We determine the absolute values of its eigenvalues |*λ*1(*k*)| and |*λ*2(*k*)|. Figure 4c displays the magnitude of the eigenvalues with respect to the wavenumber *k*. The numerical results show that the uniform periodic solution is unstable over a range of wavenumbers. We also investigated the behavior of the dominant eigenvalue |*λ*(*k*)|max as the amplitude of the external force *A* is varied. The results are shown in Fig. 4d, where we can see that the uniform periodic solution destabilizes at around *k* *⋍* 1.2 for *A*\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \gtrsim≳2. By analyzing the numerical behavior over a wider range of parameter values, we find that the stability of the uniform oscillatory state behaves similarly to what is often observed in resonance-induced instabilities. In particular, for certain amplitudes *A*, the length of the period *T* can be varied to traverse from regions of stability to those of instability (the corresponding phase diagram is shown in Fig. 5).Fig. 4Linear stability analysis of the Turing system with a periodic forcing of the feed concentration.Plots of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {u}_{{\rm {p}}}\left(t\right)upt (red) and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {v}_{{\rm {p}}}\left(t\right)vpt (blue) for *A* = 6 (**a**). Plot of the or bit of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {u}_{{\rm {p}}}\left(t\right)upt and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {v}_{{\rm {p}}}\left(t\right)vpt in the phase space (*u*–*v* plane) for *A* = 6 (**b**). Plots of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \left|{\lambda }_{1}\left(k\right)\right|λ1k and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \left|{\lambda }_{2}\left(k\right)\right|λ2k as a function of *k* for *A* = 6 (**c**). Plots of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {|\lambda \left(k\right)|}_{{{\max }}}∣λk∣max as a function of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 kk for various \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 AA (**d**). The other parameters were set as \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 a=22,\,\sigma =8a=22,σ=8, *b* = 1.9, *c* = 1.5, *T* = 1, and *N* = 10,000.Fig. 5Phase diagram showing the stability of the uniform oscillatory state in the *T*-*A* plane obtained by the linear stability analysis.The cyan and red regions represent the stable and unstable regions, respectively. The parameters are set as *a* = 22, *σ* = 8, *b* = 1.9, *c* = 1.5, and *N* = 10,000.

## Conclusion

In summary, we have demonstrated that several pattern-formation phenomena can arise and persist when parameters and environmental conditions change in a well-defined periodic manner. This time dependence of the feed concentration can be used to control the state of the reaction-diffusion system. Continuously fed open gel reactors are perfect tools to study the dynamics of an RD system. In this setup, complex structures can be sustained for arbitrarily long, such as perfectly ordered hexagonal Turing spots, equidistant stripes, and combinations. However, such long-lasting constant boundary conditions are rare in biological systems, and cyclic environmental conditions and quasi-periodic reagent supply are more relevant for biomimetic applications. Understanding how the out-of-equilibrium systems react to time-periodic boundary conditions is a central question that has been investigated only sporadically{{cite key="CR35" doi="10.1098/rspa.2020.0356" label="35." text="Van Gorder, 2020"}},{{cite key="CR38" doi="10.1021/acsomega.1c04269" pmid="34963922" label="38." text="38."}}. Two extremities would be to follow the governing periodic signal perfectly or to balance the outer periodic forcing and remain undisturbed (keeping homeostasis). In this study, we have addressed a third, highly nontrivial adaptation scenario, where the stationary behavior of the dynamic system (i.e., time-independent spatiotemporal pattern) switches to a qualitatively different one due to a periodic modulation of a feed concentration. Mechanisms leading to these highly programmed behaviors are essential for designing new types of active and adaptive materials systems.

We found that the disappearance of the stationary pattern can be facilitated in the spot regime with a higher amplitude of periodic forcing. On the other hand, we observed a transition, starting from a feed concentration where no pattern was observed, with a moderate amplitude of forcing, to Turing patterns. The pattern shows pulsation under periodic forcing, but this does not affect the planform and the wavelength. We performed linear stability analysis on the uniform periodic solution and discussed the onset of the pattern formation under periodic forcing. In standard stability analysis, we consider the stationary uniform state, and growth rates for the perturbation with a certain wavenumber are then calculated. In contrast, here the growth rates for the perturbation of certain wavenumbers are calculated with respect to the uniform oscillatory state (i.e., it is no longer stationary). Therefore, to evaluate growth rates, we must define a map for the time evolution over its period, and then determine the time evolution of the perturbation as a map. The advantage of the present method is that we can discuss the stability of the system without directly calculating the PDE. This allows us to vary the parameters and investigate the mathematical structure of the instability. By varying the amplitude and frequency, we see that the instability of the oscillatory uniform states under periodic forcing can easily occur within certain frequency ranges. The dependence is nonlinear, and this may reflect the intrinsic mathematical structure of the system. However, we cannot discuss the selection mechanism of the pattern, i.e., spot or stripe pattern. We also leave the stability analysis on the disappearance of the pattern by the periodic forcing. For such analyses, we have to develop new techniques, which presents an interesting area for furthering this study.

Understanding the robustness and the control of pattern formation is a critical issue in the biological context{{cite key="CR49" doi="10.1098/rsta.2020.0272" pmid="34743598" label="49." text="Vittadello et al., 2021"}}. Our work opens up a variety of future directions to study this problem both experimentally and theoretically.

## Methods

## Experimental setup

We used the classical disc-shaped two-side-fed gel reactor (TSFR) presented in previous works (Fig. 2a){{cite key="CR35" doi="10.1098/rspa.2020.0356" label="35." text="Van Gorder, 2020"}},{{cite key="CR36" label="36." text="36."}}. The gel disc (the reaction medium) with a thickness of *w* = 2.5 mm and a diameter of *d* = 20 mm was made of 4 m/V% agarose (Sigma-Aldrich A0169). It was fixed between two separated, continuously stirred, and fed liquid tanks, each with a volume of 26.0 mL. The gel was fed through its opposite surfaces via diffusion from the tanks, which provided fixed or periodically programmed boundary concentrations. The whole setup was immersed in a thermostatic water bath, and the experiments were made at 6.0 ± 0.1 °C. The tanks were fed from solutions (1–4), which were stored at 6.0 °C in separate reservoirs but entered premixed into the tanks. Tank A was fed from solutions (1) and (2), and its content was transparent. Solution (1): NaClO2 (Sigma-Aldrich, puriss. p.a., 80%), polyvinyl alcohol (PVA, Sigma-Aldrich, *M*w = 9000–10,000 g/mol, 80% hydrolyzed); solution (2): KIO3 (Sigma-Aldrich, ≥98%), NaOH (VWR, ≥99%), PVA. Tank B was fed from solutions (3) and (4); its content was reddish due to the small amount of PVA–I3– complex. Solution (3): KI (VWR, ≥99%), H2SO4 (VWR, 2.5 M), PVA; solution (4): KI, H2SO4, PVA, malonic acid (MA, Sigma-Aldrich, ≥99%). Solutions (1–3) were fed with constant-speed HPLC pumps (Pharmacia P500), and solution (4) was fed with a programmable peristaltic pump (Gilson Minipuls 3). The fixed concentrations in the respective tanks were [NaClO2]0 = 10 mM, [KIO3]0 = 2 mM, [NaOH]0 = 12 mM, [KI]0 = 2 mM, [H2SO4]0 = 10 mM, [MA]0 was varied between 0–14 mM, [PVA]0 = 1.5 g/L. Depending on the experiment, we fed solution (4) with a constant inflow rate (\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {q}_{1,{{{{{\rm{basis}}}}}}}q1,basis, no forcing) or with the following sinusoidal inflow function (\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {q}_{1}\left(t\right)q1t, periodic forcing):4\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {q}_{1}={q}_{0}+A\sin \left(\frac{2{{{{{\rm{\pi }}}}}}}{T}t\right)q1=q0+Asin2πTtwhere \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {q}_{1}\left(t\right)q1t and *q*0 are the resulting and initial inflow rates during the sinusoidal perturbation, *A* is the amplitude of the forcing, *T* is the period. The constant or sinusoidal inflow rate of solution (4) resulted in a constant (\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\left[{{{{{\rm{MA}}}}}}\right]}_{0,{{{{{\rm{basis}}}}}}}MA0,basis) or periodically changing (\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\left[{{{{{\rm{MA}}}}}}\right]}_{0}\left(t\right)MA0t) concentration of MA in tank B, respectively. The periodically modulated \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\left[{{\rm {MA}}}\right]}_{0}\left(t\right)MA0t was calculated with the following differential equation:5\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \frac{{\rm {d}}{\left[{{{{{\rm{MA}}}}}}\right]}_{0}}{{{\rm {d}}t}}={\left[{{{{{\rm{MA}}}}}}\right]}_{{\rm {s}}}\frac{{q}_{1}\left(t\right)}{V}-\left[{{{{{\rm{MA}}}}}}\right]\left(\frac{{q}_{1}\left(t\right)}{V}+\frac{{q}_{2}}{V}\right)dMA0dt=MAsq1tV−MAq1tV+q2Vwhere \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\left[{{\rm {MA}}}\right]}_{{{{{{\rm{s}}}}}}}MAs is the MA concentration of solution (4), *q*2 is the flow rate of the constant pump feeding solution (3) to tank B, and *V* is the volume of tank B. In our experiments, the volume of each tank was *V* = 26 mL, *q*2 = 499 mL/h, and the sinusoidal forcing was made with *q*0 varied in the range of 90–170 mL/h. In case of lower or higher desired [MA] concentrations, we used \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\left[{{{{{\rm{MA}}}}}}\right]}_{{{{{{\rm{s}}}}}}}MAs = 20 or 45 mM stock solutions, respectively. With this, we could keep the *q*0 in the abovementioned optimal range. The *A* of the modulation varied between 50–170 mL/h. The MA concentration in tank B right at the beginning of the sinusoidal perturbation was \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\left[{{{{{\rm{MA}}}}}}\right]}_{0}\left(t=0\right)={\left[{{{{{\rm{MA}}}}}}\right]}_{{\rm {s}}}\frac{{q}_{1}\left(t=0\right)}{{q}_{1}\left(t=0\right)+{q}_{2}}MA0t=0=MAsq1t=0q1t=0+q2. The \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {q}_{1,{{{{{\rm{basis}}}}}}}q1,basis and the *q*0 were not the same: the *q*0 and *A* of the modulation were chosen to fulfill Eq. (6), i.e., to provide symmetric concentration modulation:6\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\left[{{{{{\rm{MA}}}}}}\right]}_{0,{{{{{\rm{max }}}}}}}-{{\left[{{{{{\rm{MA}}}}}}\right]}_{0,{{{{{\rm{basis}}}}}}}={\left[{{{{{\rm{MA}}}}}}\right]}_{0,{{{{{\rm{basis}}}}}}}-\left[{{{{{\rm{MA}}}}}}\right]}_{0,{{{{{\rm{min }}}}}}}MA0,max−MA0,basis=MA0,basis−MA0,minwhere [MA]0,min and [MA]0,max are the lowest and highest concentrations of MA in tank B during the periodic forcing, respectively. With this, we provided the same change to the positive and negative direction in [MA]0 during the modulation compared to the nonperturbed \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\left[{{{{{\rm{MA}}}}}}\right]}_{0,{{{{{\rm{basis}}}}}}}MA0,basis value. This term is important since due to the finite volume of the tank, the temporal change of [MA]0 was not perfectly sinusoidal; however, the distortion was negligible in the applied conditions. The average of the modulated [MA]0 slightly increased compared to the constant inflow rate case, but it varied between 2.6% and 9.3% depending on *q*0 and *A* (Supplementary Fig. S9). It should be noted that this increase in the average of the [MA]0 due to the sinusoidal modulation would not have created a new pattern state. The residence time of the other reagents in tank B also changed slightly, but it was less than 10%. In a TSFR, having nonreactive solutions separated in tanks A and B, such a distortion had no significant effect on the dynamics, and the gel was also strong enough to tolerate the slight change of pressure during the periodic modulation. During the periodic forcing, the average residence time in the tanks was *τ*basis = 2–3 min, and the period of forcing was *T* = 5 or 10 min. For an effective forcing, *T* should be higher than *τ*basis; otherwise, the tank damps the modulation. The setup was enlightened with a white LED backlight (Advanced Illumination) through a 600 nm band-pass filter from the direction of tank A, and the pictures were recorded with a digital camera (Imaging Source DMK 33UX250) from the direction of tank A (Fig. 2a). The image processing was made by the ImageJ software.

## Estimation of the parameters of the numerical model using experimental data

In the CIMA reaction, the important intermediates are I− (iodide ion) and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{\rm{Cl}}}}}}{{{{{{{\rm{O}}}}}}}_{2}}^{-}ClO2− (chlorite ion). To understand the mechanism of pattern formation, a mathematical model was developed by Lengyel and Epstein (Lengyel−Epstein model) with the following essential chemical reactions{{cite key="CR4" doi="10.1073/pnas.89.9.3977" pmid="11607288" label="4." text="Lengyel et al., 1992"}}:7\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{\rm{MA}}}}}}+{{{{{{\rm{I}}}}}}}_{2}\to {{{{{\rm{IMA}}}}}}+{{{{{{\rm{I}}}}}}}^{-}+{{{{{{\rm{H}}}}}}}^{+}MA+I2→IMA+I−+H+8\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{\rm{Cl}}}}}}{{{{{{\rm{O}}}}}}}_{2}\cdot +{{{{{{\rm{I}}}}}}}^{-}\to {{{{{\rm{Cl}}}}}}{{{{{{{\rm{O}}}}}}}_{2}}^{-}+0.5{{{{{{\rm{I}}}}}}}_{2}ClO2⋅+I−→ClO2−+0.5I29\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{\rm{Cl}}}}}}{{{{{{{\rm{O}}}}}}}_{2}}^{-}+{4{{{{{\rm{I}}}}}}}^{-}+4{{{{{{\rm{H}}}}}}}^{+}\to {{{{{{\rm{Cl}}}}}}}^{-}+2{{{{{{\rm{I}}}}}}}_{2}+2{{{{{{\rm{H}}}}}}}_{2}{{{{{\rm{O}}}}}}ClO2−+4I−+4H+→Cl−+2I2+2H2OHere IMA is iodomalonic acid. This chemical reaction set can be simplified to the following skeleton mechanism:10\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{\rm{A}}}}}}\mathop{\to }\limits^{{k}_{1}}{{{{{\rm{X}}}}}}A→k1X11\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{\rm{X}}}}}}\mathop{\to }\limits^{{k}_{2}}{{{{{\rm{Y}}}}}}X→k2Y12\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 4{{{{{\rm{X}}}}}}+{{{{{\rm{Y}}}}}}\mathop{\to }\limits^{{k}_{3}}{{{{{\rm{P}}}}}}4X+Y→k3Pwhere A, X, Y, and P are MA, I−, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{\rm{Cl}}}}}}{{{{{{{\rm{O}}}}}}}_{2}}^{-}ClO2−, and products, respectively. \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {k}_{1}k1, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {k}_{2}k2, and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {k}_{3}k3 are the reaction rate constants. The reaction rates of reactions (7)–(9) were measured and can be expressed as13\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {v}_{1}=\frac{{k}_{1{{{{{\rm{a}}}}}}}{[{{{{{{\rm{I}}}}}}}_{2}]}_{0}}{{k}_{1{{{{{\rm{b}}}}}}}+{[{{{{{{\rm{I}}}}}}}_{2}]}_{0}}{[{{{{{\rm{MA}}}}}}]}_{0}v1=k1a[I2]0k1b+[I2]0[MA]014\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {v}_{2}={k}_{2}{[{{{{{\rm{Cl}}}}}}{{{{{{\rm{O}}}}}}}_{2}\cdot ]}_{0}[{{{{{\rm{X}}}}}}]v2=k2[ClO2⋅]0[X]15\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {v}_{3}={k}_{3}{[{{{{{{\rm{I}}}}}}}_{2}]}_{0}\frac{\left[{{{{{\rm{X}}}}}}\right][{{{{{\rm{Y}}}}}}]}{\alpha +{[{{{{{\rm{X}}}}}}]}^{2}}v3=k3[I2]0X[Y]α+[X]2where [·]0 denotes the concentration of the chemical species in the tank reactor (feed concentration), \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {k}_{1{{{{{\rm{a}}}}}}}k1a, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {k}_{1{{{{{\rm{b}}}}}}}k1b, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {k}_{2}k2, and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {k}_{3}k3 are the reaction rate constants of reactions (7)–(9), and *α* is a reaction kinetic parameter. Coupling the reaction mechanism and its kinetics with the diffusion, we can obtain the following set of partial differential equations describing the evolution of concentrations of the intermediate species, X and Y:16\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \left(1+K\right)\frac{\partial [{{{{{\rm{X}}}}}}]}{\partial t}={k}_{1}{[{{{{{\rm{MA}}}}}}]}_{0}-{k}_{2}{\left[{{{{{\rm{Cl}}}}}}{{{{{{\rm{O}}}}}}}_{2}\cdot \right]}_{0}\left[{{{{{\rm{X}}}}}}\right]+4{k}_{3}{[{{{{{{\rm{I}}}}}}}_{2}]}_{0}\frac{\left[{{{{{\rm{X}}}}}}\right][{{{{{\rm{Y}}}}}}]}{\alpha +{[{{{{{\rm{X}}}}}}]}^{2}}+{{D}_{{{{{{\rm{X}}}}}}}\nabla }^{2}[{{{{{\rm{X}}}}}}]1+K∂[X]∂t=k1[MA]0−k2ClO2⋅0X+4k3[I2]0X[Y]α+[X]2+DX∇2[X]17\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \frac{\partial [{{{{{\rm{Y}}}}}}]}{\partial t}={k}_{2}{\left[{{{{{\rm{Cl}}}}}}{{{{{{\rm{O}}}}}}}_{2}\cdot \right]}_{0}\left[{{{{{\rm{X}}}}}}\right]-{k}_{3}{\left[{{{{{{\rm{I}}}}}}}_{2}\right]}_{0}\frac{\left[{{{{{\rm{X}}}}}}\right]\left[{{{{{\rm{Y}}}}}}\right]}{\alpha +{\left[{{{{{\rm{X}}}}}}\right]}^{2}}+{{D}_{{{{{{\rm{Y}}}}}}}\nabla }^{2}\left[{{{{{\rm{Y}}}}}}\right]∂[Y]∂t=k2ClO2⋅0X−k3I20XYα+X2+DY∇2YHere \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {D}_{{{{{{\rm{X}}}}}}}DX and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {D}_{{{{{{\rm{Y}}}}}}}DY are the diffusion coefficients of the intermediate species, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {k}_{1}=\frac{{k}_{1{{{{{\rm{a}}}}}}}{[{{{{{{\rm{I}}}}}}}_{2}]}_{0}}{{k}_{1{{{{{\rm{b}}}}}}}+{[{\rm {I}_{2}]}}_{0}}k1=k1a[I2]0k1b+[I2]0, and *K* is the equilibrium constant of the formation of the triiodide complex (\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{\rm{S}}}}}}+{{{{{{\rm{I}}}}}}}^{-}+{{{{{{\rm{I}}}}}}}_{2}\to {{{{{{\rm{S}}}}}}{{{{{{\rm{I}}}}}}}_{3}}^{-}S+I−+I2→SI3−), where S is typically starch{{cite key="CR4" doi="10.1073/pnas.89.9.3977" pmid="11607288" label="4." text="Lengyel et al., 1992"}}. The dimensionless RD model can be derived as18\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \frac{\partial u}{\partial t}=a-u-4\frac{{uv}}{1+{u}^{2}}+{\nabla }^{2}u∂u∂t=a−u−4uv1+u2+∇2u19\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \frac{\partial v}{\partial t}=\sigma \left(b\left(u-\frac{{uv}}{1+{u}^{2}}\right)+{c\nabla }^{2}v\right)∂v∂t=σbu−uv1+u2+c∇2vwith the following dimensionless parameters \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 a=\frac{{k}_{1}{[{{{{{\rm{MA}}}}}}]}_{0}}{{k}_{2}{\left[{{{{{\rm{Cl}}}}}}{{{{{{\rm{O}}}}}}}_{2}\cdot \right]}_{0}\sqrt{\alpha }}a=k1[MA]0k2ClO2⋅0α, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 b=\frac{{k}_{3}{\left[{{{{{{\rm{I}}}}}}}_{2}\right]}_{0}}{{k}_{2}{\left[{{{{{\rm{Cl}}}}}}{{{{{{\rm{O}}}}}}}_{2}\cdot \right]}_{0}\sqrt{\alpha }}b=k3I20k2ClO2⋅0α, and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 c=\frac{{D}_{{{{{{\rm{Y}}}}}}}}{{D}_{{{{{{\rm{X}}}}}}}}c=DYDX. In the above, *u* and *v* denote the concentrations of the activator (iodide) and inhibitor (chlorite), respectively. Parameters *a* and *b* relate to the feed concentrations, namely, a higher value of *a* represents an increased supply rate of malonic acid relative to the supply of chlorine dioxide. Similarly, increasing *b* corresponds to a higher supply rate of iodine, and *σ* = 1 + *K*, which is a rescaling parameter that depends on the concentration of the starch. The last terms in Eqs. (18) and (19) describe the diffusion of the activator and the inhibitor. We used the following parameter values: \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \alpha ={10}^{-14}{{{{{{\rm{M}}}}}}}^{2}α=10−14M2, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {k}_{1{{{{{\rm{a}}}}}}}=7.5\times {10}^{-3}{{{{{{\rm{s}}}}}}}^{-1}k1a=7.5×10−3s−1, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {k}_{1{{{{{\rm{b}}}}}}}=5\times {10}^{-5}\,{{{{{\rm{M}}}}}}k1b=5×10−5M, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {k}_{2}=6\times {10}^{3}{{{{{{\rm{M}}}}}}}^{-1}{{{{{{\rm{s}}}}}}}^{-1}k2=6×103M−1s−1, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {k}_{3}=2.65\times {10}^{-3}{{{{{{\rm{s}}}}}}}^{-1}k3=2.65×10−3s−1, *σ* = 8, and *c* = 1.5{{cite key="CR43" doi="10.1126/science.251.4994.650" pmid="17741380" label="43." text="Lengyel et al., 1991"}}.

To estimate the parameters of *a* and *b* in the Lengyel–Epstein model, the concentrations of MA, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{\rm{Cl}}}}}}{{{{{{\rm{O}}}}}}}_{2}\cdotClO2⋅, and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{\rm{I}}}}}}}_{2}I2 in the tank reactor are needed. Since \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{\rm{Cl}}}}}}{{{{{{\rm{O}}}}}}}_{2}\cdotClO2⋅ and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{\rm{I}}}}}}}_{2}I2 are intermediate species, their concentrations can be estimated in the following manner. \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{\rm{Cl}}}}}}{{{{{{\rm{O}}}}}}}_{2}\cdotClO2⋅ is produced by the reaction of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{\rm{Cl}}}}}}{{{{{{{\rm{O}}}}}}}_{2}}^{-}ClO2− and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{\rm{I}}}}}}}_{2}I2. It has been reported that the chlorite–iodine reaction rapidly reaches the equilibrium state, usually within a couple of seconds{{cite key="CR43" doi="10.1126/science.251.4994.650" pmid="17741380" label="43." text="Lengyel et al., 1991"}}. The kinetic investigation of the chlorite–iodine reaction revealed that the amount of product (\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{\rm{Cl}}}}}}{{{{{{\rm{O}}}}}}}_{2}\cdotClO2⋅) is roughly proposed to the amounts of reactants (\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{\rm{Cl}}}}}}{{{{{{{\rm{O}}}}}}}_{2}}^{-}ClO2− and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{\rm{I}}}}}}}_{2}I2). If there is an excess of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{\rm{Cl}}}}}}{{{{{{{\rm{O}}}}}}}_{2}}^{-}ClO2−, the equilibrium concentration of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{\rm{Cl}}}}}}{{{{{{\rm{O}}}}}}}_{2}\cdotClO2⋅ is \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 6\left[{{{{{{\rm{I}}}}}}}_{2}\right]6I2, whereas \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{\rm{Cl}}}}}}{{{{{{\rm{O}}}}}}}_{2}\cdotClO2⋅ is \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 0.2[{{{{{\rm{Cl}}}}}}{{{{{{{\rm{O}}}}}}}_{2}}^{-}]0.2[ClO2−] with excess amount of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{\rm{I}}}}}}}_{2}I2{{cite key="CR50" doi="10.1021/ic00255a004" label="50." text="Rabai et al., 1987"}}. Assuming that there is enough amount of the \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{\rm{I}}}}}}}_{2}I2, the concentration of\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \,{{{{{\rm{Cl}}}}}}{{{{{{\rm{O}}}}}}}_{2}\cdotClO2⋅ can be estimated as \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 0.2\left[{{{{{\rm{Cl}}}}}}{{{{{{{\rm{O}}}}}}}_{2}}^{-}\right]=2\times {10}^{-3}{{{{{\rm{M}}}}}}0.2ClO2−=2×10−3M in our experiments. Similar to \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{\rm{Cl}}}}}}{{{{{{\rm{O}}}}}}}_{2}\cdotClO2⋅, the solutions of the reagents do not contain \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{\rm{I}}}}}}}_{2}I2, but it forms in the following chemical reaction:20\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{{\rm{IO}}}}}}}_{3}}^{-}+5{{{{{{\rm{I}}}}}}}^{-}+6{{{{{{\rm{H}}}}}}}^{+}\to 3{{{{{{\rm{I}}}}}}}_{2}+3{{{{{{\rm{H}}}}}}}_{2}{{{{{\rm{O}}}}}}IO3−+5I−+6H+→3I2+3H2O

In our experiments, the solution contains an excess of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{{\rm{IO}}}}}}}_{3}}^{-}IO3−. Therefore, the concentration of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{\rm{I}}}}}}}_{2}I2 is proportional to the concentration of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{\rm{I}}}}}}}^{-}I− (which is \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 2\times {10}^{-3}\,{{{{{\rm{M}}}}}}2×10−3M), and it is \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 1.2\times {10}^{-3}\,{{{{{\rm{M}}}}}}1.2×10−3M based on the stoichiometry of the reaction (Eq. (20)). A part of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{\rm{I}}}}}}}_{2}I2 is consumed by the chlorite–iodine reaction. The consumption of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{\rm{I}}}}}}}_{2}I2 can be calculated as \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \frac{1}{6}[{{{{{\rm{Cl}}}}}}{{{{{{\rm{O}}}}}}}_{2}\cdot ]16[ClO2⋅] based on the measurements by Rábai and Beck{{cite key="CR50" doi="10.1021/ic00255a004" label="50." text="Rabai et al., 1987"}}. Thus, the concentration of the \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{{\rm{I}}}}}}}_{2}I2 can be estimated as \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 1.2\times {10}^{-3}-3.3\times {10}^{-4}=8.7\times {10}^{-4}\,{{{{{\rm{M}}}}}}1.2×10−3−3.3×10−4=8.7×10−4M. From these estimated concentrations, the obtained values are the following: \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 a=\frac{{k}_{1}{[{{{{{\rm{MA}}}}}}]}_{0}}{{k}_{2}{\left[{{{{{\rm{Cl}}}}}}{{{{{{\rm{O}}}}}}}_{2}\cdot \right]}_{0}\sqrt{\alpha }}=5.9\times {10}^{3}{[{{{{{\rm{MA}}}}}}]}_{0}a=k1[MA]0k2ClO2⋅0α=5.9×103[MA]0 and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 b=\frac{{k}_{3}{\left[{{{{{{\rm{I}}}}}}}_{2}\right]}_{0}}{{k}_{2}{\left[{{{{{\rm{Cl}}}}}}{{{{{{\rm{O}}}}}}}_{2}\cdot \right]}_{0}\sqrt{\alpha }}=1.9b=k3I20k2ClO2⋅0α=1.9.

## Numerical model

The RD equations (Eqs. (1) and (2)) were solved numerically using a method of lines technique with the finite difference method on a uniform 2D square grid (with various grid spacings \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 1.25\times {10}^{-1}1.25×10−1 and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 2.5\times {10}^{-1}2.5×10−1). In the spatial discretization, a second-order five-point stencil was used with the alternating direction implicit method (ADI). ADI is an operator splitting method, namely the explicit and the implicit methods were applied alternately in the space directions. The implicit space derivative was calculated with the lower–upper (LU) decomposition. The reaction kinetic term was calculated with the second-order Heun’s method. In the numerical integration, we used various time steps of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 3.124\times {10}^{-4}3.124×10−4, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 6.25\times {10}^{-4}6.25×10−4, and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 1.3\times {10}^{-3}1.3×10−3. The application of the grid spacing and time step (indicated in the figure captions) depended on the problem, but it did not quantitatively affect the generated patterns. We applied the following initial conditions \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 u\left(t=0,{x},{y}\right)=0ut=0,x,y=0 and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 v\left(t=0,{x},{y}\right)=0vt=0,x,y=0, to which noise was added, having a normal distribution with a mean and a standard deviation of 0 and 0.01, respectively. In the simulations, only the parameter \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 aa was varied (constant or sinusoidally modulated), and the values of all other parameters were fixed: *σ* = 8, *b* = 1.9 (estimated from the experimental data), and *c* = 1.5. We applied periodic boundary conditions for *u* and *v*. All parameters and variables in the model are dimensionless.

## Linear stability analysis

First, we address the linear stability analysis of uniform periodic solutions to the model (Eqs. (1) and (2)). Let \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {u}_{{\rm {p}}}\left(t\right)upt and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {v}_{{\rm {p}}}\left(t\right)vpt designate uniform periodic solutions to the model equation without the diffusion terms21\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \frac{{{\rm {d}}u}}{{{\rm {d}}t}}=a+A\sin \frac{2{{{{{\rm{\pi }}}}}}}{T}t-u-\frac{4{uv}}{1+{u}^{2}}dudt=a+Asin2πTt−u−4uv1+u222\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \frac{{{\rm {d}}v}}{{{\rm {d}}t}}=\sigma \left(b\left(u-\frac{{uv}}{1+{u}^{2}}\right)\right)dvdt=σbu−uv1+u2

We note that the convergence to periodic solutions depends on the values of the parameters and that such functions satisfy \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {u}_{{\rm {p}}}\left(t\right)={u}_{{\rm {p}}}\left(t+T\right)upt=upt+T and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {v}_{{\rm {p}}}\left(t\right)={v}_{{\rm {p}}}\left(t+T\right)vpt=vpt+T. Considering the linear stability analysis of the periodic solutions with respect to the partial differential equations (Eqs. (1) and (2)), we perturb as follows:23\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 u\left(t,x\right)={u}_{{\rm {p}}}\left(t\right)+\delta {u}^{(k)}\left(t\right){{\rm {e}}}^{-{ikx}}ut,x=upt+δu(k)te−ikx24\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 v\left(t,x\right)={v}_{{\rm {p}}}\left(t\right)+\delta {v}^{(k)}\left(t\right){{\rm {e}}}^{-{ikx}}vt,x=vpt+δv(k)te−ikxwhere *k* is a real wavenumber. Substituting these expressions into Eq. (1), we obtain25\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \frac{\partial }{\partial t}\left({u}_{{\rm {p}}}\left(t\right)+\delta {u}^{(k)}\left(t\right){{{{\rm {e}}}}}^{-{ikx}}\right)\!= \,a+A\sin \frac{2{{{{{\rm{\pi }}}}}}}{T}t-{u}_{{\rm {p}}}\left(t\right)+\delta {u}^{\left(k\right)}\left(t\right){e}^{-{ikx}}\\ -\frac{(4{u}_{{\rm {p}}}\left(t\right)+\delta {u}^{\left(k\right)}\left(t\right){{\rm {e}}}^{-{ikx}})({v}_{{\rm {p}}}\left(t\right)+\delta {v}^{\left(k\right)}\left(t\right){{\rm {e}}}^{-{ikx}})}{1+{\left({u}_{{\rm {p}}}\left(t\right)+\delta {u}^{\left(k\right)}\left(t\right){{\rm {e}}}^{-{ikx}}\right)}^{2}}\\ +{\nabla }^{2}\left(\delta {u}^{\left(k\right)}\left(t\right){{\rm {e}}}^{-{ikx}}\right)∂∂tupt+δu(k)te−ikx=a+Asin2πTt−upt+δukte−ikx−(4upt+δukte−ikx)(vpt+δvkte−ikx)1+upt+δukte−ikx2+∇2δukte−ikxNoting that the periodic solution satisfies26\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \frac{\partial {u}_{{\rm {p}}}\left(t\right)}{\partial t}=a+A\sin \frac{2{{{{{\rm{\pi }}}}}}}{T}t-{u}_{{\rm {p}}}\left(t\right)-\frac{4{u}_{{\rm {p}}}\left(t\right){v}_{{\rm {p}}}\left(t\right)}{1+{{u}_{{\rm {p}}}\left(t\right)}^{2}}∂upt∂t=a+Asin2πTt−upt−4uptvpt1+upt2and neglecting terms with order higher than \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \delta {u}^{\left(k\right)}δukand \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \delta {v}^{\left(k\right)}δvk, we obtain27\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \frac{{\rm {d}}\delta {u}^{\left(k\right)}\left(t\right)}{{{\rm {d}}t}}=\!\left[-1+\frac{4{v}_{{\rm {p}}}\left(t\right)\left({{u}_{{\rm {p}}}\left(t\right)}^{2}-1\right)}{{\left({{u}_{{\rm {p}}}\left(t\right)}^{2}+1\right)}^{2}}-{k}^{2}\right]\delta {u}^{\left(k\right)}\left(t\right)-\frac{4{u}_{{\rm {p}}}\left(t\right)}{{{u}_{{\rm {p}}}\left(t\right)}^{2}+1}\delta {v}^{\left(k\right)}\left(t\right)dδuktdt=−1+4vptupt2−1upt2+12−k2δukt−4uptupt2+1δvkt

In the same manner, the equation satisfied by \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \delta {v}^{\left(k\right)}\left(t\right)δvkt becomes28\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \frac{{\rm {d}}\delta {v}^{\left(k\right)}\left(t\right)}{{{\rm {d}}t}}=\sigma b\left[1+\frac{{v}_{{\rm {p}}}\left(t\right)\left({{u}_{{\rm {p}}}\left(t\right)}^{2}-1\right)}{{\left({{u}_{{\rm {p}}}\left(t\right)}^{2}+1\right)}^{2}}\right]\delta {u}^{\left(k\right)}\left(t\right)-\sigma \left[b\frac{{u}_{{\rm {p}}}\left(t\right)}{{{u}_{{\rm {p}}}\left(t\right)}^{2}+1}+c{k}^{2}\right]\delta {v}^{\left(k\right)}\left(t\right)dδvktdt=σb1+vptupt2−1upt2+12δukt−σbuptupt2+1+ck2δvktBy defining the time-dependent matrix **L**(*t;k*) as29\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {{{{{\bf{L}}}}}}\left(t{{{{{\rm{;}}}}}}k\right)=\left(\begin{array}{cc}-1+\frac{4{v}_{{\rm {p}}}\left(t\right)\left({{u}_{{\rm {p}}}\left(t\right)}^{2}-1\right)}{{\left({{u}_{{\rm {p}}}\left(t\right)}^{2}+1\right)}^{2}}-{k}^{2} & -\frac{4{u}_{{\rm {p}}}\left(t\right)}{{{u}_{{\rm {p}}}\left(t\right)}^{2}+1}\\ \,\sigma b\left[1+\frac{{v}_{{\rm {p}}}\left(t\right)\left({{u}_{{\rm {p}}}\left(t\right)}^{2}-1\right)}{{\left({{u}_{{\rm {p}}}\left(t\right)}^{2}+1\right)}^{2}}\right] & \,-\sigma \left[b\frac{{u}_{{\rm {p}}}\left(t\right)}{{{u}_{{\rm {p}}}\left(t\right)}^{2}+1}+c{k}^{2}\right]\end{array}\right)Lt;k=−1+4vptupt2−1upt2+12−k2−4uptupt2+1σb1+vptupt2−1upt2+12−σbuptupt2+1+ck2we are able to express Eqs. (27) and (28) as the following differential equation:30\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \frac{{\rm {d}}}{{\rm {d}}t}{}^{\rm t}\left(\delta {u}^{(k)}(t),\,\delta {v}^{(k)}(t)\right)={{{{{\bf{L}}}}}}(t;k){}^{\rm t}\left(\delta {u}^{(k)}(t),\,\delta {v}^{(k)}(t)\right)ddttδu(k)(t),δv(k)(t)=L(t;k)tδu(k)(t),δv(k)(t)

The analysis of Eq. (30) enables one to determine the stability of the periodic solutions. To this end, we have employed a semi-analytical approach. In particular, for a large natural number *N*, approximate periodic solutions are constructed using Euler’s method with a time step \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \triangle t=T/N△t=T/N. In order to analyze the stability, the time evolution of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \delta {u}^{\left(k\right)}δukand \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \delta {v}^{\left(k\right)}δvk are obtained during one period of the external forcing. For given initial conditions \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \delta {u}^{\left(k\right)}\left(0\right)δuk0 and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \delta {v}^{\left(k\right)}\left(0\right)δvk0, we obtain an approximation of the Poincaré map as follows:31\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {}^{{\rm {t}}}(\delta {u}^{(k)}(T),\delta {v}^{(k)}(T))\\ =\hat{{{{{{\bf{L}}}}}}}\left(\frac{N-1}{N}T;k\right)\hat{{{{{{\bf{L}}}}}}}\left(\frac{N-2}{N}T;k\right)\ldots \hat{{{{{{\bf{L}}}}}}}\left(\frac{2}{N}T;k\right)\hat{{{{{{\bf{L}}}}}}}\left(\frac{1}{N}T;k\right)\hat{{{{{{\bf{L}}}}}}}(0;k){}^{{\rm {t}}}(\delta {u}^{(k)}(0),\delta {v}^{(k)}(0))\\ \equiv {{{{{\bf{P}}}}}}(k)^{{\rm {t}}}(\delta {u}^{(k)}(0),\delta {v}^{(k)}(0))t(δu(k)(T),δv(k)(T))=L^N−1NT;kL^N−2NT;k…L^2NT;kL^1NT;kL^(0;k)t(δu(k)(0),δv(k)(0))≡P(k)t(δu(k)(0),δv(k)(0))where \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \hat{{{{{{\bf{L}}}}}}}\left({s;k}\right)=\left({{{{{\bf{I}}}}}}+\triangle t{{{{{\bf{L}}}}}}\left({s;k}\right)\right)L^s;k=I+△tLs;k, and **I** is the unit matrix. Equation (31) is considered as an autonomous time-discrete dynamical system for the perturbation added to the uniform oscillatory state with the spatial wavenumber *k*. In other words, **P**(*k*) is a linearized Poincaré map for the perturbation with the wavenumber *k*. Denoting the eigenvalues of **P**(*k*) as \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\lambda }_{1}\left(k\right)λ1k and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\lambda }_{2}\left(k\right)λ2k, it follows that if \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \left|{\lambda }_{1}\left(k\right)\right|λ1k and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \left|{\lambda }_{2}\left(k\right)\right|λ2k both less than one for all *k*, then the uniform periodic solution without the spatial gradient is stable. If, on the other hand, the values of either of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \left|{\lambda }_{1}\left(k\right)\right|λ1k and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \left|{\lambda }_{2}\left(k\right)\right|λ2k exceed one for a range of *k*, then the uniform periodic solution is unstable.

## Supplementary information

Peer Review File
Supplementary Information
Description of Additional Supplementary Files
Supplementary Movie 1
Supplementary Movie 2
Supplementary Movie 3
Supplementary Movie 4
Supplementary Movie 5
Supplementary Movie 6
Supplementary Movie 7

## Bibliography

- {{cite key="CR1" label="1." text="Turing et al., 1952"}} Turing (1952). The chemical basis of morphogenesis Philos. Trans. R. Soc.
- {{cite key="CR2" doi="10.1103/PhysRevLett.64.2953" pmid="10041855" label="2." text="Castets et al., 1990"}} Castets, Dulos, Boissonade et al. (1990). Experimental evidence of a sustained standing Turing-type nonequilibrium chemical pattern Phys. Rev. Lett.
- {{cite key="CR3" doi="10.1126/science.261.5118.192" pmid="17829275" label="3." text="Lee et al., 1993"}} Lee, McCormick, Ouyang et al. (1993). Pattern formation by interacting chemical fronts Science
- {{cite key="CR4" doi="10.1073/pnas.89.9.3977" pmid="11607288" label="4." text="Lengyel et al., 1992"}} Lengyel, Epstein (1992). A chemical approach to designing Turing patterns in reaction-diffusion systems Proc. Natl Acad. Sci. USA
- {{cite key="CR5" label="5." text="De et al., 1999"}} De Wit (1999). Spatial patterns and spatiotemporal dynamics in chemical systems Adv. Chem. Phys.
- {{cite key="CR6" doi="10.1126/science.1169973" pmid="19423823" label="6." text="Horváth et al., 2009"}} Horváth, Szalai, De Kepper (2009). An experimental design method leading to chemical Turing patterns Science
- {{cite key="CR7" doi="10.1063/1.4921721" pmid="26117122" label="7." text="Szalai et al., 2015"}} Szalai, Horváth, De Kepper (2015). Contribution to an effective design method for stationary reaction–diffusion patterns Chaos
- {{cite key="CR8" doi="10.1021/acs.accounts.8b00441" pmid="30412377" label="8." text="Horváth et al., 2018"}} Horváth, Szalai, De Kepper (2018). Designing stationary reaction–diffusion patterns in pH self-activated systems Acc. Chem. Res.
- {{cite key="CR9" doi="10.1098/rsta.2020.0269" pmid="34743602" label="9." text="Konow et al., 2021"}} Konow, Dolnik, Epstein (2021). Insights from chemical systems into Turing-type morphogenesis Philos. Trans. R. Soc. A
- {{cite key="CR10" doi="10.1038/nphys1651" label="10." text="Nakao et al., 2010"}} Nakao, Mikhailov (2010). Turing patterns in network-organized activator–inhibitor systems Nat. Phys.
- {{cite key="CR11" doi="10.1126/science.1200815" pmid="21310963" label="11." text="Bánsági et al., 2011"}} Bánsági, Vanag, Epstein (2011). Tomography of reaction–diffusion microemulsions reveals three-dimensional Turing patterns Science
- {{cite key="CR12" label="12." text="12."}}  ().
- {{cite key="CR13" label="13." text="13."}}  ().
- {{cite key="CR14" doi="10.1038/ncomms1071" pmid="20842190" label="14." text="Miyazawa et al., 2010"}} Miyazawa, Okamoto, Kondo (2010). Blending of animal colour patterns by hybridization Nat. Commun.
- {{cite key="CR15" doi="10.1126/science.1136396" pmid="17138885" label="15." text="Maini et al., 2006"}} Maini, Baker, Chuong (2006). The Turing model comes of molecular age Science
- {{cite key="CR16" doi="10.1098/rspb.2010.1734" pmid="20961899" label="16." text="Allen et al., 2011"}} Allen, Cuthill, Scott-Samuel et al. (2011). Why the leopard got its spots: relating pattern development to ecology in felids Proc. R. Soc. B: Biol. Sci.
- {{cite key="CR17" doi="10.1242/dev.114991" pmid="25804733" label="17." text="Green et al., 2015"}} Green, Sharpe (2015). Positional information and reaction–diffusion: two big ideas in developmental biology combine Development
- {{cite key="CR18" doi="10.1103/PhysRevE.74.011914" pmid="16907134" label="18." text="Liu et al., 2006"}} Liu, Liaw, Maini (2006). Two-stage Turing model for generating pigment patterns on the leopard and the jaguar Phys. Rev. E
- {{cite key="CR19" doi="10.1016/j.gde.2012.11.013" pmid="23276682" label="19." text="Marcon et al., 2012"}} Marcon, Sharpe (2012). Turing patterns in development: what about the horse part? Curr. Opin. Genet. Dev.
- {{cite key="CR20" doi="10.1038/376765a0" pmid="24547605" label="20." text="Kondo et al., 1995"}} Kondo, Asai (1995). A reaction–diffusion wave on the skin of the marine angelfish Pomacanthus Nature
- {{cite key="CR21" doi="10.1126/science.1179047" pmid="20929839" label="21." text="Kondo et al., 2010"}} Kondo, Miura (2010). Reaction–diffusion model as a framework for understanding biological pattern formation Science
- {{cite key="CR22" doi="10.1098/rsta.2020.0274" pmid="34743596" label="22." text="Kondo et al., 2021"}} Kondo, Watanabe, Miyazawa (2021). Studies of Turing pattern formation in zebrafish skin Philos. Trans. R. Soc. A
- {{cite key="CR23" doi="10.1073/pnas.0808622106" pmid="19433782" label="23." text="Nakamasu et al., 2009"}} Nakamasu, Takahashi, Kanbe et al. (2009). Interactions between zebrafish pigment cells responsible for the generation of Turing patterns Proc. Natl Acad. Sci. USA
- {{cite key="CR24" doi="10.1126/science.1130088" pmid="17082421" label="24." text="Sick et al., 2006"}} Sick, Reinker, Timmer et al. (2006). WNT and DKK determine hair follicle spacing through a reaction-diffusion mechanism Science
- {{cite key="CR25" doi="10.1038/nature06457" pmid="18202659" label="25." text="Plikus et al., 2008"}} Plikus (2008). Cyclic dermal BMP signalling regulates stem cell activation during hair regeneration Nature
- {{cite key="CR26" doi="10.1038/ng.1090" pmid="22344222" label="26." text="Economou et al., 2012"}} Economou (2012). Periodic stripe formation by a Turing mechanism operating at growth zones in the mammalian palate Nat. Genet.
- {{cite key="CR27" doi="10.1126/science.1252960" pmid="25082703" label="27." text="Raspopovic et al., 2014"}} Raspopovic, Marcon, Russo et al. (2014). Digit patterning is controlled by a Bmp-Sox9-Wnt Turing network modulated by morphogen gradients Science
- {{cite key="CR28" doi="10.1103/PhysRevE.63.026101" pmid="11308536" label="28." text="Dolnik et al., 2001"}} Dolnik, Zhabotinsky, Epstein (2001). Resonant suppression of Turing patterns by periodic illumination Phys. Rev. E
- {{cite key="CR29" doi="10.1103/PhysRevLett.87.238301" pmid="11736479" label="29." text="Dolnik et al., 2001"}} Dolnik, Berenstein, Zhabotinsky et al. (2001). Spatial periodic forcing of Turing structures Phys. Rev. Lett.
- {{cite key="CR30" doi="10.1103/PhysRevLett.83.2950" label="30." text="Horváth et al., 1999"}} Horváth, Dolnik, Munuzuri et al. (1999). Control of Turing structures by periodic illumination Phys. Rev. Lett.
- {{cite key="CR31" doi="10.1103/PhysRevLett.90.128301" pmid="12688908" label="31." text="Rüdiger et al., 2003"}} Rüdiger, Míguez, Munuzuri et al. (2003). Dynamics of Turing patterns under spatiotemporal forcing Phys. Rev. Lett.
- {{cite key="CR32" doi="10.1039/b109387h" label="32." text="Kærn et al., 2002"}} Kærn, Satnoianu, Muñuzuri et al. (2002). Controlled pattern formation in the CDIMA reaction with a moving boundary of illumination Phys. Chem. Chem. Phys.
- {{cite key="CR33" doi="10.1103/PhysRevE.71.066217" pmid="16089859" label="33." text="Míguez et al., 2005"}} Míguez, Pérez-Villar, Muñuzuri (2005). Turing instability controlled by spatiotemporal imposed dynamics Phys. Rev. E
- {{cite key="CR34" doi="10.1063/1.2214167" pmid="17014248" label="34." text="Yang et al., 2006"}} Yang, Dolnik, Zhabotinsky et al. (2006). Turing patterns beyond hexagons and stripes Chaos
- {{cite key="CR35" doi="10.1098/rspa.2020.0356" label="35." text="Van et al., 2020"}} Van Gorder (2020). Influence of temperature on Turing pattern formation Proc. R. Soc. A
- {{cite key="CR36" label="36." text="36."}}  ().
- {{cite key="CR37" doi="10.1088/0031-8949/1996/T67/009" label="37." text="Rudovics et al., 1996"}} Rudovics, Dulos, De Kepper (1996). Standard and nonstandard Turing patterns and waves in the CIMA reaction Phys. Scr.
- {{cite key="CR38" doi="10.1021/acsomega.1c04269" pmid="34963922" label="38." text="38."}}  ().
- {{cite key="CR39" doi="10.1063/1.468684" label="39." text="Ouyang et al., 1995"}} Ouyang, Li, Li et al. (1995). Dependence of Turing pattern wavelength on diffusion rate J. Chem. Phys.
- {{cite key="CR40" label="40." text="40."}}  ().
- {{cite key="CR41" doi="10.1016/0167-2789(96)00072-3" label="41." text="Dulos et al., 1996"}} Dulos, Davies, Rudovics et al. (1996). From quasi-2D to 3D Turing patterns in ramped systems Physica D
- {{cite key="CR42" doi="10.1051/jphys:01988004903054100" label="42." text="Boissonade et al., 1988"}} Boissonade (1988). Stationary structure induced along a reaction-diffusion front by a Turing symmetry breaking instability J. Phys.
- {{cite key="CR43" doi="10.1126/science.251.4994.650" pmid="17741380" label="43." text="Lengyel et al., 1991"}} Lengyel, Epstein (1991). Modeling of Turing structures in the chlorite–iodide–malonic acid–starch reaction system Science
- {{cite key="CR44" doi="10.1016/0378-4371(92)90261-N" label="44." text="Borckmans et al., 1992"}} Borckmans, De Wit, Dewel (1992). Competition in ramped Turing structures Physica A
- {{cite key="CR45" doi="10.1103/PhysRevE.58.4485" label="45." text="Setayeshgar et al., 1998"}} Setayeshgar, Cross (1998). Turing instability in a boundary-fed system Phys. Rev. E
- {{cite key="CR46" doi="10.1021/ja953938e" label="46." text="Lengyel et al., 1996"}} Lengyel, Li, Kustin et al. (1996). Rate constants for reactions between iodine-and chlorine-containing species: a detailed mechanism of the chlorine dioxide/chlorite–iodide reaction J. Am. Chem. Soc.
- {{cite key="CR47" doi="10.1142/S0218127402005881" label="47." text="Borckmans et al., 2002"}} Borckmans (2002). Diffusive instabilities and chemical reactions Int. J. Bifurc. Chaos
- {{cite key="CR48" doi="10.1098/rspa.2020.0003" label="48." text="Van et al., 2020"}} Van Gorder (2020). Turing and Benjamin–Feir instability mechanisms in non-autonomous systems Proc. R. Soc. A
- {{cite key="CR49" doi="10.1098/rsta.2020.0272" pmid="34743598" label="49." text="Vittadello et al., 2021"}} Vittadello, Leyshon, Schnoerr et al. (2021). Turing pattern design principles and their robustness Philos. Trans. R. Soc. A
- {{cite key="CR50" doi="10.1021/ic00255a004" label="50." text="Rabai et al., 1987"}} Rabai, Beck (1987). Kinetics and mechanism of the autocatalytic reaction between iodine and chlorite ion Inorg. Chem.
