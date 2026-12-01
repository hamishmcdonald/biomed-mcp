---
title: "\\"Neuromorphic Reservoir Computing with Memristive Nanofluidic"
year: "2025"
doi: "10.1021/acs.nanolett.5c00853"
source_format: "xml"
source_path: "levin_archive/papers/2025SergioNeuromorphicReservoirComputingWithMemristiveNanofluidicDiode.xml"
quality: "ok"
quality_reasons: ""
---

# \"Neuromorphic Reservoir Computing with Memristive Nanofluidic
Diodes

## Abstract

Memristive systems
show conductance states modulated by past electrical
stimuli acting as artificial synapses. Most neuromorphic computing
systems are based on solid-state memristive devices that use physical
environments and electrical carriers different from the ionic solutions
characteristic of biochemical and bioengineering applications. Here,
we use membranes with multiple nanopores showing different conductance
states in an aqueous electrolyte as a model for reservoir computing
(RC). To this end, the different membrane conductances obtained with
distinct sequences of voltage pulses in the millisecond range are
used for the identification of 10-digit inputs in
the case of both correct and corrupted inputs. Using
the current rectification of the nanofluidic conical diodes, we explore
two additional options: (i) the use of the current and its sign instead
of the conductance in the digit identification and (ii) the use of
an antiparallel arrangement of two membranes instead of the single-membrane
unit.

Memristor devices
are characterized
by conductance states that are modulated by past electrical stimuli
such as voltage pulses, acting as artificial synapses potentially
useful for neuromorphic computing.*−* In particular, short-term memory effects can be useful for processing
temporal input signals in reservoir computing (RC) networks,*−* where learning is facilitated by the system training at the read-out
stage. Although memristors can be fabricated on organic, inorganic,
and hybrid materials, most implementations use solid-state devices
based on metal oxide materials, transition-metal sulfides, ferroelectric
materials, perovskites, etc.,*−* that involve mechanisms such as electronic conduction, thermionic
emission, vacancy migration, etc.*−* Although organic polymer and biopolymer materials, including memristive biomolecular membranes that emulate
key synaptic functions in RC,*−* have also been used, most artificial
synapses rely on physical environments and electrical carriers that
differ from those of ionic aqueous solutions.*−* This fact can be a shortcoming in biochemical and bioengineering
applications characterized by different conduction mechanisms and
comparatively slow time scales.*−*

Recently, micro- and nanofluidic iontronic systems that operate
in aqueous electrolytes have been presented. For instance, the insertion
of alamethicin peptides into a lipid bilayer allows conductive pathways
that allow synapse-like dynamics and
voltage-controlled memcapacitors where
the bilayer can mimic the functionality of biomembranes. Also, conducting
networks of fluidic nanochannels with remarkable RC properties have
been demonstrated. In general, ionic
systems show useful features such as mechanical and electrochemically
regulated plasticity, spiking phenomena, and logic functionality.*−* Here, we attempt to go a step further by considering a set of different
nanopores under distinct voltages, current signs, and arrangements.
The basic requirements for the nanofluidic conical pores used are
rather general and can be readily met with current technology.*,−* Also, a broad range of steady-state and time-dependent electrical
responses can be elicited by the available geometries and functionalizations
of the pore surface.*,,,−*

As a test, we
consider the case of four-pulse train *inputs* (2 ms)
that generate 24 = 16 states. By using general
RC procedures,*,,,,,* these states allow one to identify a set of 10 digits
characterized by 5 × 4 binary pixel images. In this arrangement
implemented through a physical reservoir, only a one-layer neural
network (the read-out layer) needs to be trained for a classification
task. Thus, the training software is rather simple, and only a moderate
number of training epochs are needed to achieve classification accuracies
close to 100%. Corrupted noisy images can be recognized without further
training. Also, we consider the effects of membrane variability on
the RC performance.

Due to the current rectification of the
nanofluidic conical diodes,
we can explore also the reservoir performance when (i) the current
and its sign is used instead of the conductance and (ii) the single
membrane is replaced by an antiparallel arrangement of two membranes.
Because the surface of the nanofluidic conical diodes can be functionalized
with specific ligands that control the pore conductance,*,,,* potential applications in signal diagnosis by parallel nanopore
arrays should also be possible.

The multipore membranes with
conical nanopores were fabricated
by irradiation of a 12.5-μm-thick polyimide foil with single
swift heavy ions.*,* Subsequently, asymmetric track-etching
techniques allowed to functionalize the pores with carboxylic moieties,
which provided negative surface charges at neutral pH. Typical tip
and base radii of the conical pores were on the order of 10 and 100
nm, respectively. The current (*I*)–voltage (*V*) curves of the membrane
were measured with a couple of Ag|AgCl electrodes connected to a potentiostat
(BioLogic SP-200). In order to eliminate electrical and mechanical
perturbations, the electrochemical cell was confined to a double-shielded
Faraday cage (Amuneal Manufacturing, Philadelphia, PA) and placed
on an antivibration table (Technical Manufacturing Corporation, Peabody,
MA). For the sake of reproducibility and operation, different multipore
membrane samples with 1 cm2 exposed area were used. Also,
single membrane and two antiparallel membrane arrangements were considered.

