---
title: "An Ultrasensitive Genetically Encoded Voltage Indicator Uncovers the Electrical Activity of Non‐Excitable Cells"
year: "2024"
doi: "10.1002/advs.202307938"
source_format: "xml"
source_path: "levin_archive/papers/2024PhilippAnUltrasensitiveGeneticallyEncodedVoltageIndicatorUncoversTh.xml"
quality: "ok"
quality_reasons: ""
---

# An Ultrasensitive Genetically Encoded Voltage Indicator Uncovers the Electrical Activity of Non‐Excitable Cells

## Abstract

Most animal cell types are classified as non‐excitable because they do not generate action potentials observed in excitable cells, such as neurons and muscle cells. Thus, resolving voltage signals in non‐excitable cells demands sensors with exceptionally high voltage sensitivity. In this study, the ultrabright, ultrasensitive, and calibratable genetically encoded voltage sensor rEstus is developed using structure‐guided engineering. rEstus is most sensitive in the resting voltage range of non‐excitable cells and offers a 3.6‐fold improvement in brightness change for fast voltage spikes over its precursor ASAP3. Using rEstus, it is uncovered that the membrane voltage in several non‐excitable cell lines (A375, HEK293T, MCF7) undergoes spontaneous endogenous alterations on a second to millisecond timescale. Correlation analysis of these optically recorded voltage alterations provides a direct, real‐time readout of electrical cell–cell coupling, showing that visually connected A375 and HEK293T cells are also largely electrically connected, while MCF7 cells are only weakly coupled. The presented work provides enhanced tools and methods for non‐invasive voltage imaging in living cells and demonstrates that spontaneous endogenous membrane voltage alterations are not limited to excitable cells but also occur in a variety of non‐excitable cell types.

## Introduction

Electrically excitable animal cells, such as neurons, muscle cells, and certain endocrine cells, are distinguished from non‐excitable cells by their ability to generate action potentials characterized by large excursions of the electrical membrane voltage (*V*
m)—a distinctive feature absent in non‐excitable cells.[
{{cite key="advs7855-bib-0001" doi="10.3389/fphys.2013.00185" pmid="23882223" label="1." text="1."}}, {{cite key="advs7855-bib-0002" doi="10.3389/fphys.2018.01661" pmid="30519193" label="2." text="2."}}
] However, it has been implicated for decades that variations in *V*
m occur during cell‐cycle progression.[
{{cite key="advs7855-bib-0003" doi="10.1016/0014-4827(74)90350-4" pmid="4856272" label="3." text="3."}}
] Moreover, long‐distance *V*
m gradients are reported to play a regulatory role in tissue development and wound healing.[
{{cite key="advs7855-bib-0004" doi="10.1021/acs.jpcb.9b01717" pmid="31003574" label="4." text="4."}}, {{cite key="advs7855-bib-0005" doi="10.1152/ajpcell.00259.2004" pmid="15897322" label="5." text="5."}}
] Ion channels capable of changing *V*
m, such as voltage‐gated K+ channels, are required for the proper activation and migration of immune cells.[
{{cite key="advs7855-bib-0006" doi="10.1093/cvr/cvab133" pmid="33881519" label="6." text="6."}}, {{cite key="advs7855-bib-0007" doi="10.1146/annurev-immunol-032414-112212" pmid="25861976" label="7." text="7."}}
] Furthermore, certain types of voltage‐gated Na+ and K+ channels are strongly upregulated in various types of cancers.[
{{cite key="advs7855-bib-0008" doi="10.1007/s00232-005-0830-z" pmid="16604468" label="8." text="8."}}, {{cite key="advs7855-bib-0009" doi="10.1038/s42003-022-04077-2" pmid="36369329" label="9." text="9."}}, {{cite key="advs7855-bib-0010" doi="10.1038/nrc3635" pmid="24336491" label="10." text="10."}}, {{cite key="advs7855-bib-0011" doi="10.1111/bph.15668" pmid="34411279" label="11." text="11."}}, {{cite key="advs7855-bib-0012" doi="10.1002/jcp.29290" pmid="31612502" label="12." text="12."}}
] Similarly, connexins, which establish direct electrical connections between adjacent cells, are frequently found to be dysregulated in cancer.[
{{cite key="advs7855-bib-0013" doi="10.1038/s41388-019-0741-6" pmid="30814684" label="13." text="13."}}
] Congenital mutations affecting various voltage‐gated ion channels and connexins were reported to lead to severe dysmorphic phenotypes,[
{{cite key="advs7855-bib-0014" doi="10.1016/bs.adgen.2020.03.002" pmid="32560786" label="14." text="14."}}, {{cite key="advs7855-bib-0015" doi="10.1016/j.bbamem.2017.04.024" pmid="28457858" label="15." text="15."}}
] suggesting physiological roles of these ion transport proteins beyond action‐potential‐based signaling. Despite increasing evidence highlighting the significance of electrical signaling in non‐excitable tissues, the underlying molecular and cellular mechanisms are largely elusive.[
{{cite key="advs7855-bib-0016" doi="10.3389/fcell.2022.772230" pmid="35237593" label="16." text="16."}}
] This knowledge gap is partly attributable to the lack of suitable non‐invasive tools capable of accurately measuring subtle changes in *V*
m.[
{{cite key="advs7855-bib-0017" doi="10.1089/bioe.2022.0017" pmid="39350779" label="17." text="17."}}
–
{{cite key="advs7855-bib-0019" doi="10.1089/bioe.2022.0001" pmid="39350772" label="19." text="19."}}
]

Genetically encoded voltage indicators (GEVIs), fluorescent membrane proteins that change their brightness upon *V*
m alteration, have emerged as powerful tools for measuring electrical signaling in excitable cells.[
{{cite key="advs7855-bib-0020" doi="10.1038/nn.3709" pmid="24755780" label="20." text="20."}}, {{cite key="advs7855-bib-0021" doi="10.1038/nmeth.1782" pmid="22120467" label="21." text="21."}}, {{cite key="advs7855-bib-0022" doi="10.1523/JNEUROSCI.3008-14.2015" pmid="25568129" label="22." text="22."}}, {{cite key="advs7855-bib-0023" doi="10.1016/j.cell.2019.11.004" pmid="31835034" label="23." text="23."}}, {{cite key="advs7855-bib-0024" doi="10.1016/j.cell.2022.07.013" pmid="35985322" label="24." text="24."}}, {{cite key="advs7855-bib-0025" doi="10.1126/science.abg0501" pmid="34762487" label="25." text="25."}}, {{cite key="advs7855-bib-0026" doi="10.1016/j.neuron.2012.06.040" pmid="22958819" label="26." text="26."}}
] Among the best performing GEVIs are derivatives of ASAP1 (Accelerated Sensor of Action Potentials 1), which features bright fluorescence and a particularly fast voltage response.[
{{cite key="advs7855-bib-0020" doi="10.1038/nn.3709" pmid="24755780" label="20." text="20."}}
] ASAP1 contains transmembrane segments 1–4 (S1–S4) of the voltage‐sensing domain (VSD) of the *Gallus gallus* voltage‐sensitive phosphatase (VSP), fused to a circularly permuted green fluorescent protein (cpGFP), which was inserted between S3 and S4 of the VSD.[
{{cite key="advs7855-bib-0020" doi="10.1038/nn.3709" pmid="24755780" label="20." text="20."}}
] Positively charged residues (sensing charges) in S4 respond to changes in *V*
m, causing S4 to move inward (down state) at negative voltages or outward (up state) at positive voltages.[
{{cite key="advs7855-bib-0027" doi="10.1038/nsmb1320" pmid="18084307" label="27." text="27."}}, {{cite key="advs7855-bib-0028" doi="10.1073/pnas.2206649119" pmid="36279472" label="28." text="28."}}, {{cite key="advs7855-bib-0029" doi="10.1085/jgp.201812090" pmid="29941430" label="29." text="29."}}, {{cite key="advs7855-bib-0030" doi="10.1085/jgp.201310993" pmid="24127524" label="30." text="30."}}
] This movement leads to a dimming of the coupled cpGFP when *V*
m changes in the positive direction. Several ASAP1 derivatives, such as ASAP3, postASAP, JEDI‐2P, ASAP4b, and ASAP4e have been successfully applied to record neuronal and cardiac electrical signaling in human induced pluripotent stem cells or even in the brains of living mice.[
{{cite key="advs7855-bib-0020" doi="10.1038/nn.3709" pmid="24755780" label="20." text="20."}}, {{cite key="advs7855-bib-0023" doi="10.1016/j.cell.2019.11.004" pmid="31835034" label="23." text="23."}}, {{cite key="advs7855-bib-0024" doi="10.1016/j.cell.2022.07.013" pmid="35985322" label="24." text="24."}}, {{cite key="advs7855-bib-0025" doi="10.1126/science.abg0501" pmid="34762487" label="25." text="25."}}, {{cite key="advs7855-bib-0031" doi="10.7554/eLife.25690" pmid="28749338" label="31." text="31."}}, {{cite key="advs7855-bib-0032" doi="10.1038/s41592-023-01913-z" pmid="37429962" label="32." text="32."}}, {{cite key="advs7855-bib-0033" doi="10.1038/s41592-023-01820-3" pmid="36973547" label="33." text="33."}}
]

Since GEVIs are primarily developed for applications in excitable cells, crucial parameters of available GEVIs are not ideal for use in non‐excitable cell types. Detecting minute changes in *V*
m requires bright GEVIs that generate a large fractional brightness change within the *V*
m range of interest. Because the brightness–voltage relationship of VSD‐based GEVIs in the physiological *V*
m range is sigmoid, the *V*
m resolving power is strongly dependent on *V*
m. In general, a non‐linear response curve is desirable to detect small *V*
m changes because it allows for generating large brightness changes in the *V*
m range of interest.[
{{cite key="advs7855-bib-0034" doi="10.1016/j.bpj.2020.05.019" pmid="32521239" label="34." text="34."}}
] However, an increased steepness restricts the dynamic range to a narrowed *V*
m span. Thus, the location of mid‐potential (*V*
half) of the brightness–voltage relationship, which also defines the sensitivity optimum of the sensor, becomes highly relevant. In addition, measurements of slow changes in *V*
m, for example during the cell cycle, or the quantitative comparison of *V*
m of independent cell populations require calibratable fluorescence signals that are independent of variations in the expression level.[
{{cite key="advs7855-bib-0035" doi="10.1038/s42003-021-02675-0" pmid="34620975" label="35." text="35."}}, {{cite key="advs7855-bib-0036" doi="10.3390/ijms24032435" pmid="36768759" label="36." text="36."}}
] While several attempts by us and others were made to calibrate the signal of GEVIs using methods such as fluorescence lifetime imaging,[
{{cite key="advs7855-bib-0037" doi="10.1016/j.bpj.2015.07.038" pmid="26331249" label="37." text="37."}}
] pump‐probe protocols,[
{{cite key="advs7855-bib-0038" doi="10.1016/j.bpj.2013.11.4493" pmid="24507604" label="38." text="38."}}
] or dual‐color ratiometry,[
{{cite key="advs7855-bib-0035" doi="10.1038/s42003-021-02675-0" pmid="34620975" label="35." text="35."}}
] none of these approaches achieved *V*
m calibration at the single‐cell level.

