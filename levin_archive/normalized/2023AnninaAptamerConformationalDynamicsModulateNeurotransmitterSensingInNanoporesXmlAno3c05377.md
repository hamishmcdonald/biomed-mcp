---
title: "\\"Aptamer Conformational"
year: "2023"
doi: "10.1021/acsnano.3c05377"
source_format: "xml"
source_path: "levin_archive/papers/2023AnninaAptamerConformationalDynamicsModulateNeurotransmitterSensing.xml"
quality: "ok"
quality_reasons: ""
---

# \"Aptamer Conformational
Dynamics Modulate Neurotransmitter
Sensing in Nanopores

## Abstract

Aptamers that undergo conformational changes upon small-molecule
recognition have been shown to gate the ionic flux through nanopores
by rearranging the charge density within the aptamer-occluded orifice.
However, mechanistic insight into such systems where biomolecular
interactions are confined in nanoscale spaces is limited. To understand
the fundamental mechanisms that facilitate the detection of small-molecule
analytes inside structure-switching aptamer-modified nanopores, we
correlated experimental observations to theoretical models. We developed
a dopamine aptamer-functionalized nanopore sensor with femtomolar
detection limits and compared the sensing behavior with that of a
serotonin sensor fabricated with the same methodology. When these
two neurotransmitters with comparable mass and equal charge were detected,
the sensors showed an opposite electronic behavior. This distinctive
phenomenon was extensively studied using complementary experimental
techniques such as quartz crystal microbalance with dissipation monitoring,
in combination with theoretical assessment by the finite element method
and molecular dynamic simulations. Taken together, our studies demonstrate
that the sensing behavior of aptamer-modified nanopores in detecting
specific small-molecule analytes correlates with the structure-switching
mechanisms of individual aptamers. We believe that such investigations
not only improve our understanding of the complex interactions occurring
in confined nanoscale environments but will also drive further innovations
in biomimetic nanopore technologies.

## Introduction

Aptamer-integrated solid-state nanopores
can serve as biomimetic
systems that simulate how protein channels control ionic transport
selectively in response to small-molecule binding. Aptamers are artificial,
single-stranded oligonucleotides isolated through an iterative evolutionary
method to interact specifically with analytes of interest.{{cite key="ref1" doi="10.1021/acsami.0c05750" pmid="32603135" text="ref1"}},{{cite key="ref2" doi="10.1002/ange.202008663" pmid="33559947" text="ref2"}} Advances in selection methodologies have enabled the discovery of
aptamers targeting small molecules,{{cite key="ref2" doi="10.1002/ange.202008663" pmid="33559947" text="ref2"}},{{cite key="ref3" doi="10.1016/S1872-2040(20)60013-5" text="ref3"}} which are conventionally
difficult targets with minimal available functional groups for recognition.{{cite key="ref4" doi="10.3389/fchem.2016.00014" pmid="27242994" text="ref4"}}−{{cite key="ref6" doi="10.1021/acsami.8b02837" pmid="29851335" text="ref6"}} Coupling such selective bioreceptors inside nanoscale pores with
geometries that complement and confine the aptamer–target interactions
enables measurements that approach single-molecule sensitivities.{{cite key="ref7" doi="10.1038/nnano.2007.78" pmid="18654270" text="ref7"}}−{{cite key="ref9" doi="10.1038/s41467-019-09476-4" pmid="30996223" text="ref9"}} Nanoscale pores can be prepared using different strategies.{{cite key="ref10" doi="10.1038/s41596-019-0255-2" pmid="31836867" text="ref10"}}−{{cite key="ref13" doi="10.1038/nmat941" pmid="12858166" text="ref13"}} In particular, glass nanopipettes are one of the most convenient
nanopore platforms due to the ease of fabrication via laser pulling,
which can yield pore sizes ranging from a few to tens of nanometers
with high reproducibility.{{cite key="ref14" doi="10.1021/ac960887a" text="ref14"}},{{cite key="ref15" doi="10.1021/acs.nanolett.1c02847" pmid="34699726" text="ref15"}}

Herein, we have
developed a specific and selective dopamine aptamer-modified
nanopipette sensor with a nanoscale sensing area (10 nm nanopore)
and femtomolar detection limits. Such nanoscale sensors for neurotransmitter
detection approach synaptic dimensions, facilitating localized measurements
with nanoscale spatial resolution. Implantable aptamer-based neural
probes, while comparably sensitive and selective, are on the microscale.{{cite key="ref16" doi="10.1021/acs.nanolett.2c00289" pmid="35439419" text="ref16"}},{{cite key="ref17" doi="10.1126/sciadv.abj7422" pmid="34818033" text="ref17"}} Similarly, other conventional methods such as microdialysis or fast
scan cyclic voltammetry (FSCV) are limited in probe dimensions: the
smallest probes to date are in the range of 100 μm {{cite key="ref18" doi="10.1038/s41583-022-00577-6" pmid="35361961" text="ref18"}} to hundreds of nm {{cite key="ref19" doi="10.1021/acs.nanolett.0c02844" pmid="32813535" text="ref19"}},{{cite key="ref20" doi="10.1021/acsnano.9b07318" pmid="32058693" text="ref20"}} in diameter. Further, existing implantable neural probes or FSCV
electrodes have exposed surfaces, which are prone to biofouling in
biological environments.{{cite key="ref21" doi="10.1021/acs.analchem.9b05194" pmid="32298105" text="ref21"}} By confining
the sensing area within an aptamer-filled nanopore that occludes nonspecific
binders, we minimized surface biofouling and demonstrated the potential
to measure dopamine in undiluted biofluids such as human serum.

Beyond developing highly sensitive nanoscale dopamine biosensors
for neuroscience, our goal was to glean mechanistic insight into the
function of small-molecule nanopore sensors driven by structure-switching.
Detection of comparably sized and equally charged small molecules
(dopamine and serotonin both carry a single positive charge per molecule
under physiological conditions) using identical nanopore dimensions,
allowed investigations into the influence of target-specific aptamer
conformational dynamics on the measured sensor response. We observed
a contrasting phenomenon when comparing the dopamine and serotonin
nanopipette sensors using the same measurement system. The ionic current
changed in opposite directions: a *decrease* was observed
upon dopamine detection while an *increase* was recorded
for serotonin sensing. While prior works implicated structure-switching
aptamers to modulate the opening and closing of aptamer-modified nanopores,{{cite key="ref22" doi="10.1021/acschembio.7b00634" pmid="29083858" text="ref22"}}−{{cite key="ref27" doi="10.1021/acs.analchem.0c05038" pmid="33596063" text="ref27"}} in-depth characterization of analyte-specific aptamer structural
rearrangement in the context of nanopores has been lacking.

Thus, to understand the driving mechanisms for signal transduction
in aptamer-modified nanopores, the conformational dynamics of the
dopamine and serotonin aptamers were studied and compared experimentally
and theoretically. The divergent directionality of structure switching
for the two neurochemical aptamers on surfaces was corroborated by
quartz
crystal microbalance with dissipation monitoring (QCM-D). Further,
molecular dynamics (MD) simulations, previously shown to predict oligonucleotide
tertiary structures accurately,{{cite key="ref28" doi="10.3390/bios12080574" pmid="36004970" text="ref28"}}−{{cite key="ref32" doi="10.1039/C6OB01094F" pmid="27511589" text="ref32"}} were performed to simulate the aptamers in their free vs target-bound
states, enabling visualization of the conformational dynamics of the
serotonin and dopamine aptamers upon capturing their respective targets.
Correlations between experimental and theoretical findings demonstrate
the potential of MD simulations as an *in silico* tool
to predict aptamer structure-switching mechanisms. Further, values
of aptamer height change extracted from the simulations enabled calculations
via the finite element method to correlate the electrochemical behavior
of the sensor to aptamer-specific conformational dynamics inside the
nanopore.

## Results and Discussion

## Specific Dopamine Sensing via Aptamer-Modified Nanopipettes

The current flux through the nanopore is measured upon application
of a bias between two Ag/AgCl quasi-reference electrodes: one inside
the nanopipette and one in the bulk solution (Figure 1a). Dopamine-specific DNA aptamers were functionalized
using sequential surface chemistry on the inner wall of quartz capillaries
with ∼10 nm orifices. The nanopore opening size was previously
visualized using transmission electron microscopy.{{cite key="ref27" doi="10.1021/acs.analchem.0c05038" pmid="33596063" text="ref27"}} Further, finite element method simulations of the ionic
flow through the nanopore corroborated this pore size; the experimental
electrical resistance value of 367 MΩ suggests an opening of
9.2 nm (for details on the simulations, see Supporting Information).

Ion transport through nanopipettes shows non-Ohmic
behavior, where
ionic current in one direction is favored due to the influence of
an asymmetric electrical double layer in a confined area.{{cite key="ref33" doi="10.1021/ac970551g" text="ref33"}} This nonlinear, diode-like effect observed in
the current–voltage curves is called ion current rectification
(ICR), which is influenced by the surface charge inside the nanopore
when the pore size and geometry are kept constant.{{cite key="ref34" doi="10.1021/jp111377h" text="ref34"}}−{{cite key="ref36" doi="10.1038/nnano.2011.189" pmid="22036811" text="ref36"}} The rectification
coefficient (*r*) can be extracted from the ICR by
taking the logarithm of the ratio of the absolute values of the current
measured at a positively applied voltage, by the current at the corresponding
negative voltage:

The *r* value changed from
−0.2 ± 0.03 for bare quartz surfaces due to deprotonated
hydroxyl groups to +0.3 ± 0.02 upon assembly of positively charged
aminosilanes (Figure 1b). Upon covalent attachment of the dopamine aptamer, a higher negative
charge (−0.5 ± 0.03) compared to the bare quartz surface
was observed due to the phosphate backbone of the DNA.

The ICR
effect manifested as nonlinear curvature in the current–voltage
characteristics, enabling tracking of each step during the sequential
surface chemistry for aptamer immobilization inside the nanopipette
(Figure 1c). The negative
ICR of a bare quartz surface implies that ionic transport is favored
at negative applied potentials. Upon aminosilane assembly, the curvature
is inverted, implying favorable transport at positive applied potentials.
Coupling of aptamers returns the ICR to a distinctly curved negative
rectification. Tracking the ICR and *r* value is a
route to ensure optimal starting nanopore sizes post fabrication and
effective surface modification in subsequent steps to increase functional
sensor yield.

Upon exposure of dopamine aptamer-modified nanopipettes
to increasing
concentrations of dopamine (with 10 wt % ascorbic acid to prevent
dopamine oxidation) in undiluted (1×) PBS, the sensor showed
a decrease in the current response from baseline (Figure 2a). Alternatively, nanopipettes
modified with control sequences designed to have the same number and
type of nucleotides as the specific aptamer but in a scrambled order
to hinder dopamine recognition showed minimal response to high dopamine
concentrations in PBS (Figure 2b). The lack of response of the control sensor in the presence
of dopamine and ascorbic acid demonstrates that the ascorbic acid
neither alters the ionic milieu nor binds to DNA nonspecifically.
Sequence specificity was further demonstrated in the calibration curve,
where high amounts of dopamine resulted in negligible responses for
the control sensor, while dopamine sensors showed a concentration-dependent
response (Figure 2c).
The dopamine aptamer-modified nanopipettes were sensitive to dopamine
amounts in the fM to pM concentration range with a limit of detection
of 1 fM and saturation at 1 nM.

