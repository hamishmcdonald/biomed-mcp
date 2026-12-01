---
title: "Monitoring neuronal activity with voltage-sensitive fluorophores"
year: "2020"
doi: "10.1016/bs.mie.2020.04.028"
source_format: "xml"
source_path: "levin_archive/papers/2020MollyMonitoringNeuronalActivityWithVoltageSensitiveFluorophores.xml"
quality: "ok"
quality_reasons: ""
---

# Monitoring neuronal activity with voltage-sensitive fluorophores

## Abstract

Voltage imaging in living cells offers the tantalizing possibility of combining the temporal resolution of electrode-based methods with the spatial resolution of imaging techniques. Our lab has been developing voltage-sensitive fluorophores, or VoltageFluors, that respond to changes in cellular and neuronal membrane potential via a photoinduced electron transfer (PeT)-based mechanism. This unique mechanism enables both the fast response kinetics and high sensitivity required to record action potentials in single trials, across multiple cells without the need for stimuli-triggered averaging.

In this chapter, we present a methodology for imaging membrane potential dynamics from dozens of neurons simultaneously in vitro. Using simple, commercially available cameras, illumination sources, and microscope optics in combination with the far-red synthetic voltage-sensitive fluorophore BeRST-1 (Berkeley Red Sensor of Transmembrane potential) provides a readily applied method for monitoring neuronal activity in cultured neurons. We discuss different types of voltage-sensitive dyes, considerations for selecting imaging modalities, and outline procedures for the culture of rat hippocampal neurons and performing voltage imaging experiments with these samples. Finally, we provide an example of how changes to the metabolic input to cultured hippocampal neurons can alter their activity profile.

## Introduction

Action potentials are the basis of neural signaling. These rapid changes in membrane potential underlie the vast array of computations, perceptions, and outputs of the human brain. Disruption to the coordinated firing of neurons within the brain has profound detrimental effects on human health. For example, epilepsy is characterized by excessive rhythmic activity of susceptible neuronal populations and can result in hyperexcitability and excitotoxic death in affected neural circuits ({{cite key="R9" doi="10.3389/fnmol.2016.00112" pmid="27847463" text="Kawamura et al., 2016"}}). In order to prevent such outcomes, neuronal activity is highly regulated by circuit-based feedback mechanisms, intracellular signaling pathways, and the overall metabolic state of the cell. To obtain deeper insight into neuronal activity and its regulation, it is required to monitor activity while simultaneously perturbing these relevant regulatory systems.

To this end, many techniques have been developed to record action potentials in a high throughput manner. Multi-electrode arrays (MEA), for example, record the activity of large populations of neurons via extracellular electrodes with excellent temporal resolution ({{cite key="R17" text="Pine et al., 2006"}}). However, this technique lacks spatial resolution. It records the local field potential and local spike activity but gives little information about which specific neuron exhibited which electrical activity. Calcium imaging, on the other hand, can be used to record from large numbers of neurons simultaneously with both genetic and spatial specificity ({{cite key="R5" doi="10.1038/nature12354" pmid="23868258" text="Chen et al., 2013"}}; {{cite key="R20" doi="10.1038/nature08540" pmid="19829373" text="Scanziani et al., 2009"}}; {{cite key="R22" doi="10.7554/eLife.14472" pmid="27300105" text="Sofroniew et al., 2016"}}). However, calcium imaging measures a secondary response to action potentials, which is an order of magnitude slower than the electrical signal and is liable to confounds such as calcium release from internal stores. An attractive alternative to these two approaches is voltage imaging, which combines the spatial resolution of an imaging technique with the temporal resolution and direct measurement of electrode recordings.

In this chapter, we will discuss the use of voltage-sensitive fluorophores for directly imaging voltage changes in neurons in vitro. We provide an overview of voltage-sensing approaches and introduce our method of monitoring voltage changes via indicators that we propose operate via a photoinduced electron transfer (PeT) method (Fig. 1A). We then discuss considerations for performing voltage imaging, including methods of detection and choice of filter sets.

