---
title: "\\"Multiple Negative"
year: "2025"
doi: "10.1021/acs.jpclett.5c03327"
source_format: "xml"
source_path: "levin_archive/papers/2025JavierMultipleNegativeDifferentialResistancesInNanofluidicConicalP.xml"
quality: "ok"
quality_reasons: ""
---

# \"Multiple Negative
Differential Resistances in Nanofluidic
Conical Pores: A Phenomenological Model

## Abstract

Ionic flow nonlinear effects are helpful for sensing
and signal
processing in nanofluidic systems. Here, we develop a simple phenomenological
model based on a distribution of Boltzmann-like electrical conductances
to describe different forms of voltage-controlled negative differential
resistance observed in charged conical nanopores. Multiple negative
differential resistance phenomena show abrupt drops in the ionic current
when the applied voltage exceeds a series of threshold voltages. We
use the phenomenological model to describe the multiple states resulting
from externally controlled salt precipitation at the conical pore
tips. We consider both single- and multipore membranes, together with
parallel and antiparallel arrangements of two membranes, as a function
of the applied voltage, salt type, ionic concentration, and temperature.

The external modulation of highly
nonlinear effects in nanofluidic devices allows abrupt transitions
in the ionic flow that are useful for sensing and actuating applications*−* and neuromorphic computing.*−* Here, we develop a simple phenomenological model based on a distribution
of Boltzmann-like electrical conductances, which is capable of describing
different forms of voltage-controlled negative differential resistance
(NDR) observed in ionic systems, including those with charged, conical
nanopores. Multiple negative differential
resistance phenomena show abrupt drops in the ionic current when the
applied voltage exceeds a series of threshold voltages. We use the
phenomenological model to describe the multiple states resulting from
the externally controlled salt precipitation at the conical pore tips.
NDR effects have been employed in electronic solid-state switches
and memories and have also been reported
in different ionic liquid-state nanostructures.*−* The external modulation of sequential multiple membrane conductance
states should find immediate application in neuromorphic signal processing.*−* In particular, it has been demonstrated that logical functions based
on voltages and currents as input and output signals can be implemented
using conventional electrochemical cells.*,,* Furthermore, the integration of nanofluidic
units with multiple states and memories is central to the design of
fluidic ionic circuits.*−
,−

,−*

The above applications can be guided by fundamental
theoretical
descriptions of the observed phenomena.*,,,−* In this study, the focus is on the multiple NDR and threshold voltage
phenomena caused by controlled salt precipitation in single- and multipore
membranes, including parallel and antiparallel arrangements. Salt
precipitation at the nanoscale tip pore and then the threshold voltages
follow a complex heterogeneous reaction that depends on the salt type
and concentration, the pore size, shape, and surface charge, and the
temperature, as described in ref . In order to explain the experimental facts observed,
we employ a phenomenological model, based on a distribution of Boltzmann-like
pore conductances and threshold voltages, in order to describe the
different conductance states and NDR regions recently observed. We show that this simple model constitutes a
useful tool to resolve and characterize the multiple conductances
and state memories that provide nanofluidic NDR phenomena.

The
nanopore characteristics have been described previously and are summarized here for the sake of completeness.
The membranes have an exposed area of 1 cm2 and consist
of conical pores obtained by irradiating a polyimide foil with single
swift heavy ions.*,* The number of pores can be approximately
controlled during the irradiation process for membranes with low pore
density, and the pore orientation is determined by the electric current
direction and the left and right solution characteristics in the asymmetric
track-etching process.*,,* The resulting tracks are subsequently functionalized by techniques,
resulting in negatively charged pores with tip and base radii in the
order of 10 and 100 nm, respectively. The pore surface charge is attributed to the ionization of the carboxylic
acid moieties in aqueous salt solutions at neutral pH. The current
(*I*)–voltage (*V*) curves are
measured in an electrochemical cell confined in a double-shielded
Faraday cage and mounted on an anti-vibration table. More details
concerning the setup characteristics, the salt precipitation that
leads to the NDR phenomena, and the experimental *I*–*V* and *I*–*t* (time) curves are given in Figurea–d.

Figurec and d
shows the precipitation-induced NDR phenomena, characterized by the
sharp current peak and subsequent drop that occur at the threshold
voltage *V*
th > 0. This is followed by
a
quasi-ohmic low conductance region at *V* > *V*
th. The fact that NDR phenomena are only observed
at high enough salt concentrations suggests a solubility effect within
the confined nanopore solution.*,,* Other possible NDR phenomena concerning electrode and interfacial
membrane potentials could be discarded here because Nernst and Donnan
potential drops are typically much lower than the threshold voltage: *V*
th is around 2 V in Figurec. Note also that, while nanobubble formation
might also display some NDR features, these would result in rather
erratic current readings, as opposed to the sharp response and reproducible
behavior observed in Figurec and d. In addition, the observed salt type, ionic concentration,
solution pH, and temperature-dependent solubility effects are all consistent with precipitation phenomena.

It is remarkable that, under the above NDR conditions, three usually
winning strategies to increase the current *I* can
become losing strategies instead:*,,,,,* (i) Because the current increases
steadily with the voltage *V* until *V* = *V*
th, where it sharply decreases (NDR
effect), the observed currents for *V* > *V*
th can be lower than those for *V* < *V*
th, despite the increase in the
driving force
(see Figurec). (ii)
Increasing the ionic concentration from *c*
1 to *c*
2 > *c*
1 can give *I*
2 < *I*
1, despite the expected increase in the solution conductance
due to the higher number of ionic carriers.*,* (iii)
For the case of retrograde salt solubility, increasing the temperature
at *V* > *V*
th can give
a
current decrease despite the expected increase in the solution conductance
due to the thermal activation of ionic carriers.

Since no blocking and then no NDR effects are observed
in the cases
of negative voltages, where the small rectified current shows no significant
salt precipitation, as well as in positive decreasing voltages, where
the pore remains blocked until sufficiently small voltages are reached
(Figurec), we will
focus on the increasing positive voltage and precipitation onset of
the experimental cycle only. We consider a parallel arrangement of *N* different pores of individual conductances *G*
*i* and currents *I*
*i* = *G*
*i*
*V*, where *i* = 1, 2, ..., *N*. Because of the ionic accumulation at voltage *V* > 0, salt precipitation occurs at the threshold voltage *V*
th*i* for the *i*th pore, thus causing the NDR effect shown in Figureb and c. We tentatively describe this effect
by introducing a voltage-gated pore probability *P*
*i*(*V*) for the *i*th pore to be in the open state. At high enough voltages,
significant salt precipitation will occur in all pores so that a small
leakage conductance *G*
leak should be observed.

