# The cellular Ising model: a framework for phase transitions in multicellular environments

### Marc Weber

### Javier Buceta

- Author information

- Article notes

- Copyright and License information

e-mail: jab614@lehigh.edu

Present address: Centre for Genomic Regulation (CRG), The Barcelona Institute of Science and Technology, Dr. Aiguader 88, Barcelona 08003, Spain.

Received 2015 Dec 21; Accepted 2016 May 19.

Published by the Royal Society. All rights reserved.

## Abstract

Inspired by the Ising model, we introduce a gene regulatory network that induces a phase transition that coordinates robustly the behaviour of cell ensembles. The building blocks of the design are the so-called toggle switch interfaced with two quorum sensing modules, Las and Lux. We show that as a function of the transport rate of signalling molecules across the cell membrane the population undergoes a spontaneous symmetry breaking from cells individually switching their phenotypes to a global collective phenotypic organization. By characterizing the critical behaviour, we reveal some properties, such as phenotypic memory and hypersensitivity, with relevance in the field of synthetic biology. We argue that our results can be extrapolated to other multicellular systems and be a generic framework for collective decision-making processes.

Keywords: quorum sensing, phase transition, biological stochasticity, multicellular environments

## 1. Introduction

The spontaneous collective order/coordination arising from the interactions between individual constituents, i.e. self-organization, is a driving principle in biology and Nature [ 1 – 3 ]. Recurrent examples at different spatio-temporal scales include the formation of the lipid bilayer, tissue and organ morphogenesis or flocking/herd behaviour. Focusing on self-organizing critical phenomena, phase transitions appear to be a driving force in some biological processes at the level of the organization of the cell. Thus, the membrane organization/patterning [ 4 – 6 ] or the segregation of P granules during asymmetric cell division [ 7 – 9 ] have been explained using liquid–liquid and liquid–gas analogies. However, bridging scales has been found to be arduous and, to the best of our knowledge, there are no examples of critical behaviour, à la physics, during the collective organization of living matter, i.e. in cell populations. Possible examples include the pancreatic islet excitability [ 10 ] or the behaviour of cancerous aggregates [ 11 ]. We stress that by ‘critical behaviour’ we mean the proved existence of formal properties such as critical points/exponents and universality classes [ 12 ]. Notably, in the context of cell populations these features of critical behaviour would imply the possibility of applying unifying levels of description, and thereby mechanisms. This would be especially relevant in cancer or developmental processes for understanding the behaviour of cell aggregates and fate determination. Moreover, additional characteristics, such as the resilience to noise or, in the case of continuous phase transition, memory effects (hysteresis), would provide interesting advantages in synthetic biology. Consequently, identifying and designing regulatory motifs leading to the collective organization of cell populations via canonical phase transitions is of major interest for both fundamental and applied research.

Here, as a proof of concept, we introduce a gene regulatory circuit that induces a continuous phase transition in bacterial cell colonies. We show by stochastic numerical simulations that this motif presents all the features à la physics of critical behaviour, including a spontaneous symmetry breaking that is robust to molecular noise and also shows phenotypic memory effects, i.e. hysteresis. Our design rationale is inspired by the Ising model, the prototypical example of continuous phase transitions in statistical mechanics to explain ferromagnetism [ 12 ]. Yet, the applicability of the Ising model to biological phenomena has been proved to be fruitful. Thus, the two exclusive states associated with the magnetic moment in the Ising model, spin up/down, can actually be extrapolated to the possible states of DNA regions occupied/non-occupied by transcription factors [ 13 – 15 ]. This has led to a number of applications in the context of gene regulation to explain the patterning of developing embryos [ 16 ], the role played by chromatin in gene regulation [ 17 ] or cell pluripotency [ 18 , 19 ]. Also, in the context of neuronal dynamics, mapping the spiking activity of a cell to a spin variable has led to studies for understanding the collective response of neurons [ 20 ]. Moreover, generalizations of the Ising model, such as the Potts model, are used to simulate the behaviour of cell aggregates/tissues [ 21 ]. In our case, we mimic the spin dynamics by making use of the toggle switch synthetic circuit. The latter implements two coupled negative feedback loops that drive the mutual repression of two genes: lacI and λ-cI . This circuit illustrates the cellular decision-making process and has been extensively studied [ 22 – 28 ]. The toggle switch exhibits a bistable behaviour over a wide range of parameter values with two distinct, not simultaneous, stable states: one with a ‘high’ expression level of lacI and ‘low’ expression level of λ-cI and vice versa. As for the switching dynamics between states, in the original experimental implementation of the circuit, these states show robustness to fluctuations and transitions between them are rare [ 22 ]. Thus, phenotypic flipping between states is achieved by using transient external signals (inducers) that change the activity of one of the two regulatory proteins [ 24 ]. Here, on the contrary, we exploit the noise-induced switching features of the toggle circuit when subjected to large levels of molecular noise, that is, when there is a low copy number of the two regulatory proteins. The latter can be experimentally achieved by different means such as modifying the affinity of the ribosome binding sites and/or modulating the so-called bursting size [ 29 ]. In fact, an intriguing question is how cells can robustly coordinate in a population in the presence of noise [ 30 – 32 ].

On the other hand, we couple the genetic dipoles, i.e. the toggle switches, at the multicellular level by means of the bacterial quorum sensing (QS) communication mechanism. The latter relies on diffusive signalling molecules, auto-inducers (AIs), which are transported, either actively or passively, in and out of the cell and drive the expression of target genes in a cell density-dependent manner [ 33 ]. When the cell density is ‘low’, AI concentration is kept low in the cells and in the extracellular medium and the positive feedback loop that ultimately produces more AI is not active; in contrast, when the cell density is ‘high’, the concentration of signalling molecules inside the cell increases, the positive feedback loop is active and there is both a reinforcement of the cell communication and the expression of downstream target genes. Many synthetic and natural systems based on this mechanism exhibit coordinated behaviour. Synthetic gene circuits have been synchronized by QS leading to the emergence of collective oscillations [ 34 , 35 ]. Also, by coupling cell density and cell motility using the QS mechanism cells exhibit spatio-temporal patterns [ 36 ]. In addition, previous work suggests that QS can coordinate a population of toggle switches [ 37 ], and experiments have demonstrated that the QS pathway can be used to select one state of the toggle switch at the population level [ 24 ]. Here, we extend these ideas and interface the toggle switch with two modified QS modules. Thus, we propose variants of the Lux and Las circuits where the AI synthase genes are placed under the control of the toggle switch repressors.

