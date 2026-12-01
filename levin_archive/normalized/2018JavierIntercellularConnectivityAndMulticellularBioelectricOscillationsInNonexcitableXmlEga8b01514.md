---
title: "\\"Intercellular Connectivity and Multicellular Bioelectric"
year: "2018"
doi: "10.1021/acsomega.8b01514"
source_format: "xml"
source_path: "levin_archive/papers/2018JavierIntercellularConnectivityAndMulticellularBioelectricOscillat.xml"
quality: "ok"
quality_reasons: ""
---

# \"Intercellular Connectivity and Multicellular Bioelectric
Oscillations in Nonexcitable Cells: A Biophysical Model

## Abstract

Bioelectricity
is emerging as a crucial mechanism for signal transmission
and processing from the single-cell level to multicellular domains.
We explore theoretically the oscillatory dynamics that result from
the coupling between the genetic and bioelectric descriptions of nonexcitable
cells in multicellular ensembles, connecting the genetic prepatterns
defined over the ensemble with the resulting spatio-temporal map of
cell potentials. These prepatterns assume the existence of a small
patch in the ensemble with locally low values of the genetic rate
constants that produce a specific ion channel protein whose conductance
promotes the cell-polarized state (inward-rectifying channel). In this way, the short-range interactions of the cells
within the patch favor the depolarized membrane potential state, whereas
the long-range interaction of the patch with the rest of the ensemble
promotes the polarized state. The coupling between the local and long-range
bioelectric signals allows a binary control of the patch membrane
potentials, and alternating cell polarization and depolarization states
can be maintained for optimal windows of the number of cells and the
intercellular connectivity in the patch. The oscillatory phenomena
emerge when the feedback between the single-cell bioelectric and genetic
dynamics is coupled at the multicellular level. In this way, the intercellular
connectivity acts as a regulatory mechanism for the bioelectrical
oscillations. The simulation results are qualitatively discussed in
the context of recent experimental studies.

## Introduction

The
spatio-temporal coordination of biological processes requires
signal transmission and processing across a wide range of scales from
the single-cell to the multicellular level. In the case of ensembles
of non-neural cells, simple diffusion alone does not allow a rapid
and efficient propagation of signals without significant distortion,
and bioelectricity is emerging as a complementary mechanism because
of some essential characteristics:{{cite key="ref1" doi="10.1113/jphysiol.2014.271940" pmid="24882814" text="ref1"}}−{{cite key="ref8" doi="10.3389/fcell.2018.00021" pmid="29560350" text="ref8"}} (i) bioelectrical signals can act in concert with biochemical and
biomechanical signals to orchestrate large-scale outcomes; (ii) electrical
potential and current are especially suited for information processing
because they can modulate the single-cell state via the membrane ion
channels and the multicellular connectivity via the intercellular
gap junctions; and (iii) using modern experimental techniques, it
is currently possible to associate *bioelectrical* magnitudes
such as cell membrane potentials *V* with *molecular
biology* components such as the specific ion channel proteins
that regulate *V*. Remarkably, the above experimental
facts are common not only to networks of excitable cells in the brain
but also to nonexcitable cellular ensembles in tissues.{{cite key="ref1" doi="10.1113/jphysiol.2014.271940" pmid="24882814" text="ref1"}}−{{cite key="ref3" doi="10.1146/annurev-bioeng-071114-040647" pmid="28633567" text="ref3"}}

Signaling ions and charged molecules such as calcium and serotonin
can influence transcriptional, translational, and post-translational
processes. Therefore, genetic and bioelectric networks should be interrelated
because the local concentrations of these signaling ions and molecules
over multicellular ensembles depend on the spatio-temporal map of
cell electric potentials.{{cite key="ref1" doi="10.1113/jphysiol.2014.271940" pmid="24882814" text="ref1"}}−{{cite key="ref3" doi="10.1146/annurev-bioeng-071114-040647" pmid="28633567" text="ref3"}} Increasing experimental evidence
shows a complex feedback between multicellular bioelectrical states
and gene expression patterns in embryogenesis, regeneration, and tumorigenesis.{{cite key="ref1" doi="10.1113/jphysiol.2014.271940" pmid="24882814" text="ref1"}},{{cite key="ref3" doi="10.1146/annurev-bioeng-071114-040647" pmid="28633567" text="ref3"}}−{{cite key="ref8" doi="10.3389/fcell.2018.00021" pmid="29560350" text="ref8"}} Hence, a better understanding of bioelectrical magnitudes should
allow complementing the currently dominant *bottom-up* molecular approaches with *top-down* descriptions
based on macroscopic concepts that may be useful for tissue engineering
and regenerative medicine.{{cite key="ref1" doi="10.1113/jphysiol.2014.271940" pmid="24882814" text="ref1"}},{{cite key="ref3" doi="10.1146/annurev-bioeng-071114-040647" pmid="28633567" text="ref3"}}−{{cite key="ref5" doi="10.1002/jcp.26074" pmid="28661005" text="ref5"}},{{cite key="ref8" doi="10.3389/fcell.2018.00021" pmid="29560350" text="ref8"}},{{cite key="ref9" doi="10.1089/ten.tea.2012.0425.rev" pmid="23738690" text="ref9"}}

Experimentally, the dynamic monitoring and spatio-temporal control
of bioelectrical states described by cell potentials could be based
on electrical double-layer-gated field-effect transistor biosensors,{{cite key="ref10" doi="10.1039/c7lc01305a" pmid="29488525" text="ref10"}} the binding of nanoparticles to the cell membrane,{{cite key="ref11" doi="10.1039/c4ra15727c" pmid="25685328" text="ref11"}},{{cite key="ref12" doi="10.1039/c3nr01667f" pmid="23698734" text="ref12"}} the external application of electric fields{{cite key="ref5" doi="10.1002/jcp.26074" pmid="28661005" text="ref5"}} and voltage pulses,{{cite key="ref13" doi="10.1002/smll.201700789" pmid="28556571" text="ref13"}} and the induction
of polarized/depolarized cell states by means of pharmacological,
optogenetic, and molecular genetic techniques including the local
injection of mRNAs that encode specific ion channels.{{cite key="ref14" doi="10.1002/wsbm.1236" pmid="23897652" text="ref14"}}−{{cite key="ref16" doi="10.18632/oncotarget.8036" pmid="26988909" text="ref16"}} Theoretically, the biophysical description of the above processes
requires *new conceptual schemes*({{cite key="ref17" doi="10.1038/srep35201" pmid="27731412" text="ref17"}}−{{cite key="ref19" doi="10.1016/j.bioelechem.2018.04.013" pmid="29723806" text="ref19"}}) that incorporate
not only the single-cell characteristics but also the intercellular
connectivity because the control of large-scale multicellular ensembles
can constitute a convenient alternative to acting on individual cells.

The question of how biological systems process information constitutes
one of the current problems in modern biophysical chemistry. It has
been shown that multicellular aggregates of nonexcitable cells can
store bioelectrical memories in the form of spatio-temporal patterns
that encode information for specific biological outcomes.{{cite key="ref1" doi="10.1113/jphysiol.2014.271940" pmid="24882814" text="ref1"}}−{{cite key="ref4" doi="10.1016/j.bpj.2017.04.011" pmid="28538159" text="ref4"}},{{cite key="ref19" doi="10.1016/j.bioelechem.2018.04.013" pmid="29723806" text="ref19"}} In particular, Levin and co-workers
have emphasized that these patterns act as a *software* that allows the communication among cells using both biochemical
and bioelectrical signals.{{cite key="ref2" doi="10.1002/dneu.22405" pmid="27265625" text="ref2"}},{{cite key="ref4" doi="10.1016/j.bpj.2017.04.011" pmid="28538159" text="ref4"}},{{cite key="ref14" doi="10.1002/wsbm.1236" pmid="23897652" text="ref14"}},{{cite key="ref15" doi="10.1038/s41536-017-0019-y" pmid="29302351" text="ref15"}},{{cite key="ref19" doi="10.1016/j.bioelechem.2018.04.013" pmid="29723806" text="ref19"}} In a similar way, synaptic transmission in excitable cells also
involves chemical and electrical signals, and these two forms of neuronal
communication are crucial for brain development and function.{{cite key="ref20" doi="10.1038/nrn3708" pmid="24619342" text="ref20"}}

Following an admittedly simplistic but
vivid analogy,{{cite key="ref2" doi="10.1002/dneu.22405" pmid="27265625" text="ref2"}},{{cite key="ref4" doi="10.1016/j.bpj.2017.04.011" pmid="28538159" text="ref4"}},{{cite key="ref19" doi="10.1016/j.bioelechem.2018.04.013" pmid="29723806" text="ref19"}} the
genome would encode the *hardware*—for example,
the ion channel proteins that
regulate cell membrane potentials and intercellular connectivity—but
a better knowledge of the *software*—for example,
the spatio-temporal maps of cell electric potentials and signaling
molecules—might allow the control of biological outcomes at
a different level than that of single-cell molecular genetics. Experimentally,
this bioelectrical control has been studied in the regulation of cell
proliferation and differentiation,{{cite key="ref6" doi="10.1007/s12015-009-9080-2" pmid="19562527" text="ref6"}} the
plasticity of predifferentiated mesenchymal stem cells,{{cite key="ref9" doi="10.1089/ten.tea.2012.0425.rev" pmid="23738690" text="ref9"}} and the differentiation of the mammalian lens.{{cite key="ref5" doi="10.1002/jcp.26074" pmid="28661005" text="ref5"}} Interestingly, it has also been shown that the
same body with the same genome can store different bioelectrical patterns
acting as distinct memories for regeneration in flatworms,{{cite key="ref4" doi="10.1016/j.bpj.2017.04.011" pmid="28538159" text="ref4"}} which suggests the different roles of biological *hardware* and *software* in this model system.

Oscillatory phenomena are central to biology, and it has been demonstrated
that information processing in non-neuronal cells and bacterial communities
makes use of oscillatory biochemical and bioelectrical patterns. For
instance, low-frequency current noise and membrane potential oscillations
have been detected in glioma cells where specific K+- and
Na+-ion channels coordinate electric responses throughout
large cell populations.{{cite key="ref21" doi="10.1039/c5tb00144g" pmid="32262456" text="ref21"}} Cell electric
potentials and metabolic oscillations are closely connected in bacterial
communities where the intercellular bioelectrical communication at
the long-range level is also based on K+-ion channels and
extracellular concentrations.{{cite key="ref22" doi="10.1038/nature15709" pmid="26503040" text="ref22"}} In particular,
two biofilm communities undergoing metabolic oscillations can be coupled
through electrical signaling in order to synchronize their growth
dynamics.{{cite key="ref23" doi="10.1126/science.aah4204" pmid="28386026" text="ref23"}} Other experimental examples
concern the gap junction-mediated electrical coupling characteristic
of the electrical oscillations in the heart{{cite key="ref24" doi="10.1113/jphysiol.2007.144121" pmid="17932143" text="ref24"}} and the metabolic oscillations in pancreatic islets.{{cite key="ref25" doi="10.1371/journal.pcbi.1003819" pmid="25188228" text="ref25"}} Remarkably, oscillations between polarized and
depolarized cell potentials can also be coupled with genetic pathways,
as observed in the development of the two sides of an embryo.{{cite key="ref26" doi="10.3389/fphys.2014.00519" pmid="25646081" text="ref26"}} In single-neuron models, bistability and oscillatory
phenomena have been shown to arise from the coupling between voltage
pulses and gene expression.{{cite key="ref27" doi="10.1016/j.neunet.2013.02.004" pmid="23567542" text="ref27"}}

