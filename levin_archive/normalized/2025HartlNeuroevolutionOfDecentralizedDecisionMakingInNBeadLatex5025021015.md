---
title: "Neuroevolution of decentralized decision-making in N-bead swimmers leads to scalable and robust collective locomotion , Communications Physics , 8(194)"
year: "2025"
doi: "10.1038/s42005-025-02101-5"
source_format: "latex"
source_path: "levin_archive\papers\2025HartlNeuroevolutionOfDecentralizedDecisionMakingInNBeadLatex"
quality: "ok"
quality_reasons: ""
license: "cc-by-4.0"
license_url: "https://creativecommons.org/licenses/by/4.0/"
license_source: "unpaywall"
redistribution: "public_ok"
oa_status: "gold"
---

# Neuroevolution of decentralized decision-making in N-bead swimmers leads to scalable and robust collective locomotion , Communications Physics , 8(194)


## Abstract

Many microorganisms swim by performing larger non-reciprocal shape deformations that are initiated locally by molecular motors. However, it remains unclear how decentralized shape control determines the movement of the entire organism. Here, we investigate how efficient locomotion emerges from coordinated yet simple and decentralized decision-making of the body parts using neuroevolution techniques.
Our approach allows us to investigate optimal locomotion policies for increasingly large microswimmer bodies, with emerging long-wavelength body shape deformations corresponding to surprisingly efficient swimming gaits. The obtained decentralized policies are robust and tolerant concerning morphological changes or defects and can be applied to artificial microswimmers for cargo transport or drug delivery applications without further optimization ``out of the box''. Our work is of relevance to understanding and developing robust navigation strategies of biological and artificial microswimmers and, in a broader context, for understanding emergent levels of individuality and the role of collective intelligence in *Artificial Life*.

## Introduction

Microorganisms are ubiquitous in nature and play an important role in many biological phenomena, ranging from pathogenic bacteria affecting our health to phytoplankton as a key player in the marine ecosystem on a global scale. 
A large variety of microorganisms live in viscous environments and their motion is governed by the physics of low Reynolds number hydrodynamics where viscous forces dominate over inertia {{cite key="Lauga2009a" doi="10.1088/0034-4885/72/9/096601" pmid="269292100002" text="Lauga et al., 2009"}} {{cite key="Elgeti2015" doi="10.1088/0034-4885/78/5/056601" text="Elgeti et al., 2015"}} {{cite key="Bechinger2016" doi="10.1103/RevModPhys.88.045006" text="Bechinger2016, 2016"}} {{cite key="Zottl2016" doi="doi:10.1088/0953-8984/28/25/253001" text="Zottl2016, 2016"}}.
As a consequence, a common strategy is to periodically deform their body shape in a non-reciprocal fashion to swim.
To thrive in the environment, they have developed different tailored strategies to exploit their swimming capabilities, such as actively navigating toward a nutrient-rich source, hunting down prey, escaping predators, or reproducing {{cite key="Bray2000" text="Bray et al., 2000"}} {{cite key="Wan2023" doi="10.1007/s10071-023-01819-5" text="Wan et al., 2023"}}.
Besides being of direct biological relevance, understanding the corresponding navigation strategies of microorganisms bears potential for biomedical or technical applications, potentially utilized by synthetic microswimmers deployed as targeted drug delivery systems {{cite key="Jang2019" doi="10.1088/1361-6439/ab087d" text="Jang et al., 2019"}} {{cite key="Singh2019" doi="10.1080/17425247.2019.1676228" text="Ajay Vikram Singh et al., 2019"}} {{cite key="Patra2013" doi="10.1039/c2nr32600k" text="Patra et al., 2013"}} {{cite key="Kievit2011" doi="10.1002/adma.201102313" text="Kievit et al., 2011"}}.

Nature has evolved many different strategies and control mechanisms for microswimmers to swim fast, efficiently, and adaptive to environmental conditions {{cite key="Bray2000" text="Bray et al., 2000"}}:
For example, swimming algae cells or sperm cells move with the help of waving cilia or flagella {{cite key="Brennen1977" doi="10.1146/annurev.fl.09.010177.002011" text="Brennen et al., 1977"}}, respectively, or amoebae such as *Dictyostelium* {{cite key="Barry2010a" doi="10.1073/pnas.1006327107" text="Barry et al., 2010"}} and unicellular protists such as *Euglenia* {{cite key="Noselli2019" doi="10.1038/s41567-019-0425-8" text="Noselli et al., 2019"}} by deforming their entire cell body.
Notably, the associated deformation amplitudes and wavelengths can be on the order of the entire size of the organism.

In the last years, Reinforcement Learning {{cite key="Sutton1998" text="Sutton et al., 2018"}} (RL) has been applied to understand navigation strategies of microswimmers {{cite key="Nasiri2023" doi="10.1209/0295-5075/acc270" text="Nasiri2023, 2023"}} {{cite key="Zottl2023" text="Zottl2023, 2023"}}, for example under external fluid flow {{cite key="Colabrese2017" doi="10.1103/PhysRevLett.118.158004" text="Colabrese et al., 2017"}} or external fields {{cite key="Schneider2019" doi="10.1209/0295-5075/127/64003" text="Schneider et al., 2019"}}, or to perform chemotaxis in the presence of chemical gradients {{cite key="Hartl2021" doi="10.1073/pnas.2019683118" text="Hartl et al., 2021"}} {{cite key="Paz2023" doi="10.1016/j.cnsns.2022.106909" text="Paz et al., 2023"}} {{cite key="Rode2024" doi="10.1103/PRXLife.2.023012" text="Rode et al., 2024"}} {{cite key="Alonso2024" doi="10.1093/pnasnexus/pgae235" text="Alonso et al., 2024"}} {{cite key="Nasiri2024" doi="10.1073/pnas.2317618121" pmid="38557193" text="Nasiri et al., 2024"}}. 
So far, most of these studies treat microswimmers as rigid agents, , explicitly omitting body deformations or other internal degrees of freedom, and simply manipulate their *ad hoc* swimming speed and rotation rates for control purposes to perform well in a particular environment.
Only very recent contributions {{cite key="Tsang2020" doi="10.1103/PhysRevFluids.5.074101" text="Tsang et al., 2020"}} {{cite key="Hartl2021" doi="10.1073/pnas.2019683118" text="Hartl et al., 2021"}} {{cite key="Zou2022" doi="10.1038/s42005-022-00935-x" text="Zou et al., 2022"}} {{cite key="Qin2023d" doi="10.1063/5.0140662" text="Qin et al., 2023"}} {{cite key="Zou2024" doi="10.1016/j.cnsns.2023.107666" text="Zou et al., 2024"}} {{cite key="Jebellat2024" doi="10.1016/j.robot.2024.104659" text="Jebellat et al., 2024"}} {{cite key="Lin2024" doi="10.1103/PhysRevResearch.6.033016" text="Lin et al., 2024"}} consider the constraints of physically force-free shape-deforming locomotion of plastic model microswimmers in an effort to identify swimming gates that explicitly utilize the hydrodynamic interactions between different body-parts in a viscous environment.
Modeling such a *body-brain-environment* offers explicit and more realistic behavior of the response of an organism to environmental conditions {{cite key="Chiel1997" doi="10.1016/S0166-2236(97)01149-1" pmid="9416664" text="Chiel et al., 1997"}} {{cite key="Cohen2014a" doi="10.1016/j.conb.2013.12.003" pmid="24709607" text="Cohen et al., 2014"}}.

A prominent model that has frequently been investigated with RL techniques is the (generalized) Najafi-Golestanian (NG) microswimmer {{cite key="Najafi2004" doi="10.1103/PhysRevE.69.062901" pmid="15244646" text="Najafi et al., 2004"}} {{cite key="Earl2007" doi="10.1063/1.2434160" pmid="17313234" text="Earl et al., 2007"}} {{cite key="Golestanian2008" doi="10.1103/PhysRevE.77.036308" text="Golestanian et al., 2008"}}, typically consisting of $N=3$ (or more) concentrically aligned beads immersed into a viscous environment.
Such a composite $N$-bead NG microswimmer can self-propel via nonreciprocal periodic shape deformations that are induced by coordinated time-dependent periodic forces applied to every bead which sum up to zero for force-free microswimmers. 
Typical strategies to describe autonomous microswimmer locomotion utilize a centralized controller that integrates all the information about the current state of the microswimmer in its environment (comprising internal degrees of freedom, and potential environmental cues such as chemical field concentrations). As such, it proposes control instructions for every actuator in the system, thereby inducing dynamics, , body deformations, that are most optimal for a specific situation given a particular task {{cite key="Tsang2020" doi="10.1103/PhysRevFluids.5.074101" text="Tsang et al., 2020"}} {{cite key="Hartl2021" doi="10.1073/pnas.2019683118" text="Hartl et al., 2021"}} {{cite key="Jebellat2024" doi="10.1016/j.robot.2024.104659" text="Jebellat et al., 2024"}}.
To substitute and mimic the complex and adaptable decision-making machinery of biological microswimmers, such controllers are often realized by trainable Artificial Neural Networks (ANNs).

Centralized decision-making relies on the (sensory) input of all individual body parts of a composite microswimmer, , quantities such as the relative positions, velocities, or other degrees of freedom for all $N$ beads, and the corresponding control actions target all system actuators, , what forces to apply to every one of the $N$ beads.
While the number of trainable parameters of a controller ANN scales at least quadratically with the number of beads $N$, the number of possible perceivable states and controlling actions scales in a combinatorial way with the number of degrees of freedom of the sensory input and the action output.
This not only immensely complicates deep-learning procedures {{cite key="Sutton1998" text="Sutton et al., 2018"}} but essentially renders exhaustive approaches infeasible given the vast combinatorial space of possible input-output mappings for large $N$.
Thus, while generalized NG swimmers with $N3$ have been successfully trained to perform locomotion or chemotaxis tasks {{cite key="Tsang2020" doi="10.1103/PhysRevFluids.5.074101" text="Tsang et al., 2020"}} {{cite key="Hartl2021" doi="10.1073/pnas.2019683118" text="Hartl et al., 2021"}} {{cite key="Jebellat2024" doi="10.1016/j.robot.2024.104659" text="Jebellat et al., 2024"}}, they have been limited to a relatively small number of body parts, , a small number of degrees of freedom, $N10$, so far.