To illustrate the PeT voltage-sensitive dye imaging technique, we will explore the effect of the cellular metabolic state on neuronal firing rate. Recent studies have shown that switching the fuel source from glucose to ketone body β-hydroxybutyrate (βHB) causes a dramatic decrease in neuronal activity, which is mediated by the opening of K-ATP channel ({{cite key="R14" doi="10.1523/jneurosci.0132-07.2007" pmid="17409226" text="Ma et al., 2007"}}; {{cite key="R19" doi="10.1126/science.aaa1299" pmid="25792327" text="Sada et al., 2015"}}). The K-ATP channel conducts a large potassium selective current, and its open probability is gated by the absence of adenosine triphosphate (ATP). This leads ultimately to a decrease in neuronal activity during times of starvation ({{cite key="R18" doi="10.1080/09687680110047373" pmid="11463204" text="Roeper, 2001"}}). Using β-hydroxybutyrate as a model for pharmacological perturbations of neuronal activity, we will describe how to use voltage-sensitive dyes to monitor neuronal activity and its perturbations from a mechanistic perspective.

## Voltage imaging with voltage-sensitive fluorophores

Voltage imaging emerged as a method with the discovery of voltage-sensitive dyes. Synthetic voltage indicators have traditionally been divided into two classes: electrochromic (fast) voltage-sensitive dyes, and Nernstian (slow) voltage-sensitive dyes. Electrochromic dyes show sub-millisecond temporal resolution but exhibit extremely small signal amplitudes. Slow voltage-sensitive dyes, on the other hand, have a greater fractional fluorescence change per millivolt but exhibit slow dynamics, as well as capacitive loading. For a more comprehensive review of voltage-sensitive dyes, we direct readers to previous reviews on the subject ({{cite key="R4" doi="10.1007/978-3-319-17641-3_1" pmid="26238047" text="Braubach et al., 2015"}}; {{cite key="R15" doi="10.1073/pnas.1120694109" pmid="22308458" text="Miller et al., 2012"}}).

Our group has initiated a program to develop synthetic voltage-sensitive indicators that can provide large changes in fluorescence in response to membrane potential changes while maintaining the rapid response kinetics needed to monitor action potentials in a single trial ({{cite key="R13" doi="10.1021/acs.accounts.9b00514" pmid="31834772" text="Liu et al., 2020"}}). We hypothesize that PeT-based voltage-sensitive fluorophores utilize a photoinduced electron transfer mechanism to sense the potential difference across the membrane (Fig. 1A). At rest, PeT holds the fluorophore in a quenched state, but upon depolarization, the rate of electron transfer is diminished, and the fluorophore becomes unquenched and bright. This results in an increased fluorescence in response to neuronal activity (Fig. 1A). Ultimately, PeT-based voltage-sensitive dyes are a noninvasive and readily applicable method for monitoring neuronal activity in vitro. A number of voltage-sensitive fluorophores, or VoltageFluors, are available in a range of wavelengths spanning most of the visible spectrum (Fig. 1B).

Despite the recent emergence of a variety of genetically encoded and genetically-encoded/small molecule hybrid voltage indicators ({{cite key="R1" doi="10.1126/science.aav6416" pmid="31371562" text="Abdelfattah et al., 2019"}}; {{cite key="R12" doi="10.1038/nn.4359" pmid="27571193" text="Lin et al., 2016"}}), voltage-sensitive dyes remain one of the most commonly used methods for in vitro studies of neuronal activity. This is in part because they do not require genetic transfection or transduction and thus are readily applicable to any culture of interest—especially those model systems without a well-developed complement of genetic tools ({{cite key="R23" doi="10.7554/eLife.29839" pmid="28944754" text="Tomina et al., 2017"}}). Because the PeT-based VoltageFluor-style indicators developed in our lab maintain rapid response kinetics and high signal to noise ratios, they are a powerful method for monitoring neuronal activity in vitro.

## Challenges and pitfalls often encountered in voltage imaging

2.1Voltage imaging has been a long-standing goal in the neuroscience community, yet has remained difficult to implement compared to techniques such as calcium imaging ({{cite key="R11" doi="10.1021/acs.biochem.7b00490" pmid="28745864" text="Kulkarni et al., 2017"}}). This is in part due to the complex challenges of acquiring, detecting and processing voltage imaging data. This section will directly address the challenges often encountered when using this technique and demonstrate how to resolve them in functional imaging studies.

## Detector selection and sampling rates

2.2A critical challenge in the application of voltage imaging is obtaining sufficient temporal resolution to detect action potentials while simultaneously collecting enough photons to resolve signals from noise ({{cite key="R21" doi="10.1152/physiol.00036.2006" pmid="17289930" text="Sjulson et al., 2007"}}). This balancing act depends on the type of experiments in question, but some overarching principles can be useful for determining the optimal sampling rate. According to Nyquist sampling theory, to accurately detect events within a signal, one must sample at a rate two times faster than the fastest event ({{cite key="R6" doi="10.1109/JBHI.2014.2327194" pmid="24879647" text="Craven et al., 2015"}}; {{cite key="R21" doi="10.1152/physiol.00036.2006" pmid="17289930" text="Sjulson et al., 2007"}}). This would require a 1–2kHz sampling rate to reliably detect action potentials with their characteristic 1–2ms duration.

