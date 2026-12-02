---
title: "The body electric 2.0: recent advances in developmental bioelectricity for regenerative and synthetic bioengineering"
year: "2018"
doi: ""
source_format: "markdown"
source_path: "levin_archive\papers\2018MathewsTheBodyElectric20RecentAdvancesIn.md"
quality: "ok"
quality_reasons: ""
license: ""
license_url: ""
license_source: "none"
redistribution: "unknown"
oa_status: ""
---

# The body electric 2.0: recent advances in developmental bioelectricity for regenerative and synthetic bioengineering

Issue date 2018 Aug.

## Abstract

Breakthroughs in biomedicine and synthetic bioengineering require predictive, rational control over anatomical structure and function. Recent successes in manipulating cellular and molecular hardware have not been matched by progress in understanding the patterning software implemented during embryogenesis and regeneration. A fundamental capability gap is driving desired changes in growth and form to address birth defects and traumatic injury. Here we review new tools, results, and conceptual advances in an exciting emerging field: endogenous non-neural bioelectric signaling, which enables cellular collectives to make global decisions and implement large-scale pattern homeostasis. Spatially distributed electric circuits regulate gene expression, organ morphogenesis, and body-wide axial patterning. Developmental bioelectricity facilitates the interface to organ-level modular control points that direct patterning in vivo . Cracking the bioelectric code will enable transformative progress in bioengineering and regenerative medicine.

## Introduction

Bioengineers have become proficient at manipulating biological hardware — the molecules of life — with ever-higher resolution into biochemical pathways and subcellular events. Our ability to control large-scale outcomes — to repair or create functional anatomies to spec — lags far behind. This is a crucial capability gap: the rational control of form and function [ 1 ] in vivo is key for treating birth defects and cancer biology, as well as for applications in regenerative medicine and synthetic bioengineering. We look to computer science and how it bridged the gap between low-level physical processes and large-scale outcomes, driving a revolution in information technology that impacts every aspect of modern life. Computer scientists understand and exploit the causal efficacy of control policies above the level of their electronic medium. Working at the level of information (transcending the need to re-wire physical circuits for different outcomes) and exploiting modularity enabled limitless possibilities of rational design of technology. Here, we argue that this same journey awaits biology: complementing bottom-up molecular approaches with top-down strategies that exploit the computations, not only the mechanisms, of living tissue. One pathway toward mastery of the algorithms of life is exploiting the same ancient mechanisms that evolution optimized as neural systems (brains): bioelectrical networks across cell fields that integrate information and mediate morphological decision-making [ 2 ].

How do cellular collectives make decisions about organ-scale patterns during regulative embryogenesis and regeneration? Here we describe the most recent advances in an important, emerging field: developmental bioelectricity. Endogenous bioelectric signaling among many cell types (not just neurons) is an ancient, well-conserved system for morphological computation — enabling cells to coordinate their activity toward the morphogenetic needs of the organism. Bioelectric circuits regulate gene expression and cell behavior, maintaining spatial patterns of resting potential as prepatterns and morphological set-points used in pattern homeostasis ( Figure 1 ). While biochemistry is routinely exploited in the synthetic construction of computational circuits, we focus on progress in bioelectrics, a voltage-mediated communication and control system poised to offer uniquely tractable control over biological form and function [ 3 ].

Bioelectric signaling outside the nervous system. (a) The information-processing functions of the brain derive from electric dynamics implemented by ion channels, which set cell resting potentials, and gap junction synapses, which allow voltage states to selectively propagate to neighboring cells. (b) The same components are expressed in most somatic cells, outside the nervous system, allowing them to set up distinct bioelectric states across tissues. (c) On a single-cell level, voltage states are transduced by a variety of mechanisms, including KRAS clustering, cytoskeletal changes, and transporters of small signaling molecules such as calcium, serotonin, and butyrate. (d) Such transduction mechanisms convert bioelectric states produced by channel and pump activity to second-messenger events that regulate numerous downstream genes. Even more important than individual cell potentials (e) are the spatio-temporal patterns of bioelectrical state across tissue, seen in the mid-flank of a tadpole soaked in fluorescent voltage-reporter dye (e′) . Such distributions include both endogenous prepatterns for organ morphogenesis, such as the ‘electric face’ pattern that determines gene expression and anatomy of the Xenopus face (f) (red arrow points to a hyperpolarized spot that determines location of the right eye), and of pathological states corresponding to sites of tumor formation (g) that are detectable by aberrant depolarization signals (h) . Credits: a, b — Jeremy Guay of Peregrine Creative; e′ — Douglas Blackiston; f — Dany S. Adams; g — Brook Chernet.

Bioelectric signaling outside the nervous system. (a) The information-processing functions of the brain derive from electric dynamics implemented by ion channels, which set cell resting potentials, and gap junction synapses, which allow voltage states to selectively propagate to neighboring cells. (b) The same components are expressed in most somatic cells, outside the nervous system, allowing them to set up distinct bioelectric states across tissues. (c) On a single-cell level, voltage states are transduced by a variety of mechanisms, including KRAS clustering, cytoskeletal changes, and transporters of small signaling molecules such as calcium, serotonin, and butyrate. (d) Such transduction mechanisms convert bioelectric states produced by channel and pump activity to second-messenger events that regulate numerous downstream genes. Even more important than individual cell potentials (e) are the spatio-temporal patterns of bioelectrical state across tissue, seen in the mid-flank of a tadpole soaked in fluorescent voltage-reporter dye (e′) . Such distributions include both endogenous prepatterns for organ morphogenesis, such as the ‘electric face’ pattern that determines gene expression and anatomy of the Xenopus face (f) (red arrow points to a hyperpolarized spot that determines location of the right eye), and of pathological states corresponding to sites of tumor formation (g) that are detectable by aberrant depolarization signals (h) . Credits: a, b — Jeremy Guay of Peregrine Creative; e′ — Douglas Blackiston; f — Dany S. Adams; g — Brook Chernet.

## Origins of bioelectrics: how did tissues think before brains evolved?

Endogenous bioelectric signaling dynamics are crucial regulators of wound healing, neuronal circuit shaping, eye development, face patterning, brain and tail size, and left-right and anterior–posterior axial polarity (reviewed in [ 4 ]). Molecular-genetic and pharmacological techniques that manipulate the spatial distributions of resting membrane potentials during development, regeneration, and cancer suppression have been used in vivo to induce entire organs ( e.g. eyes made out of gut tissue), reorient or duplicate primary axes, initiate regeneration of tails and limbs under non-regenerative conditions, alter the shape of regenerating heads to those of a different extant species, and reprogram oncogene-induced tumors into normal tissue (reviewed in [ 5 • ]).

