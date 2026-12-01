---
title: "\\"Absolute Membrane"
year: "2025"
doi: "10.1021/acschemneuro.5c00670"
source_format: "xml"
source_path: "levin_archive/papers/2025AnaghaAbsoluteMembranePotentialRecordingWithAsapTypeGenetically.xml"
quality: "ok"
quality_reasons: ""
---

# \"Absolute Membrane
Potential Recording with ASAP-Type
Genetically Encoded Voltage Indicators Using Fluorescence Lifetime
Imaging

## Abstract

The electrical membrane voltage (V
m) characterizes the functional state of biological cells,
thus requiring
precise, noninvasive V
m-sensing techniques.
While voltage-dependent fluorescence intensity changes from genetically
encoded voltage indicators (GEVIs) indicate V
m changes, variability in sensor expression confounds the determination
of absolute V
m. Fluorescence lifetime
imaging microscopy (FLIM) promises a solution to this problem, as
fluorescence lifetime is expected to be unaffected by sensor expression
and excitation intensity. By examining ASAP1, ASAP3, JEDI-1P, rEstus,
and rEstus-NI (G138N:T141I) with one-photon-excited FLIM measurements,
we demonstrate that all sensors display a voltage-dependent lifetime.
Based on the highest lifetime change in the V
m range of −120 to 60 mV, rEstus-NI (798 ps) and ASAP3
(726 ps) are preferred for FLIM recordings. At a physiologically relevant V
m of −30 mV, the voltage sensitivity
of rEstus-NI (6.6 ps/mV) is 3.6 and 1.4 times greater than that of
ASAP1 and rEstus, respectively. As a proof of concept, we successfully
used rEstus-NI to estimate absolute resting V
m in HEK293T, A375 melanoma, and MCF7 breast cancer cells and
quantified spontaneous V
m fluctuations
in A375 cells.

## Introduction

The electrical membrane potential (*V*
m) is a key physiological property of biological
cells. During action
potentials in neurons and muscle fibers, *V*
m undergoes about 100 mV changes within milliseconds. *V*
m changes of much smaller amplitude, occurring over seconds
to hours, accompany essential processes such as cell-cycle progression,*−* cancer cell growth and migration,*,* tissue formation,
and wound healing.*,* The causal relationship between *V*
m changes and the aforementioned physiological
and pathophysiological functions remains a matter of intensive research.
Noninvasive sensors to accurately measure *V*
m are therefore vital for gaining a deeper understanding of the underlying
biological and physiological mechanisms.

Electrophysiological
techniques are regarded as the gold standard
for measuring *V*
m but suffer from low throughput
and high invasiveness. Optical methods employing voltage-sensitive
dyes or genetically encoded voltage indicators (GEVIs) provide an
alternative, offering spatial resolution, reduced invasiveness, ease
of use, and high throughput. While voltage-sensitive
dyes encounter challenges related to complex loading procedures, internalization,
and interference with membrane proteins,*,* GEVIs address
some of these drawbacks and serve as powerful tools for *V*
m measurement.*,*

Fluorescence
intensity (*F*) and fluorescence lifetime
(τlt) are the two most commonly used voltage-dependent
factors for bioimaging of voltage-dependent chromophores. While intensity-based *V*
m measurements can detect fast action potentials
and subthreshold events, they cannot provide absolute *V*
m values.*,* Single-color fluorescence intensity
recording fails to measure absolute *V*
m due to signal variability caused by sensor expression, cell morphology,
photobleaching, and variations in light intensity. Even with individual calibration for each instrument, absolute *V*
m measurements are problematic.*,* While ratio-based imaging strategies can correct for concentration-dependent
fluorescence changes,*,* wavelength-dependent photobleaching
can introduce errors. Analyzing the ratio
of photon emission from two fluorophores within the same sensor can
eliminate motion-induced optical signal changes.*,* The fusion of a second voltage-independent protein allows for absolute *V*
m measurements, but incorporating a second protein
can affect membrane trafficking, reduce sensor expression levels,
and may be impacted by unequal pH sensitivity of the chromophores.

Fluorescence lifetime-based measurements
of *V*
m promise improved quantification
for optical assessments of
absolute *V*
m. Fluorescence lifetime imaging
microscopy (FLIM) measures the duration a molecule remains in an excited
state before returning to a lower energy state by emission of a photon,
a parameter that strongly depends on the chromophore’s molecular
environment. Unlike fluorescence intensity, in a first approximation
fluorescence lifetime is independent of the fluorophore concentration,
bleaching, excitation intensity, and the spectral properties of the
detection system.*,* In principle, this makes FLIM
advantageous compared to intensity-based measurements, and attempts
to use FLIM with GEVIs, voltage-sensitive dyes, and genetically encoded
Ca2+ indicators to report absolute *V*
m or the intracellular Ca2+ concentration have shown
some promise.*,−*

In GEVIs employing Förster
resonance energy transfer (FRET),
changes in τlt arise from variations in FRET efficiency. However, many of the top-performing GEVIs in
terms of voltage sensitivity, brightness, and speed belong to the
ASAP family of sensors, which contain a voltage-sensing domain (VSD)
fused to a circularly permuted GFP (cpGFP) (Figure S5A). The VSD undergoes a voltage-dependent conformational
change, which in turn alters the fluorescence brightness of the cpGFP
domain. As ASAP-type sensors do not rely on quenching of a FRET donor,
the relationship between *F* and τlt is nontrivial. Changes in *F* can result from alterations
in the absorption coefficient or the fluorescence quantum yield, while
only the latter directly affects the fluorescence lifetime. A previous study has demonstrated voltage-dependent
changes in τlt of ASAP1 under two-photon excitation.

Here we examined the voltage-dependent fluorescence lifetime of
the state-of-the-art ASAP1-derived sensors ASAP3, rEstus, and JEDI-1P. We found that ASAP3 and rEstus exhibit substantially
higher voltage-dependent lifetime changes compared to ASAP1 and JEDI-1P.
For all ASAP derivatives, the voltage of maximal sensitivity for lifetime
changes (*V*
hτ) was shifted to more
positive values compared to the voltage of maximal sensitivity for
intensity changes (*V*
hF). We thus selected
a rEstus variant (rEstus-NI) for which the voltage of highest sensitivity
of τlt changes is aligned with physiologically relevant
resting membrane potentials. rEstus-NI enabled absolute *V*
m measurements of steady-state *V*
rest in cancer cell lines, as well as the detection of spontaneous,
dynamic *V*
m changes in nonexcitable cells.

## Results and Discussion

## Fluorescence Lifetime Imaging of V
m Using ASAP1-Derived GEVIs

In 2015, Brinks et al. showed
that τlt of ASAP1 depends on voltage. Since then, several ASAP1-derived GEVIs with
improved properties, such as increased sensitivity, speed, and brightness,
have been developed. Given the brightness and high voltage sensitivity
of *F* at *V*
rest of rEstus, we examined the usefulness of this sensor and
derivatives for τlt recordings for absolute *V*
m determination.

After expression of the
GEVIs in HEK293T cells, *F* and τlt were measured using a confocal laser-scanning microscope equipped
with a white-light laser for excitation. *V*
m of the cells was controlled with whole-cell patch clamp. For further
analysis, we used the membrane-delimited *F* and the
pixel-wise measured τlt (Figure S1A). The latter was determined by fitting the arrival time-distribution
of photon counts after an excitation pulse with deconvoluted double-exponential
functions (Figure S1B), then yielding the
intensity-weighted average τlt. Single-exponential
fits did not sufficiently describe the data (Figure S1C), as also discussed in more detail below. Images were taken
at a frame rate of about 1/100 ms while the voltage followed the protocol
shown in FigureA
(top). The time course of mean *F* and τlt values for rEstus are shown in FigureA. As indicated earlier,
*F* is strongly voltage-dependent, with
a change by about 70% when the voltage is altered from −120
to 60 mV. As is typical for cpGFP variants, there is an initial fluorescence
loss, presumably due to photoswitching. Under the illumination paradigm used for FLIM applications, the
time constant for photoswitching was about 1 s, thus becoming saturated
before the calibration protocol began. During the course of this calibration
experiment (132 s), *F* at −60 mV diminished
by about 20%, presumably due to photobleaching. The mean τlt exhibited a strong dependence on voltage, ranging from 2.68
ns at −120 mV to 2.06 ns at 60 mV. Notably, τlt was not affected by the prominent loss of fluorescence at the start
of the recording. τlt values at −60 mV decreased
by 95 ps during the course of the calibration experiment. The time-dependent
changes in *F* and τlt were corrected
for estimated exponential bleaching (*F*) and drift
(τlt), thereby considering the data values at 20
s following image acquisition (black arrow in FigureA, bottom) as a reference (FigureB).

