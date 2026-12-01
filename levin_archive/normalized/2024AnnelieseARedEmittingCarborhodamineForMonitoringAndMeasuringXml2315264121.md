---
title: "A red-emitting carborhodamine for monitoring and measuring membrane potential"
year: "2024"
doi: "10.1073/pnas.2315264121"
source_format: "xml"
source_path: "levin_archive/papers/2024AnnelieseARedEmittingCarborhodamineForMonitoringAndMeasuring.xml"
quality: "ok"
quality_reasons: ""
---

# A red-emitting carborhodamine for monitoring and measuring membrane potential

## Abstract

Biological membrane potentials are maintained by all forms of life. In electrically excitable cells, fast changes in membrane potential drive downstream events: neurotransmitter release, contraction, or insulin secretion. The ability to monitor changes in and measure values of cellular membrane potentials is central to a mechanistic understanding of cellular physiology and disease. Traditional modes for measuring membrane potential use electrodes, which are invasive, destructive, low throughput, and ill-suited to interrogate spatial dynamics of membrane potentials. Optical methods to visualize potentials with fluorescent dyes offer a powerful complement to traditional electrode approaches. In this study, we show that a red to far-red fluorophore can both monitor changes in and measure values of membrane potential in living systems.

Membrane potential plays central roles in the physiology of all living systems. Rapid changes in membrane potential initiate neurotransmitter release in neurons ({{cite key="r1" doi="10.1038/nrn2148" pmid="17514198" label="1." text="1."}}), prompt muscle contraction in cardiomyocytes ({{cite key="r2" doi="10.1038/nature04710" pmid="16554806" label="2." text="2."}}, {{cite key="r3" doi="10.1038/nrd2112" pmid="17139288" label="3." text="3."}}), and evoke insulin secretion in pancreatic β cells ({{cite key="r4" doi="10.1038/nature04711" pmid="16554807" label="4." text="4."}}). In a related fashion, the value of the membrane potential—set largely by the difference in internal and external potassium ion concentration and the selective permeability of the plasma membrane to K+ ions—plays an outsized role in the physiology of these cell types, controlling their excitability by setting the distance to action threshold. Further, values of membrane potentials in non-electrically excitable cells may play important roles in signaling, differentiation, and cell cycle progression ({{cite key="r5" doi="10.1083/jcb.201404136" pmid="25049269" label="5." text="5."}}–{{cite key="r7" doi="10.1016/0012-1606(82)90348-7" pmid="6295851" label="7." text="7."}}). Reflecting the importance of membrane potential, some 10 to 50% of oxygen consumption is directed toward setting the “resting” membrane potential through the action of the ATP-driven Na-K exchanger ({{cite key="r8" doi="10.1152/physrev.1997.77.3.731" pmid="9234964" label="8." text="8."}}).

The primary mode of monitoring changes in and measuring values of membrane potential is patch-clamp electrophysiology. Despite the centrality of membrane potential to cellular physiology across all organ systems, electrophysiology is nonetheless invasive, low throughput, and difficult to implement across spatial scales. Electrophysiological analysis of multiple cells requires highly specialized instrumentation ({{cite key="r9" doi="10.1038/nprot.2015.019" pmid="25654757" label="9." text="9."}}, {{cite key="r10" doi="10.3791/50630" pmid="24192529" label="10." text="10."}}), and interrogation of subcellular or intracellular membranes remain largely inaccessible except in limited cases ({{cite key="r11" label="11." text="11."}}–{{cite key="r13" doi="10.1038/nprot.2006.164" pmid="17406407" label="13." text="13."}}).

To complement traditional electrode-based methods, we have been pursuing voltage-sensitive fluorophores (VoltageFluors, or VF dyes) that sense voltage via a photoinduced electron transfer (PeT)-based mechanism ({{cite key="r14" doi="10.1021/nl071163p" pmid="17880257" label="14." text="14."}}, {{cite key="r15" doi="10.1073/pnas.1120694109" pmid="22308458" label="15." text="15."}}). This approach can be adapted to a wide range of chemically synthesized fluorophores ({{cite key="r16" doi="10.1021/acs.accounts.9b00514" pmid="31834772" label="16." text="16."}}). Dyes with excitation and emission in the red region of the spectrum are especially useful, since they display lower levels of phototoxicity and minimize autofluorescence by avoiding excitation of endogenous chromophores; ({{cite key="r17" doi="10.1039/c7sc03362a" pmid="29568432" label="17." text="17."}}) have higher photostability; ({{cite key="r17" doi="10.1039/c7sc03362a" pmid="29568432" label="17." text="17."}}, {{cite key="r18" doi="10.1021/jacs.5b06644" pmid="26237573" label="18." text="18."}}) are compatible with optical indicators and actuators that use blue or green light; are well matched to commercially available powerful LEDs; and pair well with the wavelength-dependent quantum efficiency of typical sCMOS detectors, which falls off dramatically beyond 650 nm ({{cite key="r19" label="19." text="19."}}, {{cite key="r20" label="20." text="20."}}). These characteristics make VF dyes well-suited for tracking fast membrane potential changes associated with action potentials (APs) in neurons (AP duration ~2 ms) or cardiomyocytes (AP duration ~100 ms).

We previously showed that VF dyes can be used to estimate values of membrane potential ({{cite key="r21" doi="10.7554/eLife.44522" pmid="31545164" label="21." text="21."}}). Using fluorescence lifetime imaging microscopy (FLIM) to measure the fluorescence lifetime of VF dyes in cell membranes, we can estimate millivolt values of membrane potential, since fluorescence lifetime is more resistant than fluorescence intensity to variations in dye loading, fluctuations in excitation power, or bleaching ({{cite key="r22" doi="10.1021/cr900343z" pmid="20356094" label="22." text="22."}}). Our initial efforts with fluorescein-based VF2.1.Cl showed that FLIM enables membrane potential value estimation with 19× or 8× improved resolution compared to existing FLIM or ratio-based methods ({{cite key="r21" doi="10.7554/eLife.44522" pmid="31545164" label="21." text="21."}}). However, the long acquisition times required for FLIM, coupled with the blue-light excitation of VF2.1.Cl means that even low levels of phototoxicity become limiting in sensitive systems (like cardiomyocytes or neurons) ({{cite key="r23" doi="10.1021/acscentsci.1c01153" pmid="35111902" label="23." text="23."}}). Further, VF2.1.Cl has a two-component fluorescence lifetime decay, complicating analysis and requiring longer photon collection times to achieve accurate fitting, at the cost of speed and possible phototoxicity ({{cite key="r24" doi="10.1016/0003-2697(74)90312-1" pmid="4838786" label="24." text="24."}}, {{cite key="r25" label="25." text="25."}}).

Here, we describe a VF dye based on a tetramethyl carborhodamine (TMCRh) ({{cite key="r26" doi="10.1021/cb4000822" pmid="23557713" label="26." text="26."}}) scaffold. The carborhodamine indicators have red excitation and emission profiles and show high voltage sensitivity. One indicator in particular, a Carbo Rhodamine with a methoxy (OMe) wire, or CRhOMe (“chrome”), can detect rapid changes of membrane potential in hippocampal neurons with improved signal-to-noise ratio (SNR) compared to BeRST 1, our previous best in class. CRhOMe also possesses a long, monoexponential fluorescence lifetime, which is both simpler to fit and requires fewer photons for an accurate fit, dramatically improving its performance for tracking membrane potential values and changes using FLIM and allowing faster imaging. The unique photophysical properties of CRhOMe—high voltage sensitivity, long, monoexponential fluorescence lifetime (~3 ns), emission above 640 nm, and excellent photostability—substantially improve its performance compared to VF2.1.Cl in FLIM, making CRhOMe an exceptionally promising candidate for measuring membrane potential values and changes with FLIM.

## Synthesis

