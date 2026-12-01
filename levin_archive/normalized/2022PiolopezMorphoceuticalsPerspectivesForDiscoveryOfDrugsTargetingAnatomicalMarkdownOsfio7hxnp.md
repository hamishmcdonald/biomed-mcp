---
title: "Morphoceuticals: Perspectives for discovery of drugs targeting anatomical control mechanisms in regenerative medicine, cancer and aging"
year: "2022"
doi: "10.31219/osf.io/7hxnp"
source_format: "markdown"
source_path: "levin_archive/papers/2022PioLopezMorphoceuticalsPerspectivesForDiscoveryOfDrugsTargetingAnato.md"
quality: "ok"
quality_reasons: ""
---

# Morphoceuticals: Perspectives for discovery of drugs targeting anatomical control mechanisms in regenerative medicine, cancer and aging

Morphoceuticals: perspectives for discovery of drugs targeting anatomical control mechanisms in regenerative medicine, cancer, and aging

Léo Pio-Lopez1 and Michael Levin1,2,*

1 Allen Discovery Center, Tufts University, Medford, MA, USA

2 Wyss Institute for Biologically Inspired Engineering, Harvard University, Boston, MA, 02115, USA

* corresponding author:

200 Boston Ave., Suite 4600

Medford, MA 02155, USA

Email: michael.levin@tufts.edu

Running title: Drugs as morphoceuticals

Abstract

Morphoceuticals are a new class of interventions that target the setpoints of anatomical homeostasis for efficient, modular control of growth and form. Here, we focus on a subclass of these: electroceuticals, which specifically target the cellular bioelectrical interface - voltage-based mechanisms that coordinate cell groups toward specific morphological outcomes. Cellular collectives form bioelectrical networks via ion channels and gap junctions. The endogenous cellular ion flows are present across all tissues and are key to processing morphogenetic information, controlling gene expression and allowing cell networks to adaptively and dynamically control growth and pattern formation. Recent progress in understanding this physiological control system, including predictive computational models, suggests that targeting the bioelectrical interface can control embryogenesis and maintain shape against injury, senescence, and tumorigenesis. We propose a roadmap of efforts in drug discovery focused on manipulating endogenous bioelectric signaling for regenerative medicine, cancer suppression, and anti-aging therapeutics.

Highlights:

Growth, form, and function of complex organs rely on dynamic morphogenesis

Morphoceuticals manipulate anatomical decision-making by cellular collectives

Electroceuticals are a subclass of these, targeting tissues’ electrical interface

Drugs targeting bioelectrical computations impact birth defects, regeneration, cancer

Introduction: anatomical homeostasis, a central concept for biomedicine

One critical aspect of cell biology is the ability of groups of cells to collectively reach specific, large-scale anatomical outcomes. From single cells (eggs) to complex metazoan bodies, such cell collectives cooperate towards creating complex forms and defending them against tumorigenesis, aging, and injuries. Understanding the set of mechanisms that allow this is critical for innovating new therapeutics for birth defects, regenerative repair, and cancer: transformative biomedical therapeutics would be within reach if there were robust methods to communicate anatomical goal states to cell groups, coaxing them to build fresh organs and tissues as needed. What features of morphogenesis can be exploited to achieve this?

Importantly, while reliable and consistent, morphogenesis is not hardwired - it is plastic and dynamic (Figure 1). Cell collectives have ample resources to deal with a wide range of disruptors of their morphogenetic target states: the same anatomical configuration can be reached from different starting conditions, and despite significant perturbations [1]. For example, regenerative organisms, like salamanders, can re-grow a limb after amputation - the cells reproduce a normal limb and stop their activity when the precisely correct appendage is complete, regardless of the level of the original amputation. Deer re-grow huge amounts of antler bone and innervation each year, and even human organisms can regenerate livers. Tadpoles with scrambled faces still make normal frogs [2], as their craniofacial organs rearrange as needed during metamorphosis. This property is also found in the regulative development of early mammalian embryos that can recover from massive perturbation such as complete (natural or artificial) bisection, producing two identical normal bodies. While cells’ genetic hardware changes on evolutionary timescales, its remarkable physiological and computational (software) properties enable cellular collectives to form versatile machines that solve a wide range of problems in real-time. The emerging field at the intersection of diverse intelligence, computer science, and developmental biophysics is beginning to understand how cellular swarms deploy a kind of collective intelligence to navigate the space of possible anatomical shapes (“morphospace”) until the correct target morphology is reached, and despite perturbations [3, 4].

How do such cellular collectives know when to stop growing and remodeling? One set of models focuses on “anatomical homeostasis”: the competency to implement an error-minimization scheme towards an anatomical setpoint [4, 5]. This is a different way of thinking about morphogenesis – not as a set of outcomes that emerge inevitably from the unrolling of a fixed genome through molecular interactions, but instead as a real-time problem-solving process carried out by a machine with context-specific information-processing capabilities. This difference in perspective is crucial because it has strong implications for therapeutic interventions [6]. Most current approaches in molecular medicine assume that the only viable therapeutic target is the hardware: biological circuits must be re-wired bottom-up (e.g., via genomic editing or drugs that target specific protein activities). In contrast, the homeostatic perspective suggests that it may be possible to work top-down, rewriting the anatomical target or setpoint to induce a different outcome without changing the morphogenetic machinery itself. This corresponds to the shift seen in information technology, which went from exclusively hardware-based control in the 1940’s and 1950’s to exploitation of reprogrammability, modularity of competent subroutines, and high-level programming languages. Can medicine benefit from a similar transition?

Figure 1: Morphogenesis from different starting conditions, and despite significant perturbations in different organisms. A) Normal embryonic development produces complex morphologies from the progeny of a single egg cell – in effect regenerating an entire body from one cell which reliably completes a complex path through morphospace to the correct target morphology. B) Tiny pieces of planaria can rebuild the entire form of the organism by regeneration, rescaling as needed to maintain overall proportions. C) The anatomical transition from tadpole to frog requires significant remodeling of the head. Highly abnormal tadpole faces still make normal frog heads as the different anatomical parts migrate and rearrange until a normal head target morphology is reached. Panels A,B by Jeremy Guay of Peregrine Creative. Panel C taken with permission from [7].

Morphoceuticals are a novel class of therapeutics inspired by this perspective, developed to exploit the modular, error-correcting capabilities of tissues instead of trying to micromanage pathways. Here we focus on a subset of these – electroceuticals - that specifically target bioelectric networks using ion channel drugs and other modalities (Figure 2). Electroceutical approaches using direct external stimulation of peripheral nerves have been covered elsewhere [8-13]; these have shown promise but face the limitations that while suitable to trigger action potentials, electrodes are not able to set up the standing (stable) patterns of cellular Vmem that are essential for organ-level bioelectric control. Here, we focus on drug approaches for manipulating the native bioelectric interface (ion channels and gap junctions), and especially expand its relevance beyond neurons to include all body cells. We review recent work that explains why bioelectric networks are such a compelling therapeutic target for developmental defects, regeneration, and cancer. We also review evidence suggesting that aging, which has not heretofore been explored in the literature on bioelectricity [7, 14, 15], constitutes another instantiation of morphogenetic dysregulation that may also respond to targeting bioelectric networks, and offer our perspective on paths forward for electroceutical drug discovery.

