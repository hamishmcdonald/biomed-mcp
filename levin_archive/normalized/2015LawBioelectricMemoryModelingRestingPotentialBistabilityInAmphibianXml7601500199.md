---
title: "Bioelectric memory: modeling resting potential bistability in amphibian embryos and mammalian cells"
year: "2015"
doi: "10.1186/s12976-015-0019-9"
source_format: "xml"
source_path: "levin_archive\papers\2015LawBioelectricMemoryModelingRestingPotentialBistabilityIn.xml"
quality: "ok"
quality_reasons: ""
---

# Bioelectric memory: modeling resting potential bistability in amphibian embryos and mammalian cells

## Abstract

Bioelectric gradients among all cells, not just within excitable nerve and muscle, play instructive roles in developmental and regenerative pattern formation. Plasma membrane resting potential gradients regulate cell behaviors by regulating downstream transcriptional and epigenetic events. Unlike neurons, which fire rapidly and typically return to the same polarized state, developmental bioelectric signaling involves many cell types stably maintaining various levels of resting potential during morphogenetic events. It is important to begin to quantitatively model the stability of bioelectric states in cells, to understand computation and pattern maintenance during regeneration and remodeling.

To facilitate the analysis of endogenous bioelectric signaling and the exploitation of voltage-based cellular controls in synthetic bioengineering applications, we sought to understand the conditions under which somatic cells can stably maintain distinct resting potential values (a type of state memory). Using the Channelpedia ion channel database, we generated an array of amphibian oocyte and mammalian membrane models for voltage evolution. These models were analyzed and searched, by simulation, for a simple dynamical property, multistability, which forms a type of voltage memory.

We find that typical mammalian models and amphibian oocyte models exhibit bistability when expressing different ion channel subsets, with either persistent sodium or inward-rectifying potassium, respectively, playing a facilitative role in bistable memory formation. We illustrate this difference using fast sodium channel dynamics for which a comprehensive theory exists, where the same model exhibits bistability under mammalian conditions but not amphibian conditions. In amphibians, potassium channels from the Kv1.x and Kv2.x families tend to disrupt this bistable memory formation. We also identify some common principles under which physiological memory emerges, which suggest specific strategies for implementing memories in bioengineering contexts.

Our results reveal conditions under which cells can stably maintain one of several resting voltage potential values. These models suggest testable predictions for experiments in developmental bioelectricity, and illustrate how cells can be used as versatile physiological memory elements in synthetic biology, and unconventional computation contexts.

The online version of this article (doi:10.1186/s12976-015-0019-9) contains supplementary material, which is available to authorized users.

## Introduction

## Overview

It is well appreciated that the nervous system implements memory and information processing via electrical communication among its cells. However, bioelectric signaling is not restricted to excitable cells [{{cite key="CR1" doi="10.1089/ten.tea.2008.0080" pmid="18601591" label="1." text="Adams, 2008"}}, {{cite key="CR2" doi="10.1091/mbc.E13-12-0708" pmid="25425556" label="2." text="Levin, 2014"}}]. It has long been known that all kinds of cells both generate and are sensitive to ion currents and electric fields [{{cite key="CR3" label="3." text="Borgens et al., 1989"}}–{{cite key="CR7" label="7." text="Lund, 1947"}}], using some of the same ion channels and electrical synapses exploited by the CNS, but functioning on a much slower timescale. Recent data have shown that cellular resting potentials control cell behaviors such as proliferation, differentiation, and migration [{{cite key="CR8" doi="10.4161/cc.8.21.9888" pmid="19823012" label="8." text="Blackiston et al., 2009"}}–{{cite key="CR13" doi="10.1007/s12015-009-9080-2" pmid="19562527" label="13." text="Sundelacruz et al., 2009"}}]. Moreover, spatio-temporal gradients of resting potential (Vmem) are instructive, endogenous regulators of pattern formation *in vivo*, involved in oogenesis [{{cite key="CR14" doi="10.1186/s12861-015-0051-3" pmid="25591552" label="14." text="Kruger et al., 2015"}}, {{cite key="CR15" doi="10.1038/286084a0" pmid="7393329" label="15." text="Woodruff et al., 1980"}}], craniofacial patterning [{{cite key="CR16" doi="10.1002/dvdy.22685" pmid="21761475" label="16." text="Vandenberg et al., 2011"}}], left-right asymmetry [{{cite key="CR17" doi="10.1242/dev.02341" pmid="16554361" label="17." text="Adams et al., 2006"}}–{{cite key="CR19" doi="10.1159/000129628" pmid="18453744" label="19." text="Morokuma et al., 2008"}}], brain development [{{cite key="CR20" doi="10.1523/JNEUROSCI.1877-14.2015" pmid="25762681" label="20." text="Pai et al., 2015"}}], control of innervation [{{cite key="CR21" doi="10.1007/s13311-014-0317-7" pmid="25449797" label="21." text="Blackiston et al., 2015"}}], eye formation [{{cite key="CR22" doi="10.1167/iovs.08-2743" pmid="18836173" label="22." text="Nuckels et al., 2009"}}, {{cite key="CR23" doi="10.1242/dev.073759" pmid="22159581" label="23." text="Pai et al., 2012"}}], carcinogenesis/metastasis [{{cite key="CR24" doi="10.1242/dmm.005561" pmid="20959630" label="24." text="Blackiston et al., 2011"}}–{{cite key="CR26" doi="10.1016/j.canlet.2012.03.036" pmid="22484465" label="26." text="Yildirim et al., 2012"}}], regenerative polarity [{{cite key="CR27" doi="10.1016/j.chembiol.2010.11.012" pmid="21276941" label="27." text="Beane et al., 2011"}}], and size control [{{cite key="CR28" doi="10.1371/journal.pgen.1004080" pmid="24453984" label="28." text="Perathoner et al., 2014"}}]. Manipulation of stable bioelectric states has enabled control of stem cell function [{{cite key="CR29" doi="10.1089/scd.2010.0484" pmid="21126173" label="29." text="Lange et al., 2011"}}–{{cite key="CR31" doi="10.1089/ten.tea.2012.0425.rev" pmid="23738690" label="31." text="Sundelacruz et al., 2013"}}], induction of large-scale regenerative repair [{{cite key="CR32" doi="10.1242/dev.02812" pmid="17329365" label="32." text="Adams et al., 2007"}}, {{cite key="CR33" doi="10.1523/JNEUROSCI.3315-10.2010" pmid="20881138" label="33." text="Tseng et al., 2010"}}], and organ-level reprogramming *in vivo* [{{cite key="CR23" doi="10.1242/dev.073759" pmid="22159581" label="23." text="Pai et al., 2012"}}].

Bioelectric gradients control morphogenetic events, regulating cell behavior via changes in downstream gene expression and chromatin state [{{cite key="CR34" doi="10.1002/bies.201100136" pmid="22237730" label="34." text="Levin, 2012"}}, {{cite key="CR35" doi="10.1002/ar.22495" pmid="22933452" label="35." text="Tseng et al., 2012"}}]. This occurs via several known transducer mechanisms that convert changes in resting potential to second messenger and ultimately transcriptional responses. The voltage gradients themselves are regulated by two upstream pathways [{{cite key="CR36" doi="10.1089/soro.2014.0011" label="36." text="Mustard et al., 2014"}}]. One is the variable expression of ion channels within cells. However, there is another way for gradients to be established, which does not require pre-existing transcriptional drivers.

