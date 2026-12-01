## Abstract

We have explored a simple model for the multicellular interplay between bioelectricity and protein transcription using a top-down perspective that offers new insights complementary to the commonly used bottom-up descriptions. We model the non-excitable cell bioelectrical representation of the external environment, including the neighboring cells, using voltage-gated ion channels and intercellular junctions. The simulations make three predictions: ( i ) shifts in membrane potential allow transitions between gene expression states, ( ii ) in the case of different cell potential-gated transcriptions, depolarized cells cannot control the distinct gene expressions as effectively as polarized cells, and ( iii ) community effects should permit to extend the single-cell control to the multicellular level. Because the spatio-temporal distributions of instructive signaling ions and molecules depend on the local electric potentials, different multicellular potentials correlate with distinct downstream gene expression patterns. A central cell is able to measure the number of neighboring cells and learn their bioelectrical state from the downward-induced membrane potential changes, which suggests that multiscale bioelectricity can operate as a top-down mechanism in development and regeneration.

### Similar content being viewed by others

### Bioelectric signalling: mechanisms, biological functions, diseases, diagnosis and therapy

### Multicellular adaptation to electrophysiological perturbations analyzed by deterministic and stochastic bioelectrical models

### Shaping the composition of the mitochondrial outer membrane

### Explore related subjects

- Biophysics

- Cell biology

- Computational biology and bioinformatics

- Neuroscience

- Physics

- Systems biology

- Electrically-Directed Cell Motility and Migration

## Introduction

In biological phenomena, causation is commonly analyzed from the parts to the whole. However, in a complementary but rather controversial metaphor, top-down or downward causation (DC) has been cited when higher-level effects appear to influence lower-level cellular states and functions; see Refs 1 , 2 and references therein. Here, we have considered a simple model for the interplay between bioelectricity and transcription in non-excitable cells that explores a top-down perspective. To this end, we invoke an experimentally based model of bioelectrical adaptive transcription that involves feedbacks at multiple size scales, emphasizing the central biological role of the cell 3 .

The understanding of multicellular patterns and bio-fields 4 , 5 can benefit from descriptions at scales higher than the underlying molecular events because a top-down control offers new opportunities for external actions. In particular, multiscale bioelectricity constitutes a high-level spatial scale control node that expands from the subcellular membrane potentials of organelles such as lysosomes and mitochondria to the spatio-temporal patterns of multicellular potentials characteristic of development and regeneration 4 . We consider here the coupling between bioelectricity and the transcription of two model proteins. To this end, we operationally describe the internal cell representation of the external environment, including the neighboring cells, using voltage-gated ion channels and intercellular junctions. This bioelectrically-centered model 5 is complementary to traditional descriptions focused on biochemical networks and biomechanical fields.

The membrane potential V , defined as the electrical potential difference between the cell inside and the external microenvironment, is central to metabolic, osmotic, developmental, and regeneration phenomena 6 , 7 , 8 , 9 , 10 , 11 , 12 , 13 , 14 , 15 , 16 . In particular, instructive polarized (high absolute value of the negative cell potential V ) and depolarized (low absolute value of V ) physiological windows are experimentally observed 4 , 7 , 17 , 18 , 19 . While crucial information of the body plan resides within the DNA as a basic single-cell language for making proteins, multicellular potentials can transduce short-term bioelectrical information into long-term transcriptional processes because of the coupling of the signaling ions and molecules concentrations with the local electric potentials 4 , 5 , 7 . In this way, the spatio-temporal patterns of cell potentials can provide downstream biochemical information for the establishment of different morphological regions 4 , 5 , 15 , 16 , 20 . Experimentally, voltage-sensitive dyes 15 , 21 make evident that different anterior–posterior morphologies can result from changes in the axial electric potential 4 , 15 , 20 regulated by ion channels and intercellular gap junctions. Moreover, controlled alterations of channels and junctions can result in phenotype changes 4 , 7 , 20 , 22 . Transcriptional control of mammalian cells by membrane depolarization showing the coupling between bioelectrical and biochemical signals has also been demonstrated in electrogenetic circuits 11 and the role of membrane potential has been described in the onset of embryonic differentiation 12 . In this case, while gene expression is mediated by intracellular signal transducers and biochemical pathways, bioelectricity can also influence the timing of pluripotency genes.

The above experimental facts suggest that top-down effects reflect not only the role of the whole cell state on subcellular basic processes but also the multicellular regulation of the cell state itself on the basis of the feedback between bioelectrical and transcriptional processes 4 , 5 . In these processes, top-down phenomena arises when a central cell identifies an environmental change and uses it to tune its individual state. Recently, we have described how a multicellular aggregate could adapt to environmental toxicity by means of the feedback between the cell membrane potential and downstream biochemical processes 23 . We consider now the effects that the upper-scale multicellular cell potentials may provoke on the lower-scale cellular transcription following the virtual processes of Fig. 1 a and b. In our model a simple component, the initially depolarized or polarized central cell, can iterate its state with time in response to a collectively computed macroscopic property, the polarized or depolarized potentials of the neighboring cells forming the multicellular aggregate. Thus, the central cell can detect the states of neighboring cells from the induced membrane potential changes that eventually impact on the protein transcription rates. Our bioelectrical model involves top-down and bottom-up mechanisms schematically shown in Fig. 1 c.

( a ) Scheme of the multicellular aggregate composed of a central cell and n neighboring cells. At time t = 0 the central cell is in a depolarized state ( blue ) characterized by a low absolute value \(\left| V \right|\) of the negative membrane potential V while the neighboring cells are in a polarized state ( red ) characterized by high \(\left| V \right|\) . At t > 0, the intercellular connectivity is established ( arrow ), allowing the polarized neighboring cells to repolarize the central cell. The expressions of two proteins A and B are coupled through the cell potential V . Because of the different regulations assumed for the V -dependent transcriptional rates of proteins A and B, the initially similar expression levels and concentrations p A and p B can become distinct after the central cell repolarization. ( b ) In the opposite situation, the central cell would be polarized (high \(\left| V \right|\) ) while the neighboring cells are depolarized (low \(\left| V \right|\) ) at time t = 0. Now, the initially distinct concentrations of proteins A and B can become similar after the central cell depolarization. ( c ) We attempt to frame the interplay between the bioelectrical and biochemical networks using the top-down and bottom-up mechanisms shown in the scheme. These mechanisms are fully described in the model section.

We emphasize that the simulated conditions of Figs. 1 a and b can be physiologically meaningful. In particular, a central cell surrounded by a finite number of normally polarized (depolarized) neighboring cells can still assume a depolarized (polarized) membrane potential when the voltage-gated intercellular connections are sufficiently weak. In particular, it is an experimental fact that relatively small depolarized patches can be surrounded by hyperpolarized extensive regions in development, regeneration, and initial tumorigenesis 4 , 5 .

### Bioelectrical model