For the protocols described here, we are concerned with detecting spikes across multiple neurons. A sampling rate of 500Hz represents a reasonable compromise between spike detection and photon collection. Under-sampling at 500Hz increases photon integration time and improves the spike detection by enhancing the signal-to-noise ratio (SNR), thus permitting high fidelity action potential detection. Although under-sampling is acceptable for spike detection, the data shows mild aliasing, which can result in variations in spike height. For this reason, if the aim is to collect data concerning spike amplitude, waveform characteristics, or rise and decay kinetics, higher sampling rates may be required.

To achieve the high sampling rates required by voltage imaging, we find it most convenient to utilize standard wide-field epifluorescence microscopy with LED illumination. Although functional imaging methods like Ca2+ imaging often rely on confocal or two-photon (2P) microscopy, for voltage imaging, these raster scanning microscopies cannot achieve fast frame rates. Due to these limitations, the current standard for imaging of voltage transients is wide-field epifluorescence coupled with a cooled fast EMCCD or CMOS camera. This allows for rapid acquisition of data with commercially available components, although new methods are improving the frame rates that can be obtained using 2P illumination ({{cite key="R10" doi="10.1038/s41592-019-0493-9" pmid="31363222" text="Kazemipour et al., 2019"}}; {{cite key="R24" doi="10.1038/s41592-020-0762-7" pmid="32123392" text="Wu et al., 2020"}}).

## Maintenance of cell health prevents unwanted erosion of SNR

2.3Voltage imaging is a highly photon-limited imaging modality. A number of factors influence the scarcity of photons for voltage imaging ({{cite key="R11" doi="10.1021/acs.biochem.7b00490" pmid="28745864" text="Kulkarni et al., 2017"}}). First, the event kinetics of action potentials are at least an order of magnitude faster than transient increases in cytosolic Ca2+. Second, for voltage imaging, only dye that is properly localized to the cellular membrane actually reports voltage changes. As a result, compared to cytosolic Ca2+ indicators, there is a small pool of voltage indicators that can contribute to the voltage-sensitive fluorescence response. This restriction requires that the fractional change in fluorescence and brightness of each molecule be very large in comparison to a cytosolic indicator, whose bulk concentration can overcome a smaller fractional change. Any dye molecule not localized to the extracellular surface will erode the SNR by increasing the background of the sample. PeT-based voltage indicators localize to the plasma membrane of healthy cells. In contrast, unhealthy and dying cells take up PeT voltage-sensitive dyes, resulting in cytosolic labeling, dramatically increasing the background. For this reason, controlling cell health and integrity throughout an experiment is crucial. To maintain cellular health and prevent dye internalization, we keep neuron cultures at 37°C and 5% CO2 until immediately before imaging. This preserves the integrity of the cells and allows for extended imaging of neuronal activity. Heated and oxygenated stage inserts may also improve cell health, but we have not found them necessary for experimental success. We next turn our attention to the neuron cultures.

## Primary hippocampal cell culture

We have optimized a cell culture protocol for primary hippocampal neuron preparation, which both minimizes variability when performed in a stereotyped manner and maintains the sample under metabolically relevant conditions. To this end, we used BrainPhys as our culture media for these experiments. BrainPhys mimics physiologically relevant glucose levels found in the brain: 2.5mM glucose as opposed to the 10–25mM glucose found in most neuronal media ({{cite key="R3" doi="10.1073/pnas.1504393112" pmid="25870293" text="Bardy et al., 2015"}}). It should be noted, however, that if your experiment does not depend on the metabolic state of the cell, you can also use Neurobasal media with little effect on neuronal health or activity.

Finally, controlling for variation is of utmost importance to reduce variability in cell health. Small variations in cell density and dissection quality can affect the basal activity rates of the cultured neurons. As a result, we have found it useful to have one or two members of our lab perform the dissections and culturing for all of our experiments to reduce individual variation between preps. When this protocol is performed in a very standardized manner, it will permit stable, reproducible recordings over multiple preparations.

## Materials

3.1μm sterile filter, 50 mL (VWR 82027-592)

Cell culture plates 24 wells (VWR 62406-183)

mm round German glass coverslips (VWR 100499-634)

Glass petri dishes (VWR 75845-542)

