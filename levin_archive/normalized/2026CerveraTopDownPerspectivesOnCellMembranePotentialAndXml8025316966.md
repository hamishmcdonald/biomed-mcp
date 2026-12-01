---
title: "Top-down perspectives on cell membrane potential and protein transcription"
year: "2026"
doi: "10.1038/s41598-025-31696-6"
source_format: "xml"
source_path: "levin_archive/papers/2026CerveraTopDownPerspectivesOnCellMembranePotentialAnd.xml"
quality: "ok"
quality_reasons: ""
---

# Top-down perspectives on cell membrane potential and protein transcription

## Abstract

We have explored a simple model for the multicellular interplay between bioelectricity and protein transcription using a top-down perspective that offers new insights complementary to the commonly used bottom-up descriptions. We model the non-excitable cell bioelectrical representation of the external environment, including the neighboring cells, using voltage-gated ion channels and intercellular junctions. The simulations make three predictions: (i) shifts in membrane potential allow transitions between gene expression states, (ii) in the case of different cell potential-gated transcriptions, depolarized cells cannot control the distinct gene expressions as effectively as polarized cells, and (iii) community effects should permit to extend the single-cell control to the multicellular level. Because the spatio-temporal distributions of instructive signaling ions and molecules depend on the local electric potentials, different multicellular potentials correlate with distinct downstream gene expression patterns. A central cell is able to measure the number of neighboring cells and learn their bioelectrical state from the downward-induced membrane potential changes, which suggests that multiscale bioelectricity can operate as a top-down mechanism in development and regeneration.

The online version contains supplementary material available at 10.1038/s41598-025-31696-6.

## Introduction

In biological phenomena, causation is commonly analyzed from the parts to the whole. However, in a complementary but rather controversial metaphor, *top-down* or *downward causation* (DC) has been cited when higher-level effects appear to influence lower-level cellular states and functions; see Refs{{cite key="CR1" doi="10.1007/s10838-024-09686-5" label="1." text="Haddad, 2025"}},{{cite key="CR2" doi="10.1098/rsta.2016.0338" pmid="29133440" label="2." text="Flack, 2017"}} and references therein. Here, we have considered a simple model for the interplay between bioelectricity and transcription in non-excitable cells that explores a top-down perspective. To this end, we invoke an experimentally based *model* of bioelectrical adaptive transcription that involves feedbacks at multiple size scales, emphasizing the central biological role of the cell{{cite key="CR3" label="3." text="3."}}.

The understanding of multicellular patterns and bio-fields{{cite key="CR4" doi="10.1016/j.cell.2021.02.034" pmid="33826908" label="4." text="Levin, 2021"}},{{cite key="CR5" doi="10.1016/j.physrep.2022.12.003" label="5." text="Cervera et al., 2023"}} can benefit from descriptions at scales higher than the underlying molecular events because a top-down control offers new opportunities for external actions. In particular, multiscale bioelectricity constitutes a high-level spatial scale control node that expands from the subcellular membrane potentials of organelles such as lysosomes and mitochondria to the spatio-temporal patterns of multicellular potentials characteristic of development and regeneration{{cite key="CR4" doi="10.1016/j.cell.2021.02.034" pmid="33826908" label="4." text="Levin, 2021"}}. We consider here the coupling between bioelectricity and the transcription of two model proteins. To this end, we operationally describe the internal cell representation of the external environment, including the neighboring cells, using voltage-gated ion channels and intercellular junctions. This bioelectrically-centered model{{cite key="CR5" doi="10.1016/j.physrep.2022.12.003" label="5." text="Cervera et al., 2023"}} is complementary to traditional descriptions focused on biochemical networks and biomechanical fields.

The membrane potential *V*, defined as the electrical potential difference between the cell inside and the external microenvironment, is central to metabolic, osmotic, developmental, and regeneration phenomena{{cite key="CR6" doi="10.3389/fcell.2022.772230" pmid="35237593" label="6." text="George et al., 2022"}}–{{cite key="CR16" doi="10.1242/dev.180794" pmid="33999994" label="16." text="Harris, 2021"}}. In particular, instructive *polarized* (high absolute value of the negative cell potential *V*) and *depolarized* (low absolute value of *V*) physiological windows are experimentally observed{{cite key="CR4" doi="10.1016/j.cell.2021.02.034" pmid="33826908" label="4." text="Levin, 2021"}},{{cite key="CR7" doi="10.1016/j.ydbio.2017.08.032" pmid="29291972" label="7." text="McLaughlin et al., 2018"}},{{cite key="CR17" doi="10.3389/fbioe.2020.00603" pmid="32714900" label="17." text="Bhavsar et al., 2020"}}–{{cite key="CR19" doi="10.1016/j.jmb.2019.10.029" pmid="31711960" label="19." text="McMillen et al., 2020"}}. While crucial information of the body plan resides within the DNA as a basic single-cell language for making proteins, multicellular potentials can transduce short-term bioelectrical information into long-term transcriptional processes because of the coupling of the signaling ions and molecules concentrations with the local electric potentials{{cite key="CR4" doi="10.1016/j.cell.2021.02.034" pmid="33826908" label="4." text="Levin, 2021"}},{{cite key="CR5" doi="10.1016/j.physrep.2022.12.003" label="5." text="Cervera et al., 2023"}},{{cite key="CR7" doi="10.1016/j.ydbio.2017.08.032" pmid="29291972" label="7." text="McLaughlin et al., 2018"}}. In this way, the spatio-temporal patterns of cell potentials can provide downstream biochemical information for the establishment of different morphological regions{{cite key="CR4" doi="10.1016/j.cell.2021.02.034" pmid="33826908" label="4." text="Levin, 2021"}},{{cite key="CR5" doi="10.1016/j.physrep.2022.12.003" label="5." text="Cervera et al., 2023"}},{{cite key="CR15" doi="10.1016/j.bpj.2017.04.011" pmid="28538159" label="15." text="Durant et al., 2017"}},{{cite key="CR16" doi="10.1242/dev.180794" pmid="33999994" label="16." text="Harris, 2021"}},{{cite key="CR20" doi="10.3390/ijms161126065" pmid="26610482" label="20." text="Emmons-Bell et al., 2015"}}. Experimentally, voltage-sensitive dyes{{cite key="CR15" doi="10.1016/j.bpj.2017.04.011" pmid="28538159" label="15." text="Durant et al., 2017"}},{{cite key="CR21" doi="10.1146/annurev-biophys-062920-063555" pmid="33651949" label="21." text="Lazzari-Dean et al., 2021"}} make evident that different anterior–posterior morphologies can result from changes in the axial electric potential{{cite key="CR4" doi="10.1016/j.cell.2021.02.034" pmid="33826908" label="4." text="Levin, 2021"}},{{cite key="CR15" doi="10.1016/j.bpj.2017.04.011" pmid="28538159" label="15." text="Durant et al., 2017"}},{{cite key="CR20" doi="10.3390/ijms161126065" pmid="26610482" label="20." text="Emmons-Bell et al., 2015"}} regulated by ion channels and intercellular gap junctions. Moreover, controlled alterations of channels and junctions can result in phenotype changes{{cite key="CR4" doi="10.1016/j.cell.2021.02.034" pmid="33826908" label="4." text="Levin, 2021"}},{{cite key="CR7" doi="10.1016/j.ydbio.2017.08.032" pmid="29291972" label="7." text="McLaughlin et al., 2018"}},{{cite key="CR20" doi="10.3390/ijms161126065" pmid="26610482" label="20." text="Emmons-Bell et al., 2015"}},{{cite key="CR22" doi="10.1016/j.biosystems.2021.104511" pmid="34411690" label="22." text="Cervera et al., 2021"}}. Transcriptional control of mammalian cells by membrane depolarization showing the coupling between bioelectrical and biochemical signals has also been demonstrated in electrogenetic circuits{{cite key="CR11" doi="10.1126/science.aau7187" pmid="32467389" label="11." text="Krawczyk et al., 2020"}} and the role of membrane potential has been described in the onset of embryonic differentiation{{cite key="CR12" doi="10.1038/s41467-022-34363-w" pmid="36335122" label="12." text="Sempou et al., 2022"}}. In this case, while gene expression is mediated by intracellular signal transducers and biochemical pathways, bioelectricity can also influence the timing of pluripotency genes.