It
is important to note the central role played by the ion channel
proteins in the above experimental systems, although the specific
function of a particular channel is often difficult to ascertain because
of the complex nonlinear interactions between the different channels
involved in each particular case. In the case of neurons, for instance,
it has been experimentally demonstrated that a balance between outward
and inward-rectifying channels is required for generating slow oscillatory
activity.{{cite key="ref28" doi="10.1152/jn.00240.2017" pmid="28539398" text="ref28"}} Recently, a synthetic excitable
tissue composed of a small number of functional ion channels and pumps
has been described.{{cite key="ref29" doi="10.1103/physrevx.6.031001" text="ref29"}} The system of optically
reconfigurable bioelectric oscillators can perform information processing
tasks via propagation of electrical waves based on cell potentials.{{cite key="ref29" doi="10.1103/physrevx.6.031001" text="ref29"}}*Could bioelectrical oscillations allow
the coordination of spatially separated cells across long distances?*

We attempt to model the oscillations arising from the feedback
between the genetic and bioelectric descriptions in a multicellular
ensemble of coupled nonexcitable cells where the individual cell properties
are regulated by ensemble-averaged magnitudes such as electric potentials.
Because ion channels and membrane potentials are significant to organism
morphology and tumor initiation,{{cite key="ref6" doi="10.1007/s12015-009-9080-2" pmid="19562527" text="ref6"}}−{{cite key="ref8" doi="10.3389/fcell.2018.00021" pmid="29560350" text="ref8"}},{{cite key="ref19" doi="10.1016/j.bioelechem.2018.04.013" pmid="29723806" text="ref19"}},{{cite key="ref30" doi="10.1242/dmm.010835" pmid="23471912" text="ref30"}},{{cite key="ref31" doi="10.1146/annurev-cellbio-100814-125338" pmid="26566112" text="ref31"}} we focus on
the transcription and translation rates of an ion channel protein
that regulates the single-cell membrane potential.{{cite key="ref32" text="ref32"}} We assume that these rates can be spatially heterogeneous
and study the bioelectrical consequences of this assumption. Our previous
work concerns the theoretical description of the coupling between
the bioelectrical and genetic descriptions{{cite key="ref17" doi="10.1038/srep35201" pmid="27731412" text="ref17"}} and the simulation of abnormal depolarization processes in model
multicellular ensembles.{{cite key="ref33" doi="10.1039/c8cp00648b" pmid="29564429" text="ref33"}} In the latter
case, a first attempt to establish the conditions needed for oscillations
was made. However, we did not carry out a complete study of the optimal
windows allowing oscillatory signals nor systematically simulated
the effects of intercellular connectivity and protein transcription
constants on bioelectrical patterning. We connect here the genetic
spatial prepatterns with the resulting map of cell potentials, describe
the long-range effect caused by the polarized membrane potentials
of distant cells on locally depolarized cell potentials, show that
oscillatory signals alternating polarized and depolarized cell potentials
can be maintained for optimal windows of the intercellular connectivity,
and suggest that remodeling this connectivity can act as a regulatory
mechanism for the multicellular ensemble.

## Model Genetic and Bioelectric
Networks

Biological systems show often a *multilayer
network* structure; in the brain, individual neurons are coupled
through
gap junctions both via chemical synapses and via electrical synapses.{{cite key="ref34" doi="10.1016/j.plrev.2017.12.003" pmid="29276144" text="ref34"}} The collective patterns emerging from the dynamical
processes that occur in multilayer networks are much richer than those
corresponding to single-layer networks.{{cite key="ref34" doi="10.1016/j.plrev.2017.12.003" pmid="29276144" text="ref34"}} In our case, the intercellular coupling is regulated by the feedback
between the *genetic* and the *bioelectric layers*.{{cite key="ref17" doi="10.1038/srep35201" pmid="27731412" text="ref17"}},{{cite key="ref33" doi="10.1039/c8cp00648b" pmid="29564429" text="ref33"}} On the basis of previous and emerging experimental
data (see, e.g., refs{{cite key="ref2" doi="10.1002/dneu.22405" pmid="27265625" text="ref2"}}−{{cite key="ref4" doi="10.1016/j.bpj.2017.04.011" pmid="28538159" text="ref4"}},{{cite key="ref7" doi="10.3389/fphys.2013.00185" pmid="23882223" text="ref7"}} and references therein), we assume that the central
biological parameter connecting these layers is the transmembrane
potential.{{cite key="ref19" doi="10.1016/j.bioelechem.2018.04.013" pmid="29723806" text="ref19"}} This bioelectrical magnitude
is defined as the electrical potential difference *V* < 0 between the cell cytoplasm and the extracellular environment.
Under conditions of zero total current, *V* is usually
termed the resting membrane potential.{{cite key="ref35" doi="10.1038/srep20403" pmid="26841954" text="ref35"}} The potential difference *V* is regulated by the
extracellular and intracellular ionic concentrations together with
the conductances of specific ion channels inserted in the cell membrane.{{cite key="ref7" doi="10.3389/fphys.2013.00185" pmid="23882223" text="ref7"}},{{cite key="ref30" doi="10.1242/dmm.010835" pmid="23471912" text="ref30"}},{{cite key="ref36" doi="10.1038/ncomms1302" pmid="21556054" text="ref36"}}−{{cite key="ref39" doi="10.1186/s12976-015-0019-9" pmid="26472354" text="ref39"}} This potential constitutes a
significant readout of the cell bioelectrical state.{{cite key="ref7" doi="10.3389/fphys.2013.00185" pmid="23882223" text="ref7"}},{{cite key="ref8" doi="10.3389/fcell.2018.00021" pmid="29560350" text="ref8"}},{{cite key="ref30" doi="10.1242/dmm.010835" pmid="23471912" text="ref30"}} For instance, proliferating cancerous
cells show that abnormally low values of |*V*| and
high values of |*V*| are characteristic of differentiated
cells,{{cite key="ref6" doi="10.1007/s12015-009-9080-2" pmid="19562527" text="ref6"}},{{cite key="ref7" doi="10.3389/fphys.2013.00185" pmid="23882223" text="ref7"}},{{cite key="ref30" doi="10.1242/dmm.010835" pmid="23471912" text="ref30"}} though the
particular role of |*V*| in tumorigenesis is still
under discussion.{{cite key="ref7" doi="10.3389/fphys.2013.00185" pmid="23882223" text="ref7"}},{{cite key="ref8" doi="10.3389/fcell.2018.00021" pmid="29560350" text="ref8"}} It has been shown experimentally
and theoretically that a simplistic but qualitatively useful description
of *V* can be obtained using a minimal model with two
voltage-gated channels *pol* and *dep*, one regulating the current around the polarized (*pol*) potential and the other regulating the current around the depolarized
(*dep*) potential.{{cite key="ref35" doi="10.1038/srep20403" pmid="26841954" text="ref35"}}−{{cite key="ref38" doi="10.1021/jp508304h" pmid="25286866" text="ref38"}}

The kinetic equations that
describe the intracellular mRNA (*m*) and protein (*p*) concentrations of one
of the ion channels are coupled with the cell potential because the
spatial distribution of the signaling ions and molecules that regulate
the genetic transcriptional and translational networks depends on
the local values of *V*.{{cite key="ref1" doi="10.1113/jphysiol.2014.271940" pmid="24882814" text="ref1"}}−{{cite key="ref3" doi="10.1146/annurev-bioeng-071114-040647" pmid="28633567" text="ref3"}},{{cite key="ref17" doi="10.1038/srep35201" pmid="27731412" text="ref17"}},{{cite key="ref18" doi="10.1098/rsif.2017.0425" pmid="28954851" text="ref18"}} In this way, the role of a particular
ion channel is sensitive to the other functional channels that may
upregulate or downregulate its expression via the cell electrical
activity. This feedback mechanism between different channels has been
experimentally confirmed.{{cite key="ref2" doi="10.1002/dneu.22405" pmid="27265625" text="ref2"}},{{cite key="ref3" doi="10.1146/annurev-bioeng-071114-040647" pmid="28633567" text="ref3"}},{{cite key="ref19" doi="10.1016/j.bioelechem.2018.04.013" pmid="29723806" text="ref19"}},{{cite key="ref40" doi="10.1113/jphysiol.1994.sp020370" pmid="7869255" text="ref40"}} Note that, in addition to acting
on ion channel expression, the cell potential *V* can
also act post-translationally, for example, by driving the blocking
of a particular channel with specific ions and molecules and by changing
the conductance of voltage-gated channels.{{cite key="ref32" text="ref32"}},{{cite key="ref41" doi="10.3390/ijms161126065" pmid="26610482" text="ref41"}},{{cite key="ref42" doi="10.1021/jp210790r" text="ref42"}}

