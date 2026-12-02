---
title: "Metabolic limits on classical information processing by biological cells"
year: "2021"
doi: ""
source_format: "latex"
source_path: "levin_archive\papers\2021FieldsMetabolicLimitsOnClassicalInformationProcessingByBiolLatex"
quality: "ok"
quality_reasons: ""
license: ""
license_url: ""
license_source: "none"
redistribution: "unknown"
oa_status: ""
---

# Metabolic limits on classical information processing by biological cells


## Abstract

Biological information processing is generally assumed to be classical. Measured cellular energy budgets of both prokaryotes and eukaryotes, however, fall orders of magnitude short of the power required to maintain classical states of protein conformation and localization at the , fs scales predicted by single-molecule decoherence calculations and assumed by classical molecular dynamics models. We suggest that decoherence is limited to the immediate surroundings of the cell membrane and of intercompartmental boundaries within the cell, and that bulk cellular biochemistry implements quantum information processing. Detection of Bell-inequality violations in responses to perturbation of recently-separated sister cells would provide a sensitive test of this prediction. If it is correct, modeling both intra- and intercellular communication requires quantum theory.

**Keywords: Bioenergetics; Decoherence; Metabolism; Molecular dynamics; Protein conformation; Protein localization** 

## Introduction

Whether biological cells employ quantum coherence for information processing has been controversial since Schr "odinger {{cite key="schro:44" text="schro:44"}} introduced the idea. The question gained prominence when Hameroff and Penrose {{cite key="HP:96" text="HP:96"}} proposed that neuronal microtubules function as quantum computers and Tegmark {{cite key="tegmark:00" text="tegmark:00"}} countered that decoherence renders quantum computation in such systems infeasible; see {{cite key="hagan:02" text="hagan:02"}} {{cite key="mckem:09" text="mckem:09"}} for continuing discussion. Recent studies in quantum biology have largely focused on the role of single-protein scale coherence in photoreception and magnetoreception in a variety of systems (see {{cite key="arndt:09" text="arndt:09"}} {{cite key="lambert:12" text="lambert:12"}} {{cite key="melkikh:15" text="melkikh:15"}} for reviews). Both experimental reproducibility and theoretical interpretation remain significant sources of controversy {{cite key="cao:20" text="cao:20"}}.

Here we consider this question from the reverse direction: is it energetically feasible that all biological information processing is classical? While some still contest it {{cite key="nijhout:90" text="nijhout:90"}} {{cite key="longo:12" text="longo:12"}}, since the pioneering efforts of Turing {{cite key="turing:52" text="turing:52"}}, Polanyi {{cite key="polanyi:68" text="polanyi:68"}}, and Rosen {{cite key="rosen:86" text="rosen:86"}} among others, the idea that biological processes are at bottom informational has become commonplace. Such processes are generally considered both irreversible and classical, e.g. in analyses of variational free energy minimization underlying Bayesian optimization at multiple scales {{cite key="friston:13" text="friston:13"}}. Irreversibly encoding a classical bit has a free-energy cost of $ k_B T$ {{cite key="landauer:61" text="landauer:61"}} {{cite key="bennett:82" text="bennett:82"}} {{cite key="landauer:99" text="landauer:99"}}, $k_B$ Boltzmann's constant and $T$ temperature. A physical process $_i _j$ encodes one or more classical bits irreversibly whenever $_i$ cannot be recovered from $_j$. Measurements of cellular energy budgets can, therefore, place upper limits on the numbers of bits that physical states of biological cells can irreversibly encode. They thus provide a sensitive test of models based on classical information processing.

To investigate thermodynamic limits on classical encoding, we consider two models of cellular state for which supporting data are available: protein conformational state and protein localization state. These states are obviously relevant to all cellular information processing, including signal transduction and gene expression as well as general metabolism; limiting models of cellular information processing to these degrees of freedom therefore provides a lower limit on the energetic cost of classical encoding. We show that the energy budgets of both prokaryotic and eukaryotic cells are insufficient to classically encode bulk protein localization and conformation by factors of $10^13$ up to $10^19$. We conclude that decoherence and hence classicality is restricted to low-dimensional components of the bulk cellular state space, and argue from previous results that these classical components are localized to either the cell membrane or to intercompartmental boundaries within the cell. Boundaries, in other words, support classical communication, either within the cell or between the cell and its environment. Away from such boundaries, bulk cellular information processing operates without classical encoding, i.e. via thermodynamically reversible, unitary processes that preserve quantum coherence. We suggest that bulk coherence may be observable as entanglement between states of sister cells over macroscopic times following cell division.