Ion flows are the primary events of life [ 6 , 7 ]; maintaining a resting potential is arguably a basic defining feature of being alive. Indeed, the ability to exploit emergent properties driven by the physics of electricity was discovered by evolution long before multicellularity [ 8 • ]. Recent work in molecular evolution shed light on the origin of ion channels (the proteins that drive changes in the cellular bioelectric state). Most ion channel families were present in the most recent common ancestor [ 9 ], long predating nervous systems. Thus, neurons optimized far more ancient bioelectric signaling functions that were operating to move bodies’ configurations through anatomical morphospace long before brains evolved to move the body through 3D space. However, the neural and pre-neural function of voltage potentials remain linked. Bioelectric gradients during development control the size and patterning of the brain [ 10 •• ], while the brain in turn provides crucial embryonic patterning signals for remote muscle and peripheral innervation at the earliest stages of development [ 11 •• ]. Early embryos lacking brains develop numerous malformations, even in posterior tissues, and become sensitive to chemicals that are otherwise not teratogenic. However, targeted misexpression of the HCN2 ion channel in somatic tissue largely rescues these defects, partially replacing the brain-derived bioelectric patterning signals.

## New model systems for bioelectrics: new data from bacteria to man

Recent years have seen expansion of bioelectrics from aquatic workhorse models into several diverse model organisms, including bacteria and plants. Prokaryotes can propagate spatial information via remarkably brainlike K + -based waves that integrate bacterial physiology and growth rates across their biofilm ‘soma’ [ 12 •• ]. Even in plants, these endogenous organizing functions can be manipulated by external bioelectric stimulation to enhance complex regenerative response [ 13 ] as has been known in vertebrate limbs for many decades.

In animal models, physiological profiling and functional experiments [ 14 , 15 ] have identified roles for ion channel-mediated signaling via depolarization in axolotl tail regeneration. Interestingly, this signaling is mediated by transcriptional changes in downstream gene targets that are highly conserved to frog embryogenesis and differentiating human mesenchymal stem cells [ 16 ]. Even classical genetic systems such as Drosophila have now been utilized to understand this epigenetic control system, through the characterization of expressed electric machinery and the resulting physiological gradients [ 17 ]. Active Kir2.1 ion channels modulate BMP signaling in fly wing development [ 18 •• ], while electrical synapses (innexins) modulate border cell fate [ 19 ] and eye size via DPP signaling [ 20 ]. Fascinatingly, even viruses have evolved to exploit this bioelectric control system, with genomes that misexpress viral innexins and ion channels in infected cells to manipulate growth in the host [ 21 , 22 ].

Bioelectrics data have now extended to mammals. Channelopathies are developmental defects caused by ion channel malfunction. Several new human syndromes, such as Keppen–Lubinsky syndrome (affecting KCNJ6 channels) result from mutations in ion channel genes, specifically affecting craniofacial patterning and other organs [ 23 • , 24 • , 25 , 26 • ], illustrating how unbiased investigations can lead directly into developmental bioelectrics. In addition to genetic syndromes, developmental defects can be induced by chemical agents that target ion channel-dependent signaling. This includes common compounds like alcohol (which causes fetal alcohol syndrome by targeting Kir2.1 channels) [ 27 ] and pharmaceuticals specifically designed to block or activate ion channels for epilepsy, arrhythmias, etc. [ 28 ].

## New technology for investigating bioelectrics

Bioelectric signaling has been implicated by transcriptomic analyses, such as in a study of cellular positional memory [ 29 ] in which ion transport was the second highest gene ontology term represented. However, it is crucial to understand that bioelectric signals are not always visible at transcriptional or translational levels, because they are implemented by context-sensitive opening and closing of existing ion channel proteins. Fortunately, a number of tools for profiling bioelectric signals in vivo have recently been reported, including small organic dyes and other materials (nanowires, quantum dots) that fluorescently report resting potential [ 30 , 31 , 32 • , 33 – 35 ], and genetically encoded fluorescent voltage indicators (GEVIs) [ 36 ], which are ideal for systems that require constant perfusion with media. The most sensitive GEVIs that do not require high intensity laser illumination are Mermaid2 and ArcLight Q239 with a Δ F/F per 100 mV of 48.5% and 39% respectively [ 36 ]. Although Mermaid2 is more sensitive, it requires both 499 nm and 563 nm excitation wavelengths, restricting combinatorial biosensors and optogenetic actuators. ArcLight Q239 only requires a 509 nm excitation and features improved plasma membrane specificity [ 37 ]. Marina, based on ArcLight Q239 has comparable sensitivity but inverse output, showing an increase in fluorescence when depolarized [ 37 ].

The palette of optogenetic actuators has expanded greatly [ 38 ], though most are still focused on extremely fast response time (ideal for neural spiking but not for developmental bioelectrics). However, ‘step function’ actuators, such as Stable Step Function Opsin, BLINK2 potassium channels, and the hyperpolarizing chloride channel SwiChR++, are triggered by a short and relatively low-intensity blue light pulse and stay open for 2–30 min [ 39 – 41 ]. Bi-stable anion optogenetic channels such as Phobos and Aurora [ 42 ] are very promising new alternatives. A novel sodium-pumping rhodopsin chimera I 1 K 6 NaR is an efficient hyperpolarizer [ 43 – 45 ] and can even be mutated to change the ion selectivity to potassium [ 46 , 47 ].

Novel methods for spatially and temporally reading and actuating membrane potential without GEVIs or optogenetics have also been advanced, which is an advantage for eventual biomedical applications without gene therapy. High-density nanowire arrays that record membrane potential with high sensitivity, spatial resolution, and signal to noise ratio can be addressed individually via a unique nanowire-on-lead approach [ 48 ]. The use of poly (3,4-ethylenedioxythiophene):polystyrene sulfonate conducting polymer microwires can depolarize cells with high spatial resolution and no toxicity [ 49 ].

It is also vital to control tissue-level bioelectric states ( Figure 2 ). Regenerative applications include using wearable bioreactors [ 50 ] to facilitate the delivery of bioelectric modulating reagents; these have not yet been integrated with optogenetic stimulation, but utilize blends of compounds that alter membrane potential. Prior work inducing regeneration and altered patterning via spatially homogenous treatments are being complemented [ 51 , 52 •• ] with approaches that take advantage of the exquisite spatio-temporal specificity enabled by optogenetic actuators driven by patterned light delivery [ 53 •• ] and advanced nanomaterials that predictably affect cell V mem [ 49 , 54 ] to lay down arbitrary masks of activation and thus induce desired bioelectric prepatterns.