The model considers the case of a cell that expresses two generic proteins with opposite functional dependencies of their transcription rates \(r_{m,k} (V)\) on the absolute cell potential \(\left| V \right|\) (Figs. 1 and 2 ), where k = protein A and protein B. In this cell, the voltage-dependent rate of protein A decreases with \(\left| V \right|\) ( negative regulation) while that of protein B increases with \(\left| V \right|\) ( positive regulation). Because of the negative values of the cell potential, \(\left| V \right|\) is equivalent to – V here. In this bioelectrical model, the transcription rates \(r_{m,k} (V)\) can be functions of the cell potential V because the concentrations S k of the respective signaling ions or molecules depend on V , thus providing the feedback between the bioelectric and genetic networks of Fig. 2 . Experimentally, the voltage-gated ion channels of Fig. 2 could be polarizing potassium channels and depolarizing sodium and calcium channels 8 , 9 , 11 , 12 , which are characterized by their rapid conductance responses to changes in the cell membrane potential, thus being central to the cell depolarization and repolarization phenomena that influence protein transcription 4 , 5 , 8 , 11 , 12 . As to the case of signaling ions and molecules, proteins, and transcription factors whose inside levels could be regulated by the cell potential, specific cases are given in References 4 , 5 , 6 , 11 , 12 , 38 . Note here that, while gene expression is also mediated by intracellular signal transducers and biochemical pathways essential to the expression of differentiation factors, bioelectricity may influence also the timing of pluripotency genes 12 .

The bioelectrical and transcriptional feedback for the case of two generic proteins A and B whose transcriptions are modulated by the cell potential V that is regulated in turn by two ion channels of conductances \(G_{dep}\) and \(G_{pol}\) . These additional channel proteins modulate the potential V by attempting to establish the equilibrium potentials potentials \(E_{dep}\) and \(E_{pol}\) characteristic of the depolarized ( dep ) and polarized ( pol ) cell states 5 . Note that that proteins A (− , negative regulation) and B (+, positive regulation) are assumed to have opposite dependencies of their transcription rates on the absolute value \(\left| V \right|\) of the cell potential; see Fig. 1 . In the model, \(S_{{k}}\) are the signaling ion or molecule concentrations and \(S_{{{0,k}}}\) are their reference values, with k = A and B. Because the cell potential V < 0, the absolute value | V | can be replaced by − V . The use of | V | should make it easier to identify the different cell potential regulations, negative or positive, of proteins A and B here.

In Fig. 2 , the transcription and translation of proteins A and B are described by a set of kinetic equations for the mRNA ( m A and m B ) and protein ( p A and p B ) concentrations, respectively. These concentrations are relative numbers defined in terms of absolute reference values that would depend on the system considered. The mRNA transcription ( \(r_{{{m,k}}}^{{}}\) ) and protein translation ( \(r_{{{p,k}}}\) ) rate constants, together with their respective degradation rates ( \(d_{{{m,k}}}\) and \(d_{{{p,k}}}\) ), k = A and B, are effective values for the multiple kinetic steps that may be involved in real cases. In the model, \(r_{{{m,k}}}^{{o}}\) , k = A and B, are reference values for the proteins transcriptional rates. Note that molecular diffusion within the cell is ignored because it should be relatively fast compared with the underlying genetic processes 5 .

The central and neighboring cells in the aggregate do not constitute an isolated system but they are immersed in a microenvironment that fixes the external ionic concentrations and equilibrium potentials potentials \(E_{{{dep}}}\) and \(E_{{{pol}}}\) characteristic of the dep and pol cell states. Also, all cells in the aggregate are ruled by the same equations. For every cell, the polarization state is modulated by the electrical currents \(I_{{{dep}}}\) and \(I_{{{pol}}}\) flowing through the dep and pol channels, respectively, that connect the cell cytoplasm with the external microenvironment. In the balance equation for the cell potential V of Fig. 2 , C is the cell capacitance, z is the number of effective charges for channel gating, \(V_{{{th,dep}}} = - V_{{T}}\) and \(V_{{{pol}}} = - V_{{T}}\) are the threshold potentials of the channels 8 . The thermal potential is defined as V T = RT / F = 27 mV, where R is the gas constant, T = 310 K is the temperature, and F is the Faraday constant 8 . We assume the channel equilibrium potentials take the limiting values \(E_{{{pol}}}\) = −60 mV and \(E_{{{dep}}}\) = 0 mV, which should be approximately constant provided that the cell is in contact with a comparatively large microenvironment so that the extracellular ionic concentrations do not change with time 5 . Note also that the number of ions to be transported across the membrane in order to establish a given value of V is usually small compared with the total number of ions in the cell. This fact, together with the continuous action of the membrane ion pumps 8 , should result in approximately constant intracellular concentrations and equilibrium potentials.

The intercellular connectivity allows to integrate the individual cell state into the multicellular aggregate. This higher spatial scale permits the enhancement of morphologically instructive transitions or the collective compensation of local disruptive perturbations in the cell polarization, as needed in particular biological stages 24 . Experimentally, specific bioelectric changes can contribute to tail regeneration, brain repair, and the induction of ectopic eyes 4 , 7 , 25 , 26 , 27 , 28 . Also, modifications of the intercellular connectivity may trigger transitions between instructive multicellular patterns 5 , 7 , 20 , 27 , 29 .

Fig. 3 a displays a model that qualitatively reproduces the typical experimental dependence of the intercellular conductance on the trans-junctional potential difference 5 , 30 , 31 . Figure 3 b shows the balance equation for the cell potential V , which changes because of both the channel currents I dep and I pol of Fig. 2 and the intercellular current I ij between the central cell i and all its neighboring cells j . The same equation applies to the neighboring cells j . The negative differential resistance region of Fig. 3 a, which is observed at high enough potential differences between two neighboring cells, contributes to the regionalization of the multicellular aggregate in separated depolarized and polarized modules 5 , 31 . The integration of particular single-cell states into modules results in spatio-temporal patterns that are instructive for development and regeneration because the different bioelectrical modules eventually lead to distinct downstream gene expression regions 4 , 5 .

( a ) The conductance G ij of the intercellular junction between two neighboring cells i and j as a function of the cell potentials difference V i – V j . In this model, \(G_{{{GJ}}}^{{o}} /G_{{{ref}}}\) is the maximum conductance relative to a reference conductance \(G_{{{ref}}}\) and V 0 = 18 mV is a constant potential that controls the width of the bell-shaped function 5 . ( b ) Note that the cells are not isolated but in contact with their microenvironment. Thus, every cell potential depends on both the charge transfer between the cell and its microenvironment and the charge transfer between the cell and the neighboring cells. Consequently, the potential V i of a given cell i can change because of the channel currents I dep, i and I pol, i of Fig. 2 and the intercellular currents \(I_{ij} = G_{ij} (V_{j} - V_{i} )\) , which gives the sum of currents over the number of nearest neighbor (nn) cells j . The neighboring cells are also connected between them. Thus, the bottom-up effect of the central cell on neighboring cells is fully accounted for in the model: all neighboring cells j are bioelectrically connected to the central cell i through intercellular currents. In this way, the membrane potential of all cells in the aggregate can change because of the feedback mechanism.

In this multiscale model, the influence of the cell membrane potential on the subcellular proteins transcription (Fig. 2 ) is extended to a higher scale where the multicellular potentials influence the cell potential itself (Fig. 3 ). Also, because of the dependence of the cell potential V on the ionic concentrations and channels conductances (Fig. 2 ), V can contribute to the internal cell representation of the external environment, including the neighboring cells (Fig. 3 ). At the upper scale, the dynamics of multicellular potentials can reflect biologically-instructive external events 4 , 32 , similarly as neuronal spatio-temporal patterns constitute mental representations of the outside world 33 .