## Decoherence sets the scale of classical encoding

Fully-classical information processing at the molecular scale clearly requires an effectively-classical cellular state. Proteins, nucleic acids, polysaccarides, and even smaller organic molecules are standardly represented as having specific, effectively-classical conformations and locations, e.g. in the context of molecular dynamics calculations {{cite key="zwier:10" text="zwier:10"}} {{cite key="vlachakis:14" text="vlachakis:14"}}. Molecular conformations and locations may evolve rapidly due to thermal noise at physiological temperature (for convenience we assume 310 K throughout) and may be unobservable except as samples from classical ensembles; however, this thermally-driven state change is represented as classical, thermodynamically irreversible mechanical motion, not as information-preserving unitary quantum evolution. Both the characteristic classical dissipation ($ t_diss$, ps to ns) and dynamic ($ t_dyn$, 10s of ps to ms) timescales {{cite key="zwier:10" text="zwier:10"}} {{cite key="henzler:07" text="henzler:07"}} are, in particular, assumed to be significantly larger than the decoherence timescale $ t_dec$ above which quantum coherence and hence thermodynamic reversibility is lost {{cite key="tegmark:00" text="tegmark:00"}}. 

Standard models of decoherence, and hence the transition from quantum to classical behavior, support the assumption of classical molecular states by predicting decoherence time scales well below the scale of biologically significant processes, i.e. predict $ t_dec << t_dyn$. We can, for example, estimate the collisional decoherence timescale:

 
 t_dec( x) = ^-1 ( x)^-2

for center-of-mass position decohence at the scale $ x$ using the long-wavelength limit for the scattering constant:

 
 = (8/3) ^-2 (N/V) (2 m)^1/2 a^2 (k_B T)^3/2

given by {{cite key="schloss:07" text="schloss:07"}}, Eq. 3.73. Here $N/V$ is the number density and $m$ the mass of scattering particles and $a$ is the radius of the scattering target. For a typical protein with geometric volume of roughly 50,000 m {{cite key="chen:15" text="chen:15"}} in a water environment, $ t_dec( x) 6 10^-19$ s for $ x = 1$ nm, consistent with Tegmark's estimate, via an electrostatic-interaction model, of nm-scale position decoherence timescales for single ions in a cellular environment on the order of $10^-20$ s at 310 K {{cite key="tegmark:00" text="tegmark:00"}}. As molecular conformation is a function of the relative positions at Angstrom scales of amino-acid side chains or other small moities, individual conformation-angle decoherence times $ t_dec( )$ for $ 10^$ can be expected to be roughly four orders of magnitude longer, i.e. in the fs range. For comparison, the time-energy uncertainty relation {{cite key="lloyd:00" text="lloyd:00"}} gives the minimum dissipation time scale at $ E_th = k_B T$ as $ t_diss / (2 E_th) 50$ fs, roughly the time scale of molecular-bond vibrational modes and considerably shorter than dynamical timescales relevant to side-chain motion or peptide-bond hinging {{cite key="zwier:10" text="zwier:10"}}.

Decoherence effectively constructs discrete classical configuration spaces that macromolecules traverse in timesteps of $ t_dec$. Each amino-acid side chain, in particular, explores $$-angle space in discrete units of $ $ in $$ fs time steps as shown in Fig. 1. Given $ t_dec( x) << t_dec( )$, this variation in conformation angles is independent of the much faster (attosecond) exploration of center-of-mass position space. Assuming independent peptide bonds, each individual angular evolution can be represented as a classical Markov process $_ij: _i _j$. In this picture, measurements of conformational state, e.g. by binding to an enzymatic reaction center, sample a classical ensemble $ _k $ of temporal width $ t_meas$ on the order of ns to $$s, i.e. $ t_meas >> t_dec$; averaging over this ensemble yields a coarse-grained, biologically-relevant outcome value $< >$. Classical molecular dynamics calulations at , fs scales model this Markovian evolution; the huge numbers of iterations needed to reach biologically-relevant time scales contribute to issues of both accuracy and feasibility {{cite key="zwier:10" text="zwier:10"}}.