*F* and τlt were
averaged for the
second half of the 4 s voltage pulses (20 frames) to account for the
initial rising phase, which was particularly prominent in *F*(*t*). The voltage dependencies of the resulting
mean values (FigureC) were described using Boltzmann distributions (eq) to yield the maximal voltage-dependent
signal change, as well as the half-maximal voltage (*V*
h) and the slope factor (*k*
h) characterizing the voltage dependence. The following parameters
characterize rEstus as a FLIM-based sensor for *V*
m: there is a change in τlt (Δτlt) of 620 ± 14 ps (*n* = 5) between −120
and 60 mV, and τlt is not affected by photoswitching. *V*
h values derived from *F* (*V*
hF) and τlt (*V*
hτ) differ by about 45 mV (−49.6 ± 2.3
mV vs −3.2 ± 2.3 mV), while the voltage dependencies are
about the same (*k*
hF 34.8 ± 1.5 mV
and *k*
hτ 34.2 ± 1.0 mV, respectively).

The difference between the optimal voltage sensitivity of *F* and τlt places *V*
hτ near complete cell depolarization. For studying typical
resting membrane voltages around −50 mV, a GEVI with a left-shifted *V*
hτ would be desirable. Therefore, we evaluated
rEstus variants originating from site-saturation mutagenesis of residues
G138 and T141, located in segment 3 of
the voltage-sensing domain (Figure S5A),
and selected G138N:T141I (rEstus-NI or ASAP3:S318A:Y141I:Q396R) for
further analysis in FLIM experiments because of its left-shifted voltage
dependence of fluorescence change. As shown in FigureD,E, Δτlt of rEstus-NI
was even larger than that for rEstus: 798 ± 35 ps between −120
and 60 mV (*n* = 5, two-tailed *t* test: *p* = 0.004). As for rEstus, τlt is not affected
by photoswitching. Within the calibration of 132 s, *F* at −60 mV diminished by about 5.5% and τlt values at −60 mV decreased by 63 ps. *V*
h values derived from *F* (*V*
hF) and τlt (*V*
hτ) differ by about 66 mV (−95.4 ± 1.9 mV vs −29.2
± 1.7 mV), while the voltage dependencies are about the same
(*k*
hF 36.6 ± 1.2 mV and *k*
hτ 35.9 ± 1.4 mV, respectively) (FigureF). Thus, the midpoint of the
τlt–V relationship of rEstus-NI is left-shifted
by about 25 mV relative to rEstus (two-tailed *t* test, *p* < 0.001) and therefore better suitable for physiological
applications.

Given these properties of rEstus-NI, pixel-wise
analysis of the
intensity-weighted fluorescence lifetime provides sharp FLIM images
when pixels with low photon counts are excluded (FigureG). In the Supporting Information
(Figures S2–S4) it is furthermore
demonstrated that τlt of a given voltage-clamped
cell is normally distributed, how τlt is composed
of voltage dependent fast and slow lifetime components, and how these
components depend on the voltage.

To compare the lifetime-dependent
signal of rEstus and rEstus-NI
with other state-of-the-art sensors, we also measured the voltage-dependent
τlt of ASAP1 and its more recent derivatives, ASAP3
and JEDI-1P. We confirmed the voltage dependence of τlt for ASAP1, as previously shown by Brinks et al.: Δτlt was 310 ± 31 ps (*n* = 6), varying from 2.14 to 1.83 ns (FigureA,B). This change is less than half of the
Δτlt of rEstus-NI. Estimates based on fitting
a Boltzmann distribution to τlt(*V*) (eq) lead to the
conclusion that ASAP1 is not suitable for FLIM measurements due to
the very negative half-maximal voltage *V*
hτ of −73.7 ± 3.8 mV, thus leaving most of the voltage-dependent
Δτlt outside the physiological *V*
m range.

ASAP3 exhibited a total Δτlt of 726 ±
26 ps (*n* = 5) with *V*
hτ of −13.2 ± 2.9 mVa midpoint voltage between
that of rEstus and rEstus-NI. JEDI-1P performed less favorably in
FLIM applications; its τlt ranged from 2.42 ns (−120
mV) to 2.14 ns (60 mV), resulting in a total Δτlt of only 280 ± 25 ps (*n* = 5). *V*
hτ of JEDI-1P was 2.1 mV, indicating a substantial
rightward shift compared to ASAP1. It also showed an approximate 43
mV shift relative to its own *V*
hF. Of all
tested sensors, rEstus-NI and ASAP3 performed best in FLIM recordings,
with the largest lifetime change and a well-positioned *V*
hτ; they were followed by rEstus, ASAP1, and JEDI-1P
(FigureF). rEstus,
rEstus-NI, and ASAP3 all share the same linker connecting S3 of the
VSD to cpGFP (147GT-FRGD151), whereas ASAP1
(147LAAFNSH152) and JEDI-1P (147LAAFNSE152) differ in this region. Residues 151/152 are thought to
directly interact with the chromophore, which might explain the similarity
in the lifetime responses of rEstus, rEstus-NI, and ASAP3 compared
with those of ASAP1 and JEDI-1P.

Since the sensor brightness
is an important factor for the accuracy
of τlt determination, we estimated the molecular
brightness of the voltage-sensitive cpGFP moiety of the sensors by
generating N-terminal fusion proteins with voltage-independent red-fluorescent
mKate2, which compensates for variations in expression levels. While ASAP3 and rEstus-NI provide a large Δτlt within the physiological voltage range, rEstus and JEDI-1P
(rEstus vs JEDI-1P Tukey posthoc test, *p* = 0.95),
are approximately twice as bright as ASAP3 and ASAP1 (ASAP3 vs ASAP1, *p* = 0.99; e.g., rEstus vs ASAP1, *p* <
0.001) (FiguresC
and S5); the brightness of rEstus-NI is
intermediate. At present, we cannot infer the physical reason for
the apparent difference in brightness. While it is possible that the
structural differences between ASAP3, rEstus, and rEstus-NI affect
the absorption coefficient or the total extent of voltage-sensor movement,
it is also conceivable that differences in protein maturation contribute.

The Δτlt of ASAP1 aligns well with results from earlier two-photon FLIM measurements. The sensitivity of ASAP1 at −50 mV of
less than 2 ps/mV defines clear limits of this GEVI for FLIM-based *V*
m measurements. The same applies to JEDI-1P (1 ps/mV). ASAP3 and rEstus, both very efficient *F*-based *V*
m indicators, performed
much better in FLIM with maximum sensitivities of about 5 ps/mV. rEstus-NI,
with a peak sensitivity of about 6 ps at −50 mV and a Δτlt of 798 ps, ranges on top of the ASAP family.

In addition
to the absolute voltage-dependent changes in *F* or
τlt, the voltage of the largest sensitivity
(*V*
h) and the steepness factor (*k*
h) are important parameters for sensor optimization.
For all GEVIs investigated, *V*
hτ values
(blue squares) are right-shifted with respect to the *V*
hF values (green circles), while the voltage sensitivities
(*k*
h) of *F*(*V*) and τlt(*V*) are approximately
the same (FigureE);
ASAP1 appears to be an exception, but for this sensor *k*
h cannot be estimated well because of its strongly left-shifted *V*
h. This difference could partly be related to
an unequal voltage dependence of the quantum yield and the absorption
coefficient.*,* Based solely on *F*(*V*), it cannot be predicted if a cpGFP-based GEVI
is suitable for FLIM-based *V*
m measurements.
Furthermore, the similarity of *k*
h between
rEstus and rEstus-NI furthermore indicates that the mutation G138N:T141I
did not affect the charge transfer associated with the voltage-sensor
movement.

Conformational changes in the VSD may alter the absorption
coefficient
and/or the lifetime of the excited state. We observed a slow component
in the *F* traces, which was predominantly seen at
negative voltages and was absent in the lifetime recordings. It has
been shown that the VSD of voltage-sensing phosphatases resides in
the down or down-minus state at very negative voltages, while at positive
voltages, it makes a transition to the up or up-plus state. As demonstrated for rEstus-NI in Figure, the fraction of *F* related to lifetime-dependent changes was larger at positive voltages
and strongly diminished at negative voltages. This suggests that during
a depolarizing voltage step the initial section of the VSD movement
from the bright down state primarily affects the absorption coefficientpotentially
through recovery from reversible *cis*–*trans* isomerization of the chromophore and/or a change in
the degree of the protonation of the chromophorewhile the
later part of the movement predominantly influences the excited-state
lifetime.