The aim of this study was to develop a sensor optimized for *V*
m recordings in non‐excitable cells regarding brightness, sensitivity, voltage range, and calibratability while still being fast enough for neurophysiological applications. Here, we present rEstus, a fast, ultrabright, ultrasensitive, and calibratable GEVI based on ASAP3. rEstus has sufficient resolution to unveil endogenous *V*
m fluctuations in non‐excitable cells and enables high‐fidelity detection of fast voltage spikes. The high resolving power of rEstus allows for the non‐invasive evaluation of electrical coupling of cells, exclusively based on the correlation of subtle endogenous *V*
m fluctuations.

## Results

## Design and Characterization of an Ultrabright and Ultrasensitive Voltage Indicator

To derive the molecular brightness from the fluorescence intensity, we fused the red fluorescent protein mKate2 with ASAP3 (**Figure**
**1**A). Because both green (*F*
cpGFP) and red fluorescence signals (*F*
mKate2) scale equally with the number of sensor proteins, the resulting fluorescence ratio (*F*
cpGFP/*F*
mKate2) is directly proportional to the molecular brightness ratio of the two proteins. To quantify the molecular brightness of ASAP3 as a percentage of the molecular brightness of EGFP (%EGFP), for which the absolute molecular brightness has been shown to be identical in cells and in vitro,[
{{cite key="advs7855-bib-0039" doi="10.1016/S0006-3495(02)75380-0" pmid="11751302" label="39." text="39."}}
] we generated an mKate2‐EGFP fusion protein and normalized *F*
cpGFP/*F*
mKate2 to *F*
EGFP/*F*
mKate2 (Figure 1B).

We recorded the brightness–voltage relationship of ASAP3 using fluorescence imaging combined with whole‐cell voltage clamp of transfected HEK293T cells. At very negative voltages, ASAP3 reached a maximum brightness (*B*
max) of 37.5 ± 2.2%EGFP, which decreased by 24.9 ± 1.4%EGFP (Δ*B*
max) at saturating positive voltages (Equation (1), Figure 1C). However, owing to a voltage of half‐maximum brightness change (*V*
half) of −71 ± 3 mV and a shallow voltage dependence (*k*
s) of 42.3 ± 1.1 mV, only about half of the brightness change occurred within the physiological resting *V*
m range between −100 and 0 mV.

The brightness change per voltage increment (|d*B*/d*V*
m|) as a function of *V*
m of VSD‐based GEVIs follows a bell‐shaped curve and is maximal at *V*
half (Equation (2), Figure 1D). For optimal resolution, *V*
half is located in the center of the *V*
m range of interest, which, in the case of mammalian cells, falls between −50 and −25 mV. To shift *V*
half into this target *V*
m range, we reversed the R396Q mutation, which was originally introduced in ASAP1 to shift *V*
half toward negative voltages.[
{{cite key="advs7855-bib-0020" doi="10.1038/nn.3709" pmid="24755780" label="20." text="20."}}
] We found that the Q396R mutation not only shifted *V*
half but also improved *B*
max, Δ*B*
max, and *k*
s (Figure 1C and **Table**
**1**). As a result, the maximum |d*B*/d*V*
m| of ASAP3:Q396R was more than doubled (*p* = 7.8 × 10−6) over ASAP3 (Figure 1D). However, owing to a too strong right‐shift of *V*
half to 10.9 ± 2.1 mV the majority of the overall brightness change occurred outside the physiological resting *V*
m range (Figure 1C). Interestingly, the down state and the up state of ASAP3:Q396R were brighter compared to ASAP3, which suggests additional VSD configurations. The existence of states below the down state and above the up state is supported by a recent study by Shen et al., which reports the presence of additional states (up‐plus and down‐minus) in the VSD of the *Ciona intestinalis* (Ci) VSP.[
{{cite key="advs7855-bib-0028" doi="10.1073/pnas.2206649119" pmid="36279472" label="28." text="28."}}
]

Aiming to maintain the improvements obtained with the Q396R mutation and shift *V*
half into the target *V*
m range, we generated a structural model of ASAP3:Q396R that most closely resembled the up state of the VSD[
{{cite key="advs7855-bib-0028" doi="10.1073/pnas.2206649119" pmid="36279472" label="28." text="28."}}, {{cite key="advs7855-bib-0040" doi="10.3389/fcell.2022.868143" pmid="35784472" label="40." text="40."}}, {{cite key="advs7855-bib-0041" doi="10.1038/nsmb.2768" pmid="24487958" label="41." text="41."}}
] and performed site‐saturation mutagenesis based on mKate2‐ASAP3:Q396R at three residues (T134, N138, and Y141) in transmembrane segment 3 (Figure 1E). These residues are in close proximity to two of the voltage‐sensing charges in S4 and are therefore likely to influence the voltage‐sensor movement.[
{{cite key="advs7855-bib-0028" doi="10.1073/pnas.2206649119" pmid="36279472" label="28." text="28."}}
] For a systematic performance comparison, we recorded the brightness–voltage relationships of all mutants with sufficient membrane expression (Figures S1–S3, Supporting Information and Table 1) and determined the maximum |d*B*/d*V*
m| and *V*
half (Figure 1F). Out of all evaluated mutants we chose N138G for further optimization due to its high maximum |d*B*/d*V*
m| and a *V*
half of −19.1 ± 2.2 mV, which is close to the desired target *V*
m range. We further combined N138G with Y141T, with a *V*
half (−57 ± 3 mV) slightly to the left of the target range. The resulting triple mutant N138G:Y141T:Q396R featured a *V*
half of −42.2 ± 2.0 mV and a maximum |d*B*/d*V*
m| of 0.379 ± 0.010%EGFP mV−1 (Figure 1F).

To further enhance the brightness of the sensor we examined several mutations which have been reported to increase the fluorescence intensity of GFP variants (Figure S4, Supporting Information).[
{{cite key="advs7855-bib-0042" doi="10.1016/j.bbagen.2007.06.005" pmid="17658219" label="42." text="42."}}
] Out of the tested mutants only S318A increased the molecular brightness: in the background of N138G:Y141T:Q396R, mutation S318A enhanced *B*
max from 54.3 ± 1.9 to 77.5 ± 1.7%EGFP (*p* = 8.4 × 10−6, Figure 1F). To unravel how the S318A mutation enhances the brightness of the sensor signal, we recorded brightness–voltage relationships of mKate2‐ASAP3‐N138G:Y141T:Q396R with and without the S318A mutation at varying extracellular pH values (Figure S5, Supporting Information). We found that the S318A mutation caused a left‐shift in the brightness‐pH relationship, shifting the pKa from 7.7 to 7.1. This shift results in increased brightness of the sensor at physiological extracellular pH values (pH 7.4). Because of the extracellular location of the cpGFP moiety of the sensor protein, the remaining pH dependence is not confounding in pH‐buffered extracellular solutions.

Due to its ultrasensitive response, particularly in the physiological resting *V*
m range, we named the N138G:Y141T:S318A:Q396R mutant rEstus (Figure 1F). Compared to ASAP3, the molecular brightness change of rEstus was improved by 3.2‐fold (*p* = 3.3 × 10−8) across the resting *V*
m range and 3.3‐fold (*p* = 1.0 × 10−9) across the whole physiological *V*
m range (Figure 1G). At its sensitivity optimum of −32.0 ± 2.4 mV, which is close to the center of the resting *V*
m range (−50 to 0 mV) of non‐excitable cells,[
{{cite key="advs7855-bib-0002" doi="10.3389/fphys.2018.01661" pmid="30519193" label="2." text="2."}}
] |d*B*/d*V*
m| of rEstus was increased by 4.6‐fold over ASAP3 (Figure 1H).