In the opposite, quantum limit of no decoherence, an isolated degree of freedom $$ evolves as a superposition $ = _i _i _i$ under the action of a unitary propagator $_ (t)$. In this case, binding to an enzymatic reaction center with characteristic time $ t_meas$ introduces external interactions that effect decoherence, i.e. $ t_dec =_def t_meas$, to some particular outcome $_k$ with probability $|_k |^2$. Hybrid quantum mechanics/molecular mechanics (QM/MM) methods allow the treatment of small numbers of small molecules, e.g. water molecules and individual ions, as undergoing (approximately) unitary evolution within classical boundary conditions {{cite key="groenhof:13" text="groenhof:13"}}. The effective $ t_dec$ is the fs-scale time step with which the boundary conditions, and hence interactions with the classical simulation are updated.

For the interior of a cell to occupy an effectively classical state at the macromolecular scale, all interior macromolecular degrees of freedom must be simultaneously decoherent. Hence if $_cell$ is the cellular state at the macromolecular scale, any decomposition $_cell = _AB$ into interior compartments $A$ and $B$ must be separable, i.e. $_AB = _A _B$, and have entanglement entropy of zero. The small-molecule (e.g. water) components of the intracellular environment must, in this case, absorb coherence and transport it to the extracellular environment efficiently enough that all collections $A$ and $B$ of macromolecular degrees of freedom mutually decohere within a timescale $ t_dec (cell) << t_dyn$, the classical dynamic timescale. It is not, however, clear that this is the case. Straightforward models such as assume independent collisions, an assumption that the presence of highly-structured hydration layers {{cite key="mattos:02" text="mattos:02"}} {{cite key="levy:06" text="levy:06"}}, for example, renders unrealistic. Such models also assume a very low density and infrequent interactions of scattering centers, i.e they assume $ t_dec (cell) << t_dyn$ instead of demonstrating it. Finally, standard decoherence models are both local and assume a single, monolithic environment; they do not provide an explicit mechanism for ``exhausting'' quantum coherence from the local decohering environment to an external environment located a macroscopic distance, many orders of magnitude larger than the decoherence length, away from the site of decoherence.

An explicit model of bulk decoherence of the molecular state of an entire cell is not feasible. Our approach is instead to assume cellular-scale decoherence and hence effective classicality, and calculate the metabolic load required to maintain it. We obtain orders-of-magnitude discrepancies even with minimal models of macromolecular state, indicating that bulk cellular decoherence is not, in fact, energetically feasible.

## Empirical data fix protein state-space dimensions

The Boltzmann entropy, and hence Shannon information content {{cite key="shannon:48" text="shannon:48"}} of a state is determined not by the state itself, but by the number of possible states of the relevant degrees of freedom. The classical information content of a bulk cellular state at the molecular scale is, therefore, determined by the number of possible molecular configurations, summed over all of the molecules in the cell. As all known biochemical pathways involve both protein conformation and localization, these two classes of state variables provide a minimal model of macromolecular state. Maintaining this state within a small, homeostatic region of the available state space -- in particular, preventing the denaturing of proteins into conformations incompatible with their normal functions -- is one of primary energetic tasks of the cell, and is the task that is prioritized as resources become limited {{cite key="fuente:11" text="fuente:11"}} {{cite key="kerr:19" text="kerr:19"}}. Hence asking whether the cell can maintain a classical protein conformation and localization state at some given time scale is a criterial test: if it cannot, cellular information processing cannot be considered classical at that time scale.

We can, without loss of generality, treat state vectors as binary-valued and estimate their dimensionality $d$ in bits. The dimensionality $d$(Conform) of the conformational component of the protein state space can then be estimated as the average number of bits required to specify a single protein conformation times the number of proteins. Assuming an average length of 333 amino acids, specifying the conformation of a typical protein ab initio requires roughly $10^3$ bits {{cite key="fraenkel:93" text="fraenkel:93"}}; restricting each amino-acid side chain to one of three possible configurations would decrease this to an average of 10 bits/protein. The protein content of cells can be estimated roughly as 40 The dimensionality $d$(Local) of the localization component of the protein state space can be estimated from per-cell volume given an average protein volume of 50,000 {{cite key="chen:15" text="chen:15"}} as employed above. These estimates effectively assume that all proteins are cytosolic; as membrane-bound or other compartmentalized proteins must be actively transported to their functional locations, this is not an unreasonable assumption from a bioenergetic perspective. Mean values for prokaryotes are given in Table ; $d$(Local) is roughly two orders of magnitude below $d$(Conform) across taxonomic groups.