However, even unicellular organisms are fundamentally made of (many) different parts, which (co-)operate in a seamlessly coordinated way:
in biological microswimmers, for example, collective large body deformations are typically achieved through orchestrated and cooperative action of molecular motors and other involved proteins, inducing, , the local deformation of the cilia-forming axoneme *via* localized contractions and extensions {{cite key="Walczak1994" doi="10.1002/cm.970270202" pmid="8162618" text="Walczak et al., 1994"}} {{cite key="Bray2000" text="Bray et al., 2000"}}.
Consequently, such organisms -- without an apparent centralized controller -- cooperatively utilize their body components in a fully self-orchestrated way in order to swim by collectively deforming and reconfiguring their body shape.
Moreover, such *decentralized* navigation policies tend to be robust and failure tolerant with respect to changing morphological or environmental conditions, e.g., if parts of the locomotive components are disabled or missing or unforeseeable situations are encountered.
Strong signs of such generalizing problem-solving skills are observed, for example, in cells {{cite key="Renkawitz2019" doi="10.1038/s41586-019-1087-5" text="Renkawitz et al., 2019"}}, slime molds {{cite key="Reid2012a" doi="10.1073/pnas.1215037109" pmid="23045640" text="Reid et al., 2012"}}, and swarms {{cite key="Bonabeau1999" text="Bonabeau et al."}} {{cite key="Kennedy2006" doi="10.1007/0-387-27705-6_6" text="Kennedy et al., 2006"}}, and, as recently suggested {{cite key="McMillen2024" doi="10.1038/s42003-024-06037-4" text="McMillen et al., 2024"}}, this fundamental ability of biological systems to self-organize via collective decision-making might be the unifying organizational principle for integrating biology across scales and substrates.
Thus, the plastic and functional robustness and the innate drive for adaptability found in biological systems might not only further robotics {{cite key="Stoy2002" doi="10.1109/TMECH.2002.806223" text="Stoy et al., 2002"}} {{cite key="Kurokawa2006" doi="10.1016/j.robot.2005.09.023" text="Kurokawa et al., 2006"}} {{cite key="Bongard2011" doi="10.1073/pnas.1015390108" pmid="21220304" text="Bongard et al., 2011"}} {{cite key="Pathak2019" text="Pathak et al., 2019"}} {{cite key="Kriegman2020" doi="10.1073/pnas.1910837117" text="Kriegman et al., 2020"}} {{cite key="Bing2020" doi="10.1016/j.neunet.2020.05.029" text="Bing et al., 2020"}} but facilitate unconventional forms of computation based on collective intelligence {{cite key="Bongard2009" doi="10.1109/MC.2009.104" text="Bongard et al., 2009"}} {{cite key="Zhu2018" doi="10.1098/rsos.180396" text="Zhu et al., 2018"}} {{cite key="Parsa2023" doi="10.1145/3583131.3590520" text="Parsa et al., 2023"}}.

So far it remains unclear how decentralized decision-making in a deformable microswimmer can lead to efficient *collective* locomotion of its body parts.
We thus investigate biologically motivated decentralized yet collective decision-making strategies of the swimming behavior of a generalized NG swimmer, which represents, , a unicellular organism, or a controllable swimming microrobot.
Furthermore, in our approach, we are able to overcome earlier limitations by extending our swimmers to much larger $N$ than previously feasible, allowing us to identify locomotion strategies in the limit $N $.
To this end, we interpret each bead of the microswimmer's body as an agent that can only perceive information about its adjacent beads and whose actions induce contractions or extensions of its adjacent muscles.
We substitute the internal decision-making machinery of such single-bead agents by ANNs and employ genetic algorithms and neuroevolution to machine learn optimal policies for such single-bead decision-making centers such that the entire $N$-bead swimmer can efficiently self-propel collectively, , in a decentralized way.
We show that the evolved policies are robust and failure-tolerant concerning morphological changes of the collective microswimmer and that such decentralized control - trained for microswimmers with a specific number of beads - generalizes well to vastly different morphologies.

## System

### The N-Bead Swimmer Model

Here, we investigate swimming strategies optimized by RL and the corresponding physical implications of $N$-bead generalized NG {{cite key="Najafi2004" doi="10.1103/PhysRevE.69.062901" pmid="15244646" text="Najafi et al., 2004"}} swimmer models moving in a fluid of viscosity $$. 
A swimmer consists of $N$ co-centrically aligned spheres of radius $R$ located at positions $x_i(t_k)$, $i=1, N$, at time $t_k$.
These beads are connected pairwise by massless arms of length $l_i(t_k) = x_i+1(t_k) - x_i(t_k)$, as illustrated in (A).
The swimmer deforms and moves by applying time-dependent forces $F_i(t_k) = F^a_i(t_k) + F^r_i(t_k)$ on the beads.
The active forces $F^a_i(t_k)$ are proposed by RL agents (see below),
and passive restoring forces {{cite key="Hartl2021" doi="10.1073/pnas.2019683118" text="Hartl et al., 2021"}} $F^r_i(t_k)$ are applied when arm lengths $l_i(t_k)$ becomes smaller than $0.7L_0$ or lager than $1.3L_0$, where we choose $L_0=10R$ as the reference arm length.
The swimmer is force-free, $_i F_i(t_k) =0$, and the bead velocities $v_i(t_k)$ are obtained in the Oseen approximation {{cite key="KimKarila" text="Kim et al., 2005"}}, $v_i = F_i/(6 R) + _j i F_j/(4 |x_i-x_j|)$, (see ).

### Modeling system-level decision-making with decentralized controllers

To identify the active forces $F^a_i(t_k)$ on the beads, we assign an ensemble of independent yet identical controllers to every bead which respectively can only perceive local information about adjacent beads (such as distances and velocities of their neighbors) and propose actions to update their respective states (such as proposing bead-specific forces to update their own positions).
Yet, these bead-specific agents follow a shared objective to collectively self-propel the entire $N$-bead swimmer's body.

More specifically - as illustrated in and detailed in - for each time $t_k$ the controller associated with the bead $i$ perceives its left- and right-neighbor distances, $_i(t_k)= l_i(t_k), l_i+1(t_k) $, and its own- and the neighboring beads' velocities, $_i(t_k)= v_i-1(t_k), v_i(t_k), v_i+1(t_k) $.
Moreover, each bead maintains an internal vector-valued state, $_i(t_k)$.
This state can be utilized by every controller to store, update, and actively share recurrent information with other beads that is not necessarily bound to the physical state of the swimmer but an emergent property of the collective RL system:

Every controller thus perceives its neighboring states, $_i(t_i)= _i-1(t_k), _i(t_k), _i+1(t_k) $, which additionally guide the agent's decision-making.
In total, the perception of a single bead agent is given by $_i(t_k)= _i(t_k), _i(t_k), _i(t_k) $.

After integrating information about its local environment $_i(t_k)$, the controller of each bead $i$ computes, and then outputs an action, $**a**_i(t_k)= _i(t_k), _i(t_k) $, comprising a *proposed* active force, $_i(t_k)$, and an internal state update, $_i(t_k+1) = _i(t_k) + _i(t_k)$ (see Fig. B).

Notable, the proposed forces are limited to $_i(t_k) [-F_0,F_0 ]$
where $F_0$ sets the force scale in our system and hence the maximum power consumption and bead velocities of the swimmer.

To model a force-free swimmer, we propose two different methods of how the mapping between the *proposed* forces $_i(t_k)$, and the *actual* active forces $F^a_i(t_k)$, is achieved:

First, we interpret the proposed forces as pairwise arm forces $_i(t_k)$ and $-_i(t_k)$ applied between two consecutive beads $i$ and $i+1$, respectively (see A).
This leads to the actual active forces $F^a_i(t_k) = _i(t_k) - _i-1(t_k)$ for beads $i=1,N$, where we treat the swimmer's ``head'' and ``tail'' separately by setting $_N(t_k)=0$ and introducing $_0(t_k)=0$.
This automatically ensures $_i=1^N F_i^a(t_k)=0$.
In this sense, the proposed actions can be understood as local decisions to expand/contract muscles between the beads where the maximum local power input on a bead is constrained.

Second, we assume that the proposed force $_i(t_k)$ of every controller directly targets the actual force applied to its associated bead, but, to fulfill the force-free condition, we subtract the mean $(t_k)=N_j=1^N_j(t_k)$ from every proposed force and arrive at
$F^a_i(t_k)=_i(t_k)-(t_k)$ (see B).
Hence the first approach ensures the global force-free condition via a series of locally annihilating pair-forces motivated by biological force dipole generation at small scales that cause the arms between the corresponding beads $i$ and $(i+1)$ to contract or extend.
In turn, the second approach regularizes the forces by collective feedback (via $(t_k)$) and can be interpreted as a mean-field approach
that may be utilized by external controllers for artificial microswimmers {{cite key="Muinos-Landin2021" doi="10.1126/scirobotics.abd9285" text="Muinos-Landin2021, 2021"}}.
Henceforth, we refer to the first scenario as *, and to the second scenario as * microswimmers, and alike for the corresponding self-navigation strategies or policies.
We note that for both microswimmers the total force per bead is constrained to $F_i(t_k) [-2F_0, 2F_0 ]$, except for the first and last bead of which are only connected to a single muscle such that for swimmers $F_0(t_k)$ and $F_N(t_k) [-F_0, F_0 ]$.