Synergy Water Purification System (Millipore Sigma Synergy W-R)

General purpose heating and drying oven (Fisher Scientific 15-103-0503)

Incubator (ThermoFisher Scientific Heracell VIOS 160i)

Dissection microscope (Olympus SZ40 Stereo Zoom)

Tissue culture hood (Baker SterilGARD e3)

Forceps, Dumont #5 for rat dissection, fine tips (Fine Science Tools 11251-20)

Scissors, curved, for rat dissection (VWR 25608-225).

Dissecting Scissors, Sharp Tip, 6 1/2″ (VWR 82027-592)

Positive action tweezers, Style 5 (Electron Microscopy Services 72706-01)

mL centrifuge tubes, Corning (VWR 21008-725)

mL centrifuge tubes, Corning (VWR 21008-673)

Aspirator pipettes 2mL, Falcon (VWR 53106-450)

Serological pipettes, 1mL (VWR 29443-041)

Pipets, serological, 5mL (VWR 29443-045)

Pipets, serological, 10mL (VWR 29443-047)

Pasteur pipets (FisherScientific 13-678-20C)

Hemocytometer (VWR 15170-089).

## Reagents

3.2Hydrochloric acid (CAS; 7647-01-0)

Ethanol (CAS: 64-17-5)

Sodium Borate Buffer (PB, see recipe in Section 7)

Poly-d-Lysine (Sigma-Aldrich P7280—5mg)

Culture media MEM++++ (see recipe in Section 7)

Brain Phys media (see recipe in Section 7)

Calcium/Magnesium Free Hanks Balanced Salt Solution with Phenol

Red (HBSS, Invitrogen 14170-16)

Dulbecco’s phosphate buffered saline (DPBS, Gibco 14200-075)

Timed pregnant Sprague Dawley rat (Charles River Laboratories)

Trypsin, 2.5%, for neuron dissection (Invitrogen 15090-046)

## Optional

3.2.1Neurobasal media++ (see recipe in Section 7).

## Protocol for primary culture

3.3weeks prior to dissection, acid wash 12mm coverslips to prepare and sterilize the plating surface.
Place 12mm coverslips in a clean glass petri dish and cover with a solution of 1M HCl. Shake at 90 RPM for 3–5h at room temperature.All wash steps throughout the protocol are performed at room temperature.Remove the acid solution and replace it with 100% ethanol shaking at 100 RPM overnight. Wash two more times for a total of three overnight washes.Remove the final ethanol wash and replace it with double distilled water. Wash a total of three times overnight at 100 RPM.Remove the water and place the dish into a glassware oven (150°C) for 2–5h or until completely dry. Once these cool, you can store them at room temperature and use them as needed.To maintain sterility, we have found it best to leave the cleaned coverslips in the petri dish with the lid sealed with parafilm or taped shut to prevent accidental contamination.

day prior to tissue collection, make a fresh 1:10 dilution of PDL (stock: 1mg/mL in PB) in sterile DPBS.

Final concentration is 0.1mg/mL PDL.

Using sterile forceps, place acid-washed coverslips into the tissue culture plate and cover each coverslip with the PDL solution incubating them overnight at 37°C in a culture incubator.

For a 24 well plate containing 12mm coverslips, we use 250μL per well to ensure even coating of the glass.

On the day of the prep, aspirate the PDL. Wash two times with sterile double distilled water and two times with sterile DPBS.

Add half of the plating volume (400μL per 24 well) of MEM++++ to each well and allow the plate to equilibrate to the CO2 in the incubator.

For 24 well plates 12mm coverslips we plate in a total volume of 750μL per well, adding 400μL for equilibration and 350μL for plating cells.

Euthanize a timed pregnant female Sprague Dawley rat at E17–19 in accordance with IACUC approved protocols.

Make a caudal to rostral cut along the ventral side of the abdomen, remove the embryonic sac and subsequently, the embryos. Decapitate the embryos using sterile technique and place the heads in ice-cold HBSS.

Puncture through the most rostral portion of the cranium with fine forceps. In a rostral to caudal fashion, remove skin and skull cutting along the longitudinal fissure using forceps or scissors. Pull away the remaining skull and meninges using fine forceps, being careful not to puncture or damage the brain as you extract it. Bisecting the brain along the longitudinal fissure, expose the hippocampi on either side and dissect them away using fine forceps. Place them into fresh ice-cold HBSS. Discard all carcasses, blood, and tissue as medical waste in accordance with regulations.

For more details see Fig. 2 and {{cite key="R2" doi="10.1002/0471140856.tx1203s04" pmid="23045032" text="Audesirk et al., 2000"}}.

