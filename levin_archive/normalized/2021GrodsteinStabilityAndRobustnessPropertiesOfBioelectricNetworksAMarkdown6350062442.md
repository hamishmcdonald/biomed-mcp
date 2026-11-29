---
title: "Stability and robustness properties of bioelectric networks: A computational approach"
year: "2021"
doi: "10.1063/5.0062442"
source_format: "markdown"
source_path: "levin_archive\papers\2021GrodsteinStabilityAndRobustnessPropertiesOfBioelectricNetworks.md"
quality: "ok"
quality_reasons: ""
---

# Stability and robustness properties of bioelectric networks: A computational approach

Author to whom correspondence should be addressed: Michael.Levin@tufts.edu

Received 2021 Jul 5; Accepted 2021 Sep 7; Collection date 2021 Sep.

Published under an exclusive license by AIP Publishing.

## Abstract

Morphogenesis during development and regeneration requires cells to communicate and cooperate toward the construction of complex anatomical structures. One important set of mechanisms for coordinating growth and form occurs via developmental bioelectricity—the dynamics of cellular networks driving changes of resting membrane potential which interface with transcriptional and biomechanical downstream cascades. While many molecular details have been elucidated about the instructive processes mediated by ion channel-dependent signaling outside of the nervous system, future advances in regenerative medicine and bioengineering require the understanding of tissue, organ, or whole body-level properties. A key aspect of bioelectric networks is their robustness, which can drive correct, invariant patterning cues despite changing cell number and anatomical configuration of the underlying tissue network. Here, we computationally analyze the minimal models of bioelectric networks and use the example of the regenerating planarian flatworm, to reveal important system-level aspects of bioelectrically derived patterns. These analyses promote an understanding of the robustness of circuits controlling regeneration and suggest design properties that can be exploited for synthetic bioengineering.

## INTRODUCTION

A remarkable aspect of living systems is the ability to restore complex structure and function despite drastic perturbations {{cite key="Bely_and_Nyberg_2010" text="Bely and Nyberg, 2010"}} {{cite key="Maden_2018" text="Maden, 2018"}} and {{cite key="Stocum_and_Cameron_2011" text="Stocum and Cameron, 2011"}}. Unlike embryogenesis, which always begins in the same way, regeneration requires the organism to restore its morphology despite injury that can occur in different positions {{cite key="Harris_2018" text="Harris, 2018"}} {{cite key="Pezzulo_and_Levin_2016" text="Pezzulo and Levin, 2016"}}. Closely related are examples of dramatic remodeling, such as those occurring during metamorphosis {{cite key="Pinet_and_McLaughlin_2019" text="Pinet and McLaughlin, 2019"}}, which impart invariant anatomical endpoints on a diverse set of starting conditions Pinet et al. , 2019 {{cite key="Thompson_2021" text="Thompson, 2021"}} and Vandenberg et al. , 2012.

Alongside familiar biochemical gradients and gene-regulatory networks (GRNs), the coordination of cell activity toward specific functional anatomies is also guided by the information processed by bioelectric networks {{cite key="Bates_2015" text="Bates, 2015"}} {{cite key="Harris_2021" text="Harris, 2021"}} and {{cite key="Levin_2021" text="Levin, 2021"}}. All cells, not just neurons, produce resting potentials across their cell surface (V mem ) and communicate those potentials to neighboring cells via electric synapses known as gap junctions (GJs) Levin et al. , 2017 {{cite key="Levin_and_Martyniuk_2018" text="Levin and Martyniuk, 2018"}}. Because the channels and gap junctions can themselves be voltage-sensitive, this system enables complex transition rules and non-obvious dynamics, such as feedback loops, memory, pattern recognition, and computation Cervera et al. , 2018a 2018b 2019a 2019b 2020a {{cite key="Law_and_Levin_2015" text="Law and Levin, 2015"}} {{cite key="Manicka_and_Levin_2019" text="Manicka and Levin, 2019"}} and {{cite key="Pietak_and_Levin_2016" text="Pietak and Levin, 2016"}} 2017.

Endogenous voltage gradients have been implicated in the control of eye Pai et al. , 2012, wing Dahal et al. , 2017 George et al. , 2019, skin Jiang et al. , 2021, fin Daane et al. , 2018 Lanni et al. , 2019 and Perathoner et al. , 2014, brain Pai et al. , 2015a Pai et al. , 2015b, and craniofacial Adams et al. , 2016 Vandenberg et al. , 2011 development, inducing patterning modules during embryogenesis {{cite key="Levin_2021" text="Levin, 2021"}} Sullivan et al. , 2016 and regeneration Adams et al. , 2007 Tseng et al. , 2010. They also regulate the polarity of the anterior–posterior, left-right, and dorso-ventral axes Beane et al. , 2011 Levin et al. , 2002 and {{cite key="Stern_1982" text="Stern, 1982"}} as well as size determination of heads, wings, and tails in a range of model systems Belus et al. , 2018 Daane et al. , 2018 Lanni et al. , 2019 and Perathoner et al. , 2014. Bioelectric control mechanisms are highly conserved, being also implicated in stem cell biology Hinard et al. , 2008 Konig et al. , 2004 2006 Lobikin et al. , 2015 and Sundelacruz et al. , 2008 and cancer {{cite key="Chernet_and_Levin_2013" text="Chernet and Levin, 2013"}} {{cite key="Lang_and_Stournaras_2014" text="Lang and Stournaras, 2014"}} {{cite key="Levin_2021c" text="Levin, 2021c"}} and Prevarskaya et al. , 2018, and functioning in systems ranging from bacterial biofilm dynamics to human birth defects induced by channelopathies Martinez-Corral et al. , 2019 Prindle et al. , 2015 Srivastava et al. , 2021 and Yang et al. , 2020. In addition to their endogenous functions, they are beginning to be used in synthetic biology applications to build artificial bioelectric tissues with many biomedical and soft robotics applications Cheney et al. , 2014 McNamara et al. , 2016 2018 2019 2020.

An important direction in the biomedical applications of bioelectricity is the control of differentiation, in cell types, such as mesenchymal stem cells Pai et al. , 2016 Sundelacruz et al. , 2008 2013 2015 2019 and cardiomyocytes Lan et al. , 2014, and of wound healing Forrester et al. , 2007 Zhao et al. , 2006 2012 2020. Beyond simple cellular phenotypes, computational modeling has begun to enable the inference of ion channel stimulation strategies to repair complex phenotypes, such as cancer normalization Chernet et al. , 2014 {{cite key="Chernet_and_Levin_2014" text="Chernet and Levin, 2014"}} and Chernet et al. , 2016 and repair of brain defects due to genetic mutations Pai et al. , 2015b or teratogenic chemicals Pai et al. , 2018 2020. All of these strategies require an understanding of how the bioelectric circuit will respond to change. A key aspect of bioelectric networks' computations in morphogenesis is robustness and stability to perturbation of the tissue substrate. While these properties have been explored in chemical (e.g., reaction-diffusion) signaling modes {{cite key="Kondo_and_Miura_2010" text="Kondo and Miura, 2010"}} Landge et al. , 2020, they are only now beginning to be probed in bioelectric signaling {{cite key="Brodsky_2018" text="Brodsky, 2018"}} {{cite key="Brodsky_and_Levin_2018" text="Brodsky and Levin, 2018"}} and {{cite key="Pietak_and_Levin_2016" text="Pietak and Levin, 2016"}} 2017 2018. Here, we use the planarian regeneration model as a context in which to develop a new computational analysis and testable model of bioelectric circuit resilience.

Planaria are champions of regeneration, able to restore a perfect little worm from any fragment Lobo et al. , 2012 , Saló et al. , 2009 , and {{cite key="Sheiman_and_Kreshchenko_2015" text="Sheiman and Kreshchenko, 2015"}}. This is in effect a kind of homeostatic process in which growth and remodeling occur to implement a specific invariant anatomy and cease when that pattern is complete {{cite key="Owlarn_and_Bartscherer_2016" text="Owlarn and Bartscherer, 2016"}}. In order to do this, a piece of an adult worm has to contain the information describing the correct final state and implement it in a much smaller overall tissue context Beane et al. , 2013 Oviedo et al. , 2003 {{cite key="Pellettieri_2019" text="Pellettieri, 2019"}} and Thommen et al. , 2019. While recent work has made significant progress on the molecular networks necessary for the production of the required cell types from stem cells Fincher et al. , 2018 {{cite key="Owlarn_and_Bartscherer_2016" text="Owlarn and Bartscherer, 2016"}}, many questions still remain about the processes that allow tissue to determine the correct number, location, and size of structures like the head.

One crucial aspect is non-local signaling. A single bisecting cut results in cells on one side of the cut making a head, while cells on the other side of the cut make a tail Levin et al. , 2019. These cells have radically different morphogenetic fates and yet were direct neighbors before the bisection. Thus, anatomical fate cannot be determined purely from a local position of the regeneration blastemal—instead, cells need to coordinate with other components of the fragment to determine which direction is anterior, whether a head already exists, etc. Work over the last decade suggests that such communication is mediated by gap junctions {{cite key="Nogi_and_Levin_2005" text="Nogi and Levin, 2005"}} Oviedo et al. , 2010 as well as by ventral nerve cord (VNC) Pietak et al. , 2019. Moreover, the head–tail decisions are now known to involve a bioelectric circuit—a pattern of resting potentials that acts in the first few hours after the cut to determine anatomical layout of the resulting animal, including the production of normal worms, no-head worms, or bipolar 2-head heteromorphoses Beane et al. , 2011 Durant et al. , 2019 and Emmons-Bell et al. , 2019. While a number of models for this phenomenon have been suggested Cervera et al. , 2020b De et al. , 2016 {{cite key="Pietak_and_Levin_2017" text="Pietak and Levin, 2017"}} and Stuckemann et al. , 2017, important aspects of the data remain unexplained. How does the bioelectric circuit that determines head–tail identity re-scale to operate in fragments after amputation?

There are several candidates for the long-range signaling required to explain planaria axial regenerative scaling:

- • Reaction-diffusion {{cite key="Turing_1952" text="Turing, 1952"}}, where two morphogens (an activator and an inhibitor) both diffuse and react with each other, resulting in a wide range of potential patterns.

Reaction-diffusion {{cite key="Turing_1952" text="Turing, 1952"}}, where two morphogens (an activator and an inhibitor) both diffuse and react with each other, resulting in a wide range of potential patterns.

- • Electrodiffusion {{cite key="Pietak_and_Levin_2017" text="Pietak and Levin, 2017"}}, where a charged morphogen drifts to one end of an organism under the influence of an electric field and then diffuses back.

Electrodiffusion {{cite key="Pietak_and_Levin_2017" text="Pietak and Levin, 2017"}}, where a charged morphogen drifts to one end of an organism under the influence of an electric field and then diffuses back.

- • VNC transport Pietak et al. , 2019, where a morphogen moves from one end of the planarian ventral nerve cord (VNC) to the other via axonal transport and then diffuses back.

VNC transport Pietak et al. , 2019, where a morphogen moves from one end of the planarian ventral nerve cord (VNC) to the other via axonal transport and then diffuses back.