The initial photoswitching of rEstus-NI (FigureD) was similar to
that of rEstus (FigureA); the slow loss
of *F* during a calibration measurement, presumably
resulting from photobleaching, was only 5.5%, and the drift in τlt at −60 mV amounted to −63 ps. While a certain
drift in τlt was observed for all examined GEVIs,
ASAP3 and rEstus-NI appear better than the others with respect to
bleaching (FigureD). In experiments in which τlt was only measured
at the begin and the end of the 130 s episode without any light application
between, the drift in τlt was diminished to −9.8
± 2.2 ps (*n* = 9), indicating that the drift
is primarily induced by photochemical modifications and not merely
by the recording time. Perhaps there is a slight bias arising from
a differential trend in the amplitudes of the fast and slow fluorescence
lifetime components (Figures S2–S4) or an influence of background fluorescence with a different photosensitivity
than the GEVIs. Whatever the reason for the minor decline in τlt, it does not present a serious problem if calibration and
final measurements are conducted within a similar time frame and illumination
intensity.

The kinetics of *F* and τlt following
a sudden voltage step was markedly different. For voltage steps starting
from −60 mV (termed “on”), there is a prominent
slow phase in *F* with a time constant, τs,on, of about 1.5 s with a relative fraction (*r*
s) of 45% at −120 mV (FigureE; for full analysis, see Figure S6); however, the fluorescence lifetime does not show
this component, rendering its time course limited by the time resolution
of the FLIM measurements. The slow components in *F* during the repolarizing voltage steps to −60 mV (τs,off) were also partially observed in the time course of τlt (FigureE). Thus, only part of the voltage-dependent fluorescence emitted
by rEstus-NI is directly related to *F* changes resulting
from lifetime changes. The amplitude of this fraction exhibits an
exponential voltage dependence, tending to about 18% at strongly depolarized
membranes (Figure S6). The voltage dependencies
of the fast component and the maximum amplitude in *F*(*t*) after voltage changes (Figure S6) suggest that the midvoltage of τlt(*V*) (*V*
hτ = −29.2
± 1.4 mV) appears to be related to *V*
hF of the fast component (−56.0 ± 2.3 mV) (*V*
hF of the maximal fluorescence was −93.4 ±
2.9 mV). The slow component is not seen in τlt and,
therefore, may result from equilibration of the fluorophore’s
photoswitching.

In principle, ASAP-based GEVIs can be used ratiometrically
by exciting
at 400 and 480 nm. However, the GEVI’s
fluorescence at 400 nm is not only small but also typically confounded
by endogenous background fluorescence, such that recording the lifetime
with excitation at 480 nm offers advantages. Moreover, τlt does not seem to be affected by photoswitching. Since *F* is diminished by about 30% after the start of illumination,
preillumination of more than 1 s is needed for the fluorophore to
reach an equilibrium in the photoswitched state before *F* data can be collected. This initial transient component is absent
in the time course of τlt. In addition, while step-changes
in *V*
m result in a fast and slow *F* response, τlt is dominated by a fast
component. Although the underlying mechanisms remain to be investigated,
the primary reason appears to be a voltage dependence of the photoswitching
equilibrium, which affects *F* but which does not impact
τlt. The absence of a slow component, as seen in
the *F*(*t*) traces, is an advantage
when recording τlt(*t*) in FLIM experiments,
thus providing a stable *V*
m signal about
200 ms after a step-change in the applied voltage (Figure S6A). It must be noted that our experiments were not
optimized for speed but rather aimed at collecting absolute *V*
m information from many cells in parallel; recording
speed can be improved at the expense of spatial resolution by increasing
the frame rate. Furthermore, FLIM requires more photons for analysis
and therefore longer recording time than fluorescence intensity measurements
and, hence, is more prone to fluorophore bleaching.

Since it
is not a priori clear if altered pH has the same impact
on τlt as it has on *F*, we performed
a patch-clamp calibration of rEstus-NI in HEK293T cells in extracellular
buffers with pH values between 6.4 and 7.9 and found a minor change
in τlt at −120 mV (<50 ps), while *F* relative to the fluorescence intensity of mKate2, which
is intracellular, underwent a marked change from 7.5 ± 0.2 at
pH 7.9 to 2.0 ± 0.1 at pH 6.4. The median τlt and the distribution measured for fixed HEK293T cells with a *V*
m of approximately 0 mV supports that in the
mentioned pH rangegiven prior calibration of τltrEstus-NI provides realistic estimates of *V*
m (Figure S7). It is remarkable
how *F* at −120 mV is affected by pH variation
compared with the rather pH-resistant fluorescence lifetime (Figure S7C). However, extracellular changes in
pH still requires new calibration of the sensor due to pH-dependent
shifts in *V*
h and *k*
h (Figure S7D, E). At lower pH, *V*
hF and *V*
hτ are left-shifted, and *k*
hF and *k*
hτ become smaller. Both effects are compatible
with progressive protonation of the voltage-sensing domain, resulting
in an increased effective gating charge (smaller *k*
h) and a shift in the equilibrium voltage (smaller *V*
h).

## Analysis of K+-Channel Expressing Cells with FLIM
Measurements

As shown above, all GEVIs tested exhibit voltage-dependent
τlt changes. We next examined whether ASAP-type GEVIs
can be used to measure absolute *V*
m by
capturing FLIM images of independent cell populations. Since rEstus-NI
performed best in terms of τlt voltage sensitivity
and brightness, we used this sensor to study the impact of overexpressing
large-conductance Ca2+- and depolarization-activated K+ channels (BKCa, encoded by *KCNMA1*) in HEK293T cells on the resting membrane potential. BKCa channels are coactivated by an increase in the intracellular Ca2+ concentration ([Ca2+]i) and cell depolarization.
Under resting conditions of HEK293T cells with low [Ca2+]i and *V*
rest of about −40
mV, the activity of wild-type BKCa channels is expected to be close to the detection limit.
Therefore, we also examined BKCa together with its auxiliary
subunit BKγ1 (encoded by *LRRC26*), which increases
the channel’s activity even under resting conditions. For current traces in HEK293T cells, see Figure S9.

Using rEstus-NI in HEK293T cells
overexpressing BKCa, we observed that this channel hyperpolarized
the cells from a median *V*
m of −39.9
mV for HEK293T cells expressing rEstus-NI only to −48.3 mV
(Wilcoxon Rank Test: *p* < 0.001). When the cells
were treated with the ionophore gramicidin, their median *V*
m changed to −1.4 mV under control conditions and
to −11.8 mV for BKCa-containing cells (Figure). In the presence
of BKγ1, the cells hyperpolarized even further (median −68.6
mV), and *V*
m was shunted with subsequent
gramicidin application to −6.1 mV (FigureC,F,H).

The estimates of τlt were homogeneous
in the plasma
membrane area of individual cells, provided that fluorescence originating
from intracellular components is masked. However, there was considerable
variability in τlt between cells (FigureA–F). As expected from
the saturation of the τfl(*V*
m) characteristics at extreme low and high *V*
m values (FigureB) and as applicable to all GEVIs with high sensitivity, there
are noticeably more outliers after conversion of τfl to *V*
m values outside the sensor’s
optimum voltage range (FigureH), thus justifying the use of medians for estimating the
average *V*
m of an ensemble of cells. For
rEstus-NI, τfl(*V*) becomes shallow
at strong hyperpolarization (≈−100 mV) so that the sensitivity
approaches values as determined for ASAP1 (FigureB). However, in its optimum voltage range,
the sensitivity of rEstus-NI permitted detecting a slight hyperpolarization
of the cells induced by the expression of BKCa channels
(from −40 to −48 mV) when considering the median of
>50 cells (FigureH). This result is remarkable because BKCa channels are
not expected to be activated, and hence K+ conducting,
under resting conditions of *V*
m and the
intracellular Ca2+ concentration of about 100 nM (Figure S9). It is conceivable that the small
hyperpolarization is mediated by occasional BKCa opening
events, triggered by noise in *V*
m and/or
[Ca2+]i of resting HEK293T cells. The activity
of BKCa channels is augmented at resting *V*
m and [Ca2+]i by coexpression of
the BKγ1 subunit (Figure S9), and
this effect was clearly detected in the FLIM measurements as an additional
hyperpolarization to about −69 mV. Thus, the combination of
BKCa and rEstus-NI or ASAP3 in HEK293T cells should be
suitable for FLIM-based pharmacological screening for BKCa agonists (so-called BKCa openers) without the need to
manipulate [Ca2+]i. In the additional presence
of BKγ1, also the effect of BKCa antagonists should
be accessible with FLIM by measuring cell depolarization.

## Application of rEstus-NI in Mammalian Cancer Cell Lines