## Results and discussion

We analyze now how the neighboring cell potentials influence the central cell potential and protein transcription in the cases of Figs. 1 a and b. In this way, a simple component (the central cell) can modulate its subcellular transcriptional state in response to a collectively computed higher-scale property (the bioelectrical state of the multicellular aggregate). Figures 4 a–d show the time-dependent cell potential and concentrations of proteins A and B in the central cell for different intercellular connectivity \(G_{{{GJ}}}^{{o}} /G_{{{ref}}}\) (Fig. 3 ) and n = 7 neighboring cells. The dynamics of the cell potential are characterized by relatively fast bioelectric relaxation times C/G dep of the order of 1 s, to be compared with protein transcription times of the order of 1 h 5 . Two opposite situations are simulated: initially, the central cell is in a depolarized (low \(\left| V \right|\) ) state and the neighboring cells are in a polarized (high \(\left| V \right|\) ) state in the case of Figs. 4 a and b; on the contrary, the central cell is in a polarized (high \(\left| V \right|\) ) state and the neighboring cells are in a depolarized (low \(\left| V \right|\) ) state in Figs. 4 c and 4d.

( a ) The time-dependent central cell potential V and protein concentrations p k (k = A, B) in the initially depolarized central cell for a number 5 , 35 n = 7 of neighboring polarized cells and the intercellular conductance ratio \(G_{{{GJ}}}^{{o}} /G_{{{ref}}} = 0.1\) ( weak connectivity) 5 , 31 . ( b ) The case of ( a ) but now with \(G_{{{GJ}}}^{{o}} /G_{{{ref}}} = 1.0\) ( strong connectivity) 5 , 31 . ( c ) The time-dependent cell potential and concentrations of proteins A and B in the initially polarized central cell for a number n = 7 neighboring depolarized cells and \(G_{{{GJ}}}^{{o}} /G_{{{ref}}} = 0.1\) ( weak connectivity). ( d ) The case of ( c ) but now with \(G_{{{GJ}}}^{{o}} /G_{{{ref}}} = 1.0\) ( strong connectivity). The scales ( bottom ) correspond to the central and neighboring cells potentials and the protein concentrations in the central cell. In all cases, the insets show the cell states initially and at times sufficiently large for the steady state values of potential and protein concentrations to have been achieved. These concentrations are relative numbers that depend on the system considered. The time units are those of the cell potential relaxation time 5 , 39 \(\normalsize C/G_{{{ref}}} = 1\) s, so that the protein concentration relaxation times would be in the delayed range 1 h – 1 day 4 , 5 , 25 . In the simulations, the channel conductances \(G_{{{dep}}} /G_{{{ref}}} = 1.5\) and \(G_{{{pol}}} /G_{{{ref}}} = 0.5\) for the initially depolarized central cell and \(G_{{{dep}}} /G_{{{ref}}} = 0.5\) and \(G_{{{pol}}} /G_{{{ref}}} = 1.5\) for the initially polarized central cell, are assumed 5 . For the neighboring cells, G dep / G ref = G pol / G ref = 1. We have also introduced the rate constants \(r_{{{m,k}}}^{{o}}\) = \(r_{{{p,k}}}\) = 0.2 min −1 and the degradation \(d_{{{m,k}}}\) = \(d_{{{p,k}}}\) = 0.005 min −1 for k = A and B proteins 5 .

The initial bioelectrical state of a weakly connected central cell cannot be changed by the neighboring cells; thus, the changes observed in the proteins transcription are moderate in this case (Figs. 4 a and c). On the contrary, significant top-down effects, demonstrated by the bioelectrical and transcriptional changes, are feasible for strong intercellular connectivity (Figs. 4 b and d). In Figs. 4 a and b, the attempts to repolarize the central cell caused by the polarized neighboring cells induce a decrease in the expression of protein A and an increase in the case of protein B. On the contrary, in Figs. 4 c and d, the attempts to depolarize the central cell caused by the depolarized neighboring cells induces just the opposite changes in the protein expressions: protein A concentration increases while protein B concentration decreases.

Remarkably, the model simulations suggest that similar proteins expressions can become different by cell repolarization (Fig. 4 b) while different proteins expressions can become similar by cell depolarization (Fig. 4 d), as qualitatively shown in Fig. 1 . Experimentally, changes in the cell polarization state can be induced by acting on the ion channel and intercellular junction conductances, which could be modified by the injection of specific mRNAs or the independent blocking of the dep and pol channels and the intercellular conductance 4 , 24 , 31 . These operational procedures should eventually result in downstream protein transcription changes 4 , 23 , 27 .

Fig. 4 b emphasizes the close correspondence of the two-state bioelectrical memory , characterized by the equilibrium potentials \(E_{{{pol}}}\) = −60 mV ( polarized cell state) and \(E_{{{dep}}}\) = 0 mV ( depolarized cell state), with the two-state biochemical memory characterized by the respective protein concentrations \(p_{{A}} \ne p_{{B}}\) and \(p_{{A}} \simeq p_{{B}}\) . In this way, the cell potential-dependent transcription of Fig. 2 establishes a multicellular interplay between bioelectrical and biochemical magnitudes of experimental relevance 4 , 6 , 11 , 12 .

Figures 5 a–c show the central and neighboring cells potentials, together with the concentrations of proteins A and B in the central cell, as a function of the number of neighboring cells in the surrounding patch at different intercellular connectivity. The initial conditions for this multicellular aggregate are similar to those of Figs. 4 a and b. At t = 0, the central cell is characterized by a low value of \(\left| V \right|\) while the neighboring cells show high values \(\left| V \right|\) , thus attempting to repolarize the initially depolarized central cell. The steady-state protein concentrations achieved at large enough times show significant changes of the proteins transcription in the central cell when the number of neighboring cells is high enough, which emphasizes again the scale-dependent nature of the top-down effects.

( a ) The steady-state concentrations p k of proteins A and B in the initially depolarized central cell as a function of the number of neighboring cells in the surrounding patch at fixed intercellular connectivity 5 , 31 \(G_{{{GJ}}}^{{o}} /G_{{{ref}}} = 0.1\) . (b ) The case \(G_{{{GJ}}}^{{o}} /G_{{{ref}}} = 0.2\) . (c) The case \(G_{{{GJ}}}^{{o}} /G_{{{ref}}} = 1.0\) . The scales show the central and neighboring cells potentials and the protein concentrations in the central cell.

Interestingly, the central cell can measure the number of neighboring cells and learn their bioelectrical state (Fig. 3 ) from the membrane potential-induced changes (Fig. 5 ). Also, the effects of increasing the connectivity (Figs. 5 a–c) loosely resembles the synaptic reinforcement in neural learning. In our case, the central cell should have a sufficiently high intercellular conductance \(G_{{{GJ}}}^{{o}} /G_{{{ref}}}\) with the neighboring cells to learn and establish the new transcriptional state, characterized by the protein concentrations \(p_{{A}} \ne p_{{B}}\) (Fig. 5 c), from the initially different state with \(p_{{A}} \simeq p_{{B}}\) (Fig. 5 a).