Significant spatio-temporal changes in cell voltage distributions can occur without changes in ion channel protein or mRNA levels. This is because ion channels are gated post-translationally: existing channels can open or close due to various physiological signals, even when the transcriptome and proteome had not changed. While this is an unexpected situation in a developmental or cell biology context, it is commonplace in neuroscience, since neural networks conduct spiking dynamics purely based on the physics of ion channel activity. Action potentials do not require regulation of channel expression and networks can conduct complex electrical behavior purely at a physiological level invisible to analysis of protein or mRNA levels. Much as occurs in the brain, non-neural cells can regulate their voltage potentials by post-translational gating of channels. The gating is driven by a range of physiological events, of which perhaps the most fascinating is cell membrane potential itself. Because channels are both gated by, and determine, resting potential, this situation opens the possibility of complex regulatory feedback loops with non-obvious behavior.

Understanding such bioelectric dynamics would facilitate the construction of comprehensive models of developmental patterning [{{cite key="CR37" doi="10.1016/B978-0-12-391498-9.00011-5" pmid="24512713" label="37." text="Chara et al., 2014"}}–{{cite key="CR39" doi="10.1103/PhysRevLett.114.138101" pmid="25884138" label="39." text="Werner et al., 2015"}}], the improvement of bioelectrical interventions for regenerative medicine applications [{{cite key="CR40" doi="10.1242/bio.20133665" pmid="23519324" label="40." text="Adams et al., 2013"}}–{{cite key="CR42" doi="10.4161/cib.22595" pmid="23802040" label="42." text="Tseng et al., 2013"}}], and the design of artificial constructs for synthetic bioengineering applications [{{cite key="CR36" doi="10.1089/soro.2014.0011" label="36." text="Mustard et al., 2014"}}, {{cite key="CR43" doi="10.1089/soro.2014.0014" label="43." text="Doursat et al., 2014"}}, {{cite key="CR44" doi="10.1007/s10439-013-0902-7" pmid="24006130" label="44." text="Kamm et al., 2014"}}]. Despite a wealth of information on the electrical properties of neurons, developmental bioelectricity is poorly understood at a quantitative level.

A key property of developmental bioelectricity is the ability of key cells to maintain specific levels of resting potential over time, changing them in response to physiological or genetic signals that trigger new phases of patterning [{{cite key="CR42" doi="10.4161/cib.22595" pmid="23802040" label="42." text="Tseng et al., 2013"}}, {{cite key="CR45" doi="10.1002/wsbm.1236" pmid="23897652" label="45." text="Levin, 2013"}}, {{cite key="CR46" doi="10.1146/annurev-bioeng-071811-150114" pmid="22809139" label="46." text="Levin et al., 2012"}}]. Unlike most neurons, somatic cells can occupy many different stable levels of Vmem [{{cite key="CR47" doi="10.1016/S0022-5193(86)80209-0" pmid="2443763" label="47." text="Binggeli et al., 1986"}}]; what features enable a given cell to maintain a specific Vmem range over time (stability) and to switch to a different discrete voltage level when suitably perturbed (lability)? Being able to write and re-write voltage states into cells is a key component of memory elements (e.g., flip-flops) in modern information-processing circuits, and underlies a basic mechanism of bioelectric signaling that could be widely exploited by evolution. Thus, a quantitative analysis of this kind of multi-stability is an important first step toward rational design of circuits with desired bioelectric behavior, and a key component to the formulation of quantitative, predictive models of morphogenetic events that include both physiological and transcriptional dynamics. To this end, here we present analyses designed to understand the voltage memory properties exhibited by two common model systems (mammalian cells and frog oocytes).

## Conductance models

Membrane potentials evolve in time due to currents that flow across the membrane through populations of ion channels, and these channel populations themselves activate or inactivate at rates that often depend on the membrane potential. Conductance models are systems of ordinary differential equations that allow one to simulate and interpret these interdependent processes. The elementary theory is due essentially to Hodgkin and Huxley [{{cite key="CR48" doi="10.1113/jphysiol.1952.sp004717" pmid="14946713" label="48." text="Hodgkin et al., 1952"}}], and recapitulated in some detail in Additional file 1: Section 1. The standard form for this system is in terms of current:1\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym}
 \usepackage{amsfonts}
 \usepackage{amssymb}
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 -C\frac{dV}{dt}={I}_{ext}+{\displaystyle \sum_i{g}_i\cdot \left(V-{E}_i\right)}−CdVdt=Iext+∑igi⋅V−Ei

where *i* indexes the ion channels, *C* is the membrane capacitance, *V* the membrane potential, *I**ext* a source of external current (e.g. a voltage clamp), and *E* the reversal potential of an ion channel. Each channel conductance *g**i* takes the form2\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym}
 \usepackage{amsfonts}
 \usepackage{amssymb}
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 g=\overline{g}{m}^a{h}^bg=g¯mahb

where *a* and *b* are natural numbers and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym}
 \usepackage{amsfonts}
 \usepackage{amssymb}
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \overline{g}g¯ is the maximal conductance for that channel. The functions *m*(*V*, *t*) and *h*(*V*, *t*) are themselves governed by the differential equations:3\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym}
 \usepackage{amsfonts}
 \usepackage{amssymb}
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\tau}_m\frac{dm}{dt}={m}_{\infty }-mτmdmdt=m∞−m4\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym}
 \usepackage{amsfonts}
 \usepackage{amssymb}
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\tau}_h\frac{dh}{dt}={h}_{\infty }-hτhdhdt=h∞−h

and the functions *x*∞(*V*) and *τ**x*(*V*) are experimentally determined (typically by voltage clamping; [{{cite key="CR49" doi="10.1113/jphysiol.1952.sp004718" pmid="14946714" label="49." text="Hodgkin et al., 1952"}}]). The steady-state activity *x*∞ is typically fit to a sigmoid function ranging the interval [0,1], and the relaxation time *τ**x* is usually approximately Gaussian (e.g. [{{cite key="CR50" label="50." text="Izhikevich, 2007"}}]). Together, these two functions describe the voltage-dependence of channel kinetics.

## Definition of bistability

A fixed point in voltage is a point at which \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym}
 \usepackage{amsfonts}
 \usepackage{amssymb}
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \frac{dV}{dt}=0dVdt=0, and such a point is called asymptotically stable (or an *attractor*) if, given a nearby initial voltage and time derivative thereof, the system always evolves toward that voltage value. When assessing stability by simulation, we will adopt a looser convention, saying a conductance model is bistable, or has two *memories*, if for all chosen initial voltages in the physiological range, the dynamics evolve toward one of two final voltages. Mono- and multistability are defined similarly.

## Timescales and phase portrait analysis

Some channel models are tractable to analytic methods that can guarantee multistability. To wit, the membrane timescale is \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym}
 \usepackage{amsfonts}
 \usepackage{amssymb}
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\tau}_{membrane}=\frac{{\overline{g}}_{leak}}{C}τmembrane=g¯leakC, corresponding to the relaxation time of a simple RC circuit with the leak channel as resistor and membrane as capacitor; so-called *fast* channel variables with *τ**x* < < *τ**membrane* are amenable to a reduction of variables *x*(*V*, *t*) ≈ *x*∞(*V*) [{{cite key="CR50" label="50." text="Izhikevich, 2007"}}]. When all channel variables are fast, the system can be expressed one-dimensionally as \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym}
 \usepackage{amsfonts}
 \usepackage{amssymb}
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \frac{dV}{dt}=f(V)dVdt=fV, and the dynamics are qualitatively captured by the phase portrait method illustrated in Fig. 2. One may verify by visual inspection that such systems have memories: those roots of *f*(*V*) where the slope \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym}
 \usepackage{amsfonts}
 \usepackage{amssymb}
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \frac{d}{dV}f(V)ddVfV is negative.

## Methods

## Importing channel data