A minimal phenomenological model can then be based on *N* Boltzmann-like electrical conductances and a leakage quasi-steady-state current as follows:

1I=∑i=1N[GiQi(Vthi)Pi(V)+Gleak]V,Pi(V)=1/{1+B⁡exp[(V−Vthi)/Vthermal]},Vthermal=RT/FIn eq, the different threshold voltages *V*
th*i* may be distributed according to the function *Q*
*i*(*V*
th*i*), e.g., a Gaussian histogram*,* for the distinct threshold voltages *V*
th*i* that could be reached along different cycles (see Figurec). However, for
the sake of simplicity, we assume that *Q*
*i*(*V*
th*i*) = 1 in order to emphasize the sharp threshold character of the
pore blocking. This limiting case could correspond to well-defined
thresholds with small statistical deviations from the average values
for the different experimental cycles used to establish *V*
th*i* (Figurec). In eq, *F*, *R*, and *T* are the Faraday’s constant, the gas constant, and
the temperature, respectively, so that *V*
thermal = *RT*/*F* = 26 mV for *T* = 300 K in eq.

The conductances *G*
*i* and *G*
leak in eq can be defined in terms of reference conductance *G*
ref. They should depend on the pore radii and
surface charge, together with experimental
conditions, such as the ionic concentration, temperature, and salt
solubility. In eq, *G*
*i* values define the different slopes of the *I*–*V* curve, *V*
th*i* values define the onset of the distinct NDR regions,
and parameter *B* modulates the experimental current
drops at these threshold voltages. The model is not as sensitive to
parameter *B* as to parameters *G*
*i* and *V*
th*i*. If we take *B* = 1 as a reference value, then *B* could be related to the ionic concentration, e.g., through
Donnan interfacial potential *V*
Donnan.
In this case, *B* = exp­(−*V*
Donnan/*V*
thermal), and for a typical charged nanopore*,,−* with *V*
Donnan = – 60 mV, *B* = 10 in eq.

We now give a survey of the typical
results of experimental interest
that can be obtained with eq. Note that, while the parameter values can be determined
by comparing the model eq to the experimental *I*–*V* curves, no attempt is made here to calculate those particular values
that quantitatively reproduce these experimental *I*–*V* curves. Instead, we show that the observed
data can be qualitatively explained by this simple model, which can
be extended further for quantitative studies. Future studies could
introduce experimentally motivated distributions *Q*
*i*(*V*
th*i*) on the basis of the track-etched nanopore radii and use more elaborated models to scale the
single-pore blocking to the multipore membrane.

Figurea shows
the experimental *I*–*V* curve
obtained for two single-pore membranes in a parallel arrangement with
clear current peak resolutions. In this case, two NDR regions with
different threshold potentials could be established by using distinct
combinations of salts and concentrations.
Figureb corresponds
to the theoretical *I*–*V* curve
obtained with eq parametrically
in *B*. Clearly, the model eq allows the characterization of the two current
peaks from the initial conductance slopes and threshold voltages,
with a minor dependence on parameter *B*. Note also
that because of the linear dependence of the slow driving signal *V*(*t*) with time *t* and the
quasi-steady-state response of the current *I*(*t*) (Figured), the theoretical *I*–*V* curve
of Figureb would
closely correspond to the *I*–*t* curve along a given time period for the case of increasing positive
voltages, and it is not shown here. Figurea and b, together with Figurec and d, suggests new opportunities for multiple
voltage-to-spike conversions using nanofluidic pores when the applied
voltages exceed a sequence of threshold values. Also, the reproducible
NDR phenomena should allow the amplification of small changes around
the approximately defined threshold voltages (Figurec).

Figurea shows
the experimental *I*–*V* curve
of a single membrane with a small number of conical pores instead
of the parallel arrangement of two membranes shown in Figurea. Multipore membranes can also exhibit multiple threshold voltages
due to the different pores that are sequentially switched to low conductance
states upon salt precipitation at the pore tips. The limited separation
obtained between the successive NDR thresholds arises from multiple
pores that are progressively blocked at increasing voltages. In this
case, the intrinsically noisy precipitation effects, which are more
pronounced in multipore membranes, provide identification of the conductance
states. Remarkably, the theoretical *I*–*V* curve of Figureb suggests that eq is still able to resolve and characterize four current peaks
in terms of the initial conductance slopes *G*
*i*/*G*
ref and threshold
voltages *V*
th*i*. However,
threshold voltage sequences could not be accurately resolved when
the membrane has a high number of pores, leading to mixed current
peaks.

In addition to the case of the multiple pores,
threshold voltages,
and conductance states of Figures and , Figurea considers the effect of the temperature
on the *I*–*V* curve of a single-pore
membrane. Here, the NDR is caused by Ca­(OH)2, and as opposed to most pairs of salts, the retrograde solubility
of this salt makes the precipitation increase with the temperature.
The threshold potential shift in Figurea clearly shows this effect. Initially, the
conductance slope before blocking increases with temperature *T* due to the higher thermal activation of the ionic carriers
in the pore solution. Eventually, however, this temperature effect
is reversed because of the decreased solubility of the precipitated
salt at a high temperature. Again, the model eq can qualitatively reproduce this behavior
in terms of the pore conductances and threshold potentials of Figureb. Note that the
usual case of non-retrograde solubility could also be accounted for
theoretically by increasing the threshold voltages rather than decreasing
them with the temperature. Taken together,
these results suggest that, in addition to the salt type, ionic concentration,
and applied voltage (Figures–), the temperature constitutes an additional control parameter for
the multiple threshold voltages and conductance states.

In a different context of high potential applicability, Figurea shows a digital-like
response obtained with an antiparallel arrangement of two single-pore
membranes. The sharply defined voltage
thresholds and conductance states allow the establishment of a set
of logical responses, including reversible logical functions, which
should be of practical value for the implementation of multiple-state
memories and multivalued input/output nanofluidic functionalities.*,* In addition, the comparison of Figure with Figure suggests that the correlation between threshold potentials
and ionic concentrations can be used in sensing applications. In this case, the model results of Figureb can also be helpful to characterize
the slope conductances and threshold voltages theoretically.

