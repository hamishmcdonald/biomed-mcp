---
title: "Human Breast Cancer Cells Demonstrate Electrical Excitability"
year: "2020"
doi: "10.3389/fnins.2020.00404"
source_format: "xml"
source_path: "levin_archive/papers/2020MafaldaHumanBreastCancerCellsDemonstrateElectricalExcitability.xml"
quality: "ok"
quality_reasons: ""
---

# Human Breast Cancer Cells Demonstrate Electrical Excitability

## Abstract

Breast cancer is one of the most prevalent types of cancers worldwide and yet, its pathophysiology is poorly understood. Single-cell electrophysiological studies have provided evidence that membrane depolarization is implicated in the proliferation and metastasis of breast cancer. However, metastatic breast cancer cells are highly dynamic microscopic systems with complexities beyond a single-cell level. There is an urgent need for electrophysiological studies and technologies capable of decoding the intercellular signaling pathways and networks that control proliferation and metastasis, particularly at a population level. Hence, we present for the first time non-invasive in vitro electrical recordings of strongly metastatic MDA-MB-231 and weakly/non-metastatic MCF-7 breast cancer cell lines. To accomplish this, we fabricated an ultra-low noise sensor that exploits large-area electrodes, of 2 mm2, which maximizes the double-layer capacitance and concomitant detection sensitivity. We show that the current recorded after adherence of the cells is dominated by the opening of voltage-gated sodium channels (VGSCs), confirmed by application of the highly specific inhibitor, tetrodotoxin (TTX). The electrical activity of MDA-MB-231 cells surpasses that of the MCF-7 cells, suggesting a link between the cells’ bioelectricity and invasiveness. We also recorded an activity pattern with characteristics similar to that of Random Telegraph Signal (RTS) noise. RTS patterns were less frequent than the asynchronous VGSC signals. The RTS noise power spectral density showed a Lorentzian shape, which revealed the presence of a low-frequency signal across MDA-MB-231 cell populations with propagation speeds of the same order as those reported for intercellular Ca2+ waves. Our recording platform paves the way for real-time investigations of the bioelectricity of cancer cells, their ionic/pharmacological properties and relationship to metastatic potential.

## Introduction

Cancer is one of the major killers of humans with many problems remaining in its clinical management, from primary diagnosis to treatment of advanced disease. Breast cancer (BCa) is the most common type of cancer and leading cause of cancer death in women with over 2 million new cases reported in 2018 ({{cite key="B3" doi="10.3322/caac.21492" pmid="30207593" text="B3"}}). BCa-related deaths often occur through dysregulated tumor signaling compounded by metastasis ({{cite key="B37" doi="10.1101/cshperspect.a006098" pmid="25833940" text="B37"}}). A strongly metastatic and aggressive form of BCa is the triple-negative breast cancer (TNBC), where genes for the estrogen receptor (ER) and progesterone receptor (PR) are not expressed, and there is no amplification of the human epidermal growth factor receptor 2 (HER2) ({{cite key="B28" doi="10.1038/35021093" pmid="10963602" text="B28"}}; {{cite key="B21" doi="10.1016/j.ctrv.2017.11.003" pmid="29202431" text="B21"}}). This renders TNBC particularly difficult to treat as the commonly applied hormone therapies rely on targeting at least one of these three receptors ({{cite key="B1" doi="10.1007/s13346-018-0551-3" pmid="29978332" text="B1"}}). The MDA-MB-231 cell line is used commonly as a model of TNBC and has a mesenchymal phenotype ({{cite key="B16" doi="10.21873/anticanres.13410" pmid="31177119" text="B16"}}). Its underlying intracellular signaling pathways have been studied using both genomic analyses and expression profiling ({{cite key="B28" doi="10.1038/35021093" pmid="10963602" text="B28"}}; {{cite key="B38" doi="10.1073/pnas.191367098" pmid="11553815" text="B38"}}; {{cite key="B27" doi="10.1016/j.ccr.2006.10.008" pmid="17157791" text="B27"}}). Indeed, these cells exhibit *in vitro* characteristics representative of cancer cell behavior *in vivo* ({{cite key="B37" doi="10.1101/cshperspect.a006098" pmid="25833940" text="B37"}}).

In recent years, aberrant expression of ion channels and transporters (ICTs) has been implicated in various stages of the cancer process, such as cell proliferation, apoptosis, migration, and invasiveness ({{cite key="B20" doi="10.1016/j.bbamem.2014.12.016" pmid="25542783" text="B20"}}). This highlights the importance of studying cancer cell electrophysiology. In particular, voltage-gated sodium channels (VGSCs) may play a potentiating role in metastasis ({{cite key="B2" doi="10.2174/092986709787002835" pmid="19149563" text="B2"}}; {{cite key="B14" doi="10.1038/embor.2008.75" pmid="18451877" text="B14"}}; {{cite key="B29" doi="10.1016/j.molmed.2010.01.005" pmid="20167536" text="B29"}}; {{cite key="B8" doi="10.1152/ajpcell.00102.2011" pmid="21543740" text="B8"}}; {{cite key="B10" doi="10.1098/rstb.2013.0092" pmid="24493741" text="B10"}}). VGSCs are typically known for their role in producing action potentials in excitable cells. Djamgoz advanced the view (“Celex Hypothesis”) that it is the *de novo* VGSC expression and the resulting “membrane excitability” that would promote cancer cell aggressiveness and, ultimately, metastasis ({{cite key="B9" text="Djamgoz M. B. A. (2011), 2011"}}; {{cite key="B10" doi="10.1098/rstb.2013.0092" pmid="24493741" text="B10"}}). Such studies have been aided by the availability of rich pharmacology for ion channels, as well as genetic studies. In human and rodent cell lines, single-cell patch clamp recordings revealed that VGSCs can be blocked with tetrodotoxin (TTX) ({{cite key="B15" doi="10.1016/0014-5793(95)00772-2" pmid="7649275" text="B15"}}; {{cite key="B34" doi="10.1016/j.bbamem.2003.07.001" pmid="14561467" text="B34"}}). In turn, TTX application would lead to suppression of invasiveness *in vitro* and metastasis *in vivo* ({{cite key="B15" doi="10.1016/0014-5793(95)00772-2" pmid="7649275" text="B15"}}; {{cite key="B34" doi="10.1016/j.bbamem.2003.07.001" pmid="14561467" text="B34"}}; {{cite key="B13" doi="10.1158/1078-0432.ccr-05-0327" pmid="16061851" text="B13"}}; {{cite key="B42" doi="10.1016/j.canlet.2012.03.036" pmid="22484465" text="B42"}}; {{cite key="B11" doi="10.3390/cancers11111675" pmid="31661908" text="B11"}}).