The applicability of rEstus-NI to other cell lines was examined by
calibrating the sensor in MCF-7 epithelial breast cancer cells (adenocarcinoma)
and A375 malignant melanoma cells. The voltage dependencies of *F* and τlt were similar to the results obtained
in HEK293T cells (FigureA,B); for calibration constants see Table S3.

The distribution of lifetimes in larger cell populations
without
voltage-clamp control was measured after transient transfection of
A375 and MCF-7 cells with plasmid coding for rEstus-NI. Subsequently,
the cells were treated with 1 μM gramicidin; gramicidin is a
cation ionophore with weak selectivity that equilibrates the ion gradients
across the membrane and drives *V*
m toward
0 mV. The lifetimes were converted to apparent *V*
m values according to the above calibration. From the data
shown in FigureC
we can derive several conclusions: (i) The violin plots indicate that
for A375 and MCF-7 cells there is a wide distribution of apparent *V*
m values with obvious extreme outliers. It is
therefore appropriate to consider the median of the distributions,
which yields a median resting *V*
m of −50.2
mV for A375 and −62.7 mV for MCF-7 cells. (ii) After gramicidin
application, A375 and MCF-7 cells depolarized as expected, reaching
median *V*
m values of 3.7 and −11.4
mV, respectively (Wilcoxon Rank Test: *p* < 0.001
for both). (iii) Especially for MCF-7 cells the distribution became
substantially narrower (standard deviation of 21.7 mV under control
conditions reduces to 8.0 mV in gramicidin; Wilcoxon Rank Test for
the deviations from the median: *p* < 0.001), suggesting
that part of the large *V*
m scatter under
control conditions must be related to *V*
m. The same conclusion cannot be drawn directly for A375 cells because
the scatter in *V*
m was not much affected
by gramicidin (*p* = 0.29). If the calibration is based
on a representative set of cells, the median *V*
m value of a population of cells may still yield realistic
estimates, but this estimate does not necessarily apply on a single-cell
basis.

We furthermore investigated whether rEstus-NI could detect
endogenous *V*
m fluctuations in nonexcitable
cells, potentially
by associating true *V*
m amplitudes. For
this purpose, we recorded the time dependence of *F* and τlt of individual A375 cells and converted
the lifetimes to *V*
m estimates. As shown
for one such example in FigureD, disregarding the initial drop in fluorescence due to photoswitching, *F* and τlt fluctuated in a highly correlated
manner, with lifetime excursions being on the order of more than 100
ps (blue, median τlt = 2.37 ns, s.d. = 0.04 ns).
In the converted *V*
m trace (red), these
fluctuations are seen as hyperpolarizing events of about 20–30
mV from a resting voltage of about −40 mV (median *V*
m = −42.3 mV, s.d. = 7.8 mV). The events lasted
up to about 10 s. For more examples, see Figure S10.

These spontaneous hyperpolarizing events observed
here might be
caused by the spontaneous opening of Ca2+-activated K+ channels (*KCNN4*), which are present in A375
cells. Recent studies by our group and
others have revealed that various nonexcitable cells exhibit endogenous
electrical activity.*,* Quicke et al. reported spontaneous *V*
m fluctuations in various breast cancer cell
lines, including the highly aggressive MDA-MB-231 cells. While the dynamic nature of *V*
m in nonexcitable cells has only recently gained attention,
it is well established that ion channels can contribute to tumor development.
For instance, the blockade of *KCNN4*-encoded channels
in A375 cells enhances apoptosis. However,
mechanistic insights into the mode of action of ion channels during
development and disease progression require
tools capable of measuring absolute *V*
m and its dynamics, and FLIM of ASAP3-, rEstus-, or rEstus-NI-expressing
cells can contribute to this emerging field of science.

## Conclusions

Fueled by the demand for noninvasive sensors
of the cellular membrane
potential, recent developments have resulted in a plethora of fluorescent
genetically encoded voltage indicators. Some GEVIs of the ASAP family
feature high voltage sensitivity of fluorescence intensity, thus requiring
the voltage of maximum sensitivity to be aligned with the sensor application.
Moreover, the fluorescence intensity is strongly affected by factors,
such as photobleaching, photoswitching, and cell motility. Here we
showed how fluorescence lifetime imaging microscopy eliminates some
of these confounding factors. Among the ASAP family of GEVIs, ASAP3
and rEstus-NI provide a voltage sensitivity of the fluorescence lifetime
suitable for measuring absolute *V*
m. As
demonstrated for rEstus-NI, these sensors detect minute alterations
of *V*
m induced by ion channel activity,
are applicable to cancer cell lines, and provide experimental access
to the noninvasive recording to membrane voltage dynamics.

## Methods

## Generation of DNA Plasmids for Expression in Mammalian Cell
Lines

Expression plasmids of the following genetically encoded
voltage indicators were constructed using standard molecular biology
methods: ASAP1, ASAP3, rEstus, and JEDI-1P. rEstus was derived from ASAP3, harboring the
mutations N138G, Y141T, and Q396R in the voltage-sensing domain and
S318A in the cpGFP part of the sensor (rEstus = ASAP3-N138G:Y141T:S318A:Q396R).
During the optimization for FLIM applications, the following variant
was selected from a previous mutagenesis screen: rEstus-G138N:T141I (rEstus-NI), which is equivalent to
ASAP3-Y141I:S318A:Q396R. All mutation positions are given relative
to the N terminus of ASAP3. To determine the relative molecular brightness,
all GEVI constructs were also produced as fusion constructs with the
red fluorescent protein mKate2 being placed at the N terminus (thus
intracellular) of the GEVI, as previously described.

To study the impact of K+ channel expression
on *V*
m, we used the human large-conductance
Ca2+- and depolarization-activated K+ channel
α subunit (*KCNMA1*, BKα, NP_002238). LRRC26
(NP_001013675), a leucine-rich repeat-containing protein that functions
as an auxiliary γ1 subunit of BKCa channels (BKγ1),
was fused to the C-terminus of BKα with a short linker (encoding
the sequence “KLT”) using a *Hind*III
site. The BKα and BKγ1 proteins form a complex after cleavage
by endogenous peptidases at an endogenous signal peptide within LRRC26,
as described previously.

All variants
were inserted into a pcDNA3.1 vector with a CMV promoter.
Cloning primers were synthesized using Sigma-Aldrich’s DNA
oligos service. All constructs were verified by DNA sequencing.

## Cell Culture and Transfection

Human embryonic kidney
293T (HEK293T, CAMR; Porton Down, Salisbury, UK) cells and MCF-7 cells
(ECACC; Porton Down, Salisbury, UK) were cultured in a medium consisting
of a 1:1 mixture of Dulbecco’s Modified Eagle’s Medium
and Nutrient Mixture F-12 (DMEM-F12, Thermo Fisher Scientific, Waltham,
MA, USA), supplemented with 10% fetal bovine serum (FBS). The cells
were maintained in a humidified incubator at 37 °C with 5% CO2. A375 cells (ATCC, Manassas, VA, USA) were cultured in DMEM
(Sigma-Aldrich) supplemented with 10% FBS, at 37 °C with 10%
CO2.

For combined electrophysiology and FLIM experiments,
cells were plated on 35 mm glass-bottom dishes (Ibidi, Martinsried,
Germany) at a density of 10,000 cells per dish. HEK293T cells were
transfected with 1 μg of plasmid DNA per dish using the ROTIFect
transfection kit (Carl Roth, Karlsruhe, Germany) the following day.
MCF-7 and A375 cells were transfected with 1 μg of DNA using
the SF Cell Line 4D-Nucleofector kit (Lonza, Basel, Switzerland) according
to the manufacturer’s instructions by electroporation (4D-Nucleofector,
Lonza).

For FLIM imaging experiments, 0.5 μg of *KCNMA1* or *KCNMA1*-*LRRC26* plasmid was cotransfected
with 0.5 μg of rEstus-NI DNA per dish. To minimize cell–cell
contacts, cells were trypsinized and reseeded 1 day after transfection.
The actual recordings were obtained 2 days post-transfection.

In indicated cases, cells were fixed with 1 mL of 4% paraformaldehyde
(PFA) for 5 min. After removing the PFA, the cells were washed with
1 mL PBS and subsequently kept in 2 mL PBS for recording.

## Electrophysiological Control of the Membrane Voltage