Transfer the hippocampi to 1mL of 2.5% trypsin and incubate for 15min at 37°C.

Remove the trypsin and wash hippocampi three times in fresh HBSS, being careful each time not to aspirate the tissue. Finally, replace the media with 1mL of MEM++++.

Triturate three times with increasingly smaller flame polished sterile glass pipettes until the solution appears homogenous and then add 2mL of MEM++++.

Measure cell density using a hemocytometer and plate neurons onto the equilibrated dish at the appropriate density.

,000 cells per 12mm coverslip in a 24 well plate is a good density for most functional imaging experiments.

At 1 day in vitro (DIV), change half of the plating media to Brain Phys++ media and at 7 DIV, add 500μL of Brain Phys++ media to the cells.

## Functional voltage imaging of cultured neurons

We have established a functional imaging protocol that allows recording of action potentials and subsequent calculation of firing frequency in dissociated hippocampal cultures under varying conditions. First, select healthy cultures aged 14–16 DIV, this is done to ensure that the neurons will fire action potentials, have developed fully functioning synapses, and have integrated into circuits. Cells are then loaded for 30min with 500nM Berkeley Red Sensor of Transmembrane potential (BeRST1), a far-red PeT voltage-sensitive dye that is excited at 658nm and emits at 683nm. Due to the photon starved nature of voltage imaging, it is important to select filters and dichroic mirrors which permit the on-peak excitation and collection of fluorescent signals. Near-optimal filter sets and dichroics are shown in (Fig. 2A); filter sets optimized for Cy5 are usually fairly close to optimal for BeRST imaging. This technique is amenable for use with any of the PeT-based VoltageFluors ({{cite key="R7" doi="10.1021/jacs.9b12265" pmid="31829585" text="Deal et al., 2020"}}; {{cite key="R15" doi="10.1073/pnas.1120694109" pmid="22308458" text="Miller et al., 2012"}}; {{cite key="R16" doi="10.1021/jacs.9b01261" pmid="30978010" text="Ortiz et al., 2019"}}), but BeRST 1 was selected for its photostability and robust SNR ({{cite key="R8" doi="10.1021/jacs.5b06644" pmid="26237573" text="Huang et al., 2015"}}).

The cells are then transferred to the microscope, and a field of view (FOV) containing healthy cells (Fig. 2B and C) is selected via differential interference microscopy (DIC) or brightfield imaging. In order to assess cell health, we suggest looking for four different characteristics: an even dispersion of cells lacking neurosphere formation (Fig. 2D), a lack of blebbing on the plasma membrane (Fig. 2E), a distinct nucleus in large diameter cells (Fig. 2F), and lack of dye internalization (Fig. 2G). These are outlined visually in Fig. 2B–G. Once having selected a region of interest for imaging, focus the sample under fluorescent light and begin recording. Two 10s recordings are taken per field of view and 4 fields are taken per sample to allow for detection of unhealthy cells and outlier data points. Overall, recording should take less than 20min per sample, permitting rapid data acquisition and preventing the deterioration of cell health by minimizing exposure to light and ambient temperature. The protocol below outlines (1) software and hardware configuration for fast, functional imaging, (2) functional imaging protocol for single perturbations and (3) functional imaging protocols for repeat measures in both pretreatment and rescue experiments.

## Materials

4.1mL centrifuge tubes, Corning (VWR 21008-725)

Aspirator pipettes 2mL, Falcon (VWR 53106-450)

μm Sterile filter, 50mL (VWR 82027-592) 50mL falcon tubes

Incubator (ThermoFisher Scientific Heracell VIOS 160i)

Fine Forceps #5 (Fine Science Tools 11251-20)

Eppendorf tubes (Fisher Scientific 14222155)

Imaging Chamber (Warner RC-26 or VWR 25382-348)

Inverted or upright epifluorescence microscope (AxioExaminer Z-1 Zeiss)

× Objective

Filter set compatible with BeRST1 spectrum

LED or Epifluorescence lamp

Dichroic compatible with filter sets for BeRST1

Fast sCMOS or EMCCD camera (Orca Flash 4.0 v2, Hamamatsu)

Software to control image capture (we have used both MicroManger and Slidebook)

## Optional

4.1.1Gridded coverslip.

## Reagents

4.2BeRST dye (250μM in DMSO, available from the corresponding author upon request)

Metabolic Saline Solution (MSS, see recipe in Section 7)

Day 14–16 DIV dissociated cultures

## Optional