We synthesized three sulfonated carborhodamine fluorophores (**7**–**9**, Scheme 1) and five carborhodamine voltage indicators (**13**–**17**, Scheme 1). The synthesis of sulfonated carborhodamine fluorophores begins with the triflation of anthracenone **1** ({{cite key="r26" doi="10.1021/cb4000822" pmid="23557713" label="26." text="26."}}) with trifluoromethanesulfonic anhydride and pyridine in dichloromethane to give **2** in 50% yield (Scheme 1). Triflate **2** is then subjected to a Buchwald–Hartwig reaction with dimethylamine to yield **3** in 96% yield. This cross-coupling route was previously established to install amino groups on fluorescein derivatives to access rhodamines ({{cite key="r18" doi="10.1021/jacs.5b06644" pmid="26237573" label="18." text="18."}}, {{cite key="r26" doi="10.1021/cb4000822" pmid="23557713" label="26." text="26."}}–{{cite key="r28" doi="10.1038/nmeth.3256" pmid="25599551" label="28." text="28."}}). To install the *meso* aromatic ring bearing a sulfonate group, we followed conditions used in the synthesis of BeRST 1 ({{cite key="r18" doi="10.1021/jacs.5b06644" pmid="26237573" label="18." text="18."}}). Compound **3** is treated with triflic anhydride, then reacted with the organolithiums derived from **4**, **5**, or **6** with *n*-butyllithium in dichloromethane at −16 °C to yield sulfonated carborhodamines **7**–**9** in 13 to 17% yields (Scheme 1). Sulfonated carborhodamines **8** and **9** are then subjected to a Heck reaction with styrenes **10**, **11**, or **12** to yield TMCRh voltage indicators **14**–**17** and **13** (R3 = R4 = H), which lacks the alkyl-substituted aniline required for voltage sensitivity ({{cite key="r29" doi="10.1039/d0cb00152j" pmid="34212146" label="29." text="29."}}).

## Spectroscopic Characterization

We examined the photophysical properties of the TMCRh fluorophore **7** and dyes **13**–**17**. Sulfonated TMCRh **7** displays a λmax of 610 nm in both methanol (ε = 129,000 M−1 cm−1) and EtOH with 0.1% TFA (ε = 125,000 M−1 cm−1) and an 11-nm shift in aqueous buffer with a λmax of 621 nm (ε = 129,000 M−1 cm−1, PBS (Phosphate Buffered Saline), pH 7.4, with 0.1% sodium dodecyl sulfate (SDS), above the critical micelle concentration for phosphate buffered solutions) ({{cite key="r30" label="30." text="30."}}) (*SI Appendix*, Fig. S1). In alcoholic solvents, the λem is 633 nm, and in aqueous buffer, the λem is 641 nm. Sulfonation of TMCRh shifts absorbance and emission to the blue by ~16 nm compared to carboxylated tetramethylcarborhodamine ({{cite key="r28" doi="10.1038/nmeth.3256" pmid="25599551" label="28." text="28."}}). We observed a similar bathochromic shift for the comparison between sulfonated carbofluoresceins ({{cite key="r31" doi="10.1021/jacs.9b01261" pmid="30978010" label="31." text="31."}}) and carboxy-substituted carbofluoresceins ({{cite key="r26" doi="10.1021/cb4000822" pmid="23557713" label="26." text="26."}}).

The TMCRh voltage indicator derivatives **13**–**17** display similar spectral profiles in an aqueous buffer with a λmax of 622 nm and a λem of 641 nm (Table 1, Fig. 1, and *SI Appendix*, Fig. S1). Fluorescence quantum yields (Φ) for putative voltage reporters **14**–**17** are low (0.038 to 0.096), while the voltage insensitive TMCRhZero ({{cite key="r13" doi="10.1038/nprot.2006.164" pmid="17406407" label="13." text="13."}}) is much higher (Φ = 0.62), comparable to the TMCRh fluorophore **7** alone (Φ = 0.71). The 6- to 18-fold decrease in Φ for **14**–**17** compared to **13** indicates a high degree of PeT from the aniline donor to the fluorophore.

## Voltage Sensitivity in HEK cells

All aniline-containing voltage reporter derivatives ({{cite key="r14" doi="10.1021/nl071163p" pmid="17880257" label="14." text="14."}}–{{cite key="r17" doi="10.1039/c7sc03362a" pmid="29568432" label="17." text="17."}}) stain cellular membranes and show Vmem sensitivity in HEK293T cells (Fig. 1 *C* and *D* and *SI Appendix*, Figs. S1 and S2). TMCRh voltage indicators with the unsubstituted wire (**14**, **16**, R3 = H) display lower voltage sensitivity than their corresponding OMe-substituted wire counterparts (**15**, **17**, R3 = OMe). Compound **15** has a voltage sensitivity of 18% ± 2% ΔF/F per 100 mV and its isomer **17** has a voltage sensitivity of 9% ± 2% ΔF/F per 100 mV. We observe the highest voltage sensitivity in **15** and no voltage sensitivity in TMCRhZero **13** (0.3 ± 0.1%). The improved voltage sensitivity of the OMe-substituted indicators ({{cite key="r15" doi="10.1073/pnas.1120694109" pmid="22308458" label="15." text="15."}}, {{cite key="r17" doi="10.1039/c7sc03362a" pmid="29568432" label="17." text="17."}}) compared to unsubstituted indicators ({{cite key="r14" doi="10.1021/nl071163p" pmid="17880257" label="14." text="14."}}, {{cite key="r16" doi="10.1021/acs.accounts.9b00514" pmid="31834772" label="16." text="16."}}) is similar to the trends for rhodamine-based voltage reporters (RhoVRs) ({{cite key="r32" doi="10.1021/jacs.6b05672" pmid="27428174" label="32." text="32."}}, {{cite key="r33" doi="10.1021/acscentsci.8b00422" pmid="30410975" label="33." text="33."}}). One difference between RhoVRs and the current indicators is that, for RhoVRs, the dyes with a *meta* configuration between the fluorophore and wire are the most sensitive; ({{cite key="r32" doi="10.1021/jacs.6b05672" pmid="27428174" label="32." text="32."}}, {{cite key="r33" doi="10.1021/acscentsci.8b00422" pmid="30410975" label="33." text="33."}}) whereas this is not the case for the current carborhodamine indicators. Because of its superior ΔF/F, we selected compound **15**, a Carbo Rhodamine with a OMe wire, or CRhOMe (chrome), for further investigation in subsequent experiments, including fluorescence lifetime imaging studies, along with TMCRhZero as a voltage-insensitive control compound.

## Performance in Neurons

CRhOMe **15** stains cell membranes of dissociated rat hippocampal neurons and reports spontaneous APs from multiple cells (Fig. 2). Field stimulation of neurons labeled with CRhOMe reveals that CRhOMe responds to evoked APs with a voltage sensitivity of 8.2% ± 1.7 (1.85 W/cm−2; SNR = 22 ± 2, *n* = 22 cells, *SI Appendix*, Fig. S3). When comparing **15** to BeRST 1 using minimal light power (0.93 W/cm−2), CRhOMe reported evoked APs with 8.4% ± 0.3% and SNR = 13 ± 0.4 (*n* = 50 cells), comparable or better than BeRST 1, which responded to evoked APs with 11% ± 0.7% and SNR = 9 ± 0.5 (*n* = 21 cells, Fig. 2 and *SI Appendix*, Fig. S4). At all light powers examined, CRhOMe has significantly higher SNR than BeRST 1 (*P* = 0.024, paired *t* test) and a trend toward a lower nominal ΔF/F (9% vs. 11%, *P* = 0.068, paired *t* test, Fig. 2 and *SI Appendix*, Fig. S4). CRhOMe shows excellent resistance to photobleaching, comparable to BeRST 1, the existing best-in-class (*SI Appendix*, Fig. S4) ({{cite key="r34" doi="10.1523/ENEURO.0060-20.2020" pmid="32817120" label="34." text="34."}}). At higher light powers, around 13 W/cm2, or approximately 10× higher than that used for routine neuronal imaging in our lab ({{cite key="r35" doi="10.3389/fnins.2021.643859" pmid="34054405" label="35." text="35."}}), both BeRST 1 and CRhOMe display the previously reported phototoxicity associated with extended illumination (*SI Appendix*, Fig. S4 *G* and *H*).

## Lifetime Studies in Cells

We recorded the time-resolved fluorescence decay of the TMCRh fluorophore **7** (1 µM in water) with time-correlated single photon counting (TCSPC) FLIM on a point scanning confocal microscope. The time-resolved fluorescence decay was well described by a single exponential model and exhibited a lifetime of 3.06 ± 0.02 ns (mean ± SEM of 16 measurements, *SI Appendix*, Fig. S5). We then measured the fluorescence lifetime of CRhOMe in living cells (Fig. 3*A*), which was also well described by a single exponential decay. We observe a mean lifetime of 2.57 ± 0.01 ns in HEK293T at rest (mean ± SEM of 132 cell groups) and a mean lifetime of 2.60 ± 0.02 ns in serum-starved A431 cells (mean ± SEM of 18 cell groups). For the voltage-insensitive control compound TMCRhZero in HEK293T (*SI Appendix*, Fig. S7), we again observe a single exponential decay with a lifetime of 3.70 ± 0.01 (mean ± SEM of 103 cell groups). Lifetime data collected with different instruments or at different excitation wavelengths give the same resting lifetime potentials in HEK293T cells (*SI Appendix*, Fig. S6).