The ionic accumulation (voltage *V*
p >
0) and depletion (voltage *V*
n < 0) at
the tip of the nanofluidic conical pores allow one to modulate the
membrane conductance (Figure). The short-term plasticity
of the conductance permits mapping of the different temporal *input* patterns into distinct reservoir states that can then
be processed through a standard read-out function, as shown in Figure. Here, we use a
typical RC arrangement,*,,,,,* where the membranes are initially assumed to be identical.
The final conductance states are then used to associate the different *inputs* to the distinct digit *outputs* by
a read-out function that is trained by using the gradient descent
method.

The density of pores in the membrane is an important
experimental
parameter (Figure S1). Here, we have used
samples with ca. 300 pores/cm2 and an exposed membrane
area of 1 cm2. These samples show *I*–*V* curves with compensated capacitive (voltage *V* < 0) and inductive (*V* > 0) loops (Figure S2). When the number of pores decreases
at a constant membrane area, the capacitive effects increase and tend
to obscure the inductive effects. In this case, the conductance potentiation
becomes too low to permit the implementation of RC with the nanopore
network.

A set of different voltage pulses can change the final
conductance
state of the pores because the ions are pumped into or extracted from
the pore solution following each pulse (Figure). The resulting ion accumulation or depletion
depends on the sign of the voltage pulse. Also, the time needed for
the pore solution to relax to the original state can be modulated
by the amplitude and duration of the pulses in the sequence (Figure S3).*,*

To achieve
the required accuracy in prescribed time periods, the
RC system needs appropriate *output* separations for
the *input* series, together with an efficient read-out
function. Figure displays
the different final conductances of each individual membrane in every
row sequence of pulses of 10-digit identification. The membrane is
located in a 100 mM KCl solution, and the sequence of voltages includes
2 ms pulses of amplitudes *V*
p = 4 V and *V*
n = −2 V. Figure also shows the RC read-out layer training
procedure using the *G*
*ij* values as reservoir states. The confusion matrices for three different
training epochs, together with the classification accuracy per epoch,
are shown.

Figure considers
the case of *input corrupted* digits and the corresponding
confusion matrices. The conductance signatures for these corrupted
patterns are simulated using a previously discussed phenomenological
model. Here, the noisy images and the
conductance patterns for two digits, whose images have one and two
mismatched bits, respectively, are shown. These digits are not classified
correctly in the confusion matrix. In Figurea, the noisy digit “5” is misclassified
as “6”. In Figureb, the noisy digit “9” is misclassified
as “5”. Parts c and d of Figure show the average confusion matrix obtained
with 1000 sets of noisy images. For one mismatched bit (Figurec), an average accuracy of
0.76 is achieved. For two mismatched bits, the identification worsens,
giving an average accuracy of 0.59 (Figured). However, the confusion matrix still preserves
a clear diagonal character. Note that the classification has been
completed with the same read-out layer obtained from the training
procedure of Figure with no further training.

Figure considers
the effect of membrane variability on the RC performance. At the nanoscale,
nominally identical nanopores showing exactly the same memristive
properties are difficult to obtain. In addition, the nonlinear transformation
of the physical response could not probably explore a large region
of the RC state space in the case of almost identical pores. Thus,
the data set should be extended by adding variability while keeping
limited the number of laboratory realizations. In principle, we may
use a large set of different memristors during long time runs, thus
exploiting the inherently random variability of memristor responses.
However, this procedure would demand extensive material and time-consuming
procedures. As an alternative, we can use a virtual system that uses
the experimental conductances obtained with the voltage pulses and
the relaxation times as inputs (Figures S4 and S5). Here, the membrane variability
is simulated by introducing random fluctuations in the experimental
conductance values within a fixed range of variability σmax. In this way, we can simulate the implementation of five
individually different membranes in the RC network. Finally, the effect
of membrane variability on the RC performance is shown in Figure. Taken together,
the results of Figures– clearly suggest that the hybrid
procedure combining experimental and theoretical layers gives approximately
valid results.

We follow the gradient descent training procedure of Figure to obtain the number of epochs
needed to achieve a 100% classification accuracy for membrane variability
in the range 10–35% (Figure). Here, 10000 different realizations, characterized
by distinct values of the membrane conductances in Figure, are considered for σmax values of 10% (Figurea), 20% (Figureb), 25% (Figurec), and 35% (Figured). The mean value ⟨*N*
epochs⟩
of the number of epochs needed for maximum accuracy is shown. Clearly,
the RC performance does not need significantly higher training epochs
than in the above cases, in agreement with previous simulations with
different nanostructures.*,* A moderate membrane
variability in the range of 10–15% can even improve the system performance without compromising
the training procedure (Figure).

Figure shows a
significant reduction in the number of training epochs when (i) the
current and its sign is used, instead of the conductance, to define
the reservoir states (Figurea–c) and (ii) the single membrane used for each of
the five rows in the digit identification of Figure is replaced by an antiparallel arrangement
of two identical membranes (Figured–f). In the case of a single membrane, the
improvement obtained is limited by the small currents of negative
voltages. However, this improvement is further increased by using
the antiparallel configuration as the physical reservoir.

In a different but related field,
artificial nanopores can mimic
some of the ionic selectivity and current rectification functionalities
of the ion channel proteins in biological membranes. Remarkably, the concerted action of two generic families
of outward- and inward-rectifying voltage-gated channels also allows
control of the dynamic balance between the respective outward and
inward currents (Figured,e), which regulates the cell response to electrical *inputs*.

