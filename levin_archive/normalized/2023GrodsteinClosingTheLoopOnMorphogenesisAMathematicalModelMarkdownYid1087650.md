---
title: "Closing the loop on morphogenesis: a mathematical model of morphogenesis by closed-loop reaction-diffusion"
year: "2023"
doi: "10.3389/fcell.2023.1087650/full?&field=&journalName=Frontiers_in_Cell_and_Developmental_Biology&id=1087650"
source_format: "markdown"
source_path: "levin_archive\papers\2023GrodsteinClosingTheLoopOnMorphogenesisAMathematicalModel.md"
quality: "ok"
quality_reasons: ""
---

# Closing the loop on morphogenesis: a mathematical model of morphogenesis by closed-loop reaction-diffusion

- J G Joel Grodstein 1

Joel Grodstein 1

- P M Patrick McMillen 2

Patrick McMillen 2

- M L Michael Levin 2,3 *

- 1. Department of Electrical and Computer Engineering, Tufts University, Medford, MA, United States

1. Department of Electrical and Computer Engineering, Tufts University, Medford, MA, United States

- 2. Allen Discovery Center at Tufts University, Medford, MA, United States

2. Allen Discovery Center at Tufts University, Medford, MA, United States

- 3. Wyss Institute for Biologically Inspired Engineering at Harvard University, Boston, MA, United States

3. Wyss Institute for Biologically Inspired Engineering at Harvard University, Boston, MA, United States

- See more

Article metrics

## Abstract

Morphogenesis, the establishment and repair of emergent complex anatomy by groups of cells, is a fascinating and biomedically-relevant problem. One of its most fascinating aspects is that a developing embryo can reliably recover from disturbances, such as splitting into twins. While this reliability implies some type of goal-seeking error minimization over a morphogenic field, there are many gaps with respect to detailed, constructive models of such a process. A common way to achieve reliability is negative feedback, which requires characterizing the existing body shape to create an error signal–but measuring properties of a shape may not be simple. We show how cells communicating in a wave-like pattern could analyze properties of the current body shape. We then describe a closed-loop negative-feedback system for creating reaction-diffusion (RD) patterns with high reliability. Specifically, we use a wave to count the number of peaks in a RD pattern, letting us use a negative-feedback controller to create a pattern with N repetitions, where N can be altered over a wide range. Furthermore, the individual repetitions of the RD pattern can be easily stretched or shrunk under genetic control to create, e.g., some morphological features larger than others. This work contributes to the exciting effort of understanding design principles of morphological computation, which can be used to understand evolved developmental mechanisms, manipulate them in regenerative-medicine settings, or engineer novel synthetic morphology constructs with desired robust behavior.

## 1 Introduction: reaction/diffusion, positional information and scaling

The generation of complex form during embryonic development, and its repair and remodeling during regeneration, highlight fundamental problems that range from cell and evolutionary biology to control theory and basal cognition {{cite key="Pezzulo_and_Levin_2015" text="Pezzulo and Levin, 2015"}} {{cite key="Pezzulo_and_Levin_2016" text="Pezzulo and Levin, 2016"}} {{cite key="Harris_2018" text="Harris, 2018"}} {{cite key="Pezzulo_2020" text="Pezzulo, 2020"}}. How can collections of cells cooperate to reliably produce the same species-specific target morphology? Moreover, what mechanisms enable them to robustly do so despite various perturbations? For example, planarian flatworms regenerate their entire body from large or small fragments of any type Cebrià et al., 2018, while amphibian embryos maintain the right proportions even when many cells are missing {{cite key="Cooke_1979" text="Cooke, 1979"}} {{cite key="Cooke_1981" text="Cooke, 1981"}} or made too large {{cite key="Fankhauser_1945a" text="Fankhauser, 1945a"}} {{cite key="Fankhauser_1945b" text="Fankhauser, 1945b"}}. This homeostatic property of multicellular morphogenesis has numerous implications beyond basic science, as it represents an attractive target for regenerative medicine and synthetic bioengineering approaches that seek efficient methods for the control of growth and form. A number of mathematical frameworks have been developed to help understand, predict, and control the decision-making of cells in the morphogenetic problem space. Here, we first review several popular approaches to modeling this process, highlighting their positive features and limitations. We then propose a new model which has interesting and useful features for quantitative modeling of morphogenesis.

Negative feedback is a very common and effective means of achieving reliability in nature {{cite key="Alon_2019" text="Alon, 2019"}}. We will consider negative-feedback systems to arrive at a target body shape. We consider, as an example, the specific question of how morphogenesis creates bodies with five toes rather than four or six. In mice, this has been shown to be accomplished with a five-peaked reaction-diffusion pattern {{cite key="Raspopovic_et_al__2014" text="Raspopovic et al., 2014"}}.

More generally, reaction-diffusion (RD) and positional information (PI) are perhaps the two best known hypotheses in the field of morphogenesis. Green {{cite key="Green_and_Sharpe_2015" text="Green and Sharpe, 2015"}} gives an excellent summary of both hypotheses as well as contrasting the two. RD {{cite key="Turing_1953" text="Turing, 1953"}} {{cite key="Gierer_and_Meinhardt_1972" text="Gierer and Meinhardt, 1972"}} {{cite key="Kondo_and_Miura_2010" text="Kondo and Miura, 2010"}} {{cite key="Marcon_and_Sharpe_2012" text="Marcon and Sharpe, 2012"}} {{cite key="Meinhardt_2012" text="Meinhardt, 2012"}} {{cite key="Green_and_Sharpe_2015" text="Green and Sharpe, 2015"}} {{cite key="Painter_et_al__2021" text="Painter et al., 2021"}} was proposed by Turing in 1952. In its simplest form, it uses two chemical species, A and I . A (the “activator”) generates more of A and/or I via chemical reactions; I (the “inhibitor”) similarly reduces their concentrations. Surprisingly, combining these reactions with the diffusion of both A and I can, in many cases, amplify small random concentration gradients into definite and striking patterns see ( {{cite key="Kondo_and_Miura_2010" text="Kondo and Miura, 2010"}} for many examples).

Intuitively, the activator A promotes more of both A and I . Thus, any small excess of A at any location quickly grows by positive feedback. Of course, [ I ] also grows at the same location; but I is assumed to diffuse faster than A , so there is soon relatively little of I at this peak, and so the peak stays a peak. The I near the peak prevents new peaks from forming until you get far enough away for [ I ] to drop, at which point the pattern repeats. This concept, local self-activation with long-range inhibition, has been the basis of most RD systems [though new versions have also been discovered {{cite key="Marcon_et_al__2016" text="Marcon et al., 2016"}} {{cite key="Landge_et_al__2020" text="Landge et al., 2020"}}]. All of the variants have the basic ability to start with small, random concentration variations and amplify them into stable large-scale patterns.

Almost 20 years after Turing, Lewis Wolpert published his positional-information hypothesis {{cite key="Wolpert_1969" text="Wolpert, 1969"}}. It is attractively simple. First, some unspecified process creates a gradient of a morphogen from, say, head to tail. Next, cells use a gene regulatory network (GRN) to determine their position by sampling the morphogen gradient, and then differentiate accordingly. PI gained rapid popularity. But it never per se explained where the initial gradient came from. Furthermore, most morphogen gradients exhibit exponential decay, which implies that much of the field will contain very low concentrations. This would make it difficult {{cite key="Lander_2007" text="Lander, 2007"}} for a GRN to determine spatial locations in those areas.

RD is not inherently scalable. RD patterns have a characteristic length λ RD , typically given by (where D A is the diffusion constant of A in m 2 /sec and K D,A is the degradation constant of A in sec −1 ). In a field of length L , an RD pattern typically repeats L /λ RD times. Thus, longer fields typically result in more pattern repetitions. This was originally seen as an argument against RD {{cite key="Marcon_and_Sharpe_2012" text="Marcon and Sharpe, 2012"}}; while it is reasonable for larger animals to have, say, more spots, we would not expect a larger embryo to have extra fingers or toes. This objection was eventually partially overcome. Gierer and Meinhardt first proposed {{cite key="Gierer_and_Meinhardt_1972" text="Gierer and Meinhardt, 1972"}} a scale-independent version of RD. The advent of modern molecular-biology techniques produced evidence {{cite key="Raspopovic_et_al__2014" text="Raspopovic et al., 2014"}} that mouse digits are formed with an RD system that uses feed-forward techniques–a molecule that affects embryo size also feeds forwards to affect λ RD , thus keeping λ RD reasonably aligned with embryo size and tending to produce the correct number of digits.

Barkai later proposed expansion-repression {{cite key="Ben_Zvi_and_Barkai_2010" text="Ben-Zvi and Barkai, 2010"}} {{cite key="Ben_Zvi_et_al__2011" text="Ben-Zvi et al., 2011"}}, which uses a morphogen A and “expander” species E . A is generated at one end of the field at x = 0, and then diffuses and decays everywhere, again with a characteristic length of Thus [ A ] falls off as x >λ RD . Because E is generated only when [ A ] is less than some repression threshold T rep , then E serves as a way to detect that λ RD is shorter than L . They propose that E diffuses very quickly and causes λ RD to increase everywhere (either by increasing D A or by decreasing K D,A ). By using [ E ] to alter λ RD , they robustly set λ RD = L /2 and create exactly one repetition of an RD pattern, proportionally scaled to L ( Figure 1 ). This is a negative-feedback system, where [ E ] essentially measures L /λ RD and then feeds back to adjust λ RD .

FIGURE 1

RD pattern profiles in 1 dimension. (A) Shows a simple one-peak pattern, otherwise called LH (low [ A ] on the left and high [ A ] on the right). (B) Shows a three-peak pattern (LHLHLH). Note that the inhibitor I spreads wider than A due to its higher diffusion coefficient. In both figures, the x axis is cell number (numbered from 0 at the left). With a constant cell diameter d , the number of cells is roughly the field length L divided by d (with some small inter-cell spacing as well).

RD and PI were typically seen as competing theories, until experimental evidence mounted for each being used in different circumstances. Green {{cite key="Green_and_Sharpe_2015" text="Green and Sharpe, 2015"}} suggested that RD and PI can work together in the same system, e.g., by having RD lay down a gradient that PI then uses; Tewary et al. 2017 is an example of this. So is expansion-repression; it lays down a scalable one-peak pattern, thus creating a morphogen gradient varying from low at one end of an organism to high at the other. Since it is scale independent, the coordinate system scales with the length of the organism.

The central problem is how to take an existing set of features, which may or may not be correct, and move in the correct direction in morphospace. Our understanding of the capability of RD to adapt to the field length L has clearly improved over time; from not at all in Turing’s original work {{cite key="Turing_1953" text="Turing, 1953"}}, to the simple feed-forward hypothesis for mouse digits {{cite key="Raspopovic_et_al__2014" text="Raspopovic et al., 2014"}}, to negative feedback in expansion-repression {{cite key="Ben_Zvi_and_Barkai_2010" text="Ben-Zvi and Barkai, 2010"}}.

But the negative feedback in expansion-repression only applies to RD patterns with a single peak. How might we get this level of reliability for, say, a five-peak pattern that creates toes? One way could be by adding reliability to RD by wrapping it in a negative-feedback controller. This would require counting the peaks for the current λ RD , comparing it to five and adjusting λ RD as needed. But how do we count the number of peaks? While this may seem simple, it is not as easy as it seems; here, we accomplish it using waves.

Why is not it easy? Computation outside of the nervous system is typically done with gene-regulatory networks (GRNs). A GRN is a system of promoters inside a cell that senses messenger signals, turns genes on or off to control protein levels, and in turn creates new messengers. Communication between cells then happens as signals leave cells, and travel by diffusion or gap junctions between neighboring cells. We thus have large numbers of small, independent computing entities, working essentially independently and driven largely by local communication–but unfortunately attempting to solve a global-scale problem.

This type of computation is reminiscent of a cellular automaton (CA). A CA is a large collection of identical processing units (called cells, by analogy to biological cells). Each cell in a CA communicates directly only with its neighbors and indirectly via a chain of cells (analogous to diffusion working most quickly at close range). In fact, our counting problem is similar to the classic majority-detection problem for a CA, where you must look at a field of cells that are either 0 or 1, and determine if there are more 0s or more 1s. While the problem may seem simple, it is not at all so Gács and {{cite key="Levin_1978" text="Levin, 1978"}} {{cite key="Fates_2013" text="Fates, 2013"}}.

CAs have been used to navigate morphospace; e.g., by Mordvintsev {{cite key="Mordvintsev_et_al__2020" text="Mordvintsev et al., 2020"}} to robustly create images. However, {{cite key="Mordvintsev_et_al__2020" text="Mordvintsev et al., 2020"}} uses an entire neural network in each cell, which is an unrealistic amount of compute power. Furthermore, like many deep neural networks, theirs is so complex that it is difficult to know if it is correct, let alone understand how to modify it to generate slightly different shapes. CAs have also been used to evolve spiking neural nets for the purpose of evolving artificial brains de {{cite key="Garis_et_al__1993" text="Garis et al., 1993"}}. Most CAs use discrete (e.g., Boolean) state variables, though some CAs use analog state [e.g., the floating-point numbers in {{cite key="Mordvintsev_et_al__2020" text="Mordvintsev et al., 2020"}}].

There are several simulators that are capable of simulating networks of cells with GRNs, as well as reactions and diffusion between the cells. Garmen {{cite key="Kaul_et_al__2023" text="Kaul et al., 2023"}} models GRN nodes as multilevel, with state variables either on, off or medium. PhysiBoss {{cite key="Letort_et_al__2019" text="Letort et al., 2019"}} is a combination of MaBoSS for Boolean models of the GRN and multicellular behaviour using agent-based modelling (PhysiCell). CompuCell 3D {{cite key="Swat_et_al__2012" text="Swat et al., 2012"}} is a well-known simulator based on the Cellular Potts model. It can simulate a wide variety of partial differential equations (PDEs). Any of the above simulators would probably have been suitable for this work. We use a simulator based on BETSE {{cite key="Pietak_and_Levin_2016" text="Pietak and Levin, 2016"}} {{cite key="Pietak_and_Levin_2017" text="Pietak and Levin, 2017"}}, largely for our convenience based on familiarity with it. Our simulator supports numerical integration of the PDEs for diffusion and for chemical reactions by efficient implicit techniques.

Waves of various types have been well researched in biological tissues Deneke and Di {{cite key="Talia_2018" text="Talia, 2018"}} {{cite key="Durston_et_al__2018" text="Durston et al., 2018"}}, regulating outcomes ranging across cell death {{cite key="Cheng_and_Ferrell_2018" text="Cheng and Ferrell, 2018"}}, proliferation {{cite key="Anderson_et_al__2017" text="Anderson et al., 2017"}}, and handedness {{cite key="Anderson_et_al__2017" text="Anderson et al., 2017"}}. Differentiation waves {{cite key="Gordon_and_Gordon_2019" text="Gordon and Gordon, 2019"}} {{cite key="Gordon_and_Stone_2021" text="Gordon and Stone, 2021"}} are mechanical waves that have been proposed as the driving force behind embryonic differentiation. It was hypothesized that a mechanical differentiation wave reaches a cell, which then decides (via a “cell-splitter” organelle) between one of two resultant states, and which results in one of two refinements of the cell state as well as potentially launching a new differentiation wave. The computational methods by which a differentiation wave might cause a state decision to be reached are unknown. By contrast, our wave is chemical rather than mechanical, and we are proposing a specific GRN to, specifically, count.

Chhabra et al. 2019 describes a fascinating example of waves during gastrulation of human embryonic stem cells in vitro . After seeding with BMP4, they see waves of WNT and NODAL signaling, with cell differentiation happening along with the waves. They show that the cell fates are not decided as a result of reading static concentration gradients left by RD. Rather, the waves are not part of a RD process but arise from some other method; and the cells decide their fate dynamically during the waves. In fact, the WNT and NODAL waves eventually die and concentrations become homogeneous, but the cell fates remain. They have thus used waves as an integral part of differentiating a gastrula into its three layers. By contrast, we will divide a tissue into an arbitrary number of layers, and easily make some layers larger or smaller, using waves that are part of a robust negative-feedback process.