Importantly, the proposed circuit design rationale can be extrapolated to eukaryotic cells and other cell–cell communication mechanisms, e.g. ligand–receptor dynamics (see Discussion). Consequently, rather than a particular circuit, we introduce here a novel framework for understanding phase transitions in multicellular environments. Our results show that cells driven by this Ising-like regulatory circuit undergo a robust, noise-resilient, canonical continuous phase transition with well-defined critical properties. In addition, the cell colony exhibits phenotypic memory effects and hypersensitivity when external inducers unbalance protein production. Altogether, we introduce here a mechanism for collective cell organization that might also lead to applications in the field of synthetic biology.

The paper is organized as follows. In §2, we introduce the building blocks of the circuit design, their effective mathematical description and the observables for characterizing the critical behaviour. In §3, by using the analogies of our system with the Ising model, we show that the cell population exhibits a canonical continuous phase transition, phenotypic memory effects and hypersensitivity to external inducers. Finally, in §4, we elaborate on the limitations, extensions and consequences of our results and methodology, and summarize the main conclusions.

## 2. Modelling

### 2.1. The toggle switch as a genetic dipole

In dimensionless time units (protein lifetime units), the toggle switch dynamics for proteins U i (LacI) and V i ( λ -cI) at cell i ( i = 1, 2, …, N ) can be described by the reactions [ 22 , 27 , 38 ]

where is the gene regulatory function of species Z ( being the species concentration); α , β and K stand for the basal rate of expression, the maximal unrepressed regulated production rate and the concentrations of repressor protein leading to half-maximum repression, respectively. By setting the parameter values to α = 0.5 nM, β = 10 nM and K = 0.5 nM, the two possible stable phenotypic states are and the corresponding symmetric situation, . Taking into account that, in Escherichia coli cells , these concentrations correspond to approximately 0.5 and approximately 5 molecules per cell on average. These large intrinsic noise conditions lead to noise-driven transitions between s 1 and s 2 on a reasonable time scale [ 25 ] ( figure 1 ). As for the value of the Hill exponent used in our model, typical values used previously vary between 2 [ 38 ] and 4 [ 27 ]. Importantly, as long as the cooperativity is larger than 1, a bistable behaviour develops [ 22 ] and our results would remain qualitatively the same. The original experimental implementation of the toggle switch shows cooperativity exponents between 2 and 3 [ 22 ]. In our model, we have chosen the upper bound within those limits, 3.

#### Figure 1.

Concentrations of u (blue line) and v (green line) obtained by simulating a toggle switch, equation (2.1), using the Gillespie algorithm. The two possible stable phenotypic states, s 1 and s 2 , are and the corresponding symmetric situation, (dotted lines); around approximately 0.5 and approximately 5 molecules per cell on average. Under these large intrinsic noise conditions, the system behaves as a genetic ‘dipole’.

That is, the system behaves as a genetic ‘dipole’ switching between phenotypes s 1 and s 2 as time progresses. Bias between states can be achieved by means of external inducers that modify the production rate of one of the proteins [ 24 ]. This effect is mathematically described by modulating the basal production rate of U that can be either increased or decreased depending on an external signal, h : α u = α + h , where h ≥ − α . Unless otherwise stated, we assume a symmetric switch such that h = 0.

### 2.2. Interfacing the toggle switch with quorum sensing circuits

The translation of an Ising-like interaction mechanism into the logic of genetic regulation would mean that cells are able to ‘copy’ their phenotypic state into other cells. This is actually what the QS mechanism promotes by means of signalling molecules. Thus, we interface the toggle switch with modified Lux and Las circuits that place the AI synthase genes, luxI and lasI , under the control of the repressor molecules, U and V ( figure 2 ). Note that our design assumes a null Lux/Las pathways' crosstalk. We acknowledge the fact that recent results have shown that the latter exists [ 39 ]. However, experimental implementations of synthetic circuits containing both Lux and Las signalling mechanisms, and relying on the orthogonality of their pathways, show functionality [ 35 ]. Consequently, Lux/Las crosstalk is, at most, ‘mild’ and we neglect cross-reactivity in our design (see Discussion).

#### Figure 2.

The circuit includes three regulatory modules: toggle switch (module 1), modified LuxI/LuxR QS (module 2) and modified LasI/LasR QS (module 3). The modifications place the synthase genes, luxI and lasI , under the control of LacI ( U ) and λ -cI ( V ), respectively. The AI released reflects the phenotypic state of the toggle switch: large U / V promotes AI U /AI V to be exported to the environment and the repression of V / U and AI V /AI U . Likewise the importation of an AI signal drives the state of the switch accordingly: importation of AI U /AI V promotes large levels of U / V and the repression of V / U and AI V /AI U .

Note that in this circuit U promotes the expression of AI U by repressing V and AI V . By the same token, V promotes the expression of AI V by repressing U and AI U . At the same time, AI U stimulates U expression and, consequently, V repression (the opposite is true for AI V ). For example, cells in the high U /low V state would produce and release the AI U signal which, upon reaching other cells, would repress V and induce the expression of U , therefore promoting the same state in other cells. This enables a simplified and tractable mathematical description since the system behaves, effectively, as if U and V act both as auto-inducers and as responsible for the switching dynamics. By using this effective approach, we describe mathematically the regulatory motif by the reactions (in units of the degradation rates of U and V )