Following RL terminology, we refer to the mapping between perceptions and actions of an agent (or here synonymously, a controller) as its *policy*, $_i: _i(t_k) _i(t_k)$.
In general, such a policy is a complicated and complex function of the input, and Artificial Neural Networks (ANNs) as universal function approximators {{cite key="Hornik1989" text="Hornik et al., 1989"}} are well-suited tools to parameterize these objects for arbitrary agents and environments (see ).
Thus, we approximate the RL agent's policy $_i$ by an ANN, formally expressed as a function $f_()$ with parameters $$, such that $_i(t_k)=f_(_i(t_k))$.
More specifically, we treat a single $N$-bead swimmer as a multi-agent system, each bead being equipped with a functionally identical but operationally independent ANN-based controller, $f_()$.
This renders the system reminiscent of a *Neural Cellular Automaton* {{cite key="Mordvintsev2020" doi="10.23915/distill.00023" text="Mordvintsev et al., 2020"}} (NCA) with the extension that the decentralized actions of all individual controllers give rise to a collective locomotion policy $= _1, , _N f_(_1(t_k)),,f_(_N(t_k)) $, of the entire virtual organism (see also Ref. {{cite key="Risi2022a" text="Pontes-Filho et al., 2022"}}).
Notably, only a single set of parameters $$ is used for all $N$ bead-specific agents, , the same ANN controller is deployed to every bead;
the states of the latter only differ in their initial conditions and subsequent input-output-history).
For our purposes, this renders the optimization problem much more tractable compared to situations with a single centralized controller, $ f_(_1(t_k),,_N(t_k))$, especially for large swimmer morphologies.

Here, we aim at identifying optimal and robust swimming gates for arbitrarily large $N$-bead swimmers, which translates to finding suitable ANN parameters, , such that the bead-specific perception-action cycles, $_i(t_k)=f_^(_i(t_k))$, collectively self-propel the multi-agent system efficiently in a certain direction.
More specifically, the set of parameters $$ comprises the weights and biases of the agent's ANN-based controller, which we designed to be numerically feasible for our neuroevolution approach (see below): 
In stark contrast to traditional RL agents, with often more than tens or hundreds of thousands of parameters, we here utilize a predefined architecture inspired by Refs. {{cite key="Hartl2024" doi="10.3390/e26070532" text="Hartl et al., 2024"}} {{cite key="Tang2021" text="Tang et al., 2021"}} with only parameters (see ).
Thus, we can utilize evolutionary algorithms {{cite key="Katoch2020" doi="10.1007/s11042-020-10139-6" text="Katoch et al., 2020"}} (EAs), specifically a simple genetic algorithm {{cite key="Ha2017blog" text="Ha et al., 2017"}} discussed in , to adapt the ANN parameters (but not the ANN topology {{cite key="Hartl2021" doi="10.1073/pnas.2019683118" text="Hartl et al., 2021"}}) such that the entire $N$-bead swimmer's mean center of mass (COM) velocity, $v_T=N ,T|_i=1^N(x_i(T) - x_i(0) )|$, is maximized for a predefined swimming duration , where $ t=5 R^2/F_0$ is the time interval between two consecutive perception-action cycles of an RL agent.
$T$ is chosen sufficiently large to provide the respective $N$-bead swimmer enough time to approach a steady swimming state and to execute several swimming strokes, starting from randomized initial positions.
Thus, we define the objective, or fitness score as the mean COM velocity $r= v_T_N_e$, averaged over $N_e=10$ statistically independent episodes, and search for through variation $ $ of the parameters $$ via EAs, as detailed in .

## Results

### Individual, bead-specific decisions facilitate collective swimming of an $N$-bead swimmer

We utilize EAs to optimize the parameters of the ANN-based controllers (which are deployed to every bead in a specific morphology) for different realizations of our multi-agent microswimmer models.
More specifically, we deploy morphologies ranging from $N=3$ to $N=100$ beads of microswimmers and train every swimmer of different size $N$ for both types independently via EAs to self-propel by maximizing their respective fitness score $r$.
For details on the utilized ANNs and the applied EA we refer to .

The training progress is presented in (C) exemplarily for microswimmers of different morphologies $N$, demonstrating that the proposed decentralized decision-making strategy is capable of facilitating fast system-level swimming gates for all the considered swimmer sizes up to $N=100$.
Thus, our method removes the bottleneck for machine-learning navigation policies of large-scale microswimmers by employing computationally manageable local ANN-based perception-action loops of their bead-specific agents.
To the best of our knowledge, this is the first time successful training of microswimmers with such a large number of degrees of freedom has been achieved.

### Different strategies of autonomy: Large-scale coordination enables fast swimming

Employing the learned policies of both microswimmers for different body sizes, the number of beads $N$, we determine the respective stroke-averaged COM velocities $$,
which increase monotonously with $N$ as depicted in (A,B).
We normalize all velocities here with $v_0=2F_0/(6 R)$, the velocity of a bead dragged by an external force of strength $2F_0$.
Interestingly, swimmers are significantly faster compared to swimmers by almost one order of magnitude, especially for large $N$.
As illustrated in (A), for microswimmers with locally ensured force-free conditions, the mean COM velocity $ v$ saturates with increasing $N$ 
at $_/v_00.03$ for $N=100$.
In contrast (c.f., (B)), the fastest microswimmer, again at $N=100$, achieves a maximum COM velocity of $_/v_00.15$.

The insets in panels (A, B) illustrate results for the well-studied three-bead swimmer ($N=3$).
First, they show the characteristic periodic *1-step-back-2-step-forward* motion of the 
COM trajectory {{cite key="Najafi2004" doi="10.1103/PhysRevE.69.062901" pmid="15244646" text="Najafi et al., 2004"}}.
Second, the corresponding steady state phase space dynamics of the active forces on beads 1 and 3, $(F^a_1, F^a_3)$, and of the arm lengths $(l_1, l_2)$, reiterating the periodic motion.
Note that the force on bead 2 simply follows from $F^a_2 = - F^a_1 - F^a_3$.
While both three-bead swimmers move at comparable speed, this is achieved with different policies, as can be seen by the different phase space curves (see also Movie S1).

In panels (C) and (D) we present trajectories of both the COM and bead-specific coordinates (top panels; respective insets emphasize the COM dynamics), and of the bead-specific proposed forces (bottom panels) for an $(N=15)$-bead - and $(N=100)$-bead microswimmer, respectively.
These selected trajectories demonstrate the genuinely different swimming strategies for microswimmers (which have notably been optimized with the same EA settings).

In microswimmers ( (C)), the pairwise arm forces induce periodic waves of arm contractions of relatively high frequency but small wavelength, which travel through- and move forward the body of the $N$-bead microswimmer.
For swimmers with a sufficiently large number of beads $N$ this leads to a relatively smooth and linear COM motion (see inset in (C)).

In stark contrast, the fastest swimming strategies for microswimmers ( (D)) assumes coordinated arm strokes across large fractions of their bodies, essentially contracting and extending almost the entire swimmer simultaneously, which is reflected in the oscillatory COM motion even for very large $N$ (see inset in (D)).
This large-scale coordination exceeds the capabilities of the locally interlocked policies of microswimmers and strikes us as an emergent phenomenon {{cite key="Anderson1972" doi="10.1126/science.177.4047.393" text="Anderson, 1972"}} which - still based on purely local decision-making - is facilitated by the mean-field motivated feedback of the mean proposed force of all the agents in the system:
 microswimmers seemingly act as a single entity {{cite key="Levin2019" doi="10.3389/fpsyg.2019.02688" text="Levin et al., 2019"}}, despite the fact that the precise number of constituents, $N$, is not important and can vary (see also Movies S2 and S3).

As shown in (D), typical emergent swimming gaits of the respective swimmers are reminiscent of the large amplitude contraction-wave based locomotion of crawling animals such as caterpillars {{cite key="VanGriethuijsen2014" doi="10.1111/brv.12073" pmid="24405585" text="van Griethuijsen et al., 2014"}}.
Similarly, the crawling locomotion of crawling fly larvae had been optimized using RL recently {{cite key="Mishra2020a" doi="10.1098/rsif.2020.0198" pmid="32842883" text="Mishra et al., 2020"}}.
In the context of locomotion in viscous fluids, large-amplitude traveling waves along the body have been discussed as an alternative swimming strategy of flagella-less organisms {{cite key="Ehlers1996a" doi="10.1073/pnas.93.16.8340" pmid="8710872" text="Ehlers et al., 1996"}} {{cite key="Najafi2005" doi="10.1088/0953-8984/17/14/009" text="Najafi et al., 2005"}}.

### Transferable evolved policies: decentralized decision-making generalizes to arbitrary morphologies

 
 
 
 (**A**) and (**B**): Cross-policy *transferability* evaluations, depicting the stroke-averaged COM velocity $$ of $N$-bead microswimmers deployed with policies optimized for $N_$ (color-coding) for microswimmers, respectively.
 The vast majority of the policies evolved for $N_$-beads generalize well to vastly different $N$-bead morphologies without further optimization.
 (**C**) and (**D**): The mean angular velocity $$ of the arm-length limit-cycle dynamics of the most optimal $N$-bead microswimmers, respectively (blue circles; fastest policies trained with $N_$-beads and deployed to $N$-bead microswimmers);
 magenta $$ symbols illustrate $$ for the corresponding training conditions, $N=N_$.
 (**E,F**) and (**G,H**): Similar to (**C,D**), but showing the mean cross-correlation time $$ ((**E,F**), see text) between neighboring arm lengths,
 
 and the corresponding (dimensionless) wavelength $$ ((**G,H**), see columns in lower panels of (C, D) at fixed time $t_k$ and see text) of microswimmers, respectively, as a function of $N$.
 Dashed lines indicate functional fits: 
 (**C**) $ a N + b$ with $a = -5.2610^-3 / t$ and $b = 1.1310^-1 / t$.
 (**D**) $ N^$ with 
 $=3.9210^-1 / t$ and $ = -8.1910^-1$. 
 (**E**) $12.2 t$. 
 (**G**) $ a N + b$ with $a = 2.3710^-1$ and $b = 4.64$. 
 (**H**) $ N^$ with $=1.33$ and $ = 9.1710^-1$.
 
 