Single-cell patch clamp recording is used for investigating membrane currents or voltages associated with ion channels upon the application of an external stimulus, under current or voltage clamp conditions, respectively. This sort of intracellular monitoring under an applied electrical stimulus can provide detailed information at the cellular level. However, for reliable *in vitro* models and studies of phenomena such as cancer cell invasion, the application of an external stimulus is likely to influence natural interlinked cell-cell dynamics. Additionally, cancer cell proliferation, invasion and metastasis typically involve a cell cohort, and hence it would be advantageous to monitor the network phenomena together with the electrical activity of single cells. Changes in the cell cohort during metastasis, when cancer cells spread to tissues and organs beyond the original tumor’s location, are of paramount clinical importance. Hence, patch clamping alone lacks the ability for non-invasive network mapping within the tumor bulk. Monitoring unbiased cell invasion at a population level coupled with individual cellular measurements is therefore critical for understanding tumor proliferation, invasion and metastasis.

The technical challenge is that the membrane currents associated with VGSC activity in cancer cells possess amplitudes which are orders of magnitude smaller compared to neurons. Commercially available electrophysiology systems such as multi-electrode arrays (MEAs) comprise a high density array of electrodes that are either planar or three-dimensional, with a diameter ranging between 10 and 100 μm typically embedded on top of an insulating MEA substrate ({{cite key="B39" doi="10.1038/nnano.2012.265" pmid="23380931" text="B39"}}). This set-up allows for neuronal cells to adhere and their electrical activity readily recorded and modulated. However, the size of the electrodes contributes toward debilitatingly high impedances and the monitoring window is set in the kHz range where neuronal firing typically occurs. Low-frequency events are therefore filtered out. To overcome these technical challenges, we devised a sensitive detection method based on large electrodes, with areas in the order of mm2. Our low-impedance electrodes make use of a large Helmholtz-Gouy-Chapman double-layer capacitance. The measured current signal is enhanced by the high sealing resistance between the confluent cell layer and the Au electrode, and by a gain factor proportional to the large electrode capacitance allowing for small-amplitude signals to be detected ({{cite key="B23" doi="10.1016/j.sbsr.2016.06.002" text="B23"}}; {{cite key="B31" doi="10.1126/sciadv.1600516" pmid="28028533" text="B31"}}, {{cite key="B32" doi="10.1038/srep34843" pmid="27708378" text="B32"}}; {{cite key="B4" doi="10.3390/s19010139" pmid="30609788" text="B4"}}).

In this paper, we show that the strongly metastatic BCa cells can be electrically monitored using the proposed sensitive electrode system. The recordings from MDA-MB-231 cells reveal the presence of asynchronous spikes with magnitudes ranging from 40 to 140 pA. The electrical activity of MDA-MB-231 cells significantly surpasses the attenuated electrical activity of the weakly metastatic cell line, MCF-7. By using the pharmacological inhibitor TTX, we show that the asynchronous spikes are primarily caused by the opening and closing of the VGSCs, in direct agreement with VGSC expression occurring specifically in BCa cells of strong metastatic potential ({{cite key="B13" doi="10.1158/1078-0432.ccr-05-0327" pmid="16061851" text="B13"}}). In addition, we note the sporadic occurrence of “Random Telegraph Signal” (RTS) noise. RTS patterns were less frequent than the asynchronous VGSC signals. Characterization of the RTS noise revealed the presence of a low-frequency signal across the cell cohort with propagation speeds of the same order as those reported for intercellular “Ca2+ waves” ({{cite key="B30" doi="10.1007/s00249-016-1170-x" pmid="27665102" text="B30"}}). Our findings suggest that the electrical activity recorded from the MDA-MB-231 cells is a metastatic phenomenon. Our recording system enables the real time investigation of the bioelectricity of BCa cells and corroborant cohort signaling.

## Materials and Methods

## Maintenance of Breast Cancer Cell Lines

The MDA-MB-231 and MCF-7 cells were cultured in Dulbecco’s Modified Eagle Medium (DMEM; Sigma) containing 5% v/v fetal bovine serum (FBS; Gibco) and 4 mM L-Glutamine (Sigma). The cells were harvested once a confluence of 70% or over was achieved. The cells were washed with phosphate buffered saline (PBS; Sigma) and dissociated using 0.05% Trypsin-EDTA solution (Sigma) at 37°C for 3 min. A cell density of 1 × 106 cells/mL was deposited on the device for each experiment. Images were acquired using either an M205 Leica stereo microscope (cells on electrodes) or a Leica DMIRB microscope fitted with a Nikon DXM1200C digital camera.

Trypan blue exclusion assay was used to determine viability of cells plated on MEAs compared to the tissue culture dish ({{cite key="B13" doi="10.1158/1078-0432.ccr-05-0327" pmid="16061851" text="B13"}}). Briefly, a MEA was placed in a 35 mm tissue culture dish (Falcon) and pre-treated for 20 min with 0.01 mg/mL poly-L-lysine (Sigma) to promote cell adhesion. Cells were plated at a density of 1 × 106 cells/mL and allowed to attach overnight. The media was then replaced with 0.1% trypan blue solution. Following incubation for 10 min at 37*o*C, the trypan blue solution was replaced with 1 mL fresh cell culture medium and the cells were viewed at 100x magnification under a dissection microscope (Vickers Instruments). The percentage of dead cells was determined from 30 randomly selected fields of view for either the MEA or the dish. This procedure was repeated in 4 independent experiments.