where D is the effective transport rate across the cell membrane, r = V cell / V ext is the ratio between the cell and the external volume, and U e and V e stand for the signalling molecules outside the cytoplasmic region. Note that, just by considering viscosity effects, the diffusion of signalling molecules through the cell membrane is, at least, one order of magnitude slower than the diffusion in the extracellular environment (much slower if transport is due to an active mechanism). Consequently, within the time scale of the transport through the cell membrane the spatial effects can be disregarded in our modelling as we can assume a homogeneous concentration in the extracellular environment. We point out that this approximation is valid in small cell colonies. However, in systems where signalling molecules have to cover long distances, then spatial effects are indeed relevant as revealed by the wave propagation phenomenon in synthetic oscillators synchronized by QS signalling [ 34 ].

In order to simplify, we have considered the degradation rate of the external molecules to be the same as that of the internal molecules. Moreover, in our mathematical description we assume that both QS modules and signalling molecules behave similarly. These simplifications would surely lead to quantitative disagreements when compared with actual experimental implementations of the circuit but, importantly, not to qualitative ones with regard to the underlying mechanism/phenomenology (see Discussion).

### 2.3. Control parameter

The usual way to reveal the existence of a phase transition is by plotting critical observables as a function of a control parameter. In the Ising model, the latter is, usually, the temperature: below a critical temperature there is a spontaneous symmetry breaking leading to an ordered phase where dipoles align parallel. Alternatively, the coupling intensity of spins can also be used as the control parameter: for a given fixed temperature, above a critical value of the coupling the phase transition develops [ 12 ]. The corresponding situations in the gene circuit would be either to decrease the intrinsic noise (the ‘temperature’) or to increase the transport rate across the cell membrane (the ‘coupling’). Here, we choose this second option for the sake of characterizing the critical value of the effective transport rate. However, to consider the transport rate as the control parameter leads to some caveats in regards of the independence of the control parameters and the effect of the system size growth.

First, in the Ising model, temperature and coupling are independent parameters but in the gene circuit intrinsic noise and transport rate are not. Transport allows molecules to move in and out the cell and, if varied, modifies the average concentration of proteins and, consequently, the intensity of the intrinsic noise. Yet, if the transport rate is our control parameter then the noise intensity, i.e. the ‘temperature’, must be kept constant. Thus, for being consistent with this scheme we need to modify the rates α and β when varying the transport rate in our simulations such that the same average concentration for the states s 1 and s 2 is maintained. In order to address this issue, we note that the set of rate equations (2.2) and (2.3) leads to the following deterministic description for the dynamics of the concentration of molecules inside cell i and in the extracellular environment:

By assuming a concentrated culture condition, that is, Nr = 1 (see below), and imposing that in the steady state and (the conditions for the symmetric stable state are the same), we obtain the following dependence of the production rates α and β as a function of the transport rate for maintaining the same average protein concentration as D varies:

and

Consequently and .

Second caveat: in the Ising model, the number of spins is kept constant but in the case of a cellular system, if no dilution protocols are implemented, the number of cells increases and that effectively modifies the transport rate. Note that the ratio of the external volume to the volume occupied by the cell population effectively modifies the transport rate (note that r = V cell / V ext appears in the transport reactions). In the following, when the number of cells in our simulations, N , is kept constant, we assume a crowded culture as stated above in order to get a reliable coupling between cells and we fix the ratio Nr = NV cell / V ext = 1. This corresponds to cell concentrations around . Cell densities of that magnitude can be observed in microfluidic traps [ 40 ] and can be maintained in time by dilution protocols driven by trap size constraints [ 41 , 42 ]. On the other hand, when the cell population is not kept constant but the colony size grows, the relation Nr = NV cell / V ext = 1 does not hold since the external volume continuously decreases as the volume occupied by the colony, , continually increases. Thus, as the colony grows, r increases and, even if D is kept constant, as happens in realistic conditions, the transport effectively increases as time progresses.

In our simulations, under growing conditions, individual cells are supposed to increase their volume as: being the volume of cell i at time t , τ i being its cell cycle duration. As for the dynamics of the cell cycle, our in silico experiments assume the cycle duration to be a random variable. Thus, the probability density for a cell to have a cycle of duration τ reads [ 43 ]:

where is the average cell cycle duration and σ τ = 10 min is its standard deviation. Note that there is a minimal duration of the cell cycle, . At division time, the cell cycle duration is reset and proteins are distributed binomially between daughter cells.

### 2.4. Observables and critical behaviour

As for the observables for characterizing the critical behaviour, by analogy with the Ising model, the local order parameter is defined as the ‘spin’, , where S i = + 1 when a cell is in the state s 1 and –1 when a cell is in the state s 2 . Accordingly, we define the global order parameter, M , as the average ‘magnetization’ [ 44 ], , where and stands for the average over time and experiments. A disordered phase corresponds to a situation where cells, at any given time, are equally distributed between s 1 and s 2 phenotypic states. On the other hand, a fully ordered phase corresponds to a symmetry breaking situation where and all cells are at either the s 1 or s 2 states. Following the Ising model, we define the ‘susceptibility’ as . The reduced control parameter is defined as , D c being the critical effective transport coefficient. Thus, is zero at the critical point and positive/negative in the disordered/ordered phase. Around , i.e. close to the critical point the following scaling relations hold for continuous phase transitions [ 44 ]:

and

where and are the rescaled magnetization and susceptibility, respectively. In the thermodynamic limit, the critical exponents, β and γ , are defined as a function of the reduced control parameter as

In practical terms, if the system size is small, the phase transition gets masked and it is difficult to establish precisely the location of the critical point. In these cases, the cumulant intersection method helps to locate the critical point without any previous knowledge of the critical exponents [ 45 ]. Thus, the Binder cumulant,

does not depend on the system size at the critical point. Moreover, as the system size goes to infinity, the Binder cumulant converges to the following values: and .

## 3. Results

### 3.1. A phase transition as a function of the transport rate