The total protein state space dimension $d$(Protein) is computed assuming that conformation and localization are independent. This is again an approximation, particularly for membrane-bound proteins. As seen below, however, even decreasing values of $d$(Protein) by an order of magnitude to account for non-independence would have no qualitative effect. 

Tables and summarize values for $d$(Conform), $d$(Local), and $d$(Protein) for a representative unicellular eukaryotes {{cite key="fenchel:83" text="fenchel:83"}} and for average adult human {{cite key="davies:13" text="davies:13"}} and adult human cerebellar and cortical neurons {{cite key="herculano:11" text="herculano:11"}}, respectively. Protein state spaces for eukaryotic cells are considerably higher than for prokaryotes, largely due to increased cell volume. Values for neurons are for total neuronal complement within anatomical compartments, and hence average over very large Purkinje and canonical cortical neurons and much smaller granular cells, astrocytes, etc.

Considering only protein conformation and localization clearly underestimates the dimensionality of the state space relevant to cellular information processing. Highly localized concentration gradients of Ca and other ions, cofactors such as adenosine and guanine triphosphate (ATP and GTP), and other small molecules also play significant roles in regulating cellular state {{cite key="clapham:95" text="clapham:95"}} {{cite key="york:06" text="york:06"}} {{cite key="rosenbaum:09" text="rosenbaum:09"}}, as does localized bioelectric state {{cite key="levin:12" text="levin:12"}}. Both the topological conformation and base-by-base inter-strand interaction states of nucleic acids are also significant, although typically on slower timescales {{cite key="kouzine:14" text="kouzine:14"}} {{cite key="klemm:19" text="klemm:19"}}. Hence using protein conformation and localization states to estimate the energetic cost of classical computation provides a lower limit only; more realistic values may be several orders of magnitude higher. 

## Cellular energy budgets cannot support molecular-scale classical computation

Classical computation requires updating a classical state, i.e. an $N$-bit string, on each computational clock cycle, independently of how many bits in the string change their values on each cycle. Computation at a clock frequency $f$ incurs a minimal unit-time energetic cost (i.e. power consumption) of $N f k_B T$ {{cite key="landauer:61" text="landauer:61"}}. Computing with 32 GB at a clock speed of 2.3 GHz at $T = 310$ K, for example, has a minimal cost of $$ 1.7 W, roughly 80 Tables , , and summarize mean per-cell power consumption measurements for representative prokaryotes {{cite key="makarieva:05" text="makarieva:05"}}, unicellular eukaryotes {{cite key="fenchel:83" text="fenchel:83"}}, and average adult human cells {{cite key="davies:13" text="davies:13"}} and adult human cerebellar and cortical neurons {{cite key="herculano:11" text="herculano:11"}}, respectively. On average, eukaryotes consume three or more orders of magnitude more power per cell than prokaryotes, a difference attributable to both larger size and the availability of mitochondria specialized for respiration {{cite key="lane:10" text="lane:10"}}. Neurons, particularly cortical neurons, consume considerably more energy than average human cells, consistent with the brain's use of roughly 20 As tables , , and indicate, cellular power consumption falls far short of that required to maintain a fully-classical, i.e. fully-decoherent state at the fs scale of molecular dynamics calculations or even the $$s scale of protein domain motions. Indeed the maximum classical computation rate $f_max$ achievable with the given power consumption falls short of 1 Hz by roughly $10^10$ for prokaryotes and small eukaryotic cells up to roughly $10^15$ for larger eukaryotic cells. Even altogether ignoring protein localization, none of the cell types examined can support fully classical encoding of protein conformational state at 1 Hz. We conclude that neither prokaryotes nor eukaryotes have the metabolic resources to support fully-classical information processing at the molecular scale. Requiring classical computation rates in the kHz range of typical inter- and intra-cellular signaling processes restricts encoded classical states, and hence decoherence, to components spanning only $10^-13$ to $10^-19$ of the available protein state space. The remaining components of the state space cannot undergo decoherence at kHz frequencies with the available metabolic resources.