Whichever one or more of these is correct, it must operate robustly . For example, planaria can regrow from very small segments. Whichever physical system long-range signaling uses, it must operate equally well at both small and large body sizes. Pietak et al. have shown {{cite key="Pietak_and_Levin_2018" text="Pietak and Levin, 2018"}} Pietak et al. , 2019 that both electrodiffusion and VNC transport work on both large and small worm fragments.

The reaction-diffusion mechanism proposed by {{cite key="Turing_1952" text="Turing, 1952"}} successfully explains many aspects of morphogenesis in various organisms e.g., {{cite key="Pietak_and_Levin_2018" text="Pietak and Levin, 2018"}} {{cite key="Raspopovic_et_al__2014" text="Raspopovic et al., 2014"}}. However, the patterning outcomes of reaction-diffusion mechanisms are strongly dependent on system size; as such, they are unlikely to produce consistent results across the wide range of planarian-fragment sizes that can regenerate {{cite key="Pietak_and_Levin_2018" text="Pietak and Levin, 2018"}}. Fortunately, Werner et al. 2015 described an extension of reaction-diffusion that does scale. All three potential mechanisms can thus be made to work for both small and large fragments. However, while robustness across the size of worm fragments is necessary, it is not sufficient.

The evolutionary mandate for biological processes to be robust is not limited to robustness across organism size. Arkin {{cite key="McAdams_and_Arkin_1999" text="McAdams and Arkin, 1999"}} summarized arguments that robustness at the molecular level, while necessary, is difficult to achieve. Many protein species have only tens to a few hundred molecules per cell. If a parent cell has only, e.g., 50 molecules, mitosis will statistically result in 6% of the daughters receiving 18 or fewer molecules rather than the expected 25. Thus, protein count alone may not always be a robust means of storing morphological state. Furthermore {{cite key="McAdams_and_Arkin_1999" text="McAdams and Arkin, 1999"}}, reaction rates are not only stochastic due to the low number of DNA and RNA molecules, but as always are highly temperature dependent.

Morphogenesis (to say nothing of the many other biological processes involved in life) is nonetheless typically quite robust. Alon 2019 , Chap. 7–12 details numerous mechanisms that have evolved to overcome these issues. Among them are the use of exact adaptation in bacterial chemotaxis {{cite key="Alon_2019" text="Alon, 2019"}} , Chap. 9 {{cite key="Barkai_and_Leibler_1997" text="Barkai and Leibler, 1997"}} and the use of self-enhanced morphogen degradation for robust morphogen-concentration detection {{cite key="Alon_2019" text="Alon, 2019"}} , Chap. 12 Eldar et al. , 2002.

Thus, the question: can electrodiffusion, VNC transport and reaction–diffusion be robust across parameter drift? We focus on electrodiffusion, and try to determine whether it can be robust enough to be a feasible candidate for planarian long-range signaling. Can it work reliably even as its parameters naturally drift? What requirements must its parameters satisfy, and can a single set of parameters work correctly as a small planarian fragment regrows?

## RESULTS

### Overview of the electrodiffusion hypothesis and our model of it

Pietak {{cite key="Pietak_and_Levin_2017" text="Pietak and Levin, 2017"}} 2018 has described the electrodiffusion hypothesis in detail. We summarize it briefly here and explain the important parameters that we will explore for robustness.

At the heart of the model is a charged morphogen M . We will assume for simplicity that M always has a negative charge; positive would work equally well if the appropriate pathways were altered. Planaria are typically hyperpolarized (i.e., quite negative V mem ) at their tail and depolarized (i.e., less negative or slightly positive V mem ) at their head Beane et al. , 2011 Durant et al. , 2017. The resulting head-to-tail electrical field creates an electrical force on the morphogen, thus creating a drift flux that moves M toward the head. With concentrations higher at the head, diffusion then tends to move M back toward the tail. At some point, the drift and diffusion fluxes balance, resulting in a steady-state profile with [ M ] (the concentration of M) gradually rising as we get closer to the planarian head.

The balance of drift and diffusion is quite like the standard formulation of a cell voltage in the Nernst equation Nelson et al. , 2004 , Chap. 4. We make the situation more complex by assuming long-range communication through gap junctions (GJs), with most cells directly connected to their nearest neighbor(s). We follow the assumption that the cells have very small electric fields and thus nearly constant [ M ] within any single cell, with gradients of [ M ] occurring at the GJs {{cite key="Pietak_and_Levin_2016" text="Pietak and Levin, 2016"}}.

While this describes how an existing electrical field can create a morphogen profile, it does not explain the formation and expansion of an electrical field as a small fragment regrows. A small worm fragment would naturally have a small head-to-tail voltage difference Δ V mem , producing a small head-to-tail gradient of [ M ], but how does this become a much larger Δ V mem as the fragment regenerates?

One answer is that the electrodiffusion hypothesis adds positive feedback. For example, ligand-sensitive sodium ion channels at the head (tail) might increase (decrease) their conductance at higher [ M ]. Since Na has a positive V Nernst , this would Nelson et al. , 2004 , Chap. 11 result in increasing(decreasing) V mem at the head(tail). This cycle would then ideally cascade upon itself, amplifying the original small gradient.

The basic electrodiffusion hypothesis may have various forms. It may work with other ion channels in addition to (or instead of) Na. It may add a gene-regulatory network (GRN); e.g., M may be a transcription factor or ligand that triggers a pathway that eventually (rather than directly) gates an ion channel.

The version that we use in this paper has [ M ] directly gating K channels. M inhibits these channels, thus creating overall positive feedback. Specifically, with the head depolarized, the resulting voltage difference creates a concentration gradient with higher [ M ] near the head. This closes K ion channels at the head, which (since K has a negative V Nernst ) further depolarizes the head cells.

The worm parameters in our model are as follows:

- • num_cells : the number of cells in the worm from head to tail.

num_cells : the number of cells in the worm from head to tail.

- • k M and N : the model parameters for the ligand concentration [ M ] to inhibit a K ion channel in the standard Hill model 1 1 + M k M N .

k M and N : the model parameters for the ligand concentration [ M ] to inhibit a K ion channel in the standard Hill model 1 1 + M k M N .

- • GJ scale : we assume that every two adjacent cells are connected by a GJ. This parameter gives the cross-sectional area of that GJ. It is a unitless scale factor, relative to a typical area. In our simple model, the GJs are ungated.

GJ scale : we assume that every two adjacent cells are connected by a GJ. This parameter gives the cross-sectional area of that GJ. It is a unitless scale factor, relative to a typical area. In our simple model, the GJs are ungated.

- • Z M : the valence of the morphogen ion M . As noted, we assume M to be negatively charged for simplicity.

Z M : the valence of the morphogen ion M . As noted, we assume M to be negatively charged for simplicity.

- • τ gd : we assume that the morphogen M decays with a rate proportional to its concentration. For simplicity, we assume that M is created at a constant rate in each cell; thus d M d t = k Gen + k Dec M . This leads to an exponential decay to the steady-state value M S S = k Gen k Dec , with the time constant k Dec . We denote this generation-decay time constant as τ gd (and note that it is simply equal to k Dec ).

τ gd : we assume that the morphogen M decays with a rate proportional to its concentration. For simplicity, we assume that M is created at a constant rate in each cell; thus d M d t = k Gen + k Dec M . This leads to an exponential decay to the steady-state value M S S = k Gen k Dec , with the time constant k Dec . We denote this generation-decay time constant as τ gd (and note that it is simply equal to k Dec ).

Each cell has its own positive-feedback system. If the cells were isolated (without GJs), then each single cell could maintain its own V mem , independent of all other cells, and swing to either fully hyperpolarized or depolarized. However, the GJs form low-resistance paths connecting cells, forcing the neighboring cells to have nearly the same V mem . As we make GJ scale larger, different cells have their V mem forced closer together and the V mem gradient across the worm thus shrinks.

Figure 1 shows the shape and magnitude of a worm's V mem pattern as we sweep GJ scale higher. Focus on the right side of the graph, from roughly GJ scale = 10 and higher, labeled as HT. We see that as GJ scale rises, the resultant Δ V mem (i.e., the difference between the highest and lowest value of V mem anywhere in the worm) falls. The rightmost graph point shows Δ V mem finally collapsing to near 0 as the worm short-circuits when GJ scale approaches 70.

#### FIG. 1.

The effect of GJ scale on Δ V mem . The x axis represents GJ scale (i.e., the density of GJs relative to an arbitrary reference); the y axis is Δ V mem (the difference between the highest and lowest V mem anywhere in the worm). Each portion of the graph is also labeled with the worm's overall pattern of heads and tails, as read from the peaks and valleys of V mem distribution across the worm. The right side of the graph shows Δ V mem forced to near zero when GJs are too dense. As we move to the left, the lessening GJ conductivity allows the formation of more and more voltage islands and allows V mem to swing high and low more and more times (where, e.g., HTH would represent a V mem peak at each end with a valley in the middle).

This is in accordance with basic circuit theory. As described by Pietak and Levin {{cite key="Pietak_and_Levin_2016" text="Pietak and Levin, 2016"}}, there is very little voltage drop across any cell; the voltage drop is largely across the GJs. Larger values of GJ scale imply lower GJ resistance; Ohm's Law says that V = IR {{cite key="Nilsson_and_Riedel_2019" text="Nilsson and Riedel, 2019"}}, and a lower R thus implies a lower voltage drop V across each GJ and across the worm as a whole.

### If GJs are not conductive enough, then local islands replace global communication

Again, each cell has its own local positive-feedback system. If all cells were isolated ( GJ scale = 0), each cell could independently arrive at its own decision to be a head or tail (i.e., a V mem peak or valley). We could then see V mem patterns representative of, e.g., HTHTHTHT rather than forming one head and one tail. In fact, external drugs, such as octanol, which block GJs and thus increase GJ resistance, can cause exactly this effect.

See Fig. 1 again. This time, focus on the portion of the graph to the left of GJ scale = 10. We see the worm transitioning from a WT worm (i.e., HT) to two-headed (i.e., HTH) as GJ scale < 10. We further see a transition from HTH to HTHTH at roughly GJ scale = 2.7. As GJ scale gets lower and lower (i.e., as GJ density drops), we have more and more voltage islands, allowing more and more switches between hyperpolarized and depolarized V mem .

Again, this is in accordance with basic circuit theory. A high enough GJ resistance allows almost every cell to operate independently and to be its own voltage island. A somewhat lower GJ resistance lowers the possible Δ V mem between adjacent cells enough that only a few head-to-tail swings are possible over the worm's length. A still lower GJ resistance encourages proper gradients, with only one head and one tail. Still lower, as noted above, short-circuits the worm.

GJ scale must be large enough to prevent island formation and small enough to avoid short-circuiting Δ V mem , thus leaving only a range of robust values, but how wide is this range, and does it vary as the worm increases in length during regeneration?

Figure 2 shows that as the worm grows, GJ scale must become correspondingly larger. Intuitively, a larger worm has more physical distance between head and tail, but robust electrical communication over longer distances requires “thicker” wires, which essentially means that GJ scale must get larger so as to keep a low-resistance communication path as the worm grows.