Experimentally, higher-scale effects on the central cell potential have been observed in the electrical activity of non-excitable cell aggregates 34 as well as in astrocytes coupled through networks of gap junctions 35 . In the second case, the aggregate connectivity can compensate for local changes in the extracellular potassium concentration that would depolarize the central cell otherwise 35 . Taking together, Figs. 4 and 5 emphasize the role of intercellular communication in adaptive transcription and suggest the bioelectrical reprograming of cells via targeting the ion channel and junction proteins that regulate single-cell and multicellular potentials 4 , 5 , 11 , 12 , 31 .

Note also that abnormally depolarized cell potentials and low intercellular coupling abolish the potential-dependent transcription because the central cell cannot keep different concentrations of proteins A and B (Figs. 4 a and 5 a) in the model of Figs. 1 and 2 . This fact emphasizes the need of establishing the specific potential-dependent transcriptions characteristic of each biosystem. Here, possible applications are electrogenetic circuits where the transcriptional control of mammalian cells is regulated by the coupling between bioelectrical and biochemical signals 11 , embryonic differentiation processes where the cell potential influences the timing of crucial pluripotency genes 12 , and the changes in cell depolarization and intercellular connectivity characteristic of the initial stages of tumorigenesis; see Refs 4 , 31 . and references therein.

A Methods section that makes reference to the software and input data options needed to reproduce the simulations of Figs. 4 and 5 with the equations of Figs. 2 and 3 is also included. In addition, the simulations data are available from the corresponding authors on reasonable request.

Spatio-temporal patterns with different cell potentials and protein expressions, which are characteristic of developmental processes 4 , have been described in recent simulations; see Ref 36 and references therein. Figure 6 shows the close correspondence between the different depolarized and polarized regions of a multicellular aggregate and the distinct transcriptions of proteins A and B. The changes in the protein concentrations that occur in the left and right regions of the multicellular aggregate can be understood from the results of Figs. 4 and 5 . The oscillatory correlations of the bioelectrical cell states with the protein expression levels suggests an instructive role for membrane potentials reminiscent of biological symmetry breaking and segmentation phenomena 5 , 37 .

Time evolution of cell potentials ( top ) and protein concentrations ( bottom ) for cells # 1 ( left region) and 2 ( right region) of a multicellular aggregate with N = 1165 cells. In this simulation, the channel proteins are also regulated by the cell potential V : the pol channel is negatively regulated by V while the dep channel is positively regulated by V , which results in oscillatory cell potentials and protein A and B concentrations. The dynamic d epolarized ( blue ) and polarized ( red ) bands arise from an initial symmetry-breaking ( dashed line): the mRNA transcription rate of the pol channel protein 5 is \(r_{{{m,pol}}}^{{o}}\) = 1.5 min −1 in the left 20% region of the aggregate while it decreases to \(r_{{{m,pol}}}^{{o}}\) = 0.75 min −1 in the right 80% region. On the contrary, the mRNA of the dep channel protein is \(r_{{{m,dep}}}^{{o}}\) = 1.0 min −1 throughout the whole aggregate. The other rates 5 , 36 are \(r_{{{p,k}}}\) = 1.0 min −1 and \(d_{{{m,k}}}\) = \(d_{{{p,k}}}\) = 0.2 min −1 , with the reference concentration 5 \(p_{{{0,k}}}\) = 80, for the channel proteins k = pol and dep . As to the rates of proteins A and B, they are \(r_{{{m,k}}}^{{o}}\) = 2.0 min −1 and \(r_{{{p,k}}}\) = 2.0 min −1 , with the degradation rates \(d_{{{p,k}}}\) = 0.4 min −1 and the reference concentrations \(p_{{{0,k}}}\) = 80, k = A and B. As in Fig. 4 , t is in C/G dep units, which gives cell potential times of the order of 1 s and protein transcription times of the order of 1 h 5 , 36 .

Experimentally, changes in membrane potentials synchronously control the somite’s formation periodicity and growth for regular body pattern formation during somitogenesis; see Ref 38 . and references therein. Using chick embryos, it has been demonstrated that both temporal and spatial features can be simultaneously controlled by the cell potential of somite-forming cells, as reflected by the biochemical and structural changes 38 .

## Conclusions

In Biology, feedback loops that couple different mechanisms occurring at distinct scales are commonplace. Here, we have considered a simple model for the interplay between bioelectricity and transcription using a top-down perspective that emphasizes intercellular communication (Fig. 1 ). We characterize the bioelectrical networks using voltage-gated single-cell channels and intercellular junctions (Figs. 2 and 3 ). Cell potentials are particularly suited to show top-down phenomena because of their sensitivity to different environmental chemical, mechanical, and electrical signals 4 , 5 , 14 , 39 . The resulting bioelectrical adaptive transcription offers new insights complementary to the common bottom-up description. While our feedback does not address the general philosophical issues of causation, other problems that can be related to ours involve coarse-graining mechanisms 2 , emergence theories 40 , 41 , the nature of evolutionary dynamics 42 , the physical influence of initial and boundary conditions on the differential equations that represent lower-level processes 43 , and the role of collective intelligence across the biological scales of morphogenesis, with an emphasis on top-down strategies 44 , 45 . One attractive feature of top-down control is the possibility to induce multi-modal downstream effects (whole organogenesis, appendage regeneration, complex organ repair) with relatively simple triggers 44 . The ability to induce modular, context-sensitive, and self-limiting cascades without micromanaging the outcomes 46 should be of potential importance to biomedical applications 47 .

Recent work has also examined different measures of causation , thus contributing to the understanding of the concept across disparate fields with different measures of it 48 . Interestingly, it was noted that macroscale effects could limit the expected uncertainties in causal relationships, leading to more robust causes at higher levels 48 , as loosely suggested by the community effects of Figs. 4 and 5 . Note that the assumption that the update rules of Figs. 2 and 3 change with the time-dependent cell potentials immediately leads to dynamical equations and cell states that mutually influence each other 41 . Also, when the timescales of bioelectricty (membrane potential) and transcription (gene expression) are very different, the use of a steady-state approximation for the membrane potential changes would be possible 49 .

The model simulations, which could be extended to the case of biomechanically-regulated and oscillatory processes 5 , 50 , 51 , 52 , 53 , make three predictions: ( i ) shifts in membrane potential may allow transitions between gene expression states, ( ii ) in the case of different cell potential-gated transcriptions, depolarized cells cannot control the distinct gene expressions as effectively as polarized cells, and ( iii ) community effects should permit to extend the single-cell control to the multicellular level. Indeed, the multicellular system can modulate the transcription of two proteins A and B characterizing the single-cell state (Figs. 4 , 5 , 6 ). Thus, the transcriptional changes associated with cell depolarization and repolarization phenomena can produce adaptive protein expression changes modulated by the intercellular connectivity 23 , 36 , 54 , 55 , with immediate consequences on the transcription of proteins A and B. This result, which emphasizes the role of both the single-cell and multicellular scales in Biology 3 , 4 , 5 , 56 , 57 , should be significant for bioelectrically-influenced developmental and regeneration processes 4 , 5 , 13 .

## Methods