For the sake of characterizing the value of the critical transport rate, we perform stochastic simulations of the rate equations (2.2) and (2.3) using the Gillespie algorithm [ 46 ] for different fixed population sizes, from N = 50 to N = 10 3 cells, and compute M and χ as the transport rate, D , varies ( figure 3 ; electronic supplementary material). We set the parameter values as stated above and the initial condition corresponds to a situation where half the cells are at state s 1 and the other half at state s 2 . As D increases we observe a continuous phase transition from an unordered to an ordered state. As for the former, the genetic dipole in each cell switches as time progresses between s 1 and s 2 and, as a result, M is null and no global coordination develops. As for the ordered state, as D increases the communication mechanism elicits an emergent behaviour and cells ‘cooperate’ to align their phenotypes, resulting in an ergodicity breaking and a collective organization. The phenotype, either s 1 or s 2 , is selected randomly and depends on the particular realization of the molecular noise. The behaviour of M and χ reveals a continuous phase transition. The susceptibility presents a peak around the critical effective transport rate and as the population size increases the transition gets more abrupt and the peak diverges. Note that M reaches a maximum value that is slightly higher than 1. We attribute this to the fact that the positions of the stable states in stochastic systems differ from the positions of the deterministic stable states, as recently reported [ 32 ]. In order to characterize better the phase transition and the values of the critical exponents, we use finite-size scaling theory [ 44 ]. We locate the critical point in the thermodynamic limit using the cumulant technique, as shown in figure 3 : D c = 0.797. Taking into account the value of the degradation rate, corresponds to effective transport rates in the interval (10 −3 –10 −2 ) min −1 . Typical values of the passive transport rate of auto-inducers are around 10 min −1 [ 47 ], i.e. above D c .

#### Figure 3.

( a,e ) u protein concentration for a fixed cell population, N = 100, as a function of time. ( a ) If the value of the transport coefficient is below the critical value, , then each cell switches between s 1 and s 2 as time progresses. ( b ) If D > D c then cells are locked in one of the two possible phenotypes. Individual cell trajectories ( b,f ) reveal either the switching dynamics or the phenotypic locking depending on the membrane transport rate: u (blue line), v (green line). The dotted lines indicate the concentration of the two stable states as estimated by the deterministic model. The concentration of molecules in the extracellular medium ( c,g ), as well as the population-average concentration inside cells ( d,h ), also reveal the symmetry breaking event where one of the phenotypes is selected at the collective levels if D > D c . ( i ) By plotting the ‘magnetization’, M , and the ‘susceptibility’, χ (rescaled here by a factor of 150), as a function of the membrane transport coefficient, D , and for different cell population sizes, N , a continuous phase transition is revealed. ( j ) In order to identify the value of the transport coefficient where the transition takes place, we use finite-size scaling tools: by plotting the Binder cumulant, , for different population sizes we pinpoint the value of D where the phase transition occurs: .

Once we have established D c , a fit to the finite-size scaling relation reveals the value of the critical exponent ν ( figure 4 ): ν = 1.7 ± 0.2.

#### Figure 4.

( a ) Position of the susceptibility peak, , as a function of system size, N . ( b ) Height of the susceptibility peak, χ max , as a function of the system size, N . ( c ) Magnetization, M , at the critical point as a function of the system size, N . ( d,e ) Rescaled magnetization, ( d ), and rescaled susceptibility ( e ), using the values of estimated critical exponents.

Also, the height of the susceptibility peak depends on the system size as

where b is a constant. Fitting χ max to equation (3.1), we obtain γ = 0.8 ± 0.1 ( figure 4 ). Finally, the magnetization at the critical point as a function of N reads

where c is a constant. Data regression yields β = 0.1 ± 0.4 ( figure 4 ).

In summary, the critical exponents read ν = 1.7 ± 0.2, γ = 0.8 ± 0.1 and β = 0.1 ± 0.4.

In order to test the values of the critical exponents, by following equations (2.8) and (2.9), we collapse M and χ into single curves using different system sizes N ( figure 4 ).

We note that the critical exponents of the Ising model for a dimensionality larger than 3, i.e. as estimated by the mean-field theory, are [ 12 ] ν = 0.5, γ = 1 and β = 0.5.

We then conclude that the universality class of the phase transition is different from that of the Ising model. The latter can be explained in terms of the symmetries that are broken when a phase transition develops, i.e. different broken symmetries lead to different critical exponents [ 12 ]. In particular, in the Ising model, the symmetry that is broken corresponds to the spin inversion S i ↔ − S i . In our model, the latter is related to the symmetry that is actually satisfied by equations (2.4) and (2.5): the ‘replacement’ symmetry u ↔ v . Note in fact that equations (2.4) and (2.5) do not satisfy the inversion symmetry u ↔ − u and v ↔ − v . The development of a phase transition in our model ultimately requires the replacement symmetry to be broken and consequently the critical exponents are different.

### 3.2. Collective organization under exponential growth conditions

Once we have shown that the model undergoes a continuous phase transition as a function of the transport rate for a fixed population size, we explore the collective organization of cells under more realistic conditions when all parameters are fixed and cells constantly grow and divide. Thus, by using the same parameter values as above, but starting with a single cell in a volume of 600 µm 3 , we run stochastic simulations using a fixed transport rate D = 2 (above the critical point) and keep constant α and β during the whole simulation. In this case, as shown in figure 5 , the number of cells increases and, upon reaching a particular value, the ‘magnetization’ reveals the appearance of a global coordinated state where cells ‘align’ their phenotypes. The selected collective phenotype depends on the realization of the random processes ( figure 5 ). The critical system size, N c , satisfies that . At that point r = 1, i.e. the same value as in the simulations with a fixed-size population and the symmetry breaking emerges.

#### Figure 5.

( a,d ) Cell lineages of growing populations. The colour indicates the value of the concentration of U in both cases. As time progresses cells organize collectively through a continuous phase transition and the global phenotype is locked. The collective phenotype is selected at random and depends on the stochastic realization of the molecular noise and the randomness associated with the cell cycle duration (protein binomial partition). ( b,e ) The instantaneous magnetization shows large fluctuations when the colony size is small and relaxes to a null value when the colony is large enough and the ‘spins' average out. When the size of the population reaches the condition r = 1 (see c ), a phase transition develops, and .