#### FIG. 2.

Acceptable values of GJ scale for different worm sizes. As a worm grows, the distance from head to tail grows; maintaining global communication thus requires high GJ density. The upper (orange) curve is the upper limit on GJ density for a worm of a given size before Δ V mem collapses. The lower (blue) curve is the lowest GJ density before multiple islands form, allowing a HTH worm to be stable.

### Electrodiffusion can only create a gradient if loop gain is greater than unity

For a small worm fragment to regenerate, its initial small head-to-tail gradient of [ M ] must expand. In principle, regrowing a full worm from a small fragment sounds easy:

- 1. A fully grown worm may have, e.g., [ M ] = 0.1 at the tail and 1.9 at the head. Our small worm segment taken from the middle of the worm may have, e.g., [ M ] = 0.9 at its rear-facing end and [ M ] = 1.0 at its forward-facing end. We then define its Δ[ M ] = 1.0 − 0.9 = 0.1.

A fully grown worm may have, e.g., [ M ] = 0.1 at the tail and 1.9 at the head. Our small worm segment taken from the middle of the worm may have, e.g., [ M ] = 0.9 at its rear-facing end and [ M ] = 1.0 at its forward-facing end. We then define its Δ[ M ] = 1.0 − 0.9 = 0.1.

- 2. The slightly higher [ M ] in front, working through the Hill model of the K + ion channel, then leads to lower turn-on of K + channels at the front than at the rear of the worm.

The slightly higher [ M ] in front, working through the Hill model of the K + ion channel, then leads to lower turn-on of K + channels at the front than at the rear of the worm.

- 3. Since V Nernst of K + < 0, this results in V mem being more positive at the front than at the rear of the worm. We define Δ V mem as the maximal difference between the V mem of the cell with the highest V mem and the cell with the lowest V mem (which, in a WT worm, is typically between the head and tail cells).

Since V Nernst of K + < 0, this results in V mem being more positive at the front than at the rear of the worm. We define Δ V mem as the maximal difference between the V mem of the cell with the highest V mem and the cell with the lowest V mem (which, in a WT worm, is typically between the head and tail cells).

- 4. The Δ V mem attracts more M to the front, and the cycle loops back to step 2, quickly resulting in Δ V mem becoming large.

The Δ V mem attracts more M to the front, and the cycle loops back to step 2, quickly resulting in Δ V mem becoming large.

Simple as this sounds, it does not always work. Simulations show that some parameter choices instead result in the initial small gradient quickly collapsing to near zero. Why do some parameter sets succeed better than others at regenerating a full gradient?

A simple concept called loop gain largely explains these results. Assume we start with an initial head-to-tail concentration gradient Δ[ M ] 0 . The combination of electrodiffusion and ion-channel gain (steps 2–4) results in a new gradient Δ[ M ] 1 . We define the ratio L ≡ Δ M 1 Δ M 0 as the loop gain .

Intuitively, parameter choices that result in L > 1 allow small initial gradient differences to expand and eventually become large, while L < 1 means that any initial gradient difference contracts. Thus, loop gain is an excellent predictor of regenerative ability.

Which of our model parameters determines loop gain? Two of them have the most effect. First, large values of N (i.e., high Hill-model cooperativity) increase gain ( Fig. 3 ). An existing Δ[ M ] 0 , working through a large N , creates a larger difference in ion-channel turn-on at the head vs tail, which then causes a larger Δ V mem 1 ; i.e., step 2 above has higher gain.

#### FIG. 3.

Hill-model inhibition scale vs input ligand concentration. Gain (i.e., the slope of the curve) is reasonably uniform for the N = 1 curve (no cooperativily). For N = 8, gain is quite high at the knee of the curve (in this figure, at [ ion ] = 10), but extremely low as we move further away from there. A worm built with N = 8 would thus only reestablish a gradient for worm fragments from near the worm's center.

Second, high Z M (the valence of our morphogen ion) also increases the loop gain. An existing Δ V mem 0 creates an electric field that segregates our charged morphogen M ; the field exerts a force on M that is directly proportional to Z M Nelson et al. , 2004, amplifying step 4.

Table I collects results from the simulation of over 1700 worms with various parameter sets. The worms had a Hill-model N of either 2, 5, or 8; and Z M of −1, −2, −3, or −4. The number in each cell of Table I shows the number of worms with that parameter pair that succeeded in maintaining a gradient (i.e., for that N and Z M value, the number of working combinations of parameters other than N and Z M ). The results show that gain—be it from a large N or from a large Z M —was the key factor in maintaining a gradient.

#### TABLE I.

Number of parameter choices that maintain an existing gradient vs N, Z M .

Hill-model gain does not come for free. Increasing the Hill-model N increases gain at the knee of the curve, but diminishes gain elsewhere. In Fig. 3 , the red N = 8 curve is very steep (i.e., high gain) at a ligand concentration near its k M , but quite flat (low gain) elsewhere. The Y axis of Fig. 3 is Hill-model gain, which in our model is equal to the fraction of K + gates that are on. With N = 8, any values of [ M ] that are less than 5 or greater than 20 have close to zero gain, since nearly all ion channels are already on (for [ M ] < 5) or off (for [ M ] > 20).

If, for example, an entire whole worm's [ M ] ranged from 0.1 at the tail to 1.9 at the head, then if we cut it into nine fragments the rearmost fragment would have [ M ] ranging from 0.1 to 0.3, the frontmost fragment from 1.7 to 1.9, and the middle fragment from 0.9 to 1.1. If, for example, the model had k M = 1, then with N = 8 the middle fragment would have 1 1 + . 9 1.0 8 ≈ 70 % of K + channels on at its rear, and 1 1 + 1.1 1.0 8 ≈ 32 % on at its front. This large difference would likely amplify itself quickly.

However, the rearmost fragment would have 1 1 + . 1 1.0 8 ≈ 99.999999 % of K + channels on at its rear, and 1 1 + . 3 1.0 8 ≈ 99.993 % on at its front. This would quickly shrink any existing Δ V mem .

So worms with high N do a very good job of regrowing segments whose range of [ M ] spans their k M , but a bad job of regrowing other segments. The best worms at regrowing equally well from all segments are those with low cooperativity (i.e., low N ); their nearly flat response means that they do not have any glaring areas of low gain.

To show this, we have modified our planaria model from Table I so that, in addition to checking whether a planarian can sustain an initial entire gradient from [M] = 0 at the tail to [M] = 2 at the head, it also checks regeneration of 20 fragments. For example, a tail fragment would have its [M] range from 0 to 0.1; a mid-body fragment would have [M] range from 0.9 to 1.0. Table II shows the number of worm-parameter choices that result not only in the worm maintaining an initial full gradient, but also regeneration from all of its 20 fragments.

#### TABLE II.

Number of parameter choices producing robust fragment regrowth vs N.

We see that while increased Hill-model cooperativity was quite effective at maintaining a full [M] = 0–2 gradient ( Table I ), it is quite ineffective at regrowing small fragments robustly. Note, though, that the N = 8 column is not populated by all zeros—there are some parameter choices that seemingly make N = 8 robust. But how? By taking advantage of dynamics.

Loop gain is a static concept. However, the differential equations of electrodiffusion physics involve time. Our electrodiffusion model has two important time constants. First, τ spread , driven by drift and diffusion velocities, describes how quickly M can move along the worm and create a gradient.

Step 4 of our loop-gain sequence above describes how the head-to-tail Δ V mem attracts more M to the front, creating a new [ M ] profile. If the Δ V mem remains fixed long enough, electrodiffusion will eventually reach its new resulting [ M ] profile. τ spread describes how quickly that process occurs.

Second, the generation/decay process has a time constant τ gd for how quickly the morphogen M reaches a steady-state [ M ] ss where generation and decay balance. Molecules do not last forever; they are sooner or later transformed via chemical reactions or other degradation. As noted above, we assume that M is created at a constant rate k Gen moles/second in each cell and decays with rate τ gd [ M ] mole/second; thus d M d t = k Gen + τ G D M . This leads to an exponential decay to the steady-state value M S S = k G k Dec , with the time constant τ gd .

### If generation and decay are too fast, they overwhelm electrodiffusion

If τ gd ≪ τ spread , then generation and decay will bring every cell to the steady-state [ M ] ss much faster than electrodiffusion can redistribute M . In this case, all cells are forced by generation/decay to the same [ M ] ss , any existing gradient collapses and electrodiffusion fails.

Even if loop gain is greater than unity—and statically electrodiffusion should be successful—the dynamics will not work. Generation and decay remove any gradient faster than electrodiffusion can amplify it.

Table III shows the number of worm-parameter choices that resulted in the creation of a gradient for various values of τ gd . At τ gd = 1 (the fastest generation and decay rate), no gradient can be maintained, no matter what the other parameters are or how much loop gain is present. At τ gd = 10 (i.e., still quite fast), a small number of parameter sets can now regrow a worm—mostly those with slightly higher values of GJ scale , allowing diffusion and drift currents to pass through the worm more quickly.

#### TABLE III.

Number of parameter choices producing robust fragment regrowth vs τ gd .

If τ spread ≪ τ gd , then generation and decay happen too slowly to substantially affect the establishment of a gradient. Our static loop-gain analysis, which ignored generation and decay, roughly made this assumption. Again, it concluded that for large Hill-model N , a worm fragment will only regrow a large gradient if the small fragment's initial range of [ M ] spans k M .

However, we noted that the N = 8 column of Table II did have two successful parameter sets. In fact, they are due to the “Goldilocks” case of τ gd ≈ τ spread —i.e., the two time constants matching each other “just right.” Specifically, generation and decay pull all cells to [ M ] ss at roughly the same rate as electrodiffusion spreads M . In this case, head, tail, and belly slice all regenerate identically well; the beauty of two processes works in synchrony. It does not matter how big either time constant is, but only that they are roughly equal.

Figure 4 shows [ M ] varying over time during regrowth of worm fragments from near the tail [ Fig. 4(a) ] and head [ Fig. 4(b) ]. Both graphs represent the same parameter set that has τ gd ≈ τ spread . The tail fragment starts with all cells having very low [ M ] but still having a gradient; Δ[ M ] is small but nonzero. The generation/decay process naturally follows an exponential-decay trend toward [ M ] ss (which is 1.0 in this example). The low initial [ M ] is far from the knee of the Hill-model curve, resulting in an initially low loop gain. However, before Δ[ M ] can fully collapse, generation/decay takes the fragment close enough to the knee that loop gain grows above 1. At that point, Δ[ M ] explodes to a large-scale gradient.

#### FIG. 4.