Figure 2: Landscape of biomedical interventions. Bottom-up approaches focus on micromanaging molecular mechanisms directly (rewiring the hardware) while top-down approaches seek to exploit the innate computational capacities of tissues by providing triggering stimuli (rewriting the software). In this article, we focus on morphoceuticals and particularly on the sub-domain of electroceuticals, which target ion channels. GRN = gene-regulatory network.

Developmental bioelectricity: a medium for anatomical control

How do tissues store setpoints and coordinate cellular activity across distance [16]? Much as occurs in the brain, this is implemented by bioelectrical networks [17] throughout the body. Developmental bioelectricity is the ubiquitous exchange of slowly changing ion-based voltage signals within and among cells [18], which underlies collective decision-making at the tissue level. All cells respond to changes in transmembrane voltage potential (Vmem). In this sense, other cells are similar to neurons: their electric state is determined by their ion channels, transporters and pumps, and by gap junctions (electrical synapses), which propagate electric state between neighboring cells (see Figure 3A,B). A cell’s bioelectric state is a function of past experience, extracellular signaling, and signals from immediate neighbors – those directly connected via gap junctions. Bioelectric signaling has been shown to regulate a range of phenotypes in human cells, for example differentiation in mesenchymal stem cells [19-22].

More important that single cell states however, is the fact that together, the voltage state of cells form a network – a tissue-wide bioelectrical pattern that ultimately triggers the changes in gene expression required to attain a specific morphogenetic goal. The bioelectric code maps prepatterns of voltage into organ size, shape, and placement information via transduction by a set of mechanisms including neurotransmitter gating, calcium signaling, and voltage-sensitive phosphatases (Figure 3). Whereas the electrical neural networks of the brain guide muscles to implement behavioral goals, the ancient bioelectric networks of the body guide cell activity to implement morphogenetic goals, via storage and implementation of slowly-changing anatomical prepatterns [6, 23-27].

Spatiotemporal patterns of Vmem in vivo are instructive for reaching specific morphogenetic outcomes. Microinjection of mRNA encoding Kir6.2 ion channels into blastomeres of frog embryos can reproduce the bioelectric state characteristic of the native eye field in ectopic locations [28], by mimicking the native patterns that regionalize the face [29, 30]. Doing this in precursors of gut or other tissues - locations that never show competency to become eye when induced by the ”master” eye gene Pax6 – induces the development of entire eyes that can connect to the nervous system and provide vision. Similarly, regenerating planaria, which normally reliably reproduce a head at one end and a tail at the other, can be coaxed into viable two-head or no-head forms by targeting the bioelectrical gradients in regenerating fragments [31-33], or even to grow heads corresponding to other species of planaria [34], all without any genomic editing. What these morphoceutical interventions have in common is that in all cases, the input stimulus is informationally very simple – it doesn’t attempt to provide instructions to individual cells on how to build an eye or a head: it provides a high level master regulator that says “build organ X here”, and relies on the competency of the underlying cellular and molecular mechanisms to fill in the details [1, 3]. This is a very desirable property from the perspective of regenerative medicine interventions: the less we need to micromanage, the more robust the outcomes. For example, inducing a second head in this manner produces well-scaled heads appropriate to the body, while induction using a canonical molecular mechanism (Wnt pathway) induces tiny heads because the size control has to be handled separately when approaching the problem bottom-up [32].

As befits a native control system, ion channels have been implicated in numerous channelopathies of embryonic embryogenesis [35-41]. The human phenotypes are well-modeled by functional experiments in species like fruit fly, zebrafish, mouse, and frog, which implicate numerous ion channels such as Kir2.1 and gap junctions (connexins) [36, 42-44].

Figure 3: Mechanisms of developmental bioelectricity. (A) Movement of ions through ion channel proteins on all cells’ surfaces sets the Vmem (resting potential across the membrane). That Vmem can be communicated to the cell’s neighbors via gap junctions (cyan arrows) – electric synapses. (B) the interactions of cell voltage transitions establish stable distributions of Vmem across tissues, such as shown here at one developmental timepoint of the frog embryo face, showing the future number and locations of eyes, mouth, and other craniofacial organs. (C) Interventions designed to manipulate these gradients can target the native physiological computation machinery such as drug or light approaches to open/close ion channels and gap junctions, or move the neurotransmitter and other small molecular signals that propagate through these networks. Recent efforts have utilized computational models [45-47] to guide these techniques toward specific bioelectric patterning outcomes, which in turn regulate gene expression and cell movement to achieve organogenesis. Images A,C courtesy of Jeremy Guay of Peregrine Creative. Image B taken with permission from [29].

Overall, the manipulation of the bioelectrical pattern hold great promise for the control of morphogenesis [48] and thus for regenerative medicine. Bioelectric interventions can work at several levels. For example, electrotaxis has been exploited for the control of cell movement in wound healing [49-54]. At the level of specific organs, malformations induced by mutations and teratogens can be reversed. For example, profound defects of brain structure and function induced by teratogens can be reversed by reinforcing normal endogenous voltage pre-patterns in Xenopus [55]. Pai et al. showed that brain developmental defects induced by mutation of key neurogenesis genes such as Notch can be rescued by misexpression or activation of native HCN2 (hyperpolarization-activated cyclic nucleotide-gated) channels [56]. As voltage-regulated ion channels, HCN2 are context-sensitive: they increase hyperpolarization of slightly polarized cells but have no effect on depolarized cells. Thus, they function as “contrast enhancers” that sharpen weakened differences in Vmem across compartment boundaries similar to the way a sharpen filter works to emphasize order in a fuzzy image.

Pai et al. developed a computational model of the endogenous bioelectrical circuit that sets the brain prepattern, modeling the function of HCN2 channels to reinforce the voltage potential differences that demarcate the edges of the brain in development [55]. This model suggested that bioelectric drugs that mimic the effect of HCN2 overexpression should rescue brain teratogenesis via local and long-range bioelectric repair. Indeed, both lamotrigine and gabapentin, both already approved for use in humans for other indications, rescued teratogen-induced defects in xenopus embryos [45, 57, 58]. The ability to repair complex organ defects of the brain, face, heart, and gut by simple (and systemic) application of a single, repurposed channel activator reveals the potential of this approach: it relies on the computational capacity of the tissues to do the heavy lifting [4, 16], using computation to identify simple triggers that do not require manual control of gene levels, localization, stem cell behavior, etc.

Above the organ level, bioelectric signaling has been shown to be a promising target to induce the regeneration of entire appendages. In rats, limb regeneration can be augmented by bioelectric signals [59-63]. In a frog model of tail regeneration (which includes muscle, spinal cord, blood vessels, and skin), complete regrowth in non-regenerative conditions has been shown by the 1-hour application of a simple ionophore, which induces a pro-regenerative state in the wound and then does not need to be maintained during the 10 days of regeneration [64]. The rapid inductive aspect is also seen in non-bioelectric morphoceuticals, such as a bioreactor-delivered drug cocktail in adult frogs that triggered 18+ months of leg regeneration [65, 66] after just 24 hours of treatment.

Cancer as a developmental defect: new diagnostic and treatment modalities

One way to think about cancer is as a shrinking of the computational boundary from organ-sized back down to the level of a single cell, at which point cells resume their ancient unicellular past and treat the rest of the body as external environment [67-70]. This model predicts that cancer would be driven by a dysregulation of the computational glue that normally keeps cells working towards organ-level morphogenetic goals [71], for example bioelectric signaling.