### 3.3. Hypersensitivity and phenotypic memory

In the absence of an external field (i.e. inducer), the model satisfies the symmetry U ↔ V . Still, due to a spontaneous symmetry breaking phenomenon, one of the phenotypes, either ‘ U ’ or ‘ V ’ expression dominant, is eventually selected and locked at the collective level. The symmetry U ↔ V can be broken by means of external inducers/repressors that unbalance the protein production of U versus V . While the latter is not a key for driving a spontaneous symmetry breaking, it is important to study how the system behaves in case U and V are unbalanced. Importantly, the features of the response of magnetic systems under an external field are notable, hypersensitivity and hysteresis, and constitute the basis of important applications as memory devices. In this section, we investigate the properties of the proposed model under the effect of external inducers (either an activator or a repressor of U ) and consider the case α u = α + h , where h ≥ − α . By analogy with the response of the spins to an external magnetic field, we expect the response of the cells to the external inducer to be different whether the transport rate is either below, close to or above the critical point ( figure 6 ).

#### Figure 6.

as a function of the external signal, h 1 , for different transport rates: D = 0 (black line), D = 0.7 (orange line) and D = 1 (red and purple lines). Each inset shows, from top to bottom, the external signal h ( t ), the concentration of u for the cell population (100 cell sample and colour code as in figure 5 ), and the instantaneous magnetization m ( t ) as a function of time. Insets ( a – e ) time series for D = 0.7. Insets ( f , g ) time series for D = 1. The right-most inset in the main panel shows the results for D = 1 when h 1 varies continuously from –0.5 to 1 nM and back (purple line in main panel). The ‘magnetization’ shows a hysteresis loop revealing the phenotypic memory of the population with respect to the external inducer in the region −5 × 10 −2 nM > h > 5 × 10 −2 nM.

We run stochastic simulations of a population with N = 1000 cells. If D < D c the protocol for varying the external signal reads as follows. For 0 ≤ t < t 1 , the concentration of the external inducer is set to zero. At t 1 , the external inducer/repressor is added and we set h = h 1 to a constant value. The response of the cells, , is computed for for the range . As expected, if D < D c there is only one global phenotypic state for the population for every value of h 1 . For D = 0, there is no cell communication and the response is identical to the average of the response of a single cell. At h 1 = 0 nM, the cells randomly jump between the two stable states and the ‘magnetization’ is zero. When h 1 < 0 nM ( h 1 > 0 nM), the inducer introduces a bias in the switch and becomes negative (positive). The resulting curve is smooth and monotonous, indicating that the modulation of the inducer yields a smooth modulation of the phenotype. For D = 0.7, below the critical point, we observe the same qualitative behaviour as in the case D = 0. However, the ‘magnetization’ displays a sigmoidal shape that is more sensitive than the transport-less case. Thus, cell communication enhances the collective response: for h 1 = 0 nM, the slope of the response curve for the transport-less case is

a fourfold increase. For D = 1, above the critical point, cells are locked into the same phenotype and present a finite ‘magnetization’ in the absence of inducer as previously discussed ( figure 5 ). In this case, the external inducer is switched on at t 1 = 0, before the cell population chooses one of the two possible symmetry breaking states. Our results show that a bias in the production of U as low as 0.01 nM (–0.01 nM), i.e. a 2% perturbation with respect to the basal expression level, is enough to drive the symmetry breaking of the cell population to a positive (negative) state: hypersensitivity. Therefore, as in the case of the Ising model, we observe a discontinuity in the ‘magnetization’ in response to an external signal. Moreover, if we compute the response of the population to an external inducer that varies continuously between h = –0.5 nM and h = +1 nM and back we observe a hysteresis loop. That is, the collective response of the cell population displays memory effects and is different for the trajectory with increasing h from that with decreasing h ; namely, the cell population ‘remembers' its phenotypic state. The width of the loop, Δ h , depends on the rate of variation of h , γ . In the case shown in figure 6 , .

## 4. Discussion

Up to now it was shown to be difficult to span over scales and show that phase transitions can coordinate robustly the behaviour of living matter beyond the single cell scale. Here, we have shown that this mechanism can take place also in multicellular environments. This may be particularly important in the field of developmental biology, where the coordinated behaviour of cells requires a robust collective cell fate establishment. The so-called community effect in Xenopus shows that cells in multicellular organisms are able to differentiate together when producing and responding to a signalling factor [ 48 – 50 ]. Yet, regardless of recent advances [ 51 ], it is still an open question if this phenomenon can be explained using the critical phenomena formalism. Our work may shed light by identifying a minimal framework for phase transitions in cell groups.

Herein we have used a highly simplified and effective description in order to contain the computational complexity, restrict the number of parameters and make the problem as analytically tractable as possible. More realistic simulations of the circuit would need to include membrane transport rates that, while comparable, should be different for the auto-inducers; the same applies to the degradation rates, the behaviour of promoters and a myriad of other details and processes. However, our intention here is not to provide a precise quantification of a regulatory circuit but to unravel the logic of interactions that can lead to critical phenomena during the organization of living matter. Thus, we argue that regulatory interactions that, on one hand, lead to a dipole-like (i.e. dichotomous) behaviour and that, on the other hand, couple each state with the surrounding cells through an autocatalytic communication mechanism are prone to undergo a phase transition. We stress that the communication mechanism does not necessarily require long-range interactions such as those of QS in prokaryotes or morphogen diffusion in eukaryotes [ 52 ]. A phase transition develops in the Ising model as long as the dimensionality is larger than 1 [ 12 ]. Consequently, short-range interactions, e.g. ligand–receptor, that couple cells with their nearest neighbours, for example that of Delta-Notch, would also elicit a critical behaviour. The Delta-Notch case is particularly interesting due to its active role in a number of developmental processes patterning primordia and the fact that this interaction may lead to a dipole-like response such as that appearing in the lateral inhibition phenomenon [ 53 ]. Moreover, the critical exponents of phase transitions are very sensitive to the dimensionality of the system. Thus, the comparison between modelling and experimental realization of a regulatory circuit leading to a phase transition would in principle allow one to determine the effective range of interactions. In this regard, in the case of the circuit proposed herein, the QS mechanism shows long-range interaction due to fast diffusion of auto-inducers and hence high dimensionality. Here, as is usual when describing diffusive signals, we have assumed global coupling, i.e. ‘infinite’ dimensionality (mean-field approach). While it is plausible that the QS communication does not span the whole-cell colony we do not expect major discrepancies in the universality class since mean-field exponents apply as long as the dimensionality is larger than 3 [ 12 ]. Nonetheless, in other systems driven by short-range communication the estimation of the universality class would in principle allow one to establish the interaction range and clarify how many cells are effectively coupled. Even so, we acknowledge the fact that characterizing the universality class involves the controlled variation of parameters and that can be a cumbersome experiment to implement.