We have recently shown that biologically inspired NCA-based multi-agent policies - especially when evolved via evolutionary processes - can display behavior that is highly robust against structural and functional perturbations and exhibit increased generalizability, adaptability, and transferability {{cite key="Hartl2024" doi="10.3390/e26070532" text="Hartl et al., 2024"}} {{cite key="Manicka2022" doi="10.3390/e24010107" text="Manicka et al., 2022"}}.
We thus investigate here, whether our decentralized locomotion policies, which are genuinely evolved for microswimmer bodies with exactly $N_$ beads, generalize to morphological changes.
More specifically, we carefully optimize ANN policies for a particular number of $N_=3$ to $100$ beads (as discussed above) and deploy them - without any retraining or further adaptation - into microswimmer bodies with a different number of $N=3$ to $300$ beads instead to evaluate the corresponding swimming velocities for such *cross-policy* environments.

Remarkably, as illustrated in (A) and (B), we find that the vast majority of all policies that are most optimal for a particular value of $N_$ are also highly effective in self-propelling microswimmers with $N N_$ for both , respectively.
This even holds for situations where $N_ N$, such as $N_=3$ and $N=300$.
Notably, we did not explicitly optimize for this property at all, but it is an emergent phenomenon of the inherent decentralized decision-making of the system.
Thus, the collective nature of the proposed swimming policies renders the evolved locomotive strategies highly adaptive to morphological changes, irrespective of the specific number of beads $N$ used during deployment.
Only a few combinations of $N_T$ and $N$, in particular for microswimmers, are unsuccessful and do not lead to (fast) locomotion.

Moreover, the set of policies evolved and deployed for different bead numbers of $N_$ and $N$, respectively, allows us to estimate a trend for optimal swimming gates for large $N$:
In steady state, the arm-lengths $l_i(t_k)$ of an arbitrary trained $N_$-bead swimmer describe limit cycle dynamics in an $(N-1)$-dimensional phase space (c.f, ).
Then, all arms oscillate at the same angular velocity $$ and exhibit the same cross-correlation times $$ to their neighboring arms, where $l_i+1(t_k) = l_i(t_k-)$, and we can express each of the $i=1,,N$ arm lengths as a $2$-periodic function $ l_i(t) = f_((t - i ,) , + )$, with the phase shift $$ defining the initial conditions; 
for more details about $$ and $$ we refer to .
Notably, we can also write $ l_i(t)$ in the form of a wave-equation as
$ l_i(t) = f_(t + 2 i/ + )$, where the bead index $i$ controls the ``spatial'' oscillations at a (dimensionless) wavelength $=$ irrespective of the corresponding physical bead positions $x_i(t_k)$.

In (C, E, G), we respectively present $$, $$, and $$ for the fastest microswimmers as a function of $N$ (blue circles), additionally to the training conditions where $N=N_$ (magenta ``$$'' symbol).
We can see that these quantities are almost independent of $N$, and we observe only weak logarithmic dependencies of $$ and $$ (see caption).
In contrast, for (see (D, F, H)), the angular velocity is approximately inverse to the swimmer length $ N^-1$, and the wavelength almost linear to $N$, $ N$ (detailed fits see caption).
As a result, the evaluated $$ values for microswimmers ( (F))
are almost constant and the values are comparable to those of the microswimmer, but slightly decrease with $N$.

### Large-scale coordination leads to efficient locomotion

 
 
 
 (**A**) and (**B**): Hydrodynamic efficiency $$ of the most optimal $N$-bead microswimmers (blue circles), respectively;
 magenta $$ symbols emphasize the efficiency of microswimmers trained with $N=N_$. 
 
 
 
 (**C**) and (**D**): 
 
 stroke-averaged COM velocity per bead $ v/N$ for the respective microswimmers.
 The insets show a power law decay, $( v/v_0)/N= ,N^-$, with 
 $=2.3410^-2$, $=9.5310^-1$ (**C**) and 
 $=2.8310^-2$, $=6.4110^-1$ (**D**), (black dashed lines).
 
 
 

In our approach we limit the maximum forces on each of the beads, and thus the maximum bead velocities. This procedure is somewhat similar as fixing the total power consumption of the swimmer.
In previous optimization procedures on 3- and N-bead swimmers commonly the swimming efficiency is optimized {{cite key="Nasouri2019" doi="10.1103/PhysRevFluids.4.073101" text="Nasouri et al., 2019"}} {{cite key="Wang2019c" doi="10.3390/app9194023" text="Wang et al., 2019"}}, where e.g. the power consumption of the entire swimmer is taken into account as a single, global quantity.
In contrast, in our work we set local constraints on the swimmer by limiting the forces on every bead.
Although we hence did not optimize in our RL procedure for the hydrodynamic efficiency $$ of our swimmers, we measure $$ determined by {{cite key="Lauga2009a" doi="10.1088/0034-4885/72/9/096601" pmid="269292100002" text="Lauga et al., 2009"}} {{cite key="Nasouri2019" doi="10.1103/PhysRevFluids.4.073101" text="Nasouri et al., 2019"}} $ = 6 R_^2/$ where $=T _i v_i(t) F_i(t)t$ is the stroke-averaged power consumption, and $R_$ is the effective radius of our swimmers.
There is no unique way to define $R_$ of our swimmer (see also the discussion in Ref. {{cite key="Nasouri2019" doi="10.1103/PhysRevFluids.4.073101" text="Nasouri et al., 2019"}}), and it is hence not straightforward to compare $R_$ of swimmers of different size $N$.
We choose here $R_=NR$ which approximates the combined drag on all of the spheres neglecting hydrodynamic interactions.
The power consumption is naturally limited to be $<_$ with $_ = 2NF_0v_0=2NF_0^2/(6 R)$, for both cases .
However swimmers can exploit their higher freedom to adjust the forces on the beads compared to the arm-force-limited swimmer to locomote at higher speed, and hence at higher efficiency $$.
As seen in (A,B) for both swimmers the efficiency increases with swimmer length $N$ and levels off at large $N$.
The efficiency is relatively low for all swimmer lengths $N$ for swimmers, and is limited to $ 0.12 In contrast, long swimmers can reach surprisingly high efficiencies of even $ 1.5 As discussed above, a larger microswimmer can swim faster due to the emergence of long-wavelength longitudinal waves.
Indeed it thus is not surprising that longer swimmers are faster than shorter ones.
Animals typically scale their speed with their size {{cite key="Meyer-Vernet2015" doi="10.1119/1.4917310" text="Meyer-Vernet et al., 2015"}}.
Here we determine the swimmer speed per size $/N$ depending on $N$ as shown in (C,D), where we identify a maximum for $N=4$ for and at $N=8$ for .
Hence these swimmers need the smallest amount of time to swim their own body size $NL_0$ compared to swimmers of different $N$.
For large $N$, $/N$ decays with a power law (see inset (C,D)).

### Towards drug delivery: Robust- and failure tolerant locomotion allows cargo transport without re-training

Since our evolved microswimmer policies show strong resilience even against significant morphological perturbations (see ), we aim to investigate this operational plasticity even further:
Exemplarily for the most optimal microswimmers with , we systematically load the arms with extra passive ``cargo'' beads of variable radius $R_c$, and evaluate the dynamics of the corresponding loaded microswimmer consisting now of $N=13+1$ beads, without retraining or further optimization.

These cargo beads can geometrically be located between two neighboring beads of the microswimmer, but remain functionally disjoint from the latter (cargo beads are not connected by arms to any body beads): 
when placed at an arm $l_i$, a cargo bead does not disrupt the exchange of information between the corresponding beads $i$ and $(i+1)$ and thus does not affect the inputs of the respective bead-specific ANNs.
Since cargo beads are passive elements, they do not propose active forces independently, $F_c^a(t_k)=0$, and are moved around solely by the hydrodynamic interaction with the other beads and the restoring spring forces of nearby beads.
This ensures that a cargo bead is topologically fixed in the microswimmer's body.

 (A) and (B) demonstrates, that our approach of utilizing decentralized, bead-specific controllers for $N$-bead microswimmer locomotion not only gives rise to highly robust self-propulsion policies (see ) but can also be used ``out of the box'' for cargo transport applications {{cite key="Abdallah2020" doi="10.1103/PhysRevApplied.14.024071" text="Daddi-Moussa-Ider et al., 2020"}}:
We show that both microswimmers are capable of swimming while having additional cargo beads of various sizes located at different internal positions, , at different arms along their main axes.
While the presence of cargo beads significantly restrain the neighboring beads from adapting the adjacent arm-length, essentially locking the corresponding arm, the remaining functional beads self-propel the entire microswimmer effectively.
We further emphasize that, in general, the swimming speed decreases with increasing cargo size, $R_c$.

Next, we successively fill all arms of a single microswimmer from the left, $l_1$, to the right, $l_N_c$, simultaneously with a total number of $N_c=1,,(N-1)$ cargo beads of equal radius $R_c$ (one cargo per arm) and measure the speed of the correspondingly loaded $(N+N_c)$-bead microswimmers as a function of the number of loaded arms and cargo size.
Both microswimmers are capable of transporting multiple cargo loads at once efficiently, as illustrated in (C) and (D):
they can carry up to $50-60 Thus, our evolved navigation policies of the proposed microswimmer system not only show strong resilience against partly significant morphological changes of the swimmer's body (see also ), but even against functional failures of single or multiple actuators (c.f., blocked arms in ).
We emphasize that this goes well beyond what the swimmers experienced during training and is a clear sign of generalizability.
Notably, while we fixed $N=13$ to demonstrate cargo transport, it can be applied to different swimmer realizations, , other morphologies and evolved policies.

## Conclusion

Our study demonstrates that machine-learning of decentralized decision-making strategies of the distributed actuators in a composite microswimmer can lead to highly efficient navigation policies of the entire organism that are, moreover, highly robust with respect to morphological changes or defects.

More specifically, we treat each of the $N$ beads of a generalized NG microswimmer model as an ANN-based agent that perceives information about its adjacent beads and whose actions induce activations of adjacent muscles.
Via genetic algorithms, we have optimized such single-bead decision-making centers to collectively facilitate highly efficient swimming gates on the system level of the NG swimmer.