The dopamine aptamer binding affinity (*K*d) has been reported as 150 nM.{{cite key="ref37" doi="10.1126/science.aao6750" pmid="30190311" text="ref37"}} The observed
nonlinear behavior and detection limit orders of magnitude below the *K*d suggest that aptamer-modified nanopipettes
are nonequilibrium sensors. Shift from conventional equilibrium behavior
may arise from the conical geometry and nanoconfinement of the sensors.
The frequency of target rebinding events may be higher at the most
confined tip region compared to the unbinding and release of targets
occurring more prominently further away from the tip that tapers to
larger volumes. Single molecules captured from a larger volume and
concentrated at the nanopipette tip have been shown to enable fM detection
limits.{{cite key="ref38" doi="10.1038/ncomms10217" pmid="26732171" text="ref38"}} Inducing mass transport of charged
molecules like dopamine through the nanopore by applied voltages drives
the analyte trajectory through an aptamer-filled column, thus augmenting
molecular interactions. Macromolecular crowding has been shown to
enhance the sensitivity through cooperative effects between electrolytes
and polymers.{{cite key="ref39" doi="10.1021/acs.nanolett.0c02246" pmid="32559088" text="ref39"}},{{cite key="ref40" doi="10.1021/acsnano.2c08312" pmid="36279181" text="ref40"}}

The orifice dimension and
the resulting tightly packed aptamers
occluding the nanopore are critical for sensitive biosensing. Dopamine
could not be detected when the nanopore diameter was doubled to 20
nm (Figure S1), aligning with finite element
models that correlate nanopore size with optimized sensor response
(see Supporting Information). Limiting
the size of the nanopore and ensuring aptamer confinement have further
advantages for biosensing in complex biological media. The DNA aptamers
preclog the pore to prevent nonspecific molecules from entering, which
enabled measurements in undiluted human serum. Dopamine detection
in human serum has important implications in neurodegenerative disorders
such as Parkinson’s disease and Alzheimer’s disease.{{cite key="ref41" doi="10.1093/brain/122.8.1449" pmid="10430831" text="ref41"}} A current decrease of comparable magnitude to
measurements in 1× PBS was observed for dopamine aptamer-modified
nanopipette sensors with increasing amounts of dopamine in human serum
(Figure 2d). Alternatively,
control sensors with scrambled DNA showed negligible changes in ionic
behavior in serum (Figure 2e). Control sensors with comparable chemical signatures to
aptamer sensors serve as ideal references by differentiating signal
changes due to the presence of dopamine vs environmental perturbations
or nonspecific binding. Such differential measurements are especially
important in complex biological environments.{{cite key="ref42" doi="10.1021/acs.chemrev.1c00044" pmid="34105942" text="ref42"}} The dopamine aptamer-modified nanopipettes detected dopamine in
a concentration-dependent manner in human serum, while the control
sensor showed negligible changes (Figure 2f).

As the human serum may have basal
dopamine present, the detection
limit was not determined, but rather, the feasibility of sensing in
complex environments was demonstrated. The quantification of unknown
dopamine levels in clinical samples will necessitate standard addition
measurements, a technique that introduces known analyte amounts to
diluted samples to mitigate matrix effects. Implementation of differential
measurements where the specific sensor is deployed in parallel to
a control sensor will further account for matrix-related effects.
Herein, to demonstrate the viability of our sensor application in
undiluted complex media, selectivity tests were conducted in neurobasal
medium. This biofluid is devoid of basal dopamine while containing
various nonspecific amino acids and proteins that support neural cultures *in vitro*. Dopamine sensors differentiated structurally similar
molecules including norepinephrine (NE) and l-3,4-dihydroxyphenylalanine
(*L*-DOPA) as well as serotonin with statistical significance
in this complex medium (Figure 2g). Such selectivity in the presence of interferents renders
aptamer-based sensors advantageous compared to antibody-based methods
that suffer from cross reactivity and voltammetric methods that have
challenges in distinguishing dopamine analogs with overlapping oxidation
signals.{{cite key="ref43" doi="10.1002/VIW.20200102" text="ref43"}}

Translational strategies
for these sensors are contingent on the
specific deployment environment. Concentration ranges for basal and
stimulation-evoked dopamine in the brain range from low nanomolar
to micromolar levels,{{cite key="ref44" doi="10.1111/j.1471-4159.1992.tb09298.x" pmid="1727431" text="ref44"}}−{{cite key="ref46" doi="10.1021/ac502165f" pmid="25692657" text="ref46"}} while serum dopamine levels have been reported in
the picomolar to high nanomolar levels.{{cite key="ref47" doi="10.1093/nar/gkab1062" pmid="34986597" text="ref47"}}−{{cite key="ref49" doi="10.1291/hypres.18.SupplementI_S205" pmid="8529064" text="ref49"}} Consequently, calibration
of the sensing regime is critical for use in specific applications.
Sensor sensitivity can be tuned from lower to higher concentrations
by modifying aptamer sequences{{cite key="ref50" doi="10.1021/ja310585e" pmid="23215257" text="ref50"}}−{{cite key="ref52" doi="10.1021/jacs.6b00934" pmid="27159220" text="ref52"}} or by adjusting the aptamer density
on sensor surfaces.{{cite key="ref37" doi="10.1126/science.aao6750" pmid="30190311" text="ref37"}} Therefore, a sensor
capable of detecting femtomolar concentrations of dopamine in PBS
offers flexibility in adjusting the detection range according to 
translational needs.

However, to modulate sensor characteristics
effectively, an understanding
of the detection mechanism is critical. For the dopamine aptamer-modified
nanopipettes, a consistent *decrease* in the current
response from baseline was observed upon specific recognition of dopamine
in undiluted PBS, serum, and neurobasal medium. In contrast, prior
investigations with serotonin aptamer-modified nanopipettes demonstrated
an *increase* in the current response from baseline
with higher amounts of serotonin in the same environments.{{cite key="ref27" doi="10.1021/acs.analchem.0c05038" pmid="33596063" text="ref27"}},{{cite key="ref53" doi="10.1038/s41380-021-01066-5" pmid="33767349" text="ref53"}} We show a side-by-side comparison of the real-time response from
dopamine (Figure 2h) and serotonin aptamer-modified nanopipettes (Figure 2i) in PBS upon exposure to
their respective targets to highlight this divergent current response.

We hypothesized that the opposite directionality observed in the
nanopipette sensors is driven by the divergent structure-switching
of aptamers inside the confined nanopore. The *r* values
for the two sensors were extracted to enable direct comparisons of
the surface charge at the walls of the nanopipette in an aptamer-specific
manner (Figure S2).{{cite key="ref54" doi="10.1098/rspa.2016.0931" pmid="28413354" text="ref54"}} For the dopamine aptamer-modified sensor, the *r* value becomes increasingly negative, while the *r* value of the serotonin aptamer-modified sensor increases in value
upon serotonin capture. These results indicate that dopamine vs serotonin
aptamers alter the surface charge density in opposite directions upon
target recognition within the nanopore.

## Tracking Aptamer Conformations via Quartz Crystal Microbalance

To corroborate our findings concerning the directionality of current
change upon target recognition with a complementary methodology, QCM-D
was employed. While measuring the binding of molecules with low molecular
weights directly using QCM-D is challenging,{{cite key="ref4" doi="10.3389/fchem.2016.00014" pmid="27242994" text="ref4"}} aptamer conformational dynamics that modify the hydration layer
at the surface of the sensor can be harnessed to amplify the signal
of small-molecule binding.{{cite key="ref55" doi="10.1021/acs.analchem.5b01736" pmid="26122480" text="ref55"}} The QCM-D
provides qualitative insight into both the directionality and magnitude
of conformational change for aptamers tethered to surfaces with restricted
degrees of freedom, thereby mimicking the dynamics inside the nanopore
sensors. Dopamine aptamer assembly on the QCM-D substrate was confirmed
by a decrease in frequency of 23.7 Hz (Figure 3a) and an increase in dissipation of 0.9
× 10–6 (Figure S3a) indicative of an assembled rigid monolayer with a height of 4.1
nm, calculated via the Sauerbrey equation (Figure 3b).{{cite key="ref56" doi="10.1007/BF01337937" text="ref56"}},{{cite key="ref57" doi="10.1021/la035239i" pmid="15803734" text="ref57"}} Rinsing the surface
post assembly resulted in negligible changes in frequency, confirming
the covalent assembly of thiolated aptamers on the surface of gold
QCM chips. Upon exposure to dopamine, a frequency increase of ∼3
Hz was observed (Figure 3c). This frequency increase translates to a decrease in aptamer height
of ∼0.6 nm (Figure 3d), which is indicative of the aptamers adopting more compact
secondary structures upon dopamine binding, leading to loss of water
molecules from the aptamer monolayer.{{cite key="ref55" doi="10.1021/acs.analchem.5b01736" pmid="26122480" text="ref55"}} The return to original baseline upon rinsing with buffer demonstrates
the reversible unbinding of captured dopamine.

We demonstrated the reproducibility of this binding
and unbinding
behavior three repeated times on a single QCM-D sensor (Figure S3b) and over *N* = 6 measurements
conducted with three different chips (Figure S3c). When this procedure was repeated on a chip functionalized with
the scrambled control DNA, negligible change in frequency was observed
upon exposure to equal amounts of dopamine, indicating target-specific
structural rearrangement (Figure S3d).
Further, injection of the PBS buffer as well as incubation of structurally
similar molecules (*L*-DOPA and norepinephrine) resulted
in a stable baseline (Figure 3e,f). The subsequent incubation of dopamine resulted in a
frequency increase of comparable magnitude when the aptamer-modified
chip was tested solely with dopamine. These experiments are indicative
of negligible interference from exposure to nonspecific molecules;
structure switching of the dopamine aptamer occurs only in the presence
of the specific target.

The compression of the dopamine aptamer
layer upon target recognition
observed at the surface of the QCM-D sensor is in the opposite direction
to what was observed for the serotonin aptamers upon binding serotonin
(1.2 nm elongation of aptamer backbone upon target capture).{{cite key="ref27" doi="10.1021/acs.analchem.0c05038" pmid="33596063" text="ref27"}} These surface-based experimental results supported
our hypothesis that the distinctive conformational dynamics of individual
small-molecule aptamers influence the direction and magnitude of the
measured current through the nanopore. While dopamine concentration-dependent
frequency changes were observed (Figures S4e,f), QCM-D is an ensemble method that monitors the dynamics of aptamer
monolayers, which may not represent the behavior of individual aptamers
within the nanoscale tip. To interrogate single molecule aptamer structure-switching
mechanisms, MD simulations were conducted.

## Simulating Target-Specific Aptamer Conformational Changes

The structure-switching dynamics of the dopamine and serotonin
aptamers upon interactions with respective targets were conducted
with a constraint on the 5′ end (typically modified with thiol
groups for surface attachment to sensors) to mimic covalently tethered
states with reduced degrees of molecular freedom. The conformational
stability of the aptamers can be determined by the deviations in the
root-mean-square deviation (RMSD) within the simulation time interval;
smaller deviations indicate higher structural stability. The conformation
dynamics were simulated for an interval of 100 ns, which guaranteed
observation of the system in a stable state based on monitoring the
RMSD (Figure S4).

The binding of
the aptamer to a specific neurotransmitter target was monitored by
MD simulations over the same time interval. Analysis of the aptamer
binding phenomena elucidates the interaction of individual nucleobases
involved in target recognition and the resulting intermolecular interactions.
Analysis revealed that the dopamine aptamer–target complex
was maintained via four stable hydrogen bonds, electrostatic interactions
(π–anion, π–π T-shaped, salt-bridge),
and hydrophobic interactions (Figure S5a). Specifically, hydrogen bonds formed between the hydrogens of dopamine
and the aptamer nucleobases A28, A30, and G33 at distances of 3.12
4.42, and 3.08 Å, respectively, constitute the binding pocket
(Figure 4a). Moreover,
the primary amine (protonated at physiological pH) of the dopamine
interacted electrostatically with the nucleobases G33 (π–cation),
A35 (salt-bridge), and A27 (π–anion) (Figure 4b). Further, hydrophobic π–π
T-shaped interactions between G29 and the aromatic moiety of dopamine
can be observed.