## MEA Design and Manufacturing

The MEA device consisted of a silicon dioxide substrate onto which four pairs of circular electrodes were deposited, each with an area of 2 mm2, with an inter-electrode distance of 1.8 mm. This was achieved by evaporating a 10 nm layer of chromium followed by a 50 nm layer of gold through a shadow mask with the desired electrode design. An Edwards Auto 360 thermal evaporator was used. The electrodes were connected to measurement pads at the edges of the device through strip lines of negligible area. In order to contain the culture medium and cells over the electrodes, a previously manufactured poly(methyl methacrylate) (PMMA) well was secured onto the MEA before plating the cells.

The MEA was then further enclosed in an autoclaved container and the electrodes covered in 0.01 mg/mL poly-l-lysine (Sigma) to promote cell adhesion. This was applied and left for 5 min, washed three times with MilliQ water and left to stand for 1.5 h prior to depositing the cells. Measurements started at least 1 h after the cell seeding. The cell segmentation plugin within ImageJ was used to quantify the number of cells on the electrodes which amounted between 4,000 and 5,000 cells. The container with the seeded MEA was kept in an incubator (Midi 40; Thermo Scientific) at 37°C and 5% CO2 and connected to low-noise cables to perform the electrical measurements. The current between the 2 mm2 electrode pair was measured using a low-noise current amplifier (SR570; Stanford Research) with an amplification factor of 10 nA/V. This data was then plotted using a dynamic signal analyser (35670A; Agilent) and in-house LabVIEW software connected via a high speed GPIB interface. The instrumentation was further contained within a Faraday cage and connected with low-noise cables to minimize external interference.

## Pharmacology

To determine the origin of the electrical activity and following prior research relating to the role of VGSCs in metastasis ({{cite key="B13" doi="10.1158/1078-0432.ccr-05-0327" pmid="16061851" text="B13"}}; {{cite key="B5" doi="10.1016/j.biocel.2008.11.001" pmid="19041953" text="B5"}}), a highly specific VGSC inhibitor, TTX (Alomone Labs), was applied to the cells in culture. Three experiments were conducted using 20 μM, following the reported value of TTX toxicity in earlier studies ({{cite key="B13" doi="10.1158/1078-0432.ccr-05-0327" pmid="16061851" text="B13"}}). For these experiments, 2 μL of 10 mM TTX was combined with 20 μL of the culture medium on the MEA and the mixture reintroduced into the system, obtain final concentrations of 20 μM of TTX in 1 mL volume on the MEA. This was left for an hour and the recording of the electrical current of the cell cohort was continued. Finally, the MEA was washed thrice with fresh medium at 37°C. The recovery of the ensuing electrical behavior was seen shortly after washing the TTX out and monitored over an additional 24 h.

Additionally, to determine the origin of the RTS signals, the cells were incubated with 1 mM ethylene gylcol-bis(β-aminoethyl ether)-N,N,N′,N′-tetraacetic acid (EGTA; Sigma) while their electrical activity was being monitored. Following a 10 min treatment, the EGTA medium was discarded, the cells were washed thrice with normal medium and the medium was finally replaced with fresh normal medium. The electrical monitoring resumed for another 24 h.

## Results and Discussion

## Detection Method and Sensor Viability

Figure 1A shows the design and materials chosen for the MEA devices which were used to perform the extracellular measurements. The sensor comprises two circular electrodes, with one of the electrodes acting as a measuring electrode and the other serving as a counter electrode. The interface between the cells and the electrodes can be described using an equivalent circuit model. When an electrolyte is in close contact with an electrode, a Helmholtz-Gouy-Chapman double layer is formed consisting of a resistance, *R**D* in parallel with a capacitance, *C**D*. Cells deposited on the measuring electrode, generate a voltage, *v**S*(t) The resultant signal loss is modeled by a spreading resistance, *R**C*. A transimpedance amplifier was used in this setup to measure the corresponding displacement current, *i**S*(*t*), as described earlier ({{cite key="B23" doi="10.1016/j.sbsr.2016.06.002" text="B23"}}):

(1)iS(t)=dvSdt⋅CD(1-e(-t/τ))where τ≅*R**C**S**D* and corresponds to the time constant for the charging and discharging of the network. *C**D* acts as a multiplication factor and is dependent on the electrode area. The spatial resolution is considerably reduced due to the large electrode area. The measured current signal is the sum of each individual cell’s contribution on the electrode surface. The signal recorded using our large electrode area is the sum of all active cell contributions. Uncorrelated cell activity appears as noise and low magnitude asynchronous spikes. Thus, we argue that the asynchronous activity is mostly due to uncorrelated single cell activity. The origin is discussed in the next section. We note that during the recordings, both MDA-MB-231 cells and MCF-7 cells were confluent, maintained their familiar mesenchymal phenotype and adhered well to the electrodes. Figures 1B,C are of MCF-7 and MDA-MB-231 cells, respectively, taken 24 h after cell seeding. Furthermore, their viability was not affected by contact with the electrode, as depicted in Figure 1D.

## Recording of Asynchronous Electrical Currents

The bioelectricity of the MDA-MB-231 cell populations was recorded over time, for up to 72 h. All electrical recordings were repeated in three independent experiments. Prior to introducing the cells, the baseline current seen using only cell culture medium on gold (Au) electrodes coated with Poly-L-Lysine was about 0.5 pA, as shown by Figure 2A and in agreement with previous work ({{cite key="B32" doi="10.1038/srep34843" pmid="27708378" text="B32"}}).