Threshold voltages can be externally controlled
by the salt type
and concentration, pore size, shape, and surface charge, and temperature. Although NDR threshold voltages show some stochastic
behavior due to their nanoscale spatial scale, the experiments in Figuresc, a, and a demonstrate that reliable
average values can still be defined. A minimal phenomenological model
based on the distributions of Boltzmann-like electrical conductances
permits the theoretical description of the multiple threshold voltages
and membrane conductance states obtained from externally controlled
salt precipitations at conical pore tips. Since sensing and actuating
circuits can use NDR to detect/amplify small changes in an ionic solution
as well as to mimic neuron-like spiking behavior, we believe that
this coarse-graining model is a simple initial step, and more detailed
theoretical approaches will be developed. Also, because of the additive
characteristics of the pore currents,*,* the parallel
and antiparallel arrangements of two membranes should be helpful in
nanofluidic circuitry. In particular, heterogeneous threshold ensembles
can be useful for the signal processing of weak signals*,* and the system design of decision trees. Taken together, the broad range of effects described concerns voltage,
salt type, ionic concentration, temperature, and membrane configuration,
thus suggesting new opportunities for sensing and actuating using
conventional electrochemical cells.

## Acknowledgments

J.C., P.R., and S.M. acknowledge the support from
the Conselleria
d’Educació, Universitats i Ocupació (Generalitat
Valenciana), Project CIAICO2022-247.

Data will be made available
under reasonable request.

J. Cervera, conceptualization
(lead), data curation (equal), formal analysis (equal), funding acquisition
(lead), investigation (equal), methodology (lead), resources (equal),
visualization (equal), and writingreview and editing (equal);
P. Ramirez, conceptualization (equal), data curation (lead), formal
analysis (equal), investigation (equal), methodology (lead), resources
(equal), visualization (equal), and writingreview and editing
(equal); S. Portillo, conceptualization (equal), formal analysis (equal),
investigation (equal), methodology (equal), visualization (equal),
and writingreview and editing (equal); S. Nasir, formal analysis
(equal), investigation (equal), and methodology (equal); M. Ali, formal
analysis (equal), investigation (equal), methodology (equal), and
writingreview and editing (equal); W. Ensinger, formal analysis
(equal), investigation (equal), and methodology (equal); and S. Mafe,
conceptualization (lead), formal analysis (equal), funding acquisition
(equal), supervision (equal), and writingoriginal draft (lead).

The authors declare no
competing financial interest.

## References