Waves have been observed in many different biological systems using disparate signaling modalities. Bacillus subtulus biofilms produce systemic oscillations in response to nitrogen stress [ Figure 2A {{cite key="Chou_et_al__2022" text="Chou et al., 2022"}}]. Colonies of facultative social Dictyostelium amoebae produce chemoattractive spiral waves of cAMP [ Figure 2B {{cite key="Fujimori_et_al__2019" text="Fujimori et al., 2019"}} {{cite key="Singer_et_al__2019" text="Singer et al., 2019"}} {{cite key="Ford_et_al__2023" text="Ford et al., 2023"}}]. In cultured mammalian MDCK cells, Erk signaling waves manifest in response to wounding [ Figure2C {{cite key="Aoki_et_al__2017" text="Aoki et al., 2017"}} {{cite key="Hino_et_al__2020" text="Hino et al., 2020"}}]. The Xenopus laevis embryo displays numerous waves from the fertilization-triggered calcium wave that initiates development {{cite key="Busa_and_Nuccitelli_1985" text="Busa and Nuccitelli, 1985"}} to the cell cycle trigger waves that coordinate early cell divisions {{cite key="Chang_and_Ferrell_2013" text="Chang and Ferrell, 2013"}} {{cite key="Anderson_et_al__2017" text="Anderson et al., 2017"}}, to travelling gene expression waves that help establish the segmental pattern of the embryo {{cite key="Jen_et_al__1999" text="Jen et al., 1999"}}.

FIGURE 2

Examples of waves in biological systems (A–E) . (A) Gene expression waves in bacterial biofilms. (B) Circular cAMP waves in Dictyostelium facultatively social amoeba. (C) Waves of ERK signaling in MDCK cells in response to wounding. (D) Gene expression waves during vertebrate segmentation. (E) Cultures paraxial mesoderm tissue will form segments in its new variant geometry.

Systems-level wave phenomena are likely under-reported in biological datasets as their detection requires long-term live imaging with faithful dynamic reporters. Many commonly used endpoint techniques, like in situ hybridization and immunohistochemistry, are poorly suited to detect dynamic patterns as they require the tissue to be fixed. Others, like RNA sequencing, remove both temporal and spatial information from the assayed tissue. Recent breakthroughs in live imaging of non-neural tissue signaling have revealed a diverse array of mesoscale temporospatial dynamic patterns.

Perhaps the most studied example of waves of gene expression is the segmentation clock, which helps establish the segmental pattern of the vertebrate axis [ Figure 2D {{cite key="Palmeirim_et_al__1997" text="Palmeirim et al., 1997"}} {{cite key="Soroldoni_et_al__2014" text="Soroldoni et al., 2014"}}]. It originated as the clock-and-wavefront model {{cite key="Cooke_and_Zeeman_1976" text="Cooke and Zeeman, 1976"}} {{cite key="Tabin_and_Johnson_2001" text="Tabin and Johnson, 2001"}} and typically requires a global clock; some versions {{cite key="Cotterell_et_al__2015" text="Cotterell et al., 2015"}} avoid this requirement and have an RD-like flavor. It is able, across species, to produce a variable number of vertebrae.

Furthermore, the segmentation clock is remarkably resistant to perturbation. Dividing cells add noise to the system, lose their phase but are re-synchronized to the phase of their neighbors via local interactions {{cite key="Zhang_et_al__2008" text="Zhang et al., 2008"}}. When segmentation is transiently chemically interrupted it will reliably recover, even when clock components are heterozygously mutated {{cite key="Mara_et_al__2007" text="Mara et al., 2007"}}. When paraxial mesoderm is surgically removed and cultured ex vivo it will manifest waves and form segments in its new geometry [ Figure 2E {{cite key="Lauschke_et_al__2013" text="Lauschke et al., 2013"}}], and even when completely dissociated and re-aggregated it will re-establish coordinated oscillations {{cite key="Tsiairis_and_Aulehla_2016" text="Tsiairis and Aulehla, 2016"}} {{cite key="Hubaud_et_al__2017" text="Hubaud et al., 2017"}}.

Despite decades of research, many details of the segmentation clock–including reasons for its robustness–remain unknown. Some segmentation-clock errors do not seem to self-correct {{cite key="Pourquie_2022" text="Pourquie, 2022"}}. Its waves are an integral part of the differentiation process. By contrast, our waves perform measurement, are part of an even more robust negative feedback system, and do not require a clock.

Our work, then, combines the two themes of robust morphogenesis and wavefronts. We introduce a GRN that, when replicated in cells and properly stimulated at one end, launches a wave. We will show that the wavefront counts the peaks in an RD pattern as it passes them. This then allows for a closed-loop negative-feedback system to robustly control the number of peaks. In our system, observable waves of morphogen concentration essentially occur as a side effect of computing the properties of a tissue.

Consider a simple RD pattern on a 1D field of cells. The number of replications of the basic RD pattern will depend on the length L of the field and the pattern’s intrinsic length λ RD ; we typically get roughly L /λ RD pattern repetitions in a field of length L . Expansion-repression, as noted above, can alter λ RD so that we always get exactly one peak at the source, independent of L . We go a step further: given an integer goal N , we will alter λ RD so as to instead obtain exactly N peaks ( Figure 1 ), again independent of L . To do this, we use a wave, based on an identical simple GRN in each cell, that serves to count the number of peaks. We then wrap the GRNs in a top-level control loop that iteratively adjusts λ RD and launches a new wave until the wave counts exactly N peaks. Essentially, we have built a closed-loop negative-feedback goal-seeking machine for morphogenesis. It knows its target pattern shape and adjusts parameters iteratively until that goal is achieved.

We add one more capability. Green {{cite key="Green_and_Sharpe_2015" text="Green and Sharpe, 2015"}} has proposed systems where RD acts downstream of PI, with a morphogen gradient inducing a gradual increase in λ RD so that, e.g., digits in a mouse paw are wider at their distal end than their proximal end {{cite key="Sheth_et_al__2012" text="Sheth et al., 2012"}}. Meinhardt 2021 has proposed a similar mechanism in Hydra. Both of these serve to build an RD pattern where λ RD varies from a small, tight pattern at one end of the field to a larger λ RD at the other end. As our wave counts the peaks in an RD pattern, it leaves behind digital breadcrumbs such that each cell knows its exact ordinal position. A small amount of per-cell logic can then examine those signals and increase or decrease λ RD in any given cell(s). As a result ( Figure 3 ), we too can make λ RD larger or smaller at different locations in the field; but we can do it arbitrarily, rather than only a simple monotonic increase from one end to the other as in {{cite key="Meinhardt_2012" text="Meinhardt, 2012"}}.

FIGURE 3

Skewing λ RD digitally. These graphs are the result of a post-process that uses the “bread-crumb” signals S* created by the cellular automaton. The blue lines are the evenly-spaced signals before skewing; the orange shows the results after intentional skewing. (A) shows an experiment where all cells that express S0H (roughly, cells 18–27) increase their λ RD , resulting in that area widening and pushing itself away from the area to its right. (B) shows all cells expressing either S0H or S1L increasing λ RD , resulting in the entire first dip (roughly cells 15–65) widening.

## 2 Methods

### 2.1 Why the GRN is hard

In order to have closed-loop negative feedback to create a RD pattern with the desired number of peaks, we must be able to count the current number of peaks. That is what our GRN does–but unfortunately, counting is more difficult than it may seem. To demonstrate why, we’ll start with a “strawman” solution whose failings will motivate the actual solution.

A human six-year-old, looking at the patterns in Figure 1 , can easily tell that Figure 1A has one peak and Figure 1B has three. He would basically scan the picture from left to right, counting each peak as it occurs. But how can an organism, using only a simple GRN replicated in every cell, perform this task? We might start with a set of signals S0 , S1 , S2 , etc., denoting the number of peaks to any cell’s left.

Consider a strawman GRN in each cell that implements logic such as

rising_edge = ([ A ] left <.2) and([ A ] me >.2)

if (I am a rising-edge cell)

pump out the next higher signal than I see on my left

We are assuming that, for any given cell, [ A ] me is its own concentration of the RD activator A , and [ A ] left is the concentration of A in the cell on its left. And while we have expressed this logic in terms of Boolean AND gates and IF statements, it can easily be translated into a GRN {{cite key="Alon_2019" text="Alon, 2019"}}. Figure 4A shows which signals should be expressed in which locations as per this strawman scheme.

FIGURE 4

The strawman GRN. The “strawman” GRN does not work, but shows why counting peaks is hard. (A) Shows which cells express which signals in our original strawman GRN. (B) Shows inadvertent double counting. The y axis is now time, not concentration. The red line shows the signaling of S0 . As it reaches cell 23, that cell notes the threshold crossing and emits S1 (green). S1 not only diffuses correctly to the right, but inadvertently to the left. As it is regenerated from these leftward cells, they also re-emit it, and it travels to the right. When it then crosses cell 23, the cell now incorrectly emits S2 (purple). Only one inadvertent path is shown–many more are possible.

However, multiple issues prevent the strawman GRN from actually producing Figure 4A . The first issue is directionality and loops. Our six-year-old human knows to count by sweeping his vision unidirectionally from left to right. Cells have no inherent concept of left and right; and signaling molecules, traveling by diffusion, move in all directions equally well. We would thus be susceptible to improper counting with a scenario like Figure 4B . How can we implement unidirectional counting when our signalling molecules diffuse equally well in all directions? Issues like this make CA algorithms challenging Gács and {{cite key="Levin_1978" text="Levin, 1978"}} {{cite key="Fates_2013" text="Fates, 2013"}}.

But the problems with this strawman solution are not over. We’ve talked about a cell measuring [ A ] left without explaining how that communication could happen. And even if it could happen, our system thus far is not robust to noisy signals. For example, if [ A ] had some noise that caused wiggling around the cell where [ A ] = .2, our GRN might miscount the noise as an extra peak ( Figure 5 ). Biology is noisy {{cite key="McAdams_and_Arkin_1999" text="McAdams and Arkin, 1999"}}, and real-life systems must be robust.

FIGURE 5

Noisy signals causing double-counting in the strawman GRN. We have drawn a small downwards noise blip right about the cell where [ A ] = .2. This blip cause two cells–first the correct one and next the inadvertent one–to notice a transition rising past [ A ] = .2. The final result is an extra count (detecting three peaks rather than two).

### 2.2 The effective GRN

We can resolve our second and third issues with a simple trick that is very common in human-designed noise-filtering schemes, called a Schmidt trigger {{cite key="Holdsworth_and_Woods_2002" text="Holdsworth and Woods, 2002"}}. A Schmidt trigger does not try to detect edges directly, but instead uses hysteresis. Instead of trying to detect an edge at 0.2, it uses two thresholds; e.g., .1 and .3. When the signal falls below .1, it is noted as low; when it rises above .3, it is noted as high; and an edge is counted when we rise from low to high. Any spurious noise between .1 and .3 has been made irrelevant.

What governs the choice of, in our case, .1 and .3 as our new thresholds? The further apart the two thresholds are, the more noise immunity we have. On the other hand, if we make (e.g.,) the .3 too high, we risk having some peaks that never reach that threshold and are not counted.

We have now fixed our robustness-to-noise issue, and in fact also no longer need a cell to measure any concentration other than its own. We have incurred the cost of now needing two signals to count each peak: our new signals S0L , S0H , S1L , S1H , etc., are now generated as per Figure 6 .

FIGURE 6

Which signals are expressed by which cells in the updated GRN. As an aid to understanding how the cellular automaton works, we graphically show which cells express each of the S* signals. (A) is for the original strawman algorithm (a duplicate of Figure 3A ). (B) is for the improved algorithm using Schmidt triggers.

We must still deal with the problem of directionality, loops and double counting ( Figure 4B ). Our trick is to take advantage of having a prior process break symmetry and give us a known head and tail, thus enabling a global unidirectional sweep to simply count. In this sense, our model is a contribution to the classic problem of leveraging large-scale morphogenetic order from molecular symmetry breaking {{cite key="Brown_and_Wolpert_1990" text="Brown and Wolpert, 1990"}} {{cite key="Vandenberg_and_Levin_2009" text="Vandenberg and Levin, 2009"}} {{cite key="Vandenberg_and_Levin_2010" text="Vandenberg and Levin, 2010"}} {{cite key="Naganathan_et_al__2016" text="Naganathan et al., 2016"}}.

We implement unidirectional signaling by tying computation to a wavefront. Cell #0 (at the left) initiates the wave by generating S0L . When cell #1 sees the wavefront, it looks at the local [ A ] and decides whether to regenerate S0L or to instead generate S0H . Importantly, it then freezes its decision until the next wavefront (if any) happens. It finally sources the appropriate signaling molecule ( S0L or S0H ) that it wants to travel to cell #2. Of course, these molecules travel to the left towards cell #0 as well–but it is moot, since all cells on the left have already seen the wavefront, made their decision, and will not change it until another wave comes.

With this system, even though our signaling molecules diffuse equally in all directions, the computation wavefront proceeds only from left to right. The key is that any path from cell #0 to a cell C via a loop will be longer than the simple direct path from cell #0 to C , and thus will arrive at C after the direct signal has arrived, and thus cannot affect the action that cell C takes. As the wave hits any cell, that cell examines the local environment (specifically, [ A ]) and the accumulated state arriving in the wave (i.e., whether the wave is sending S0L, S0H, etc.) to decide what signal to send out in the exiting wave to the next cell to the right.