The algorithm employed in Figs. 4 and 5 has been implemented using html/javascript . The calculations take advantage of the vastly different characteristic times of bioelectricity (cell potential) and transcription (gene expression). Initially, the time evolution of the electrical potential is numerically calculated and the protein concentrations are assumed constant. After a time much longer than the bioelectrical time but shorter than the transcription time, when the potential no longer changes, the evolution of the protein concentrations is analytically calculated (see Supplemental Information ). Figure 6 requires a full numerical integration of the evolution equations and the algorithm used in this case is described in Reference 36 .

## Data availability

The data obtained from the simulations and analyzed during the current study are available from the corresponding authors on reasonable request.

## References

- Haddad, Y. Demystifying Downward Causation in Biology. J. Gen. Philos. Sci. 56 , 59–76 (2025). Article Google Scholar

Haddad, Y. Demystifying Downward Causation in Biology. J. Gen. Philos. Sci. 56 , 59–76 (2025).

Article Google Scholar

- Flack, J. C. Coarse-graining as a downward causation mechanism. Phil. Trans. R. Soc. A 375 , 20160338 (2017). Article ADS PubMed PubMed Central Google Scholar

Flack, J. C. Coarse-graining as a downward causation mechanism. Phil. Trans. R. Soc. A 375 , 20160338 (2017).

Article ADS PubMed PubMed Central Google Scholar

- Martínez Arias, A. The master builder. How the new science of the cell is rewriting the story of life (Basic books) (2023).

Martínez Arias, A. The master builder. How the new science of the cell is rewriting the story of life (Basic books) (2023).

- Levin, M. Bioelectric signaling: Reprogrammable circuits underlying embryogenesis regeneration and cancer. Cell 184 , 1971 (2021). Article CAS PubMed Google Scholar

Levin, M. Bioelectric signaling: Reprogrammable circuits underlying embryogenesis regeneration and cancer. Cell 184 , 1971 (2021).

Article CAS PubMed Google Scholar

- Cervera, J., Levin, M. & Mafe, S. Bioelectricity of non-excitable cells and multicellular pattern memories: biophysical modeling. Phys. Rep. 1004 , 1–31 (2023). Article ADS CAS Google Scholar

Cervera, J., Levin, M. & Mafe, S. Bioelectricity of non-excitable cells and multicellular pattern memories: biophysical modeling. Phys. Rep. 1004 , 1–31 (2023).

Article ADS CAS Google Scholar

- George, L. F. & Bates, E. Mechanisms underlying influence of bioelectricity in development. Front. Cell Develop. Biol. 10 , 772230 (2022). Article Google Scholar

George, L. F. & Bates, E. Mechanisms underlying influence of bioelectricity in development. Front. Cell Develop. Biol. 10 , 772230 (2022).

Article Google Scholar

- McLaughlin, K. A. & Levin, M. Bioelectric signaling in regeneration: Mechanisms of ionic controls of growth and form. Dev. Biol. 433 , 177–189 (2018). Article CAS PubMed Google Scholar

McLaughlin, K. A. & Levin, M. Bioelectric signaling in regeneration: Mechanisms of ionic controls of growth and form. Dev. Biol. 433 , 177–189 (2018).

Article CAS PubMed Google Scholar

- Hille, B. Ion channels of excitable membranes (Sinauer Associates, 1992).

Hille, B. Ion channels of excitable membranes (Sinauer Associates, 1992).

- Rao, V. R., Perez-Neut, M., Kaja, S. & Gentile, S. Voltage-gated ion channels in cancer cell proliferation. Cancers (Basel) 7 , 849–875 (2015). Article CAS PubMed Google Scholar

Rao, V. R., Perez-Neut, M., Kaja, S. & Gentile, S. Voltage-gated ion channels in cancer cell proliferation. Cancers (Basel) 7 , 849–875 (2015).

Article CAS PubMed Google Scholar

- Cervera, J., Meseguer, S. & Mafe, S. The interplay between genetic and bioelectrical signaling permits a spatial regionalisation of membrane potentials in model multicellular ensembles. Sci. Rep. 6 , 35201 (2016). Article ADS CAS PubMed PubMed Central Google Scholar

Cervera, J., Meseguer, S. & Mafe, S. The interplay between genetic and bioelectrical signaling permits a spatial regionalisation of membrane potentials in model multicellular ensembles. Sci. Rep. 6 , 35201 (2016).

Article ADS CAS PubMed PubMed Central Google Scholar

- Krawczyk, K. et al. Electrogenetic cellular insulin release for real-time glycemic control in type 1 diabetic mice. Science 368 , 993–1001 (2020). Article CAS PubMed Google Scholar

Krawczyk, K. et al. Electrogenetic cellular insulin release for real-time glycemic control in type 1 diabetic mice. Science 368 , 993–1001 (2020).

Article CAS PubMed Google Scholar

- Sempou, E. et al. Membrane potential drives the exit from pluripotency and cell fate commitment via calcium and mTOR. Nat. Commun. 13 , 6681 (2022). Article ADS CAS PubMed PubMed Central Google Scholar

Sempou, E. et al. Membrane potential drives the exit from pluripotency and cell fate commitment via calcium and mTOR. Nat. Commun. 13 , 6681 (2022).

Article ADS CAS PubMed PubMed Central Google Scholar

- McMillen, P., Madeleine, J. O., Levin, M. & Payne, S. L. Beyond Neurons: Long Distance Communication in Development and Cancer. Front. Cell Dev. Biol. 9 , 739024 (2021). Article PubMed PubMed Central Google Scholar

McMillen, P., Madeleine, J. O., Levin, M. & Payne, S. L. Beyond Neurons: Long Distance Communication in Development and Cancer. Front. Cell Dev. Biol. 9 , 739024 (2021).

Article PubMed PubMed Central Google Scholar

- Manicka, S., Pai, V. P. & Levin, M. Information integration during bioelectric regulation of morphogenesis of the embryonic frog brain. iScience 26 , 108398 (2023). Article ADS CAS PubMed PubMed Central Google Scholar

Manicka, S., Pai, V. P. & Levin, M. Information integration during bioelectric regulation of morphogenesis of the embryonic frog brain. iScience 26 , 108398 (2023).

Article ADS CAS PubMed PubMed Central Google Scholar

- Durant, F. et al. Long-Term, Stochastic Editing of Regenerative Anatomy via Targeting Endogenous Bioelectric Gradients. Biophys. J. 112 , 2231–2243 (2017). Article ADS CAS PubMed PubMed Central Google Scholar

Durant, F. et al. Long-Term, Stochastic Editing of Regenerative Anatomy via Targeting Endogenous Bioelectric Gradients. Biophys. J. 112 , 2231–2243 (2017).

Article ADS CAS PubMed PubMed Central Google Scholar

- Harris, M. P. Bioelectric signaling as a unique regulator of development and regeneration. Development 148 , dev180794 (2021). Article CAS PubMed PubMed Central Google Scholar

Harris, M. P. Bioelectric signaling as a unique regulator of development and regeneration. Development 148 , dev180794 (2021).

Article CAS PubMed PubMed Central Google Scholar