The above experimental facts suggest that top-down effects reflect not only the role of the whole cell state on subcellular basic processes but also the multicellular regulation of the cell state itself on the basis of the feedback between bioelectrical and transcriptional processes{{cite key="CR4" doi="10.1016/j.cell.2021.02.034" pmid="33826908" label="4." text="Levin, 2021"}},{{cite key="CR5" doi="10.1016/j.physrep.2022.12.003" label="5." text="Cervera et al., 2023"}}. In these processes, top-down phenomena arises when a central cell identifies an environmental change and uses it to tune its individual state. Recently, we have described how a multicellular aggregate could adapt to environmental toxicity by means of the feedback between the cell membrane potential and downstream biochemical processes{{cite key="CR23" doi="10.1038/s41598-024-79087-7" pmid="39528615" label="23." text="Cervera et al., 2024"}}. We consider now the effects that the upper-scale multicellular cell potentials may provoke on the lower-scale cellular transcription following the virtual processes of Fig. 1a and b. In our model a simple component, the initially depolarized or polarized central cell, can iterate its state with time in response to a collectively computed macroscopic property, the polarized or depolarized potentials of the neighboring cells forming the multicellular aggregate. Thus, the central cell can detect the states of neighboring cells from the induced membrane potential changes that eventually impact on the protein transcription rates. Our bioelectrical model involves top-down and bottom-up mechanisms schematically shown in Fig. 1c.Fig. 1(**a**) Scheme of the multicellular aggregate composed of a central cell and *n* neighboring cells. At time *t* = 0 the central cell is in a *depolarized* state (*blue*) characterized by a low absolute value \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \left| V \right| of the negative membrane potential *V* while the neighboring cells are in a *polarized* state (*red*) characterized by high \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \left| V \right|. At *t* > 0, the intercellular connectivity is established (*arrow*), allowing the polarized neighboring cells to repolarize the central cell. The expressions of two proteins A and B are coupled through the cell potential *V*. Because of the different regulations assumed for the *V*-dependent transcriptional rates of proteins A and B, the initially *similar* expression levels and concentrations *p*A and *p*B can become *distinct* after the central cell repolarization. (**b**) In the opposite situation, the central cell would be *polarized* (high \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \left| V \right|) while the neighboring cells are *depolarized* (low \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \left| V \right|) at time *t* = 0. Now, the initially *distinct* concentrations of proteins A and B can become *similar* after the central cell depolarization. (**c**) We attempt to frame the interplay between the bioelectrical and biochemical networks using the top-down and bottom-up mechanisms shown in the scheme. These mechanisms are fully described in the model section.

We emphasize that the simulated conditions of Figs. 1a and b can be physiologically meaningful. In particular, a central cell surrounded by a finite number of normally polarized (depolarized) neighboring cells can still assume a depolarized (polarized) membrane potential when the voltage-gated intercellular connections are sufficiently weak. In particular, it is an experimental fact that relatively small depolarized patches can be surrounded by hyperpolarized extensive regions in development, regeneration, and initial tumorigenesis{{cite key="CR4" doi="10.1016/j.cell.2021.02.034" pmid="33826908" label="4." text="Levin, 2021"}},{{cite key="CR5" doi="10.1016/j.physrep.2022.12.003" label="5." text="Cervera et al., 2023"}}.

## Bioelectrical model

The model considers the case of a cell that expresses two generic proteins with opposite functional dependencies of their transcription rates \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 r_{m,k} (V) on the absolute cell potential \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \left| V \right| (Figs. 1 and 2), where k = protein A and protein B. In this cell, the voltage-dependent rate of protein A decreases with \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \left| V \right| (*negative* regulation) while that of protein B increases with \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \left| V \right| (*positive* regulation). Because of the negative values of the cell potential, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \left| V \right| is equivalent to –*V* here. In this bioelectrical model, the transcription rates \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 r_{m,k} (V) can be functions of the cell potential*V* because the concentrations *S*k of the respective signaling ions or molecules depend on *V*, thus providing the feedback between the bioelectric and genetic networks of Fig. 2. Experimentally, the voltage-gated ion channels of Fig. 2 could be polarizing potassium channels and depolarizing sodium and calcium channels{{cite key="CR8" label="8." text="8."}},{{cite key="CR9" doi="10.3390/cancers7020813" pmid="26010603" label="9." text="Rao et al., 2015"}},{{cite key="CR11" doi="10.1126/science.aau7187" pmid="32467389" label="11." text="Krawczyk et al., 2020"}},{{cite key="CR12" doi="10.1038/s41467-022-34363-w" pmid="36335122" label="12." text="Sempou et al., 2022"}}, which are characterized by their rapid conductance responses to changes in the cell membrane potential, thus being central to the cell depolarization and repolarization phenomena that influence protein transcription{{cite key="CR4" doi="10.1016/j.cell.2021.02.034" pmid="33826908" label="4." text="Levin, 2021"}},{{cite key="CR5" doi="10.1016/j.physrep.2022.12.003" label="5." text="Cervera et al., 2023"}},{{cite key="CR8" label="8." text="8."}},{{cite key="CR11" doi="10.1126/science.aau7187" pmid="32467389" label="11." text="Krawczyk et al., 2020"}},{{cite key="CR12" doi="10.1038/s41467-022-34363-w" pmid="36335122" label="12." text="Sempou et al., 2022"}}. As to the case of signaling ions and molecules, proteins, and transcription factors whose inside levels could be regulated by the cell potential, specific cases are given in References{{cite key="CR4" doi="10.1016/j.cell.2021.02.034" pmid="33826908" label="4." text="Levin, 2021"}}–{{cite key="CR6" doi="10.3389/fcell.2022.772230" pmid="35237593" label="6." text="George et al., 2022"}},{{cite key="CR11" doi="10.1126/science.aau7187" pmid="32467389" label="11." text="Krawczyk et al., 2020"}},{{cite key="CR12" doi="10.1038/s41467-022-34363-w" pmid="36335122" label="12." text="Sempou et al., 2022"}},{{cite key="CR38" doi="10.1016/j.ydbio.2024.11.002" pmid="39521163" label="38." text="Mahadeva et al., 2025"}}. Note here that, while gene expression is also mediated by intracellular signal transducers and biochemical pathways essential to the expression of differentiation factors, bioelectricity may influence also the timing of pluripotency genes{{cite key="CR12" doi="10.1038/s41467-022-34363-w" pmid="36335122" label="12." text="Sempou et al., 2022"}}.Fig. 2The bioelectrical and transcriptional feedback for the case of two generic proteins A and B whose transcriptions are modulated by the cell potential *V* that is regulated in turn by two ion channels of conductances \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 G_{dep} and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 G_{pol}. These additional channel proteins modulate the potential *V* by attempting to establish the equilibrium potentials potentials \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 E_{dep} and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 E_{pol} characteristic of the depolarized (*dep*) and polarized (*pol*) cell states{{cite key="CR5" doi="10.1016/j.physrep.2022.12.003" label="5." text="Cervera et al., 2023"}}. Note that that proteins A (−*, negative* regulation) and B (+, *positive* regulation) are assumed to have opposite dependencies of their transcription rates on the absolute value \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \left| V \right| of the cell potential; see Fig. 1. In the model, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 S_{{k}} are the signaling ion or molecule concentrations and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 S_{{{0,k}}} are their reference values, with k = A and B. Because the cell potential *V* < 0, the absolute value |*V*| can be replaced by − *V*. The use of |*V*| should make it easier to identify the different cell potential regulations, negative or positive, of proteins A and B here.