It has been known for decades that tumors have depolarized bioelectric signatures and abnormal electrical connectivity compared to normal tissue [72-75], in addition to excessive sodium accumulation [76-78]. Moreover, tumorigenesis starts with the bioelectric disconnection of cells from the larger somatic morphogenetic network [79, 80], and metastatic melanoma can be induced in the absence of carcinogens or oncogenic mutations simply by dysregulating the bioelectric signaling between two cell types [81, 82]. Indeed, some authors have described cancer as a special case of channelopathies – the onco-channelopathies [83-90]. It is important to keep in mind that while abnormal bioelectric states can be induced by mutant ion channels, the dynamic nature of channel signaling (they can be opened or closed post-translationally) ensures that a plethora of physiological events can induce these states in the absence of any genetic lesions [91].

Studies in model organisms support the diagnostic and therapeutic promise of targeting the tumor bioelectric state (Figure 4). In tadpoles, nascent tumors induced by microinjection of human oncogene mRNA are depolarized compared to normal tissue and can be detected in advance using voltage-sensitive fluorescent dyes [92], offering promise

Figure 4: Bioelectricity underlies cancer and its treatment. A) Cells during tumorigenesis depolarize at a very early step. The prospective tumor site can be revealed using voltage-sensitive fluorescent dyes. B) Tumorigenesis induced by human oncogenes such as KRAS mutations can be suppressed by manipulating the bioelectric state (B, white dashed circles) [92, 93] (Bi, and Bii the location of the tumor with red fluorescent marker on the oncoprotein). C) Tumor formation is suppressed by the co-injection of a hyperpolarizing ion channel (Ci). This effect occurs despite the presence of very strong continued expression of the oncoprotein (fluorescently labeled with red signal, Cii). D) This suppression can be induced at long-distance when the hyperpolarizing channel is injected on the opposite side of the embryo. This shows that the voltage of the environment - the bioelectrical pattern - is fundamental for cell coordination even at long-distance from the tumor [94, 95]. Images A) are used with permission from [92] and [29]. Panels B) and C) are used with permission from [92].

for early, non-invasive detection of cancer and for visualizing tumor boundaries during surgical intervention. Furthermore, co-injecting a hyperpolarizing ion channel greatly reduces tumor formation despite the overexpression of strong human oncogenes such as Xrel3 or KRAS [92, 93]. Critical for therapeutic potential, hyperpolarization can still produce cancer normalization when it occurs after tumors have formed, as well as at long-range, via a gap junction-dependent mechanism [94, 95]. This shows that hyperpolarization induced by pharmacological, genetic, or even light-based stimuli, could be used to prevent or revert tumors, and ion channels are beginning to be implicated in tumor resistance [96]. Because of their essential role in controlling the spread of morphogenetic (or cancer-suppressive) signals throughout the body, gap junctions and connexins have also been proposed as therapeutic targets in cancer [79, 97, 98].

Very recently, Mathews et al. showed that ion channel drugs can suppress cancer phenotype in glioblastoma cell lines [99]. Since glioblastoma overgrowth and drug resistance are characterized by depolarized resting membrane potentials and an acidic extracellular pH in the inter-tumor environment, the authors sought to identify potential treatments by screening a panel of drugs that induce hyperpolarization and/or disrupt of proton pumps. They screened varying concentrations of 47 compounds (and combinations thereof), most of which were modulators of ion channels, to identify treatments that suppress cancer phenotype. The most effective treatments for reducing proliferation, inducing senescence, and promoting differentiation in human U87 cells in vitro were the following combinations: NS1643 and pantoprazole; retigabine and pantoprazole; and pantoprazole or NS1643 with temozolomide. Since all of these are FDA-approved for other uses, drug repurposing could be a key factor in the development of electroceuticals as an alternative or adjunct to chemotherapy in treatment of glioblastoma and other cancers.

Aging as a morphostasis defect: bioelectricity as a regulator of cellular and organismal aging

Maintaining order at the tissue level is a highly dynamic task: failures lead to cancer [68, 100-102] and disorganization (such as that of the rosettes of the tongue surface when input via the lingual nerve is suppressed [103]). However, the most consistent and pervasive result of the failure of the body’s constant regenerative efforts is aging.

Aging in humans is the progressive loss of function of biological processes with a decline of the capacity to maintain anatomical homeostasis and to reproduce, and results in progressive organ malfunctions, diseases, and ultimately, death. The traditional conceptual biogerontological framework enunciates that aging is a process of damage accumulation caused by energy metabolism and mitochondrial function, and that cell proliferation and lifespan are limited by replicative senescence caused by telomere shortening [104]. Here, we propose aging as a morphostasis defect; specifically, we hypothesize that it is an on-going developmental process with likely inputs from the ubiquitous bioelectrical control system that could link the seven pillars of aging [105] (see Figure 5). Next, we discuss some of the potential links between aging, aging-related diseases and bioelectricity, and the opportunities these create for biomedical research.

Figure 5: Aging as a morphostasis defect. In this framework, aging is a developmental defect and as such may be driven by disorders of bioelectricity – a key informational layer for anatomical control. The seven pillars depicted here can be linked to developmental bioelectricity. Solid arrows indicate known mechanistic links; dashed arrows indicate hypothesized links to be tested.

The links between aging, aging-related diseases and bioelectricity via ion channels are starting to be discovered [106-108]. Rates of cellular or organismal aging have been shown to be regulated by ion channels. In a few cases, specific types of ion channels and downstream transducers have been associated with aging. The 7 pillars of aging can be linked directly or indirectly to aging [105]. Indeed, ion channels has been associated to metabolism and inflammation during aging [107]. Stem cells and regeneration are controlled by developmental bioelectricity [7]. Epigenetic alterations has been linked to changes in the bioelectrical pattern during tadpole regeneration [109]. Proteostasis is regulated by lysosomal function that is regulated by ion channels [108]. Several stress regulated ion channels exist [110, 111] and macromolecular damage affects ion channels [112] and may impair the bioelectrical pattern responsible for the maintenance of the anatomy. More specifically, ion channels and transporters influence aging and longevity via the regulation of membrane excitability, Ca2+ homeostasis, mitochondrial and endolysosomal function, and the transduction of sensory stimuli [108]. Ion channels are also implicated in aging-related diseases impacting the heart, brain, cancer and the eye [106] and in aging-related inflammation via mitochondrial functions [107]. Channelopathies are also often associated with organ failure during aging [113].

Aging-dependent deterioration of neuronal activity has been linked to changes in Ca2+ homeostasis [114, 115]. In age-related cardiovascular diseases, Toro et al. observed NO release associated with a reduction in the density of the BKCa alpha subunit in coronary smooth muscle [116], indicating decreased expression during aging. Sinoatrial node (SAN) dysfunction can also be related to changes in the activity of several ion channels that control appropriate directionalities of ionic fluxes in the SAN and cardiac muscle [106]. In addition, studies showed a link between Hutchinson-Gilford progeria syndrome (HGPS) and bioelectricity. An alteration of posttranslational modification of progerin that contributes to the phenotype of premature aging in HGPS patients could be caused by an abnormal cytosolic Ca2+ concentration due to upregulation of the transient receptor potential vanilloid type 2 (TRPV2) calcium channel [117, 118].