In that way, we have identified locomotion strategies for increasingly large microswimmer bodies, ranging from $N=3$ to $N=100$, with hydrodynamic efficiencies of up to $1.5 to the best of our knowledge, this is the first demonstration of successfully training an $(N=100)$-bead microswimmer.

While having focused here on evolving swimming gates for NG microswimmers of fixed morphologies, we report that the optimized decentralized locomotion policies generalize well without any further optimization towards partly severe morphological changes:
policies optimized for an $N_$-bead microswimmer are in most cases also highly effective for $(N N_)$-bead morphologies, even if $N N_$ or vice versa.
This renders our approach robust and modular from both a physiological and information processing point of view {{cite key="Risi2022a" text="Pontes-Filho et al., 2022"}} {{cite key="Hartl2024" doi="10.3390/e26070532" text="Hartl et al., 2024"}}, going well beyond more traditional, in this sense much more brittle RL applications that are typically concerned with centralized controllers with a fixed number of inputs and outputs.

The limiting computational factor in our simulations is not the controller part, but the $(N^2)$ complexity of the hydrodynamic model, which could be leveraged by further modeling, numerical optimization, or hardware accelerators.
However, the scalability of our approach allows us to generalize the optimized policies as a function of $N$, again overcoming limitations posed by traditional RL methods, and leveraging analytical investigations {{cite key="Wang2019c" doi="10.3390/app9194023" text="Wang et al., 2019"}} of the generalized NG model to the limit of $N$.

Intriguingly, and as we demonstrate, the inherent robustness and increased structural and functional plasticity of the here investigated microswimmer locomotion policies, based on decentralized (collective) decision-making, makes our system directly suitable for cargo transport applications without further optimization or fine-tuning.
Since the here-proposed distributed ANN controllers and learning paradigm are not limited to integrating information of the local neighborhood of a single bead in an $N$-bead NG microswimmer, our approach can be extended to virtually arbitrary swimmer geometries and models.
Thus, our approach represents a promising framework to develop autonomous cargo transport- {{cite key="Abdallah2020" doi="10.1103/PhysRevApplied.14.024071" text="Daddi-Moussa-Ider et al., 2020"}}
or biomedically relevant drug-delivery systems {{cite key="Jang2019" doi="10.1088/1361-6439/ab087d" text="Jang et al., 2019"}} {{cite key="Singh2019" doi="10.1080/17425247.2019.1676228" text="Ajay Vikram Singh et al., 2019"}} {{cite key="Patra2013" doi="10.1039/c2nr32600k" text="Patra et al., 2013"}} {{cite key="Kievit2011" doi="10.1002/adma.201102313" text="Kievit et al., 2011"}}, especially when combined with chemotactic capabilities {{cite key="Hartl2021" doi="10.1073/pnas.2019683118" text="Hartl et al., 2021"}}.

Our interdisciplinary approach, integrating cutting-edge concepts from biology, biophysics, robotics, collective artificial intelligence, and artificial life {{cite key="Langton1997" text="Langton et al., 1997"}}, offers a promising path to designing and understanding robust and fault-tolerant microswimmer policies that are computationally efficient.
Reminiscent to the remarkable structural and functional plasticity of ``real'' biological matter {{cite key="Cooke1981" doi="10.1038/290775a0" text="Cooke et al., 1981"}}, we emphasize the striking inherent ability of our microswimmer policies to adapt without any retraining to functional perturbations or morphological changes ``out of the box''.
This resonates well with William James' definition of intelligence {{cite key="FieldsLevin2023" doi="10.1016/j.biosystems.2023.104927" text="Fields et al., 2023"}} {{cite key="McMillen2024" doi="10.1038/s42003-024-06037-4" text="McMillen et al., 2024"}} of ``achieving a fixed goal with variable means'', and raises interesting philosophical questions about the nature of emergent individuality {{cite key="Watson2022" doi="10.3389/fevo.2022.823588" text="Watson et al., 2022"}} and the role of collective intelligence {{cite key="McMillen2024" doi="10.1038/s42003-024-06037-4" text="McMillen et al., 2024"}} in multi-agent systems inspired by the multi-scale competency architecture of biology {{cite key="Hartl2024" doi="10.3390/e26070532" text="Hartl et al., 2024"}} {{cite key="Levin2023" doi="10.1007/s00018-023-04790-z" text="Levin et al., 2023"}} {{cite key="Levin2022TAME" doi="10.3389/fnsys.2022.768201" text="Levin et al., 2022"}}.

## Methods

### Hydrodynamic interactions and numerical details for the $N$-bead swimmer model

The microswimmer consists of $N$ hydrodynamically interacting beads located at positions $x_i(t_k)$, $i=1,,N$, at time $t_k$.
The bead positions change over time by applying forces $F_i(t_k)$, consisting of active ($F^a_i(t_k)$) and passive ($F^r_i(t_k)$) contributions.
At time $t_k$ the velocities of the beads $v_i(t_k)$ depend linearly on the applied forces through the mobility tensor $(t_k)$: $v_i(t_k) = _j_ij(t_k)F_j(t_k)$.
Self-mobilities are given by Stokes formula $_ii = 1/(6 R)$,
while cross-mobilities describe hydrodynamic interactions, which we consider in the far-field limit in the Oseen approximation: $_ij(t_k) = 1/(4 |x_i(t_k) - x_j(t_k)|)$.
Active forces $F_i^a(t_k)$ are applied as described in the main text.
We apply passive harmonic spring forces as pairwise restoring forces $F_i,i+1^r(t_k)$ between beads $i$ and $i+1$.
They depend on the arm length $l_i(t_k)$ between the beads and are applied if $l_i(t_k)<0.7L_0$ such that $F_i,i+1^r(t_k) = k (l_i(t_k) - 0.7L_0) < 0$,
or if $l_i(t_k) > 1.3L_0$ such that $F_i,i+1^r(t_k) = k (l_i(t_k) - 1.3L_0) > 0$, where $k=10F_0/R$ is the spring constant.
Every bead is potentially affected by restoring forces between both neighbor beads,
resulting in a total restoring force
$F_i^r(t_k) = -F_i-1,i^r(t_k) + F_i,i+1^r(t_k)$,
except for the beads at the end which only have a single neighbor bead 
where $F_1^r(t_k) = F_1,2^r(t_k)$
and $F_N^r(t_k) = -F_N-1,N^r(t_k)$.
This procedure limits the arm extensions, as can be seen for example in the inset of (A,B).
Note, both the active and passive forces sum up to zero individually, $_i F_i^r(t_k) = 0$ and $_i F_i^a(t_k)$.
The equations of motion of the microswimmer are then solved using a fourth-order Runge Kutta scheme using a sufficiently small time step $ t = t/10$. 

### Artificial Neural Network-based Decentralized Controllers

Mimicking the flexible operations of biological neural circuits, *Artificial Neural Networks* (ANNs) consisting of interconnected *Artificial Neurons* (ANs) have become invaluable numerical tools for statistical learning applications {{cite key="Goodfellow2016" text="Goodfellow et al., 2016"}}.
Each AN takes a set of inputs, , and maps them onto a single output value, $y$, through a weighted non-linear filter, $y=(+b)$, where the weights represent the strengths of every individual input connection, and $b$ is the bias, representing the AN's firing threshold {{cite key="Minsky1969" text="Minsky et al., 1969"}}.

ANNs are commonly organized into layers of ANs. 
A *Feed Forward* (FF) ANN transforms an input, , through a series of hidden layers ($i=1,, N_$) to an output vector, . 
Each layer's output is calculated as , where is the weight matrix and is the bias vector. 
In a FF ANN, the output of layer $i$ becomes the input to the next deeper layer $(i+1)$ through successive dot-products, until an output is generated.

Training an ANN thus involves optimizing a set of parameters, $= w_jk^(i), b^(i)_k $, , the entire network's weights and biases, such that the ANN's response to known inputs have minimal deviation to (typically predefined) desired outputs {{cite key="Rumelhart1986" text="Rumelhart et al., 1986"}} {{cite key="LeCun2015" doi="10.1038/nature14539" text="LeCun et al., 2015"}}.

Here, we utilize a single ANN that is independently deployed to every bead of an $N$-bead NG microswimmer to approximate a decentralized decision-making policy for autonomous locomotion of the entire virtual organism.
Thus, each ANN-augmented bead represents an agent that is immersed into a chain of $N$ single-bead agents comprising the body of an $N$-bead microswimmer (see ).

As detailed in , the bead-specific agents of the microswimmer successively perceive the states of their respective neighboring beads and integrate this local information to initiate swimming strokes locally, following a decentralized policy that self-propels the entire microswimmer in the hydrodynamic environment.

From the perspective of *Reinforcement Learning* {{cite key="Sutton1998" text="Sutton et al., 2018"}}, our approach can thus be considered a trainable multi-agent system that needs to utilize local communication and decision-making to achieve a target system-level outcome {{cite key="Hartl2024" doi="10.3390/e26070532" text="Hartl et al., 2024"}}.
The goal is to identify a set of ANN parameters $$ for the localized agents that facilitate such collective behavior, which we achieve here via evolutionary algorithms {{cite key="Hartl2024" doi="10.3390/e26070532" text="Hartl et al., 2024"}} (EAs), as detailed below.

Let us now specify the particular ANN architecture, and the perception (ANN input) and action (ANN output) conventions that we utilize in this contribution (as illustrated in ).

First, we define the neighborhood of a particular bead $i=1,, N$: 
In our example of a one-dimensional, linear $N$-bead swimmer, the direct neighbors of bead $i$ are given by the beads $i1$.
To address each bead in this ``$i$-neighborhood'', we introduce the index notation $i_=i+$ with $ -1, 0, 1 $; 
$i_0$ thus addresses bead $i$ itself.