From these intermolecular interactions, where the
bases A28, A30,
G33, A35, A27, and G29 interact strongly with the dopamine molecule,
it can be inferred that the binding takes place inside the asymmetric
interior loop of the dopamine aptamer. The 3D structure of the dopamine
aptamer in the absence and presence of dopamine was extracted at the
end of the MD simulation (Figure 4c). According to this visualization, the dopamine binding
site is located at the distal stem-loop (or hairpin loop). Dopamine
binding led to a conformational change where the aptamer–target
complex compresses by 0.6 nm, comparable
to the findings in QCM-D (Figure 3d).

Target-specific interactions for the serotonin
aptamer were also
investigated via MD simulation to interrogate the opposite behaviors
observed in the serotonin vs dopamine sensors. The aptamer–serotonin
complex consists of four stable hydrogen bonds and electrostatic interactions
(π–anion, favorable acceptor–acceptor, and van
der Waals) (Figure S5b). Explicitly, the
binding pocket was composed of hydrogen bonds formed between the hydrogens
of the serotonin and the G19, G20, T26, and G27 aptamer nucleotides
with distances of 2.12 2.59, 1.89, and 2.79 Å, respectively (Figure 4d). Moreover, electrostatic
interactions between the nucleotide A17 and the six-membered ring
of the serotonin and between the nucleotide G18 and the primary amine
of serotonin were observed (Figures 4e and S6b). The 3D structures
of the free serotonin aptamer and the target-bound state with the
serotonin molecule in the distal stem loop were extracted (Figure 4f). The simulation
indicates that the serotonin aptamer backbone elongates upon serotonin
binding, in agreement with previous experimental analyses.{{cite key="ref37" doi="10.1126/science.aao6750" pmid="30190311" text="ref37"}}

The MD simulations enabled the visualization
of the 3D structures
of individual dopamine and serotonin aptamers. Further, the binding
pockets to respective targets were identified based on the energetics
of intermolecular interactions. While methods such as circular dichroism
spectroscopy and Förster resonance energy transfer (FRET) enable
tracking aptamer structural rearrangements upon target binding,{{cite key="ref6" doi="10.1021/acsami.8b02837" pmid="29851335" text="ref6"}} such ensemble measurements are limited. Circular
dichroism can infer the formation of specific structural motifs but
cannot indicate the location of rearrangement. The change in distance
of certain bases in the aptamer backbone can be monitored locally
via FRET. However, mapping the entire structural dynamics from FRET
is challenging; the attachment of fluorophores in certain locations
of the DNA backbone can interfere with structure switching and target
recognition. To this point, MD simulations of aptamers and their respective
targets contribute structural information at the single molecule level.

## Modeling Aptamer Conformational Changes in Nanopores

Experimental results by QCM-D and theoretical analysis by MD simulations
both indicated that the conformational changes of aptamer molecules
modulate the measured ion current changes in nanopipette sensors.
To connect our findings on the aptamer structure-switching dynamics
to the ionic current modulation through nanopores, a finite element
model was designed. The model consisted of a solid nanopore sensor
(geometry determined from electron microscopy images) modified with
an ion-permeable charged layer with a variable thickness, representing
the aptamers. We aimed to interrogate the effect of altering the aptamer
layer charge density on the rectifying behavior of the nanopore sensors.
We expected the signal transduction through the nanopore to be determined
by two phenomena: (i) variation of the stored charge density in the
layer of the aptamer molecules at the nanopore walls and (ii) changes
in the aptamer layer permeability for ions carrying the current. The
former occurs as the expansion/contraction of the aptamer layer can
cause a proportional decrease/increase in the number of charges per
unit volume, respectively, even when assuming no overall change in
the total number of charges.

Both the QCM-D and MD simulations
indicated that the dopamine aptamer layer compresses upon target recognition.
The values extracted from the simulation for the free aptamer (5.5
nm) and dopamine-bound aptamer (4.9 nm) were used to approximate the
change in the charge density in the dopamine aptamer layer. An increase
in the charge density by ∼11% (proportional to the layer thickness
change) was used as a parameter in the finite element model (Supporting Information section SI-5). The simulation
for the dopamine aptamer-modified nanopipettes indicated that the
contraction of the charged aptamer layer on nanopore walls resulted
in stronger rectification and a slight decrease of the ionic current
at positive voltages. This trend matches what was observed in the
experiments upon sensor exposure to dopamine.

However, the charge
density variation alone did not account for
the experimentally observed changes in the current magnitude. For
the dopamine sensors, we hypothesize that the contraction of the dopamine
aptamer layer leads to a more compact and hence less permeable medium,
through which ions are transported with a smaller diffusion constant.{{cite key="ref58" doi="10.1103/PhysRevLett.112.018101" pmid="24483933" text="ref58"}} When a proportional reduction of the diffusion
coefficient of ions is introduced to the charged layer of aptamers
in the model, a further reduction of the ion current through the nanopipette
is observed (Supporting Information section SI-5). In this case, the total change of the ionic current for the free
dopamine aptamer vs dopamine aptamer–target complex approaches
the experimentally observed 11% current decrease for 1 nM analyte.
However, the difference in curve shapes observed in the model compared
to the experimental *I*–*V* characteristics
suggests a qualitative agreement rather than quantitative comparison.

The finite element model appears to be generalizable for different
aptamers when the sequence-specific conformational dynamics is well
understood. While the behavior and the measured signals follow an
opposing trend for the dopamine vs serotonin aptamers, the mechanism
behind the signal transduction bears close similarities. Conformational
change upon analyte binding appears to cause a contraction (dopamine)
or expansion (serotonin) of the charged aptamer layer accompanied
by a change in mass transport (altered diffusion constant) through
this medium. Interestingly, these factors are most pronounced only
on the positive side of the *I*–*V* curve for the negatively charged aptamers (regardless of sequence).
Alternatively, at negative biases, the effect of changing the thickness
of the charged layer and the influence of altering the ion diffusivity
tend to cancel each other out, resulting in a lack of observable trend
for sensing.

When taking these effects into account, the model
also enables
determination of the optimal aptamer/pore configuration for sensing
(Supporting Information section SI-5).
Two factors play major roles: (i) the initial thickness of the aptamer
layer (before addition of target analyte) and (ii) the total change
of the aptamer layer height upon target addition. According to these
calculations, the optimal initial aptamer layer should be around 5
nm (for a nanopore with 9.2 nm opening). Our dopamine aptamer layer
thickness of ∼5.5 nm determined through MD simulations (Figure 4c) is nearly fully
optimal for sensing with our ∼10 nm nanopores. Concerning the
conformational change upon target recognition, the nanopore is highly
sensitive to the 3D change in the aptamer geometry, suggesting that
the larger the aptamer structure switching (i.e., change in layer
thickness), the more pronounced the influence on the ionic current
through the nanopore. Such a model enables predictions of optimal
aptamer-nanopore confinement parameters based on magnitude of structure
switching vs nanopore size.

In addition to finite element modeling,
we calculated the Dukhin
number (*Du*), which identifies the ratio of the surface
vs bulk conductivity occurring within the aptamer-modified nanopore.{{cite key="ref59" doi="10.1021/acs.jpcb.8b11202" pmid="30628453" text="ref59"}} The approximated *Du* value of
8.4 and 4.0 for the dopamine and serotonin aptamer-functionalized
nanopores, respectively (calculations can be found in Supporting Information, section SI-7), implies
that surface conductivity dominates vs the bulk conductivity (Figure 5). The measured current
through the nanopore is primarily driven by the ionic flux that resides
within the Debye layer at the walls of the nanopore (corresponding
to ∼0.7 nm in 1× PBS).{{cite key="ref59" doi="10.1021/acs.jpcb.8b11202" pmid="30628453" text="ref59"}} Thus,
when the dopamine aptamers contract upon target recognition, this
conformational change will influence the ionic conductance along the
nanopore walls (represented by the blue arrows in Figure 5), while the bulk ionic flux
through the nanopore remains unchanged (black arrows in Figure 5). Moreover, the mobility of
solution ions within the DNA layer is contingent on the conformational
state of the aptamers. Tighter bundles of DNA reduce ionic permeability.{{cite key="ref58" doi="10.1103/PhysRevLett.112.018101" pmid="24483933" text="ref58"}},{{cite key="ref60" doi="10.1021/acs.nanolett.9b02219" pmid="31313927" text="ref60"}} Thus, a contracted layer of dopamine aptamers will lead to decreased
ionic flux and *vice versa* for the serotonin aptamers
that expand upon target capture.

An alternative way to interrogate the influence
of the aptamer
conformational dynamics on the ionic flux through the nanopore is
by calculating the different factors that contribute toward the change
in current. The specific conformation of the aptamers influences the
charge density of mobile counterions in the nanopores that neutralize
the negative DNA backbone. Thus, the experimentally measured current
response has contributions from the current excluded by the volume
of the 3D DNA (*I*excluded) and the current
that flows through the assembled aptamer layer (*I*aptamer). These calculations support our experimental
and theoretical findings (Supporting Information section SI-8).{{cite key="ref60" doi="10.1021/acs.nanolett.9b02219" pmid="31313927" text="ref60"}} By interrogating
aptamer structure-switching dynamics extensively through different
models and connecting these findings to the observed sensor response,
we have improved our understanding of the distinctive behavior of
aptamer-modified nanopore sensors.

## Conclusions

In this work, we characterized a nanoscale
dopamine sensor with
femtomolar detection limits in buffer conditions, which retained functionality
in complex biofluids such as human serum and neurobasal medium. The
integration of nanopipette sensors as probes in various established
platforms such as patch clamp setups and scanning probe systems holds
the promise for fast adaptation in diverse applications at the intersection
of biological systems such as cell and tissue cultures. Moreover,
we anticipate advancing small-molecule sensing in clinical samples
by leveraging the advantages of cost-effective fabrication (<$1
per aptamer-modified nanopipette sensor) and real-time sensing capabilities.
Our approach represents an advancement over existing detection systems,
which require analyte separation and sample pretreatment. However,
it is important to note that for clinical assessments, benchmarking
against established gold standard methods will be imperative.

In parallel with the development of nanoscale dopamine sensors,
we investigated the fundamental mechanisms governing the modulation
of ionic flux through nanopores. In particular, our goal was to understand
the opposite directionality of the measured current when comparing
aptamer-modified nanopipette sensors targeting two neurotransmitters
of comparable mass and equal charge: dopamine and serotonin. Through
QCM-D, a complementary surface-based piezoelectric sensor, we confirmed
divergent aptamer conformational dynamics upon target binding.

To corroborate ensemble measurements from QCM-D with computational
analyses at the single molecule level, MD simulations were performed.
Correlations between the theoretical and experimental findings validated
the MD simulation as a potential layer of control for establishing
design rules for aptamer-based nanopore sensors. For example, visualization
of the aptamer–target interactions may provide insight into
how to optimize aptamer surface densities to minimize steric hindrance
or what size nanopores to employ based on the magnitude of structure
switching. We envision that integration of MD simulation within the
aptamer selection process could create an intermediate feedback loop
to generate aptamers endowed with optimal structure-switching capabilities,
which would accelerate the development of next-generation aptamer-modified
sensors. Further, values extracted from the simulations can be incorporated
into finite element models to understand the combined influence of
changes in the charge density and ion permeability of the aptamer
layer. Such investigations improve our understanding of complex interactions
occurring in confined nanoscale environments.