Note finally that the nanopore
system used here is characterized
by well-established operation modes, excellent stability and robustness,
and a convenient interconnectivity of the individual components that
allow one to implement a broad set of logical functions on the basis
of the memristive conductance potentiation. The membrane response can be modulated not only by the frequency
and amplitude of the driving signal but also by the external solutions
(ionic concentration and pH values),*,* which is reminiscent
of physiological processes in cell membranes. These facts should facilitate signal conversion and information
processing in bioengineering applications.

In summary, membranes
with multiple nanopores in an aqueous electrolyte
have been employed for neuromorphic RC. The different membrane conductances
obtained with distinct sequences of voltage pulses are used for the
identification of 10-digit *inputs*. The effects of
corrupted *inputs* and membrane variability on the
RC performance are also studied. Because of the current rectification
of the nanofluidic conical diodes, significant improvement is obtained
when (i) the current and its sign are used instead of the conductance
and (ii) the single membrane in the digit identification is replaced
by an antiparallel arrangement of two identical membranes. The use
of conventional electrochemical cells with typical chemical and electrical
signals, together with the fact that the surface of the nanofluidic
conical diodes can be functionalized with specific ligands that regulate
the pore conductance, suggests also potential applications in signal
diagnosis by parallel nanopore arrays.

## Supplementary Material

## Acknowledgments

S.P., P.R., S.M., and J.C. acknowledge
support from the Ministerio
de Ciencia e Innovación (Spain) and the European Regional Development
Funds (FEDER), under Project PID2022-139953NB-I00. We thank Dr. Saima
Nasir and Dr. Mubarak Ali for preparing the membrane samples and Prof.
Wolfgang Ensinger for his assistance.

Data will be
made available on reasonable request.

The Supporting Information
is available free of charge at https://pubs.acs.org/doi/10.1021/acs.nanolett.5c00853.

Additional experiments
concerning the effect of the
number of pores, the memristive inductive and capacitative membrane
responses, and the retention times, together with model theoretical
results (PDF)

S.P.: conceptualization
(lead), data curation (lead), formal analysis (lead), investigation
(lead), methodology (lead), visualization (lead), and writingoriginal
draft (lead). P.R.: conceptualization (equal), data curation (equal),
formal analysis (equal), investigation (equal), methodology (equal),
resources (equal), supervision (lead), visualization (equal), and
writingreview and editing (equal). S.M.: conceptualization
(equal), formal analysis (equal), funding acquisition (equal), supervision
(equal), and writingreview and editing (equal). J.C.: conceptualization
(equal), formal analysis (equal), funding acquisition (lead), investigation
(equal), methodology (equal), project administration (lead), supervision
(lead), visualization (lead), and writingreview and editing
(equal).

The
authors
declare no competing financial interest.

## References