The Channelpedia database [{{cite key="CR51" doi="10.3389/fninf.2011.00036" pmid="22232598" label="51." text="Ranjan et al., 2011"}}] contains a large number of models of voltage-gated ion channels derived from measurements in a variety of cell types and animals. Such a model typically consists of (at least) the constants *a*, *b* and the functions *τ**x*, *x*∞ as well as the temperature *T* at which the experiments to determine these were performed. We retrieved 45 of these ion channel models in ChannelML format; 17 of these channels were suitable for our purposes [{{cite key="CR52" doi="10.1126/science.2539643" pmid="2539643" label="52." text="Christie et al., 1989"}}–{{cite key="CR65" doi="10.1073/pnas.0305167101" pmid="14724293" label="65." text="Yu et al., 2004"}}]; see also Additional file 1: Section 2.3). It was necessary to make several corrections to database temperature values (Additional file 1: Section 2.1). We imported the channel data using the myokit toolbox [{{cite key="CR66" label="66." text="66."}}], which also serves as a Python interface to simulations using the CVODE library [{{cite key="CR67" doi="10.1145/1089014.1089020" label="67." text="Hindmarsh et al., 2005"}}].

## Construction of membrane models from ion channel models

## Temperature and reversal potential

The ion channel models were recalibrated to one of two sets of mock experimental conditions, the first of these matching an amphibian oocyte preparation at 23°C and the second matching a standard mammalian preparation at 36°C. Ion concentrations and reversal potentials are given in Tables 1 and 2, respectively. We rescaled *τ**x* for each channel to reflect the model temperature using the standard temperature coefficient *Q*10 = 3 (see Additional file 1: Section 2.2).Table 1Chemical gradients and reversal potentials for amphibian oocyte modelsIonIntracellular (mM)Extracellular (mM)Reversal potential (mV)Na+2110−19K+900.2−156Cl−6010.445Ca++0.50.2−12Na + K (for HCN channels)−78Table 2Chemical gradients and reversal potentials for mammalian cell modelsIonIntracellular (mM)Extracellular (mM)Reversal potential (mV)Na+1514560K+1455−89Cl−10125−67Na+ + K+ (for HCN channels)−15

## Membrane constants and channel timescales

We let the membrane capacitance *C* = 1 *μF*/*cm*2 and the leak conductance \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym}
 \usepackage{amsfonts}
 \usepackage{amssymb}
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\overline{g}}_{leak}=200\mu S/c{m}^2g¯leak=200μS/cm2, corresponding to a linear membrane time constant *τ**membrane* = 5 *ms*. Timescale ranges were computed for the transition region of all channel variables in the following way: the voltages at which *x*∞ = 0.05 and *x*∞ = 0.95 were computed, and *τ**x* was then evaluated at these voltages to obtain an effective timescale range for membrane variables. We classified as fast all variables whose effective timescale range fell below the membrane time constant (Table 3) non-leak channels had maximum conductance set to \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym}
 \usepackage{amsfonts}
 \usepackage{amssymb}
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 {\overline{g}}_i=2mS/c{m}^2g¯i=2mS/cm2: ten times the leak conductance.Table 3Simulated ion channelsChannelRemarksReferenceCav2.1Fast, Persistent[{{cite key="CR57" doi="10.1016/S0006-8993(00)03206-6" pmid="11164813" label="57." text="Miyasho et al., 2001"}}]Cav2.2[{{cite key="CR55" doi="10.1016/S0306-4522(97)00351-5" pmid="9607715" label="55." text="Huang et al., 1998"}}]Cav2.3[{{cite key="CR57" doi="10.1016/S0006-8993(00)03206-6" pmid="11164813" label="57." text="Miyasho et al., 2001"}}]Cav3.3[{{cite key="CR63" doi="10.1113/jphysiol.2006.114496" pmid="17082234" label="63." text="Traboulsie et al., 2007"}}]HCN1Persistent[{{cite key="CR58" doi="10.1046/j.1432-1327.2001.02036.x" pmid="11248683" label="58." text="Moosmang et al., 2001"}}]HCN2Persistent[{{cite key="CR58" doi="10.1046/j.1432-1327.2001.02036.x" pmid="11248683" label="58." text="Moosmang et al., 2001"}}]HCN3Persistent[{{cite key="CR58" doi="10.1046/j.1432-1327.2001.02036.x" pmid="11248683" label="58." text="Moosmang et al., 2001"}}]HCN4Persistent[{{cite key="CR58" doi="10.1046/j.1432-1327.2001.02036.x" pmid="11248683" label="58." text="Moosmang et al., 2001"}}]Kir2.1Fast activation[{{cite key="CR56" doi="10.1113/jphysiol.2005.085746" pmid="16109731" label="56." text="Makary et al., 2005"}}]Kv1.1[{{cite key="CR52" doi="10.1126/science.2539643" pmid="2539643" label="52." text="Christie et al., 1989"}}]Kv1.2[{{cite key="CR61" doi="10.1016/S0014-2999(96)00556-0" pmid="8957259" label="61." text="Sprunger et al., 1996"}}]Kv1.4[{{cite key="CR62" doi="10.1002/j.1460-2075.1989.tb08483.x" pmid="2555158" label="62." text="Stuhmer et al., 1989"}}]Kv1.6[{{cite key="CR54" doi="10.1002/j.1460-2075.1990.tb08299.x" pmid="2347305" label="54." text="Grupe et al., 1990"}}]Kv2.1[{{cite key="CR64" doi="10.1016/0896-6273(90)90082-Q" pmid="2206531" label="64." text="VanDongen et al., 1990"}}]Kv2.2[{{cite key="CR59" doi="10.1152/ajpgi.1998.274.5.G901" pmid="9612272" label="59." text="Schmalz et al., 1998"}}]Nav1.3Fast activation[{{cite key="CR53" doi="10.1523/JNEUROSCI.21-16-05952.2001" pmid="11487618" label="53." text="Cummins et al., 2001"}}]Nav1.6Fast, Persistent[{{cite key="CR60" doi="10.1523/JNEUROSCI.18-16-06093.1998" pmid="9698304" label="60." text="Smith et al., 1998"}}]See text for definition of fast variables and persistent channels

## Combinatorial model construction and simulation

We generated models in the form of Equations (1) through (4) for a number of combinations of ion channels. We adopt a summative notation to refer to models and model classes: for instance, one arbitrary channel coexpressed with a leak channel would be *X + leak* and pairs of arbitrary channels coexpressed with a leak channel and an inward rectifying potassium channel would be *X + Y + Kir2.1 + leak*. For each channel combination, we first simulated one continuous 30-s period divided into one–second epochs. Each epoch consisted of a 50 *ms* strongly-clamped (modeled at 1000 *mS*/*cm*2) voltage followed by a relaxation period of 950 *ms*. Voltages were clamped in the interval [−140 *mV*, 150 *mV*], descending with epoch, with a 10 *mV* difference between consecutive epochs. Channel combinations forming finite-state memories were then tabulated based on visual inspection of the simulation results.

## Comparison of Xenopus oocyte and mammalian cell models

We examined two basic model systems: mammalian cells and Xenopus oocytes, which are distinct due to quite different concentrations of ions inside the cells and in their respective culture media. The mammalian case will be most useful for human tissue bioengineering applications, as well as studies of channelopathy-induced birth defects [{{cite key="CR68" doi="10.1016/j.cdp.2006.06.002" pmid="16971052" label="68." text="Felipe et al., 2006"}}–{{cite key="CR70" doi="10.1016/j.ajhg.2014.12.011" pmid="25620207" label="70." text="Masotti et al., 2015"}}] and regenerative medicine approaches. The Xenopus model is particularly well-suited for mechanistic investigations into biophysical controls of pattern formation [{{cite key="CR20" doi="10.1523/JNEUROSCI.1877-14.2015" pmid="25762681" label="20." text="Pai et al., 2015"}}, {{cite key="CR21" doi="10.1007/s13311-014-0317-7" pmid="25449797" label="21." text="Blackiston et al., 2015"}}, {{cite key="CR40" doi="10.1242/bio.20133665" pmid="23519324" label="40." text="Adams et al., 2013"}}, {{cite key="CR71" doi="10.1186/gb-2001-2-10-reviews1029" pmid="11597339" label="71." text="Beck et al., 2001"}}, {{cite key="CR72" doi="10.3389/fphys.2014.00519" pmid="25646081" label="72." text="Chernet et al., 2015"}}], and frog oocytes are also an attractive substrate for unconventional computing or synthetic biology applications.