As recently reviewed [ 54 ], the QS mechanism provides huge possibilities for synthetic biology. As a contribution to that field, our regulatory design shows how cell communication can be used to build a robust, yet tunable, phenotypic memory at the level of a bacterial population. Thus, the response to external signals where the phenotype lags behind the actual value of inducers/repressors could be used in biosensors to record, for example, changes in the environment. In any case, we stress that a precise design of synthetic circuits using several QS pathways requires crosstalk to be minimized between signalling molecules. Here we have neglected the reported Lux/Las crosstalk [ 39 ] motivated by previous experiments that revealed a nugatory effect [ 35 ]. However, it is possible to include additional regulatory controls, e.g. an AND gate, to minimize cross-reactivity. Moreover, there are QS pathways that rely on different signals and show orthogonal signalling, such as that in Staphylococcus aureus [ 54 , 55 ]. Altogether, other alternatives to our design are possible. Yet, we believe that using here QS synthetic biology standards, as Lux and Las, and presenting a simpler, yet functional, circuit is more valuable and enlightening.

Finally, one of the analogies with the Ising model that we have exploited is the role of intrinsic fluctuations as an effective temperature. Such parallelism was introduced in the past to formalize the noisy dynamics of gene networks [ 56 ]. In the Ising model, temperature fluctuations allow the system to explore the different configuration states. Likewise, noise due to low copy numbers is here a driving force for cells to explore the phenotypic variability at the collective level. Note that if fluctuations were negligible then the cell population lacks ergodicity and the phase transition would not be possible. In that sense, the intrinsic noise plays a constructive role and the mechanism can be considered as a revisited example of ‘order through fluctuations' in the field of self-organization [ 57 ].

In summary, we have introduced a novel framework for understanding how phase transitions can be implemented in multicellular environments and drive a collective decision process. This framework goes beyond the particular regulatory example we have proposed or the cell types since phase transitions do not rely on specific details but on the components that define the core mechanism. Besides the importance of the latter, we also expect our work to be relevant for designing synthetic circuits and biosensors driven by two QS signals.

## Supplementary Material

## Acknowledgements

We thank Dr Jim Gunton for his helpful comments.

## Competing interests

We declare we have no competing interests.

## Funding

This work was partially supported by the Dolores T. and William E. Schiesser Faculty Fellowship (J.B.). M.W. was partially supported by an FPU fellowship (Ministry of Economy of Spain) for this research.

## References

- 1. Kauffman SA.
1993. 
The origins of order: self-organization and selection in evolution. Oxford, UK: Oxford University Press. [ Google Scholar ]

- 2. Feltz B, Crommelinck M, Goujon P (eds). 2006. 
Self-organization and emergence in life sciences. Synthese Library 331
Berlin, Germany: Springer. [ Google Scholar ]

- 3. Cornish-Bowden A, Cardenas ML. 
2008. 
Self-organization at the origin of life. J. Theoret. Biol.
252, 411–418. ( 10.1016/j.jtbi.2007.07.035) [ DOI ] [ PubMed ] [ Google Scholar ]

- 4. Simons K, Gerl MJ. 
2010. 
Revitalizing membrane rafts: new tools and insights. Nat. Rev. Mol. Cell Biol.
11, 688–699. ( 10.1038/nrm2977) [ DOI ] [ PubMed ] [ Google Scholar ]

- 5. Lingwood D, Simons K. 
2010. 
Lipid rafts as a membrane-organizing principle. Science
327, 46–50. ( 10.1126/science.1174621) [ DOI ] [ PubMed ] [ Google Scholar ]

- 6. Veatch SL, Cicuta P, Sengupta P, Honerkamp-Smith A, Holowka D, Baird B. 
2008. 
Critical fluctuations in plasma membrane vesicles. ACS Chem. Biol.
3, 287–293. ( 10.1021/cb800012x) [ DOI ] [ PubMed ] [ Google Scholar ]

- 7. Le Goff L, Lecuit T. 
2009. 
Developmental biology. Phase transition in a cell. Science
324, 1654–1655. ( 10.1126/science.1176523) [ DOI ] [ PubMed ] [ Google Scholar ]

- 8. Brangwynne CP, Eckmann CR, Courson DS, Rybarska A, Hoege C, Gharakhani J, Julicher F, Hyman A. 
2009. 
Germline P granules are liquid droplets that localize by controlled dissolution/condensation. Science
324, 1729–1732. ( 10.1126/science.1172046) [ DOI ] [ PubMed ] [ Google Scholar ]

