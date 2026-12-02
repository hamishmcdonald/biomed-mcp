---
title: "Screening Biophysical Sensors and Neurite Outgrowth Actuators in Human Induced-Pluripotent-Stem-Cell-Derived Neurons"
year: "2022"
doi: "10.20944/preprints202207.0083.v1"
source_format: "markdown"
source_path: "levin_archive\papers\2022PaiScreeningBiophysicalSensorsAndActuatorsThatInfluenceWound.md"
quality: "ok"
quality_reasons: ""
license: "cc-by-4.0"
license_url: "https://creativecommons.org/licenses/by/4.0/"
license_source: "unpaywall"
redistribution: "public_ok"
oa_status: "gold"
---

# Screening Biophysical Sensors and Neurite Outgrowth Actuators in Human Induced-Pluripotent-Stem-Cell-Derived Neurons

Correspondence: michael.levin@tufts.edu

#### Roles

Received 2022 Jul 4; Accepted 2022 Aug 4; Collection date 2022 Aug.

Licensee MDPI, Basel, Switzerland. This article is an open access article distributed under the terms and conditions of the Creative Commons Attribution (CC BY) license ( https://creativecommons.org/licenses/by/4.0/ ).

## Abstract

All living cells maintain a charge distribution across their cell membrane (membrane potential) by carefully controlled ion fluxes. These bioelectric signals regulate cell behavior (such as migration, proliferation, differentiation) as well as higher-level tissue and organ patterning. Thus, voltage gradients represent an important parameter for diagnostics as well as a promising target for therapeutic interventions in birth defects, injury, and cancer. However, despite much progress in cell and molecular biology, little is known about bioelectric states in human stem cells. Here, we present simple methods to simultaneously track ion dynamics, membrane voltage, cell morphology, and cell activity (pH and ROS), using fluorescent reporter dyes in living human neurons derived from induced neural stem cells (hiNSC). We developed and tested functional protocols for manipulating ion fluxes, membrane potential, and cell activity, and tracking neural responses to injury and reinnervation in vitro. Finally, using morphology sensor, we tested and quantified the ability of physiological actuators (neurotransmitters and pH) to manipulate nerve repair and reinnervation. These methods are not specific to a particular cell type and should be broadly applicable to the study of bioelectrical controls across a wide range of combinations of models and endpoints.

## 1. Introduction

Ion fluxes and membrane potential are fundamental aspects of biology and regulate cell behavior and function across species from plants and single cell organisms to vertebrates [ 1 , 2 , 3 , 4 , 5 , 6 , 7 , 8 , 9 , 10 ]. These ion fluxes and membrane potential mechanisms, along with biomechanical forces and canonical genetic–biochemical signals, regulate complex processes such as development, regeneration, wound healing, and disease states such as cancer [ 1 , 10 , 11 , 12 , 13 , 14 , 15 , 16 , 17 , 18 , 19 , 20 , 21 ]. The development of bioelectric interventions for regenerative medicine [ 22 , 23 , 24 ] requires an extensive database of physiological profiles of a wide range of cells, as well as methods for the study of the effects of bioelectric actuation on cell behavior. This especially concerns stem cells such as iPSCs and their derived tissues. However, few data on this are available, especially in human cells. Thus, we sought to develop methods for reading and writing dynamic bioelectric states in cell culture. Here, we report the results of testing a variety of reagents and protocols, resulting in simplified, robust methods for the use of live sensors simultaneously allowing the characterization of cell morphology, ion dynamics, membrane potential, and cell activity such as changes in pH and reactive oxygen species during nerve repair and regeneration over time. We also show the actuation of nerve repair by bioelectric modulators (neurotransmitters and pH).

Wound repair is a highly complex set of events involving precise coordination between homeostasis, inflammation, proliferation, and remodeling [ 25 , 26 ]. Improper repair and healing results in numerous pathologies while perfect repair (no scarring) is seen in fetal tissues and many organisms that show full regeneration [ 26 , 27 , 28 , 29 ]. Thus, understanding wound repair not only holds the promise of remedying ailments such as chronic wounds but also gaining insights for triggering latent regenerative abilities of tissues. Ion fluxes [ 30 , 31 , 32 ] and membrane potential [ 33 , 34 , 35 , 36 , 37 , 38 ] are critical regulators of wound healing and regeneration [ 1 , 20 , 39 , 40 , 41 , 42 , 43 , 44 ]. Nerve regeneration in wounds is also considered important for faster and better (less scaring) [ 45 , 46 , 47 , 48 , 49 , 50 ] wound healing, with neurite outgrowth into the wound often used as a good measure of neuronal regeneration [ 45 , 50 , 51 , 52 , 53 , 54 , 55 , 56 ]. There is also significant evidence for an ion flux and membrane potential mediated effect on the innervation into wounds [ 54 , 57 , 58 , 59 ]. Thus, we sought to develop protocols for testing bioelectric sensors and actuators in injured cultured neural tissues. We report tracking ion fluxes and membrane potential as well as neuronal injury and subsequent neurite repair and outgrowth over time. We also test biophysical actuators (pH and neurotransmitters) for modulating the neurite outgrowth postinjury.

Human induced neural stem cells (hiNSC)-derived neurons have unique advantages over both commercially available transformed neuronal cells (such as PC12 and neuroblastoma) and primary human neural cells. The commercial neural cell lines are transformed, resulting in a lack of complete neuronal functionality and a poor differentiation leading to low predictivity and less reliable results [ 60 , 61 , 62 ]. On the other hand, primary human neural cells involve ethical limitations, require extensive resources and techniques, and are difficult to obtain on a consistent basis [ 63 , 64 ]. In contrast, hiNSC-derived neurons have a function and behavior similar to primary neurons and are easy to culture in large quantities on a consistent manner [ 65 , 66 , 67 , 68 , 69 , 70 ]. Additionally, hiNSC can be driven to represent both central and peripheral neurons making them highly versatile [ 65 , 66 , 70 ]. Hence, in this study we use these hiNSC-derived neurons.

Here, we set up a culture of hiNSC-derived neurons, in which we screen several live biophysical sensors to assess the properties of living neural cells and culture generally falling into three categories: (a) cell morphology, (b) ion fluxes and membrane potential, and (c) cell activity (as indicated by changes in pH and reactive oxygen species levels). We then use some of these sensors to track and quantify neurite outgrowth in these neuronal cultures over time. Finally, we use some actuators (neurotransmitters and changes in pH) to test their effects on neurite outgrowth over time and show that nerve repair and regeneration can be modulated. These protocols and characterization data may facilitate similar approaches in a wide range of models.

## 2. Materials and Methods

### 2.1. Cell Culture

The hiNSC were a generous gift from Dr. David Kaplan, Tufts University and cultured as per the previously established protocol [ 65 ]. Briefly, hiNSC were plated on mouse embryonic fibroblast (MEF) (obtained from ATCC, Manassas, VA, USA) feeder layers that were previously inactivated with mitomycin C (Sigma-Aldrich, St. Louis, MO, USA), in hiNSC media: knockout (KO) Dulbecco’s Modified Eagle’s Medium (DMEM) (Thermo Fisher, Waltham, MA, USA) supplemented with 20% KO xeno-free SR (Thermo Fisher, Waltham, MA, USA), 20 ng/mL recombinant bFGF (Thermo Fisher, Waltham, MA, USA), 1% Glutmax (Thermo Fisher, Waltham, MA, USA), 1% antibiotic-antimycotic (Thermo Fisher, Waltham, MA, USA), and 0.1 mM β-mercaptoethanol (Thermo Fisher, Waltham, MA, USA). Media were changed every 1–3 days. For hiNSC differentiation into neurons, hiNSC growing on inactivated MEF feeder layer were trypsinized (TrypLE Select—Thermo Fisher, Waltham, MA, USA) and resuspended in differentiation media: neurobasal (Thermo Fisher, Waltham, MA, USA) media supplemented with 2% B27 (Thermo Fisher, Waltham, MA, USA), 1% Glutmax, and 1% antibiotic-antimycotic. Using manual pipetting and vortexing, cell clumps and colonies were dissociated into a single cell suspension, passed through a 40–70 µM cell strainer and plated on a cell culture surface coated with poly- d -Lysine (Thermo Fisher, Waltham, MA, USA) and laminin (Thermo Fisher, Waltham, MA, USA) in the differentiation media. Media were changed every 2 days or as needed.

### 2.2. Live Sensor Dyes

All live sensor dye tests were done on hiNSC-derived day 10 neurons grown in 96-well culture plates coated with PDL + laminin. Each experiment was done in triplicates for each condition and the experiment was repeated at least 3 times. Cell morphology dyes: Calcein Green AM (Thermo Fisher, Waltham, MA, USA) (tested 0.5–10 µM, final 0.5 µM), and Calcein Red-Orange AM (Thermo Fisher, Waltham, MA, USA) (final 0.5 µM), NeuO (StemCell Technologies, Vancouver, BC, Canada) (tested 0.1–0.3 µM, final 0.3 µM), were mixed into the culture media, and cells were incubated in the dye for 30 min (Calcein dyes) or 60 min (NeuO) followed by a wash with media followed by fluorescence imaging: Calcein Green AM (ex/em: 494/517 nm), Calcein Red-Orange AM (ex/em: 577/590 nm) and NeuO (ex/em: 470/555 nm). Nuclear dyes: DAPI (Sigma-Aldrich, St. Louis, MO, USA) (tested 0.5–10 µg/mL, final 0.5 µg/mL), Hoechst (Thermo Fisher, Waltham, MA, USA) (tested 0.5–10 µg/mL, final 0.5 µg/mL) were mixed into the culture media and added onto the cells and incubated for 5 min then the dye was removed by 3 washes with media followed by fluorescence imaging: DAPI (ex/em: 358/461 nm) and Hoechst (ex/em: 350/470 nm). Ion flux and membrane voltage dyes: intracellular Na + dye, CoroNa Green AM (Thermo Fisher, Waltham, MA, USA) (tested 0.5–12.5 µM, final 12.5 µM), intracellular K + dye, Asante Potassium Green—APG2 AM (Abcam, Waltham, MA, USA) (tested 1–5 µM, final 5 µM), intracellular Cl − dye MQAE (Thermo Fisher, Waltham, MA, USA) (tested 0.1−10 µM, final-none worked), intracellular Ca 2+ dye Fluo4 AM (Thermo Fisher, Waltham, MA, USA) (tested 1–5 µM, final 5 µM), and membrane potential dye DiBAC (Thermo Fisher, Waltham, MA, USA) (tested 1–12.5 µM, final 5.5 µM) were mixed into the culture media and cells were incubated in the dye for 60 min followed by two washes with media then incubation in regular media or custom Tyrode solutions for 10 min followed by fluorescence imaging: CoroNa Green AM (ex/em: 492/516 nm), APG2 AM (ex/em: 488/546 nm), MQAE (ex/em: 350/460 nm), Fluo4 AM (ex/em: 494/516 nm), and DiBAC (ex/em: 419/516 nm). Cell activity dyes: intracellular reactive oxygen species dye Peroxy Orange 1 (PO1) (R&D Systems, Minneapolis, MN, USA) (tested 1–5 µM, final 5 µM) was mixed with media and cells were incubated in the dye for 60 min. After 30 min into the incubation period, 500 µM H 2 O 2 was added to the media. At the end of the 60 min incubation, the cells were washed twice with media followed by fluorescent imaging (ex/em: 543/565 nm). Intracellular pH dye SNARF-5F AM (Thermo Fisher, Waltham, MA, USA) (tested 5–20 µM, final 5µM) was mixed in media (serum free) and the cells were incubated in the dye for 30 min followed by media washes and an incubation in media with varying pH (6–8) with or without protonophore compound CCCP (Hello-Bio, Princeton, NJ, USA) (5 µM) for 10 min followed by fluorescence imaging (ex: 488–530 nm, em: 580 nm and 640 nm). Due to the ratiometric nature of the dye, the ratio of intensities (640 nm/580 nm) was obtained using Fiji software for the pH analysis. All imaging was done using an EVOS M7000 System (Thermo Fisher, Waltham, MA, USA).

### 2.3. Immunostaining

Briefly, hiNSC were grown in coated 96-well culture plates, fixed in 4% paraformaldehyde, washed 3 times in 1X phosphate-buffered saline (PBS), blocked in PBS with 10% goat serum and 0.1% triton X-100 for 1 h at room temperature (RT), incubated in primary antibody diluted in blocking buffer overnight at 4 °C, the following day rinsed in PBS 4 times and incubated in the corresponding fluorescently conjugated secondary antibody in blocking buffer for 1 h at RT protected from light, and finally we counterstained the nuclei with DAPI or Hoechst for 5 min at RT. Primary antibodies used were rabbit anti-βIII-tubulin (TUJ1) 1:500 (abcam-ab18207), rabbit anti-choline acetyl transferase (ChAT) 1:500 (Thermo Fisher-50-173-3063), rabbit anti-serotonin reuptake transporter (SERT) 1:500 (abcam-ab272912), and rabbit anti-glutamate decarboxylase 67 (GAD67) 1:500 (Thermo Fisher-PA5-21397). The secondary antibody used was goat anti-rabbit Alexa 488 conjugated 1:1000 (Thermo Fisher-A-11070). Imaging was done using an EVOS M7000 System (Thermo Fisher).

### 2.4. Scratch Assay

All scratch assays were done on hiNSC-derived day 10 neurons grown in 96-well culture plates coated with PDL + laminin. Each experiment was done in triplicates for each condition and the whole experiment was repeated at least 3 times. Day 10 neurons were scratch-injured mechanically using a sterile P10 pipette tip, washed with media and incubated in fresh media, media with varying pH, or media with indicated concentrations of acetylcholine, serotonin, or GABA for 48 h followed by washing with fresh media and incubation in fresh media for the rest of the experimental duration. Cells were stained with Calcein AM dye at the mentioned time points and imaged using an EVOS M7000 System (Thermo Fisher).

### 2.5. Neurite Density Quantification

Scratch-injured neural cultures stained with Calcein Red-Orange AM were used. Three random images of each scratch injury were captured from each well of the 96-well plate using Evos microscope software. Each 96-well plate had at least 3 wells for each treatment. The entire experiment was repeated greater than 3 times—independent 96-well plates were seeded from different passages of hiNSC. Using Fiji (formerly ImageJ) software, first, a control group image was adjusted to a color threshold such that the fluorescence in the fine delicate neurite projections could be clearly detected ( Figure S4 ). This exact same color threshold derived from the control image was then applied to all the experimental group images. All images were then binarized ( Figure S4 ). A region of interest (ROI) was selected starting from the scratch edge encompassing the area of the scratch and excluding the scratch edge and neuronal bodies ( Figure S4 ). The ROI position and area was maintained constant through all images of an experiment. The “integrated density” function in Fiji was used to obtain a sum of values of all pixels within the ROI. For the binarized images, the integrated density function yielded a total number of nonzero pixels. The “integrated density/area of ROI” yielded a percentage of ROI covered by neurites (neurite density). Each data point on the graph represents an independent experiment (a 96-well plate with 3 wells per condition and 3 images taken per well).

### 2.6. Statistics

Statistical analyses were performed using GraphPad Prism9. In general, a minimum of three technical replicates (three wells of a 96-well plate) were maintained per condition/treatment. Each 96-well plate constituted one independent experiment. More than three independent experiments (more than three 96-well plates each seeded from different passages of hiNSC) were used for each analysis. Data were analyzed by ANOVA (for more than two groups, with Tukey’s multiple comparison test) or as indicated with each experiment. A p -value less than 0.05 was considered significant. Data are represented as mean ± SD.

## 3. Results and Discussion

### 3.1. Establishing Human Induced Neural Stem Cell (hiNSC)-Derived Neuron Cultures

Here, we build upon our previous characterization of hiNSC-derived neurons [ 65 ]. We began by characterizing hiNSC growth in vitro [ 65 , 66 , 67 , 68 , 69 , 70 ]. hiNSC propagated on inactivated mouse embryonic fibroblasts (MEFs) ( Figure 1 A) were resuspended and plated on poly- d -lysine (PDL)- and laminin-coated wells of 96-well plates with differentiation media ( Figure 1 B–D). Cells were fixed and stained at regular intervals (day 1, 4, 7, 10, 15) for neuron marker TUJ1 (βIII tubulin) and nuclear marker DAPI ( Figure 1 E,F). We observed that the TUJ1 positive neurons (seen as long green neuronal projections) started to appear slowly starting day 4 ( Figure 1 F). By day 10, the majority of cells stained TUJ1-positive ( Figure 1 H) and by day 15, they formed extensive neural networks ( Figure 1 I). These hiNSC-derived neural cells have previously been shown to have spontaneous calcium spiking and spontaneous action potentials [ 65 ] and here, we show a similar spontaneous calcium spiking in these cells ( Movie S1 and Figure S1 ). Hence, we concluded that our cultures reached neuronal state by day 10, and thus used day 10 neuronal cultures for further experimentation. Since these cells can be grown in 96- or 384-well plates, they are amenable for high-throughput screens and assays which can be combined with high-content large-field-of-view image acquisition and analysis [ 71 ] to create a real-time screening protocol.

#### Figure 1.

hiNSC differentiation into neurons over 10 days. ( A ) Inactivated MEFs which serve as feeder substrate for growing hiNSC. ( B ) hiNSC colonies growing on inactivated MEFs. ( C ) Day 1 after seeding hiNSC on tissue culture surface coated with poly- d -lysine (PDL) + laminin. ( D ) Day 10 after seeding hiNSC on PDL + laminin with neuronal outgrowths. Inset shows a magnified image with blue arrowheads indicating neuronal projections. ( E ) Day 1 hiNSC on PDL + laminin stained with DAPI (nucleus) and immunostained with TUJ1 (neuron-specific βIII-tubulin) showing no neurons. ( F ) Day 4 hiNSC on PDL + laminin stained with DAPI and TUJ1 showing beginning of neuronal differentiation. ( G ) Day 7 hiNSC on PDL + laminin stained with DAPI and TUJ1 showing increased progression of neuronal differentiation. ( H ) Day 10 hiNSC on PDL + laminin stained with DAPI and TUJ1 showing large-scale neuronal differentiation into neurons. ( I ) Day 10 hiNSC on PDL + laminin stained with DAPI and TUJ1 showing extensive neural networks. All scale bars, 100 µm.

### 3.2. Live Sensors for Detecting Healthy Neurons and Their Morphology in hiNSC-Derived Neurons

The ability to assess the viability and morphology of live neurons (without affecting neuronal health) is vital in determining their health and changes in morphology under various conditions and detecting neurite outgrowth patterns during processes such as wound healing. Our dye testing results are summarized in Table 1 .

#### Table 1.

List of biophysical dyes and their outcome with hiNSC derived neurons.

We first tested whether nuclear stains could be used while maintaining viable neurons. We tested multiple concentrations of DAPI (0.5–10 µg/mL); however, DAPI-staining heavily favored dead cells at all concentrations, with no live cell staining detectable even at 0.5 µg/mL ( Figure 2 A) and DAPI exposure itself was toxic to the neurons, inducing cell death. At concentrations lower than 0.5 µg/mL, DAPI stained neither dead nor live cell nuclei. We then tested Hoechst nuclear stain (0.5–5 µg/mL) [ 72 , 73 ]. At low concentration (0.5 µg/mL), Hoechst showed a graded staining with live neurons showing lightly stained nuclei and dead cells showing brightly stained nuclei ( Figure 2 B). Although Hoechst was better tolerated by neurons than DAPI, the neuron cultures still showed distress (blebbing, shorter neurites, rounded cell bodies, and loosed attachment). In addition, the dye toxicity may be further amplified by short wavelength phototoxicity which could be avoided by the use of red nuclear stains. Hence, these nuclear stains might be good sensors for counting neurons and nuclear morphology, but they are not well compatible with maintaining live cultures and are best used as endpoint assays.

#### Figure 2.

Screening live morphology dyes on hiNSC-derived neurons. ( A – G ) hiNSC-derived day 10 neurons. ( A ) Stained with 0.5 µg/mL DAPI showing only dead cells nuclei. ( B ) Stained with 0.5 µg/mL Hoechst showing top half (bright blue) dead cells nuclei and bottom half (light blue) live cells nuclei. ( C ) Stained with 0.5 µM Calcein Green AM showing live neurons cell body and neuronal projections. ( D ) Stained with 0.5 µM Calcein Green AM and DAPI with green showing live neuron morphology and blue showing dead cells nuclei. ( E ) Stained with 0.5 µM Calcein Red-Orange AM showing live neurons cell body and neuronal projections. ( F ) Stained with 0.5 µM Calcein Red-Orange AM and Hoechst with red/magenta showing live neuron morphology and blue showing live neuron nuclei. ( G ) Stained with 0.3 µM NeuO showing live neurons cell body and neuronal projections. All scale bars, 100 µm.

To detect live neurons and see their overall morphology, we tested sensor CalceinAM-green (0.5–5 µM). A quantity of 0.5 µM CalceinAM-green was sufficient to label live neurons and beautifully show the overall morphology of neuronal cells ( Figure 2 C). The neurons remained healthy and brightly labeled up to 24 h postexposure ( Figure 2 D). Therefore, we attempted to monitor the neuron morphologies over a 24 h period with time-lapse imaging. However, we found repeated exposure to GFP wavelength (ex: 488 nm, em: 524 nm) caused significant phototoxicity in the neurons. We then attempted to monitor and visualize the neuron morphologies over multiple days by exposing them to CalceinAM-green every 24 h. However, repeated imaging and frequent exposure to CalceinAM-green also induced phototoxicity stress in the neurons under these conditions. Some of the stress could also be due to the frequent media changes and washes required for dye staining.

The frequency of exposure to CalceinAM-green that did not detrimentally affect the neurons was found to be 48 h. Considering the phototoxicity issue, we tested another version with CalceinAM-red-orange and found the red-shifted wavelengths (ex: 540 nm, em: 590 nm) to be better tolerated by the neurons without any significant phototoxicity ( Figure 2 E,F). Lastly, we tried NeuO, which is supposed to selectively label only neurons and indicate their viability and morphology. Among the concentrations tried (0.1–0.3 µM), 0.3 µM NeuO nicely labelled live neurons; however, the majority of the signal was mostly perinuclear and less prominent in neuronal projections, which did not indicate the morphology of the neurons very well ( Figure 2 G). Moreover, we found NeuO not to be selectively labelling neurons and label other non-neural cells such as macrophages ( Figure S2 ).

Overall, we conclude that CalceinAM-red-orange serves well for determining the viability and morphology of neurons and for tracking their morphology over extended times without any detrimental impact on the health of neuronal cultures. NeuO can be used for detecting live neurons (but not their morphology) and where interest is in observing the perinuclear region of neurons.

### 3.3. Live Sensors for Detecting Changes in Intracellular Ion Concentrations and Resting Membrane Potential in hiNSC-Derived Neurons

Given the importance of bioelectrical cell states for cellular behaviors in vitro and in vivo [ 1 , 2 , 3 , 4 , 5 , 6 , 7 , 8 , 9 , 10 , 15 , 16 , 42 , 43 , 74 , 75 , 76 , 77 , 78 , 79 , 80 , 81 , 82 , 83 ], we next focused on testing fluorescent sensors that could report ion and voltage dynamics. We sought protocols that enabled the tracking of parameters such as changes in ion levels and membrane potential in live neurons over spatiotemporal scales in response to stimuli, injury, regeneration, or environmental change, which would not be possible with a canonical static patch clamp and voltage measurements techniques.

We first tested intracellular Na + ion sensor CoroNa-AM (tested at 0.5–12.5 µM and used at 12.5 µM for all experiments). CoroNa-AM enters the cells and exhibits an increase in fluorescence emission intensity upon binding Na + ions. Previously, it has been shown to detect intracellular Na + in neurons within brain slices [ 84 ], and we used an established protocol for modulating extracellular Na + [ 85 ]. A completely defined Tyrode solution was used as a starting extracellular solution with physiological levels of ions (high extracellular Na + —140 mM in comparison to cytosol). In a stepwise manner over five solutions, the Na + ions were gradually replaced with impermeable N -Methyl- d -glucamine (NMDG + ) with K + concentration maintained at physiological levels ( Table S1 ). This allowed us to maintain the osmolarity and electroneutrality to isolate the effect of Na + . Modified Tyrode solutions with Na + concentration of 28 mM, 56 mM, 84 mM, 112 mM, and 140 mM (physiological level) were used as extracellular solutions to test their effect on the CoroNa-AM sensor signal. hiNSC-derived day 10 neurons were stained with CoroNa-AM followed by incubation in the modified Tyrode solutions with varying extracellular Na + ions. We observed a significant (ANOVA, p < 0.0001) dose-dependent increase in CoroNa-AM signal (indicating an increase in intracellular Na + ) in relation to an increase in extracellular Na + ( Figure 3 A). Thus, CoroNa-AM successfully detects intracellular Na + ion changes in live neurons and can be used to study the intracellular Na + ion dynamics of neurons in response to various stimuli, injury, regeneration, and other extracellular environmental changes.

#### Figure 3.

Screening live biophysical dyes showing dynamics of ions, Vmem, pH, and metabolism in hiNSC-derived neurons. ( A – F ) hiNSC-derived day 10 neurons. ( A ) CoroNa AM fluorescent intensity plot showing increase in intracellular Na + ions in response to increasing extracellular Na + ion concentrations. Representative images of CoroNa AM stained cells incubated in 28 mM and 140 mM extracellular Na + ion concentration. ( B ) APG2 AM fluorescent intensity plot showing decrease in intracellular K + ions in response to increasing extracellular K + ion concentrations. Representative images of APG2 AM stained cells incubated in 5.4 mM and 135.4 mM extracellular K + ion concentration. ( C ) Fluo4 AM fluorescent intensity plot showing increased intracellular Ca 2+ ions in response to 200 µM glutamate. Representative images of Fluo4 AM stained cells in control and 200 µM glutamate conditions. ( D ) DiBAC fluorescent intensity plot showing increase in resting membrane voltage of cells in response to changing extracellular ion concentrations. Representative images of DiBAC stained cells in V1 (135 mM K + , and 10 mM Na + ) and V5 (5.4 mM K + , and 140 mM Na + ) extracellular solutions. ( E ) SNARF 5F AM fluorescence ratios (628 nm/593 nm) showing no change in intracellular pH in absence of protonophore CCCP but a significant change in intracellular pH in presence of protonophore CCCP (50 µM) in response to extracellular pH changes. Representative images of SNARF 5F AM at 628 nm and 593 nm for extracellular pH 7. ( F ) Peroxy Orange 1 (PO1) fluorescent intensity plot showing increase in intracellular reactive oxygen species (ROS) in response to hydrogen peroxide treatment. Representative images of PO1 stained cells in control and 500 µM hydrogen peroxide conditions. All data are represented as mean ± S.D. n.s.—not significant, * p < 0.05, ** p < 0.01, *** p < 0.001, **** p < 0.0001. All scale bars, 100 µm.

We next used Asante Potassium Green-2-AM (APG2-AM) (tested at 1–5 µM and used at 5 µM for all experiments) to monitor intracellular K + ion dynamics of the hiNSC-derived neurons. APG2-AM also enters cells and exhibits an increase in fluorescence intensity upon binding K + ions. To study the dynamics of K + ions, we again used modified Tyrode solutions [ 85 ]. Physiologically extracellular K + ions are low (5.4 mM) in comparison to cytosol. Here, over the five solutions, we slowly increased extracellular K + ions with a corresponding decrease in NMDG ( Table S2 ). Here, NMDG was used to substitute for Na + to keep osmolarity constant while solely modulating K + . Modified Tyrode solutions with K + concentrations of 5.4 mM (physiological level), 35.4 mM, 65.4 mM, 100.4 mM, and 135.4 mM were used as extracellular solutions. hiNSC-derived neurons were stained with APG2-AM followed by an incubation in the modified Tyrode solutions with varying extracellular K + ions. As expected, we observed a significant (ANOVA, p < 0.001) dose-dependent decrease in the APG2-AM signal (indicating decreasing intracellular K + ions) in relation to an increase in extracellular K + ( Figure 3 B). Although significant (ANOVA, p < 0.001), the decrease in the APG2-AM signal was not as pronounced as expected. This might be because, although APG2-AM is sensitive to K + ions, recently, it has been shown to also be sensitive to other cations, particularly Na + [ 86 ]. Hence, the intracellular Na + dynamics might still dampen the effect of APG2-AM. A newer APG4-AM sensor has been shown to have a much high sensitivity to K + compared to other cations and might be better for a finer analysis of intracellular K + dynamics. Nonetheless, APG2-AM successfully detects intracellular K + ion changes in live neurons and can thus be used to study intracellular K + ion dynamics in neurons in response to various stimuli, injury, regeneration, and other extracellular environmental changes.

Because anions are an important and highly tractable bioelectric control point [ 87 , 88 ], we next sought to use an MQAE sensor to detect intracellular Cl − ion dynamics within hiNSC-derived neurons. MQAE has been previously used to detect intracellular Cl − ion dynamics in neurons [ 89 , 90 , 91 ]. The MQAE signal intensity is inversely proportional to intracellular Cl − ions. Unfortunately, after trying various concentrations of the MQAE sensor (0.1–10 mM), we were unable to detect any discernable signal above the background in the hiNSC-derived neurons ( Figure S3 ). The majority of studies successfully employing MQAE use a two-photon microscope setup detecting MQAE via fluorescence lifetime imaging (FLIM) [ 89 , 90 , 91 ] as opposed to the conventional fluorescent microscopy used in our setup. Perhaps the use of such a FLIM imaging and analysis might allow the use of MQAE in detecting intracellular Cl − dynamics in hiNSC-derived neurons. A further investigation of the use of MQAE using such a FLIM setup is warranted.

We then tested the Fluo4-AM sensor (tested at 1–5 µM and used at 5 µM for all experiments) to detect intracellular Ca 2+ dynamics in hiNSC-derived neurons. In many cases Ca 2+ dynamics has been used as an indirect account of changes in membrane potential of neurons [ 92 ]. Neurons showed beautiful intracellular Ca 2+ staining as well as baseline spiking dynamics of intracellular Ca 2+ ( Figure 3 C and Movie S1 ). However, we did notice a discernable photoactivation of intracellular Ca 2+ dynamics in neurons while taking movies ( Movie S1 ). This suggests that repeated exposure to the Fluo4-AM excitation wavelength (494 nm) changes the baseline intracellular Ca 2+ dynamics, which should be carefully considered during experimentation. Glutamate is a potent inducer of free intracellular Ca 2+ in neurons [ 93 , 94 ]. Incubating hiNSC-derived neurons in 200 µM glutamate for 10 min resulted in a significant ( t -test, p < 0.01) and sustained increase in Fluo4-AM signal ( Figure 3 C) indicating a significant and sustained increase in intracellular Ca 2+ . Thus, Fluo4-AM successfully detects intracellular Ca 2+ ion changes in live neurons and can thus be used to study intracellular Ca 2+ ion dynamics in neurons in response to various stimuli, injury, regeneration, and other extracellular environmental changes in addition to using it as a surrogate for membrane voltage changes.

Although intracellular Ca 2+ dynamics have been used as an indirect indicator of membrane voltage change [ 92 , 95 , 96 , 97 ], there is not always a direct correlation between the two as Ca 2+ also serves as a secondary messenger for multiple cellular signaling pathways [ 95 , 98 , 99 ], while transduction pathways other than Ca 2+ can operate downstream of voltage change [ 1 ]. Most importantly, while fast-response dyes such as calcium dyes are ideal for characterizing spiking, the slowly changing resting potential states critical for the control of proliferation and differentiation are best visualized with slow-response dyes. Here we use the DiBAC [ 100 , 101 ] voltage reporter dye (tested at 1–12.5 µM and used at 5.5 µM for all experiments) for a direct measurement of the resting membrane potential of hiNSC-derived neurons. As the cells depolarize (increase in resting membrane potential), DiBAC fluorescence increases [ 102 ]. To induce changes in the resting membrane potential of neurons, we again used modified Tyrode solutions for extracellular conditions [ 85 ]. Using five solutions, we gradually increased K + and decreased Na + ( Table S3 ). This strategy has been shown to progressively increase the resting membrane potential of cells [ 85 ]. Using the Goldman–Hodgkin–Katz equation, the membrane potential for the five solutions were calculated (−73.6 mV, −44.2 mV, −30.6 mV, −20.3 mV, and −13 mV). hiNSC-derived neurons were stained with DiBAC followed by incubation in the modified Tyrode solutions for 10 min. As expected, we observed a significant increase in the DiBAC signal (suggesting depolarization) in relation to depolarizing extracellular solutions ( Figure 3 D). Thus, DiBAC successfully detects resting membrane potential changes in live neurons and can be used to study resting potential dynamics of neurons in response to various stimuli, injury, regeneration, and other extracellular environmental changes. Furthermore, the resting membrane potential changes can be visualized in combination with intracellular Ca 2+ .

Thus, overall ion and membrane voltage sensors can be used for monitoring bioelectric parameters in live neurons. These sensors can also be used independently or in combination; for example, the membrane voltage and intracellular Ca 2+ can be monitored simultaneously to tease apart the independent and/or overlapping roles of the two during any event [ 98 ]. In addition, it can be concluded that the modified Tyrode solutions can be used as actuators to bring about a particular change in the bioelectric parameter to investigate the role of specific ions or membrane potential in a cellular phenomenon.

### 3.4. Live Sensors for Detecting Changes in Cellular State Such as pH and Metabolism in hiNSC-Derived Neurons

Intracellular pH is tightly linked to the excitability of neurons due to its effect on ion channels [ 103 , 104 ]. An electrical activity can lead to rapid changes in pH making the mechanisms that regulate pH very important. As a result, intracellular pH is an important determinant of both physiological and pathophysiological conditions of neurons [ 103 , 104 ]. Moreover, environments such as wounds have a very dynamic pH, which in turn might affect intracellular pH [ 105 , 106 , 107 , 108 ]. Hence, monitoring intracellular pH in neurons is important to characterize neuronal health and function. To monitor the intracellular pH of hiNSC-derived neurons, we used the SNARF-5F-AM sensor (tested at 5−20 µM and used at 5 µM for all experiments). SNARF-5F-AM allows the ratiometric measurement of fluorescence at two wavelengths (640 nm/580 nm) allowing the quantitative determination of intracellular pH. hiNSC-derived neurons stained with SNARF-5F-AM showed a nice fluorescent signal at both wavelengths. To test the sensor, we prepared media with three different pH values (pH 6, 7, and 8). After incubating the neurons in media with different pH values for 10 min, we saw a small but significant increase in ratio from pH 6–8 ( Figure 3 E). This observation is particularly interesting because generally, cells are impermeable to protons (H + ) and thus largely shield their intracellular pH from extracellular proton changes. Hence, it appears that the SNARF-5F-AM sensor is sensitive enough to detect even minor changes in intracellular pH. To further test the sensitivity of SNARF-5F-AM, we used a protonophore CCCP (5 µM) along with media ranging in pH between 6 and 8. This would allow the transfer of protons between extracellular and intracellular solutions, thus forcing a change in the intracellular pH of neurons. Under these conditions we observed a large and significant increase in fluorescence ratio from pH 6–8 ( Figure 3 E). Thus, SNARF-5F-AM successfully detects changes in intracellular pH in live neurons and can be used to monitor the intracellular pH of neurons while testing various conditions of stimuli, injury, regeneration, and other environmental changes. Changing extracellular pH can be used as a modality for changing the intracellular pH of neurons albeit to a very small extent.

Neurons are metabolically active cells and reactive oxygen species (ROS) are largely byproducts of cellular metabolism [ 109 , 110 , 111 ]. Baseline levels of ROS are important in neurons for regulating the signaling involved in differentiation, polarization, and synaptic plasticity, while excessive ROS accumulation results in oxidative damage to neurons [ 109 , 110 , 111 ]. Hence, monitoring intracellular ROS in neurons is important to determine neuronal health. To monitor intracellular reactive oxygen species (ROS) in hiNSC-derived neurons, we used a Peroxy Orange 1 (PO1) sensor (tested at 1–5 µM and used at 5 µM for all experiments) [ 112 ]. Once inside the cell, PO1 responds to ROS and emits a fluorescence with an intensity proportional to intracellular ROS. To test the sensor, we used media with 500 µM hydrogen peroxide (H 2 O 2 ). After incubating the neurons in the media with H 2 O 2 for 10 min, we observed a significant increase in PO1 signal ( Figure 3 F). Thus, PO1 successfully detects changes in intracellular ROS in live neurons and can be used to monitor the metabolic health of neurons under various conditions of stimuli, injury, regeneration and other environmental changes.

Overall, the pH and ROS sensors can be used to monitor the cell state in live neurons. These sensors can be used in any combination with the morphology dyes and the bioelectric sensors to monitor neuronal dynamics based on specific experimental variables. Altogether, the panel of morphology, bioelectric, and cell state sensors characterized above serve as powerful tools for monitoring intracellular biophysical dynamics in live neurons.

### 3.5. Establishing Scratch Assay for Neuronal Regeneration and Quantitative Determination of Neurite Outgrowth from Injured Neurons Using hiNSC-Derived Neurons

Wounding involves nerve injury in addition to many other aspects, and neuronal regeneration and neurite outgrowth is an important determinant of proper wound healing [ 45 , 50 , 51 , 52 , 53 , 54 , 113 ]. Scratch injury assays are routinely performed to study injury and subsequent recovery [ 56 ]; thus, we sought to establish methods to characterize bioelectric states during this process. Confluent hiNSC differentiated into neurons over ten days were subjected to mechanical scratching ( Figure 4 A). The scratch location was monitored and imaged till day 11 post-scratch ( Figure 4 A–F). On day 1 post-scratch, sparse small projections were given out into the scratch by neurons lining the scratch ( Figure 4 B). By day 4 post-scratch, we observed that the small projections had grown into small, localized network of neurite outgrowths in the scratch connecting neighboring neurons ( Figure 4 C). By day 8 post-scratch, they had grown into large neurite networks within the scratch with thick neurite fibers traversing across the scratch injury ( Figure 4 D). By day 11 post-scratch, it had grown into an extensive dense network of neurite outgrowth and thick neurite fibers covering the entire scratch injury ( Figure 4 E). The live morphology sensor Calcein Green AM showed that these neurons, neurite networks, and fibers were alive and healthy ( Figure 4 E). Given the technical problems with multiday repeated use of Calcein Green AM as discussed above, we used the well-tolerated Calcein Red-Orange AM over ten days post-scratch to track and quantify neurite outgrowth ( Figure 4 G–I). We observed a marked increase in neurite density within the scratch injury between day 2 and day 10 post-scratch. This scratch injury assay and neurite density quantification was used to test the effect of various actuators/stimuli on neuronal regeneration and recovery postinjury.

#### Figure 4.

Scratch assay for neuronal injury and quantitative determination of neurite outgrowth from injured neurons. ( A ) hiNSC-derived day 10 neurons with a scratch injury. ( B ) Day 1 post-scratch, sparse rudimentary outgrowth by some cells into the scratch are seen (blue arrowheads). ( C ) Day 4 post-scratch shows small, localized network of outgrowths between close neighboring cells within the scratch (blue arrowheads). ( D ) Day 8 post-scratch, large thick neural networks and neural fibers are seen throughout the scratch (blue arrowheads). ( E ) Day 11 post-scratch, the entire scratch is covered with neural network and thick neural bundles can be observed traversing across the scratch (blue arrowheads). ( F ) Calcein Green AM live stain on day 11 post-scratch shows live neurons with extensive neurite outgrowth and nerve fibers throughout the scratch. ( G – H ) Calcein Red-Orange AM live staining of day 2 post-scratch ( G ) and day 10 post-scratch ( H ) for quantifying overall neurite outgrowth. Yellow box indicates the region of interest for measuring neurite outgrowth as intensity density. ( I ) hiNSC-derived neurons show a significant increase in neurite density between day 2 and day 10 post-scratch. All data are represented as mean ± S.D. **** p < 0.0001. All scale bars, 100 µm.

### 3.6. Acetylcholine Has Biphasic Effect on Neurite Outgrowth after Scratch Injury

Neurotransmitter signaling is both a canonical transduction step downstream, and a trigger upstream, of voltage dynamics, not only in neurons but also in non-neural cells [ 114 , 115 , 116 , 117 ]. Much work has gone into serotonergic endpoints in bioelectric signaling [ 118 , 119 , 120 ], but the effects of neurotransmitters on the repair by hiNSC derivatives are largely unknown. Thus, we used our system to examine functional impacts of a number of neurotransmitters, starting with acetylcholine, which is known to affect the central and peripheral nervous system as well as non-neural tissues through its ionotropic (direct influence on membrane voltage) and metabotropic (complex long-term effects) receptors [ 121 , 122 ].

To test the effect of acetylcholine on neurite outgrowths after injury, we first checked if hiNSC-derived neurons had cholinergic neurons. Immunostaining for choline acetyl transferase showed cholinergic neurons distributed evenly throughout the cultures ( Figure 5 A). Neurons were then mechanically injured as mentioned above and left untreated (controls) or treated with three different concentrations of acetylcholine (250 µM, 500 µM, 1 mM) for 2 days. On day 2 post-scratch, the 250 µM and 500 µM acetylcholine-treated scratch injuries were indistinguishable from the controls ( Figure 5 B). However, 1 mM acetylcholine significantly reduced the number of neurite outgrowth and neurite density ( Figure 5 B–D). Contrarily, day 10 post-scratch showed a significant increase (in comparison to the controls) in overall neurite density in the acetylcholine treatment group, which peaked at 500 µM and then fell back a bit at 1 mM ( Figure 5 E–G). Although the increase in neurite density was striking ( Figure 5 F,G), we observed this increase mainly in the number of neurite fibers running parallel to the scratch edge. The neurite outgrowths away from the scratch surface (perpendicular to the scratch) were the same if not reduced in comparison to the controls ( Figure 5 F,G). Thus, acetylcholine seems to show a biphasic effect on neurite outgrowth with a suppression of neurite outgrowth on day 2 post-scratch but an enhanced neurite density by day 10 post-scratch with neurite fibers mainly arranged parallel to the scratch, a sign of impaired nerve repair and regeneration.

#### Figure 5.

Acetylcholine shows biphasic effect on neurite outgrowth in scratch assay. ( A ) hiNSC-derived day 10 mature neuronal culture shows presence of cholinergic neurons (choline acetyl transferase marker). ( B ) Acetylcholine treatment (48 h) shows a significant concentration-dependent decline in scratch neurite density on day 2 post-scratch. ( C , D ) Representative images of Calcein Red-Orange AM stained control neural cultures ( C ) and neural cultures treated with 1 mM acetylcholine ( D ) on day 2 post-scratch showing diminished neurite outgrowths with acetylcholine treatment. ( E ) Acetylcholine treatment (48 h) shows a significant concentration-dependent increase in scratch neurite density on day 10 post-scratch. ( F , G ) Representative images of Calcein Red-Orange AM stained control neural cultures ( F ) and neural cultures treated with 500 µM acetylcholine ( G ) on day 10 post-scratch showing increased neurite outgrowth with acetylcholine treatment. All data are represented as mean ± S.D. ns—not significant, * p < 0.05, ** p < 0.01, **** p < 0.0001. All scale bars, 100 µm.

### 3.7. Serotonin Significantly Enhances Neurite Outgrowth after Scratch Injury

To test the effect of serotonin on neurite outgrowths after injury, we first checked if hiNSC-derived neurons had serotonergic neurons. Immunostaining for serotonin reuptake transporter showed bundles of serotonergic neurons within the cultures ( Figure 6 A). Neurons were then mechanically injured as mentioned above and left untreated (controls) or treated with three different concentrations of serotonin (250 µM, 500 µM, 1 mM) for 2 days. On day 2 post-scratch, the 250 µM serotonin-treated scratch injuries were indistinguishable from controls ( Figure 6 B). However, 500 µM and 1 mM serotonin significantly increased the number of neurite outgrowth and neurite density ( Figure 6 B–D). Analogously, day 10 post-scratch showed a significant dose-dependent increase (in comparison to the controls) in overall neurite density in the serotonin treatment group ( Figure 6 E,G). The increase in neurite outgrowth was very striking ( Figure 6 F,G), with much longer neurite outgrowths (perpendicular to the scratch surface) and very few fibers parallel to the scratch surface. Such extensive neurite outgrowth pattern is known to be conducive to nerve regeneration and wound healing [ 45 , 50 , 51 , 52 , 53 , 54 , 113 , 123 ]. Thus, serotonin exposure significantly enhances neurite outgrowths and serotonin treatment may aid in nerve repair and regeneration postinjury.

#### Figure 6.

Serotonin significantly increases neurite outgrowth in scratch assay. ( A ) hiNSC-derived day 10 neuronal culture shows presence of serotonergic neurons (serotonin reuptake transporter marker). ( B ) Serotonin treatment (48 h) shows a significant concentration-dependent increase in scratch neurite density on day 2 post-scratch. ( C , D ) Representative images of Calcein Red-Orange AM stained control neural cultures ( C ) and neural cultures treated with 1 mM serotonin ( D ) on day 2 post-scratch showing increased neurite outgrowths with serotonin treatment. ( E ) Serotonin treatment (48 h) shows a significant concentration-dependent increase in scratch neurite density on day 10 post-scratch. ( F , G ) Representative images of Calcein Red-Orange AM stained control neural cultures ( F ) and neural cultures treated with 1 mM serotonin ( G ) on day 10 post-scratch showing increased neurite outgrowth with serotonin treatment. All data are represented as mean ± S.D. ns—not significant, ** p < 0.01, *** p < 0.001, **** p < 0.0001. All scale bars, 100 µm.

### 3.8. GABA Has No Effect on Neurite Outgrowth after Scratch

To test the effect of GABA on neurite outgrowths after injury, we first checked if hiNSC-derived neurons had GABAergic neurons. Immunostaining for glutamate decarboxylase showed GABAergic neurons within the cultures ( Figure 7 A). Neurons were then mechanically injured as mentioned above and left untreated (controls) or treated with three different concentrations of GABA (250 µM, 500 µM, 1 mM) for 2 days. Both on day 2 post-scratch and day 10 post-scratch, there was no discernable effect of GABA at any of the concentrations tested ( Figure 7 B–G). The neurite outgrowth density and patterns were indistinguishable from the controls. Thus, although GABAergic neurons are present in culture, targeting them using GABA does not affect the neurite outgrowths and hence nerve repair and regeneration. However, the loss of function (blockade) of native GABA signaling could be a target in future studies.

#### Figure 7.

GABA does not affect neurite outgrowth in scratch assay. ( A ) hiNSC-derived day 10 neuronal culture shows presence of GABAergic neurons (glutamate decarboxylase—GAD67 marker). ( B ) GABA treatment (48 h) shows no significant change in scratch neurite density on day 2 post-scratch. ( C , D ) Representative images of Calcein Red-Orange AM stained control neural cultures ( C ) and neural cultures treated with 1 mM GABA ( D ) on day 2 post-scratch showing no discernable change in neurite outgrowths with GABA treatment. ( E ) GABA treatment (48 h) shows no significant change in scratch neurite density on day 10 post-scratch. ( F , G ) Representative images of Calcein Red-Orange AM stained control neural cultures ( F ) and neural cultures treated with 1 mM GABA ( G ) on day 10 post-scratch showing no discernable change in neurite outgrowth with GABA treatment. All data are represented as mean ± S.D. ns—not significant. All scale bars, 100 µm.

### 3.9. Extracellular pH Change Has Biphasic Effect on Neurite Outgrowth after Scratch Injury

Wound environments in general have elevated pH which is detrimental to wound healing, and acidic pH has been shown to promote wound healing by various means such as altering protease activity, enhancing epithelialization, and angiogenesis [ 105 , 106 , 107 , 108 ]. To test the effect of pH on nerve repair and regeneration, hiNSC-derived neurons were mechanically injured as mentioned above and left untreated (controls) or incubated in regular culture media with pH adjusted to 6, 7, and 8 for 2 days. On day 2 post-scratch, neurons in pH 7 and pH 8 media had scratch injuries indistinguishable from those of the controls (pH 7.4) ( Figure 8 A). However, neurons in acidic pH 6 media showed a significantly higher neurite density ( Figure 8 A–C). However, the increase in neurite outgrowth pattern was mainly in the form of increased fibers parallel to the scratch surface, which is characteristic of impaired nerve repair and regeneration ( Figure 8 C). In contrast, on day 10 post-scratch, neurons exposed to pH 6 media were not different from the controls (pH 7.4); however, neurons exposed to both pH 7 and pH 8 showed a significant decrease in neurite density and outgrowth ( Figure 8 D–F). Thus, overall, it seems that acidic pH is better for neurite outgrowth and an elevated pH impairs nerve repair and regeneration. This is in line with studies [ 105 , 106 , 107 , 108 ] showing that an acidic wound environment promotes better wound healing. Interestingly, the controls at a physiological pH of 7.4 seemed to violate this trend at day 10, which may be due to an absence of pH shock on day 2 (going from pH 7.4 to pH 7.4 as opposed to going from pH 6 to pH 7.4) or a homeostatic sweet spot at a physiological pH of 7.4. Nonetheless, the modulation of pH could be used as a strategy to boost nerve repair and regeneration post-injury.

#### Figure 8.

Extracellular pH change has biphasic effect on neurite outgrowth in scratch assay. ( A ) Extracellular pH change (48 h) shows a significant increase in scratch neurite density at pH 6 but no change at pH 8 on day 2 post-scratch. ( B , C ) Representative images of Calcein Red-Orange AM stained control neural cultures ( B ) and neural cultures with extracellular pH 6 ( C ) on day 2 post-scratch showing increased neurite outgrowths with pH 6. ( D ) Extracellular pH change (48 h) shows a significant decrease in scratch neurite density at both pH 7 and pH 8 but no change in pH 6 on day 10 post-scratch. ( E , F ) Representative images of Calcein Red-Orange AM stained control neural cultures ( E ) and neural cultures treated with extracellular pH 8 ( F ) on day 10 post-scratch showing decreased neurite outgrowth with pH 8. All data are represented as mean ± S.D. ns—not significant, * p < 0.05, ** p < 0.01, *** p < 0.001. All scale bars, 100 µm.

Here, we characterized a number of reagents that allow the dynamic monitoring of cell morphology, membrane voltage, ion levels, and cell activity such as pH and reactive oxygen species, tracked responses to injury and reinnervation, and showed in a quantitative manner the ability of bioelectrical actuators (neurotransmitters and pH) to manipulate nerve repair and regeneration. Although our neurite scratch density measurements were very successful in detecting and quantifying changes in neurite outgrowths, they did not seem to capture the differences in patterns of neurite outgrowth. Hence, additional quantitative measures such as computing the neurite length and direction might have to be added for capturing the changes in the patterns of neurite outgrowths [ 123 , 124 ]. Ultimately, these hiNSC-derived neurons can be cocultured with glia, astrocytes, oligodendrocytes or with muscles, skin cells, etc., [ 65 , 66 ] to further study the bioelectric and neurotransmitter signaling during the complex interactions of these cells under various stimuli and experimental conditions. Future work on the biophysics of cultured stem cells will continue to enrich efforts to decipher the workings of cellular collectives during wound healing, regeneration, and other environmental challenges, with many biomedical applications.

## Acknowledgments

We thank Rakela Colon for general lab assistance, David Kaplan for the generous gift of the hiNSC, and Julia Poirier for assistance with the manuscript.

## Supplementary Materials

The following are available online at https://www.mdpi.com/article/10.3390/cells11162470/s1 , Figure S1: Calcium spiking behavior in hiNSC-derived neurons, Figure S2: NeuO stains non-neural M0 macrophage cells, Figure S3: MQAE live stain fails to label hiNSC derived neurons, Figure S4: Quantitative determination of neurite outgrowth from scratch-injured neurons, Movie S1: hiNSC-derived day 10 neurons stained with Fluo4 AM showing baseline Ca 2+ dynamics in neurons, Table S1: Ionic composition (in mM) of extracellular solutions with changing Na + ion concentration and physiological levels in green, Table S2: Ionic composition (in mM) of extracellular solutions with changing K + ion concentration and physiological levels in green, Table S3: Ionic composition (in mM) of extracellular solutions within changing Na + and K + ion concentration for generating various resting membrane potentials with physiological levels in green.

## Author Contributions

V.P.P. and B.G.C. performed the experiments; V.P.P., B.G.C. and M.L. designed the experiments and interpreted data; V.P.P. and M.L. wrote the manuscript together. All authors have read and agreed to the published version of the manuscript.

## Institutional Review Board Statement

Not applicable.

## Informed Consent Statement

Not applicable.

## Data Availability Statement

All data generated or analyzed during this study are included in this article and its Supplementary Materials and are available from the corresponding author upon request.

## Conflicts of Interest

The authors declare no competing financial interests.

## Funding Statement

We gratefully acknowledge the support of the Allen Discovery Center program through The Paul G. Allen Frontiers Group (12171), and the Defense Advanced Research Projects Agency (DARPA), Army Research Office, under Cooperative Agreement no. W911NF-18-2-0104, and the Department of Interior, Award no. D20AC00003.

## Footnotes

Publisher’s Note: MDPI stays neutral with regard to jurisdictional claims in published maps and institutional affiliations.

## References

- 1. Levin M., Pezzulo G., Finkelstein J.M. Endogenous Bioelectric Signaling Networks: Exploiting Voltage Gradients for Control of Growth and Form. Annu. Rev. Biomed. Eng. 2017;19:353–387. doi: 10.1146/annurev-bioeng-071114-040647. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 2. Nuccitelli R. Endogenous electric fields in embryos during development, regeneration and wound healing. Radiat. Prot. Dosim. 2003;106:375–383. doi: 10.1093/oxfordjournals.rpd.a006375. [ DOI ] [ PubMed ] [ Google Scholar ]

- 3. McCaig C.D., Song B., Rajnicek A.M. Electrical dimensions in cell science. J. Cell Sci. 2009;122:4267–4276. doi: 10.1242/jcs.023564. [ DOI ] [ PubMed ] [ Google Scholar ]

- 4. Humphries J., Xiong L., Liu J., Prindle A., Yuan F., Arjes H.A., Tsimring L., Suel G.M. Species-Independent Attraction to Biofilms through Electrical Signaling. Cell. 2017;168:200–209.e12. doi: 10.1016/j.cell.2016.12.014. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 5. Levin M., Martyniuk C.J. The bioelectric code: An ancient computational medium for dynamic control of growth and form. Biosystems. 2018;164:76–93. doi: 10.1016/j.biosystems.2017.08.009. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 6. Bates E. Ion channels in development and cancer. Annu. Rev. Cell Dev. Biol. 2015;31:231–247. doi: 10.1146/annurev-cellbio-100814-125338. [ DOI ] [ PubMed ] [ Google Scholar ]

- 7. Harris M.P. Bioelectric signaling as a unique regulator of development and regeneration. Development. 2021;148:dev180794. doi: 10.1242/dev.180794. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 8. Zebelo S.A., Matsui K., Ozawa R., Maffei M.E. Plasma membrane potential depolarization and cytosolic calcium flux are early events involved in tomato (Solanum lycopersicon) plant-to-plant communication. Plant Sci. 2012;196:93–100. doi: 10.1016/j.plantsci.2012.08.006. [ DOI ] [ PubMed ] [ Google Scholar ]

- 9. Christmann A., Grill E. Plant biology: Electric defence. Nature. 2013;500:404–405. doi: 10.1038/500404a. [ DOI ] [ PubMed ] [ Google Scholar ]

- 10. Levin M. Bioelectric signaling: Reprogrammable circuits underlying embryogenesis, regeneration, and cancer. Cell. 2021;184:1971–1989. doi: 10.1016/j.cell.2021.02.034. [ DOI ] [ PubMed ] [ Google Scholar ]

- 11. Stanger B.Z. Organ size determination and the limits of regulation. Cell Cycle. 2008;7:318–324. doi: 10.4161/cc.7.3.5348. [ DOI ] [ PubMed ] [ Google Scholar ]

- 12. Thompson D. On Growith and Form. Cambridge University Press; Cambridge, UK: 1942. [ Google Scholar ]

- 13. Harvey K.F., Hariharan I.K. The hippo pathway. Cold Spring Harb. Perspect. Biol. 2012;4:a011288. doi: 10.1101/cshperspect.a011288. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 14. Zhao B., Tumaneng K., Guan K.L. The Hippo pathway in organ size control, tissue regeneration and stem cell self-renewal. Nat. Cell Biol. 2011;13:877–883. doi: 10.1038/ncb2303. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 15. Pai V.P., Lemire J.M., Pare J.F., Lin G., Chen Y., Levin M. Endogenous Gradients of Resting Potential Instructively Pattern Embryonic Neural Tissue via Notch Signaling and Regulation of Proliferation. J. Neurosci. 2015;35:4366–4385. doi: 10.1523/JNEUROSCI.1877-14.2015. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 16. Pai V.P., Aw S., Shomrat T., Lemire J.M., Levin M. Transmembrane voltage potential controls embryonic eye patterning in Xenopus laevis. Development. 2012;139:313–323. doi: 10.1242/dev.073759. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 17. Chu C.W., Masak G., Yang J., Davidson L.A. From biomechanics to mechanobiology: Xenopus provides direct access to the physical principles that shape the embryo. Curr. Opin. Genet. Dev. 2020;63:71–77. doi: 10.1016/j.gde.2020.05.011. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 18. Davidson L.A. Mechanical design in embryos: Mechanical signalling, robustness and developmental defects. Philos. Trans. R. Soc. B Biol. Sci. 2017;372:20150516. doi: 10.1098/rstb.2015.0516. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 19. Boulan L., Leopold P. What determines organ size during development and regeneration? Development. 2021;148:dev196063. doi: 10.1242/dev.196063. [ DOI ] [ PubMed ] [ Google Scholar ]

- 20. McCaig C.D., Rajnicek A.M., Song B., Zhao M. Controlling cell behavior electrically: Current views and future potential. Physiol. Rev. 2005;85:943–978. doi: 10.1152/physrev.00020.2004. [ DOI ] [ PubMed ] [ Google Scholar ]

- 21. Pai V.P., Levin M. HCN2 Channel-induced Rescue of Brain, Eye, Heart, and Gut Teratogenesis Caused by Nicotine, Ethanol, and Aberrant Notch Signaling. Wound Repair Regen. :2022. doi: 10.1111/wrr.13032. [ DOI ] [ PubMed ] [ Google Scholar ]

- 22. Pai V.P., Pietak A., Willocq V., Ye B., Shi N.Q., Levin M. HCN2 Rescues brain defects by enforcing endogenous voltage pre-patterns. Nat. Commun. 2018;9:998. doi: 10.1038/s41467-018-03334-5. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 23. Pai V.P., Cervera J., Mafe S., Willocq V., Lederer E.K., Levin M. HCN2 Channel-Induced Rescue of Brain Teratogenesis via Local and Long-Range Bioelectric Repair. Front. Cell. Neurosci. 2020;14:136. doi: 10.3389/fncel.2020.00136. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 24. Churchill C.D.M., Winter P., Tuszynski J.A., Levin M. EDEn-Electroceutical Design Environment: Ion Channel Tissue Expression Database with Small Molecule Modulators. iScience. 2019;11:42–56. doi: 10.1016/j.isci.2018.12.003. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 25. Guo S., Dipietro L.A. Factors affecting wound healing. J. Dent. Res. 2010;89:219–229. doi: 10.1177/0022034509359125. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 26. Gurtner G.C., Werner S., Barrandon Y., Longaker M.T. Wound repair and regeneration. Nature. 2008;453:314–321. doi: 10.1038/nature07039. [ DOI ] [ PubMed ] [ Google Scholar ]

- 27. Durant F., Whited J.L. Finding Solutions for Fibrosis: Understanding the Innate Mechanisms Used by Super-Regenerator Vertebrates to Combat Scarring. Adv. Sci. 2021;8:e2100407. doi: 10.1002/advs.202100407. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 28. Slater P.G., Palacios M., Larrain J. Xenopus, a Model to Study Wound Healing and Regeneration: Experimental Approaches. Cold Spring Harb. Protoc. 2021;2021:pdb-top100966. doi: 10.1101/pdb.top100966. [ DOI ] [ PubMed ] [ Google Scholar ]

- 29. Kaliya-Perumal A.K., Ingham P.W. Musculoskeletal regeneration: A zebrafish perspective. Biochimie. 2022;196:171–181. doi: 10.1016/j.biochi.2021.10.014. [ DOI ] [ PubMed ] [ Google Scholar ]

- 30. Chifflet S., Hernandez J.A. The Epithelial Sodium Channel and the Processes of Wound Healing. BioMed Res. Int. 2016;2016:5675047. doi: 10.1155/2016/5675047. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 31. Franklin B.M., Voss S.R., Osborn J.L. Ion channel signaling influences cellular proliferation and phagocyte activity during axolotl tail regeneration. Mech. Dev. 2017;146:42–54. doi: 10.1016/j.mod.2017.06.001. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 32. Zhang W., Das P., Kelangi S., Bei M. Potassium channels as potential drug targets for limb wound repair and regeneration. Precis. Clin. Med. 2020;3:22–33. doi: 10.1093/pcmedi/pbz029. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 33. Reid B., Zhao M. The Electrical Response to Injury: Molecular Mechanisms and Wound Healing. Adv. Wound Care. 2014;3:184–201. doi: 10.1089/wound.2013.0442. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 34. Chifflet S., Hernandez J.A., Grasso S. A possible role for membrane depolarization in epithelial wound healing. Am. J. Physiol. Physiol. 2005;288:C1420–C1430. doi: 10.1152/ajpcell.00259.2004. [ DOI ] [ PubMed ] [ Google Scholar ]

- 35. Messerli M.A., Graham D.M. Extracellular electrical fields direct wound healing and regeneration. Biol. Bull. 2011;221:79–92. doi: 10.1086/BBLv221n1p79. [ DOI ] [ PubMed ] [ Google Scholar ]

- 36. Zhao M. Electrical fields in wound healing-An overriding signal that directs cell migration. Semin. Cell Dev. Biol. 2009;20:674–682. doi: 10.1016/j.semcdb.2008.12.009. [ DOI ] [ PubMed ] [ Google Scholar ]

- 37. Sundelacruz S., Li C., Choi Y.J., Levin M., Kaplan D.L. Bioelectric modulation of wound healing in a 3D in vitro model of tissue-engineered bone. Biomaterials. 2013;34:6695–6705. doi: 10.1016/j.biomaterials.2013.05.040. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 38. Zhang W., Bei M. Kcnh2 and Kcnj8 interactively regulate skin wound healing and regeneration. Wound Repair Regen. 2015;23:797–806. doi: 10.1111/wrr.12347. [ DOI ] [ PubMed ] [ Google Scholar ]

- 39. Borgens R.B., Robinson K.R., Vanable J.W., Jr., McGinnis M.E., McCaig C.D. Electric Fields in Vertebrate Repair: Natural and Applied Voltages in Vertebrate Regeneration and Healing. Wiley-Liss; New York, NY, USA: 1989. [ DOI ] [ PubMed ] [ Google Scholar ]

- 40. Pai V.P., Levin M. Bioelectric Control of Stem Cell Function. In: Calegari F., Waskov C., editors. Stem Cells: From Basic Research to Therapy. Volume 1. CRC Press; Boca Raton, FL, USA: 2014. pp. 106–148. [ Google Scholar ]

- 41. Adams D.S., Masi A., Levin M. H+ pump-dependent changes in membrane voltage are an early mechanism necessary and sufficient to induce Xenopus tail regeneration. Development. 2007;134:1323–1335. doi: 10.1242/dev.02812. [ DOI ] [ PubMed ] [ Google Scholar ]

- 42. Tseng A.S., Levin M. Transducing bioelectric signals into epigenetic pathways during tadpole tail regeneration. Anat. Rec. 2012;295:1541–1551. doi: 10.1002/ar.22495. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 43. Perathoner S., Daane J.M., Henrion U., Seebohm G., Higdon C.W., Johnson S.L., Nusslein-Volhard C., Harris M.P. Bioelectric signaling regulates size in zebrafish fins. PLoS Genet. 2014;10:e1004080. doi: 10.1371/journal.pgen.1004080. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 44. Nuccitelli R. A role for endogenous electric fields in wound healing. Curr. Top. Dev. Biol. 2003;58:1–26. doi: 10.1016/s0070-2153(03)58001-2. [ DOI ] [ PubMed ] [ Google Scholar ]

- 45. Singer M. The influence of the nerve in regeneration of the amphibian extremity. Q. Rev. Biol. 1952;27:169–200. doi: 10.1086/398873. [ DOI ] [ PubMed ] [ Google Scholar ]

- 46. Mitogawa K., Makanae A., Satoh A. Hyperinnervation improves Xenopus laevis limb regeneration. Dev. Biol. 2018;433:276–286. doi: 10.1016/j.ydbio.2017.10.007. [ DOI ] [ PubMed ] [ Google Scholar ]

- 47. Nieto-Diaz M., Pita-Thomas D.W., Munoz-Galdeano T., Martinez-Maza C., Navarro-Ruiz R., Reigada D., Yunta M., Caballero-Lopez M.J., Nieto-Sampedro M., Martinez-Maza R. Deer antler innervation and regeneration. Front. Biosci. 2012;17:1389–1401. doi: 10.2741/3993. [ DOI ] [ PubMed ] [ Google Scholar ]

- 48. Filoni S., Velloso C.P., Bernardini S., Cannata S.M. Acquisition of nerve dependence for the formation of a regeneration blastema in amputated hindlimbs of larval Xenopus laevis: The role of limb innervation and that of limb differentiation. J. Exp. Zool. 1995;273:327–341. doi: 10.1002/jez.1402730407. [ DOI ] [ PubMed ] [ Google Scholar ]

- 49. Wislocki G.B., Singer M. The occurrence and function of nerves in the growing antlers of deer. J. Comp. Neurol. 1946;85:1–19. doi: 10.1002/cne.900850102. [ DOI ] [ PubMed ] [ Google Scholar ]

- 50. Kumar A., Brockes J.P. Nerve dependence in tissue, organ, and appendage regeneration. Trends Neurosci. 2012;35:691–699. doi: 10.1016/j.tins.2012.08.003. [ DOI ] [ PubMed ] [ Google Scholar ]

- 51. Ge S., Khachemoune A. The Importance of Cutaneous Innervation in Wound Healing: From Animal Studies to Clinical Applications. Int. J. Low. Extrem Wounds. 2021:15347346211045022. doi: 10.1177/15347346211045022. [ DOI ] [ PubMed ] [ Google Scholar ]

- 52. Knox S.M., Lombaert I.M., Haddox C.L., Abrams S.R., Cotrim A., Wilson A.J., Hoffman M.P. Parasympathetic stimulation improves epithelial organ regeneration. Nat. Commun. 2013;4:1494. doi: 10.1038/ncomms2493. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 53. Ashrafi M., Baguneid M., Bayat A. The Role of Neuromediators and Innervation in Cutaneous Wound Healing. Acta Derm. Venereol. 2016;96:587–594. doi: 10.2340/00015555-2321. [ DOI ] [ PubMed ] [ Google Scholar ]

- 54. Emmerson E. Efficient Healing Takes Some Nerve: Electrical Stimulation Enhances Innervation in Cutaneous Human Wounds. J. Investig. Dermatol. 2017;137:543–545. doi: 10.1016/j.jid.2016.10.018. [ DOI ] [ PubMed ] [ Google Scholar ]

- 55. Carlson B.M. Some principles of regeneration in mammalian systems. Anat. Rec. Part B New Anat. 2005;287:4–13. doi: 10.1002/ar.b.20079. [ DOI ] [ PubMed ] [ Google Scholar ]

- 56. Wu C.L., Chou Y.H., Chang Y.J., Teng N.Y., Hsu H.L., Chen L. Interplay between cell migration and neurite outgrowth determines SH2B1beta-enhanced neurite regeneration of differentiated PC12 cells. PLoS ONE. 2012;7:e34999. doi: 10.1371/journal.pone.0034999. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 57. Cao L., Wei D., Reid B., Zhao S., Pu J., Pan T., Yamoah E., Zhao M. Endogenous electric currents might guide rostral migration of neuroblasts. EMBO Rep. 2013;14:184–190. doi: 10.1038/embor.2012.215. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 58. Jaffe L.F., Poo M.M. Neurites grow faster towards the cathode than the anode in a steady field. J. Exp. Zool. 1979;209:115–128. doi: 10.1002/jez.1402090114. [ DOI ] [ PubMed ] [ Google Scholar ]

- 59. Song B., Zhao M., Forrester J., McCaig C. Nerve regeneration and wound healing are stimulated and directed by an endogenous electrical field in vivo. J. Cell Sci. 2004;117:4681–4690. doi: 10.1242/jcs.01341. [ DOI ] [ PubMed ] [ Google Scholar ]

- 60. Breier J.M., Radio N.M., Mundy W.R., Shafer T.J. Development of a high-throughput screening assay for chemical effects on proliferation and viability of immortalized human neural progenitor cells. Toxicol. Sci. 2008;105:119–133. doi: 10.1093/toxsci/kfn115. [ DOI ] [ PubMed ] [ Google Scholar ]

- 61. Radio N.M., Breier J.M., Shafer T.J., Mundy W.R. Assessment of chemical effects on neurite outgrowth in PC12 cells using high content screening. Toxicol. Sci. 2008;105:106–118. doi: 10.1093/toxsci/kfn114. [ DOI ] [ PubMed ] [ Google Scholar ]

- 62. Young A., Machacek D.W., Dhara S.K., Macleish P.R., Benveniste M., Dodla M.C., Sturkie C.D., Stice S.L. Ion channels and ionotropic receptors in human embryonic stem cell derived neural progenitors. Neuroscience. 2011;192:793–805. doi: 10.1016/j.neuroscience.2011.04.039. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 63. Dragunow M. High-content analysis in neuroscience. Nat. Rev. Neurosci. 2008;9:779–788. doi: 10.1038/nrn2492. [ DOI ] [ PubMed ] [ Google Scholar ]

- 64. Harrill J.A., Robinette B.L., Freudenrich T., Mundy W.R. Use of high content image analyses to detect chemical-mediated effects on neurite sub-populations in primary rat cortical neurons. Neurotoxicology. 2013;34:61–73. doi: 10.1016/j.neuro.2012.10.013. [ DOI ] [ PubMed ] [ Google Scholar ]

- 65. Cairns D.M., Chwalek K., Moore Y.E., Kelley M.R., Abbott R.D., Moss S., Kaplan D.L. Expandable and Rapidly Differentiating Human Induced Neural Stem Cell Lines for Multiple Tissue Engineering Applications. Stem Cell Rep. 2016;7:557–570. doi: 10.1016/j.stemcr.2016.07.017. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 66. Cairns D.M., Giordano J.E., Conte S., Levin M., Kaplan D.L. Ivermectin Promotes Peripheral Nerve Regeneration during Wound Healing. ACS Omega. 2018;3:12392–12402. doi: 10.1021/acsomega.8b01451. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 67. Hu B.Y., Weick J.P., Yu J., Ma L.X., Zhang X.Q., Thomson J.A., Zhang S.C. Neural differentiation of human induced pluripotent stem cells follows developmental principles but with variable potency. Proc. Natl. Acad. Sci. USA. 2010;107:4335–4340. doi: 10.1073/pnas.0910012107. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 68. Chen G., Gulbranson D.R., Hou Z., Bolin J.M., Ruotti V., Probasco M.D., Smuga-Otto K., Howden S.E., Diol N.R., Propson N.E., et al. Chemically defined conditions for human iPSC derivation and culture. Nat. Methods. 2011;8:424–429. doi: 10.1038/nmeth.1593. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 69. Efthymiou A., Shaltouki A., Steiner J.P., Jha B., Heman-Ackah S.M., Swistowski A., Zeng X., Rao M.S., Malik N. Functional screening assays with neurons generated from pluripotent stem cell-derived neural stem cells. J. Biomol. Screen. 2014;19:32–43. doi: 10.1177/1087057113501869. [ DOI ] [ PubMed ] [ Google Scholar ]

- 70. Rosati J., Ferrari D., Altieri F., Tardivo S., Ricciolini C., Fusilli C., Zalfa C., Profico D.C., Pinos F., Bernardini L., et al. Establishment of stable iPS-derived human neural stem cell lines suitable for cell therapies. Cell Death Dis. 2018;9:937. doi: 10.1038/s41419-018-0990-2. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 71. Sirenko O., Hesley J., Rusyn I., Cromwell E.F. High-content high-throughput assays for characterizing the viability and morphology of human iPSC-derived neuronal cultures. Assay Drug Dev. Technol. 2014;12:536–547. doi: 10.1089/adt.2014.592. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 72. Zhang X., Kiechle F.L. Hoechst 33342-induced apoptosis in BC3H-1 myocytes. Ann. Clin. Lab. Sci. 1997;27:260–275. [ PubMed ] [ Google Scholar ]

- 73. Gilbert D.F., Erdmann G., Zhang X., Fritzsche A., Demir K., Jaedicke A., Muehlenberg K., Wanker E.E., Boutros M. A novel multiplex cell viability assay for high-throughput RNAi screening. PLoS ONE. 2011;6:e28338. doi: 10.1371/journal.pone.0028338. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 74. Borodinsky L.N., Belgacem Y.H. Crosstalk among electrical activity, trophic factors and morphogenetic proteins in the regulation of neurotransmitter phenotype specification. J. Chem. Neuroanat. 2016;73:3–8. doi: 10.1016/j.jchemneu.2015.12.001. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 75. Belgacem Y.H., Borodinsky L.N. Inversion of Sonic hedgehog action on its canonical pathway by electrical activity. Proc. Natl. Acad. Sci. USA. 2015;112:4140–4145. doi: 10.1073/pnas.1419690112. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 76. Beane W.S., Morokuma J., Lemire J.M., Levin M. Bioelectric signaling regulates head and organ size during planarian regeneration. Development. 2013;140:313–322. doi: 10.1242/dev.086900. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 77. Pai V.P., Vandenberg L.N., Blackiston D., Levin M. Neurally Derived Tissues in Xenopus laevis Embryos Exhibit a Consistent Bioelectrical Left-Right Asymmetry. Stem Cells Int. 2012;2012:353491. doi: 10.1155/2012/353491. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 78. Pai V.P., Lemire J.M., Chen Y., Lin G., Levin M. Local and long-range endogenous resting potential gradients antagonistically regulate apoptosis and proliferation in the embryonic CNS. Int. J. Dev. Biol. 2015;59:327–340. doi: 10.1387/ijdb.150197ml. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 79. Smith R.S., Kenny C.J., Ganesh V., Jang A., Borges-Monroy R., Partlow J.N., Hill R.S., Shin T., Chen A.Y., Doan R.N., et al. Sodium Channel SCN3A (NaV1.3) Regulation of Human Cerebral Cortical Folding and Oral Motor Development. Neuron. 2018;99:905–913.e907. doi: 10.1016/j.neuron.2018.07.052. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 80. Sequerra E.B., Goyal R., Castro P.A., Levin J.B., Borodinsky L.N. NMDA Receptor Signaling Is Important for Neural Tube Formation and for Preventing Antiepileptic Drug-Induced Neural Tube Defects. J. Neurosci. 2018;38:4762–4773. doi: 10.1523/JNEUROSCI.2634-17.2018. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 81. Aprea J., Calegari F. Bioelectric state and cell cycle control of Mammalian neural stem cells. Stem Cells Int. 2012;2012:816049. doi: 10.1155/2012/816049. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 82. Lange C., Prenninger S., Knuckles P., Taylor V., Levin M., Calegari F. The H(+) vacuolar ATPase maintains neural stem cells in the developing mouse cortex. Stem Cells Dev. 2011;20:843–850. doi: 10.1089/scd.2010.0484. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 83. Ribera A.B. Potassium currents in developing neurons. Ann. N. Y. Acad. Sci. 1999;868:399–405. doi: 10.1111/j.1749-6632.1999.tb11301.x. [ DOI ] [ PubMed ] [ Google Scholar ]

- 84. Meier S.D., Kovalchuk Y., Rose C.R. Properties of the new fluorescent Na+ indicator CoroNa Green: Comparison with SBFI and confocal Na+ imaging. J. Neurosci. Methods. 2006;155:251–259. doi: 10.1016/j.jneumeth.2006.01.009. [ DOI ] [ PubMed ] [ Google Scholar ]

- 85. Bonzanni M., Payne S.L., Adelfio M., Kaplan D.L., Levin M., Oudin M.J. Defined extracellular ionic solutions to study and manipulate the cellular resting membrane potential. Biol. Open. 2020;9:bio048553. doi: 10.1242/bio.048553. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 86. Rana P.S., Gibbons B.A., Vereninov A.A., Yurinskaya V.E., Clements R.J., Model T.A., Model M.A. Calibration and characterization of intracellular Asante Potassium Green probes, APG-2 and APG-4. Anal. Biochem. 2019;567:8–13. doi: 10.1016/j.ab.2018.11.024. [ DOI ] [ PubMed ] [ Google Scholar ]

- 87. Funk R. Ion Gradients in Tissue and Organ Biology. Biol. Syst. 2013;2:1–6. doi: 10.4172/bso.1000105. [ DOI ] [ Google Scholar ]

- 88. Blackiston D., Adams D.S., Lemire J.M., Lobikin M., Levin M. Transmembrane potential of GlyCl-expressing instructor cells induces a neoplastic-like conversion of melanocytes via a serotonergic pathway. Dis. Model. Mech. 2011;4:67–85. doi: 10.1242/dmm.005561. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 89. Engels M., Kalia M., Rahmati S., Petersilie L., Kovermann P., van Putten M., Rose C.R., Meijer H.G.E., Gensch T., Fahlke C. Glial Chloride Homeostasis Under Transient Ischemic Stress. Front. Cell Neurosci. 2021;15:735300. doi: 10.3389/fncel.2021.735300. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 90. Igarashi K., Iwai H., Tanaka K.I., Kuwahara Y., Kitanaka J., Kitanaka N., Kurimasa A., Tomita K., Sato T. Neuroprotective effect of oxytocin on cognitive dysfunction, DNA damage, and intracellular chloride disturbance in young mice after cranial irradiation. Biochem. Biophys. Res. Commun. 2022;612:1–7. doi: 10.1016/j.bbrc.2022.04.099. [ DOI ] [ PubMed ] [ Google Scholar ]

- 91. Janach G.M.S., Bohm M., Dohne N., Kim H.R., Rosario M., Strauss U. Interferon-gamma enhances neocortical synaptic inhibition by promoting membrane association and phosphorylation of GABAA receptors in a protein kinase C-dependent manner. Brain. Behav. Immun. 2022;101:153–164. doi: 10.1016/j.bbi.2022.01.001. [ DOI ] [ PubMed ] [ Google Scholar ]

- 92. Yang W., Yuste R. In vivo imaging of neural activity. Nat. Methods. 2017;14:349–359. doi: 10.1038/nmeth.4230. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 93. Wong R.O. Effects of glutamate and its analogs on intracellular calcium levels in the developing retina. Vis. Neurosci. 1995;12:907–917. doi: 10.1017/S0952523800009469. [ DOI ] [ PubMed ] [ Google Scholar ]

- 94. Rajdev S., Reynolds I.J. Glutamate-induced intracellular calcium changes and neurotoxicity in cortical neurons in vitro: Effect of chemical ischemia. Neuroscience. 1994;62:667–679. doi: 10.1016/0306-4522(94)90468-5. [ DOI ] [ PubMed ] [ Google Scholar ]

- 95. McMillen P., Novak R., Levin M. Toward Decoding Bioelectric Events in Xenopus Embryogenesis: New Methodology for Tracking Interplay Between Calcium and Resting Potentials In Vivo. J. Mol. Biol. 2020;432:605–620. doi: 10.1016/j.jmb.2019.10.029. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 96. Sundelacruz S., Levin M., Kaplan D.L. Role of membrane potential in the regulation of cell proliferation and differentiation. Stem Cell Rev. 2009;5:231–246. doi: 10.1007/s12015-009-9080-2. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 97. Lagache T., Hanson A., Perez-Ortega J.E., Fairhall A., Yuste R. Tracking calcium dynamics from individual neurons in behaving animals. PLoS Comput. Biol. 2021;17:e1009432. doi: 10.1371/journal.pcbi.1009432. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 98. Dolensek J., Stozer A., Skelin Klemen M., Miller E.W., Slak Rupnik M. The relationship between membrane potential and calcium dynamics in glucose-stimulated beta cell syncytium in acute mouse pancreas tissue slices. PLoS ONE. 2013;8:e82374. doi: 10.1371/journal.pone.0082374. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 99. Brodskiy P.A., Zartman J.J. Calcium as a signal integrator in developing epithelial tissues. Phys. Biol. 2018;15:051001. doi: 10.1088/1478-3975/aabb18. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 100. Adams D.S., Levin M. Measuring resting membrane potential using the fluorescent voltage reporters DiBAC4(3) and CC2-DMPE. Cold Spring Harb. Protoc. 2012;2012:459–464. doi: 10.1101/pdb.prot067702. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 101. Oviedo N.J., Nicolas C.L., Adams D.S., Levin M. Live Imaging of Planarian Membrane Potential Using DiBAC4(3) CSH Protoc. 2008;2008:pdb-prot5055. doi: 10.1101/pdb.prot5055. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 102. Yamada A., Gaja N., Ohya S., Muraki K., Narita H., Ohwada T., Imaizumi Y. Usefulness and limitation of DiBAC4(3), a voltage-sensitive fluorescent dye, for the measurement of membrane potentials regulated by recombinant large conductance Ca2 + -activated K+ channels in HEK293 cells. Jpn. J. Pharmacol. 2001;86:342–350. doi: 10.1254/jjp.86.342. [ DOI ] [ PubMed ] [ Google Scholar ]

- 103. Chesler M. Regulation and modulation of pH in the brain. Physiol. Rev. 2003;83:1183–1221. doi: 10.1152/physrev.00010.2003. [ DOI ] [ PubMed ] [ Google Scholar ]

- 104. Ruffin V.A., Salameh A.I., Boron W.F., Parker M.D. Intracellular pH regulation by acid-base transporters in mammalian neurons. Front. Physiol. 2014;5:43. doi: 10.3389/fphys.2014.00043. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 105. Jones E.M., Cochrane C.A., Percival S.L. The Effect of pH on the Extracellular Matrix and Biofilms. Adv. Wound Care. 2015;4:431–439. doi: 10.1089/wound.2014.0538. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 106. Rodgers A., Watret L. The role of pH modulation in wound bed preparation. Diabet. Foot. 2005;8:154. [ Google Scholar ]

- 107. Bennison L.R., Miller C.N., Summers R.J., Minnis A.M.B., Sussman G., McGuiness W. The pH of wounds during healing and infection: A descriptive literature review. Wound Pract. Res. J. Aust. Wound Manag. Assoc. 2017;25:63–69. [ Google Scholar ]

- 108. Percival S.L., McCarty S., Hunt J.A., Woods E.J. The effects of pH on wound healing, biofilms, and antimicrobial efficacy. Wound Repair Regen. 2014;22:174–186. doi: 10.1111/wrr.12125. [ DOI ] [ PubMed ] [ Google Scholar ]

- 109. Biswas K., Alexander K., Francis M.M. Reactive Oxygen Species: Angels and Demons in the Life of a Neuron. NeuroSci. 2022;3:130–145. doi: 10.3390/neurosci3010011. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 110. Massaad C.A., Klann E. Reactive oxygen species in the regulation of synaptic plasticity and memory. Antioxid. Redox Signal. 2011;14:2013–2054. doi: 10.1089/ars.2010.3208. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 111. Beckhauser T.F., Francis-Oliveira J., De Pasquale R. Reactive Oxygen Species: Physiological and Physiopathological Effects on Synaptic Plasticity. J. Exp. Neurosci. 2016;10:23–48. doi: 10.4137/JEN.S39887. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 112. Dickinson B.C., Huynh C., Chang C.J. A palette of fluorescent probes with varying emission colors for imaging hydrogen peroxide signaling in living cells. J. Am. Chem. Soc. 2010;132:5906–5915. doi: 10.1021/ja1014103. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 113. Harsum S., Clarke J.D., Martin P. A reciprocal relationship between cutaneous nerves and repairing skin wounds in the developing chick embryo. Dev. Biol. 2001;238:27–39. doi: 10.1006/dbio.2001.0395. [ DOI ] [ PubMed ] [ Google Scholar ]

- 114. Baig A.M., Rana Z., Tariq S., Lalani S., Ahmad H.R. Traced on the Timeline: Discovery of Acetylcholine and the Components of the Human Cholinergic System in a Primitive Unicellular Eukaryote Acanthamoeba spp. ACS Chem. Neurosci. 2018;9:494–504. doi: 10.1021/acschemneuro.7b00254. [ DOI ] [ PubMed ] [ Google Scholar ]

- 115. Ramesh S.A., Tyerman S.D., Gilliham M., Xu B. γ-Aminobutyric gamma-Aminobutyric acid (GABA) signalling in plants. Cell Mol. Life Sci. 2017;74:1577–1603. doi: 10.1007/s00018-016-2415-7. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 116. Erdo S.L., Wolff J.R. gamma-Aminobutyric acid outside the mammalian brain. J. Neurochem. 1990;54:363–372. doi: 10.1111/j.1471-4159.1990.tb01882.x. [ DOI ] [ PubMed ] [ Google Scholar ]

- 117. Soltani N., Qiu H., Aleksic M., Glinka Y., Zhao F., Liu R., Li Y., Zhang N., Chakrabarti R., Ng T., et al. GABA exerts protective and regenerative effects on islet beta cells and reverses diabetes. Proc. Natl. Acad. Sci. USA. 2011;108:11692–11697. doi: 10.1073/pnas.1102715108. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 118. Tuszynski J., Tilli T.M., Levin M. Ion Channel and Neurotransmitter Modulators as Electroceutical Approaches to the Control of Cancer. Curr. Pharm. Des. 2017;23:4827–4841. doi: 10.2174/1381612823666170530105837. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 119. Blackiston D.J., Vien K., Levin M. Serotonergic stimulation induces nerve growth and promotes visual learning via posterior eye grafts in a vertebrate model of induced sensory plasticity. NPJ Regen. Med. 2017;2:8. doi: 10.1038/s41536-017-0012-5. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 120. Fukumoto T., Kema I.P., Levin M. Serotonin signaling is a very early step in patterning of the left-right axis in chick and frog embryos. Curr. Biol. 2005;15:794–803. doi: 10.1016/j.cub.2005.03.044. [ DOI ] [ PubMed ] [ Google Scholar ]

- 121. Halder N., Lal G. Cholinergic System and Its Therapeutic Importance in Inflammation and Autoimmunity. Front. Immunol. 2021;12:660342. doi: 10.3389/fimmu.2021.660342. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 122. Maurer S.V., Williams C.L. The Cholinergic System Modulates Memory and Hippocampal Plasticity via Its Interactions with Non-Neuronal Cells. Front. Immunol. 2017;8:1489. doi: 10.3389/fimmu.2017.01489. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 123. Stupack J., Xiong X.P., Jiang L.L., Zhang T., Zhou L., Campos A., Ranscht B., Mobley W., Pasquale E.B., Xu H., et al. Soluble SORLA Enhances Neurite Outgrowth and Regeneration through Activation of the EGF Receptor/ERK Signaling Axis. J. Neurosci. 2020;40:5908–5921. doi: 10.1523/JNEUROSCI.0723-20.2020. [ DOI ] [ PMC free article ] [ PubMed ] [ Google Scholar ]

- 124. Pool M., Thiemann J., Bar-Or A., Fournier A.E. NeuriteTracer: A novel ImageJ plugin for automated quantification of neurite outgrowth. J. Neurosci. Methods. 2008;168:134–139. doi: 10.1016/j.jneumeth.2007.08.029. [ DOI ] [ PubMed ] [ Google Scholar ]

## Associated Data

This section collects any data citations, data availability statements, or supplementary materials included in this article.

All data generated or analyzed during this study are included in this article and its Supplementary Materials and are available from the corresponding author upon request.