4.2.1If cultures are maintained in Neurobasal, we suggest using HBSS as an imaging solution to maintain similar levels of glucose between culture conditions and imaging conditions.

Calcium/Magnesium Free Hanks Balanced Salt Solution without Phenol Red (HBSS, Invitrogen 14170-16).

## Detector configuration

4.3See that the computer has been recently restarted and has plenty of space on the hard drive. This will ensure that the rate of data acquisition will not be slowed down by storage constraints.

Tip: If the acquisition rate decreases throughout a recording, hard drive space is often the issue. We have found it optimal to have two times as much space on the hard drive as the data to be collected.

Select an imaging field of view (FOV) that is centered at the chip read-out point for your camera. The largest FOV on the Orca Flash 4.0-v2 (Hamamatsu) is 2048 × 400 pixels.

Determine the minimum binning permitted while maintaining fidelity and speed of FOV acquisition.

We have found that 4 × 4 binning resulting in a 512 × 100 pixel FOV is optimal for the Orca Flash 4.0, but you will need to determine the binning value empirically for each different detector by referring to the metadata frame rate and number of frames.

Finally, if possible, stream data acquisition directly to the disk, this protects against dropped frames or slowing as your data size increases.

Once the acquisition has been fully optimized, acquire two 10s test videos and verify via frame rate and number of frames that the detector accurately tracks at 500Hz. The optimization of your imaging FOV should only need to be performed once and can be reused for future experiments.

## Functional imaging and data acquisition

4.4At 14–16 DIV cells are ready to perform functional imaging.

Warm the imaging solutions to 37°C prior to beginning the experiment to prevent temperature shock to the cells.

Take 1μL of 250μM BeRST1 solution and dilute it to 500nM in 499μL of MSS solution containing pharmacological agent or vehicle control. Mix thoroughly.

Gently, aspirate the media from one well and replace it with the dye solution. Return the culture plate immediately to the incubator and incubate for 30min.

Depending on the drug/perturbation time course, this incubation period may vary. However, around 20min provides good membrane staining of neurons. Longer incubation times are fine.

Remove the culture from the incubator. Using fine forceps, move the coverslip to the imaging chamber and immediately cover with 1mL of the warm vehicle or experimental imaging solution. Make sure the cells are completely covered.

Transfer the cells to the microscope and scan for a healthy region of cells using DIC or brightfield microscopy under the 20× objective. Please refer to Fig. 2 for examples of healthy and unhealthy cells.

Obtain a DIC image of the selected imaging FOV using the optimized FOV size, location and binning previously determined in Section 4.3 steps 2 and 3, above. This will be used to generate cellular ROIs in the analysis.

This image must be taken at the exact same spatial resolution and imaging FOV size as the voltage imaging recordings.

Focus your cells in low-intensity red light before data acquisition. This will be slightly different from the DIC images focus point. Confirm cell health by noting the dye location. In healthy cells, the dye will localize to the extracellular surface creating a halo while unhealthy cells will show internalized dye in the cytosol. Please refer to Fig. 2 for examples of dye internalization.

Switch to a higher intensity and record two 10s videos at 500Hz.

This process can be repeated across multiple, separate fields on the same coverslip (we typically collect 4). Be sure to move each time to a new area to prevent over exposure of the cells to light. If the cells have been overexposed, the firing frequency will decrease from one video to the next across all cells.

Repeat steps 1–9 for the remaining coverslips under your perturbation and control conditions.

When the acquisition is complete, export all of your data as .tiff files for analysis.

Organize the data into separate folders for each FOV containing the DIC image and voltage recording videos. This will expedite the analysis process significantly.

## Analysis and interpretation of functional imaging data

## Materials

5.1Computer

External hard drive

Image analysis software (for example, MATLAB or ImageJ)

## Analysis pipeline

5.2Import voltage imaging data into an image analysis software system (ImageJ, for example). Custom imaging routines specifically designed for extracting voltage imaging data are available upon request from the authors.

Using the DIC image as a guide, create regions of interest (ROIs) over the cells of interest.

Plot the fluorescence gray values in these ROIs vs. time (see Fig. 3D).

To determine the firing frequency, count the number of spikes within the recording window (in this example, 10s).

## Representation and interpretation of data