Ahmed S. A., Liu Y., Xiong T., Zhao Y., Xie B., Pan C., Ma W., Yu P.. Iontronic Sensing Based on Confined Ion Transport. Anal. Chem. 2024;96:8056–8077. doi: 10.1021/acs.analchem.4c01354.Shi Z., Liu P., Zhu G., Qu X., Cui Y., Wang W., Zhang Y., Dong X.. Ionic Diodes: Pioneering
the Future
of Ionotronics in Electronics and Beyond. ACS
Appl. Mater. Interfaces. 2025;17:34892–34914. doi: 10.1021/acsami.5c04589.Li Y., Ran M., Li B., Gu C., Lin Y.. In Vivo Electrochemical
Biosensor: Recent Advances in Sensing Technologies for Nonelectrochemically
Active Neurochemicals. Anal. Chem. 2025;97:19997. doi: 10.1021/acs.analchem.5c03285.Xue Z., Zhu C., Wang J., Xia X. H., Wang C.. Biomimetic Nanofluidic
Devices: From Functionalization to Emerging Biomedical Applications. Anal. Chem. 2025;97:17891–17908. doi: 10.1021/acs.analchem.5c03276.Cao E., Siwy Z. S.. Leaving Constraints of Single Nanopores and Designing
Biomimetic Nanopore Arrays. Curr. Opin. Electrochem. 2025;51:101677. doi: 10.1016/j.coelec.2025.101677.Ramirez P., Portillo S., Mafe S., Siwy Z. S., Cervera J.. Characterization
of Negative Differential Resistance in Asymmetric Nanopores Obtained
from Two Soluble Electrolytes. J. Chem. Phys. 2025;162:194707. doi: 10.1063/5.0255394.Fan Q., Shang J., Yuan X., Zhang Z., Sha J.. Emerging Liquid-Based
Memristive Devices for Neuromorphic Computation. Small Methods. 2025;9:2402218. doi: 10.1002/smtd.202402218.Law C. S., Wang J., Nielsch K., Abell A. D., Bisquert J., Santos A.. Recent Advances
in Fluidic Neuromorphic Computing. Appl. Phys.
Rev. 2025;12:021309. doi: 10.1063/5.0235267.Yang K., Yang J. J., Huang R., Yang Y.. Nonlinearity in Memristors
for Neuromorphic Dynamic Systems. Small Sci. 2022;2:2100049. doi: 10.1002/smsc.202100049.Lv H., Liu R., Zhang Y.. Advancements
in Fluidic Ionic Devices: Implications
for Neuromorphic Integrated Circuit Design. ACS Sens. 2025;10:4804–4824. doi: 10.1021/acssensors.5c01063.Liu Z., Zhang H., Liu D., Sui T., Qiu Y.. Modulation
of Memristive Characteristics by Dynamic, Nanoprecipitation Inside
Conical Nanopores. Small Methods. 2025;9:e01205. doi: 10.1002/smtd.202501205.Ling Y., Yu L., Guo Z., Bian F., Wang Y., Wang X., Hou Y., Hou X.. Single-Pore Nanofluidic Logic Memristor with Reconfigurable
Synaptic Functions and Designable Combinations. J. Am. Chem. Soc. 2024;146:14558–14565. doi: 10.1021/jacs.4c01218.Xu G., Zhang M., Mei T., Liu W., Wang L., Xiao K.. Nanofluidic Ionic Memristors. ACS Nano. 2024;18:19423–19442. doi: 10.1021/acsnano.4c06467.Portillo S., Ramirez P., Mafe S., Cervera J.. Neuromorphic Reservoir
Computing with Memristive Nanofluidic Diodes. Nano Lett. 2025;25:9928–9934. doi: 10.1021/acs.nanolett.5c00853.Liu K., Wang Y., Sun M., Lu J., Shi D., Xie Y.. Resistance-Restorable
Nanofluidic Memristor and Neuromorphic Chip. Nano Lett. 2025;25:6530–6538. doi: 10.1021/acs.nanolett.5c00315.Niu Y., Ma Y., Xie Y.. Soft Memristor at a Microbubble Interface. Nano Lett. 2024;24:10475–10481. doi: 10.1021/acs.nanolett.4c02136.Wang W., Liang Y., Ma Y., Shi D., Xie Y.. Memristive
Characteristics in an Asymmetrically Charged Nanochannel. J. Phys. Chem. Lett. 2024;15:6852–6858. doi: 10.1021/acs.jpclett.4c00488.Portillo S., Ramirez P., Bisquert J., Mafe S., Cervera J.. Multiple Threshold
Potentials in Nanofluidic Pores with Negative Differential Resistance. J. Colloid Interface Sci. 2026;701:138690. doi: 10.1016/j.jcis.2025.138690.Kim K.-H., Park H.-Y., Shim J., Shin G., Andreev M., Koo J., Yoo G., Jung K., Heo K., Lee Y., Yu H.-Y., Kim K. R., Cho J. H., Lee S., Park J.-H.. A Multiple
Negative Differential Resistance Heterojunction
Device and its Circuit Application to Ternary Static Random Access
Memory. Nanoscale Horiz. 2020;5:654–662. doi: 10.1039/C9NH00631A.Siwy Z. S., Powell M. R., Kalman E., Astumian R. D., Eisenberg R. S.. Negative
Incremental Resistance Induced by Calcium in Asymmetric Nanopores. Nano Lett. 2006;6:473–477. doi: 10.1021/nl0524290.Luo L., Holden D. A., Lan W., White H. S.. Tunable Negative
Differential Electrolyte Resistance in a Conical Nanopore in Glass. ACS Nano. 2012;6:6507–6514. doi: 10.1021/nn3023409.Li Y., Du G., Mao G., Guo J., Zhao J., Wu R., Liu W.. Electrical Field Regulation of Ion Transport in Polyethylene Terephthalate
Nanochannels. ACS Appl. Mater. Interfaces. 2019;11:38055–38060. doi: 10.1021/acsami.9b13088.Perez
Sirkin Y. A., Szleifer I., Tagliazucchi M.. Voltage-Triggered
Structural Switching of Polyelectrolyte-Modified Nanochannels. Macromolecules. 2020;53:2616–2626. doi: 10.1021/acs.macromol.0c00082.Sheng Q., Xie Y., Li J., Wang X., Xue J.. Transporting an Ionic-Liquid/Water
Mixture in a Conical Nanochannel: a Nanofluidic Memristor. Chem. Commun. 2017;53:6125–6127. doi: 10.1039/C7CC01047H.Lin C., Wong P., Wang P., Siwy Z. S., Yeh L.. Electrodiffusioosmosis-Induced
Negative Differential Resistance in pH-Regulated Mesopores Containing
Purely Monovalent Solutions. ACS Appl. Mater.
Interfaces. 2020;12:3198–3204. doi: 10.1021/acsami.9b18524.Ramirez P., Perez-Grau J., Cervera J., Nasir S., Ali M., Ensinger W., Mafe S.. Negative Differential Resistance
and Threshold-Switching in Conical Nanopores with KF Solutions. Appl. Phys. Lett. 2021;118:181903. doi: 10.1063/5.0051422.Perez-Grau J. J., Ramirez P., Garcia-Morales V., Cervera J., Nasir S., Ali M., Ensinger W., Mafe S.. Fluoride-Induced Negative Differential
Resistance in Nanopores: Experimental and Theoretical Characterization. ACS Appl. Mater. Interfaces. 2021;13:54447–54455. doi: 10.1021/acsami.1c18672.Laucirica G., Hernández Parra L. M., Huamani A. L., Wagner M. F., Albesa A. G., Toimil-Molares M. E., Marmisollé W., Azzaroni O.. Insight into the Transport of Ions
from Salts of Moderated
Solubility Through Nanochannels: Negative Incremental Resistance Assisted
by Geometry. Nanoscale. 2024;16:12599–12610. doi: 10.1039/D3NR06212K.Laucirica G., Toimil-Molares M. E., Marmisollé W., Azzaroni O.. Unlocking Nanoprecipitation:
a Pathway to High Reversibility in Nanofluidic Memristors. ACS Appl. Mater. Interfaces. 2024;16:58818–58826. doi: 10.1021/acsami.4c11522.Yang R., Balogun Y., Ake S., Baram D., Brown W., Wang G.. Negative Differential
Resistance in Conical Nanopore Iontronic Memristors. J. Am. Chem. Soc. 2024;146:13183–13190. doi: 10.1021/jacs.4c00922.Portillo S., Manzanares J. A., Ramirez P., Bisquert J., Mafe S., Cervera J.. pH-Dependent Effects in Nanofluidic Memristors. J. Phys. Chem. Lett. 2024;15:7793–7798. doi: 10.1021/acs.jpclett.4c01610.Gomez V., Ramirez P., Cervera J., Ali M., Nasir S., Ensinger W., Mafe S.. Concatenated Logic
Functions Using
Nanofluidic Diodes with All-Electrical Inputs and Outputs. Electrochem. Commun. 2018;88:52–56. doi: 10.1016/j.elecom.2018.01.016.Hou Y., Ling Y., Wang Y., Wang M., Chen Y., Li X., Hou X.. Learning from the Brain: Bioinspired Nanofluidics. J. Phys. Chem. Lett. 2023;14:2891–2900. doi: 10.1021/acs.jpclett.2c03930.Kamsma T. M., Boon W., ter Rele Q. T., Spitoni C., van Roij R.. Iontronic
Neuromorphic Signaling with Conical Microfluidic Memristors. Phys. Rev. Lett. 2023;130:268421. doi: 10.1103/PhysRevLett.130.268401.Kamsma T. M., Rossing E. A., Spitoni C., van Roij R.. Advanced Iontronic
Spiking Modes with Multiscale Diffusive Dynamics in a Fluidic Circuit. Neuromorph. Comput. Eng. 2024;4:024003. doi: 10.1088/2634-4386/ad40ca.Ali M., Ramirez P., Nasir S., Cervera J., Mafe S., Ensinger W.. Ionic Circuitry with Nanofluidic Diodes. Soft Matter. 2019;15:9682–9689. doi: 10.1039/C9SM01654F.Sabbagh B., Fraiman N., Fish A., Yossifon G.. Designing with Iontronic
Logic Gates-From a Single Polyelectrolyte Diode to an Integrated Ionic
Circuit. ACS Appl. Mater. Interfaces. 2023;15:23361–23370. doi: 10.1021/acsami.3c00062.Bisquert J.. Hysteresis,
Rectification, and Relaxation Times of Nanofluidic Pores for Neuromorphic
Circuit Applications. Adv. Physics Res. 2024;3:2400029. doi: 10.1002/apxr.202400029.Cervera J., Portillo S., Ramirez P., Mafe S.. Modeling of Memory
Effects in Nanofluidic Diodes. Phys. Fluids. 2024;36:047129. doi: 10.1063/5.0204219.Tseng S., Lin S. C., Lin C. Y., Hsu J. P.. Influences of Cone
Angle and Surface Charge Density on the Ion Current Rectification
Behavior of a Conical Nanopore. J. Phys. Chem.
C. 2016;120:25620. doi: 10.1021/acs.jpcc.6b08588.Paul A., Aluru N. R.. Nanoscale Electrohydrodynamic
Ion Transport: Influences
of Channel Geometry and Polarization-Induced Surface Charges. Phys. Rev. E. 2024;109:025105. doi: 10.1103/PhysRevE.109.025105.Duleba D., Johnson R. P.. Sensing with Ion Current Rectifying
Solid-State Nanopores. Curr. Opin. Electrochem. 2022;34:100989. doi: 10.1016/j.coelec.2022.100989.Lv H., Zhang Y.. Molecular Dynamics
Simulation of a Nanofluidic Memristor Based on
Deoxyribonucleic Acid Origami Deformation Emulates Synaptic Functions. Phys. Fluids. 2025;37:082064. doi: 10.1063/5.0281901.Apel P. Y., Korchev Y. E., Siwy Z., Spohr R., Yoshida M.. Diode-like
Single-Ion Track Membrane Prepared by Electro-Stopping. Nucl. Instrum. Methods Phys. Res. Sect. B. 2001;184:337–346. doi: 10.1016/S0168-583X(01)00722-4.Ramirez P., Garcia-Morales V., Gomez V., Ali M., Nasir S., Ensinger W., Mafe S.. Hybrid Circuits with Nanofluidic
Diodes and Load Capacitors. Phys. Rev. Appl. 2017;7:064035. doi: 10.1103/PhysRevApplied.7.064035.Riza
Putra B., Carta M., Malpass-Evans R., McKeown N. B., Marken F.. Potassium cation Induced Ionic Diode
Blocking for a Polymer of Intrinsic Microporosity l Nafion “Heterojunction”
on a Microhole Substrate. Electrochim. Acta. 2017;258:807–813. doi: 10.1016/j.electacta.2017.11.130.Aguilella-Arzo M., Cervera J., Ramirez P., Mafe S.. Blocking of an Ion
Channel by a Highly Charged Drug: Modeling the Effects of Applied
Voltage, Electrolyte Concentration, and Drug Concentration. Phys. Rev. E. 2006;73:041914. doi: 10.1103/PhysRevE.73.041914.Manzanares J. A., Cervera J., Mafé S.. Processing
Weak Electrical Signals
with Threshold-Potential Nanostructures Showing a High Variability. Appl. Phys. Lett. 2011;99:153703. doi: 10.1063/1.3650712.Cervera J., Claver J. M., Mafe S.. Individual Variability and Average
Reliability in Parallel Networks of Heterogeneous Biological and Artificial
Nanostructures. IEEE Trans. Nanotechnol. 2013;12:1198–1205. doi: 10.1109/TNANO.2013.2283871.Cervera J., Levin M., Mafe S.. Bioelectricity
of Non-Excitable Cells
and Multicellular Pattern Memories: Biophysical Modeling. Phys. Rep. 2023;1004:1–31. doi: 10.1016/j.physrep.2022.12.003.Ramirez P., Manzanares J. A., Cervera J., Gomez V., Ali M., Pause I., Ensinger W., Mafe S.. Nanopore Charge Inversion
and Current-Voltage Curves in Mixtures of Asymmetric Electrolytes. J. Membr. Sci. 2018;563:633–642. doi: 10.1016/j.memsci.2018.06.032.Liu Z., Ma L., Zhang H., Zhuang J., Man J., Siwy Z. S., Qiu Y.. Dynamic Response of Ionic Current
in Conical Nanopores. ACS Appl. Mater. Interfaces. 2024;16:30496–30505. doi: 10.1021/acsami.4c02078.Ramirez P., Cervera J., Gomez V., Ali M., Nasir S., Ensinger W., Mafe S.. Membrane Potential
of Single Asymmetric
Nanopores: Divalent Cations and Salt Mixtures. J. Membr. Sci. 2019;573:579–587. doi: 10.1016/j.memsci.2018.12.043.Ma T., Janot J.-M., Balme S.. Track-etched nanopore/membrane: from
fundamental to applications. Small Methods. 2020;4:2000366. doi: 10.1002/smtd.202000366.Baldelli M., Di Muccio G., Viola F., Giacomello A., Cecconi F., Balme S., Chinappi M.. Performance of Single
Nanopore and Multi-Pore Membranes for Blue Energy. ChemPhysChem. 2024;25:e202400395. doi: 10.1002/cphc.202400395.Struharik, J. R.