Second, we define the perception, or ANN input of bead $i$ as $_i = _i_-1, _i_0, _i_-1 $, a composite matrix containing local, neighbor $i_$-specific perceptions, $_i_$, of bead $i$:
We define the neighbor-specific perception as $_i_=(l_i_, v_i_, _i)$, with bead $i_$-specific arm length to the neighboring beads $l_i_=|x_i-x_i_|$, bead velocity $v_i_$, and an internal, vector-valued state $_i^n_$ at time $t_k$ (see below);
out-of-bound inputs for the head and tail beads are discarded by formally setting $_0 = _N+1 = $ as we count $i=1,,N$.

The internal state of a bead is inspired by the cell state of a *Cellular-* {{cite key="vonNeumann1966" text="Von Neumann et al., 1966"}}, or rather *Neural Cellular Automaton* {{cite key="Mordvintsev2020" doi="10.23915/distill.00023" text="Mordvintsev et al., 2020"}} (NCA) that can be utilized by each bead to memorize or exchange information with neighbors.
Analogous to previous work {{cite key="Hartl2024" doi="10.3390/e26070532" text="Hartl et al., 2024"}}, we define the update of the internal state of a bead between two successive time steps as $_i(t_k+1) = (_i(t_k) + _i(t_k) + _)$, where we introduced a zero-centered Gaussian noise term of STD $_=2^-5$ increasing the robustness of evolved solutions {{cite key="Hartl2024" doi="10.3390/e26070532" text="Hartl et al., 2024"}}. 
Additionally, we clamp the elements of $_i(t_k)$ to the interval after each update.

Third, we here utilize a fixed ANN architecture and deploy it to every single-bead agent, as illustrated in (see Ref. {{cite key="Hartl2024" doi="10.3390/e26070532" text="Hartl et al., 2024"}}):
we partition a bead's ANN into a sensory module, $f_^(s)()$, and a policy module, $f_^(c)()$.
The sensory module maps each neighbor-specific input separately into a respective sensor embedding, $_i_(t_k)=f_^(s)(_i_(t_k))^n_$, that are merged into a bead-specific context matrix $_i(t_k)=(_i_-1(t_k), _i_0(t_k), _i_+1(t_k))$.
The subsequent policy module or controller ANN eventually outputs the action of the beads, $_i(t_k)=f_^(c)(_i(t_k)) = (_i, _i)$, proposing a bead-specific force (to-be regularized, $ F_i$, such that $_i F_i=0$, see ) and an internal state update $ _i^n_$.

Forth, we specifically utilize a single-layer FF sensory module, $f_^(s)()$, with $(N_0^(s)=2+n_)$ input and $N_1^(s)=n_$ output neurons with a $$ filter (the same network for all $3$ neighbors).
The $(3 n_)$ context matrix, $_i$, is then flattened into a $(3 ,n_)$-dimensional vector, which is processed by the policy module, $f_^(c)()$:
again, a single FF layer with $N_0^(c)=3 ,n_$ and $(N_1^(c)=1 + n_)$, followed by a clamping filter, .

Fifth, we use $n_=2$ and $n_=4$ in our simulations, resulting in $N_0^(s) (N_1^(s)+1)=20$ sensory module parameters, and $N_0^(c) (N_1^(c)+1)=39$ policy module parameters (accounting for the bias vectors), and thus in $N_=59$ ANN parameters in total.

### Genetic algorithm and neuroevolution of single-agent policies with collective goals

*Genetic Algorithms* (GAs) are heuristic optimization techniques inspired by the process of natural selection.
In GAs, a set (or a population) of size $N_$, $= _1,, _N_ $, of sets of parameters (or individuals), $_i^N_$, is maintained and modified over successive iterations (or generations) to optimize an arbitrary objective function (or a fitness score), $r(_i):^N_$ {{cite key="Katoch2020" doi="10.1007/s11042-020-10139-6" text="Katoch et al., 2020"}} {{cite key="Hartl2024" doi="10.3390/e26070532" text="Hartl et al., 2024"}}.

Many *Genetic*- or *Evolutionary Algorithm* (EA) implementations have been proposed, which essentially follow the same biologically-inspired principles:
Starting from an initial, often random population, high-quality individuals are selected (i) from the most recent generation for reproduction, depending on their associated fitness scores. 
Based on these selected high-fitness ``parent'' individuals, new ``offspring'' individuals are sampled, e.g., by genetic recombination (ii) of two mating parents, $i,j$, by randomly shuffling the elements (or genes) of their associated parameters, schematically expressed as $_o=_i _j$.
Such an offspring's genome can be subjected to random mutations (iii), typically implemented by adding zero-centered Gaussian noise with a particular STD, $_$, to the corresponding parameters, $_o_o+_$.
The offspring then either replace (iv) existing individuals in the population or are discarded depending on their corresponding fitness score, $r(_o)$. 
In that way, the population is successively updated and is thus guided towards high-fitness regions in the parameter space, , over many generations of successive reproduction cycles {{cite key="Ha2017blog" text="Ha et al., 2017"}} {{cite key="Hartl2024" doi="10.3390/e26070532" text="Hartl et al., 2024"}}.

Here, we utilize D. Ha's ``SimpleGA'' implementation {{cite key="Ha2017blog" text="Ha et al., 2017"}} (following steps (i)-(iv) above) to optimize the ANN parameters, $$, of the single-bead agents of the here investigated $N$-bead microswimmers, see and :
After initializing the ANN parameters of a population of size $N_=128$ by sampling from a zero-centered Gaussian of STD $_=0.1$, we successively (i) select at each generation the best $10 we fix the mutation rate in step (iii) to $_=0.1$ and typically perform multiple independent GA runs for generations (see ) each to ensure convergence of the evolved policies.
For every parameter set $$ (per run, and per generation), we evaluate the fitness score as the average fitness of independent episodes, each lasting for environmental time-steps.
For every episode, we randomize the respective $N$-bead swimmer's initial bead positions as $x_i(0) (=i ,L_0, =R)$ drawn from a standard normal distribution centered around $=i ,L_0$ with a STD of $=R$, and evaluate the episode fitness as mean center of mass velocity $v_T$ (see ).

### Swimming-gate Analysis

In , we define a $2$-period governing equation $ l_i(t) = f_((t - i ,) , + )$ for the actual arm lengths $l_i(t_k)$ for both $N$-bead microswimmers as a function of the mean angular velocity $=(N)$ and the mean neighbor arm cross-correlation time $=(N)$.
For all evolved microswimmer policies utilized in (A,B), we thus evaluate the corresponding mean angular velocity as $=N-1_i=1^N-1_i$ by averaging the most dominant angular velocities $_i$ extracted for every arm length $l_i(t)$ of a particular swimmer realization via Fourier transformation.
We further define $=N-1_i=1^N-1_i$, 
with $_i$ being the optimal time delay between neighboring arm lengths $l_i(t)$ and $l_i+1(t+_i)$ maximizing the overlap
$d_0^T l_i(t)l_i+1(t+) ,dt|_=_i = 0$.

## Acknowledgements

We thank Sebastian Risi and Santosh Manicka for helpful discussions. 
BH gratefully acknowledges an APART-MINT fellowship from the Austrian Academy of Sciences. 
ML gratefully acknowledges support via Grant 62212 from the John Templeton Foundation.
The computational results presented have been achieved (in part) using the Vienna Scientific Cluster 5.

## Author contributions

BH and AZ designed the study and wrote the paper.
BH developed the code and performed simulations.
BH and AZ analyzed results.
ML discussed results, and reviewed and commented on the manuscript.

## Author declarations section

The authors have no conflicts to disclose.

## Data availability statement

The data that support the plots within this paper and other ﬁndings of this study are available from the corresponding author upon request.

## References

## Bibliography