5.3Voltage imaging data can provide a snapshot of the activity with a neuronal culture. In particular, the enhanced temporal resolution of voltage imaging with BeRST allows interrogation of changes in firing frequency—difficult or impossible to do with traditional Ca2+ imaging. Spike frequencies can be represented in a multitude of ways which can offer unique perspectives on the spiking activity under perturbed and unperturbed conditions. For example, in neurons treated with βHB, we see an overall decrease in the average firing rate compared to neurons maintained in glucose solution (Fig. 4A). Examining the activity data as a cumulative frequency plot reveals that the greatest changes in firing frequency take place in cells with relatively lower intrinsic firing rates (<2Hz or so), suggesting that the effects of βHB may be primarily isolated to excitatory, rather than inhibitory, neuronal subtypes (Fig. 4B).

## Summary

In this chapter, we outlined a protocol for the use of Berkeley Red Sensor of Transmembrane potential (BeRST 1) in cultured neurons isolated from the hippocampus. The use of BeRST 1—and Voltage-sensitive Fluorophores, or VoltageFluors, more generally—enables rapid assessment of neuronal activity using readily available, commercial cameras, illumination sources, and microscope optics. We envision that BeRST 1 and related indicators will be of use in a number of applications, and we hope this chapter provides a starting point for others to perform voltage imaging measurements in their own laboratories.

## Solutions

Use sterile double distilled water in all recipes and protocol steps.

## Culture media (MEM++++)

mL B27 (Invitrogen 17504-044)

mL GlutaMAX (Invitrogen 35050-061)

mL fetal bovine serum (VWR 89510-186)

mL 1M dextrose (FischerScientific D16-500; sterile filtered)

mL Media, MEM, for rat dissection (Invitrogen 11090-081)

Combine all components, sterile filter, and aliquot into 50mL tubes.

Store at 4°C for up to 6 months

## Brain Phys media (BP+)

mL NeuroCult SM1 (Stem Cell 05711)

mL GlutaMAX (Invitrogen 35050-061)

mL Media, BrainPhys (Stem Cell 05790)

Combine all components, sterile filter, and aliquot into 50mL tubes.

Store at 4°C for up to 6 months

## Neurobasal media (NB++)

mL B27 (Invitrogen 17504-044)

mL GlutaMAX (Invitrogen 35050-061)

mL Media, Neurobasal (Invitrogen 21103-049)

Combine all components, sterile filter, and aliquot into 50mL tubes.

Store at 4°C for up to 6 months

## Sodium borate buffer

g boric acid

g sodium tetraborate decahydrate

mL sterile double distilled water

Combine all components, bring the pH to 8.5, and sterile filter. Store at room temperature indefinitely

## Metabolic salt solution

mM sodium chloride.

mM potassium chloride

mM sodium bicarbonate

mM d-glucose

mM calcium chloride

mM magnesium chloride

mM magnesium sulfate

mM potassium phosphate monobasic

mM sodium phosphate dibasic

mOsmols

Combine all materials, bring the pH to 7.3, measure osmolarity, sterile filter and store at 4°C

## Bibliography