Implementing
decision trees in hardware. Proceedings of
the 2011 IEEE 9th International Symposium on Intelligent Systems and
Informatics; Subotica, Serbia, Sept 8–10, 2011; pp 41–46.

## Associated Data

## Data Availability Statement

Data will be made available
under reasonable request.

## Bibliography

- {{cite key="ref1" doi="10.1021/acs.analchem.4c01354" pmid="38663001" text="ref1"}}  (2024). Ahmed S. A., Liu Y., Xiong T., Zhao Y., Xie B., Pan C., Ma W., Yu P.. Iontronic Sensing Based on Confined Ion Transport. Anal. Chem. 2024;96:8056–8077. doi: 10.1021/acs.analchem.4c01354.
- {{cite key="ref2" doi="10.1021/acsami.5c04589" pmid="40462303" text="ref2"}}  (2025). Shi Z., Liu P., Zhu G., Qu X., Cui Y., Wang W., Zhang Y., Dong X.. Ionic Diodes: Pioneering
the Future
of Ionotronics in Electronics and Beyond. ACS
Appl. Mater. Interfaces. 2025;17:34892–34914. doi: 10.1021/acsami.5c04589.
- {{cite key="ref3" doi="10.1021/acs.analchem.5c03285" pmid="40879773" text="ref3"}}  (2025). Li Y., Ran M., Li B., Gu C., Lin Y.. In Vivo Electrochemical
Biosensor: Recent Advances in Sensing Technologies for Nonelectrochemically
Active Neurochemicals. Anal. Chem. 2025;97:19997. doi: 10.1021/acs.analchem.5c03285.
- {{cite key="ref4" doi="10.1021/acs.analchem.5c03276" pmid="40815078" text="ref4"}}  (2025). Xue Z., Zhu C., Wang J., Xia X. H., Wang C.. Biomimetic Nanofluidic
Devices: From Functionalization to Emerging Biomedical Applications. Anal. Chem. 2025;97:17891–17908. doi: 10.1021/acs.analchem.5c03276.
- {{cite key="ref5" doi="10.1016/j.coelec.2025.101677" text="ref5"}}  (2025). Cao E., Siwy Z. S.. Leaving Constraints of Single Nanopores and Designing
Biomimetic Nanopore Arrays. Curr. Opin. Electrochem. 2025;51:101677. doi: 10.1016/j.coelec.2025.101677.
- {{cite key="ref6" doi="10.1063/5.0255394" pmid="40377189" text="ref6"}}  (2025). Ramirez P., Portillo S., Mafe S., Siwy Z. S., Cervera J.. Characterization
of Negative Differential Resistance in Asymmetric Nanopores Obtained
from Two Soluble Electrolytes. J. Chem. Phys. 2025;162:194707. doi: 10.1063/5.0255394.
- {{cite key="ref7" doi="10.1002/smtd.202402218" pmid="40099617" text="ref7"}}  (2025). Fan Q., Shang J., Yuan X., Zhang Z., Sha J.. Emerging Liquid-Based
Memristive Devices for Neuromorphic Computation. Small Methods. 2025;9:2402218. doi: 10.1002/smtd.202402218.
- {{cite key="ref8" doi="10.1063/5.0235267" text="ref8"}}  (2025). Law C. S., Wang J., Nielsch K., Abell A. D., Bisquert J., Santos A.. Recent Advances
in Fluidic Neuromorphic Computing. Appl. Phys.
Rev. 2025;12:021309. doi: 10.1063/5.0235267.
- {{cite key="ref9" doi="10.1002/smsc.202100049" pmid="40212323" text="ref9"}}  (2022). Yang K., Yang J. J., Huang R., Yang Y.. Nonlinearity in Memristors
for Neuromorphic Dynamic Systems. Small Sci. 2022;2:2100049. doi: 10.1002/smsc.202100049.
- {{cite key="ref10" doi="10.1021/acssensors.5c01063" pmid="40586358" text="ref10"}}  (2025). Lv H., Liu R., Zhang Y.. Advancements
in Fluidic Ionic Devices: Implications
for Neuromorphic Integrated Circuit Design. ACS Sens. 2025;10:4804–4824. doi: 10.1021/acssensors.5c01063.
- {{cite key="ref11" doi="10.1002/smtd.202501205" pmid="40808514" text="ref11"}}  (2025). Liu Z., Zhang H., Liu D., Sui T., Qiu Y.. Modulation
of Memristive Characteristics by Dynamic, Nanoprecipitation Inside
Conical Nanopores. Small Methods. 2025;9:e01205. doi: 10.1002/smtd.202501205.
- {{cite key="ref12" doi="10.1021/jacs.4c01218" pmid="38755097" text="ref12"}}  (2024). Ling Y., Yu L., Guo Z., Bian F., Wang Y., Wang X., Hou Y., Hou X.. Single-Pore Nanofluidic Logic Memristor with Reconfigurable
Synaptic Functions and Designable Combinations. J. Am. Chem. Soc. 2024;146:14558–14565. doi: 10.1021/jacs.4c01218
- {{cite key="ref13" doi="10.1021/acsnano.4c06467" pmid="39022809" text="ref13"}}  (2024). Xu G., Zhang M., Mei T., Liu W., Wang L., Xiao K.. Nanofluidic Ionic Memristors. ACS Nano. 2024;18:19423–19442. doi: 10.1021/acsnano.4c06467.
- {{cite key="ref14" doi="10.1021/acs.nanolett.5c00853" pmid="40490439" text="ref14"}}  (2025). Portillo S., Ramirez P., Mafe S., Cervera J.. Neuromorphic Reservoir
Computing with Memristive Nanofluidic Diodes. Nano Lett. 2025;25:9928–9934. doi: 10.1021/acs.nanolett.5c00853.
- {{cite key="ref15" doi="10.1021/acs.nanolett.5c00315" pmid="40219971" text="ref15"}}  (2025). Liu K., Wang Y., Sun M., Lu J., Shi D., Xie Y.. Resistance-Restorable
Nanofluidic Memristor and Neuromorphic Chip. Nano Lett. 2025;25:6530–6538. doi: 10.1021/acs.nanolett.5c00315.
- {{cite key="ref16" doi="10.1021/acs.nanolett.4c02136" pmid="39116301" text="ref16"}}  (2024). Niu Y., Ma Y., Xie Y.. Soft Memristor at a Microbubble Interface. Nano Lett. 2024;24:10475–10481. doi: 10.1021/acs.nanolett.4c02136.
- {{cite key="ref17" doi="10.1021/acs.jpclett.4c00488" pmid="38917304" text="ref17"}}  (2024). Wang W., Liang Y., Ma Y., Shi D., Xie Y.. Memristive
Characteristics in an Asymmetrically Charged Nanochannel. J. Phys. Chem. Lett. 2024;15:6852–6858. doi: 10.1021/acs.jpclett.4c00488.
- {{cite key="ref18" doi="10.1016/j.jcis.2025.138690" pmid="40812054" text="ref18"}}  (2026). Portillo S., Ramirez P., Bisquert J., Mafe S., Cervera J.. Multiple Threshold
Potentials in Nanofluidic Pores with Negative Differential Resistance. J. Colloid Interface Sci. 2026;701:138690. doi: 10.1016/j.jcis.2025.138690.
- {{cite key="ref19" doi="10.1039/C9NH00631A" pmid="32226980" text="ref19"}}  (2020). Kim K.-H., Park H.-Y., Shim J., Shin G., Andreev M., Koo J., Yoo G., Jung K., Heo K., Lee Y., Yu H.-Y., Kim K. R., Cho J. H., Lee S., Park J.-H.. A Multiple
Negative Differential Resistance Heterojunction
Device and its Circuit Application
- {{cite key="ref20" doi="10.1021/nl0524290" pmid="16522045" text="ref20"}}  (2006). Siwy Z. S., Powell M. R., Kalman E., Astumian R. D., Eisenberg R. S.. Negative
Incremental Resistance Induced by Calcium in Asymmetric Nanopores. Nano Lett. 2006;6:473–477. doi: 10.1021/nl0524290.
- {{cite key="ref21" doi="10.1021/nn3023409" pmid="22717214" text="ref21"}}  (2012). Luo L., Holden D. A., Lan W., White H. S.. Tunable Negative
Differential Electrolyte Resistance in a Conical Nanopore in Glass. ACS Nano. 2012;6:6507–6514. doi: 10.1021/nn3023409.
- {{cite key="ref22" doi="10.1021/acsami.9b13088" pmid="31553570" text="ref22"}}  (2019). Li Y., Du G., Mao G., Guo J., Zhao J., Wu R., Liu W.. Electrical Field Regulation of Ion Transport in Polyethylene Terephthalate
Nanochannels. ACS Appl. Mater. Interfaces. 2019;11:38055–38060. doi: 10.1021/acsami.9b13088.
- {{cite key="ref23" doi="10.1021/acs.macromol.0c00082" text="ref23"}}  (2020). Perez
Sirkin Y. A., Szleifer I., Tagliazucchi M.. Voltage-Triggered
Structural Switching of Polyelectrolyte-Modified Nanochannels. Macromolecules. 2020;53:2616–2626. doi: 10.1021/acs.macromol.0c00082.
- {{cite key="ref24" doi="10.1039/C7CC01047H" pmid="28530274" text="ref24"}}  (2017). Sheng Q., Xie Y., Li J., Wang X., Xue J.. Transporting an Ionic-Liquid/Water
Mixture in a Conical Nanochannel: a Nanofluidic Memristor. Chem. Commun. 2017;53:6125–6127. doi: 10.1039/C7CC01047H.
- {{cite key="ref25" doi="10.1021/acsami.9b18524" pmid="31846283" text="ref25"}}  (2020). Lin C., Wong P., Wang P., Siwy Z. S., Yeh L.. Electrodiffusioosmosis-Induced
Negative Differential Resistance in pH-Regulated Mesopores Containing
Purely Monovalent Solutions. ACS Appl. Mater.
Interfaces. 2020;12:3198–3204. doi: 10.1021/acs
- {{cite key="ref26" doi="10.1063/5.0051422" text="ref26"}}  (2021). Ramirez P., Perez-Grau J., Cervera J., Nasir S., Ali M., Ensinger W., Mafe S.. Negative Differential Resistance
and Threshold-Switching in Conical Nanopores with KF Solutions. Appl. Phys. Lett. 2021;118:181903. doi: 10.1063/5.0051422.
- {{cite key="ref27" doi="10.1021/acsami.1c18672" pmid="34735108" text="ref27"}}  (2021). Perez-Grau J. J., Ramirez P., Garcia-Morales V., Cervera J., Nasir S., Ali M., Ensinger W., Mafe S.. Fluoride-Induced Negative Differential
Resistance in Nanopores: Experimental and Theoretical Characterization. ACS Appl. Mater. Interfaces.
- {{cite key="ref28" doi="10.1039/D3NR06212K" pmid="38869491" text="ref28"}}  (2024). Laucirica G., Hernández Parra L. M., Huamani A. L., Wagner M. F., Albesa A. G., Toimil-Molares M. E., Marmisollé W., Azzaroni O.. Insight into the Transport of Ions
from Salts of Moderated
Solubility Through Nanochannels: Negative Increment
- {{cite key="ref29" doi="10.1021/acsami.4c11522" pmid="39423295" text="ref29"}}  (2024). Laucirica G., Toimil-Molares M. E., Marmisollé W., Azzaroni O.. Unlocking Nanoprecipitation:
a Pathway to High Reversibility in Nanofluidic Memristors. ACS Appl. Mater. Interfaces. 2024;16:58818–58826. doi: 10.1021/acsami.4c11522.
- {{cite key="ref30" doi="10.1021/jacs.4c00922" pmid="38695449" text="ref30"}}  (2024). Yang R., Balogun Y., Ake S., Baram D., Brown W., Wang G.. Negative Differential
Resistance in Conical Nanopore Iontronic Memristors. J. Am. Chem. Soc. 2024;146:13183–13190. doi: 10.1021/jacs.4c00922.
- {{cite key="ref31" doi="10.1021/acs.jpclett.4c01610" pmid="39049562" text="ref31"}}  (2024). Portillo S., Manzanares J. A., Ramirez P., Bisquert J., Mafe S., Cervera J.. pH-Dependent Effects in Nanofluidic Memristors. J. Phys. Chem. Lett. 2024;15:7793–7798. doi: 10.1021/acs.jpclett.4c01610.
- {{cite key="ref32" doi="10.1016/j.elecom.2018.01.016" text="ref32"}}  (2018). Gomez V., Ramirez P., Cervera J., Ali M., Nasir S., Ensinger W., Mafe S.. Concatenated Logic
Functions Using
Nanofluidic Diodes with All-Electrical Inputs and Outputs. Electrochem. Commun. 2018;88:52–56. doi: 10.1016/j.elecom.2018.01.016.
- {{cite key="ref33" doi="10.1021/acs.jpclett.2c03930" pmid="36927003" text="ref33"}}  (2023). Hou Y., Ling Y., Wang Y., Wang M., Chen Y., Li X., Hou X.. Learning from the Brain: Bioinspired Nanofluidics. J. Phys. Chem. Lett. 2023;14:2891–2900. doi: 10.1021/acs.jpclett.2c03930.
- {{cite key="ref34" doi="10.1103/PhysRevLett.130.268401" pmid="37450821" text="ref34"}}  (2023). Kamsma T. M., Boon W., ter Rele Q. T., Spitoni C., van Roij R.. Iontronic
Neuromorphic Signaling with Conical Microfluidic Memristors. Phys. Rev. Lett. 2023;130:268421. doi: 10.1103/PhysRevLett.130.268401.
- {{cite key="ref35" doi="10.1088/2634-4386/ad40ca" text="ref35"}}  (2024). Kamsma T. M., Rossing E. A., Spitoni C., van Roij R.. Advanced Iontronic
Spiking Modes with Multiscale Diffusive Dynamics in a Fluidic Circuit. Neuromorph. Comput. Eng. 2024;4:024003. doi: 10.1088/2634-4386/ad40ca.
- {{cite key="ref36" doi="10.1039/C9SM01654F" pmid="31720668" text="ref36"}}  (2019). Ali M., Ramirez P., Nasir S., Cervera J., Mafe S., Ensinger W.. Ionic Circuitry with Nanofluidic Diodes. Soft Matter. 2019;15:9682–9689. doi: 10.1039/C9SM01654F.
- {{cite key="ref37" doi="10.1021/acsami.3c00062" pmid="37068481" text="ref37"}}  (2023). Sabbagh B., Fraiman N., Fish A., Yossifon G.. Designing with Iontronic
Logic Gates-From a Single Polyelectrolyte Diode to an Integrated Ionic
Circuit. ACS Appl. Mater. Interfaces. 2023;15:23361–23370. doi: 10.1021/acsami.3c00062.
- {{cite key="ref38" doi="10.1002/apxr.202400029" text="ref38"}}  (2024). Bisquert J.. Hysteresis,
Rectification, and Relaxation Times of Nanofluidic Pores for Neuromorphic
Circuit Applications. Adv. Physics Res. 2024;3:2400029. doi: 10.1002/apxr.202400029.
- {{cite key="ref39" doi="10.1063/5.0204219" text="ref39"}}  (2024). Cervera J., Portillo S., Ramirez P., Mafe S.. Modeling of Memory
Effects in Nanofluidic Diodes. Phys. Fluids. 2024;36:047129. doi: 10.1063/5.0204219.
- {{cite key="ref40" doi="10.1021/acs.jpcc.6b08588" text="ref40"}}  (2016). Tseng S., Lin S. C., Lin C. Y., Hsu J. P.. Influences of Cone
Angle and Surface Charge Density on the Ion Current Rectification
Behavior of a Conical Nanopore. J. Phys. Chem.
C. 2016;120:25620. doi: 10.1021/acs.jpcc.6b08588.
- {{cite key="ref41" doi="10.1103/PhysRevE.109.025105" pmid="38491612" text="ref41"}}  (2024). Paul A., Aluru N. R.. Nanoscale Electrohydrodynamic
Ion Transport: Influences
of Channel Geometry and Polarization-Induced Surface Charges. Phys. Rev. E. 2024;109:025105. doi: 10.1103/PhysRevE.109.025105.
- {{cite key="ref42" doi="10.1016/j.coelec.2022.100989" text="ref42"}}  (2022). Duleba D., Johnson R. P.. Sensing with Ion Current Rectifying
Solid-State Nanopores. Curr. Opin. Electrochem. 2022;34:100989. doi: 10.1016/j.coelec.2022.100989.
- {{cite key="ref43" doi="10.1063/5.0281901" text="ref43"}}  (2025). Lv H., Zhang Y.. Molecular Dynamics
Simulation of a Nanofluidic Memristor Based on
Deoxyribonucleic Acid Origami Deformation Emulates Synaptic Functions. Phys. Fluids. 2025;37:082064. doi: 10.1063/5.0281901.
- {{cite key="ref44" doi="10.1016/S0168-583X(01)00722-4" text="ref44"}}  (2001). Apel P. Y., Korchev Y. E., Siwy Z., Spohr R., Yoshida M.. Diode-like
Single-Ion Track Membrane Prepared by Electro-Stopping. Nucl. Instrum. Methods Phys. Res. Sect. B. 2001;184:337–346. doi: 10.1016/S0168-583X(01)00722-4.
- {{cite key="ref45" doi="10.1103/PhysRevApplied.7.064035" text="ref45"}}  (2017). Ramirez P., Garcia-Morales V., Gomez V., Ali M., Nasir S., Ensinger W., Mafe S.. Hybrid Circuits with Nanofluidic
Diodes and Load Capacitors. Phys. Rev. Appl. 2017;7:064035. doi: 10.1103/PhysRevApplied.7.064035.
- {{cite key="ref46" doi="10.1016/j.electacta.2017.11.130" text="ref46"}}  (2017). Riza
Putra B., Carta M., Malpass-Evans R., McKeown N. B., Marken F.. Potassium cation Induced Ionic Diode
Blocking for a Polymer of Intrinsic Microporosity l Nafion “Heterojunction”
on a Microhole Substrate. Electrochim. Acta. 2017;258:807–
- {{cite key="ref47" doi="10.1103/PhysRevE.73.041914" pmid="16711843" text="ref47"}}  (2006). Aguilella-Arzo M., Cervera J., Ramirez P., Mafe S.. Blocking of an Ion
Channel by a Highly Charged Drug: Modeling the Effects of Applied
Voltage, Electrolyte Concentration, and Drug Concentration. Phys. Rev. E. 2006;73:041914. doi: 10.1103/
- {{cite key="ref48" doi="10.1063/1.3650712" text="ref48"}}  (2011). Manzanares J. A., Cervera J., Mafé S.. Processing
Weak Electrical Signals
with Threshold-Potential Nanostructures Showing a High Variability. Appl. Phys. Lett. 2011;99:153703. doi: 10.1063/1.3650712.
- {{cite key="ref49" doi="10.1109/TNANO.2013.2283871" text="ref49"}}  (2013). Cervera J., Claver J. M., Mafe S.. Individual Variability and Average
Reliability in Parallel Networks of Heterogeneous Biological and Artificial
Nanostructures. IEEE Trans. Nanotechnol. 2013;12:1198–1205. doi: 10.1109/TNANO.2013.2283871.
- {{cite key="ref50" doi="10.1016/j.physrep.2022.12.003" text="ref50"}}  (2023). Cervera J., Levin M., Mafe S.. Bioelectricity
of Non-Excitable Cells
and Multicellular Pattern Memories: Biophysical Modeling. Phys. Rep. 2023;1004:1–31. doi: 10.1016/j.physrep.2022.12.003.
- {{cite key="ref51" doi="10.1016/j.memsci.2018.06.032" text="ref51"}}  (2018). Ramirez P., Manzanares J. A., Cervera J., Gomez V., Ali M., Pause I., Ensinger W., Mafe S.. Nanopore Charge Inversion
and Current-Voltage Curves in Mixtures of Asymmetric Electrolytes. J. Membr. Sci. 2018;563:633–642. doi: 10.1016/j.memsci.
- {{cite key="ref52" doi="10.1021/acsami.4c02078" pmid="38830306" text="ref52"}}  (2024). Liu Z., Ma L., Zhang H., Zhuang J., Man J., Siwy Z. S., Qiu Y.. Dynamic Response of Ionic Current
in Conical Nanopores. ACS Appl. Mater. Interfaces. 2024;16:30496–30505. doi: 10.1021/acsami.4c02078.
- {{cite key="ref53" doi="10.1016/j.memsci.2018.12.043" text="ref53"}}  (2019). Ramirez P., Cervera J., Gomez V., Ali M., Nasir S., Ensinger W., Mafe S.. Membrane Potential
of Single Asymmetric
Nanopores: Divalent Cations and Salt Mixtures. J. Membr. Sci. 2019;573:579–587. doi: 10.1016/j.memsci.2018.12.043.
- {{cite key="ref54" doi="10.1002/smtd.202000366" text="ref54"}}  (2020). Ma T., Janot J.-M., Balme S.. Track-etched nanopore/membrane: from
fundamental to applications. Small Methods. 2020;4:2000366. doi: 10.1002/smtd.202000366.
- {{cite key="ref55" doi="10.1002/cphc.202400395" pmid="39161129" text="ref55"}}  (2024). Baldelli M., Di Muccio G., Viola F., Giacomello A., Cecconi F., Balme S., Chinappi M.. Performance of Single
Nanopore and Multi-Pore Membranes for Blue Energy. ChemPhysChem. 2024;25:e202400395. doi: 10.1002/cphc.202400395.
- {{cite key="ref56" text="ref56"}}  (2011). Struharik, J. R.

Implementing
decision trees in hardware. Proceedings of
the 2011 IEEE 9th International Symposium on Intelligent Systems and
Informatics; Subotica, Serbia, Sept 8–10, 2011; pp 41–46.