In Fig. 2, the transcription and translation of proteins A and B are described by a set of kinetic equations for the mRNA (*m*A and *m*B) and protein (*p*A and *p*B) concentrations, respectively. These concentrations are relative numbers defined in terms of absolute reference values that would depend on the system considered. The mRNA transcription (\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 r_{{{m,k}}}^{{}}) and protein translation (\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 r_{{{p,k}}}) rate constants, together with their respective degradation rates (\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 d_{{{m,k}}} and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 d_{{{p,k}}}), k = A and B, are effective values for the multiple kinetic steps that may be involved in real cases. In the model, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 r_{{{m,k}}}^{{o}}, k = A and B, are reference values for the proteins transcriptional rates. Note that molecular diffusion within the cell is ignored because it should be relatively fast compared with the underlying genetic processes{{cite key="CR5" doi="10.1016/j.physrep.2022.12.003" label="5." text="Cervera et al., 2023"}}.

The central and neighboring cells in the aggregate do not constitute an isolated system but they are immersed in a microenvironment that fixes the external ionic concentrations and equilibrium potentials potentials \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 E_{{{dep}}} and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 E_{{{pol}}} characteristic of the *dep* and *pol* cell states. Also, all cells in the aggregate are ruled by the same equations. For every cell, the polarization state is modulated by the electrical currents \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 I_{{{dep}}} and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 I_{{{pol}}} flowing through the *dep* and *pol* channels, respectively, that connect the cell cytoplasm with the external microenvironment. In the balance equation for the cell potential *V* of Fig. 2, *C* is the cell capacitance, *z* is the number of effective charges for channel gating, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 V_{{{th,dep}}} = - V_{{T}} and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 V_{{{pol}}} = - V_{{T}} are the threshold potentials of the channels{{cite key="CR8" label="8." text="8."}}. The thermal potential is defined as VT = *RT*/*F* = 27 mV, where *R* is the gas constant, *T* = 310 K is the temperature, and *F* is the Faraday constant{{cite key="CR8" label="8." text="8."}}. We assume the channel equilibrium potentials take the limiting values \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 E_{{{pol}}} = −60 mV and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 E_{{{dep}}} = 0 mV, which should be approximately constant provided that the cell is in contact with a comparatively large microenvironment so that the extracellular ionic concentrations do not change with time{{cite key="CR5" doi="10.1016/j.physrep.2022.12.003" label="5." text="Cervera et al., 2023"}}. Note also that the number of ions to be transported across the membrane in order to establish a given value of *V* is usually small compared with the total number of ions in the cell. This fact, together with the continuous action of the membrane ion pumps{{cite key="CR8" label="8." text="8."}}, should result in approximately constant intracellular concentrations and equilibrium potentials.

The intercellular connectivity allows to integrate the individual cell state into the multicellular aggregate. This higher spatial scale permits the *enhancement* of morphologically instructive transitions or the collective *compensation* of local disruptive perturbations in the cell polarization, as needed in particular biological stages{{cite key="CR24" doi="10.1016/j.bbagen.2023.130440" pmid="37527731" label="24." text="Cervera et al., 2023"}}. Experimentally, specific bioelectric changes can contribute to tail regeneration, brain repair, and the induction of ectopic eyes{{cite key="CR4" doi="10.1016/j.cell.2021.02.034" pmid="33826908" label="4." text="Levin, 2021"}},{{cite key="CR7" doi="10.1016/j.ydbio.2017.08.032" pmid="29291972" label="7." text="McLaughlin et al., 2018"}},{{cite key="CR25" doi="10.1016/j.bpj.2019.01.029" pmid="30799071" label="25." text="Durant et al., 2019"}}–{{cite key="CR28" doi="10.1242/dev.073759" pmid="22159581" label="28." text="Pai et al., 2012"}}. Also, modifications of the intercellular connectivity may trigger transitions between instructive multicellular patterns{{cite key="CR5" doi="10.1016/j.physrep.2022.12.003" label="5." text="Cervera et al., 2023"}},{{cite key="CR7" doi="10.1016/j.ydbio.2017.08.032" pmid="29291972" label="7." text="McLaughlin et al., 2018"}},{{cite key="CR20" doi="10.3390/ijms161126065" pmid="26610482" label="20." text="Emmons-Bell et al., 2015"}},{{cite key="CR27" doi="10.3389/fncel.2020.00136" pmid="32528251" label="27." text="Pai et al., 2020"}},{{cite key="CR29" doi="10.1038/s41467-018-06693-1" pmid="30291250" label="29." text="Glen et al., 2018"}}.

Fig. 3a displays a model that qualitatively reproduces the typical experimental dependence of the intercellular conductance on the trans-junctional potential difference{{cite key="CR5" doi="10.1016/j.physrep.2022.12.003" label="5." text="Cervera et al., 2023"}},{{cite key="CR30" doi="10.1126/sciadv.abb3076" pmid="32923588" label="30." text="Shui et al., 2020"}},{{cite key="CR31" doi="10.3390/cancers13215300" pmid="34771463" label="31." text="Riol et al., 2021"}}. Figure 3b shows the balance equation for the cell potential *V*, which changes because of both the channel currents *I*dep and *I*pol of Fig. 2 and the intercellular current *I**ij* between the central cell *i* and all its neighboring cells *j*. The same equation applies to the neighboring cells *j*. The negative differential resistance region of Fig. 3a, which is observed at high enough potential differences between two neighboring cells, contributes to the regionalization of the multicellular aggregate in separated depolarized and polarized modules{{cite key="CR5" doi="10.1016/j.physrep.2022.12.003" label="5." text="Cervera et al., 2023"}},{{cite key="CR31" doi="10.3390/cancers13215300" pmid="34771463" label="31." text="Riol et al., 2021"}}. The integration of particular single-cell states into modules results in spatio-temporal patterns that are instructive for development and regeneration because the different bioelectrical modules eventually lead to distinct downstream gene expression regions{{cite key="CR4" doi="10.1016/j.cell.2021.02.034" pmid="33826908" label="4." text="Levin, 2021"}},{{cite key="CR5" doi="10.1016/j.physrep.2022.12.003" label="5." text="Cervera et al., 2023"}}.Fig. 3(**a**) The conductance *G**ij* of the intercellular junction between two neighboring cells i and j as a function of the cell potentials difference *V*i – *V*j. In this model, \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 G_{{{GJ}}}^{{o}} /G_{{{ref}}} is the maximum conductance relative to a reference conductance \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 G_{{{ref}}} and *V*0 = 18 mV is a constant potential that controls the width of the bell-shaped function{{cite key="CR5" doi="10.1016/j.physrep.2022.12.003" label="5." text="Cervera et al., 2023"}}. (**b**) Note that the cells are not isolated but in contact with their microenvironment. Thus, every cell potential depends on both the charge transfer between the cell and its microenvironment and the charge transfer between the cell and the neighboring cells. Consequently, the potential *V**i* of a given cell *i* can change because of the channel currents *I*dep,*i* and *I*pol,*i* of Fig. 2 and the intercellular currents \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 I_{ij} = G_{ij} (V_{j} - V_{i} ), which gives the sum of currents over the number of nearest neighbor (nn) cells *j*. The neighboring cells are also connected between them. Thus, the bottom-up effect of the central cell on neighboring cells is fully accounted for in the model: all neighboring cells *j* are bioelectrically connected to the central cell *i* through intercellular currents. In this way, the membrane potential of all cells in the aggregate can change because of the feedback mechanism.

In this multiscale model, the influence of the cell membrane potential on the subcellular proteins transcription (Fig. 2) is extended to a higher scale where the multicellular potentials influence the cell potential itself (Fig. 3). Also, because of the dependence of the cell potential *V* on the ionic concentrations and channels conductances (Fig. 2), *V* can contribute to the internal cell representation of the external environment, including the neighboring cells (Fig. 3). At the upper scale, the dynamics of multicellular potentials can reflect biologically-instructive external events{{cite key="CR4" doi="10.1016/j.cell.2021.02.034" pmid="33826908" label="4." text="Levin, 2021"}},{{cite key="CR32" doi="10.1098/rstb.2019.0763" pmid="33487108" label="32." text="Hanson, 2021"}}, similarly as neuronal spatio-temporal patterns constitute mental representations of the outside world{{cite key="CR33" doi="10.1162/neco_a_01696" pmid="39141803" label="33." text="Monk et al., 2024"}}.

## Results and discussion

We analyze now how the neighboring cell potentials influence the central cell potential and protein transcription in the cases of Figs. 1a and b. In this way, a simple component (the central cell) can modulate its subcellular transcriptional state in response to a collectively computed higher-scale property (the bioelectrical state of the multicellular aggregate). Figures 4a–d show the time-dependent cell potential and concentrations of proteins A and B in the central cell for different intercellular connectivity \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 G_{{{GJ}}}^{{o}} /G_{{{ref}}} (Fig. 3) and *n* = 7 neighboring cells. The dynamics of the cell potential are characterized by relatively fast bioelectric relaxation times *C/G*dep of the order of 1 s, to be compared with protein transcription times of the order of 1 h{{cite key="CR5" doi="10.1016/j.physrep.2022.12.003" label="5." text="Cervera et al., 2023"}}. Two opposite situations are simulated: initially, the central cell is in a depolarized (low \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \left| V \right|) state and the neighboring cells are in a polarized (high \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \left| V \right|) state in the case of Figs. 4a and b; on the contrary, the central cell is in a polarized (high \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \left| V \right|) state and the neighboring cells are in a depolarized (low \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \left| V \right|) state in Figs. 4c and 4d.Fig. 4(**a**) The time-dependent central cell potential *V* and protein concentrations *p*k (k = A, B) in the initially *depolarized central cell* for a number{{cite key="CR5" doi="10.1016/j.physrep.2022.12.003" label="5." text="Cervera et al., 2023"}},{{cite key="CR35" doi="10.1002/glia.22924" pmid="26435164" label="35." text="Ma et al., 2016"}}
*n* = 7 of *neighboring polarized cells* and the intercellular conductance ratio \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 G_{{{GJ}}}^{{o}} /G_{{{ref}}} = 0.1 (*weak* connectivity){{cite key="CR5" doi="10.1016/j.physrep.2022.12.003" label="5." text="Cervera et al., 2023"}},{{cite key="CR31" doi="10.3390/cancers13215300" pmid="34771463" label="31." text="Riol et al., 2021"}}. (**b**) The case of (**a**) but now with \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 G_{{{GJ}}}^{{o}} /G_{{{ref}}} = 1.0 (*strong* connectivity){{cite key="CR5" doi="10.1016/j.physrep.2022.12.003" label="5." text="Cervera et al., 2023"}},{{cite key="CR31" doi="10.3390/cancers13215300" pmid="34771463" label="31." text="Riol et al., 2021"}}. (**c**) The time-dependent cell potential and concentrations of proteins A and B in the initially *polarized central cell* for a number *n* = 7 *neighboring depolarized cells* and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 G_{{{GJ}}}^{{o}} /G_{{{ref}}} = 0.1 (*weak* connectivity). (**d**) The case of (**c**) but now with \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 G_{{{GJ}}}^{{o}} /G_{{{ref}}} = 1.0 (*strong* connectivity). The scales (*bottom*) correspond to the central and neighboring cells potentials and the protein concentrations in the central cell. In all cases, the insets show the cell states initially and at times sufficiently large for the steady state values of potential and protein concentrations to have been achieved. These concentrations are relative numbers that depend on the system considered. The time units are those of the cell potential relaxation time{{cite key="CR5" doi="10.1016/j.physrep.2022.12.003" label="5." text="Cervera et al., 2023"}},{{cite key="CR39" doi="10.1039/c5tb00144g" pmid="32262456" label="39." text="Rocha et al., 2015"}}
\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \normalsize C/G_{{{ref}}} = 1 s, so that the protein concentration relaxation times would be in the delayed range 1 h – 1 day{{cite key="CR4" doi="10.1016/j.cell.2021.02.034" pmid="33826908" label="4." text="Levin, 2021"}},{{cite key="CR5" doi="10.1016/j.physrep.2022.12.003" label="5." text="Cervera et al., 2023"}},{{cite key="CR25" doi="10.1016/j.bpj.2019.01.029" pmid="30799071" label="25." text="Durant et al., 2019"}}. In the simulations, the channel conductances \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 G_{{{dep}}} /G_{{{ref}}} = 1.5 and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 G_{{{pol}}} /G_{{{ref}}} = 0.5 for the initially depolarized central cell and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 G_{{{dep}}} /G_{{{ref}}} = 0.5 and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 G_{{{pol}}} /G_{{{ref}}} = 1.5 for the initially polarized central cell, are assumed{{cite key="CR5" doi="10.1016/j.physrep.2022.12.003" label="5." text="Cervera et al., 2023"}}. For the neighboring cells, *G*dep/*G*ref = *G*pol/*G*ref = 1. We have also introduced the rate constants \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 r_{{{m,k}}}^{{o}} = \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 r_{{{p,k}}} = 0.2 min−1 and the degradation \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 d_{{{m,k}}} = \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 d_{{{p,k}}} = 0.005 min−1 for k = A and B proteins{{cite key="CR5" doi="10.1016/j.physrep.2022.12.003" label="5." text="Cervera et al., 2023"}}.

The initial bioelectrical state of a weakly connected central cell cannot be changed by the neighboring cells; thus, the changes observed in the proteins transcription are moderate in this case (Figs. 4a and c). On the contrary, significant top-down effects, demonstrated by the bioelectrical and transcriptional changes, are feasible for strong intercellular connectivity (Figs. 4b and d). In Figs. 4a and b, the attempts to repolarize the central cell caused by the polarized neighboring cells induce a decrease in the expression of protein A and an increase in the case of protein B. On the contrary, in Figs. 4c and d, the attempts to depolarize the central cell caused by the depolarized neighboring cells induces just the opposite changes in the protein expressions: protein A concentration increases while protein B concentration decreases.

Remarkably, the model simulations suggest that *similar* proteins expressions can become *different* by cell repolarization (Fig. 4b) while *different* proteins expressions can become *similar* by cell depolarization (Fig. 4d), as qualitatively shown in Fig. 1. Experimentally, changes in the cell polarization state can be induced by acting on the ion channel and intercellular junction conductances, which could be modified by the injection of specific mRNAs or the independent blocking of the *dep* and *pol* channels and the intercellular conductance{{cite key="CR4" doi="10.1016/j.cell.2021.02.034" pmid="33826908" label="4." text="Levin, 2021"}},{{cite key="CR24" doi="10.1016/j.bbagen.2023.130440" pmid="37527731" label="24." text="Cervera et al., 2023"}},{{cite key="CR31" doi="10.3390/cancers13215300" pmid="34771463" label="31." text="Riol et al., 2021"}}. These operational procedures should eventually result in downstream protein transcription changes{{cite key="CR4" doi="10.1016/j.cell.2021.02.034" pmid="33826908" label="4." text="Levin, 2021"}},{{cite key="CR23" doi="10.1038/s41598-024-79087-7" pmid="39528615" label="23." text="Cervera et al., 2024"}},{{cite key="CR27" doi="10.3389/fncel.2020.00136" pmid="32528251" label="27." text="Pai et al., 2020"}}.

Fig. 4b emphasizes the close correspondence of the *two-state bioelectrical memory*, characterized by the equilibrium potentials \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 E_{{{pol}}} = −60 mV (*polarized* cell state) and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 E_{{{dep}}} = 0 mV (*depolarized* cell state), with the *two-state biochemical memory* characterized by the respective protein concentrations \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 p_{{A}} \ne p_{{B}} and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 p_{{A}} \simeq p_{{B}}. In this way, the cell potential-dependent transcription of Fig. 2 establishes a *multicellular interplay* between bioelectrical and biochemical magnitudes of experimental relevance{{cite key="CR4" doi="10.1016/j.cell.2021.02.034" pmid="33826908" label="4." text="Levin, 2021"}},{{cite key="CR6" doi="10.3389/fcell.2022.772230" pmid="35237593" label="6." text="George et al., 2022"}},{{cite key="CR11" doi="10.1126/science.aau7187" pmid="32467389" label="11." text="Krawczyk et al., 2020"}},{{cite key="CR12" doi="10.1038/s41467-022-34363-w" pmid="36335122" label="12." text="Sempou et al., 2022"}}.

Figures 5a–c show the central and neighboring cells potentials, together with the concentrations of proteins A and B in the central cell, as a function of the number of neighboring cells in the surrounding patch at different intercellular connectivity. The initial conditions for this multicellular aggregate are similar to those of Figs. 4a and b. At *t* = 0, the central cell is characterized by a low value of \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \left| V \right| while the neighboring cells show high values \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 \left| V \right|, thus attempting to repolarize the initially depolarized central cell. The steady-state protein concentrations achieved at large enough times show significant changes of the proteins transcription in the central cell when the number of neighboring cells is high enough, which emphasizes again the scale-dependent nature of the top-down effects.Fig. 5(**a**) The steady-state concentrations *p*k of proteins A and B in the initially depolarized central cell as a function of the number of neighboring cells in the surrounding patch at fixed intercellular connectivity{{cite key="CR5" doi="10.1016/j.physrep.2022.12.003" label="5." text="Cervera et al., 2023"}},{{cite key="CR31" doi="10.3390/cancers13215300" pmid="34771463" label="31." text="Riol et al., 2021"}}
\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 G_{{{GJ}}}^{{o}} /G_{{{ref}}} = 0.1. **(b**) The case \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 G_{{{GJ}}}^{{o}} /G_{{{ref}}} = 0.2. (c) The case \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 G_{{{GJ}}}^{{o}} /G_{{{ref}}} = 1.0. The scales show the central and neighboring cells potentials and the protein concentrations in the central cell.

Interestingly, the central cell can *measure* the number of neighboring cells and *learn* their bioelectrical state (Fig. 3) from the membrane potential-induced changes (Fig. 5). Also, the effects of increasing the connectivity (Figs. 5a–c) loosely resembles the synaptic reinforcement in neural learning. In our case, the central cell should have a *sufficiently high* intercellular conductance \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 G_{{{GJ}}}^{{o}} /G_{{{ref}}} with the neighboring cells to *learn* and *establish* the new transcriptional state, characterized by the protein concentrations \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 p_{{A}} \ne p_{{B}} (Fig. 5c), from the initially different state with \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 p_{{A}} \simeq p_{{B}}(Fig. 5a).

Experimentally, higher-scale effects on the central cell potential have been observed in the electrical activity of non-excitable cell aggregates{{cite key="CR34" doi="10.1002/advs.202307938" pmid="38526185" label="34." text="Rühl et al., 2024"}} as well as in astrocytes coupled through networks of gap junctions{{cite key="CR35" doi="10.1002/glia.22924" pmid="26435164" label="35." text="Ma et al., 2016"}}. In the second case, the aggregate connectivity can compensate for local changes in the extracellular potassium concentration that would depolarize the central cell otherwise{{cite key="CR35" doi="10.1002/glia.22924" pmid="26435164" label="35." text="Ma et al., 2016"}}. Taking together, Figs. 4 and 5 emphasize the role of intercellular communication in adaptive transcription and suggest the *bioelectrical reprograming* of cells via targeting the ion channel and junction proteins that regulate single-cell and multicellular potentials{{cite key="CR4" doi="10.1016/j.cell.2021.02.034" pmid="33826908" label="4." text="Levin, 2021"}},{{cite key="CR5" doi="10.1016/j.physrep.2022.12.003" label="5." text="Cervera et al., 2023"}},{{cite key="CR11" doi="10.1126/science.aau7187" pmid="32467389" label="11." text="Krawczyk et al., 2020"}},{{cite key="CR12" doi="10.1038/s41467-022-34363-w" pmid="36335122" label="12." text="Sempou et al., 2022"}},{{cite key="CR31" doi="10.3390/cancers13215300" pmid="34771463" label="31." text="Riol et al., 2021"}}.

Note also that *abnormally depolarized* cell potentials and *low intercellular coupling* abolish the potential-dependent transcription because the central cell cannot keep different concentrations of proteins A and B (Figs. 4a and 5a) in the model of Figs. 1 and 2. This fact emphasizes the need of establishing the specific potential-dependent transcriptions characteristic of each biosystem. Here, possible applications are electrogenetic circuits where the transcriptional control of mammalian cells is regulated by the coupling between bioelectrical and biochemical signals{{cite key="CR11" doi="10.1126/science.aau7187" pmid="32467389" label="11." text="Krawczyk et al., 2020"}}, embryonic differentiation processes where the cell potential influences the timing of crucial pluripotency genes{{cite key="CR12" doi="10.1038/s41467-022-34363-w" pmid="36335122" label="12." text="Sempou et al., 2022"}}, and the changes in cell depolarization and intercellular connectivity characteristic of the initial stages of tumorigenesis; see Refs{{cite key="CR4" doi="10.1016/j.cell.2021.02.034" pmid="33826908" label="4." text="Levin, 2021"}},{{cite key="CR31" doi="10.3390/cancers13215300" pmid="34771463" label="31." text="Riol et al., 2021"}}. and references therein.

A *Methods* section that makes reference to the software and input data options needed to reproduce the simulations of Figs. 4 and 5 with the equations of Figs. 2 and 3 is also included. In addition, the simulations data are available from the corresponding authors on reasonable request.

Spatio-temporal patterns with different cell potentials and protein expressions, which are characteristic of developmental processes{{cite key="CR4" doi="10.1016/j.cell.2021.02.034" pmid="33826908" label="4." text="Levin, 2021"}}, have been described in recent simulations; see Ref{{cite key="CR36" doi="10.1016/j.compbiomed.2024.108964" pmid="39106669" label="36." text="Cervera et al., 2024"}} and references therein. Figure 6 shows the close correspondence between the different depolarized and polarized regions of a multicellular aggregate and the distinct transcriptions of proteins A and B. The changes in the protein concentrations that occur in the left and right regions of the multicellular aggregate can be understood from the results of Figs. 4 and 5. The oscillatory correlations of the *bioelectrical cell states* with the *protein expression levels* suggests an instructive role for membrane potentials reminiscent of biological *symmetry breaking* and *segmentation* phenomena{{cite key="CR5" doi="10.1016/j.physrep.2022.12.003" label="5." text="Cervera et al., 2023"}},{{cite key="CR37" doi="10.1146/annurev-biophys-111521-102500" pmid="35119944" label="37." text="Di Talia et al., 2022"}}.Fig. 6Time evolution of cell potentials (*top*) and protein concentrations (*bottom*) for cells # 1 (*left* region) and 2 (*right* region) of a multicellular aggregate with *N* = 1165 cells. In this simulation, the channel proteins are also regulated by the cell potential *V*: the *pol* channel is negatively regulated by *V* while the *dep* channel is positively regulated by *V*, which results in oscillatory cell potentials and protein A and B concentrations. The dynamic d*epolarized* (*blue*) and *polarized* (*red*) bands arise from an initial symmetry-breaking (*dashed* line): the mRNA transcription rate of the *pol* channel protein{{cite key="CR5" doi="10.1016/j.physrep.2022.12.003" label="5." text="Cervera et al., 2023"}} is \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 r_{{{m,pol}}}^{{o}} = 1.5 min−1 in the *left* 20% region of the aggregate while it decreases to \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 r_{{{m,pol}}}^{{o}} = 0.75 min−1 in the *right* 80% region. On the contrary, the mRNA of the *dep* channel protein is \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 r_{{{m,dep}}}^{{o}} = 1.0 min−1 throughout the whole aggregate. The other rates{{cite key="CR5" doi="10.1016/j.physrep.2022.12.003" label="5." text="Cervera et al., 2023"}},{{cite key="CR36" doi="10.1016/j.compbiomed.2024.108964" pmid="39106669" label="36." text="Cervera et al., 2024"}} are \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 r_{{{p,k}}} = 1.0 min−1 and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 d_{{{m,k}}} = \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 d_{{{p,k}}} = 0.2 min−1, with the reference concentration{{cite key="CR5" doi="10.1016/j.physrep.2022.12.003" label="5." text="Cervera et al., 2023"}}
\documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 p_{{{0,k}}} = 80, for the channel proteins k = *pol* and *dep*. As to the rates of proteins A and B, they are \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 r_{{{m,k}}}^{{o}} = 2.0 min−1 and \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 r_{{{p,k}}} = 2.0 min−1, with the degradation rates \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 d_{{{p,k}}} = 0.4 min−1 and the reference concentrations \documentclass[12pt]{minimal}
 \usepackage{amsmath}
 \usepackage{wasysym} 
 \usepackage{amsfonts} 
 \usepackage{amssymb} 
 \usepackage{amsbsy}
 \usepackage{mathrsfs}
 \usepackage{upgreek}
 \setlength{\oddsidemargin}{-69pt}
 p_{{{0,k}}} = 80, k = A and B. As in Fig. 4, *t* is in *C/G*dep units, which gives cell potential times of the order of 1 s and protein transcription times of the order of 1 h{{cite key="CR5" doi="10.1016/j.physrep.2022.12.003" label="5." text="Cervera et al., 2023"}},{{cite key="CR36" doi="10.1016/j.compbiomed.2024.108964" pmid="39106669" label="36." text="Cervera et al., 2024"}}.

Experimentally, changes in membrane potentials synchronously control the somite’s formation periodicity and growth for regular body pattern formation during somitogenesis; see Ref{{cite key="CR38" doi="10.1016/j.ydbio.2024.11.002" pmid="39521163" label="38." text="Mahadeva et al., 2025"}}. and references therein. Using chick embryos, it has been demonstrated that both temporal and spatial features can be simultaneously controlled by the cell potential of somite-forming cells, as reflected by the biochemical and structural changes{{cite key="CR38" doi="10.1016/j.ydbio.2024.11.002" pmid="39521163" label="38." text="Mahadeva et al., 2025"}}.

## Conclusions

In Biology, feedback *loops* that couple different mechanisms occurring at distinct scales are commonplace. Here, we have considered a simple model for the interplay between bioelectricity and transcription using a *top-down perspective* that emphasizes intercellular communication (Fig. 1). We characterize the bioelectrical networks using voltage-gated single-cell channels and intercellular junctions (Figs. 2 and 3). Cell potentials are particularly suited to show top-down phenomena because of their sensitivity to different environmental chemical, mechanical, and electrical signals{{cite key="CR4" doi="10.1016/j.cell.2021.02.034" pmid="33826908" label="4." text="Levin, 2021"}},{{cite key="CR5" doi="10.1016/j.physrep.2022.12.003" label="5." text="Cervera et al., 2023"}},{{cite key="CR14" doi="10.1016/j.isci.2023.108398" pmid="38034358" label="14." text="Manicka et al., 2023"}},{{cite key="CR39" doi="10.1039/c5tb00144g" pmid="32262456" label="39." text="Rocha et al., 2015"}}. The resulting bioelectrical adaptive transcription offers new insights complementary to the common bottom-up description. While our *feedback* does not address the general philosophical issues of causation, other problems that can be related to ours involve coarse-graining mechanisms{{cite key="CR2" doi="10.1098/rsta.2016.0338" pmid="29133440" label="2." text="Flack, 2017"}}, emergence theories{{cite key="CR40" doi="10.1098/rsfs.2011.0110" label="40." text="Ellis et al., 2012"}},{{cite key="CR41" doi="10.1098/rsfs.2011.0070" pmid="22419988" label="41." text="Davies, 2012"}}, the nature of evolutionary dynamics{{cite key="CR42" doi="10.1146/annurev-conmatphys-062910-140509" label="42." text="Goldenfeld et al., 2011"}}, the physical influence of initial and boundary conditions on the differential equations that represent lower-level processes{{cite key="CR43" doi="10.1098/rsfs.2011.0067" pmid="23386960" label="43." text="Noble, 2012"}}, and the role of collective intelligence across the biological scales of morphogenesis, with an emphasis on top-down strategies{{cite key="CR44" doi="10.1098/rsif.2016.0555" pmid="27807271" label="44." text="Pezzulo et al., 2016"}},{{cite key="CR45" doi="10.1038/s42003-024-06037-4" pmid="38548821" label="45." text="McMillen et al., 2024"}}. One attractive feature of top-down control is the possibility to induce multi-modal downstream effects (whole organogenesis, appendage regeneration, complex organ repair) with relatively simple triggers{{cite key="CR44" doi="10.1098/rsif.2016.0555" pmid="27807271" label="44." text="Pezzulo et al., 2016"}}. The ability to induce modular, context-sensitive, and self-limiting cascades without micromanaging the outcomes{{cite key="CR46" doi="10.1002/bies.202400196" pmid="39623868" label="46." text="Levin, 2025"}} should be of potential importance to biomedical applications{{cite key="CR47" doi="10.1039/c5ib00221d" pmid="26571046" label="47." text="Pezzulo et al., 2015"}}.

Recent work has also examined different *measures of causation*, thus contributing to the understanding of the concept across disparate fields with different measures of it{{cite key="CR48" doi="10.3390/e27080825" pmid="40870297" label="48." text="Comolatti et al., 2025"}}. Interestingly, it was noted that macroscale effects could limit the expected uncertainties in causal relationships, leading to more robust causes at higher levels{{cite key="CR48" doi="10.3390/e27080825" pmid="40870297" label="48." text="Comolatti et al., 2025"}}, as loosely suggested by the *community* effects of Figs. 4 and 5. Note that the assumption that the update rules of Figs. 2 and 3 change with the time-dependent cell potentials immediately leads to dynamical equations and cell states that mutually influence each other{{cite key="CR41" doi="10.1098/rsfs.2011.0070" pmid="22419988" label="41." text="Davies, 2012"}}. Also, when the timescales of bioelectricty (membrane potential) and transcription (gene expression) are very different, the use of a steady-state approximation for the membrane potential changes would be possible{{cite key="CR49" doi="10.1016/j.nanoen.2018.12.023" label="49." text="Catacuzzeno et al., 2019"}}.

The model simulations, which could be extended to the case of biomechanically-regulated and oscillatory processes{{cite key="CR5" doi="10.1016/j.physrep.2022.12.003" label="5." text="Cervera et al., 2023"}},{{cite key="CR50" doi="10.1016/j.jtbi.2022.111338" pmid="36343668" label="50." text="Carvalho, 2023"}}–{{cite key="CR53" doi="10.1038/s41598-025-15071-z" pmid="40813891" label="53." text="Félix et al., 2025"}}, make three predictions: (*i*) shifts in membrane potential may allow transitions between gene expression states, (*ii*) in the case of different cell potential-gated transcriptions, depolarized cells cannot control the distinct gene expressions as effectively as polarized cells, and (*iii*) community effects should permit to extend the single-cell control to the multicellular level. Indeed, the multicellular system can modulate the transcription of two proteins A and B characterizing the single-cell state (Figs. 4, 5, 6). Thus, the transcriptional changes associated with cell depolarization and repolarization phenomena can produce adaptive protein expression changes modulated by the intercellular connectivity{{cite key="CR23" doi="10.1038/s41598-024-79087-7" pmid="39528615" label="23." text="Cervera et al., 2024"}},{{cite key="CR36" doi="10.1016/j.compbiomed.2024.108964" pmid="39106669" label="36." text="Cervera et al., 2024"}},{{cite key="CR54" doi="10.1016/j.biosystems.2024.105381" pmid="39701407" label="54." text="Lissek, 2025"}},{{cite key="CR55" doi="10.1111/febs.17324" pmid="39609264" label="55." text="Lissek, 2025"}}, with immediate consequences on the transcription of proteins A and B. This result, which emphasizes the role of both the single-cell and multicellular scales in Biology{{cite key="CR3" label="3." text="3."}}–{{cite key="CR5" doi="10.1016/j.physrep.2022.12.003" label="5." text="Cervera et al., 2023"}},{{cite key="CR56" doi="10.1098/rstb.2009.0221" pmid="20008397" label="56." text="Brenner, 2010"}},{{cite key="CR57" doi="10.1038/s41598-017-15182-2" pmid="29118414" label="57." text="Gatenby et al., 2017"}}, should be significant for bioelectrically-influenced developmental and regeneration processes{{cite key="CR4" doi="10.1016/j.cell.2021.02.034" pmid="33826908" label="4." text="Levin, 2021"}},{{cite key="CR5" doi="10.1016/j.physrep.2022.12.003" label="5." text="Cervera et al., 2023"}},{{cite key="CR13" doi="10.3389/fcell.2021.739024" pmid="34621752" label="13." text="McMillen et al., 2021"}}.

## Methods

The algorithm employed in Figs. 4 and 5 has been implemented using *html/javascript*. The calculations take advantage of the vastly different characteristic times of bioelectricity (cell potential) and transcription (gene expression). Initially, the time evolution of the electrical potential is numerically calculated and the protein concentrations are assumed constant. After a time much longer than the bioelectrical time but shorter than the transcription time, when the potential no longer changes, the evolution of the protein concentrations is analytically calculated (see *Supplemental Information*). Figure 6 requires a full numerical integration of the evolution equations and the algorithm used in this case is described in Reference{{cite key="CR36" doi="10.1016/j.compbiomed.2024.108964" pmid="39106669" label="36." text="Cervera et al., 2024"}}.

## Supplementary Information

Supplementary Information.

## Bibliography

- {{cite key="CR1" doi="10.1007/s10838-024-09686-5" label="1." text="Haddad et al., 2025"}} Haddad (2025). Demystifying Downward Causation in Biology J. Gen. Philos. Sci.
- {{cite key="CR2" doi="10.1098/rsta.2016.0338" pmid="29133440" label="2." text="Flack et al., 2017"}} Flack (2017). Coarse-graining as a downward causation mechanism Phil. Trans. R. Soc. A
- {{cite key="CR3" label="3." text="3."}}  ().
- {{cite key="CR4" doi="10.1016/j.cell.2021.02.034" pmid="33826908" label="4." text="Levin et al., 2021"}} Levin (2021). Bioelectric signaling: Reprogrammable circuits underlying embryogenesis regeneration and cancer Cell
- {{cite key="CR5" doi="10.1016/j.physrep.2022.12.003" label="5." text="Cervera et al., 2023"}} Cervera, Levin, Mafe (2023). Bioelectricity of non-excitable cells and multicellular pattern memories: biophysical modeling Phys. Rep.
- {{cite key="CR6" doi="10.3389/fcell.2022.772230" pmid="35237593" label="6." text="George et al., 2022"}} George, Bates (2022). Mechanisms underlying influence of bioelectricity in development Front. Cell Develop. Biol.
- {{cite key="CR7" doi="10.1016/j.ydbio.2017.08.032" pmid="29291972" label="7." text="McLaughlin et al., 2018"}} McLaughlin, Levin (2018). Bioelectric signaling in regeneration: Mechanisms of ionic controls of growth and form Dev. Biol.
- {{cite key="CR8" label="8." text="8."}}  ().
- {{cite key="CR9" doi="10.3390/cancers7020813" pmid="26010603" label="9." text="Rao et al., 2015"}} Rao, Perez-Neut, Kaja et al. (2015). Voltage-gated ion channels in cancer cell proliferation Cancers (Basel)
- {{cite key="CR10" doi="10.1038/srep35201" pmid="27731412" label="10." text="Cervera et al., 2016"}} Cervera, Meseguer, Mafe (2016). The interplay between genetic and bioelectrical signaling permits a spatial regionalisation of membrane potentials in model multicellular ensembles Sci. Rep.
- {{cite key="CR11" doi="10.1126/science.aau7187" pmid="32467389" label="11." text="Krawczyk et al., 2020"}} Krawczyk, Xue, Buchmann et al. (2020). Electrogenetic cellular insulin release for real-time glycemic control in type 1 diabetic mice Science
- {{cite key="CR12" doi="10.1038/s41467-022-34363-w" pmid="36335122" label="12." text="Sempou et al., 2022"}} Sempou, Kostiuk, Zhu et al. (2022). Membrane potential drives the exit from pluripotency and cell fate commitment via calcium and mTOR Nat. Commun.
- {{cite key="CR13" doi="10.3389/fcell.2021.739024" pmid="34621752" label="13." text="McMillen et al., 2021"}} McMillen, Madeleine, Levin et al. (2021). Beyond Neurons: Long Distance Communication in Development and Cancer Front. Cell Dev. Biol.
- {{cite key="CR14" doi="10.1016/j.isci.2023.108398" pmid="38034358" label="14." text="Manicka et al., 2023"}} Manicka, Pai, Levin (2023). Information integration during bioelectric regulation of morphogenesis of the embryonic frog brain iScience
- {{cite key="CR15" doi="10.1016/j.bpj.2017.04.011" pmid="28538159" label="15." text="Durant et al., 2017"}} Durant, Morokuma, Fields et al. (2017). Long-Term, Stochastic Editing of Regenerative Anatomy via Targeting Endogenous Bioelectric Gradients Biophys. J.
- {{cite key="CR16" doi="10.1242/dev.180794" pmid="33999994" label="16." text="Harris et al., 2021"}} Harris (2021). Bioelectric signaling as a unique regulator of development and regeneration Development
- {{cite key="CR17" doi="10.3389/fbioe.2020.00603" pmid="32714900" label="17." text="Bhavsar et al., 2020"}} Bhavsar, Leppik, Costa-Oliveira et al. (2020). Role of bioelectricity during cell proliferation in different cell types Front. Bioeng. Biotechnol.
- {{cite key="CR18" doi="10.3389/fphys.2013.00185" pmid="23882223" label="18." text="Yang et al., 2013"}} Yang, Brackenbury (2013). Membrane potential and cancer progression Front. Physiol.
- {{cite key="CR19" doi="10.1016/j.jmb.2019.10.029" pmid="31711960" label="19." text="McMillen et al., 2020"}} McMillen, Novak, Levin (2020). Toward decoding bioelectric events in Xenopus embryogenesis New methodology for tracking interplay between calcium and resting potentials in vivo J. Mol. Biol.
- {{cite key="CR20" doi="10.3390/ijms161126065" pmid="26610482" label="20." text="Emmons-Bell et al., 2015"}} Emmons-Bell, Durant, Hammelman et al. (2015). Gap Junctional Blockade Stochastically Induces Different Species-Specific Head Anatomies in Genetically Wild-Type Girardia dorotocephala Flatworms Int. J. Mol. Sci.
- {{cite key="CR21" doi="10.1146/annurev-biophys-062920-063555" pmid="33651949" label="21." text="Lazzari-Dean et al., 2021"}} Lazzari-Dean, Gest, Miller (2021). Measuring Absolute Membrane Potential Across Space and Time Annu. Rev. Biophys.
- {{cite key="CR22" doi="10.1016/j.biosystems.2021.104511" pmid="34411690" label="22." text="Cervera et al., 2021"}} Cervera, Levin, Mafe (2021). Morphology changes induced by intercellular gap junction blocking: A reaction-diffusion mechanism BioSystems
- {{cite key="CR23" doi="10.1038/s41598-024-79087-7" pmid="39528615" label="23." text="Cervera et al., 2024"}} Cervera, Levin, Mafe (2024). Multicellular adaptation to electrophysiological perturbations analyzed by deterministic and stochastic bioelectrical models Sci. Rep.
- {{cite key="CR24" doi="10.1016/j.bbagen.2023.130440" pmid="37527731" label="24." text="Cervera et al., 2023"}} Cervera, Levin, Mafe (2023). Correcting instructive electric potential patterns in multicellular systems: external actions and endogenous processes Biochim. Biophys. Acta Gen. Subj.
- {{cite key="CR25" doi="10.1016/j.bpj.2019.01.029" pmid="30799071" label="25." text="Durant et al., 2019"}} Durant, Bischof, Fields et al. (2019). The role of early bioelectric signals in the regeneration of planarian anterior/posterior polarity Biophys J.
- {{cite key="CR26" doi="10.1038/s41467-018-03334-5" pmid="29519998" label="26." text="Pai et al., 2018"}} Pai, Pietak, Willocq et al. (2018). HCN2 rescues brain defects by enforcing endogenous voltage pre-patterns Nat. Commun.
- {{cite key="CR27" doi="10.3389/fncel.2020.00136" pmid="32528251" label="27." text="Pai et al., 2020"}} Pai, Cervera, Mafe et al. (2020). HCN2 channel-induced rescue of brain teratogenesis via local and long-range bioelectric repair Front. Cell. Neurosci.
- {{cite key="CR28" doi="10.1242/dev.073759" pmid="22159581" label="28." text="Pai et al., 2012"}} Pai, Aw, Shomrat et al. (2012). Transmembrane voltage potential controls embryonic eye patterning in Xenopus laevis Development
- {{cite key="CR29" doi="10.1038/s41467-018-06693-1" pmid="30291250" label="29." text="Glen et al., 2018"}} Glen, McDevitt, Kemp (2018). Dynamic intercellular transport modulates the spatial patterning of differentiation during early neural commitment Nat. Commun.
- {{cite key="CR30" doi="10.1126/sciadv.abb3076" pmid="32923588" label="30." text="Shui et al., 2020"}} Shui, Liu, Zhan et al. (2020). Molecular basis of junctional current rectification at an electrical synapse Sci. Adv.
- {{cite key="CR31" doi="10.3390/cancers13215300" pmid="34771463" label="31." text="Riol et al., 2021"}} Riol, Cervera, Levin et al. (2021). Cell systems bioelectricity: How different intercellular gap junctions could regionalize a multicellular aggregate Cancers (Basel)
- {{cite key="CR32" doi="10.1098/rstb.2019.0763" pmid="33487108" label="32." text="Hanson et al., 2021"}} Hanson (2021). Spontaneous electrical low-frequency oscillations: a possible role in Hydra and all living systems Phil. Trans. R. Soc. B
- {{cite key="CR33" doi="10.1162/neco_a_01696" pmid="39141803" label="33." text="Monk et al., 2024"}} Monk, Dennler, Ralph et al. (2024). Electrical Signaling Beyond Neurons Neural Comput.
- {{cite key="CR34" doi="10.1002/advs.202307938" pmid="38526185" label="34." text="Rühl et al., 2024"}} Rühl, Nair, Gawande et al. (2024). An ultrasensitive genetically encoded voltage indicator uncovers the electrical activity of non-excitable cells Adv. Sci.
- {{cite key="CR35" doi="10.1002/glia.22924" pmid="26435164" label="35." text="Ma et al., 2016"}} Ma, Buckalew, Du et al. (2016). Gap junction coupling confers isopotentiality on astrocyte syncytium Glia
- {{cite key="CR36" doi="10.1016/j.compbiomed.2024.108964" pmid="39106669" label="36." text="Cervera et al., 2024"}} Cervera, Manzanares, Levin et al. (2024). Oscillatory phenomena in electrophysiological networks: The coupling between cell bioelectricity and transcription Comput. Biol. Med.
- {{cite key="CR37" doi="10.1146/annurev-biophys-111521-102500" pmid="35119944" label="37." text="Di et al., 2022"}} Di Talia, Vergassola (2022). Waves in embryonic development Annu. Rev. Biophys.
- {{cite key="CR38" doi="10.1016/j.ydbio.2024.11.002" pmid="39521163" label="38." text="Mahadeva et al., 2025"}} Mahadeva, Niestępski, Kowacz (2025). Modifying membrane potential synchronously controls the somite’s formation periodicity and growth Development. Biol.
- {{cite key="CR39" doi="10.1039/c5tb00144g" pmid="32262456" label="39." text="Rocha et al., 2015"}} Rocha, Schlett, Schneider et al. (2015). Low frequency electric current noise in glioma cell populations J. Mater. Chem. B
- {{cite key="CR40" doi="10.1098/rsfs.2011.0110" label="40." text="Ellis et al., 2012"}} Ellis, Noble, O’Connor (2012). Top-down causation: an integrating theme within and across the sciences? Interface Focus
- {{cite key="CR41" doi="10.1098/rsfs.2011.0070" pmid="22419988" label="41." text="Davies et al., 2012"}} Davies (2012). The epigenome and top-down causation Interface Focus
- {{cite key="CR42" doi="10.1146/annurev-conmatphys-062910-140509" label="42." text="Goldenfeld et al., 2011"}} Goldenfeld, Woese (2011). Life is physics: evolution as a collective phenomenon far from equilibrium Annu. Rev. Condens. Matter Phys.
- {{cite key="CR43" doi="10.1098/rsfs.2011.0067" pmid="23386960" label="43." text="Noble et al., 2012"}} Noble (2012). A theory of biological relativity: no privileged level of causation Interface Focus
- {{cite key="CR44" doi="10.1098/rsif.2016.0555" pmid="27807271" label="44." text="Pezzulo et al., 2016"}} Pezzulo, Levin (2016). Top-down models in biology: explanation and control of complex living systems above the molecular level J. R. Soc. Interface
- {{cite key="CR45" doi="10.1038/s42003-024-06037-4" pmid="38548821" label="45." text="McMillen et al., 2024"}} McMillen, Levin (2024). Collective intelligence: A unifying concept for integrating biology across scales and substrates Comm. Biol.
- {{cite key="CR46" doi="10.1002/bies.202400196" pmid="39623868" label="46." text="Levin et al., 2025"}} Levin (2025). The Multiscale Wisdom of the Body: Collective Intelligence as a Tractable Interface for Next-Generation Biomedicine BioEssays
- {{cite key="CR47" doi="10.1039/c5ib00221d" pmid="26571046" label="47." text="Pezzulo et al., 2015"}} Pezzulo, Levin (2015). Re-membering the body: applications of computational neuroscience to the top-down control of regeneration of limbs and other complex organs Integr. Biol. (Camb)
- {{cite key="CR48" doi="10.3390/e27080825" pmid="40870297" label="48." text="Comolatti et al., 2025"}} Comolatti, Hoel (2025). Consilience in causation: causal emergence is found across measures of causation Entropy
- {{cite key="CR49" doi="10.1016/j.nanoen.2018.12.023" label="49." text="Catacuzzeno et al., 2019"}} Catacuzzeno, Orfei, Di Michele et al. (2019). Energy harvesting from a bio cell Nano Energy
- {{cite key="CR50" doi="10.1016/j.jtbi.2022.111338" pmid="36343668" label="50." text="Carvalho et al., 2023"}} Carvalho (2023). A computational model of cell membrane bioelectric polarization and depolarization connected with cell proliferation in different tissue geometries J. Theoret. Biol.
- {{cite key="CR51" doi="10.1038/ncomms13929" pmid="28112150" label="51." text="Delile et al., 2017"}} Delile, Herrmann, Peyriéras et al. (2017). A cell-based computational model of early embryogenesis coupling mechanical behaviour and gene regulation Nat. Commun.
- {{cite key="CR52" doi="10.1098/rsif.2020.0177" pmid="32486953" label="52." text="Leronni et al., 2020"}} Leronni, Bardella, Dorfmann et al. (2020). On the coupling of mechanics with bioelectricity and its role in morphogenesis J. R. Soc. Interface
- {{cite key="CR53" doi="10.1038/s41598-025-15071-z" pmid="40813891" label="53." text="Félix et al., 2025"}} Félix, Medeiros, Elamine et al. (2025). Extracellular bioelectrical lexicon: detecting rhythmic patterns within dermal fibroblast populations Sci. Rep.
- {{cite key="CR54" doi="10.1016/j.biosystems.2024.105381" pmid="39701407" label="54." text="Lissek et al., 2025"}} Lissek (2025). Cancer memory as a mechanism to establish malignancy BioSystems
- {{cite key="CR55" doi="10.1111/febs.17324" pmid="39609264" label="55." text="Lissek et al., 2025"}} Lissek (2025). The universal role of adaptive transcription in health and disease FEBS J.
- {{cite key="CR56" doi="10.1098/rstb.2009.0221" pmid="20008397" label="56." text="Brenner et al., 2010"}} Brenner (2010). Sequences and Consequences Phil. Trans. R. Soc. B
- {{cite key="CR57" doi="10.1038/s41598-017-15182-2" pmid="29118414" label="57." text="Gatenby et al., 2017"}} Gatenby, Frieden (2017). Cellular information dynamics through transmembrane flow of ions Sci. Rep.
