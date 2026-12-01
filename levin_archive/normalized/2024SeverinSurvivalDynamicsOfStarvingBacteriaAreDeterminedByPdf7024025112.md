---
title: "Survival dynamics of starving bacteria are determined by ion homeostasis that maintains plasmolysis"
year: "2024"
doi: "10.1038/s41567-024-02511-2"
source_format: "pdf"
source_path: "levin_archive/papers/2024SeverinSurvivalDynamicsOfStarvingBacteriaAreDeterminedBy.pdf"
pages: 13
content_suspect: false
quality: "ok"
quality_reasons: ""
---

# Survival dynamics of starving bacteria are determined by ion homeostasis that maintains plasmolysis

nature physics https://doi.org/{{cite key="10.1038/s41567-024-02511-2" doi="10.1038/s41567-024-02511-2" text="10.1038/s41567-024-02511-2"}} Article Survival dynamics of starving bacteria are determined by ion homeostasis that maintains plasmolysis In the format provided by the authors and unedited Supplementary information

Table of Contents Supplementary Note: Mathematical Model ............................................................................ 2 References ............................................................................................................................ 10

Supplementary Note: Mathematical Model
## Introduction
In this section we describe the phenomenological simulation that we used in the main text in Fig. 2. The model is based on the idea that the bacterium must perform ion homeostasis in order to remain viable. The goal of the model is to understand a) why the loss of ion homeostasis is rapid and random c) why individual bacteria are in plasmolysis during starvation, despite energy for pumping being limited.

All cell have to deal with the problem that their inventory of impermeable molecules (proteins, RNA, DNA etc.) sets up an unstable osmotic condition that would lead to swelling of the cytoplasm in equilibrium10. This so-called Donnan effect, and how cells counteract it, has received much attention in the modelling world11–14. A full description of ion homeostasis is complex, parameter rich, and requires assumptions that, with the limit information available, would be impossible to get right. For example, we do not know which types of pumps are active during starvation, what the internal ion concentrations in starvation are, what the electric potential is, how permeable the cell is to the individual ions and how to correctly account for the periplasmic space.

For this reason, we focus on a minimal model that includes the Donnan effect and how cell counteract it by active pumping. We refer the reader to the literature for a complete discussion of multi-ion and electric effects.

Formulating the phenomenological osmoregulation model Osmotic pressure Osmotic pressure is given by the concentration difference of all solutes between the inside and the outside of a membrane

Π = 𝑅𝑇%∑𝑐!",$ −∑𝑐%&',$), (S1) where 𝑅 is the gas constant and 𝑇 temperature. Many of the internal solutes are non-permeable, such as proteins, RNA, DNA and metabolites. These solutes, together with their positive counterions (because most macromolecules are net-negatively charged) form a set of solutes that are trapped in the cytoplasm of a viable bacterium, whose concentration we call 𝑐(!%)*++. The vast majority of solutes from the medium (more than 99%) on the other hand are ions such as K+, Na+, Cl- or PO4-, that can diffuse across the membrane. We do not know the precise nature of the permeability, and in particular we do not know the rate at which these metabolites permeate the membrane. But typically, any cell keeps the concentration of Na+ low, while keeping K+ high to balance charges from biomass. To avoid having to describe the dynamics of all ions, we instead subsume them into an effective ‘ion concentration’, that is outside 𝑐%&' and inside 𝑐!", such that we can write osmotic pressure as

Π = 𝑅𝑇(𝑐(!%)*++ + 𝑐!" −𝑐%&'). (S2) When the osmotic pressure in the cytoplasm becomes negative, e.g., if the bacterium is pumping ions out of the cytoplasm, the cytoplasm will contract such that the internal concentration with

the new, reduced volume matches the outside concentration, 𝑐(!%)*++ + 𝑐!" = (𝑛(!%)*++ + 𝑛!") 𝑉,-'%./*+) ⁄ = 𝑐%&'. This state of contracted cytoplasm is called plasmolysis, and the steady state maintenance of concentration gradients between inside and outside is called ion homeostasis.