Manipulation of bioelectric networks result in patterning changes in vivo . (a) Networks of electrically connected cells can be manipulated in several fundamental ways: altering the electrical connectivity (network topology) via dominant-negative, mutant, or wild-type connexin proteins (synaptic plasticity), altering the resting potential of individual cell groups by introducing new channels or modifying existing channels pharmacologically (intrinsic plasticity), or directly altering the normally voltage-guided movement and signaling of small molecules (such as neurotransmitters) through the network. Altering V mem in vivo (regardless which ion movement is used to achieve it) predictably induces changes such as increasing the innervation from eye transplants in frog embryos (b) , which normally grows out one new nerve bundle (b′) , but exhibits extensive new innervation when the surrounding host tissue is depolarized (b″); the same method can be used to target innervation growth to regions of specific V mem (b‴) shows neuronal targeting of a region expressing the hyperpolarizing Kir4.1 channel). On an organ level, inducing eye-specific bioelectric patterns by ion channel mRNA misexpression can induce eye formation anywhere in the body, even outside the anterior neural field, such as on the gut ( (c) red arrowhead indicates ectopic eye made in endoderm), or ectopic limbs (red arrow in (d) , induced in a frog overexpressing an optogenetic activator). Credits: a – Jeremy Guay of Peregrine Creative; b-b‴ – Douglas Blackiston; d – EnPAC transgenic frog made by Gufa Lin. Photos by Dany S. Adams and Erin Switzer.

Manipulation of bioelectric networks result in patterning changes in vivo . (a) Networks of electrically connected cells can be manipulated in several fundamental ways: altering the electrical connectivity (network topology) via dominant-negative, mutant, or wild-type connexin proteins (synaptic plasticity), altering the resting potential of individual cell groups by introducing new channels or modifying existing channels pharmacologically (intrinsic plasticity), or directly altering the normally voltage-guided movement and signaling of small molecules (such as neurotransmitters) through the network. Altering V mem in vivo (regardless which ion movement is used to achieve it) predictably induces changes such as increasing the innervation from eye transplants in frog embryos (b) , which normally grows out one new nerve bundle (b′) , but exhibits extensive new innervation when the surrounding host tissue is depolarized (b″); the same method can be used to target innervation growth to regions of specific V mem (b‴) shows neuronal targeting of a region expressing the hyperpolarizing Kir4.1 channel). On an organ level, inducing eye-specific bioelectric patterns by ion channel mRNA misexpression can induce eye formation anywhere in the body, even outside the anterior neural field, such as on the gut ( (c) red arrowhead indicates ectopic eye made in endoderm), or ectopic limbs (red arrow in (d) , induced in a frog overexpressing an optogenetic activator). Credits: a – Jeremy Guay of Peregrine Creative; b-b‴ – Douglas Blackiston; d – EnPAC transgenic frog made by Gufa Lin. Photos by Dany S. Adams and Erin Switzer.

## Bioelectrics at the cellular level

Progress has been made on the bioelectrical control of single-cell functions, and even subcellular components, such as microdomains in plasma membranes, which bear distinct bioelectric states within a single cell [ 55 , 56 ], and the role of the nuclear envelope potential [ 57 ]. Studies in a wide range of mammalian stem and somatic cell types, have revealed roles in axon guidance [ 58 •• ], cell migration [ 59 ], stem cell differentiation [ 60 ], and proliferation [ 61 ]. These advances enabled the application of bioelectric controls to target the function of the adaptive [ 62 ] and innate [ 63 ] immune systems, and demonstrate electrical communication between macrophages and cardiac cells [ 64 ].

Light-based control of ion channels has been increasingly used in targeting bioelectric mechanisms in vitro , including the optogenetic control of differentiation in glial progenitor [ 65 •• ] and tumor cells [ 51 ]. An elegant synthetic biology study created an electrically excitable tissue by misexpressing several ion channels in a non-neural cell line, demonstrating memory (entrained ring oscillator) and the optical establishment of boundaries between compartments with distinct V mem [ 66 •• ].

Important molecular advances are being made in understanding how bioelectric states couple to downstream genetic response cascades, via transcriptional profiling that identified highly conserved classes of response genes between human, axolotl spinal cord, and frog embryo depolarization events [ 16 ], and targeted experiments that identified specific downstream genes such as Notch [ 10 •• ], Wnt [ 67 • ], CREB, MEF2, and SP4 [ 68 ]. How do bioelectrical signals control gene expression? In addition to well-known mechanisms, such as Ca 2+ and the flux of neurotransmitters through gap junctions and transporters such as SERT ( Figure 1c ), newly discovered transduction mechanisms include changes in actin and stiffness of the membrane [ 69 • ], integrin-dependent phosphorylation of focal adhesion kinase [ 70 ], and phospholipid dynamics of signaling molecules such as KRAS [ 71 ].

Elegant recent work revealed the bi-directional interplay between bioelectric states and canonical pathways such as BMP and Hedgehog; second messengers including calcium and neurotransmitters integrate bioelectric signals in very early neural patterning, revealing how bioelectrics cooperates with trophic factors and morphogens to specify neural cell fate [ 72 • ]. Importantly, V mem modifies the meaning (interpretation) of canonical signals by cells [ 73 •• ], a theme discussed below in the context of bioelectrics as part of the decision-making apparatus of cell collectives.

## Recent successes in the control of growth and form

One of the most exciting developments in this field is the demonstration that endogenous bioelectric circuits not only help explain endogenous pattern regulation but also serve as tractable control points for making coordinated, high-level changes to anatomy. Targeted ion channel misexpression and pharmacological targeting of endogenous channels have been used to demonstrate control over the extent and targeting of innervation in organ transplants [ 74 ] ( Figure 2b ) and the behavior of cell sheets to augment wound healing [ 75 , 76 ]. Experiments in the developing frog brain showed that artificially enforcing the normal bioelectric brain prepattern can counteract the normally devastating effects of a dominant mutant Notch protein [ 10 •• ], largely rescuing morphogenesis, gene expression, and learning/behavioral capacity in tadpoles despite a defect in this key neurogenesis gene. The ability to override genome-default states (also seen during bioelectric suppression of KRAS mutant-induced tumorigenesis [ 51 ] and inducing head shapes appropriate to other species from a wild-type planarian body [ 5 • ]) is a recurring theme in data on the roles of bioelectric circuits in the relationship between the genotype and phenotype.

On an even larger scale, recent work in regenerating planaria ( Figure 3 ) has revealed the bioelectric encoding of pattern memory that dictates how many heads the animal will have if it regenerates after damage [ 77 •• ]. A brief (transient) pharmacological shift of the bioelectric circuit into another attractor state generates a permanent line of animals that always regenerate double-headed if cut in the future (with no more external manipulation), revealing that pattern memories encoded in somatic bioelectric circuits can be re-written away from default target morphologies without editing the genomic sequence. Moreover, these data showed that the bioelectrically encoded regenerative set-point could be edited in an animal that is normal (one-headed) in terms of its anatomy and molecular histology, revealing that (as with any hardware-software system), the outcome can be permanently changed without altering the tissue structure or genetics. The same body can apparently store (at least) two different bioelectric ‘memories’ which are latent but will guide regenerative patterning if the animal is cut at some future time.