As a comparison, we also investigated the fluorescence lifetime in HEK293T cells of our existing best-in-class far-red VF, BeRST 1. Unlike CRhOMe, BeRST 1 is not well described by a single exponential decay (*SI Appendix*, Fig. S5*B*) and was instead fit with a two-component exponential decay. We report its lifetime as the amplitude-weighted average of the two lifetime components, as we have done for previous green VoltageFluors in FLIM ({{cite key="r21" doi="10.7554/eLife.44522" pmid="31545164" label="21." text="21."}}). In HEK293T cells, BeRST 1 exhibits a weighted average lifetime of 1.80 ± 0.01 ns (mean ± SEM of 56 cell groups). This one-component decay for CRhOMe is a critical advantage in FLIM studies. Simpler, one-component decay models can be confidently fit with at least an order of magnitude fewer photons than more complicated multi-component models ({{cite key="r36" label="36." text="36."}}, {{cite key="r37" doi="10.1364/OE.27.021239" pmid="31510207" label="37." text="37."}}). Error analysis on simulated, ideal fluorophores shows that for a monoexponential decay, a relative error of 6% can be achieved with as few as 400 photons—under the same conditions, a bi-exponential decay requires 10,000 to 20,000 photons to achieve the same accuracy ({{cite key="r37" doi="10.1364/OE.27.021239" pmid="31510207" label="37." text="37."}}). Because of its monoexponential decay, CRhOMe FLIM data can therefore be acquired faster and with lower phototoxicity than either BeRST 1 or our previously studied green VoltageFluors, due to the lower number of photons required to reliably perform lifetime fitting ({{cite key="r36" label="36." text="36."}}, {{cite key="r37" doi="10.1364/OE.27.021239" pmid="31510207" label="37." text="37."}}).

We additionally measured lifetimes across a range of dye loading concentrations for both CRhOMe and BeRST 1 to look for a concentration-dependent decrease in τfl (*SI Appendix*, Fig. S7), which we previously observed with green VoltageFluors ({{cite key="r21" doi="10.7554/eLife.44522" pmid="31545164" label="21." text="21."}}, {{cite key="r29" doi="10.1039/d0cb00152j" pmid="34212146" label="29." text="29."}}). All subsequent experiments were conducted at concentrations below the point where concentration quenching was observed (approximately 500 nM in HEK293T culture, with most experiments done at 300 nM dye).

## Calibration of CRhOMe in Cells with Electrophysiology and Gramicidin Treatment

We generated a voltage-τfl calibration using whole-cell, patch-clamp electrophysiology, and simultaneous FLIM imaging to determine the voltage dependence of CRhOMe fluorescence lifetime. HEK293T cells were treated with 300 nM CRhOMe and then voltage-clamped at −80, −40, 0, +40, and +80 mV, and the fluorescence lifetime was recorded. Individual measurements demonstrate a linear response of lifetime to changes in voltage (Fig. 3 *B* and *C*). Consistent responses among individual measurements allow for the development of an average calibration to represent the overall expected change in lifetime (in ps) per change in voltage (in mV). In HEK293T cells, CRhOMe exhibits a sensitivity (slope of the calibration) of 3.09 ± 0.09 ps/mV, with a lifetime at 0 mV (the y-intercept of the calibration) of 2.71 ± 0.03 ns. Applying this calibration to our measured lifetime of HEK293T cells at rest, the mean resting membrane potential across all measurements is −41.0 ± 3.5 mV (*SI Appendix*, Fig. S6*C*, mean ± SEM), consistent with previous FLIM-based optical estimates of HEK293T resting potential values determined with VF2.1.Cl (−47 ± 5 mV) ({{cite key="r21" doi="10.7554/eLife.44522" pmid="31545164" label="21." text="21."}}) or electrophysiological measurements ({{cite key="r38" doi="10.1111/j.1742-4658.2006.05614.x" pmid="17288552" label="38." text="38."}}–{{cite key="r40" doi="10.1016/j.bpj.2010.07.027" pmid="20858415" label="40." text="40."}}), which range from −52 mV ({{cite key="r39" doi="10.1371/journal.pone.0008602" pmid="20066046" label="39." text="39."}}) to −35 mV ({{cite key="r40" doi="10.1016/j.bpj.2010.07.027" pmid="20858415" label="40." text="40."}}) [average is −44 mV ({{cite key="r21" doi="10.7554/eLife.44522" pmid="31545164" label="21." text="21."}})]. The voltage-insensitive control compound, TMCRhZero, does not exhibit a change in lifetime to an applied voltage (*SI Appendix*, Fig. S8).

To provide a secondary, non-electrophysiological calibration for systems where electrophysiology may be impractical, we turned to the Na+/K+ ionophore gramicidin ({{cite key="r41" doi="10.1016/j.bbamem.2007.05.011" pmid="17572379" label="41." text="41."}}) (*SI Appendix*, Figs. S9 and S10). Because it increases the permeability to both Na+ and K+, we expect that gramicidin will depolarize cellular Vmem to approximately 0 mV. In HEK293T cells treated with 500 ng/mL gramicidin, the fluorescence lifetime of CRhOMe rose to 2.74 ± 0.09 ns (mean ± SD of 111 cell groups), which matches the 0 mV τfl of 2.71 ns determined by patch clamp calibration. We observed a similar increase in fluorescence lifetime in serum-starved A431 cells treated with gramicidin (*SI Appendix*, Fig. S9), whereas we observe minimal change in the fluorescence lifetime of TMCRhZero in gramicidin-treated HEK293T (*SI Appendix*, Fig. S10). Serum-starved A431 cells showed an increase in lifetime of about 215 ps from 2.61 ± 0.09 ns (mean ± SD of 27 cell groups) to 2.83 ± 0.06 ns (mean ± SD of 26 cell groups). Assuming that gramicidin treatment brings these cells to a Vm of zero and that the Vm of the cells is near the reported mean (−64 mV for A431 cells) ({{cite key="r42" pmid="3484478" label="42." text="42."}}), this suggests a sensitivity of approximately 3.5 ps/mV. This value is similar to the sensitivity determined by electrophysiology in HEK293T cells, with the slight disagreement likely due to either cell-type dependence of the calibration or errors in our assumptions about A431 Vm before and after gramicidin treatment. These data suggest that gramicidin may be appropriate for creating a reference point for calibrations in cell lines where a ground-truth patch clamping experiment is not feasible, although it requires assumptions about the resting Vm of cells and ability of gramicidin to fully zero the value of Vm.

The magnitude of CRhOMe lifetime to changes in Vmem is comparable to that of VF2.1.Cl (previously reported sensitivity 3.5 ps/mV, 0 mV lifetime 1.77 ns in HEK293T) ({{cite key="r21" doi="10.7554/eLife.44522" pmid="31545164" label="21." text="21."}}). The sensitivity of VF2.1.Cl in lifetime is the highest reported for a VF to date, despite the presence of probes with higher fractional voltage sensitivity (ΔF/F) ({{cite key="r29" doi="10.1039/d0cb00152j" pmid="34212146" label="29." text="29."}}). CRhOMe’s high sensitivity, combined with its attractive spectral properties and single component decay, indicated that CRhOMe would be a superior choice for FLIM quantification than the previously reported VF2.1.Cl or BeRST 1. We therefore investigated applications of CRhOMe lifetime as a reporter of absolute Vm.

## Monitoring EGF (Epidermal Growth Factor)-Induced Hyperpolarization in A431 Cells

A key advantage of red-shifted voltage sensors is the ability to record for long periods of time with low phototoxicity. To evaluate CRhOMe FLIM in this context, we recorded the response of serum-starved A431 cells to re-introduction of EGF (500 ng/mL) for 15 min. We previously performed this experiment with the green VoltageFluor VF2.1.Cl ({{cite key="r21" doi="10.7554/eLife.44522" pmid="31545164" label="21." text="21."}}). Using VF2.1.Cl, we were able to make six, intermittent Vmem measurements within a 15-min time window, with each measurement lasting 30 s. These previous experiments revealed a hyperpolarizing response to EGF stimulation, facilitated by the kinase activity of EGFR, dependent on internal Ca2+ release, and mediated by the action of the Ca2+-activated K+ channel, KCa3.1 ({{cite key="r21" doi="10.7554/eLife.44522" pmid="31545164" label="21." text="21."}}).