Rejuvenation strategies including blood factors, metabolic manipulations, senolytics and cellular reprogramming have been developed recently to delay and potentially reverse the ageing process [119]. Several of these approaches appear to have an impact on bioelectricity and regulate the behavior of ion channels. Metformin acts on nutrient-sensing pathways involved in the rejuvenation effects of dietary regimens [119] and has several effects on bioelectricity. It restores electrophysiology of small conductance calcium-activated potassium channels in the atrium of GK diabetic rats [120] and normalizes the aberrant intracellular Ca2+ clearing induced by high glucose in adult rat myocytes [121]. Blood factors can have a pro-rejuvenation effect as shown by the positive impact of young blood on the liver, muscle and brain [122]. Wnt signalling underlying the differentiation bias of aged muscle stem cell is reversed by young blood factors [123]. Wnt signalling influences ion channels and is aberrantly activated in several human diseases including cancer [124]. For example, inhibition of the Wnt signaling pathway downregulates CaV 1.2 in aging models characterized by an altered osteogenic differentiation [125]. More globally, Wnt signalling can be modulated by variation in K+ and Ca2+ fluxes across cell membrane induced by changes in transmembrane potential [126].

Besides mechanistically testing the links between ion channel disfunction and specific aging processes, it will be essential to determine what happens to the bioelectric prepatterns during aging. What about the bioelectric states goes awry toward the end of the healthspan? Do the bioelectric cues get weaker, or are the cues there but cellular ability to perceive them (and act on them) wanes? In particular, in addition to life extension assays in canonical model systems (mice), it will be essential to understand what happens in apparently immortal species like planaria. It is tempting to hypothesize that their lack of aging, cancer resistance, and incredible regenerative capacity all stem from the same thing: remarkably strong tissue-level morphogenetic control mechanisms, which are known to involve bioelectric pattern control [127].

Conclusion and perspectives: a roadmap for morphoceutical discovery and opportunities

Rational control of bioelectrical states has immense potential for biomedical applications in regeneration, cancer and aging. Several key attributes make bioelectric states an especially attractive target for drug discovery for regeneration, cancer, aging, and indeed, for any disease that can be seen as a defect or dysregulation of morphogenesis [15, 24, 128, 129]. First, many studies demonstrate that bioelectric states constitute a ”master signal”, they can control morphogenetic cascades and avoid the need to micromanage extremely complex spatiotemporal biochemical interactions via genetic engineering or classical molecular biology. Instead accurate generation or regeneration of specific parts can be induced by the simple imposition of specific voltage patterns, as shown for planarian heads [130], eyes [28], or frog tails [64] as described above.

Second, bioelectric signaling seems to require only a brief, transient trigger stimulus. For example, in rat mesenchymal cells in vitro, a brief electrical stimulus induces long-lasting osteogenic effects, suggesting it could provide powerful synergy with bone tissue engineering therapies [131]. Similarly, manipulation of bioelectrical states for just one to three hours triggers an 8– or 10-day program of regeneration for planarian heads and tadpole tails, respectively [32, 64].

Third, ion-channel-targeting drugs are the third best-selling group of prescribed drugs worldwide [132], providing a large pool of candidates that can be screened for repurposing as electroceuticals. In addition, only a small percentage of the 400 annotated ion-channel genes predicted in the human genome have been targeted, so there are many novel targets for drug discovery as well.

The ideal way to control this native interface is via channel-, pump-, and gap junction-targeting compounds (although light, vibration, and other exotic modalities may someday augment this technology). Repurposing of drugs that are already FDA-approved may be particularly expedient for discovery of morphoceuticals. Despite the large number of channel drugs that are already known and tested, this is only a small percentage of ion-channels that have been targeted for drug development [132]. Beyond drug repurposing, the in silico results on the opening and closing of ion channels will also suggest the design of new compounds using traditional drug design methods, to fill out the massive space of possible electroceuticals.

This effort will require the development of tools that scrape transcriptomic databases (such as EDEn) revealing which ion channels are potential targets for intervention in a specific tissue [133] (Figure 6). Computational modelling will also be key to simulate bioelectrical dynamics to predict the bioelectrical pattern resulting from opening or closing specific targeted channels with existing drugs. In silico results will predict the effects of specific drugs targeting tissue-specific ion channels, suggesting specific in vivo experiments to assess their potential for regeneration, repair or cancer normalization.

For a specific purpose, the software will make suggestions regarding which channels to target, and in what way (temporal profile, and which drugs) in order to obtain the targeted bioelectrical pattern within tissue. A key ingredient to this workflow however is the development of physiomic datasets – across patients, ages, body regions, and health/disease states. When the physiomic data catch up in volume to the deluge of transcriptional, genetic, epigenetic, and metabolic datasets that are now available, the next generation of bioelectric interventions will be immediately within reach (especially given the availability of machine learning and data mining tools).

Figure 6: Roadmap for morphoceutical discovery. In order to change the bioelectrical pattern found in diseases, existing transcriptomic databases can be used to identify potential ion channels targets in any tissue. This result can then be fed as an input to a bioelectrical model to simulate the bioelectrical pattern after intervention, and reverse or search the model to determine candidate drugs that will move the current bioelectrical state toward the desired one. This exact strategy was used to identify brain damage repair drugs [134]. Image used with permission from [133].

One aspect of this strategy is key. The goal is not to simply find drugs that up- or down-regulate specific channels in the same way one would address over- or under-expressed transcription factors. It is, for example, already known that ion channel drugs are very promising cancer drugs [135-141]. However, the real promise of this technology will only be realized when they are seen not as rewiring agents mechanically targeting specific gene products or even pathways, but signals (like a keyboard-press on a computer interface) designed to manipulate the bioelectrically-mediated decision-making of cell networks. This requires a different class of computational models that treats the underlying tissue as a computational agent, not a simple dynamical system [1, 142-144]. This in turn suggests the urgency of development (and integration into molecular-biological and physiological models) of computational frameworks, such as causal information theory, that seek to decode the information flow between cells during health and disease [76, 144-146] or integrative network representation for drug discovery [147, 148] including the transcriptional representation of the electrome using EDEn for example [133].

A second aspect is the non-locality of bioelectric information [149]. Much as in the brain, a number of disease states receive input from distant locations. For example, embryonic brain structure can be both damaged and repaired by bioelectric states occurring on the other side of the animal [150, 151]. The same is true for tumorigenesis [152, 153], and the amputation status of one limb can be read out from the bioelectric signals of the contralateral (untouched) limb [154]. This suggests the possibility of surrogate site diagnostics and treatment, and makes it imperative that bioelectric models and drug searches not focus on the local site of a wound or defect but consider the entire organism as a potential interface for treatment.

Taken together, a picture emerges in which the regenerative medicine of the future can stand on the shoulders of two giants: computer science and cognitive/behavioral science. Computational neuroscience progress reveals how a multiscale approach to the brain (not only molecular, but circuit, network, and even psychology-level) is providing a full-stack understanding of the control of behavior. We suggest that the same strategy can be applied in regenerative medicine, by targeting bioelectricity as the computational glue that binds cells together to common purpose in vivo, and embracing the idea that causally effective interventions can be applied at levels higher than that of molecules [6, 144, 155, 156]. Definitive approaches to aging, cancer, traumatic injury, and birth defects await, limited only by our ability to see tissues as competent information-processing agents which we now have the tools to meet on their own level.

Acknowledgements

We gratefully acknowledge funding from Templeton World Charity Foundation (TWCF0606), the Guy Foundation, and the John Templeton Foundation (62212).

Competing Interests Statement:

M.L. is a co-founder of Morphoceuticals Inc., a company seeking to develop bioelectric approaches to regeneration.

References

1. Levin, M., Collective Intelligence of Morphogenesis as a Teleonomic Process, in Teleology, P.A. Corning, Editor. 2023, MIT Press: Cambridge.