Regrowing a morphogen gradient with τ gd ≈ τ spread . This shows the rate of generation/decay being well balanced with that of electrodiffusion. The graph shows [ M ] vs time; each of the five worm cells is a separate curve in the graph. (a) A fragment from near the tail of a 5-cell worm has all 5 cells starting with very low [ M ]. Generation/decay raises them all toward [ M ] ss (which is 1.0 in this example). As all cells rise toward [ M ] ss , they barely maintain their very small Δ[ M ]. As they all approach [ M ] = k M (0.8 in this example; the knee of the Hill model), the loop gain rises sharply and a substantial gradient quickly forms. (b) Exactly like (a), but now a fragment from near the head of a 5-cell worm; it starts with all cells having a high [ M ] (but with a small Δ[ M ] still existing). As generation/decay lowers them all toward [ M ] ss , they eventually approach the knee of the Hill-model curve and generate a substantial gradient. If generation/decay is too slow, this process does not occur in time to affect cellular differentiation. If generation/decay is too fast, the small initial Δ[ M ] collapses before we reach the knee.

Figure 4(b) shows a similar process, but for a fragment from near the head of the worm. This time, the cells start with a high initial [ M ]. They slowly decay toward [ M ] ss ; again, when concentrations approach the knee of the Hill-model curve, the loop gain climbs over 1 and we explosively generate a gradient.

This serendipitous process can only occur if generation/decay is not too slow (which would prevent the fragment from reaching the knee of the curve before the low loop gain collapsed the initial gradient) and not too fast (in which case the cells would be quickly forced to [ M ] ss ). Can such a process work robustly when real-world generation rates can vary widely?

To test this, we altered our simulations again. We started as before, simulating a wide range of parameter choices on 5-cell worms, and defining a successful parameter set as one that successfully regenerated at least 18 of 20 fragments. For each such parameter set, we then tried varying GJ scale and τ gd over wider and wider ranges until the worm was no longer successful. Table IV shows the results, ordered by the acceptable range of τ gd :

#### TABLE IV.

Robustness to variation in GJ scale and τ gd .

The widest range of τ gd (i.e., the most robust worm) occurs when we achieve our gain at N = 2, as expected. The first (and in fact only) worm that successfully regenerates at N = 8 does so for only a very narrow range of GJ scale and τ gd ; it is not robust to parameter variation.

## DISCUSSION AND CONCLUSIONS

We have demonstrated that, within the predictions of our model, electrodiffusion can indeed be robust—but only for certain classes of parameter sets. Specifically, we must have sufficient loop gain, but we cannot achieve it with high Hill-model cooperativity. When we made the Hill-model N too high, we found that while a full worm could maintain a gradient easily, small fragments did not regenerate robustly. In other words, regeneration was not robust for all 20 fragment locations across worm sizes from 5 to 100 cells.

On the other hand, creating loop gain by combining a low or moderate cooperativity with a higher-valence morphogen worked quite well across the range of fragment locations and worm sizes. We did not need an extremely high valence; −2 or −3 worked well enough.

The morphogen is not only constrained with respect to valence, but also to physical size—since we are proposing that it pass through GJs, it must be small enough to do so. Furthermore, while GJs are selective to the size and valence of molecules passing through them, this selectivity can be quite complex {{cite key="Harris_2007" text="Harris, 2007"}}; all of which constrains the choice of acceptable morphogens. Suitable candidates have been implicated in other systems including calcium, other ions, serotonin, and other small signaling molecules Esser et al. , 2006 Fukumoto et al. , 2005 Harks et al. , 2003 Krysko et al. , 2005 Schumacher et al. , 2012 and {{cite key="Zhang_and_Levin_2009" text="Zhang and Levin, 2009"}}.

We found that while in principle a high cooperativity could be made to work by matching time constants to each other (τ gd ≈ τ spread ), this could not be done robustly. Generation rates, in particular, are quite physically variable, and we found that making high cooperativity work across a range of fragment locations unfortunately requires unrealistically tight parameter tolerances.

We showed that robustness across fragment sizes required an allometric change in GJ scale across worm size. Is this reasonable? While experimental testing of GJ density variation is not technically feasible, allometric scaling across a wide range of biological parameters has, of course, been long accepted {{cite key="Schmidt_Nielsen_1984" text="Schmidt-Nielsen, 1984"}}.

Similar arguments to ours have been made for the atrioventricular (AV) node in the mammalian heart. The AV node consists of a large number of independent bioelectrical oscillator cells. Each cell would intrinsically oscillate at its own frequency; however, they interconnect to each other via GJs and hence all entrain to a single frequency, which ultimately determines the mammalian heart rate. Keener {{cite key="Keener_and_Sneyd_2009" text="Keener and Sneyd, 2009"}} , Vol. 2 argues that too much GJ conduction prevents oscillations (much as we have shown that a high GJ scale short-circuits worms), and also that not enough GJ conduction prevents entrainment (resulting in many uncoupled oscillators).

Cardiac GJs have a very short half-life Falk et al. , 2014; clearly there must be a mechanism to regulate the cardiac GJ scale . However, we are not aware of any efforts to measure whether cardiac GJ density varies with organism size.

We have not, of course, explored all possible models of planarian electrodiffusion. One might easily consider using a GRN to insert gain stages (i.e., buffers and/or inverters) between the morphogen and the K + ion channels. However, it seems unlikely that this would have any substantial effect. Step 2 of our loop-gain discussion was that the slightly higher [ M ] in front, working through the Hill model of the K + ion channel, leads to the lower turn-on of K + channels at the front than at the rear of the worm. No matter what GRN we use, it must still map from the existing [ M ] gradient to the fraction of K + channels that are open, and that fraction must be between 0 and 1. Thus, just as we saw with high cooperativity, adding gain for some fragment locations must necessarily subtract gain for others.

On the other hand, it seems reasonable that altering our model, e.g., by using, Na + channels in addition to K + channels, would be quite effective. It essentially adds more gain to loop-gain's step 3; with roughly twice the number of ion channels in play, a given [ M ] gradient can result in a substantially higher Δ V mem , resulting in higher loop gain.

In summary, we have found that it is possible to implement electrodiffusion robustly, and that the most effective way to do so is by using a higher-valence morphogen combined with allometric scaling of GJ density.

These results make several predictions for experimental verification. First, with respect to planaria:

- • Our morphogen will likely be a molecule with valence higher than 1. A good candidate could be serotonin, with a +2 valence and which is a morphogen in other electrically controlled systems. Indeed, serotonin has already been found to be an electrophoretically redistributed morphogen in other patterning systems, such as frog and chick embryos Adams et al. , 2006 Blackiston et al. , 2015 Esser et al. , 2006 and Fukumoto et al. , 2005.

Our morphogen will likely be a molecule with valence higher than 1. A good candidate could be serotonin, with a +2 valence and which is a morphogen in other electrically controlled systems. Indeed, serotonin has already been found to be an electrophoretically redistributed morphogen in other patterning systems, such as frog and chick embryos Adams et al. , 2006 Blackiston et al. , 2015 Esser et al. , 2006 and Fukumoto et al. , 2005.

- • GJ density will scale allometrically with worm length.

GJ density will scale allometrically with worm length.

- • Reactions involved with ligand-controlled ion channels will have a low cooperativity.

Reactions involved with ligand-controlled ion channels will have a low cooperativity.

Second, beyond the understanding of existing model systems, our model makes suggestions for the design of synthetic morphology. Recent work in organoids and computer-designed organisms Kriegman et al. , 2020 Levin and Martinez {{cite key="Arias_2019" text="Arias, 2019"}} offers the opportunity to use the knowledge of signaling dynamics to implement regenerative, self-patterning capacities in bioengineered systems by taking advantage of bioelectric circuits.

We should also note the limitations of our work. First, showing that electrodiffusion can be robust is not the same as providing direct experimental evidence that electrodiffusion is used in planaria. As mentioned above, axonal transport Pietak et al. , 2019 and reaction-diffusion {{cite key="Turing_1953" text="Turing, 1953"}} are also viable candidates for creating an anterior–posterior morphogen gradient, as are combinations of all three types of mechanisms.

Furthermore, we live in a three-dimensional world and thus need morphogen gradients along multiple axes; it is completely plausible that different mechanisms are used to produce different gradients, with a global mechanism needed to coordinate them that is still not understood. No matter which method creates the initial head-to-tail morphogen gradients, GRNs will be required to create the proteins needed for physical cell development, and in doing so are likely to create their own local morphogen gradients {{cite key="Reddien_2018" text="Reddien, 2018"}}, all of which must work together in as-yet-poorly understood ways.

Finally, planaria are the champions of regeneration; while it seems reasonable to expect many aspects of regeneration to be conserved across other organisms {{cite key="Bely_and_Nyberg_2010" text="Bely and Nyberg, 2010"}} {{cite key="Maden_2018" text="Maden, 2018"}}, the details may not be. In particular, bioelectric signaling has now been implicated in numerous model systems including plants, zebrafish, frog, mouse, and human reviewed in {{cite key="Bates_2015" text="Bates, 2015"}} {{cite key="Harris_2021" text="Harris, 2021"}} and {{cite key="Levin_2021" text="Levin, 2021"}}, but many specifics remain to be worked out with respect to how the bioelectric circuits function in different patterning contexts across taxa.

In silico evolutionary algorithms have been Kriegman et al. , 2020 used to design synthetic organisms called “Xenobots” that exhibit locomotion. The researchers found that the designs predicted by computer simulation to move quickly only performed well in vivo when they incorporated robustness into their evolutionary fitness function. We predict that in order to build an Xenobot-like organism that uses electrodiffusion for global communication, one would have to use a robust parameter set similar to ours. It should be possible to build such an organism using ligand-controlled ion channels and GJs; the ion channels could be directly controlled by a morphogen (e.g., serotonin) Wu et al. , 2015 or via an intermediate GRN. We would need a mechanism of controlling the ion-channel and GJ densities.

Experimental technique cannot currently measure GJ density. However, one could still support our prediction of allometric GJ scaling with in silico simulation of the human heart. It would seem that cardiac sinoatrial cells would require similar allometric GJ scaling in order for them to entrain each other and produce a single coherent heartbeat. Since human-heart ion-channel and GJ models are more detailed than their planarian equivalents, that would arguably be a better proof of concept than our simulations.

While we arrived at robust planarian parameter sets by using large-scale simulations of myriad parameter choices, the robustness (like all biological traits) is an evolved property. It would thus be useful to show that an evolutionary algorithm with a suitable fitness function (e.g., one that gives points for robustness) could evolve to produce results similar to those we found.

We have focused on electrodiffusion and ignored the axonal-transport hypothesis. However, if axonal transport is to be a viable hypothesis, it too must be robust. While Pietak 2019 argued that axonal transport itself is robust, they did not show that their proposed GRN is equally robust. Future work should evaluate that.

## DATA AVAILABILITY

The data that support the findings of this study are openly available in Gitlab at https://gitlab.com/grodstein/bitsey Grodstein , 2018.

## References

- 1. Adams,
D. S.
,
Robinson,
K. R.
,
Fukumoto,
T.
,
Yuan,
S.
,
Albertson,
R. C.
,
Yelick,
P.
,
Kuo,
L.
,
McSweeney,
M.
, and
Levin,
M.
, “
Early, H + -V-ATPase-dependent proton flux is necessary for consistent left-right patterning of non-mammalian vertebrates,” Development
133, 1657–1671 2006. 10.1242/dev.02341 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 2. Adams,
D. S.
,
Masi,
A.
, and
Levin,
M.
, “
H + pump-dependent changes in membrane voltage are an early mechanism necessary and sufficient to induce Xenopus tail regeneration,” Development
134, 1323–1335 2007. 10.1242/dev.02812 [ DOI ] [ PubMed ] [ Google Scholar ]