The central role
of aptamer conformational change within nanoscale
confinement as the driving mechanism for small-molecule target detection
endows the sensors with inherent selectivity. The structure-switching
response is target specific, resulting in minimal effects from nonspecific
molecules on the measured current response. Gaining insights into
the fundamental mechanisms underpinning aptamer-modified nanopore
biosensors expands the versatility of this technology for detecting
small molecules. Beyond the development of innovative nanotools that
bring us closer to unraveling the complexity of brain chemistry, our
findings will drive further innovations in biomimetic nanopore technologies.

## Experimental Section

## Materials

Sigma-Aldrich Chemie GmbH (Buchs, Switzerland)
was the main supplier for the chemicals used in this work unless otherwise
noted. All measurements utilized phosphate buffer saline (PBS) at
1× concentration (137 mM NaCl, 2.7 mM KCl, 10 mM Na2HPO4, 1.8 mM KH2PO4) and pH 7.4
(ThermoFisher Scientific AG, Reinach, Switzerland) or in human serum
(Sigma-Aldrich) as received. Deionized water (resistivity 18.2 MΩ
cm–1 at 25 °C produced by a Milli-Q system
Millipore, Billerica, MA) was used for the preparation of all solutions.
All aptamers were purchased and HPLC-purified by Microsynth AG (Balgach,
Switzerland). Aptamer stock solutions of 100 μM were aliquoted
and stored at −20 °C until use.

The following thiolated
single-stranded DNA sequences were used in this work. *Dopamine
aptamer*:{{cite key="ref6" doi="10.1021/acsami.8b02837" pmid="29851335" text="ref6"}} 5′/thiol/CGA
CGC CAG TTT GAA GGT TCG TTC GCA GGT GTG GAG TGA CGT CG/3′ with
molecular weight 13 871.8 g/mol and melting point of 73.7 °C. *Scrambled sequence*: 5′/thiol/AGT ACG TCG ATG CTC
GAT CAG TGG GCT AGG TGC GTA GCG GTC TG/3′ with molecular weight
13 871.8 g/mol and melting point of 71.4 °C. *Serotonin
aptamer*:{{cite key="ref6" doi="10.1021/acsami.8b02837" pmid="29851335" text="ref6"}} 5′/thiol/CGA
CTG GTA GGC AGA TAG GGG AAG CTG ATT CGA TGC GTG GGT CG/3′ with
molecular weight 13 969.8 g/mol and melting point of 74 °C.
The melting temperatures were provided by Microsynth who supplied
the DNA sequences.

Dopamine solutions were prepared by mixing
dopamine hydrochloride
in PBS or in human serum with 10 wt % l-ascorbic acid and
then serially diluted for the desired concentration. Ascorbic acid
was added to decelerate the oxidation of dopamine.{{cite key="ref61" doi="10.1039/C7PY00051K" text="ref61"}},{{cite key="ref62" doi="10.3727/096368908786516774" pmid="19044203" text="ref62"}}

## Nanopipette Fabrication and Characterization

Nanopipettes
were fabricated from quartz capillaries with filament (o.d. 1 mm,
inner diameter 0.5 mm, 10 cm length, World Precision Instruments QF100-50-10).
The capillaries were transformed into nanopipettes using a laser puller
(P2000, Sutter Instruments). For reproducible nanopipettes, the laser
puller was preheated for at least 1 h prior to use, and a pull was
activated without fastening a capillary prior to nanopipette fabrication.
To achieve ∼10 nm diameter orifices, the following parameters
were used: (line 1) heat 750, filament 4, velocity 40, delay 150,
and pull 80; (line 2) heat 700, filament 3, velocity 60, delay 135,
pull 180. We note that these parameters may vary from instrument to
instrument{{cite key="ref63" doi="10.1021/acsnano.2c08312" pmid="36279181" text="ref63"}},{{cite key="ref64" doi="10.1002/adma.202103067" pmid="34323323" text="ref64"}} and requires fine-tuning and
characterization with microscopy to confirm nanopore sizes.

## Aptamer Functionalization

DNA sequences were functionalized
on the inside of the quartz nanopipette using a previously reported
protocol.{{cite key="ref27" doi="10.1021/acs.analchem.0c05038" pmid="33596063" text="ref27"}} Briefly, vapor phase deposition
was conducted under vacuum at 40 °C for 1 h to assemble monolayers
of (3-aminopropyl)trimethoxysilane (APTMS) on the nanopipette
surfaces. Maintaining ambient humidity below 40% is crucial for monolayer
assembly, and silane clogging has been observed if this parameter
was disregarded. To increase the yield of functional sensors, silanized
nanopipettes were first characterized in 1× PBS to ensure proper
surface assembly prior to subsequent steps. Then, nanopipettes were
filled for 1 h with 1 mM solutions of 3-maleimidobenzoic acid *N*-hydroxysuccinimide ester (MBS) dissolved in a 1:9 (v/v)
mixture of dimethyl sulfoxide and PBS. Aptamer disulfide bonds were
reduced for 1 h at room temperature using a 50-fold excess of tris(2-carboxyethyl)phosphine
(TCEP) relative to DNA aptamer concentration. The DNA solution was
diluted to 5 μM in 1× PBS and cleaned to remove unreacted
TCEP and cleaved protective groups using Zeba spin desalting columns
(7K MWCO, 0.5 mL, ThermoFisher Scientific AG, Reinach, Switzerland).
The purified DNA solution was then heated up to 95 °C for 5 min
and then renatured by cooling to room temperature to ensure unhybridized
sequences in optimal conformations for surface assembly. The MBS solution
was removed from the nanopipettes, and the sensors were rinsed with
1× PBS. Then, the prepared aptamer solution was incubated for
a minimum of 2 h to ensure functionalization to the nanopipette surface.
Prior to storage or experimental use, the aptamer solution was removed
and the sensors were rinsed 3-fold with PBS. Nanopipettes were stored
filled with Milli-Q water to reduce etching of the quartz{{cite key="ref65" doi="10.1016/j.isci.2022.104191" pmid="35479403" text="ref65"}} and were stored at 4 °C in high humidity
environments to prevent solution evaporation, which may lead to nanoscale
tip breakage upon salt crystal formation. Filling and emptying of
the nanopipettes were enabled by MicroFil syringe tips (World Precision
Instruments, Sarasota, FL).

## Sensing Measurements via Aptamer-Modified Nanopipettes

Current measurement was enabled by two Ag/AgCl quasi-reference counter
electrodes fabricated in house. One electrode was positioned inside
the nanopipette and another in the bulk solution. The current was
measured via a custom-built high gain current amplifier, and the data
were recorded using a custom written LabVIEW interface (2017, National
Instruments), based on WEC-SPM package provided by Warwick Electrochemistry
and Interfaces Group. Data were collected using an FPGA card PCIe-7852R
(National Instruments). The current magnitudes and potentials reported
in the paper are denoted with respect to the electrode in the bulk
solution. Cyclic voltammograms were acquired by sweeping voltage at
0.2 V s–1 voltage sweep rate.

## Quartz Crystal Microbalance with Dissipation Monitoring (QCM-D)

The QSense E4 (Biolin Scientific) was used for QCM-D measurements,
and thiolated aptamers were assembled on QSense gold chips (QSX 301).
The chips underwent a rigorous cleaning procedure consisting of 2
min sonication cycles in the following solutions chronologically:
2-propanol, acetone, and Milli-Q water. The chips were dried using
pressurized nitrogen and then ozone-cleaned for 30 min. The QCM-D
chip was then sandwiched between two electrodes that apply a voltage
to excite the piezoelectric material at its resonance frequency. A
winding channel at the flow cell inlet ensures a stable liquid temperature
of 24 °C upon contact with the chip surface. The signal from
the third harmonic is shown in all graphs. Further details of the
measurement protocols and mathematical calculations for extracting
the change in monolayer height from the Δ*F* are
available in the Supporting Information.

## Molecular Dynamics Simulations of Aptamer Structures

The single-stranded dopamine and serotonin DNA aptamers were first
modeled with the MacroMoleculeBuilder command line tool v2.17.{{cite key="ref66" doi="10.1109/TCBB.2010.104" pmid="21778523" text="ref66"}} The final state of these resulting structures
was used as a starting point for the MD simulations. The simulation
of the dopamine and serotonin aptamers and their interactions with
their respective targets was performed in Gromacs using the AMBER99SB-ildn
force field. The aptamers were placed in the center of a water box
with suitable dimensions according to the size of the different aptamers.
Then, the respective analyte, dopamine or serotonin, was inserted
into the box with a 1 Å distance between the box surface and
the aptamer. Afterward, ions and water molecules represented using
the transferable intermolecular potential with 3 points (TIP3P) model
were inserted into the box.

AmberTools in Gromacs was used to
generate the analyte topology files. By application of the steepest
descent algorithm and considering periodic boundary conditions (PBC)
in all directions, energy minimization was performed. The systems
were equilibrated in *NVT* (constant number (*N*), volume (*V*), and temperature (*T*), respectively) and *NPT* (constant number
(*N*), pressure (*P*), and temperature
(*T*), respectively) and assembled with a time step
of 2 fs for 100 ps. Finally, the simulation was performed at room
temperature and pressure, 294 K and 1.01 atm, for 200 ns. The MD simulations
were performed using high performance computing (CINECA). Gromacs
tools were used to analyze the trajectories of conformational change
(e.g., radius of gyration, RMSD) of the MD simulation. Further details
of the RMSD calculations and intermolecular interactions between the
aptamer and analyte can be found in the Supporting Information.

## Finite Element Method Simulations

Rectifying behavior
of the ionic current through nanopipettes was modeled using the finite
element method software package Comsol Multiphysics (version 6.0)
with Transport of Diluted Species and Electrostatics modules. Further
details of the model geometry, equation formulation, mesh, etc. are
available in the Supporting Information.

## Statistics

All statistics were carried out using GraphPad
Prism 9 (GraphPad Software Inc., San Diego). Data are reported as
mean values ± standard errors of the mean values with probabilities *P* < 0.05 considered statistically significant. Comparative
data were evaluated by one-way analysis of variance followed by Tukey’s
multiple group comparisons.

## Acknowledgments

The authors thank Prof. Janos Vörös
for helpful
discussions. A.S. and N.N. thank ETH Zürich for Research Grant
ETH-13 21-2, and A.D. and D.G. thank the European Union under the
Horizon 2020 Program, FET-Open: DNA-FAIRYLIGHTS, Grant Agreement 964995.
A.D. also thanks Walter Rocchia for the access to the computation
facility. D.M. acknowledges the financial support from the European
Research Council (ERC) under the European Union’s Horizon 2020
research and innovation program (Grant Agreement 948238).

## Supporting Information Available

The Supporting Information
is available free of charge at https://pubs.acs.org/doi/10.1021/acsnano.3c05377.

nm nanopipette characterization (Figure S1); rectification
coefficient during sensing (Figure S2); quartz crystal microbalance
with dissipation monitoring: protocol, reproducibility, and calculation
of monolayer height (Figure S3); root-mean square deviation of molecular
dynamic simulations (Figure S4); intermolecular interactions of aptamer
binding pocket (Figure S5); finite element modeling of nanopipette
sensors (Figures S6–S11, Table 1) (PDF)

## Author Contributions

∥ Annina Stuber and Ali Douaki contributed equally to this work.