## Classical encoding on intercompartmental boundaries

The most straightforward interpretation of tables , , and is that intracellular decoherence occurs not at the attosecond to fs time scales of molecular-scale fluctuations, but rather at the $$s to ms time scales of intercompartmental or intercellular information exchange. Assuming for simplicity that intercompartmental or intercellular information exchange in eukaryotes is mediated by transmembrane proteins, we can estimate the required classical-information encoding densities from transmembrane protein densities. The density of tyrosine kinase receptors is roughly 550 per $$m on human HeLa cells and 1300 per $$m on CCRF-CEM cells {{cite key="chen:17" text="chen:17"}}. Assuming $$ 10 pS conductance per channel {{cite key="negulyaev:00" text="negulyaev:00"}}, cortical neurons have between 5 (dendrites) and 250 (axon initial segment) Na channels per $$m {{cite key="kole:08" text="kole:08"}}. Retinal rod cells can have on the order of 25,000 rhodopsin molecules per $$m in their layered outer-segment membranes {{cite key="molday:15" text="molday:15"}}. Hence it seems reasonable to estimate on the order of $10^5$ to $10^6$ transmembrane proteins on the outer cell membrane of a typical human cell, with comparable densities on other eukaryotic cells. In the simplest model, each such protein encodes 1 bit per computational cycle.

Assuming spherical cells and power consumption from Tables , , and , the maximum numbers of bits that can be processed at 1 kH by typical prokaryotic and eukaryotic cells are shown as a function of surface area in Fig. 2. The data can be reproduced with a power law, bits(1 kH) = 100 + A, A the cell-surface area. Hence while the range for human cells (green) is consistent with the estimates above, processing power grows at a rate faster than linear in either external surface area ($$ A) or volume ($$ A), suggesting that classical information is also encoded at high densities on intercompartmental boundaries. 

Decoherence and hence classical encoding only at intercompartmental or intercellular boundaries is consistent with a model of bulk cellular compartments as weakly-interacting quantum systems occupying separable joint states. Under these conditions, the inter-compartment interactions can be viewed as einselecting {{cite key="zurek:03" text="zurek:03"}} {{cite key="zurek:05" text="zurek:05"}} a computational basis and holographically encoding eigenvalues in this basis on the inter-compartment boundary {{cite key="fm:20" text="fm:20"}} {{cite key="fgm:21" text="fgm:21"}}. Labelling the compartments $A$ and $B$ as above, we can write the interaction as:

 
H_AB = ^k k_B T^k _i^N ^k_i M^k_i,

where $k = A$ or $B$, the $M^k_i$ are $N$ Hermitian operators with eigenvalues in $ -1,1 $, the are such that , and ln 2 is an inverse measure of $k$'s thermodynamic efficiency that depends on the internal dynamics $H_k$. At each time step, $A$ and $B$ exchange $N$ bits of classical information specifying the current eigenvalue of $H_AB$, entirely independently of the bulk internal dynamics $H_A$ and $H_B$. These $N$-bit encodings constitute the only decoherent, classical information in the system. The energetic cost of computation is, in this case, only the energetic cost of classical encoding on the boundary; all information processing in each bulk compartment is unitary, implemented by the propagators $exp(-i/)H_k t$ and hence energetically free.

## Prediction: Entanglement between daughter cells

A model in which decoherence is localized to intercompartmental boundaries suggests a strong and potentially testable prediction: that internal, bulk states of daughter cells may remain entangled for macroscopic times following cell division. While long-lasting mirror symmetry of cytoskeletal components and hence motion patterns as well as cell-cycle correlation of sister cells has been observed {{cite key="albrecht:77" text="albrecht:77"}} and numerous examples of epigenetic inheritance {{cite key="jablonka:92" text="jablonka:92"}} {{cite key="cunliffe:15" text="cunliffe:15"}}, including epigenetic inheritance of organism-scale bioeletric state {{cite key="durant:17" text="durant:17"}} {{cite key="durant:19" text="durant:19"}} are now known, Bell-type experiments that directly test for state entanglement in recently-separated sister cells have not, to our knowledge, yet been performed. If coherence is preserved as the above analysis indicates, perturbations of bulk biochemical state, e.g. targeting intermediate components of signal transduction pathways, in one daughter cell can be expected to affect the behavior of the other, biochemically and bioelectrically isolated, daughter cell. In general, we may expect to observe correlations violating Bell-type inequalities {{cite key="bell:64" text="bell:64"}} between distal structures or behaviors in living systems. Such correlations may also be observable as Kochen-Specker contextuality {{cite key="kochen:67" text="kochen:67"}} {{cite key="mermin:93" text="mermin:93"}} or Leggett-Garg inequality {{cite key="emary:13" text="emary:13"}} violations in time-series data. Recent reports of Kochen-Specker contextuality, after correction for signalling, in human decision making {{cite key="cervantes:18" text="cervantes:18"}} {{cite key="basieva:19" text="basieva:19"}} support the feasibility of detecting such effects with appropriately-designed experiments. 