2. Vandenberg, L.N., D.S. Adams, and M. Levin, Normalized shape and location of perturbed craniofacial structures in the Xenopus tadpole reveal an innate ability to achieve correct morphology. Developmental Dynamics, 2012. 241(5): p. 863-78.

3. Fields, C. and M. Levin, Competency in Navigating Arbitrary Spaces as an Invariant for Analyzing Cognition in Diverse Embodiments. Entropy (Basel), 2022. 24(6).

4. Pezzulo, G. and M. Levin, Top-down models in biology: explanation and control of complex living systems above the molecular level. J R Soc Interface, 2016. 13(124).

5. Harris, A.K., The need for a concept of shape homeostasis. Biosystems, 2018. 173: p. 65-72.

6. Mathews, J. and M. Levin, The body electric 2.0: recent advances in developmental bioelectricity for regenerative and synthetic bioengineering. Curr Opin Biotechnol, 2018. 52: p. 134-144.

7. Levin, M., Bioelectric signaling: Reprogrammable circuits underlying embryogenesis, regeneration, and cancer. Cell, 2021. 184(4): p. 1971-1989.

8. Jia, M.P., et al., Bioelectronic control of chloride ions and concentration with Ag/AgCl contacts. Apl Materials, 2020. 8(9).

9. Ovens, L., Electrical stimulation therapy and electroceutical treatment for the management of venous leg ulcers. Br J Community Nurs, 2017. 22 Suppl 3(Sup3): p. S28-S36.

10. Tuszynski, J., T.M. Tilli, and M. Levin, Ion Channel and Neurotransmitter Modulators as Electroceutical Approaches to the Control of Cancer. Curr Pharm Des, 2017. 23(32): p. 4827-4841.

11. Sen, C.K., et al., Electroceutical Management of Bacterial Biofilms and Surgical Infection. Antioxid Redox Signal, 2020. 33(10): p. 713-724.

12. Famm, K., et al., Drug discovery: a jump-start for electroceuticals. Nature, 2013. 496(7444): p. 159-61.

13. Pavlov, V.A. and K.J. Tracey, Bioelectronic medicine: Preclinical insights and clinical advances. Neuron, 2022. 110(21): p. 3627-3644.

14. Harris, M.P., Bioelectric signaling as a unique regulator of development and regeneration. Development, 2021. 148(10).

15. Bates, E., Ion channels in development and cancer. Annu Rev Cell Dev Biol, 2015. 31: p. 231-47.

16. Pezzulo, G. and M. Levin, Re-membering the body: applications of computational neuroscience to the top-down control of regeneration of limbs and other complex organs. Integr Biol (Camb), 2015. 7(12): p. 1487-517.

17. Fields, C., J. Bischof, and M. Levin, Morphological Coordination: A Common Ancestral Function Unifying Neural and Non-Neural Signaling. Physiology, 2020. 35(1): p. 16-30.

18. Levin, M., The Computational Boundary of a "Self": Developmental Bioelectricity Drives Multicellularity and Scale-Free Cognition. Front Psychol, 2019. 10: p. 2688.

19. Sundelacruz, S., et al., Membrane Potential Depolarization Alters Calcium Flux and Phosphate Signaling During Osteogenic Differentiation of Human Mesenchymal Stem Cells. Bioelectricity, 2019. 1(1): p. 56-66.

20. Sundelacruz, S., M. Levin, and D.L. Kaplan, Comparison of the depolarization response of human mesenchymal stem cells from different donors. Sci Rep, 2015. 5: p. 18279.

21. Sundelacruz, S., M. Levin, and D.L. Kaplan, Depolarization alters phenotype, maintains plasticity of predifferentiated mesenchymal stem cells. Tissue engineering. Part A, 2013. 19(17-18): p. 1889-908.

22. Sundelacruz, S., M. Levin, and D.L. Kaplan, Membrane potential controls adipogenic and osteogenic differentiation of mesenchymal stem cells. PLoS One, 2008. 3(11): p. e3737.

23. Levin, M., Molecular bioelectricity: how endogenous voltage potentials control cell behavior and instruct pattern regulation in vivo. Molecular Biology of the Cell, 2014. 25(24): p. 3835-3850.

24. Levin, M. and C.J. Martyniuk, The bioelectric code: An ancient computational medium for dynamic control of growth and form. Biosystems, 2018. 164: p. 76-93.

25. Sundelacruz, S., M. Levin, and D.L. Kaplan, Role of membrane potential in the regulation of cell proliferation and differentiation. Stem Cell Rev Rep, 2009. 5(3): p. 231-46.

26. McLaughlin, K.A. and M. Levin, Bioelectric signaling in regeneration: Mechanisms of ionic controls of growth and form. Dev Biol, 2018. 433(2): p. 177-189.

27. Sullivan, K.G. and M. Levin, Neurotransmitter signaling pathways required for normal development in Xenopus laevis embryos: a pharmacological survey screen. J Anat, 2016. 229(4): p. 483-502.

28. Pai, V.P., et al., Transmembrane voltage potential controls embryonic eye patterning in Xenopus laevis. Development, 2012. 139(2): p. 313-23.

29. Vandenberg, L.N., R.D. Morrie, and D.S. Adams, V-ATPase-dependent ectodermal voltage and pH regionalization are required for craniofacial morphogenesis. Dev Dyn, 2011. 240(8): p. 1889-904.

30. Adams, D.S., et al., Bioelectric signalling via potassium channels: a mechanism for craniofacial dysmorphogenesis in KCNJ2-associated Andersen-Tawil Syndrome. J Physiol, 2016. 594(12): p. 3245-3270.

31. Pezzulo, G., et al., Bistability of somatic pattern memories: stochastic outcomes in bioelectric circuits underlying regeneration. Philos Trans R Soc Lond B Biol Sci, 2021. 376(1821): p. 20190765.

32. Durant, F., et al., The Role of Early Bioelectric Signals in the Regeneration of Planarian Anterior/Posterior Polarity. Biophys J, 2019. 116(5): p. 948-961.

33. Durant, F., et al., Physiological controls of large-scale patterning in planarian regeneration: a molecular and computational perspective on growth and form. Regeneration (Oxf), 2016. 3(2): p. 78-102.

34. Emmons-Bell, M., et al., Gap Junctional Blockade Stochastically Induces Different Species-Specific Head Anatomies in Genetically Wild-Type Girardia dorotocephala Flatworms. Int J Mol Sci, 2015. 16(11): p. 27865-96.

35. Srivastava, P., et al., A Meta-Analysis of Bioelectric Data in Cancer, Embryogenesis, and Regeneration. Bioelectricity, 2021. 3(1): p. 42-67.

36. Srivastava, P., et al., A Meta-Analysis of Bioelectric Data in Cancer, Embryogenesis, and Regeneration. Bioelectricity, 2020. in press(1): p. 42-67.

37. Sun, A.X., et al., Potassium channel dysfunction in human neuronal models of Angelman syndrome. Science, 2019. 366(6472): p. 1486-1492.

38. Smith, R.S., et al., Sodium Channel SCN3A (NaV1.3) Regulation of Human Cerebral Cortical Folding and Oral Motor Development. Neuron, 2018. 99(5): p. 905-913 e7.

39. Bauer, C.K., et al., Mutations in KCNK4 that Affect Gating Cause a Recognizable Neurodevelopmental Syndrome. Am J Hum Genet, 2018. 103(4): p. 621-630.