The channel models considered included four major families: HCN channels as well as voltage-gated sodium, potassium, and calcium channels. While the Xenopus embryo has abundant intracellular calcium, the internal calcium concentration in mammalian cells is typically low enough that depletion effects could introduce additional nonlinearities into the system’s behavior [{{cite key="CR73" label="73." text="Gerstner et al., 2002"}}, {{cite key="CR74" doi="10.1016/S0006-3495(99)77345-5" pmid="10096884" label="74." text="Egelman et al., 1999"}}]. However, calcium is not itself usually a voltage modifier because calcium channel expression is typically quite low compared to other channels. In fact, the classic squid giant axon model of Hodgkin and Huxley ignores calcium entirely and fits the data quite well. Unless calcium channels are overexpressed, changes in calcium concentration act as one of the many responses to Vmem state, alongside transduction mechanisms that include voltage-directed movement of serotonin and butyrate, activity of voltage-sensitive phosphatases, clustering of certain membrane proteins, etc. We therefore did not consider calcium channels in the mammalian models. HCN channels, while permeable to all cations, have conductances that were reported to vary with the type of transmitted ion [{{cite key="CR75" doi="10.1073/pnas.0305167101" pmid="14724293" label="75." text="Yu, 2004"}}]. Calcium conductance, in particular, was reported by these authors to be significantly lower than sodium or potassium conductance. We assume here that they conduct no calcium at all, but we note that simulations (not shown) suggested that HCN channels are more conducive to bistability with increased calcium conductance, at least in amphibian models.

## Results

## Nav1.6 + leak is bistable in mammalian models

We first investigated in some detail the known bistability in the mammalian Nav1.6 + leak model (*cf*. the Na,p + leak model so-called in [{{cite key="CR50" label="50." text="Izhikevich, 2007"}}]), both by simulation and through the phase portrait method. After the fast channel reduction, the model is:5\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym}
 \usepackage{amsfonts}
 \usepackage{amssymb}
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 -C\frac{dV}{dt}=\frac{{\overline{g}}_{Na}}{1+{e}^{-0.1565\cdot \left(V+17\right)}}\cdot \left(V-{E}_{Na}\right)+{\overline{g}}_{leak}\cdot \left(V-{E}_{leak}\right)+{I}_{ext}−CdVdt=g¯Na1+e−0.1565⋅V+17⋅V−ENa+g¯leak⋅V−Eleak+Iext

where *E**Na* = 60 *mV* and *E**leak* = − 67 *mV*. Transmembrane currents near one equilibrium are visualized directly in Fig. 1b, c and voltage evolution near clamp release is shown in Fig. 1d. The former illustrates one part of the simple underlying mechanism: at the high-voltage memory, the *Na* channels are largely open and overwhelm the leak channel current so that the voltage approaches the sodium reversal potential. At the low-voltage memory, the *Na* channels are closed, and the voltage approaches an equilibrium near the leak reversal. This system’s dynamics are further elucidated in the phase portrait in Fig. 2a, where the voltage evolves in the direction of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym}
 \usepackage{amsfonts}
 \usepackage{amssymb}
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \frac{dV}{dt}dVdt (black arrowheads). Two memory voltages may be ascertained from this diagram, and simulations from 30 clamped initial conditions (Fig. 2b) confirmed that voltages evolve toward one of these two equilibria. Thus, in mammals, if Nav1.6 and leak channels are the ion channels predominantly expressed in a cell, and if the sodium channels are overexpressed relative to the leak channels, one might expect two stable memory states: one near the sodium reversal and one near the leak reversal.Fig. 1Modeling of voltage stability for ion channel combinations. Our approach for retrieving, calibrating, and simulating is diagrammed in (**a**). Currents (suppresing a factor of 2) for an arbitrary ion channel are schematized geometrically in (**b**); inward or outward currents are represented by wedge areas inside or outside the circle, respectively (**c**) Currents diagrammed using the method illustrated in **b** at three voltages above (*top*), below (*bottom*) and at (*middle*) a stable equilibrium for the Nav1.6 + leak model system, in mammals, with a 10:1 ratio of maximal conductances between Nav1.6 and leak channels. Arrows indicate the direction of voltage evolution. Note that in these diagrams, *V* and *E* have been shifted by +150 mV to be strictly positive. **d** Simulations of voltage evolution in the mammalian Nav1.6 + leak model after a 50 *ms* initial voltage-clamping period, with corresponding currents as indicated in **c**Fig. 2Phase-space diagrams and simulations demonstrate Nav1.6 + leak is bistable for mammalian cells but not for amphibian oocytes. We compared the phase spaces and membrane voltage dynamics for the Nav1.6 + leak model (with 10:1 maximal conductance ratio) under mammalian and amphibian oocyte conditions. **a** Phase plane for the timescale-reduced Nav1.6 + leak model for mammals and **b** corresponding simulations of voltage evolution. **c** Phase plane of the same ion channels expressed in amphibian oocyte models with corresponding simulation in (**d**). Black arrows in (**a**) and (**c**) indicate the direction of voltage evolution. Red curves indicate dV/dt as a function of V for the combined system, while blue (resp. green) indicates dV/dt supposing the Nav1.6 channel (resp. leak channel) were expressed alone. In the simulations, 30 initial voltages were chosen ranging from −140 to 150 *mV* and clamped for 50 *ms* before release. The model is bistable in the mammalian case, but monostable in the amphibian case

## Nav1.6 + leak is monostable in amphibian oocyte models

We then examined the same model using amphibian oocyte reversal potentials *E**Na* = −19 *mV* and *E**leak* = 45 *mV*. Simulations at a number of initial conditions demonstrated the existence of only one stable fixed point, confirmed by the fact that Equation (1) has only one root with these reversal values (Fig. 2c, d). We conclude here that, unlike typical mammalian cells, amphibian oocytes will *not* exhibit bistability when Nav1.6 channels are overexpressed relative to leak channels, but rather will always evolve toward one fixed potential slightly above the sodium reversal.

## Mammalian models exhibiting bistability

We then searched for other ion channel combinations that would lead to multistable memories under mammalian ionic conditions by simulating all X + leak and X + Y + leak models. In the X + leak scenario, the only channel combination leading to bistability was the Nav1.6 + leak model above. Bistable channel sets in X + Y + leak models are shown in Table 4. Inclusion of Nav1.6 was necessary, but not sufficient, for bistability of all of these models: introducing certain potassium channels (*n.b.* we considered only those from the Kv1.x and Kv2.x families; see Section 2.3 in the Additional file 1) tended to disrupt bistability. Combinations X + Y + Nav1.6 + leak and X + Y + Z + Nav1.6 + leak did not lead to multistability with more than two memories. Bistability was preserved after introducing more channels in many cases, for instance in Kv1.1 + Nav1.6 + leak (Fig. 3a). Note that the convergence rate is slow in this case owing to the slow dynamics of the Kv1.1 channel. These simulations suggest that bistability may be experimentally realized in mammalian cells simply by increasing the expression of Nav1.6 channels.Table 4Channel sets forming bistable memories in mammalian cell models and corresponding memory lociX + Nav1.6 + leakMemory loci (mV)-−67,48HCN1−60,48HCN2−65,48HCN3−60,48HCN4−60,48Nav1.3−67,48Kv1.1−70,48Kv1.4−71,48Kv2.1−67,48Kv2.2−67,48Kir2.1−83,48Fig. 3Simulations demonstrating bistability in two mammalian models. We searched for voltage bistability in X + Y + leak mammalian models (10:10:1 maximal conductance ratio) by simulation. Two such channel combinations uncovered by this search were the **a** Kv1.1 + Nav1.6 + leak and **b** HCN1 + Nav1.6 + leak models. As before, simulations were initialized at 30 voltages ranging from −140 to 150 *mV* and clamped for 50 *ms* before release. In both of these models, voltages initialized in the physiological range converge on one of two locally stable voltages