Bioelectric prepatterns store target morphology memories. Planaria that have normal anatomy (one head, one tail (a) ) and normal molecular histology (head marker expressed only in the head end (b) ), but are transiently modified (using pharmacological targeting of bioelectric circuit) to have depolarized (green) regions in both ends versus the normal unilateral pattern (c) will regenerate from middle third fragments as one or two-headed (bipolar heteromorphosis) forms respectively (d) . Recent computational modeling of the bioelectric circuit (the state space of which is schematized in (e) ) reveals how its attractors encode stable (permanent) pattern memories that guide future rounds of regeneration toward distinct anatomical outcomes. Credits: a-d from [ 77 •• ]; e – Jeremy Guay of Peregrine Creative.

Bioelectric prepatterns store target morphology memories. Planaria that have normal anatomy (one head, one tail (a) ) and normal molecular histology (head marker expressed only in the head end (b) ), but are transiently modified (using pharmacological targeting of bioelectric circuit) to have depolarized (green) regions in both ends versus the normal unilateral pattern (c) will regenerate from middle third fragments as one or two-headed (bipolar heteromorphosis) forms respectively (d) . Recent computational modeling of the bioelectric circuit (the state space of which is schematized in (e) ) reveals how its attractors encode stable (permanent) pattern memories that guide future rounds of regeneration toward distinct anatomical outcomes. Credits: a-d from [ 77 •• ]; e – Jeremy Guay of Peregrine Creative.

Together, the data from stem cell controls, wound healing applications, and large-scale pattern editing suggest a new strategy for regenerative medicine. Ion channel targets are the third best-selling group of prescribed drugs, with worldwide sales of $12 billion annually [ 78 ]. Thus, the plethora of ion channel drugs, many of which are already approved for human use (anti-epileptics, anti-arrhythmics, etc. ) form a remarkable pool of ‘morphoceuticals’ — compounds that can be immediately re-purposed for control of coordinated cell behaviors in regeneration, birth defect repair, and tumor reprogramming — areas in which micromanagement from the molecular level up faces daunting complexity limits. The ability of single exogenous ion channel function to mimic the brain’s native protection of an organism from teratogens [ 11 •• ] suggests numerous opportunities for biomedical intervention. The next enabling step in this roadmap ( Figure 4 ) is the creation of machine learning-based computational platforms [ 79 ] that combine predictive bioelectric simulators [ 80 • ] with databases of ion channel expression profiles in various human tissues and chemical databases of known drugs targeting each channel. An appropriate expert system will invert bioelectric circuit models to suggest drug cocktails that target specific ion channel combinations (with restricted spatial expression in the body) and force desired patterns of V mem in selected body sites for pattern repair.

Predictive computational platforms for biomedical applications: a possible roadmap. Existing bioinformatics resources, including databases of known ion channel drugs (a) , expression profiles of channels and pumps in various healthy and diseased human tissues (a′) , and known correct bioelectric prepatterns for specific cellular tissues and structures (a″) , are inputs into expert systems being developed in our center (b) . These machine-learning platforms invert bioelectric modeling tools [ 79 ] to infer what interventions can be performed (which ion channels, pumps, or gap junctions need to be activated or deactivated) to induce desired bioelectric states. Using systemic application or bioreactor-based delivery in model systems (c) or human patients (c′) , these will someday be able to address bioelectric circuit disorders that comprise many degenerative, birth defect, or carcinogenic conditions, as well as induce regenerative repair. The ultimate goal of this research program is a ‘biological compiler’ that can convert anatomical specifications (d) into biophysical signals that modify target morphology encodings causing cells to build to the spec (illustrated via planarian bodyplan (d′) ). Credits: a, a′ – Jeremy Guay of Peregrine Creative; a″ – Dany S. Adams; b – Alexis Pietak; c – Jay Dubb; c′ – Jeremy Guay of Peregrine Creative; d – Daniel Lobo; d′ – Junji Morokuma.

Predictive computational platforms for biomedical applications: a possible roadmap. Existing bioinformatics resources, including databases of known ion channel drugs (a) , expression profiles of channels and pumps in various healthy and diseased human tissues (a′) , and known correct bioelectric prepatterns for specific cellular tissues and structures (a″) , are inputs into expert systems being developed in our center (b) . These machine-learning platforms invert bioelectric modeling tools [ 79 ] to infer what interventions can be performed (which ion channels, pumps, or gap junctions need to be activated or deactivated) to induce desired bioelectric states. Using systemic application or bioreactor-based delivery in model systems (c) or human patients (c′) , these will someday be able to address bioelectric circuit disorders that comprise many degenerative, birth defect, or carcinogenic conditions, as well as induce regenerative repair. The ultimate goal of this research program is a ‘biological compiler’ that can convert anatomical specifications (d) into biophysical signals that modify target morphology encodings causing cells to build to the spec (illustrated via planarian bodyplan (d′) ). Credits: a, a′ – Jeremy Guay of Peregrine Creative; a″ – Dany S. Adams; b – Alexis Pietak; c – Jay Dubb; c′ – Jeremy Guay of Peregrine Creative; d – Daniel Lobo; d′ – Junji Morokuma.

## The future: not just mechanism but meaning, of bioelectric states

One of the most important steps in this field is the development of deep new theory for cracking the bioelectric code — truly understanding its global information semantics to complement the focus on high-resolution subcellular mechanisms [ 81 ]. The higher-order dynamics of gene-regulatory networks and biochemical systems have been studied for many decades, but the information-processing and spatial self-organizing properties of somatic bioelectrics are only now beginning to be appreciated. The work in neural decoding (extraction of semantic content from electrical activity in the brain) provides welcome guidance [ 82 , 83 • ]. It is crucial to move beyond single-cell pathway analysis to understand how large-scale voltage properties are exploited by evolution to implement the computations needed for pattern maintenance and self-assembly in vivo . In the context of biomedicine, this means moving to circuit disorders and ‘computational psychiatry’ [ 84 , 85 • ] of the body beyond channelopathies at the cellular level. This effort is being augmented by bio-realistic quantitative modeling approaches, via equivalent circuit models [ 86 ] and as fully spatialized simulation environments [ 80 • , 87 ] that allow detailed simulation of the interplay between bioelectric and biochemical pathways, and their self-organizing and long-range pattern-regulation properties.