The fluorescent voltage sensors were calibrated using simultaneous
fluorescence and fluorescence lifetime measurements and electrophysiological
patch-clamp recordings. Whole-cell patch-clamp measurements were conducted
with an EPC10 amplifier and PatchMaster acquisition software (HEKA
Elektronik, Lambrecht, Germany). Pipettes were fabricated from borosilicate
glass with filament; tips were coated with dental wax and fire-polished
to yield resistances between 1.0 and 2.0 MΩ. The series resistance
was corrected electronically by up to 75%. The holding membrane voltage
was −60 mV, and membrane voltages ranging from −120
to 60 mV in steps of 20 mV were examined, each step lasting 4 s, during
which 42 FLIM frames were acquired (FigureA, top). The first segment at −60
mV was longer than the subsequent segments in order to saturate the
loss of fluorescence intensity caused by photoswitching.

The
bath solution was (in mM) 146 NaCl, 4 KCl, 2 CaCl2, 2 MgCl2, and 10 HEPES; pH 7.4 (NaOH). The pipet solution contained
(in mM) 130 KCl, 2.5 MgCl2, 10 EGTA, and 10 HEPES; pH 7.4
(KOH). For the indicated experiments, the concentration of KCl in
the extracellular recording buffer was reduced to 2 mM. All recordings
were obtained at room temperature (20–23 °C).

For
FLIM measurements of cells without voltage-clamp control, cell
culture dishes were prepared in the same manner as for patch-clamp
experiments. A375 and MCF-7 cells were transiently transfected with
DNA coding for rEstus-NI. Before the experiment, the transfected cells
were washed with 1 mL of external solution containing 5 mM glucose,
and then kept in 2 mL of the same solution. For experiments involving
gramicidin, a cation channel with weak ion selectivity, to short-circuit
the membrane voltage, 1 μL of a 2 mM stock solution of gramicidin
D (G5002, Sigma-Aldrich) in ethanol was added to 2 mL of external
solution with 5 mM glucose. Imaging was performed 10–20 min
after the medium was exchanged.

## Fluorescence Lifetime Imaging

Fluorescence lifetime
imaging experiments were conducted using an inverted confocal laser-scanning
microscope equipped with a white-light laser (DMI8 inverted microscope
and SP8 Falcon confocal laser scanner, Leica, Germany). Data were
acquired with Leica Application Suite X version 3.5.7 software. To
integrate confocal FLIM imaging with patch-clamp electrophysiology,
the live data mode software module and trigger box were employed.
The white-light laser (NKT Photonics, Denmark) was operated at 85%
power; 20% of the laser power at 480 nm was used for excitation, with
a repetition rate of 40 MHz. Full laser power at 480 nm corresponds
to 20 μW of average laser power in the focal plane of the 63×
oil immersion microscope objective (HC Plan Apo CS2, Leica). Fluorescence
lifetime images were measured with a confocal hybrid detector (HyD
SMD, Leica) by time-correlated single-photon counting in the spectral
range of 490 to 600 nm in xyt scanning mode using the following scanning
parameters: zoom 5, 36.9 μm field of view, 128 × 128 pixels,
scan speed of 1400 lines/s, and an 88.12 μm pinhole size corresponding
to 1 airy unit at 535 nm. Lifetime data acquisition was performed
with a 100 ps sampling interval and a 25 ns time window, thus collecting
250 temporal data points.

For calibration measurement of voltage-clamped
cells, 1350 images were recorded, resulting in a total acquisition
time of about 2 min. The frame rate of 10.29 frames per second allowed
for the acquisition of dynamic changes on a time scale of 100 ms.

Data analysis was performed using the LAS X FLIM/FCS software (Version
3.5.6, Leica). A region of interest was manually drawn to select the
cell membrane; it was verified that the cells did not move out of
the ROI during the recording. The individual images were analyzed
using the all-photon filter, and the lifetime was fitted using the *n*-exponential deconvolution function with two exponential
components and five fitting parameters (two lifetimes, two amplitudes,
and an offset, also see Suppl. Material and Figures S1–S4). The time interval
for analysis was adjusted to exclude reflection peaks. Intensity-weighted
mean lifetimes (τlt, also termed fraction-weighted
mean lifetimes) were used as the resulting parameter to limit the
errors introduced by the fast lifetime component, which was close
to the resolution limit of the photon counting system.

For FLIM
imaging experiments without patch-clamp control, fluorescence
lifetime was measured using the same excitation and emission settings
as described earlier. The scanning parameters included a zoom factor
of 2, a field of view measuring 92.26 μm, a resolution of 128
× 128 pixels, a scan speed of 700 lines per second, and a pinhole
size corresponding to 1 airy unit at 535 nm. Lifetime data acquisition
was carried out with about 10 frames/s. For each field of view, 400
images were recorded. To mitigate the effects of photoswitching, the
median lifetime values were calculated using only the second half
of the total images obtained from cells under various conditions.
The corresponding voltage for each median lifetime was subsequently
determined using the τlt–V calibration curve
for each cell line. For image processing, see Suppl. Material.

## Analysis of Voltage Dependence

In GEVI calibration
experiments, mean fluorescence (*F*) and intensity-weighted
lifetimes (τlt) for the respective ROI were measured
as a function of time using the voltage-clamp protocol shown in FigureA. Fluorescence was
normalized to the *F* values obtained in the first
−60 mV segment. Drifts in *F* (mostly due to
bleaching) and τlt over time were corrected by fitting
single-exponential functions to the time courses at −60 mV
and by subtracting the fit function relative to the end of the first
segment at −60 mV.

For the compilation of fluorescence–voltage
(*F*–*V*) and fluorescence lifetime–voltage
(τlt–*V*) relationships under
voltage-clamp control, drift-corrected *F* and intensity-weighted
τlt values during the last 20 frames (corresponding
to about 2 s) at the respective voltage were averaged and plotted
as a function of voltage (*V*
m). The voltage
dependence was described with a Boltzmann distribution, characterized
by a value at saturating voltage (*F*
∞ or τ∞), the maximal voltage-dependent change
(Δ*F*, Δτfl), the voltage
of half-maximal change (*V*
hF, *V*
hτ), and the steepness factor (*k*
hF, *k*
hτ). For the example
of the voltage dependence of fluorescence lifetime:

1τlt(Vm)=τlt,∞+Δτlt1+e(Vm−Vhτ)/khτFinal data analysis
and figure generation were performed with Igor
Pro 9 software (WaveMetrics, Lake Oswego, OR, USA).

## Statistical Analysis

Data are presented as means ±
SEM, unless specified otherwise. The number of individual measurements
is denoted as *n*. Statistical tests are given in the
text.

## Supplementary Material

## Acknowledgments

Support by the Simons Foundation Autism Research
Initiative (SFARI) (SHH, 705944SH), German Academic Exchange Service
(AGN, 91819480), and the German Research Foundation, DFG (JP, EXC
2051, Project-ID 390713860). Research infrastructure was supported
by the Thüringer Innovationszentrum für Medizintechnik-Lösungen
(ThIMEDOP) funded by the European Union within the framework of European
Regional Development Fund (ERDF) (IZN 2018 0002), and Freistaat Thüringen/European
Funds for Regional Development (EFRE) (2023 HSB 0025). This work is
supported by the BMBF, funding program Photonics Research Germany
(FKZ: 13N15464.) and is integrated into the Leibniz Center for Photonics
in Infection Research (LPI). The LPI initiated by Leibniz-IPHT, Leibniz-HKI,
UKJ and FSU Jena is part of the BMBF national roadmap for research
infrastructures.

## Glossary

ASAPaccelerated
sensor of action potentials

Calarge-conductance
Ca2+- and depolarization-activated K+ channel

DMEMDulbecco′s
modified media

FBSfetal bovine serum

FLIMfluorescence lifetime imaging microscopy

FRETFörster resonance energy
transfer

GEVIgenetically
encoded voltage indicator

GFPgreen fluorescent protein

IRFinstrument response function

PFAparaformaldehyde

Vmmembrane
voltage

VSDvoltage-sensing
domain

The data that
support the findings of this study are available from the corresponding
author upon reasonable request.

The Supporting Information is
available free of charge at https://pubs.acs.org/doi/10.1021/acschemneuro.5c00670.

Additional experimental methods; transmission images
and lifetime fits; cartoon and molecular brightness calibration, kinetics
of fluorescence intensity and lifetime following voltage steps; pH
dependence of rEstus-NI; sensor calibration at low K+ concentration;
BKCa current recordings; and examples of spontaneous voltage
fluctuations in A375 cells (PDF)

⊥.Department
of Physics, Polytecnico di Milano, Piazza Leonardo da
Vinci 32, 20133 Milan, Italy

A.G.N.: generation
of expression plasmids and cell lines, electrophysiological and FLIM
experiments, data analysis; M.R.: FLIM experiments, image analysis;
H.B.: FLIM experiments, data analysis; P.R.: generation of expression
plasmids, data analysis; J.P. & M.S.: infrastructure, FLIM technology,
fund raising; T.M.Z.: FLIM experiments, data analysis; S.H.H.: study
design, data analysis, fund raising, writing. All authors contributed
to manuscript editing.