## Amphibian models exhibiting bistability

We repeated the simulations from the previous section under amphibian oocyte conditions (Table 5). Kir2.1 in the amphibian case plays a very similar role to Nav1.6 in the mammalian case. Inward rectifying potassium channels formed memories when combined with a leak channel (Kir2.1 + leak; Fig. 4a). Among the channel pairs (X + Y + leak) we considered, the presence of inward-rectifying potassium channels was necessary, but again insufficient, for bistability. Here, the presence of other potassium channels had a strong tendency to disrupt bistability. Again, attempts to construct higher-order memories using 3-tuples of these channels with Kir2.1 (up to X + Y + Z + Kir2.1 + leak) did not yield any n-state memory with n > 2. Consideration of timescales pointed to a correspondence between fast channels and memory location in the amphibian case. When memory-forming pairs included a fast channel (indicated with an superscript ‘a’ in Table 5), one memory was found near the reversal potential of that channel’s corresponding ion (e.g. the Cav2.1 + Kir2.1 + leak model in Fig. 4b).Table 5Channel sets forming bistable memories in amphibian oocyte models and corresponding memory lociX + Kir + leakMemory Loci (mV)-−117,39Cav2.1a−117,−9Cav2.2−117,39Cav2.3−117,39Cav3.3−117,39HCN1−93,39HCN2−96,39HCN3−94,39HCN4−96,39Kv1.4−117,39Nav1.3−117,39Nav1.6a−117,–16aIndicates a fast channelFig. 4Simulations demonstrating bistability in three amphibian models. We searched for voltage bistability in X + Y + leak amphibian oocyte models (10:10:1 maximal conductance ratio) by simulation. Simulations were initialized at 30 voltages ranging from −140 to *150 mV* and clamped for *50 ms* before release. Three such channel combinations were the **a** Kir2.1 + leak, **b** Cav2.1 + Kir2.1 + leak, and **c** Cav2.2 + Kir2.1 + leak models. Note that Cav2.1 is a fast channel, and that A and C have effectively identical memory loci. In all of these models, voltages initialized in the physiological range converge on one of two locally stable voltages. The basins of attraction for these stable voltages are however, disconnected (in V), as initial hyperpolarization to –140 *mV* resulted in evolution to the higher-voltage memory

## Slow variables may lead to overshooting of nearby attractors

Importantly, the initial conditions that lead to particular equilibria do not always form connected regions in voltage space - in other words, after release, a clamped system need not evolve to the nearest voltage memory but instead may deterministically overshoot a nearby attractor due to the presence of slow variables (Figs. 3b, 4a, 6c). If these models were reproduced to reasonable accuracy, driving a system toward a low voltage (for instance by opening a strongly expressed light-sensitive potassium channel population; see, e.g. [{{cite key="CR76" doi="10.1152/jn.00251.2011" pmid="21525363" label="76." text="Fortin et al., 2011"}}]) should cause the system to jump to a high-voltage memory, rather than the nearby low-voltage memory, after cessation of the driving current.

## Channel combinations not exhibiting multistability

For completeness, we remark on some channel combinations where multistability did not occur, or where convergence was not observed or inferable within a 10 *s* timeframe. A majority of these were monostable, e.g. the system in Fig. 5a, where slow channel activation and inactivation led to a transient depolarization but eventual convergence on equilibrium. Other models, however, did not appear to converge on any particular asymptotically stable equilibrium, a phenomenon that often occurred in the presence of Kv channels in amphibian models (see e.g. Fig. 5b). Indeed, with the exception of Kv1.4, Kv channels always disrupted bistability in amphibian models and often disrupted bistability in mammalian models as well. This points to a heuristic where suppression of Kv channels should in general aid in the experimental realization of membrane potential multistability.Fig. 5Examples of simulations not exhibiting bistability. We examined instances of models generating non-bistable behavior in the X + Y + leak amphibian case (10:10:1 maximal conductance ratio). Simulations were initialized at 30 voltages ranging from −140 to 150 *mV* and clamped for 50 *ms* before release. **a** The Kv1.2 + Kir2.1 + leak model exhibits a hyperpolarization-evoked transient caused by clamping at –140 *mV*. **b** The Cav2.2 + Kv2.2 + leak model does not appear to be asymptotically stable

## Reversible switching between memory loci

Finally, we illustrate controlled switching between stable memories, as might be experimentally realized by sequences of applied transient currents. Here, we simulated one continuous 3.5 s period divided into 700 *ms* epochs. In each epoch, the voltage was clamped for 200 milliseconds and released for 500 milliseconds, with the following sequence of clamped voltages chosen, in *mV*: −140, −70, 0, −100, −30. As above, the membrane potential rapidly evolves to stable fixed points after the clamp is released (Fig. 6), demonstrating that it is possible to reversibly drive the voltage from one attractor to the other, implementing a true memory element.Fig. 6Switching between stable voltages. We simulated a sequence of voltage clamps at the following values: −140 *mV, −*70 *mV*, 0 *mV, −*100 *mV, −*30 *mV*, for several models: **a** mammalian Kir2.1 + Nav1.3 + leak, **b** mammalian Nav1.3 + Nav1.6 + leak, **c** amphibian oocyte Kir2.1 + Nav1.3 + leak, and **d** amphibian oocyte Nav1.3 + Nav1.6 + leak. Clamping periods are in yellow and phase-space diagrams are overlaid, with the grey line indicating *dV*/*dt* = 0 (see also Fig. 2). In the bistable models (**b** and **c**) the current introduced by the voltage clamp may be seen to act as a switch between stable equilibria, while in the monostable models (**a** and **d**), releasing the clamp always leads to the same equilibrium point

## Discussion

Bistability has been described previously [{{cite key="CR50" label="50." text="Izhikevich, 2007"}}, {{cite key="CR77" doi="10.1021/jp508304h" pmid="25286866" label="77." text="Cervera et al., 2014"}}–{{cite key="CR82" doi="10.1113/jphysiol.2001.013136" pmid="11882679" label="82." text="Williams et al., 2002"}}], although data have been focused on neurons. Our findings extend prior knowledge not only by examining a much larger array of ion channels, but also by comparing the contributions of these channels to bistability in both amphibian oocytes and mammalian systems beyond neurons. In so doing, we highlight a major difference in voltage dynamics between these classes arising due to differences in reversal potential loci. The work we have presented here may also be seen as a rough guide for the synthesis of cells capable of bistable voltage patterning through appropriate choices of ion channel expression.

Although our models assert a specific 2 *mS*/*cm*2 maximal conductance for its nonleak ion channels and a 10:1 nonleak to leak conductance ratio, our results are likely to hold approximately when either Nav1.6 or Kir2.1 channels are overexpressed relative to a cell’s other ion channels, although the values of *V**mem* may differ. We furthermore expect that small differences in reversal potentials should not make a major difference in stability properties (e.g. in Fig. 2, changing a reversal potential by a few millivolts will not affect the number of roots); the profound difference seen between amphibian oocyte and mammalian models is not due to minute differences in reversal potentials; the reversal potentials for mammals and frog oocytes are not even in the same *order*.