This manuscript has been previously
submitted to a preprint server: Annina Stuber, Ali Douaki, Julian Hengsteler, Denis Buckingham, Dmitry
Momotenko, Denis Garoli, Nako Nakatsuka. 2023, BioRxiv. https://www.biorxiv.org/content/10.1101/2023.03.10.532011v1 (August 31, 2023).

The
authors declare no
competing financial interest.

## Supplementary Material

nn3c05377_si_001.pdf

## References

Ni S.; Zhuo Z.; Pan Y.; Yu Y.; Li F.; Liu J.; Wang L.; Wu X.; Li D.; Wan Y.; et al. Recent Progress in Aptamer Discoveries and Modifications for Therapeutic
pplications. ACS Appl. Mater. Interfaces
2021, 13, 9500–9519. 10.1021/acsami.0c05750.Yu H.; Alkhamis O.; Canoura J.; Liu Y.; Xiao Y.
Advances and
Challenges in Small-Molecule DNA Aptamer Isolation, Characterization,
and Sensor Development. Angew. Chem.
2021, 133, 16938–16961. 10.1002/ange.202008663.Wang Z.-J.; Chen E.-N.; Yang G.; Zhao X.-Y.; Qu F.
Research Advances
of Aptamers Selection for Small Molecule Targets. Chin. J. Anal. Chem.
2020, 48, 573–582. 10.1016/S1872-2040(20)60013-5.Ruscito A.; DeRosa M. C.
Small-Molecule Binding Aptamers:
Selection Strategies,
Characterization, and Applications. Front. Chem.
2016, 4, 1–14. 10.3389/fchem.2016.00014.McKeague M.; DeRosa M. C.
Challenges and Opportunities
for Small Molecule Aptamer
Development. J. Nucleic Acids
2012, 2012, 1–20. 10.1155/2012/748913.Nakatsuka N.; Cao H. H.; Deshayes S.; Melkonian A. L.; Kasko A. M.; Weiss P. S.; Andrews A. M.
Aptamer
Recognition
of Multiplexed Small-Molecule-Functionalized Substrates. ACS Appl. Mater. Interfaces
2018, 10, 23490–23500. 10.1021/acsami.8b02837.Iqbal S. M.; Akin D.; Bashir R.
Solid-State
Nanopore Channels with
DNA Selectivity. Nat. Nanotechnol.
2007, 2, 243–248. 10.1038/nnano.2007.78.Ding S.; Gao C.; Gu L.-Q.
Capturing
Single Molecules of Immunoglobulin and Ricin
with an Aptamer-Encoded Glass Nanopore. Anal.
Chem.
2009, 81, 6649–6655. 10.1021/ac9006705.Cai S.; Sze J. Y.; Ivanov A. P.; Edel J. B.
Small Molecule Electro-Optical
Binding Assay Using Nanopores. Nat. Commun.
2019, 10, 1797. 10.1038/s41467-019-09476-4.Waugh M.; Briggs K.; Gunn D.; Gibeault M.; King S.; Ingram Q.; Jimenez A. M.; Berryman S.; Lomovtsev D.; Andrzejewski L.; et al. Solid-State Nanopore Fabrication by Automated
Controlled Breakdown. Nat. Protoc.
2020, 15, 122–143. 10.1038/s41596-019-0255-2.Fried J. P.; Swett J. L.; Nadappuram B. P.; Mol J. A.; Edel J. B.; Ivanov A. P.; Yates J. R.
In Situ
Solid-State Nanopore Fabrication. Chem. Soc.
Rev.
2021, 50, 4974–4992. 10.1039/D0CS00924E.Xue L.; Yamazaki H.; Ren R.; Wanunu M.; Ivanov A. P.; Edel J. B.
Solid-State Nanopore
Sensors. Nat. Rev. Mater.
2020, 5, 931–951. 10.1038/s41578-020-0229-6.Storm A.; Chen J.; Ling X.; Zandbergen H.; Dekker C.
Fabrication of Solid-State Nanopores
with Single-Nanometre
Precision. Nat. Mater.
2003, 2, 537–540. 10.1038/nmat941.Shao Y.; Mirkin M. V.; Fish G.; Kokotov S.; Palanker D.; Lewis A.
Nanometer-Sized Electrochemical
ensors. Anal.
Chem.
1997, 69, 1627–1634. 10.1021/ac960887a.Hengsteler J.; Mandal B.; van Nisselroy C.; Lau G. P.; Schlotter T.; Zambelli T.; Momotenko D.
Bringing Electrochemical Three-Dimensional
Printing to the Nanoscale. Nano Lett.
2021, 21, 9093–9101. 10.1021/acs.nanolett.1c02847.Wu G.; et al. Implantable Aptamer-Graphene
Microtransistors for Real-Time Monitoring
of Neurochemical Release in Vivo. Nano Lett.
2022, 22, 3668–3677. 10.1021/acs.nanolett.2c00289.Zhao C.; Cheung K. M.; Huang I.-W.; Yang H.; Nakatsuka N.; Liu W.; Cao Y.; Man T.; Weiss P. S.; Monbouquette H. G.; Andrews A. M.
Implantable Aptamer-Field
Effect Transistor Neuroprobes
for In Vivo Neurotransmitter Monitoring. Sci.
Adv.
2021, 7, 1-10. 10.1126/sciadv.abj7422.Wu Z.; Lin D.; Li Y.
Pushing the
Frontiers: Tools for Monitoring Neurotransmitters
and Neuromodulators. Nat. Rev. Neurosci
2022, 23, 257–274. 10.1038/s41583-022-00577-6.Cao Q.; Shin M.; Lavrik N. V.; Venton B. J.
3D-Printed Carbon
Nanoelectrodes for In Vivo Neurotransmitter Sensing. Nano Lett.
2020, 20, 6831–6836. 10.1021/acs.nanolett.0c02844.Roberts J. G.; Mitchell E. C.; Dunaway L. E.; McCarty G. S.; Sombers L. A.
Carbon-Fiber
Nanoelectrodes for Real-Time Discrimination of Vesicle Cargo in the
Native Cellular Environment. ACS Nano
2020, 14, 2917–2926. 10.1021/acsnano.9b07318.Seaton B. T.; Hill D. F.; Cowen S. L.; Heien M. L.
Mitigating the Effects
of Electrode Biofouling-Induced Impedance for Improved Long-Term Electrochemical
Measurements In Vivo. Anal. Chem.
2020, 92, 6334–6340. 10.1021/acs.analchem.9b05194.Yang K.-A.; Chun H.; Zhang Y.; Pecic S.; Nakatsuka N.; Andrews A. M.; Worgall T. S.; Stojanovic M. N.
High-Affinity
Nucleic-Acid-Based Receptors for Steroids. ACS
Chem. Biol.
2017, 12, 3103–3112. 10.1021/acschembio.7b00634.Sanford A. A.; Rangel A. E.; Feagin T. A.; Lowery R. G.; Argueta-Gonzalez H. S.; Heemstra J. M.
RE-SELEX: Restriction Enzyme-Based Evolution of Structure-Switching
Aptamer Biosensors. Chem. Sci.
2021, 12, 11692–11702. 10.1039/D1SC02715H.Feagin T. A.; Maganzini N.; Soh H. T.
Strategies for Creating Structure-Switching
Aptamers. ACS Sens.
2018, 3, 1611–1615. 10.1021/acssensors.8b00516.Abelow A. E.; Schepelina O.; White R. J.; Vallée-Bélisle A.; Plaxco K. W.; Zharov I.
Biomimetic Glass Nanopores Employing
Aptamer Gates Responsive to a Small Molecule. Chem. Commun.
2010, 46, 7984–7986. 10.1039/c0cc02649b.Cai S.-L.; Zheng Y.-B.; Cao S.-H.; Cai X.-H.; Li Y.-Q.
A Conformation
and Charge Co-Modulated Ultrasensitive Biomimetic Ion Channel. Chem. Commun.
2016, 52, 12450–12453. 10.1039/C6CC04899D.Nakatsuka N.; Faillétaz A.; Eggemann D.; Forró C.; Vörös J.; Momotenko D.
Aptamer Conformational Change Enables
Serotonin Biosensing with Nanopipettes. Anal.
Chem.
2021, 93, 4033–4041. 10.1021/acs.analchem.0c05038.Douaki A.; Garoli D.; Inam A. S.; Costa Angeli M. A.; Cantarella G.; Rocchia W.; Wang J.; Petti L. P.; Lugli P.
Smart Approach for the Design of Highly Selective Aptamer-Based Biosensors. Biosensors
2022, 12, 574. 10.3390/bios12080574.Xie Y.-c.; Eriksson L. A.; Zhang R.-b
Molecular
Dynamics Study of the
Recognition of ATP by Nucleic Acid Aptamers. Nucleic Acids Res.
2020, 48, 6471–6480. 10.1093/nar/gkaa428.Xiao J.; Salsbury F. R.
Molecular Dynamics Simulations of Aptamer-Binding Reveal
Generalized Allostery in Thrombin. J. Biomol.
Struct. Dyn.
2017, 35, 3354–3369. 10.1080/07391102.2016.1254682.Yan S.; Peck J. M.; Ilgu M.; Nilsen-Hamilton M.; Lamm M. H.
Sampling Performance
of Multiple Independent Molecular
Dynamics Simulations of an RNA Aptamer. ACS
Omega
2020, 5, 20187–20201. 10.1021/acsomega.0c01867.Torabi R.; Bagherzadeh K.; Ghourchian H.; Amanlou M.
An Investigation on
the Interaction Modes of a Single-Strand DNA Aptamer and RBP4 Protein:
a Molecular Dynamic Simulations Approach. Org.
Biomol. Chem.
2016, 14, 8141–8153. 10.1039/C6OB01094F.Wei C.; Bard A. J.; Feldberg S. W.
Current
Rectification at Quartz Nanopipet
Electrodes. Anal. Chem.
1997, 69, 4627–4633. 10.1021/ac970551g.Kubeil C.; Bund A.
The Role of Nanopore
Geometry for the Rectification of Ionic Currents. J. Phys. Chem. C
2011, 115, 7866–7873. 10.1021/jp111377h.Siwy Z.
Ion-Current
Rectification in Nanopores and Nanotubes with Broken Symmetry. Adv. Funct. Mater.
2006, 16, 735–746. 10.1002/adfm.200500471.Powell M. R.; Cleary L.; Davenport M.; Shea K. J.; Siwy Z. S.
Electric-Field-Induced
Wetting and Dewetting in Single Hydrophobic Nanopores. Nat. Nanotechnol.
2011, 6, 798–802. 10.1038/nnano.2011.189.Nakatsuka N.; Yang K.-A.; Abendroth J. M.; Cheung K. M.; Xu X.; Yang H.; Zhao C.; Zhu B.; Rim Y. S.; Yang Y.; Weiss P. S.; Stojanović M. N.; Andrews A. M.
Aptamer–Field-Effect Transistors Overcome Debye
Length Limitations for Small-Molecule Sensing. Science
2018, 362, 319–324. 10.1126/science.aao6750.Freedman K. J.; Otto L. M.; Ivanov A. P.; Barik A.; Oh S.-H.; Edel J. B.
Nanopore Sensing at Ultra-Low Concentrations Using
Single-Molecule Dielectrophoretic Trapping. Nat. Commun.
2016, 7, 10217. 10.1038/ncomms10217.Chau C. C.; Radford S. E.; Hewitt E. W.; Actis P.
Macromolecular Crowding
Enhances the Detection of DNA and Proteins by a Solid-State Nanopore. Nano Lett.
2020, 20, 5553–5561. 10.1021/acs.nanolett.0c02246.Chau C.; Marcuccio F.; Soulias D.; Edwards M. A.; Tuplin A.; Radford S. E.; Hewitt E.; Actis P.
Probing RNA
Conformations
Using a Polymer–Electrolyte Solid-State Nanopore. ACS Nano
2022, 16, 20075. 10.1021/acsnano.2c08312.Piggott M. A.; Marshall E. F.; Thomas N.; Lloyd S.; Court J. A.; Jaros E.; Burn D.; Johnson M.; Perry R. H.; McKeith I. G.; Ballard C.; Perry E. K.
Striatal Dopaminergic
Markers in Dementia with Lewy Bodies, Alzheimer’s and Parkinson’s
Diseases: Rostrocaudal Distribution. Brain
1999, 122, 1449–1468. 10.1093/brain/122.8.1449.Frutiger A.; Tanno A.; Hwu S.; Tiefenauer R. F.; Vörös J.; Nakatsuka N.
Nonspecific
Binding—Fundamental
Concepts and Consequences for Biosensing Applications. Chem. Rev.
2021, 121, 8095–8160. 10.1021/acs.chemrev.1c00044.Liu X.; Liu J.
Biosensors and Sensors for Dopamine Detection. View
2021, 2, 20200102. 10.1002/VIW.20200102.Parsons L.; Justice J. Jr
Extracellular Concentration and In
Vivo Recovery of Dopamine in the Nucleus Accumbens Using Microdialysis. J. Neurochem.
1992, 58, 212–218. 10.1111/j.1471-4159.1992.tb09298.x.Venton B. J.; Seipel A. T.; Phillips P. E.; Wetsel W. C.; Gitler D.; Greengard P.; Augustine G. J.; Wightman R. M.
Cocaine Increases
Dopamine Release by Mobilization of a Synapsin-Dependent Reserve Pool. J. Neurosci.
2006, 26, 3206–3209. 10.1523/JNEUROSCI.4901-04.2006.Vreeland R. F.; Atcherley C. W.; Russell W. S.; Xie J. Y.; Lu D.; Laude N. D.; Porreca F.; Heien M. L.
Biocompatible PEDOT:
Nafion Composite Electrode Coatings for Selective Detection of Neurotransmitters
In ivo. Anal. Chem.
2015, 87, 2600–2607. 10.1021/ac502165f.Wishart D. S.; Guo A.; Oler E.; Wang F.; Anjum A.; Peters H.; Dizon R.; Sayeeda Z.; Tian S.; Lee B. L.; et al. HMDB
5.0: The Human Metabolome Database for 2022. Nucleic Acids Res.
2022, 50, D622–D631. 10.1093/nar/gkab1062.Peaston R. T.; Weinkove C.
Measurement of Catecholamines and their Metabolites. Ann. Clin Biochem
2004, 41, 17–38. 10.1258/000456304322664663.Hashizume K.; Yamatodani A.; Ogihara T.
Free and Total Dopamine
in Human
Plasma: Effects of Posture, Age and some Pathophysiological Conditions. Hypertens. Res.
1995, 18, S205–S207. 10.1291/hypres.18.SupplementI_S205.Porchetta A.; Vallée-Bélisle A.; Plaxco K. W.; Ricci F.
Using Distal-Site
Mutations and Allosteric Inhibition to Tune, Extend, and Narrow the
Useful Dynamic Range of Aptamer-Based Sensors. J. Am. Chem. Soc.
2012, 134, 20601–20604. 10.1021/ja310585e.Wilson B. D.; Hariri A. A.; Thompson I. A.; Eisenstein M.; Soh H. T.
Independent Control of the Thermodynamic and Kinetic
Properties of Aptamer Switches. Nat. Commun.
2019, 10, 5079. 10.1038/s41467-019-13137-x.Tan Z.; Feagin T. A.; Heemstra J. M.
Temporal
Control of Aptamer Biosensors
Using Covalent Self-Caging to Shift Equilibrium. J. Am. Chem. Soc.
2016, 138, 6328–6331. 10.1021/jacs.6b00934.Nakatsuka N.; Heard K. J.; Faillétaz A.; Momotenko D.; Vörös J.; Gage F. H.; Vadodaria K. C.
Sensing
Serotonin Secreted from Human Serotonergic Neurons Using Aptamer-Modified
Nanopipettes. Mol. Psychiatry
2021, 26, 2753–2763. 10.1038/s41380-021-01066-5.Wang Y.; Wang D.; Mirkin M. V.
Resistive-Pulse
and Rectification
Sensing with Glass and Carbon Nanopipettes. Proc. Math. Phys. Eng. Sci.
2017, 473, 20160931. 10.1098/rspa.2016.0931.Osypova A.; Thakar D.; Dejeu J.; Bonnet H.; Van der
Heyden A.; Dubacheva G. V.; Richter R. P.; Defrancq E.; Spinelli N.; Coche-Guérente L.; Labbé P.
Sensor Based
on Aptamer Folding to Detect Low-Molecular Weight Analytes. Anal. Chem.
2015, 87, 7566–7574. 10.1021/acs.analchem.5b01736.Sauerbrey G.
Verwendung
von Schwingquarzen zur Wägung dünner Schichten und zur
Mikrowägung. Z. Physik
1959, 155, 206–222. 10.1007/BF01337937.Vogt B. D.; Soles C. L.; Lee H.-J.; Lin E. K.; Wu W.-l.
Moisture
Absorption and Absorption Kinetics in Polyelectrolyte Films: Influence
of Film Thickness. Langmuir
2004, 20, 1453–1458. 10.1021/la035239i.Kesselheim S.; Müller W.; Holm C.
Origin of Current Blockades in Nanopore
Translocation Experiments. Phys. Rev. Lett.
2014, 112, 018101. 10.1103/PhysRevLett.112.018101.Poggioli A. R.; Siria A.; Bocquet L.
Beyond the
Tradeoff: Dynamic Selectivity
in Ionic Transport and Current Rectification. J. Phys. Chem. B
2019, 123, 1171–1185. 10.1021/acs.jpcb.8b11202.Wang V.; Ermann N.; Keyser U. F.
Current Enhancement
in Solid-State
Nanopores Depends on Three-Dimensional DNA Structure. Nano Lett.
2019, 19, 5661–5666. 10.1021/acs.nanolett.9b02219.Du X.; Li L.; Behboodi-Sadabad F.; Welle A.; Li J.; Heissler S.; Zhang H.; Plumeré N.; Levkin P. A.
Bio-Inspired Strategy for Controlled Dopamine Polymerization
in Basic Solutions. Polym. Chem.
2017, 8, 2145–2151. 10.1039/C7PY00051K.Bagga V.; Dunnett S. B.; Fricker-Gates R. A.
Ascorbic
Acid Increases the Number
of Dopamine Neurons In Vitro and in Transplants to the 6-OHDA-Lesioned
Rat Brain. Cell Transplant
2008, 17, 763–773. 10.3727/096368908786516774.Chau C.; Marcuccio F.; Soulias D.; Edwards M. A.; Tuplin A.; Radford S. E.; Hewitt E.; Actis P.
Probing RNA Conformations
Using a Polymer–Electrolyte Solid-State Nanopore. ACS Nano
2022, 16, 20075. 10.1021/acsnano.2c08312.Ren R.; Sun M.; Goel P.; Cai S.; Kotov N. A.; Kuang H.; Xu C.; Ivanov A. P.; Edel J. B.
Single-Molecule Binding Assay Using
Nanopores and Dimeric NP Conjugates. Adv. Mater.
2021, 33, 2103067. 10.1002/adma.202103067.Alawami M. F.; Bošković F.; Zhu J.; Chen K.; Sandler S. E.; Keyser U. F.
Lifetime of Glass
Nanopores in a
PDMS Chip for Single-Molecule Sensing. iScience
2022, 25, 104191. 10.1016/j.isci.2022.104191.Flores S. C.; Sherman M.; Bruns C. M.; Eastman P.; Altman R. B.
Fast Flexible
Modeling of RNA Structure Using Internal Coordinates. IEEE/ACM Trans. Comput. Biol. Bioinform.
2011, 8, 1247–1257. 10.1109/TCBB.2010.104.