Figure 2B shows the two typical spiking patterns recorded from MDA-MB-231 cells. The first electrical pattern consists of asynchronous bipolar spikes. A high magnification asynchronous spike is depicted in Figure 2C and a group of these bipolar spikes is shown in Figure 2D. The average spike magnitude ranged from 40 to 140 pA, with most events falling between 60 and 80 pA, as seen in Figure 2F. To further quantify the recorded asynchronous pattern, we analyzed the data from three different experiments and extracted the distribution of asynchronous spike widths (Figure 2G). The distribution follows a Gaussian curve with a peak at around 30 ms, in good agreement with the timescales reported using patch clamp recordings on MDA-MB-231 cells ({{cite key="B13" doi="10.1158/1078-0432.ccr-05-0327" pmid="16061851" text="B13"}}). We acknowledge the rare presence of spike magnitudes reaching up to 300 pA with spike widths of a few seconds, in agreement with previous investigations where longer amplitudes result from the activation of larger ensembles of cells ({{cite key="B31" doi="10.1126/sciadv.1600516" pmid="28028533" text="B31"}}, {{cite key="B32" doi="10.1038/srep34843" pmid="27708378" text="B32"}}, {{cite key="B33" doi="10.1038/s41598-018-23928-9" pmid="29615779" text="B33"}}). These were less frequent as depicted in the event count of Figure 2F. As a control, the electrical activity of MCF-7 cells was also measured in the same conditions as the MDA-MB-231 cells. MCF-7 cells are known to be weakly/non-metastatic and do not express functional VGSCs ({{cite key="B30" doi="10.1007/s00249-016-1170-x" pmid="27665102" text="B30"}}) and hence should exhibit reduced electrical activity in comparison to MDA-MB-231 cells. The electrical activity for both cell lines was compared as a spike count over the course of 24 h and is shown in Figure 2H. The spike count comparison, over three different experiments, confirms that MDA-MB-231 cells are 90% more electrically active than the MCF-7 cells. The MCF-7 cells sporadically exhibited bipolar spikes. These results are consistent with the electrogenicity of cancer associated with cells of strong metastatic potential ({{cite key="B13" doi="10.1158/1078-0432.ccr-05-0327" pmid="16061851" text="B13"}}; {{cite key="B42" doi="10.1016/j.canlet.2012.03.036" pmid="22484465" text="B42"}}; {{cite key="B12" doi="10.1186/1476-4598-13-264" pmid="25496128" text="B12"}}; {{cite key="B26" doi="10.1186/s12943-014-0277-x" pmid="25623198" text="B26"}}).

## Effect of TTX

In order to demonstrate the dependence of electrical activity on the presence of functional VGSCs, cells were treated with the neurotoxin TTX (Figure 3). Under normal culture conditions, cells were electrically active exhibiting asynchronous spikes with amplitudes of 60–150 pA (Figure 3). Following the addition of TTX this electrical activity decreased, with currents reaching up to 20 pA, as depicted in Figure 3A. Upon the removal of TTX, the electrical activity of the MDA-MB-231 cells resumed, as highlighted and quantified with spike counts in Figures 3A,B. The time bins in Figure 3B correspond to 6 min portions before, during, and after TTX. Before the TTX was added, an average of 460 ± 180 spikes were observed. This count reduced to an average of 130 ± 60 after 1–2 min while TTX was present. After the TTX was washed out, the number of spikes increased to 550 ± 280, and the original asynchronous spikes returned.

These results demonstrate a link between the fast, electrical “spiking” of the MDA-MB-231 cells and VGSC activity. TTX, a well-known VGSC blocker, reduced the extracellular electrical activity of these cells. Upon washout of the TTX, the cells resumed their previous electrical activity, confirming the rapid reversibility of the TTX action and the lack of any toxicity from the TTX concentration used. These results agree with our earlier study showing that intra-tumoral injection of TTX suppressed metastasis in a rat model of prostate cancer ({{cite key="B42" doi="10.1016/j.canlet.2012.03.036" pmid="22484465" text="B42"}}). Also, more recently, {{cite key="B41" doi="10.1002/jcp.29290" pmid="31612502" text="B41"}} showed that lowering extracellular sodium does significantly hyperpolarize the membrane potential.

## Random Telegraph Signal Noise

RTS noise can be characterized in terms of its “up” and “down” time. The “up” time refers to the duration of time when the square pulse is above the baseline level. The “down” time refers to the duration of time when the square pulse has returned to and remains at the baseline level. Two-level RTS is defined as a Lorentzian spectrum in the frequency domain ({{cite key="B22" doi="10.1063/1.1721637" text="B22"}}). The Lorentzian spectrum gives the frequency above which the spectrum rolls-off as f–2, conditioning the harmonic mean of both times, “up” and “down.” When the RTS amplitude is sufficiently higher than the background noise, the Lorentzian spectrum can be used to estimate both time constants ({{cite key="B18" text="Kolhatkar J. S., 2003"}}). A theoretical current PSD can also be derived from a two level signal as follows ({{cite key="B22" doi="10.1063/1.1721637" text="B22"}}):

(2)1τeff=1τUP+1τDOWN(3)SI(ω)=4(δI2)(τeffτUP+τDOWN⋅τeff1+ω2τeff2)Where ω = 2π*f* is the angular frequency and ∂⁡*I* is the amplitude of the current pulses.

The second electrical pattern revealed a wide square pulse shape as depicted in Figures 2B,E. This pattern consists of square pulses that maintain their amplitude between two different and well-defined states (inset of Figure 4A). The square-like pulses were characterized in terms of the length of time they are at an “up” state, τ*UP*, vs. a “down” state, τ*DOWN*. Since spikes with pulse widths in the order of <1 s are typically associated with previously seen VGSC activity, this analysis focused on pulses lasting 1 s or more.