‘Nervous systems are foremost spatial organizers’ [ 88 ], and this is a function they inherited from their pre-neural past in which bioelectric circuits were used mainly for pattern control. Ion translocators are computational elements [ 89 ] themselves, supporting physiological state memory. For example, when cancer cells are moved out of a solution containing a hERG1 activator compound, they stay reprogrammed — an example of the consolidation of short-term memory (transient V mem state) into long-term biochemical (phosphorylation, gene expression) states. The same thing occurs in vivo , for example in planaria, where a brief bioelectric circuit change can permanently shift the pattern to which regeneration repairs upon future injuries [ 77 •• , 90 •• ]. The principles of computation in genetic circuits are becoming understood via the work of synthetic biology, but are largely limited to transcriptional machinery [ 91 ]. The next decade will doubtlessly extend these efforts for bioelectrics; physical limits on the powers of purely chemical gradients [ 92 , 93 ] can be greatly assisted by bioelectric mechanisms which are ubiquitously exploited by evolution and modern information technology as a uniquely tractable set of physics principles for implementing memory, computation, and spatially integrated decision-making.

Exciting recent efforts at the intersection of cell biology and primitive cognition have begun to explore the perception space of cells [ 94 • , 95 , 96 •• ], to understand how living tissues represent internal models of themselves and their environment. Parallels between developmental and neural computation were noticed long ago [ 97 •• ], and emerging concepts in neuroscience such as active inference [ 98 ] might be well-applied to cellular interactions via bioelectric states. We believe it is likely that as in neuroscience, the information content of bioelectric states during pattern control may be most efficiently understood and manipulated via connectionist approaches such as artificial neural network models in which stable attractors of bioelectric state correspond to individual pattern memories for distinct anatomical outcomes [ 83 • , 99 , 100 ].

This idea is not only a roadmap for computational analysis but has specific implications for experiments. How does regeneration and regulative development proceed toward invariant target morphologies from diverse starting states? Understanding this process as an error minimization scheme suggests novel approaches for manipulating bioelectric memories as set-points for least-action (free energy) control systems, which would provide a very efficient top-down strategy [ 99 , 100 ] for regulating growth and form. More specifically, a view of somatic bioelectric circuits as pre-neural computational networks predicts that it should be possible to train living tissues for specific patterning outcomes via behavior-shaping (using appropriate rewards and punishments) — these experiments are currently on-going in our lab. Thus, we suggest that a view of bioelectric networks as fundamentally information-processing agents operating to enable cell cooperation toward large-scale patterning goals is an enabling formalism for next-generation applications in regenerative medicine and synthetic morphogenic engineering. The recent concordance of reagents, tools, functional data, quantitative biophysical modeling, and conceptual advances define a vibrant new field at the intersection of molecular genetics, developmental biophysics, and cognitive neuroscience with incredibly exciting and important implications for basic science and biomedicine.

## Acknowledgements

We thank Joshua Finkelstein for his very useful comments on the manuscript, Alexis Pietak and other members of the community for many helpful discussions, and Patrick McMillen for information on voltage-sensitive fluorescent dyes. We apologize to the many contributors to this field whose work could not be cited due to length limitations. This paper is dedicated to the memory of Aleksandr Samuilovich Presman who suggested almost 50 years ago that electromagnetic fields have information and communication roles and facilitate patterning, organization, and growth control. This work was supported by an Allen Discovery Center award from The Paul G. Allen Frontiers Group (12171). The authors gratefully acknowledge support from the National Institutes of Health AR055993, AR061988, the G. Harold and Leila Y. Mathers Charitable Foundation (TFU141), National Science Foundation award # CBET-0939511, the W.M. KECK Foundation (5903), and the Templeton World Charity Foundation (TWCF0089/AB55).

## References and recommended reading

Papers of particular interest, published within the period of review, have been highlighted as:

• of special interest

•• of outstanding interest

- 1. Varenne F, Chaigneau P, Petitot J, Doursat R: Programming the emergence in morphogenetically architected complex systems. Acta Biotheor 2015, 63:295–308. [ DOI ] [ PubMed ] [ Google Scholar ]

- 2. Levin M, Martyniuk CJ: The bioelectric code: an ancient computational medium for dynamic control of growth and form. Biosystems 2017. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 3. Pitcairn E, McLaughlin KA: Bioelectric signaling coordinates patterning decisions during embryogenesis. Trends Dev Biol 2016, 9:1–9. [ Google Scholar ]

- 4. Levin M, Pezzulo G, Finkelstein JM: Endogenous bioelectric signaling networks: exploiting voltage gradients for control of growth and form. Annu Rev Biomed Eng 2017, 19:353–387. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 5.•. Sullivan KG, Emmons-Bell M, Levin M: Physiological inputs regulate species-specific anatomy during embryogenesis and regeneration. Commun Integr Biol 2016, 9:e1192733. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 6. Gallo A, Tosti E: Ion currents involved in gamete physiology. Int J Dev Biol 2015, 59:261–270. [ DOI ] [ PubMed ] [ Google Scholar ]

- 7. Tosti E, Boni R, Gallo A: Ion currents in embryo development. Birth Defects Res C Embryo Today 2016, 108:6–18. [ DOI ] [ PubMed ] [ Google Scholar ]

- 8.•. Brunet T, Arendt D: From damage response to action potentials: early evolution of neural and contractile modules in stem eukaryotes. Philos Trans R Soc Lond B Biol Sci 2016:371. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 9. Liebeskind BJ, Hillis DM, Zakon HH: Convergence of ion channel genome content in early animal evolution. Proc Natl Acad Sci U S A 2015, 112:E846–E851. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 10.••. Pai VP, Lemire JM, Pare JF, Lin G, Chen Y, Levin M: Endogenous gradients of resting potential instructively pattern embryonic neural tissue via notch signaling and regulation of proliferation. J Neurosci 2015, 35:4366–4385. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 11.••. Herrera-Rincon C, Pai VP, Moran KM, Lemire JM, Levin M: The brain is required for normal muscle and nerve patterning during early Xenopus development. Nat Commun 2017, 8:587. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 12.••. Humphries J, Xiong L, Liu J, Prindle A, Yuan F, Arjes HA, Tsimring L, Suel GM: Species-independent attraction to biofilms through electrical signaling. Cell 2017, 168 200–209.e212. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 13. Kral N, Hanna Ougolnikova A, Sena G: Externally imposed electric field enhances plant root tip regeneration. Regeneration (Oxf) 2016, 3:156–167. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 14. Franklin BM, Randal Voss S, Osborn JL: Ion channel signaling influences cellular proliferation and phagocyte activity during axolotl tail regeneration. Mech Dev 2017. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 15. Sabin K, Santos-Ferreira T, Essig J, Rudasill S, Echeverri K: Dynamic membrane depolarization is an early regulator of ependymoglial cell response to spinal cord Injury In axolotl. Dev Biol 2015, 408:14–25. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 16. Pai VP, Martyniuk CJ, Echeverri K, Sundelacruz S, Kaplan DL, Levin M: Genome-wide analysis reveals conserved transcriptional responses downstream of resting potential change in Xenopus embryos, axolotl regeneration, and human mesenchymal cell differentiation. Regeneration (Oxf) 2016, 3:3–25. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 17. Lautemann J, Bohrmann J: Relating proton pumps with gap junctions: colocalization of ductin, the channel-forming subunit c of V-ATPase, with subunit a and with innexins 2 and 3 during Drosophila oogenesis . BMC Dev Biol 2016, 16:24. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 18.••. Dahal GR, Pradhan SJ, Bates EA: Inwardly rectifying potassium channels influence Drosophila wing morphogenesis by regulating Dpp release. Development 2017, 144:2771–2783. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 19. Sahu A, Ghosh R, Deshpande G, Prasad M: A gap junction protein, Inx2, modulates calcium flux to specify border cell fate during Drosophila oogenesis. PLoS Genet 2017, 13:e1006542. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 20. Richard M, Hoch M: Drosophila eye size is determined by innexin 2-dependent decapentaplegic signalling. Dev Biol 2015. [ DOI ] [ PubMed ] [ Google Scholar ]