As a simplification, we will not describe osmotic pressures and cytoplasmic volume changes explicitly in our model but instead focus only on the dynamics of the internal solutes. This removes the need to keep track of cytoplasmic volume changes. We further use an approximation of the internal concentration as 𝑐!" = 𝑛!" 𝑉,-'%./*+),0 ⁄ , where we normalize the internal ion abundance 𝑛!" by the volume of the cytoplasm in the non-contracted state, 𝑉,-'%./*+),0. We further disregard tension in the inner membrane.

Ion homeostasis One fundamental problem of ion homeostasis is that ions can diffuse across the membrane and equilibrate the ion gradient. Thus, ion homeostasis requires transport of ions against the concentration gradient, which according to the second law of thermodynamics requires energy to be dissipated in the process. According to Fick’s law, the diffusive influx 𝑗!" is set by the permeability 𝑃 and ion gradient

𝑗!" = 𝑃(𝑐%&' −𝑐!"). (S3) Here, we use the total influx of ions into over the bacterial surface, rather than using the definition of permeability being defined per area. Thus, permeability scales with cell surface area, 𝑃∝𝑆. As an important simplification we omit electrical terms in Eq. S3. Electric terms would be positive or negative, depending on the ion species they describe. This simplification allows us to describe the internal concentration of osmolytes with a single parameter, while at the same time not imposing assumptions on diffusion and active transport of the individual ions.

For homeostasis to be maintained, this influx must be balanced with an outflux of equal magnitude, 𝑗%&' = 𝑗!".

Permeability of plasma membranes to inorganic ions increases if the membrane is stretched 15–17. Because from TEM images we know that the cytoplasmic membrane in starvation is under tension – the shape follows a half-sphere in the area where the membrane is detached from the pole (Extended Data Fig. 2C) – and we know any increase in internal solute concentration will lead to an increase of cytoplasmic volume and thus stretching of the membrane, we implemented stretch-activated permeability. Because stretching will increase with cytoplasmic volume, and cytoplasmic volume depends on the abundance of internal ions, 𝑛!", we expect permeability 𝑃 to be a function of 𝑛!" or alternatively 𝑐!" = 𝑛!" 𝑉,-'%./*+),0 ⁄ . Early in starvation, where there is an excess in membrane material (Extended Data Fig. 2C), we see permeability stain PI increasing linearly (Extended Data Fig. 3D), so we suspect the functional form of 𝑃 to be constant for low 𝑐!" and increasing around some critical value when stretch-activation sets in. Eventually, once the membrane is stretched beyond such that holes form, it should be fully permeable. For this reason we implemented permeability as a Hill function with constant offset,

𝑃(𝑐!") = 𝑃0 + 𝑃1 𝑐!" 𝐾1 2 + 𝑐!" 2 . (S4)

The choice of using a Hill function allows us to adjust the steepness using the Hill parameter 𝑛 in the simulation. We further make the simplifying assumption that permeability for a given internal ion concentration is constant over time.

Cannibalistic nutrient recycling To balance the diffusive influx of ions from the medium, the cell must do active transport, which requires ATP by consuming nutrients. These nutrients can either come from a limited amount of storage or from recycling of biomass from perished bacteria. The latter, the ‘cannibalistic’ recycling, is a central aspect of starvation survival5. If we assume all bacteria to be equal, then we can describe the nutrient resource of a single cell 𝜈 as being supplied by the death of bacteria and consumed by viable bacteria. If 𝛼 is the amount of nutrients, called the recycling yield 5, that can be recycled from a perished cell, then the total nutrient supply will be −𝛼𝑁̇ where −𝑁̇ is the number of bacteria that die per time. Because bigger cells contain more nutrients, shown in Ref. 5, the recycling yield scales with cell volume, 𝛼∝𝑉. These nutrients will be divided equally among all viable cells 𝑁 if the cell density is high enough to ensure that nutrient concentrations lie above the transport affinity. We experimentally found that this assumption only breaks down below a density of around 103CFU/ml, as evident by a faster death compared to higher concentrations. Because we perform our experiments in the range of 104 to 105 CFU/ml, and in this regime it was shown that no nutrients accumulate in the medium5 we can safely assume complete nutrient recycling in our experiments.

The provided nutrients are consumed by maintenance at rate 𝛽. Taken together, we can describe the dynamics of the nutrients as

d𝜈 d𝑡= −𝛼1 𝑁 d𝑁 d𝑡 −𝛽 . (S5)

We assume that a fraction 𝜙 of the maintenance rate is used for pumping ions against the gradient. To account for pumping to cease if 𝑐!" gets too small, we implement that 𝜙(𝑐!") decreases linearly to zero at low concentrations following a Michaelis-Menten type function. At high concentrations, on the other hand, we suspect that once the membrane gets stretched, pumping ceases as ATP and other energy-rich molecules gradients disappear. To have this ceasing of pumping coincide with stretch-activated permeability, because both effects depend on the same physical stretching of the membrane, we choose the same dependence on 𝑐!"

𝜙(𝑐!") = 𝜙0 𝑐!" 𝐾6 + 𝑐!" B1 − 𝑐!" 𝐾1 2 + 𝑐!" 2 C. (S6)

We further absorb the proportionality constant of the cost of pumping (called 𝜅 in the main text) into 𝜙 and write the active pumping flux of bacteria as

𝑗.&). = 𝜙(𝑐!")𝛽. (S7) In principle, bacteria likely use nutrients for processes other than survival. For example, in Ref. 5 it was shown that E. coli performs proteins synthesis in starvation, but that this protein synthesis is not essential for survival, and preventing it does not decrease death rate. Therefore, it likely is not consuming significant amounts of resources, but in principle, any such processes will decrease the amount of nutrients available for maintenance of ion homeostasis. Since we do not know the functional form of these alternative processes, and we aim to keep the model lean, we omit them here.

Dynamics of cytoplasmic solutes Using the combination of diffusive influx and active pumping, we can calculate the dynamics of the internal ion concentration 𝑐!".

d𝑐!" d𝑡= 𝑃(𝑐!")(𝑐%&' −𝑐!") −𝑗.&). + 𝐷𝜉(𝑡) (S8) In addition, we assume that there is noise in the underlying biological processes that affect permeability or pumping. White noise 𝜉(𝑡) is the derivative of the Wiener process, 𝜉(𝑡) = d𝑊(𝑡) d𝑡 ⁄ and 𝐷 is the diffusion constant. Here, we do not attempt to put noise on a physical basis, but use it as a parameter of the simulation.

Death Finally, we need to define when a bacterium is called dead, in order to calculate death rate. Because death is due to lysis (Fig. 1), which is in turn due to an increase in internal ion concentration, we call a bacterium dead if there is a significant increase of the internal ion concentration, 𝑐!" 𝑐%&' ⁄ ≫0 that goes beyond just stretching of the cytoplasmic membrane 𝑐!" > 𝐾1.

Quasi-steady state of nutrient recycling The result of the model is a two-dimensional system describing 𝑐!" and 𝜈. It can be further simplified with a timescale separation.

In principle, nutrients will likely take time to be recycled and converted into ATP. Furthermore, uptake of nutrients will depend on the concentration of nutrients in the medium. But because we do not have microscopic knowledge about either of these, we make further coarse-graining assumptions to prevent unnecessary parameter bloat in our simulation. Metabolic reactions typically happen on the timescale of second to minutes, while the timescale of the population decrease is 1 day. Therefore, we assume that nutrient recycling is fast compared to the overall dynamics. Second, we coarse grain all nutrients (metabolites, proteins, DNA, RNA, lipids, etc) that are released by dying bacteria into a single nutrient 𝜈 and assume that the density is high enough such that these nutrients can be taken up efficiently. Evidence for this comes from the

observation that the decay of viability is exponential in the regime we are performing our experiments: In experiments where nutrients are washed away with microfluidics, death rate increases exponentially18, presumably because of the inability of bacteria to perform maintenance. If in our case nutrient concentration where to become limiting, we would equally expect an increase in death rate. As this is not the case (see Fig. 1A), we believe that it is a reasonable assumption to omit the concentration dependence of nutrient uptake.

Given that nutrient release is slow, on the timescale of a day, while the death process is fast, loss of ion homeostasis, swelling and lysis happen on the timescale of an hour, we separate the timescales and assume that Eq. S5 is in quasi-steady state, during the dynamics, i.e., 𝜈̇ = 0. This allows us to omit parameters describing nutrient uptake rates and affinities and keeps the model lean. As a result of this timescale separation we can derive from Eq. S5 that 𝛽= 𝛼𝛾, where 𝛾= −𝑁̇ 𝑁 ⁄ is death rate, which is the main result of Ref. 5. Evidence that this separation of timescales is correct is the observation that nutrients contained in the entire population (viable cells, dead cells and supernatant) decrease linearly with viability as starvation progresses in Ref. 5. Any violation of the steady state would lead to an accumulation of nutrients the supernatant and a non-linear relation between total nutrients and viability.

Plugging in Eq. (S7), we obtain

d𝑐!" d𝑡= 𝑃(𝑐!")(𝑐%&' −𝑐!") −𝛼𝜙(𝑐!")𝛾+ 𝐷𝜉(𝑡). (S9)

To show that the assumption is indeed reasonable, and that we are not missing any dynamics, such as limit cycles, with our timescale separation, we ran the simulation also with explicit nutrient recycling (Extended Data Fig. 5). We found that the decrease of viability is indeed exponential and that nutrient resources 𝜈 are constant during the dynamics (Extended Data Fig. 5A-B). If we externally supply nutrients for a brief period, and let the system relax back (Extended Data Fig. 5C-D), we see that viability returns to the exponential decrease and nutrients return to their steady state. The characteristic lag in viability is akin to experimental results5. After the lag, the decrease of viability returns to an exponential decrease and constant ν, showing that the decay is a stable state.

We therefore conclude that, at least for the parameters chosen for our simulation, we can neglect the dynamics of the nutrients and focus on the internal ion concentration.

Simulation of the model To run a stochastic simulation of the model, we implemented noise as a normal-distributed contribution to concentration of every cell 𝑖, where at each time-step 𝑐7 $ = 𝑐781 $ + ∆𝑡 9:! 97 + 𝜉(𝐷, ∆𝑡)∆, where 𝜉(𝐷, ∆𝑡) is a random, normal distributed number with mean 0 and standard deviation √2𝐷∆𝑡. In addition, we simulated the nutrient resource for each individual cell by consuming all available nutrients at each time-step 𝜈781 = 𝛽∆𝑡, and adding nutrients of the

number of bacteria that have died in the time-step, −∆𝑁, proportionally to the remaining fraction of viable bacteria, 𝜈7 = −𝛼∆𝑁𝑁 ⁄ .

The simulation was run using Eqs. S4 to S9 using the following parameters: Parameter Comment Value Unit 𝑐%&' All concentrations normalized to 𝑐%&' 𝑃0 Permeability times surface area, unstretched d81 𝑃1 Permeability times surface area, stretchedactivated contribution d81 𝑛 Hill coefficient - 𝐾1 Half-maximum of stretch-activation 1/3 𝑐%&' 𝐾6 Half-maximum of pumping 1/6 𝑐%&' 𝛼𝜙0 Recycled nutrients that are used for pumping, divided by cost of pumping 𝑐%&' 𝐷 Diffusion coefficient 0.1 𝑐%&' d 𝑐';<+= Threshold at which a cell is called dead and its nutrients are distributed. 0.35 𝑐%&'

The results are shown in Fig. 2. With our parameter set, one can see that it is possible that individual bacteria have a low internal ion concentration during starvation, only to cross over rapidly and randomly towards equilibrium. Death rate is constant in the simulation, too, see Fig. 2. This closely matches our experimental observations that cells are in plasmolysis and seemingly randomly lose their polarization, swell and lyse (Fig. 1).

The fact that our simulation can capture the dynamics shows that our assumptions and simplifications were within reason. Considering electric terms, multiple ion species, delays in nutrient recycling and other factors are not essential to explain the dynamics, mainly because the Donnan-effect and stretch-induced permeabilization are independent of the species of the osmolytes. There is certainly room for follow-up theoretical works and experimental characterizations of these physical quantities, to allow a more thorough physical understanding of the effects.

Analytical approximation of death rate One theoretical question remains. How does the system find its collective steady state and what determines the death rate?

One way of conceptualizing the dynamics of the system is mapping the problem onto a potential 𝑈(𝑐!"), where

d𝑐!" d𝑡= −𝑈>(𝑐!") + 𝐷𝜉(𝑡). (S10) In a physics setting, −𝑈>(𝑐!") would be the restoring force acting on 𝑐!". This approach is akin to the classical Kramers’ escape calculation, where a stochastic particle escapes from a potential

well. The reason why we map the stochastic problem onto the potential well is because we designed the simulation such that bacteria are (1) fluctuating around a low 𝑐!" during starvation and (2) to randomly and rapidly increase towards a high concentration, meaning lysis. This dynamic means that the potential has a local minimum at low 𝑐!", where noise 𝜉(𝑡) can push the cell out and across the barrier towards high 𝑐!" and thus lysis. This ‘hopping rate’ in the classic calculation is Kramers’ escape rate, which equals death rate in our case.

To understand the dynamics, we will discuss the shape of 𝑈. By looking at the zeros of 𝑈>(𝑐!") we can understand the maxima and minima of the system. For small 𝑐!",

𝑈>(𝑐!") ≈−𝑃𝑐%&' + 𝛼𝜙0𝑐!"𝛾 𝐾6 for 𝑐!" ≪𝑐%&', (S11) i.e., negative for 𝑐!" = 0, but increasing. 𝑈>(𝑐!") can become positive if the linear term outweighs the constant term before pumping is shut-off by stretch-activated permeability around 𝑐!" < 𝐾1. This the case for 𝑃𝑐%&'𝐾6 𝛼𝜙0𝛾 ⁄ > 𝐾1, which depends on death rate 𝛾.

In the regime of 𝑐!" ≈𝑐%&', 𝜙(𝑐!") = 0 and 𝑃= 𝑃0 + 𝑃1. Thus

𝑈>(𝑐!") ≈−(𝑃0 + 𝑃1)(𝑐%&' −c!") = 0 for 𝑐!" = 𝑐%&' (S12) At this zero, the second derivative 𝑈>>(𝑐!") = (𝑃0 + 𝑃1) > 0, meaning that it is always a minimum of 𝑈(𝑐!").

Thus, the potential 𝑈(𝑐!") will always have one zero at 𝑐%&' = c!", and can have in addition one minimum at a low concentration and a maximum at an intermediate concentration.

Kramers’ escape from the potential well If the potential has a minimum at low concentrations, then the noise-mediated escape from the minimum at concentration c)!" across the barrier at 𝑐)*? can be understood with Kramers’ escape theory 19,20. If the concentration is in a quasi-steady state at low 𝑐!", and the barrier 𝐸( = 𝑈(𝑐)*?) −𝑈(c)!") is bigger than the diffusion constant 𝐸( > 𝐷, then the escape rate can be approximated as

𝑘≈1 2𝜋[𝑈>>(c)!")|𝑈′′(𝑐)*?)|] 6 exp a𝐸( 𝐷b (S13) In our model we equate the escape rate and the death rate, 𝑘= 𝛾, meaning that any cell that crosses the barrier has irreversibly died. But because the potential itself depends on the death rate, this leads to the interesting system where the escape rate across the barrier determines the height of the barrier.

Emergence of a steady-state death rate and exponential decay The feedback loop in which the escape rate across the barrier affects the barrier height brings about a self-adjusting system with a unique steady-state death rate. We restrict ourselves here to cases where, in addition to the requirements for Kramers escape theory, we can assume that the concentrations at which the pseudo-potential achieves its minimum and maximum do not

significantly change with death rate and can be approximated as constants. While this assumption breaks down with very large fluctuations in the death rate, it is reasonable given the small fluctuations that usually occur.

We define the function

𝑓(𝑐in) ≡𝑃(𝑐!")(𝑐%&' −𝑐!") −𝑗.&). = −𝑈>(𝑐in). (S14) This means that Eq. S13 is equivalent to

𝑘≈1 2π [−𝑓′(cmin)𝑓′(𝑐max)] 6 exp f ∫ 𝑓(𝑐)d𝑐 :max :min 𝐷 h (S15)

Noting that form of 𝑗pump depends linearly on the death rate, we can define functions 𝑓influx and 𝑓pump independent of the death rate such that

𝑓(𝑐in) = 𝑓influx(𝑐!") −𝑓pump(𝑐!")γ. (S16) Then, if we define the constants

𝐴0 ≡−𝑓influx > (𝑐min), 𝐴1 ≡𝑓pump > (𝑐min), 𝐵0 ≡𝑓influx > (𝑐max), 𝐵1 ≡−𝑓pump > (𝑐max), 𝐶0 ≡ @ ∫ 𝑓influx(𝑐)d𝑐 :max :min , and 𝐶1 ≡ A ∫ 𝑓pump(𝑐)d𝑐 :max :min , (S17) we can rewrite the Kramers escape rate as

k ≈ 6B [(𝐴0 + 𝐴1γ)(𝐵0 + 𝐵1γ)] " # exp(C0 −C1γ). (S18) The physical constraints of the system can then impose qualitative restrictions on the behavior of the escape rate as a function of the death rate. Because we are working in a regime where 𝑐min, the equilibrium corresponding to healthy cells, is low enough that there is very little stretchinduced permeability while pumping is still increasing, we can conclude that 𝐴0 is positive since the permeability will remain relatively constant while the concentration gradient will decrease if the internal ion concentration increases, and 𝐴1 is positive since the pumping rate will increase with greater ion concentration. Similarly, since the maximum occurs where stretch-induced permeability is very high and pumping becomes more difficult, 𝐵0 and 𝐵1 are both positive. Finally, since influx and pumping are always positive whenever 𝑐in is positive, 𝐶0 and 𝐶1 must both be positive. Under these conditions, the graph of 𝑘 as a function of γ is always defined, infinitely differentiable, and positive for nonnegative γ, and it approaches zero as γ approaches infinity.

Steady-state death rates are found by finding values such that

𝑘(𝛾) = 𝛾. (S19) Using the expression for 𝑘 and rearranging, we find that this requirement is equivalent to

2π𝛾[(𝐴0 + 𝐴1γ)(𝐵0 + 𝐵1𝛾)]81/6 = exp(𝐶0 −𝐶1𝛾). (S20) Because

d dD o2πγ[(𝐴0 + 𝐴1γ)(𝐵0 + 𝐵1γ)]81/6p = B(6F$G$HF$G"IHF"G$I) [(F$HF"I)(G$HG"I)]%/# , (S21) which is always positive for nonnegative γ, which requires that an increasing function of γ must intersect with a decreasing function to achieve equilibrium. Furthermore, since the LHS is less than the RHS for very small γ and greater than the RHS when γ is large, there exists a unique death rate γ∗ at which these two curves intersect.

Under perturbations from the steady-state death rate γ∗, the system will adjust itself back toward equilibrium. The above analysis implies that 𝑘  >  𝛾 if 𝛾< 𝛾∗ and 𝑘 < 𝛾 if 𝛾> 𝛾∗, which means that the rate of escape from the pseudo-potential will correct itself toward γ∗ if the death rate at any moment is above or below the steady-state death rate. Thus, following random fluctuations or changes to the death rate by outside factors, the system will relax back into the steady-state equilibrium.

## References
1. Soupene, E. et al. Physiological Studies of Escherichia coli Strain MG1655: Growth Defects and Apparent Cross-Regulation of Gene Expression. J Bacteriol 185, 5611–5626 (2003). 2. Palacios, P., Vicente, M. & Sánchez, M. Dependency of Escherichia coli cell-division size, and independency of nucleoid segregation on the mode and level of ftsZ expression. Mol Microbiol 20, 1093–1098 (1996). 3. Csonka, L. N., Ikeda, T. P., Fletcher, S. A. & Kustu, S. The accumulation of glutamate is necessary for optimal growth of Salmonella typhimurium in media of high osmolality but not induction of the proU operon. Journal of Bacteriology 176, 6324–6333 (1994). 4. Basan, M. et al. Overflow metabolism in Escherichia coli results from efficient proteome allocation. Nature 528, 99–104 (2015).

5. Schink, S. J., Biselli, E., Ammar, C. & Gerland, U. Death Rate of E. coli during Starvation Is Set by Maintenance Cost and Biomass Recycling. Cell Systems 9, 64-73.e3 (2019). 6. Carpenter, A. E. et al. CellProfiler: image analysis software for identifying and quantifying cell phenotypes. Genome Biol 7, R100 (2006). 7. Bon, P., Maucort, G., Wattellier, B. & Monneret, S. Quadriwave lateral shearing interferometry for quantitative phase microscopy of living cells. Opt Express 17, 13080– 13094 (2009). 8. Liu, X., Oh, S., Peshkin, L. & Kirschner, M. W. Computationally enhanced quantitative phase microscopy reveals autonomous oscillations in mammalian cell growth. Proc Natl Acad Sci U S A 117, 27388–27399 (2020). 9. Barer, R. & Joseph, S. Refractometry of Living Cells : Part I. Basic Principles. Journal of Cell Science s3-95, 399–423 (1954). 10. Burton, R. F. The composition of animal cells: solutes contributing to osmotic pressure and charge balance. Comp Biochem Physiol B 76, 663–671 (1983). 11. Stein, W. D. Cell volume homeostasis: ionic and nonionic mechanisms. The sodium pump in the emergence of animal cells. Int Rev Cytol 215, 231–258 (2002). 12. Armstrong, C. M. The Na/K pump, Cl ion, and osmotic stabilization of cells. Proceedings of the National Academy of Sciences 100, 6257–6262 (2003). 13. Kay, A. R. How Cells Can Control Their Size by Pumping Ions. Frontiers in Cell and Developmental Biology 5, (2017). 14. Cadart, C., Venkova, L., Recho, P., Lagomarsino, M. C. & Piel, M. The physics of cell-size regulation across timescales. Nature Physics 15, 993–1004 (2019).

15. Johnson, R. M. Membrane stress increases cation permeability in red cells. Biophysical Journal 67, 1876–1881 (1994). 16. Geddes, D. M., Cargill, R. S. & LaPlaca, M. C. Mechanical Stretch to Neurons Results in a Strain Rate and Magnitude-Dependent Increase in Plasma Membrane Permeability. Journal of Neurotrauma 20, 1039–1049 (2003). 17. Slomka, N. & Gefen, A. Relationship Between Strain Levels and Permeability of the Plasma Membrane in Statically Stretched Myoblasts. Ann Biomed Eng 40, 606–618 (2012). 18. Yang, Y. et al. Temporal scaling of aging as an adaptive strategy of Escherichia coli. Science Advances 5, eaaw2069 (2019). 19. Kramers, H. A. Brownian motion in a field of force and the diffusion model of chemical reactions. Physica 7, 284–304 (1940). 20. Hänggi, P., Talkner, P. & Borkovec, M. Reaction-rate theory: fifty years after Kramers. Rev. Mod. Phys. 62, 251–341 (1990).

## Extracted citation anchors

- {{cite key="10.1038/s41567-024-02511-2" doi="10.1038/s41567-024-02511-2" text="10.1038/s41567-024-02511-2"}}