Interestingly, the specific channels we identified are already implicated in examples of bioelectric control of patterning. For example, Kir2.1 is known to regulate muscle cell differentiation [{{cite key="CR83" doi="10.1242/dev.011387" pmid="18216177" label="83." text="Hinard et al., 2008"}}–{{cite key="CR86" doi="10.1093/hmg/ddu462" pmid="25205110" label="86." text="Sacco et al., 2014"}}] and craniofacial patterning (being responsible for Andersen Tawil Syndrome and its craniofacial deformities [{{cite key="CR87" doi="10.1242/dev.078592" pmid="22949619" label="87." text="Dahal et al., 2012"}}–{{cite key="CR89" doi="10.1007/s00424-010-0820-6" pmid="20306271" label="89." text="Tristani-Firouzi et al., 2010"}}]). Likewise, the NaV1.6 channel is implicated in neural development [{{cite key="CR90" doi="10.1016/j.neuron.2013.09.012" pmid="24139034" label="90." text="Black et al., 2013"}}–{{cite key="CR92" doi="10.1242/dev.02559" pmid="16943272" label="92." text="Pineda et al., 2006"}}].

The ion channels we have simulated, of course, do not represent channels in totality, and our work highlights the need for further contributions to databases such as Channelpedia; Nav1.2 and Nav1.5, for instance, are also strongly implicated in patterning [{{cite key="CR33" doi="10.1523/JNEUROSCI.3315-10.2010" pmid="20881138" label="33." text="Tseng et al., 2010"}}] and cellular controls [{{cite key="CR93" doi="10.1016/j.ejphar.2009.08.040" pmid="19835862" label="93." text="Onkal et al., 2009"}}–{{cite key="CR95" doi="10.1007/s10549-012-2102-9" pmid="22678159" label="95." text="Yang et al., 2012"}}] but not found in this database. More complete repositories of channel models should facilitate further discoveries based on combinatorial approaches such as this one. However, given the set we have simulated, the relative rarity of channels capable of generating bistable voltage patterns raises the possibility that three- and higher-fold stability is *not possible* for uncoupled cells in uniform bath conditions without the aid of regulatory processes or modulators that alter the level of ion channel expression or efficacy. This hypothesis would be falsified if a combination of fast ion channels could be found such that the Equation (1) has 5 or more zero crossings with derivatives of alternating sign. If membrane voltage multistability indeed represents a switch affecting cell metabolism, then a deeper search for higher-fold stability would certainly be worthwhile. This, however, may depend on the relative expression levels of different ion channel populations. Maximizing the number of memories for an arbitrary set of fast ion channel models is equivalent to the following optimization problem: \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym}
 \usepackage{amsfonts}
 \usepackage{amssymb}
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \underset{\overline{\mathbf{g}}}{ \arg \max}\left|r\left(f\left(V,\overline{\mathbf{g}}\right)\right)\right|argmaxg¯|rfVg¯|, where *f* is the right hand side of equation (1), \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym}
 \usepackage{amsfonts}
 \usepackage{amssymb}
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \overline{\mathbf{g}}g¯ is a vector of maximal conductances, and |*r*(⋅)| counts the real roots of a function.

However, it is not necessary that individual cells shoulder all the burden for multistability. Given that evidence indicates many locally stable voltages existing concurrently in frog embryos, it is likely that gap-junction coupling plays a much larger role *in vivo* than in the relatively simple ion channel dynamics we have depicted here. Moreover, the memories we have approached here are fixed points: zero-dimensional subspaces of the phase space. There is certainly no reason that higher-dimensional attractors - stable voltage oscillations, for instance - should not also be considered as candidates for functional memories, although the means of transduction between membrane potential oscillations and cell metabolic processes is less obvious. Finally, it should be noted that *in vivo*, some cells are able to regulate both internal and external ion levels as well as the complement of ion channels, allowing them to fine-tune the stability points of any voltage memories. Future studies must examine the constraints and capabilities of such self-tuning electric networks in the context of multicellular tissues.

Our analysis has specified some conditions under which stable voltage memories can exist. We have also identified specific ion channels that can form the elements of a synthetic biology toolbox for implementing rewritable bioelectric memories. Moreover, our analyses have yielded a number of surprising findings that should be kept in mind when formulating models of developmental bioelectric patterns or exploiting voltage states in bioelectricity. Foremost is the difference found between ion channel roles in amphibian oocytes and mammalian cells, an interesting standalone result from the perspective of comparative physiology; it may also be a useful guide for future bioengineering and regenerative medicine studies that develop bioelectric strategies in Xenopus embryos and work to move them towards mammalian applications. Following this is the intriguing finding of hyperpolarization-evoked evolution to depolarized memories, which underscores the need for quantitative modeling: it cannot be assumed that induced expression of a normally hyperpolarizing channel will necessarily lead to stable hyperpolarization. A third interesting finding is the ability of Kv channels to disturb bistability, although this was not entirely consistent across the models assessed here.

Our work here was restricted to ion channels with first-order kinetic models for their activation and inactivation variables; further research might include channels like Kv1.5, which cannot be modeled effectively in this way [{{cite key="CR96" doi="10.1016/S0006-3495(94)80518-1" pmid="7524708" label="96." text="Marom et al., 1994"}}]. Additional factors that influence Vmem, to be incorporated into future models, could include additional conductances (leak channels, pumps, gap junctions, calcium stores), modulators of lipid bilayer capacitance, and physical regulators of channel activity such as pressure/tension, temperature, and chemical ligands. It is also crucial to extend this analysis to the study of multicellular bioelectric networks – cells coupled with gap junctions (electrical synapses [{{cite key="CR97" doi="10.1016/j.pbiomolbio.2007.03.005" pmid="17481700" label="97." text="Levin, 2007"}}–{{cite key="CR99" doi="10.1016/j.bbamem.2012.05.026" pmid="22659675" label="99." text="Pereda et al., 2013"}}]), which will doubtlessly have even more interesting and complex properties than single cell models. Likewise, it will be important to understand the dynamics of interacting membrane domains *within* individual cells [{{cite key="CR100" doi="10.1101/pdb.prot067702" pmid="22474652" label="100." text="Adams et al., 2012"}}, {{cite key="CR101" doi="10.1007/s00441-012-1329-4" pmid="22350846" label="101." text="Adams et al., 2013"}}], which arise from diverse ion channel protein cargo on lipid rafts as well as from ion sequestration caused by complex cell geometries. Although reagents for functionally addressing such subcellular domains are currently limiting, the development of optogenetics and other high-resolution techniques will soon make it essential to test hypotheses of information coding by distinct voltage states on the surface of single cells (as occurs in the more familiar and linearly-extended neurons).

## Conclusions

In general, bioelectric state is an important instructive, tractable regulator in cancer, embryonic patterning, regeneration, and stem cell regulation [{{cite key="CR9" doi="10.1152/physrev.00020.2004" pmid="15987799" label="9." text="McCaig et al., 2005"}}, {{cite key="CR12" doi="10.1002/bies.20656" pmid="17935197" label="12." text="Stewart et al., 2007"}}, {{cite key="CR36" doi="10.1089/soro.2014.0011" label="36." text="Mustard et al., 2014"}}, {{cite key="CR42" doi="10.4161/cib.22595" pmid="23802040" label="42." text="Tseng et al., 2013"}}, {{cite key="CR45" doi="10.1002/wsbm.1236" pmid="23897652" label="45." text="Levin, 2013"}}, {{cite key="CR102" doi="10.4172/2324-9110.S1-002" pmid="25525610" label="102." text="Chernet et al., 2013"}}]. Our main points are the following. 1) Bistable switches may be constructed by overexpressing Kir2.1 in amphibian oocytes and Nav1.6 in mammalian cells, and by limiting expression of many of the non-inward-rectifying forms of voltage-gated potassium channels. 2) Cells with strongly expressed fast channels will tend to have memory loci near the reversal potentials for those channels. 3) Memory elements may still be constructed using slow channels, but these should not be expected to have contiguous basins of attraction. These basic principles suggest a number of predictions that will be tested in vivo in developmental bioelectricity experiments to understand endogenous patterning and also serve as guidelines for bioengineering applications. Under the right conditions, many types of somatic cells should be able to operate as physiological memory elements. Thus, the quantitative, predictive understanding of bioelectric dynamics in single cells and multicellular circuits outside of the central nervous system will be an enabling step for new pattern control applications in regenerative biomedicine and synthetic bioengineering.