40. Masotti, A., et al., Keppen-Lubinsky Syndrome Is Caused by Mutations in the Inwardly Rectifying K(+) Channel Encoded by KCNJ6. American journal of human genetics, 2015. 96(2): p. 295-300.

41. Kortum, F., et al., Mutations in KCNH1 and ATP6V1B2 cause Zimmermann-Laband syndrome. Nature genetics, 2015. 47(6): p. 661-7.

42. George, L.F., et al., Ion Channel Contributions to Wing Development in Drosophila melanogaster. G3 (Bethesda), 2019. 9(4): p. 999-1008.

43. Yi, C., et al., A calcineurin-mediated scaling mechanism that controls a K(+)-leak channel to regulate morphogen and growth factor transcription. Elife, 2021. 10.

44. Perathoner, S., et al., Bioelectric signaling regulates size in zebrafish fins. PLoS genetics, 2014. 10(1): p. e1004080.

45. Pai, V.P., et al., HCN2 Channel-Induced Rescue of Brain Teratogenesis via Local and Long-Range Bioelectric Repair. Frontiers in Cellular Neuroscience, 2020. 14(136): p. 136.

46. Cervera, J., et al., From non-excitable single-cell to multicellular bioelectrical states supported by ion channels and gap junction proteins: Electrical potentials as distributed controllers. Prog Biophys Mol Biol, 2019. 149: p. 39-53.

47. Cervera, J., et al., Bioelectrical coupling in multicellular domains regulated by gap junctions: A conceptual approach. Bioelectrochemistry, 2018. 123: p. 45-61.

48. Levin, M., Bioelectrical approaches to cancer as a problem of the scaling of the cellular self. Progress in Biophysics & Molecular Biology, 2021. 165: p. 102-113.

49. Feng, J.F., et al., Electrical Guidance of Human Stem Cells in the Rat Brain. Stem Cell Reports, 2017. 9(1): p. 177-189.

50. Zajdel, T.J., et al., SCHEEPDOG: Programming Electric Cues to Dynamically Herd Large-Scale Cell Migration. Cell Syst, 2020. 10(6): p. 506-514 e3.

51. Song, B., et al., Electric signals counterbalanced posterior vs anterior PTEN signaling in directed migration of Dictyostelium. Cell Biosci, 2021. 11(1): p. 111.

52. Mehta, A.S., et al., Physiological electric fields induce directional migration of mammalian cranial neural crest cells. Dev Biol, 2021. 471: p. 97-105.

53. Jiang, T.-X., et al., Global feather orientations changed by electric current. iScience, 2021. 24(6): p. 102671.

54. Zhao, S., A.S. Mehta, and M. Zhao, Biomedical applications of electrical stimulation. Cell Mol Life Sci, 2020. 77(14): p. 2681-2699.

55. Pai, V.P., et al., HCN2 Rescues brain defects by enforcing endogenous voltage pre-patterns. Nat Commun, 2018. 9(1): p. 998.

56. Pai, V.P., et al., Endogenous gradients of resting potential instructively pattern embryonic neural tissue via Notch signaling and regulation of proliferation. J Neurosci, 2015. 35(10): p. 4366-85.

57. Pai, V.P., et al., HCN2 Channel-Induced Rescue of Brain Teratogenesis via Local and Long-Range Bioelectric Repair. Front Cell Neurosci, 2020. 14: p. 136.

58. Pai, V.P. and M. Levin, HCN2 channel-induced rescue of brain, eye, heart and gut teratogenesis caused by nicotine, ethanol and aberrant notch signalling. Wound Repair Regen, 2022.

59. Leppik, L.P., et al., Effects of electrical stimulation on rat limb regeneration, a new look at an old model. Scientific Reports, 2015. 5(1): p. 1–9.

60. Oliveira, K.M.C., et al., Electrical stimulation shifts healing/scarring towards regeneration in a rat limb amputation model. Sci Rep, 2019. 9(1): p. 11433.

61. Sisken, B.F., I. Fowler, and S. Romm, Response of amputated rat limbs to fetal nerve tissue implants and direct current. J Orthop Res, 1984. 2(2): p. 177-89.

62. Becker, R.O. and J.A. Spadaro, Electrical stimulation of partial limb regeneration in mammals. Bulletin of the New York Academy of Medicine, 1972. 48(4): p. 627-41.

63. Libbin, R.M., et al., Partial regeneration of the above-elbow amputated rat forelimb. II. Electrical and mechanical facilitation. Journal of Morphology, 1979. 159(3): p. 439-52.

64. Tseng, A.S., et al., Induction of vertebrate regeneration by a transient sodium current. J Neurosci, 2010. 30(39): p. 13192-200.

65. Murugan, N.J., et al., Acute multidrug delivery via a wearable bioreactor facilitates long-term limb regeneration and functional recovery in adult Xenopus laevis. Sci Adv, 2022. 8(4): p. eabj2164.

66. Herrera-Rincon, C., et al., Brief Local Application of Progesterone via a Wearable Bioreactor Induces Long-Term Regenerative Response in Adult Xenopus Hindlimb. Cell Reports, 2018. 25(6): p. 1593-+.

67. Levin, M., Bioelectrical approaches to cancer as a problem of the scaling of the cellular self. Prog Biophys Mol Biol, 2021. 165: p. 102-113.

68. Rubin, H., Cancer as a dynamic developmental disorder. Cancer Res, 1985. 45(7): p. 2935-42.

69. Bussey, K.J., et al., Ancestral gene regulatory networks drive cancer. Proceedings of the National Academy of Sciences of the United States of America, 2017. 114(24): p. 6160-6162.

70. Davies, P.C.W. and C.H. Lineweaver, Cancer tumors as Metazoa 1.0: tapping genes of ancient ancestors. Physical Biology, 2011. 8(1): p. 015001.

71. Levin, M., The Computational Boundary of a “Self”: Developmental Bioelectricity Drives Multicellularity and Scale-Free Cognition. Frontiers in Psychology, 2019. 10(2688): p. 2688.

72. Aasen, T., et al., The relationship between connexins, gap junctions, tissue architecture and tumour invasion, as studied in a novel in vitro model of HPV-16-associated cervical cancer progression. Oncogene, 2003. 22(39): p. 7969-7980.

73. Chernet, B.T. and M. Levin, Endogenous Voltage Potentials and the Microenvironment: Bioelectric Signals that Reveal, Induce and Normalize Cancer. Journal of clinical & experimental oncology, 2013. Suppl 1.

74. Loch-Caruso, R. and J.E. Trosko, Inhibited intercellular communication as a mechanistic link between teratogenesis and carcinogenesis. Crit Rev Toxicol, 1985. 16(2): p. 157-83.

75. Trosko, J.E., et al., Inhibition of cell-cell communication by tumor promoters. Carcinog Compr Surv, 1982. 7: p. 565-85.

76. Quicke, P., et al., Voltage imaging reveals the dynamic electrical signatures of human breast cancer cells. Commun Biol, 2022. 5(1): p. 1178.

77. Leslie, T.K., et al., Sodium homeostasis in the tumour microenvironment. Biochim Biophys Acta Rev Cancer, 2019. 1872(2): p. 188304.

78. Jansson, B., Geographic cancer risk and intracellular potassium/sodium ratios. Cancer Detect Prev, 1986. 9(3-4): p. 171-94.

79. Kandouz, M. and G. Batist, Gap junctions and connexins as therapeutic targets in cancer. Expert Opinion on Therapeutic Targets, 2010. 14(7): p. 681-692.