## Conclusion

Consistent with single-molecule decoherence models, cellular biochemistry is standardly represented as classical at the , fs scale of molecular dynamics calculations. We have shown here that cellular energy budgets cannot support bulk classicality at this scale. We suggest that biochemistry can only be treated as fully-classical at or near either the cell membrane or intercompartmental boundaries within the cell. We predict on this basis that bulk-state entanglement may be observable between recently-separated sister cells.

While we have focused here on the measured energy budgets of extant cells, it is tempting to speculate that exceeding the limits imposed by classical thermodynamics is central, and perhaps definitional, to life as a phenomenon. Searching for quantum effects in minimal, self-organizing biochemical systems {{cite key="engelhart:16" text="engelhart:16"}} {{cite key="damiano:20" text="damiano:20"}} may shed light on this possibility.

## Acknowledgements

M.L. gratefully acknowledges support by the Guy Foundation.

999

E. Schr "odinger, What is Life? Cambridge University Press, 1944.

S. Hameroff and R. Penrose, Math. Comput. Simul. 40, 453 (1996).

M. Tegmark, Phys. Rev. E 61, 4194 (2000).

S. Hagan, S. R. Hameroff & J. A. Tuszynski, Phys. Rev. E 65, 061901 (2002).

L. R. McKemmish et al., Phys. Rev. E 80, 021912 (2009).

M. Arndt, T. Juffmann & V. Vedral, HFSP J. 3, 386 (2009).

N. Lamber et al., Nature Phys. 9, 10 (2012).

A. V. Melkikh & A. Khrennikov, Prog. Biophys. Mol. Biol. 119, 137 (2015).

J. Cao et al., Science Adv. 6, eaaz4888 (2020).

H. F. Nijhout, Bioessays 12, 441 (1990).

G. Longo, P. A. Miquel, C. Sonnenschein & A. M. Soto, Prog. Biophys. Mol. Biol. 109, 108 (2012).

A. M. Turing, Phil. Trans. R. Soc. B 237, 37 (1952).

M. Polanyi, Science 160, 1308 (1968).

R. Rosen, in: J. L. Casti & A. Karlqvist (Eds.) Complexity, Language, and Life: Mathematical Approaches. Springer, 1986 (pp. 174–196).

K. J. Friston, J. R. Soc. Interface 10, 20130475 (2013).

R. Landauer, IBM J. Res. Devel. 5, 183 (1961).

C. H. Bennett, Int. J. Theor. Phys. 21, 905 (1982).

R. Landauer, Physica A 263, 63 (1999).

M. C. Zweir & L. T. Chong, Curr. Opin. Pharmacol. 10, 745 (2010).

D. Vlachakis et al., Adv. Prot. Chem. Struct. Biol. 94, 269 (2014).

K. A. Henzler-Wildman et al., Nature 450, 913 (2007).

M. Schlosshauer, Decoherence and the Quantum Origins of the Classical, Springer, 2007.

C. R. Chen and G. I. Makhatadze, BMC Bioinfor. 16, 101 (2015).

S. Lloyd, Nature 406, 1047 (2000).

G. Groenhof, Methods Mol. Biol. 924, 43 (2013).

C. Mattos, Trends Biochem. Sci. 27, 203 (2002). 

Y. levy & J. N. Onuchic, Annu. Rev. Biophys. Biomol. Struct. 35, 389 (2006).

C. Shannon, Bell Syst. Tech. J. 27, 379 (1948).