The authors
declare no competing financial interest.

## References

Binggeli R., Weinstein R. C.. Membrane potentials and sodium channels: hypotheses
for growth regulation and cancer formation based on changes in sodium
channels and gap junctions. J. Theor. Biol. 1986;123(4):377–401. doi: 10.1016/S0022-5193(86)80209-0.Cone C. D. Jr.. Electroosmotic interactions accompanying mitosis initation
in sarcoma cells in vitro. Trans N Y Acad. Sci. 1969;31(4):404–427. doi: 10.1111/j.2164-0947.1969.tb02926.x.MacFarlane S. N., Sontheimer H.. Changes in ion channel expression accompany cell cycle
progression of spinal cord astrocytes. Glia. 2000;30(1):39–48. doi: 10.1002/(SICI)1098-1136(200003)30:1<39::AID-GLIA5>3.0.CO;2-S.Yang M., Brackenbury W. J.. Membrane
potential and cancer progression. Front Physiol. 2013;4:185. doi: 10.3389/fphys.2013.00185.Lobikin M., Chernet B., Lobo D., Levin M.. Resting potential,
oncogene-induced tumorigenesis, and metastasis: the bioelectric basis
of cancer in vivo. Phys. Biol. 2012;9(6):065002. doi: 10.1088/1478-3975/9/6/065002.Nuccitelli R.. Endogenous
electric fields in embryos during development, regeneration and wound
healing. Radiat Prot Dosimetry. 2003;106(4):375–383. doi: 10.1093/oxfordjournals.rpd.a006375.Levin M.. Bioelectric
signaling: Reprogrammable circuits underlying embryogenesis, regeneration,
and cancer. Cell. 2021;184(8):1971–1989. doi: 10.1016/j.cell.2021.02.034.Xu Y., Zou P., Cohen A. E.. Voltage
imaging with genetically encoded indicators. Curr. Opin Chem. Biol. 2017;39:1–10. doi: 10.1016/j.cbpa.2017.04.005.Salzberg B. M., Davila H. V., Cohen L. B.. Optical recording
of impulses in
individual neurones of an invertebrate central nervous system. Nature. 1973;246(5434):508–509. doi: 10.1038/246508a0.Morimoto T., Sakamoto K., Sade H., Ohya S., Muraki K., Imaizumi Y.. Voltage-sensitive oxonol
dyes are novel large-conductance
Ca2+-activated K+ channel activators selective
for β1 and β4 but not for β2 subunits. Mol. Pharmacol. 2007;71(4):1075–1088. doi: 10.1124/mol.106.031146.Rühl P., Langner J. M., Reidel J., Schönherr R., Hoshi T., Heinemann S. H.. Monitoring
of compound resting membrane
potentials of cell cultures with ratiometric genetically encoded voltage
indicators. Commun. Biol. 2021;4(1):1164. doi: 10.1038/s42003-021-02675-0.Rühl P., Nair A. G., Gawande N., Dehiwalage S., Münster L., Schönherr R., Heinemann S. H.. An ultrasensitive
genetically encoded voltage indicator uncovers the electrical activity
of non-excitable cells. Adv. Sci. 2024;11:e2307938. doi: 10.1002/advs.202307938.Hou J. H., Venkatachalam V., Cohen A. E.. Temporal dynamics
of microbial rhodopsin
fluorescence reports absolute membrane voltage. Biophys. J. 2014;106(3):639–648. doi: 10.1016/j.bpj.2013.11.4493.Peterka D. S., Takahashi H., Yuste R.. Imaging voltage in
neurons. Neuron. 2011;69(1):9–21. doi: 10.1016/j.neuron.2010.12.010.Lazzari-Dean J. R., Gest A. M. M., Miller E. W.. Measuring
absolute membrane potential
across space and time. Annu. Rev. Biophys. 2021;50:447–468. doi: 10.1146/annurev-biophys-062920-063555.Lazzari-Dean J. R., Gest A. M., Miller E. W.. Optical
estimation of absolute membrane
potential using fluorescence lifetime imaging. Elife. 2019;8:e44522. doi: 10.7554/eLife.44522.Beach J. M., McGahren E. D., Xia J., Duling B. R.. Ratiometric
measurement
of endothelial depolarization in arterioles with a potential-sensitive
dye. Am. J. Physiol. 1996;270(6 Pt 2):H2216–H2227. doi: 10.1152/ajpheart.1996.270.6.H2216.Knisley S. B., Justice R. K., Kong W., Johnson P. L.. Ratiometry of transmembrane
voltage-sensitive fluorescent dye emission in hearts. Am. J. Physiol Heart Circ Physiol. 2000;279(3):H1421–H1433. doi: 10.1152/ajpheart.2000.279.3.H1421.González J. E., Tsien R. Y.. Voltage sensing
by fluorescence resonance energy transfer
in single cells. Biophys. J. 1995;69(4):1272–1280. doi: 10.1016/S0006-3495(95)80029-9.González J. E., Tsien R. Y.. Improved indicators
of cell membrane potential that
use fluorescence resonance energy transfer. Chem. Biol. 1997;4(4):269–277. doi: 10.1016/S1074-5521(97)90070-3.Berezin M. Y., Achilefu S.. Fluorescence lifetime measurements
and biological imaging. Chem. Rev. 2010;110(5):2641–2684. doi: 10.1021/cr900343z.Yellen G., Mongeon R.. Quantitative two-photon
imaging of fluorescent biosensors. Curr. Opin
Chem. Biol. 2015;27:24–30. doi: 10.1016/j.cbpa.2015.05.024.Brinks D., Klein A. J., Cohen A. E.. Two-photon lifetime imaging of voltage
indicating proteins as a probe of absolute membrane voltage. Biophys. J. 2015;109(5):914–921. doi: 10.1016/j.bpj.2015.07.038.Gest A. M. M., Lazzari-Dean J. R., Ortiz G., Yaeger-Weiss S. K., Boggess S. C., Miller E. W.. A red-emitting carborhodamine for
monitoring and measuring membrane potential. Proc. Natl. Acad. Sci. U. S. A. 2024;121(14):e2315264121. doi: 10.1073/pnas.2315264121.Yang, J.
; 
Zhu, S.
; 
Yang, L.
; 
Peng, L.
; 
Han, Y.
; 
Hayward, R. F.
; 
Park, P.
; 
Hu, D.
; 
Cohen, A. E.
; 
Zou, P.
. 
Solaris:
a panel
of bright and sensitive hybrid voltage indicators for imaging membrane
potential in cultured neurons. bioRxiv, 2024, 2024.02.02.578569.Bowman A. J., Huang C., Schnitzer M. J., Kasevich M. A.. Wide-field fluorescence
lifetime imaging of neuron spiking and subthreshold activity in vivo. Science. 2023;380(6651):1270–1275. doi: 10.1126/science.adf9725.van
der Linden F. H., Mahlandt E. K., Arts J. J. G., Beumer J., Puschhof J., de Man S. M. A., Chertkova A. O., Ponsioen B., Clevers H., van Buul J. D., Postma M., Gadella T. W. J. Jr., Goedhart J.. A turquoise fluorescence
lifetime-based biosensor for quantitative imaging of intracellular
calcium. Nat. Commun. 2021;12(1):7159. doi: 10.1038/s41467-021-27249-w.St-Pierre F., Marshall J. D., Yang Y., Gong Y., Schnitzer M. J., Lin M. Z.. High-fidelity optical reporting of
neuronal electrical
activity with an ultrafast fluorescent voltage sensor. Nat. Neurosci. 2014;17(6):884–889. doi: 10.1038/nn.3709.Villette V., Chavarha M., Dimov I. K., Bradley J., Pradhan L., Mathieu B., Evans S. W., Chamberland S., Shi D., Yang R., Kim B. B., Ayon A., Jalil A., St-Pierre F., Schnitzer M. J., Bi G., Toth K., Ding J., Dieudonné S., Lin M. Z.. Ultrafast two-photon
imaging of a high-gain voltage indicator in awake behaving mice. Cell. 2019;179(7):1590–1608.e23. doi: 10.1016/j.cell.2019.11.004.Lu X., Wang Y., Liu Z., Gou Y., Jaeger D., St-Pierre F.. Widefield
imaging of rapid pan-cortical voltage dynamics
with an indicator evolved for one-photon microscopy. Nat. Commun. 2023;14(1):6423. doi: 10.1038/s41467-023-41975-3.Xu F., Shi D. Q., Lau P. M., Lin M. Z., Bi G. Q.. Excitation
wavelength optimization improves photostability of ASAP-family GEVIs. Mol. Brain. 2018;11(1):32. doi: 10.1186/s13041-018-0374-7.Zheng K., Jensen T. P., Rusakov D. A.. Monitoring
intracellular nanomolar
calcium using fluorescence lifetime imaging. Nat. Protoc. 2018;13(3):581–597. doi: 10.1038/nprot.2017.154.Shen R., Meng Y., Roux B., Perozo E.. Mechanism of voltage
gating in the voltage-sensing phosphatase Ci-VSP. Proc. Natl. Acad. Sci. U. S. A. 2022;119(44):e2206649119. doi: 10.1073/pnas.2206649119.Yan J., Aldrich R. W.. BK potassium channel modulation by leucine-rich repeat-containing
proteins. Proc. Natl. Acad. Sci. U. S. A. 2012;109(20):7917–22. doi: 10.1073/pnas.1205435109.Olivan-Viguera A., Garcia-Otin A. L., Lozano-Gerona J., Abarca-Lachen E., Garcia-Malinis A. J., Hamilton K. L., Gilaberte Y., Pueyo E., Köhler R.. Pharmacological activation of TRPV4
produces immediate cell damage and induction of apoptosis in human
melanoma cells and HaCaT keratinocytes. PLoS
One. 2018;13(1):e0190307. doi: 10.1371/journal.pone.0190307.Yu S. M., Granick S.. Electric spiking activity in epithelial
cells. Proc. Natl. Acad. Sci. U. S. A. 2025;122(12):e2427123122. doi: 10.1073/pnas.2427123122.Quicke P., Sun Y., Arias-Garcia M., Beykou M., Acker C. D., Djamgoz M. B. A., Bakal C., Foust A. J.. Voltage imaging reveals the dynamic
electrical signatures of human breast cancer cells. Commun. Biol. 2022;5(1):1178. doi: 10.1038/s42003-022-04077-2.Quast S. A., Berger A., Buttstädt N., Friebel K., Schönherr R., Eberle J.. General Sensitization
of melanoma cells for TRAIL-induced
apoptosis by the potassium channel inhibitor TRAM-34 depends on release
of SMAC. PLoS One. 2012;7(6):e39290. doi: 10.1371/journal.pone.0039290.