80. Moore, D., S.I. Walker, and M. Levin, Cancer as a disorder of patterning information: computational and biophysical perspectives on the cancer problem. Convergent Science Physical Oncology, 2017. 3(4): p. 043001.

81. Blackiston, D., et al., Transmembrane potential of GlyCl-expressing instructor cells induces a neoplastic-like conversion of melanocytes via a serotonergic pathway. Dis Model Mech, 2011. 4(1): p. 67-85.

82. Lobikin, M., et al., Serotonergic regulation of melanocyte conversion: A bioelectrically regulated network for stochastic all-or-none hyperpigmentation. Sci Signal, 2015. 8(397): p. ra99.

83. Prevarskaya, N., R. Skryma, and Y. Shuba, Ion Channels in Cancer: Are Cancer Hallmarks Oncochannelopathies? Physiol Rev, 2018. 98(2): p. 559-621.

84. Yang, M. and W.J. Brackenbury, Membrane potential and cancer progression. Frontiers in physiology, 2013. 4: p. 185.

85. Yang, M., et al., Therapeutic potential for phenytoin: targeting Na(v)1.5 sodium channels to reduce migration and invasion in metastatic breast cancer. Breast cancer research and treatment, 2012. 134(2): p. 603-15.

86. Brackenbury, W.J., Voltage-gated sodium channels and metastatic disease. Channels, 2012. 6(5): p. 352-61.

87. Hutchings, C., J.A. Phillips, and M.B.A. Djamgoz, Nerve input to tumours: Pathophysiological consequences of a dynamic relationship. Biochim Biophys Acta Rev Cancer, 2020. 1874(2): p. 188411.

88. Djamgoz, M.B., R.C. Coombes, and A. Schwab, Ion transport and cancer: from initiation to metastasis. Philosophical transactions of the Royal Society of London. Series B, Biological sciences, 2014. 369(1638): p. 20130092.

89. Payne, S.L., M. Levin, and M.J. Oudin, Bioelectric Control of Metastasis in Solid Tumors. Bioelectricity, 2019. 1(3): p. 114-130.

90. Oudin, M.J. and V.M. Weaver, Physical and Chemical Gradients in the Tumor Microenvironment Regulate Tumor Cell Invasion, Migration, and Metastasis. Cold Spring Harb Symp Quant Biol, 2016. 81: p. 189-205.

91. Mesnil, M., et al., Role of blocked gap junctional intercellular communication in non-genotoxic carcinogenesis. Toxicology Letters, 1995. 82-83: p. 701-6.

92. Chernet, B.T. and M. Levin, Transmembrane voltage potential is an essential cellular parameter for the detection and control of tumor development in a Xenopus model. Disease Models & Mechanisms, 2013. 6(3): p. 595-607.

93. Chernet, B.T., et al., Use of genetically encoded, light-gated ion translocators to control tumorigenesis. Oncotarget, 2016. 7(15): p. 19575-88.

94. Chernet, B.T., C. Fields, and M. Levin, Long-range gap junctional signaling controls oncogene-mediated tumorigenesis in Xenopus laevis embryos. Front Physiol, 2015. 5: p. 519.

95. Chernet, B.T. and M. Levin, Transmembrane voltage potential of somatic cells controls oncogene-mediated tumorigenesis at long-range. Oncotarget, 2014. 5(10): p. 3287-3306.

96. Altamura, C., et al., Ion Channel Involvement in Tumor Drug Resistance. J Pers Med, 2022. 12(2).

97. Defamie, N., A. Chepied, and M. Mesnil, Connexins, gap junctions and tissue invasion. FEBS Lett, 2014. 588(8): p. 1331-8.

98. Yamasaki, H., et al., Intercellular communication and carcinogenesis. Mutation Research/Fundamental and Molecular Mechanisms of Mutagenesis, 1995. 333(12): p. 181–188.

99. Mathews, J., et al., Ion Channel Drugs Suppress Cancer Phenotype in NG108-15 and U87 Cells: Toward Novel Electroceuticals for Glioblastoma. Cancers (Basel), 2022. 14(6): p. 1499.

100. Rubin, H., M. Chow, and A. Yao, Cellular aging, destabilization, and cancer. Proc Natl Acad Sci U S A, 1996. 93(5): p. 1825-30.

101. Rubin, H., What keeps cells in tissues behaving normally in the face of myriad mutations? BioEssays, 2006. 28(5): p. 515-24.

102. Rubin, H., Ordered heterogeneity and its decline in cancer and aging. Advances in cancer research, 2007. 98: p. 117-47.

103. Nagato, T., et al., Effect of denervation on morphogenesis of the rat fungiform papilla. Acta Anat (Basel), 1995. 153(4): p. 301-9.

104. Gems, D. and J.P. de Magalhaes, The hoverfly and the wasp: A critique of the hallmarks of aging as a paradigm. Ageing Res Rev, 2021. 70: p. 101407.

105. Kennedy, B.K., et al., Geroscience: linking aging to chronic disease. Cell, 2014. 159(4): p. 709-13.

106. Rao, V., S. Kaja, and S. Gentile, Ion channels in aging and aging-related diseases. Molecular Mechanisms of the Aging Process and Rejuvenation, 2016.

107. Strickland, M., et al., Relationships Between Ion Channels, Mitochondrial Functions and Inflammation in Human Aging. Frontiers in Physiology, 2019. 10: p. 158.

108. Venkatachalam, K., Regulation of Aging and Longevity by Ion Channels and Transporters. Cells, 2022. 11(7): p. 1180.

109. Tseng, A.S. and M. Levin, Transducing bioelectric signals into epigenetic pathways during tadpole tail regeneration. Anat Rec (Hoboken), 2012. 295(10): p. 1541-51.

110. Knowles, H., Y. Li, and A.L. Perraud, The TRPM2 ion channel, an oxidative stress and metabolic sensor regulating innate immunity and inflammation. Immunol Res, 2013. 55(1-3): p. 241-8.

111. Ramírez, A., et al., Ion Channels and Oxidative Stress as a Potential Link for the Diagnosis or Treatment of Liver Diseases. Oxid Med Cell Longev, 2016. 2016: p. 3928714.

112. Heijman, J. and D. Dobrev, Ion channels as part of macromolecular multiprotein complexes : Clinical significance. Herzschrittmacherther Elektrophysiol, 2018. 29(1): p. 30-35.

113. Kass, R.S., The channelopathies: novel insights into molecular and genetic mechanisms of human disease. The Journal of clinical investigation, 2005. 115(8): p. 1986–1989.

114. Thibault, O., J.C. Gant, and P.W. Landfield, Expansion of the calcium hypothesis of brain aging and Alzheimer's disease: minding the store. Aging Cell, 2007. 6(3): p. 307-17.

115. Wojda, U., E. Salinska, and J. Kuznicki, Calcium ions in neuronal degeneration. IUBMB Life, 2008. 60(9): p. 575-90.

116. Toro, L., et al., Aging, ion channel expression, and vascular function. Vascul Pharmacol, 2002. 38(1): p. 73-80.

117. Kalinowski, A., et al., Calcium causes a conformational change in lamin a tail domain that promotes farnesylmediated membrane association. Biophysical journal, 2013. 104(10): p. 2246–2253.

118. Lo, C.Y., et al., An upregulation in the expression of vanilloid transient potential channels 2 enhances hypotonicity-induced cytosolic Ca(2)(+) rise in human induced pluripotent stem cell model of Hutchinson-Gillford Progeria. PLoS One, 2014. 9(1): p. e87273.