Using CRhOMe as a voltage indicator, we were able to record continuously for 15 min, with each measurement lasting 5 s across a field of view 1.5 fold larger than the VF2.1.Cl study (Fig. 4 and *SI Appendix*, Fig. S11) for a total of ~180 Vmem measurements, compared to 6 measurements with VF2.1.Cl, an order of magnitude increase in total imaging time. In EGF-treated samples, we observe an immediate lifetime decrease of 75 ps on average (approximately a 21 mV change based on the gramicidin calibration discussed above) with a steady return to baseline that did not complete within 15 min (Fig. 4), consistent with the expected hyperpolarization ({{cite key="r21" doi="10.7554/eLife.44522" pmid="31545164" label="21." text="21."}}). Samples treated with imaging buffer vehicle show no change in τfl of CRhOMe (Fig. 4*A*). The control TMCRhZero displayed a steady, slight shortening of the lifetime (Fig. 4*D*), which was identical when treated with either vehicle or EGF. The spatial distribution of lifetime values in both vehicle and EGF-treated cells is intriguing and hints at the possibility of heterogenous Vmem distributions in otherwise “uniform” populations of cells that have been reported elsewhere ({{cite key="r43" doi="10.1038/s41567-019-0765-4" pmid="33790984" label="43." text="43."}}).

## FLIM to Monitor Cardiac APs

To demonstrate the improved temporal resolution and stability to motion of our absolute Vmem sensing platform, we monitored the τfl of spontaneously beating human-induced pluripotent stem cell–derived cardiomyocytes (hiPSC-CMs). Upon loading CRhOMe or TMCRhZero into iCM monolayers, we observed membrane-localized fluorescence (Fig. 5 and *SI Appendix*, Fig. S12). Because we are using a confocal pinhole larger than 1 airy unit to maximize photon count, some regions of the membrane appear as flat sheets where they traverse the optical section at a near-horizontal angle.

The AP in iCMs is typically on the order of 500 ms in duration. Intensity-based Vmem imaging techniques in cardiomyocytes generally use sampling rates between 50 and 500 Hz ({{cite key="r44" doi="10.1152/ajpheart.00793.2015" pmid="27199128" label="44." text="44."}}–{{cite key="r46" doi="10.1021/acschembio.8b00978" pmid="30735344" label="46." text="46."}}). but fluorescence lifetime imaging studies in other systems rarely exceed frame rates of 0.1 Hz. Using TCSPC FLIM, we acquired a raw lifetime data stream at 40 Hz (25 ms acquisition per frame). We binned successive pairs of frames to produce a final recording with a 20 Hz frame rate (Fig. 5*D* and *SI Appendix*, Fig. S13). Because of CRhOMe’s high brightness and photostability, the limiting factor in the achievable frame rate was the speed at which the TCSPC electronics could process photons (the pile-up limit). We did not observe phototoxicity to the sample or drift in the lifetime; this is consistent with our ability to acquire continuously for 15 min in A431 cells (Fig. 4).

We observed a stable lifetime baseline and consistent AP morphology throughout all optical recordings (*SI Appendix*, Fig. S13). We used TMCRhZero to further verify that lifetime is insensitive to motion artifacts from the iCM contraction. Recordings with the voltage-insensitive TMCRhZero derivative are stable throughout the acquisition, despite normal contraction of the iPSCs (*SI Appendix*, Fig. S14).

In contrast to the stability of the lifetime recording, the photon count (fluorescence intensity) from cardiomyocytes shows both a variable baseline and a variable AP waveform (Fig. 5*C* and *SI Appendix*, Fig. S13*B*), presumably from motion artifacts as the cardiomyocytes contract. Even though all wells and fields of view were loaded with the same concentration of dye (500 nM), the baseline intensity varied widely between recordings (*SI Appendix*, Fig. S13*B*). Differences in the amount of membrane in the field of view (Fig. 5*A*), as well as differences in focal plane, are likely responsible for this. Normalizing the photon count into relative fluorescence units (Fig. 5*C* and *SI Appendix*, Fig. S13*C*), as is common with fluorescence intensity imaging, did not fully resolve these artifacts in either baseline drift or AP morphology.

Using CRhOMe fluorescence lifetime as a proxy for absolute Vmem, we cataloged the AP amplitude, resting τ, and peak τ across 40 iCM recordings (Fig. 5*E* and *SI Appendix*, Figs. S13*D* and S15). We observe a consistent lifetime change of 0.394 ± 0.004 ns (mean ± SEM of 40 recordings across two differentiations). Resting τ (2.37 ± 0.01 ns) and peak τ (2.76 ± 0.01 ns) were somewhat more variable than the AP amplitude for these cells. Because of difficulties associated with electrophysiology in beating sheets of cardiomyocytes, we first attempted to apply the calibration from HEK293T cells to convert these lifetime changes to Vm. Unfortunately, the sensitivity measured in HEK293T cells (3.1 ps/mV) translates to a non-physical AP amplitude of around 127 mV in cardiomyocytes, based on an average lifetime change of 0.394 ns for each AP. iCM APs are approximately 100 mV in amplitude, although they may range from 80 to 113 mV depending on differentiation conditions ({{cite key="r47" doi="10.1152/ajpheart.00694.2011" pmid="21890694" label="47." text="47."}}–{{cite key="r50" doi="10.3390/ijms18091873" pmid="28867785" label="50." text="50."}}). The discrepancy between this value and the reported iCM AP amplitudes could be due to the previously observed slight dependence of VoltageFluor lifetime sensitivity on cell type ({{cite key="r21" doi="10.7554/eLife.44522" pmid="31545164" label="21." text="21."}}). We attempted a gramicidin-based calibration in cardiomyocytes, but we found that the ionophore was toxic to cells before Vmem became fully depolarized. A future electrophysiological calibration to relate CRhOMe lifetime to a known voltage in iCMs will enable a more quantitative analysis.

To push the temporal resolution of CRhOMe FLIM further, we treated iCMs with the β adrenoreceptor agonist isoproterenol, which increases beat rate (Fig. 5*D*) ({{cite key="r51" doi="10.1038/s41551-022-00884-4" pmid="35478228" label="51." text="51."}}) Under these conditions, we observed spontaneous APs at approximately twice the frequency (~1.2 Hz vs. ~0.6 Hz). Even with this more rapid activity, we were able to record the full AP waveform and a consistent baseline τ. As expected with an increase in beat rate, AP duration shortened in isoproterenol-treated cells. AP amplitude appeared slightly smaller than in treated cells, and baseline τ remained unchanged (Fig. 5*D*). The robustness of the CRhOMe FLIM signal during this treatment suggests that this could be a useful approach for interrogating cardiomyocyte voltage signaling under perturbation or throughout differentiation.

## Outlook/Conclusion

We developed a VF dye, CRhOMe, which provides red to far-red excitation and emission and improved SNR compared to our previous best-in-class BeRST 1 indicator, owing in part to its blue-shifted excitation and emission, which is a better match for excitation sources and peak camera sensitivity. CRhOMe also possesses a monoexponential fluorescence lifetime decay, which substantially simplifies its use in FLIM, requiring fewer photons for an accurate fit ({{cite key="r36" label="36." text="36."}}, {{cite key="r37" doi="10.1364/OE.27.021239" pmid="31510207" label="37." text="37."}}). This last point will benefit the use of FLIM in photon-starved applications, for example, high-speed FLIM imaging of voltage or imaging from cellular structures smaller than a cell body.