- 3. Adams,
D. S.
,
Uzel,
S. G.
,
Akagi,
J.
,
Wlodkowic,
D.
,
Andreeva,
V.
,
Yelick,
P. C.
,
Devitt-Lee,
A.
,
Pare,
J. F.
, and
Levin,
M.
, “
Bioelectric signalling via potassium channels: A mechanism for craniofacial dysmorphogenesis in KCNJ2-associated Andersen–Tawil syndrome,” J. Physiol.
594, 3245–3270 2016. 10.1113/JP271930 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 4. Alon,
U.
, An Introduction to Systems Biology: Design Principles of Biological Circuits , 2nd ed. CRC Press,
Boca Raton, {{cite key="FL_2019" text="FL, 2019"}}. [ Google Scholar ]

- 5. Barkai,
N.
, and
Leibler,
S.
, “
Robustness in simple biochemical networks,” Nature
387, 913–917 1997. 10.1038/43199 [ DOI ] [ PubMed ] [ Google Scholar ]

- 6. Bates,
E.
, “
Ion channels in development and cancer,” Annu. Rev. Cell Dev. Biol.
31, 231–247 2015. 10.1146/annurev-cellbio-100814-125338 [ DOI ] [ PubMed ] [ Google Scholar ]

- 7. Beane,
W. S.
,
Morokuma,
J.
,
Adams,
D. S.
, and
Levin,
M.
, “
A chemical genetics approach reveals H,K-ATPase-mediated membrane voltage is required for planarian head regeneration,” Chem. Biol.
18, 77–89 2011. 10.1016/j.chembiol.2010.11.012 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 8. Beane,
W. S.
,
Morokuma,
J.
,
Lemire,
J. M.
, and
Levin,
M.
, “
Bioelectric signaling regulates head and organ size during planarian regeneration,” Development
140, 313–322 2013. 10.1242/dev.086900 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 9. Belus,
M. T.
,
Rogers,
M. A.
,
Elzubeir,
A.
,
Josey,
M.
,
Rose,
S.
,
Andreeva,
V.
,
Yelick,
P. C.
, and
Bates,
E. A.
, “
Kir2.1 is important for efficient BMP signaling in mammalian face development,” Dev. Biol.
444(Suppl 1), S297–S307 2018. 10.1016/j.ydbio.2018.02.012 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 10. Bely,
A. E.
, and
Nyberg,
K. G.
, “
Evolution of animal regeneration: Re-emergence of a field,” Trends Ecol. Evol.
25, 161–170 2010. 10.1016/j.tree.2009.08.005 [ DOI ] [ PubMed ] [ Google Scholar ]

- 11. Blackiston,
D. J.
,
Anderson,
G. M.
,
Rahman,
N.
,
Bieck,
C.
, and
Levin,
M.
, “
A novel method for inducing nerve growth via modulation of host resting potential: Gap junction-mediated and serotonergic signaling mechanisms,” Neurotherapeutics
12, 170–184 2015. 10.1007/s13311-014-0317-7 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 12. Brodsky,
M.
, “
Turing-like patterns can arise from purely bioelectric mechanisms,” bioRxiv:336461 2018.

- 13. Brodsky,
M.
, and
Levin,
M.
, “
From physics to pattern: uncovering pattern formation in tissue electrophysiology,” in Alife 2018 , edited by Ikegami,
T.
,
Virgo,
N.
,
Witkowski,
O.
,
Oka,
M.
,
Suzuki,
R.
, and
Iizuka,
H.
 MIT Press,
{{cite key="Tokyo_2018" text="Tokyo, 2018"}}, pp. 351–358. [ Google Scholar ]

- 14. Cervera,
J.
,
Meseguer,
S.
, and
Mafe,
S.
, “
intercellular connectivity and multicellular bioelectric oscillations in nonexcitable cells: A biophysical model,” ACS Omega
3, 13567–13575 2018a. 10.1021/acsomega.8b01514 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 15. Cervera,
J.
,
Pietak,
A.
,
Levin,
M.
, and
Mafe,
S.
, “
Bioelectrical coupling in multicellular domains regulated by gap junctions: A conceptual approach,” Bioelectrochemistry
123, 45–61 2018b. 10.1016/j.bioelechem.2018.04.013 [ DOI ] [ PubMed ] [ Google Scholar ]

- 16. Cervera,
J.
,
Manzanares,
J. A.
,
Mafe,
S.
, and
Levin,
M.
, “
Synchronization of bioelectric oscillations in networks of nonexcitable cells: From single-cell to multicellular states,” J. Phys. Chem. B
123, 3924–3934 2019a. 10.1021/acs.jpcb.9b01717 [ DOI ] [ PubMed ] [ Google Scholar ]

- 17. Cervera,
J.
,
Pai,
V. P.
,
Levin,
M.
, and
Mafe,
S.
, “
From non-excitable single-cell to multicellular bioelectrical states supported by ion channels and gap junction proteins: Electrical potentials as distributed controllers,” Prog. Biophys. Mol. Biol.
149, 39–53 2019b. 10.1016/j.pbiomolbio.2019.06.004 [ DOI ] [ PubMed ] [ Google Scholar ]

- 18. Cervera,
J.
,
Levin,
M.
, and
Mafe,
S.
, “
Bioelectrical coupling of single-cell states in multicellular systems,” J. Phys. Chem. Lett.
11, 3234–3241 2020a. 10.1021/acs.jpclett.0c00641 [ DOI ] [ PubMed ] [ Google Scholar ]

- 19. Cervera,
J.
,
Meseguer,
S.
,
Levin,
M.
, and
Mafe,
S.
, “
Bioelectrical model of head-tail patterning based on cell ion channels and intercellular gap junctions,” Bioelectrochemistry
132, 107410 2020b. 10.1016/j.bioelechem.2019.107410 [ DOI ] [ PubMed ] [ Google Scholar ]

- 20. Cheney,
N.
,
Clune,
J.
, and
Lipson,
H.
, “
Evolved electrophysiological soft robots,” in Alife 2014: The Fourteenth International Conference on the Synthesis and Simulation of Living Systems MIT {{cite key="Press_2014" text="Press, 2014"}}, Vol.
14, pp. 222–229. [ Google Scholar ]

- 21. Chernet,
B. T.
, and
Levin,
M.
, “
Transmembrane voltage potential is an essential cellular parameter for the detection and control of tumor development in a Xenopus model,” Dis. Models Mech.
6, 595–607 2013. 10.1242/dmm.010835 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 22. Chernet,
B. T.
,
Fields,
C.
, and
Levin,
M.
, “
Long-range gap junctional signaling controls oncogene-mediated tumorigenesis in Xenopus laevis embryos,” Front. Physiol.
5, 519 2015. 10.3389/fphys.2014.00519 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 23. Chernet,
B. T.
, and
Levin,
M.
, “
Transmembrane voltage potential of somatic cells controls oncogene-mediated tumorigenesis at long-range,” Oncotarget
5, 3287–3306 2014. 10.18632/oncotarget.1935 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 24. Chernet,
B. T.
,
Adams,
D. S.
,
Lobikin,
M.
, and
Levin,
M.
, “
Use of genetically encoded, light-gated ion translocators to control tumorigenesis,” Oncotarget
7, 19575–19588 2016. 10.18632/oncotarget.8036 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 25. Daane,
J. M.
,
Lanni,
J.
,
Rothenberg,
I.
,
Seebohm,
G.
,
Higdon,
C. W.
,
Johnson,
S. L.
, and
Harris,
M. P.
, “
Bioelectric-calcineurin signaling module regulates allometric growth and size of the zebrafish fin,” Sci. Rep.
8, 10391 2018. 10.1038/s41598-018-28450-6 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 26. Dahal,
G. R.
,
Pradhan,
S. J.
, and
Bates,
E. A.
, “
Inwardly rectifying potassium channels influence Drosophila wing morphogenesis by regulating Dpp release,” Development
144, 2771–2783 2017. 10.1242/dev.146647 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 27. De,
A.
,
Chakravarthy,
V. S.
, and
Levin,
M.
, “
A computational model of planarian regeneration,” Int. J. Parallel, Emergent Distrib. Syst.
32, 331–347 2016. 10.1080/17445760.2016.1185521 [ DOI ] [ Google Scholar ]

- 28. Durant,
F.
,
Morokuma,
J.
,
Fields,
C.
,
Williams,
K.
,
Adams,
D. S.
, and
Levin,
M.
, “
Long-term, stochastic editing of regenerative anatomy via targeting endogenous bioelectric gradients,” Biophys. J.
112, 2231–2243 2017. 10.1016/j.bpj.2017.04.011 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 29. Durant,
F.
,
Bischof,
J.
,
Fields,
C.
,
Morokuma,
J.
,
LaPalme,
J.
,
Hoi,
A.
, and
Levin,
M.
, “
The role of early bioelectric signals in the regeneration of planarian anterior/posterior polarity,” Biophys. J.
116, 948–961 2019. 10.1016/j.bpj.2019.01.029 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 30. Eldar,
A.
,
Dorfman,
R.
,
Weiss,
D.
,
Ashe,
H.
,
Shilo,
B. Z.
, and
Barkai,
N.
, “
Robustness of the BMP morphogen gradient in Drosophila embryonic patterning,” Nature
419, 304–308 2002. 10.1038/nature01061 [ DOI ] [ PubMed ] [ Google Scholar ]

- 31. Emmons-Bell,
M.
,
Durant,
F.
,
Tung,
A.
,
Pietak,
A.
,
Miller,
K.
,
Kane,
A.
,
Martyniuk,
C. J.
,
Davidian,
D.
,
Morokuma,
J.
, and
Levin,
M.
, “
Regenerative adaptation to electrochemical perturbation in planaria: A molecular analysis of physiological plasticity,” iScience
22, 147–165 2019. 10.1016/j.isci.2019.11.014 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 32. Esser,
A. T.
,
Smith,
K. C.
,
Weaver,
J. C.
, and
Levin,
M.
, “
Mathematical model of morphogen electrophoresis through gap junctions,” Dev. Dyn.
235, 2144–2159 2006. 10.1002/dvdy.20870 [ DOI ] [ PubMed ] [ Google Scholar ]

- 33. Falk,
M. M.
,
Kells,
R. M.
, and
Berthoud,
V. M.
, “
Degradation of connexins and gap junctions,” FEBS Lett.
588, 1221–1229 2014. 10.1016/j.febslet.2014.01.031 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 34. Fincher,
C. T.
,
Wurtzel,
O.
,
de Hoog,
T.
,
Kravarik,
K. M.
, and
Reddien,
P. W.
, “
Cell type transcriptome atlas for the planarian Schmidtea mediterranea,” Science
360, eaaq1736 2018. 10.1126/science.aaq1736 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 35. Forrester,
J. V.
,
Lois,
N.
,
Zhao,
M.
, and
McCaig,
C.
, “
The spark of life: The role of electric fields in regulating cell behaviour using the eye as a model system,” Ophthalmic Res.
39, 4–16 2007. 10.1159/000097901 [ DOI ] [ PubMed ] [ Google Scholar ]