## Associated Data

## Supplementary Materials

nn3c05377_si_001.pdf

## Bibliography

- {{cite key="ref1" doi="10.1021/acsami.0c05750" pmid="32603135" text="ref1"}}  (2021). Ni S.; Zhuo Z.; Pan Y.; Yu Y.; Li F.; Liu J.; Wang L.; Wu X.; Li D.; Wan Y.; et al. Recent Progress in Aptamer Discoveries and Modifications for Therapeutic
pplications. ACS Appl. Mater. Interfaces
2021, 13, 9500–9519. 10.1021/acsami.0c0575
- {{cite key="ref2" doi="10.1002/ange.202008663" pmid="33559947" text="ref2"}}  (2021). Yu H.; Alkhamis O.; Canoura J.; Liu Y.; Xiao Y.
Advances and
Challenges in Small-Molecule DNA Aptamer Isolation, Characterization,
and Sensor Development. Angew. Chem.
2021, 133, 16938–16961. 10.1002/ange.202008663.
- {{cite key="ref3" doi="10.1016/S1872-2040(20)60013-5" text="ref3"}}  (2020). Wang Z.-J.; Chen E.-N.; Yang G.; Zhao X.-Y.; Qu F.
Research Advances
of Aptamers Selection for Small Molecule Targets. Chin. J. Anal. Chem.
2020, 48, 573–582. 10.1016/S1872-2040(20)60013-5.
- {{cite key="ref4" doi="10.3389/fchem.2016.00014" pmid="27242994" text="ref4"}}  (2016). Ruscito A.; DeRosa M. C.
Small-Molecule Binding Aptamers:
Selection Strategies,
Characterization, and Applications. Front. Chem.
2016, 4, 1–14. 10.3389/fchem.2016.00014.
- {{cite key="ref5" doi="10.1155/2012/748913" pmid="23150810" text="ref5"}}  (2012). McKeague M.; DeRosa M. C.
Challenges and Opportunities
for Small Molecule Aptamer
Development. J. Nucleic Acids
2012, 2012, 1–20. 10.1155/2012/748913.
- {{cite key="ref6" doi="10.1021/acsami.8b02837" pmid="29851335" text="ref6"}}  (2018). Nakatsuka N.; Cao H. H.; Deshayes S.; Melkonian A. L.; Kasko A. M.; Weiss P. S.; Andrews A. M.
Aptamer
Recognition
of Multiplexed Small-Molecule-Functionalized Substrates. ACS Appl. Mater. Interfaces
2018, 10, 23490–23500. 10.1021/acsami.8b
- {{cite key="ref7" doi="10.1038/nnano.2007.78" pmid="18654270" text="ref7"}}  (2007). Iqbal S. M.; Akin D.; Bashir R.
Solid-State
Nanopore Channels with
DNA Selectivity. Nat. Nanotechnol.
2007, 2, 243–248. 10.1038/nnano.2007.78.
- {{cite key="ref8" doi="10.1021/ac9006705" pmid="19627120" text="ref8"}}  (2009). Ding S.; Gao C.; Gu L.-Q.
Capturing
Single Molecules of Immunoglobulin and Ricin
with an Aptamer-Encoded Glass Nanopore. Anal.
Chem.
2009, 81, 6649–6655. 10.1021/ac9006705.
- {{cite key="ref9" doi="10.1038/s41467-019-09476-4" pmid="30996223" text="ref9"}}  (2019). Cai S.; Sze J. Y.; Ivanov A. P.; Edel J. B.
Small Molecule Electro-Optical
Binding Assay Using Nanopores. Nat. Commun.
2019, 10, 1797. 10.1038/s41467-019-09476-4.
- {{cite key="ref10" doi="10.1038/s41596-019-0255-2" pmid="31836867" text="ref10"}}  (2020). Waugh M.; Briggs K.; Gunn D.; Gibeault M.; King S.; Ingram Q.; Jimenez A. M.; Berryman S.; Lomovtsev D.; Andrzejewski L.; et al. Solid-State Nanopore Fabrication by Automated
Controlled Breakdown. Nat. Protoc.
2020, 15, 122–143. 10.1038/s41
- {{cite key="ref11" doi="10.1039/D0CS00924E" pmid="33623941" text="ref11"}}  (2021). Fried J. P.; Swett J. L.; Nadappuram B. P.; Mol J. A.; Edel J. B.; Ivanov A. P.; Yates J. R.
In Situ
Solid-State Nanopore Fabrication. Chem. Soc.
Rev.
2021, 50, 4974–4992. 10.1039/D0CS00924E.
- {{cite key="ref12" doi="10.1038/s41578-020-0229-6" text="ref12"}}  (2020). Xue L.; Yamazaki H.; Ren R.; Wanunu M.; Ivanov A. P.; Edel J. B.
Solid-State Nanopore
Sensors. Nat. Rev. Mater.
2020, 5, 931–951. 10.1038/s41578-020-0229-6.
- {{cite key="ref13" doi="10.1038/nmat941" pmid="12858166" text="ref13"}}  (2003). Storm A.; Chen J.; Ling X.; Zandbergen H.; Dekker C.
Fabrication of Solid-State Nanopores
with Single-Nanometre
Precision. Nat. Mater.
2003, 2, 537–540. 10.1038/nmat941.
- {{cite key="ref14" doi="10.1021/ac960887a" text="ref14"}}  (1997). Shao Y.; Mirkin M. V.; Fish G.; Kokotov S.; Palanker D.; Lewis A.
Nanometer-Sized Electrochemical
ensors. Anal.
Chem.
1997, 69, 1627–1634. 10.1021/ac960887a.
- {{cite key="ref15" doi="10.1021/acs.nanolett.1c02847" pmid="34699726" text="ref15"}}  (2021). Hengsteler J.; Mandal B.; van Nisselroy C.; Lau G. P.; Schlotter T.; Zambelli T.; Momotenko D.
Bringing Electrochemical Three-Dimensional
Printing to the Nanoscale. Nano Lett.
2021, 21, 9093–9101. 10.1021/acs.nanolett.1c02847.
- {{cite key="ref16" doi="10.1021/acs.nanolett.2c00289" pmid="35439419" text="ref16"}}  (2022). Wu G.; et al. Implantable Aptamer-Graphene
Microtransistors for Real-Time Monitoring
of Neurochemical Release in Vivo. Nano Lett.
2022, 22, 3668–3677. 10.1021/acs.nanolett.2c00289.
- {{cite key="ref17" doi="10.1126/sciadv.abj7422" pmid="34818033" text="ref17"}}  (2021). Zhao C.; Cheung K. M.; Huang I.-W.; Yang H.; Nakatsuka N.; Liu W.; Cao Y.; Man T.; Weiss P. S.; Monbouquette H. G.; Andrews A. M.
Implantable Aptamer-Field
Effect Transistor Neuroprobes
for In Vivo Neurotransmitter Monitoring. Sci.
Adv.
202
- {{cite key="ref18" doi="10.1038/s41583-022-00577-6" pmid="35361961" text="ref18"}}  (2022). Wu Z.; Lin D.; Li Y.
Pushing the
Frontiers: Tools for Monitoring Neurotransmitters
and Neuromodulators. Nat. Rev. Neurosci
2022, 23, 257–274. 10.1038/s41583-022-00577-6.
- {{cite key="ref19" doi="10.1021/acs.nanolett.0c02844" pmid="32813535" text="ref19"}}  (2020). Cao Q.; Shin M.; Lavrik N. V.; Venton B. J.
3D-Printed Carbon
Nanoelectrodes for In Vivo Neurotransmitter Sensing. Nano Lett.
2020, 20, 6831–6836. 10.1021/acs.nanolett.0c02844.
- {{cite key="ref20" doi="10.1021/acsnano.9b07318" pmid="32058693" text="ref20"}}  (2020). Roberts J. G.; Mitchell E. C.; Dunaway L. E.; McCarty G. S.; Sombers L. A.
Carbon-Fiber
Nanoelectrodes for Real-Time Discrimination of Vesicle Cargo in the
Native Cellular Environment. ACS Nano
2020, 14, 2917–2926. 10.1021/acsnano.9b07318.
- {{cite key="ref21" doi="10.1021/acs.analchem.9b05194" pmid="32298105" text="ref21"}}  (2020). Seaton B. T.; Hill D. F.; Cowen S. L.; Heien M. L.
Mitigating the Effects
of Electrode Biofouling-Induced Impedance for Improved Long-Term Electrochemical
Measurements In Vivo. Anal. Chem.
2020, 92, 6334–6340. 10.1021/acs.analchem.9b05194.
- {{cite key="ref22" doi="10.1021/acschembio.7b00634" pmid="29083858" text="ref22"}}  (2017). Yang K.-A.; Chun H.; Zhang Y.; Pecic S.; Nakatsuka N.; Andrews A. M.; Worgall T. S.; Stojanovic M. N.
High-Affinity
Nucleic-Acid-Based Receptors for Steroids. ACS
Chem. Biol.
2017, 12, 3103–3112. 10.1021/acschembio.7b00634.
- {{cite key="ref23" doi="10.1039/D1SC02715H" pmid="34659704" text="ref23"}}  (2021). Sanford A. A.; Rangel A. E.; Feagin T. A.; Lowery R. G.; Argueta-Gonzalez H. S.; Heemstra J. M.
RE-SELEX: Restriction Enzyme-Based Evolution of Structure-Switching
Aptamer Biosensors. Chem. Sci.
2021, 12, 11692–11702. 10.1039/D1SC02715H.
- {{cite key="ref24" doi="10.1021/acssensors.8b00516" pmid="30156834" text="ref24"}}  (2018). Feagin T. A.; Maganzini N.; Soh H. T.
Strategies for Creating Structure-Switching
Aptamers. ACS Sens.
2018, 3, 1611–1615. 10.1021/acssensors.8b00516.
- {{cite key="ref25" doi="10.1039/c0cc02649b" pmid="20865192" text="ref25"}}  (2010). Abelow A. E.; Schepelina O.; White R. J.; Vallée-Bélisle A.; Plaxco K. W.; Zharov I.
Biomimetic Glass Nanopores Employing
Aptamer Gates Responsive to a Small Molecule. Chem. Commun.
2010, 46, 7984–7986. 10.1039/c0cc02649b.
- {{cite key="ref26" doi="10.1039/C6CC04899D" pmid="27709163" text="ref26"}}  (2016). Cai S.-L.; Zheng Y.-B.; Cao S.-H.; Cai X.-H.; Li Y.-Q.
A Conformation
and Charge Co-Modulated Ultrasensitive Biomimetic Ion Channel. Chem. Commun.
2016, 52, 12450–12453. 10.1039/C6CC04899D.
- {{cite key="ref27" doi="10.1021/acs.analchem.0c05038" pmid="33596063" text="ref27"}}  (2021). Nakatsuka N.; Faillétaz A.; Eggemann D.; Forró C.; Vörös J.; Momotenko D.
Aptamer Conformational Change Enables
Serotonin Biosensing with Nanopipettes. Anal.
Chem.
2021, 93, 4033–4041. 10.1021/acs.analchem.0c05038.
- {{cite key="ref28" doi="10.3390/bios12080574" pmid="36004970" text="ref28"}}  (2022). Douaki A.; Garoli D.; Inam A. S.; Costa Angeli M. A.; Cantarella G.; Rocchia W.; Wang J.; Petti L. P.; Lugli P.
Smart Approach for the Design of Highly Selective Aptamer-Based Biosensors. Biosensors
2022, 12, 574. 10.3390/bios12080574.
- {{cite key="ref29" doi="10.1093/nar/gkaa428" pmid="32442296" text="ref29"}}  (2020). Xie Y.-c.; Eriksson L. A.; Zhang R.-b
Molecular
Dynamics Study of the
Recognition of ATP by Nucleic Acid Aptamers. Nucleic Acids Res.
2020, 48, 6471–6480. 10.1093/nar/gkaa428.
- {{cite key="ref30" doi="10.1080/07391102.2016.1254682" pmid="27794633" text="ref30"}}  (2017). Xiao J.; Salsbury F. R.
Molecular Dynamics Simulations of Aptamer-Binding Reveal
Generalized Allostery in Thrombin. J. Biomol.
Struct. Dyn.
2017, 35, 3354–3369. 10.1080/07391102.2016.1254682.
- {{cite key="ref31" doi="10.1021/acsomega.0c01867" pmid="32832772" text="ref31"}}  (2020). Yan S.; Peck J. M.; Ilgu M.; Nilsen-Hamilton M.; Lamm M. H.
Sampling Performance
of Multiple Independent Molecular
Dynamics Simulations of an RNA Aptamer. ACS
Omega
2020, 5, 20187–20201. 10.1021/acsomega.0c01867.
- {{cite key="ref32" doi="10.1039/C6OB01094F" pmid="27511589" text="ref32"}}  (2016). Torabi R.; Bagherzadeh K.; Ghourchian H.; Amanlou M.
An Investigation on
the Interaction Modes of a Single-Strand DNA Aptamer and RBP4 Protein:
a Molecular Dynamic Simulations Approach. Org.
Biomol. Chem.
2016, 14, 8141–8153. 10.1039/C6OB01
- {{cite key="ref33" doi="10.1021/ac970551g" text="ref33"}}  (1997). Wei C.; Bard A. J.; Feldberg S. W.
Current
Rectification at Quartz Nanopipet
Electrodes. Anal. Chem.
1997, 69, 4627–4633. 10.1021/ac970551g.
- {{cite key="ref34" doi="10.1021/jp111377h" text="ref34"}}  (2011). Kubeil C.; Bund A.
The Role of Nanopore
Geometry for the Rectification of Ionic Currents. J. Phys. Chem. C
2011, 115, 7866–7873. 10.1021/jp111377h.
- {{cite key="ref35" doi="10.1002/adfm.200500471" text="ref35"}}  (2006). Siwy Z.
Ion-Current
Rectification in Nanopores and Nanotubes with Broken Symmetry. Adv. Funct. Mater.
2006, 16, 735–746. 10.1002/adfm.200500471.
- {{cite key="ref36" doi="10.1038/nnano.2011.189" pmid="22036811" text="ref36"}}  (2011). Powell M. R.; Cleary L.; Davenport M.; Shea K. J.; Siwy Z. S.
Electric-Field-Induced
Wetting and Dewetting in Single Hydrophobic Nanopores. Nat. Nanotechnol.
2011, 6, 798–802. 10.1038/nnano.2011.189.
- {{cite key="ref37" doi="10.1126/science.aao6750" pmid="30190311" text="ref37"}}  (2018). Nakatsuka N.; Yang K.-A.; Abendroth J. M.; Cheung K. M.; Xu X.; Yang H.; Zhao C.; Zhu B.; Rim Y. S.; Yang Y.; Weiss P. S.; Stojanović M. N.; Andrews A. M.
Aptamer–Field-Effect Transistors Overcome Debye
Length Limitations for Small-Molecule
- {{cite key="ref38" doi="10.1038/ncomms10217" pmid="26732171" text="ref38"}}  (2016). Freedman K. J.; Otto L. M.; Ivanov A. P.; Barik A.; Oh S.-H.; Edel J. B.
Nanopore Sensing at Ultra-Low Concentrations Using
Single-Molecule Dielectrophoretic Trapping. Nat. Commun.
2016, 7, 10217. 10.1038/ncomms10217.
- {{cite key="ref39" doi="10.1021/acs.nanolett.0c02246" pmid="32559088" text="ref39"}}  (2020). Chau C. C.; Radford S. E.; Hewitt E. W.; Actis P.
Macromolecular Crowding
Enhances the Detection of DNA and Proteins by a Solid-State Nanopore. Nano Lett.
2020, 20, 5553–5561. 10.1021/acs.nanolett.0c02246.
- {{cite key="ref40" doi="10.1021/acsnano.2c08312" pmid="36279181" text="ref40"}}  (2022). Chau C.; Marcuccio F.; Soulias D.; Edwards M. A.; Tuplin A.; Radford S. E.; Hewitt E.; Actis P.
Probing RNA
Conformations
Using a Polymer–Electrolyte Solid-State Nanopore. ACS Nano
2022, 16, 20075. 10.1021/acsnano.2c08312.
- {{cite key="ref41" doi="10.1093/brain/122.8.1449" pmid="10430831" text="ref41"}}  (1999). Piggott M. A.; Marshall E. F.; Thomas N.; Lloyd S.; Court J. A.; Jaros E.; Burn D.; Johnson M.; Perry R. H.; McKeith I. G.; Ballard C.; Perry E. K.
Striatal Dopaminergic
Markers in Dementia with Lewy Bodies, Alzheimer’s and Parkinson’s
Dise
- {{cite key="ref42" doi="10.1021/acs.chemrev.1c00044" pmid="34105942" text="ref42"}}  (2021). Frutiger A.; Tanno A.; Hwu S.; Tiefenauer R. F.; Vörös J.; Nakatsuka N.
Nonspecific
Binding—Fundamental
Concepts and Consequences for Biosensing Applications. Chem. Rev.
2021, 121, 8095–8160. 10.1021/acs.chemrev.1c00044.
- {{cite key="ref43" doi="10.1002/VIW.20200102" text="ref43"}}  (2021). Liu X.; Liu J.
Biosensors and Sensors for Dopamine Detection. View
2021, 2, 20200102. 10.1002/VIW.20200102.
- {{cite key="ref44" doi="10.1111/j.1471-4159.1992.tb09298.x" pmid="1727431" text="ref44"}}  (1992). Parsons L.; Justice J. Jr
Extracellular Concentration and In
Vivo Recovery of Dopamine in the Nucleus Accumbens Using Microdialysis. J. Neurochem.
1992, 58, 212–218. 10.1111/j.1471-4159.1992.tb09298.x.
- {{cite key="ref45" doi="10.1523/JNEUROSCI.4901-04.2006" pmid="16554471" text="ref45"}}  (2006). Venton B. J.; Seipel A. T.; Phillips P. E.; Wetsel W. C.; Gitler D.; Greengard P.; Augustine G. J.; Wightman R. M.
Cocaine Increases
Dopamine Release by Mobilization of a Synapsin-Dependent Reserve Pool. J. Neurosci.
2006, 26, 3206–3209. 10
- {{cite key="ref46" doi="10.1021/ac502165f" pmid="25692657" text="ref46"}}  (2015). Vreeland R. F.; Atcherley C. W.; Russell W. S.; Xie J. Y.; Lu D.; Laude N. D.; Porreca F.; Heien M. L.
Biocompatible PEDOT:
Nafion Composite Electrode Coatings for Selective Detection of Neurotransmitters
In ivo. Anal. Chem.
2015, 87, 2600–
- {{cite key="ref47" doi="10.1093/nar/gkab1062" pmid="34986597" text="ref47"}}  (2022). Wishart D. S.; Guo A.; Oler E.; Wang F.; Anjum A.; Peters H.; Dizon R.; Sayeeda Z.; Tian S.; Lee B. L.; et al. HMDB
5.0: The Human Metabolome Database for 2022. Nucleic Acids Res.
2022, 50, D622–D631. 10.1093/nar/gkab1062.
- {{cite key="ref48" doi="10.1258/000456304322664663" pmid="14713382" text="ref48"}}  (2004). Peaston R. T.; Weinkove C.
Measurement of Catecholamines and their Metabolites. Ann. Clin Biochem
2004, 41, 17–38. 10.1258/000456304322664663.
- {{cite key="ref49" doi="10.1291/hypres.18.SupplementI_S205" pmid="8529064" text="ref49"}}  (1995). Hashizume K.; Yamatodani A.; Ogihara T.
Free and Total Dopamine
in Human
Plasma: Effects of Posture, Age and some Pathophysiological Conditions. Hypertens. Res.
1995, 18, S205–S207. 10.1291/hypres.18.SupplementI_S205.
- {{cite key="ref50" doi="10.1021/ja310585e" pmid="23215257" text="ref50"}}  (2012). Porchetta A.; Vallée-Bélisle A.; Plaxco K. W.; Ricci F.
Using Distal-Site
Mutations and Allosteric Inhibition to Tune, Extend, and Narrow the
Useful Dynamic Range of Aptamer-Based Sensors. J. Am. Chem. Soc.
2012, 134, 20601–20604. 10.1021/j
- {{cite key="ref51" doi="10.1038/s41467-019-13137-x" pmid="31699984" text="ref51"}}  (2019). Wilson B. D.; Hariri A. A.; Thompson I. A.; Eisenstein M.; Soh H. T.
Independent Control of the Thermodynamic and Kinetic
Properties of Aptamer Switches. Nat. Commun.
2019, 10, 5079. 10.1038/s41467-019-13137-x.
- {{cite key="ref52" doi="10.1021/jacs.6b00934" pmid="27159220" text="ref52"}}  (2016). Tan Z.; Feagin T. A.; Heemstra J. M.
Temporal
Control of Aptamer Biosensors
Using Covalent Self-Caging to Shift Equilibrium. J. Am. Chem. Soc.
2016, 138, 6328–6331. 10.1021/jacs.6b00934.
- {{cite key="ref53" doi="10.1038/s41380-021-01066-5" pmid="33767349" text="ref53"}}  (2021). Nakatsuka N.; Heard K. J.; Faillétaz A.; Momotenko D.; Vörös J.; Gage F. H.; Vadodaria K. C.
Sensing
Serotonin Secreted from Human Serotonergic Neurons Using Aptamer-Modified
Nanopipettes. Mol. Psychiatry
2021, 26, 2753–2763. 10.1038/s41380
- {{cite key="ref54" doi="10.1098/rspa.2016.0931" pmid="28413354" text="ref54"}}  (2017). Wang Y.; Wang D.; Mirkin M. V.
Resistive-Pulse
and Rectification
Sensing with Glass and Carbon Nanopipettes. Proc. Math. Phys. Eng. Sci.
2017, 473, 20160931. 10.1098/rspa.2016.0931.
- {{cite key="ref55" doi="10.1021/acs.analchem.5b01736" pmid="26122480" text="ref55"}}  (2015). Osypova A.; Thakar D.; Dejeu J.; Bonnet H.; Van der
Heyden A.; Dubacheva G. V.; Richter R. P.; Defrancq E.; Spinelli N.; Coche-Guérente L.; Labbé P.
Sensor Based
on Aptamer Folding to Detect Low-Molecular Weight Analytes. Anal. Chem.
2015,
- {{cite key="ref56" doi="10.1007/BF01337937" text="ref56"}}  (1959). Sauerbrey G.
Verwendung
von Schwingquarzen zur Wägung dünner Schichten und zur
Mikrowägung. Z. Physik
1959, 155, 206–222. 10.1007/BF01337937.
- {{cite key="ref57" doi="10.1021/la035239i" pmid="15803734" text="ref57"}}  (2004). Vogt B. D.; Soles C. L.; Lee H.-J.; Lin E. K.; Wu W.-l.
Moisture
Absorption and Absorption Kinetics in Polyelectrolyte Films: Influence
of Film Thickness. Langmuir
2004, 20, 1453–1458. 10.1021/la035239i.
- {{cite key="ref58" doi="10.1103/PhysRevLett.112.018101" pmid="24483933" text="ref58"}}  (2014). Kesselheim S.; Müller W.; Holm C.
Origin of Current Blockades in Nanopore
Translocation Experiments. Phys. Rev. Lett.
2014, 112, 018101. 10.1103/PhysRevLett.112.018101.
- {{cite key="ref59" doi="10.1021/acs.jpcb.8b11202" pmid="30628453" text="ref59"}}  (2019). Poggioli A. R.; Siria A.; Bocquet L.
Beyond the
Tradeoff: Dynamic Selectivity
in Ionic Transport and Current Rectification. J. Phys. Chem. B
2019, 123, 1171–1185. 10.1021/acs.jpcb.8b11202.
- {{cite key="ref60" doi="10.1021/acs.nanolett.9b02219" pmid="31313927" text="ref60"}}  (2019). Wang V.; Ermann N.; Keyser U. F.
Current Enhancement
in Solid-State
Nanopores Depends on Three-Dimensional DNA Structure. Nano Lett.
2019, 19, 5661–5666. 10.1021/acs.nanolett.9b02219.
- {{cite key="ref61" doi="10.1039/C7PY00051K" text="ref61"}}  (2017). Du X.; Li L.; Behboodi-Sadabad F.; Welle A.; Li J.; Heissler S.; Zhang H.; Plumeré N.; Levkin P. A.
Bio-Inspired Strategy for Controlled Dopamine Polymerization
in Basic Solutions. Polym. Chem.
2017, 8, 2145–2151. 10.1039/C7PY00051K.
- {{cite key="ref62" doi="10.3727/096368908786516774" pmid="19044203" text="ref62"}}  (2008). Bagga V.; Dunnett S. B.; Fricker-Gates R. A.
Ascorbic
Acid Increases the Number
of Dopamine Neurons In Vitro and in Transplants to the 6-OHDA-Lesioned
Rat Brain. Cell Transplant
2008, 17, 763–773. 10.3727/096368908786516774.
- {{cite key="ref63" doi="10.1021/acsnano.2c08312" pmid="36279181" text="ref63"}}  (2022). Chau C.; Marcuccio F.; Soulias D.; Edwards M. A.; Tuplin A.; Radford S. E.; Hewitt E.; Actis P.
Probing RNA Conformations
Using a Polymer–Electrolyte Solid-State Nanopore. ACS Nano
2022, 16, 20075. 10.1021/acsnano.2c08312.
- {{cite key="ref64" doi="10.1002/adma.202103067" pmid="34323323" text="ref64"}}  (2021). Ren R.; Sun M.; Goel P.; Cai S.; Kotov N. A.; Kuang H.; Xu C.; Ivanov A. P.; Edel J. B.
Single-Molecule Binding Assay Using
Nanopores and Dimeric NP Conjugates. Adv. Mater.
2021, 33, 2103067. 10.1002/adma.202103067.
- {{cite key="ref65" doi="10.1016/j.isci.2022.104191" pmid="35479403" text="ref65"}}  (2022). Alawami M. F.; Bošković F.; Zhu J.; Chen K.; Sandler S. E.; Keyser U. F.
Lifetime of Glass
Nanopores in a
PDMS Chip for Single-Molecule Sensing. iScience
2022, 25, 104191. 10.1016/j.isci.2022.104191.
- {{cite key="ref66" doi="10.1109/TCBB.2010.104" pmid="21778523" text="ref66"}}  (2011). Flores S. C.; Sherman M.; Bruns C. M.; Eastman P.; Altman R. B.
Fast Flexible
Modeling of RNA Structure Using Internal Coordinates. IEEE/ACM Trans. Comput. Biol. Bioinform.
2011, 8, 1247–1257. 10.1109/TCBB.2010.104.