Used in fluorescence intensity mode, CRhOMe enables imaging of AP dynamics in single trials in hippocampal neurons with improved SNR compared to BeRST 1. Used in lifetime mode, CRhOMe reports on physiological plasma membrane hyperpolarization induced by EGF-mediated signaling in mammalian cells with 15 min of continuous illumination, a >fivefold improvement over the first-generation VF-FLIM. CRhOMe is well tolerated in sensitive samples, and coupled with its brightness, fast response time, and monoexponential fluorescence lifetime decay, this allows tracking of cardiac AP dynamics in hiPSC-CMs, in both intensity and lifetime mode. Lifetime imaging of AP dynamics eliminates artifacts associated with moving cells and opens the door to future optical determination of resting membrane potential values in excitable cells. In our current implementation, the FLIM hardware, not the fluorophore, limits the maximum acquisition speed; combining CRhOMe with emerging methods for fast FLIM microscopy ({{cite key="r52" doi="10.1126/science.adf9725" pmid="37347862" label="52." text="52."}}) would enable even greater acquisition speeds. Overall, CRhOMe is a promising VF dye for the resolution and quantification of membrane potentials in both excitable and non-excitable cells.

## Materials and Methods

Detailed experimental procedures are described in *SI Appendix*. Experimental details for *Fluorescence Microscopy*, *FLIM Acquisition*, *Image Analysis*, *Fitting*, *Spectroscopic Characterization*, *Synthetic Procedures*, and *Supporting Characterization Data* are all included in the *SI Appendix*. All compounds and dyes were synthesized and purified using standard synthetic organic chemistry manipulations. These manipulations are described in detail in *SI Appendix*. Key points are summarized, below.

## Chemical Synthesis and Characterization.

Chemical reagents and solvents (anhydrous) were purchased from commercial suppliers and used without further purification. All reactions were carried out in flame-dried flasks sealed with septa and conducted under a nitrogen atmosphere. Thin layer chromatography (TLC) (silica gel, F254, 250 mm) was performed on precoated TLC glass plates and was visualized by fluorescence quenching under UV light. Flash column chromatography was performed on Silicycle Silica Flash F60 (230 to 400 Mesh) using a forced flow of air at 0.5 to 1.0 bar. NMR spectra were recorded on a Bruker AVB-400 MHz, or at the QB3 Central California 900 MHz NMR Facility. Chemical shifts (δ) are expressed in parts per million (ppm) and are referenced to CDCl3 (7.26 ppm, 77.0 ppm) or CD3OD (3.31 ppm, 49.0 ppm). Coupling constants are reported as Hertz (Hz). Splitting patterns are indicated as follows: s, singlet; d, doublet; t, triplet; q, quartet; dd, doublet of doublet; m, multiplet.

High-resolution mass spectra (ESI, EI) were measured by the QB3/Chemistry mass spectrometry service at University of California, Berkeley. High-performance liquid chromatography (HPLC) and low-resolution ESI Mass Spectrometry were performed on an Agilent Infinity 1200 analytical instrument coupled to an Advion CMS-L ESI mass spectrometer. The column used for the analytical HPLC was Phenomenex Luna 5 μm C18(2) (4.6 mm I.D. × 150 mm) with a flow rate of 1.0 mL/min. The mobile phases were MQ-H2O with 0.05% trifluoroacetic acid (eluent A) and HPLC grade MeCN with 0.05% trifluoroacetic acid (eluent B). Absorbance signals were monitored at 254, 380, 450, 615, and 650 nm.

## Materials.

Dyes were stored either as solids at room temperature or as 1 mM stock solutions in dimethylsulfoxide (DMSO) at −20 °C. All stock concentrations were determined via the absorbance of the carborhodamine chromophore using a 2501 Spectrophotometer (Shimadzu).

EGF (Peprotech) was made up as a 1 mg/mL stock solution in water and stored at −80 °C. Gramicidin (Sigma-Aldrich) was purchased as a mixture of A, B, C, and D from *Bacillus brevis*. Then, 1 µg/mL stocks of gramicidin were made up in DMSO and stored at −20 °C. Isoproterenol was a gift from the Healy lab at UC Berkeley and was stored as a 10 mM stock in DMSO at −20 °C.

## Cell Culture.

## Immortalized cell line culture.

HEK293T and A431 cells were obtained from the UC Berkeley Cell Culture Facility. Both cell lines were verified by short tandem repeat profiling and were tested routinely for mycoplasma. Cell lines were discarded after 25 passages. Cells were maintained in complete Dulbecco’s modified Eagle’s medium (DMEM, Gibco, Thermo Fisher Scientific) supplemented with 4.5 g/L glucose, 2 mM GlutaMAX (Gibco), and 10% fetal bovine serum (FBS, Seradigm) in a 37 °C humidified incubator at 5% CO2. Cells were passaged into fresh complete media every few days following dissociation with trypsin-EDTA (Gibco, 0.05% for HEK293T, 0.25% for A431). Residual trypsin was removed from A431 cells by centrifugation for 5 min at 300 × g.