## Additional file

Additional file 1:**Supplementary Materials.** (PDF 261 kb)

## Bibliography

- {{cite key="CR1" doi="10.1089/ten.tea.2008.0080" pmid="18601591" label="1." text="Adams, 2008"}}
- {{cite key="CR2" doi="10.1091/mbc.E13-12-0708" pmid="25425556" label="2." text="Levin, 2014"}}
- {{cite key="CR3" label="3." text="Borgens et al., 1989"}}
- {{cite key="CR7" label="7." text="Lund, 1947"}}
- {{cite key="CR8" doi="10.4161/cc.8.21.9888" pmid="19823012" label="8." text="Blackiston et al., 2009"}}
- {{cite key="CR13" doi="10.1007/s12015-009-9080-2" pmid="19562527" label="13." text="Sundelacruz et al., 2009"}}
- {{cite key="CR14" doi="10.1186/s12861-015-0051-3" pmid="25591552" label="14." text="Kruger et al., 2015"}}
- {{cite key="CR15" doi="10.1038/286084a0" pmid="7393329" label="15." text="Woodruff et al., 1980"}}
- {{cite key="CR16" doi="10.1002/dvdy.22685" pmid="21761475" label="16." text="Vandenberg et al., 2011"}}
- {{cite key="CR17" doi="10.1242/dev.02341" pmid="16554361" label="17." text="Adams et al., 2006"}}
- {{cite key="CR19" doi="10.1159/000129628" pmid="18453744" label="19." text="Morokuma et al., 2008"}}
- {{cite key="CR20" doi="10.1523/JNEUROSCI.1877-14.2015" pmid="25762681" label="20." text="Pai et al., 2015"}}
- {{cite key="CR21" doi="10.1007/s13311-014-0317-7" pmid="25449797" label="21." text="Blackiston et al., 2015"}}
- {{cite key="CR22" doi="10.1167/iovs.08-2743" pmid="18836173" label="22." text="Nuckels et al., 2009"}}
- {{cite key="CR23" doi="10.1242/dev.073759" pmid="22159581" label="23." text="Pai et al., 2012"}}
- {{cite key="CR24" doi="10.1242/dmm.005561" pmid="20959630" label="24." text="Blackiston et al., 2011"}}
- {{cite key="CR26" doi="10.1016/j.canlet.2012.03.036" pmid="22484465" label="26." text="Yildirim et al., 2012"}}
- {{cite key="CR27" doi="10.1016/j.chembiol.2010.11.012" pmid="21276941" label="27." text="Beane et al., 2011"}}
- {{cite key="CR28" doi="10.1371/journal.pgen.1004080" pmid="24453984" label="28." text="Perathoner et al., 2014"}}
- {{cite key="CR29" doi="10.1089/scd.2010.0484" pmid="21126173" label="29." text="Lange et al., 2011"}}
- {{cite key="CR31" doi="10.1089/ten.tea.2012.0425.rev" pmid="23738690" label="31." text="Sundelacruz et al., 2013"}}
- {{cite key="CR32" doi="10.1242/dev.02812" pmid="17329365" label="32." text="Adams et al., 2007"}}
- {{cite key="CR33" doi="10.1523/JNEUROSCI.3315-10.2010" pmid="20881138" label="33." text="Tseng et al., 2010"}}
- {{cite key="CR34" doi="10.1002/bies.201100136" pmid="22237730" label="34." text="Levin, 2012"}}
- {{cite key="CR35" doi="10.1002/ar.22495" pmid="22933452" label="35." text="Tseng et al., 2012"}}
- {{cite key="CR36" doi="10.1089/soro.2014.0011" label="36." text="Mustard et al., 2014"}}
- {{cite key="CR37" doi="10.1016/B978-0-12-391498-9.00011-5" pmid="24512713" label="37." text="Chara et al., 2014"}}
- {{cite key="CR39" doi="10.1103/PhysRevLett.114.138101" pmid="25884138" label="39." text="Werner et al., 2015"}}
- {{cite key="CR40" doi="10.1242/bio.20133665" pmid="23519324" label="40." text="Adams et al., 2013"}}
- {{cite key="CR42" doi="10.4161/cib.22595" pmid="23802040" label="42." text="Tseng et al., 2013"}}
- {{cite key="CR43" doi="10.1089/soro.2014.0014" label="43." text="Doursat et al., 2014"}}
- {{cite key="CR44" doi="10.1007/s10439-013-0902-7" pmid="24006130" label="44." text="Kamm et al., 2014"}}
- {{cite key="CR45" doi="10.1002/wsbm.1236" pmid="23897652" label="45." text="Levin, 2013"}}
- {{cite key="CR46" doi="10.1146/annurev-bioeng-071811-150114" pmid="22809139" label="46." text="Levin et al., 2012"}}
- {{cite key="CR47" doi="10.1016/S0022-5193(86)80209-0" pmid="2443763" label="47." text="Binggeli et al., 1986"}}
- {{cite key="CR48" doi="10.1113/jphysiol.1952.sp004717" pmid="14946713" label="48." text="Hodgkin et al., 1952"}}
- {{cite key="CR49" doi="10.1113/jphysiol.1952.sp004718" pmid="14946714" label="49." text="Hodgkin et al., 1952"}}
- {{cite key="CR50" label="50." text="Izhikevich, 2007"}}
- {{cite key="CR51" doi="10.3389/fninf.2011.00036" pmid="22232598" label="51." text="Ranjan et al., 2011"}}
- {{cite key="CR52" doi="10.1126/science.2539643" pmid="2539643" label="52." text="Christie et al., 1989"}}
- {{cite key="CR65" doi="10.1073/pnas.0305167101" pmid="14724293" label="65." text="Yu et al., 2004"}}
- {{cite key="CR66" label="66." text="66."}}
- {{cite key="CR67" doi="10.1145/1089014.1089020" label="67." text="Hindmarsh et al., 2005"}}
- {{cite key="CR57" doi="10.1016/S0006-8993(00)03206-6" pmid="11164813" label="57." text="Miyasho et al., 2001"}}
- {{cite key="CR55" doi="10.1016/S0306-4522(97)00351-5" pmid="9607715" label="55." text="Huang et al., 1998"}}
- {{cite key="CR63" doi="10.1113/jphysiol.2006.114496" pmid="17082234" label="63." text="Traboulsie et al., 2007"}}
- {{cite key="CR58" doi="10.1046/j.1432-1327.2001.02036.x" pmid="11248683" label="58." text="Moosmang et al., 2001"}}
- {{cite key="CR56" doi="10.1113/jphysiol.2005.085746" pmid="16109731" label="56." text="Makary et al., 2005"}}
- {{cite key="CR61" doi="10.1016/S0014-2999(96)00556-0" pmid="8957259" label="61." text="Sprunger et al., 1996"}}
- {{cite key="CR62" doi="10.1002/j.1460-2075.1989.tb08483.x" pmid="2555158" label="62." text="Stuhmer et al., 1989"}}
- {{cite key="CR54" doi="10.1002/j.1460-2075.1990.tb08299.x" pmid="2347305" label="54." text="Grupe et al., 1990"}}
- {{cite key="CR64" doi="10.1016/0896-6273(90)90082-Q" pmid="2206531" label="64." text="VanDongen et al., 1990"}}
- {{cite key="CR59" doi="10.1152/ajpgi.1998.274.5.G901" pmid="9612272" label="59." text="Schmalz et al., 1998"}}
- {{cite key="CR53" doi="10.1523/JNEUROSCI.21-16-05952.2001" pmid="11487618" label="53." text="Cummins et al., 2001"}}
- {{cite key="CR60" doi="10.1523/JNEUROSCI.18-16-06093.1998" pmid="9698304" label="60." text="Smith et al., 1998"}}
- {{cite key="CR68" doi="10.1016/j.cdp.2006.06.002" pmid="16971052" label="68." text="Felipe et al., 2006"}}
- {{cite key="CR70" doi="10.1016/j.ajhg.2014.12.011" pmid="25620207" label="70." text="Masotti et al., 2015"}}
- {{cite key="CR71" doi="10.1186/gb-2001-2-10-reviews1029" pmid="11597339" label="71." text="Beck et al., 2001"}}
- {{cite key="CR72" doi="10.3389/fphys.2014.00519" pmid="25646081" label="72." text="Chernet et al., 2015"}}
- {{cite key="CR73" label="73." text="Gerstner et al., 2002"}}
- {{cite key="CR74" doi="10.1016/S0006-3495(99)77345-5" pmid="10096884" label="74." text="Egelman et al., 1999"}}
- {{cite key="CR75" doi="10.1073/pnas.0305167101" pmid="14724293" label="75." text="Yu, 2004"}}
- {{cite key="CR76" doi="10.1152/jn.00251.2011" pmid="21525363" label="76." text="Fortin et al., 2011"}}
- {{cite key="CR77" doi="10.1021/jp508304h" pmid="25286866" label="77." text="Cervera et al., 2014"}}
- {{cite key="CR82" doi="10.1113/jphysiol.2001.013136" pmid="11882679" label="82." text="Williams et al., 2002"}}
- {{cite key="CR83" doi="10.1242/dev.011387" pmid="18216177" label="83." text="Hinard et al., 2008"}}
- {{cite key="CR86" doi="10.1093/hmg/ddu462" pmid="25205110" label="86." text="Sacco et al., 2014"}}
- {{cite key="CR87" doi="10.1242/dev.078592" pmid="22949619" label="87." text="Dahal et al., 2012"}}
- {{cite key="CR89" doi="10.1007/s00424-010-0820-6" pmid="20306271" label="89." text="Tristani-Firouzi et al., 2010"}}
- {{cite key="CR90" doi="10.1016/j.neuron.2013.09.012" pmid="24139034" label="90." text="Black et al., 2013"}}
- {{cite key="CR92" doi="10.1242/dev.02559" pmid="16943272" label="92." text="Pineda et al., 2006"}}
- {{cite key="CR93" doi="10.1016/j.ejphar.2009.08.040" pmid="19835862" label="93." text="Onkal et al., 2009"}}
- {{cite key="CR95" doi="10.1007/s10549-012-2102-9" pmid="22678159" label="95." text="Yang et al., 2012"}}
- {{cite key="CR96" doi="10.1016/S0006-3495(94)80518-1" pmid="7524708" label="96." text="Marom et al., 1994"}}
- {{cite key="CR97" doi="10.1016/j.pbiomolbio.2007.03.005" pmid="17481700" label="97." text="Levin, 2007"}}
- {{cite key="CR99" doi="10.1016/j.bbamem.2012.05.026" pmid="22659675" label="99." text="Pereda et al., 2013"}}
- {{cite key="CR100" doi="10.1101/pdb.prot067702" pmid="22474652" label="100." text="Adams et al., 2012"}}
- {{cite key="CR101" doi="10.1007/s00441-012-1329-4" pmid="22350846" label="101." text="Adams et al., 2013"}}
- {{cite key="CR9" doi="10.1152/physrev.00020.2004" pmid="15987799" label="9." text="McCaig et al., 2005"}}
- {{cite key="CR12" doi="10.1002/bies.20656" pmid="17935197" label="12." text="Stewart et al., 2007"}}
- {{cite key="CR102" doi="10.4172/2324-9110.S1-002" pmid="25525610" label="102." text="Chernet et al., 2013"}}
- {{cite key="CR1" doi="10.1089/ten.tea.2008.0080" pmid="18601591" label="1." text="Adams et al., 2008"}}
- {{cite key="CR2" doi="10.1091/mbc.E13-12-0708" pmid="25425556" label="2." text="Levin et al., 2014"}}
- {{cite key="CR4" doi="10.1086/394488" label="4." text="Burr et al., 1935"}}
- {{cite key="CR5" doi="10.1159/000224545" pmid="5495918" label="5." text="Cone et al., 1970"}}
- {{cite key="CR6" label="6." text="Jaffe et al., 1979"}}
- {{cite key="CR7" label="7." text="Lund et al., 1947"}}
- {{cite key="CR10" doi="10.1016/S0070-2153(03)58001-2" pmid="14711011" label="10." text="Nuccitelli et al., 2003"}}
- {{cite key="CR11" label="11." text="Pullar et al., 2011"}}
- {{cite key="CR18" doi="10.1016/S0092-8674(02)00939-X" pmid="12372302" label="18." text="Levin et al., 2002"}}
- {{cite key="CR25" doi="10.1088/1478-3975/9/6/065002" pmid="23196890" label="25." text="Lobikin et al., 2012"}}
- {{cite key="CR30" doi="10.1371/journal.pone.0003737" pmid="19011685" label="30." text="Sundelacruz et al., 2008"}}
- {{cite key="CR34" doi="10.1002/bies.201100136" pmid="22237730" label="34." text="Levin et al., 2012"}}
- {{cite key="CR38" doi="10.1098/rsif.2013.0918" pmid="24402915" label="38." text="Lobo et al., 2014"}}
- {{cite key="CR41" doi="10.1016/j.medengphy.2010.07.010" pmid="20708956" label="41." text="Hechavarria et al., 2010"}}
- {{cite key="CR45" doi="10.1002/wsbm.1236" pmid="23897652" label="45." text="Levin et al., 2013"}}
- {{cite key="CR50" label="50." text="Izhikevich et al., 2007"}}
- {{cite key="CR69" doi="10.1007/s13312-011-0008-y" pmid="21317470" label="69." text="Kamate et al., 2011"}}
- {{cite key="CR75" doi="10.1073/pnas.0305167101" pmid="14724293" label="75." text="Yu et al., 2004"}}
- {{cite key="CR78" doi="10.1523/JNEUROSCI.21-14-05311.2001" pmid="11438607" label="78." text="Heyward et al., 2001"}}
- {{cite key="CR79" doi="10.1088/0954-898X_5_3_001" label="79." text="Marom et al., 1994"}}
- {{cite key="CR80" doi="10.1016/S0301-4622(03)00135-2" pmid="14516908" label="80." text="van et al., 2003"}}
- {{cite key="CR81" doi="10.1142/S0218339099000267" label="81." text="Vinet et al., 1999"}}
- {{cite key="CR84" doi="10.1152/ajpheart.00217.2006" pmid="16617135" label="84." text="Jantzi et al., 2006"}}
- {{cite key="CR85" doi="10.1074/jbc.M313932200" pmid="15084602" label="85." text="Konig et al., 2004"}}
- {{cite key="CR88" doi="10.4161/chan.5.6.18524" pmid="22186697" label="88." text="Marrus et al., 2011"}}
- {{cite key="CR91" doi="10.1152/jn.01070.2004" pmid="15673553" label="91." text="Pineda et al., 2005"}}
- {{cite key="CR94" doi="10.1002/jcp.21451" pmid="18393272" label="94." text="Onkal et al., 2008"}}
- {{cite key="CR97" doi="10.1016/j.pbiomolbio.2007.03.005" pmid="17481700" label="97." text="Levin et al., 2007"}}
- {{cite key="CR98" doi="10.1073/pnas.0901923106" pmid="19706392" label="98." text="Palacios-Prado et al., 2009"}}