- 36. Fukumoto,
T.
,
Kema,
I. P.
, and
Levin,
M.
, “
Serotonin signaling is a very early step in patterning of the left-right axis in chick and frog embryos,” Curr. Biol.
15, 794–803 2005. 10.1016/j.cub.2005.03.044 [ DOI ] [ PubMed ] [ Google Scholar ]

- 37. Grodstein,
J.
 2018. “
New worm fitness with mostly-continuous derivatives; better comments for gating,” gitlab. https://gitlab.com/grodstein/bitsey .

- 38. George,
L. F.
,
Pradhan,
S. J.
,
Mitchell,
D.
,
Josey,
M.
,
Casey,
J.
,
Belus,
M. T.
,
Fedder,
K. N.
,
Dahal,
G. R.
, and
Bates,
E. A.
, “
Ion channel contributions to wing development in Drosophila melanogaster,” G3 (Bethesda)
9, 999–1008 2019. 10.1534/g3.119.400028 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 39. Harks,
E. G.
,
Torres,
J. J.
,
Cornelisse,
L. N.
,
Ypey,
D. L.
, and
Theuvenet,
A. P.
, “
Ionic basis for excitability of normal rat kidney (NRK) fibroblasts,” J. Cell. Physiol.
196, 493–503 2003. 10.1002/jcp.10346 [ DOI ] [ PubMed ] [ Google Scholar ]

- 40. Harris,
A. K.
, “
The need for a concept of shape homeostasis,” Biosystems
173, 65–72 2018. 10.1016/j.biosystems.2018.09.012 [ DOI ] [ PubMed ] [ Google Scholar ]

- 41. Harris,
A. L.
, “
Connexin channel permeability to cytoplasmic molecules,” Prog. Biophys. Mol. Biol.
94, 120–143 2007. 10.1016/j.pbiomolbio.2007.03.011 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 42. Harris,
M. P.
, “
Bioelectric signaling as a unique regulator of development and regeneration,” Development
148, dev180794 2021. 10.1242/dev.180794 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 43. Hinard,
V.
,
Belin,
D.
,
Konig,
S.
,
Bader,
C. R.
, and
Bernheim,
L.
, “
Initiation of human myoblast differentiation via dephosphorylation of Kir2.1 K+ channels at tyrosine 242,” Development
135, 859–867 2008. 10.1242/dev.011387 [ DOI ] [ PubMed ] [ Google Scholar ]

- 44. Jiang,
T. X.
,
Li,
A.
,
Lin,
C. M.
,
Chiu,
C.
,
Cho,
J. H.
,
Reid,
B.
,
Zhao,
M.
,
Chow,
R. H.
,
Widelitz,
R. B.
, and
Chuong,
C. M.
, “
Global feather orientations changed by electric current,” iScience
24, 102671 2021. 10.1016/j.isci.2021.102671 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 45. Keener,
J. P.
, and
Sneyd,
J.
, Mathematical Physiology , 2nd ed. Springer,
New {{cite key="York_2009" text="York, 2009"}}. [ Google Scholar ]

- 46. Kondo,
S.
, and
Miura,
T.
, “
Reaction-diffusion model as a framework for understanding biological pattern formation,” Science
329, 1616–1620 2010. 10.1126/science.1179047 [ DOI ] [ PubMed ] [ Google Scholar ]

- 47. Konig,
S.
,
Hinard,
V.
,
Arnaudeau,
S.
,
Holzer,
N.
,
Potter,
G.
,
Bader,
C. R.
, and
Bernheim,
L.
, “
Membrane hyperpolarization triggers myogenin and myocyte enhancer factor-2 expression during human myoblast differentiation,” J. Biol. Chem.
279, 28187–28196 2004. 10.1074/jbc.M313932200 [ DOI ] [ PubMed ] [ Google Scholar ]

- 48. Konig,
S.
,
Beguet,
A.
,
Bader,
C. R.
, and
Bernheim,
L.
, “
The calcineurin pathway links hyperpolarization (Kir2.1)-induced Ca2+ signals to human myoblast differentiation and fusion,” Development
133, 3107–3114 2006. 10.1242/dev.02479 [ DOI ] [ PubMed ] [ Google Scholar ]

- 49. Kriegman,
S.
,
Blackiston,
D.
,
Levin,
M.
, and
Bongard,
J.
, “
A scalable pipeline for designing reconfigurable organisms,” Proc. Natl. Acad. Sci. U. S. A.
117, 1853–1859 2020. 10.1073/pnas.1910837117 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 50. Krysko,
D. V.
,
Leybaert,
L.
,
Vandenabeele,
P.
, and
D'Herde,
K.
, “
Gap junctions and the propagation of cell survival and cell death signals,” Apoptosis
10, 459–469 2005. 10.1007/s10495-005-1875-2 [ DOI ] [ PubMed ] [ Google Scholar ]

- 51. Lan,
J. Y.
,
Williams,
C.
,
Levin,
M.
, and
Black,
L. D.
3rd
, “
Depolarization of cellular resting membrane potential promotes neonatal cardiomyocyte proliferation in vitro ,” Cell Mol. Bioeng.
7, 432–445 2014. 10.1007/s12195-014-0346-7 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 52. Landge,
A. N.
,
Jordan,
B. M.
,
Diego,
X.
, and
Muller,
P.
, “
Pattern formation mechanisms of self-organizing reaction-diffusion systems,” Dev. Biol.
460, 2–11 2020. 10.1016/j.ydbio.2019.10.031 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 53. Lang,
F.
, and
Stournaras,
C.
, “
Ion channels in cancer: Future perspectives and clinical potential,” Philos. Trans. R. Soc. London, Ser. B
369, 20130108 2014. 10.1098/rstb.2013.0108 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 54. Lanni,
J. S.
,
Peal,
D.
,
Ekstrom,
L.
,
Chen,
H.
,
Stanclift,
C.
,
Bowen,
M. E.
,
Mercado,
A.
,
Gamba,
G.
,
Kahle,
K. T.
, and
Harris,
M. P.
, “
Integrated K + channel and K + Cl - cotransporter functions are required for the coordination of size and proportion during development,” Dev. Biol.
456, 164–178 2019. 10.1016/j.ydbio.2019.08.016 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 55. Law,
R.
, and
Levin,
M.
, “
Bioelectric memory: Modeling resting potential bistability in amphibian embryos and mammalian cells,” Theor. Biol. Med. Modell.
12, 22 2015. 10.1186/s12976-015-0019-9 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 56. Levin,
M.
,
Thorlin,
T.
,
Robinson,
K. R.
,
Nogi,
T.
, and
Mercola,
M.
, “
Asymmetries in H + /K + -ATPase and cell membrane potentials comprise a very early step in left-right patterning,” Cell
111, 77–89 2002. 10.1016/S0092-8674(02)00939-X [ DOI ] [ PubMed ] [ Google Scholar ]

- 57. Levin,
M.
,
Pezzulo,
G.
, and
Finkelstein,
J. M.
, “
Endogenous bioelectric signaling networks: exploiting voltage gradients for control of growth and form,” Annu. Rev. Biomed. Eng.
19, 353–387 2017. 10.1146/annurev-bioeng-071114-040647 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 58. Levin,
M.
, and
Martyniuk,
C. J.
, “
The bioelectric code: An ancient computational medium for dynamic control of growth and form,” Biosystems
164, 76–93 2018. 10.1016/j.biosystems.2017.08.009 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 59. Levin,
M.
, and
Martinez Arias,
A.
, “
Reverse-engineering growth and form in Heidelberg,” Development
146, dev177261 2019. 10.1242/dev.177261 [ DOI ] [ PubMed ] [ Google Scholar ]

- 60. Levin,
M.
,
Pietak,
A. M.
, and
Bischof,
J.
, “
Planarian regeneration as a model of anatomical homeostasis: Recent progress in biophysical and computational approaches,” Semin. Cell Dev. Biol.
87, 125–144 2019. 10.1016/j.semcdb.2018.04.003 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 61. Levin,
M.
, “
Bioelectric signaling: Reprogrammable circuits underlying embryogenesis, regeneration, and cancer,” Cell
184, 1971–1989 2021. 10.1016/j.cell.2021.02.034 [ DOI ] [ PubMed ] [ Google Scholar ]

- 62. Levin,
M.
, “
Bioelectrical approaches to cancer as a problem of the scaling of the cellular self,” Prog. Biophys. Mol. Biol. (in press) 2021c. [ DOI ] [ PubMed ] [ Google Scholar ]