Chua L.. Memristor,
Hodgkin–Huxley, and edge of chaos. Nanotechnology. 2013;24:383001. doi: 10.1088/0957-4484/24/38/383001.Zhu J., Zhang T., Yang Y., Huang R.. A comprehensive review
on emerging artificial neuromorphic devices. Appl. Phys. Rev. 2020;7:011312. doi: 10.1063/1.5118217.Bisquert J.. Inductive
and capacitive hysteresis of current-voltage curves: Unified structural
dynamics in solar energy devices, memristors, ionic transistors, and
bioelectronics. PRX Energy. 2024;3:011001. doi: 10.1103/PRXEnergy.3.011001.Cao Z., Sun B., Zhou G., Mao S., Zhu S., Zhang J., Ke C., Zhao Y., Shao J.. Memristor-based neural networks:
a bridge from device to artificial intelligence. Nanoscale Horiz. 2023;8:716–745. doi: 10.1039/D2NH00536K.Prezioso M., Merrikh-Bayat F., Hoskins B. D., Adam G. C., Likharev K. K., Strukov D. B.. Training and operation of an integrated neuromorphic
network based on metal-oxide memristors. Nature. 2015;521:61–64. doi: 10.1038/nature14441.Kim D., Shin J., Kim S.. Implementation
of reservoir computing
using volatile WO -based memristor. Appl. Surf.
Sci. 2022;599:153876. doi: 10.1016/j.apsusc.2022.153876.Lee S., Park Y., Jung S., Kim S.. IGZO/SnOx-based dynamic
memristor with fading memory effect for reservoir computing. J. Chem. Phys. 2023;159:234701. doi: 10.1063/5.0185677.Cao X., Xiao Y., Ma Z., Chen W., Diao S., Zheng Z., Liu Z., Pan S., Ge J.. Reservoir
computing using interfacial memristors with native SiOx nanostructures
modified by room-temperature plasma oxidation. ACS Appl. Nano Mater. 2024;7:5030–5039. doi: 10.1021/acsanm.3c05797.Jaafar A. H., Shao L., Dai P., Zhang T., Han Y., Beanland R., Kemp N. T., Bartlett P. N., Hector A. L., Huang R.. 3D-structured mesoporous silica memristors for neuromorphic switching
and reservoir computing. Nanoscale. 2022;14:17170–17181. doi: 10.1039/D2NR05012A.Park S. O., Jeong H., Park J., Bae J., Choi S.. Experimental
demonstration of highly reliable dynamic memristor for artificial
neuron and neuromorphic computing. Nat. Commun. 2022;13:2888. doi: 10.1038/s41467-022-30539-6.Du C., Cai F., Zidan M. A., Ma W., Lee S. H., Lu W. D.. Reservoir
computing using dynamic memristors for temporal information processing. Nat. Commun. 2017;8:2204. doi: 10.1038/s41467-017-02337-y.Farronato M., Mannocci P., Melegari M., Ricci S., Compagnoni C. M., Ielmini D.. Reservoir computing
with charge-trap memory based on
a MoS2 channel for neuromorphic engineering. Adv. Mater. 2023;35:2205381. doi: 10.1002/adma.202205381.Guo D., Kapur O., Dai P., Han Y., Beanland R., Jiang L., de Groot C. H., Huang R.. Reservoir computing
using back-end-of-line SiC-based memristors. Mater. Adv. 2023;4:5305–5313. doi: 10.1039/D3MA00141E.Mao S., Sun B., Zhou G., Guo T., Wang J., Zhao Y.. Applications
of biomemristors in next generation wearable electronics Check for
updates. Nanoscale Horiz. 2022;7:822–848. doi: 10.1039/D2NH00163B.Najem J. S., Taylor G. J., Weiss R. J., Hasan M. S., Rose G., Schuman C. D., Belianinov A., Collier C. P., Sarles S. A.. Memristive.
Ion Channel-Doped Biomembranes as Synaptic Mimics. ACS Nano. 2018;12:4702–4711. doi: 10.1021/acsnano.8b01282.Armendarez N. X., Mohamed A. S., Dhungel A., Hossain M. R., Hasan M. S., Najem J. S.. Brain-Inspired Reservoir Computing Using Memristors
with Tunable Dynamics and Short-Term Plasticity. ACS Appl. Mater. Interface. 2024;16:6176–6188. doi: 10.1021/acsami.3c16003.Najem J. S., Hasan M. S., Williams R. S., Weiss R. J., Rose G. S., Taylor G. J., Sarles S. A., Collier C. P.. Dynamical
nonlinear memory capacitance in biomimetic membranes. Nat. Commun. 2019;10:3239. doi: 10.1038/s41467-019-11223-8.Erratum in:Najem J. S., Hasan M. S., Williams R. S., Weiss R. J., Rose G. S., Taylor G. J., Sarles S. A., Collier C. P.. Dynamical nonlinear memory capacitance in biomimetic
membranes. Nat. Commun. 2019;10:3852. doi: 10.1038/s41467-019-11223-8.Hou Y., Ling Y., Wang Y., Wang M., Chen Y., Li X., Hou X.. Learning from the brain: Bioinspired nanofluidics. J. Phys. Chem. Lett. 2023;14:2891–2900. doi: 10.1021/acs.jpclett.2c03930.Xiong T., Li C., He X., Xie B., Zong J., Jiang Y., Ma W., Wu F., Fei J., Yu P., Mao L.. Neuromorphic
functions with a polyelectrolyte-confined fluidic memristor. Science. 2023;379:156–161. doi: 10.1126/science.adc9150.Noy A., Li Z., Darling S. B.. Fluid learning: Mimicking brain computing with neuromorphic
nanofluidic devices. Nano Today. 2023;53:102043. doi: 10.1016/j.nantod.2023.102043.Robin P., Emmerich T., Ismail A., Niguès A., You Y., Nam G.-H., Keerthi A., Siria A., Geim A. K., Radha B., Bocquet L.. Long-term
memory and synapse-like
dynamics in two-dimensional nanofluidic channels. Science. 2023;379:161–167. doi: 10.1126/science.adc9931.Kamsma T. M., Kim J., Kim K., Boon W. Q., Spitoni C., Park J., van Roij R.. Brain-inspired computing with fluidic iontronic nanochannels. Proc. Natl. Acad. Sci. U.S.A. 2024;121:e2320242121. doi: 10.1073/pnas.2320242121.Barnaveli A., Kamsma T. M., Boon W. Q., van Roij R.. Pressure-gated microfluidic
memristor for pulsatile information processing. Phys. Rev. Applied. 2024;22:054057. doi: 10.1103/PhysRevApplied.22.054057.Ramirez P., Gómez V., Cervera J., Mafe S., Bisquert J.. Synaptical
tunability of multipore nanofluidic memristors. J. Phys. Chem. Lett. 2023;14:10930. doi: 10.1021/acs.jpclett.3c02796.Han S. H., Kim S. I., Oh M.-A., Chung T. D.. Iontronic analog
of synaptic plasticity: Hydrogel-based ionic diode with chemical precipitation
and dissolution. Proc. Natl. Acad. Sci. U.S.A. 2023;120:e2211442120. doi: 10.1073/pnas.2211442120.Kamsma T., Rossing E., Spitoni C., van Roij R.. Advanced iontronic
spiking modes with multiscale diffusive dynamics in a fluidic circuit. Neuromorphic Comput. Eng. 2024;4:024003. doi: 10.1088/2634-4386/ad40ca.Emmerich T., Teng Y., Ronceray N., Lopriore E., Chiesa R., Chernev A., Artemov V., Di Ventra M., Kis A., Radenovic A.. Nanofluidic logic with mechano–ionic memristive
switches. Nat. Electron. 2024;7:271–278. doi: 10.1038/s41928-024-01137-9.Sabbagh B., Fraiman N. E., Fish A., Yossifon G.. Designing with iontronic
logic gatesFrom a single polyelectrolyte diode to an integrated
ionic circuit. ACS Appl. Mater. Interfaces. 2023;15:23361. doi: 10.1021/acsami.3c00062.Cervera J., Portillo S., Ramirez P., Mafe S.. Modeling of memory
effects in nanofluidic diodes. Phys. Fluids. 2024;36:047129. doi: 10.1063/5.0204219.Portillo S., Manzanares J. A., Ramirez P., Bisquert J., Mafe S., Cervera J.. pH-dependent
effects in nanofluidic memristors. J. Phys.
Chem. Lett. 2024;15:7793–7798. doi: 10.1021/acs.jpclett.4c01610.Portillo S., Cervera J., Mafe S., Ramirez P.. Reversible logic with
a nanofluidic memristor. Phys. Rev. E. 2024;110:065101. doi: 10.1103/PhysRevE.110.065101.Apel P. Y., Korchev Y. E., Siwy Z., Spohr R., Yoshida M.. Diode-like
single-ion track membrane prepared by electro-stopping. Nucl. Instrum. Methods Phys. Res., Sect. B. 2001;184:337–346. doi: 10.1016/S0168-583X(01)00722-4.Ramirez P., Garcia-Morales V., Gomez V., Ali M., Nasir S., Ensinger W., Mafe S.. Hybrid circuits with nanofluidic
diodes and load capacitors. Phys. Rev. Appl. 2017;7:064035. doi: 10.1103/PhysRevApplied.7.064035.Ramirez P., Cervera J., Ali M., Ensinger W., Mafe S.. Logic functions
with stimuli-responsive single nanopores. ChemElectroChem. 2014;1:698–705. doi: 10.1002/celc.201300255.Ma T., Janot J. M., Balme S.. Track-etched
nanopore/membrane: From
fundamental to applications. Small Methods. 2020;4:2000366. doi: 10.1002/smtd.202000366.Siwy Z. S., Bruening M. L., Howorka S.. Nanopores:
synergy from DNA sequencing
to industrial filtration – small holes with big impact. Chem. Soc. Rev. 2023;52:1983–1994. doi: 10.1039/D2CS00894G.Duleba D., Johnson R. P.. Sensing with ion current rectifying solid-state nanopores. Curr. Opin. Electrochem. 2022;34:100989. doi: 10.1016/j.coelec.2022.100989.Lin C., Wong P., Wang P., Siwy Z. S., Yeh L.. Electrodiffusioosmosis-induced
negative differential resistance in pH-regulated mesopores containing
purely monovalent solutions. ACS Appl. Mater.
Interfaces. 2020;12:3198–3204. doi: 10.1021/acsami.9b18524.Paul A., Aluru N. R.. Nanoscale electrohydrodynamic ion transport: influences
of channel geometry and polarization-induced surface charges. Phys. Rev. E. 2024;109:025105. doi: 10.1103/PhysRevE.109.025105.Queralt-Martín M., López M. L., Aguilella-Arzo M., Aguilella V. M., Alcaraz A.. Scaling behavior of
ionic transport in membrane nanochannels. Nano
Lett. 2018;18:6604–6610. doi: 10.1021/acs.nanolett.8b03235.Cervera J., Schiedt B., Neumann R., Mafe S., Ramirez P.. Ionic conduction,
rectification, and selectivity in single conical nanopores. J. Chem. Phys. 2006;124:104706. doi: 10.1063/1.2179797.Manzanares J. A., Cervera J., Mafe S.. Processing weak electrical signals
with threshold-potential nanostructures showing a high variability. Appl. Phys. Lett. 2011;99:153703. doi: 10.1063/1.3650712.Cervera J., Claver J. M., Mafe S.. Individual variability and average
reliability in parallel networks of heterogeneous biological and artificial
nanostructures. IEEE Trans. Nanotechnol. 2013;12:1198–1205. doi: 10.1109/TNANO.2013.2283871.Cervera J., Levin M., Mafe S.. Bioelectricity
of non-excitable cells
and multicellular pattern memories: Biophysical modeling. Phys. Rep. 2023;1004:1–31. doi: 10.1016/j.physrep.2022.12.003.