- 21. Hasegawa DK, Erickson SL, Hersh BM, Turnbull MW: Virus innexins induce alterations in insect cell and tissue function. J Insect Physiol 2017, 98:173–181. [ DOI ] [ PubMed ] [ Google Scholar ]

- 22. Hover S, Foster B, Barr JN, Mankouri J: Viral dependence on cellular ion channels — an emerging anti-viral target? J Gen Virol 2017, 98:345–351. [ DOI ] [ PubMed ] [ Google Scholar ]

- 23.•. Simons C, Rash LD, Crawford J, Ma L, Cristofori-Armstrong B,Miller D, Ru K, Baillie GJ, Alanay Y, Jacquinet A et al. Mutations in the voltage-gated potassium channel gene KCNH1 cause Temple-Baraitser syndrome and epilepsy. Nat Genet 2015, 47:73–77. [ DOI ] [ PubMed ] [ Google Scholar ]

- 24.•. Chong JX, McMillin MJ, Shively KM, Beck AE, Marvin CT,Armenteros JR, Buckingham KJ, Nkinsi NT, Boyle EA, Berry MN et al. De novo mutations in NALCN cause a syndrome characterized by congenital contractures of the limbs and face, hypotonia, and developmental delay. Am J Hum Genet 2015, 96:462–473. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 25. Hutson MR, Keyte AL, Hernandez-Morales M, Gibbs E, Kupchinsky ZA, Argyridis I, Erwin KN, Pegram K, Kneifel M, Rosenberg PB et al. Temperature-activated ion channels in neural crest cells confer maternal fever-associated birth defects. Sci Signal 2017:10. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 26.•. Masotti A, Uva P, Davis-Keppen L, Basel-Vanagaite L, Cohen L, Pisaneschi E, Celluzzi A, Bencivenga P, Fang M, Tian M et al. Keppen–Lubinsky syndrome is caused by mutations in the inwardly rectifying K(+) channel encoded by KCNJ6. Am J Hum Genet 2015, 96:295–300. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 27. Bates EA: A potential molecular target for morphological defects of fetal alcohol syndrome: Kir2.1. Curr Opin Genet Dev 2013, 23:324–329. [ DOI ] [ PubMed ] [ Google Scholar ]

- 28. Lai YH, Ding YJ, Moses D, Chen YH: Teratogenic effects of topiramate in a zebrafish model. Int J Mol Sci 2017:18. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 29. Rabinowitz JS, Robitaille AM, Wang Y, Ray CA, Thummel R, Gu H, Djukovic D, Raftery D, Berndt JD, Moon RT: Transcriptomic, proteomic, and metabolomic landscape of positional memory in the caudal fin of zebrafish. Proc Natl Acad Sci U S A 2017, 114:E717–E726. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 30. Nag OK, Stewart MH, Deschamps JR, Susumu K, Oh E, Tsytsarev V, Tang Q, Efros AL, Vaxenburg R, Black BJ et al. Quantum dot-peptide-fullerene bioconjugates for visualization of in vitro and in vivo cellular membrane potential. ACS Nano 2017, 11:5598–5613. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 31. Kulkarni RU, Kramer DJ, Pourmandi N, Karbasi K, Bateup HS, Miller EW: Voltage-sensitive rhodol with enhanced two-photon brightness. Proc Natl Acad Sci U S A 2017, 114:2813–2818. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 32.•. Kulkarni RU, Yin H, Pourmandi N, James F, Adil MM, Schaffer DV,Wang Y, Miller EW: A rationally designed, general strategy for membrane orientation of photoinduced electron transfer-based voltage-sensitive dyes. ACS Chem Biol 2017, 12:407–413. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 33. Huang YL, Walker AS, Miller EW: A photostable silicon rhodamine platform for optical voltage sensing. J Am Chem Soc 2015, 137:10767–10776. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 34. Deal PE, Kulkarni RU, Al-Abdullatif SH, Miller EW: Isomerically pure tetramethylrhodamine voltage reporters. J Am Chem Soc 2016, 138:9085–9088. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 35. Treger JS, Priest MF, Bezanilla F: Single-molecule fluorimetry and gating currents inspire an improved optical voltage indicator. Elife 2015:4. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 36. Xu Y, Zou P, Cohen AE: Voltage imaging with genetically encoded indicators. Curr Opin Chem Biol 2017, 39:1–10. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 37. Platisa J, Vasan G, Yang A, Pieribone V: Directed evolution of key residues in fluorescent protein inverses the polarity of voltage sensitivity in the genetically-encoded indicator ArcLight. ACS Chem Neurosci 2017. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 38. Guru A, Post RJ, Ho Y-Y, Warden MR: Making sense of optogenetics. Int J Neuropsychopharmacol 2015:18. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 39. Yizhar O, Fenno LE, Davidson TJ, Mogri M, Deisseroth K: Optogenetics in neural systems. Neuron 2011, 71:9–34. [ DOI ] [ PubMed ] [ Google Scholar ]

- 40. Berndt A, Lee S, Wietek J, Ramakrishnan C, Steinberg EE, Rashid AJ, Kim H, Park S, Santoro A, Frankland PW et al. Structural foundations of optogenetics: determinants of channelrhodopsin ion selectivity. Proc Natl Acad Sci U S A 2016, 113:822–829. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 41. Alberio LS, Defranceschi G, Simeoni F, Zuccolini P, Thiel G, Moroni A: Improving trafficking and kinetics of a synthetic light-gated potassium channel. Biophys J 2017:112. [ Google Scholar ]

- 42. Wietek J, Rodriguez-Rozada S, Tutas J, reports T-F: Anion-conducting channelrhodopsins with tuned spectra and modified kinetics engineered for optogenetic manipulation of behavior. Sci Rep 2017. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 43. Kato HE, Inoue K, Kandori H, Nureki O: The light-driven sodium ion pump: a new player in rhodopsin research. Bioessays 2016, 38:1274–1282. [ DOI ] [ PubMed ] [ Google Scholar ]