- 63. Lobikin,
M.
,
Pare,
J. F.
,
Kaplan,
D. L.
, and
Levin,
M.
, “
Selective depolarization of transmembrane potential alters muscle patterning and muscle cell localization in Xenopus laevis embryos,” Int. J. Dev. Biol.
59, 303–311 2015. 10.1387/ijdb.150198ml [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 64. Lobo,
D.
,
Beane,
W. S.
, and
Levin,
M.
, “
Modeling planarian regeneration: A primer for reverse-engineering the worm,” PLoS Comput. Biol.
8, e1002481 2012. 10.1371/journal.pcbi.1002481 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 65. Maden,
M.
, “
The evolution of regeneration—where does that leave mammals?,” Int. J. Dev. Biol.
62, 369–372 2018. 10.1387/ijdb.180031mm [ DOI ] [ PubMed ] [ Google Scholar ]

- 66. Manicka,
S.
, and
Levin,
M.
, “
Modeling somatic computation with non-neural bioelectric networks,” Sci. Rep.
9, 18612 2019. 10.1038/s41598-019-54859-8 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 67. Martinez-Corral,
R.
,
Liu,
J.
,
Prindle,
A.
,
Suel,
G. M.
, and
Garcia-Ojalvo,
J.
, “
Metabolic basis of brain-like electrical signalling in bacterial communities,” Philos. Trans. R. Soc. London, Ser. B
374, 20180382 2019. 10.1098/rstb.2018.0382 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 68. McAdams,
H. H.
, and
Arkin,
A.
, “
It's a noisy business! Genetic regulation at the nanomolar scale,” Trends Genet.
15, 65–69 1999. 10.1016/S0168-9525(98)01659-X [ DOI ] [ PubMed ] [ Google Scholar ]

- 69. McNamara,
H. M.
,
Zhang,
H. K.
,
Werley,
C. A.
, and
Cohen,
A. E.
, “
Optically controlled oscillators in an engineered bioelectric tissue,” Phys. Rev. X
6, 031001 2016. 10.1103/PhysRevX.6.031001 [ DOI ] [ Google Scholar ]

- 70. McNamara,
H. M.
,
Dodson,
S.
,
Huang,
Y. L.
,
Miller,
E. W.
,
Sandstede,
B.
, and
Cohen,
A. E.
, “
Geometry-dependent arrhythmias in electrically excitable tissues,” Cell Syst.
7, 359–370 2018. 10.1016/j.cels.2018.08.013 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 71. McNamara,
H. M.
,
Salegame,
R.
,
Tanoury,
Z. A.
,
Xu,
H.
,
Begum,
S.
,
Ortiz,
G.
,
Pourquie,
O.
, and
Cohen,
A. E.
, “
Bioelectrical signaling via domain wall migration,” bioRxiv:570440 2019.

- 72. McNamara,
H. M.
,
Salegame,
R.
,
Al Tanoury,
Z.
,
Xu,
H.
,
Begum,
S.
,
Ortiz,
G.
,
Pourquie,
O.
, and
Cohen,
A. E.
, “
Bioelectrical domain walls in homogeneous tissues,” Nat. Phys.
16, 357–364 2020. 10.1038/s41567-019-0765-4 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 73. Nelson,
P. C.
,
Radosavljević,
M.
, and
Bromberg,
S.
, Biological Physics: Energy , Information , Life W. H. Freeman and Co.,
New {{cite key="York_2004" text="York, 2004"}}. [ Google Scholar ]

- 74. Nilsson,
J. W.
, and
Riedel,
S. A.
, Electric Circuits , 11th ed. Pearson,
New {{cite key="York_2019" text="York, 2019"}}. [ Google Scholar ]

- 75. Nogi,
T.
, and
Levin,
M.
, “
Characterization of innexin gene expression and functional roles of gap-junctional communication in planarian regeneration,” Dev. Biol.
287, 314–335 2005. 10.1016/j.ydbio.2005.09.002 [ DOI ] [ PubMed ] [ Google Scholar ]

- 76. Oviedo,
N. J.
,
Newmark,
P. A.
, and
Sanchez Alvarado,
A.
, “
Allometric scaling and proportion regulation in the freshwater planarian Schmidtea mediterranea,” Dev. Dyn.
226, 326–333 2003. 10.1002/dvdy.10228 [ DOI ] [ PubMed ] [ Google Scholar ]

- 77. Oviedo,
N. J.
,
Morokuma,
J.
,
Walentek,
P.
,
Kema,
I. P.
,
Gu,
M. B.
,
Ahn,
J. M.
,
Hwang,
J. S.
,
Gojobori,
T.
, and
Levin,
M.
, “
Long-range neural and gap junction protein-mediated cues control polarity during planarian regeneration,” Dev. Biol.
339, 188–199 2010. 10.1016/j.ydbio.2009.12.012 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 78. Owlarn,
S.
, and
Bartscherer,
K.
, “
Go ahead, grow a head! A planarian's guide to anterior regeneration,” Regeneration (Oxf)
3, 139–155 2016. 10.1002/reg2.56 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 79. Pai,
V. P.
,
Aw,
S.
,
Shomrat,
T.
,
Lemire,
J. M.
, and
Levin,
M.
, “
Transmembrane voltage potential controls embryonic eye patterning in Xenopus laevis,” Development
139, 313–323 2012. 10.1242/dev.073759 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 80. Pai,
V. P.
,
Lemire,
J. M.
,
Chen,
Y.
,
Lin,
G.
, and
Levin,
M.
, “
Local and long-range endogenous resting potential gradients antagonistically regulate apoptosis and proliferation in the embryonic CNS,” Int. J. Dev. Biol.
59, 327–340 2015a. 10.1387/ijdb.150197ml [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 81. Pai,
V. P.
,
Lemire,
J. M.
,
Pare,
J. F.
,
Lin,
G.
,
Chen,
Y.
, and
Levin,
M.
, “
Endogenous gradients of resting potential instructively pattern embryonic neural tissue via Notch signaling and regulation of proliferation,” J. Neurosci.
35, 4366–4385 2015b. 10.1523/JNEUROSCI.1877-14.2015 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 82. Pai,
V. P.
,
Martyniuk,
C. J.
,
Echeverri,
K.
,
Sundelacruz,
S.
,
Kaplan,
D. L.
, and
Levin,
M.
, “
Genome-wide analysis reveals conserved transcriptional responses downstream of resting potential change in Xenopus embryos, axolotl regeneration, and human mesenchymal cell differentiation,” Regeneration (Oxf)
3, 3–25 2016. 10.1002/reg2.48 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 83. Pai,
V. P.
,
Pietak,
A.
,
Willocq,
V.
,
Ye,
B.
,
Shi,
N. Q.
, and
Levin,
M.
, “
HCN2 rescues brain defects by enforcing endogenous voltage pre-patterns,” Nat. Commun.
9, 998 2018. 10.1038/s41467-018-03334-5 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 84. Pai,
V. P.
,
Cervera,
J.
,
Mafe,
S.
,
Willocq,
V.
,
Lederer,
E. K.
, and
Levin,
M.
, “
HCN2 channel-induced rescue of brain teratogenesis via local and long-range bioelectric repair,” Front. Cell. Neurosci.
14, 136 2020. 10.3389/fncel.2020.00136 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 85. Pellettieri,
J.
, “
Regenerative tissue remodeling in planarians—The mysteries of morphallaxis,” Semin. Cell Dev. Biol.
87, 13–21 2019. 10.1016/j.semcdb.2018.04.004 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 86. Perathoner,
S.
,
Daane,
J. M.
,
Henrion,
U.
,
Seebohm,
G.
,
Higdon,
C. W.
,
Johnson,
S. L.
,
Nusslein-Volhard,
C.
, and
Harris,
M. P.
, “
Bioelectric signaling regulates size in zebrafish fins,” PLoS Genet.
10, e1004080 2014. 10.1371/journal.pgen.1004080 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 87. Pezzulo,
G.
, and
Levin,
M.
, “
Top-down models in biology: Explanation and control of complex living systems above the molecular level,” J. R. Soc. Interface
13, 20160555 2016. 10.1098/rsif.2016.0555 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 88. Pietak,
A.
, and
Levin,
M.
, “
Exploring instructive physiological signaling with the bioelectric tissue simulation engine,” Front. Bioeng. Biotechnol.
4, 55 2016. 10.3389/fbioe.2016.00055 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 89. Pietak,
A.
, and
Levin,
M.
, “
Bioelectric gene and reaction networks: Computational modelling of genetic, biochemical and bioelectrical dynamics in pattern regulation,” J. R. Soc. Interface
14, 20170425 2017. 10.1098/rsif.2017.0425 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 90. Pietak,
A.
, and
Levin,
M.
, “
Bioelectrical control of positional information in development and regeneration: A review of conceptual and computational advances,” Prog. Biophys. Mol. Biol.
137, 52–68 2018. 10.1016/j.pbiomolbio.2018.03.008 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 91. Pietak,
A.
,
Bischof,
J.
,
LaPalme,
J.
,
Morokuma,
J.
, and
Levin,
M.
, “
Neural control of body-plan axis in regenerating planaria,” PLoS Comput. Biol.
15, e1006904 2019. 10.1371/journal.pcbi.1006904 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 92. Pinet,
K.
,
Deolankar,
M.
,
Leung,
B.
, and
McLaughlin,
K. A.
, “
Adaptive correction of craniofacial defects in pre-metamorphic Xenopus laevis tadpoles involves thyroid hormone-independent tissue remodeling,” Development
146, dev175893 2019. 10.1242/dev.175893 [ DOI ] [ PubMed ] [ Google Scholar ]

- 93. Pinet,
K.
, and
McLaughlin,
K. A.
, “
Mechanisms of physiological tissue remodeling in animals: Manipulating tissue, organ, and organism morphology,” Dev. Biol.
451, 134–145 2019. 10.1016/j.ydbio.2019.04.001 [ DOI ] [ PubMed ] [ Google Scholar ]

- 94. Prevarskaya,
N.
,
Skryma,
R.
, and
Shuba,
Y.
, “
Ion channels in cancer: Are cancer hallmarks oncochannelopathies?,” Physiol. Rev.
98, 559–621 2018. 10.1152/physrev.00044.2016 [ DOI ] [ PubMed ] [ Google Scholar ]

- 95. Prindle,
A.
,
Liu,
J.
,
Asally,
M.
,
Ly,
S.
,
Garcia-Ojalvo,
J.
, and
Suel,
G. M.
, “
Ion channels enable electrical communication in bacterial communities,” Nature
527, 59–63 2015. 10.1038/nature15709 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 96. Raspopovic,
J.
,
Marcon,
L.
,
Russo,
L.
, and
Sharpe,
J.
, “
Modeling digits. Digit patterning is controlled by a Bmp-Sox9-Wnt Turing network modulated by morphogen gradients,” Science
345, 566–570 2014. 10.1126/science.1252960 [ DOI ] [ PubMed ] [ Google Scholar ]

- 97. Reddien,
P. W.
, “
The cellular and molecular basis for planarian regeneration,” Cell
175, 327–345 2018. 10.1016/j.cell.2018.09.021 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 98. Saló,
E.
,
Abril,
J. F.
,
Adell,
T.
,
Cebrià,
F.
,
Eckelt,
K.
,
Fernandez-Taboada,
E.
,
Handberg-Thorsager,
M.
,
Iglesias,
M.
,
Molina,
M. D.
, and
Rodriguez-Esteban,
G.
, “
Planarian regeneration: Achievements and future directions after 20 years of research,” Int. J. Dev. Biol.
53, 1317–1327 2009. 10.1387/ijdb.072414es [ DOI ] [ PubMed ] [ Google Scholar ]

- 99. Schmidt-Nielsen,
K.
, Scaling , Why is Animal Size so Important? Cambridge University Press,
Cambridge, {{cite key="NY_1984" text="NY, 1984"}}. [ Google Scholar ]

- 100. Schumacher,
J. A.
,
Hsieh,
Y. W.
,
Chen,
S.
,
Pirri,
J. K.
,
Alkema,
M. J.
,
Li,
W. H.
,
Chang,
C.
, and
Chuang,
C. F.
, “
Intercellular calcium signaling in a gap junction-coupled cell network establishes asymmetric neuronal fates in C. elegans ,” Development
139, 4191–4201 2012. 10.1242/dev.083428 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 101. Sheiman,
I. M.
, and
Kreshchenko,
I. D.
, “
Regeneration of planarians: Experimental object,” Ontogenez
46, 1–9 2015. 10.1134/S1062360415010075 [ DOI ] [ PubMed ] [ Google Scholar ]

- 102. Srivastava,
P.
,
Kane,
A.
,
Harrison,
C.
, and
Levin,
M.
, “
A meta-analysis of bioelectric data in cancer, embryogenesis, and regeneration,” Bioelectricity
3, 42–67 2021. 10.1089/bioe.2019.0034 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 103. Stern,
C. D.
, “
Experimental reversal of polarity in chick embryo epiblast sheets in vitro ,” Exp. Cell Res.
140, 468–471 1982. 10.1016/0014-4827(82)90143-4 [ DOI ] [ PubMed ] [ Google Scholar ]

- 104. Stocum,
D. L.
, and
Cameron,
J. A.
, “
Looking proximally and distally: 100 years of limb regeneration and beyond,” Dev. Dyn.
240, 943–968 2011. 10.1002/dvdy.22553 [ DOI ] [ PubMed ] [ Google Scholar ]

- 105. Stuckemann,
T.
,
Cleland,
J. P.
,
Werner,
S.
,
Thi-Kim Vu,
H.
,
Bayersdorf,
R.
,
Liu,
S. Y.
,
Friedrich,
B.
,
Julicher,
F.
, and
Rink,
J. C.
, “
Antagonistic self-organizing patterning systems control maintenance and regeneration of the anteroposterior axis in planarians,” Dev. Cell
40, 248–263 2017. 10.1016/j.devcel.2016.12.024 [ DOI ] [ PubMed ] [ Google Scholar ]

- 106. Sullivan,
K. G.
,
Emmons-Bell,
M.
, and
Levin,
M.
, “
Physiological inputs regulate species-specific anatomy during embryogenesis and regeneration,” Commun. Integr. Biol.
9, e1192733 2016. 10.1080/19420889.2016.1192733 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 107. Sundelacruz,
S.
,
Levin,
M.
, and
Kaplan,
D. L.
, “
Membrane potential controls adipogenic and osteogenic differentiation of mesenchymal stem cells,” PLoS One
3, e3737 2008. 10.1371/journal.pone.0003737 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 108. Sundelacruz,
S.
,
Levin,
M.
, and
Kaplan,
D. L.
, “
Depolarization alters phenotype, maintains plasticity of predifferentiated mesenchymal stem cells,” Tissue Eng., Part A
19, 1889–1908 2013. 10.1089/ten.tea.2012.0425.rev [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 109. Sundelacruz,
S.
,
Levin,
M.
, and
Kaplan,
D. L.
, “
Comparison of the depolarization response of human mesenchymal stem cells from different donors,” Sci. Rep.
5, 18279 2015. 10.1038/srep18279 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 110. Sundelacruz,
S.
,
Moody,
A. T.
,
Levin,
M.
, and
Kaplan,
D. L.
, “
Membrane potential depolarization alters calcium flux and phosphate signaling during osteogenic differentiation of human mesenchymal stem cells,” Bioelectricity
1, 56–66 2019. 10.1089/bioe.2018.0005 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 111. Thommen,
A.
,
Werner,
S.
,
Frank,
O.
,
Philipp,
J.
,
Knittelfelder,
O.
,
Quek,
Y.
,
Fahmy,
K.
,
Shevchenko,
A.
,
Friedrich,
B. M.
,
Julicher,
F.
, and
Rink,
J. C.
, “
Body size-dependent energy storage causes Kleiber's law scaling of the metabolic rate in planarians,” Elife
8, e38187 2019. 10.7554/eLife.38187 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 112. Thompson,
B. J.
, “
From genes to shape during metamorphosis: A history,” Curr. Opin. Insect Sci.
43, 1–10 2021. 10.1016/j.cois.2020.08.008 [ DOI ] [ PubMed ] [ Google Scholar ]

- 113. Tseng,
A. S.
,
Beane,
W. S.
,
Lemire,
J. M.
,
Masi,
A.
, and
Levin,
M.
, “
Induction of vertebrate regeneration by a transient sodium current,” J. Neurosci.
30, 13192–13200 2010. 10.1523/JNEUROSCI.3315-10.2010 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 114. Turing,
A. M.
, “
The chemical basis of morphogenesis,” Philos. Trans. R. Soc. B
237, 37–72 1952. [ Google Scholar ]

- 115. Turing,
A. M.
, “
The chemical basis of morphogenesis,” Philos. Trans. R. Soc. B
237, 5–72 1953. [ Google Scholar ]

- 116. Vandenberg,
L. N.
,
Morrie,
R. D.
, and
Adams,
D. S.
, “
V-ATPase-dependent ectodermal voltage and pH regionalization are required for craniofacial morphogenesis,” Dev. Dyn.
240, 1889–1904 2011. 10.1002/dvdy.22685 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 117. Vandenberg,
L. N.
,
Adams,
D. S.
, and
Levin,
M.
, “
Normalized shape and location of perturbed craniofacial structures in the Xenopus tadpole reveal an innate ability to achieve correct morphology,” Dev. Dyn.
241, 863–878 2012. 10.1002/dvdy.23770 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 118. Werner,
S.
,
Stuckemann,
T.
,
Beiran,
A. M.
,
Rink,
J. C.
,
Julicher,
F.
, and
Friedrich,
B. M.
, “
Scaling and regeneration of self-organized patterns,” Phys. Rev. Lett.
114, 138101 2015. 10.1103/PhysRevLett.114.138101 [ DOI ] [ PubMed ] [ Google Scholar ]

- 119. Wu,
Z. S.
,
Cheng,
H.
,
Jiang,
Y.
,
Melcher,
K.
, and
Xu,
H. E.
, “
Ion channels gated by acetylcholine and serotonin: Structures, biology, and drug discovery,” Acta Pharmacol. Sin.
36, 895–907 2015. 10.1038/aps.2015.66 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 120. Yang,
C. Y.
,
Bialecka-Fornal,
M.
,
Weatherwax,
C.
,
Larkin,
J. W.
,
Prindle,
A.
,
Liu,
J.
,
Garcia-Ojalvo,
J.
, and
Suel,
G. M.
, “
Encoding membrane-potential-based memory within a microbial community,” Cell Syst.
10, 417–423 2020. 10.1016/j.cels.2020.04.002 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 121. Zhang,
Y.
, and
Levin,
M.
, “
Particle tracking model of electrophoretic morphogen movement reveals stochastic dynamics of embryonic gradient,” Dev. Dyn.
238, 1923–1935 2009. 10.1002/dvdy.22016 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 122. Zhao,
M.
,
Song,
B.
,
Pu,
J.
,
Wada,
T.
,
Reid,
B.
,
Tai,
G.
,
Wang,
F.
,
Guo,
A.
,
Walczysko,
P.
,
Gu,
Y.
,
Sasaki,
T.
,
Suzuki,
A.
,
Forrester,
J. V.
,
Bourne,
H. R.
,
Devreotes,
P. N.
,
McCaig,
C. D.
, and
Penninger,
J. M.
, “
Electrical signals control wound healing through phosphatidylinositol-3-OH kinase-gamma and PTEN,” Nature
442, 457–460 2006. 10.1038/nature04925 [ DOI ] [ PubMed ] [ Google Scholar ]

- 123. Zhao,
M.
,
Chalmers,
L.
,
Cao,
L.
,
Vieira,
A. C.
,
Mannis,
M.
, and
Reid,
B.
, “
Electrical signaling in control of ocular cell behaviors,” Prog. Retinal Eye Res.
31, 65–88 2012. 10.1016/j.preteyeres.2011.10.001 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 124. Zhao,
S.
,
Mehta,
A. S.
, and
Zhao,
M.
, “
Biomedical applications of electrical stimulation,” Cell Mol. Life Sci.
77, 2681–2699 2020. 10.1007/s00018-019-03446-1 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

## Associated Data

This section collects any data citations, data availability statements, or supplementary materials included in this article.

The data that support the findings of this study are openly available in Gitlab at https://gitlab.com/grodstein/bitsey Grodstein , 2018.

## Bibliography

- {{cite key="Bely_and_Nyberg_2010" text="Bely and Nyberg, 2010"}}
- {{cite key="Maden_2018" text="Maden, 2018"}}
- {{cite key="Stocum_and_Cameron_2011" text="Stocum and Cameron, 2011"}}
- {{cite key="Harris_2018" text="Harris, 2018"}}
- {{cite key="Pezzulo_and_Levin_2016" text="Pezzulo and Levin, 2016"}}
- {{cite key="Pinet_and_McLaughlin_2019" text="Pinet and McLaughlin, 2019"}}
- {{cite key="Thompson_2021" text="Thompson, 2021"}}
- {{cite key="Bates_2015" text="Bates, 2015"}}
- {{cite key="Harris_2021" text="Harris, 2021"}}
- {{cite key="Levin_2021" text="Levin, 2021"}}
- {{cite key="Levin_and_Martyniuk_2018" text="Levin and Martyniuk, 2018"}}
- {{cite key="Law_and_Levin_2015" text="Law and Levin, 2015"}}
- {{cite key="Manicka_and_Levin_2019" text="Manicka and Levin, 2019"}}
- {{cite key="Pietak_and_Levin_2016" text="Pietak and Levin, 2016"}}
- {{cite key="Stern_1982" text="Stern, 1982"}}
- {{cite key="Chernet_and_Levin_2013" text="Chernet and Levin, 2013"}}
- {{cite key="Lang_and_Stournaras_2014" text="Lang and Stournaras, 2014"}}
- {{cite key="Levin_2021c" text="Levin, 2021c"}}
- {{cite key="Chernet_and_Levin_2014" text="Chernet and Levin, 2014"}}
- {{cite key="Kondo_and_Miura_2010" text="Kondo and Miura, 2010"}}
- {{cite key="Brodsky_2018" text="Brodsky, 2018"}}
- {{cite key="Brodsky_and_Levin_2018" text="Brodsky and Levin, 2018"}}
- {{cite key="Sheiman_and_Kreshchenko_2015" text="Sheiman and Kreshchenko, 2015"}}
- {{cite key="Owlarn_and_Bartscherer_2016" text="Owlarn and Bartscherer, 2016"}}
- {{cite key="Pellettieri_2019" text="Pellettieri, 2019"}}
- {{cite key="Nogi_and_Levin_2005" text="Nogi and Levin, 2005"}}
- {{cite key="Pietak_and_Levin_2017" text="Pietak and Levin, 2017"}}
- {{cite key="Turing_1952" text="Turing, 1952"}}
- {{cite key="Pietak_and_Levin_2018" text="Pietak and Levin, 2018"}}
- {{cite key="Raspopovic_et_al__2014" text="Raspopovic et al., 2014"}}
- {{cite key="McAdams_and_Arkin_1999" text="McAdams and Arkin, 1999"}}
- {{cite key="Alon_2019" text="Alon, 2019"}}
- {{cite key="Barkai_and_Leibler_1997" text="Barkai and Leibler, 1997"}}
- {{cite key="Nilsson_and_Riedel_2019" text="Nilsson and Riedel, 2019"}}
- {{cite key="Harris_2007" text="Harris, 2007"}}
- {{cite key="Zhang_and_Levin_2009" text="Zhang and Levin, 2009"}}
- {{cite key="Schmidt_Nielsen_1984" text="Schmidt-Nielsen, 1984"}}
- {{cite key="Keener_and_Sneyd_2009" text="Keener and Sneyd, 2009"}}
- {{cite key="Arias_2019" text="Arias, 2019"}}
- {{cite key="Turing_1953" text="Turing, 1953"}}
- {{cite key="Reddien_2018" text="Reddien, 2018"}}
- {{cite key="FL_2019" text="FL, 2019"}}
- {{cite key="Tokyo_2018" text="Tokyo, 2018"}}
- {{cite key="Press_2014" text="Press, 2014"}}
- {{cite key="York_2009" text="York, 2009"}}
- {{cite key="York_2004" text="York, 2004"}}
- {{cite key="York_2019" text="York, 2019"}}
- {{cite key="NY_1984" text="NY, 1984"}}