I. M. De La Fuente et al., PLoS ONE 6, e27224 (2011).

R. Kerr, S. Jabbari & I. G. Johnston, Nature Sci. Rep. 9, 20196 (2019).

A. S. Fraenkel, Bull. Math. Biol. 55, 1199 (1993).

B. Ho, A. Baryshnikova and G. W. Brown, Cell Syst. 6, 1 (2018).

R. Milo, BioEssays 35, 1050 (2013).

A. M. Makarieva, V. G. Gorshkov & B.-L. Li, Proc. R. Soc. B 272, 2219 (2005).

T. Finchel & B. J. Finlay, Microbial Ecol. 9, 99 (1983).

P. C. W. Davies, E. Rieper & J. A. Tuszynski, BioSystems 111, 1 (2013).

Herculano-Houzel, S. PLoS ONE 6, e17514.

D. E. Clapham, Cell 80, 259 (1995).

J. D. York, Biochem. Biophys. Acta 1761, 552 (2006).

D. M. Rosenbaum, S. G. F. Rasmussen & B. K. Kobilka, Nature 459, 356 (2009).

M. Levin, BioEssays 34, 205 (2012).

F. Kouzine, D. Levens & L. Baranello, Nucleus 5, 195 (2014).

S. L. Klemm, Z. Shipony & W. J. Greenleaf, Nat. Rev. Genet. 20, 207 (2019).

 
Intel Corp., https://ark.intel.com/content/www/us/en/ark/products/122590/intel-core-i3-7020u-processor-3m-cache-2-30-ghz.html

N. Lane & W. Martin, Nature 467, 929 (2010).

P. J. Magistretti & I. Allaman, Neuron 86, 883 (2015).

F. Hyder, D. L. Rothman & M. R. Bennett, Proc. Natl. Acad. Sci. USA 110, 3549 (2013).

M. P. Bordone et al., J. Neurochem. 151, 139 (2020).

Y. Chem et al., Chemistry 15, 5327 (2017).

Y. A. Negulyaev et al., J. Biol. Chem. 275, 40933 (2000).

M. H. P. Kole et al., Nat. Neurosci. 11, 178 (2008).

R. S. Molday & O. L. Moritz, J. Cell Sci. 128, 4039 (2015).

W. H. Zurek, Rev. Mod. Phys. 75, 715 (2003).

H. Ollivier, D. Poulin & W. H. Zurek, Phys. Rev. A 72, 042113 (2005).

C. Fields & A. Marcian `o, Quant. Rep. 2, 326 (2020).

C. Fields, J. F. Glazebrook & A. Marcian `o, Symmetry 13, 408 (2021).

G. Albrecht-Buehler, J. Cell Biol. 72, 595 (1977).

E. Jablonka, M. Lachmann & M. J. Lamb, J. Theor. Biol. 158, 245 (1992).

V. T. Cunliffe, WIRES Syst. Biol. Med. 7, 53 (2015).

F. Durant et al., Biophys. J. 112, 2231 (2017).

F. Durant et al., Biophys. J. 116, 948 (2019).

J. S. Bell, Physics 1, 195 (1964).

S. Kochen & E. P. Specker, J. Math. Mech. 17, 59 (1967).

N. D. Mermin, Rev. Mod. Phys. 65, 803 (1993).

C. Emary, N. Lambert & F. Nori, Rep. Prog. Phys. 77, 016001 (2013).

V. H. Cervantes & E. N. Dzhafarov, Decision 5, 193 (2018).

I. Basieva, V. H. Cervantes, E. N. Dzhafarov & A. Khrennikov, J. Expt. Psychol. Gen. 148, 1925 (2019).

A. E. Engelhart, K. P. Adamala & J. W. Szostak, Nature Chem. 8, 448 (2016).

L. Damiano & P. Stano, Front. Bioeng. Biotechnol. 8, 953 (2020).

## Bibliography