- Bhavsar, M. B., Leppik, L., Costa-Oliveira, K. M. & Barker, J. H. Role of bioelectricity during cell proliferation in different cell types. Front. Bioeng. Biotechnol. 8 , 603 (2020). Article PubMed PubMed Central Google Scholar

Bhavsar, M. B., Leppik, L., Costa-Oliveira, K. M. & Barker, J. H. Role of bioelectricity during cell proliferation in different cell types. Front. Bioeng. Biotechnol. 8 , 603 (2020).

Article PubMed PubMed Central Google Scholar

- Yang, M. & Brackenbury, W. J. Membrane potential and cancer progression. Front. Physiol. 4 , 185 (2013). Article CAS PubMed PubMed Central Google Scholar

Yang, M. & Brackenbury, W. J. Membrane potential and cancer progression. Front. Physiol. 4 , 185 (2013).

Article CAS PubMed PubMed Central Google Scholar

- McMillen, P., Novak, R. & Levin, M. Toward decoding bioelectric events in Xenopus embryogenesis New methodology for tracking interplay between calcium and resting potentials in vivo. J. Mol. Biol. 432 , 605–620 (2020). Article CAS PubMed Google Scholar

McMillen, P., Novak, R. & Levin, M. Toward decoding bioelectric events in Xenopus embryogenesis New methodology for tracking interplay between calcium and resting potentials in vivo. J. Mol. Biol. 432 , 605–620 (2020).

Article CAS PubMed Google Scholar

- Emmons-Bell, M. et al. Gap Junctional Blockade Stochastically Induces Different Species-Specific Head Anatomies in Genetically Wild-Type Girardia dorotocephala Flatworms. Int. J. Mol. Sci. 16 , 27865–27896 (2015). Article CAS PubMed PubMed Central Google Scholar

Emmons-Bell, M. et al. Gap Junctional Blockade Stochastically Induces Different Species-Specific Head Anatomies in Genetically Wild-Type Girardia dorotocephala Flatworms. Int. J. Mol. Sci. 16 , 27865–27896 (2015).

Article CAS PubMed PubMed Central Google Scholar

- Lazzari-Dean, J. R., Gest, A. M. M. & Miller, E. W. Measuring Absolute Membrane Potential Across Space and Time. Annu. Rev. Biophys. 50 , 447–468 (2021). Article CAS PubMed PubMed Central Google Scholar

Lazzari-Dean, J. R., Gest, A. M. M. & Miller, E. W. Measuring Absolute Membrane Potential Across Space and Time. Annu. Rev. Biophys. 50 , 447–468 (2021).

Article CAS PubMed PubMed Central Google Scholar

- Cervera, J., Levin, M. & Mafe, S. Morphology changes induced by intercellular gap junction blocking: A reaction-diffusion mechanism. BioSystems 209 , 104511 (2021). Article CAS PubMed Google Scholar

Cervera, J., Levin, M. & Mafe, S. Morphology changes induced by intercellular gap junction blocking: A reaction-diffusion mechanism. BioSystems 209 , 104511 (2021).

Article CAS PubMed Google Scholar

- Cervera, J., Levin, M. & Mafe, S. Multicellular adaptation to electrophysiological perturbations analyzed by deterministic and stochastic bioelectrical models. Sci. Rep. 14 , 27608 (2024). Article ADS CAS PubMed PubMed Central Google Scholar

Cervera, J., Levin, M. & Mafe, S. Multicellular adaptation to electrophysiological perturbations analyzed by deterministic and stochastic bioelectrical models. Sci. Rep. 14 , 27608 (2024).

Article ADS CAS PubMed PubMed Central Google Scholar

- Cervera, J., Levin, M. & Mafe, S. Correcting instructive electric potential patterns in multicellular systems: external actions and endogenous processes. Biochim. Biophys. Acta Gen. Subj. 1867 , 130440 (2023). Article CAS PubMed Google Scholar

Cervera, J., Levin, M. & Mafe, S. Correcting instructive electric potential patterns in multicellular systems: external actions and endogenous processes. Biochim. Biophys. Acta Gen. Subj. 1867 , 130440 (2023).

Article CAS PubMed Google Scholar

- Durant, F. et al. The role of early bioelectric signals in the regeneration of planarian anterior/posterior polarity. Biophys J. 116 , 948 (2019). Article ADS CAS PubMed PubMed Central Google Scholar

Durant, F. et al. The role of early bioelectric signals in the regeneration of planarian anterior/posterior polarity. Biophys J. 116 , 948 (2019).

Article ADS CAS PubMed PubMed Central Google Scholar

- Pai, V. P. et al. HCN2 rescues brain defects by enforcing endogenous voltage pre-patterns. Nat. Commun. 9 , 998 (2018). Article ADS PubMed PubMed Central Google Scholar

Pai, V. P. et al. HCN2 rescues brain defects by enforcing endogenous voltage pre-patterns. Nat. Commun. 9 , 998 (2018).

Article ADS PubMed PubMed Central Google Scholar

- Pai, V. et al. HCN2 channel-induced rescue of brain teratogenesis via local and long-range bioelectric repair. Front. Cell. Neurosci. 14 , 136 (2020). Article CAS PubMed PubMed Central Google Scholar

Pai, V. et al. HCN2 channel-induced rescue of brain teratogenesis via local and long-range bioelectric repair. Front. Cell. Neurosci. 14 , 136 (2020).

Article CAS PubMed PubMed Central Google Scholar

- Pai, V. P., Aw, S., Shomrat, T., Lemire, J. M. & Levin, M. Transmembrane voltage potential controls embryonic eye patterning in Xenopus laevis. Development 139 , 313–323 (2012). Article CAS PubMed PubMed Central Google Scholar

Pai, V. P., Aw, S., Shomrat, T., Lemire, J. M. & Levin, M. Transmembrane voltage potential controls embryonic eye patterning in Xenopus laevis. Development 139 , 313–323 (2012).

Article CAS PubMed PubMed Central Google Scholar

- Glen, C. M., McDevitt, T. C. & Kemp, M. L. Dynamic intercellular transport modulates the spatial patterning of differentiation during early neural commitment. Nat. Commun. 9 , 4111 (2018). Article ADS PubMed PubMed Central Google Scholar

Glen, C. M., McDevitt, T. C. & Kemp, M. L. Dynamic intercellular transport modulates the spatial patterning of differentiation during early neural commitment. Nat. Commun. 9 , 4111 (2018).

Article ADS PubMed PubMed Central Google Scholar

- Shui, Y., Liu, P., Zhan, H., Chen, B. & Wang, Z.-W. Molecular basis of junctional current rectification at an electrical synapse. Sci. Adv. 6 , eabb3076 (2020). Article ADS CAS PubMed PubMed Central Google Scholar

Shui, Y., Liu, P., Zhan, H., Chen, B. & Wang, Z.-W. Molecular basis of junctional current rectification at an electrical synapse. Sci. Adv. 6 , eabb3076 (2020).

Article ADS CAS PubMed PubMed Central Google Scholar

- Riol, A., Cervera, J., Levin, M. & Mafe, S. Cell systems bioelectricity: How different intercellular gap junctions could regionalize a multicellular aggregate. Cancers (Basel) 13 , 5300 (2021). Article CAS PubMed Google Scholar

