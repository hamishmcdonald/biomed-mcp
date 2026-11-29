# Regulation of Cell Behavior and Tissue Patterning by Bioelectrical Signals: Challenges and Opportunities for Biomedical Engineering

### Michael Levin

### Claire G Stevenson

- Author information

- Copyright and License information

Email: michael.levin@tufts.edu

## Abstract

Achieving control over cell behavior and pattern formation requires molecular-level understanding of regulatory mechanisms. Alongside transcriptional networks and biochemical gradients, there functions an important system of cellular communication and control: transmembrane voltage gradients (V mem ). Bioelectrical signals encoded in spatiotemporal changes of V mem control cell proliferation, migration, and differentiation. Moreover, endogenous bioelectrical gradients serve as instructive cues mediating anatomical polarity and other organ-level aspects of morphogenesis. In the past decade, significant advances in molecular physiology have enabled the development of new genetic and biophysical tools for the investigation and functional manipulation of bioelectric cues. Recent data implicate V mem as a crucial epigenetic regulator of patterning events in embryogenesis, regeneration, and cancer. We review new conceptual and methodological developments in this fascinating field. Bioelectricity offers a novel way of quantitatively understanding regulation of growth and form in vivo, and it reveals tractable, powerful control points that will enable truly transformative applications in bioengineering, regenerative medicine, and synthetic biology.

Keywords: ion flow, transmembrane potential, electric field, morphogenesis, embryogenesis, cancer, regeneration

## INTRODUCTION

### Definitions and Scope