The characterization of RTS is shown in Figures 4A,B with the time at an “up” state being typically 1–3 s, and the time at an “down” state around 1–5 s. Occasionally, these time intervals reached durations of 5 seconds or more. Figure 4C illustrates the PSD for the RTS noise, which shows the expected Lorentzian spectrum. The Lorentzian spectrum was calculated using (Equation 3) and is represented as a solid black line. Using the values τ*UP* = 1.1 s and τ*DOWN* = 2.5 s, one can model the RTS data and extract the overall characteristic times within 1260 RTS events. The experimental data is plotted in black dots illustrating a good match between the analytical model and the experimental data. In addition, the histogram of the recorded RTS amplitudes reveals three gaussian peaks at three distinct amplitude levels; 16, 52, and 107 pA and full width at half maximums of 9.6, 12.9, and 90.5 pA, respectively (Figure 4D). The amplitude histogram comprised 1260 RTS events extracted from 3 independent experiments. Patch clamp recordings have previously revealed the presence of RTS patterns on single-channel currents ({{cite key="B25" doi="10.1038/260799a0" pmid="1083489" text="B25"}}). The presence of RTS has been referred to stochastic processes of ion channels. However, in our work, as opposed to measuring a single cell, we record a cell cohort. We argue that the stochastic nature of individual ion channels combine within the surrounding cell cohort to create a transient behavior on long time-scales ({{cite key="B6" doi="10.1016/j.pbiomolbio.2004.01.015" pmid="15142744" text="B6"}}), that could lead to a localized extracellular traveling wave. Considering the electrode area and duration of each pulse, it is possible to estimate the wave speed. When a wave enters the measurement electrode, the potential increases relative to the counter electrode, resulting in an induced displacement current through the double layer capacitance. This appears as an increase in current in the electrical measurements and once the wave has left the measurement electrode, the current decreases back to its original level ({{cite key="B31" doi="10.1126/sciadv.1600516" pmid="28028533" text="B31"}}; {{cite key="B4" doi="10.3390/s19010139" pmid="30609788" text="B4"}}). The “up” states shown in the inset of Figure 4A, which go from the start of a pulse to when it returns to baseline level, typically range between 1 and 3 s. These timings were obtained when performing measurements on the 2 mm2 electrodes, which have a diameter of 1.6 mm. Therefore, the resultant wave speeds were of the order of hundreds of micrometers per second. These results are in close agreement with reported values for intercellular Ca2+ waves ({{cite key="B19" doi="10.1523/jneurosci.5319-10.2011" pmid="21325528" text="B19"}}).

To determine whether cell-cell calcium signaling was responsible for RTS patterns, the extracellular chelating agent EGTA was added to cultures for 10 min. Under normal conditions, cells exhibited RTS signals with amplitudes between 20 and 100 pA, as seen in Figures 5A,E. In addition, we also observed asynchronous spiking activity, similar to the one depicted in Figure 2D. In the presence of 1 mM EGTA, RTS signals were abolished. Yet, some asynchronous oscillations reaching up to 20 pA were observed (Figures 5B,F). Following EGTA removal and the addition of fresh normal medium, the cells remained quiescent for several hours before resuming RTS signals with amplitudes of 20–100 pA (Figures 5C,D,G). It is important to note that removal of calcium from cell culture medium disrupts the tight junctions between the cells which might explain the decrease in cell electrogenicity, during the first few hours following EGTA removal ({{cite key="B24" doi="10.1038/s41598-017-14697-y" pmid="29079771" text="B24"}}). Our analysis of cell morphology before during and after adding EGTA is depicted in Figures 5H–J, respectively. The tight junctions started to re-establish once EGTA is washed and fresh normal media is reintroduced (Figure 5J; {{cite key="B35" doi="10.1007/s00232-001-0182-2" pmid="12172640" text="B35"}}).

Calcium signaling is well known to orchestrate important events such as cell migration and metastasis ({{cite key="B40" doi="10.3389/fonc.2017.00171" pmid="28848710" text="B40"}}). For calcium to regulate migration, localized and temporally complex signals, within cell domains exist ({{cite key="B40" doi="10.3389/fonc.2017.00171" pmid="28848710" text="B40"}}). The generation and maintenance of long lasting calcium signals, in the seconds order, have been reported ({{cite key="B36" doi="10.1113/jphysiol.1992.sp019225" pmid="1334512" text="B36"}}; {{cite key="B7" doi="10.1146/annurev.ph.58.030196.002025" pmid="8815799" text="B7"}}) in such domains, and linked with invasiveness in breast and colon cancer ({{cite key="B17" doi="10.1158/0008-5472.CAN-10-1169" pmid="20651255" text="B17"}}; {{cite key="B30" doi="10.1007/s00249-016-1170-x" pmid="27665102" text="B30"}}). The RTS analysis, ultimately, could unfold these multifactorial and tightly regulated communication within cell cohorts and extracellular space. Thus, more experiments need to be undertaken to unambiguously understand the origin of RTS and to link RTS to collaborative calcium transients.

## Conclusion and Future Perspective

This work revealed, for the first time, the extracellular electrical activity produced by MDA-MB-231 and MCF-7 cells, which was recorded using highly sensitive MEAs comprising gold electrodes with an area of 2 mm2. It was found that the strongly metastatic MDA-MB-231 cells are electrically active with spontaneous spiking, whilst the MCF-7 cells showed only very low-level electrical excitability. This is consistent with MDA-MB-231 cells being electrically excitable in line with their metastatic ability ({{cite key="B9" text="Djamgoz M. B. A. (2011), 2011"}}; {{cite key="B10" doi="10.1098/rstb.2013.0092" pmid="24493741" text="B10"}}). The electrical behavior of MDA-MB-231 cells reveal an asynchronous pattern identified primarily as the product of their VGSC activity, as demonstrated by the TTX experiments. A slower signal pattern was also occasionally observed with similar characteristics to that of RTS noise. The inhibitory action of EGTA and the calculated wave speed for the RTS pattern suggests the involvement of intercellular Ca2+ waves. Ion channels involved in cell migration would be expected to regulate intracellular Ca2+ signaling, most likely coupling extracellular stimuli to cell migration. Therefore, this work demonstrated the possibility of using non-invasive, highly sensitive transducer devices to examine and pinpoint the origin of the electrical behavior of cancer cells. In future, it may be possible to use the sensor platform to investigate the pharmacological properties and action of drugs on cancer cell ensembles in a clinical setting.