## Associated Data

## Supplementary Materials

## Data Availability Statement

The data that
support the findings of this study are available from the corresponding
author upon reasonable request.

## Bibliography

- {{cite key="ref1" doi="10.1016/S0022-5193(86)80209-0" pmid="2443763" text="ref1"}}  (1986). Binggeli R., Weinstein R. C.. Membrane potentials and sodium channels: hypotheses
for growth regulation and cancer formation based on changes in sodium
channels and gap junctions. J. Theor. Biol. 1986;123(4):377–401. doi: 10.1016/S0022-5193
- {{cite key="ref2" doi="10.1111/j.2164-0947.1969.tb02926.x" pmid="5257510" text="ref2"}}  (1969). Cone C. D. Jr.. Electroosmotic interactions accompanying mitosis initation
in sarcoma cells in vitro. Trans N Y Acad. Sci. 1969;31(4):404–427. doi: 10.1111/j.2164-0947.1969.tb02926.x.
- {{cite key="ref3" doi="10.1002/(SICI)1098-1136(200003)30:1<39::AID-GLIA5>3.0.CO;2-S" pmid="10696143" text="ref3"}}  (2000). MacFarlane S. N., Sontheimer H.. Changes in ion channel expression accompany cell cycle
progression of spinal cord astrocytes. Glia. 2000;30(1):39–48. doi: 10.1002/(SICI)1098-1136(200003)30:1<39::AID-GLIA5>3.0.CO;2-S.
- {{cite key="ref4" doi="10.3389/fphys.2013.00185" pmid="23882223" text="ref4"}}  (2013). Yang M., Brackenbury W. J.. Membrane
potential and cancer progression. Front Physiol. 2013;4:185. doi: 10.3389/fphys.2013.00185.
- {{cite key="ref5" doi="10.1088/1478-3975/9/6/065002" pmid="23196890" text="ref5"}}  (2012). Lobikin M., Chernet B., Lobo D., Levin M.. Resting potential,
oncogene-induced tumorigenesis, and metastasis: the bioelectric basis
of cancer in vivo. Phys. Biol. 2012;9(6):065002. doi: 10.1088/1478-3975/9/6/065002.
- {{cite key="ref6" doi="10.1093/oxfordjournals.rpd.a006375" pmid="14690282" text="ref6"}}  (2003). Nuccitelli R.. Endogenous
electric fields in embryos during development, regeneration and wound
healing. Radiat Prot Dosimetry. 2003;106(4):375–383. doi: 10.1093/oxfordjournals.rpd.a006375.
- {{cite key="ref7" doi="10.1016/j.cell.2021.02.034" pmid="33826908" text="ref7"}}  (2021). Levin M.. Bioelectric
signaling: Reprogrammable circuits underlying embryogenesis, regeneration,
and cancer. Cell. 2021;184(8):1971–1989. doi: 10.1016/j.cell.2021.02.034.
- {{cite key="ref8" doi="10.1016/j.cbpa.2017.04.005" pmid="28460291" text="ref8"}}  (2017). Xu Y., Zou P., Cohen A. E.. Voltage
imaging with genetically encoded indicators. Curr. Opin Chem. Biol. 2017;39:1–10. doi: 10.1016/j.cbpa.2017.04.005.
- {{cite key="ref9" doi="10.1038/246508a0" pmid="4357630" text="ref9"}}  (1973). Salzberg B. M., Davila H. V., Cohen L. B.. Optical recording
of impulses in
individual neurones of an invertebrate central nervous system. Nature. 1973;246(5434):508–509. doi: 10.1038/246508a0.
- {{cite key="ref10" doi="10.1124/mol.106.031146" pmid="17209121" text="ref10"}}  (2007). Morimoto T., Sakamoto K., Sade H., Ohya S., Muraki K., Imaizumi Y.. Voltage-sensitive oxonol
dyes are novel large-conductance
Ca2+-activated K+ channel activators selective
for β1 and β4 but not for β2 subunits. Mol. Pharmacol. 2007;71(4):1
- {{cite key="ref11" doi="10.1038/s42003-021-02675-0" pmid="34620975" text="ref11"}}  (2021). Rühl P., Langner J. M., Reidel J., Schönherr R., Hoshi T., Heinemann S. H.. Monitoring
of compound resting membrane
potentials of cell cultures with ratiometric genetically encoded voltage
indicators. Commun. Biol. 2021;4(1):1164. doi: 10.1
- {{cite key="ref12" doi="10.1002/advs.202307938" pmid="38526185" text="ref12"}}  (2024). Rühl P., Nair A. G., Gawande N., Dehiwalage S., Münster L., Schönherr R., Heinemann S. H.. An ultrasensitive
genetically encoded voltage indicator uncovers the electrical activity
of non-excitable cells. Adv. Sci. 2024;11:e2307938. doi: 10.
- {{cite key="ref13" doi="10.1016/j.bpj.2013.11.4493" pmid="24507604" text="ref13"}}  (2014). Hou J. H., Venkatachalam V., Cohen A. E.. Temporal dynamics
of microbial rhodopsin
fluorescence reports absolute membrane voltage. Biophys. J. 2014;106(3):639–648. doi: 10.1016/j.bpj.2013.11.4493.
- {{cite key="ref14" doi="10.1016/j.neuron.2010.12.010" pmid="21220095" text="ref14"}}  (2011). Peterka D. S., Takahashi H., Yuste R.. Imaging voltage in
neurons. Neuron. 2011;69(1):9–21. doi: 10.1016/j.neuron.2010.12.010.
- {{cite key="ref15" doi="10.1146/annurev-biophys-062920-063555" pmid="33651949" text="ref15"}}  (2021). Lazzari-Dean J. R., Gest A. M. M., Miller E. W.. Measuring
absolute membrane potential
across space and time. Annu. Rev. Biophys. 2021;50:447–468. doi: 10.1146/annurev-biophys-062920-063555.
- {{cite key="ref16" doi="10.7554/eLife.44522" pmid="31545164" text="ref16"}}  (2019). Lazzari-Dean J. R., Gest A. M., Miller E. W.. Optical
estimation of absolute membrane
potential using fluorescence lifetime imaging. Elife. 2019;8:e44522. doi: 10.7554/eLife.44522.
- {{cite key="ref17" doi="10.1152/ajpheart.1996.270.6.H2216" pmid="8764277" text="ref17"}}  (1996). Beach J. M., McGahren E. D., Xia J., Duling B. R.. Ratiometric
measurement
of endothelial depolarization in arterioles with a potential-sensitive
dye. Am. J. Physiol. 1996;270(6 Pt 2):H2216–H2227. doi: 10.1152/ajpheart.1996.270.6.H2216.
- {{cite key="ref18" doi="10.1152/ajpheart.2000.279.3.H1421" pmid="10993810" text="ref18"}}  (2000). Knisley S. B., Justice R. K., Kong W., Johnson P. L.. Ratiometry of transmembrane
voltage-sensitive fluorescent dye emission in hearts. Am. J. Physiol Heart Circ Physiol. 2000;279(3):H1421–H1433. doi: 10.1152/ajpheart.2000.279.3.H1421.
- {{cite key="ref19" doi="10.1016/S0006-3495(95)80029-9" pmid="8534797" text="ref19"}}  (1995). González J. E., Tsien R. Y.. Voltage sensing
by fluorescence resonance energy transfer
in single cells. Biophys. J. 1995;69(4):1272–1280. doi: 10.1016/S0006-3495(95)80029-9.
- {{cite key="ref20" doi="10.1016/S1074-5521(97)90070-3" pmid="9195864" text="ref20"}}  (1997). González J. E., Tsien R. Y.. Improved indicators
of cell membrane potential that
use fluorescence resonance energy transfer. Chem. Biol. 1997;4(4):269–277. doi: 10.1016/S1074-5521(97)90070-3.
- {{cite key="ref21" doi="10.1021/cr900343z" pmid="20356094" text="ref21"}}  (2010). Berezin M. Y., Achilefu S.. Fluorescence lifetime measurements
and biological imaging. Chem. Rev. 2010;110(5):2641–2684. doi: 10.1021/cr900343z.
- {{cite key="ref22" doi="10.1016/j.cbpa.2015.05.024" pmid="26079046" text="ref22"}}  (2015). Yellen G., Mongeon R.. Quantitative two-photon
imaging of fluorescent biosensors. Curr. Opin
Chem. Biol. 2015;27:24–30. doi: 10.1016/j.cbpa.2015.05.024.
- {{cite key="ref23" doi="10.1016/j.bpj.2015.07.038" pmid="26331249" text="ref23"}}  (2015). Brinks D., Klein A. J., Cohen A. E.. Two-photon lifetime imaging of voltage
indicating proteins as a probe of absolute membrane voltage. Biophys. J. 2015;109(5):914–921. doi: 10.1016/j.bpj.2015.07.038.
- {{cite key="ref24" doi="10.1073/pnas.2315264121" pmid="38551837" text="ref24"}}  (2024). Gest A. M. M., Lazzari-Dean J. R., Ortiz G., Yaeger-Weiss S. K., Boggess S. C., Miller E. W.. A red-emitting carborhodamine for
monitoring and measuring membrane potential. Proc. Natl. Acad. Sci. U. S. A. 2024;121(14):e2315264121. doi: 10.1
- {{cite key="ref25" text="ref25"}}  (2024). Yang, J.
; 
Zhu, S.
; 
Yang, L.
; 
Peng, L.
; 
Han, Y.
; 
Hayward, R. F.
; 
Park, P.
; 
Hu, D.
; 
Cohen, A. E.
; 
Zou, P.
. 
Solaris:
a panel
of bright and sensitive hybrid voltage indicators for imaging membrane
potential in cultured neuro
- {{cite key="ref26" doi="10.1126/science.adf9725" pmid="37347862" text="ref26"}}  (2023). Bowman A. J., Huang C., Schnitzer M. J., Kasevich M. A.. Wide-field fluorescence
lifetime imaging of neuron spiking and subthreshold activity in vivo. Science. 2023;380(6651):1270–1275. doi: 10.1126/science.adf9725.
- {{cite key="ref27" doi="10.1038/s41467-021-27249-w" pmid="34887382" text="ref27"}}  (2021). van
der Linden F. H., Mahlandt E. K., Arts J. J. G., Beumer J., Puschhof J., de Man S. M. A., Chertkova A. O., Ponsioen B., Clevers H., van Buul J. D., Postma M., Gadella T. W. J. Jr., Goedhart J.. A turquoise fluorescence
lifetime-based bi
- {{cite key="ref28" doi="10.1038/nn.3709" pmid="24755780" text="ref28"}}  (2014). St-Pierre F., Marshall J. D., Yang Y., Gong Y., Schnitzer M. J., Lin M. Z.. High-fidelity optical reporting of
neuronal electrical
activity with an ultrafast fluorescent voltage sensor. Nat. Neurosci. 2014;17(6):884–889. doi: 10.1038/nn.370
- {{cite key="ref29" doi="10.1016/j.cell.2019.11.004" pmid="31835034" text="ref29"}}  (2019). Villette V., Chavarha M., Dimov I. K., Bradley J., Pradhan L., Mathieu B., Evans S. W., Chamberland S., Shi D., Yang R., Kim B. B., Ayon A., Jalil A., St-Pierre F., Schnitzer M. J., Bi G., Toth K., Ding J., Dieudonné S., Lin M. Z.. Ultrafas
- {{cite key="ref30" doi="10.1038/s41467-023-41975-3" pmid="37828037" text="ref30"}}  (2023). Lu X., Wang Y., Liu Z., Gou Y., Jaeger D., St-Pierre F.. Widefield
imaging of rapid pan-cortical voltage dynamics
with an indicator evolved for one-photon microscopy. Nat. Commun. 2023;14(1):6423. doi: 10.1038/s41467-023-41975-3.
- {{cite key="ref31" doi="10.1186/s13041-018-0374-7" pmid="29866136" text="ref31"}}  (2018). Xu F., Shi D. Q., Lau P. M., Lin M. Z., Bi G. Q.. Excitation
wavelength optimization improves photostability of ASAP-family GEVIs. Mol. Brain. 2018;11(1):32. doi: 10.1186/s13041-018-0374-7.
- {{cite key="ref32" doi="10.1038/nprot.2017.154" pmid="29470463" text="ref32"}}  (2018). Zheng K., Jensen T. P., Rusakov D. A.. Monitoring
intracellular nanomolar
calcium using fluorescence lifetime imaging. Nat. Protoc. 2018;13(3):581–597. doi: 10.1038/nprot.2017.154.
- {{cite key="ref33" doi="10.1073/pnas.2206649119" pmid="36279472" text="ref33"}}  (2022). Shen R., Meng Y., Roux B., Perozo E.. Mechanism of voltage
gating in the voltage-sensing phosphatase Ci-VSP. Proc. Natl. Acad. Sci. U. S. A. 2022;119(44):e2206649119. doi: 10.1073/pnas.2206649119.
- {{cite key="ref34" doi="10.1073/pnas.1205435109" pmid="22547800" text="ref34"}}  (2012). Yan J., Aldrich R. W.. BK potassium channel modulation by leucine-rich repeat-containing
proteins. Proc. Natl. Acad. Sci. U. S. A. 2012;109(20):7917–22. doi: 10.1073/pnas.1205435109.
- {{cite key="ref35" doi="10.1371/journal.pone.0190307" pmid="29293584" text="ref35"}}  (2018). Olivan-Viguera A., Garcia-Otin A. L., Lozano-Gerona J., Abarca-Lachen E., Garcia-Malinis A. J., Hamilton K. L., Gilaberte Y., Pueyo E., Köhler R.. Pharmacological activation of TRPV4
produces immediate cell damage and induction of apoptosis
- {{cite key="ref36" doi="10.1073/pnas.2427123122" pmid="40096608" text="ref36"}}  (2025). Yu S. M., Granick S.. Electric spiking activity in epithelial
cells. Proc. Natl. Acad. Sci. U. S. A. 2025;122(12):e2427123122. doi: 10.1073/pnas.2427123122.
- {{cite key="ref37" doi="10.1038/s42003-022-04077-2" pmid="36369329" text="ref37"}}  (2022). Quicke P., Sun Y., Arias-Garcia M., Beykou M., Acker C. D., Djamgoz M. B. A., Bakal C., Foust A. J.. Voltage imaging reveals the dynamic
electrical signatures of human breast cancer cells. Commun. Biol. 2022;5(1):1178. doi: 10.1038/s42003-0
- {{cite key="ref38" doi="10.1371/journal.pone.0039290" pmid="22723988" text="ref38"}}  (2012). Quast S. A., Berger A., Buttstädt N., Friebel K., Schönherr R., Eberle J.. General Sensitization
of melanoma cells for TRAIL-induced
apoptosis by the potassium channel inhibitor TRAM-34 depends on release
of SMAC. PLoS One. 2012;7(6):e39290