- {{cite key="schro:44" text="schro:44"}}  ().
- {{cite key="HP:96" text="HP:96"}}  ().
- {{cite key="tegmark:00" text="tegmark:00"}}  ().
- {{cite key="hagan:02" text="hagan:02"}}  ().
- {{cite key="mckem:09" text="mckem:09"}}  ().
- {{cite key="arndt:09" text="arndt:09"}}  ().
- {{cite key="lambert:12" text="lambert:12"}}  ().
- {{cite key="melkikh:15" text="melkikh:15"}}  ().
- {{cite key="cao:20" text="cao:20"}}  ().
- {{cite key="nijhout:90" text="nijhout:90"}}  ().
- {{cite key="longo:12" text="longo:12"}}  ().
- {{cite key="turing:52" text="turing:52"}}  ().
- {{cite key="polanyi:68" text="polanyi:68"}}  ().
- {{cite key="rosen:86" text="rosen:86"}}  ().
- {{cite key="friston:13" text="friston:13"}}  ().
- {{cite key="landauer:61" text="landauer:61"}}  ().
- {{cite key="bennett:82" text="bennett:82"}}  ().
- {{cite key="landauer:99" text="landauer:99"}}  ().
- {{cite key="zwier:10" text="zwier:10"}}  ().
- {{cite key="vlachakis:14" text="vlachakis:14"}}  ().
- {{cite key="henzler:07" text="henzler:07"}}  ().
- {{cite key="schloss:07" text="schloss:07"}}  ().
- {{cite key="chen:15" text="chen:15"}}  ().
- {{cite key="lloyd:00" text="lloyd:00"}}  ().
- {{cite key="groenhof:13" text="groenhof:13"}}  ().
- {{cite key="mattos:02" text="mattos:02"}}  ().
- {{cite key="levy:06" text="levy:06"}}  ().
- {{cite key="shannon:48" text="shannon:48"}}  ().
- {{cite key="fuente:11" text="fuente:11"}}  ().
- {{cite key="kerr:19" text="kerr:19"}}  ().
- {{cite key="fraenkel:93" text="fraenkel:93"}}  ().
- {{cite key="ho:18" text="ho:18"}}  ().
- {{cite key="milo:13" text="milo:13"}}  ().
- {{cite key="makarieva:05" text="makarieva:05"}}  ().
- {{cite key="fenchel:83" text="fenchel:83"}}  ().
- {{cite key="davies:13" text="davies:13"}}  ().
- {{cite key="herculano:11" text="herculano:11"}}  ().
- {{cite key="clapham:95" text="clapham:95"}}  ().
- {{cite key="york:06" text="york:06"}}  ().
- {{cite key="rosenbaum:09" text="rosenbaum:09"}}  ().
- {{cite key="levin:12" text="levin:12"}}  ().
- {{cite key="kouzine:14" text="kouzine:14"}}  ().
- {{cite key="klemm:19" text="klemm:19"}}  ().
- {{cite key="intel:18" text="intel:18"}}  ().
- {{cite key="lane:10" text="lane:10"}}  ().
- {{cite key="magistretti:15" text="magistretti:15"}}  ().
- {{cite key="hyder:13" text="hyder:13"}}  ().
- {{cite key="bordone:20" text="bordone:20"}}  ().
- {{cite key="chen:17" text="chen:17"}}  ().
- {{cite key="negulyaev:00" text="negulyaev:00"}}  ().
- {{cite key="kole:08" text="kole:08"}}  ().
- {{cite key="molday:15" text="molday:15"}}  ().
- {{cite key="zurek:03" text="zurek:03"}}  ().
- {{cite key="zurek:05" text="zurek:05"}}  ().
- {{cite key="fm:20" text="fm:20"}}  ().
- {{cite key="fgm:21" text="fgm:21"}}  ().
- {{cite key="albrecht:77" text="albrecht:77"}}  ().
- {{cite key="jablonka:92" text="jablonka:92"}}  ().
- {{cite key="cunliffe:15" text="cunliffe:15"}}  ().
- {{cite key="durant:17" text="durant:17"}}  ().
- {{cite key="durant:19" text="durant:19"}}  ().
- {{cite key="bell:64" text="bell:64"}}  ().
- {{cite key="kochen:67" text="kochen:67"}}  ().
- {{cite key="mermin:93" text="mermin:93"}}  ().
- {{cite key="emary:13" text="emary:13"}}  ().
- {{cite key="cervantes:18" text="cervantes:18"}}  ().
- {{cite key="basieva:19" text="basieva:19"}}  ().
- {{cite key="engelhart:16" text="engelhart:16"}}  ().
- {{cite key="damiano:20" text="damiano:20"}}  ().