119. Mahmoudi, S., L. Xu, and A. Brunet, Turning back time with emerging rejuvenation strategies. Nat Cell Biol, 2019. 21(1): p. 32-43.

120. Fu, X., et al., Metformin restores electrophysiology of small conductance calcium-activated potassium channels in the atrium of GK diabetic rats. BMC Cardiovasc Disord, 2018. 18(1): p. 63.

121. Ren, J., et al., Metformin but not glyburide prevents high glucose-induced abnormalities in relaxation and intracellular Ca2+ transients in adult rat ventricular myocytes. Diabetes, 1999. 48(10): p. 2059-65.

122. Rebo, J., et al., A single heterochronic blood exchange reveals rapid inhibition of multiple tissues by old blood. Nat Commun, 2016. 7(1): p. 13363.

123. Brack, A.S., et al., A temporal switch from Notch to Wnt signaling in muscle stem cells is necessary for normal adult myogenesis. Cell Stem Cell, 2008. 2(1): p. 50-59.

124. Muccioli, S., et al., From Channels to Canonical Wnt Signaling: A Pathological Perspective. Int J Mol Sci, 2021. 22(9): p. 4613.

125. Fei, D., et al., Cav1. 2 regulates osteogenesis of bone marrow-derived mesenchymal stem cells via canonical wnt pathway in age-related osteoporosis. Aging Cell, 2019. 18(4): p. e12967.

126. Breuer, E.K., et al., Potassium channel activity controls breast cancer metastasis by affecting beta-catenin signaling. Cell Death Dis, 2019. 10(3): p. 180.

127. Levin, M., A.M. Pietak, and J. Bischof, Planarian regeneration as a model of anatomical homeostasis: Recent progress in biophysical and computational approaches. Semin Cell Dev Biol, 2018. 87: p. 125-144.

128. Leppik, L., et al., Combining electrical stimulation and tissue engineering to treat large bone defects in a rat model. Sci Rep, 2018. 8(1): p. 6307.

129. McCaig, C.D., et al., Controlling cell behavior electrically: current views and future potential. Physiol Rev, 2005. 85(3): p. 943-78.

130. Beane, W.S., et al., A Chemical Genetics Approach Reveals H,K-ATPase-Mediated Membrane Voltage Is Required for Planarian Head Regeneration. Chemistry & Biology, 2011. 18(1): p. 77-89.

131. Eischen-Loges, M., et al., Pretreating mesenchymal stem cells with electrical stimulation causes sustained long-lasting pro-osteogenic effects. PeerJ, 2018. 6: p. e4959.

132. Wilkinson, T.C., M.J. Gardener, and W.A. Williams, Discovery of functional antibodies targeting ion channels. J Biomol Screen, 2015. 20(4): p. 454-67.

133. Churchill, C.D.M., et al., EDEn-Electroceutical Design Environment: Ion Channel Tissue Expression Database with Small Molecule Modulators. iScience, 2019. 11: p. 42-56.

134. Pai, V.P., et al., HCN2 Rescues brain defects by enforcing endogenous voltage pre-patterns. Nature Communications, 2018. 9(1): p. 998.

135. Koltai, T., Voltage-gated sodium channel as a target for metastatic risk reduction with re-purposed drugs. F1000Res, 2015. 4: p. 297.

136. Kale, V.P., S.G. Amin, and M.K. Pandey, Targeting ion channels for cancer therapy by repurposing the approved drugs. Biochim Biophys Acta, 2015. 1848(10 Pt B): p. 2747-55.

137. Fairhurst, C., et al., Sodium channel-inhibiting drugs and survival of breast, colon and prostate cancer: a population-based study. Sci Rep, 2015. 5: p. 16758.

138. Arcangeli, A. and A. Becchetti, New Trends in Cancer Therapy: Targeting Ion Channels and Transporters. Pharmaceuticals, 2010. 3(4): p. 1202.

139. Arcangeli, A., et al., Targeting ion channels in cancer: a novel frontier in antineoplastic therapy. Current medicinal chemistry, 2009. 16(1): p. 66-93.

140. Arcangeli, A., S. Pillozzi, and A. Becchetti, Targeting ion channels in leukemias: a new challenge for treatment. Current medicinal chemistry, 2012. 19(5): p. 683-96.

141. Arcangeli, A., Ion channels and transporters in cancer. 3. Ion channels in the tumor cell-microenvironment cross talk. American journal of physiology. Cell physiology, 2011. 301(4): p. C762-71.

142. Pietak, A. and M. Levin, Bioelectric gene and reaction networks: computational modelling of genetic, biochemical and bioelectrical dynamics in pattern regulation. J R Soc Interface, 2017. 14(134).

143. Riol, A., et al., Cell Systems Bioelectricity: How Different Intercellular Gap Junctions Could Regionalize a Multicellular Aggregate. Cancers (Basel), 2021. 13(21).

144. Moore, D., S.I. Walker, and M. Levin, Cancer as a disorder of patterning information: computational and biophysical perspectives on the cancer problem. Convergent Science Physical Oncology, 2017. 3: p. 043001.

145. McMillen, P., R. Novak, and M. Levin, Toward Decoding Bioelectric Events in Xenopus Embryogenesis: New Methodology for Tracking Interplay Between Calcium and Resting Potentials In Vivo. J Mol Biol, 2020. 432(2): p. 605-620.

146. McMillen, P., S.I. Walker, and M. Levin, Information Theory as an Experimental Tool for Integrating Disparate Biophysical Signaling Modules. Int J Mol Sci, 2022. 23(17).

147. Pio-Lopez, L., et al., MultiVERSE: a multiplex and multiplex-heterogeneous network embedding approach. Sci Rep, 2021. 11(1): p. 8794.

148. Halu, A., et al., The multiplex network of human diseases. NPJ Syst Biol Appl, 2019. 5: p. 15.

149. McMillen, P., et al., Beyond Neurons: Long Distance Communication in Development and Cancer. Front Cell Dev Biol, 2021. 9: p. 739024.

150. Pai, V.P., et al., Endogenous Gradients of Resting Potential Instructively Pattern Embryonic Neural Tissue via Notch Signaling and Regulation of Proliferation. The Journal of Neuroscience, 2015. 35(10): p. 4366-85.

151. Pai, V.P., et al., Local and long-range endogenous resting potential gradients antagonistically regulate apoptosis and proliferation in the embryonic CNS. The International journal of developmental biology, 2015. 59(7-9): p. 327-340.

152. Chernet, B.T., C. Fields, and M. Levin, Long-range gap junctional signaling controls oncogene-mediated tumorigenesis in Xenopus laevis embryos. Frontiers in physiology, 2015. 5: p. 519.

153. Chernet, B.T. and M. Levin, Transmembrane voltage potential of somatic cells controls oncogene-mediated tumorigenesis at long-range. Oncotarget, 2014. 5(10): p. 3287-306.

154. Busse, S.M., P.T. McMillen, and M. Levin, Cross-limb communication during Xenopus hindlimb regenerative response: non-local bioelectric injury signals. Development, 2018. 145(19).

155. Hoel, E.P., L. Albantakis, and G. Tononi, Quantifying causal emergence shows that macro can beat micro. Proceedings of the National Academy of Sciences of the United States of America, 2013. 110(49): p. 19790-5.

156. Moore, D.G., et al., Inform: Efficient Information-Theoretic Analysis of Collective Behaviors. Frontiers in Robotics and AI, 2018. 5(60): p. 60.