The model of Figure 1 has been described in detail previously{{cite key="ref33" doi="10.1039/c8cp00648b" pmid="29564429" text="ref33"}} and assumes that the concentration *p* of the protein
that forms the voltage-gated channel which is open around the polarized
(*pol*) potential is influenced by the cell potential *V*. Molecular diffusion in the cell can be ignored as a first
approximation because it is usually fast compared with genetic processes.{{cite key="ref43" doi="10.1088/1478-3975/4/2/r01" pmid="17664651" text="ref43"}} The rate constants for mRNA transcription (*r*mo) and protein translation (*r*p) and the
respective degradation rate constants (*d*m and *d*p) may depend on multiple kinetic
steps.{{cite key="ref17" doi="10.1038/srep35201" pmid="27731412" text="ref17"}},{{cite key="ref27" doi="10.1016/j.neunet.2013.02.004" pmid="23567542" text="ref27"}},{{cite key="ref44" doi="10.1002/bies.10189" pmid="12447977" text="ref44"}},{{cite key="ref45" doi="10.1016/j.physrep.2010.12.002" text="ref45"}} The cell potential-dependent concentration *S* of a specific signaling ion or molecule is assumed to
influence the effective potential-dependent protein transcription
rate *r*m(*V*) (Figure 1, left, bottom).
For the dependence of the channel conductance on the protein intracellular
concentration *p*, we consider the Hill kinetics *G*pol = *G*polo[*p*/(*p*0 + *p*)], where *p*0 = 60 corresponds to *G*polo/2 and *G*polo is the maximum
conductance (Figure 1, left, top). The cell potential *V* is regulated
by the conductances *G*pol and *G*dep, with *G*polo/*G*dep = 1.5,
together with the equilibrium potentials *E*pol and *E*dep (Figure 1, left, top). The values *E*pol = −60 mV and *E*dep = 0 mV assumed here do not change with time provided that the intracellular
and extracellular ionic concentrations are approximately constant.{{cite key="ref46" doi="10.1006/jtbi.1996.0351" text="ref46"}},{{cite key="ref47" text="ref47"}}

The interplay between the bioelectric and genetic descriptions
is extended from the single-cell to the multicellular ensemble by
the intercellular gap junctions of effective conductance *G**ij* coupling the cells *i* and *j* (Figure 1, right, bottom). Remarkably, the electrical synapses
and the channels that join plant cells have some qualitative similarities
to gap junctions concerning the transfer of intercellular information.
In *nonexcitable* cells, which is the case studied
here, these intercellular connections are found in a multitude of
animal cells. Experimentally, *G**ij* is a bell-shaped function of the potential difference *V**j* – *V**i* (Figure 1, right, top), where *G*o is the maximum conductance of the junction and the potential *V*0 = 18 mV gives the width of the experimental
distribution of conductances.{{cite key="ref17" doi="10.1038/srep35201" pmid="27731412" text="ref17"}},{{cite key="ref46" doi="10.1006/jtbi.1996.0351" text="ref46"}},{{cite key="ref48" doi="10.1016/j.bbamem.2005.11.004" pmid="16359943" text="ref48"}} In this way, the cell potential *V**i* evolves with time *t* because of the single-cell
currents *I*pol,*i* and *I*dep,*i* and the intercellular
current regulated by *G**ij* and *V**j* – *V**i*. The sum over *j* ∈ nn considers only the nearest-neighbor (nn) cells around
the central cell *i*.{{cite key="ref17" doi="10.1038/srep35201" pmid="27731412" text="ref17"}}

As mentioned previously, the experimental basis of the model of Figure 1 is that the electric
potential influences the local concentration *S* of
a signaling ion (e.g., calcium) or molecule (e.g., serotonin) that
regulates in turn the transcription rate constant *r*(*V*) of the channel (Figure 1, left, bottom). Certainly, the model is
an oversimplification of real biological problems, but it provides
a simple description of the bioelectrical and genetic feedback in
terms of a reduced number of concepts that can be extended to more
complex cases.{{cite key="ref18" doi="10.1098/rsif.2017.0425" pmid="28954851" text="ref18"}},{{cite key="ref19" doi="10.1016/j.bioelechem.2018.04.013" pmid="29723806" text="ref19"}},{{cite key="ref49" doi="10.1021/acs.jpcb.7b04774" pmid="28714698" text="ref49"}} The input parameters for the model of Figure 1 are chosen within a range of biologically
relevant values that were previously justified.{{cite key="ref17" doi="10.1038/srep35201" pmid="27731412" text="ref17"}},{{cite key="ref33" doi="10.1039/c8cp00648b" pmid="29564429" text="ref33"}}

Note that for the particular case of zero current *I*pol + *I*dep = 0 between
the
external microenvironment and the cell cytoplasm of an isolated cell,
the transmembrane potential *V* of Figure 1 (left) reduces to the single-cell
resting potential.{{cite key="ref35" doi="10.1038/srep20403" pmid="26841954" text="ref35"}} The equations for
the currents *I*pol and *I*dep qualitatively describe the observed experimental trends
in terms of a small number of phenomenological parameters: the effective
charge *z* = 3 for channel gating and the threshold
potentials *V*th,pol = *V*th,dep = −*V*T, with *V*T = *RT*/*F* =
27 mV for the thermal potential, where *R* is the gas
constant, *T* is the temperature, and *F* is the Faraday constant.{{cite key="ref32" text="ref32"}},{{cite key="ref35" doi="10.1038/srep20403" pmid="26841954" text="ref35"}} Note that the conductances *G*pol and *G*dep contribute
differently to the total membrane conductance. In particular, when
the conductance ratio *G*pol/*G*dep takes low values, *V*mem is decoupled from the normal polarized value *E*pol and *V*mem assumes depolarized
potentials close to *E*dep.{{cite key="ref35" doi="10.1038/srep20403" pmid="26841954" text="ref35"}},{{cite key="ref38" doi="10.1021/jp508304h" pmid="25286866" text="ref38"}}

Experimentally, the concentration *S* of a
signaling
ion regulating the genetic rates can change with the cell potential *V*mem.{{cite key="ref1" doi="10.1113/jphysiol.2014.271940" pmid="24882814" text="ref1"}},{{cite key="ref18" doi="10.1098/rsif.2017.0425" pmid="28954851" text="ref18"}},{{cite key="ref50" doi="10.1083/jcb.201404136" pmid="25049269" text="ref50"}}−{{cite key="ref52" doi="10.1016/j.neuron.2014.05.008" pmid="24853932" text="ref52"}} The model of Figure 1 (left, bottom) considers the Hill kinetics *r*m = *r*mo/[1 + (*S*/*S*0)] = *r*mo/(1 + e|*V*|/*V*T) for the protein transcription rate,{{cite key="ref17" doi="10.1038/srep35201" pmid="27731412" text="ref17"}} where *r*mo is the maximum transcription
rate that is attained in the absence of a specific signaling ion, *S* = 0, and *S*0 is a reference
concentration. This equation shows a potential-dependent *negative* regulation of the protein because an increase in |*V*| decreases the production rates of mRNA.{{cite key="ref17" doi="10.1038/srep35201" pmid="27731412" text="ref17"}} Note that the bioelectric and genetic descriptions of Figure 1 are strongly coupled: the
potential |*V*| characteristic
of the cell regulates the concentration *p* of the
channel protein that gives the conductance *G*pol (Figure 1, left, bottom); in turn, *G*pol modulates
the total membrane conductance that gives the potential *V* (Figure 1, left,
top). Recent experimental and theoretical results strongly suggest
that there is a significant feedback between bioelectric and biochemical
networks (see, e.g., ref ({{cite key="ref19" doi="10.1016/j.bioelechem.2018.04.013" pmid="29723806" text="ref19"}}) and references therein).

Interestingly, the *single-cell state* described
by Figure 1 can be
modulated at the *ensemble level* because of the coupling
of the central cell with the neighboring cells.{{cite key="ref17" doi="10.1038/srep35201" pmid="27731412" text="ref17"}},{{cite key="ref18" doi="10.1098/rsif.2017.0425" pmid="28954851" text="ref18"}},{{cite key="ref35" doi="10.1038/srep20403" pmid="26841954" text="ref35"}} This coupling is allowed by the intercellular
gap junctions that permit the transference of electric currents{{cite key="ref17" doi="10.1038/srep35201" pmid="27731412" text="ref17"}},{{cite key="ref18" doi="10.1098/rsif.2017.0425" pmid="28954851" text="ref18"}} and signaling molecules{{cite key="ref18" doi="10.1098/rsif.2017.0425" pmid="28954851" text="ref18"}},{{cite key="ref49" doi="10.1021/acs.jpcb.7b04774" pmid="28714698" text="ref49"}} between two adjacent
cells (Figure 1, right,
bottom). In particular, every central cell *i* experiences
the *average electric potential* because of its nearest-neighbor
cells, as shown explicitly by the sum ∑*j*∈nn*G**ij*·(*V**j* – *V**i*) (Figure 1, right, bottom), where the contribution
of the neighbor cell potential *j* is weighted by its
junction conductance *G**ij*. The intercellular coupling is described by the conductance ratios *G*o/*G*dep and *G*polo/*G*dep for the relative contributions
of the intercellular (*G*o) and single-cell
(*G*polo) effective conductances with respect to the common reference
value *G*dep. In this way, *G*o/*G*dep constitutes a measure
of the intercellular connectivity degree: large values of *G*o/*G*dep should give
isopotential multicellular regions, whereas low values of *G*o/*G*dep should give
isolated cells with no bioelectrical communication. Abnormal intercellular
communication resulting in largely autonomous cells appears to be
involved in the initial states of some cancerous processes.{{cite key="ref48" doi="10.1016/j.bbamem.2005.11.004" pmid="16359943" text="ref48"}},{{cite key="ref53" doi="10.1002/bies.201100025" pmid="21503935" text="ref53"}},{{cite key="ref54" doi="10.1155/2016/9025905" pmid="27642298" text="ref54"}}

The numerical algorithm
used to solve the system of coupled equations
of Figure 1 has been
described in detail previously; see, in particular, the Methods section
of ref ({{cite key="ref35" doi="10.1038/srep20403" pmid="26841954" text="ref35"}}) together
with ref ({{cite key="ref33" doi="10.1039/c8cp00648b" pmid="29564429" text="ref33"}}) for additional
explanations. The cells in the multicellular ensemble are assumed
to form an elliptic monolayer{{cite key="ref33" doi="10.1039/c8cp00648b" pmid="29564429" text="ref33"}} initially
at the same potential *V**i*(*t* = 0), with *i* = 1, ..., *N*, with *N* = 304 cells. The initial concentrations
of mRNA and protein are obtained by solving the respective equations
of Figure 1 under steady-state
conditions.{{cite key="ref17" doi="10.1038/srep35201" pmid="27731412" text="ref17"}} The evolution of the system
for times *t* > 0 is given by the *N* equations for the cell potentials *V**i*(*t*) of Figure 1 (right, bottom). The characteristic time *C**i*/*G*polo gives an electrical
response lower than 1 s for capacitances and conductances within the
ranges *C**i* = 10–100
pF and *G*polo = 0.1–1 nS,{{cite key="ref17" doi="10.1038/srep35201" pmid="27731412" text="ref17"}},{{cite key="ref18" doi="10.1098/rsif.2017.0425" pmid="28954851" text="ref18"}},{{cite key="ref46" doi="10.1006/jtbi.1996.0351" text="ref46"}} respectively. On the contrary, the genetic
processes in the cell are relatively slow because transcription and
translation rate constants (*r*mo and *r*p) within the range 0.1–1 min–1 give times
between 1 and 10 min, whereas degradation rate constants (*d*m and *d*p) within
the range 0.003–0.1 min–1 give times between
0.1 and 5 h.{{cite key="ref17" doi="10.1038/srep35201" pmid="27731412" text="ref17"}},{{cite key="ref45" doi="10.1016/j.physrep.2010.12.002" text="ref45"}},{{cite key="ref49" doi="10.1021/acs.jpcb.7b04774" pmid="28714698" text="ref49"}}

## Results and Discussion

The results shown in Figure 2a–d are obtained by
assuming different values for the
genetic rates *r*mo and *r*p of Figure 1 in the small patch
and the rest of the multicellular domain (Figure 2a). The cells outside the patch have *r*mo = 1 min–1 and *r*p =
1 min–1, while these rates are decreased to *r*mo = 0.25 min–1 and *r*p = 0.25 min–1 for those cells in the patch. According
to the model of Figure 1, this decrease in the rates would give a reduced expression of the
ion channel protein of conductance *G*pol at the patch and then a local depolarization{{cite key="ref33" doi="10.1039/c8cp00648b" pmid="29564429" text="ref33"}} with respect to the rest of the domain.

The initial (*t* = 0) conditions used in the multicellular
ensemble correspond to the steady-state solution for the dominant
polarized state of the cells outside the patch. However, the spatial
differences assumed for the genetic rates tend to produce a regionalization
of the domain polarization in the long term: the decrease of the *pol* channel protein production acts to depolarize (low |*V*|) the patch cells with respect to the rest of the polarized
(high |*V*|) domain. The small size of the patch, however,
makes it difficult to keep its depolarized state against the dominant
polarized state in the rest of the domain except for the cases of
high number of patch cells (*N*p; Figure 2a) and low intercellular
connectivity (*G*o/*G*dep; Figure 2c) of the patch with the rest of the domain.

At intermediate
values of *N*p (Figure 2b) and *G*o/*G*dep (Figure 2d), oscillatory cell potentials are obtained.
To better understand these bioelectrical oscillations, it should be
noted that when the *pol* ion channel protein transcription
and translation rate constants rates are sufficiently low there is
only one stable (*depolarized*) potential, which is
the case of the cells in the patch.{{cite key="ref33" doi="10.1039/c8cp00648b" pmid="29564429" text="ref33"}} On
the contrary, when these rate constants take high values, there is
only one stable (*polarized*) potential, which is the
case of the cells outside the patch.{{cite key="ref33" doi="10.1039/c8cp00648b" pmid="29564429" text="ref33"}} Thus,
the stable bioelectrical states for the cells in the patch and the
rest of the domain are unique and opposite. Initially, all cells in
the domain are assumed to have the same *polarized* potential that characterizes the *normal* cell state
(Figure 2b,d). However,
this polarized potential is not stable for the cells in the patch,
which have relatively low rates *r*mo and *r*p with respect to the rest of the domain. These low protein production
rates eventually give low values of the channel conductance *G*pol for the cells in the patch. Therefore, these
cells tend to reach the stable *depolarized* potential
consistent with the locally low rates assumed. In the *long
range*, however, the cells in the rest of the *polarized* domain act as a *bioelectrical buffer* forcing the
repolarization of the patch for low *N*p (Figure 2a) and high *G*o/*G*dep (Figure 2c). For intermediate
cases, bioelectrical oscillations in the patch can be sustained (Figure 2b,d) because of the
interplay between the genetic (protein concentration in Figure 1, left, bottom) and electric
(cell potential in Figure 1, left, top) mechanisms.

We establish now the experimental
window where bioelectrical oscillations
would be possible. Figure 3 shows the phase diagram obtained for the cell potentials
in the patch as a function of *N*p and *G*o/*G*dep. This diagram
can be constructed for each biological system at fixed values of the
genetic rate constants of Figure 1 and graphically describes the different cell bioelectrical
states (*depolarized–oscillatory–polarized*) described by *V* as a function of the number of
cells and the degree of intercellular connectivity. In this way, the
long-range effects on the small patch to be expected in each experimental
case can be predicted and optimal windows for the patch size and intercellular
coupling can be established. In particular, the different regions
of Figure 3 clearly
suggest that (i) the patch size is critical for bioelectrical oscillations
to occur and (ii) *remodeling the intercellular connectivity* constitutes a *regulatory mechanism* for establishing
spatio-temporal bioelectrical patterns. Both theoretical predictions
are in qualitative agreement with experiments conducted on model systems.{{cite key="ref2" doi="10.1002/dneu.22405" pmid="27265625" text="ref2"}},{{cite key="ref4" doi="10.1016/j.bpj.2017.04.011" pmid="28538159" text="ref4"}},{{cite key="ref19" doi="10.1016/j.bioelechem.2018.04.013" pmid="29723806" text="ref19"}},{{cite key="ref26" doi="10.3389/fphys.2014.00519" pmid="25646081" text="ref26"}},{{cite key="ref36" doi="10.1038/ncomms1302" pmid="21556054" text="ref36"}},{{cite key="ref55" doi="10.1387/ijdb.150197ml" pmid="26198142" text="ref55"}}

The simulation results of Figures 2 and 3 suggest that
modifying
the coupling degree provided by the gap junctions of Figure 1 (right) allows the *flexible topology*, which is needed to establish or abolish
single-cell bioelectrical oscillations between the depolarized and
polarized single-cell states. In the limits of weak and strong coupling
represented by low and high values of the intercellular connectivity,
the cells in the patch exhibit only *one dynamical solution* which corresponds to the depolarized or polarized state, respectively.
However, *other dynamical solutions* including oscillatory
states emerge at intermediate intercellular coupling values.

The extensions of the *depolarized* and *polarized* regions of Figure 3 also suggest that the regimes of *weak* and *strong* intercellular coupling where no oscillation
is possible should be robust. In the first case, the cells in the
patch are essentially isolated from the rest of the domain and remain
thus in the depolarized state because of their low *pol* channel protein transcription rates. In the second case, these cells
can shift to the opposite polarized state because of the *coupling* with the surrounding polarized cells in the rest of the domain in
spite of the locally low rate constants in the patch favoring depolarization.

Experimentally, weakly connected multicellular ensembles show spatial
heterogeneities of the cell polarization that are crucial in embryogenesis
where the local expression of ion channels and pumps usually gives
bioelectrical regionalization.{{cite key="ref2" doi="10.1002/dneu.22405" pmid="27265625" text="ref2"}},{{cite key="ref14" doi="10.1002/wsbm.1236" pmid="23897652" text="ref14"}},{{cite key="ref41" doi="10.3390/ijms161126065" pmid="26610482" text="ref41"}} On the contrary, strongly connected ensembles should give isopotential
ensembles where no patterning information can be stored.{{cite key="ref17" doi="10.1038/srep35201" pmid="27731412" text="ref17"}} In this case, the strong coupling of the patch
with the majority of cells in the rest of the domain would provide
bioelectrical stabilization against any spatial fluctuation of the
genetic rates favoring the patch abnormal depolarization. Note that
this long-range stabilization could be useful to avoid the autonomous
behavior of the patch cells promoted by abnormally low local genetic
rates.{{cite key="ref17" doi="10.1038/srep35201" pmid="27731412" text="ref17"}},{{cite key="ref33" doi="10.1039/c8cp00648b" pmid="29564429" text="ref33"}}

It has been reported that endogenous
bioelectric gradients act
as instructive factors for morphogenetic processes and that the intercellular
connectivity experiences dynamic changes during embryonic development.{{cite key="ref1" doi="10.1113/jphysiol.2014.271940" pmid="24882814" text="ref1"}}−{{cite key="ref3" doi="10.1146/annurev-bioeng-071114-040647" pmid="28633567" text="ref3"}} Rather surprisingly, the electric potentials of distant cells can
reverse local biological processes by long-distance signaling.{{cite key="ref26" doi="10.3389/fphys.2014.00519" pmid="25646081" text="ref26"}},{{cite key="ref55" doi="10.1387/ijdb.150197ml" pmid="26198142" text="ref55"}} Indeed, it has been experimentally observed that *opposite
local* and *distant* bioelectric signals can
counterbalance crucial cellular process such as proliferation and
apoptosis.{{cite key="ref55" doi="10.1387/ijdb.150197ml" pmid="26198142" text="ref55"}} In developing embryos, for
instance, the brain development that was disrupted by the local perturbation
of cell potentials could be reversed by long-distance electrical signals.{{cite key="ref55" doi="10.1387/ijdb.150197ml" pmid="26198142" text="ref55"}} As it could be expected, the efficient transduction
of these distant bioelectric signals requires the presence of active
gap junctions:{{cite key="ref55" doi="10.1387/ijdb.150197ml" pmid="26198142" text="ref55"}} the disruption of the
gap junction-based intercellular communication on one side of the
embryo can affect electrically driven physiological changes on the
other side{{cite key="ref26" doi="10.3389/fphys.2014.00519" pmid="25646081" text="ref26"}} and influence apoptosis in
the developing brain.{{cite key="ref55" doi="10.1387/ijdb.150197ml" pmid="26198142" text="ref55"}} In the above processes,
the *dynamic nature* of the intercellular gap junctions
appears to be crucial.

Figure 4 provides
some qualitative insights relevant to these experimental observations.{{cite key="ref26" doi="10.3389/fphys.2014.00519" pmid="25646081" text="ref26"}},{{cite key="ref55" doi="10.1387/ijdb.150197ml" pmid="26198142" text="ref55"}} In particular, we illustrate how dynamic, time-dependent gap junction
conductances allow the transitions between the cell membrane potentials
in the small patch. Initially (*t* = 0), the cells
in the patch are assumed to be in the polarized (red) state. However,
the low intercellular connectivity *G*o/*G*dep = 0.4 considered initially in Figure 4 cannot allow the distant normally
polarized cells to enforce this state for a long time because the
local genetic prepattern in the patch favors the *opposite* abnormally depolarized (blue) state. In this case and because of
the patch isolation, the genetically favored depolarized state is
eventually reached (Figure 4). At intermediate times, the increase assumed for the intercellular
coupling (*G*o/*G*dep = 0.5) allows the distant cells to start influencing the patch cells
and thus oscillatory potentials are obtained. Finally, at long times,
a further increase of the intercellular connectivity to *G*o/*G*dep = 0.6 can allow the
distant polarized cells to reverse the local electric potentials of
the depolarized cells in the small patch (Figure 4).

Figure 5 is obtained
at the intermediate intercellular conductance *G*o/*G*dep = 0.5, and the protein transcription
rate *r*mo is changed. As in Figure 4, the cells in the patch that were polarized at *t* = 0 could depolarize with time because of the low values
initially assumed for the *pol* channel protein transcription
rate. However, these cells become polarized when this rate is increased,
assisted also by the long-range action exerted by the polarized cells
outside the patch. In between these cases, an oscillatory regime emerges,
which is determined by the number of cells in the patch and the intercellular
coupling (Figure 3).

Taking together, the simulation
results of Figures 4 and 5 show the counterbalancing
effect caused by the *stable polarized* membrane potentials
of the distant cells on the *stable depolarized* potentials
of those cells localized in the patch, suggesting a binary *short-/long-range control* of the patch membrane potentials
that can be regulated by the intercellular connectivity. Therefore,
the long-distance transduction of electrical signals through *dynamic gap junctions* shows that the bioelectrical state
of individual cells within a small group can be influenced at the *ensemble level* by a majority of surrounding cells.{{cite key="ref35" doi="10.1038/srep20403" pmid="26841954" text="ref35"}}

It must be mentioned that in real cases,
the long-distance regulatory
mechanisms also typically involve the spatio-temporal distribution
of signaling ions and molecules such as calcium, butyrate, and serotonin.{{cite key="ref2" doi="10.1002/dneu.22405" pmid="27265625" text="ref2"}},{{cite key="ref4" doi="10.1016/j.bpj.2017.04.011" pmid="28538159" text="ref4"}},{{cite key="ref19" doi="10.1016/j.bioelechem.2018.04.013" pmid="29723806" text="ref19"}} This effect is not explicitly
accounted for in the model, but the fact is that the local concentrations
of these ions and molecules are influenced by time-dependent maps
of electric potentials similar to those described here.{{cite key="ref19" doi="10.1016/j.bioelechem.2018.04.013" pmid="29723806" text="ref19"}} For instance, the membrane potentials of *Xenopus* embryos hyperpolarized cells have been found
to influence a distant tumorigenic site with oncogene-expressing cells.{{cite key="ref56" doi="10.18632/oncotarget.1935" pmid="24830454" text="ref56"}} In this case, the butyrate influx into these
cells and subsequent inhibition of histone deacetylase resulted in
tumor cell proliferation arrest and the reduction of tumorlike structures.{{cite key="ref56" doi="10.18632/oncotarget.1935" pmid="24830454" text="ref56"}} Although these fluxes are not explicitly accounted
for in the model, we believe that the results of Figures 2–5 should be of biological significance because of the following facts:

(i)*Biological clocks* are involved in processes such as development
and homeostasis. In
particular, oscillations with a periodicity shorter than 24 h are
emerging as biophysical mechanisms that can coordinate cellular responses
and cell fate decisions.{{cite key="ref57" doi="10.1242/dev.104497" pmid="25249457" text="ref57"}} At the multicellular
level, however, the above processes must be coordinated efficiently
across large distances, which is difficult to achieve by simple molecular
diffusion. Our simulations explore the spatio-temporal consequences
of coupling together biochemical and bioelectrical cell characteristics
over multicellular ensembles, complementing thus the biochemical traveling
wave approach previously proposed for the dynamics of different signaling
pathways.{{cite key="ref58" doi="10.1083/jcb.201701158" pmid="29317529" text="ref58"}}

(ii)*Oscillatory bioelectric signals* alternating
polarization and depolarization in the patch can be
maintained only for optimal values of the intercellular coupling.
Therefore, the cross talk between the patch and the rest of the domain
leading to the oscillations may be abolished by taking the cellular
connectivity outside the oscillatory region of Figure 3. Experimentally, this can be achieved, for
example, by external blocking agents{{cite key="ref41" doi="10.3390/ijms161126065" pmid="26610482" text="ref41"}} or
by genetic disruption{{cite key="ref26" doi="10.3389/fphys.2014.00519" pmid="25646081" text="ref26"}} of the gap junction
communication.

(iii)Ion
channels have traditionally
been regarded as information processing units at the *single-cell
level* only. However, the bioelectrical oscillations described
here emerge as collective phenomena because of the coupling between
the single-cell (Figure 1, left) bioelectric and genetic descriptions at the *multicellular
level* (Figure 1, right). Note that we have not assumed here any periodic variation
for the biological magnitudes characteristic of the single cell. It
is the *average electric potential* resulting from
the intercellular coupling that makes the cells to act as an oscillating
multicellular patch in the model. This fact is evident from the significant
role played by the number of interacting cells (Figure 2a) and the intercellular coupling degree
(Figure 2c) in the
patch.

(iv)The collective
nature of our simulation
results immediately suggests that the combination of *local
genetic prepatterns* with *dynamic gap junctions* may allow implementing *distributed biological memories* via *spatio-temporal maps of cell potentials*, a
question of experimental significance.{{cite key="ref26" doi="10.3389/fphys.2014.00519" pmid="25646081" text="ref26"}} Note in this context that the local position of the cells within
the patch is *not sufficient* to establish their bioelectrical
state in Figures 4 and 5, rather it is the long-range communication with
the remaining outer cells that determines the patch multicellular
outcome (*depolarized–oscillatory–polarized*). In Figure 4, it
is the dynamic evolution of the gap junctions that allows implementing *different* bioelectrical patterns with the *same* genetic prepattern, which suggests that different spatio-temporal
maps can be dynamically established and maintained by modulating the
intercellular coupling.{{cite key="ref1" doi="10.1113/jphysiol.2014.271940" pmid="24882814" text="ref1"}},{{cite key="ref2" doi="10.1002/dneu.22405" pmid="27265625" text="ref2"}},{{cite key="ref26" doi="10.3389/fphys.2014.00519" pmid="25646081" text="ref26"}}

## Conclusions

There are clear experimental
motivations for the model simulations
described here. For instance, bioelectrical oscillations modulated
by different ion channels are observed in glioma cells,{{cite key="ref21" doi="10.1039/c5tb00144g" pmid="32262456" text="ref21"}} β-cells in pancreatic islets,{{cite key="ref25" doi="10.1371/journal.pcbi.1003819" pmid="25188228" text="ref25"}} bacterial communities,{{cite key="ref22" doi="10.1038/nature15709" pmid="26503040" text="ref22"}},{{cite key="ref23" doi="10.1126/science.aah4204" pmid="28386026" text="ref23"}} and multicellular domains in the heart.{{cite key="ref24" doi="10.1113/jphysiol.2007.144121" pmid="17932143" text="ref24"}} In the latter case, bioelectrical signals can influence cardiac
function and modify the gene expression of extracellular matrix components.{{cite key="ref59" doi="10.1002/ehf2.12169" pmid="28772035" text="ref59"}} Experimentally, spatio-temporal bioelectric
patterns can be monitored, for example, by a protein whose fluorescence
intensity varies with the electric potential across the membrane.{{cite key="ref29" doi="10.1103/physrevx.6.031001" text="ref29"}},{{cite key="ref60" doi="10.1016/j.cbpa.2016.06.003" pmid="27318561" text="ref60"}} In particular, fluorescent membrane-potential indicators show the
significance of bioelectric patterning during oogenesis in *Drosophila* ovarian follicles.{{cite key="ref61" doi="10.1186/s12861-015-0051-3" pmid="25591552" text="ref61"}} Also, the central role played by particular channels can be demonstrated
by effectively abolishing their electrical activity using specific
pharmacological inhibitors.{{cite key="ref21" doi="10.1039/c5tb00144g" pmid="32262456" text="ref21"}} In general,
the bioelectrical control of multicellular ensembles can be attempted
by targeting specific ion channel and gap junction proteins at the
transcriptional and post-translational levels.{{cite key="ref2" doi="10.1002/dneu.22405" pmid="27265625" text="ref2"}},{{cite key="ref4" doi="10.1016/j.bpj.2017.04.011" pmid="28538159" text="ref4"}},{{cite key="ref5" doi="10.1002/jcp.26074" pmid="28661005" text="ref5"}},{{cite key="ref9" doi="10.1089/ten.tea.2012.0425.rev" pmid="23738690" text="ref9"}},{{cite key="ref14" doi="10.1002/wsbm.1236" pmid="23897652" text="ref14"}}−{{cite key="ref16" doi="10.18632/oncotarget.8036" pmid="26988909" text="ref16"}},{{cite key="ref26" doi="10.3389/fphys.2014.00519" pmid="25646081" text="ref26"}},{{cite key="ref36" doi="10.1038/ncomms1302" pmid="21556054" text="ref36"}},{{cite key="ref41" doi="10.3390/ijms161126065" pmid="26610482" text="ref41"}} Although different
drugs targeting ion channels have been approved for human use, a serious
limitation is that externally modifying the membrane potential could
have unexpected effects on the cellular microenvironment.{{cite key="ref8" doi="10.3389/fcell.2018.00021" pmid="29560350" text="ref8"}}

The simulations presented here show that
a small number of cells
within a multicellular domain can act as a single oscillatory population
for optimal levels of intercellular coupling, suggesting *collective
regulatory mechanisms* of single-cell polarization states.{{cite key="ref2" doi="10.1002/dneu.22405" pmid="27265625" text="ref2"}},{{cite key="ref4" doi="10.1016/j.bpj.2017.04.011" pmid="28538159" text="ref4"}},{{cite key="ref19" doi="10.1016/j.bioelechem.2018.04.013" pmid="29723806" text="ref19"}} The physical basis for this regulation
is the *system-level bioelectrical response to local genetic
changes*: the oscillations in the patch arise because every
single-cell state is determined not only by the individual potential *V**i* but also by the potential
difference *V**j* – *V**i* relative to the neighboring
cells *j* (Figure 1, right). This theoretical prediction has an experimental
basis{{cite key="ref2" doi="10.1002/dneu.22405" pmid="27265625" text="ref2"}},{{cite key="ref3" doi="10.1146/annurev-bioeng-071114-040647" pmid="28633567" text="ref3"}},{{cite key="ref19" doi="10.1016/j.bioelechem.2018.04.013" pmid="29723806" text="ref19"}},{{cite key="ref26" doi="10.3389/fphys.2014.00519" pmid="25646081" text="ref26"}} and suggests that some bioelectrical control of multicellular
patches should be possible, as opposed to the need of acting on each
cell individually. In this context, we must note that biomechanical
oscillations in cell monolayers can also show a collective dynamics
regulation.{{cite key="ref62" doi="10.1073/pnas.1705492114" pmid="28716911" text="ref62"}} In our case, the external
regulation and collective control of depolarized/polarized cell states
should be of biological significance because of the instructive role
of membrane potentials in cell proliferation and differentiation,{{cite key="ref6" doi="10.1007/s12015-009-9080-2" pmid="19562527" text="ref6"}}−{{cite key="ref8" doi="10.3389/fcell.2018.00021" pmid="29560350" text="ref8"}} the plasticity of predifferentiated mesenchymal stem cells,{{cite key="ref9" doi="10.1089/ten.tea.2012.0425.rev" pmid="23738690" text="ref9"}} and regeneration processes.{{cite key="ref4" doi="10.1016/j.bpj.2017.04.011" pmid="28538159" text="ref4"}}

Recent experiments on model animals have also related
bioelectrical
oscillations with long-range information processing in nonexcitable
cells,{{cite key="ref26" doi="10.3389/fphys.2014.00519" pmid="25646081" text="ref26"}} showing that the electric potentials
of distant cells can reverse local processes by long-distance signaling.{{cite key="ref55" doi="10.1387/ijdb.150197ml" pmid="26198142" text="ref55"}} Unfortunately, the oversimplified model used
here does not allow a direct comparison with real biological systems.
However, the simulations suggest that genetic prepatterns, established,
for example, by the distribution of signaling molecules over the ensemble,
acting in concert with intercellular connectivity can produce maps
of electric potentials that can be useful as information processing
mechanisms for multicellular outcomes.

Note finally that the
model implicitly assumes that the electrical
potential maps may influence the single-cell transcription processes
because of the feedback between the genetic and the bioelectrical
levels of description (Figure 1). In this way, individual cells could display different memories
stored in the form of distinct bioelectrical states (Figure 3) that could be retrieved by
appropriate changes in the spatial distribution of the signaling molecules
that regulate specific rate constants (Figure 5) and the intercellular communication (Figure 4). Future work currently
in progress will explore the interplay between *genetic prepatterns
of ion channel expression* and the *remodeling of the
intercellular connectivity* as possible mechanisms for establishing *distributed memories* in ensembles of non-neural cells.

## Acknowledgments

We acknowledge the financial
support of the Spanish
Ministry of Economic Affairs and Competitiveness and European Regional
Development Funds (FEDER) within the *Programa Estatal de Fomento
de la Investigación Científica y Técnica de Excelencia*, project reference MAT2015-65011-P.

## Author Contributions

The manuscript
was written through contributions of all authors. All authors have
given approval to the final version of the manuscript.

The authors
declare no competing financial interest.

## References

Levin M.
Endogenous
bioelectrical networks store non-genetic patterning information during
development and regeneration. J. Physiol.
2014, 592, 2295–2305. 10.1113/jphysiol.2014.271940.Mathews J.; Levin M.
Gap junctional signaling
in pattern regulation: Physiological network
connectivity instructs growth and form. Dev.
Neurobiol.
2017, 77, 643–673. 10.1002/dneu.22405.Levin M.; Pezzulo G.; Finkelstein J. M.
Endogenous
Bioelectric Signaling
Networks: Exploiting Voltage Gradients for Control of Growth and Form. Annu. Rev. Biomed. Eng.
2017, 19, 353–387. 10.1146/annurev-bioeng-071114-040647.Durant F.; Morokuma J.; Fields C.; Williams K.; Adams D. S.; Levin M.
Long-Term, Stochastic
Editing of Regenerative Anatomy via Targeting
Endogenous Bioelectric Gradients. Biophys. J.
2017, 112, 2231–2243. 10.1016/j.bpj.2017.04.011.Cao L.; Liu J.; Pu J.; Collinson J. M.; Forrester J. V.; McCaig C. D.
Endogenous bioelectric
currents promote differentiation
of the mammalian lens. J. Cell. Physiol.
2018, 233, 2202–2212. 10.1002/jcp.26074.Sundelacruz S.; Levin M.; Kaplan D. L.
Role of membrane potential in the
regulation of cell proliferation and differentiation. Stem Cell Rev. Rep.
2009, 5, 231–246. 10.1007/s12015-009-9080-2.Yang M.; Brackenbury W. J.
Membrane
potential and cancer progression. Front. Physiol.
2013, 4, 185. 10.3389/fphys.2013.00185.Silver B. B.; Nelson C. M.
The Bioelectric Code: Reprogramming
Cancer and Aging
From the Interface of Mechanical and Chemical Microenvironments. Front. Cell Dev. Biol.
2018, 6, 21. 10.3389/fcell.2018.00021.Sundelacruz S.; Levin M.; Kaplan D. L.
Depolarization
alters phenotype,
maintains plasticity of predifferentiated mesenchymal stem cells. Tissue Eng., Part A
2013, 19, 1889–1908. 10.1089/ten.tea.2012.0425.rev.Pulikkathodi A. K.; Sarangadharan I.; Chen Y.-H.; Lee G.-Y.; Chyi J.-I.; Lee G.-B.; Wang Y. L.
Dynamic monitoring of transmembrane
potential changes: a study of ion channels using an electrical double
layer-gated FET biosensor. Lab Chip
2018, 18, 1047–1056. 10.1039/c7lc01305a.Warren E. A. K.; Payne C. K.
Cellular binding of nanoparticles disrupts the membrane
potential. RSC Adv.
2015, 5, 13660–13666. 10.1039/c4ra15727c.Shin E. H.; Li Y.; Kumar U.; Sureka H. V.; Zhang X.; Payne C. K.
Membrane
potential mediates the cellular binding of nanoparticles. Nanoscale
2013, 5, 5879–5886. 10.1039/c3nr01667f.Jayaram D. T.; Luo Q.; Thourson S. B.; Finlay A. H.; Payne C. K.
Controlling the
Resting Membrane Potential of Cells with Conducting Polymer Microwires. Small
2017, 13, 1700789. 10.1002/smll.201700789.Levin M.
Reprogramming
cells and tissue patterning via bioelectrical pathways: molecular
mechanisms and biomedical opportunities. Wiley
Interdiscip. Rev.: Syst. Biol. Med.
2013, 5, 657–676. 10.1002/wsbm.1236.Paré J.-F.; Martyniuk C. J.; Levin M.
Bioelectric regulation of innate
immune system function in regenerating and intact Xenopus laevis. Regener. Med.
2017, 2, 15. 10.1038/s41536-017-0019-y.Chernet B. T.; Adams D. S.; Lobikin M.; Levin M.
Use of genetically
encoded, light gated ion translocators to control tumorigenesis. Oncotarget
2016, 7, 19575–19588. 10.18632/oncotarget.8036.Cervera J.; Meseguer S.; Mafe S.
The interplay
between genetic and
bioelectrical signaling permits a spatial regionalisation of membrane
potentials in model multicellular ensembles. Sci. Rep.
2016, 6, 35201. 10.1038/srep35201.Pietak A.; Levin M.
Bioelectric gene and reaction networks: computational modelling of
genetic, biochemical and bioelectrical dynamics in pattern regulation. J. R. Soc., Interface
2017, 14, 20170425. 10.1098/rsif.2017.0425.Cervera J.; Pietak A.; Levin M.; Mafe S.
Bioelectrical coupling
in multicellular domains regulated by gap junctions: a conceptual
approach. Bioelectrochemistry
2018, 123, 45–61. 10.1016/j.bioelechem.2018.04.013.Pereda A. E.
Electrical
synapses and their functional interactions with chemical synapses. Nat. Rev. Neurosci.
2014, 15, 250–263. 10.1038/nrn3708.Rocha P. R. F.; Schlett P.; Schneider L.; Dröge M.; Mailänder V.; Gomes H. L.; Blom P. W. M.; de
Leeuw D. M.
Low frequency electric current noise in glioma cell
populations. J. Mater. Chem. B
2015, 3, 5035–5039. 10.1039/c5tb00144g.Prindle A.; Liu J.; Asally M.; Ly S.; Garcia-Ojalvo J.; Süel G. M.
Ion channels enable electrical communication in bacterial
communities. Nature
2015, 527, 59–63. 10.1038/nature15709.Liu J.; Martinez-Corral R.; Prindle A.; Lee D.-y. D.; Larkin J.; Gabalda-Sagarra M.; Garcia-Ojalvo J.; Süel G. M.
Coupling
between distant biofilms and emergence of nutrient time-sharing. Science
2017, 356, 638–642. 10.1126/science.aah4204.Fahrenbach J. P.; Mejia-Alvarez R.; Banach K.
The relevance of non-excitable cells
for cardiac pacemaker function. J. Physiol.
2007, 585, 565–578. 10.1113/jphysiol.2007.144121.Hraha T. H.; Westacott M. J.; Pozzoli M.; Notary A. M.; McClatchey P. M.; Benninger R. K. P.
Phase Transitions in the Multi-cellular Regulatory
Behavior of Pancreatic Islet Excitability. PLoS
Comput. Biol.
2014, 10, e1003819. 10.1371/journal.pcbi.1003819.Xenopus
laevisZhdanov V. P.
Three generic
bistable scenarios of the interplay of voltage pulses and gene expression
in neurons. Neural Network.
2013, 44, 51–63. 10.1016/j.neunet.2013.02.004.Golowasch J.; Bose A.; Guan Y.; Salloum D.; Roeser A.; Nadim F.
A balance of outward and linear inward
ionic currents is required
for generation of slow-wave oscillations. J.
Neurophysiol.
2017, 118, 1092–1104. 10.1152/jn.00240.2017.McNamara H. M.; Zhang H.; Werley C. A.; Cohen A. E.
Optically Controlled
Oscillators in an Engineered Bioelectric Tissue. Phys. Rev. X
2016, 6, 031001. 10.1103/physrevx.6.031001.Chernet B. T.; Levin M.
Transmembrane voltage
potential is an essential cellular parameter
for the detection and control of tumor development in a Xenopus model. Dis. Models Mech.
2013, 6, 595–607. 10.1242/dmm.010835.Bates E.
Ion channels
in development and cancer. Annu. Rev. Cell Dev.
Biol.
2015, 31, 231–247. 10.1146/annurev-cellbio-100814-125338.Hille B.Ion Channels of Excitable
Membranes, 3rd ed.; Sinauer
Associates: Sunderland, 1992; pp 7–37.Cervera J.; Manzanares J. A.; Mafe S.
Cell-cell bioelectrical interactions
and local heterogeneities in genetic networks: a model for the stabilization
of single-cell states and multicellular oscillations. Phys. Chem. Chem. Phys.
2018, 20, 9343–9354. 10.1039/c8cp00648b.Jalili M.
Network biology:
Describing biological systems by complex networks. Phys. Life Rev.
2018, 24, 159–161. 10.1016/j.plrev.2017.12.003.Cervera J.; Alcaraz A.; Mafe S.
Bioelectrical
signals and ion channels
in the modeling of multicellular patterns and cancer biophysics. Sci. Rep.
2016, 6, 20403. 10.1038/srep20403.Kirkton R. D.; Bursac N.
Engineering biosynthetic
excitable tissues from unexcitable
cells for electrophysiological and cell therapy studies. Nat. Commun.
2011, 2, 300. 10.1038/ncomms1302.Djamgoz M. B. A.
Biophysics
of cancer: cellular excitability “CELEX” hypothesis
of metastasis. J. Clin. Exp. Oncol.
2014, 3, 005. 10.4172/2324-9110.s1-005.Cervera J.; Alcaraz A.; Mafe S.
Membrane Potential
Bistability in
Nonexcitable Cells as Described by Inward and Outward Voltage-Gated
Ion Channels. J. Phys. Chem. B
2014, 118, 12444–12450. 10.1021/jp508304h.Law R.; Levin M.
Bioelectric memory: modeling resting potential bistability in amphibian
embryos and mammalian cells. Theor. Biol. Med.
Modell.
2015, 12, 22. 10.1186/s12976-015-0019-9.Linsdell P.; Moody W. J.
Na+ channel mis-expression
accelerates K+ channel development
in embryonic Xenopus laevis skeletal muscle. J. Physiol.
1994, 480, 405–410. 10.1113/jphysiol.1994.sp020370.Emmons-Bell M.; Durant F.; Hammelman J.; Bessonov N.; Volpert V.; Morokuma J.; Pinet K.; Adams D.; Pietak A.; Lobo D.; Levin M.
Gap junctional
blockade stochastically
induces different species-specific head anatomies in genetically wild-type
Girardia dorotocephala flatworms. Int. J. Mol.
Sci.
2015, 16, 27865–27896. 10.3390/ijms161126065.Verdiá-Báguena C.; Queralt-Martín M.; Aguilella V. M.; Alcaraz A.
Protein Ion Channels as Molecular Ratchets. Switchable
Current Modulation in Outer Membrane Protein F Porin Induced by Millimolar
La3+ Ions. J. Phys. Chem. C
2012, 116, 6537–6542. 10.1021/jp210790r.Tiana G.; Krishna S.; Pigolotti S.; Jensen M. H.; Sneppen K.
Oscillations
and temporal signalling in cells. Phys. Biol.
2007, 4, R1–R17. 10.1088/1478-3975/4/2/r01.Bolouri H.; Davidson E. H.
Modeling transcriptional
regulatory networks. BioEssays
2002, 24, 1118–1129. 10.1002/bies.10189.Zhdanov V. P.
Kinetic
models of gene expression including non-coding RNAs. Phys. Rep.
2011, 500, 1–42. 10.1016/j.physrep.2010.12.002.Baigent S.; Stark J.; Warner A.
Modelling
the effect of gap junction
nonlinearities in systems of coupled cells. J. Theor. Biol.
1997, 186, 223–239. 10.1006/jtbi.1996.0351.Alberts B., Johnson A., Lewis J., Raff M., Roberts K., Walter P.. Molecular
Biology of the Cell, 4th ed.; Garland Science: New York, 2002; pp 633–635.Mesnil M.; Crespin S.; Avanzo J.-L.; Zaidan-Dagli M.-L.
Defective
gap junctional intercellular communication in the carcinogenic process. Biochim. Biophys. Acta
2005, 1719, 125–145. 10.1016/j.bbamem.2005.11.004.Cervera J.; Meseguer S.; Mafe S.
MicroRNA Intercellular
Transfer and
Bioelectrical Regulation of Model Multicellular Ensembles by the Gap
Junction Connectivity. J. Phys. Chem. B
2017, 121, 7602–7613. 10.1021/acs.jpcb.7b04774.Huang X.; Jan L. Y.
Targeting potassium channels in cancer. J. Cell Biol.
2014, 206, 151–162. 10.1083/jcb.201404136.O’Leary T.; Williams A. H.; Franci A.; Marder E.
Cell types, network
homeostasis, and pathological compensation from a biologically plausible
ion channel expression model. Neuron
2014, 82, 809–821. 10.1016/j.neuron.2014.04.002.Calabrese R. L.
Channeling
the central dogma. Neuron
2014, 82, 725–727. 10.1016/j.neuron.2014.05.008.Soto A. M.; Sonnenschein C.
The tissue organization field theory
of cancer: A testable
replacement for the somatic mutation theory. Bioessays
2011, 33, 332–340. 10.1002/bies.201100025.Banerjee D.
Connexin’s
connection in breast cancer growth and progression. Int. J. Cell Biol.
2016, 2016, 9025905. 10.1155/2016/9025905.Pai V. P.; Lemire J. M.; Chen Y.; Lin G.; Levin M.
Local and
long-range endogenous resting potential gradients antagonistically
regulate apoptosis and proliferation in the embryonic CNS. Int. J. Dev. Biol.
2015, 59, 327–340. 10.1387/ijdb.150197ml.Chernet B. T.; Levin M.
Transmembrane voltage
potential of somatic cells controls oncogene-mediated
tumorigenesis at long-range. Oncotarget
2014, 5, 3287–3306. 10.18632/oncotarget.1935.Isomura A.; Kageyama R.
Ultradian oscillations and pulses:
coordinating cellular
responses and cell fate decisions. Development
2014, 141, 3627–3636. 10.1242/dev.104497.Deneke V. E.; Di Talia S.
Chemical waves in cell and developmental biology. J. Cell Biol.
2018, 217, 1193–1204. 10.1083/jcb.201701158.Macfelda K.; Kapeller B.; Holly A.; Podesser B. K.; Losert U.; Brandes K.; Goettel P.; Mueller J.
Bioelectrical signals
improve cardiac function and modify gene expression of extracellular
matrix components. ESC Heart Fail.
2017, 4, 291–300. 10.1002/ehf2.12169.Miller E. W.
Small molecule
fluorescent voltage indicators for studying membrane potential. Curr. Opin. Chem. Biol.
2016, 33, 74–80. 10.1016/j.cbpa.2016.06.003.Krüger J.; Bohrmann J.
Bioelectric patterning
during oogenesis: stage-specific
distribution of membrane potentials, intracellular pH and ion-transport
mechanisms in Drosophila ovarian follicles. BMC Dev. Biol.
2015, 15, 1. 10.1186/s12861-015-0051-3.Lin S.-Z.; Li B.; Lan G.; Feng X.-Q.
Activation and synchronization of
the oscillatory morphodynamics in multicellular monolayer. Proc. Natl. Acad. Sci. U.S.A.
2017, 114, 8157–8162. 10.1073/pnas.1705492114.

## Bibliography

- {{cite key="ref1" doi="10.1113/jphysiol.2014.271940" pmid="24882814" text="ref1"}}  (2014). Levin M.
Endogenous
bioelectrical networks store non-genetic patterning information during
development and regeneration. J. Physiol.
2014, 592, 2295–2305. 10.1113/jphysiol.2014.271940.
- {{cite key="ref2" doi="10.1002/dneu.22405" pmid="27265625" text="ref2"}}  (2017). Mathews J.; Levin M.
Gap junctional signaling
in pattern regulation: Physiological network
connectivity instructs growth and form. Dev.
Neurobiol.
2017, 77, 643–673. 10.1002/dneu.22405.
- {{cite key="ref3" doi="10.1146/annurev-bioeng-071114-040647" pmid="28633567" text="ref3"}}  (2017). Levin M.; Pezzulo G.; Finkelstein J. M.
Endogenous
Bioelectric Signaling
Networks: Exploiting Voltage Gradients for Control of Growth and Form. Annu. Rev. Biomed. Eng.
2017, 19, 353–387. 10.1146/annurev-bioeng-071114-040647.
- {{cite key="ref4" doi="10.1016/j.bpj.2017.04.011" pmid="28538159" text="ref4"}}  (2017). Durant F.; Morokuma J.; Fields C.; Williams K.; Adams D. S.; Levin M.
Long-Term, Stochastic
Editing of Regenerative Anatomy via Targeting
Endogenous Bioelectric Gradients. Biophys. J.
2017, 112, 2231–2243. 10.1016/j.bpj.2017.04.011.
- {{cite key="ref5" doi="10.1002/jcp.26074" pmid="28661005" text="ref5"}}  (2018). Cao L.; Liu J.; Pu J.; Collinson J. M.; Forrester J. V.; McCaig C. D.
Endogenous bioelectric
currents promote differentiation
of the mammalian lens. J. Cell. Physiol.
2018, 233, 2202–2212. 10.1002/jcp.26074.
- {{cite key="ref6" doi="10.1007/s12015-009-9080-2" pmid="19562527" text="ref6"}}  (2009). Sundelacruz S.; Levin M.; Kaplan D. L.
Role of membrane potential in the
regulation of cell proliferation and differentiation. Stem Cell Rev. Rep.
2009, 5, 231–246. 10.1007/s12015-009-9080-2.
- {{cite key="ref7" doi="10.3389/fphys.2013.00185" pmid="23882223" text="ref7"}}  (2013). Yang M.; Brackenbury W. J.
Membrane
potential and cancer progression. Front. Physiol.
2013, 4, 185. 10.3389/fphys.2013.00185.
- {{cite key="ref8" doi="10.3389/fcell.2018.00021" pmid="29560350" text="ref8"}}  (2018). Silver B. B.; Nelson C. M.
The Bioelectric Code: Reprogramming
Cancer and Aging
From the Interface of Mechanical and Chemical Microenvironments. Front. Cell Dev. Biol.
2018, 6, 21. 10.3389/fcell.2018.00021.
- {{cite key="ref9" doi="10.1089/ten.tea.2012.0425.rev" pmid="23738690" text="ref9"}}  (2013). Sundelacruz S.; Levin M.; Kaplan D. L.
Depolarization
alters phenotype,
maintains plasticity of predifferentiated mesenchymal stem cells. Tissue Eng., Part A
2013, 19, 1889–1908. 10.1089/ten.tea.2012.0425.rev.
- {{cite key="ref10" doi="10.1039/c7lc01305a" pmid="29488525" text="ref10"}}  (2018). Pulikkathodi A. K.; Sarangadharan I.; Chen Y.-H.; Lee G.-Y.; Chyi J.-I.; Lee G.-B.; Wang Y. L.
Dynamic monitoring of transmembrane
potential changes: a study of ion channels using an electrical double
layer-gated FET biosensor. Lab Chip
201
- {{cite key="ref11" doi="10.1039/c4ra15727c" pmid="25685328" text="ref11"}}  (2015). Warren E. A. K.; Payne C. K.
Cellular binding of nanoparticles disrupts the membrane
potential. RSC Adv.
2015, 5, 13660–13666. 10.1039/c4ra15727c.
- {{cite key="ref12" doi="10.1039/c3nr01667f" pmid="23698734" text="ref12"}}  (2013). Shin E. H.; Li Y.; Kumar U.; Sureka H. V.; Zhang X.; Payne C. K.
Membrane
potential mediates the cellular binding of nanoparticles. Nanoscale
2013, 5, 5879–5886. 10.1039/c3nr01667f.
- {{cite key="ref13" doi="10.1002/smll.201700789" pmid="28556571" text="ref13"}}  (2017). Jayaram D. T.; Luo Q.; Thourson S. B.; Finlay A. H.; Payne C. K.
Controlling the
Resting Membrane Potential of Cells with Conducting Polymer Microwires. Small
2017, 13, 1700789. 10.1002/smll.201700789.
- {{cite key="ref14" doi="10.1002/wsbm.1236" pmid="23897652" text="ref14"}}  (2013). Levin M.
Reprogramming
cells and tissue patterning via bioelectrical pathways: molecular
mechanisms and biomedical opportunities. Wiley
Interdiscip. Rev.: Syst. Biol. Med.
2013, 5, 657–676. 10.1002/wsbm.1236.
- {{cite key="ref15" doi="10.1038/s41536-017-0019-y" pmid="29302351" text="ref15"}}  (2017). Paré J.-F.; Martyniuk C. J.; Levin M.
Bioelectric regulation of innate
immune system function in regenerating and intact Xenopus laevis. Regener. Med.
2017, 2, 15. 10.1038/s41536-017-0019-y.
- {{cite key="ref16" doi="10.18632/oncotarget.8036" pmid="26988909" text="ref16"}}  (2016). Chernet B. T.; Adams D. S.; Lobikin M.; Levin M.
Use of genetically
encoded, light gated ion translocators to control tumorigenesis. Oncotarget
2016, 7, 19575–19588. 10.18632/oncotarget.8036.
- {{cite key="ref17" doi="10.1038/srep35201" pmid="27731412" text="ref17"}}  (2016). Cervera J.; Meseguer S.; Mafe S.
The interplay
between genetic and
bioelectrical signaling permits a spatial regionalisation of membrane
potentials in model multicellular ensembles. Sci. Rep.
2016, 6, 35201. 10.1038/srep35201.
- {{cite key="ref18" doi="10.1098/rsif.2017.0425" pmid="28954851" text="ref18"}}  (2017). Pietak A.; Levin M.
Bioelectric gene and reaction networks: computational modelling of
genetic, biochemical and bioelectrical dynamics in pattern regulation. J. R. Soc., Interface
2017, 14, 20170425. 10.1098/rsif.2017.0425.
- {{cite key="ref19" doi="10.1016/j.bioelechem.2018.04.013" pmid="29723806" text="ref19"}}  (2018). Cervera J.; Pietak A.; Levin M.; Mafe S.
Bioelectrical coupling
in multicellular domains regulated by gap junctions: a conceptual
approach. Bioelectrochemistry
2018, 123, 45–61. 10.1016/j.bioelechem.2018.04.013.
- {{cite key="ref20" doi="10.1038/nrn3708" pmid="24619342" text="ref20"}}  (2014). Pereda A. E.
Electrical
synapses and their functional interactions with chemical synapses. Nat. Rev. Neurosci.
2014, 15, 250–263. 10.1038/nrn3708.
- {{cite key="ref21" doi="10.1039/c5tb00144g" pmid="32262456" text="ref21"}}  (2015). Rocha P. R. F.; Schlett P.; Schneider L.; Dröge M.; Mailänder V.; Gomes H. L.; Blom P. W. M.; de
Leeuw D. M.
Low frequency electric current noise in glioma cell
populations. J. Mater. Chem. B
2015, 3, 5035–5039. 10.1039/c5tb00144g.
- {{cite key="ref22" doi="10.1038/nature15709" pmid="26503040" text="ref22"}}  (2015). Prindle A.; Liu J.; Asally M.; Ly S.; Garcia-Ojalvo J.; Süel G. M.
Ion channels enable electrical communication in bacterial
communities. Nature
2015, 527, 59–63. 10.1038/nature15709.
- {{cite key="ref23" doi="10.1126/science.aah4204" pmid="28386026" text="ref23"}}  (2017). Liu J.; Martinez-Corral R.; Prindle A.; Lee D.-y. D.; Larkin J.; Gabalda-Sagarra M.; Garcia-Ojalvo J.; Süel G. M.
Coupling
between distant biofilms and emergence of nutrient time-sharing. Science
2017, 356, 638–642. 10.1126/science.aah4204.
- {{cite key="ref24" doi="10.1113/jphysiol.2007.144121" pmid="17932143" text="ref24"}}  (2007). Fahrenbach J. P.; Mejia-Alvarez R.; Banach K.
The relevance of non-excitable cells
for cardiac pacemaker function. J. Physiol.
2007, 585, 565–578. 10.1113/jphysiol.2007.144121.
- {{cite key="ref25" doi="10.1371/journal.pcbi.1003819" pmid="25188228" text="ref25"}}  (2014). Hraha T. H.; Westacott M. J.; Pozzoli M.; Notary A. M.; McClatchey P. M.; Benninger R. K. P.
Phase Transitions in the Multi-cellular Regulatory
Behavior of Pancreatic Islet Excitability. PLoS
Comput. Biol.
2014, 10, e1003819. 10.1371/journa
- {{cite key="ref26" doi="10.3389/fphys.2014.00519" pmid="25646081" text="ref26"}}  (2015). Chernet B. T.; Fields C.; Levin M.
Long-range
gap junctional signaling
controls oncogene-mediated tumorigenesis in Xenopus
laevis embryos. Front. Physiol.
2015, 5, 519. 10.3389/fphys.2014.00519.
- {{cite key="ref27" doi="10.1016/j.neunet.2013.02.004" pmid="23567542" text="ref27"}}  (2013). Zhdanov V. P.
Three generic
bistable scenarios of the interplay of voltage pulses and gene expression
in neurons. Neural Network.
2013, 44, 51–63. 10.1016/j.neunet.2013.02.004.
- {{cite key="ref28" doi="10.1152/jn.00240.2017" pmid="28539398" text="ref28"}}  (2017). Golowasch J.; Bose A.; Guan Y.; Salloum D.; Roeser A.; Nadim F.
A balance of outward and linear inward
ionic currents is required
for generation of slow-wave oscillations. J.
Neurophysiol.
2017, 118, 1092–1104. 10.1152/jn.00240.2017.
- {{cite key="ref29" doi="10.1103/physrevx.6.031001" text="ref29"}}  (2016). McNamara H. M.; Zhang H.; Werley C. A.; Cohen A. E.
Optically Controlled
Oscillators in an Engineered Bioelectric Tissue. Phys. Rev. X
2016, 6, 031001. 10.1103/physrevx.6.031001.
- {{cite key="ref30" doi="10.1242/dmm.010835" pmid="23471912" text="ref30"}}  (2013). Chernet B. T.; Levin M.
Transmembrane voltage
potential is an essential cellular parameter
for the detection and control of tumor development in a Xenopus model. Dis. Models Mech.
2013, 6, 595–607. 10.1242/dmm.010835.
- {{cite key="ref31" doi="10.1146/annurev-cellbio-100814-125338" pmid="26566112" text="ref31"}}  (2015). Bates E.
Ion channels
in development and cancer. Annu. Rev. Cell Dev.
Biol.
2015, 31, 231–247. 10.1146/annurev-cellbio-100814-125338.
- {{cite key="ref32" text="ref32"}}  (1992). Hille B.Ion Channels of Excitable
Membranes, 3rd ed.; Sinauer
Associates: Sunderland, 1992; pp 7–37.
- {{cite key="ref33" doi="10.1039/c8cp00648b" pmid="29564429" text="ref33"}}  (2018). Cervera J.; Manzanares J. A.; Mafe S.
Cell-cell bioelectrical interactions
and local heterogeneities in genetic networks: a model for the stabilization
of single-cell states and multicellular oscillations. Phys. Chem. Chem. Phys.
2018, 20,
- {{cite key="ref34" doi="10.1016/j.plrev.2017.12.003" pmid="29276144" text="ref34"}}  (2018). Jalili M.
Network biology:
Describing biological systems by complex networks. Phys. Life Rev.
2018, 24, 159–161. 10.1016/j.plrev.2017.12.003.
- {{cite key="ref35" doi="10.1038/srep20403" pmid="26841954" text="ref35"}}  (2016). Cervera J.; Alcaraz A.; Mafe S.
Bioelectrical
signals and ion channels
in the modeling of multicellular patterns and cancer biophysics. Sci. Rep.
2016, 6, 20403. 10.1038/srep20403.
- {{cite key="ref36" doi="10.1038/ncomms1302" pmid="21556054" text="ref36"}}  (2011). Kirkton R. D.; Bursac N.
Engineering biosynthetic
excitable tissues from unexcitable
cells for electrophysiological and cell therapy studies. Nat. Commun.
2011, 2, 300. 10.1038/ncomms1302.
- {{cite key="ref37" doi="10.4172/2324-9110.s1-005" text="ref37"}}  (2014). Djamgoz M. B. A.
Biophysics
of cancer: cellular excitability “CELEX” hypothesis
of metastasis. J. Clin. Exp. Oncol.
2014, 3, 005. 10.4172/2324-9110.s1-005.
- {{cite key="ref38" doi="10.1021/jp508304h" pmid="25286866" text="ref38"}}  (2014). Cervera J.; Alcaraz A.; Mafe S.
Membrane Potential
Bistability in
Nonexcitable Cells as Described by Inward and Outward Voltage-Gated
Ion Channels. J. Phys. Chem. B
2014, 118, 12444–12450. 10.1021/jp508304h.
- {{cite key="ref39" doi="10.1186/s12976-015-0019-9" pmid="26472354" text="ref39"}}  (2015). Law R.; Levin M.
Bioelectric memory: modeling resting potential bistability in amphibian
embryos and mammalian cells. Theor. Biol. Med.
Modell.
2015, 12, 22. 10.1186/s12976-015-0019-9.
- {{cite key="ref40" doi="10.1113/jphysiol.1994.sp020370" pmid="7869255" text="ref40"}}  (1994). Linsdell P.; Moody W. J.
Na+ channel mis-expression
accelerates K+ channel development
in embryonic Xenopus laevis skeletal muscle. J. Physiol.
1994, 480, 405–410. 10.1113/jphysiol.1994.sp020370.
- {{cite key="ref41" doi="10.3390/ijms161126065" pmid="26610482" text="ref41"}}  (2015). Emmons-Bell M.; Durant F.; Hammelman J.; Bessonov N.; Volpert V.; Morokuma J.; Pinet K.; Adams D.; Pietak A.; Lobo D.; Levin M.
Gap junctional
blockade stochastically
induces different species-specific head anatomies in genetically wild-typ
- {{cite key="ref42" doi="10.1021/jp210790r" text="ref42"}}  (2012). Verdiá-Báguena C.; Queralt-Martín M.; Aguilella V. M.; Alcaraz A.
Protein Ion Channels as Molecular Ratchets. Switchable
Current Modulation in Outer Membrane Protein F Porin Induced by Millimolar
La3+ Ions. J. Phys. Chem. C
2012, 116, 6537–
- {{cite key="ref43" doi="10.1088/1478-3975/4/2/r01" pmid="17664651" text="ref43"}}  (2007). Tiana G.; Krishna S.; Pigolotti S.; Jensen M. H.; Sneppen K.
Oscillations
and temporal signalling in cells. Phys. Biol.
2007, 4, R1–R17. 10.1088/1478-3975/4/2/r01.
- {{cite key="ref44" doi="10.1002/bies.10189" pmid="12447977" text="ref44"}}  (2002). Bolouri H.; Davidson E. H.
Modeling transcriptional
regulatory networks. BioEssays
2002, 24, 1118–1129. 10.1002/bies.10189.
- {{cite key="ref45" doi="10.1016/j.physrep.2010.12.002" text="ref45"}}  (2011). Zhdanov V. P.
Kinetic
models of gene expression including non-coding RNAs. Phys. Rep.
2011, 500, 1–42. 10.1016/j.physrep.2010.12.002.
- {{cite key="ref46" doi="10.1006/jtbi.1996.0351" text="ref46"}}  (1997). Baigent S.; Stark J.; Warner A.
Modelling
the effect of gap junction
nonlinearities in systems of coupled cells. J. Theor. Biol.
1997, 186, 223–239. 10.1006/jtbi.1996.0351.
- {{cite key="ref47" text="ref47"}}  (2002). Alberts B., Johnson A., Lewis J., Raff M., Roberts K., Walter P.. Molecular
Biology of the Cell, 4th ed.; Garland Science: New York, 2002; pp 633–635.
- {{cite key="ref48" doi="10.1016/j.bbamem.2005.11.004" pmid="16359943" text="ref48"}}  (2005). Mesnil M.; Crespin S.; Avanzo J.-L.; Zaidan-Dagli M.-L.
Defective
gap junctional intercellular communication in the carcinogenic process. Biochim. Biophys. Acta
2005, 1719, 125–145. 10.1016/j.bbamem.2005.11.004.
- {{cite key="ref49" doi="10.1021/acs.jpcb.7b04774" pmid="28714698" text="ref49"}}  (2017). Cervera J.; Meseguer S.; Mafe S.
MicroRNA Intercellular
Transfer and
Bioelectrical Regulation of Model Multicellular Ensembles by the Gap
Junction Connectivity. J. Phys. Chem. B
2017, 121, 7602–7613. 10.1021/acs.jpcb.7b04774.
- {{cite key="ref50" doi="10.1083/jcb.201404136" pmid="25049269" text="ref50"}}  (2014). Huang X.; Jan L. Y.
Targeting potassium channels in cancer. J. Cell Biol.
2014, 206, 151–162. 10.1083/jcb.201404136.
- {{cite key="ref51" doi="10.1016/j.neuron.2014.04.002" pmid="24853940" text="ref51"}}  (2014). O’Leary T.; Williams A. H.; Franci A.; Marder E.
Cell types, network
homeostasis, and pathological compensation from a biologically plausible
ion channel expression model. Neuron
2014, 82, 809–821. 10.1016/j.neuron.2014.04.002.
- {{cite key="ref52" doi="10.1016/j.neuron.2014.05.008" pmid="24853932" text="ref52"}}  (2014). Calabrese R. L.
Channeling
the central dogma. Neuron
2014, 82, 725–727. 10.1016/j.neuron.2014.05.008.
- {{cite key="ref53" doi="10.1002/bies.201100025" pmid="21503935" text="ref53"}}  (2011). Soto A. M.; Sonnenschein C.
The tissue organization field theory
of cancer: A testable
replacement for the somatic mutation theory. Bioessays
2011, 33, 332–340. 10.1002/bies.201100025.
- {{cite key="ref54" doi="10.1155/2016/9025905" pmid="27642298" text="ref54"}}  (2016). Banerjee D.
Connexin’s
connection in breast cancer growth and progression. Int. J. Cell Biol.
2016, 2016, 9025905. 10.1155/2016/9025905.
- {{cite key="ref55" doi="10.1387/ijdb.150197ml" pmid="26198142" text="ref55"}}  (2015). Pai V. P.; Lemire J. M.; Chen Y.; Lin G.; Levin M.
Local and
long-range endogenous resting potential gradients antagonistically
regulate apoptosis and proliferation in the embryonic CNS. Int. J. Dev. Biol.
2015, 59, 327–340. 10.1387/ijdb.15
- {{cite key="ref56" doi="10.18632/oncotarget.1935" pmid="24830454" text="ref56"}}  (2014). Chernet B. T.; Levin M.
Transmembrane voltage
potential of somatic cells controls oncogene-mediated
tumorigenesis at long-range. Oncotarget
2014, 5, 3287–3306. 10.18632/oncotarget.1935.
- {{cite key="ref57" doi="10.1242/dev.104497" pmid="25249457" text="ref57"}}  (2014). Isomura A.; Kageyama R.
Ultradian oscillations and pulses:
coordinating cellular
responses and cell fate decisions. Development
2014, 141, 3627–3636. 10.1242/dev.104497.
- {{cite key="ref58" doi="10.1083/jcb.201701158" pmid="29317529" text="ref58"}}  (2018). Deneke V. E.; Di Talia S.
Chemical waves in cell and developmental biology. J. Cell Biol.
2018, 217, 1193–1204. 10.1083/jcb.201701158.
- {{cite key="ref59" doi="10.1002/ehf2.12169" pmid="28772035" text="ref59"}}  (2017). Macfelda K.; Kapeller B.; Holly A.; Podesser B. K.; Losert U.; Brandes K.; Goettel P.; Mueller J.
Bioelectrical signals
improve cardiac function and modify gene expression of extracellular
matrix components. ESC Heart Fail.
2017, 4, 291–300
- {{cite key="ref60" doi="10.1016/j.cbpa.2016.06.003" pmid="27318561" text="ref60"}}  (2016). Miller E. W.
Small molecule
fluorescent voltage indicators for studying membrane potential. Curr. Opin. Chem. Biol.
2016, 33, 74–80. 10.1016/j.cbpa.2016.06.003.
- {{cite key="ref61" doi="10.1186/s12861-015-0051-3" pmid="25591552" text="ref61"}}  (2015). Krüger J.; Bohrmann J.
Bioelectric patterning
during oogenesis: stage-specific
distribution of membrane potentials, intracellular pH and ion-transport
mechanisms in Drosophila ovarian follicles. BMC Dev. Biol.
2015, 15, 1. 10.1186/s12861-01
- {{cite key="ref62" doi="10.1073/pnas.1705492114" pmid="28716911" text="ref62"}}  (2017). Lin S.-Z.; Li B.; Lan G.; Feng X.-Q.
Activation and synchronization of
the oscillatory morphodynamics in multicellular monolayer. Proc. Natl. Acad. Sci. U.S.A.
2017, 114, 8157–8162. 10.1073/pnas.1705492114.