- {{cite key="Lauga2009a" doi="10.1088/0034-4885/72/9/096601" pmid="269292100002" text="Lauga et al., 2009"}} Lauga, Eric and Powers, Thomas R. (2009). {The hydrodynamics of swimming microorganisms} Rep. Prog. Phys.
- {{cite key="Elgeti2015" doi="10.1088/0034-4885/78/5/056601" text="Elgeti et al., 2015"}} Elgeti, J and Winkler, R G and Gompper, G (2015). {Physics of microswimmers—single particle motion and collective behavior: a review} Rep. Prog. Phys.
- {{cite key="Bechinger2016" doi="10.1103/RevModPhys.88.045006" text="Bechinger2016, 2016"}}  (2016). {Active Brownian Particles in Complex and Crowded Environments} Rev. Mod. Phys.
- {{cite key="Zottl2016" doi="doi:10.1088/0953-8984/28/25/253001" text="Zottl2016, 2016"}}  (2016). {Emergent behavior in active colloids} J. Phys. Condens. Matter
- {{cite key="Bray2000" text="Bray et al., 2000"}} Bray, Dennis (2000). {Cell movements: from molecules to motility}
- {{cite key="Wan2023" doi="10.1007/s10071-023-01819-5" text="Wan et al., 2023"}} Wan, Kirsty Y. (2023). {Active oscillations in microscale navigation} Animal Cognition
- {{cite key="Jang2019" doi="10.1088/1361-6439/ab087d" text="Jang et al., 2019"}} Jang, Deasung and Jeong, Jinwon and Song, Hyeonseok and Chung, Sang Kug (2019). {Targeted drug delivery technology using untethered microrobots: A review} Journal of Micromechanics and Microengineering
- {{cite key="Singh2019" doi="10.1080/17425247.2019.1676228" text="Ajay Vikram Singh et al., 2019"}} Ajay Vikram Singh, Mohammad Hasan Dad Ansari, Peter Laux and Andreas Luch (2019). Micro-nanorobots: important considerations when developing novel drug delivery platforms Expert Opinion on Drug Delivery
- {{cite key="Patra2013" doi="10.1039/c2nr32600k" text="Patra et al., 2013"}} Patra, Debabrata and Sengupta, Samudra and Duan, Wentao and Zhang, Hua and Pavlick, Ryan and Sen, Ayusman (2013). Intelligent, self-powered, drug delivery systems Nanoscale
- {{cite key="Kievit2011" doi="10.1002/adma.201102313" text="Kievit et al., 2011"}} Kievit, Forrest M. and Zhang, Miqin (2011). Cancer Nanotheranostics: Improving Imaging and Therapy by Targeted Delivery Across Biological Barriers Advanced Materials
- {{cite key="Brennen1977" doi="10.1146/annurev.fl.09.010177.002011" text="Brennen et al., 1977"}} Brennen, C and Winet, H (1977). {Fluid Mechanics of Propulsion by Cilia and Flagella} Ann. Rev. Fluid Mech.
- {{cite key="Barry2010a" doi="10.1073/pnas.1006327107" text="Barry et al., 2010"}} Barry, Nicholas P and Bretscher, Mark S (2010). {Dictyostelium amoebae and neutrophils can swim} Proc. Natl. Acad. Sci. U. S. A.
- {{cite key="Noselli2019" doi="10.1038/s41567-019-0425-8" text="Noselli et al., 2019"}} Noselli, Giovanni and Beran, Alfred and Arroyo, Marino and DeSimone, Antonio (2019). {Swimming Euglena respond to confinement with a behavioural change enabling effective crawling} Nat. Phys.
- {{cite key="Sutton1998" text="Sutton et al., 2018"}} Sutton, Richard S. and Barto, Andrew G. (2018). {Reinforcement Learning: An Introduction}
- {{cite key="Nasiri2023" doi="10.1209/0295-5075/acc270" text="Nasiri2023, 2023"}}  (2023). {Optimal active particle navigation meets machine learning (a)} EPL (Europhysics Lett.
- {{cite key="Zottl2023" text="Zottl2023, 2023"}}  (2023). {Modeling Active Colloids: From Active Brownian Particles to Hydrodynamic and Chemical Fields} Annu. Rev. Condens. Matter Phys.
- {{cite key="Colabrese2017" doi="10.1103/PhysRevLett.118.158004" text="Colabrese et al., 2017"}} Colabrese, Simona and Gustavsson, Kristian and Celani, Antonio and Biferale, Luca (2017). {Flow Navigation by Smart Microswimmers via Reinforcement Learning} Phys. Rev. Lett.
- {{cite key="Schneider2019" doi="10.1209/0295-5075/127/64003" text="Schneider et al., 2019"}} Schneider, E. and Stark, H. (2019). {Optimal steering of a smart active particle} Epl
- {{cite key="Hartl2021" doi="10.1073/pnas.2019683118" text="Hartl et al., 2021"}} Benedikt Hartl and Maximilian Hübl and Gerhard Kahl and Andreas Zöttl (2021). Microswimmers learning chemotaxis with genetic algorithms Proceedings of the National Academy of Sciences
- {{cite key="Paz2023" doi="10.1016/j.cnsns.2022.106909" text="Paz et al., 2023"}} Paz, Stevens and Ausas, Roberto F. and Carbajal, Juan P. and Buscaglia, Gustavo C. (2023). {Chemoreception and chemotaxis of a three-sphere swimmer} Communications in Nonlinear Science and Numerical Simulation
- {{cite key="Rode2024" doi="10.1103/PRXLife.2.023012" text="Rode et al., 2024"}} Rode, Julian and Novak, Maja and Friedrich, Benjamin M (2024). {Information Theory of Chemotactic Agents Using Both Spatial and Temporal Gradient Sensing} Phys. Rev. X Life
- {{cite key="Alonso2024" doi="10.1093/pnasnexus/pgae235" text="Alonso et al., 2024"}} Alonso, Albert and Kirkegaard, Julius B (2024). {Learning optimal integration of spatial and temporal information in noisy chemotaxis} PNAS Nexus
- {{cite key="Nasiri2024" doi="10.1073/pnas.2317618121" pmid="38557193" text="Nasiri et al., 2024"}} Nasiri, Mahdi and Loran, Edwin and Liebchen, Benno (2024). {Smart active particles learn and transcend bacterial foraging strategies} Proceedings of the National Academy of Sciences of the United States of America
- {{cite key="Tsang2020" doi="10.1103/PhysRevFluids.5.074101" text="Tsang et al., 2020"}} Tsang, Alan Cheng Hou and Tong, Pun Wai and Nallan, Shreyes and Pak, On Shun (2020). {Self-learning how to swim at low Reynolds number} Phys. Rev. Fluids
- {{cite key="Zou2022" doi="10.1038/s42005-022-00935-x" text="Zou et al., 2022"}} Zou, Zonghao and Liu, Yuexin and Young, Y. N. and Pak, On Shun and Tsang, Alan C.H. (2022). {Gait switching and targeted navigation of microswimmers via deep reinforcement learning} Communications Physics
- {{cite key="Qin2023d" doi="10.1063/5.0140662" text="Qin et al., 2023"}} Qin, Ke and Zou, Zonghao and Zhu, Lailai and Pak, On Shun (2023). {Reinforcement learning of a multi-link swimmer at low Reynolds numbers} Physics of Fluids
- {{cite key="Zou2024" doi="10.1016/j.cnsns.2023.107666" text="Zou et al., 2024"}} Zou, Zonghao and Liu, Yuexin and Tsang, Alan C.H. and Young, Y. N. and Pak, On Shun (2024). {Adaptive micro-locomotion in a dynamically changing environment via context detection} Communications in Nonlinear Science and Numerical Simulation
- {{cite key="Jebellat2024" doi="10.1016/j.robot.2024.104659" text="Jebellat et al., 2024"}} Jebellat, Iman and Jebellat, Ehsan and Amiri-Margavi, Alireza and Vahidi-Moghaddam, Amin and Nejat Pishkenari, Hossein (2024). {A Reinforcement Learning Approach to Find Optimal Propulsion Strategy for Microrobots Swimming at Low Reynolds Number} Robotics and Autonomous Systems
- {{cite key="Lin2024" doi="10.1103/PhysRevResearch.6.033016" text="Lin et al., 2024"}} Lin, Li-Shing and Yasuda, Kento and Ishimoto, Kenta and Komura, Shigeyuki (2024). {Emergence of odd elasticity in a microswimmer using deep reinforcement learning} Phys. Rev. Research
- {{cite key="Chiel1997" doi="10.1016/S0166-2236(97)01149-1" pmid="9416664" text="Chiel et al., 1997"}} Chiel, Hillel J. and Beer, Randall D. (1997). {The brain has a body: Adaptive behavior emerges from interactions of nervous system, body and environment} Trends in Neurosciences
- {{cite key="Cohen2014a" doi="10.1016/j.conb.2013.12.003" pmid="24709607" text="Cohen et al., 2014"}} Cohen, Netta and Sanders, Tom (2014). {Nematode locomotion: Dissecting the neuronal-environmental loop} Curr. Opin. Neurobiol.
- {{cite key="Najafi2004" doi="10.1103/PhysRevE.69.062901" pmid="15244646" text="Najafi et al., 2004"}} Najafi, Ali and Golestanian, Ramin (2004). {Simple swimmer at low Reynolds number: Three linked spheres} Phys. Rev. E
- {{cite key="Earl2007" doi="10.1063/1.2434160" pmid="17313234" text="Earl et al., 2007"}} Earl, David J. and Pooley, C. M. and Ryder, J. F. and Bredberg, Irene and Yeomans, J. M. (2007). {Modeling microscopic swimmers at low Reynolds number} J. Chem. Phys.
- {{cite key="Golestanian2008" doi="10.1103/PhysRevE.77.036308" text="Golestanian et al., 2008"}} Golestanian, Ramin and Ajdari, Armand (2008). {Analytic results for the three-sphere swimmer at low Reynolds number} Phys. Rev. E
- {{cite key="Walczak1994" doi="10.1002/cm.970270202" pmid="8162618" text="Walczak et al., 1994"}} Walczak, C. E. and Nelson, D. L. (1994). {Regulation of dynein-driven motility in cilia and flagella} Cell Motility and the Cytoskeleton
- {{cite key="Renkawitz2019" doi="10.1038/s41586-019-1087-5" text="Renkawitz et al., 2019"}} Renkawitz, J\"{o}rg and Kopf, Aglaja and Stopp, Julian and de Vries, Ingrid and Driscoll, Meghan K. and Merrin, Jack and Hauschild, Robert and Welf, Erik S. and Danuser, Gaudenz and Fiolka, Reto and Sixt, Michael (2019). Nuclear positioning facilitates amoeboid migration along the path of least resistance Nature
- {{cite key="Reid2012a" doi="10.1073/pnas.1215037109" pmid="23045640" text="Reid et al., 2012"}} Reid, Chris R. and Latty, Tanya and Dussutour, Audrey and Beekman, Madeleine (2012). {Slime mold uses an externalized spatial "memory" to navigate in complex environments} Proceedings of the National Academy of Sciences of the United States of America
- {{cite key="Bonabeau1999" text="Bonabeau et al."}} Bonabeau, Eric and Dorigo, Marco and Theraulaz, Guy (). Swarm Intelligence from Natural to Artificial Systems
- {{cite key="Kennedy2006" doi="10.1007/0-387-27705-6_6" text="Kennedy et al., 2006"}} Kennedy, James (2006). Swarm Intelligence Handbook of Nature-Inspired and Innovative Computing: Integrating Classical Models with Emerging Technologies
- {{cite key="McMillen2024" doi="10.1038/s42003-024-06037-4" text="McMillen et al., 2024"}} McMillen, Patrick and Levin, Michael (2024). Collective intelligence: A unifying concept for integrating biology across scales and substrates Communications Biology
- {{cite key="Stoy2002" doi="10.1109/TMECH.2002.806223" text="Stoy et al., 2002"}} Stoy, K. and Wei-Min Shen and Will, P.M. (2002). Using role-based control to produce locomotion in chain-type self-reconfigurable robots IEEE/ASME Transactions on Mechatronics
- {{cite key="Kurokawa2006" doi="10.1016/j.robot.2005.09.023" text="Kurokawa et al., 2006"}} Kurokawa, H. and Yoshida, E. and Tomita, K. and Kamimura, A. and Murata, S. and Kokaji, S. (2006). Self-reconfigurable M-TRAN structures and walker generation Robotics and Autonomous Systems
- {{cite key="Bongard2011" doi="10.1073/pnas.1015390108" pmid="21220304" text="Bongard et al., 2011"}} Bongard, Josh (2011). {Morphological change in machines accelerates the evolution of robust behavior} Proceedings of the National Academy of Sciences of the United States of America
- {{cite key="Pathak2019" text="Pathak et al., 2019"}} Pathak, Deepak and Lu, Christopher and Darrell, Trevor and Isola, Phillip and Efros, Alexei A (2019). Learning to Control Self-Assembling Morphologies: A Study of Generalization via Modularity Advances in Neural Information Processing Systems
- {{cite key="Kriegman2020" doi="10.1073/pnas.1910837117" text="Kriegman et al., 2020"}} Sam Kriegman and Douglas Blackiston and Michael Levin and Josh Bongard (2020). A scalable pipeline for designing reconfigurable organisms Proceedings of the National Academy of Sciences
- {{cite key="Bing2020" doi="10.1016/j.neunet.2020.05.029" text="Bing et al., 2020"}} Bing, Zhenshan and Lemke, Christian and Cheng, Long and Huang, Kai and Knoll, Alois (2020). Energy-efficient and damage-recovery slithering gait design for a snake-like robot based on reinforcement learning and inverse reinforcement learning Neural Networks
- {{cite key="Bongard2009" doi="10.1109/MC.2009.104" text="Bongard et al., 2009"}} Bongard, Josh (2009). Biologically Inspired Computing Computer
- {{cite key="Zhu2018" doi="10.1098/rsos.180396" text="Zhu et al., 2018"}} Zhu, Liping and Kim, Song-Ju and Hara, Masahiko and Aono, Masashi (2018). Remarkable problem-solving ability of unicellular amoeboid organism and its mechanism Royal Society Open Science
- {{cite key="Parsa2023" doi="10.1145/3583131.3590520" text="Parsa et al., 2023"}} Parsa, Atoosa and Witthaus, Sven and Pashine, Nidhi and O'Hern, Corey and Kramer-Bottiglio, Rebecca and Bongard, Josh (2023). Universal Mechanical Polycomputation in Granular Matter Proceedings of the Genetic and Evolutionary Computation Conference
- {{cite key="KimKarila" text="Kim et al., 2005"}} Kim, S and Karila, S J (2005). {Microhydrodynamics: Principles and Selected Applications}
- {{cite key="Muinos-Landin2021" doi="10.1126/scirobotics.abd9285" text="Muinos-Landin2021, 2021"}}  (2021). {Reinforcement Learning of Artificial Microswimmers} Sci. Robotics
- {{cite key="Hornik1989" text="Hornik et al., 1989"}} Hornik, Kurt and Stinchcombe, Maxwell and White, Halbert (1989). Multilayer feedforward networks are universal approximators Neural networks
- {{cite key="Mordvintsev2020" doi="10.23915/distill.00023" text="Mordvintsev et al., 2020"}} Alexander Mordvintsev and Ettore Randazzo and Eyvind Niklasson and Michael Levin (2020). Growing Neural Cellular Automata Distill
- {{cite key="Risi2022a" text="Pontes-Filho et al., 2022"}} Sidney Pontes-Filho and Kathryn Walker and Elias Najarro and Stefano Nichele and Sebastian Risi (2022). A Unified Substrate for Body-Brain Co-evolution From Cells to Societies: Collective Learning across Scales
- {{cite key="Hartl2024" doi="10.3390/e26070532" text="Hartl et al., 2024"}} Hartl, Benedikt and Risi, Sebastian and Levin, Michael (2024). Evolutionary Implications of Self-Assembling Cybernetic Materials with Collective Problem-Solving Intelligence at Multiple Scales Entropy
- {{cite key="Tang2021" text="Tang et al., 2021"}} Yujin Tang and David Ha (2021). The Sensory Neuron as a Transformer: Permutation-Invariant Neural Networks for Reinforcement Learning Advances in Neural Information Processing Systems
- {{cite key="Katoch2020" doi="10.1007/s11042-020-10139-6" text="Katoch et al., 2020"}} Katoch, Sourabh and Chauhan, Sumit Singh and Kumar, Vijay (2020). A review on genetic algorithm: past, present, and future Multimedia Tools and Applications
- {{cite key="Ha2017blog" text="Ha et al., 2017"}} Ha, David (2017). Evolving Stable Strategies blog.otoro.net
- {{cite key="Anderson1972" doi="10.1126/science.177.4047.393" text="Anderson, 1972"}} P. W. Anderson (1972). More Is Different Science
- {{cite key="Levin2019" doi="10.3389/fpsyg.2019.02688" text="Levin et al., 2019"}} Levin, Michael (2019). The Computational Boundary of a “Self”: Developmental Bioelectricity Drives Multicellularity and Scale-Free Cognition Frontiers in Psychology
- {{cite key="VanGriethuijsen2014" doi="10.1111/brv.12073" pmid="24405585" text="van Griethuijsen et al., 2014"}} van Griethuijsen, L. I. and Trimmer, B. A. (2014). {Locomotion in caterpillars} Biological Reviews
- {{cite key="Mishra2020a" doi="10.1098/rsif.2020.0198" pmid="32842883" text="Mishra et al., 2020"}} Mishra, Shruti and Van Rees, Wim M. and Mahadevan, L. (2020). {Coordinated crawling via reinforcement learning} Journal of the Royal Society Interface
- {{cite key="Ehlers1996a" doi="10.1073/pnas.93.16.8340" pmid="8710872" text="Ehlers et al., 1996"}} Ehlers, Kurt M. and Samuel, Aravinthan D.T. and Berg, Howard C. and Montgomery, Richard (1996). {Do cyanobacteria swim using traveling surface waves?} Proceedings of the National Academy of Sciences of the United States of America
- {{cite key="Najafi2005" doi="10.1088/0953-8984/17/14/009" text="Najafi et al., 2005"}} Najafi, Ali and Golestanian, Ramin (2005). {Propulsion at low Reynolds number} J. Phys. Condens. Matter
- {{cite key="Manicka2022" doi="10.3390/e24010107" text="Manicka et al., 2022"}} Manicka, Santosh and Levin, Michael (2022). Minimal Developmental Computation: A Causal Network Approach to Understand Morphogenetic Pattern Formation Entropy
- {{cite key="Nasouri2019" doi="10.1103/PhysRevFluids.4.073101" text="Nasouri et al., 2019"}} Nasouri, Babak and Vilfan, Andrej and Golestanian, Ramin (2019). {Efficiency limits of the three-sphere swimmer} Physical Review Fluids
- {{cite key="Wang2019c" doi="10.3390/app9194023" text="Wang et al., 2019"}} Wang, Qixuan (2019). {Optimal strokes of low reynolds number linked-sphere swimmers} Applied Sciences (Switzerland)
- {{cite key="Meyer-Vernet2015" doi="10.1119/1.4917310" text="Meyer-Vernet et al., 2015"}} Meyer-Vernet, Nicole and Rospars, Jean-Pierre (2015). {How fast do living organisms move: Maximum speeds from bacteria to elephants and whales} American Journal of Physics
- {{cite key="Abdallah2020" doi="10.1103/PhysRevApplied.14.024071" text="Daddi-Moussa-Ider et al., 2020"}} Daddi-Moussa-Ider, Abdallah and Lisicki, Maciej and Mathijssen, Arnold J.T.M. (2020). Tuning the Upstream Swimming of Microrobots by Shape and Cargo Size Phys. Rev. Appl.
- {{cite key="Langton1997" text="Langton et al., 1997"}} Langton, Christopher G (1997). Artificial life: An overview
- {{cite key="Cooke1981" doi="10.1038/290775a0" text="Cooke et al., 1981"}} Cooke, Jonathan (1981). Scale of body pattern adjusts to available cell number in amphibian embryos Nature
- {{cite key="FieldsLevin2023" doi="10.1016/j.biosystems.2023.104927" text="Fields et al., 2023"}} Chris Fields and Michael Levin (2023). Regulative development as a model for origin of life and artificial life studies Biosystems
- {{cite key="Watson2022" doi="10.3389/fevo.2022.823588" text="Watson et al., 2022"}} Watson, Richard A. and Levin, Michael and Buckley, Christopher L. (2022). Design for an Individual: Connectionist Approaches to the Evolutionary Transitions in Individuality Frontiers in Ecology and Evolution
- {{cite key="Levin2023" doi="10.1007/s00018-023-04790-z" text="Levin et al., 2023"}} Levin, Michael (2023). Darwin’s agential materials: evolutionary implications of multiscale competency in developmental biology Cellular and Molecular Life Sciences
- {{cite key="Levin2022TAME" doi="10.3389/fnsys.2022.768201" text="Levin et al., 2022"}} Levin, Michael (2022). Technological Approach to Mind Everywhere: An Experimentally-Grounded Framework for Understanding Diverse Bodies and Minds Frontiers in Systems Neuroscience
- {{cite key="Goodfellow2016" text="Goodfellow et al., 2016"}} Goodfellow, Ian and Bengio, Yoshua and Courville, Aaron (2016). Deep Learning
- {{cite key="Minsky1969" text="Minsky et al., 1969"}} Minsky, Marvin and Papert, Seymour (1969). Perceptron: an introduction to computational geometry The MIT Press, Cambridge, expanded edition
- {{cite key="Rumelhart1986" text="Rumelhart et al., 1986"}} Rumelhart, David E and Hinton, Geoffrey E and Williams, Ronald J (1986). Learning representations by back-propagating errors nature
- {{cite key="LeCun2015" doi="10.1038/nature14539" text="LeCun et al., 2015"}} LeCun, Yann and Bengio, Yoshua and Hinton, Geoffrey (2015). Deep learning Nature
- {{cite key="vonNeumann1966" text="Von Neumann et al., 1966"}} Von Neumann, John and Burks, Arthur W and others (1966). Theory of self-reproducing automata IEEE Transactions on Neural Networks