- 44. Suomivuori CM, Gamiz-Hernandez AP, Sundholm D, Kaila VRI: Energetics and dynamics of a light-driven sodium-pumping rhodopsin. Proc Natl Acad Sci U S A 2017. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 45. Hoque MR, Ishizuka T, Inoue K, Abe-Yoshizumi R, Igarashi H, Mishima T, Kandori H, Yawo H: A chimera Na+-pump rhodopsin as an effective optogenetic silencer. PLOS ONE 2016, 11:e0166820. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 46. Gushchin I, Shevchenko V, Polovinkin V, Borshchevskiy V, Buslaev P, Bamberg E, Gordeliy V: Structure of the light-driven sodium pump KR2 and its implications for optogenetics. FEBS J 2016, 283:1232–1238. [ DOI ] [ PubMed ] [ Google Scholar ]

- 47. Kato HE, Inoue K, Abe-Yoshizumi R, Kato Y, Ono H, Konno M, Hososhima S, Ishizuka T, Hoque MR, Kunitomo H et al. Structural basis for Na(+) transport mechanism by a light-driven Na(+) pump. Nature 2015, 521:48–53. [ DOI ] [ PubMed ] [ Google Scholar ]

- 48. Liu R, Chen R, Youssef ATE, Lee S, Hinckley S, Khraiche ML, Scott J, Pre D, Hwang Y, Tanaka A et al. High density individually addressable nanowire arrays record intracellular activity from primary rodent and human stem cell derived neurons. Nano Lett 2017. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 49. Jayaram DT, Luo Q, Thourson SB, Finlay AH, Payne CK: Controlling the resting membrane potential of cells with conducting polymer microwires. Small 2017:13. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 50. Golding A, Guay JA, Herrera-Rincon C, Levin M, Kaplan DL: A tunable silk hydrogel device for studying limb regeneration in adult Xenopus laevis . PLOS ONE 2016, 11:e0155618. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 51. Chernet BT, Adams DS, Lobikin M, Levin M: Use of genetically encoded, light-gated ion translocators to control tumorigenesis. Oncotarget 2016, 7:19575–19588. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 52.••. Adams DS, Uzel SG, Akagi J, Wlodkowic D, Andreeva V, Yelick PC, Devitt-Lee A, Pare JF, Levin M: Bioelectric signalling via potassium channels: a mechanism for craniofacial dysmorphogenesis in KCNJ2-associated Andersen-Tawil syndrome. J Physiol 2016, 594:3245–3270. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 53.••. Bovetti S, Fellin T: Optical dissection of brain circuits with patterned illumination through the phase modulation of light. J Neurosci Methods 2015, 241:66–77. [ DOI ] [ PubMed ] [ Google Scholar ]

- 54. Rana MA, Yao NS, Mukhopadhyay S, Zhang FM, Warren E, Payne C: Modeling the effect of nanoparticles & the bistability of transmembrane potential in non-excitable cells. 2016 American Control Conference (ACC). 2016:400–405. [ Google Scholar ]

- 55. Lin BJ, Tsao SH, Chen A, Hu SK, Chao L, Chao PG: Lipid rafts sense and direct electric field-induced migration. Proc Natl Acad Sci U S A 2017, 114:8568–8573. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 56. Li R, Leblanc J, He K, Liu XJ: Spindle function in Xenopus oocytes involves possible nanodomain calcium signaling. Mol Biol Cell 2016, 27:3273–3283. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 57. Santos JM, Martinez-Zaguilan R, Facanha AR, Hussain F, Sennoune SR: Vacuolar H+-ATPase in the nuclear membranes regulates nucleo-cytosolic proton gradients. Am J Physiol Cell Physiol 2016, 311:C547–C558. [ DOI ] [ PubMed ] [ Google Scholar ]

- 58.••. Blackiston DJ, Vien K, Levin M: Serotonergic stimulation induces nerve growth and promotes visual learning via posterior eye grafts in a vertebrate model of induced sensory plasticity. NPJ Regen Med 2017, 2:8. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 59. Feng JF, Liu J, Zhang L, Jiang JY, Russell M, Lyeth BG, Nolta JA, Zhao M: Electrical guidance of human stem cells in the rat brain. Stem Cell Rep 2017, 9:177–189. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 60. Nagy B, Hovhannisyan A, Barzan R, Chen TJ, Kukley M: Different patterns of neuronal activity trigger distinct responses of oligodendrocyte precursor cells in the corpus callosum. PLoS Biol 2017, 15:e2001993. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 61. Ryland KE, Hawkins AG, Weisenberger DJ, Punj V, Borinstein SC, Laird PW, Martens JR, Lawlor ER: Promoter methylation analysis reveals that KCNA5 ion channel silencing supports ewing sarcoma cell proliferation. Mol Cancer Res 2016, 14:26–34. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 62. Li C, Levin M, Kaplan DL: Bioelectric modulation of macrophage polarization. Sci Rep 2016, 6:21044. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 63. Pare JF, Martyniuk CJ, Levin M: Bioelectric regulation of innate immune system function in regenerating and intact Xenopus laevis . NPJ Regen Med 2017:2. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 64. Hulsmans M, Clauss S, Xiao L, Aguirre AD, King KR, Hanley A, Hucker WJ, Wulfers EM, Seemann G, Courties G et al. Macrophages facilitate electrical conduction in the heart. Cell 2017, 169 510–522.e520. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 65.••. Ono K, Suzuki H, Yamamoto R, Sahashi H, Takido Y, Sawada M: Optogenetic control of cell differentiation in channelrhodopsin-2-expressing OS3, a bipotential glial progenitor cell line. Neurochem Int 2017. [ DOI ] [ PubMed ] [ Google Scholar ]

- 66.••. McNamara HM, Zhang H, Werley CA, Cohen AE: Optically controlled oscillators in an engineered bioelectric tissue. Phys Rev X 2016, 6:031001. [ Google Scholar ]

- 67.•. Schickling BM, England SK, Aykin-Burns N, Norian LA, Leslie KK, Frieden-Korovkina VP: BKCa channel inhibitor modulates the tumorigenic ability of hormone-independent breast cancer cells via the Wnt pathway. Oncol Rep 2015, 33:533–538. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 68. Lalonde J, Saia G, Gill G: Store-operated calcium entry promotes the degradation of the transcription factor sp4 in resting neurons. Sci Signal 2014, 7:ra51. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 69.•. Callies C, Fels J, Liashkovich I, Kliche K, Jeggle P, Kusche-Vihrog K, Oberleithner H: Membrane potential depolarization decreases the stiffness of vascular endothelial cells. J Cell Sci 2011, 124:1936–1942. [ DOI ] [ PubMed ] [ Google Scholar ]