## Data Availability Statement

The datasets generated and/or analyzed during the current study are available from the corresponding author on reasonable request.

## Author Contributions

PR and MD: conceptualization, resources, project administration, and funding acquisition. MR and AE: methodology, writing – original draft preparation. MR, SF, and AE: investigation. MR: data curation. PR, AE, and MD: writing – review and editing. PR, MD, DT, and ZB: supervision.

## Conflict of Interest

The authors declare that the research was conducted in the absence of any commercial or financial relationships that could be construed as a potential conflict of interest.

## Acknowledgments

We would like to acknowledge Dr. Sivapathasundaram Sivaraya, Dr. Michael Zachariadis, Michael Linham and David Chapman for technical support.

## Footnotes

**Funding.** We acknowledge financial support from the Pro Cancer Research Fund (PCRF) and the Royal Society Ref: IES\R3\ 183159.

## References

Drug Deliv. Transl. Res.Curr. Med. Chem.CA Cancer J. Clin.SensorsIntern. J. Biochem. Cell Biol.Prog. Biophys. Mol. Biol.Annu. Rev. Physiol.Am. J. Physiol. Cell Physiol.The Physiology of Bioelectricity in Development, Tissue Regeneration and CancerPhilos. Trans. R. Soc. B Biol. Sci.CancersMol. CancerClin. Cancer Res.EMBO Rep.FEBS Lett.Anticancer Res.+SCN5ACancer Res.Proceedings of the 33rd European Solid-State Device Research ConferenceJ. Neurosci.Biochim. Biophys. Acta Biomemb.Cancer Treat. Rev.J. Appl. Phys.Sens. Biosens. Res.Sci. Rep.NatureMol. CancerCancer CellNatureTrends Mol. Med.Eur. Biophys. J. EBJSci. Adv.Sci. Rep.Sci. Rep.Biochim. Biophys. ActaJ. Memb. Biol.J. Physiol.Cold Spring Harb. Perspect. Med.Proc. Natl. Acad. Sci. U.S.A.Nat. Nanotechnol.2 +Front. Oncol.J. Cell. Physiol.Cancer Lett.

## Associated Data

## Data Availability Statement

The datasets generated and/or analyzed during the current study are available from the corresponding author on reasonable request.

## Bibliography