Embryonic patterning, regenerative repair, and suppression of cancerous disorganization all require continuous signal exchange among cells, tissues, and organ systems within the body. Alongside well-known biochemical cues, there exists an important and fascinating system of bioelectrical communication. The segregation of charges achieved by ion fluxes through ion channel and pump proteins gives rise to a transmembrane voltage potential (usually on the order of −50 mV, inside negative) across every cell membrane, and the parallel arrangement of cells with transporters localized to specific domains results in epithelial batteries driving transepithelial potentials ( 1 , 2 ). All cells, not just excitable neurons and muscle, generate and receive bioelectrical signals encoded in changes in transmembrane potential and ion fluxes that change on a timescale of minutes to days. These are DC potentials; specifically excluded from discussion here are action potentials in excitable cells (millisecond-scale spiking), AC electric and magnetic fields, and the effects of exogenous electromagnetic field exposure, as well as the interesting literature on developmental roles of the geomagnetic field, charge transfer in DNA, static charges, and electromagnetic communication among cells via ultraweak photon emission (see Supplement 1 ; follow the Supplemental Materials link on the Annual Reviews home page at http://www.annualreviews.org ).

Endogenous electric fields allow long-range communication, whereas gap-junctional (GJ) connections between cells establish local domains of isoelectric and iso-pH cell groups ( 3 ) and encode cell identity ( 4 ). Bioelectrical signals are one component of the host’s morphogenetic field of instructive information in which all body cells are embedded. Recent reviews have covered the progress made on the molecular mechanisms of electric-field-based guidance of cell motility and orientation in the context of wound healing ( 5 - 10 ), implicating Rho-, β-adrenergic receptors–, and PI( 3 )Kγ-dependent pathways. Here, we focus specifically on endogenous voltage gradients across the plasma membrane (V mem ). This potential is mainly due to the movement of chloride, sodium, potassium, and hydrogen ions; despite the large literature, calcium signaling ( 11 , 12 ) is not discussed here because it signals at very low concentrations—its effects are mediated by its chemical nature, not its contribution to transmembrane potential.

V mem not only is a key mediator of differentiation and proliferation state on a single-cell level ( Figure 1 ), but also plays an important role in coordinating cellular activities toward the large-scale patterning needs of the host during in vivo morphogenesis. Exciting recent developments of new tools and data sets highlight the importance of V mem as an instructive signal in vivo and reveal novel opportunities for biomedical intervention as well as insight into fundamental aspects of complex biological regulation.

#### Figure 1.

Membrane voltage is a key parameter regulating cell properties. A small sample of a much larger data set (taken after Reference 132 ) reveals the striking partitioning of cell types along the depolarized → polarized axis. Cells that are highly plastic (able to proliferate rapidly, undifferentiated) tend to be depolarized. Cells that are mature, terminally differentiated, and quiescent tend to be hyperpolarized. The mammalian liver is an interesting example—an adult tissue that exists close to the depolarized range and has unique regeneration potential. Importantly, V mem is not simply a reflection of cell state but an instructive parameter: Artificial depolarization can confer neoplastic-like properties on somatic cells and prevent stem-cell differentiation, whereas artificial hyperpolarization can induce differentiation and suppress proliferation. Abbreviations: CHO, Chinese hamster ovary; hMSC, human mesenchymal stem cell; mESC, mouse embryonic stem cell.

### A Brief History of Bioelectricity

Early discoveries of “animal electricity” can be traced to Luigi Galvani in the late 1700s. E.J. Lund, in the 1920s and 1930s, focused on currents and showed that anatomical polarity was predicted and controlled by the bioelectric polarity of ion flows in vivo ( 13 ). H.S. Burr, in the 1930s and 1940s, focused on measuring and correlating voltage gradients with future developmental pattern in a wide range of species ( 14 , 15 ); his measurements showed that voltage gradients are quantitatively predictive of morphology, suggesting that the fields carried patterning information. Some of the best early functional results were obtained by Marsh & Beams ( 16 - 18 ), who controlled anterior-posterior polarity specifically in planarian regeneration via external electrical stimulation of worm fragments. Enormously influential for the field was the work from the 1970s by Lionel Jaffe and coworkers, including Richard Nuccitelli, Ken Robinson, and Richard Borgens ( 19 - 26 ), driving investigations of bioelectric controls of limb regeneration ( 27 , 28 ), tail development ( 29 ), cell migration and orientation through the embryo ( 10 , 30 ), oogenesis ( 31 ), and coordination of morphogenesis with histological differentiation ( 32 ) in amphibian, avian, and invertebrate model systems. Likewise, V mem was suggested to be a key parameter mediating proliferation control, differentiation state, and neoplastic transformation ( 33 - 35 ) in a wide range of cell types ( Figure 1 ).

### The Age of Molecular Bioelectricity

Strong functional data over the past 50 years ( Table 1 ) have shown that some bioelectric events are not merely physiological correlates of housekeeping processes but rather provide specific signals regulating cell behavior during embryonic development and regenerative repair ( 18 , 21 , 26 , 36 - 38 ). Data indicated a role of endogenous bioelectrical signals controlling limb and spinal cord regeneration ( 39 - 41 ), cell and embryonic polarity ( 42 - 44 ), growth control ( 45 , 46 ), and migration guidance of numerous cell types ( 2 ). Yet, the field as a whole remains unknown to several generations of modern cell and developmental biologists. This is largely due to the fact that the rise of molecular biology focused attention on the development of tools, protocols, and concepts most suited to the study of biochemical signals, making it extremely difficult to dissect the genetic basis and downstream targets of discrete bioelectric events. The past decade has seen a resurgence of the field of bioelectricity as new techniques in molecular physiology have enabled high-resolution functional approaches. This work has implicated voltage gradients as instructive signals in novel aspects of patterning, allowed the mechanistic connection of biophysical events with canonical upstream and downstream genetic pathways, and revealed bioelectric parameters as convenient “control knobs” on cells and tissues that can be exploited for important advances in biomedical intervention.

#### Table 1.

Physiological data on endogenous bioelectrical signals’ roles in morphogenesis a

Studies in which bioelectric parameters have been functionally shown to have an instructive patterning role.

Though many modern workers are unaware of bioelectrical signaling as a cohesive field, new data are forging connections between molecular genetic pathways and ion flows, such as ion channel genes as hits in microarray and network analyses ( 47 ) and voltage-modulating drugs found in small-molecule screens ( 48 ). A superb example of such a convergence is the recent elegant study implicating sodium/hydrogen exchange in planar polarity in Drosophila ( 49 ), a relationship that was predicted by data on the role of bioelectrical signals during left-right patterning in the plane of embryonic epithelia ( 50 ). Several channelopathies with morphogenetic phenotypes have now been discovered by unbiased approaches ( Table 2 ), though ion transporters are usually deprioritized for analysis in comparative microarray experiments because cell and molecular biologists are not yet accustomed to thinking of voltage as an instructive signal. By highlighting the techniques and tools now available, and illustrating strategies for integrating bioelectrical signals with mainstream pathways, it is hoped that workers in multiple subfields will consider that modulation of ion flows, currents, and voltages may be at the root of their favorite patterning or mispatterning problem.

#### Table 2.

Genetic data identifying patterning roles for ion channels or gap junctions a

Although single-gene mutation approaches are not well suited to uncovering roles for V mem (because of the high degree of compensation and redundancy among ion channel family members), a number of ion transport regulators have been identified in unbiased screens for morphogenetic mutants. Comprehensive screens for bioelectrical signaling in development will require methods in which V mem is systematically altered in distinct cell types, among discrete ranges of voltage, for example, by using tight physiological or optical control of genetically misexpressed transporters.

## MOLECULAR TOOLS AND APPROACHES

A variety of new reagents and methodologies have been developed for molecular analysis of bioelectrical signals in vivo ( 51 , 52 ). These are described below.

### Screens: Identifying the Targets, Implicating Bioelectricity

Using an inverse drug screen, researchers can determine whether ion flow may be a causal factor in a particular context as well as inexpensively and rapidly implicate specific endogenous ion transporter proteins for further molecular validation ( 53 ). This is a chemical genetics approach that capitalizes on a tiered (least-specific to more-specific) tree-based distribution of channel and pump-blocker compounds that enables an efficient binary search for likely candidates. Usually no more than 5–10 compounds need to be tried in the chosen assay to home in on an ion translocator type. Such screens probing native bioelectrical mechanisms have resulted in the identification of channels and pumps as novel components of left-right patterning ( 54 , 55 ), anterior-posterior polarity determination in planarian regeneration ( 56 , 57 ), tail regeneration in Xenopus tadpoles ( 58 , 59 ), and mammalian stem-cell regulation ( 48 , 60 , 61 ). Robust development of novel compounds that target ion channels will further improve the power and efficiency of these screens. Proliferation of such compounds also drives the need for databases coupled to “expert systems”—software that can guide researchers when choosing which reagent to use after each node in the transporter family tree has been probed, removing the need for broad pharmacological expertise before embarking on loss-of-function bioelectric screens.

### Characterization of Bioelectrical Properties In Vivo

To dissect a bioelectrical signal, researchers must first characterize the spatiotemporal distributions of the ionic parameters in vivo and then determine how the distributions correlate with anatomical and genetic patterning events. Unlike mRNA and protein levels revealed by in situ hybridization and immunohistochemistry, physiological properties cannot be studied in fixed samples: Reporters in the living state must be used ( Figure 2 ). Tools for characterizing bioelectric events now include highly sensitive ion-selective extracellular electrode probes ( 62 , 63 ) that reveal ion flux, microelectrode arrays ( 64 ), and techniques that report the content of individual ion species such as protons ( 65 ) and sodium ( 59 ). Voltage gradients can now be visualized in three-dimensional time-lapse, using fluorescent reporters of transmembrane potential such as the cell-permeable dyes CC2-DMPE and DiSBAC 2 ( 3 ) ( 54 , 66 , 67 ), proteins ( 68 - 71 ), and more exotic nanoscale materials ( 72 ) suitable for use in any optically accessible tissue ( 73 , 74 ). These are a significant improvement on traditional electrophysiology because whole organs can be imaged at once and the data can be collected noninvasively over long time periods in moving samples. Crucially, the use of fluorescent reporters avoids a key artifact of electrophysiological measurements: Use of a single impaling electrode led to the erroneous concept of one V mem value per cell. In fact, cell membranes are often a patchwork of many microdomains with distinct V mem values, thus potentially storing and communicating a rich information stream to internal events as well as adjacent neighboring cells.

#### Figure 2.

V mem gradients can be imaged in vivo. Voltage-sensitive fluorescent dyes ( 66 ) reveal a bioelectric map within complex tissues in vivo. This can be used to profile noninvasively the physiology of the tadpole tail during regenerative and nonregenerative conditions ( a ) (green indicates depolarization), the assembly of the tadpole face ( b ) (from Reference 87 ) (white arrows indicate hyperpolarized cell groups), and early embryogenesis ( c ) (frog embryo; red indicates depolarization, whereas blue indicates hyperpolarization).

Although many of these reagents have been optimized for rapid (neuronal) electrical signals ( 75 , 76 ), they are adaptable to the slower dynamics of patterning events because of their modular nature. Versatile, genetically encoded voltage sensors are now available; these include FRET-based proteins with plasma membrane targeting as well as red-shifted fluorescence (for better penetration of longer-wavelength light), e.g., VSFP2.3 ( 77 - 79 ). Several studies have now explored the endogenous patterns of ion flows during morphogenetic events ( 67 ) or the behavior of stem cells ( 80 ). As a way of obtaining minimally invasive diagnoses, this technique is also being introduced into medical practices. It can be used to identify cells with abnormal growth potential, which is revealed by their specific physiological signature ( 81 ).

These quantitative data are analyzed using differential equations ( 82 , 83 ), particle-tracking simulations ( 84 ), and object-oriented software tools for physiological modeling ( 85 , 86 ), thus revealing the complex dynamic behavior and autocatalytic order within biophysical gradients. Molecular-level detection of ion flows and their resulting voltage gradients, together with computational integration of physiological and anatomical data, reveal and explain the boundaries of physiological domains within tissues [such as the borders of hyperpolarized cell groups that define gene-expression compartments during craniofacial patterning ( 87 )], identify which ion-concentration gradients contribute to voltage changes, and allow correlations of alterations in bioelectric properties with subsequent changes in cell behavior in situ—an important component of generating testable hypotheses for functional experiments.

Much opportunity remains for the development of specific, bright, ratiometric dyes that localize exclusively to the desired subcellular locale (e.g., plasma membrane or intracellular vesicles). Especially exciting will be the use of multiple physiological dyes in FACS experiments to identify subpopulations within “pure” stem and other cell types that differ in key bioelectric properties, as has been observed for HUVEC cells ( 88 ). Such experiments will clearly highlight physiological properties that are cell autonomous (maintained in dissociated cells) versus bioelectric states that can be maintained only within connected cell groups.

### Targeted Functional Experiments

Ascertaining instructive roles for bioelectric events requires that changes in V mem be inducible on demand in vivo and in a spatiotemporally controlled manner. Researchers must then link these changes to cell- and tissue-level outcomes, as is routinely done in knockdown and overexpression experiments for biochemical signals. Once a screen or microarray approach indicates a specific target, loss-of-function experiments can be done by inhibiting or knocking down a specific channel or pump that underlies a given ion flow. For example, a hyperpolarizing pump can be inhibited to lower the transmembrane potential in target cells, as was done to identify roles for V mem in embryonic left-right asymmetry ( 54 , 89 ), tadpole tail regeneration ( 58 , 59 ), and muscle cell differentiation ( 90 , 91 ). The data obtained shed light on the endogenous roles of ion transport events within any given developmental or regenerative context.

Direct application of electric fields is a technique well suited to the study of cellular responses to physiological-strength electrical signals in vitro ( 6 , 92 ); however, the complex impedance of living tissues makes it difficult to use external electric fields to precisely modulate voltage gradients in vivo. Highly targeted gain-of-function experiments, such as the misexpression of a K + channel or single-subunit proton pump to hyperpolarize cells, can now be performed using well-characterized ion transporter proteins to induce known changes in ion content and transmembrane potential in specific cells. These reagents, derived from the work of gut and kidney physiologists, form a rich tool kit for molecular investigations of bioelectricity. Misexpression of the P-type (single-protein) proton pump was recently shown to be sufficient to induce regeneration of the tadpole tail when the native V-ATPase (a 13-subunit V-type H + pump complex normally required for regenerative response) had been inhibited ( 58 ). This illustrates an important principle: Hyperpolarization produced by the pump activity was the crucial factor for initiating tail regeneration, not the specific structure or sequence of the gene product. Likewise, manipulation of a regulated chloride channel allowed the experimental control of V mem in frog embryo cells, revealing a role for transmembrane potential in triggering a neoplastic-like transition in neural-crest (stem-cell) derivatives ( 93 , 94 ).

Although genetic perturbation can provide high-resolution information about bioelectric patterning control, the uncertainties of gene therapy require that pharmacological techniques also be developed for use in biomedical strategies; these take advantage of natively expressed channels and pumps to effect the necessary changes in transmembrane potential ( 95 ). One recent example is the design of a sodium ionophore cocktail, which induced full regeneration of the tadpole tail (a complex neuromuscular appendage including spinal cord) in a range of nonregenerative conditions after just one hour of exposure ( 59 ); another is the use of proton/potassium exchanger and chloride channel modulators to control the regenerative polarity of planaria: Fragments that normally develop a head and tail at their appropriate locations could be induced at will to reprogram their blastema growth, resulting in double-head or no-head regenerated animals ( 57 ).

### Isolating the Information-Bearing Component of Bioelectrical Signaling

The activity of ion transporters results in several distinct biophysical events. For example, a plasma membrane V-ATPase proton pump simultaneously hyperpolarizes the cell (changing V mem ) and acidifies the extracellular milieu. It is critical to be able to distinguish which of these bears instructive information for downstream effects on cell behavior. This can be done by using the rich tool kit of currently available, well-characterized transporters to isolate each component in a given assay, enabling researchers to target rescue experiments to distinguish among voltage, specific ion concentration, or nonionic roles. For example, in the case of the induction of tadpole tail regeneration by a V-ATPase ( 58 ), it was first shown that a P-type ATPase could substitute for the multiunit complex (ruling out scaffolding or binding roles dependent on protein structure and implicating proton pumping as a requirement). Then, electroneutral transporters (such as NHE, the sodium-hydrogen exchanger) were used in the rescue assay to distinguish between pH and voltage roles. Pore mutants of channels (in which a single mutation abolishes ion conduction but leaves other structural roles intact) are useful to test for nonelectrical signaling functions of ion transporter proteins. Gating channel mutants and pumps with altered kinetics can be used to reveal upstream signals controlling the bioelectric events and the temporal properties of the signal, respectively. Identifying specifically which biophysical event is necessary and sufficient for a given response is critical to link bioelectrical signals to downstream mechanisms, as doing so suggests candidate mechanisms for transduction into second-messenger pathways.

### Connecting to Canonical Signaling Pathways

Understanding the role of bioelectricity in pattern regulation requires the identification of both the molecular source of an ion flow (expression and function of a given transporter) and its consequences (amplification by second-messenger systems into biochemical and genetic cascades). Dissection of the upstream and downstream processes for any bioelectrical signal allows a mechanistic understanding of cells as dynamical systems cycling between biophysical and biochemical regulatory events ( Figure 3 ).

#### Figure 3.

Bioelectrical and genetic pathways form a cyclical dynamical system. The continuous interplay between biophysical and genetic mechanisms form a dynamical system: ion flows both control and are controlled by biochemical signals. Transcriptional events set up the expression of ion transporters, which regulate each other’s activity through physiological (posttranslational) mechanisms such as voltage gating of K + channels. Transduction mechanisms (e.g., voltage-dependent regulation of entry of small signaling molecules through gap junctions) convert these signals into changes of gene expression. Changes in cell behavior and patterning can be driven not only by the well-known genetic cascades, but also directly by bioelectric cues that do not require changes in transcription or translation (such as movement and alignment of cells in electric fields as well as voltage-controlled movement of small signaling molecules through cell-membrane transporters).

Some bioelectrical signals are mediated by levels of specific ions; for example, sodium levels are sensed by salt-inducible kinases in tail regeneration ( 59 ), whereas potassium and other cation levels can affect DNA structure ( 96 , 97 ) and gene expression ( 98 ) directly. However, in many cases, the voltage change is crucial, regardless of which transporter and whatever movement by an ion species generates it. This is the case, for example, in the neoplastic-like transformation of melanocytes, where depolarization of the instructor cells has the exact same outcome whether it is achieved with chloride, potassium, or protons ( 93 ).

How do changes in membrane potential couple to transcriptional responses and alter cell behavior? Transduction mechanisms (for a detailed review, see 99 ) that convert V mem levels into changes of gene expression include voltage regulation of the movement of small signaling molecules across gap junctions and through voltage-powered transporters such as the serotonin transporter SERT, conformational changes in integrins, tyrosine phosphorylation ( 100 ), and electrophoretic separation of protein complex subunits in the membrane plane. One particularly interesting mechanism downstream of V mem involves voltage-sensitive phosphatases that hydrolyze phosphoinositides upon depolarization of the membrane potential ( 101 , 102 ). By allowing voltage changes to reversibly switch the enzymatic activity of the tumor suppressor PTEN, these modular proteins illustrate another way in which electrical activity can be transduced into an important and well-studied biochemical signal. The function of the tumor suppressor SLC5A8 (a sodium/butyrate transporter) can transduce voltage changes into chromatin modification ( 103 ), as it links V mem changes into an influx of butyrate—a histone-acetylating pathway. Indeed, bioelectric linkage to histone modifications has now been shown in dopamine neuron differentiation ( 104 ) and left-right embryonic patterning ( 105 ). Table 3 summarizes the transduction mechanisms implicated in several known cases of bioelectrical signaling in patterning; although the known set of transduction modes should be tested for any bioelectrically guided process, it is likely that additional ways of coupling ionic signaling to nuclear effectors remain to be discovered.

#### Table 3.

Known transduction mechanisms by which ion flows impact cell behavior a

Studies in which the links between bioelectrical signals and downstream genetic responses during morphogenesis have been identified.

## BIOELECTRIC EVENTS FUNCTION IN CELLULAR REGULATION

Coherent regenerative responses, embryonic self-assembly, and tumor suppression throughout the life span require integration of cell movement, differentiation, and proliferation coordinated into the morphogenetic plan of the host. Bioelectrical signals are important regulators on two levels: controlling individual cell behavior and carrying information for higher-level (tissue or organ) patterning cues.

### Bioelectric Control of Cell-Level Properties

The movement of progenitor cells toward wounds has been observed in planaria ( 106 ), zebrafish brain ( 107 ), and mammalian stem-cell homing ( 108 ). Some effects of electric fields applied to cells include a change of orientation (parallel or perpendicular to field lines), growth (extension of processes), or migration (toward the anode or cathode) ( 109 , 110 ). Modern protocols ( 111 ) used to study galvanotropism avoid polarization of substratum molecules and release of electrode products into medium—factors that confound cell responses to the field. Despite some controversy ( 112 ) over which cell types respond to physiological-strength electric fields (usually on the order of 50 mV mm −1 and as high as 500 mV mm −1 within the neural tube) ( 113 , 114 ), it is clear that a large variety of embryonic and somatic cells exhibit galvanotaxis in electric fields of the magnitude often found in vivo ( 115 - 117 ). In embryos, such voltage-gradient patterns may be sensed by motile cells as positional coordinates guiding cell movement in vivo ( 30 ). Interestingly, electric-field cues tend to override biochemical ones ( 6 ). Electric guidance also occurs in several types of tumors ( 118 ); recently, voltage-gated sodium channels have been strongly implicated in this phenomenon ( 119 ) suggesting that endogenous bioelectric states may be a factor in metastatic invasion. Bioelectric events are also important not only for the generation of guidance signals, but also for cell-autonomous responses to fields during migration ( 120 ) when channels such as K Ca 3.1 provide instructive signals for the direction of cell movement ( 121 ).

Early links between ion flow and differentiation came from the observation that ventral ectoderm explants could be differentiated into a variety of different cell types by careful modulation of extracellular-medium ion content ( 122 , 123 ). Bioelectrical signals apply to the differentiation of embryonic as well as stem cells, the latter of which have unique profiles with respect to ion channel expression and physiological state ( 124 - 128 ). Moreover, functional experiments have recently shown that membrane voltage controls differentiation of human mesenchymal stem cells: Undifferentiated mesenchymal stem cells are depolarized and increase their polarization during differentiation into fat or bone. Artificial depolarization can keep them in a stem-cell-like state, indeed overriding the presence of chemical differentiating agents ( 60 ). V mem is also a regulator of neural progenitor cell differentiation in the mouse embryonic brain cortex ( 61 ), whereas Kir2.1 (KCNJ2) channel-mediated hyperpolarization controls differentiation in human myoblasts via a calcineurin pathway ( 90 , 129 ). Importantly, a degree of dedifferentiation can be induced by ionic modulation ( 34 , 130 ), and long-term depolarization can coax mature neurons to re-enter the cell cycle. This raises the possibility that bioelectrical signals can induce a degree of stem-cell-like plasticity in terminally differentiated somatic cells ( 34 , 45 , 131 ).

Bioelectrical signals can control the rate of mitosis, which is closely linked to differentiation, as plastic cells tend to proliferate more than most terminally differentiated somatic cells. Indeed, a comparative analysis of membrane-voltage properties of various kinds of cells ( Figure 1 ) reveals a striking relationship between depolarization and the control of differentiation and proliferation ( 132 ). Numerous studies have implicated K + currents as protagonists of proliferation and cell-cycle progression ( 133 , 134 ; also reviewed in 33 , 135 ). Cell proliferation appears to be controlled mostly by membrane potential ( 136 - 138 ), such as occurs in endothelial progenitors ( 139 ), although the effect is not always cell autonomous: In the frog embryo, depolarized cells can induce distant neural-crest derivatives to overproliferate ( 94 ). This is an important component of the regenerative response, as, for example, only astrocytes with depolarized V mem (lacking inward rectifier K + channels) display active proliferation in response to injury ( 140 , 141 ).

A considerable literature now exists on the role of specific native ion transporters, including the sodium-hydrogen exchanger and a variety of K + and Cl − channels in cell-cycle progression, although many questions remain about the associated mechanistic details ( 133 , 142 - 145 ). H + efflux is a particularly relevant transporter for efforts to control regenerative growth: In the zebrafish eye, V-ATPase is required for retinoblast proliferation ( 146 ), whereas proton fluxes control the elongation of the tadpole tail ( 58 ) and the growth dynamics of pollen tubes ( 147 - 149 ). Roles for bioelectrical signals are now beginning to be implicated in stem-cell regulation ( 150 ), including within embryonic stem cells, induced pluripotent stem cells, and cardiomyocyte progenitors ( 151 - 153 ).

Removal of specific cells through programmed cell death is a part of tissue sculpting in a variety of systems utilizing stem cells ( 154 ), tissue renewal ( 155 ), and transdifferentiation ( 156 ). Apoptosis is regulated by hyperpolarization via a set of K + and other channels ( 157 , 158 ); for example, inhibition of K + channels can promote apoptosis ( 159 ), whereas activation of K + channels can inhibit it ( 160 ). Surprisingly, programmed cell death has recently been shown to be required for regeneration ( 161 ), suggesting that tight control over programmed cell death (by bioelectric means as well as via biochemical pathways) may be an important aspect of regenerative interventions.

Taken together, the data indicate that transmembrane potentials function as widely applicable regulators of key cell behaviors. This largely untapped but powerful set of cellular “control knobs” is of particular relevance for bioengineers and those seeking to transition findings from developmental biology into therapeutic strategies.

### Bioelectrical Signals Mediate Global Patterning Cues

In the case of cancer suppression, researchers use ion modulators to target patterning disturbances at the level of individual cells ( 162 ). However, long-range coordination of cell activity, necessary for pattern formation at the level of organs and the entire body plan, also involves bioelectrical signals mediated by voltage gradients and electric fields. Gap junctions ( 163 , 164 ) not only augment cells’ ability to sense extracellular electrical signals from their neighbors ( 165 ), but also partition cell fields into functional domains, for example, when delimiting regions of neurogenic precursors in the spinal cord ( 166 ).

The simplest examples of the roles of ionic signals in multicellular systems involve healing epithelial layers, where the fields resulting from disruption of the integrity of the polarized layer provide guidance cues for growth of migratory cells that repair the wound. Much molecular data are now available about the alveolar epithelium ( 167 ) and the cornea in particular, where electric fields ( 168 - 171 ) and cell-autonomous changes in transmembrane potential ( 172 , 173 ) are involved. Other tissues where bioelectric cues contribute to repair include the spinal cord ( 174 - 176 ); indeed, this modality is now used in human clinical trials with paralyzed patients ( 177 ).

A more complex example of morphogenetic control by bioelectric cues is revealed by the role of currents during vertebrate appendage regeneration. Thorough reviews of the early work of bioelectric effects on regeneration (augmentation of innervation, control of polarity, and alteration of differentiation) are given in References 26 , 178 , and 179 . Amputated amphibian limbs maintain a current of injury—a direct-current signal that is very different in regenerating and nonregenerating animals. In salamanders and newt limbs, which have superb regenerative ability, several hours after amputation, the density of the stump current reaches 10–100 mA cm −2 and the electric field is on the order of 50 mV mm −1 ( 180 ). Studies of regeneration gradients using electrical isolation, shunting, ion channel blockers, or exogenous reversal of the gradient inhibited regeneration ( 25 , 28 , 29 , 44 ) demonstrate that these biophysical events are factors necessary to regulate regeneration. Guided by measurements of field density, voltage gradient, and direction in endogenous regenerating systems, several labs ( 181 , 182 ) have shown that application of exogenous fields (with physiological parameters) can induce limb regeneration in species that normally do not regenerate, including amphibia ( 183 - 185 ) and aves ( 186 ). Recently, molecular details have been uncovered about the guidance of regenerative events in vertebrate appendages. The tail of Xenopus tadpoles contains spinal cord, muscle, vasculature, and epidermal components. A combination of pharmacological and molecular-genetic analyses using dominant-negative and constitutively active ion transporters implicated strong H + pumping from the wound as an instructive factor in regeneration ( 58 ), controlling the appearance of proliferative cells and required for the correct pattern of innervation. Thus, tadpoles normally rely on the V-ATPase hydrogen pump to drive regeneration during early stages. More importantly, during later stages when tadpoles cannot regenerate, the entire regenerative cascade can be reproduced by artificially driving H + efflux via misexpression of a heterologous (yeast) pump protein ( 187 ).

One of the more remarkable findings over the past 10 years has been that these bioelectric cues are distinct from the metabolic gradients proposed by Child ( 188 ), because it is usually possible to dissociate experimentally the housekeeping functions of bioelectric properties from their more subtle patterning roles. Much as modulation can transmit information on top of a strong carrier wave, targeted artificial perturbation of V mem usually results not in toxicity, death, or uninterpretable dysmorphias, but in specific, coherent changes of large-scale patterning ( 57 , 58 , 93 ).

V mem changes and ion flows are components of long-range, cellular signaling pathways that occur during embryogenesis and regeneration. They can regulate the transport of diffusible signaling molecules into and out of cells, as occurs for the electrophoretic transport of maternal serotonin among early embryonic blastomeres during left-right patterning ( 189 ). They can also cause the release of diffusible secondary messengers from specific cells ( 93 ). V mem changes in adjacent cells can propagate over long distances via conventional gap-junctional paths ( 190 ). Propagation can also be enabled using more exotic nanotubes—narrow cytoplasmic structures with gap junctions at their base that can conduct electrical signals between cells as a kind of nanowire ( 191 )—which remain to be investigated in complex tissues. V mem levels of key cell groups carry instructive information mediating large-scale polarity along major body axes, including head to tail (planarian regeneration) ( 57 ), left to right (embryogenesis) ( 50 ), and base to tip (pollen tube outgrowth) ( 147 , 149 ). V mem levels also carry positional information for migratory cell types ( 30 ) and master-regulator-like signals that initiate complete, highly orchestrated, self-limiting downstream patterning cascades such as tail regeneration ( 58 , 59 ).

More than 50 years ago, researchers observed that spatial patterns of bioelectric parameters (e.g., voltage difference between specific locations) quantitatively predicted anatomical features that developed at much later time points and, thus, may control morphogenesis as a kind of subtle scaffold ( 13 , 192 , 193 ). However, only recently has it become possible to probe the instructive nature of such physiological gradients with molecular resolution. Using voltage-reporter dyes and time-lapse microscopy, a noninvasive map was made of the bioelectrical gradients during the formation of the vertebrate face ( 87 ). A complex regionalization of the voltage gradient demarcates the interior of the neural tube and the future mouth, while thin bilateral crescents on the edge of the face ( Figure 2b ) mark the position of the first pharyngeal pouch. These bioelectrically unique regions match the expression patterns of key genes that regulate differentiation and migration of tissues in the face. These gradients are natively driven by differences in the activity of the V-ATPase proton pump. Artificially perturbing the pattern of the voltage domains results in changes in the expression of important patterning genes such as Slug , Mitf , and Frizzled3 and in the subsequent characteristic defects in the morphology of craniofacial structures. Such spatiotemporal profiling of the native physiology, combined with a detailed characterization of the anatomical and molecular-genetic perturbations of the boundaries of the hyperpolarization domains, revealed a superb example of how physiology can serve as a subtle prepattern for regions of gene expression, much as transcriptional domains act as prepatterns for subsequent anatomy (e.g., the Hox code). A convergence of modeling and molecular physiology data will be required to define intervention protocols able to alter such patterns at will and, thus, potentially repair a variety of craniofacial birth defects.

## UNIQUE ASPECTS: A DIFFERENT PARADIGM OF SIGNALING

Bioelectrical signals are epigenetic, in the sense of Waddington’s epigenetic landscape; they underlie physiological heterogeneity ( 194 ) and are a component of the system-level stable state that directly reflects Waddington’s original meaning ( 195 ). One of the most interesting areas of future research is the incorporation of physiologically generated information with the function of transcriptional networks to understand how biophysics and genetics interplay in the creation and maintenance of large-scale shape.

An interesting and important consequence of multiscale control of bioelectrical signals is their ability to act as “master regulators”: to trigger coherent, self-limiting, downstream morphogenetic cascades. For example, the activation of tail regeneration by a proton transporter illustrates that signals of extremely low information content can induce responses in the host that are far too complex for us to bioengineer directly, as the micromanagement of the construction of a limb or an eye from individual cell types is currently beyond our reach. This is an extremely attractive property for biomedicine, because it suggests that desirable tissue outcomes could be induced long before we know everything there is to know about how a complex organ or appendage is assembled. However, fully capitalizing on the promise of bioelectric controls for bioengineering applications requires a number of important changes in the way these pathways are probed because their unique properties have important implications regarding the design of experiments and interpretation of data.

Bioelectric networks exhibit nonlinear behavior, often with surprising dynamics, e.g., “virtual electrodes” ( 196 ). Changes in membrane voltage gradients affect the function of voltage-sensitive ion channels, which in turn alters membrane potentials further, thereby implementing a dynamical system with potentially multiple attractor states ( 197 , 198 ). Likewise, gap junctions shape the electrical properties of cell groups and are sensitive to changes in transmembrane potential and pH. These scenarios offer very rich opportunities for cell groups to use ion flows to implement both positive- and negative-feedback mechanisms. The former, such as those created by the hydrogen/potassium exchanger regulation via potassium-sensitive NF-κB ( 199 ), can be used to amplify small physiological signals, whereas the latter, such as those created by depolarization-induced activation of the hyperpolarizing V-ATPase pump ( 200 ), can be used to ensure robustness of patterning against perturbations.

Ion transporters are gated posttranslationally; thus, bioelectrical signals derive some of their behavior from the intrinsic physics governing the movement of charged molecules in electric fields. While such physiological dynamics ultimately feed into transcriptional programs, it is important to note that much order and heterogeneity can be generated among cells with identical levels of protein expression in the absence of changes in mRNA and protein levels. Much as action potentials and calcium fertilization waves in eggs drive wave fronts of moving signals in the absence of transcription or translation, multicellular networks implementing voltage-sensitive gap junctions and ion channels can establish complex regionalizations of V mem and GJ coupling as a kind of autocatalytic process [perhaps supporting Turing-Child dynamics ( 82 )]. This is likely to be an evolutionarily ancient example of living systems capitalizing upon “order for free” ( 201 ), derived from fundamental physics.

A difficulty of current approaches to signal pathways is that physiologically derived patterning is largely invisible to widespread protein or mRNA-profiling techniques. Cells with the exact same complement of channel proteins can be in different physiological states (because channels can be gated by other physiological signals), and cells with very different channel gene profiles can be in the same physiological state (because the same V mem and pH range can be achieved by many different ion fluxes). For example, screens based on knockouts, morpholinos, RNAi, or protein or mRNA profiling would have entirely missed all the early events of left-right patterning in the frog because this system uses a voltage gradient to distribute small-molecule morphogens and is driven entirely by maternal proteins and the physics of electrophoresis for many hours before zygotic transcription begins ( 55 , 202 ). Likewise, isolated or sorted cell populations that appear to be pure by molecular markers turn out to include several discrete groups with distinct physiological properties ( 88 ). Studies are beginning to identify specific signatures, such as those belonging to tumors ( 203 ), on the basis of ionic properties.

The above-mentioned aspects of bioelectrical pathways are important for multiple reasons. They occur in vivo and must be incorporated into our understanding of endogenous pattern formation mechanisms. They must also be dealt with (or indeed, exploited) in bioengineering approaches seeking to extend beyond what already can be found in nature.

## FUTURE DIRECTIONS AND OPPORTUNITIES: CAPITALIZING ON BIOELECTRICITY

The lack of any necessary 1:1 mapping between real-time physiology and ion transporter expression profile has a positive side. For example, in the tadpole, a yeast H + pump (which does not occur in vertebrates) could induce regeneration during nonregenerative conditions ( 58 ); thus, biomedical applications could potentially use the most convenient of many channels or pumps to achieve the desired change in cell physiology and tissue outcome. The most transformative applications of this technology will require a mechanistic understanding of how patterning information is derived from the real-time dynamics of physiological networks. Similar to the way early computer memories stored bits as the directions of current flow within individual coils of wire, morphogenetic information can readily be encoded in the paths of ion flow within and among cells. Ion channel circuits with hysteresis (memory) properties ( 197 , 198 , 204 , 205 ) as well as the use of gap junctions and ion channels by non-neuronal cells to form nerve-like computational networks ( 206 , 207 ) have been described. Brief changes of physiological polarity have long been known to cause permanent reversal of anatomical polarity (e.g., in the chick blastoderm) ( 208 - 210 ). Recent molecular data have shown that transient perturbation of the physiological state in a flatworm permanently and radically alters its large-scale anatomy even though the animal’s DNA sequence is unchanged ( 211 ). Upon future rounds of subsequent injury without any further manipulation, such worms regenerate to the new pattern, illustrating that real-time manipulation of the physiological state is a powerful entry point toward the manipulation of “target morphology” in biological systems that regulate their shape.

A full understanding of the capabilities of such biophysical systems will require an entirely new high-resolution data set: a complete physiomic profile that can be mined to discern the mapping between bioelectric properties and cell behavior ( Figure 4 )—the bioelectric code (akin to the genetic and epigenetic codes). One new technology that will facilitate the gathering of such data sets is the creation of transgenic model systems that constitutively express reporters of V mem and other bioelectric parameters ( 68 , 212 ). Xenopus , zebrafish, and mice in which every cell natively reports in vivo measurements of pH, voltage, ion content ( Figure 5 ) and conductance ( 213 ) will allow workers in many fields to flesh out the physiological state-space concept and to analyze enough quantitative data to develop predictive, physiological models that encompass the feedback loops and synthesize molecular-genetic and bioelectric data ( 52 , 190 , 214 ).

### Figure 4.

The state-space hypothesis of the bioelectric code. Membrane voltage is a powerful determinant of cellular state ( 94 , 229 ), but a single parameter such as V mem ( Figure 1 ) is likely to be only a primitive approximation to the true richness of bioelectric control. Cell and tissue properties can be localized within a multidimensional physiological state space containing a number of orthogonal dimensions indicating membrane voltage, intracellular pH, K + content, nuclear potential, Cl − content, surface charge, etc. One hypothesis is that cells are grouped in distinct regions of this state space, corresponding to stem cells, tumor cells, somatic cells, and other interesting categories. This hypothesis implies that, given the necessary quantitative data, it will be possible to drive the desired changes in cell behavior (using pharmacologically targeting native channels/pumps and misexpression of well-characterized channel/pump constructs) by moving cell states into desired regions of this state space. For example, some cells may need to be depolarized by 20 mV and their internal pH acidified, to induce proliferation.

### Figure 5.

A model system for comprehensive physiomic profiling. The physiomic data set needed to flesh out the state-space hypothesis ( Figure 4 ) requires high-resolution physiological data on multiple cell types from different organs and disease conditions. The merger of existing x,y,z,t,g (real-time three-dimensional anatomy and gene expression) data sets with physiological measurements will require that researchers develop transgenic model systems in which any desired cell/tissue of interest can be imaged in vivo. For example, transgenic frogs expressing the voltage reporter protein VSFP2.3 (schematized in panel a ); ( b ) cell surface expression will allow microscopy approaches ( c ) to observe transmembrane potential data as a fluorescence resonance energy transfer (FRET) signal ( d ) in any tissue/organ/stage of interest, such as the sample data on the gradients among cells during embryonic development ( e ). Red arrow indicates a depolarized region of the cell membrane; yellow arrow indicates a polarized region of the cell membrane.

In addition to profiling, the bioelectric state of any cell/tissue of interest must be controlled within functional experiments. Optogenetic techniques ( 215 - 217 ), in which ion flow through light-sensitive channels can be controlled with extremely tight spatiotemporal specificity, offer new opportunities for mechanistic insight into novel bioelectric events. Although these reagents are currently optimized to control rapid spiking in nerve and muscle ( 218 ), it is likely that constructs such as the step-function opsins can be made to regulate V mem in any cell of interest. Indeed, optogenetic lines in tractable organisms such as zebrafish ( 219 ) and mouse ( 220 ) already exist; several labs are working to create transgenic Xenopus laevis lines in which any cell or tissue of interest will express light-sensitive hyperpolarizing/depolarizing channels ( Figure 6 ), allowing immediate access to bioelectrical experiments in cell, developmental, or regenerative biology using LED arrays ( 221 ) or other patterned-light sources. A promising new chemical approach confers photoregulation upon existing potassium channels ( 222 , 223 ), making it ideal both for probing endogenous channel roles and for biomedical applications to control growth bioelectrically without the need for transgenesis.

### Figure 6.

A model system for functional experiments in bioelectricity. ( a ) A vector can carry an insert encoding a depolarizing channel such as channelrhodopsin (ChR2) and one encoding a hyperpolarizing channel such as halorhodopsin, separated by the viral 2A sequence, thus allowing both proteins to be made from the same mRNA. Such protein variants ( b ) allow cells to be depolarized or hyperpolarized by exposure to light of a specific wavelength. Optical stimulation can be achieved by standard laser microscopy or special LEDs arranged in an array ( c ) that can, thus, provide patterned (tightly controlled with respect to the spatiotemporal pattern of imposed V mem ) control of the voltage gradient in any cell or tissue of a transgenic animal that constitutively expresses such a construct ( d ).

Together, biochemical, physiological, genetic, and computer modeling techniques are converging to provide an extremely powerful set of approaches to probe functionally the roles of ion flows in pattern regulation. One last component to enable the implementation of these new insights as biomedical interventions in vivo is a delivery technology. Once our models become predictive enough to suggest precisely which biophysical changes need to be made in target cells, improved techniques will be required to provide the necessary reagents. One such technology involves the construction of regenerative sleeves—bioreactors applied directly to wounds (e.g., limb amputations)—in which the physiological state of wound cells can be precisely controlled by pharmacological, optical, electrical, and genetic means to trigger regeneration and to control patterning.

Importantly, the new field of molecular bioelectricity has transformative potential not only for morphogenesis within basic developmental biology, but also for biomedical applications to induce regeneration and treat cancer. The bioelectrical mechanisms being uncovered are profoundly powerful new “building blocks” for efforts in synthetic biology. Alongside the chemical and transcriptional modules found in the tool kit of researchers currently working in this field ( 224 , 225 ), the addition of bioelectrical signaling modules—DNA cassettes encoding ion channels/pumps and transducers of bioelectrical signals to and from genetic end points—will allow these workers to exploit the transmembrane potential, ion flows, and self-generated electric fields to expand radically the capabilities of hybrid biological-engineered constructs. For example, rational control of growth and form among somatic cells (in contrast to soups of bacteria or yeast) can take advantage of bioelectric regulation of proliferation, orientation, and migration to allow the self-assembly of complex three-dimensional patterns. Moreover, bioelectrical implementation of information-processing, memory, and signaling in non-neural cells grown in a sheet promises the creation of highly parallelized, robust computational tissues, as has been suggested by studies of electrically mediated memory in plants and bone ( 226 , 227 ) that support algorithms far different from those possible via the Von-Neumann architectures employed by current computers. The unique properties of electrical networks with complex feedback offer remarkably interesting tools for the bioengineer; the use of bioelectric components in ways that go beyond the developmental programs made possible through evolution will be an essential part of the field of synthetic morphology ( 228 ), whose capabilities we have barely begun to explore.

The widely conserved, multiscale, instructive capacity of bioelectric events makes ion flows and voltage gradients a powerful control modality. Recent discoveries have begun to shed light on the interplay between genetic and biophysical signals. The development of specific strategies for analysis and control of physiological information storage is sure to open exciting new vistas in regenerative medicine, bioengineering, and synthetic biology.

## Supplementary Material

## SUMMARY POINTS.

- Steady-state voltage gradients in nonexcitable cells are important regulators of proliferation, migration, differentiation, and apoptosis. They also bear instructive positional and anatomical polarity cues in pattern formation in the context of embryonic development, regeneration, and cancer.

Steady-state voltage gradients in nonexcitable cells are important regulators of proliferation, migration, differentiation, and apoptosis. They also bear instructive positional and anatomical polarity cues in pattern formation in the context of embryonic development, regeneration, and cancer.

- Together with targeted pharmacological strategies, genetic misexpression of well-characterized channels and pumps as well as their mutants can be used to perform screens for novel patterning roles and to functionally alter V mem and thereby achieve remarkable changes of large-scale patterning, such as respecification of organ identity in regeneration blastemas and induction of complete appendage regeneration.

Together with targeted pharmacological strategies, genetic misexpression of well-characterized channels and pumps as well as their mutants can be used to perform screens for novel patterning roles and to functionally alter V mem and thereby achieve remarkable changes of large-scale patterning, such as respecification of organ identity in regeneration blastemas and induction of complete appendage regeneration.

- Fluorescent reporters of physiological state are available for real-time bioelectric analyses of patterning, and physiomic profiling is needed for high-resolution comprehensive data sets to dissect out the bioelectric code (mapping of biophysical properties to tissue outcomes).

Fluorescent reporters of physiological state are available for real-time bioelectric analyses of patterning, and physiomic profiling is needed for high-resolution comprehensive data sets to dissect out the bioelectric code (mapping of biophysical properties to tissue outcomes).

- Channels and pumps are gated posttranslationally; thus, confounding factors such as redundancy and compensation must be avoided when designing screens and interpreting phenotypes; it is crucial to think of membrane voltage as an information-carrying signal, not only specific gene products.

Channels and pumps are gated posttranslationally; thus, confounding factors such as redundancy and compensation must be avoided when designing screens and interpreting phenotypes; it is crucial to think of membrane voltage as an information-carrying signal, not only specific gene products.

- The “necessary and sufficient” instructive morphogenetic signal is often V mem , not a specific channel gene, because cells with the same protein profile can be in different physiological states and cells expressing different complements of ion channel and pump proteins can achieve the same membrane potential range.

The “necessary and sufficient” instructive morphogenetic signal is often V mem , not a specific channel gene, because cells with the same protein profile can be in different physiological states and cells expressing different complements of ion channel and pump proteins can achieve the same membrane potential range.

- Ion flow networks composed of multiple voltage- and pH-gated ion transporters can possess complex behaviors and drive feedback loops, establishing patterned physiological inhomogeneities among genetically identical cells that serve as important epigenetic prepatterns that guide complex growth and form.

Ion flow networks composed of multiple voltage- and pH-gated ion transporters can possess complex behaviors and drive feedback loops, establishing patterned physiological inhomogeneities among genetically identical cells that serve as important epigenetic prepatterns that guide complex growth and form.

- Patterning information can be encoded in the dynamical state of a physiological network, enabling bioengineered systems in which spatially distributed computation and memory are implemented in non-neural cell constructs.

Patterning information can be encoded in the dynamical state of a physiological network, enabling bioengineered systems in which spatially distributed computation and memory are implemented in non-neural cell constructs.

- Bioelectric control modules are an important new set of tools for synthetic biology, regenerative medicine, and bioengineering.

Bioelectric control modules are an important new set of tools for synthetic biology, regenerative medicine, and bioengineering.

## ACKNOWLEDGMENTS

This review is dedicated to the memory of H.S. Burr, an early pioneer of the investigation of the biological importance of voltage gradients. M.L. thanks members of the Levin lab, Richard Nuccitelli, Ken Robinson, Richard Borgens, and the late Lionel Jaffe for numerous useful discussions. M.L. is grateful for support by the National Institutes of Health (EY018168, AR061988, GM078484, AR055993), the G. Harold and Leila Y. Mathers Charitable Foundation, and the Telemedicine and Advanced Technology Research Center at the US Army Medical Research and Materiel Command through award W81XWH-10-2-0058.

## Footnotes

DISCLOSURE STATEMENT

The authors are not aware of any affiliations, memberships, funding, or financial holdings that might be perceived as affecting the objectivity of this review.

## LITERATURE CITED

- 1. Robinson KR. 1989. Endogenous and applied electrical currents: their measurement and application. See Reference 26, pp. 1–25 [ Google Scholar ]

- 2. McCaig CD, Rajnicek AM, Song B, Zhao M. 2005. Controlling cell behavior electrically: current views and future potential. Physiol. Rev
85:943–78 [ DOI ] [ PubMed ] [ Google Scholar ]

- 3. Fitzharris G, Baltz JM. 2006. Granulosa cells regulate intracellular pH of the murine growing oocyte via gap junctions: development of independent homeostasis during oocyte growth. Development
133:591–99 [ DOI ] [ PubMed ] [ Google Scholar ]

- 4. Guthrie PB, Lee RE, Rehder V, Schmidt MF, Kater SB. 1994. Self-recognition: a constraint on the formation of electrical coupling in neurons. J. Neurosci
14:1477–85 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 5. Nuccitelli R
2003. A role for endogenous electric fields in wound healing. Curr. Top. Dev. Biol
58:1–26 [ DOI ] [ PubMed ] [ Google Scholar ]

- 6. Zhao M
2009. Electrical fields in wound healing: an overriding signal that directs cell migration. Semin. Cell Dev. Biol
20:674–82 [ DOI ] [ PubMed ] [ Google Scholar ]

- 7. McCaig CD, Song B, Rajnicek AM. 2009. Electrical dimensions in cell science. J. Cell Sci
122:4267–76 [ DOI ] [ PubMed ] [ Google Scholar ]

- 8. Robinson K, Messerli M. 1996. Electric embryos: the embryonic epithelium as a generator of developmental information. See Reference 244, pp. 131–41 [ Google Scholar ]

- 9. Özkucur N, Perike S, Sharma P, Funk RH. 2011. Persistent directional cell migration requires ion transport proteins as direction sensors and membrane potential differences in order to maintain directedness. BMC Cell Biol. 12:4. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 10. Pan L, Borgens RB. 2010. Perpendicular organization of sympathetic neurons within a required physiological voltage. Exp. Neurol
222:161–64 [ DOI ] [ PubMed ] [ Google Scholar ]

- 11. Slusarski DC, Pelegri F. 2007. Calcium signaling in vertebrate embryonic patterning and morphogenesis. Dev. Biol
307:1–13 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 12. Jaffe LF. 1999. Organization of early development by calcium patterns. BioEssays
21:657–67 [ DOI ] [ PubMed ] [ Google Scholar ]

- 13. Lund E
1947. Bioelectric Fields and Growth. Austin: Univ. Texas Press [ Google Scholar ]

- 14. Burr HS. 1944. The meaning of bioelectric potentials. Yale J. Biol. Med
16:353. [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 15. Burr HS, Northrop F. 1935. The electrodynamic theory of life. Q. Rev. Biol
10:322–33 [ Google Scholar ]

- 16. Marsh G, Beams HW. 1949. Electrical control of axial polarity in a regenerating annelid. Anat. Rec
105:513–14 [ Google Scholar ]

- 17. Marsh G, Beams HW. 1947. Electrical control of growth polarity in regenerating Dugesia tigrina . Fed. Proc
6:163–64 [ PubMed ] [ Google Scholar ]

- 18. Marsh G, Beams HW. 1952. Electrical control of morphogenesis in regenerating Dugesia tigrina . I. Relation of axial polarity to field strength. J. Cell. Comp. Physiol
39:191–213 [ DOI ] [ PubMed ] [ Google Scholar ]

- 19. Nuccitelli R
1980. Vibrating probe: high spatial resolution extracellular current measurement. Fed. Proc
39:2129–29 [ Google Scholar ]

- 20. Jaffe L
1981. The role of ionic currents in establishing developmental pattern. Philos. Trans. R. Soc. Lond. Ser. B
295:553–66 [ DOI ] [ PubMed ] [ Google Scholar ]

- 21. Jaffe L
1982. Developmental currents, voltages, and gradients. In Developmental Order: Its Origin and Regulation, ed. Subtelny S, pp. 183–215. New York: Alan R. Liss [ Google Scholar ]

- 22. Nuccitelli R
1992. Endogenous ionic currents and DC electric-fields in multicellular animal tissues. Bioelectromagnetics
13:147–57 [ DOI ] [ PubMed ] [ Google Scholar ]

- 23. Hotary KB, Robinson KR. 1994. Endogenous electrical currents and voltage gradients in Xenopus embryos and the consequences of their disruption. Dev. Biol
166:789–800 [ DOI ] [ PubMed ] [ Google Scholar ]

- 24. Robinson KR, Messerli MA. 1996. Electric embryos: the embryonic epithelium as a generator of developmental information. See Reference 244, pp. 131–50 [ Google Scholar ]

- 25. Borgens RB. 1982. What is the role of naturally produced electric current in vertebrate regeneration and healing. Int. Rev. Cytol
76:245–98 [ DOI ] [ PubMed ] [ Google Scholar ]

- 26. Borgens R, Robinson K, Vanable J, McGinnis M. 1989. Electric Fields in Vertebrate Repair: Natural and Applied Voltages in Vertebrate Regeneration and Healing. New York: Alan R. Liss; [ DOI ] [ PubMed ] [ Google Scholar ]

- 27. Altizer A, Moriarty L, Bell S, Schreiner C, Scott W, Borgens R. 2001. Endogenous electric current is associated with normal development of the vertebrate limb. Dev. Dyn
221:391–401 [ DOI ] [ PubMed ] [ Google Scholar ]

- 28. Jenkins LS, Duerstock BS, Borgens RB. 1996. Reduction of the current of injury leaving the amputation inhibits limb regeneration in the red spotted newt. Dev. Biol
178:251–62 [ DOI ] [ PubMed ] [ Google Scholar ]

- 29. Hotary KB, Robinson KR. 1992. Evidence of a role for endogenous electrical fields in chick embryo development. Development
114:985–96 [ DOI ] [ PubMed ] [ Google Scholar ]

- 30. Shi R, Borgens RB. 1995. Three-dimensional gradients of voltage during development of the nervous system as invisible coordinates for the establishment of embryonic pattern. Dev. Dyn
202:101–14 [ DOI ] [ PubMed ] [ Google Scholar ]

- 31. Woodruff R, Telfer W. 1980. Electrophoresis of proteins in intercellular bridges. Nature
286:84–86 [ DOI ] [ PubMed ] [ Google Scholar ]

- 32. Borgens RB, Shi R. 1995. Uncoupling histogenesis from morphogenesis in the vertebrate embryo by collapse of the transneural tube potential. Dev. Dyn
203:456–67 [ DOI ] [ PubMed ] [ Google Scholar ]

- 33. Blackiston DJ, McLaughlin KA, Levin M. 2009. Bioelectric controls of cell proliferation: ion channels, membrane voltage and the cell cycle. Cell Cycle
8:3519–28 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 34. Cone CD, Cone CM. 1976. Induction of mitosis in mature neurons in central nervous system by sustained depolarization. Science
192:155–58 [ DOI ] [ PubMed ] [ Google Scholar ]

- 35. Olivotto M, Arcangeli A, Carla M, Wanke E. 1996. Electric fields at the plasma membrane level: a neglected element in the mechanisms of cell signalling. BioEssays
18:495–504 [ DOI ] [ PubMed ] [ Google Scholar ]

- 36. Rose SM. 1974. Bioelectric control of regeneration in tubularia. Am. Zool
14:797–803 [ Google Scholar ]

- 37. Dimmitt J, Marsh G. 1952. Electrical control of morphogenesis in regenerating Dugesia tigrina . II. Potential gradient vs. current density as control factors. J. Cell. Comp. Physiol
40:11–23 [ DOI ] [ PubMed ] [ Google Scholar ]

- 38. Marsh G, Beams HW. 1950. Electrical control of growth axis in a regenerating annelid. Anat. Rec
108:512 [ Google Scholar ]

- 39. Borgens RB. 1986. The role of natural and applied electric fields in neuronal regeneration and development. Prog. Clin. Biol. Res
210:239–50 [ PubMed ] [ Google Scholar ]

- 40. Borgens RB, Blight AR, Murphy DJ. 1986. Axonal regeneration in spinal cord injury: a perspective and new technique. J. Comp. Neurol
250:157–67 [ DOI ] [ PubMed ] [ Google Scholar ]

- 41. Borgens RB, Blight AR, McGinnis ME. 1990. Functional recovery after spinal cord hemisection in guinea pigs: the effects of applied electric fields. J. Comp. Neurol
296:634–53 [ DOI ] [ PubMed ] [ Google Scholar ]

- 42. Bentrup F, Sandan T, Jaffe L. 1967. Induction of polarity in fucus eggs by potassium ion gradients. Protoplasma
64:254–66 [ Google Scholar ]

- 43. Novák B, Bentrup FW. 1972. An electrophysiological study of regeneration in Acetabularia mediterranea . Planta
108:227–44 [ DOI ] [ PubMed ] [ Google Scholar ]

- 44. Novak B, Sirnoval C. 1975. Inhibition of regeneration of Acetabularia mediterranea enucleated posterior stalk segments by electrical isolation. Plant Sci. Lett
5:183–88 [ Google Scholar ]

- 45. Cone CD, Tongier M. 1971. Control of somatic cell mitosis by simulated changes in the transmembrane potential level. Oncology
25:168–82 [ DOI ] [ PubMed ] [ Google Scholar ]

- 46. Cone CD, Tongier M. 1973. Contact inhibition of division: involvement of the electrical transmembrane potential. J. Cell. Physiol
82:373–86 [ DOI ] [ PubMed ] [ Google Scholar ]

- 47. Schwab A, Hanley P, Fabian A, Stock C. 2008. Potassium channels keep mobile cells on the go. Physiology
23:212–20 [ DOI ] [ PubMed ] [ Google Scholar ]

- 48. Gupta PB, Onder TT, Jiang G, Tao K, Kuperwasser C, et al. 
2009. Identification of selective inhibitors of cancer stem cells by high-throughput screening. Cell
138:645–59 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 49. Simons M, Gault WJ, Gotthardt D, Rohatgi R, Klein TJ, et al. 
2009. Electrochemical cues regulate assembly of the Frizzled/Dishevelled complex at the plasma membrane during planar epithelial polarization. Nat. Cell Biol
11:286–94 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 50. Aw S, Levin M. 2009. Is left-right asymmetry a form of planar cell polarity?
Development
136:355–66 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 51. Adams DS, Levin M. 2006. Strategies and techniques for investigation of biophysical signals in patterning. In Analysis of Growth Factor Signaling in Embryos, ed. Whitman M, Sater AK, pp. 177–262. New York: Taylor & Francis [ Google Scholar ]

- 52. Adams DS. 2008. A new tool for tissue engineers: ions as regulators of morphogenesis during development and regeneration. Tissue Eng. Part A
14:1461–68 [ DOI ] [ PubMed ] [ Google Scholar ]

- 53. Adams DS, Levin M. 2006. Inverse drug screens: a rapid and inexpensive method for implicating molecular targets. Genesis
44:530–40 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 54. Adams DS, Robinson KR, Fukumoto T, Yuan S, Albertson RC, et al. 
2006. Early, H + -V-ATPase-dependent proton flux is necessary for consistent left-right patterning of non-mammalian vertebrates. Development
133:1657–71 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 55. Levin M
2006. Is the early left-right axis like a plant, a kidney, or a neuron? The integration of physiological signals in embryonic asymmetry. Birth Defects Res. 78:191–223 [ DOI ] [ PubMed ] [ Google Scholar ]

- 56. Nogi T, Levin M. 2005. Characterization of innexin gene expression and functional roles of gap-junctional communication in planarian regeneration. Dev. Biol
287:314–35 [ DOI ] [ PubMed ] [ Google Scholar ]

- 57. Beane WS, Morokuma J, Adams DS, Levin M. 2011.A chemical genetics approach reveals H,K-ATPase-mediated membrane voltage is required for planarian head regeneration. Chem. Biol
18:77–89 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 58. Adams DS, Masi A, Levin M. 2007. H + pump-dependent changes in membrane voltage are an early mechanism necessary and sufficient to induce Xenopus tail regeneration. Development
134:1323–35 [ DOI ] [ PubMed ] [ Google Scholar ]

- 59. Tseng AS, Beane WS, Lemire JM, Masi A, Levin M. 2010. Induction of vertebrate regeneration by a transient sodium current. J. Neurosci
30:13192–200 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 60. Sundelacruz S, Levin M, Kaplan DL. 2008. Membrane potential controls adipogenic and osteogenic differentiation of mesenchymal stem cells. PLoS ONE
3:e3737. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 61. Lange C, Prenninger S, Knuckles P, Taylor V, Levin M, Calegari F. 2011. The H + vacuolar ATPase maintains neural stem cells in the developing mouse cortex. Stem Cells Dev. 20:843–50 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 62. Smith PJS, Sanger RS, Messerli MA. 2007. Principles, development and applications of self-referencing electrochemical microelectrodes to the determination of fluxes at cell membranes. In Methods and New Frontiers in Neuroscience, ed. Michael AC, pp. 373–405. New York: CRC; [ PubMed ] [ Google Scholar ]

- 63. Reid B, Nuccitelli R, Zhao M. 2007. Non-invasive measurement of bioelectric currents with a vibrating probe. Nat. Protoc
2:661–69 [ DOI ] [ PubMed ] [ Google Scholar ]

- 64. Aryasomayajula A, Derix J, Perike S, Gerlach G, Funk RH. 2010. DC microelectrode array for investigating the intracellular ion changes. Biosens. Bioelectron
26:1268–72 [ DOI ] [ PubMed ] [ Google Scholar ]

- 65. Tantama M, Hung YP, Yellen G. 2011. Imaging intracellular pH in live cells with a genetically encoded red fluorescent protein sensor. J. Am. Chem. Soc
133:10034–37 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 66. Oviedo NJ, Nicolas CL, Adams DS, Levin M. 2008. Live imaging of planarian membrane potential using DiBAC4(3). Cold Spring Harb. Protoc doi: 10.1101/pdb.prot5055 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 67. Özkucur N, Epperlein H-H, Funk RHW. 2010. Ion imaging during axolotl tail regeneration in vivo. Dev. Dyn
239:2048–57 [ DOI ] [ PubMed ] [ Google Scholar ]

- 68. Tsutsui H, Karasawa S, Okamura Y, Miyawaki A. 2008. Improving membrane voltage measurements using FRET with new fluorescent proteins. Nat. Methods
5:683–85 [ DOI ] [ PubMed ] [ Google Scholar ]

- 69. Baker BJ, Mutoh H, Dimitrov D, Akemann W, Perron A, et al. 
2008. Genetically encoded fluorescent sensors of membrane potential. Brain Cell Biol. 36:53–67 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 70. Mutoh H, Perron A, Akemann W, Iwamoto Y, Knopfel T. 2011. Optogenetic monitoring of membrane potentials. Exp. Physiol
96:13–18 [ DOI ] [ PubMed ] [ Google Scholar ]

- 71. Shen B, Xiang Z, Miller B, Louie G, Wang W, et al. 
2011. Genetically encoding unnatural amino acids in neural stem cells and optically reporting voltage-sensitive domain changes in differentiated neurons. Stem Cells
29:1231–40 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 72. Tyner KM, Kopelman R, Philbert MA. 2007. “Nanosized voltmeter” enables cellular-wide electric field mapping. Biophys. J
93:1163–74 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 73. Steinberg BE, Touret N, Vargas-Caballero M, Grinstein S. 2007. In situ measurement of the electrical potential across the phagosomal membrane using FRET and its contribution to the proton-motive force. Proc. Natl. Acad. Sci. USA
104:9523–28 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 74. Yun Z, Zhengtao D, Jiachang Y, Fangqiong T, Qun W. 2007. Using cadmium telluride quantum dots as a proton flux sensor and applying to detect H9 avian influenza virus. Anal. Biochem
364:122–27 [ DOI ] [ PubMed ] [ Google Scholar ]

- 75. Akemann W, Mutoh H, Perron A, Rossier J, Knopfel T. 2010. Imaging brain electric signals with genetically targeted voltage-sensitive fluorescent proteins. Nat. Methods
7:643–49 [ DOI ] [ PubMed ] [ Google Scholar ]

- 76. Perron A, Mutoh H, Akemann W, Gautam SG, Dimitrov D, et al. 
2009. Second and third generation voltage-sensitive fluorescent proteins for monitoring membrane potential. Front. Mol. Neurosci
2:5. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 77. Murata Y, Iwasaki H, Sasaki M, Inaba K, Okamura Y. 2005. Phosphoinositide phosphatase activity coupled to an intrinsic voltage sensor. Nature
435:1239–43 [ DOI ] [ PubMed ] [ Google Scholar ]

- 78. Lundby A, Mutoh H, Dimitrov D, Akemann W, Knopfel T.2008. Engineering of a genetically encodable fluorescent voltage sensor exploiting fast Ci-VSP voltage-sensing movements. PLoS ONE
3:e2514. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 79. Mutoh H, Perron A, Dimitrov D, Iwamoto Y, Akemann W, et al. 
2009. Spectrally-resolved response properties of the three most advanced FRET based fluorescent protein voltage probes. PLoS ONE
4:e4555. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 80. Stroh A, Tsai HC, Ping Wang L, Zhang F, Kressel J, et al. 
2010. Tracking stem cell differentiation in the setting of automated optogenetic stimulation. Stem Cells
29:78–88 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 81. Ishiguro K, Ando T, Watanabe O, Goto H. 2010. Novel application of low pH-dependent fluorescent dyes to examine colitis. BMC Gastroenterol. 10:4. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 82. Schiffmann Y. 2011. Turing-Child field underlies spatial periodicity in Drosophila and planarians. Prog. Biophys. Mol. Biol
105:258–69 [ DOI ] [ PubMed ] [ Google Scholar ]

- 83. Hassan AM, El-Shenawee M. 2010. Modeling biopotential signals and current densities of multiple breast cancerous cells. IEEE Trans. Biomed. Eng
57:2099–106 [ DOI ] [ PubMed ] [ Google Scholar ]

- 84. Zhang Y, Levin M. 2009. Particle tracking model of electrophoretic morphogen movement reveals stochastic dynamics of embryonic gradient. Dev. Dyn
238:1923–35 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 85. Hernandez AI, Le Rolle V, Defontaine A, Carrault G. 2009. A multiformalism and multiresolution modelling environment: application to the cardiovascular system and its regulation. Philos. Trans. R. Soc. Lond. Ser. A
367:4923–40 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 86. Garny A, Nickerson DP, Cooper J, Weber dos Santos R, Miller AK, et al. 
2008. CellML and associated tools and techniques. Philos. Trans. R. Soc. Lond. Ser. A
366:3017–43 [ DOI ] [ PubMed ] [ Google Scholar ]

- 87. Vandenberg LN, Morrie RD, Adams DS. 2011. V-ATPase-dependent ectodermal voltage and pH regionalization are required for craniofacial morphogenesis. Dev. Dyn
240:1889–904 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 88. Yu K, Ruan DY, Ge SY. 2002. Three electrophysiological phenotypes of cultured human umbilical vein endothelial cells. Gen. Physiol. Biophys
21:315–26 [ PubMed ] [ Google Scholar ]

- 89. Levin M, Thorlin T, Robinson KR, Nogi T, Mercola M. 2002. Asymmetries in H + /K + -ATPase and cell membrane potentials comprise a very early step in left-right patterning. Cell
111:77–89 [ DOI ] [ PubMed ] [ Google Scholar ]

- 90. Hinard V, Belin D, Konig S, Bader CR, Bernheim L. 2008. Initiation of human myoblast differentiation via dephosphorylation of Kir2.1 K + channels at tyrosine 242. Development
135:859–67 [ DOI ] [ PubMed ] [ Google Scholar ]

- 91. Konig S, Hinard V, Arnaudeau S, Holzer N, Potter G, et al. 
2004. Membrane hyperpolarization triggers myogenin and myocyte enhancer factor-2 expression during human myoblast differentiation. J. Biol. Chem
279:28187–96 [ DOI ] [ PubMed ] [ Google Scholar ]

- 92. Wang ET, Zhao M. 2010. Regulation of tissue repair and regeneration by electric fields. Chin. J. Traumatol
13:55–61 [ PubMed ] [ Google Scholar ]

- 93. Blackiston D, Adams DS, Lemire JM, Lobikin M, Levin M. 2011. Transmembrane potential of GlyCl-expressing instructor cells induces a neoplastic-like conversion of melanocytes via a serotonergic pathway. Dis. Model. Mech
4:67–85 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 94. Morokuma J, Blackiston D, Adams DS, Seebohm G, Trimmer B, Levin M. 2008. Modulation of potassium channel function confers a hyperproliferative invasive phenotype on embryonic stem cells. Proc. Natl. Acad. Sci. USA
105:16608–13 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 95. Reid B, Graue-Hernandez EO, Mannis MJ, Zhao M. 2011. Modulating endogenous electric currents in human corneal wounds: a novel approach of bioelectric stimulation without electrodes. Cornea
30:338–43 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 96. Beaudoin JD, Perreault JP. 2008. Potassium ions modulate a G-quadruplex-ribozyme’s activity. RNA
14:1018–25 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 97. Chen B, Liang J, Tian X, Liu X. 2008. G-quadruplex structure: a target for anticancer therapy and a probe for detection of potassium. Biochemistry
73:853–61 [ DOI ] [ PubMed ] [ Google Scholar ]

- 98. Paine PL, Pearson TW, Tluczek LJ, Horowitz SB. 1981. Nuclear sodium and potassium. Nature
291:258–59 [ DOI ] [ PubMed ] [ Google Scholar ]

- 99. Levin M
2007. Large-scale biophysics: ion flows and regeneration. Trends Cell Biol. 17:262–71 [ DOI ] [ PubMed ] [ Google Scholar ]

- 100. Holmes TC, Berman K, Swartz JE, Dagan D, Levitan IB. 1997. Expression of voltage-gated potassium channels decreases cellular protein tyrosine phosphorylation. J. Neurosci
17:8964–74 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 101. Okamura Y, Dixon JE. 2011. Voltage-sensing phosphatase: its molecular relationship with PTEN. Physiology
26:6–13 [ DOI ] [ PubMed ] [ Google Scholar ]

- 102. Lacroix J, Halaszovich CR, Schreiber DN, Leitner MG, Bezanilla F, et al. 
2011. Controlling the activity of a phosphatase and tensin homolog (PTEN) by membrane potential. J. Biol. Chem
286:17945–53 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 103. Gupta N, Martin PM, Prasad PD, Ganapathy V. 2006. SLC5A8 (SMCT1)-mediated transport of butyrate forms the basis for the tumor suppressive function of the transporter. Life Sci. 78:2419–25 [ DOI ] [ PubMed ] [ Google Scholar ]

- 104. He XB, Yi SH, Rhee YH, Kim H, Han YM, et al. 
2011. Prolonged membrane depolarization enhances midbrain dopamine neuron differentiation via epigenetic histone modifications. Stem Cells
29:1861–73 [ DOI ] [ PubMed ] [ Google Scholar ]

- 105. Carneiro K, Donnet C, Rejtar T, Karger BL, Barisone GA, et al. 
2011. Histone deacetylase activity is necessary for left-right patterning during vertebrate development. BMC Dev. Biol
11:29. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 106. Salo E, Baguna J. 1985. Cell movement in intact and regenerating planarians. Quantitation using chromosomal, nuclear and cytoplasmic markers. J. Embryol. Exp. Morphol
89:57–70 [ PubMed ] [ Google Scholar ]

- 107. Zupanc GK. 2006. Neurogenesis and neuronal regeneration in the adult fish brain. J. Comp. Physiol. A
192:649–70 [ DOI ] [ PubMed ] [ Google Scholar ]

- 108. Chute JP. 2006. Stem cell homing. Curr. Opin. Hematol
13:399–406 [ DOI ] [ PubMed ] [ Google Scholar ]

- 109. Anderson JD. 1951. Galvanotaxis of slime mold. J. Gen. Physiol
35:1–16 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 110. Hyman L, Bellamy A. 1922. Studies on the correlation between metabolic gradients, electrical gradients, and galvanotaxis. I. Biol. Bull
43:313–47 [ Google Scholar ]

- 111. Song B, Gu Y, Pu J, Reid B, Zhao Z, Zhao M. 2007. Application of direct current electric fields to cells and tissues in vitro and modulation of wound electric field in vivo. Nat. Protoc
2:1479–89 [ DOI ] [ PubMed ] [ Google Scholar ]

- 112. Robinson KR, Cormie P. 2008. Electric field effects on human spinal injury: Is there a basis in the in vitro studies?
Dev. Neurobiol
68:274–80 [ DOI ] [ PubMed ] [ Google Scholar ]

- 113. Borgens R, Metcalf M, Shi R. 1994. Endogenous ionic currents and voltages in amphibian embryos. J. Exp. Zool
268:307–22 [ Google Scholar ]

- 114. Hotary KB, Robinson KR. 1991. The neural tube of the Xenopus embryo maintains a potential difference across itself. Brain Res. Dev. Brain Res
59:65–73 [ DOI ] [ PubMed ] [ Google Scholar ]

- 115. Stump RF, Robinson KR. 1983. Xenopus neural crest cell migration in an applied electrical field. J. Cell Biol
97:1226–33 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 116. Zhao M, McCaig CD, Agius-Fernandez A, Forrester JV, Araki-Sasaki K. 1997. Human corneal epithelial cells reorient and migrate cathodally in a small applied electric field. Curr. Eye Res
16:973–84 [ DOI ] [ PubMed ] [ Google Scholar ]

- 117. Pullar CE, Isseroff RR. 2005. Cyclic AMP mediates keratinocyte directional migration in an electric field. J. Cell Sci
118:2023–34 [ DOI ] [ PubMed ] [ Google Scholar ]

- 118. Yan X, Han J, Zhang Z, Wang J, Cheng Q, et al. 
2009. Lung cancer A549 cells migrate directionally in DC electric fields with polarized and activated EGFRs. Bioelectromagnetics
30:29–35 [ DOI ] [ PubMed ] [ Google Scholar ]

- 119. Fraser SP, Diss JK, Chioni AM, Mycielska ME, Pan H, et al. 
2005. Voltage-gated sodium channel expression and potentiation of human breast cancer metastasis. Clin. Cancer Res
11:5381–89 [ DOI ] [ PubMed ] [ Google Scholar ]

- 120. Schwab A
2001. Function and spatial distribution of ion channels and transporters in cell migration. Am. J. Physiol. Ren. Physiol
280:F739–47 [ DOI ] [ PubMed ] [ Google Scholar ]

- 121. Schwab A, Gabriel K, Finsterwalder F, Folprecht G, Greger R, et al. 
1995. Polarized ion transport during migration of transformed Madin-Darby canine kidney cells. Pflugers Arch. 430:802–7 [ DOI ] [ PubMed ] [ Google Scholar ]

- 122. Barth LG, Barth LJ. 1974. Ionic regulation of embryonic induction and cell differentiation in Rana pipiens . Dev. Biol
39:1–22 [ DOI ] [ PubMed ] [ Google Scholar ]

- 123. Barth LJ, Barth LG. 1974. Effect of the potassium ion on induction of notochord from gastrula ectoderm of Rana pipiens . Biol. Bull
146:313–25 [ DOI ] [ PubMed ] [ Google Scholar ]

- 124. Flanagan LA, Lu J, Wang L, Marchenko SA, Jeon NL, et al. 
2008. Unique dielectric properties distinguish stem cells and their differentiated progeny. Stem Cells
26:656–65 [ DOI ] [ PubMed ] [ Google Scholar ]

- 125. Balana B, Nicoletti C, Zahanich I, Graf EM, Christ T, et al. 
2006. 5-azacytidine induces changes in electrophysiological properties of human mesenchymal stem cells. Cell Res. 16:949–60 [ DOI ] [ PubMed ] [ Google Scholar ]

- 126. Wenisch S, Trinkaus K, Hild A, Hose D, Heiss C, et al. 
2006. Immunochemical, ultrastructural and electrophysiological investigations of bone-derived stem cells in the course of neuronal differentiation. Bone
38:911–21 [ DOI ] [ PubMed ] [ Google Scholar ]

- 127. Biagiotti T, D’Amico M,Marzi I, Di Gennaro P, Arcangeli A, et al. 
2006. Cell renewing in neuroblastoma: electrophysiological and immunocytochemical characterization of stem cells and derivatives. Stem Cells
24:443–53 [ DOI ] [ PubMed ] [ Google Scholar ]

- 128. Wang K, Xue T, Tsang SY, Van Huizen R, Wong CW, et al. 
2005. Electrophysiological properties of pluripotent human and mouse embryonic stem cells. Stem Cells
23:1526–34 [ DOI ] [ PubMed ] [ Google Scholar ]

- 129. Konig S, Beguet A, Bader CR, Bernheim L. 2006. The calcineurin pathway links hyperpolarization (Kir2.1)-induced Ca 2+ signals to human myoblast differentiation and fusion. Development
133:3107–14 [ DOI ] [ PubMed ] [ Google Scholar ]

- 130. Harrington DB, Becker RO. 1973. Electrical stimulation of RNA and protein synthesis in the frog erythrocyte. Exp. Cell Res
76:95–98 [ DOI ] [ PubMed ] [ Google Scholar ]

- 131. Stillwell EF, Cone CM, Cone CD. 1973. Stimulation of DNA synthesis in CNS neurons by sustained depolarisation. Nat. New Biol
246:110–11 [ DOI ] [ PubMed ] [ Google Scholar ]

- 132. Binggeli R, Weinstein R. 1986. Membrane potentials and sodium channels: hypotheses for growth regulation and cancer formation based on changes in sodium channels and gap junctions. J. Theor. Biol
123:377–401 [ DOI ] [ PubMed ] [ Google Scholar ]

- 133. MacFarlane SN, Sontheimer H. 2000. Changes in ion channel expression accompany cell cycle progression of spinal cord astrocytes. Glia
30:39–48 [ DOI ] [ PubMed ] [ Google Scholar ]

- 134. Rouzaire-Dubois B, Gerard V, Dubois JM. 1993. Involvement of K + channels in the quercetin-induced inhibition of neuroblastoma cell growth. Pflugers Arch. 423:202–5 [ DOI ] [ PubMed ] [ Google Scholar ]

- 135. Wonderlin WF, Strobl JS. 1996. Potassium channels, proliferation and G1 progression. J. Membr. Biol
154:91–107 [ DOI ] [ PubMed ] [ Google Scholar ]

- 136. Cone CD. 1974. The role of the surface electrical transmembrane potential in normal and malignant mitogenesis. Ann. N.Y. Acad. Sci
238:420–35 [ DOI ] [ PubMed ] [ Google Scholar ]

- 137. Arcangeli A, Carla M, Bene M, Becchetti A,Wanke E, Olivotto M. 1993. Polar/apolar compounds induce leukemia cell differentiation by modulating cell-surface potential. Proc. Natl. Acad. Sci. USA
90:5858–62 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 138. Liebau S, Propper C, Bockers T, Lehmann-Horn F, Storch A, et al. 
2006. Selective blockage of Kv1.3 and Kv3.1 channels increases neural progenitor cell proliferation. J. Neurochem
99:426–37 [ DOI ] [ PubMed ] [ Google Scholar ]

- 139. Jang SS, Park J, Hur SW, Hong YH, Hur J, et al. 
2011. Endothelial progenitor cells functionally express inward rectifier potassium channels. Am. J. Physiol. Cell Physiol
301:C150–61 [ DOI ] [ PubMed ] [ Google Scholar ]

- 140. MacFarlane SN, Sontheimer H. 1997. Electrophysiological changes that accompany reactive gliosis in vitro. J. Neurosci
17:7316–29 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 141. Bordey A, Lyons SA, Hablitz JJ, Sontheimer H. 2001. Electrophysiological characteristics of reactive astrocytes in experimental cortical dysplasia. J. Neurophysiol
85:1719–31 [ DOI ] [ PubMed ] [ Google Scholar ]

- 142. Valenzuela SM, Mazzanti M, Tonini R, Qiu MR, Warton K, et al. 
2000. The nuclear chloride ion channel NCC27 is involved in regulation of the cell cycle. J. Physiol
529(Pt. 3):541–52 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 143. Ouadid-Ahidouch H, Ahidouch A. 2008. K + channel expression in human breast cancer cells: involvement in cell cycle regulation and carcinogenesis. J. Membr. Biol
221:1–6 [ DOI ] [ PubMed ] [ Google Scholar ]

- 144. Putney LK, Barber DL. 2003. Na-H exchange-dependent increase in intracellular pH times G2/M entry and transition. J. Biol. Chem
278:44645–49 [ DOI ] [ PubMed ] [ Google Scholar ]

- 145. Boutillier AL, Kienlen-Campard P, Loeffler JP. 1999. Depolarization regulates cyclin D1 degradation and neuronal apoptosis: a hypothesis about the role of the ubiquitin/proteasome signalling pathway. Eur. J. Neurosci
11:441–48 [ DOI ] [ PubMed ] [ Google Scholar ]

- 146. Nuckels RJ, Ng A, Darland T, Gross JM. 2009. The vacuolar-ATPase complex regulates retinoblast proliferation and survival, photoreceptor morphogenesis, and pigmentation in the zebrafish eye. Investig. Ophthalmol. Vis. Sci
50:893–905 [ DOI ] [ PubMed ] [ Google Scholar ]

- 147. Michard E, Alves F, Feijo JA. 2009. The role of ion fluxes in polarized cell growth and morphogenesis: the pollen tube as an experimental paradigm. Int. J. Dev. Biol
53:1609–22 [ DOI ] [ PubMed ] [ Google Scholar ]

- 148. Feijo JA, Michard E, Dias P. 2008. Tobacco pollen tubes as cellular models for ion dynamics: improved spatial and temporal resolution of extracellular flux and free cytosolic concentration of calcium and protons using pHluorin and YC3.1 CaMeleon. Sex. Plant Reprod
21:169–81 [ Google Scholar ]

- 149. Certal AC, Almeida RB, Carvalho LM, Wong E, Moreno N, et al. 
2008. Exclusion of a proton ATPase from the apical membrane is associated with cell polarity and tip growth in Nicotiana tabacum pollen tubes. Plant Cell
20:614–34 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 150. Yasuda T, Adams DJ. 2010. Physiological roles of ion channels in adult neural stem cells and their progeny. J. Neurochem
114:946–59 [ DOI ] [ PubMed ] [ Google Scholar ]

- 151. Ng SY, Chin CH, Lau YT, Luo J, Wong CK, et al. 
2010. Role of voltage-gated potassium channels in the fate determination of embryonic stem cells. J. Cell. Physiol
224:165–77 [ DOI ] [ PubMed ] [ Google Scholar ]

- 152. vanVliet P, de Boer TP, van der Heyden MA, El Tamer MK, Sluijter JP, et al. 
2010. Hyperpolarization induces differentiation in human cardiomyocyte progenitor cells. Stem Cell Rev. 6:178–85 [ DOI ] [ PubMed ] [ Google Scholar ]

- 153. Jiang P, Rushing S, Kong CW, Fu J, Lieu DK, et al. 
2009. Electrophysiological properties of human induced pluripotent stem cells. Am. J. Physiol. Cell Physiol
298:C486–95 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 154. Hwang JS, Kobayashi C, Agata K, Ikeo K, Gojobori T. 2004. Detection of apoptosis during planarian regeneration by the expression of apoptosis-related genes and TUNEL assay. Gene
333:15–25 [ DOI ] [ PubMed ] [ Google Scholar ]

- 155. Nadal-Ginard B, Kajstura J, Anversa P, Leri A. 2003. A matter of life and death: cardiac myocyte apoptosis and regeneration. J. Clin. Investig
111:1457–59 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 156. Mescher AL, White GW, Brokaw JJ. 2000. Apoptosis in regenerating and denervated, nonregenerating urodele forelimbs. Wound Repair Regen. 8:110–16 [ DOI ] [ PubMed ] [ Google Scholar ]

- 157. Wang L, Zhou P, Craig RW, Lu L. 1999. Protection from cell death by mcl-1 is mediated by membrane hyperpolarization induced by K + channel activation. J. Membr. Biol
172:113–20 [ DOI ] [ PubMed ] [ Google Scholar ]

- 158. Lang F, Foller M, Lang KS, Lang PA, Ritter M, et al. 
2005. Ion channels in cell proliferation and apoptotic cell death. J. Membr. Biol
205:147–57 [ DOI ] [ PubMed ] [ Google Scholar ]

- 159. Miki T, Iwanaga T, Nagashima K, Ihara Y, Seino S. 2001. Roles of ATP-sensitive K + channels in cell survival and differentiation in the endocrine pancreas. Diabetes
50(Suppl. 1):S48–51 [ DOI ] [ PubMed ] [ Google Scholar ]

- 160. Lauritzen I, Zanzouri M, Honore E, Duprat F, Ehrengruber MU, et al. 
2003. K + -dependent cerebellar granule neuron apoptosis. Role of task leak K + channels. J. Biol. Chem
278:32068–76 [ DOI ] [ PubMed ] [ Google Scholar ]

- 161. Tseng AS, Adams DS, Qiu D, Koustubhan P, Levin M. 2007. Apoptosis is required during early stages of tail regeneration in Xenopus laevis . Dev. Biol
301:62–69 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 162. Spugnini EP, Citro G, Fais S. 2010. Proton pump inhibitors as anti vacuolar-ATPases drugs: a novel anticancer strategy. J. Exp. Clin. Cancer Res
29:44. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 163. Levin M
2007. Gap junctional communication in morphogenesis. Prog. Biophys. Mol. Biol
94:186–206 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 164. Nicholson BJ. 2003. Gap junctions—from cell to molecule. J. Cell Sci
116:4479–81 [ DOI ] [ PubMed ] [ Google Scholar ]

- 165. Cooper MS. 1984. Gap junctions increase the sensitivity of tissue cells to exogenous electric fields. J. Theor. Biol
111:123–30 [ DOI ] [ PubMed ] [ Google Scholar ]

- 166. Russo RE, Reali C, Radmilovich M, Fernandez A, Trujillo-Cenoz O. 2008. Connexin 43 delimits functional domains of neurogenic precursors in the spinal cord. J. Neurosci
28:3298–309 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 167. Trinh NT, Prive A, Kheir L, Bourret JC, Hijazi T, et al. 
2007. Involvement of KATP and KvLQT1 K + channels in EGF-stimulated alveolar epithelial cell repair processes. Am. J. Physiol. Lung Cell. Mol. Physiol
293:L870–82 [ DOI ] [ PubMed ] [ Google Scholar ]

- 168. Zhao M, Song B, Pu J, Wada T, Reid B, et al. 
2006. Electrical signals control wound healing through phosphatidylinositol-3-OH kinase-γ and PTEN. Nature
442:457–60 [ DOI ] [ PubMed ] [ Google Scholar ]

- 169. Chao PH, Lu HH, Hung CT, Nicoll SB, Bulinski JC. 2007. Effects of applied DC electric field on ligament fibroblast migration and wound healing. Connect Tissue Res. 48:188–97 [ DOI ] [ PubMed ] [ Google Scholar ]

- 170. Huttenlocher A, Horwitz AR. 2007. Wound healing with electric potential. N. Engl. J. Med
356:303–4 [ DOI ] [ PubMed ] [ Google Scholar ]

- 171. Raja, Sivamani K, Garcia MS, Isseroff RR. 2007. Wound re-epithelialization: modulating keratinocyte migration in wound healing. Front. Biosci
12:2849–68 [ DOI ] [ PubMed ] [ Google Scholar ]

- 172. Chifflet S, Hernandez JA, Grasso S. 2005. A possible role for membrane depolarization in epithelial wound healing. Am.J. Physiol. Cell Physiol
288:C1420–30 [ DOI ] [ PubMed ] [ Google Scholar ]

- 173. Chifflet S, Hernandez JA, Grasso S, Cirillo A. 2003.Nonspecific depolarization of the plasma membrane potential induces cytoskeletal modifications of bovine corneal endothelial cells in culture. Exp. Cell Res
282:1–13 [ DOI ] [ PubMed ] [ Google Scholar ]

- 174. Borgens RB, Toombs JP, Breur G, Widmer WR, Waters D, et al. 
1999. An imposed oscillating electrical field improves the recovery of function in neurologically complete paraplegic dogs. J. Neurotrauma
16:639–57 [ DOI ] [ PubMed ] [ Google Scholar ]

- 175. Borgens RB, Blight AR, McGinnis ME. 1987. Behavioral recovery induced by applied electric fields after spinal cord hemisection in guinea pig. Science
238:366–69 [ DOI ] [ PubMed ] [ Google Scholar ]

- 176. Borgens RB, Roederer E, Cohen MJ. 1981. Enhanced spinal cord regeneration in lamprey by applied electric fields. Science
213:611–17 [ DOI ] [ PubMed ] [ Google Scholar ]

- 177. Shapiro S, Borgens R, Pascuzzi R, Roos K, Groff M, et al. 
2005. Oscillating field stimulation for complete spinal cord injury in humans: a phase 1 trial. J. Neurosurg. Spine
2:3–10 [ DOI ] [ PubMed ] [ Google Scholar ]

- 178. Smith SD. 1970. Effects of electrical fields upon regeneration in the metazoa. Am. Zool
10:133–40 [ DOI ] [ PubMed ] [ Google Scholar ]

- 179. Borgens RB. 1984. Are limb development and limb regeneration both initiated by an integumentary wounding? A hypothesis. Differentiation
28:87–93 [ DOI ] [ PubMed ] [ Google Scholar ]

- 180. Borgens RB, McGinnis ME, Vanable JW Jr, Miles ES. 1984. Stump currents in regenerating salamanders and newts. J. Exp. Zool
231:249–56 [ DOI ] [ PubMed ] [ Google Scholar ]

- 181. Sisken BF. 1992. Electrical stimulation of nerves and their regeneration. Bioelectrochem. Bioenerg
29:121–26 [ Google Scholar ]

- 182. Sisken BF, Walker J, Orgel M. 1993. Prospects on clinical applications of electrical stimulation for nerve regeneration. J. Cell. Biochem
51:404–9 [ DOI ] [ PubMed ] [ Google Scholar ]

- 183. Sharma KK, Niazi IA. 1990. Restoration of limb regeneration ability in frog tadpoles by electrical stimulation. Indian J. Exp. Biol
28:733–38 [ PubMed ] [ Google Scholar ]

- 184. Borgens RB, Vanable JW Jr, Jaffe LF. 1977. Bioelectricity and regeneration. I. Initiation of frog limb regeneration by minute currents. J. Exp. Zool
200:403–16 [ DOI ] [ PubMed ] [ Google Scholar ]

- 185. Smith SD. 1981. The role of electrode position in the electrical induction of limb regeneration in subadult rats. Bioelectrochem. Bioenerg
8:661–70 [ Google Scholar ]

- 186. Sisken BF, Fowler I. 1981. Induction of limb regeneration in the chick embryo. Anat. Rec
199:A238–39 [ Google Scholar ]

- 187. Masuda CA, Montero-Lomeli M. 2000. An NH2-terminal deleted plasma membrane H + -ATPase is a dominant negative mutant and is sequestered in endoplasmic reticulum derived structures. Biochem. Cell Biol
78:51–58 [ PubMed ] [ Google Scholar ]

- 188. Child CM. 1941. Patterns and Problems of Development. Chicago: Univ. Chicago Press. 811 pp. [ Google Scholar ]

- 189. Fukumoto T, Kema IP, Levin M. 2005. Serotonin signaling is a very early step in patterning of the left-right axis in chick and frog embryos. Curr. Biol
15:794–803 [ DOI ] [ PubMed ] [ Google Scholar ]

- 190. Esser AT, Smith KC, Weaver JC, Levin M. 2006. Mathematical model of morphogen electrophoresis through gap junctions. Dev. Dyn
235:2144–59 [ DOI ] [ PubMed ] [ Google Scholar ]

- 191. Wang X, Veruki ML, Bukoreshtliev NV, Hartveit E, Gerdes HH. 2010. Animal cells connected by nanotubes can be electrically coupled through interposed gap-junction channels. Proc. Natl. Acad. Sci. USA
107:17194–99 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 192. Burr HS, Sinnott EW. 1944. Electrical correlates of form in cucurbit fruits. Am. J. Bot
31:249–53 [ Google Scholar ]

- 193. Burr HS, Hovland CI. 1937. Bio-electric correlates of development in amblystoma. Yale J. Biol. Med
9:540–49 [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 194. Brock A, Chang H, Huang S. 2009. Non-genetic heterogeneity: a mutation-independent driving force for the somatic evolution of tumours. Nat. Rev. Genet
10:336–42 [ DOI ] [ PubMed ] [ Google Scholar ]

- 195. Huang S, Ernberg I, Kauffman S. 2009. Cancer attractors: a systems view of tumors from a gene network dynamics and developmental perspective. Semin. Cell Dev. Biol
20:869–76 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 196. Newton JC, Knisley SB, Zhou X, Pollard AE, Ideker RE. 1999. Review of mechanisms by which electrical stimulation alters the transmembrane potential. J. Cardiovasc. Electrophysiol
10:234–43 [ DOI ] [ PubMed ] [ Google Scholar ]

- 197. Sachdeva G, Kalyanasundaram K, Krishnan J, Chakravarthy VS. 2010. Bistable dynamics of cardiac cell models coupled by dynamic gap junctions linked to cardiac memory. Biol. Cybern
102:109–21 [ DOI ] [ PubMed ] [ Google Scholar ]

- 198. Gallaher J, Bier M, van Heukelom JS. 2010. First order phase transition and hysteresis in a cell’s maintenance of the membrane potential—an essential role for the inward potassium rectifiers. BioSystems
101:149–55 [ DOI ] [ PubMed ] [ Google Scholar ]

- 199. Zhang W, Kone BC. 2002.NF-κB inhibits transcription of the H + -K + -ATPase α (2)-subunit gene: role of histone deacetylases. Am. J. Physiol. Ren. Physiol
283:F904–11 [ DOI ] [ PubMed ] [ Google Scholar ]

- 200. Jouhou H, Yamamoto K, Homma A, Hara M, Kaneko A, Yamada M. 2007. Depolarization of isolated horizontal cells of fish acidifies their immediate surrounding by activating V-ATPase. J. Physiol
585:401–12 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 201. Kauffman SA. 1993. The Origins of Order: Self-Organization and Selection in Evolution. New York: Oxford Univ. Press. 709 pp. [ Google Scholar ]

- 202. Levin M, Palmer AR. 2007. Left-right patterning from the inside out: widespread evidence for intracellular control. BioEssays
29:271–87 [ DOI ] [ PubMed ] [ Google Scholar ]

- 203. Ouwerkerk R, Jacobs MA, Macura KJ, Wolff AC, Stearns V, et al. 
2007. Elevated tissue sodium concentration in malignant breast lesions detected with non-invasive 23 Na MRI. Breast Cancer Res. Treat
106:151–60 [ DOI ] [ PubMed ] [ Google Scholar ]

- 204. Spray DC, Harris AL, Bennett MV. 1981. Gap junctional conductance is a simple and sensitive function of intracellular pH. Science
211:712–15 [ DOI ] [ PubMed ] [ Google Scholar ]

- 205. Bennekou P, Barksmann TL,Jensen LR, Kristensen BI, Christophersen P. 2004. Voltage activation and hysteresis of the non-selective voltage-dependent channel in the intact human red cell. Bioelectrochemistry
62:181–85 [ DOI ] [ PubMed ] [ Google Scholar ]

- 206. Turner CH, Robling AG, Duncan RL, Burr DB. 2002. Do bone cells behave like a neuronal network?
Calcif. Tissue Int
70:435–42 [ DOI ] [ PubMed ] [ Google Scholar ]

- 207. Krishnan J, Sachdeva G, Chakravarthy VS, Radhakrishnan S. 2008. Interpreting voltage-sensitivity of gap junctions as a mechanism of cardiac memory. Math. Biosci
212:132–48 [ DOI ] [ PubMed ] [ Google Scholar ]

- 208. Stern CD. 1987. Control of epithelial polarity and induction in the early chick embryo. In Mesenchymal-Epithelial Interactions in Neural Development, ed. Wolff JR, Sievers J, Berry M, pp. 91–100. Berlin: Springer-Verlag [ Google Scholar ]

- 209. Stern CD. 1991. The subembryonic fluid of the egg of the domestic fowl and its relationship to the early development of the embryo. In Avian Incubation, ed. Tullett SG, pp. 81–90. London: Butterworths [ Google Scholar ]

- 210. Stern C, MacKenzie D. 1983. Sodium transport and the control of epiblast polarity in the early chick embryo. J. Embryol. Exp. Morphol
77:73–98 [ PubMed ] [ Google Scholar ]

- 211. Oviedo NJ, Morokuma J, Walentek P, Kema IP, Gu MB, et al. 
2010. Long-range neural and gap junction protein-mediated cues control polarity during planarian regeneration. Dev. Biol
339:188–99 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 212. Miesenbock G, DeAngelis DA, Rothman JE. 1998. Visualizing secretion and synaptic transmission with pH-sensitive green fluorescent proteins. Nature
394:192–95 [ DOI ] [ PubMed ] [ Google Scholar ]

- 213. Hudson AE, Prinz AA. 2010. Conductance ratios and cellular identity. PLoS Comput. Biol
6:e1000838. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 214. Fischbarg J, Diecke FP. 2005. A mathematical model of electrolyte and fluid transport across corneal endothelium. J. Membr. Biol
203:41–56 [ DOI ] [ PubMed ] [ Google Scholar ]

- 215. Schultheis C, Liewald JF, Bamberg E, Nagel G, Gottschalk A. 2011. Optogenetic long-term manipulation of behavior and animal development. PLoS ONE
6:e18766. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 216. Arrenberg AB, Stainier DY, Baier H, Huisken J. 2010. Optogenetic control of cardiac function. Science
330:971–74 [ DOI ] [ PubMed ] [ Google Scholar ]

- 217. Wyart C, Del Bene F, Warp E, Scott EK, Trauner D,et al. 
2009. Optogenetic dissection of a behavioural module in the vertebrate spinal cord. Nature
461:407–10 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 218. Lin JY. 2011. A user’s guide to channelrhodopsin variants: features, limitations and future developments. Exp. Physiol
96:19–25 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 219. Arrenberg AB, Del Bene F, Baier H. 2009. Optical control of zebrafish behavior with halorhodopsin. Proc. Natl. Acad. Sci. USA
106:17968–73 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 220. Tomita H, Sugano E, Fukazawa Y, Isago H, Sugiyama Y, et al. 
2009. Visual properties of transgenic rats harboring the channelrhodopsin-2 gene regulated by the Thy-1.2 promoter. PLoS ONE
4:e7679. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 221. Grossman N, Poher V, Grubb MS, Kennedy GT, Nikolic K, et al. 
2010. Multi-site optical excitation using ChR2 and micro-LED array. J. Neural Eng
7:16004. [ DOI ] [ PubMed ] [ Google Scholar ]

- 222. Fortin DL, Dunn TW, Kramer RH. 2011. Engineering light-regulated ion channels. Cold Spring Harb. Protoc
2011:579–85 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 223. Fortin DL, Banghart MR, Dunn TW, Borges K, Wagenaar DA, et al. 
2008. Photochemical control of endogenous ion channels and cellular excitability. Nat. Methods
5:331–38 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 224. Bashor CJ, Horwitz AA, Peisajovich SG, Lim WA. 2010. Rewiring cells: synthetic biology as a tool to interrogate the organizational principles of living systems. Annu. Rev. Biophys
39:515–37 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 225. Purnick PE, Weiss R. 2009. The second wave of synthetic biology: from modules to systems. Nat. Rev. Mol. Cell Biol
10:410–22 [ DOI ] [ PubMed ] [ Google Scholar ]

- 226. Szechynska-Hebda M, Kruk J, Gorecka M, Karpinska B, Karpinski S. 2010. Evidence for light wavelength-specific photoelectrophysiological signaling and memory of excess light episodes in Arabidopsis . Plant Cell
22:2201–18 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 227. Davies E
2004. New functions for electrical signals in plants. New Phytologist
161:607–10 [ DOI ] [ PubMed ] [ Google Scholar ]

- 228. Davies JA. 2008. Synthetic morphology: prospects for engineered, self-constructing anatomies. J. Anat
212:707–19 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 229. Perona R, Serrano R. 1988. Increased pH and tumorigenicity of fibroblasts expressing a yeast proton pump. Nature
334:438–40 [ DOI ] [ PubMed ] [ Google Scholar ]

- 230. Minc N, Chang F. 2010. Electrical control of cell polarization in the fission yeast Schizosaccharomyces pombe . Curr. Biol
20:710–16 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 231. Stern C
1982. Experimental reversal of polarity in chick embryo epiblast sheets in vitro. Exp. Cell Res
140:468–71 [ DOI ] [ PubMed ] [ Google Scholar ]

- 232. Woodruff RI. 2005. Calmodulin transit via gap junctions is reduced in the absence of an electric field. J. Insect Physiol
51:843–52 [ DOI ] [ PubMed ] [ Google Scholar ]

- 233. Kurtz I, Schrank AR. 1955. Bioelectrical properties of intact and regenerating earthworms
Eisenia foetida. Physiol. Zool
28:322–30 [ Google Scholar ]

- 234. Uzman JA, Patil S, Uzgare AR, Sater AK. 1998. The role of intracellular alkalinization in the establishment of anterior neural fate in Xenopus . Dev. Biol
193:10–20 [ DOI ] [ PubMed ] [ Google Scholar ]

- 235. Rock JR, Futtner CR, Harfe BD. 2008. The transmembrane protein TMEM16A is required for normal development of the murine trachea. Dev. Biol
321:141–49 [ DOI ] [ PubMed ] [ Google Scholar ]

- 236. Iwashita M, Watanabe M, Ishii M, Chen T, Johnson SL, et al. 
2006. Pigment pattern in jaguar/obelix zebrafish is caused by a Kir7.1 mutation: implications for the regulation of melanosome movement. PLoS Genet. 2:e197. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 237. Teng GQ, Zhao X, Lees-Miller JP, Quinn FR, Li P, et al. 
2008. Homozygous missense N629D hERG (KCNH2) potassium channel mutation causes developmental defects in the right ventricle and its outflow tract and embryonic lethality. Circ. Res
103:1483–91 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 238. Watanabe M, Iwashita M, Ishii M, Kurachi Y, Kawakami A, et al. 
2006. Spot pattern of leopard Danio is caused by mutation in the zebrafish connexin41.8 gene. EMBO Rep. 7:893–97 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 239. Hoptak-Solga AD, Nielsen S, Jain I, Thummel R, Hyde DR, Iovine MK. 2008. Connexin43 ( GJA1 ) is required in the population of dividing cells during fin regeneration. Dev. Biol
317:541–48 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 240. Iovine MK, Higgins EP, Hindes A, Coblitz B, Johnson SL. 2005. Mutations in connexin43 ( GJA1 ) perturb bone growth in zebrafish fins. Dev. Biol
278:208–19 [ DOI ] [ PubMed ] [ Google Scholar ]

- 241. Bendahhou S, Donaldson MR, Plaster NM, Tristani-Firouzi M, Fu YH, Ptacek LJ. 2003. Defective potassium channel Kir2.1 trafficking underlies Andersen-Tawil syndrome. J. Biol. Chem
278:51779–85 [ DOI ] [ PubMed ] [ Google Scholar ]

- 242. Fukumoto T, Blakely R, Levin M. 2005. Serotonin transporter function is an early step in left-right patterning in chick and frog embryos. Dev. Neurosci
27:349–63 [ DOI ] [ PubMed ] [ Google Scholar ]

- 243. Paul SM, Palladino MJ, Beitel GJ. 2007. A pump-independent function of the Na,K-ATPase is required for epithelial junction function and tracheal tube-size control. Development
134:147–55 [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 244. McCaig C, ed. 1996. Nerve Growth and Guidance. London: Portland Press [ Google Scholar ]

## Associated Data

This section collects any data citations, data availability statements, or supplementary materials included in this article.

### Supplementary Materials