- {{cite key="R1" doi="10.1126/science.aav6416" pmid="31371562" text="Abdelfattah et al., 2019"}} Abdelfattah, Kawashima, Singh et al. (2019). Bright and photostable chemigenetic indicators for extended in vivo voltage imaging Science
- {{cite key="R2" doi="10.1002/0471140856.tx1203s04" pmid="23045032" text="Audesirk et al., 2000"}} Audesirk, Audesirk, Ferguson (2000). Culturing rat hippocampal neurons Current Protocols in Toxicology
- {{cite key="R3" doi="10.1073/pnas.1504393112" pmid="25870293" text="Bardy et al., 2015"}} Bardy, van den Hurk, Eames et al. (2015). Neuronal medium that supports basic synaptic functions and activity of human neurons in vitro Proceedings of the National Academy of Sciences of the United States of America
- {{cite key="R4" doi="10.1007/978-3-319-17641-3_1" pmid="26238047" text="Braubach et al., 2015"}} Braubach, Cohen, Choi (2015). Historical overview and general methods of membrane potential imaging Advances in Experimental Medicine and Biology
- {{cite key="R5" doi="10.1038/nature12354" pmid="23868258" text="Chen et al., 2013"}} Chen, Wardill, Sun et al. (2013). Ultrasensitive fluorescent proteins for imaging neuronal activity Nature
- {{cite key="R6" doi="10.1109/JBHI.2014.2327194" pmid="24879647" text="Craven et al., 2015"}} Craven, McGinley, Kilmartin et al. (2015). Compressed sensing for bioelectric signals: A review IEEE Journal of Biomedical and Health Informatics
- {{cite key="R7" doi="10.1021/jacs.9b12265" pmid="31829585" text="Deal et al., 2020"}} Deal, Liu, Al-Abdullatif et al. (2020). Covalently tethered rhodamine voltage reporters for high speed functional imaging in brain tissue Journal of the American Chemical Society
- {{cite key="R8" doi="10.1021/jacs.5b06644" pmid="26237573" text="Huang et al., 2015"}} Huang, Walker, Miller (2015). A photostable silicon rhodamine platform for optical voltage sensing Journal of the American Chemical Society
- {{cite key="R9" doi="10.3389/fnmol.2016.00112" pmid="27847463" text="Kawamura et al., 2016"}} Kawamura, Ruskin, Masino (2016). Metabolic therapy for temporal lobe epilepsy in a dish: Investigating mechanisms of ketogenic diet using electrophysiological recordings in hippocampal slices Frontiers in Molecular Neuroscience
- {{cite key="R10" doi="10.1038/s41592-019-0493-9" pmid="31363222" text="Kazemipour et al., 2019"}} Kazemipour, Novak, Flickinger et al. (2019). Kilohertz frame-rate two-photon tomography Nature Methods
- {{cite key="R11" doi="10.1021/acs.biochem.7b00490" pmid="28745864" text="Kulkarni et al., 2017"}} Kulkarni, Miller (2017). Voltage imaging: Pitfalls and potential Biochemistry
- {{cite key="R12" doi="10.1038/nn.4359" pmid="27571193" text="Lin et al., 2016"}} Lin, Schnitzer (2016). Genetically encoded indicators of neuronal activity Nature Neuroscience
- {{cite key="R13" doi="10.1021/acs.accounts.9b00514" pmid="31834772" text="Liu et al., 2020"}} Liu, Miller (2020). Electrophysiology, unplugged: Imaging membrane potential with fluorescent indicators Accounts of Chemical Research
- {{cite key="R14" doi="10.1523/jneurosci.0132-07.2007" pmid="17409226" text="Ma et al., 2007"}} Ma, Berg, Yellen (2007). Ketogenic diet metabolites reduce firing in central neurons by opening K(ATP) channels The Journal of Neuroscience
- {{cite key="R15" doi="10.1073/pnas.1120694109" pmid="22308458" text="Miller et al., 2012"}} Miller, Lin, Frady et al. (2012). Optically monitoring voltage in neurons by photo-induced electron transfer through molecular wires Proceedings of the National Academy of Sciences of the United States of America
- {{cite key="R16" doi="10.1021/jacs.9b01261" pmid="30978010" text="Ortiz et al., 2019"}} Ortiz, Liu, Naing et al. (2019). Synthesis of sulfonated carbofluoresceins for voltage imaging Journal of the American Chemical Society
- {{cite key="R17" text="Pine et al., 2006"}} Pine, Taketani, Baudry (2006).  Advances in network electrophysiology: Using multi-electrode arrays
- {{cite key="R18" doi="10.1080/09687680110047373" pmid="11463204" text="Roeper et al., 2001"}} Roeper (2001). Molecular physiology of neuronal K-ATP channels Molecular Membrane Biology
- {{cite key="R19" doi="10.1126/science.aaa1299" pmid="25792327" text="Sada et al., 2015"}} Sada, Lee, Katsu et al. (2015). Targeting LDH enzymes with a stiripentol analog to treat epilepsy Science
- {{cite key="R20" doi="10.1038/nature08540" pmid="19829373" text="Scanziani et al., 2009"}} Scanziani, Häusser (2009). Electrophysiology in the age of light Nature
- {{cite key="R21" doi="10.1152/physiol.00036.2006" pmid="17289930" text="Sjulson et al., 2007"}} Sjulson, Miesenböck (2007). Optical recording of action potentials and other discrete physiological events: A perspective from signal detection theory Physiology
- {{cite key="R22" doi="10.7554/eLife.14472" pmid="27300105" text="Sofroniew et al., 2016"}} Sofroniew, Flickinger, King et al. (2016). A large field of view two-photon mesoscope with subcellular resolution for in vivo imaging eLife
- {{cite key="R23" doi="10.7554/eLife.29839" pmid="28944754" text="Tomina et al., 2017"}} Tomina, Wagenaar (2017). A double-sided microscope to realize whole-ganglion imaging of membrane potential in the medicinal leech eLife
- {{cite key="R24" doi="10.1038/s41592-020-0762-7" pmid="32123392" text="Wu et al., 2020"}} Wu, Liang, Chen et al. (2020). Kilohertz two-photon fluorescence microscopy imaging of neural activity in vivo Nature Methods