Here is the final robust GRN in each cell (where the top-level controller now seeds cell #0 with S0L):

The combination of Schmidt triggers with computation wavefronts counts peaks quite robustly; we will discuss the limits of robustness shortly. Again, while we have expressed this logic in terms of simple Boolean AND, OR and NOT gates, it can easily be translated into a GRN {{cite key="Alon_2019" text="Alon, 2019"}}, where each signal in the GRN becomes either a protein or a messenger induced by a protein. Finally, assume a top-level controller forcing the leftmost cell to express S0_L .

Cells communicate with each other with the S* signals. Any cell participates in the computation wave by waiting to receive an S* signal, then deciding (based on the local [ A ]) which S* signal to relay onwards. The Pre* and done signals are local (i.e., do not leave the cell that generates them) and assure that each cell computes only at the wavefront. Any cell, once it receives an S* signal, makes its decision by driving one of the Pre* signals. These signals stay within the cell and are purely for internal calculation. Once a cell drives any of its Pre* signals high, its done (which also remains in the cell) also goes high. This then feeds back to the first set of equations and serves to cut off the Pre* signals from looking at any incoming S* signal any longer. At this point, the self-loop in each Pre* equation takes over, so that whichever Pre* signal is asserted will stay asserted.

Finally, the appropriate S* signal gets driven out of the cell, and stays asserted until new_wave comes in and breaks the Pre* self-loops. New_wave is a global (i.e., widely-diffusing) signal that operates by substantially increasing the degradation rate of the Pre* signals (e.g., by adding a degradation tag). This breaks the self-loop, and thus turns off the Pre* and then done signals in each cell. Morphogenesis is a dynamic process; cells respond to cues throughout morphogenesis, and there will thus be frequent computation waves. Each is preceded by a new_wave signal, which is issued by the top-level controller; while new_wave must reach a high enough level everywhere to act as a global signal, it does not need to reach a level of full spatial homogeneity.

Given that each S* signal is merely a buffer of its corresponding Pre* signal, why bother with the extra signals? The self-loop on each Pre* signal implements our memory of the decision a cell takes; if we tried to put that self-loop on the S* signal instead, then each cell would latch the incoming S* signal before making a decision of its own.

In our GRN, the signals Pre* , done , very_high and very_low are proteins, expressed by genes given the appropriate transcription factors. However, the S* signals must travel between cells and are thus unlikely to be proteins and are thus not the direct output of genes; they may, e.g., be created from the gene products Pre* by chemical reactions.

### 2.3 The top-level controller

The next piece in our system is the top-level controller. The controller takes a goal N . It uses the computation wave to count peaks; then compares the count to N and adjusts λ RD as needed; and iterates this sequence until we have exactly N peaks. It is conceptually quite simple ( Figure 7 ). The parenthesized numbers below correspond to the flowchart steps in Figure 7 .

FIGURE 7

Flowchart of the top-level controller. This figure illustrates how the top-level controller operates.

The system starts with an initial λ RD (1) and settles to the resulting RD pattern. This is done with an initial simulation run (2). At that point, the controller launches a new computation wave to count the number of peaks in the RD pattern (3). If, fortuitously, we have exactly the desired number of peaks, then we are done. If not, then the controller implements negative-feedback control. If there are more peaks than our goal, the controller will slightly increase λ RD (4). If, on the other hand, there are too few, it decreases λ RD (5) and re-seeds (6). In either case, it then re-simulates (2), and the loop iterates until we have attained our goal.

What does the “re-seed the pattern” step mean? It has been known since the 1970s {{cite key="Bard_and_Lauder_1974" text="Bard and Lauder, 1974"}} that the number of repetitions of a Turing pattern is sensitive to initial conditions. Werner has noted {{cite key="Werner_et_al__2015" text="Werner et al., 2015"}} that while L /λ RD is an upper bound for the number pattern replications in a field of length L , the lower bound can sometimes be 1 ( Figure 8 ). In other words, while we cannot fit (e.g.,) four RD pattern repetitions in a space only large enough for three, it is possible [albeit unlikely {{cite key="Werner_et_al__2015" text="Werner et al., 2015"}}] for one single pattern repetition to stretch/scale itself up to an almost arbitrarily large field.

FIGURE 8

Pattern viability at various L values. This figure illustrates how most field lengths L can support more than one RD pattern. The LH pattern is viable at all field lengths larger than λ RD . At field lengths L in the range {{cite key="Kondo_and_Miura_2010" text="Kondo and Miura, 2010"}} {{cite key="Marcon_et_al__2016" text="Marcon et al., 2016"}}, both LH and LHLH are viable. At longer L, still more shapes are viable.

The top-level code above thus includes a small trick. When we are increasing λ RD , we merely continue the simulation with the larger value. But when we decrease λ RD , this may not succeed at creating extra peaks. Instead, it turns out that setting [ I ] = 0, with [ A ] rising linearly from 0 at tail to 1 at the head is reasonably reliable at seeding the maximum number of peaks in a given field size. As discussed below, it is not 100% reliable–but our closed-loop controller can successfully work around the unreliable building block.

The top-level controller must be located where it can see the result of the computation wave; for a tail-to-head wave it must live near the head. The controller is small and simple enough that it could easily be implemented as a GRN. There must be only one top-level controller; if it is located in a cell, then there must be a mechanism for it to only be active in one location. For simplicity, we have merely left it as software in our simulations.

### 2.4 GRN details and limits of robustness

Here, again, is the detailed GRN that implements our cellular automaton:

We implement the logic equations, as is often done, as Hill functions. The Pre* gates are the most complex: e.g., for Pre0H (Eq. 1 ):

The done gates are implemented as

Finally, the S* gates are (e.g., for S0H )

Robust operation of the computation wave places some constraints on system parameters. For example, the S * signals are meant to travel by diffusion to their nearest neighbors. A molecule S generated at a constant rate G S moles/s at x 0 and diffusing freely will have its concentration given by , where K D,S is the decay rate for S , and D S is the diffusion rate for S . Clearly λ S must be large enough for the signal to reach its nearest-neighbor cells, which is hopefully easy. However, it must also be small enough that the S * signals do not travel further than one half cycle of the pattern. So, e.g., S1H will first be generated at the cell C 0 where S1L is seen and [ A ]>.3; it will correctly be generated at cells further to the right until we reach a cell C 1 where [ A ]<.1. At that point, S2L will correctly be generated, and regenerated at successive cells until we reach a cell C 2 where [ A ]>.3 again. But what if S1H (traveling by diffusion from cell C 1 ) reaches cell C 2 before S2L (being regenerated at each cell from C 1 to C 2 ) does? In that case, cell C 2 will incorrectly see S1H as the incoming wavefront, and will express Pre1H immediately, and will be locked into that decision before it sees S2L and tries to express S2H . As a result, the count will be too low by one.

How do we avoid this issue? Diffusion is an order (distance squared) process and thus slow over long distances. Our trick then is simply to be sure that the half-pattern-length distance is always more than just one or two cells. This imposes a minimum size on λ RD .

### 2.5 Simulation algorithm

In most of the RD literature, the reaction and diffusion can occur anywhere in a homogeneous fixed-length field. Simulating cells that interact with RD then requires interfacing this continuous RD field with cells that are at discretized locations. Often e.g., the sims in ( {{cite key="Kaul_et_al__2023" text="Kaul et al., 2023"}} that explain the results from {{cite key="Tewary_et_al__2017" text="Tewary et al., 2017"}} {{cite key="Chhabra_et_al__2019" text="Chhabra et al., 2019"}}), this is done by stepwise alternation between two simulators; first simulate RD, then each cell reads the concentrations at its discrete location to give to its GRN simulation. Since it is uncommon for RD systems to allow an analytic solution, numerical simulation is used for RD, which discretizes the simulation area in any case. The RD activator A and inhibitor I might then be small molecules that could diffuse through a cell membrane and then interact anywhere in the field.

Our simulations are done with BITSEY, a faster but less powerful version of BETSE {{cite key="Pietak_and_Levin_2016" text="Pietak and Levin, 2016"}} {{cite key="Pietak_and_Levin_2017" text="Pietak and Levin, 2017"}}. All of the code to reproduce the simulations is publically available at (repository location to be added after the blind-review process https://gitlab.com/grodstein/bitsey/-/tree/master/RD ). BITSEY treats the world as a collection of cells interconnected by gap junctions (GJs). Since the proportion of cell surface area covered by GJs is typically small, reactions in a cell tend to happen on a faster scale than inter-cell communication {{cite key="Pietak_and_Levin_2017" text="Pietak and Levin, 2017"}}: BITSEY thus models molecular concentrations as being constant within a cell rather than subdividing a single cell into multiple finite volumes, leading to fast simulation. While BITSEY models ion channels via the Goldman-Hodgkins-Katz {{cite key="Keener_and_Sneyd_2009" text="Keener and Sneyd, 2009"}} model, our current work does not use them. Communication between cells through GJs is modeled by a simple diffusive flow, discretizing Ficke’s Law.

It is easy to show that, as long as the RD pattern length is substantially longer than the diameter of a cell, BITSEY’s model is mathematically equivalent to a simple discretization of the diffusion equations in 1D, where BITSEY essentially chooses the discretization length of numerical integration to be the cell diameter. This, of course, may not be numerically optimal; if the RD pattern size is far larger than a cell, then BITSEY’s model is unduly compute expensive, and if the RD pattern size is on the order of the cell diameter then BITSEY’s model is numerically inaccurate. However, the model does give us one feature–the exact same simulator core handles both RD simulation and GRN simulation, and both could happen simultaneously if desired.

Each cell holds one GRN. Rather than modeling the GRN in each cell by Boolean or multi-level logic [as, e.g., {{cite key="Kaul_et_al__2023" text="Kaul et al., 2023"}}], BITSEY models the differential equations as per a Hill model {{cite key="Alon_2019" text="Alon, 2019"}}. Thus, the discretization in space is a single cell; the discretization in time is determined by the speed of change in cell-concentration changes, both from the GRNs and from GJs.

There are countless varieties of RD equations in the literature. Most would work equally well in our system, but we had to choose one. We used a very simple RD pattern taken from {{cite key="Werner_et_al__2015" text="Werner et al., 2015"}}, where (Eq. 2 )

There are numerous more-complex RD systems in the literature, including entire categories of new systems that do not place stringent requirements on diffusivity ratios {{cite key="Marcon_and_Sharpe_2012" text="Marcon and Sharpe, 2012"}} {{cite key="Landge_et_al__2020" text="Landge et al., 2020"}}. The choice of RD system is immaterial to this work, as long as it can be manipulated by λ RD and it forms an oscillating pattern of some species that the per-cell GRN can see.

The feedback mechanism in our system operates by repeatedly adjusting λ RD . Since (where D A is the diffusion constant of A in m 2 /sec and k D,A is the degradation constant of A in sec −1 ), this can be done by either adjusting D A or k D,A . Nature has access to multiple means of controlling both of these {{cite key="Lander_2007" text="Lander, 2007"}}: degradation tags, competing reactions to bind a morphogen, and even lipid modification to affect diffusivity. We choose to alter D A by changing GJ density. Altering the density of GJs between cells changes the effective diffusion rate of molecules passing through those GJs. While this choice is largely for convenience, there is evidence that such a mechanism does exist {{cite key="Kleber_and_Jin_2021" text="Kleber and Jin, 2021"}} {{cite key="Tripathi_2021" text="Tripathi, 2021"}}. Furthermore, there is substantial evidence {{cite key="Iovine_et_al__2005" text="Iovine et al., 2005"}} {{cite key="Watanabe_et_al__2006" text="Watanabe et al., 2006"}} {{cite key="Watanabe_and_Kondo_2012" text="Watanabe and Kondo, 2012"}} in fish models of RD molecules traveling through GJs, so this seemed to be a reasonable choice. Once more, we choose to use this mechanism in our simulations for compatibility with an existing simulator, and it is not central to our results.

Our simulation methodology imposes limits on the values of N (the target number of RD pattern repetitions) and L (the field length). As N gets larger, we are asking for each RD pattern repetition to occur across a smaller number of cells. At some point, quantization errors make the RD patterns less stable. This tends only to be a problem for simulations that (e.g., in order to improve simulation time) use a biologically unrealistically-small field length.

The top-level controller, as noted, is implemented as Python code for convenience. It simply iterates between calling the main simulation engine to let the RD pattern stabilize, simulating again to kick off a new computation wave that counts pattern peaks, and adjusting λ RD accordingly. The simulation engine treats the RD simulation no differently than the GRN simulation and in fact simulates both concurrently. The simulation run that simulates the RD pattern to steady state is also simulating the GRN–but since the top-level controller has not seeded cell #0 with S0L , the GRNs never see a wave and are inactive.

### 2.6 Symbols

For convenience, in this section we recap all symbols that have been used globally throughout the paper. We do not include symbols that are used only once and defined at their point of use.

- • λ RD : the “intrinsic wavelength” of a RD pattern. When the pattern repeats itself, each repetition tends to have length λ RD (and cannot be longer than that).

• λ RD : the “intrinsic wavelength” of a RD pattern. When the pattern repeats itself, each repetition tends to have length λ RD (and cannot be longer than that).

- • L : the length of the 1D field that patterning occurs in.

• L : the length of the 1D field that patterning occurs in.

- • N : the target number of repetitions of an RD pattern. E.g., for the fingers of a human hand, N = 5.

• N : the target number of repetitions of an RD pattern. E.g., for the fingers of a human hand, N = 5.

- • A , I : the RD activator and inhibitor

• A , I : the RD activator and inhibitor

- • D A : the diffusion constant (in meters 2 /second) of the activator

• D A : the diffusion constant (in meters 2 /second) of the activator

- • k D,A : the degradation constant (in 1/second) of the activator

• k D,A : the degradation constant (in 1/second) of the activator

- • [ A ] me : the concentration of A in a cell (i.e., “its own” concentration).

• [ A ] me : the concentration of A in a cell (i.e., “its own” concentration).

- • [ A ] left : ditto, but in the cell to the left of the “me” cell. This is only used in the purposely-incorrect “strawman” GRN

• [ A ] left : ditto, but in the cell to the left of the “me” cell. This is only used in the purposely-incorrect “strawman” GRN

## 3 Results

### 3.1 Simulation results for algorithm correctness and robustness

We show multiple simulations of the system with different field length L and goal RD peaks N . With a constant cell radius and cell-to-cell spacing, the field length is proportional to the number of cells in the simulation.

We picked our parameters to show a sampling of the system’s capabilities. The first three simulations use a field 200 cells long. In the first simulation, our goal is two peaks: i.e., a morphogen profile of LHLH. We start out ( Table 1 ) with λ RD = 7.2 × 10 −7 , which yields four peaks rather than the desired two. The top-level controller then directs seven iterations of counting, noting that there are too many peaks, and increasing λ RD by 10% on each iteration, eventually giving the desired two peaks. The second simulation ( Table 2 ) starts with the same initial conditions but has a goal of N = 5 rather than N = 2. This time, the controller goes through four iterations of decreasing λ RD , eventually creating the desired extra peak.

TABLE 1

Summary of simulations #1–3. Each row is one top-level-algorithm iteration. N_peaks is the current number of peaks found, and N is the target. Action describes the action of the top-level algorithm: whether it is increasing vs. decreasing λ RD .

TABLE 2

Summary of simulation #2.

The third simulation ( Table 3 ) shows an interesting quirk of some RD patterns. With the same 200-cell field, we started with a different initial λ RD . As noted above, a single field length L can often support various numbers of peaks at the same λ RD ; it is a dynamic system with multiple stable points, and it is often difficult to know which stable point the system will travel to. We thus see iteration #1 setting λ RD = 5.4 × 10 −7 , which could have given us five peaks but instead gave six. Iteration #3 hopped over five peaks directly to four. Eventually, though, the controller keeps adjusting λ RD until it successfully reaches the goal. This ability to compensate for the unpredictability of RD patterns highlights a strength of our closed-loop feedback approach.

TABLE 3

Summary of simulation #3.

The fourth simulation ( Table 4 ) uses a small 100-cell-long field. Unsurprisingly, the initial pattern had only two peaks rather than the four in Tables 1 , 2 . However, multiple iterations of decreasing λ RD succeeded in reaching the target of four peaks.

TABLE 4

Summary of simulation #4. The field length is now only 100 cells, yielding an initial pattern of only two peaks. However, the algorithm reduces X RD enough to reach the goal of four peaks.

The fifth simulation ( Table 5 ) uses a long 300-cell field. It now starts with five peaks (rather than the four peaks of a 200-cell field). This time, multiple steps of increasing λ RD enable it to reach the goal of three peaks.

TABLE 5

Summary of simulation #5; 300 cells. The longer field length results in more initial pattern repetitions, which is then countered by increasing λ RD .

### 3.2 Simulation results from varying segment lengths

We have shown that varying λ RD allows us to control the number of RD peaks we create. Once we have achieved the desired peak count, we can then vary λ RD locally to further control pattern shape. Figure 3A shows a pattern with 100 cells that was targeted to a three-peak pattern. The peaks are originally at cells 20, 60 and 100 (blue graph). A subsequent simulation then slightly modifies the GRN so that any cell expressing S0H increases its λ RD by 60% ( Figure 3A , orange graph). Figure 3B is quite similar, except in this case we have modified the GRN so that any cell expressing either S0H or S1L increases its λ RD by 60%. In each case, the appropriate segment(s) of the RD pattern increase in length at the expense of their immediate neighbors.

This capability is our digital equivalent of what Green {{cite key="Green_and_Sharpe_2015" text="Green and Sharpe, 2015"}} calls “RD acting downstream of PI.” In his version, PI first lays down a coordinate system and then RD uses it to affect λ RD . In ours, our computation wave first lays down one or more coordinate systems and we can then stretch or shrink any subset of them almost arbitrarily.

## 4 Discussion

### 4.1 Choosing a feedback measure

Robustness is one of the great challenges in morphogenesis {{cite key="Lander_2007" text="Lander, 2007"}}, and many strategies have evolved to achieve it. Many of them use negative feedback, which is an extremely common motif in nature {{cite key="Alon_2019" text="Alon, 2019"}}. For example, mice use RD to reliably pattern fingers and toes {{cite key="Raspopovic_et_al__2014" text="Raspopovic et al., 2014"}}. To then prevent large embryos from having extra toes, mice use fibroblast growth factor (FGF), which affects embryo growth, to also increase λ RD . If FGF were the only factor affecting embryo growth, this strategy would be completely robust. However, in addition to the inherent unreliability in RD, any variations in embryo size from sources other than FGF are not controlled for, thus occasionally resulting in four- or six-toed mice.

In error-correcting control systems, you get what you measure. FGF concentration is serving as a proxy (albeit an imperfect one) for the field length L , and being used to control for the fact that increasing L would normally increase the number of RD pattern replications. In other words, the proxy for L is being fed forward to control λ RD . However, arguably the most appropriate goal is to preserve the number of toes–and the most reliable way to do that is not to measure L at all, but to directly measure the number of toes as a feedback mechanism.

Expansion-repression basically generates A at one end of the field at some rate G A , measures [ A ] at the other end, and increases (decreases) λ RD when the distal [ A ] is too small(large). It is thus using the distal [ A ] as a proxy for L . If L doubles, then expansion-repression will double λ RD (e.g., by quadrupling D A ). The combination of doubling L and quadrupling D A can easily be shown to exactly restore the original [ A ] profile. Since [ A ] affects λ RD , which then affects [ A ], this is indeed negative feedback.

If, instead of doubling L , we double G A , then the distal [ A ] will originally double. It is also easy to show that if we then double both D A and K D,A , then the profile of [ A ] will be restored. However, in both these cases, if we restore the distal [ A ] by any other combination of changing D A and K D,A , then [ A ] at the source will change, as well as the exact profile. The issue is that we are attempting to preserve an exact profile shape but using [ A ] at a single point to serve as a proxy for that profile.

Our top-level loop, measuring the number of peaks and altering λ RD accordingly, is clearly a negative-feedback system. Specifically, our feedback variable is the number of pattern peaks, which is exactly the final variable most important to control. Thus, as long as our feedback system itself is operational, we will be immune from changes in other, non-feedback variables.

This is particularly important since RD patterns are not fully predictable. As shown by our simulation #3 and also noted in {{cite key="Werner_et_al__2015" text="Werner et al., 2015"}}, while a pattern with characteristic length λ RD will be stable on a field of length L , it may also be stable on any field of length longer than L . Similarly, increasing λ RD such that (as noted above) a six-peak pattern is no longer viable may lead instead to a four-peak pattern, even though five peaks would be feasible. A field can thus often stably sustain a choice of multiple RD peak counts. Each choice has its own stability region around it, where unstable initializations will flow to that particular stable point. The stability regions are often difficult to predict.

The basic building blocks of biology are almost always noisy and difficult to predict {{cite key="McAdams_and_Arkin_1999" text="McAdams and Arkin, 1999"}}. Building systems that nonetheless work reliably is thus often difficult, and our case is no exception. While our basic RD patterns can be difficult to use, the most effective feedback system–one where we close the loop by directly monitoring the variable we care most about–is quite effective. This is exactly the system we have built.

### 4.2 Using our digital breadcrumbs

While it is clear that morphogen gradients exist in nearly all complex organisms, it is less clear exactly how they are used. The gradients may be quite small {{cite key="Warmflash_et_al__2014" text="Warmflash et al., 2014"}} {{cite key="Tewary_et_al__2017" text="Tewary et al., 2017"}} {{cite key="Kaul_et_al__2023" text="Kaul et al., 2023"}}. Furthermore, it is not known whether organisms read the morphogen concentration, its concentration gradient, a fold-change between neighboring cells, or something else {{cite key="Simsek_and_Ozbudak_2022" text="Simsek and Ozbudak, 2022"}}. Since it is impractical to read a morphogen gradient with more than perhaps 10 levels {{cite key="Simsek_and_Ozbudak_2022" text="Simsek and Ozbudak, 2022"}}, a simple gradient is clearly not enough to drive differentiation of a human body, which has over 3 × 10 13 cells {{cite key="Bianconi_et_al__2013" text="Bianconi et al., 2013"}}. A more plausible strategy is to divide and conquer, where the body first divides into (e.g.,) organs, which then form and differentiate independently from each other, each using its own smaller coordinate system. More complex organisms might create their form using even more levels of hierarchy. The task of forming a foot might involve subdivision into five smaller pieces, each with its own coordinate system, and then using a common “toe routine” to further develop each identical piece.

Our closed-loop RD system can do this easily, partitioning the partially-grown field of cells into smaller pieces, each with its own coordinate system that can be used by PI. We may further want different toes to take up different amounts of space, with a big toe typically being wider than the others, which would use our capability for unequal subdivision.

Our system of leaving digital breadcrumbs, via the Pre* signals, is a powerful means of letting each cell know which segment it is part of. It is somewhat reminiscent of Drosophila embryos, where maternal genes cause expression of the gap genes Kni, Hb, Kr and Gt; the embryo cells decode their position by decoding the combination of these four morphogens. It is believed {{cite key="Petkova_et_al__2019" text="Petkova et al., 2019"}} that the embryo decodes these signals near optimally, though it is not exactly clear how. Since our Pre* signals are digital, it is quite easy to decode them; but it takes more morphogens than the Drosophila scheme (which uses analog values and thus requires fewer signals, but is less noise resistant).

### 4.3 Connecting our results to other work

Our work is complementary to Chhabra {{cite key="Chhabra_et_al__2019" text="Chhabra et al., 2019"}} in several ways. While we both use wavefronts as part of morphogenesis, the usage is somewhat different. Their wavefront is proposed as controlling differentiation; it is part and parcel of the cells’ fate decision. Ours, however, is more of a pure analysis wave, used simply to characterize an existing morphogen pattern as part of overall negative feedback.

Chhabra experimentally shows the occurrence of wavefronts, and that they are linked to cells’ fate decisions. They note that these decisions seem tied to the time between the WNT and NODAL wavefronts. However, they did not know the exact mechanism for this, nor how cellular fate decisions were remembered after the wave had passed. Our work could suggest a specific implementation mechanism for both of these unknowns; we detect and initiate computation upon detecting the WNT wavefront, and could easily measure the time between that and the subsequent NODAL wavefront.

Our work assumes that cells communicate by diffusion, with the diffused signals being potentially regenerated at each cell. However, Chhabra {{cite key="Chhabra_et_al__2019" text="Chhabra et al., 2019"}} shows that their signals are not regenerated, and are instead presumably traveling solely by diffusion. Unaided diffusion is an order- N 2 process, while their results show the waves traveling at constant speed. They thus suggest that some form of active transport may be involved. Others {{cite key="Reddien_2018" text="Reddien, 2018"}} {{cite key="Bischof_et_al__2020" text="Bischof et al., 2020"}} have also seen a role for active transport of morphagens. If indeed this is the case, it would greatly simplify the GRN in our work–since the majority of our complexity is to implement effectively-unidirectional signaling, while active transport is often naturally unidirectional.

Another way to reduce the complexity of our GRN might be the imposition of an electric field. This would cause charged signaling ions to travel mostly unidirectionally, though diffusion still occurs–it would be interesting to see if this could simplify our model. Electrical waves have been observed in conjunction with potassium concentration in bacterial colonies {{cite key="Prindle_et_al__2015" text="Prindle et al., 2015"}} and in Xenopus embryos {{cite key="Vandenberg_et_al__2011" text="Vandenberg et al., 2011"}}; our hypothesis may turn out to be a reason for those waves.

Tewary et al. 2017 describes a system where an RD system lays down one repetition of a pattern, which is then interpreted by PI to create the layers of the human gastrula. They show experimentally that increasing the size of the system can result in inadvertent repetitions of the RD pattern. Since larger human embryos do not have multiple gastrulas, they conclude that a higher-level system is probably preventing that. Our work fits nicely with this view; we have proposed a candidate high-level system.

### 4.4 Limitations

A limitation of our approach is that we have posed our problem as starting with an existing field of cells and subdividing it. However, most embryos are growing at the same time as cells are differentiating, and cells are migrating as well. Our simpler case is not uncommon, though. Mammalian and avian blastoderms can divide in two to create identical twins; each of the two new embryos then reforms itself, differentiating anew to alter each of the existing embryos. Planarian morphallaxis is another interesting case; when an adult planarian is cut into fragments, each fragment can regrow into a full new worm. However, since a fragment may be missing a mouth or indeed an entire digestive system, the fragment cannot increase its mass until it has the capability of eating. It thus undergoes morphallaxis {{cite key="Reddien_2018" text="Reddien, 2018"}} {{cite key="Reddien_2021" text="Reddien, 2021"}}, where the fragment reforms itself into a fully formed but small-scale planarian, and then eats and grows.

We have similarly discussed the problem as occurring in discrete steps; the top-level controller measures a morphological property via a computation wave, then alters parameters, waits for them to take effect, and repeats until it converges to the target. Others {{cite key="Friston_et_al__2015" text="Friston et al., 2015"}} {{cite key="Friston_2019" text="Friston, 2019"}} have suggested that the process is more asynchronous and continuous; that each cell continuously monitors if its expectations for the cells in its neighborhood match what it currently senses, and migrates or differentiates so as to bring the two into accord. The large collection of independent agents would march towards convergence by a free-energy-minimization process. We do not know which hypothesis is correct; it could be that a combination of both happens, and computation waves are used to calculate their form of free energy. In the case of RD patterns, however, they tend to have to converge to a fixed pattern before their shape makes any sense at all, which would seem to fit our approach.

The use of discrete signals in negative-feedback controllers in nature is not uncommon. Bacterial chemotaxis uses an integral-based feedback system {{cite key="Alon_2019" text="Alon, 2019"}} to decide how often to tumble (i.e., to try a new direction in a search for food). A receptor can be methylated in any of five locations; more methylation implies a larger frequency of tumbles. The controller, like ours, uses a discrete variable with a small number of legal values to serve its purpose.

This work is purely in silico ; we have yet no evidence that this particular negative-feedback system exists in nature. However, it seems fairly clear that some sort of negative-feedback system must exist in morphogenesis. The ability of a mammalian embryo to successfully recover from disturbances as varied as being split in two (e.g., for identical twins) and transient mRNA interference to the early embryo {{cite key="Vandenberg_et_al__2012" text="Vandenberg et al., 2012"}} would be difficult to explain otherwise. Regardless of whether evolution found exactly this scheme, it can now be used in synthetic biology approaches to engineer novel patterning systems {{cite key="Tiwary_et_al__2015" text="Tiwary et al., 2015"}} {{cite key="Velazquez_et_al__2018" text="Velazquez et al., 2018"}} {{cite key="Santorelli_et_al__2019" text="Santorelli et al., 2019"}} {{cite key="Silva_Dias_and_Lopez_Castillo_2022" text="Silva-Dias and Lopez-Castillo, 2022"}}.

As noted in the introduction, measuring waves is technically challenging. While waves have been observed the lab, confirming our hypothesis would be much easier if future work creates transgenics with fluorescent reporters that allow readouts of the morphological computation in the living state.

## 5 Conclusion and future work

We have demonstrated a closed-loop negative-feedback machine to control morphogenesis, as a contribution to the efforts to understand morphogenesis as a target-directed process (

). Its goal is to lay down

copies (for a reasonably arbitrary

) of a simple RD pattern; e.g., to be used as repeats of a coordinate system. It achieves this goal with a closed-loop negative-feedback controller that

- • employs waves to count morphogen peaks, and thus count the current number of pattern repetitions. The waves work by taking advantage of existing asymmetry.

• employs waves to count morphogen peaks, and thus count the current number of pattern repetitions. The waves work by taking advantage of existing asymmetry.

- • compares the current number of peaks to its goal N.

• compares the current number of peaks to its goal N.

- • adjusts the RD pattern-length parameter λ RD so as to move the pattern towards the goal.

• adjusts the RD pattern-length parameter λ RD so as to move the pattern towards the goal.

By combining these concepts, we have

- • created multiple-peak RD patterns more reliably than previous work

• created multiple-peak RD patterns more reliably than previous work

- • as such, laid down multiple gradients for PI acting downstream of RD

• as such, laid down multiple gradients for PI acting downstream of RD

- • controllably made a subset of the pattern segments larger or smaller than the others, so as to subdivide a field into unequal subfields in a repeatable manner.

• controllably made a subset of the pattern segments larger or smaller than the others, so as to subdivide a field into unequal subfields in a repeatable manner.

The circuit described here enables flexible actions under a range of circumstances to reach a specific large-scale goal state which belongs to the collective and not the individuals {{cite key="Levin_2019" text="Levin, 2019"}} {{cite key="Levin_2022" text="Levin, 2022"}}. Such capacity has been proposed as a definition of intelligence {{cite key="Fields_and_Levin_2022" text="Fields and Levin, 2022"}}, for the field of basal cognition {{cite key="Lyon_2006" text="Lyon, 2006"}} {{cite key="Lyon_2015" text="Lyon, 2015"}} {{cite key="Sole_et_al__2016" text="Sole et al., 2016"}} {{cite key="Urrios_et_al__2016" text="Urrios et al., 2016"}} {{cite key="Macia_et_al__2017" text="Macia et al., 2017"}}. Thus, the above circuit and analysis not only supports a way of viewing morphogenetic processes as a set of specific computational tasks, but also suggests a synthetic biology architecture for incorporating a simple kind of intelligence into novel biological constructs {{cite key="Doursat_et_al__2013" text="Doursat et al., 2013"}} {{cite key="Doursat_and_Sanchez_2014" text="Doursat and Sanchez, 2014"}} {{cite key="Kamm_and_Bashir_2014" text="Kamm and Bashir, 2014"}} {{cite key="Kamm_et_al__2018" text="Kamm et al., 2018"}} {{cite key="Davies_and_Glykofrydis_2020" text="Davies and Glykofrydis, 2020"}} {{cite key="Glykofrydis_et_al__2021" text="Glykofrydis et al., 2021"}} Davies and Levin, 2022. Future work will investigate the presence of these dynamics in vivo , as well as use the insights revealed by this modeling process to create novel patterning systems for synthetic biorobotics, regenerative medicine, and tissue bioengineering.

## Statements

The raw data supporting the conclusion of this article will be made available by the authors, without undue reservation.

ML and JG contributed to the conception and design of the study. JG designed the RD system and performed simulations and quantitative analysis. JG wrote the first draft of the manuscript, ML and PM added sections of the manuscript, and JG, ML, and PM refined the manuscript together. All authors contributed to manuscript revision, read, and approved the submitted version.

ML gratefully acknowledges support of the John Templeton Foundation (62212).

The authors declare that the research was conducted in the absence of any commercial or financial relationships that could be construed as a potential conflict of interest.

All claims expressed in this article are solely those of the authors and do not necessarily represent those of their affiliated organizations, or those of the publisher, the editors and the reviewers. Any product that may be evaluated in this article, or claim that may be made by its manufacturer, is not guaranteed or endorsed by the publisher.

## References

- 1 Alon U. ( 2019 ). An introduction to systems biology: Design principles of biological circuits . Second edition . Boca Raton, Fla : CRC Press . pages cm . Google Scholar View reference in article

Alon U. ( 2019 ). An introduction to systems biology: Design principles of biological circuits . Second edition . Boca Raton, Fla : CRC Press . pages cm .

- Google Scholar

- View reference in article

- 2 Anderson G. A. Gelens L. Baker J. C. Ferrell J. E. ( 2017 ). Desynchronizing embryonic cell division waves reveals the robustness of Xenopus laevis development . Cell. Rep. 21 ( 1 ), 37 – 46 . 10.1016/j.celrep.2017.09.017 CrossRef Google Scholar View reference in article

Anderson G. A. Gelens L. Baker J. C. Ferrell J. E. ( 2017 ). Desynchronizing embryonic cell division waves reveals the robustness of Xenopus laevis development . Cell. Rep. 21 ( 1 ), 37 – 46 . 10.1016/j.celrep.2017.09.017

- CrossRef

- Google Scholar

- View reference in article

- 3 Aoki K. Kondo Y. Naoki H. Hiratsuka T. Itoh R. E. Matsuda M. ( 2017 ). Propagating wave of ERK activation orients collective cell migration . Dev. Cell. 43 ( 3 ), 305 – 317 . 10.1016/j.devcel.2017.10.016 CrossRef Google Scholar View reference in article

Aoki K. Kondo Y. Naoki H. Hiratsuka T. Itoh R. E. Matsuda M. ( 2017 ). Propagating wave of ERK activation orients collective cell migration . Dev. Cell. 43 ( 3 ), 305 – 317 . 10.1016/j.devcel.2017.10.016

- CrossRef

- Google Scholar

- View reference in article

- 4 Bard J. Lauder I. ( 1974 ). How well does Turing's theory of morphogenesis work? J. Theor. Biol. 45 ( 2 ), 501 – 531 . 10.1016/0022-5193(74)90128-3 CrossRef Google Scholar View reference in article

Bard J. Lauder I. ( 1974 ). How well does Turing's theory of morphogenesis work? J. Theor. Biol. 45 ( 2 ), 501 – 531 . 10.1016/0022-5193(74)90128-3

- CrossRef

- Google Scholar

- View reference in article

- 5 Ben-Zvi D. Barkai N. ( 2010 ). Scaling of morphogen gradients by an expansion-repression integral feedback control . Proc. Natl. Acad. Sci. U. S. A. 107 ( 15 ), 6924 – 6929 . 10.1073/pnas.0912734107 CrossRef Google Scholar View reference in article

Ben-Zvi D. Barkai N. ( 2010 ). Scaling of morphogen gradients by an expansion-repression integral feedback control . Proc. Natl. Acad. Sci. U. S. A. 107 ( 15 ), 6924 – 6929 . 10.1073/pnas.0912734107

- CrossRef

- Google Scholar

- View reference in article

- 6 Ben-Zvi D. Pyrowolakis G. Barkai N. Shilo B. Z. ( 2011 ). Expansion-repression mechanism for scaling the Dpp activation gradient in Drosophila wing imaginal discs . Curr. Biol. 21 ( 16 ), 1391 – 1396 . 10.1016/j.cub.2011.07.015 CrossRef Google Scholar View reference in article

Ben-Zvi D. Pyrowolakis G. Barkai N. Shilo B. Z. ( 2011 ). Expansion-repression mechanism for scaling the Dpp activation gradient in Drosophila wing imaginal discs . Curr. Biol. 21 ( 16 ), 1391 – 1396 . 10.1016/j.cub.2011.07.015

- CrossRef

- Google Scholar

- View reference in article

- 7 Bianconi E. Piovesan A. Facchin F. Beraudi A. Casadei R. Frabetti F. et al ( 2013 ). An estimation of the number of cells in the human body . Ann. Hum. Biol. 40 ( 6 ), 463 – 471 . 10.3109/03014460.2013.807878 CrossRef Google Scholar View reference in article

Bianconi E. Piovesan A. Facchin F. Beraudi A. Casadei R. Frabetti F. et al ( 2013 ). An estimation of the number of cells in the human body . Ann. Hum. Biol. 40 ( 6 ), 463 – 471 . 10.3109/03014460.2013.807878

- CrossRef

- Google Scholar

- View reference in article

- 8 Bischof J. Day M. E. Miller K. A. LaPalme J. V. Levin M. ( 2020 ). Nervous system and tissue polarity dynamically adapt to new morphologies in planaria . Dev. Biol. 467 ( 1-2 ), 51 – 65 . 10.1016/j.ydbio.2020.08.009 CrossRef Google Scholar View reference in article

Bischof J. Day M. E. Miller K. A. LaPalme J. V. Levin M. ( 2020 ). Nervous system and tissue polarity dynamically adapt to new morphologies in planaria . Dev. Biol. 467 ( 1-2 ), 51 – 65 . 10.1016/j.ydbio.2020.08.009

- CrossRef

- Google Scholar

- View reference in article

- 9 Brown N. A. Wolpert L. ( 1990 ). The development of handedness in left/right asymmetry . Development 109 ( 1 ), 1 – 9 . 10.1242/dev.109.1.1 CrossRef Google Scholar View reference in article

Brown N. A. Wolpert L. ( 1990 ). The development of handedness in left/right asymmetry . Development 109 ( 1 ), 1 – 9 . 10.1242/dev.109.1.1

- CrossRef

- Google Scholar

- View reference in article

- 10 Busa W. B. Nuccitelli R. ( 1985 ). An elevated free cytosolic Ca2+ wave follows fertilization in eggs of the frog, Xenopus laevis . J. Cell. Biol. 100 ( 4 ), 1325 – 1329 . 10.1083/jcb.100.4.1325 CrossRef Google Scholar View reference in article

Busa W. B. Nuccitelli R. ( 1985 ). An elevated free cytosolic Ca2+ wave follows fertilization in eggs of the frog, Xenopus laevis . J. Cell. Biol. 100 ( 4 ), 1325 – 1329 . 10.1083/jcb.100.4.1325

- CrossRef

- Google Scholar

- View reference in article

- 11 Cebrià F. Adell T. Saló E. ( 2018 ). Rebuilding a planarian: from early signaling to final shape . Int. J. Dev. Biol. 62 ( 6-7-8 ), 537 – 550 . 10.1387/ijdb.180042es CrossRef Google Scholar View reference in article

Cebrià F. Adell T. Saló E. ( 2018 ). Rebuilding a planarian: from early signaling to final shape . Int. J. Dev. Biol. 62 ( 6-7-8 ), 537 – 550 . 10.1387/ijdb.180042es

- CrossRef

- Google Scholar

- View reference in article

- 12 Chang J. B. Ferrell J. E. Jr ( 2013 ). Mitotic trigger waves and the spatial coordination of the Xenopus cell cycle . Nature 500 ( 7464 ), 603 – 607 . 10.1038/nature12321 CrossRef Google Scholar View reference in article

Chang J. B. Ferrell J. E. Jr ( 2013 ). Mitotic trigger waves and the spatial coordination of the Xenopus cell cycle . Nature 500 ( 7464 ), 603 – 607 . 10.1038/nature12321

- CrossRef

- Google Scholar

- View reference in article

- 13 Cheng X. Ferrell J. E. Jr. ( 2018 ). Apoptosis propagates through the cytoplasm as trigger waves . Science 361 ( 6402 ), 607 – 612 . 10.1126/science.aah4065 CrossRef Google Scholar View reference in article

Cheng X. Ferrell J. E. Jr. ( 2018 ). Apoptosis propagates through the cytoplasm as trigger waves . Science 361 ( 6402 ), 607 – 612 . 10.1126/science.aah4065

- CrossRef

- Google Scholar

- View reference in article

- 14 Chhabra S. Liu L. Goh R. Kong X. Warmflash A. ( 2019 ). Dissecting the dynamics of signaling events in the BMP, WNT, and NODAL cascade during self-organized fate patterning in human gastruloids . PLoS Biol. 17 ( 10 ), e3000498 . 10.1371/journal.pbio.3000498 CrossRef Google Scholar

Chhabra S. Liu L. Goh R. Kong X. Warmflash A. ( 2019 ). Dissecting the dynamics of signaling events in the BMP, WNT, and NODAL cascade during self-organized fate patterning in human gastruloids . PLoS Biol. 17 ( 10 ), e3000498 . 10.1371/journal.pbio.3000498

- CrossRef

- Google Scholar

- 15 Chou K. T. Lee D. Y. D. Chiou J. G. Galera-Laporta L. Ly S. Garcia-Ojalvo J. et al ( 2022 ). A segmentation clock patterns cellular differentiation in a bacterial biofilm . Cell. 185 ( 1 ), 145 – 157.e13 . 10.1016/j.cell.2021.12.001 CrossRef Google Scholar

Chou K. T. Lee D. Y. D. Chiou J. G. Galera-Laporta L. Ly S. Garcia-Ojalvo J. et al ( 2022 ). A segmentation clock patterns cellular differentiation in a bacterial biofilm . Cell. 185 ( 1 ), 145 – 157.e13 . 10.1016/j.cell.2021.12.001

- CrossRef

- Google Scholar

- 16 Cooke J. ( 1979 ). Cell number in relation to primary pattern formation in the embryo of Xenopus laevis: I. The cell cycle during new pattern formation in response to implanted organizers . J. Embryology Exp. Morphol. 51 , 165 – 182 . 10.1242/dev.51.1.165 CrossRef Google Scholar View reference in article

Cooke J. ( 1979 ). Cell number in relation to primary pattern formation in the embryo of Xenopus laevis: I. The cell cycle during new pattern formation in response to implanted organizers . J. Embryology Exp. Morphol. 51 , 165 – 182 . 10.1242/dev.51.1.165

- CrossRef

- Google Scholar

- View reference in article

- 17 Cooke J. ( 1981 ). Scale of body pattern adjusts to available cell number in amphibian embryos . Nature 290 ( 5809 ), 775 – 778 . 10.1038/290775a0 CrossRef Google Scholar View reference in article

Cooke J. ( 1981 ). Scale of body pattern adjusts to available cell number in amphibian embryos . Nature 290 ( 5809 ), 775 – 778 . 10.1038/290775a0

- CrossRef

- Google Scholar

- View reference in article

- 18 Cooke J. Zeeman E. C. ( 1976 ). A clock and wavefront model for control of the number of repeated structures during animal morphogenesis . J. Theor. Biol. 58 ( 2 ), 455 – 476 . 10.1016/s0022-5193(76)80131-2 CrossRef Google Scholar View reference in article

Cooke J. Zeeman E. C. ( 1976 ). A clock and wavefront model for control of the number of repeated structures during animal morphogenesis . J. Theor. Biol. 58 ( 2 ), 455 – 476 . 10.1016/s0022-5193(76)80131-2

- CrossRef

- Google Scholar

- View reference in article

- 19 Cotterell J. Robert-Moreno A. Sharpe J. ( 2015 ). A local, self-organizing reaction-diffusion model can explain somite patterning in embryos . Cell. Syst. 1 ( 4 ), 257 – 269 . 10.1016/j.cels.2015.10.002 CrossRef Google Scholar View reference in article

Cotterell J. Robert-Moreno A. Sharpe J. ( 2015 ). A local, self-organizing reaction-diffusion model can explain somite patterning in embryos . Cell. Syst. 1 ( 4 ), 257 – 269 . 10.1016/j.cels.2015.10.002

- CrossRef

- Google Scholar

- View reference in article

- 20 Davies J. A. Glykofrydis F. ( 2020 ). Engineering pattern formation and morphogenesis . Biochem. Soc. Trans. 48 ( 3 ), 1177 – 1185 . 10.1042/BST20200013 CrossRef Google Scholar View reference in article

Davies J. A. Glykofrydis F. ( 2020 ). Engineering pattern formation and morphogenesis . Biochem. Soc. Trans. 48 ( 3 ), 1177 – 1185 . 10.1042/BST20200013

- CrossRef

- Google Scholar

- View reference in article

- 21 Davies J. Levin M. ( 2022 ). Synthetic morphology via active and agential matter . Nat. Bioeng . Google Scholar View reference in article

Davies J. Levin M. ( 2022 ). Synthetic morphology via active and agential matter . Nat. Bioeng .

- Google Scholar

- View reference in article

- 22 de Garis H. ( 1993 ). “ EVOLVABLE HARDWARE genetic programming of a Darwin machine ,” in Artificial neural nets and genetic algorithms . Editors Albrecht R. F. Reeves C. R. Steele N. C. ( Vienna : Springer ). Google Scholar View reference in article

de Garis H. ( 1993 ). “ EVOLVABLE HARDWARE genetic programming of a Darwin machine ,” in Artificial neural nets and genetic algorithms . Editors Albrecht R. F. Reeves C. R. Steele N. C. ( Vienna : Springer ).

- Google Scholar

- View reference in article

- 23 Deneke V. E. Di Talia S. ( 2018 ). Chemical waves in cell and developmental biology . J. Cell. Biol. 217 ( 4 ), 1193 – 1204 . 10.1083/jcb.201701158 CrossRef Google Scholar View reference in article

Deneke V. E. Di Talia S. ( 2018 ). Chemical waves in cell and developmental biology . J. Cell. Biol. 217 ( 4 ), 1193 – 1204 . 10.1083/jcb.201701158

- CrossRef

- Google Scholar

- View reference in article

- 24 Doursat R. Sanchez C. ( 2014 ). Growing fine-grained multicellular robots . Soft Robot. 1 ( 2 ), 110 – 121 . 10.1089/soro.2014.0014 CrossRef Google Scholar View reference in article

Doursat R. Sanchez C. ( 2014 ). Growing fine-grained multicellular robots . Soft Robot. 1 ( 2 ), 110 – 121 . 10.1089/soro.2014.0014

- CrossRef

- Google Scholar

- View reference in article

- 25 Doursat R. Sayama H. Michel O. ( 2013 ). A review of morphogenetic engineering . Nat. Comput. 12 ( 4 ), 517 – 535 . 10.1007/s11047-013-9398-1 CrossRef Google Scholar View reference in article

Doursat R. Sayama H. Michel O. ( 2013 ). A review of morphogenetic engineering . Nat. Comput. 12 ( 4 ), 517 – 535 . 10.1007/s11047-013-9398-1

- CrossRef

- Google Scholar

- View reference in article

- 26 Durston A. J. Peres J. Cohen M. H. ( 2018 ). Spiral waves and vertebrate embryonic handedness . J. Biosci. 43 ( 2 ), 375 – 390 . 10.1007/s12038-018-9756-3 CrossRef Google Scholar View reference in article

Durston A. J. Peres J. Cohen M. H. ( 2018 ). Spiral waves and vertebrate embryonic handedness . J. Biosci. 43 ( 2 ), 375 – 390 . 10.1007/s12038-018-9756-3

- CrossRef

- Google Scholar

- View reference in article

- 27 Fankhauser G. ( 1945a ). Maintenance of normal structure in heteroploid salamander larvae, through compensation of changes in cell size by adjustment of cell number and cell shape . J. Exp. Zoology 100 ( 3 ), 445 – 455 . 10.1002/jez.1401000310 CrossRef Google Scholar View reference in article

Fankhauser G. ( 1945a ). Maintenance of normal structure in heteroploid salamander larvae, through compensation of changes in cell size by adjustment of cell number and cell shape . J. Exp. Zoology 100 ( 3 ), 445 – 455 . 10.1002/jez.1401000310

- CrossRef

- Google Scholar

- View reference in article

- 28 Fankhauser G. ( 1945b ). The effects of changes in chromosome number on Amphibian development . Q. Rev. Biol. 20 ( 1 ), 20 – 78 . Google Scholar View reference in article

Fankhauser G. ( 1945b ). The effects of changes in chromosome number on Amphibian development . Q. Rev. Biol. 20 ( 1 ), 20 – 78 .

- Google Scholar

- View reference in article

- 29 Fates N. ( 2013 ). Stochastic cellular automata solutions to the density classification problem: when randomness helps computing . Theory Comput. Syst. 53 ( 2 ), 223 – 242 . 10.1007/s00224-012-9386-3 CrossRef Google Scholar View reference in article

Fates N. ( 2013 ). Stochastic cellular automata solutions to the density classification problem: when randomness helps computing . Theory Comput. Syst. 53 ( 2 ), 223 – 242 . 10.1007/s00224-012-9386-3

- CrossRef

- Google Scholar

- View reference in article

- 30 Fields C. Levin M. ( 2022 ). Competency in navigating arbitrary spaces as an invariant for analyzing cognition in diverse embodiments . Entropy (Basel) 24 ( 6 ), 819 . 10.3390/e24060819 CrossRef Google Scholar View reference in article

Fields C. Levin M. ( 2022 ). Competency in navigating arbitrary spaces as an invariant for analyzing cognition in diverse embodiments . Entropy (Basel) 24 ( 6 ), 819 . 10.3390/e24060819

- CrossRef

- Google Scholar

- View reference in article

- 31 Ford H. Z. Manhart A. Chubb J. R. ( 2023 ). Controlling periodic long-range signalling to drive a morphogenetic transition . eLife 12 , e83796 . 10.7554/eLife.83796 CrossRef Google Scholar View reference in article

Ford H. Z. Manhart A. Chubb J. R. ( 2023 ). Controlling periodic long-range signalling to drive a morphogenetic transition . eLife 12 , e83796 . 10.7554/eLife.83796

- CrossRef

- Google Scholar

- View reference in article

- 32 Friston K. J. ( 2019 ). Waves of prediction . PLoS Biol. 17 ( 10 ), e3000426 . 10.1371/journal.pbio.3000426 CrossRef Google Scholar View reference in article

Friston K. J. ( 2019 ). Waves of prediction . PLoS Biol. 17 ( 10 ), e3000426 . 10.1371/journal.pbio.3000426

- CrossRef

- Google Scholar

- View reference in article

- 33 Friston K. Levin M. Sengupta B. Pezzulo G. ( 2015 ). Knowing one's place: a free-energy approach to pattern regulation . J. R. Soc. Interface 12 ( 105 ), 20141383 . 10.1098/rsif.2014.1383 CrossRef Google Scholar View reference in article

Friston K. Levin M. Sengupta B. Pezzulo G. ( 2015 ). Knowing one's place: a free-energy approach to pattern regulation . J. R. Soc. Interface 12 ( 105 ), 20141383 . 10.1098/rsif.2014.1383

- CrossRef

- Google Scholar

- View reference in article

- 34 Fujimori T. Nakajima A. Shimada N. Sawai S. ( 2019 ). Tissue self-organization based on collective cell migration by contact activation of locomotion and chemotaxis . Proc. Natl. Acad. Sci. 116 ( 10 ), 4291 – 4296 . 10.1073/pnas.1815063116 CrossRef Google Scholar View reference in article

Fujimori T. Nakajima A. Shimada N. Sawai S. ( 2019 ). Tissue self-organization based on collective cell migration by contact activation of locomotion and chemotaxis . Proc. Natl. Acad. Sci. 116 ( 10 ), 4291 – 4296 . 10.1073/pnas.1815063116

- CrossRef

- Google Scholar

- View reference in article

- 35 Gács P. K. Levin L. A. ( 1978 ). One dimensional uniform arrays that wash out finite islands . Probl. Peredachi Inf. 14 , 92 – 98 . Google Scholar View reference in article

Gács P. K. Levin L. A. ( 1978 ). One dimensional uniform arrays that wash out finite islands . Probl. Peredachi Inf. 14 , 92 – 98 .

- Google Scholar

- View reference in article

- 36 Gierer A. Meinhardt H. ( 1972 ). A theory of biological pattern formation . Kybernetik 12 ( 1 ), 30 – 39 . 10.1007/BF00289234 CrossRef Google Scholar

Gierer A. Meinhardt H. ( 1972 ). A theory of biological pattern formation . Kybernetik 12 ( 1 ), 30 – 39 . 10.1007/BF00289234

- CrossRef

- Google Scholar

- 37 Glykofrydis F. Cachat E. Berzanskyte I. Dzierzak E. Davies J. A. ( 2021 ). Bioengineering self-organizing signaling centers to control embryoid body pattern elaboration . ACS Synth. Biol. 10 ( 6 ), 1465 – 1480 . 10.1021/acssynbio.1c00060 CrossRef Google Scholar View reference in article

Glykofrydis F. Cachat E. Berzanskyte I. Dzierzak E. Davies J. A. ( 2021 ). Bioengineering self-organizing signaling centers to control embryoid body pattern elaboration . ACS Synth. Biol. 10 ( 6 ), 1465 – 1480 . 10.1021/acssynbio.1c00060

- CrossRef

- Google Scholar

- View reference in article

- 38 Gordon R. Gordon N. K. ( 2019 ). The differentiation code . Biosystems 184 , 104013 . 10.1016/j.biosystems.2019.104013 CrossRef Google Scholar View reference in article

Gordon R. Gordon N. K. ( 2019 ). The differentiation code . Biosystems 184 , 104013 . 10.1016/j.biosystems.2019.104013

- CrossRef

- Google Scholar

- View reference in article

- 39 Gordon R. Stone R. ( 2021 ). A short tutorial on the Janus-faced logic of differentiation waves and differentiation trees and their evolution . Biosystems 205 , 104414 . 10.1016/j.biosystems.2021.104414 CrossRef Google Scholar View reference in article

Gordon R. Stone R. ( 2021 ). A short tutorial on the Janus-faced logic of differentiation waves and differentiation trees and their evolution . Biosystems 205 , 104414 . 10.1016/j.biosystems.2021.104414

- CrossRef

- Google Scholar

- View reference in article

- 40 Green J. B. Sharpe J. ( 2015 ). Positional information and reaction-diffusion: two big ideas in developmental biology combine . Development 142 ( 7 ), 1203 – 1211 . 10.1242/dev.114991 CrossRef Google Scholar View reference in article

Green J. B. Sharpe J. ( 2015 ). Positional information and reaction-diffusion: two big ideas in developmental biology combine . Development 142 ( 7 ), 1203 – 1211 . 10.1242/dev.114991

- CrossRef

- Google Scholar

- View reference in article

- 41 Harris A. K. ( 2018 ). The need for a concept of shape homeostasis . Biosystems 173 , 65 – 72 . 10.1016/j.biosystems.2018.09.012 CrossRef Google Scholar

Harris A. K. ( 2018 ). The need for a concept of shape homeostasis . Biosystems 173 , 65 – 72 . 10.1016/j.biosystems.2018.09.012

- CrossRef

- Google Scholar

- 42 Hino N. Rossetti L. Marín-Llauradó A. Aoki K. Trepat X. Matsuda M. et al ( 2020 ). ERK-mediated mechanochemical waves direct collective cell polarization . Dev. Cell. 53 ( 6 ), 646 – 660 . 10.1016/j.devcel.2020.05.011 CrossRef Google Scholar View reference in article

Hino N. Rossetti L. Marín-Llauradó A. Aoki K. Trepat X. Matsuda M. et al ( 2020 ). ERK-mediated mechanochemical waves direct collective cell polarization . Dev. Cell. 53 ( 6 ), 646 – 660 . 10.1016/j.devcel.2020.05.011

- CrossRef

- Google Scholar

- View reference in article

- 43 Holdsworth B. Woods R. C. ( 2002 ). Digital logic design . 4th ed . Oxford ; Boston : Newnes. xi , 519 . Google Scholar View reference in article

Holdsworth B. Woods R. C. ( 2002 ). Digital logic design . 4th ed . Oxford ; Boston : Newnes. xi , 519 .

- Google Scholar

- View reference in article

- 44 Hubaud A. Regev I. Mahadevan L. Pourquié O. ( 2017 ). Excitable dynamics and yap-dependent mechanical cues drive the segmentation clock . Cell. 171 ( 3 ), 668 – 682 . 10.1016/j.cell.2017.08.043 CrossRef Google Scholar View reference in article

Hubaud A. Regev I. Mahadevan L. Pourquié O. ( 2017 ). Excitable dynamics and yap-dependent mechanical cues drive the segmentation clock . Cell. 171 ( 3 ), 668 – 682 . 10.1016/j.cell.2017.08.043

- CrossRef

- Google Scholar

- View reference in article

- 45 Iovine M. K. Higgins E. P. Hindes A. Coblitz B. Johnson S. L. ( 2005 ). Mutations in connexin43 (GJA1) perturb bone growth in zebrafish fins . Dev. Biol. 278 ( 1 ), 208 – 219 . 10.1016/j.ydbio.2004.11.005 CrossRef Google Scholar View reference in article

Iovine M. K. Higgins E. P. Hindes A. Coblitz B. Johnson S. L. ( 2005 ). Mutations in connexin43 (GJA1) perturb bone growth in zebrafish fins . Dev. Biol. 278 ( 1 ), 208 – 219 . 10.1016/j.ydbio.2004.11.005

- CrossRef

- Google Scholar

- View reference in article

- 46 Jen W. C. Gawantka V. Pollet N. Niehrs C. Kintner C. ( 1999 ). Periodic repression of Notch pathway genes governs the segmentation of Xenopus embryos . Genes. Dev. 13 ( 11 ), 1486 – 1499 . 10.1101/gad.13.11.1486 CrossRef Google Scholar View reference in article

Jen W. C. Gawantka V. Pollet N. Niehrs C. Kintner C. ( 1999 ). Periodic repression of Notch pathway genes governs the segmentation of Xenopus embryos . Genes. Dev. 13 ( 11 ), 1486 – 1499 . 10.1101/gad.13.11.1486

- CrossRef

- Google Scholar

- View reference in article

- 47 Kamm R. D. Bashir R. Arora N. Dar R. D. Gillette M. U. Griffith L. G. et al ( 2018 ). Perspective: the promise of multi-cellular engineered living systems . Apl. Bioeng. 2 ( 4 ), 040901 . 10.1063/1.5038337 CrossRef Google Scholar View reference in article

Kamm R. D. Bashir R. Arora N. Dar R. D. Gillette M. U. Griffith L. G. et al ( 2018 ). Perspective: the promise of multi-cellular engineered living systems . Apl. Bioeng. 2 ( 4 ), 040901 . 10.1063/1.5038337

- CrossRef

- Google Scholar

- View reference in article

- 48 Kamm R. D. Bashir R. ( 2014 ). Creating living cellular machines . Ann. Biomed. Eng. 42 ( 2 ), 445 – 459 . 10.1007/s10439-013-0902-7 CrossRef Google Scholar View reference in article

Kamm R. D. Bashir R. ( 2014 ). Creating living cellular machines . Ann. Biomed. Eng. 42 ( 2 ), 445 – 459 . 10.1007/s10439-013-0902-7

- CrossRef

- Google Scholar

- View reference in article

- 49 Kaul H. Werschler N. Jones R. D. Siu M. M. Tewary M. Hagner A. et al ( 2023 ). Virtual cells in a virtual microenvironment recapitulate early development-like patterns in human pluripotent stem cell colonies . Stem Cell. Rep. 18 ( 1 ), 377 – 393 . 10.1016/j.stemcr.2022.10.004 CrossRef Google Scholar

Kaul H. Werschler N. Jones R. D. Siu M. M. Tewary M. Hagner A. et al ( 2023 ). Virtual cells in a virtual microenvironment recapitulate early development-like patterns in human pluripotent stem cell colonies . Stem Cell. Rep. 18 ( 1 ), 377 – 393 . 10.1016/j.stemcr.2022.10.004

- CrossRef

- Google Scholar

- 50 Keener J. P. Sneyd J. ( 2009 ). “ Mathematical physiology ,” in Interdisciplinary applied mathematics . 2nd ed. ( New York, NY : Springer ). Google Scholar

Keener J. P. Sneyd J. ( 2009 ). “ Mathematical physiology ,” in Interdisciplinary applied mathematics . 2nd ed. ( New York, NY : Springer ).

- Google Scholar

- 51 Kleber A. G. Jin Q. ( 2021 ). Coupling between cardiac cells-An important determinant of electrical impulse propagation and arrhythmogenesis . Biophys. Rev. 2 ( 3 ), 031301 . 10.1063/5.0050192 CrossRef Google Scholar

Kleber A. G. Jin Q. ( 2021 ). Coupling between cardiac cells-An important determinant of electrical impulse propagation and arrhythmogenesis . Biophys. Rev. 2 ( 3 ), 031301 . 10.1063/5.0050192

- CrossRef

- Google Scholar

- 52 Kondo S. Miura T. ( 2010 ). Reaction-diffusion model as a framework for understanding biological pattern formation . Science 329 ( 5999 ), 1616 – 1620 . 10.1126/science.1179047 CrossRef Google Scholar

Kondo S. Miura T. ( 2010 ). Reaction-diffusion model as a framework for understanding biological pattern formation . Science 329 ( 5999 ), 1616 – 1620 . 10.1126/science.1179047

- CrossRef

- Google Scholar

- 53 Lander A. D. ( 2007 ). Morpheus unbound: reimagining the morphogen gradient . Cell. 128 ( 2 ), 245 – 256 . 10.1016/j.cell.2007.01.004 CrossRef Google Scholar

Lander A. D. ( 2007 ). Morpheus unbound: reimagining the morphogen gradient . Cell. 128 ( 2 ), 245 – 256 . 10.1016/j.cell.2007.01.004

- CrossRef

- Google Scholar

- 54 Landge A. N. Jordan B. M. Diego X. Müller P. ( 2020 ). Pattern formation mechanisms of self-organizing reaction-diffusion systems . Dev. Biol. 460 ( 1 ), 2 – 11 . 10.1016/j.ydbio.2019.10.031 CrossRef Google Scholar

Landge A. N. Jordan B. M. Diego X. Müller P. ( 2020 ). Pattern formation mechanisms of self-organizing reaction-diffusion systems . Dev. Biol. 460 ( 1 ), 2 – 11 . 10.1016/j.ydbio.2019.10.031

- CrossRef

- Google Scholar

- 55 Lauschke V. M. Tsiairis C. D. François P. Aulehla A. ( 2013 ). Scaling of embryonic patterning based on phase-gradient encoding . Nature 493 ( 7430 ), 101 – 105 . 10.1038/nature11804 CrossRef Google Scholar

Lauschke V. M. Tsiairis C. D. François P. Aulehla A. ( 2013 ). Scaling of embryonic patterning based on phase-gradient encoding . Nature 493 ( 7430 ), 101 – 105 . 10.1038/nature11804

- CrossRef

- Google Scholar

- 56 Letort G. Montagud A. Stoll G. Heiland R. Barillot E. Macklin P. et al ( 2019 ). PhysiBoSS: a multi-scale agent-based modelling framework integrating physical dimension and cell signalling . Bioinformatics 35 ( 7 ), 1188 – 1196 . 10.1093/bioinformatics/bty766 CrossRef Google Scholar

Letort G. Montagud A. Stoll G. Heiland R. Barillot E. Macklin P. et al ( 2019 ). PhysiBoSS: a multi-scale agent-based modelling framework integrating physical dimension and cell signalling . Bioinformatics 35 ( 7 ), 1188 – 1196 . 10.1093/bioinformatics/bty766

- CrossRef

- Google Scholar

- 57 Levin M. ( 2023 ). “ Collective intelligence of morphogenesis as a teleonomic process ,” in Evolution “on purpose”: Teleonomy in living systems . Editors Corning P. A. Kauffman S. A. Noble D. Shapiro J. A. Vane-Wright R. I. Pross A. ( Cambridge : MIT Press ), 175 – 198 . Google Scholar

Levin M. ( 2023 ). “ Collective intelligence of morphogenesis as a teleonomic process ,” in Evolution “on purpose”: Teleonomy in living systems . Editors Corning P. A. Kauffman S. A. Noble D. Shapiro J. A. Vane-Wright R. I. Pross A. ( Cambridge : MIT Press ), 175 – 198 .

- Google Scholar

- 58 Levin M. ( 2022 ). Technological approach to mind everywhere: an experimentally-grounded framework for understanding diverse bodies and minds . Front. Syst. Neurosci. 16 , 768201 . 10.3389/fnsys.2022.768201 CrossRef Google Scholar

Levin M. ( 2022 ). Technological approach to mind everywhere: an experimentally-grounded framework for understanding diverse bodies and minds . Front. Syst. Neurosci. 16 , 768201 . 10.3389/fnsys.2022.768201

- CrossRef

- Google Scholar

- 59 Levin M. ( 2019 ). The computational Boundary of a “self”: developmental bioelectricity drives Multicellularity and scale-free cognition . Front. Psychol. 10 ( 2688 ), 2688 . 10.3389/fpsyg.2019.02688 CrossRef Google Scholar

Levin M. ( 2019 ). The computational Boundary of a “self”: developmental bioelectricity drives Multicellularity and scale-free cognition . Front. Psychol. 10 ( 2688 ), 2688 . 10.3389/fpsyg.2019.02688

- CrossRef

- Google Scholar

- 60 Lyon P. ( 2006 ). The biogenic approach to cognition . Cogn. Process 7 ( 1 ), 11 – 29 . 10.1007/s10339-005-0016-8 CrossRef Google Scholar

Lyon P. ( 2006 ). The biogenic approach to cognition . Cogn. Process 7 ( 1 ), 11 – 29 . 10.1007/s10339-005-0016-8

- CrossRef

- Google Scholar

- 61 Lyon P. ( 2015 ). The cognitive cell: bacterial behavior reconsidered . Front. Microbiol. 6 , 264 . 10.3389/fmicb.2015.00264 CrossRef Google Scholar

Lyon P. ( 2015 ). The cognitive cell: bacterial behavior reconsidered . Front. Microbiol. 6 , 264 . 10.3389/fmicb.2015.00264

- CrossRef

- Google Scholar

- 62 Macia J. Vidiella B. Sole R. V. ( 2017 ). Synthetic associative learning in engineered multicellular consortia . J. R. Soc. Interface 14 ( 129 ), 20170158 . 10.1098/rsif.2017.0158 CrossRef Google Scholar

Macia J. Vidiella B. Sole R. V. ( 2017 ). Synthetic associative learning in engineered multicellular consortia . J. R. Soc. Interface 14 ( 129 ), 20170158 . 10.1098/rsif.2017.0158

- CrossRef

- Google Scholar

- 63 Mara A. Schroeder J. Chalouni C. Holley S. A. ( 2007 ). Priming, initiation and synchronization of the segmentation clock by deltaD and deltaC . Nat. Cell. Biol. 9 ( 5 ), 523 – 530 . 10.1038/ncb1578 CrossRef Google Scholar

Mara A. Schroeder J. Chalouni C. Holley S. A. ( 2007 ). Priming, initiation and synchronization of the segmentation clock by deltaD and deltaC . Nat. Cell. Biol. 9 ( 5 ), 523 – 530 . 10.1038/ncb1578

- CrossRef

- Google Scholar

- 64 Marcon L. Diego X. Sharpe J. Müller P. ( 2016 ). High-throughput mathematical analysis identifies Turing networks for patterning with equally diffusing signals . Elife 5 , e14022 . 10.7554/eLife.14022 CrossRef Google Scholar

Marcon L. Diego X. Sharpe J. Müller P. ( 2016 ). High-throughput mathematical analysis identifies Turing networks for patterning with equally diffusing signals . Elife 5 , e14022 . 10.7554/eLife.14022

- CrossRef

- Google Scholar

- 65 Marcon L. Sharpe J. ( 2012 ). Turing patterns in development: what about the horse part? Curr. Opin. Genet. Dev. 22 ( 6 ), 578 – 584 . 10.1016/j.gde.2012.11.013 CrossRef Google Scholar

Marcon L. Sharpe J. ( 2012 ). Turing patterns in development: what about the horse part? Curr. Opin. Genet. Dev. 22 ( 6 ), 578 – 584 . 10.1016/j.gde.2012.11.013

- CrossRef

- Google Scholar

- 66 McAdams H. H. Arkin A. ( 1999 ). It's a noisy business! Genetic regulation at the nanomolar scale . Trends Genet. 15 ( 2 ), 65 – 69 . 10.1016/s0168-9525(98)01659-x CrossRef Google Scholar

McAdams H. H. Arkin A. ( 1999 ). It's a noisy business! Genetic regulation at the nanomolar scale . Trends Genet. 15 ( 2 ), 65 – 69 . 10.1016/s0168-9525(98)01659-x

- CrossRef

- Google Scholar

- 67 Meinhardt H. ( 2012 ). Turing's theory of morphogenesis of 1952 and the subsequent discovery of the crucial role of local self-enhancement and long-range inhibition . Interface Focus 2 ( 4 ), 407 – 416 . 10.1098/rsfs.2011.0097 CrossRef Google Scholar

Meinhardt H. ( 2012 ). Turing's theory of morphogenesis of 1952 and the subsequent discovery of the crucial role of local self-enhancement and long-range inhibition . Interface Focus 2 ( 4 ), 407 – 416 . 10.1098/rsfs.2011.0097

- CrossRef

- Google Scholar

- 68 Mordvintsev A. R. Niklasson E. Levin M. ( 2020 ). Growing neural cellular automata . Distill . Google Scholar

Mordvintsev A. R. Niklasson E. Levin M. ( 2020 ). Growing neural cellular automata . Distill .

- Google Scholar

- 69 Naganathan S. R. Middelkoop T. C. Fürthauer S. Grill S. W. ( 2016 ). Actomyosin-driven left-right asymmetry: from molecular torques to chiral self organization . Curr. Opin. Cell. Biol. 38 , 24 – 30 . 10.1016/j.ceb.2016.01.004 CrossRef Google Scholar

Naganathan S. R. Middelkoop T. C. Fürthauer S. Grill S. W. ( 2016 ). Actomyosin-driven left-right asymmetry: from molecular torques to chiral self organization . Curr. Opin. Cell. Biol. 38 , 24 – 30 . 10.1016/j.ceb.2016.01.004

- CrossRef

- Google Scholar

- 70 Painter K. J. Ptashnyk M. Headon D. J. ( 2021 ). Systems for intricate patterning of the vertebrate anatomy . Philos. Trans. A Math. Phys. Eng. Sci. 379 ( 2213 ), 20200270 . 10.1098/rsta.2020.0270 CrossRef Google Scholar

Painter K. J. Ptashnyk M. Headon D. J. ( 2021 ). Systems for intricate patterning of the vertebrate anatomy . Philos. Trans. A Math. Phys. Eng. Sci. 379 ( 2213 ), 20200270 . 10.1098/rsta.2020.0270

- CrossRef

- Google Scholar

- 71 Palmeirim I. Henrique D. Ish-Horowicz D. Pourquié O. ( 1997 ). Avian hairy gene expression identifies a molecular clock linked to vertebrate segmentation and somitogenesis . Cell. 91 ( 5 ), 639 – 648 . 10.1016/s0092-8674(00)80451-1 CrossRef Google Scholar

Palmeirim I. Henrique D. Ish-Horowicz D. Pourquié O. ( 1997 ). Avian hairy gene expression identifies a molecular clock linked to vertebrate segmentation and somitogenesis . Cell. 91 ( 5 ), 639 – 648 . 10.1016/s0092-8674(00)80451-1

- CrossRef

- Google Scholar

- 72 Petkova M. D. Tkačik G. Bialek W. Wieschaus E. F. Gregor T. ( 2019 ). Optimal decoding of cellular identities in a genetic network . Cell. 176 ( 4 ), 844 – 855 . 10.1016/j.cell.2019.01.007 CrossRef Google Scholar

Petkova M. D. Tkačik G. Bialek W. Wieschaus E. F. Gregor T. ( 2019 ). Optimal decoding of cellular identities in a genetic network . Cell. 176 ( 4 ), 844 – 855 . 10.1016/j.cell.2019.01.007

- CrossRef

- Google Scholar

- 73 Pezzulo G. Levin M. ( 2015 ). Re-Membering the body: applications of computational neuroscience to the top-down control of regeneration of limbs and other complex organs . Integr. Biol. (Camb) 7 ( 12 ), 1487 – 1517 . 10.1039/c5ib00221d CrossRef Google Scholar

Pezzulo G. Levin M. ( 2015 ). Re-Membering the body: applications of computational neuroscience to the top-down control of regeneration of limbs and other complex organs . Integr. Biol. (Camb) 7 ( 12 ), 1487 – 1517 . 10.1039/c5ib00221d

- CrossRef

- Google Scholar

- 74 Pezzulo G. Levin M. ( 2016 ). Top-down models in biology: explanation and control of complex living systems above the molecular level . J. R. Soc. Interface 13 ( 124 ), 20160555 . 10.1098/rsif.2016.0555 CrossRef Google Scholar

Pezzulo G. Levin M. ( 2016 ). Top-down models in biology: explanation and control of complex living systems above the molecular level . J. R. Soc. Interface 13 ( 124 ), 20160555 . 10.1098/rsif.2016.0555

- CrossRef

- Google Scholar

- 75 Pezzulo, G. ( 2020 ). Disorders of morphogenesis as disorders of inference: comment on "morphogenesis as bayesian inference: a variational approach to pattern formation and control in complex biological systems" by Michael Levin et al . Phys. Life Rev. 33 , 112 – 114 . 10.1016/j.plrev.2020.06.006 CrossRef Google Scholar

Pezzulo, G. ( 2020 ). Disorders of morphogenesis as disorders of inference: comment on "morphogenesis as bayesian inference: a variational approach to pattern formation and control in complex biological systems" by Michael Levin et al . Phys. Life Rev. 33 , 112 – 114 . 10.1016/j.plrev.2020.06.006

- CrossRef

- Google Scholar

- 76 Pietak A. Levin M. ( 2017 ). Bioelectric gene and reaction networks: computational modelling of genetic, biochemical and bioelectrical dynamics in pattern regulation . J. R. Soc. Interface 14 ( 134 ), 20170425 . 10.1098/rsif.2017.0425 CrossRef Google Scholar

Pietak A. Levin M. ( 2017 ). Bioelectric gene and reaction networks: computational modelling of genetic, biochemical and bioelectrical dynamics in pattern regulation . J. R. Soc. Interface 14 ( 134 ), 20170425 . 10.1098/rsif.2017.0425

- CrossRef

- Google Scholar

- 77 Pietak A. Levin M. ( 2016 ). Exploring instructive physiological signaling with the bioelectric tissue simulation engine . Front. Bioeng. Biotechnol. 4 , 55 . 10.3389/fbioe.2016.00055 CrossRef Google Scholar

Pietak A. Levin M. ( 2016 ). Exploring instructive physiological signaling with the bioelectric tissue simulation engine . Front. Bioeng. Biotechnol. 4 , 55 . 10.3389/fbioe.2016.00055

- CrossRef

- Google Scholar

- 78 Pourquie O. ( 2022 ). A brief history of the segmentation clock . Dev. Biol. 485 , 24 – 36 . 10.1016/j.ydbio.2022.02.011 CrossRef Google Scholar

Pourquie O. ( 2022 ). A brief history of the segmentation clock . Dev. Biol. 485 , 24 – 36 . 10.1016/j.ydbio.2022.02.011

- CrossRef

- Google Scholar

- 79 Prindle A. Liu J. Asally M. Ly S. Garcia-Ojalvo J. Süel G. M. ( 2015 ). Ion channels enable electrical communication in bacterial communities . Nature 527 ( 7576 ), 59 – 63 . 10.1038/nature15709 CrossRef Google Scholar

Prindle A. Liu J. Asally M. Ly S. Garcia-Ojalvo J. Süel G. M. ( 2015 ). Ion channels enable electrical communication in bacterial communities . Nature 527 ( 7576 ), 59 – 63 . 10.1038/nature15709

- CrossRef

- Google Scholar

- 80 Raspopovic J. Marcon L. Russo L. Sharpe J. ( 2014 ). Modeling digits. Digit patterning is controlled by a Bmp-Sox9-Wnt Turing network modulated by morphogen gradients . Science 345 ( 6196 ), 566 – 570 . 10.1126/science.1252960 CrossRef Google Scholar

Raspopovic J. Marcon L. Russo L. Sharpe J. ( 2014 ). Modeling digits. Digit patterning is controlled by a Bmp-Sox9-Wnt Turing network modulated by morphogen gradients . Science 345 ( 6196 ), 566 – 570 . 10.1126/science.1252960

- CrossRef

- Google Scholar

- 81 Reddien P. W. ( 2021 ). Positional information and stem cells combine to result in planarian regeneration . Cold Spring Harb. Perspect. Biol. 14 , a040717 . 10.1101/cshperspect.a040717 CrossRef Google Scholar

Reddien P. W. ( 2021 ). Positional information and stem cells combine to result in planarian regeneration . Cold Spring Harb. Perspect. Biol. 14 , a040717 . 10.1101/cshperspect.a040717

- CrossRef

- Google Scholar

- 82 Reddien P. W. ( 2018 ). The cellular and molecular basis for planarian regeneration . Cell. 175 ( 2 ), 327 – 345 . 10.1016/j.cell.2018.09.021 CrossRef Google Scholar

Reddien P. W. ( 2018 ). The cellular and molecular basis for planarian regeneration . Cell. 175 ( 2 ), 327 – 345 . 10.1016/j.cell.2018.09.021

- CrossRef

- Google Scholar

- 83 Santorelli M. Lam C. Morsut L. ( 2019 ). Synthetic development: building mammalian multicellular structures with artificial genetic programs . Curr. Opin. Biotechnol. 59 , 130 – 140 . 10.1016/j.copbio.2019.03.016 CrossRef Google Scholar

Santorelli M. Lam C. Morsut L. ( 2019 ). Synthetic development: building mammalian multicellular structures with artificial genetic programs . Curr. Opin. Biotechnol. 59 , 130 – 140 . 10.1016/j.copbio.2019.03.016

- CrossRef

- Google Scholar

- 84 Sheth R. Marcon L. Bastida M. F. Junco M. Quintana L. Dahn R. et al ( 2012 ). Hox genes regulate digit patterning by controlling the wavelength of a Turing-type mechanism . Science 338 ( 6113 ), 1476 – 1480 . 10.1126/science.1226804 CrossRef Google Scholar

Sheth R. Marcon L. Bastida M. F. Junco M. Quintana L. Dahn R. et al ( 2012 ). Hox genes regulate digit patterning by controlling the wavelength of a Turing-type mechanism . Science 338 ( 6113 ), 1476 – 1480 . 10.1126/science.1226804

- CrossRef

- Google Scholar

- 85 Silva-Dias L. Lopez-Castillo A. ( 2022 ). Morphogenesis in synthetic chemical cells . J. Phys. Chem. Lett. 13 ( 1 ), 296 – 301 . 10.1021/acs.jpclett.1c03573 CrossRef Google Scholar

Silva-Dias L. Lopez-Castillo A. ( 2022 ). Morphogenesis in synthetic chemical cells . J. Phys. Chem. Lett. 13 ( 1 ), 296 – 301 . 10.1021/acs.jpclett.1c03573

- CrossRef

- Google Scholar

- 86 Simsek M. F. Ozbudak E. M. ( 2022 ). Patterning principles of morphogen gradients . Open Biol. 12 ( 10 ), 220224 . 10.1098/rsob.220224 CrossRef Google Scholar

Simsek M. F. Ozbudak E. M. ( 2022 ). Patterning principles of morphogen gradients . Open Biol. 12 ( 10 ), 220224 . 10.1098/rsob.220224

- CrossRef

- Google Scholar

- 87 Singer G. Araki T. Weijer C. J. ( 2019 ). Oscillatory cAMP cell-cell signalling persists during multicellular Dictyostelium development . Commun. Biol. 2 ( 1 ), 139 . 10.1038/s42003-019-0371-0 CrossRef Google Scholar

Singer G. Araki T. Weijer C. J. ( 2019 ). Oscillatory cAMP cell-cell signalling persists during multicellular Dictyostelium development . Commun. Biol. 2 ( 1 ), 139 . 10.1038/s42003-019-0371-0

- CrossRef

- Google Scholar

- 88 Sole R. Amor D. R. Duran-Nebreda S. Conde-Pueyo N. Carbonell-Ballestero M. Montañez R. ( 2016 ). Synthetic collective intelligence . Biosystems 148 , 47 – 61 . 10.1016/j.biosystems.2016.01.002 CrossRef Google Scholar

Sole R. Amor D. R. Duran-Nebreda S. Conde-Pueyo N. Carbonell-Ballestero M. Montañez R. ( 2016 ). Synthetic collective intelligence . Biosystems 148 , 47 – 61 . 10.1016/j.biosystems.2016.01.002

- CrossRef

- Google Scholar

- 89 Soroldoni D. Jörg D. J. Morelli L. G. Richmond D. L. Schindelin J. Jülicher F. et al ( 2014 ). Genetic oscillations. A Doppler effect in embryonic pattern formation . Science 345 ( 6193 ), 222 – 225 . 10.1126/science.1253089 CrossRef Google Scholar

Soroldoni D. Jörg D. J. Morelli L. G. Richmond D. L. Schindelin J. Jülicher F. et al ( 2014 ). Genetic oscillations. A Doppler effect in embryonic pattern formation . Science 345 ( 6193 ), 222 – 225 . 10.1126/science.1253089

- CrossRef

- Google Scholar

- 90 Swat M. H. Thomas G. L. Belmonte J. M. Shirinifard A. Hmeljak D. Glazier J. A. ( 2012 ). Multi-scale modeling of tissues using CompuCell3D . Methods Cell. Biol. 110 , 325 – 366 . 10.1016/B978-0-12-388403-9.00013-8 CrossRef Google Scholar

Swat M. H. Thomas G. L. Belmonte J. M. Shirinifard A. Hmeljak D. Glazier J. A. ( 2012 ). Multi-scale modeling of tissues using CompuCell3D . Methods Cell. Biol. 110 , 325 – 366 . 10.1016/B978-0-12-388403-9.00013-8

- CrossRef

- Google Scholar

- 91 Tabin C. J. Johnson R. L. ( 2001 ). Developmental biology: clocks and hox . Nature 412 ( 6849 ), 780 – 781 . 10.1038/35090677 CrossRef Google Scholar

Tabin C. J. Johnson R. L. ( 2001 ). Developmental biology: clocks and hox . Nature 412 ( 6849 ), 780 – 781 . 10.1038/35090677

- CrossRef

- Google Scholar

- 92 Tewary M. Ostblom J. Prochazka L. Zulueta-Coarasa T. Shakiba N. Fernandez-Gonzalez R. et al ( 2017 ). A stepwise model of reaction-diffusion and positional information governs self-organized human peri-gastrulation-like patterning . Development 144 ( 23 ), 4298 – 4312 . 10.1242/dev.149658 CrossRef Google Scholar

Tewary M. Ostblom J. Prochazka L. Zulueta-Coarasa T. Shakiba N. Fernandez-Gonzalez R. et al ( 2017 ). A stepwise model of reaction-diffusion and positional information governs self-organized human peri-gastrulation-like patterning . Development 144 ( 23 ), 4298 – 4312 . 10.1242/dev.149658

- CrossRef

- Google Scholar

- 93 Tiwary C. S. Kishore S. Sarkar S. Mahapatra D. R. Ajayan P. M. Chattopadhyay K. ( 2015 ). Morphogenesis and mechanostabilization of complex natural and 3D printed shapes . Sci. Adv. 1 ( 4 ), e1400052 . 10.1126/sciadv.1400052 CrossRef Google Scholar

Tiwary C. S. Kishore S. Sarkar S. Mahapatra D. R. Ajayan P. M. Chattopadhyay K. ( 2015 ). Morphogenesis and mechanostabilization of complex natural and 3D printed shapes . Sci. Adv. 1 ( 4 ), e1400052 . 10.1126/sciadv.1400052

- CrossRef

- Google Scholar

- 94 Tripathi O. ( 2021 ). Heart rate and rhythm: molecular basis, pharmacological modulation and clinical implications O 2011 . Berlin : Springer Verlag . Google Scholar

Tripathi O. ( 2021 ). Heart rate and rhythm: molecular basis, pharmacological modulation and clinical implications O 2011 . Berlin : Springer Verlag .

- Google Scholar

- 95 Tsiairis C. D. Aulehla A. ( 2016 ). Self-Organization of embryonic genetic oscillators into spatiotemporal wave patterns . Cell. 164 ( 4 ), 656 – 667 . 10.1016/j.cell.2016.01.028 CrossRef Google Scholar

Tsiairis C. D. Aulehla A. ( 2016 ). Self-Organization of embryonic genetic oscillators into spatiotemporal wave patterns . Cell. 164 ( 4 ), 656 – 667 . 10.1016/j.cell.2016.01.028

- CrossRef

- Google Scholar

- 96 Turing A. M. ( 1953 ). The chemical basis of morphogenesis . Philosophical Trans. R. Soc. B 237 ( 641 ), 5 – 72 . Google Scholar

Turing A. M. ( 1953 ). The chemical basis of morphogenesis . Philosophical Trans. R. Soc. B 237 ( 641 ), 5 – 72 .

- Google Scholar

- 97 Urrios A. Macia J. Manzoni R. Conde N. Bonforti A. de Nadal E. et al ( 2016 ). A synthetic multicellular memory device . ACS Synth. Biol. 5 ( 8 ), 862 – 873 . 10.1021/acssynbio.5b00252 CrossRef Google Scholar

Urrios A. Macia J. Manzoni R. Conde N. Bonforti A. de Nadal E. et al ( 2016 ). A synthetic multicellular memory device . ACS Synth. Biol. 5 ( 8 ), 862 – 873 . 10.1021/acssynbio.5b00252

- CrossRef

- Google Scholar

- 98 Vandenberg L. N. Adams D. S. Levin M. ( 2012 ). Normalized shape and location of perturbed craniofacial structures in the Xenopus tadpole reveal an innate ability to achieve correct morphology . Dev. Dyn. 241 ( 5 ), 863 – 878 . 10.1002/dvdy.23770 CrossRef Google Scholar

Vandenberg L. N. Adams D. S. Levin M. ( 2012 ). Normalized shape and location of perturbed craniofacial structures in the Xenopus tadpole reveal an innate ability to achieve correct morphology . Dev. Dyn. 241 ( 5 ), 863 – 878 . 10.1002/dvdy.23770

- CrossRef

- Google Scholar

- 99 Vandenberg L. N. Levin M. ( 2010 ). Far from solved: a perspective on what we know about early mechanisms of left-right asymmetry . Dev. Dyn. 239 ( 12 ), 3131 – 3146 . 10.1002/dvdy.22450 CrossRef Google Scholar

Vandenberg L. N. Levin M. ( 2010 ). Far from solved: a perspective on what we know about early mechanisms of left-right asymmetry . Dev. Dyn. 239 ( 12 ), 3131 – 3146 . 10.1002/dvdy.22450

- CrossRef

- Google Scholar

- 100 Vandenberg L. N. Levin M. ( 2009 ). Perspectives and open problems in the early phases of left-right patterning . Semin. Cell. Dev. Biol. 20 ( 4 ), 456 – 463 . 10.1016/j.semcdb.2008.11.010 CrossRef Google Scholar

Vandenberg L. N. Levin M. ( 2009 ). Perspectives and open problems in the early phases of left-right patterning . Semin. Cell. Dev. Biol. 20 ( 4 ), 456 – 463 . 10.1016/j.semcdb.2008.11.010

- CrossRef

- Google Scholar

- 101 Vandenberg L. N. Morrie R. D. Adams D. S. ( 2011 ). V-ATPase-dependent ectodermal voltage and pH regionalization are required for craniofacial morphogenesis . Dev. Dyn. 240 ( 8 ), 1889 – 1904 . 10.1002/dvdy.22685 CrossRef Google Scholar

Vandenberg L. N. Morrie R. D. Adams D. S. ( 2011 ). V-ATPase-dependent ectodermal voltage and pH regionalization are required for craniofacial morphogenesis . Dev. Dyn. 240 ( 8 ), 1889 – 1904 . 10.1002/dvdy.22685

- CrossRef

- Google Scholar

- 102 Velazquez J. J. Su E. Cahan P. Ebrahimkhani M. R. ( 2018 ). Programming morphogenesis through systems and synthetic biology . Trends Biotechnol. 36 ( 4 ), 415 – 429 . 10.1016/j.tibtech.2017.11.003 CrossRef Google Scholar

Velazquez J. J. Su E. Cahan P. Ebrahimkhani M. R. ( 2018 ). Programming morphogenesis through systems and synthetic biology . Trends Biotechnol. 36 ( 4 ), 415 – 429 . 10.1016/j.tibtech.2017.11.003

- CrossRef

- Google Scholar

- 103 Warmflash A. Sorre B. Etoc F. Siggia E. D. Brivanlou A. H. ( 2014 ). A method to recapitulate early embryonic spatial patterning in human embryonic stem cells . Nat. Methods 11 ( 8 ), 847 – 854 . 10.1038/nmeth.3016 CrossRef Google Scholar

Warmflash A. Sorre B. Etoc F. Siggia E. D. Brivanlou A. H. ( 2014 ). A method to recapitulate early embryonic spatial patterning in human embryonic stem cells . Nat. Methods 11 ( 8 ), 847 – 854 . 10.1038/nmeth.3016

- CrossRef

- Google Scholar

- 104 Watanabe M. Iwashita M. Ishii M. Kurachi Y. Kawakami A. Kondo S. et al ( 2006 ). Spot pattern of leopard Danio is caused by mutation in the zebrafish connexin41.8 gene . EMBO Rep. 7 ( 9 ), 893 – 897 . 10.1038/sj.embor.7400757 CrossRef Google Scholar

Watanabe M. Iwashita M. Ishii M. Kurachi Y. Kawakami A. Kondo S. et al ( 2006 ). Spot pattern of leopard Danio is caused by mutation in the zebrafish connexin41.8 gene . EMBO Rep. 7 ( 9 ), 893 – 897 . 10.1038/sj.embor.7400757

- CrossRef

- Google Scholar

- 105 Watanabe M. Kondo S. ( 2012 ). Changing clothes easily: connexin41.8 regulates skin pattern variation . Pigment. Cell. Melanoma Res. 25 ( 3 ), 326 – 330 . 10.1111/j.1755-148X.2012.00984.x CrossRef Google Scholar

Watanabe M. Kondo S. ( 2012 ). Changing clothes easily: connexin41.8 regulates skin pattern variation . Pigment. Cell. Melanoma Res. 25 ( 3 ), 326 – 330 . 10.1111/j.1755-148X.2012.00984.x

- CrossRef

- Google Scholar

- 106 Werner S. Stückemann T. Beirán Amigo M. Rink J. C. Jülicher F. Friedrich B. M. ( 2015 ). Scaling and regeneration of self-organized patterns . Phys. Rev. Lett. 114 ( 13 ), 138101 . 10.1103/PhysRevLett.114.138101 CrossRef Google Scholar

Werner S. Stückemann T. Beirán Amigo M. Rink J. C. Jülicher F. Friedrich B. M. ( 2015 ). Scaling and regeneration of self-organized patterns . Phys. Rev. Lett. 114 ( 13 ), 138101 . 10.1103/PhysRevLett.114.138101

- CrossRef

- Google Scholar

- 107 Wolpert L. ( 1969 ). Positional information and the spatial pattern of cellular differentiation . J. Theor. Biol. 25 ( 1 ), 1 – 47 . 10.1016/s0022-5193(69)80016-0 CrossRef Google Scholar

Wolpert L. ( 1969 ). Positional information and the spatial pattern of cellular differentiation . J. Theor. Biol. 25 ( 1 ), 1 – 47 . 10.1016/s0022-5193(69)80016-0

- CrossRef

- Google Scholar

- 108 Zhang L. Kendrick C. Jülich D. Holley S. A. ( 2008 ). Cell cycle progression is required for zebrafish somite morphogenesis but not segmentation clock function . Dev. Camb. Engl. 135 ( 12 ), 2065 – 2070 . 10.1242/dev.022673 CrossRef Google Scholar

Zhang L. Kendrick C. Jülich D. Holley S. A. ( 2008 ). Cell cycle progression is required for zebrafish somite morphogenesis but not segmentation clock function . Dev. Camb. Engl. 135 ( 12 ), 2065 – 2070 . 10.1242/dev.022673

- CrossRef

- Google Scholar

## Summary

Keywords

regeneration , development , reaction-diffusion , model , simulation , robust morphogenesis , robust reaction-diffusion

Citation

Grodstein J, McMillen P and Levin M (2023) Closing the loop on morphogenesis: a mathematical model of morphogenesis by closed-loop reaction-diffusion . Front. Cell Dev. Biol. 11:1087650. doi: 10.3389/fcell.2023.1087650

Received

02 November 2022

Accepted

31 July 2023

Published

14 August 2023

Volume

11 - 2023

Edited by

Martín Eduardo Gutiérrez , Diego Portales University, Chile

Reviewed by

Himanshu Kaul , University of Leicester, United Kingdom

Bradly J. Alicea , Orthogonal Research and Education Laboratory, United States

Updates

Check for updates

Copyright

© 2023 Grodstein, McMillen and Levin.

This is an open-access article distributed under the terms of the Creative Commons Attribution License (CC BY) . The use, distribution or reproduction in other forums is permitted, provided the original author(s) and the copyright owner(s) are credited and that the original publication in this journal is cited, in accordance with accepted academic practice. No use, distribution or reproduction is permitted which does not comply with these terms.

*Correspondence: Michael Levin, michael.levin@tufts.edu

Disclaimer

All claims expressed in this article are solely those of the authors and do not necessarily represent those of their affiliated organizations, or those of the publisher, the editors and the reviewers. Any product that may be evaluated in this article or claim that may be made by its manufacturer is not guaranteed or endorsed by the publisher.

## Outline

## Figures

## Cite article

Copy to clipboard

Export citation file

- BibTex

- EndNote

- Reference Manager

- Simple Text file

## Share article

- Email

- WeChat

Share on WeChat

Scan with WeChat to share this article

## Article metrics

## Bibliography

- {{cite key="Pezzulo_and_Levin_2015" text="Pezzulo and Levin, 2015"}}
- {{cite key="Pezzulo_and_Levin_2016" text="Pezzulo and Levin, 2016"}}
- {{cite key="Harris_2018" text="Harris, 2018"}}
- {{cite key="Pezzulo_2020" text="Pezzulo, 2020"}}
- {{cite key="Cooke_1979" text="Cooke, 1979"}}
- {{cite key="Cooke_1981" text="Cooke, 1981"}}
- {{cite key="Fankhauser_1945a" text="Fankhauser, 1945a"}}
- {{cite key="Fankhauser_1945b" text="Fankhauser, 1945b"}}
- {{cite key="Alon_2019" text="Alon, 2019"}}
- {{cite key="Raspopovic_et_al__2014" text="Raspopovic et al., 2014"}}
- {{cite key="Green_and_Sharpe_2015" text="Green and Sharpe, 2015"}}
- {{cite key="Turing_1953" text="Turing, 1953"}}
- {{cite key="Gierer_and_Meinhardt_1972" text="Gierer and Meinhardt, 1972"}}
- {{cite key="Kondo_and_Miura_2010" text="Kondo and Miura, 2010"}}
- {{cite key="Marcon_and_Sharpe_2012" text="Marcon and Sharpe, 2012"}}
- {{cite key="Meinhardt_2012" text="Meinhardt, 2012"}}
- {{cite key="Painter_et_al__2021" text="Painter et al., 2021"}}
- {{cite key="Marcon_et_al__2016" text="Marcon et al., 2016"}}
- {{cite key="Landge_et_al__2020" text="Landge et al., 2020"}}
- {{cite key="Wolpert_1969" text="Wolpert, 1969"}}
- {{cite key="Lander_2007" text="Lander, 2007"}}
- {{cite key="Ben_Zvi_and_Barkai_2010" text="Ben-Zvi and Barkai, 2010"}}
- {{cite key="Ben_Zvi_et_al__2011" text="Ben-Zvi et al., 2011"}}
- {{cite key="Levin_1978" text="Levin, 1978"}}
- {{cite key="Fates_2013" text="Fates, 2013"}}
- {{cite key="Mordvintsev_et_al__2020" text="Mordvintsev et al., 2020"}}
- {{cite key="Garis_et_al__1993" text="Garis et al., 1993"}}
- {{cite key="Kaul_et_al__2023" text="Kaul et al., 2023"}}
- {{cite key="Letort_et_al__2019" text="Letort et al., 2019"}}
- {{cite key="Swat_et_al__2012" text="Swat et al., 2012"}}
- {{cite key="Pietak_and_Levin_2016" text="Pietak and Levin, 2016"}}
- {{cite key="Pietak_and_Levin_2017" text="Pietak and Levin, 2017"}}
- {{cite key="Talia_2018" text="Talia, 2018"}}
- {{cite key="Durston_et_al__2018" text="Durston et al., 2018"}}
- {{cite key="Cheng_and_Ferrell_2018" text="Cheng and Ferrell, 2018"}}
- {{cite key="Anderson_et_al__2017" text="Anderson et al., 2017"}}
- {{cite key="Gordon_and_Gordon_2019" text="Gordon and Gordon, 2019"}}
- {{cite key="Gordon_and_Stone_2021" text="Gordon and Stone, 2021"}}
- {{cite key="Chou_et_al__2022" text="Chou et al., 2022"}}
- {{cite key="Fujimori_et_al__2019" text="Fujimori et al., 2019"}}
- {{cite key="Singer_et_al__2019" text="Singer et al., 2019"}}
- {{cite key="Ford_et_al__2023" text="Ford et al., 2023"}}
- {{cite key="Aoki_et_al__2017" text="Aoki et al., 2017"}}
- {{cite key="Hino_et_al__2020" text="Hino et al., 2020"}}
- {{cite key="Busa_and_Nuccitelli_1985" text="Busa and Nuccitelli, 1985"}}
- {{cite key="Chang_and_Ferrell_2013" text="Chang and Ferrell, 2013"}}
- {{cite key="Jen_et_al__1999" text="Jen et al., 1999"}}
- {{cite key="Palmeirim_et_al__1997" text="Palmeirim et al., 1997"}}
- {{cite key="Soroldoni_et_al__2014" text="Soroldoni et al., 2014"}}
- {{cite key="Cooke_and_Zeeman_1976" text="Cooke and Zeeman, 1976"}}
- {{cite key="Tabin_and_Johnson_2001" text="Tabin and Johnson, 2001"}}
- {{cite key="Cotterell_et_al__2015" text="Cotterell et al., 2015"}}
- {{cite key="Zhang_et_al__2008" text="Zhang et al., 2008"}}
- {{cite key="Mara_et_al__2007" text="Mara et al., 2007"}}
- {{cite key="Lauschke_et_al__2013" text="Lauschke et al., 2013"}}
- {{cite key="Tsiairis_and_Aulehla_2016" text="Tsiairis and Aulehla, 2016"}}
- {{cite key="Hubaud_et_al__2017" text="Hubaud et al., 2017"}}
- {{cite key="Pourquie_2022" text="Pourquie, 2022"}}
- {{cite key="Sheth_et_al__2012" text="Sheth et al., 2012"}}
- {{cite key="McAdams_and_Arkin_1999" text="McAdams and Arkin, 1999"}}
- {{cite key="Holdsworth_and_Woods_2002" text="Holdsworth and Woods, 2002"}}
- {{cite key="Brown_and_Wolpert_1990" text="Brown and Wolpert, 1990"}}
- {{cite key="Vandenberg_and_Levin_2009" text="Vandenberg and Levin, 2009"}}
- {{cite key="Vandenberg_and_Levin_2010" text="Vandenberg and Levin, 2010"}}
- {{cite key="Naganathan_et_al__2016" text="Naganathan et al., 2016"}}
- {{cite key="Bard_and_Lauder_1974" text="Bard and Lauder, 1974"}}
- {{cite key="Werner_et_al__2015" text="Werner et al., 2015"}}
- {{cite key="Tewary_et_al__2017" text="Tewary et al., 2017"}}
- {{cite key="Chhabra_et_al__2019" text="Chhabra et al., 2019"}}
- {{cite key="Keener_and_Sneyd_2009" text="Keener and Sneyd, 2009"}}
- {{cite key="Kleber_and_Jin_2021" text="Kleber and Jin, 2021"}}
- {{cite key="Tripathi_2021" text="Tripathi, 2021"}}
- {{cite key="Iovine_et_al__2005" text="Iovine et al., 2005"}}
- {{cite key="Watanabe_et_al__2006" text="Watanabe et al., 2006"}}
- {{cite key="Watanabe_and_Kondo_2012" text="Watanabe and Kondo, 2012"}}
- {{cite key="Warmflash_et_al__2014" text="Warmflash et al., 2014"}}
- {{cite key="Simsek_and_Ozbudak_2022" text="Simsek and Ozbudak, 2022"}}
- {{cite key="Bianconi_et_al__2013" text="Bianconi et al., 2013"}}
- {{cite key="Petkova_et_al__2019" text="Petkova et al., 2019"}}
- {{cite key="Reddien_2018" text="Reddien, 2018"}}
- {{cite key="Bischof_et_al__2020" text="Bischof et al., 2020"}}
- {{cite key="Prindle_et_al__2015" text="Prindle et al., 2015"}}
- {{cite key="Vandenberg_et_al__2011" text="Vandenberg et al., 2011"}}
- {{cite key="Reddien_2021" text="Reddien, 2021"}}
- {{cite key="Friston_et_al__2015" text="Friston et al., 2015"}}
- {{cite key="Friston_2019" text="Friston, 2019"}}
- {{cite key="Vandenberg_et_al__2012" text="Vandenberg et al., 2012"}}
- {{cite key="Tiwary_et_al__2015" text="Tiwary et al., 2015"}}
- {{cite key="Velazquez_et_al__2018" text="Velazquez et al., 2018"}}
- {{cite key="Santorelli_et_al__2019" text="Santorelli et al., 2019"}}
- {{cite key="Silva_Dias_and_Lopez_Castillo_2022" text="Silva-Dias and Lopez-Castillo, 2022"}}
- {{cite key="Levin_2019" text="Levin, 2019"}}
- {{cite key="Levin_2022" text="Levin, 2022"}}
- {{cite key="Fields_and_Levin_2022" text="Fields and Levin, 2022"}}
- {{cite key="Lyon_2006" text="Lyon, 2006"}}
- {{cite key="Lyon_2015" text="Lyon, 2015"}}
- {{cite key="Sole_et_al__2016" text="Sole et al., 2016"}}
- {{cite key="Urrios_et_al__2016" text="Urrios et al., 2016"}}
- {{cite key="Macia_et_al__2017" text="Macia et al., 2017"}}
- {{cite key="Doursat_et_al__2013" text="Doursat et al., 2013"}}
- {{cite key="Doursat_and_Sanchez_2014" text="Doursat and Sanchez, 2014"}}
- {{cite key="Kamm_and_Bashir_2014" text="Kamm and Bashir, 2014"}}
- {{cite key="Kamm_et_al__2018" text="Kamm et al., 2018"}}
- {{cite key="Davies_and_Glykofrydis_2020" text="Davies and Glykofrydis, 2020"}}
- {{cite key="Glykofrydis_et_al__2021" text="Glykofrydis et al., 2021"}}