- 70. Becchetti A, Crescioli S, Zanieri F, Petroni G, Mercatelli R, Coppola S, Gasparoli L, D’Amico M, Pillozzi S, Crociani O et al. The conformational state of hERG1 channels determines integrin association, downstream signaling, and cancer progression. Sci Signal 2017:10. [ DOI ] [ PubMed ] [ Google Scholar ]

- 71. Zhou Y, Wong CO, Cho KJ, van der Hoeven D, Liang H, Thakur DP, Luo J, Babic M, Zinsmaier KE, Zhu MX et al. SIGNAL TRANSDUCTION. Membrane potential modulates plasma membrane phospholipid dynamics and K-Ras signaling. Science 2015, 349:873–876. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 72.•. Borodinsky LN, Belgacem YH: Crosstalk among electrical activity, trophic factors and morphogenetic proteins in the regulation of neurotransmitter phenotype specification. J Chem Neuroanat 2016, 73:3–8. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 73.••. Belgacem YH, Borodinsky LN: Inversion of sonic hedgehog action on its canonical pathway by electrical activity. Proc Natl Acad Sci U S A 2015, 112:4140–4145. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 74. Blackiston DJ, Anderson GM, Rahman N, Bieck C, Levin M: A novel method for inducing nerve growth via modulation of host resting potential: gap junction-mediated and serotonergic signaling mechanisms. Neurotherapeutics 2015, 12:170–184. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 75. Shen Y, Pfluger T, Ferreira F, Liang J, Navedo MF, Zeng Q, Reid B, Zhao M: Diabetic cornea wounds produce significantly weaker electric signals that may contribute to impaired healing. Sci Rep 2016, 6:26525. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 76. Rouabhia M, Park HJ, Zhang Z: Electrically activated primary human fibroblasts improve in vitro and in vivo skin regeneration. J Cell Physiol 2016, 231:1814–1821. [ DOI ] [ PubMed ] [ Google Scholar ]

- 77.••. Durant F, Morokuma J, Fields C, Williams K, Adams DS, Levin M: Long-term, stochastic editing of regenerative anatomy via targeting endogenous bioelectric gradients. Biophys J 2017, 112:2231–2243. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 78. Wilkinson TC, Gardener MJ, Williams WA: Discovery of functional antibodies targeting ion channels. J Biomol Screen 2015, 20:454–467. [ DOI ] [ PubMed ] [ Google Scholar ]

- 79. Lobo D, Lobikin M, Levin M: Discovering novel phenotypes with automatically inferred dynamic models: a partial melanocyte conversion in Xenopus . Sci Rep 2017, 7:41339. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 80.•. Pietak A, Levin M: Exploring instructive physiological signaling with the bioelectric tissue simulation engine (BETSE). Front Bioeng Biotechnol 2016:4. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 81. Moore D, Walker SI, Levin M: Cancer as a disorder of patterning information: computational and biophysical perspectives on the cancer problem. Converg Sci Phys Oncol 2017, 3:043001. [ Google Scholar ]

- 82. Lin L, Osan R, Tsien JZ: Organizing principles of real-time memory encoding: neural clique assemblies and universal neural codes. Trends Neurosci 2006, 29:48–57. [ DOI ] [ PubMed ] [ Google Scholar ]

- 83.•. Pezzulo G, Levin M: Re-membering the body: applications of computational neuroscience to the top-down control of regeneration of limbs and other complex organs. Integr Biol (Camb) 2015, 7:1487–1517. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 84. Adams RA, Huys QJ, Roiser JP: Computational psychiatry: towards a mathematically informed understanding of mental illness. J Neurol Neurosurg Psychiatry 2016, 87:53–63. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 85.•. Friston KJ, Stephan KE, Montague R, Dolan RJ: Computational psychiatry: the brain as a phantastic organ. Lancet Psychiatry 2014, 1:148–158. [ DOI ] [ PubMed ] [ Google Scholar ]

- 86. Cervera J, Meseguer S, Mafe S: The interplay between genetic and bioelectrical signaling permits a spatial regionalisation of membrane potentials in model multicellular ensembles. Sci Rep 2016, 6:35201. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 87. Pietak A, Levin M: Bioelectric gene and reaction networks: computational modelling of genetic, biochemical and bioelectrical dynamics in pattern regulation. J R Soc Interface 2017:14. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 88. Keijzer F, van Duijn M, Lyon P: What nervous systems do: early evolution, input–output, and the skin brain thesis. Adapt Behav 2013, 21:67–85. [ Google Scholar ]

- 89. Forrest MD: The sodium–potassium pump is an information processing element in brain computation. Front Physiol 2014, 5:472. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 90.••. Emmons-Bell M, Durant F, Hammelman J, Bessonov N, Volpert V, Morokuma J, Pinet K, Adams DS, Pietak A, Lobo D et al. Gap junctional blockade stochastically induces different species-specific head anatomies in genetically wild-type Girardia dorotocephala flatworms. Int J Mol Sci 2015, 16:27865–27896. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 91. Brophy JA, Voigt CA: Principles of genetic circuit design. Nat Methods 2014, 11:508–520. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 92. ten Wolde PR, Becker NB, Ouldridge TE, Mugler A: Fundamental limits to cellular sensing. J Stat Phys 2016, 162:1395–1424. [ Google Scholar ]

- 93. Mugler A, Levchenko A, Nemenman I: Limits to the precision of gradient sensing with spatial communication and temporal integration. Proc Natl Acad Sci U S A 2016, 113:E689–E695. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 94.•. Mitchell A, Lim W: Cellular perception and misperception: internal models for decision-making shaped by evolutionary experience. Bioessays 2016, 38:845–849. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 95. Antebi YE, Linton JM, Klumpe H, Bintu B, Gong M, Su C, McCardell R, Elowitz MB: Combinatorial signal perception in the BMP pathway. Cell 2017, 170 1184–1196.e1124. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 96.••. Bugaj LJ, O’Donoghue GP, Lim WA: Interrogating cellular perception and decision making with optogenetic tools. J Cell Biol 2017, 216:25–28. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 97.••. Grossberg S: Communication, memory, and development. In Progress in Theoretical Biology. Edited by Rosen R, Snell F. 1978. [ Google Scholar ]

- 98. Pezzulo G, Levin M: Embodying Markov blankets: Comment on ‘Answering Schrödinger’s question: a free-energy formulation’ by Maxwell James Désormeau Ramstead et al. Phys Life Rev 2018, 24:32–36. [ DOI ] [ PubMed ] [ Google Scholar ]

- 99. Pezzulo G, Levin M: Top-down models in biology: explanation and control of complex living systems above the molecular level. J R Soc Interface 2016:13. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 100. Friston K, Levin M, Sengupta B, Pezzulo G: Knowing one’s place: a free-energy approach to pattern regulation. J R Soc Interface 2015:12. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]