Riol, A., Cervera, J., Levin, M. & Mafe, S. Cell systems bioelectricity: How different intercellular gap junctions could regionalize a multicellular aggregate. Cancers (Basel) 13 , 5300 (2021).

Article CAS PubMed Google Scholar

- Hanson, A. Spontaneous electrical low-frequency oscillations: a possible role in Hydra and all living systems. Phil. Trans. R. Soc. B 376 , 20190763 (2021). Article PubMed PubMed Central Google Scholar

Hanson, A. Spontaneous electrical low-frequency oscillations: a possible role in Hydra and all living systems. Phil. Trans. R. Soc. B 376 , 20190763 (2021).

Article PubMed PubMed Central Google Scholar

- Monk, T. et al. Electrical Signaling Beyond Neurons. Neural Comput. 36 , 1939–2029 (2024). Article PubMed Google Scholar

Monk, T. et al. Electrical Signaling Beyond Neurons. Neural Comput. 36 , 1939–2029 (2024).

Article PubMed Google Scholar

- Rühl, P. et al. An ultrasensitive genetically encoded voltage indicator uncovers the electrical activity of non-excitable cells. Adv. Sci. 11 , 2307938 (2024). Article Google Scholar

Rühl, P. et al. An ultrasensitive genetically encoded voltage indicator uncovers the electrical activity of non-excitable cells. Adv. Sci. 11 , 2307938 (2024).

Article Google Scholar

- Ma, B. et al. Gap junction coupling confers isopotentiality on astrocyte syncytium. Glia 64 , 214–226 (2016). Article PubMed Google Scholar

Ma, B. et al. Gap junction coupling confers isopotentiality on astrocyte syncytium. Glia 64 , 214–226 (2016).

Article PubMed Google Scholar

- Cervera, J., Manzanares, J. A., Levin, M. & Mafe, S. Oscillatory phenomena in electrophysiological networks: The coupling between cell bioelectricity and transcription. Comput. Biol. Med. 180 , 108964 (2024). Article CAS PubMed Google Scholar

Cervera, J., Manzanares, J. A., Levin, M. & Mafe, S. Oscillatory phenomena in electrophysiological networks: The coupling between cell bioelectricity and transcription. Comput. Biol. Med. 180 , 108964 (2024).

Article CAS PubMed Google Scholar

- Di Talia, S. & Vergassola, M. Waves in embryonic development. Annu. Rev. Biophys. 51 , 327 (2022). Article PubMed PubMed Central Google Scholar

Di Talia, S. & Vergassola, M. Waves in embryonic development. Annu. Rev. Biophys. 51 , 327 (2022).

Article PubMed PubMed Central Google Scholar

- Mahadeva, M., Niestępski, S. & Kowacz, M. Modifying membrane potential synchronously controls the somite’s formation periodicity and growth. Development. Biol. 517 , 317–326 (2025). Article CAS Google Scholar

Mahadeva, M., Niestępski, S. & Kowacz, M. Modifying membrane potential synchronously controls the somite’s formation periodicity and growth. Development. Biol. 517 , 317–326 (2025).

Article CAS Google Scholar

- Rocha, P. R. F. et al. Low frequency electric current noise in glioma cell populations. J. Mater. Chem. B 3 , 5035–5039 (2015). Article CAS PubMed Google Scholar

Rocha, P. R. F. et al. Low frequency electric current noise in glioma cell populations. J. Mater. Chem. B 3 , 5035–5039 (2015).

Article CAS PubMed Google Scholar

- Ellis, G. F. R., Noble, D. & O’Connor, T. Top-down causation: an integrating theme within and across the sciences?. Interface Focus 2 , 1–3 (2012). Article Google Scholar

Ellis, G. F. R., Noble, D. & O’Connor, T. Top-down causation: an integrating theme within and across the sciences?. Interface Focus 2 , 1–3 (2012).

Article Google Scholar

- Davies, P. C. W. The epigenome and top-down causation. Interface Focus 2 , 42–48 (2012). Article CAS PubMed Google Scholar

Davies, P. C. W. The epigenome and top-down causation. Interface Focus 2 , 42–48 (2012).

Article CAS PubMed Google Scholar

- Goldenfeld, N. & Woese, C. Life is physics: evolution as a collective phenomenon far from equilibrium. Annu. Rev. Condens. Matter Phys. 2 , 375–399 (2011). Article ADS CAS Google Scholar

Goldenfeld, N. & Woese, C. Life is physics: evolution as a collective phenomenon far from equilibrium. Annu. Rev. Condens. Matter Phys. 2 , 375–399 (2011).

Article ADS CAS Google Scholar

- Noble, D. A theory of biological relativity: no privileged level of causation. Interface Focus 2 , 55–64 (2012). Article PubMed Google Scholar

Noble, D. A theory of biological relativity: no privileged level of causation. Interface Focus 2 , 55–64 (2012).

Article PubMed Google Scholar

- Pezzulo, G. & Levin, M. Top-down models in biology: explanation and control of complex living systems above the molecular level. J. R. Soc. Interface 13 , 20160555 (2016). Article PubMed PubMed Central Google Scholar

Pezzulo, G. & Levin, M. Top-down models in biology: explanation and control of complex living systems above the molecular level. J. R. Soc. Interface 13 , 20160555 (2016).

Article PubMed PubMed Central Google Scholar

- McMillen, P. & Levin, M. Collective intelligence: A unifying concept for integrating biology across scales and substrates. Comm. Biol. 7 , 378 (2024). Article Google Scholar

McMillen, P. & Levin, M. Collective intelligence: A unifying concept for integrating biology across scales and substrates. Comm. Biol. 7 , 378 (2024).

Article Google Scholar

- Levin, M. The Multiscale Wisdom of the Body: Collective Intelligence as a Tractable Interface for Next-Generation Biomedicine. BioEssays 47 , e202400196 (2025). Article PubMed Google Scholar

Levin, M. The Multiscale Wisdom of the Body: Collective Intelligence as a Tractable Interface for Next-Generation Biomedicine. BioEssays 47 , e202400196 (2025).

Article PubMed Google Scholar

- Pezzulo, G. & Levin, M. Re-membering the body: applications of computational neuroscience to the top-down control of regeneration of limbs and other complex organs. Integr. Biol. (Camb) 7 , 1487–1517 (2015). Article CAS PubMed Google Scholar

Pezzulo, G. & Levin, M. Re-membering the body: applications of computational neuroscience to the top-down control of regeneration of limbs and other complex organs. Integr. Biol. (Camb) 7 , 1487–1517 (2015).

Article CAS PubMed Google Scholar

- Comolatti, R. & Hoel, E. Consilience in causation: causal emergence is found across measures of causation. Entropy 27 , 825 (2025). Article ADS PubMed PubMed Central Google Scholar

Comolatti, R. & Hoel, E. Consilience in causation: causal emergence is found across measures of causation. Entropy 27 , 825 (2025).

Article ADS PubMed PubMed Central Google Scholar

- Catacuzzeno, L. et al. Energy harvesting from a bio cell. Nano Energy 56 , 823–827 (2019). Article CAS Google Scholar

Catacuzzeno, L. et al. Energy harvesting from a bio cell. Nano Energy 56 , 823–827 (2019).

Article CAS Google Scholar