- {{cite key="B1" doi="10.1007/s13346-018-0551-3" pmid="29978332" text="B1"}}  (2018). Al-Mahmood S., Sapiezynski J., Garbuzenko O. B., Minko T. (2018). Metastatic and triple-negative breast cancer: challenges and treatment options.
Drug Deliv. Transl. Res.
8
1483–1507. 10.1007/s13346-018-0551-3
- {{cite key="B2" doi="10.2174/092986709787002835" pmid="19149563" text="B2"}}  (2008). Arcangeli A., Crociani O., Lastraioli E., Masi A., Becchetti S. P. (2008). Targeting ion channels in cancer: a novel frontier in antineoplastic therapy.
Curr. Med. Chem.
16
66–93. 10.2174/092986709787002835
- {{cite key="B3" doi="10.3322/caac.21492" pmid="30207593" text="B3"}}  (2018). Bray F., Ferlay J., Soerjomataram I., Siegel R. L., Torre L. A., Jemal A. (2018). Global cancer statistics 2018: GLOBOCAN estimates of incidence and mortality worldwide for 36 cancers in 185 countries.
CA Cancer J. Clin.
68
394–424. 10.3322
- {{cite key="B4" doi="10.3390/s19010139" pmid="30609788" text="B4"}}  (2019). Cabello M., Ge H., Aracil C., Moschou D., Estrela P., Manuel Quero J., et al. (2019). Extracellular electrophysiology in the prostate cancer cell model PC-3.
Sensors
19:139. 10.3390/s19010139
- {{cite key="B5" doi="10.1016/j.biocel.2008.11.001" pmid="19041953" text="B5"}}  (2009). Chioni A.-M., Brackenbury W. J., Calhoun J. D., Isom L. L., Djamgoz M. B. A. (2009). A novel adhesion molecule in human breast cancer cells: voltage-gated Na+ channel beta1 subunit.
Intern. J. Biochem. Cell Biol.
41
1216–1227. 10.1016/j.bio
- {{cite key="B6" doi="10.1016/j.pbiomolbio.2004.01.015" pmid="15142744" text="B6"}}  (2004). Coombes S., Hinch R., Timofeeva Y. (2004). Receptors, sparks and waves in a fire-diffuse-fire framework for calcium release.
Prog. Biophys. Mol. Biol.
85
197–216. 10.1016/j.pbiomolbio.2004.01.015
- {{cite key="B7" doi="10.1146/annurev.ph.58.030196.002025" pmid="8815799" text="B7"}}  (1996). Crill W. (1996). Persistent sodium current in mammalian central neurons.
Annu. Rev. Physiol.
58
349–362. 10.1146/annurev.ph.58.030196.002025
- {{cite key="B8" doi="10.1152/ajpcell.00102.2011" pmid="21543740" text="B8"}}  (2011). Cuddapah V. A., Sontheimer H. (2011). Ion channels and tranporters in cancer. 2. Ion channels and the control of cancer cell migration.
Am. J. Physiol. Cell Physiol.
301
C541–C549.
- {{cite key="B9" text="Djamgoz et al., 2011"}} Djamgoz M. B. A. (2011) (2011). Djamgoz M. B. A. (2011). “Bioelectricty of cancer: voltage-gated ion channels and direct-current electric fields,” in The Physiology of Bioelectricity in Development, Tissue Regeneration and Cancer, (New York, NY: Taylor & Francis; ), 269–2
- {{cite key="B10" doi="10.1098/rstb.2013.0092" pmid="24493741" text="B10"}}  (2014). Djamgoz M. B. A., Coombes R. C., Schwab A. (2014). Ion transport and cancer: from initiation to metastasis.
Philos. Trans. R. Soc. B Biol. Sci.
369:20130092. 10.1098/rstb.2013.0092
- {{cite key="B11" doi="10.3390/cancers11111675" pmid="31661908" text="B11"}}  (2019). Djamgoz M. B. A., Fraser S. P., Brackenbury W. J. (2019). In vivo evidence for voltage-gated sodium channel expression in carcinomas and potentiation of metastasis.
Cancers
11:1675. 10.3390/cancers11111675
- {{cite key="B12" doi="10.1186/1476-4598-13-264" pmid="25496128" text="B12"}}  (2014). Driffort V., Gillet L., Bon E., Marionneau-Lambot S., Oullier T., Joulin V., et al. (2014). Ranolazine inhibits NaV1.5-mediated breast cancer cell invasiveness and lung colonization.
Mol. Cancer
13:264. 10.1186/1476-4598-13-264
- {{cite key="B13" doi="10.1158/1078-0432.ccr-05-0327" pmid="16061851" text="B13"}}  (2005). Fraser S. P., Diss J. K. J., Chioni A.-M., Mycielska M. E., Pan H., Yamaci R. F., et al. (2005). Voltage-gated sodium channel expression and potentiation of human breast cancer metastasis.
Clin. Cancer Res.
11
5381–5389. 10.1158/1078-0432.c
- {{cite key="B14" doi="10.1038/embor.2008.75" pmid="18451877" text="B14"}}  (2008). Fraser S. P., Pardo L. A. (2008). Ion channels: functional expression and therapeutic potential in cancer.
EMBO Rep.
9
512–515. 10.1038/embor.2008.75
- {{cite key="B15" doi="10.1016/0014-5793(95)00772-2" pmid="7649275" text="B15"}}  (1995). Grimes J. A., Fraser S. P., Stephens G. J., Downing J. E., Laniado M. E., Foster C. S., et al. (1995). Differential expression of voltage-activated Na+ currents in two prostatic tumour cell lines: contribution to invasiveness in vitro.
FEBS
- {{cite key="B16" doi="10.21873/anticanres.13410" pmid="31177119" text="B16"}}  (2019). Hero T., Buhler H., Kouam P. N., Priesch-Grzeszowiak B., Lateit T., Adamietz I. A. (2019). The triple-negative breast cancer cell line MDA-MB 231 is specifically inhibited by the ionophore salinomycin.
Anticancer Res.
39
2821–2827. 10.21873
- {{cite key="B17" doi="10.1158/0008-5472.CAN-10-1169" pmid="20651255" text="B17"}}  (2010). House C. D., Vaske C. J., Schwartz A. M., Obias V., Frank B., Luu T., et al. (2010). Voltage-gated Na+ channel SCN5A is a key regulator of a gene transcriptional network that controls colon cancer invasion.
Cancer Res.
70
6957–6967. 10.1158
- {{cite key="B18" text="Kolhatkar et al., 2003"}} Kolhatkar J. S. (2003). Kolhatkar J. S., Vandamme L. K. J., Salm C., Wallinga H. (2003). “Separation of random telegraph signals from 1/f noise in MOSFETs under constant and switched bias conditions. Essderc 2003,” in Proceedings of the 33rd European Solid-State D
- {{cite key="B19" doi="10.1523/jneurosci.5319-10.2011" pmid="21325528" text="B19"}}  (2011). Kuga N., Sasaki T., Takahara Y., Matsuki N., Ikegaya Y. (2011). Large-scale calcium waves traveling through astrocytic networks in vivo.
J. Neurosci.
31
2607–2614. 10.1523/jneurosci.5319-10.2011
- {{cite key="B20" doi="10.1016/j.bbamem.2014.12.016" pmid="25542783" text="B20"}}  (2015). Lastraioli E., Iorio J., Arcangeli A. (2015). Ion channel expression as promising cancer biomarker.
Biochim. Biophys. Acta Biomemb.
1848
2685–2702. 10.1016/j.bbamem.2014.12.016
- {{cite key="B21" doi="10.1016/j.ctrv.2017.11.003" pmid="29202431" text="B21"}}  (2018). Lee A., Djamgoz M. B. A. (2018). Triple negative breast cancer: emerging therapeutic modalities and novel combination therapies.
Cancer Treat. Rev.
62
110–122. 10.1016/j.ctrv.2017.11.003
- {{cite key="B22" doi="10.1063/1.1721637" text="B22"}}  (1954). Machlup S. (1954). Noise in semiconductors: spectrum of a two-parameter random signal.
J. Appl. Phys.
25
341–343. 10.1063/1.1721637
- {{cite key="B23" doi="10.1016/j.sbsr.2016.06.002" text="B23"}}  (2016). Medeiros M. C. R., Mestre A., Inácio P., Asgarif S., Araújo I. M., Hubbard P. C., et al. (2016). An electrical method to measure low-frequency collective and synchronized cell activity using extracellular electrodes.
Sens. Biosens. Res.
10
- {{cite key="B24" doi="10.1038/s41598-017-14697-y" pmid="29079771" text="B24"}}  (2017). Mestre A., Cerquido M., Inácio P., Asgarifar S., Lourenço A., Cristiano M., et al. (2017). Ultrasensitive gold micro-structured electrodes enabling the detection of extra-cellular long-lasting potentials in astrocytes populations.
Sci. Rep.
- {{cite key="B25" doi="10.1038/260799a0" pmid="1083489" text="B25"}}  (1976). Neher E., Sakmann B. (1976). Single-channel currents recorded from membrane of denervated frog muscle fibres.
Nature
260
799–802. 10.1038/260799a0
- {{cite key="B26" doi="10.1186/s12943-014-0277-x" pmid="25623198" text="B26"}}  (2015). Nelson M., Yang M., Dowle A. A., Thomas J. R., Brackenbury W. J. (2015). The sodium channel-blocking antiepileptic drug phenytoin inhibits breast tumour growth and metastasis.
Mol. Cancer
14:13. 10.1186/s12943-014-0277-x
- {{cite key="B27" doi="10.1016/j.ccr.2006.10.008" pmid="17157791" text="B27"}}  (2006). Neve R. M., Chin K., Fridlyand J., Yeh J., Baehner F. L., Fevr T., et al. (2006). A collection of breast cancer cell lines for the study of functionally distinct cancer subtypes.
Cancer Cell
10
515–527. 10.1016/j.ccr.2006.10.008
- {{cite key="B28" doi="10.1038/35021093" pmid="10963602" text="B28"}}  (2000). Perou C. M., Sørlie T., Eisen M. B., Rijn M. V. D., Jeffrey S. S., Rees C. A., et al. (2000). Molecular portraits of human breast tumours.
Nature
406
747–752.
- {{cite key="B29" doi="10.1016/j.molmed.2010.01.005" pmid="20167536" text="B29"}}  (2010). Prevarskaya N., Skryma R., Shuba Y. (2010). Ion channels and the hallmarks of cancer.
Trends Mol. Med.
16
107–121. 10.1016/j.molmed.2010.01.005
- {{cite key="B30" doi="10.1007/s00249-016-1170-x" pmid="27665102" text="B30"}}  (2016). Rizaner N., Onkal R., Fraser S. P., Pristerá A., Okuse K., Djamgoz M. B. A. (2016). Intracellular calcium oscillations in strongly metastatic human breast and prostate cancer cells: control by voltage-gated sodium channel activity.
Eur. Bio
- {{cite key="B31" doi="10.1126/sciadv.1600516" pmid="28028533" text="B31"}}  (). Rocha P. R. F., Medeiros M. C. R., Kintzel U., Vogt J., Araújo I. M., Mestre A. L. G., et al. (2016a). Extracellular electrical recording of pH-triggered bursts in C6 glioma cell populations.
Sci. Adv.
2:e1600516. 10.1126/sciadv.1600516
- {{cite key="B32" doi="10.1038/srep34843" pmid="27708378" text="B32"}}  (). Rocha P. R. F., Schlett P., Kintzel U., Mailänder V., Vandamme L. K. J., Zeck G., et al. (2016b). Electrochemical noise and impedance of Au electrode/electrolyte interfaces enabling extracellular detection of glioma cell populations.
Sci. R
- {{cite key="B33" doi="10.1038/s41598-018-23928-9" pmid="29615779" text="B33"}}  (2018). Rocha P. R. F., Silva A. D., Godinho L., Dane W., Estrela P., Vandamme L. K. J., et al. (2018). Collective electrical oscillations of a diatom population induced by dark stress.
Sci. Rep.
8:5484.
- {{cite key="B34" doi="10.1016/j.bbamem.2003.07.001" pmid="14561467" text="B34"}}  (2003). Roger S., Besson P., Le Guennec J.-Y. (2003). Involvement of a novel fast inward sodium current in the invasion capacity of a breast cancer cell line.
Biochim. Biophys. Acta
1616
107–111. 10.1016/j.bbamem.2003.07.001
- {{cite key="B35" doi="10.1007/s00232-001-0182-2" pmid="12172640" text="B35"}}  (2002). Rothen-Rutishauser B., Riesen F. K., Braun A., Günthert M., Wunderli-Allenspach H. (2002). Dynamics of tight and adherens junctions under EGTA treatment.
J. Memb. Biol.
188
151–162. 10.1007/s00232-001-0182-2
- {{cite key="B36" doi="10.1113/jphysiol.1992.sp019225" pmid="1334512" text="B36"}}  (1992). Saint D. A., Ju Y. K., Gage P. W. (1992). A persistent sodium current in rat ventricular myocytes.
J. Physiol.
453
219–231. 10.1113/jphysiol.1992.sp019225
- {{cite key="B37" doi="10.1101/cshperspect.a006098" pmid="25833940" text="B37"}}  (2015). Sever R., Brugge J. S. (2015). Signal transduction in cancer.
Cold Spring Harb. Perspect. Med.
5:a006098.
- {{cite key="B38" doi="10.1073/pnas.191367098" pmid="11553815" text="B38"}}  (2001). Sorlie T., Perou C. M., Tibshirani R., Aas T., Geisler S., Johnsen H., et al. (2001). Gene expression patterns of breast carcinomas distinguish tumor subclasses with clinical implications.
Proc. Natl. Acad. Sci. U.S.A.
98
10869–10874. 10.10
- {{cite key="B39" doi="10.1038/nnano.2012.265" pmid="23380931" text="B39"}}  (2013). Spira M. E., Hai A. (2013). Multi-electrode array technologies for neuroscience and cardiology.
Nat. Nanotechnol.
8
83–94. 10.1038/nnano.2012.265
- {{cite key="B40" doi="10.3389/fonc.2017.00171" pmid="28848710" text="B40"}}  (2017). White C. (2017). The regulation of tumor cell invasion and metastasis by endoplasmic reticulum-to-mitochondrial Ca2 + transfer.
Front. Oncol.
7:171. 10.3389/fonc.2017.00171
- {{cite key="B41" doi="10.1002/jcp.29290" pmid="31612502" text="B41"}}  (2020). Yang M., James A. D., Suman R., Kasprowicz R., Nelson M., O’Toole P. J., et al. (2020). Voltage-dependent activation of Rac1 by Nav 1.5 channels promotes cell migration.
J. Cell. Physiol.
235
3950–3972. 10.1002/jcp.29290
- {{cite key="B42" doi="10.1016/j.canlet.2012.03.036" pmid="22484465" text="B42"}}  (2012). Yildirim S., Altun S., Gumushan H., Patel A., Djamgoz M. B. A. (2012). Voltage-gated sodium channel activity promotes prostate cancer metastasis in vivo.
Cancer Lett.
323
58–61. 10.1016/j.canlet.2012.03.036