- 9. Brangwynne CP.
2013. 
Phase transitions and size scaling of membrane-less organelles. J. Cell Biol.
203, 875–881. ( 10.1083/jcb.201308087) [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 10. Hraha TH, Westacott MJ, Pozzoli M, Notary AM, McClatchey PM, Benninger RKP. 
2014. 
Phase transitions in the multi-cellular regulatory behavior of pancreatic islet excitability. PLoS Comput. Biol.
10, e1003819 ( 10.1371/journal.pcbi.1003819) [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 11. Davies PC, Demetrius L, Tuszynski JA. 
2011. 
Cancer as a dynamical phase transition. Theoret. Biol. Med. Model.
8, 30 ( 10.1186/1742-4682-8-30) [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 12. Goldenfeld N.
1992. 
Lectures on phase transitions and the renormalization group. Boulder, CO: Westview Press. [ Google Scholar ]

- 13. Shea MA, Ackers GK. 
1985. 
The OR control system of bacteriophage lambda. A physical-chemical model for gene regulation. J. Mol. Biol.
181, 211–230. [ DOI ] [ PubMed ] [ Google Scholar ]

- 14. Buchler NE, Gerland U, Hwa T. 
2003. 
On schemes of combinatorial transcription logic. Proc. Natl Acad. Sci. USA
100, 5136–5141. ( 10.1073/pnas.0930314100) [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 15. Miękisz J, Szymańska P. 
2012. 
On spins and genes. Math. Appl. 40, 15–25. ( 10.14708/ma.v40i1.284) [ DOI ] [ Google Scholar ]

- 16. Parker DS, White MA, Ramos AI, Cohen BA, Barolo S. 
2011. 
The cis-regulatory logic of Hedgehog gradient responses: key roles for gli binding affinity, competition, and cooperativity. Sci. Signal.
4, ra38. ( 10.1126/scisignal.2002077) [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 17. Ishii H.
2000. 
A statistical-mechanical model for regulation of long-range chromatin structure and gene expression. J. Theoret. Biol.
203, 215–228. ( 10.1006/jtbi.2000.1081) [ DOI ] [ PubMed ] [ Google Scholar ]

- 18. Artyomov MN, Meissner A, Chakraborty AK. 
2010. 
A model for genetic and epigenetic regulatory networks identifies rare pathways for transcription factor induced pluripotency. PLoS Comput. Biol.
6, e1000785 ( 10.1371/journal.pcbi.1000785) [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 19. Hu Z, Qian M, Zhang MQ. 
2011. 
Novel Markov model of induced pluripotency predicts gene expression changes in reprogramming. BMC Syst. Biol.
5(Suppl 2), S8 ( 10.1186/1752-0509-5-S2-S8) [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 20. Schneidman E, Berry MJ, Segev R, Bialek W. 
2006. 
Weak pairwise correlations imply strongly correlated network states in a neural population. Nature
440, 1007–1012. ( 10.1038/nature04701) [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 21. Graner F, Glazier JA. 
1992. 
Simulation of biological cell sorting using a two-dimensional extended Potts model. Phys. Rev. Lett.
69, 2013–2016. ( 10.1103/PhysRevLett.69.2013) [ DOI ] [ PubMed ] [ Google Scholar ]

- 22. Gardner TS, Cantor CR, Collins JJ. 
2000. 
Construction of a genetic toggle switch in Escherichia coli . Nature
403, 339–342. ( 10.1038/35002131) [ DOI ] [ PubMed ] [ Google Scholar ]

- 23. Atkinson MR, Savageau MA, Myers JT, Ninfa AJ. 
2003. 
Development of genetic circuitry exhibiting toggle switch or oscillatory behavior in Escherichia coli . Cell
113, 597–607. ( 10.1016/S0092-8674(03)00346-5) [ DOI ] [ PubMed ] [ Google Scholar ]

- 24. Kobayashi H, Kærn M, Araki M, Chung K, Gardner TS, Cantor CR, Collins JJ. 
2004. 
Programmable cells: interfacing natural and engineered gene networks. Proc. Natl Acad. Sci. USA
101, 8414–8419. ( 10.1073/pnas.0402940101) [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 25. Warren PB, Rein ten Wolde P. 
2005. 
Chemical models of genetic toggle switches. J. Phys. Chem. B
109, 6812–6823. ( 10.1021/jp045523y) [ DOI ] [ PubMed ] [ Google Scholar ]

- 26. Tian T, Burrage K. 
2006. 
Stochastic models for regulatory networks of the genetic toggle switch. Proc. Natl Acad. Sci. USA
103, 8372–8377. ( 10.1073/pnas.0507818103) [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 27. Wang J, Zhang J, Yuan Z, Zhou T. 
2007. 
Noise-induced switches in network systems of the genetic toggle switch. BMC Syst. Biol.
1, 50 ( 10.1186/1752-0509-1-50) [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 28. Loinger A, Lipshtat A, Balaban N, Biham O. 
2007. 
Stochastic simulations of genetic switch systems. Phys. Rev. E
75, 1–14. ( 10.1103/PhysRevE.75.021904) [ DOI ] [ PubMed ] [ Google Scholar ]

- 29. Ozbudak EM, Thattai M, Kurtser I, Grossman AD, van Oudenaarden A. 
2002. 
Regulation of noise in the expression of a single gene. Nat. Genet.
31, 69–73. ( 10.1038/ng869) [ DOI ] [ PubMed ] [ Google Scholar ]

- 30. Weber M, Buceta J. 
2011. 
Noise regulation by quorum sensing in low mRNA copy number systems. BMC Syst. Biol.
5, 11 ( 10.1186/1752-0509-5-11) [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 31. Weber M, Buceta J. 
2013. 
Dynamics of the quorum sensing switch: stochastic and non-stationary effects. BMC Syst. Biol.
7, 6 ( 10.1186/1752-0509-7-6) [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 32. Weber M, Buceta J. 
2013. 
Stochastic stabilization of phenotypic states: the genetic bistable switch as a case study. PLoS ONE
8, e73487 ( 10.1371/journal.pone.0073487) [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 33. Bassler BL, Losick R. 
2006. 
Bacterially speaking. Cell
125, 237–246. ( 10.1016/j.cell.2006.04.001) [ DOI ] [ PubMed ] [ Google Scholar ]

- 34. Danino T, Mondragon-Palomino O, Tsimring L, Hasty J. 
2010. 
A synchronized quorum of genetic clocks. Nature
463, 326–330. ( 10.1038/nature08753) [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 35. Balagadde FK, Song H, Ozaki J, Collins CH, Barnet M, Arnold FH, Quake SR, You L. 
2008. 
A synthetic Escherichia coli predator-prey ecosystem. Mol. Syst. Biol.
4, 187 ( 10.1038/msb.2008.24) [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 36. Liu C, et al. 
2011. 
Sequential establishment of stripe patterns in an expanding cell population. Science
334, 238–241. ( 10.1126/science.1209042) [ DOI ] [ PubMed ] [ Google Scholar ]

- 37. Koseska A, Zaikin A, Kurths J, Garcia-Ojalvo J. 
2009. 
Timing cellular decision making under noise via cell-cell communication. PLoS ONE
4, e4872 ( 10.1371/journal.pone.0004872) [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 38. Frigola D, Casanellas L, Sancho JM, Ibanes M. 
2012. 
Asymmetric stochastic switching driven by intrinsic molecular noise. PLoS ONE
7, e31407 ( 10.1371/journal.pone.0031407) [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 39. Wu F, Menn DJ, Wang X. 
2014. 
Quorum-sensing crosstalk-driven synthetic circuits: from unimodality to trimodality. Chem. Biol.
21, 1629–1638. ( 10.1016/j.chembiol.2014.10.008) [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 40. Connell JL, Wessel AK, Parsek MR, Ellington AD, Whiteley M, Shear JB. 
2010. 
Probing prokaryotic social behaviors with bacterial ‘lobster traps’. mBio
1, e00202 ( 10.1128/mBio.00202-10) [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 41. Ferry MS, Razinkov IA, Hasty J. 
2011. 
Microfluidics for synthetic biology: from design to execution, vol. 497
Amsterdam, The Netherlands: Elsevier Inc. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 42. Prindle A, Samayoa P, Razinkov I, Danino T, Tsimring LS, Hasty J. 
2012. 
A sensing array of radically coupled genetic ‘biopixels’. Nature
481, 39–44. ( 10.1038/nature10722) [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 43. Canela-Xandri O, Sagues F, Buceta J. 
2010. 
Interplay between intrinsic noise and the stochasticity of the cell cycle in bacterial colonies. Biophys. J.
98, 2459–2468. ( 10.1016/j.bpj.2010.02.045) [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 44. Garcia-Ojalvo J, Sancho JM. 
1999. 
Noise in spatially extended systems. Berlin, Germany: Springer. [ DOI ] [ PubMed ] [ Google Scholar ]

- 45. Binder K.
1981. 
Critical properties from Monte Carlo coarse graining and renormalization. Phys. Rev. Lett.
47, 693–696. ( 10.1103/PhysRevLett.47.693) [ DOI ] [ Google Scholar ]

- 46. Gillespie DT, Hellander A, Petzold LR. 
2013. 
Perspective: Stochastic algorithms for chemical kinetics. J. Chem. Phys.
138, 170901 ( 10.1063/1.4801941) [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 47. Kaplan HB, Greenberg EP. 
1985. 
Diffusion of autoinducer is involved in regulation of the Vibrio fischeri luminescence system. J. Bacteriol.
163, 1210. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 48. Gurdon JB.
1988. 
A community effect in animal development. Nature
336, 772–774. ( 10.1038/336772a0) [ DOI ] [ PubMed ] [ Google Scholar ]

- 49. Gurdon JB, Tiller E, Roberts J, Kato K. 
1993. 
A community effect in muscle development. Curr. Biol.
3, 1–11. ( 10.1016/0960-9822(93)90139-F) [ DOI ] [ PubMed ] [ Google Scholar ]

- 50. Weston MJD, Kato K, Gurdon JB. 
1994. 
A community effect is required for amphibian notochord differentiation. Roux’ s Arch. Dev. Biol. 203, 250–253. ( 10.1007/BF00360520) [ DOI ] [ PubMed ] [ Google Scholar ]

- 51. Saka Y, Lhoussaine C, Kuttler C, Ullner E, Thiel M. 
2011. 
Theoretical basis of the community effect in development. BMC Syst. Biol.
5, 54 ( 10.1186/1752-0509-5-54) [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 52. Rogers KW, Schier AF. 
2011. 
Morphogen gradients: from generation to interpretation. Annu. Rev. Cell Dev. Biol.
27, 377–407. ( 10.1146/annurev-cellbio-092910-154148) [ DOI ] [ PubMed ] [ Google Scholar ]

- 53. Collier JR, Monk NAM, Maini PK, Lewis JH. 
1996. 
Pattern formation by lateral inhibition with feedback: a mathematical model of Delta-Notch intercellular signalling. J. Theoret. Biol.
183, 429–446. ( 10.1006/jtbi.1996.0233) [ DOI ] [ PubMed ] [ Google Scholar ]

- 54. Davis RM, Muller RY, Haynes KA. 
2015. 
Can the natural diversity of quorum-sensing advance synthetic biology?
Front. Bioeng. Biotechnol.
3, 1 ( 10.12970/2311-1755.2015.03.01.1) [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 55. Marchand N, Collins CH. 
2013. 
Peptide-based communication system enables Escherichia coli to Bacillus megaterium interspecies signaling. Biotechnol. Bioeng.
110, 3003–3012. ( 10.1002/bit.24975) [ DOI ] [ PubMed ] [ Google Scholar ]

- 56. Lu T, Hasty J, Wolynes PG. 
2006. 
Effective temperature in stochastic kinetics and gene networks. Biophys. J.
91, 84–94. ( 10.1529/biophysj.105.074914) [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 57. Nicolis G, Prigogine I. 
1977. 
Self-organization in nonequilibrium systems: from dissipative structures to order through fluctuations. New York, NY: Wiley. [ Google Scholar ]

## Associated Data

This section collects any data citations, data availability statements, or supplementary materials included in this article.

### Supplementary Materials