For imaging experiments, cells were plated onto prepared poly-D-lysine (PDL)-coated coverslips. Coverslips (#1.5, either 12 mm or 25 mm diameter, Electron Microscopy Sciences) were acid washed for 2 to 5 h in 1 M HCl. Coverslips were then washed three times overnight in 100% ethanol, followed by three times overnight in MilliQ (Millipore) purified water. Coverslips were sterilized by heating for 2 to 3 h in a glassware oven to 150 °C. Prior to seeding of cells, coverslips were incubated in 1× PDL (Sigma-Aldrich, made as a 0.1 mg/mL solution in phosphate-buffered saline with 10 mM Na3BO4) for 1 to 10 h and then washed twice with sterile water and twice with 1× Dulbecco’s PBS (Gibco).

For probe loading and gramicidin treatment experiments, HEK293T were seeded onto prepared coverslips in complete DMEM at a density of 42 to 52 × 103 cells per cm2 (in a 6-well or 24-well tissue culture plate, Corning) and imaged approximately 24 h after plating. For electrophysiology experiments, HEK293T were seeded at 26,000 cells/cm2 in low glucose DMEM (Gibco; 1 g/L glucose, 1 mM sodium pyruvate, 2 mM GlutaMAX, 10% FBS) and used 12 to 24 h after plating.

A431 cells were serum-deprived prior to use. Two days before imaging experiments, cells were trypsinized and suspended in complete media with 10% FBS. The cells were then spun down for 5 min at 500 × g and resuspended in low serum DMEM (4.5 g/L glucose, 2 mM GlutaMAX, 2% FBS). Cells were then seeded onto PDL-coated glass coverslips at a density of 83,000 cells/cm2 in the low serum DMEM. In addition, 3.5 to 5.5 h prior to imaging, medium was exchanged for serum-free DMEM (4.5 g/L glucose, 2 mM GlutaMAX). Cells were loaded with dye after 4 to 5.5 h in the serum-free media.

## Supplementary Material

Appendix 01 (PDF)

## Acknowledgments

We acknowledge the support from the NIH (R01NS098088) and the DOE (DE-SC0023184, DE-SC0020338). A.M.M.G., and S.C.B. were supported, in part, by a training grant from the NIH (T32GM066698). S.K.Y.-W. was supported, in part, by a training grant from the NIH (T32GM008295). J.R.L.-D. was supported by the NSF Graduate Research Fellowship Program. G.O. was supported by a Gilliam Fellowship from HHMI. FLIM experiments were performed at the CRL Molecular Imaging Center, RRID:SCR_017852, at UC Berkeley, supported by the NIH (S10OD025063). We thank the C. Chang lab for use of their FLIM microscope. We thank Holly Aaron and Feather Ives for expert technical assistance, advice, and support.

## Author contributions

A.M.M.G., J.R.L.-D., G.O., S.K.Y.-W., and E.W.M. designed research; A.M.M.G., J.R.L.-D., G.O., S.K.Y.-W., and S.C.B. performed research; J.R.L.-D. and G.O. contributed new reagents/analytic tools; A.M.M.G., J.R.L.-D., G.O., S.K.Y.-W., and E.W.M. analyzed data; and A.M.M.G., J.R.L.-D., G.O., S.K.Y.-W., and E.W.M. wrote the paper.

## Competing interests

The authors declare no competing interest.

## Footnotes

This article is a PNAS Direct Submission.

## Data, Materials, and Software Availability

All study data are included in the article and/or *SI Appendix*.

## Supporting Information

## References

Bean B. P., The action potential in mammalian central neurons. Nat. Rev. Neurosci.
8, 451–465 (2007).2.Sanguinetti M. C., Tristani-Firouzi M., hERG potassium channels and cardiac arrhythmia. Nature
440, 463–469 (2006).3.Nattel S., Carlsson L., Innovative approaches to anti-arrhythmic drug therapy. Nat. Rev. Drug Discov.
5, 1034–1049 (2006).4.Nichols C. G., KATP channels as molecular sensors of cellular metabolism. Nature
440, 470–476 (2006).5.Huang X., Jan L. Y., Targeting potassium channels in cancer. J. Cell Biol.
206, 151–162 (2014).6.Sempou E., et al. , Membrane potential drives the exit from pluripotency and cell fate commitment via calcium and mTOR. Nat. Commun.
13, 6681 (2022).7.Tsuchiya W., Okada Y., Membrane potential changes associated with differentiation of enterocytes in the rat intestinal villi in culture. Dev. Biol.
94, 284–290 (1982).8.Rolfe D. F., Brown G. C., Cellular energy utilization and molecular origin of standard metabolic rate in mammals. Physiol. Rev.
77, 731–758 (1997).9.Wang G., et al. , An optogenetics- and imaging-assisted simultaneous multiple patch-clamp recording system for decoding complex neural circuits. Nat. Protocols
10, 397–412 (2015).10.Perin R., Markram H., A computer-assisted multi-electrode patch-clamp system. J. Vis. Exp.
80, 50630 (2013).11.Hodgkin A. L., Huxley A. F., Action potentials recorded from inside a nerve fibre. Nature
144, 710–711 (1939).12.Hoffman D. A., Magee J. C., Colbert C. M., Johnston D., K+ channel regulation of signal propagation in dendrites of hippocampal pyramidal neurons
Nature
387, 869–875 (1997).13.Davie J. T., et al. , Dendritic patch-clamp recording. Nat. Protocols
1, 1235–1247 (2006).14.Li L.-S., Fluorescence probes for membrane potentials based on mesoscopic electron transfer. Nano Lett.
7, 2981–2986 (2007).15.Miller E. W., et al. , Optically monitoring voltage in neurons by photo-induced electron transfer through molecular wires. Proc. Natl. Acad. Sci. U.S.A.
109, 2114–2119 (2012).16.Liu P., Miller E. W., Electrophysiology, unplugged: Imaging membrane potential with fluorescent indicators. Acc. Chem. Res.
53, 11–19 (2020).17.Jun Y. W., Kim H. R., Reo Y. J., Dai M., Ahn K. H., Addressing the autofluorescence issue in deep tissue imaging by two-photon microscopy: The significance of far-red emitting dyes. Chem. Sci.
8, 7696–7704 (2017).18.Huang Y. L., Walker A. S., Miller E. W., A photostable silicon rhodamine platform for optical voltage sensing. J. Am. Chem. Soc.
137, 10767–10776 (2015).19.Fowler B., et al. , A 5.5Mpixel 100 frames/sec wide dynamic range low noise CMOS image sensor for scientific applications. SPIE: 2010, E. Bodegom, V. Nguyen, Eds. (SPIE - The International Society for Optical Engineering, Bellingham, WA, 2010), p. 7536.20.Fullerton S., Bennett K., Toda E., Takahashi T., Optimization of precision localization microscopy using CMOS camera technology. SPIE: 2012, J. Enderlein, Z. K. Gryczynski, R. Erdmann, F. Koberling, I. Gregor, Eds. (SPIE - The International Society for Optical Engineering, Bellingham, WA, 2012), p. 8228.21.Lazzari-Dean J. R., Gest A. M. M., Miller E. W., Optical estimation of absolute membrane potential using fluorescence lifetime imaging. eLife
8, e44522 (2019).22.Berezin M. Y., Achilefu S., Fluorescence lifetime measurements and biological imaging. Chem. Rev.
110, 2641–2684 (2010).23.Grenier V., et al. , Molecular prosthetics for long-term functional imaging with fluorescent reporters. ACS Central Sci.
8, 118–121 (2022).24.Grinvald A., Steinberg I. Z., On the analysis of fluorescence decay kinetics by the method of least-squares. Anal. Biochem.
59, 583–598 (1974).25.Fišerová E., Kubala M., Mean fluorescence lifetime and its error. J. Luminescence
132, 2059–2064 (2012).26.Grimm J. B., et al. , Carbofluoresceins and carborhodamines as scaffolds for high-contrast fluorogenic probes. ACS Chem. Biol.
8, 1303–1310 (2013).27.Grimm J. B., Lavis L. D., Synthesis of rhodamines from fluoresceins using Pd-catalyzed C-N cross-coupling. Org. Lett.
13, 6354–6357 (2011).28.Grimm J. B., et al. , A general method to improve fluorophores for live-cell and single-molecule microscopy. Nat. Methods
12, 244–250 (2015).29.Boggess S. C., et al. , Fluorescence lifetime predicts performance of voltage sensitive fluorophores in cardiomyocytes and neurons. RSC Chem. Biol.
2, 248–258 (2021).30.Fuguet E., Ràfols C., Rosés M., Bosch E., Critical micelle concentration of surfactants in aqueous buffered and unbuffered systems. Anal. Chim. Acta
548, 95–100 (2005).31.Ortiz G., Liu P., Naing S. H. H., Muller V. R., Miller E. W., Synthesis of sulfonated carbofluoresceins for voltage imaging. J. Am. Chem. Soc.
141, 6631–6638 (2019).32.Deal P. E., Kulkarni R. U., Al-Abdullatif E. W., Miller, ISomerically pure tetramethylrhodamine voltage reporters. J. Am. Chem. Soc.
138, 9085–9088 (2016).33.Kulkarni R. U., et al. , In vivo two-photon voltage imaging with sulfonated rhodamine dyes. ACS Central Sci.
4, 1371–1378 (2018).34.Milosevic M. M., Jang J., McKimm E. J., Zhu M. H., Antic S. D., In vitro testing of voltage indicators: Archon1, ArcLightD, ASAP1, ASAP2s, ASAP3b, Bongwoori-Pos6, BeRST1, FlicR1, and Chi-VSFP-Butterfly. eNeuro
7, ENEURO.0060-20.2020 (2020).35.Walker A. S., et al. , Optical spike detection and connectivity analysis with a far-red voltage-sensitive fluorophore reveals changes to network connectivity in development and disease. Front. Neurosci.
15, 643859 (2021).36.Köllner M., Wolfrum J., How many photons are necessary for fluorescence-lifetime measurements?
Chem. Phys. Lett.
200, 199–204 (1992).37.Bouchet D., Krachmalnicoff V., Izeddin I., Cramér-Rao analysis of lifetime estimations in time-resolved fluorescence microscopy. Opt. Exp.
27, 21239–21252 (2019).38.Fliegert R., et al. , Modulation of Ca2+ entry and plasma membrane potential by human TRPM4b. The FEBS J.
274, 704–713 (2007).39.Babai N., et al. , Anion-sensitive regions of L-Type CaV1.2 calcium channels expressed in HEK293 cells. PLoS One
5, e8602 (2010).40.Hsu K., Han J., Shinlapawittayatorn K., Deschenes I., Marbán E., Membrane potential depolarization as a triggering mechanism for Vpu-mediated HIV-1 release. Biophys. J.
99, 1718–1725 (2010).41.Kelkar D. A., Chattopadhyay A., The gramicidin ion channel: A model membrane protein. Biochim. Biophys. Acta
1768, 2011–2025 (2007).42.Moolenaar W. H., Aerts R. J., Tertoolen L. G., de Laat S. W., The epidermal growth factor-induced calcium signal in A431 cells. J. Biol. Chem.
261, 279–284 (1986).43.McNamara H. M., et al. , Bioelectrical domain walls in homogeneous tissues. Nat. Phys.
16, 357–364 (2020).44.Bedut S., et al. , High-throughput drug profiling with voltage- and calcium-sensitive fluorescent probes in human iPSC-derived cardiomyocytes. Am. J. Physiol. Heart Circ. Physiol.
311, H44–H53 (2016).45.Shaheen N., et al. , Human induced pluripotent stem cell-derived cardiac cell sheets expressing genetically encoded voltage indicator for pharmacological and arrhythmia studies. Stem Cell Rep.
10, 1879–1894 (2018).46.Boggess S. C., et al. , New molecular scaffolds for fluorescent voltage indicators. ACS Chem. Biol.
14, 390–396 (2019).47.Ma J., et al. , High purity human-induced pluripotent stem cell-derived cardiomyocytes: Electrophysiological properties of action potentials and ionic currents. Am. J. Physiol. Heart Circ. Physiol.
301, H2006–H2017 (2011).48.Hoekstra M., Mummery C. L., Wilde A. A., Bezzina C. R., Verkerk A. O., Induced pluripotent stem cell derived cardiomyocytes as models for cardiac arrhythmias. Front. Physiol.
3, 346 (2012).49.López-Redondo F., et al. , A distribution analysis of action potential parameters obtained from patch-clamped human stem cell-derived cardiomyocytes. J. Pharmacol. Sci.
131, 141–145 (2016).50.Verkerk A. O., et al. , Patch-clamp recording from human induced pluripotent stem cell-derived cardiomyocytes: Improving action potential characteristics through dynamic clamp. Int. J. Mol. Sci.
18, 1873 (2017).51.Huebsch N., et al. , Metabolically driven maturation of human-induced-pluripotent-stem-cell-derived cardiac microtissues on microfluidic chips. Nat. Biomed. Eng.
6, 372–388 (2022).52.Bowman A. J., Huang C., Schnitzer M. J., Kasevich M. A., Wide-field fluorescence lifetime imaging of neuron spiking and subthreshold activity in vivo. Science
380, 1270–1275 (2023).

## Associated Data

## Supplementary Materials

Appendix 01 (PDF)

## Data Availability Statement

All study data are included in the article and/or *SI Appendix*.

## Bibliography

- {{cite key="r1" doi="10.1038/nrn2148" pmid="17514198" label="1." text="1."}}  (2007). Bean B. P., The action potential in mammalian central neurons. Nat. Rev. Neurosci.
8, 451–465 (2007).
- {{cite key="r2" doi="10.1038/nature04710" pmid="16554806" label="2." text="2."}}  (2006). Sanguinetti M. C., Tristani-Firouzi M., hERG potassium channels and cardiac arrhythmia. Nature
440, 463–469 (2006).
- {{cite key="r3" doi="10.1038/nrd2112" pmid="17139288" label="3." text="3."}}  (2006). Nattel S., Carlsson L., Innovative approaches to anti-arrhythmic drug therapy. Nat. Rev. Drug Discov.
5, 1034–1049 (2006).
- {{cite key="r4" doi="10.1038/nature04711" pmid="16554807" label="4." text="4."}}  (2006). Nichols C. G., KATP channels as molecular sensors of cellular metabolism. Nature
440, 470–476 (2006).
- {{cite key="r5" doi="10.1083/jcb.201404136" pmid="25049269" label="5." text="5."}}  (2014). Huang X., Jan L. Y., Targeting potassium channels in cancer. J. Cell Biol.
206, 151–162 (2014).
- {{cite key="r6" doi="10.1038/s41467-022-34363-w" pmid="36335122" label="6." text="6."}}  (2022). Sempou E., et al. , Membrane potential drives the exit from pluripotency and cell fate commitment via calcium and mTOR. Nat. Commun.
13, 6681 (2022).
- {{cite key="r7" doi="10.1016/0012-1606(82)90348-7" pmid="6295851" label="7." text="7."}}  (1982). Tsuchiya W., Okada Y., Membrane potential changes associated with differentiation of enterocytes in the rat intestinal villi in culture. Dev. Biol.
94, 284–290 (1982).
- {{cite key="r8" doi="10.1152/physrev.1997.77.3.731" pmid="9234964" label="8." text="8."}}  (1997). Rolfe D. F., Brown G. C., Cellular energy utilization and molecular origin of standard metabolic rate in mammals. Physiol. Rev.
77, 731–758 (1997).
- {{cite key="r9" doi="10.1038/nprot.2015.019" pmid="25654757" label="9." text="9."}}  (2015). Wang G., et al. , An optogenetics- and imaging-assisted simultaneous multiple patch-clamp recording system for decoding complex neural circuits. Nat. Protocols
10, 397–412 (2015).
- {{cite key="r10" doi="10.3791/50630" pmid="24192529" label="10." text="10."}}  (2013). Perin R., Markram H., A computer-assisted multi-electrode patch-clamp system. J. Vis. Exp.
80, 50630 (2013).
- {{cite key="r11" label="11." text="11."}}  (1939). Hodgkin A. L., Huxley A. F., Action potentials recorded from inside a nerve fibre. Nature
144, 710–711 (1939).
- {{cite key="r12" doi="10.1038/43119" pmid="9202119" label="12." text="12."}}  (1997). Hoffman D. A., Magee J. C., Colbert C. M., Johnston D., K+ channel regulation of signal propagation in dendrites of hippocampal pyramidal neurons
Nature
387, 869–875 (1997).
- {{cite key="r13" doi="10.1038/nprot.2006.164" pmid="17406407" label="13." text="13."}}  (2006). Davie J. T., et al. , Dendritic patch-clamp recording. Nat. Protocols
1, 1235–1247 (2006).
- {{cite key="r14" doi="10.1021/nl071163p" pmid="17880257" label="14." text="14."}}  (2007). Li L.-S., Fluorescence probes for membrane potentials based on mesoscopic electron transfer. Nano Lett.
7, 2981–2986 (2007).
- {{cite key="r15" doi="10.1073/pnas.1120694109" pmid="22308458" label="15." text="15."}}  (2012). Miller E. W., et al. , Optically monitoring voltage in neurons by photo-induced electron transfer through molecular wires. Proc. Natl. Acad. Sci. U.S.A.
109, 2114–2119 (2012).
- {{cite key="r16" doi="10.1021/acs.accounts.9b00514" pmid="31834772" label="16." text="16."}}  (2020). Liu P., Miller E. W., Electrophysiology, unplugged: Imaging membrane potential with fluorescent indicators. Acc. Chem. Res.
53, 11–19 (2020).
- {{cite key="r17" doi="10.1039/c7sc03362a" pmid="29568432" label="17." text="17."}}  (2017). Jun Y. W., Kim H. R., Reo Y. J., Dai M., Ahn K. H., Addressing the autofluorescence issue in deep tissue imaging by two-photon microscopy: The significance of far-red emitting dyes. Chem. Sci.
8, 7696–7704 (2017).
- {{cite key="r18" doi="10.1021/jacs.5b06644" pmid="26237573" label="18." text="18."}}  (2015). Huang Y. L., Walker A. S., Miller E. W., A photostable silicon rhodamine platform for optical voltage sensing. J. Am. Chem. Soc.
137, 10767–10776 (2015).
- {{cite key="r19" label="19." text="19."}}  (2010). Fowler B., et al. , A 5.5Mpixel 100 frames/sec wide dynamic range low noise CMOS image sensor for scientific applications. SPIE: 2010, E. Bodegom, V. Nguyen, Eds. (SPIE - The International Society for Optical Engineering, Bellingham, WA, 20
- {{cite key="r20" label="20." text="20."}}  (2012). Fullerton S., Bennett K., Toda E., Takahashi T., Optimization of precision localization microscopy using CMOS camera technology. SPIE: 2012, J. Enderlein, Z. K. Gryczynski, R. Erdmann, F. Koberling, I. Gregor, Eds. (SPIE - The International
- {{cite key="r21" doi="10.7554/eLife.44522" pmid="31545164" label="21." text="21."}}  (2019). Lazzari-Dean J. R., Gest A. M. M., Miller E. W., Optical estimation of absolute membrane potential using fluorescence lifetime imaging. eLife
8, e44522 (2019).
- {{cite key="r22" doi="10.1021/cr900343z" pmid="20356094" label="22." text="22."}}  (2010). Berezin M. Y., Achilefu S., Fluorescence lifetime measurements and biological imaging. Chem. Rev.
110, 2641–2684 (2010).
- {{cite key="r23" doi="10.1021/acscentsci.1c01153" pmid="35111902" label="23." text="23."}}  (2022). Grenier V., et al. , Molecular prosthetics for long-term functional imaging with fluorescent reporters. ACS Central Sci.
8, 118–121 (2022).
- {{cite key="r24" doi="10.1016/0003-2697(74)90312-1" pmid="4838786" label="24." text="24."}}  (1974). Grinvald A., Steinberg I. Z., On the analysis of fluorescence decay kinetics by the method of least-squares. Anal. Biochem.
59, 583–598 (1974).
- {{cite key="r25" label="25." text="25."}}  (2059). Fišerová E., Kubala M., Mean fluorescence lifetime and its error. J. Luminescence
132, 2059–2064 (2012).
- {{cite key="r26" doi="10.1021/cb4000822" pmid="23557713" label="26." text="26."}}  (2013). Grimm J. B., et al. , Carbofluoresceins and carborhodamines as scaffolds for high-contrast fluorogenic probes. ACS Chem. Biol.
8, 1303–1310 (2013).
- {{cite key="r27" doi="10.1021/ol202618t" pmid="22091952" label="27." text="27."}}  (2011). Grimm J. B., Lavis L. D., Synthesis of rhodamines from fluoresceins using Pd-catalyzed C-N cross-coupling. Org. Lett.
13, 6354–6357 (2011).
- {{cite key="r28" doi="10.1038/nmeth.3256" pmid="25599551" label="28." text="28."}}  (2015). Grimm J. B., et al. , A general method to improve fluorophores for live-cell and single-molecule microscopy. Nat. Methods
12, 244–250 (2015).
- {{cite key="r29" doi="10.1039/d0cb00152j" pmid="34212146" label="29." text="29."}}  (2021). Boggess S. C., et al. , Fluorescence lifetime predicts performance of voltage sensitive fluorophores in cardiomyocytes and neurons. RSC Chem. Biol.
2, 248–258 (2021).
- {{cite key="r30" label="30." text="30."}}  (2005). Fuguet E., Ràfols C., Rosés M., Bosch E., Critical micelle concentration of surfactants in aqueous buffered and unbuffered systems. Anal. Chim. Acta
548, 95–100 (2005).
- {{cite key="r31" doi="10.1021/jacs.9b01261" pmid="30978010" label="31." text="31."}}  (2019). Ortiz G., Liu P., Naing S. H. H., Muller V. R., Miller E. W., Synthesis of sulfonated carbofluoresceins for voltage imaging. J. Am. Chem. Soc.
141, 6631–6638 (2019).
- {{cite key="r32" doi="10.1021/jacs.6b05672" pmid="27428174" label="32." text="32."}}  (2016). Deal P. E., Kulkarni R. U., Al-Abdullatif E. W., Miller, ISomerically pure tetramethylrhodamine voltage reporters. J. Am. Chem. Soc.
138, 9085–9088 (2016).
- {{cite key="r33" doi="10.1021/acscentsci.8b00422" pmid="30410975" label="33." text="33."}}  (2018). Kulkarni R. U., et al. , In vivo two-photon voltage imaging with sulfonated rhodamine dyes. ACS Central Sci.
4, 1371–1378 (2018).
- {{cite key="r34" doi="10.1523/ENEURO.0060-20.2020" pmid="32817120" label="34." text="34."}}  (2020). Milosevic M. M., Jang J., McKimm E. J., Zhu M. H., Antic S. D., In vitro testing of voltage indicators: Archon1, ArcLightD, ASAP1, ASAP2s, ASAP3b, Bongwoori-Pos6, BeRST1, FlicR1, and Chi-VSFP-Butterfly. eNeuro
7, ENEURO.0060-20.2020 (2020).
- {{cite key="r35" doi="10.3389/fnins.2021.643859" pmid="34054405" label="35." text="35."}}  (2021). Walker A. S., et al. , Optical spike detection and connectivity analysis with a far-red voltage-sensitive fluorophore reveals changes to network connectivity in development and disease. Front. Neurosci.
15, 643859 (2021).
- {{cite key="r36" label="36." text="36."}}  (1992). Köllner M., Wolfrum J., How many photons are necessary for fluorescence-lifetime measurements?
Chem. Phys. Lett.
200, 199–204 (1992).
- {{cite key="r37" doi="10.1364/OE.27.021239" pmid="31510207" label="37." text="37."}}  (2019). Bouchet D., Krachmalnicoff V., Izeddin I., Cramér-Rao analysis of lifetime estimations in time-resolved fluorescence microscopy. Opt. Exp.
27, 21239–21252 (2019).
- {{cite key="r38" doi="10.1111/j.1742-4658.2006.05614.x" pmid="17288552" label="38." text="38."}}  (2007). Fliegert R., et al. , Modulation of Ca2+ entry and plasma membrane potential by human TRPM4b. The FEBS J.
274, 704–713 (2007).
- {{cite key="r39" doi="10.1371/journal.pone.0008602" pmid="20066046" label="39." text="39."}}  (2010). Babai N., et al. , Anion-sensitive regions of L-Type CaV1.2 calcium channels expressed in HEK293 cells. PLoS One
5, e8602 (2010).
- {{cite key="r40" doi="10.1016/j.bpj.2010.07.027" pmid="20858415" label="40." text="40."}}  (2010). Hsu K., Han J., Shinlapawittayatorn K., Deschenes I., Marbán E., Membrane potential depolarization as a triggering mechanism for Vpu-mediated HIV-1 release. Biophys. J.
99, 1718–1725 (2010).
- {{cite key="r41" doi="10.1016/j.bbamem.2007.05.011" pmid="17572379" label="41." text="41."}}  (2011). Kelkar D. A., Chattopadhyay A., The gramicidin ion channel: A model membrane protein. Biochim. Biophys. Acta
1768, 2011–2025 (2007).
- {{cite key="r42" pmid="3484478" label="42." text="42."}}  (1986). Moolenaar W. H., Aerts R. J., Tertoolen L. G., de Laat S. W., The epidermal growth factor-induced calcium signal in A431 cells. J. Biol. Chem.
261, 279–284 (1986).
- {{cite key="r43" doi="10.1038/s41567-019-0765-4" pmid="33790984" label="43." text="43."}}  (2020). McNamara H. M., et al. , Bioelectrical domain walls in homogeneous tissues. Nat. Phys.
16, 357–364 (2020).
- {{cite key="r44" doi="10.1152/ajpheart.00793.2015" pmid="27199128" label="44." text="44."}}  (2016). Bedut S., et al. , High-throughput drug profiling with voltage- and calcium-sensitive fluorescent probes in human iPSC-derived cardiomyocytes. Am. J. Physiol. Heart Circ. Physiol.
311, H44–H53 (2016).
- {{cite key="r45" doi="10.1016/j.stemcr.2018.04.006" pmid="29754959" label="45." text="45."}}  (2018). Shaheen N., et al. , Human induced pluripotent stem cell-derived cardiac cell sheets expressing genetically encoded voltage indicator for pharmacological and arrhythmia studies. Stem Cell Rep.
10, 1879–1894 (2018).
- {{cite key="r46" doi="10.1021/acschembio.8b00978" pmid="30735344" label="46." text="46."}}  (2019). Boggess S. C., et al. , New molecular scaffolds for fluorescent voltage indicators. ACS Chem. Biol.
14, 390–396 (2019).
- {{cite key="r47" doi="10.1152/ajpheart.00694.2011" pmid="21890694" label="47." text="47."}}  (2011). Ma J., et al. , High purity human-induced pluripotent stem cell-derived cardiomyocytes: Electrophysiological properties of action potentials and ionic currents. Am. J. Physiol. Heart Circ. Physiol.
301, H2006–H2017 (2011).
- {{cite key="r48" doi="10.3389/fphys.2012.00346" pmid="23015789" label="48." text="48."}}  (2012). Hoekstra M., Mummery C. L., Wilde A. A., Bezzina C. R., Verkerk A. O., Induced pluripotent stem cell derived cardiomyocytes as models for cardiac arrhythmias. Front. Physiol.
3, 346 (2012).
- {{cite key="r49" doi="10.1016/j.jphs.2016.04.015" pmid="27179939" label="49." text="49."}}  (2016). López-Redondo F., et al. , A distribution analysis of action potential parameters obtained from patch-clamped human stem cell-derived cardiomyocytes. J. Pharmacol. Sci.
131, 141–145 (2016).
- {{cite key="r50" doi="10.3390/ijms18091873" pmid="28867785" label="50." text="50."}}  (2017). Verkerk A. O., et al. , Patch-clamp recording from human induced pluripotent stem cell-derived cardiomyocytes: Improving action potential characteristics through dynamic clamp. Int. J. Mol. Sci.
18, 1873 (2017).
- {{cite key="r51" doi="10.1038/s41551-022-00884-4" pmid="35478228" label="51." text="51."}}  (2022). Huebsch N., et al. , Metabolically driven maturation of human-induced-pluripotent-stem-cell-derived cardiac microtissues on microfluidic chips. Nat. Biomed. Eng.
6, 372–388 (2022).
- {{cite key="r52" doi="10.1126/science.adf9725" pmid="37347862" label="52." text="52."}}  (2023). Bowman A. J., Huang C., Schnitzer M. J., Kasevich M. A., Wide-field fluorescence lifetime imaging of neuron spiking and subthreshold activity in vivo. Science
380, 1270–1275 (2023).