- Carvalho, J. A computational model of cell membrane bioelectric polarization and depolarization connected with cell proliferation in different tissue geometries. J. Theoret. Biol. 557 , 111338 (2023). Article CAS Google Scholar

Carvalho, J. A computational model of cell membrane bioelectric polarization and depolarization connected with cell proliferation in different tissue geometries. J. Theoret. Biol. 557 , 111338 (2023).

Article CAS Google Scholar

- Delile, J., Herrmann, M., Peyriéras, N. & Doursat, R. A cell-based computational model of early embryogenesis coupling mechanical behaviour and gene regulation. Nat. Commun. 8 , 13929 (2017). Article ADS CAS PubMed PubMed Central Google Scholar

Delile, J., Herrmann, M., Peyriéras, N. & Doursat, R. A cell-based computational model of early embryogenesis coupling mechanical behaviour and gene regulation. Nat. Commun. 8 , 13929 (2017).

Article ADS CAS PubMed PubMed Central Google Scholar

- Leronni, A., Bardella, L., Dorfmann, L., Pietak, A. & Levin, M. On the coupling of mechanics with bioelectricity and its role in morphogenesis. J. R. Soc. Interface 17 , 20200177 (2020). Article CAS PubMed PubMed Central Google Scholar

Leronni, A., Bardella, L., Dorfmann, L., Pietak, A. & Levin, M. On the coupling of mechanics with bioelectricity and its role in morphogenesis. J. R. Soc. Interface 17 , 20200177 (2020).

Article CAS PubMed PubMed Central Google Scholar

- Félix, R. C., Medeiros, M. C., Elamine, Y., Power, D. M. & Gomes, H. L. Extracellular bioelectrical lexicon: detecting rhythmic patterns within dermal fibroblast populations. Sci. Rep. 15 , 29857 (2025). Article ADS PubMed PubMed Central Google Scholar

Félix, R. C., Medeiros, M. C., Elamine, Y., Power, D. M. & Gomes, H. L. Extracellular bioelectrical lexicon: detecting rhythmic patterns within dermal fibroblast populations. Sci. Rep. 15 , 29857 (2025).

Article ADS PubMed PubMed Central Google Scholar

- Lissek, T. Cancer memory as a mechanism to establish malignancy. BioSystems 247 , 105381 (2025). Article CAS PubMed Google Scholar

Lissek, T. Cancer memory as a mechanism to establish malignancy. BioSystems 247 , 105381 (2025).

Article CAS PubMed Google Scholar

- Lissek, T. The universal role of adaptive transcription in health and disease. FEBS J. 292 , 2479–2505 (2025). Article CAS PubMed Google Scholar

Lissek, T. The universal role of adaptive transcription in health and disease. FEBS J. 292 , 2479–2505 (2025).

Article CAS PubMed Google Scholar

- Brenner, S. Sequences and Consequences. Phil. Trans. R. Soc. B 365 , 207–212 (2010). Article PubMed PubMed Central Google Scholar

Brenner, S. Sequences and Consequences. Phil. Trans. R. Soc. B 365 , 207–212 (2010).

Article PubMed PubMed Central Google Scholar

- Gatenby, R. A. & Frieden, B. R. Cellular information dynamics through transmembrane flow of ions. Sci. Rep. 7 , 15075 (2017). Article ADS PubMed PubMed Central Google Scholar

Gatenby, R. A. & Frieden, B. R. Cellular information dynamics through transmembrane flow of ions. Sci. Rep. 7 , 15075 (2017).

Article ADS PubMed PubMed Central Google Scholar

Download references

## Funding

J.C. and S.M. acknowledge the support from the Ministerio de Ciencia e Innovación (Spain) and the European Regional Development Funds (FEDER), project PID2022-139953NB-I00. M.L. gratefully acknowledges support of Grant 62212 from the John Templeton Foundation. The opinions expressed in this publication are those of the authors and do not necessarily reflect the views of the John Templeton Foundation.

## Author information

### Authors and Affiliations

- Dept. Termodinàmica, Facultat de Física, Universitat de València, Burjassot, Spain Javier Cervera & Salvador Mafe

Dept. Termodinàmica, Facultat de Física, Universitat de València, Burjassot, Spain

Javier Cervera & Salvador Mafe

- Allen Discovery Center at Tufts University, Medford, USA Michael Levin & Salvador Mafe

Allen Discovery Center at Tufts University, Medford, USA

Michael Levin & Salvador Mafe

- Wyss Institute for Biologically Inspired Engineering, Harvard University, Boston, USA Michael Levin

Wyss Institute for Biologically Inspired Engineering, Harvard University, Boston, USA

Michael Levin

- Javier Cervera View author publications Search author on: PubMed Google Scholar

Search author on: PubMed Google Scholar

- Michael Levin View author publications Search author on: PubMed Google Scholar

Search author on: PubMed Google Scholar

- Salvador Mafe View author publications Search author on: PubMed Google Scholar

Search author on: PubMed Google Scholar

### Contributions

J.C., M.L. and S.M. made the initial conceptualization. J.C. and S.M. devised the methodology employed. J.C. made the simulations. M.L. and S.M. supervised the research. S.M. wrote the original draft and J.C. prepared the figures. All authors reviewed and edited the manuscript.

### Corresponding author

Correspondence to Salvador Mafe .

## Ethics declarations

### Competing interests

M.L. is cofounder of the company Morphoceuticals Inc., which operates in the regenerative medicine and hopes to do regeneration by bioelectric technology. The authors declare no other competing interests.

## Additional information

### Publisher’s note

Springer Nature remains neutral with regard to jurisdictional claims in published maps and institutional affiliations.

## Supplementary Information

### Supplementary Information. (download PDF )

## Rights and permissions

Open Access This article is licensed under a Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License, which permits any non-commercial use, sharing, distribution and reproduction in any medium or format, as long as you give appropriate credit to the original author(s) and the source, provide a link to the Creative Commons licence, and indicate if you modified the licensed material. You do not have permission under this licence to share adapted material derived from this article or parts of it. The images or other third party material in this article are included in the article’s Creative Commons licence, unless indicated otherwise in a credit line to the material. If material is not included in the article’s Creative Commons licence and your intended use is not permitted by statutory regulation or exceeds the permitted use, you will need to obtain permission directly from the copyright holder. To view a copy of this licence, visit http://creativecommons.org/licenses/by-nc-nd/4.0/ .

Reprints and permissions

## About this article

### Cite this article

Cervera, J., Levin, M. & Mafe, S. Top-down perspectives on cell membrane potential and protein transcription. Sci Rep 16 , 1996 (2026). https://doi.org/10.1038/s41598-025-31696-6

Download citation

- Received : 12 September 2025

Received : 12 September 2025

- Accepted : 04 December 2025

Accepted : 04 December 2025

- Published : 10 December 2025

Published : 10 December 2025

- Version of record : 15 January 2026

Version of record : 15 January 2026

- DOI : https://doi.org/10.1038/s41598-025-31696-6

DOI : https://doi.org/10.1038/s41598-025-31696-6

### Share this article

Anyone you share the following link with will be able to read this content:

Sorry, a shareable link is not currently available for this article.

Provided by the Springer Nature SharedIt content-sharing initiative