To evaluate the response kinetics of all generated sensors toward rapid depolarizing stimuli, we combined whole‐cell patch clamp with high‐speed photometry (Figures S6–S8, Supporting Information) and applied step‐depolarization protocols from −80 to 40 mV for 2 and 512 ms (**Figure**
**2**A).[
{{cite key="advs7855-bib-0043" doi="10.1523/ENEURO.0060-20.2020" pmid="32817120" label="43." text="43."}}
] The relative amplitude during a 2‐ms depolarizing pulse (*F*
2 ms/*F*
512 ms) provided a direct measure of the speed. For quantifying the single‐peak performance (Δ*B*
2ms), we scaled the normalized traces with the absolute molecular brightness change for a voltage step going from −80 to 40 mV (Figure 2B). We found that the response kinetics of rEstus (37.0 ± 1.3%) toward depolarizing stimuli was about as fast as those of ASAP3 (39.0 ± 1.1%) (*p* = 0.29, Figure 2A). Strikingly, the single‐peak performance of rEstus (17.0 ± 0.9%EGFP) was improved 3.6‐fold (*p* = 1.1 × 10−5) over ASAP3 (4.7% ± 0.5%EGFP) (Figure 2B). While some of the other mutants, such as N138Q (*F*
2 ms/*F*
512 ms = 47.3 ± 1.0%), exhibited faster response kinetics, rEstus outperformed all other generated GEVIs in terms of single‐peak performance (Figure 2C).

## Absolute V
m Measurement with Single‐Protein Fluorescence Ratiometry

Fusion of mKate2 to a potentiometric GEVI is not only suited to determine the molecular brightness of a sensor molecule but also allows for absolute *V*
m calibration, as we have shown previously.[
{{cite key="advs7855-bib-0035" doi="10.1038/s42003-021-02675-0" pmid="34620975" label="35." text="35."}}
] However, we noticed that the fusion of mKate2 reduced the expression level of the sensor by a factor of 3.1 (Figure S4D, Supporting Information). Some GFP‐based sensors do not require a second fluorescence protein for calibration but rather utilize the equilibrium between the neutral (400 nm excitation peak) and anionic (480 nm excitation peak) form of the GFP‐chromophore to generate a ratiometric signal.[
{{cite key="advs7855-bib-0044" doi="10.1016/j.talanta.2022.123332" pmid="35276500" label="44." text="44."}}
] We found that rEstus can be calibrated using the same approach (**Figure**
**3**A,B) and that the ratio of *F*
cpGFP of rEstus excited at 400 and 480 nm (*F*
480/*F*
400) as a function of *V*
m was remarkably reproducible (Figure 3C and **Table**
**2**).

As a proof of concept, we recorded *F*
480/*F*
400 from HEK293T cells stably expressing rEstus. We treated cells with 1 µm gramicidin, an ionophore that short‐circuits the plasma membrane when integrated.[
{{cite key="advs7855-bib-0035" doi="10.1038/s42003-021-02675-0" pmid="34620975" label="35." text="35."}}
] The difference in *F*
480/*F*
400 between control cells and those treated with gramicidin was readily apparent on a single‐cell level (Figure 3D). The average *F*
480/*F*
400 of untreated cells was 2.3‐fold higher (*p* = 0.7 × 10−3, *n* = 3 culture dishes each) than that of gramicidin‐treated cells, indicating depolarization caused by gramicidin (Figure 3E). Using the parameters from the *F*
480/*F*
400 calibration curve (Table 2), we calculated the corresponding *V*
m for each cell (Figure 3F): for non‐treated HEK293T cells, the average *V*
m was −51.8 ± 1.8 mV, with an inter‐cell variability of 11.9 ± 0.6 mV (standard deviation). Gramicidin not only depolarized the cells to 5.4 ± 0.4 mV (*p* = 0.6 × 10−3) but also reduced the inter‐cell variability to 5.7 ± 0.6 mV (*p* = 1.7 × 10­3), which indicates that at least part of the inter‐cell variability in non‐treated HEK293T cells originates from genuine variability in *V*
m.

## Endogenous Electrical Activity of HEK293T Cells Uncovered with rEstus

The electrical signaling of excitable cells by action potentials with large voltage amplitudes is well established. In contrast, the time course and amplitude of *V*
m variations in non‐excitable cells under live‐cell conditions are largely unknown.[
{{cite key="advs7855-bib-0017" doi="10.1089/bioe.2022.0017" pmid="39350779" label="17." text="17."}}
] To explore the *V*
m dynamics in HEK293T cells we recorded *V*
m using rEstus at 5 Hz (**Figure**
**4**A,B).

Individual HEK293T cells with no visible connection to other cells featured substantial excursions of *V*
m on timescales spanning from milliseconds to seconds (Figure 4B, Videos S1 and S2, Supporting Information). These fluctuations were visible in *F*
480(*t*) but not in *F*
400(*t*) and occurred simultaneously across the entire cell (Videos S1 and S2, Supporting Information), thus excluding the possibility that the signal fluctuations were caused by movement artifacts, such as fluorescent areas (e.g., lamellipodia, filopodia, or intracellular vesicles) moving in and out the region of interest. Moreover, simultaneous *F*
480 imaging and current‐clamp measurements of HEK293T cells in whole‐cell patch‐clamp configuration revealed tight correlation of the electrically recorded *V*
m and *F*
480 fluctuations, and voltage clamp diminishes the *F*
480 fluctuations (Figure S10, Supporting Information). Strikingly, *V*
m fluctuations of cells within a confluent cluster were strongly attenuated. The average size of the *V*
m fluctuations (standard deviation) for individual and confluent cells was 1.89 ± 0.10 mV and 0.46 ± 0.04 mV (*p* = 0.29 × 10−3), the average peak‐to‐peak amplitudes were 12.0 ± 0.9 mV and 2.57 ± 0.20 mV (*p* = 1.4 × 10−3), and the average *V*
m were −47.3 ± 1.0 mV and −42.5 ± 1.8 mV (*p* = 0.067), respectively (*n* = 4 culture dishes each, Figure 4C–F). Thus, while the average *V*
m of single cells and cells within a confluent cluster was similar, *V*
m of individual cells was substantially more volatile. Spectral analysis revealed that *V*
m(*t*) of confluent HEK293T cells predominantly contained white noise across the examined frequency range. In contrast, *V*
m(*t*) of individual cells exhibited greater spectral power, decaying with a square law and a cutoff frequency of ≈1.8 Hz (Figure 4G).

Extended exposure to 400‐nm light is known to induce phototoxic effects in cells, for example, through the generation of reactive species.[
{{cite key="advs7855-bib-0045" pmid="34344850" label="45." text="45."}}
] Experiments performed with and without 400‐nm light exposure revealed that the recorded fluorescence fluctuations are not caused by cell exposure to 400‐nm light (Figure S11, Supporting Information).

## Exploring Electrical Cell–Cell Coupling by Fluorescence–Fluctuation Correlation Analysis

To infer the electrical coupling of two neighboring cells, for example, through gap junctions or tunneling nanotubes,[
{{cite key="advs7855-bib-0046" doi="10.1073/pnas.1006785107" pmid="20855598" label="46." text="46."}}
] it is necessary to measure the electrical resistance between them.[
{{cite key="advs7855-bib-0047" doi="10.1038/s41567-019-0765-4" pmid="33790984" label="47." text="47."}}
] Since changes in *V*
m are optically resolved using rEstus, the coupling between two cells can be determined by altering the voltage in one cell using whole‐cell patch clamp and recording the *F*
480 signal in a second cell (cells 1 and 2 in **Figure**
**5**A). Following this approach, we observed that the fluorescence of rEstus in a HEK293T cell connected to the cell in voltage‐clamp mode changed by the same amount as in the voltage‐clamped cell. This indicated a low cell‐to‐cell resistance and, hence, a strong electrical coupling between these cells. While electrical coupling between individual cells is detected with the presented method, the throughput is limited by its reliance on electrophysiological techniques. Considering that endogenous electrical fluctuations of HEK293T cells are resolvable with rEstus, it is plausible to investigate electrical connectivity exclusively by analyzing correlated fluorescence fluctuations. In instances of strong electrical coupling, these fluctuations should exhibit a pronounced positive correlation.

Before establishing a whole‐cell patch‐clamp configuration, we recorded 20‐s time traces of *F*
480 from the same cells as used for the subsequent patch‐clamp analysis (Figure 5B). All cells within the recorded area exhibited fluctuations in *F*
480 with peak‐to‐peak amplitudes ranging from 2.6% to 4.0%. Remarkably, the *F*
480 fluctuations of cells with visible connections (e.g., cell 1 and cell 2) displayed a strong positive correlation with an average coefficient of determination (*r*
2) of 0.90 (Figure 5C). In contrast, for cells without connections (e.g., cell 1 and cell 3), the average *r*
2 was only 0.03. We extended the fluorescence–fluctuation correlation analysis (FFCA) to larger clusters (Figure 5D) and found that the *F*
480 fluctuations remained highly positively correlated even between HEK293T cells indirectly connected through several other cells (cells 1 and 8) indicating strong electrical coupling among all cells within the cluster.

To assess whether FFCA is applicable to other cell types, we transiently expressed rEstus in MCF7 breast cancer and A375 melanoma cells. In both cell types, *V*
m was volatile, and the *F*
480 signal of rEstus fluctuated on a second timescale, with peak‐to‐peak amplitudes ranging from 3.5% to 11.7% in MCF7 cells and 4.6% to 6.9% in A375 cells (Figure 5E,F). In A375 cells, the *F*
480 fluctuations in a cluster of cells showed a strong positive correlation (Figure 5F). In contrast, even in tightly packed clusters of MCF7 cells, individual cells displayed weak correlation with their neighbors or no correlation at all (Figure 5E). FFCA of additional cell pairs confirmed that both HEK293T (*r*
2 = 0.73 ± 0.05) and A375 cells (*r*
2 = 0.80 ± 0.05) exhibited similar (*p* = 0.36) strong electrical coupling whereas MCF7 cells (*r*
2 = 0.24 ± 0.05) showed weaker electrical coupling compared to both HEK293T (*p* = 4.6 × 10−8) and A375 cells (*p* = 1.4 × 10−8, Figure 5G).

## Conclusion

In this study, we developed rEstus, a genetically encoded fluorescent voltage indicator with a maximum molecular brightness of 77.5%EGFP. When excited at 480 nm, the fluorescence intensity of rEstus changes by around fivefold across the physiological *V*
m range. rEstus is most sensitive at −32 mV where it achieves a brightness change per voltage increment of 0.55%EGFP mV−1. The sensitivity optimum is closely aligned with the average resting *V*
m range (−50 to 0 mV) of proliferating non‐excitable mammalian cell types,[
{{cite key="advs7855-bib-0001" doi="10.3389/fphys.2013.00185" pmid="23882223" label="1." text="1."}}, {{cite key="advs7855-bib-0002" doi="10.3389/fphys.2018.01661" pmid="30519193" label="2." text="2."}}
] such as embryonic and tumor cells, allowing to resolve endogenous sub‐second *V*
m variations on the order of ≈1 mV.

The absolute molecular brightness change of rEstus for fast depolarizing voltage spikes is increased 3.6‐fold over ASAP3. While the kinetics for depolarizing steps are similar for both sensors, the response to repolarizing voltage steps is slower for rEstus (Figure S9, Supporting Information). This is a disadvantage when resolving high‐frequency events, such as trains of action potentials in neurons.[
{{cite key="advs7855-bib-0034" doi="10.1016/j.bpj.2020.05.019" pmid="32521239" label="34." text="34."}}
] However, if only the identification of an electrical event is of interest rather than the exact waveform, the slow off‐rate of rEstus may be a desirable feature as it prolongs the duration during which the sensor stays in the dim state, thus facilitating the detection of individual action potentials.[
{{cite key="advs7855-bib-0031" doi="10.7554/eLife.25690" pmid="28749338" label="31." text="31."}}, {{cite key="advs7855-bib-0048" doi="10.1152/physiol.00036.2006" pmid="17289930" label="48." text="48."}}
]

While single‐cell *V*
m quantification was achieved with voltage‐sensitive dyes using fluorescence‐lifetime imaging,[
{{cite key="advs7855-bib-0049" doi="10.7554/eLife.44522" pmid="31545164" label="49." text="49."}}
] no GEVI‐based approach offered sufficient resolution to quantify the *V*
m of individual cells.[
{{cite key="advs7855-bib-0035" doi="10.1038/s42003-021-02675-0" pmid="34620975" label="35." text="35."}}, {{cite key="advs7855-bib-0036" doi="10.3390/ijms24032435" pmid="36768759" label="36." text="36."}}, {{cite key="advs7855-bib-0037" doi="10.1016/j.bpj.2015.07.038" pmid="26331249" label="37." text="37."}}, {{cite key="advs7855-bib-0038" doi="10.1016/j.bpj.2013.11.4493" pmid="24507604" label="38." text="38."}}
] We demonstrated that rEstus can be effectively calibrated using dual‐excitation single‐emission ratiometry. This calibration method permits single‐cell *V*
m measurements with sub‐second time resolution. The calibration based on *F*
480/*F*
400 is also applicable to ASAP3 and likely extends to other ASAP‐derived GEVIs. Furthermore, the ratiometric signal should mitigate some of the artifacts caused by cell motility as movements of parts of the membrane (e.g., lamellipodia or filopodia) should have equivalent effects on *F*
400 and *F*
480. A limitation of the calibration approach is the relatively weak intensity and the worse apparent membrane trafficking of *F*
400 compared to *F*
480 (Videos S1 and S2, Supporting Information). In addition, *F*
400 overlaps in excitation and emission wavelengths with those of endogenous chromophores such as FAD or NADH, and thus requires faithful background subtraction.[
{{cite key="advs7855-bib-0045" pmid="34344850" label="45." text="45."}}, {{cite key="advs7855-bib-0050" pmid="9825692" label="50." text="50."}}
]

Probing the electrical coupling of neighboring cells, for example, through gap junctions or tunneling nanotubes with FFCA using rEstus offers several advantages over methods based on electrodes or transfer of small molecules.[
{{cite key="advs7855-bib-0046" doi="10.1073/pnas.1006785107" pmid="20855598" label="46." text="46."}}, {{cite key="advs7855-bib-0051" doi="10.3389/fncel.2021.640406" pmid="33776652" label="51." text="51."}}, {{cite key="advs7855-bib-0052" label="52." text="52."}}, {{cite key="advs7855-bib-0053" doi="10.3390/ijms22031417" pmid="33572565" label="53." text="53."}}
] It eliminates the need for additional sample preparation, such as dye loading, and avoids disruption of the cellular environment as in electrode‐based methods. In addition, methods that rely on the diffusion of small molecules may not truly reflect the temporal characteristic of the ion flux‐mediated electrical connectivity. FFCA provides real‐time assessment of the electrical connectivity of large numbers of cells across long distances and facilitates the monitoring of dynamic changes in cell–cell communication. FFCA should be immediately applicable in most laboratories because it only requires a fluorescence microscope equipped with an EGFP filter set and an imaging system supporting a framerate of about 5 Hz. We found that for large cell populations the endogenous *V*
m fluctuations were attenuated. Hence, for probing electrical connectiveness in large clusters it might become necessary to actively evoke an electrical response, either by standard electrode‐based methods or via optogenetic tools, such as channelrhodopsins or membrane targeted micro‐/nanoparticles.[
{{cite key="advs7855-bib-0047" doi="10.1038/s41567-019-0765-4" pmid="33790984" label="47." text="47."}}, {{cite key="advs7855-bib-0054" doi="10.1016/j.neuron.2015.02.033" pmid="25772189" label="54." text="54."}}, {{cite key="advs7855-bib-0055" doi="10.1016/j.bbrc.2019.07.080" pmid="31353087" label="55." text="55."}}
]

We discovered that the *V*
m of HEK293T, A375, and MCF7 cells showed spontaneous fluctuations reminiscent of sub‐threshold *V*
m fluctuations in neurons.[
{{cite key="advs7855-bib-0056" doi="10.1016/j.neuron.2017.06.049" pmid="28910617" label="56." text="56."}}
] In a recent study, Quicke et al.[
{{cite key="advs7855-bib-0009" doi="10.1038/s42003-022-04077-2" pmid="36369329" label="9." text="9."}}
] reported similar *V*
m fluctuations in several types of breast cancer using the voltage‐sensitive dye di‐4‐AN(F)EP(F)PTEA. They found that the aggressive MDA‐MB‐231 cell line was especially electrically active, even in dense layers of cells. However, the sensitivity of di‐4‐AN(F)EP(F)PTEA is only 6.6% per 100 mV, allowing only for the detection of large voltage excursions. Remarkably, the electrical signals inside these dense layers were only weakly correlated, similar to our observations in MCF7 breast cancer cells.

While the absence of *V*
m fluctuations in HEK293T cells grown to confluency might be explained by changes in the expression/activity patterns of ion channels depending on the cell number,[
{{cite key="advs7855-bib-0057" doi="10.14814/phy2.13663" pmid="29665277" label="57." text="57."}}
]
*V*
m is stabilized through passive electrical processes. Since every cell membrane acts as an electrical capacitor, the low inter‐cell resistance of HEK293T cells connects individual capacitors to a large capacitance. Thus, large groups of electrically coupled cells act as a low‐pass filter for high‐frequency *V*
m changes. This purely passive electrical process may have functional relevance. A more volatile *V*
m increases the likelihood of spontaneous auto‐stimulation events, such as Ca2+ influx through voltage‐gated Ca2+ channels.[
{{cite key="advs7855-bib-0016" doi="10.3389/fcell.2022.772230" pmid="35237593" label="16." text="16."}}, {{cite key="advs7855-bib-0058" doi="10.1146/annurev-physiol-031620-091043" pmid="33106102" label="58." text="58."}}
] Ca2+ influx is a stimulus promoting cell proliferation and migration.[
{{cite key="advs7855-bib-0059" doi="10.1016/j.ceca.2017.07.006" pmid="28801101" label="59." text="59."}}, {{cite key="advs7855-bib-0060" doi="10.1155/2015/409245" pmid="25977921" label="60." text="60."}}
] Such a negative interrelation between electrical capacitance and Ca2+ influx would support auto‐stimulation of individual cells and small clusters of cells, which progressively diminishes with an increasing number of cells within a cluster. This may explain how cells can sense the number of other cells within the same cluster, offering a possible mechanism contributing to the well‐established contact inhibition of proliferation and contact inhibition of locomotion.[
{{cite key="advs7855-bib-0061" doi="10.1016/j.ceb.2012.06.009" pmid="22835462" label="61." text="61."}}, {{cite key="advs7855-bib-0062" doi="10.1038/nrm.2016.118" pmid="27677859" label="62." text="62."}}
] Following this logic, a disturbance of this system, for example, by the loss of electrical coupling between cells, would cause increased cell migration and proliferation.

While a comprehensive analysis of this working hypothesis is beyond the scope of this study, the provided optical tool rEstus, which permits rapid and quantitative measurements of *V*
m in a non‐invasive manner, will help to elucidate the underlying molecular and cellular mechanisms.

## Experimental Section

## Molecular Biology

To derive the molecular brightness from the fluorescence intensity of ASAP3, fusion proteins of mKate2 and ASAP3 were generated.[
{{cite key="advs7855-bib-0023" doi="10.1016/j.cell.2019.11.004" pmid="31835034" label="23." text="23."}}, {{cite key="advs7855-bib-0063" doi="10.1042/BJ20081949" pmid="19143658" label="63." text="63."}}
] The construction of the mKate2‐ASAP3 plasmid (pCDNA3.1+) involved the linkage of mKate2 to ASAP3 by an *Eco*RI site, flanked by *Nhe*I and *Not*I restriction sites. The mKate2‐EGFP construct was created by replacing ASAP3 with EGFP.[
{{cite key="advs7855-bib-0064" doi="10.1016/0378-1119(95)00685-0" pmid="8707053" label="64." text="64."}}
] All point mutants based on the ASAP3 template were generated through standard molecular biology methods. The position of each mutation was determined with respect to the N terminus of ASAP3. For mutations in the cpGFP component of the GEVI, the positions were also indicated with respect to the original GFP sequence. Each variant was subsequently validated through sequencing.

For establishing a stable HEK293T cell line, a pCDNA3.1+/Puro vector was constructed by replacing the Kan/Neo cassette in pCDNA3.1+ with the puromycin resistance from pcDNA3.1/Puro‐CAG‐ASAP1 (52519, Addgene, Watertown, Massachusetts, USA) using *Avr*II and *Bst*BI restriction sites. rEstus‐coding DNA was inserted into pCDNA3.1+/Puro using *Nhe*I and *Not*I restriction sites.

## Cell Culture

HEK293T cells were obtained from the Centre for Applied Microbiology and Research (CAMR; Porton Down, Salisbury, UK). MCF7 cells were obtained from the European Collection of Authenticated Cell Cultures (ECACC; Porton Down, Salisbury, UK). Both cell lines were cultured in DMEM‐F12 (Thermo Fisher Scientific, Waltham, Massachusetts, USA) supplemented with 10% fetal bovine serum (FBS). The cells were maintained in a humidified incubator at 37 °C and 5% CO2. A375 cells (ATCC, Manassas, VA, USA) were cultured in DMEM (Sigma Aldrich) supplemented with 10% FBS in a humidified incubator at 37 °C with 10% CO2.

For electrophysiological recordings, 10 000 HEK293T cells were plated per 35‐mm glass‐bottom dish (Ibidi, Martinsried, Germany) and transfected on the following day with 1 µg plasmid DNA per cell culture dish using the Roti‐fect transfection kit (Carl Roth, Karlsruhe, Germany). MCF7 and A375 cells (ATCC) were transfected with 1 µg DNA using the SF Cell Line 4D‐Nucleofector kit (Lonza) following the manufacturer's instructions via electroporation (4D‐Nucleofector, Lonza, Basel, Switzerland). Electrophysiological and imaging experiments were performed one or 2 days after transfection.

To generate stable HEK293T cell lines, confluent cells from a T75 culture flask were split at a ratio of 1:10. Subsequently, the cells were transfected with a mixture of 10× Roti‐fect and linearized (PvuI) pCDNA3.1+/Puro‐rEstus plasmid (10 µg). 3 days after transfection, the culture medium was replaced with DMEM‐F12 supplemented with 10% FBS and 10 µg mL−1 puromycin (Gibco). The medium was refreshed every 3 days for 2 weeks. The stable cells were further cultivated in the selection medium. Plated cells for fluorescence imaging were kept in a medium without puromycin. For experiments with stable cell lines at high and low cell densities, cells were plated at 20 000 or 40 000 cells per 35‐mm dish and imaged two or 3 days after plating.

## Electrophysiological Recordings Combined with Imaging or Photometry

Combined electrophysiological and imaging recordings were carried out on an Axio Observer inverted microscope (Carl Zeiss, Jena, Germany) equipped with a Colibri‐2 LED illumination system and an EC‐Plan Neofluar oil 40× objective (NA 1.3, Zeiss). Images were acquired with a CMOS camera (ORCA‐Flash 4.0 Digital Camera C11440, Hamamatsu, Japan) using SmartLux software (HEKA Elektronik, Lambrecht, Germany). Electrophysiological recordings were obtained with an EPC10 double patch‐clamp amplifier controlled by PatchMaster software (both HEKA Elektronik). Visualization of mKate2 fusion proteins was achieved with an EGFP/mCherry (59022 Chroma) dual‐emission filter set. Excitation of cpGFP was achieved with a 470‐nm LED (BP 460/50) with a measured power of 0.709 mW, while excitation of mKate2 was performed with a 530‐nm LED (BP 545/40) with a measured power of 1.071 mW.

*F*
480/*F*
400 was recorded using an EC‐Plan Neofluar oil‐immersion 40× objective (1.3 NA, Zeiss), an LPXR 495 beamsplitter (Chroma), and a BP 525/50 (Delta Optical Thin Film) emission filter. Excitation was performed using a 405‐nm LED (Zeiss) with a BP 400/10 filter (Thorlabs) with a measured power of 0.424 mW, and a 470‐nm LED (Zeiss) with a BP 480/10 filter (Thorlabs) with a measured power of 0.126 mW. The light power was measured above the objective.

For measurements of sensor kinetics, whole‐cell patch clamp was combined with photometry. Excitation light came from a 470‐nm LED (M470L1, Thorlabs), passed through an EC‐Plan Neofluar oil‐immersion 40× objective (1.3 NA, Zeiss). The filter cube contained a modified filter set 38 (Zeiss) with the excitation filter replaced by a 492/SP filter (Semrock, Rochester, NY, USA). The emitted light was detected with a photodiode (FDU photodiode with viewfinder, T.I.L.L. Photonics, Gräfelfing, Germany) and recorded using PatchMaster software (HEKA Elektronik) at 20 kHz.

For excitation spectra, HEK293T cells expressing variants of ASAP3 were prepared following the previously described protocol. Cells were held under voltage‐clamp conditions in the whole‐cell configuration. The cells were placed beneath a 40× EC Plan Neofluar oil objective (1.3 NA, Zeiss), and images were acquired using a ProgRes MF cool camera (JenOptik, Jena, Germany) in conjunction with the modified filter set 38 (Zeiss) mentioned above. An XBO lamp coupled to a monochromator (Polychrome V; T.I.L.L. Photonics) served as the excitation source. Images were acquired for each wavelength with a fixed exposure time of 200 ms. The excitation spectra were corrected based on the light intensity at each wavelength. Furthermore, the spectra were normalized to the fluorescence intensity of an image of mKate2 obtained using filter set 14 (Zeiss) and excitation at 550 nm, following the configuration mentioned above.

Patch‐clamp pipettes were fabricated from borosilicate glass, coated with dental wax, and fire‐polished to obtain resistances of 1–2 MΩ. Before recording, the culture medium was replaced with an external solution containing 146 mm NaCl, 4 mm KCl, 2 mm CaCl2, 2 mm MgCl2, and 10 mm HEPES; pH 7.4 at 23 °C was adjusted with NaOH. The pipette solution contained 130 mm KCl, 2.5 mm MgCl2, 10 mm EGTA, and 10 mm HEPES; pH 7.4 at 23 °C was adjusted with KOH.

## Live‐Cell Fluorescence Imaging

For live‐cell experiments, transfected cells were washed once with 1 mL external solution supplemented with 5 mm glucose and subsequently maintained in 2 mL of the same solution. For experiments with gramicidin, 1 µL of a 2 mm stock solution of Gramicidin D (G5002, Sigma Aldrich) in ethanol was added to 2 mL of external solution with 5 mm glucose. Imaging of the cells was conducted 15 min after the medium exchange and continued for a maximum duration of 15 min at 23 °C.

*F*
480/*F*
400 images were acquired with an Axio Observer inverted microscope equipped with a Colibri‐2 LED illumination system and an EC‐Plan Neofluar oil 40× objective (NA 1.3, Zeiss). For slow imaging experiments (Figure 3), six *F*
480/*F*
400 images were acquired with a 1‐s exposure for each wavelength. The first image was discarded to allow *F*
480/*F*
400 to stabilize, and the average *F*
480/*F*
400 of the remaining five images was used for analysis. For high‐speed *F*
480/*F*
400 imaging experiments (Figures 4 and 5) images were acquired either at 20 Hz (with 35 ms exposure time for each wavelength) and filtered at 10 Hz or recorded at 10 Hz (with 90 ms exposure time for each wavelength). The excitation light came from 405‐nm (0.424 mW) and 470‐nm LEDs (0.126 mW) with BP 400/10 and BP 480/10 excitation filters, respectively; the filter cube further contained an LPXR 495 beamsplitter and a BP 525/50 emission filter.

## D Model of ASAP3:Q396R

The 3D model of ASAP3:Q396R was generated in silico using ColabFold.[
{{cite key="advs7855-bib-0065" doi="10.1038/s41592-022-01488-1" pmid="35637307" label="65." text="65."}}
] The model was aligned with the crystal structure VSD of the Ci‐VSP in the up and down state and it was found that it most closely resembles the up state of the VSD (not shown).[
{{cite key="advs7855-bib-0041" doi="10.1038/nsmb.2768" pmid="24487958" label="41." text="41."}}
] As the prediction did not account for the autocatalytic generation of the chromophore, the model was aligned with the crystal structure of gCaMP2 using UCSF Chimera.[
{{cite key="advs7855-bib-0066" doi="10.1002/jcc.20084" pmid="15264254" label="66." text="66."}}
] In all depictions, the inner helix of the beta‐barrel structure of the cpGFP from gCaMP2 was shown.[
{{cite key="advs7855-bib-0067" doi="10.1074/jbc.M807657200" pmid="19098007" label="67." text="67."}}
]

## Data Analysis

All raw image sets were analyzed using Fiji software.[
{{cite key="advs7855-bib-0068" doi="10.1038/nmeth.2019" pmid="22743772" label="68." text="68."}}
] For the analysis of widefield fluorescence images, regions of interest (ROIs) were delineated along the cell periphery, excluding areas with poor plasma membrane localization. The extracted data were then background‐corrected for each fluorescence channel. The quality of *V*
m calibration strongly depended on the ROI selection. It was noticed that *F*
480 exhibited better apparent targeting to the plasma membrane than *F*
400. The *F*
400 images showed, in addition to the plasma membrane signal, bright spots inside the cell, presumably from endosomes and Golgi, which were dimmer or absent in the *F*
480 signal.

To highlight the membrane‐specific signal in the pixel‐by‐pixel ratio images (Figure 3), four 3‐by‐3 convolution filters were applied to the *F*
480 image. For each pixel, the maximum value among the four filtered images was selected to construct a ridge‐filtered image. Subsequently, an Otsu thresholding procedure was applied to the filtered image to generate a binary mask.[
{{cite key="advs7855-bib-0068" doi="10.1038/nmeth.2019" pmid="22743772" label="68." text="68."}}
] This mask was then applied to the corresponding pixel‐by‐pixel ratio image, effectively isolating the outline of the cells.

Convolution filters:
000−12−10000−100200−10−10002000−100−1020−100

To determine the relative molecular brightness (B) of the cpGFP signal compared to EGFP, the *F*
mKate2/*F*
cpGFP values of the mKate2 fusion proteins were normalized to the average *F*
mKate2/*F*
EGFP value (4.01 ± 0.05, *n* = 168 cells) obtained from an mKate2‐EGFP fusion protein with an equivalent exposure time ratio. This normalization allowed for a quantitative assessment of the molecular brightness of cpGFP relative to EGFP.

The relationships of molecular brightness versus membrane voltage (*V*
m) were fitted using a Boltzmann‐type equation:

(1)BVm=Bmax−ΔBmax1+e−Vm−VhalfksThe parameters are as follows: the maximum molecular brightness (*B*
max), the maximal change in molecular brightness (Δ*B*
max), the voltage at which half‐maximal brightness change occurred (*V*
half), and the steepness of the response curve (*k*
s). The fit parameters for all constructs are given in Table 1. For *F*
480/*F*
400(*V*), *B*
max and Δ*B*
max in Equation (1) are replaced by maximal *F*
480/*F*
400 and maximal change in *F*
480/*F*
400, respectively.

The brightness change per voltage increment is described by the first derivative of Equation (1).

(2)dBVmdVm=−ΔBmaxeVm−Vhalfksks1+eVm−Vhalfks2The brightness change per voltage increment of each sensor was calculated for *V*
m = *V*
half in Equation (2).

For characterization of the sensor kinetics, the absolute changes in molecular brightness for a 2‐ms pulse from −80 to 40 mV were calculated by multiplying the equilibrium brightness change between 40 mV (B(40 mV)) and −80 mV (B(−80 mV)) with the ratio of the peak fluorescence during the 2‐ms pulse (Δ*F*
2 ms) and the average *F*
cpGFP between 430 and 480 ms of the 512‐ms pulse:

(3)ΔB2ms=ΔF2msΔF512msB−80mV−B40mVThe kinetics of the normalized fluorescence changes in response to voltage steps were analyzed with double‐exponential fits:

(4)FtFt=0=1−AAfastA(1−e−ttaufast−AslowA(1−e−ttauslow))For quantitative high‐speed recordings, the *F*
480/*F*
400 signal was converted into a voltage using the following calibration curve parameters: maximal *F*
480/*F*
400 1.051 ± 0.008, maximal change in *F*
480/*F*
400 0.878 ± 0.011, *V*
half −31.9 ± 1.8 mV, and *k*
s 25.0 ± 0.3 mV.

For the correlation analysis of neighboring cells, only *F*
480 signals were used. ROIs were delineated across the cell body, ensuring no overlap of membrane areas between neighboring cells (Figure S12, Supporting Information). The fluctuations of neighboring cells with visible connections were analyzed by linear correlation of a 20‐s time trace recorded at 10 Hz and compressed to 5 Hz. Because of the observed photoswitching behavior of ASAP derivatives,[
{{cite key="advs7855-bib-0069" doi="10.1186/s13041-018-0374-7" pmid="29866136" label="69." text="69."}}
] the first second was not considered for analysis to allow the *F*
480/*F*
400 signal to stabilize. The *F*
480 traces were corrected for photobleaching and normalized by dividing each trace by a linear fit of the same trace (Figure S13, Supporting Information). The linear correction removes the intrinsic correlation of all traces caused by photobleaching. Electrical connectivity between neighboring cells was quantified by calculating the Pearson's coefficient of determination (*r*
2).

## Statistical Analysis

Data are presented as means ± SEM, unless specified otherwise. The number of individual measurements is denoted as *n*. For statistical comparisons of samples, two‐tailed Student's *t*‐test were applied; resulting *p*‐values are provided in the text.

## Conflict of Interest

The authors declare no conflict of interest.

## Author Contributions

P.R., R.S., and S.H.H. contributed to conceptualization, supervision, and writing—review & editing. P.R. made contributions to methodology, formal analysis, visualization, and writing—original draft. P.R., A.G.N., N.G., S.N.C.W.D., and L.M. participated in investigation. S.H.H. handled funding acquisition.

## Supporting information

Supporting Information

Supplemental Video 1

Supplemental Video 2

## Acknowledgements

The authors thank Angela Roßner, Silke Tonndorf‐Martini, and Prof. Dr. Markus Gräler for technical support. This work was funded by the Simons Foundation Autism Research Initiative (SFARI) (SHH, 705944SH) and the German Academic Exchange Service (AGN, 91819480).

Open access funding enabled and organized by Projekt DEAL.

Rühl P., Nair A. G., Gawande N., Dehiwalage S. N. C. W., Münster L., Schönherr R., Heinemann S. H., An Ultrasensitive Genetically Encoded Voltage Indicator Uncovers the Electrical Activity of Non‐Excitable Cells. Adv. Sci.
2024, 11, 2307938. 10.1002/advs.202307938

## Contributor Information

Philipp Rühl, Email: philipp.ruehl@uni-jena.de.

Stefan H. Heinemann, Email: stefan.h.heinemann@uni-jena.de.

## Data Availability Statement

The data that support the findings of this study are available from the corresponding author upon reasonable request.

## References

Yang M., Brackenbury W. J., Front. Physiol.
2013, 4, 185.2.Kadir L. A., Stacey M., Barrett‐Jolley R., Front. Physiol.
2018, 9, 1661.3.Sachs H. G., Stambrook P. J., Ebert J. D., Exp. Cell Res.
1974, 83, 362.4.Cervera J., Manzanares J. A., Mafe S., Levin M., J. Phys. Chem. B
2019, 123, 3924.5.Chifflet S., Hernández J. A., Grasso S., Am. J. Physiol.: Cell Physiol.
2005, 288, C1420.6.Immler R., Nadolni W., Bertsch A., Morikis V., Rohwedder I., Masgrau‐Alsina S., Schroll T., Yevtushenko A., Soehnlein O., Moser M., Gudermann T., Barnea E. R., Rehberg M., Simon S. I., Zierler S., Pruenster M., Sperandio M., Cardiovasc. Res.
2022, 118, 1289.7.Feske S., Wulff H., Skolnik E. Y., Annu. Rev. Immunol.
2015, 33, 291.8.Gessner G., Schönherr K., Soom M., Hansel A., Asim M., Baniahmad A., Derst C., Hoshi T., Heinemann S. H., J. Membr. Biol.
2006, 208, 229.9.Quicke P., Sun Y., Arias‐Garcia M., Beykou M., Acker C. D., Djamgoz M. B. A., Bakal C., Foust A. J., Commun. Biol.
2022, 5, 1178.10.Pardo L. A., Stühmer W., Nat. Rev. Cancer
2013, 14, 39.11.Fraser S. P., Onkal R., Theys M., Bosmans F., Djamgoz M. B. A., Br. J. Pharmacol.
2022, 179, 473.12.Yang M., James A. D., Suman R., Kasprowicz R., Nelson M., O'Toole P. J., Brackenbury W. J., J. Cell. Physiol.
2020, 235, 3950.13.Aasen T., Leithe E., Graham S. V., Kameritsch P., Mayán M. D., Mesnil M., Pogoda K., Tabernero A., Oncogene
2019, 38, 4429.14.Hamilton M. J., Suri M., Adv. Genet.
2020, 105, 137.15.Srinivas M., Verselis V. K., White T. W., Biochim. Biophys. Acta, Biomembr.
2018, 1860, 192.16.George L. F., Bates E. A., Front. Cell Dev. Biol.
2022, 10, 772230.17.Kramer R. H., Miller E. W., Abdelfattah A., Baker B., Bioelectricity
2022, 4, 108.18.Lazzari‐Dean J. R., Gest A. M. M., Miller E. W., Annu. Rev. Biophys.
2021, 50, 447.19.Yang M., Brackenbury W. J., Bioelectricity
2022, 4, 75.20.St‐Pierre F., Marshall J. D., Yang Y., Gong Y., Schnitzer M. J., Lin M. Z., Nat. Neurosci.
2014, 17, 884.21.Kralj J. M., Douglass A. D., Hochbaum D. R., MacLaurin D., Cohen A. E., Nat. Methods
2012, 9, 90.22.Piao H. H., Rajakumar D., Kang B. E., Kim E. H., Baker B. J., J. Neurosci.
2015, 35, 372.23.Villette V., Chavarha M., Dimov I. K., Bradley J., Pradhan L., Mathieu B., Evans S. W., Chamberland S., Shi D., Yang R., Kim B. B., Ayon A., Jalil A., St‐Pierre F., Schnitzer M. J., Bi G., Toth K., Ding J., Dieudonné S., Lin M. Z., Cell
2019, 179, 1590.24.Liu Z., Lu X., Villette V., Gou Y., Colbert K. L., Lai S., Guan S., Land M. A., Lee J., Assefa T., Zollinger D. R., Korympidou M. M., Vlasits A. L., Pang M. M., Su S., Cai C., Froudarakis E., Zhou N., Patel S. S., Smith C. L., Ayon A., Bizouard P., Bradley J., Franke K., Clandinin T. R., Giovannucci A., Tolias A. S., Reimer J., Dieudonné S., St‐Pierre F., Cell
2022, 185, 3408.25.Cornejo V. H., Ofer N., Yuste R., Science
2022, 375, 82.26.Jin L., Han Z., Platisa J., Wooltorton J. R. A., Cohen L. B., Pieribone V. A., Neuron
2012, 75, 779.27.Kohout S. C., Ulbrich M. H., Bell S. C., Isacoff E. Y., Nat. Struct. Mol. Biol.
2008, 15, 106.28.Shen R., Meng Y., Roux B., Perozo E., Proc. Natl. Acad. Sci. U. S. A.
2022, 119, e2206649119.29.Bezanilla F., J. Gen. Physiol.
2018, 150, 911.30.Villalba‐Galea C. A., Frezza L., Sandtner W., Bezanilla F., J. Gen. Physiol.
2013, 142, 543.31.Chamberland S., Yang H. H., Pan M. M., Evans S. W., Guan S., Chavarha M., Yang Y., Salesse C., Wu H., Wu J. C., Clandinin T. R., Toth K., Lin M. Z., St‐Pierre F., Elife
2017, 6, e25690.32.Evans S. W., Shi D.‐Q., Chavarha M., Plitt M. H., Taxidis J., Madruga B., Fan J. L., Hwang F.‐J., van Keulen S. C., Suomivuori C.‐M., Pang M. M., Su S., Lee S., Hao Y. A., Zhang G., Jiang D., Pradhan L., Roth R. H., Liu Y., Dorian C. C., Reese A. L., Negrean A., Losonczy A., Makinson C. D., Wang S., Clandinin T. R., Dror R. O., Ding J. B., Ji N., Golshani P., et al., Nat. Methods
2023, 20, 1104.33.Platisa J., Ye X., Ahrens A. M., Liu C., Chen I. A., Davison I. G., Tian L., Pieribone V. A., Chen J. L., Nat. Methods
2023, 20, 1095.34.Rhee J. K., Leong L. M., Mukim M. S. I., Kang B. E., Lee S., Bilbao‐Broch L., Baker B. J., Biophys. J.
2020, 119, 1.35.Rühl P., Langner J. M., Reidel J., Schönherr R., Hoshi T., Heinemann S. H., Commun. Biol.
2021, 4, 1164.36.Nikolaev D. M., Mironov V. N., Shtyrov A. A., Kvashnin I. D., Mereshchenko A. S., Vasin A. V., Panov M. S., Ryazantsev M. N., Int. J. Mol. Sci.
2023, 24, 2435.37.Brinks D., Klein A. J., Cohen A. E., Biophys. J.
2015, 109, 914.38.Hou J. H., Venkatachalam V., Cohen A. E., Biophys. J.
2014, 106, 639.39.Chen Y., Mü J. D., Ruan Q., Gratton E., Biophys. J.
2002, 82, 133.40.Sepehri Rad M., Cohen L. B., Baker B. J., Front. Cell Dev. Biol.
2022, 0, 1174.41.Li Q., Wanderling S., Paduch M., Medovoy D., Singharoy A., Mcgreevy R., Villalba‐Galea C. A., Hulse R. E., Roux B., Schulten K., Kossiakoff A., Perozo E., Nat. Struct. Mol. Biol.
2014, 21, 244.42.Teerawanichpan P., Hoffman T., Ashe P., Datla R., Selvaraj G., Biochim. Biophys. Acta, Gen. Subj.
2007, 1770, 1360.43.Milosevic M. M., Jang J., McKimm E. J., Zhu M. H., Antic S. D., eNeuro
2020, 7, 1.44.Kuldyushev N., Schönherr R., Coburger I., Ahmed M., Hussein R. A., Wiesel E., Godbole A., Pfirrmann T., Hoshi T., Heinemann S. H., Talanta
2022, 243, 123332.45.Ojha A., Ojha N. K., J. Biosci.
2021, 46, 78.46.Wang X., Veruki M. L., Bukoreshtliev N. V., Hartveit E., Gerdes H. H., Proc. Natl. Acad. Sci. U. S. A.
2010, 107, 17194.47.McNamara H. M., Salegame R., Al Tanoury Z., Xu H., Begum S., Ortiz G., Pourquie O., Cohen A. E., Nat. Phys.
2020, 16, 357.48.Sjulson L., Miesenböck G., Physiology
2007, 22, 47.49.Lazzari‐Dean J. R., Gest A. M. M., Miller E. W., Elife
2019, 8, e44522.50.Wagnières G. A., Star W. M., Wilson B. C., Photochem. Photobiol.
1998, 68, 603.51.Stephan J., Eitelmann S., Zhou M., Front. Cell. Neurosci.
2021, 15, 640406.52.Wu L., Dong A., Dong L., Wang S. Q., Li Y., Elife
2019, 8, e43366.3063844753.Danish A., Gedschold R., Hinz S., Schiedel A. C., Thimm D., Bedner P., Steinhäuser C., Müller C. E., Int. J. Mol. Sci.
2021, 22, 1417.54.Carvalho‐de‐Souza J. L., Treger J. S., Dang B., Kent S. B. H., Pepperberg D. R., Bezanilla F., Neuron
2015, 86, 207.55.Ojha N. K., Jin J., Arifin J. C., Rühl P., Heinemann S. H., Biochem. Biophys. Res. Commun.
2019, 517, 297.56.Petersen C. C. H., Neuron
2017, 95, 1266.57.Ponce A., Castillo A., Hinojosa L., Martinez‐Rendon J., Cereijido M., Physiol. Rep.
2018, 6, e13663.58.Pitt G. S., Matsui M., Cao C., Annu. Rev. Physiol.
2021, 83, 183.59.Humeau J., Bravo‐San Pedro J. M., Vitale I., Nuñez L., Villalobos C., Kroemer G., Senovilla L., Cell Calcium
2018, 70, 3.60.Tsai F. C., Kuo G. H., Chang S. W., Tsai P. J., Biomed. Res. Int.
2015, 2015, 409245.61.McClatchey A. I., Yap A. S., Curr. Opin. Cell Biol.
2012, 24, 685.62.Stramer B., Mayor R., Nat. Rev. Mol. Cell Biol.
2016, 18, 43.63.Shcherbo D., Murphy C. S., Ermakova G. V., Solovieva E. A., Chepurnykh T. V., Shcheglov A. S., Verkhusha V. V., Pletnev V. Z., Hazelwood K. L., Roche P. M., Lukyanov S., Zaraisky A. G., Davidson M. W., Chudakov D. M., Biochem. J.
2009, 418, 567.64.Cormack B. P., Valdivia R. H., Falkow S., Gene
1996, 173, 33.65.Mirdita M., Schütze K., Moriwaki Y., Heo L., Ovchinnikov S., Steinegger M., Nat. Methods
2022, 19, 679.66.Pettersen E. F., Goddard T. D., Huang C. C., Couch G. S., Greenblatt D. M., Meng E. C., Ferrin T. E., J. Comput. Chem.
2004, 25, 1605.67.Akerboom J., Rivera J. D. V., Rodríguez Guilbe M. M., Malavé E. C. A., Hernandez H. H., Tian L., Hires S. A., Marvin J. S., Looger L. L., Schreiter E. R., J. Biol. Chem.
2009, 284, 6455.68.Schindelin J., Arganda‐Carreras I., Frise E., Kaynig V., Longair M., Pietzsch T., Preibisch S., Rueden C., Saalfeld S., Schmid B., Tinevez J. Y., White D. J., Hartenstein V., Eliceiri K., Tomancak P., Cardona A., Nat. Methods
2012, 9, 676.69.Xu F., Shi D. Q., Lau P. M., Lin M. Z., Bi G. Q., Mol. Brain
2018, 11, 32.

## Associated Data

## Supplementary Materials

Supporting Information

Supplemental Video 1

Supplemental Video 2

## Data Availability Statement

The data that support the findings of this study are available from the corresponding author upon reasonable request.

## Bibliography

- {{cite key="advs7855-bib-0001" doi="10.3389/fphys.2013.00185" pmid="23882223" label="1." text="1."}}  (2013). Yang M., Brackenbury W. J., Front. Physiol.
2013, 4, 185.
- {{cite key="advs7855-bib-0002" doi="10.3389/fphys.2018.01661" pmid="30519193" label="2." text="2."}}  (2018). Kadir L. A., Stacey M., Barrett‐Jolley R., Front. Physiol.
2018, 9, 1661.
- {{cite key="advs7855-bib-0003" doi="10.1016/0014-4827(74)90350-4" pmid="4856272" label="3." text="3."}}  (1974). Sachs H. G., Stambrook P. J., Ebert J. D., Exp. Cell Res.
1974, 83, 362.
- {{cite key="advs7855-bib-0004" doi="10.1021/acs.jpcb.9b01717" pmid="31003574" label="4." text="4."}}  (2019). Cervera J., Manzanares J. A., Mafe S., Levin M., J. Phys. Chem. B
2019, 123, 3924.
- {{cite key="advs7855-bib-0005" doi="10.1152/ajpcell.00259.2004" pmid="15897322" label="5." text="5."}}  (2005). Chifflet S., Hernández J. A., Grasso S., Am. J. Physiol.: Cell Physiol.
2005, 288, C1420.
- {{cite key="advs7855-bib-0006" doi="10.1093/cvr/cvab133" pmid="33881519" label="6." text="6."}}  (2022). Immler R., Nadolni W., Bertsch A., Morikis V., Rohwedder I., Masgrau‐Alsina S., Schroll T., Yevtushenko A., Soehnlein O., Moser M., Gudermann T., Barnea E. R., Rehberg M., Simon S. I., Zierler S., Pruenster M., Sperandio M., Cardiovasc. Res
- {{cite key="advs7855-bib-0007" doi="10.1146/annurev-immunol-032414-112212" pmid="25861976" label="7." text="7."}}  (2015). Feske S., Wulff H., Skolnik E. Y., Annu. Rev. Immunol.
2015, 33, 291.
- {{cite key="advs7855-bib-0008" doi="10.1007/s00232-005-0830-z" pmid="16604468" label="8." text="8."}}  (2006). Gessner G., Schönherr K., Soom M., Hansel A., Asim M., Baniahmad A., Derst C., Hoshi T., Heinemann S. H., J. Membr. Biol.
2006, 208, 229.
- {{cite key="advs7855-bib-0009" doi="10.1038/s42003-022-04077-2" pmid="36369329" label="9." text="9."}}  (2022). Quicke P., Sun Y., Arias‐Garcia M., Beykou M., Acker C. D., Djamgoz M. B. A., Bakal C., Foust A. J., Commun. Biol.
2022, 5, 1178.
- {{cite key="advs7855-bib-0010" doi="10.1038/nrc3635" pmid="24336491" label="10." text="10."}}  (2013). Pardo L. A., Stühmer W., Nat. Rev. Cancer
2013, 14, 39.
- {{cite key="advs7855-bib-0011" doi="10.1111/bph.15668" pmid="34411279" label="11." text="11."}}  (2022). Fraser S. P., Onkal R., Theys M., Bosmans F., Djamgoz M. B. A., Br. J. Pharmacol.
2022, 179, 473.
- {{cite key="advs7855-bib-0012" doi="10.1002/jcp.29290" pmid="31612502" label="12." text="12."}}  (2020). Yang M., James A. D., Suman R., Kasprowicz R., Nelson M., O'Toole P. J., Brackenbury W. J., J. Cell. Physiol.
2020, 235, 3950.
- {{cite key="advs7855-bib-0013" doi="10.1038/s41388-019-0741-6" pmid="30814684" label="13." text="13."}}  (2019). Aasen T., Leithe E., Graham S. V., Kameritsch P., Mayán M. D., Mesnil M., Pogoda K., Tabernero A., Oncogene
2019, 38, 4429.
- {{cite key="advs7855-bib-0014" doi="10.1016/bs.adgen.2020.03.002" pmid="32560786" label="14." text="14."}}  (2020). Hamilton M. J., Suri M., Adv. Genet.
2020, 105, 137.
- {{cite key="advs7855-bib-0015" doi="10.1016/j.bbamem.2017.04.024" pmid="28457858" label="15." text="15."}}  (2018). Srinivas M., Verselis V. K., White T. W., Biochim. Biophys. Acta, Biomembr.
2018, 1860, 192.
- {{cite key="advs7855-bib-0016" doi="10.3389/fcell.2022.772230" pmid="35237593" label="16." text="16."}}  (2022). George L. F., Bates E. A., Front. Cell Dev. Biol.
2022, 10, 772230.
- {{cite key="advs7855-bib-0017" doi="10.1089/bioe.2022.0017" pmid="39350779" label="17." text="17."}}  (2022). Kramer R. H., Miller E. W., Abdelfattah A., Baker B., Bioelectricity
2022, 4, 108.
- {{cite key="advs7855-bib-0018" doi="10.1146/annurev-biophys-062920-063555" pmid="33651949" label="18." text="18."}}  (2021). Lazzari‐Dean J. R., Gest A. M. M., Miller E. W., Annu. Rev. Biophys.
2021, 50, 447.
- {{cite key="advs7855-bib-0019" doi="10.1089/bioe.2022.0001" pmid="39350772" label="19." text="19."}}  (2022). Yang M., Brackenbury W. J., Bioelectricity
2022, 4, 75.
- {{cite key="advs7855-bib-0020" doi="10.1038/nn.3709" pmid="24755780" label="20." text="20."}}  (2014). St‐Pierre F., Marshall J. D., Yang Y., Gong Y., Schnitzer M. J., Lin M. Z., Nat. Neurosci.
2014, 17, 884.
- {{cite key="advs7855-bib-0021" doi="10.1038/nmeth.1782" pmid="22120467" label="21." text="21."}}  (2012). Kralj J. M., Douglass A. D., Hochbaum D. R., MacLaurin D., Cohen A. E., Nat. Methods
2012, 9, 90.
- {{cite key="advs7855-bib-0022" doi="10.1523/JNEUROSCI.3008-14.2015" pmid="25568129" label="22." text="22."}}  (2015). Piao H. H., Rajakumar D., Kang B. E., Kim E. H., Baker B. J., J. Neurosci.
2015, 35, 372.
- {{cite key="advs7855-bib-0023" doi="10.1016/j.cell.2019.11.004" pmid="31835034" label="23." text="23."}}  (2019). Villette V., Chavarha M., Dimov I. K., Bradley J., Pradhan L., Mathieu B., Evans S. W., Chamberland S., Shi D., Yang R., Kim B. B., Ayon A., Jalil A., St‐Pierre F., Schnitzer M. J., Bi G., Toth K., Ding J., Dieudonné S., Lin M. Z., Cell
201
- {{cite key="advs7855-bib-0024" doi="10.1016/j.cell.2022.07.013" pmid="35985322" label="24." text="24."}}  (2022). Liu Z., Lu X., Villette V., Gou Y., Colbert K. L., Lai S., Guan S., Land M. A., Lee J., Assefa T., Zollinger D. R., Korympidou M. M., Vlasits A. L., Pang M. M., Su S., Cai C., Froudarakis E., Zhou N., Patel S. S., Smith C. L., Ayon A., Bizo
- {{cite key="advs7855-bib-0025" doi="10.1126/science.abg0501" pmid="34762487" label="25." text="25."}}  (2022). Cornejo V. H., Ofer N., Yuste R., Science
2022, 375, 82.
- {{cite key="advs7855-bib-0026" doi="10.1016/j.neuron.2012.06.040" pmid="22958819" label="26." text="26."}}  (2012). Jin L., Han Z., Platisa J., Wooltorton J. R. A., Cohen L. B., Pieribone V. A., Neuron
2012, 75, 779.
- {{cite key="advs7855-bib-0027" doi="10.1038/nsmb1320" pmid="18084307" label="27." text="27."}}  (2008). Kohout S. C., Ulbrich M. H., Bell S. C., Isacoff E. Y., Nat. Struct. Mol. Biol.
2008, 15, 106.
- {{cite key="advs7855-bib-0028" doi="10.1073/pnas.2206649119" pmid="36279472" label="28." text="28."}}  (2022). Shen R., Meng Y., Roux B., Perozo E., Proc. Natl. Acad. Sci. U. S. A.
2022, 119, e2206649119.
- {{cite key="advs7855-bib-0029" doi="10.1085/jgp.201812090" pmid="29941430" label="29." text="29."}}  (2018). Bezanilla F., J. Gen. Physiol.
2018, 150, 911.
- {{cite key="advs7855-bib-0030" doi="10.1085/jgp.201310993" pmid="24127524" label="30." text="30."}}  (2013). Villalba‐Galea C. A., Frezza L., Sandtner W., Bezanilla F., J. Gen. Physiol.
2013, 142, 543.
- {{cite key="advs7855-bib-0031" doi="10.7554/eLife.25690" pmid="28749338" label="31." text="31."}}  (2017). Chamberland S., Yang H. H., Pan M. M., Evans S. W., Guan S., Chavarha M., Yang Y., Salesse C., Wu H., Wu J. C., Clandinin T. R., Toth K., Lin M. Z., St‐Pierre F., Elife
2017, 6, e25690.
- {{cite key="advs7855-bib-0032" doi="10.1038/s41592-023-01913-z" pmid="37429962" label="32." text="32."}}  (2023). Evans S. W., Shi D.‐Q., Chavarha M., Plitt M. H., Taxidis J., Madruga B., Fan J. L., Hwang F.‐J., van Keulen S. C., Suomivuori C.‐M., Pang M. M., Su S., Lee S., Hao Y. A., Zhang G., Jiang D., Pradhan L., Roth R. H., Liu Y., Dorian C. C., Re
- {{cite key="advs7855-bib-0033" doi="10.1038/s41592-023-01820-3" pmid="36973547" label="33." text="33."}}  (2023). Platisa J., Ye X., Ahrens A. M., Liu C., Chen I. A., Davison I. G., Tian L., Pieribone V. A., Chen J. L., Nat. Methods
2023, 20, 1095.
- {{cite key="advs7855-bib-0034" doi="10.1016/j.bpj.2020.05.019" pmid="32521239" label="34." text="34."}}  (2020). Rhee J. K., Leong L. M., Mukim M. S. I., Kang B. E., Lee S., Bilbao‐Broch L., Baker B. J., Biophys. J.
2020, 119, 1.
- {{cite key="advs7855-bib-0035" doi="10.1038/s42003-021-02675-0" pmid="34620975" label="35." text="35."}}  (2021). Rühl P., Langner J. M., Reidel J., Schönherr R., Hoshi T., Heinemann S. H., Commun. Biol.
2021, 4, 1164.
- {{cite key="advs7855-bib-0036" doi="10.3390/ijms24032435" pmid="36768759" label="36." text="36."}}  (2023). Nikolaev D. M., Mironov V. N., Shtyrov A. A., Kvashnin I. D., Mereshchenko A. S., Vasin A. V., Panov M. S., Ryazantsev M. N., Int. J. Mol. Sci.
2023, 24, 2435.
- {{cite key="advs7855-bib-0037" doi="10.1016/j.bpj.2015.07.038" pmid="26331249" label="37." text="37."}}  (2015). Brinks D., Klein A. J., Cohen A. E., Biophys. J.
2015, 109, 914.
- {{cite key="advs7855-bib-0038" doi="10.1016/j.bpj.2013.11.4493" pmid="24507604" label="38." text="38."}}  (2014). Hou J. H., Venkatachalam V., Cohen A. E., Biophys. J.
2014, 106, 639.
- {{cite key="advs7855-bib-0039" doi="10.1016/S0006-3495(02)75380-0" pmid="11751302" label="39." text="39."}}  (2002). Chen Y., Mü J. D., Ruan Q., Gratton E., Biophys. J.
2002, 82, 133.
- {{cite key="advs7855-bib-0040" doi="10.3389/fcell.2022.868143" pmid="35784472" label="40." text="40."}}  (2022). Sepehri Rad M., Cohen L. B., Baker B. J., Front. Cell Dev. Biol.
2022, 0, 1174.
- {{cite key="advs7855-bib-0041" doi="10.1038/nsmb.2768" pmid="24487958" label="41." text="41."}}  (2014). Li Q., Wanderling S., Paduch M., Medovoy D., Singharoy A., Mcgreevy R., Villalba‐Galea C. A., Hulse R. E., Roux B., Schulten K., Kossiakoff A., Perozo E., Nat. Struct. Mol. Biol.
2014, 21, 244.
- {{cite key="advs7855-bib-0042" doi="10.1016/j.bbagen.2007.06.005" pmid="17658219" label="42." text="42."}}  (2007). Teerawanichpan P., Hoffman T., Ashe P., Datla R., Selvaraj G., Biochim. Biophys. Acta, Gen. Subj.
2007, 1770, 1360.
- {{cite key="advs7855-bib-0043" doi="10.1523/ENEURO.0060-20.2020" pmid="32817120" label="43." text="43."}}  (2020). Milosevic M. M., Jang J., McKimm E. J., Zhu M. H., Antic S. D., eNeuro
2020, 7, 1.
- {{cite key="advs7855-bib-0044" doi="10.1016/j.talanta.2022.123332" pmid="35276500" label="44." text="44."}}  (2022). Kuldyushev N., Schönherr R., Coburger I., Ahmed M., Hussein R. A., Wiesel E., Godbole A., Pfirrmann T., Hoshi T., Heinemann S. H., Talanta
2022, 243, 123332.
- {{cite key="advs7855-bib-0045" pmid="34344850" label="45." text="45."}}  (2021). Ojha A., Ojha N. K., J. Biosci.
2021, 46, 78.
- {{cite key="advs7855-bib-0046" doi="10.1073/pnas.1006785107" pmid="20855598" label="46." text="46."}}  (2010). Wang X., Veruki M. L., Bukoreshtliev N. V., Hartveit E., Gerdes H. H., Proc. Natl. Acad. Sci. U. S. A.
2010, 107, 17194.
- {{cite key="advs7855-bib-0047" doi="10.1038/s41567-019-0765-4" pmid="33790984" label="47." text="47."}}  (2020). McNamara H. M., Salegame R., Al Tanoury Z., Xu H., Begum S., Ortiz G., Pourquie O., Cohen A. E., Nat. Phys.
2020, 16, 357.
- {{cite key="advs7855-bib-0048" doi="10.1152/physiol.00036.2006" pmid="17289930" label="48." text="48."}}  (2007). Sjulson L., Miesenböck G., Physiology
2007, 22, 47.
- {{cite key="advs7855-bib-0049" doi="10.7554/eLife.44522" pmid="31545164" label="49." text="49."}}  (2019). Lazzari‐Dean J. R., Gest A. M. M., Miller E. W., Elife
2019, 8, e44522.
- {{cite key="advs7855-bib-0050" pmid="9825692" label="50." text="50."}}  (1998). Wagnières G. A., Star W. M., Wilson B. C., Photochem. Photobiol.
1998, 68, 603.
- {{cite key="advs7855-bib-0051" doi="10.3389/fncel.2021.640406" pmid="33776652" label="51." text="51."}}  (2021). Stephan J., Eitelmann S., Zhou M., Front. Cell. Neurosci.
2021, 15, 640406.
- {{cite key="advs7855-bib-0052" label="52." text="52."}}  (2019). Wu L., Dong A., Dong L., Wang S. Q., Li Y., Elife
2019, 8, e43366.30638447
- {{cite key="advs7855-bib-0053" doi="10.3390/ijms22031417" pmid="33572565" label="53." text="53."}}  (2021). Danish A., Gedschold R., Hinz S., Schiedel A. C., Thimm D., Bedner P., Steinhäuser C., Müller C. E., Int. J. Mol. Sci.
2021, 22, 1417.
- {{cite key="advs7855-bib-0054" doi="10.1016/j.neuron.2015.02.033" pmid="25772189" label="54." text="54."}}  (2015). Carvalho‐de‐Souza J. L., Treger J. S., Dang B., Kent S. B. H., Pepperberg D. R., Bezanilla F., Neuron
2015, 86, 207.
- {{cite key="advs7855-bib-0055" doi="10.1016/j.bbrc.2019.07.080" pmid="31353087" label="55." text="55."}}  (2019). Ojha N. K., Jin J., Arifin J. C., Rühl P., Heinemann S. H., Biochem. Biophys. Res. Commun.
2019, 517, 297.
- {{cite key="advs7855-bib-0056" doi="10.1016/j.neuron.2017.06.049" pmid="28910617" label="56." text="56."}}  (2017). Petersen C. C. H., Neuron
2017, 95, 1266.
- {{cite key="advs7855-bib-0057" doi="10.14814/phy2.13663" pmid="29665277" label="57." text="57."}}  (2018). Ponce A., Castillo A., Hinojosa L., Martinez‐Rendon J., Cereijido M., Physiol. Rep.
2018, 6, e13663.
- {{cite key="advs7855-bib-0058" doi="10.1146/annurev-physiol-031620-091043" pmid="33106102" label="58." text="58."}}  (2021). Pitt G. S., Matsui M., Cao C., Annu. Rev. Physiol.
2021, 83, 183.
- {{cite key="advs7855-bib-0059" doi="10.1016/j.ceca.2017.07.006" pmid="28801101" label="59." text="59."}}  (2018). Humeau J., Bravo‐San Pedro J. M., Vitale I., Nuñez L., Villalobos C., Kroemer G., Senovilla L., Cell Calcium
2018, 70, 3.
- {{cite key="advs7855-bib-0060" doi="10.1155/2015/409245" pmid="25977921" label="60." text="60."}}  (2015). Tsai F. C., Kuo G. H., Chang S. W., Tsai P. J., Biomed. Res. Int.
2015, 2015, 409245.
- {{cite key="advs7855-bib-0061" doi="10.1016/j.ceb.2012.06.009" pmid="22835462" label="61." text="61."}}  (2012). McClatchey A. I., Yap A. S., Curr. Opin. Cell Biol.
2012, 24, 685.
- {{cite key="advs7855-bib-0062" doi="10.1038/nrm.2016.118" pmid="27677859" label="62." text="62."}}  (2016). Stramer B., Mayor R., Nat. Rev. Mol. Cell Biol.
2016, 18, 43.
- {{cite key="advs7855-bib-0063" doi="10.1042/BJ20081949" pmid="19143658" label="63." text="63."}}  (2009). Shcherbo D., Murphy C. S., Ermakova G. V., Solovieva E. A., Chepurnykh T. V., Shcheglov A. S., Verkhusha V. V., Pletnev V. Z., Hazelwood K. L., Roche P. M., Lukyanov S., Zaraisky A. G., Davidson M. W., Chudakov D. M., Biochem. J.
2009, 418,
- {{cite key="advs7855-bib-0064" doi="10.1016/0378-1119(95)00685-0" pmid="8707053" label="64." text="64."}}  (1996). Cormack B. P., Valdivia R. H., Falkow S., Gene
1996, 173, 33.
- {{cite key="advs7855-bib-0065" doi="10.1038/s41592-022-01488-1" pmid="35637307" label="65." text="65."}}  (2022). Mirdita M., Schütze K., Moriwaki Y., Heo L., Ovchinnikov S., Steinegger M., Nat. Methods
2022, 19, 679.
- {{cite key="advs7855-bib-0066" doi="10.1002/jcc.20084" pmid="15264254" label="66." text="66."}}  (2004). Pettersen E. F., Goddard T. D., Huang C. C., Couch G. S., Greenblatt D. M., Meng E. C., Ferrin T. E., J. Comput. Chem.
2004, 25, 1605.
- {{cite key="advs7855-bib-0067" doi="10.1074/jbc.M807657200" pmid="19098007" label="67." text="67."}}  (2009). Akerboom J., Rivera J. D. V., Rodríguez Guilbe M. M., Malavé E. C. A., Hernandez H. H., Tian L., Hires S. A., Marvin J. S., Looger L. L., Schreiter E. R., J. Biol. Chem.
2009, 284, 6455.
- {{cite key="advs7855-bib-0068" doi="10.1038/nmeth.2019" pmid="22743772" label="68." text="68."}}  (2012). Schindelin J., Arganda‐Carreras I., Frise E., Kaynig V., Longair M., Pietzsch T., Preibisch S., Rueden C., Saalfeld S., Schmid B., Tinevez J. Y., White D. J., Hartenstein V., Eliceiri K., Tomancak P., Cardona A., Nat. Methods
2012, 9, 676.
- {{cite key="advs7855-bib-0069" doi="10.1186/s13041-018-0374-7" pmid="29866136" label="69." text="69."}}  (2018). Xu F., Shi D. Q., Lau P. M., Lin M. Z., Bi G. Q., Mol. Brain
2018, 11, 32.