## Associated Data

## Supplementary Materials

## Data Availability Statement

Data will be
made available on reasonable request.

## Bibliography

- {{cite key="ref1" doi="10.1088/0957-4484/24/38/383001" pmid="23999613" text="ref1"}}  (2013). Chua L.. Memristor,
Hodgkin–Huxley, and edge of chaos. Nanotechnology. 2013;24:383001. doi: 10.1088/0957-4484/24/38/383001.
- {{cite key="ref2" doi="10.1063/1.5118217" text="ref2"}}  (2020). Zhu J., Zhang T., Yang Y., Huang R.. A comprehensive review
on emerging artificial neuromorphic devices. Appl. Phys. Rev. 2020;7:011312. doi: 10.1063/1.5118217.
- {{cite key="ref3" doi="10.1103/PRXEnergy.3.011001" text="ref3"}}  (2024). Bisquert J.. Inductive
and capacitive hysteresis of current-voltage curves: Unified structural
dynamics in solar energy devices, memristors, ionic transistors, and
bioelectronics. PRX Energy. 2024;3:011001. doi: 10.1103/PRXEnergy.3.011001.
- {{cite key="ref4" doi="10.1039/D2NH00536K" pmid="36946082" text="ref4"}}  (2023). Cao Z., Sun B., Zhou G., Mao S., Zhu S., Zhang J., Ke C., Zhao Y., Shao J.. Memristor-based neural networks:
a bridge from device to artificial intelligence. Nanoscale Horiz. 2023;8:716–745. doi: 10.1039/D2NH00536K.
- {{cite key="ref5" doi="10.1038/nature14441" pmid="25951284" text="ref5"}}  (2015). Prezioso M., Merrikh-Bayat F., Hoskins B. D., Adam G. C., Likharev K. K., Strukov D. B.. Training and operation of an integrated neuromorphic
network based on metal-oxide memristors. Nature. 2015;521:61–64. doi: 10.1038/nature14441.
- {{cite key="ref6" doi="10.1016/j.apsusc.2022.153876" text="ref6"}}  (2022). Kim D., Shin J., Kim S.. Implementation
of reservoir computing
using volatile WO -based memristor. Appl. Surf.
Sci. 2022;599:153876. doi: 10.1016/j.apsusc.2022.153876.
- {{cite key="ref7" doi="10.1063/5.0185677" pmid="38099552" text="ref7"}}  (2023). Lee S., Park Y., Jung S., Kim S.. IGZO/SnOx-based dynamic
memristor with fading memory effect for reservoir computing. J. Chem. Phys. 2023;159:234701. doi: 10.1063/5.0185677.
- {{cite key="ref8" doi="10.1021/acsanm.3c05797" text="ref8"}}  (2024). Cao X., Xiao Y., Ma Z., Chen W., Diao S., Zheng Z., Liu Z., Pan S., Ge J.. Reservoir
computing using interfacial memristors with native SiOx nanostructures
modified by room-temperature plasma oxidation. ACS Appl. Nano Mater. 2024;7:5030–503
- {{cite key="ref9" doi="10.1039/D2NR05012A" pmid="36380717" text="ref9"}}  (2022). Jaafar A. H., Shao L., Dai P., Zhang T., Han Y., Beanland R., Kemp N. T., Bartlett P. N., Hector A. L., Huang R.. 3D-structured mesoporous silica memristors for neuromorphic switching
and reservoir computing. Nanoscale. 2022;14:17170–17181.
- {{cite key="ref10" doi="10.1038/s41467-022-30539-6" pmid="35660724" text="ref10"}}  (2022). Park S. O., Jeong H., Park J., Bae J., Choi S.. Experimental
demonstration of highly reliable dynamic memristor for artificial
neuron and neuromorphic computing. Nat. Commun. 2022;13:2888. doi: 10.1038/s41467-022-30539-6.
- {{cite key="ref11" doi="10.1038/s41467-017-02337-y" pmid="29259188" text="ref11"}}  (2017). Du C., Cai F., Zidan M. A., Ma W., Lee S. H., Lu W. D.. Reservoir
computing using dynamic memristors for temporal information processing. Nat. Commun. 2017;8:2204. doi: 10.1038/s41467-017-02337-y.
- {{cite key="ref12" doi="10.1002/adma.202205381" pmid="36222391" text="ref12"}}  (2023). Farronato M., Mannocci P., Melegari M., Ricci S., Compagnoni C. M., Ielmini D.. Reservoir computing
with charge-trap memory based on
a MoS2 channel for neuromorphic engineering. Adv. Mater. 2023;35:2205381. doi: 10.1002/adma.202205381.
- {{cite key="ref13" doi="10.1039/D3MA00141E" text="ref13"}}  (2023). Guo D., Kapur O., Dai P., Han Y., Beanland R., Jiang L., de Groot C. H., Huang R.. Reservoir computing
using back-end-of-line SiC-based memristors. Mater. Adv. 2023;4:5305–5313. doi: 10.1039/D3MA00141E.
- {{cite key="ref14" doi="10.1039/D2NH00163B" pmid="35697026" text="ref14"}}  (2022). Mao S., Sun B., Zhou G., Guo T., Wang J., Zhao Y.. Applications
of biomemristors in next generation wearable electronics Check for
updates. Nanoscale Horiz. 2022;7:822–848. doi: 10.1039/D2NH00163B.
- {{cite key="ref15" doi="10.1021/acsnano.8b01282" pmid="29578693" text="ref15"}}  (2018). Najem J. S., Taylor G. J., Weiss R. J., Hasan M. S., Rose G., Schuman C. D., Belianinov A., Collier C. P., Sarles S. A.. Memristive.
Ion Channel-Doped Biomembranes as Synaptic Mimics. ACS Nano. 2018;12:4702–4711. doi: 10.1021/acsnano.8b0128
- {{cite key="ref16" doi="10.1021/acsami.3c16003" pmid="38271202" text="ref16"}}  (2024). Armendarez N. X., Mohamed A. S., Dhungel A., Hossain M. R., Hasan M. S., Najem J. S.. Brain-Inspired Reservoir Computing Using Memristors
with Tunable Dynamics and Short-Term Plasticity. ACS Appl. Mater. Interface. 2024;16:6176–6188. doi: 1
- {{cite key="ref17" doi="10.1038/s41467-019-11223-8" pmid="31324794" text="ref17"}}  (2019). Najem J. S., Hasan M. S., Williams R. S., Weiss R. J., Rose G. S., Taylor G. J., Sarles S. A., Collier C. P.. Dynamical
nonlinear memory capacitance in biomimetic membranes. Nat. Commun. 2019;10:3239. doi: 10.1038/s41467-019-11223-8.
- {{cite key="ref18" doi="10.1021/acs.jpclett.2c03930" pmid="36927003" text="ref18"}}  (2023). Hou Y., Ling Y., Wang Y., Wang M., Chen Y., Li X., Hou X.. Learning from the brain: Bioinspired nanofluidics. J. Phys. Chem. Lett. 2023;14:2891–2900. doi: 10.1021/acs.jpclett.2c03930.
- {{cite key="ref19" doi="10.1126/science.adc9150" pmid="36634194" text="ref19"}}  (2023). Xiong T., Li C., He X., Xie B., Zong J., Jiang Y., Ma W., Wu F., Fei J., Yu P., Mao L.. Neuromorphic
functions with a polyelectrolyte-confined fluidic memristor. Science. 2023;379:156–161. doi: 10.1126/science.adc9150.
- {{cite key="ref20" doi="10.1016/j.nantod.2023.102043" text="ref20"}}  (2023). Noy A., Li Z., Darling S. B.. Fluid learning: Mimicking brain computing with neuromorphic
nanofluidic devices. Nano Today. 2023;53:102043. doi: 10.1016/j.nantod.2023.102043.
- {{cite key="ref21" doi="10.1126/science.adc9931" pmid="36634187" text="ref21"}}  (2023). Robin P., Emmerich T., Ismail A., Niguès A., You Y., Nam G.-H., Keerthi A., Siria A., Geim A. K., Radha B., Bocquet L.. Long-term
memory and synapse-like
dynamics in two-dimensional nanofluidic channels. Science. 2023;379:161–167. doi: 10.1
- {{cite key="ref22" doi="10.1073/pnas.2320242121" pmid="38657046" text="ref22"}}  (2024). Kamsma T. M., Kim J., Kim K., Boon W. Q., Spitoni C., Park J., van Roij R.. Brain-inspired computing with fluidic iontronic nanochannels. Proc. Natl. Acad. Sci. U.S.A. 2024;121:e2320242121. doi: 10.1073/pnas.2320242121.
- {{cite key="ref23" doi="10.1103/PhysRevApplied.22.054057" text="ref23"}}  (2024). Barnaveli A., Kamsma T. M., Boon W. Q., van Roij R.. Pressure-gated microfluidic
memristor for pulsatile information processing. Phys. Rev. Applied. 2024;22:054057. doi: 10.1103/PhysRevApplied.22.054057.
- {{cite key="ref24" doi="10.1021/acs.jpclett.3c02796" pmid="38033300" text="ref24"}}  (2023). Ramirez P., Gómez V., Cervera J., Mafe S., Bisquert J.. Synaptical
tunability of multipore nanofluidic memristors. J. Phys. Chem. Lett. 2023;14:10930. doi: 10.1021/acs.jpclett.3c02796.
- {{cite key="ref25" doi="10.1073/pnas.2211442120" pmid="36574693" text="ref25"}}  (2023). Han S. H., Kim S. I., Oh M.-A., Chung T. D.. Iontronic analog
of synaptic plasticity: Hydrogel-based ionic diode with chemical precipitation
and dissolution. Proc. Natl. Acad. Sci. U.S.A. 2023;120:e2211442120. doi: 10.1073/pnas.2211442120.
- {{cite key="ref26" doi="10.1088/2634-4386/ad40ca" text="ref26"}}  (2024). Kamsma T., Rossing E., Spitoni C., van Roij R.. Advanced iontronic
spiking modes with multiscale diffusive dynamics in a fluidic circuit. Neuromorphic Comput. Eng. 2024;4:024003. doi: 10.1088/2634-4386/ad40ca.
- {{cite key="ref27" doi="10.1038/s41928-024-01137-9" pmid="38681725" text="ref27"}}  (2024). Emmerich T., Teng Y., Ronceray N., Lopriore E., Chiesa R., Chernev A., Artemov V., Di Ventra M., Kis A., Radenovic A.. Nanofluidic logic with mechano–ionic memristive
switches. Nat. Electron. 2024;7:271–278. doi: 10.1038/s41928-024-01137-9.
- {{cite key="ref28" doi="10.1021/acsami.3c00062" pmid="37068481" text="ref28"}}  (2023). Sabbagh B., Fraiman N. E., Fish A., Yossifon G.. Designing with iontronic
logic gatesFrom a single polyelectrolyte diode to an integrated
ionic circuit. ACS Appl. Mater. Interfaces. 2023;15:23361. doi: 10.1021/acsami.3c00062.
- {{cite key="ref29" doi="10.1063/5.0204219" text="ref29"}}  (2024). Cervera J., Portillo S., Ramirez P., Mafe S.. Modeling of memory
effects in nanofluidic diodes. Phys. Fluids. 2024;36:047129. doi: 10.1063/5.0204219.
- {{cite key="ref30" doi="10.1021/acs.jpclett.4c01610" pmid="39049562" text="ref30"}}  (2024). Portillo S., Manzanares J. A., Ramirez P., Bisquert J., Mafe S., Cervera J.. pH-dependent
effects in nanofluidic memristors. J. Phys.
Chem. Lett. 2024;15:7793–7798. doi: 10.1021/acs.jpclett.4c01610.
- {{cite key="ref31" doi="10.1103/PhysRevE.110.065101" pmid="39916200" text="ref31"}}  (2024). Portillo S., Cervera J., Mafe S., Ramirez P.. Reversible logic with
a nanofluidic memristor. Phys. Rev. E. 2024;110:065101. doi: 10.1103/PhysRevE.110.065101.
- {{cite key="ref32" doi="10.1016/S0168-583X(01)00722-4" text="ref32"}}  (2001). Apel P. Y., Korchev Y. E., Siwy Z., Spohr R., Yoshida M.. Diode-like
single-ion track membrane prepared by electro-stopping. Nucl. Instrum. Methods Phys. Res., Sect. B. 2001;184:337–346. doi: 10.1016/S0168-583X(01)00722-4.
- {{cite key="ref33" doi="10.1103/PhysRevApplied.7.064035" text="ref33"}}  (2017). Ramirez P., Garcia-Morales V., Gomez V., Ali M., Nasir S., Ensinger W., Mafe S.. Hybrid circuits with nanofluidic
diodes and load capacitors. Phys. Rev. Appl. 2017;7:064035. doi: 10.1103/PhysRevApplied.7.064035.
- {{cite key="ref34" doi="10.1002/celc.201300255" text="ref34"}}  (2014). Ramirez P., Cervera J., Ali M., Ensinger W., Mafe S.. Logic functions
with stimuli-responsive single nanopores. ChemElectroChem. 2014;1:698–705. doi: 10.1002/celc.201300255.
- {{cite key="ref35" doi="10.1002/smtd.202000366" text="ref35"}}  (2020). Ma T., Janot J. M., Balme S.. Track-etched
nanopore/membrane: From
fundamental to applications. Small Methods. 2020;4:2000366. doi: 10.1002/smtd.202000366.
- {{cite key="ref36" doi="10.1039/D2CS00894G" pmid="36794856" text="ref36"}}  (2023). Siwy Z. S., Bruening M. L., Howorka S.. Nanopores:
synergy from DNA sequencing
to industrial filtration – small holes with big impact. Chem. Soc. Rev. 2023;52:1983–1994. doi: 10.1039/D2CS00894G.
- {{cite key="ref37" doi="10.1016/j.coelec.2022.100989" text="ref37"}}  (2022). Duleba D., Johnson R. P.. Sensing with ion current rectifying solid-state nanopores. Curr. Opin. Electrochem. 2022;34:100989. doi: 10.1016/j.coelec.2022.100989.
- {{cite key="ref38" doi="10.1021/acsami.9b18524" pmid="31846283" text="ref38"}}  (2020). Lin C., Wong P., Wang P., Siwy Z. S., Yeh L.. Electrodiffusioosmosis-induced
negative differential resistance in pH-regulated mesopores containing
purely monovalent solutions. ACS Appl. Mater.
Interfaces. 2020;12:3198–3204. doi: 10.1021/acs
- {{cite key="ref39" doi="10.1103/PhysRevE.109.025105" pmid="38491612" text="ref39"}}  (2024). Paul A., Aluru N. R.. Nanoscale electrohydrodynamic ion transport: influences
of channel geometry and polarization-induced surface charges. Phys. Rev. E. 2024;109:025105. doi: 10.1103/PhysRevE.109.025105.
- {{cite key="ref40" doi="10.1021/acs.nanolett.8b03235" pmid="30178677" text="ref40"}}  (2018). Queralt-Martín M., López M. L., Aguilella-Arzo M., Aguilella V. M., Alcaraz A.. Scaling behavior of
ionic transport in membrane nanochannels. Nano
Lett. 2018;18:6604–6610. doi: 10.1021/acs.nanolett.8b03235.
- {{cite key="ref41" doi="10.1063/1.2179797" pmid="16542096" text="ref41"}}  (2006). Cervera J., Schiedt B., Neumann R., Mafe S., Ramirez P.. Ionic conduction,
rectification, and selectivity in single conical nanopores. J. Chem. Phys. 2006;124:104706. doi: 10.1063/1.2179797.
- {{cite key="ref42" doi="10.1063/1.3650712" text="ref42"}}  (2011). Manzanares J. A., Cervera J., Mafe S.. Processing weak electrical signals
with threshold-potential nanostructures showing a high variability. Appl. Phys. Lett. 2011;99:153703. doi: 10.1063/1.3650712.
- {{cite key="ref43" doi="10.1109/TNANO.2013.2283871" text="ref43"}}  (2013). Cervera J., Claver J. M., Mafe S.. Individual variability and average
reliability in parallel networks of heterogeneous biological and artificial
nanostructures. IEEE Trans. Nanotechnol. 2013;12:1198–1205. doi: 10.1109/TNANO.2013.2283871.
- {{cite key="ref44" doi="10.1016/j.physrep.2022.12.003" text="ref44"}}  (2023). Cervera J., Levin M., Mafe S.. Bioelectricity
of non-excitable cells
and multicellular pattern memories: Biophysical modeling. Phys. Rep. 2023;1004:1–31. doi: 10.1016/j.physrep.2022.12.003.
