---
title: "Bioelectric signaling: Reprogrammable circuits underlying embryogenesis, regeneration, and cancer"
year: "2021"
doi: ""
source_format: "markdown"
source_path: "levin_archive\papers\2021LevinBioelectricSignalingReprogrammableCircuitsUnderlyingEmb.md"
quality: "ok"
quality_reasons: ""
---

# Bioelectric signaling: Reprogrammable circuits underlying embryogenesis, regeneration, and cancer

Correspondence Corresponding author Send email to michael.levin@tufts.edu

Allen Discovery Center at Tufts University, Medford, MA, USA

Wyss Institute for Biologically Inspired Engineering, Harvard University, Boston, MA, USA

 1, 2 Send email to michael.levin@tufts.edu

Affiliations & Notes

1 Allen Discovery Center at Tufts University, Medford, MA, USA

2 Wyss Institute for Biologically Inspired Engineering, Harvard University, Boston, MA, USA

## Summary

How are individual cell behaviors coordinated toward invariant large-scale anatomical outcomes in development and regeneration despite unpredictable perturbations? Endogenous distributions of membrane potentials, produced by ion channels and gap junctions, are present across all tissues. These bioelectrical networks process morphogenetic information that controls gene expression, enabling cell collectives to make decisions about large-scale growth and form. Recent progress in the analysis and computational modeling of developmental bioelectric circuits and channelopathies reveals how cellular collectives cooperate toward organ-level structural order. These advances suggest a roadmap for exploiting bioelectric signaling for interventions addressing developmental disorders, regenerative medicine, cancer reprogramming, and synthetic bioengineering.

## Anatomical homeostasis—a central concept for biology and medicine

Unicellular organisms are highly competent at managing their physiological, morphological, and behavioral needs. But one of the most important aspects of cell biology is the ability of some cells to cooperate toward invariant large-scale outcomes: building and repairing highly patterned multicellular bodies. The capacity of embryonic blastomeres to reliably self-assemble a complex metazoan organism, with the same large-scale form and function, would be surprising to a micro-scale observer who did not already know the remarkable outcome of embryogenesis, given the stochasticity and noise seen at the cellular and molecular levels. The ability of unreliable, fragile components to build robust living organisms to a precise structural and functional specification is already the envy of robotics and engineering. However, the true power of biology is seen in the further ability of cell collectives to achieve the same anatomical configuration from different starting conditions, and despite significant perturbations (Figure 1).

Figure 1 The challenge of anatomical homeostasis Show full caption Figure viewer (A) Significant remodeling processes turn tadpole heads into those of frogs. Remarkably, highly abnormal tadpole faces also make largely normal frogs as the organs rearrange and deform as needed, until a correct frog face is built. (B) Tails transplanted onto the flank of a salamander can slowly remodel into legs—a structure more appropriate in the global context schematized after data in Farinella-Ferruzza [1956] 48. Farinella-Ferruzza, N. The transformation of a tail into a limb after xenoplastic transformation Experientia. 1956 15:304-305 Crossref Scopus (24 Google Scholar close info and Holtfreter [1955] 60. Holtfreter, J. Transformation of a Tail into a Limb or Gill-Like Structures J. Exp. Zool. 1955; 129:623-648 Crossref Scopus (5) Google Scholar close info). This includes tail-tip cells, marked in blue, which become toes, despite a normal local environment, illustrating the remodeling of tissue structure based on a global target morphology. (C) Kidney tubules form with roughly correct diameter in newts despite polyploidy, which changes cell size. As the cells get bigger, the system adjusts to utilize a smaller number of cells to achieve the same geometrical endpoint as the cells enlarge due to polyploidy. Remarkably, when the cells get very large, development abandons normal multi-cellular coordination pathways and exploits cytoskeletal biomechanics to achieve the same lumen from just one cell bending around itself. This illustrates the use of diverse molecular mechanisms in novel circumstances to achieve the same large-scale anatomical target morphology. This figure was schematized after Fankhauser 1945 47. Fankhauser, G. Maintenance of normal structure in heteroploid salamander larvae, through compensation of changes in cell size by adjustment of cell number and cell shape J. Exp. Zool. 1945; 100:445-455 Crossref PubMed Google Scholar close info. All panels by Jeremy Guay of Peregrine Creative.

In some animals, regeneration (e.g., after amputation at any point along the limb) produces a perfect replacement. Furthermore, regulative development (e.g., in early mammalian embryos) makes up for even massive trauma such as complete bisection, revealing that cellular collectives can adapt to radical, unpredictable changes along their normal morphogenetic progression. But this is much more powerful than simple repair along a constant, predictable trajectory through morphogenetic stages {{cite key="Pezzulo_and_Levin_2016" text="Pezzulo and Levin, 2016"}}

Pezzulo, G. ∙ Levin, M.

Top-down models in biology: explanation and control of complex living systems above the molecular level

J. R. Soc. Interface. 2016 13

20160555. Tadpoles must restructure their craniofacial organs to build the face of a frog; even if tadpoles are created in a “Picasso” configuration with eyes, jaws, and other organs in the wrong locations, they will produce largely normal frog faces. Those organs will move, through un-natural paths, to implement a correct frog face, even before metamorphosis is initiated {{cite key="Pinet_et_al__2019" text="Pinet et al., 2019"}}

Pinet, K. ∙ Deolankar, M. ∙ Leung, B. ...

Adaptive correction of craniofacial defects in pre-metamorphic Xenopus laevis tadpoles involves thyroid hormone-independent tissue remodeling

Development. 2019 146

dev175893

{{cite key="Vandenberg_et_al__2012" text="Vandenberg et al., 2012"}}

Vandenberg, L.N. ∙ Adams, D.S. ∙ Levin, M.

Normalized shape and location of perturbed craniofacial structures in the Xenopus tadpole reveal an innate ability to achieve correct morphology

Dev. Dyn. 2012 241:863-878 (Figure 1 A). Thus, evolution has not hard-coded a set of specific movements that reliably turn standard tadpoles into standard frogs: instead, the genome specifies a cellular collective with massive plasticity, which executes rearrangements until the correct target morphology is achieved. Salamander tails grafted to the flank slowly remodel into a limb—altering the existing tissue structure to become correct with respect to the large-scale body plan, even though there is nothing wrong in the local environment of cells at the tip of that transplanted tail {{cite key="Farinella_Ferruzza_1956" text="Farinella-Ferruzza, 1956"}}

Farinella-Ferruzza, N.

The transformation of a tail into a limb after xenoplastic transformation

Experientia. 1956 15:304-305 (Figure 1 B). Remarkably, kidney tubules of the correct cross-sectional geometry result from the activity of either many or just one cell, showing that diverse underlying molecular mechanisms can be harnessed as needed depending on context, to achieve the same anatomical outcome (Figure 1 C).

How do these systems know when to stop—recognizing that the “correct” target morphology has been achieved? Large-scale anatomical structure not only involves the emergence of system-level outcomes from local rules but also has the important property of “anatomical homeostasis”: the ability of the system to activate the necessary sequences of cell behaviors to progressively reduce the error between the current state and the species-specific target morphology. Treatment of birth defects, traumatic injury, the defections from the body plan known as cancer, degenerative diseases, aging, and synthetic bioengineering could all be revolutionized by rational control over the anatomical set point toward which cells build and repair.

While many groups are working to initiate a regenerative response in biomedical settings, a deep question of biology has received far less attention: what does the cellular collective measure against in order to progressively reduce anatomical error, and how is this information specified in tissue? Understanding how growth and remodeling are stopped when a target morphology has been reached is critical to ensure that regenerative treatments produce organs rather than the dysregulated growth of tumors. This is also a fundamental issue for evolutionary developmental biology and the origin of specific body plans.

Considerable progress has been made on the molecular genetics of stem cell differentiation and the signaling required for normal morphogenesis. However, the ability to rationally control complex form is still largely beyond us. Profound questions remain about the relationship of genotype to anatomical phenotype. For example, some species of planarian flatworms reproduce largely by fission and regeneration and thus inherit somatic mutations over millions of years that have resulted in what seems to be a messy genome and even mixoploidy {{cite key="Nishimura_et_al__2015" text="Nishimura et al., 2015"}}

Nishimura, O. ∙ Hosoda, K. ∙ Kawaguchi, E. ...

Unusually Large Number of Mutations in Asexually Reproducing Clonal Planarian Dugesia japonica

PLoS ONE. 2015 10:e0143525. And yet, despite all the variability in the genetics within and across planaria, their anatomy is 100% reliable when regenerating from fragments. Similarly, despite the many high-resolution studies of the transcriptional controls of neoblast fate, the field still lacks any conceptual model that will make a prediction for a simple experiment: what head shape would result from transplants of stem cells from a flat-head planarian species to one with a triangular head {{cite key="Levin_et_al__2019" text="Levin et al., 2019"}}

Levin, M. ∙ Pietak, A.M. ∙ Bischof, J.

Planarian regeneration as a model of anatomical homeostasis: Recent progress in biophysical and computational approaches

Semin. Cell Dev. Biol. 2019 87:125-144? Would one shape be dominant to the other? Or would it result in a combination, in-between shape? Or, would the head continuously morph and remodel, as neither set of neoblasts reach the stop condition for the kind of head they should normally make? The result of such a chimera experiment is hard to predict because we largely lack a theory of how cell collectives specify anatomical-level set points for their activity and make decisions about large-scale outcomes. Thus, the current knowledge gap is in our understanding of how the genome-specified hardware of cells allows them to cooperate toward robust anatomical endpoints. It is critical to identify and control the mechanisms used by cells in coordinating across distance to interpret and act upon “stop” conditions when the correct organ-level structure has been completed.

Evolution exploits three main modalities to coordinate morphogenesis: biochemical signals, biomechanical forces, and bioelectric communication {{cite key="Levin_2014" text="Levin, 2014"}}

Levin, M.

Endogenous bioelectrical networks store non-genetic patterning information during development and regeneration

J. Physiol. 2014 592:2295-2305

Newman, S.A.

Inherency of Form and Function in Animal Development and Evolution

Front. Physiol. 2019 10:702. Recent advances in bioelectrical signaling between non-neural cells are beginning to reveal how all cells, not just neurons, form electrical networks that control gene expression and cell behavior. Here, I review recent progress in the exciting emerging field of molecular developmental bioelectricity and provide a perspective on how bioelectric circuits integrate cell-, tissue-, organ-, and whole-body-level information to enable morphogenesis and pattern homeostasis. Crucially, it is becoming clear that bioelectricity is not simply one more layer of mechanism that is required alongside biochemical cues and stress forces to implement morphogenesis: it enables unique, powerful information-processing capacity that facilitates scaling of cells into complex morphogenetic collectives. These aspects shed light on the evolution of multicellular forms and provide an attractive roadmap for targeting endogenous bioelectric circuits as tractable and powerful control knobs for applications in regenerative medicine and synthetic morphology.

## Beyond neural bioelectricity

Ion flows are some of the first events of life. As early as 1891, W. Roux wrote about the effect of external fields on embryonic development, and a large body of subsequent work tested the role of endogenous fields via loss-of-function (shunting) experiments and applied fields of physiological strength in a range of developing, regenerating, and neoplastic contexts {{cite key="Borgens_1982" text="Borgens, 1982"}}

Borgens, R.B.

What is the role of naturally produced electric current in vertebrate regeneration and healing

Int. Rev. Cytol. 1982 76:245-298. Classic workers used voltmeters, vibrating probes, and electrodes to reveal the importance of endogenous ion currents and transepithelial electric fields in morphogenesis and its disorders. However, developmental bioelectricity has been reinvigorated in the 21 st century by three main advances: a focus on patterns of resting potentials (voltage gradients) within tissues, mechanistic linkage with molecular genetics and biochemical pathways, and the appreciation of the evolutionary origins of bioelectricity as an information-processing modality that is ancestral to nervous system activity {{cite key="Fields_et_al__2020" text="Fields et al., 2020"}}

Fields, C. ∙ Bischof, J. ∙ Levin, M.

Morphological Coordination: A Common Ancestral Function Unifying Neural and Non-Neural Signaling

Physiology (Bethesda. 2020; 35:16-30

The familiar bioelectric activity of the brain has its evolutionary origins in ancient functions of ion channels and electrical synapses known as gap junctions {{cite key="Palacios_Prado_and_Bukauskas_2009" text="Palacios-Prado and Bukauskas, 2009"}}

Palacios-Prado, N. ∙ Bukauskas, F.F.

Heterotypic gap junction channels as voltage-sensitive valves for intercellular signaling

Proc. Natl. Acad. Sci. USA. 2009 106:14855-14860. This system enabled multi-cellular computations before brains evolved and is amenable to the same conceptual framework and experimental tools used routinely by neuroscience {{cite key="Pezzulo_and_Levin_2015" text="Pezzulo and Levin, 2015"}}

Pezzulo, G. ∙ Levin, M.

Re-membering the body: applications of computational neuroscience to the top-down control of regeneration of limbs and other complex organs

Integr. Biol. 2015 7:1487-1517 (Figure 2). All cells, not just neurons, have ion-channel proteins and pumps that set their resting potential (V mem); this is now known to be a key parameter regulating cell-level behaviors such as proliferation, differentiation, apoptosis, migration, and directional polarization in a wide range of cells from yeast to human stem cells {{cite key="Blackiston_et_al__2009" text="Blackiston et al., 2009"}}

Blackiston, D.J. ∙ McLaughlin, K.A. ∙ Levin, M.

Bioelectric controls of cell proliferation: ion channels, membrane voltage and the cell cycle

Cell Cycle. 2009 8:3527-3536

{{cite key="Chang_and_Minc_2014" text="Chang and Minc, 2014"}}

30. Chang, F. ∙ Minc, N. Electrochemical control of cell and tissue polarity Annu. Rev. Cell Dev. Biol. 2014 30:317-336

Li, L. ∙ Yang, S. ∙ Zhang, Y. ...

ATP6V1H regulates the growth and differentiation of bone marrow stromal cells

Biochem. Biophys. Res. Commun. 2018 502:84-90. This has especially been exploited by efforts to control cell movement in wound healing and stem cell guidance contexts by electrotaxis {{cite key="Feng_et_al__2017" text="Feng et al., 2017"}}

49. Feng, J.F. ∙ Liu, J. ∙ Zhang, L. ... Electrical Guidance of Human Stem Cells in the Rat Brain Stem Cell Reports. 2017 9:177-189

Full Text Full Text (PDF Scopus (33) PubMed Google Scholar

). Functional roles of specific ion channels in development, cancer, and regeneration, as well as mechanisms of endogenous bioelectricity in wound healing and regeneration, have been recently reviewed {{cite key="Bates_2015" text="Bates, 2015"}}

8. Bates, E. Ion channels in development and cancer Annu. Rev. Cell Dev. Biol. 2015 31:231-247

{{cite key="McLaughlin_and_Levin_2018" text="McLaughlin and Levin, 2018"}}

McLaughlin, K.A. ∙ Levin, M.

Bioelectric signaling in regeneration: Mechanisms of ionic controls of growth and form

Dev. Biol. 2018 433:177-189

{{cite key="Silver_and_Nelson_2018" text="Silver and Nelson, 2018"}}

Silver, B.B. ∙ Nelson, C.M.

The Bioelectric Code: Reprogramming Cancer and Aging From the Interface of Mechanical and Chemical Microenvironments

Front. Cell Dev. Biol. 2018 6:21

Figure 2 Developmental bioelectricity at the cellular level Show full caption Figure viewer (A Neural bioelectric dynamics are created by ion channels that set the resting potential across the plasma membrane and electrical synapses that communicate electric states across networks of neurons. (B) More ancient mechanisms present in all cells use ion channels to regulate cellular V mem (resting potential across the plasma membrane) and selectively propagate those bioelectric states to their neighbors. (C) The bioelectric state of a cell is a complex function of its past history and its neighbors’ bioelectrical states, due to context-sensitive (e.g., voltage-gated) ion channels determined by the genome and transcriptional mechanisms. (D) Tissues form bioelectrical networks similar to neural networks. Spatiotemporal V mem distributions are regulated by the temporal evolution of differential voltage states of individual cells and the changing topology of connections via electric synapses (gap junctions, which are themselves voltage sensitive). Bioelectric gradients use the movement of intracellular (e.g., neurotransmitters) and extracellular morphogens (signaling molecules) to regulate gene expression and morphogenesis. Genetic, optogenetic, and pharmacological approaches target the gap junctions and ion channels, exploiting synaptic and intrinsic plasticity non-neural cells, just as they are routinely used in neuroscience to modulate computation in neural circuits.

Spatially organized bioelectric gradients (Figure 3) begin to be established as early as the two-cell stage in vertebrate embryos {{cite key="Levin_et_al__2002" text="Levin et al., 2002"}}

Levin, M. ∙ Thorlin, T. ∙ Robinson, K.R. ...

Asymmetries in H+/K+-ATPase and cell membrane potentials comprise a very early step in left-right patterning

Cell. 2002 111:77-89

Full Text Full Text (PDF Scopus (317) PubMed Google Scholar

) and are already present as complex bioelectric prepatterns in oocytes in Drosophila Krüger and {{cite key="Bohrmann_2015" text="Bohrmann, 2015"}}

Krüger, J. ∙ Bohrmann, J.

Bioelectric patterning during oogenesis: stage-specific distribution of membrane potentials, intracellular pH and ion-transport mechanisms in Drosophila ovarian follicles

BMC Dev. Biol. 2015 15:1. During later development, maturing cell types especially attentive to bioelectric state of their neighbors are melanocytes and the skin patterning system in general {{cite key="Inaba_et_al__2019" text="Inaba et al., 2019"}}

Inaba, M. ∙ Jiang, T.X. ∙ Liang, Y.C. ...

Instructive role of melanocytes during pigment pattern formation of the avian skin

Proc. Natl. Acad. Sci. USA. 2019 116:6884-6890

{{cite key="Lobo_et_al__2017" text="Lobo et al., 2017"}}

Lobo, D. ∙ Lobikin, M. ∙ Levin, M.

Discovering novel phenotypes with automatically inferred dynamic models: a partial melanocyte conversion in Xenopus

Sci. Rep. 2017 7:41339. These cells exploit contact-dependent bioelectrical signaling and gap-junction-mediated control of morphogens such as Sonic hedgehog to implement patterning of pigmentation and epithelial specializations such as feathers {{cite key="Li_et_al__2018a" text="Li et al., 2018a"}}

Li, A. ∙ Cho, J.H. ∙ Reid, B. ...

Calcium oscillations coordinate feather mesenchymal cell movement by SHH dependent modulation of gap junction networks

Nat. Commun. 2018 9:5377. The following is a brief overview of the key insights into non-neural bioelectricity that have emerged from a wide range of model systems.

Figure 3 Tissue- and organ-level bioelectric patterns Show full caption Figure viewer (A) Spatial distributions of V mem across tissue can be visualized by voltage-sensitive reporter dyes to reveal the depolarized head end and hyperpolarized tail end of the bioelectric circuit in a planarian flatworm fragment that determines its future regenerative anatomical polarity. (B) Endogenous prepatterns instructively guide morphogenesis, such as this “bioelectric face” distribution on the early frog ectoderm that determines the gene-expression domains and the borders of the compartments for the eyes, mouth, arches, etc. (white signal demarcates depolarized cells, such as the embryo’s right eye, appearing slightly earlier than the left). Drugs, ion-channel misexpression, or optogenetics can be used to alter this pattern resulting in predictable changes in the domains of expression of craniofacial patterning genes and subsequent head anatomy. (C) Individual cells transforming into cancer depolarize as a very early step in the process, leading to an electrical de-coupling from tissue-level organizational cues (here shown as an early stage of a tumor in tadpoles injected with human oncogenes; voltage-sensitive fluorescent dyes reveal location and size of the cells abandoning their participation in organogenesis in favor of tumorigenesis). Image in (A) by Taisaku Nogi. Images in (B) and (C) are used with permission from Chernet and Levin 2013b 32. Chernet, B.T. ∙ Levin, M. Transmembrane voltage potential is an essential cellular parameter for the detection and control of tumor development in a Xenopus model Dis. Model. Mech. 2013; 6:595-607 Crossref Scopus (80) PubMed Google Scholar close info and Vandenberg et al. 2011 144. Vandenberg, L.N. ∙ Morrie, R.D. ∙ Adams, D.S. V-ATPase-dependent ectodermal voltage and pH regionalization are required for craniofacial morphogenesis Dev. Dyn. 2011; 240:1889-1904 Crossref Scopus (42) PubMed Google Scholar close info.

### Bioelectric hardware at the cellular level: V mem meets canonical signaling

Bioelectricity works in conjunction with gene-regulatory circuits and biochemical factors, such as the linkage of transepithelial gradients to physiological pathways e.g., redox reactions

{{cite key="Ferreira_et_al__2016" text="Ferreira et al., 2016"}}

Ferreira, F. ∙ Luxardi, G. ∙ Reid, B. ...

Early bioelectric activities mediate redox-modulated regeneration

Development. 2016 143:4582-4594

{{cite key="Ferreira_et_al__2018" text="Ferreira et al., 2018"}}

51. Ferreira, F. ∙ Raghunathan, V. ∙ Luxardi, G. ... Early redox activities modulate Xenopus tail regeneration Nat. Commun. 2018 9:4296 and inositol phosphate and hedgehog signaling {{cite key="Kucerova_et_al__2012" text="Kucerova et al., 2012"}}

Kucerova, R. ∙ Dorà, N. ∙ Mort, R.L. ...

Interaction between hedgehog signalling and PAX6 dosage mediates maintenance and regeneration of the corneal epithelium

Mol. Vis. 2012 18:139-150

{{cite key="Meng_et_al__2011" text="Meng et al., 2011"}}

Meng, X. ∙ Arocena, M. ∙ Penninger, J. ...

PI3K mediated electrotaxis of embryonic and adult neural progenitor cells in the presence of growth factors

Exp. Neurol. 2011 227:210-217. Thus, the emphasis on bioelectrics as an instructive driver of morphogenesis does not diminish the critical roles of biochemical and biomechanical machinery. The key question, however, is which signaling node(s) in the complex, multi-modal network of processes that together guide morphogenesis is the most efficient target for enabling rational prediction and control of complex, large-scale anatomical outcomes. As will be discussed below, bioelectric states represent powerful, convenient pivot points for organ-level decision making among cellular collectives (an idea that complements familiar notions of biochemical master regulators). Continuous interplay of transcriptional, biomechanical, and bioelectric mechanisms implements the logic of morphogenetic control. Bioelectricity acts in concert with canonical pathways, and considerable progress has been made in linking molecular events to changes of bioelectric state in cells.

Bioelectric states are determined by ion-channel expression and function. These, in turn, are modulated by growth factors, intracellular signaling modulators, and feedback loops of pH and resting potential, in order to regulate properties such as stem cell differentiation, cancer cell motility, and transcriptional profile {{cite key="Blackiston_et_al__2009" text="Blackiston et al., 2009"}}

Blackiston, D.J. ∙ McLaughlin, K.A. ∙ Levin, M.

Bioelectric controls of cell proliferation: ion channels, membrane voltage and the cell cycle. As a result of channel and pump protein activity, V mem changes at the cellular level are transduced to downstream effectors (2 nd messenger cascades). For example, bioelectric signals can regulate the electrodiffusion of neurotransmitter molecules especially serotonin [

{{cite key="Fukumoto_et_al__2005" text="Fukumoto et al., 2005"}}

Fukumoto, T. ∙ Kema, I.P. ∙ Levin, M.

Serotonin signaling is a very early step in patterning of the left-right axis in chick and frog embryos

Curr. Biol. 2005 15:794-803

] in and out of cells, alter clustering of KRAS receptors in the membrane {{cite key="Zhou_et_al__2015" text="Zhou et al., 2015"}}

Zhou, Y. ∙ Wong, C.O. ∙ Cho, K.J. ...

SIGNAL TRANSDUCTION. Membrane potential modulates plasma membrane phospholipid dynamics and K-Ras signaling

Science. 2015 349:873-876, influence voltage-sensitive phosphatases {{cite key="Numaga_Tomita_et_al__2019" text="Numaga-Tomita et al., 2019"}}

Numaga-Tomita, T. ∙ Shimauchi, T. ∙ Oda, S. ...

TRPC6 regulates phenotypic switching of vascular smooth muscle cells through plasma membrane potential-dependent coupling with PTEN

FASEB J. 2019 33:9785-9796, modulate integrin signaling {{cite key="Becchetti_et_al__2017" text="Becchetti et al., 2017"}}

Becchetti, A. ∙ Crescioli, S. ∙ Zanieri, F. ...

The conformational state of hERG1 channels determines integrin association, downstream signaling, and cancer progression

Sci. Signal. 2017 10:eaaf3236, regulate cell volume {{cite key="Yellin_et_al__2018" text="Yellin et al., 2018"}}

Yellin, F. ∙ Li, Y. ∙ Sreenivasan, V.K.A. ...

Electromechanics and Volume Dynamics in Nonexcitable Tissue Cells

Biophys. J. 2018 114:2231-2242

Full Text Full Text (PDF Scopus (7) PubMed Google Scholar

), and alter chromatin states {{cite key="Matzke_et_al__2019" text="Matzke et al., 2019"}}

Matzke, A.J.M. ∙ Lin, W.D. ∙ Matzke, M.

Evidence That Ion-Based Signaling Initiating at the Cell Surface Can Potentially Influence Chromatin Dynamics and Chromatin-Bound Proteins in the Nucleus

Front. Plant Sci. 2019 10:1267

It has been suggested that second messenger systems integrate chemical morphogens and bioelectric cues to regulate neural system differentiation and patterning in vertebrate embryogenesis (

{{cite key="Borodinsky_and_Belgacem_2016" text="Borodinsky and Belgacem, 2016"}}

Borodinsky, L.N. ∙ Belgacem, Y.H.

Crosstalk among electrical activity, trophic factors and morphogenetic proteins in the regulation of neurotransmitter phenotype specification

J. Chem. Neuroanat. 2016 73:3-8. One hypothesis is that V mem state modifies the meaning (interpretation by cells) of powerful canonical signals such as Sonic hedgehog {{cite key="Belgacem_and_Borodinsky_2015" text="Belgacem and Borodinsky, 2015"}}

Belgacem, Y.H. ∙ Borodinsky, L.N.

Inversion of Sonic hedgehog action on its canonical pathway by electrical activity

Proc. Natl. Acad. Sci. USA. 2015 112:4140-4145. Calcium signaling is a particularly critical downstream component, mediating bioelectric controls of patterning of the limb/wing, skin, brain, and heart during development and head-tail axis during regeneration {{cite key="Atsuta_et_al__2019" text="Atsuta et al., 2019"}}

Atsuta, Y. ∙ Tomizawa, R.R. ∙ Levin, M. ...

L-type voltage-gated Ca2+ channel CaV1.2 regulates chondrogenesis during limb development

Proc. Natl. Acad. Sci. USA. 2019 116:21592-21601

{{cite key="Beane_et_al__2011" text="Beane et al., 2011"}}

Beane, W.S. ∙ Morokuma, J. ∙ Adams, D.S. ...

A chemical genetics approach reveals H,K-ATPase-mediated membrane voltage is required for planarian head regeneration

Chem. Biol. 2011 18:77-89

Full Text Full Text (PDF Scopus (124) PubMed Google Scholar

Dahal et al., 2017

Dahal, G.R. ∙ Pradhan, S.J. ∙ Bates, E.A.

Inwardly rectifying potassium channels influence Drosophila wing morphogenesis by regulating Dpp release

Development. 2017; 144:2771-2783

Li et al., 2018a

Li, A. ∙ Cho, J.H. ∙ Reid, B. ...

Calcium oscillations coordinate feather mesenchymal cell movement by SHH dependent modulation of gap junction networks

Nat. Commun. 2018; 9:5377

Panáková et al., 2010

Panáková, D. ∙ Werdich, A.A. ∙ Macrae, C.A.

Wnt11 patterns a myocardial electrical gradient through regulation of the L-type Ca(2+) channel

Nature. 2010; 466:874-878

). Calcium dynamics downstream of bioelectric control of voltage-gated calcium channels are often transduced by Calcineurin, as in the case of embryonic size control {{cite key="Daane_et_al__2018" text="Daane et al., 2018"}}

Daane, J.M. ∙ Lanni, J. ∙ Rothenberg, I. ...

Bioelectric-calcineurin signaling module regulates allometric growth and size of the zebrafish fin

Sci. Rep. 2018 8:10391

{{cite key="Kujawski_et_al__2014" text="Kujawski et al., 2014"}}

Kujawski, S. ∙ Lin, W. ∙ Kitte, F. ...

Calcineurin regulates coordinated outgrowth of zebrafish regenerating fins

Dev. Cell. 2014 28:573-587

{{cite key="Konig_et_al__2006" text="Konig et al., 2006"}}

Konig, S. ∙ Béguet, A. ∙ Bader, C.R. ...

The calcineurin pathway links hyperpolarization (Kir2.1-induced Ca2+ signals to human myoblast differentiation and fusion

Development. 2006; 133:3107-3114

Changes of resting potential can regulate the expression and distribution of key developmental genes such as Notch in brain patterning {{cite key="Pai_et_al__2015b" text="Pai et al., 2015b"}}

Pai, V.P. ∙ Lemire, J.M. ∙ Paré, J.F. ...

Endogenous gradients of resting potential instructively pattern embryonic neural tissue via Notch signaling and regulation of proliferation

J. Neurosci. 2015 35:4366-4385, Shh in left-right axis determination {{cite key="Levin_et_al__2002" text="Levin et al., 2002"}}

Levin, M. ∙ Thorlin, T. ∙ Robinson, K.R. ...

Asymmetries in H+/K+-ATPase and cell membrane potentials comprise a very early step in left-right patterning

Cell. 2002 111:77-89, Sox9 and other chondrogenic differentiation genes {{cite key="Atsuta_et_al__2019" text="Atsuta et al., 2019"}}

Atsuta, Y. ∙ Tomizawa, R.R. ∙ Levin, M. ...

L-type voltage-gated Ca2+ channel CaV1.2 regulates chondrogenesis during limb development

Proc. Natl. Acad. Sci. USA. 2019 116:21592-21601

{{cite key="Belus_et_al__2018" text="Belus et al., 2018"}}

Belus, M.T. ∙ Rogers, M.A. ∙ Elzubeir, A. ...

Kir2.1 is important for efficient BMP signaling in mammalian face development

Dev. Biol. 2018 444(Suppl 1:S297-S307

Vandenberg et al., 2011

Vandenberg, L.N. ∙ Morrie, R.D. ∙ Adams, D.S.

V-ATPase-dependent ectodermal voltage and pH regionalization are required for craniofacial morphogenesis

Dev. Dyn. 2011; 240:1889-1904

), and Wnt in brain development, planarian head induction, and cancer {{cite key="Ashmore_et_al__2019" text="Ashmore et al., 2019"}}

4. Ashmore, J. ∙ Olsen, H. ∙ Sørensen, N. ... Wnts control membrane potential in mammalian cancer cells J. Physiol. 2019 597:5899-5914

{{cite key="Beane_et_al__2011" text="Beane et al., 2011"}}

Beane, W.S. ∙ Morokuma, J. ∙ Adams, D.S. ...

A chemical genetics approach reveals H,K-ATPase-mediated membrane voltage is required for planarian head regeneration

Chem. Biol. 2011 18:77-89

Full Text Full Text (PDF Scopus (124) PubMed Google Scholar

Lange et al., 2011

Lange, C. ∙ Prenninger, S. ∙ Knuckles, P. ...

The H(+) vacuolar ATPase maintains neural stem cells in the developing mouse cortex

Stem Cells Dev. 2011; 20:843-850

Pai et al., 2015b

Pai, V.P. ∙ Lemire, J.M. ∙ Paré, J.F. ...

Endogenous gradients of resting potential instructively pattern embryonic neural tissue via Notch signaling and regulation of proliferation

J. Neurosci. 2015; 35:4366-4385

). Several of these pathways form control loops with bioelectric signals, such as the positive feedback of Notch and V mem in setting the borders of the nascent brain {{cite key="Pai_et_al__2015b" text="Pai et al., 2015b"}}

Pai, V.P. ∙ Lemire, J.M. ∙ Paré, J.F. ...

Endogenous gradients of resting potential instructively pattern embryonic neural tissue via Notch signaling and regulation of proliferation

J. Neurosci. 2015 35:4366-4385 or that of V mem and Pax6 in establishing the eye field {{cite key="Pai_et_al__2012" text="Pai et al., 2012"}}

Pai, V.P. ∙ Aw, S. ∙ Shomrat, T. ...

Transmembrane voltage potential controls embryonic eye patterning in Xenopus laevis

Development. 2012 139:313-323. PDGF upregulates I K channel expression in vascular smooth muscle cells, implementing a negative feedback loop that controls platelet-derived growth factor (PDGF)-induced proliferation by suppressing the rise of intracellular calcium concentration and its own expression {{cite key="Bi_et_al__2013" text="Bi et al., 2013"}}

Bi, D. ∙ Toyama, K. ∙ Lemaître, V. ...

The intermediate conductance calcium-activated potassium channel KCa3.1 regulates vascular smooth muscle cell proliferation via controlling calcium-dependent signaling

J. Biol. Chem. 2013 288:15843-15853

Full Text Full Text (PDF Scopus (55) PubMed Google Scholar

). These bioelectric states play crucial roles in determining cell participation in organogenesis or facilitating unicellular behaviors such as carcinogenic conversion and metastasis Figure 3 C reviewed in

Chernet and Levin (2013a

Chernet, B. ∙ Levin, M.

Endogenous Voltage Potentials and the Microenvironment: Bioelectric Signals that Reveal, Induce and Normalize Cancer

J. Clin. Exp. Oncol. 2013;

Numerous molecular components—proteins and biomechanical signals—are widely conserved elements that modify bioelectric state (examples are briefly discussed in Box 1), and transcriptional (and other) events have now been characterized following induced V mem changes. It is therefore tempting to try to describe bioelectric controls in the familiar framework of pathways that focus on specific genes. It is important, however, to note that for understanding instructive influence in anatomical control, the focus needs to be on the bioelectric state, not a specific gene product. Since voltage is the result of the contributions of numerous ion types, the same voltage can be induced by the action of many different channel proteins, and the same morphogenetic outcome can often be induced by very diverse ion channels and ion types, as long as the V mem pattern is correctly established {{cite key="Adams_et_al__2007" text="Adams et al., 2007"}}

Adams, D.S. ∙ Masi, A. ∙ Levin, M.

H+ pump-dependent changes in membrane voltage are an early mechanism necessary and sufficient to induce Xenopus tail regeneration

Development. 2007 134:1323-1335

{{cite key="Pai_et_al__2012" text="Pai et al., 2012"}}

Pai, V.P. ∙ Aw, S. ∙ Shomrat, T. ...

Transmembrane voltage potential controls embryonic eye patterning in Xenopus laevis

Development. 2012 139:313-323. This lack of 1:1 mapping between gene product and outcome is central to the design of loss- and gain-of-function experiments and biomedical interventions, which ought to consider V mem states as the driver variable. Transcriptomic or proteomic profiling gives very limited information for bioelectrics beyond revealing to the researcher what endogenous targets exist for V mem modulation—it is impossible to guess the bioelectric state of the tissue from knowing what the cells express because the channels and gap junctions (GJs) will be open or closed as a result of bioelectric dynamics, past states, and external inputs from biotic and abiotic aspects of the environment {{cite key="Justet_et_al__2013" text="Justet et al., 2013"}}

Justet, C. ∙ Evans, F. ∙ Vasilskis, E. ...

ENaC contribution to epithelial wound healing is independent of the healing mode and of any increased expression in the channel

Cell Tissue Res. 2013 353:53-64. The situation is even more complex for tissue-level patterns, requiring the use of recently available bioelectric computational modeling tools {{cite key="Cervera_et_al__2018" text="Cervera et al., 2018"}}

Cervera, J. ∙ Pietak, A. ∙ Levin, M. ...

Bioelectrical coupling in multicellular domains regulated by gap junctions: A conceptual approach

Bioelectrochemistry. 2018 123:45-61

{{cite key="Pietak_and_Levin_2016" text="Pietak and Levin, 2016"}}

Pietak, A. ∙ Levin, M.

Exploring Instructive Physiological Signaling with the Bioelectric Tissue Simulation Engine

Front. Bioeng. Biotechnol. 2016 4:55 to quantitatively understand the dynamics resulting from this divergence of physiology from the underlying molecular genetics. However, while this ability of the exact same cellular hardware to implement a wide range of physiological states makes experimental study more challenging, it underlies some of the most important aspects of pattern homeostasis (such as reprogrammability of target state toward which cells build), which both evolution and biomedicine can exploit.

Box 1 Examples of canonical molecular components interacting with bioelectricity

The plasma-membrane variant of the V-ATPase proton pump is emerging as a key player in bioelectric controls. This versatile ion pump has been implicated functionally in left-right patterning {{cite key="Adams_et_al__2006" text="Adams et al., 2006"}}

Adams, D.S. ∙ Robinson, K.R. ∙ Fukumoto, T. ...

Early, H+-V-ATPase-dependent proton flux is necessary for consistent left-right patterning of non-mammalian vertebrates

Development. 2006 133:1657-1671

Crossref Scopus (198 PubMed Google Scholar

close info

), appendage regeneration {{cite key="Adams_et_al__2007" text="Adams et al., 2007"}}

Adams, D.S. ∙ Masi, A. ∙ Levin, M.

H+ pump-dependent changes in membrane voltage are an early mechanism necessary and sufficient to induce Xenopus tail regeneration

Development. 2007 134:1323-1335

Crossref Scopus (181 PubMed Google Scholar

close info

;

Monteiro et al., 2014

Monteiro, J. ∙ Aires, R. ∙ Becker, J.D. ...

V-ATPase proton pumping activity is required for adult zebrafish appendage regeneration

PLoS ONE. 2014; 9:e92594

Crossref Scopus (13) PubMed Google Scholar

close info

), stem cell differentiation {{cite key="Tamirisa_et_al__2018" text="Tamirisa et al., 2018"}}

Tamirisa, S. ∙ Papagiannouli, F. ∙ Rempel, E. ...

Decoding the Regulatory Logic of the Drosophila Male Stem Cell System

Cell Rep. 2018 24:3072-3086

Full Text Full Text (PDF Scopus (2) PubMed Google Scholar

close info

), wound healing {{cite key="Fraire_Zamora_and_Simons_2018" text="Fraire-Zamora and Simons, 2018"}}

Fraire-Zamora, J.J. ∙ Simons, M.

Vacuolar ATPase is required for ERK-dependent wound healing in the Drosophila embryo

Wound Repair Regen. 2018 26:102-107

Crossref Scopus (2 PubMed Google Scholar

close info

), spinal cord and peripheral nerve injury {{cite key="Weng_et_al__2020" text="Weng et al., 2020"}}

Weng, J. ∙ Li, D.D. ∙ Jiang, B.G. ...

Temporal changes in the spinal cord transcriptome after peripheral nerve injury

Neural Regen. Res. 2020 15:1360-1367

Crossref Scopus (2 PubMed Google Scholar

close info

), and the biomechanical changes in cancer downstream of RAS signaling {{cite key="Bartel_et_al__2017" text="Bartel et al., 2017"}}

Bartel, K. ∙ Winzi, M. ∙ Ulrich, M. ...

V-ATPase inhibition increases cancer cell stiffness and blocks membrane related Ras signaling - a new option for HCC therapy

Oncotarget. 2017 8:9476-9487

Crossref Scopus (0 PubMed Google Scholar

close info

). Remarkably, bioinformatics analysis comparing differentially expressed genes in regenerating plants, planaria, axolotl, and deer identified the V-ATPase as the only protein that is consistently upregulated in wound blastemas among such diverse body plans, and across independent origins of multicellularity {{cite key="Srivastava_et_al__2020" text="Srivastava et al., 2020"}}

Srivastava, P. ∙ Kane, A. ∙ Harrison, C. ...

A Meta-Analysis of Bioelectric Data in Cancer, Embryogenesis, and Regeneration

Bioelectricity. 2020 Crossref Google Scholar

close info. The Kir2.1 family of ion channels is another important regulator, playing crucial roles in the control of BMP signaling in craniofacial (mammal) and wing (Drosophila) development {{cite key="Dahal_et_al__2012" text="Dahal et al., 2012"}}

39. Dahal, G.R. ∙ Rawson, J. ∙ Gassaway, B. ... An inwardly rectifying K+ channel is required for patterning Development. 2012 139:3653-3664

Crossref Scopus (0 PubMed Google Scholar

close info

;

George et al., 2019

George, L.F. ∙ Pradhan, S.J. ∙ Mitchell, D. ...

Ion Channel Contributions to Wing Development in Drosophila melanogaster

G3 (Bethesda). 2019; 9:999-1008

Crossref Scopus (11) PubMed Google Scholar

close info

), muscle cell differentiation {{cite key="Konig_et_al__2006" text="Konig et al., 2006"}}

Konig, S. ∙ Béguet, A. ∙ Bader, C.R. ...

The calcineurin pathway links hyperpolarization (Kir2.1-induced Ca2+ signals to human myoblast differentiation and fusion

Development. 2006; 133:3107-3114

Crossref Scopus (57) PubMed Google Scholar

close info

), and bone development {{cite key="Pini_et_al__2018" text="Pini et al., 2018"}}

Pini, J. ∙ Giuliano, S. ∙ Matonti, J. ...

Osteogenic and Chondrogenic Master Genes Expression Is Dependent on the Kir2.1 Potassium Channel Through the Bone Morphogenetic Protein Pathway

J. Bone Miner. Res. 2018 33:1826-1841

Crossref Scopus (8 PubMed Google Scholar

close info

), providing a key example of conserved morphogenetic roles from fruit fly to human {{cite key="Belus_et_al__2018" text="Belus et al., 2018"}}

Belus, M.T. ∙ Rogers, M.A. ∙ Elzubeir, A. ...

Kir2.1 is important for efficient BMP signaling in mammalian face development

Dev. Biol. 2018 444(Suppl 1:S297-S307

Crossref Scopus (10) PubMed Google Scholar

close info

;

Dahal et al., 2017

Dahal, G.R. ∙ Pradhan, S.J. ∙ Bates, E.A.

Inwardly rectifying potassium channels influence Drosophila wing morphogenesis by regulating Dpp release

Development. 2017; 144:2771-2783

Crossref Scopus (34) PubMed Google Scholar

close info

). Bioelectric signals also integrate with aspects of biomechanics, via the organization cytoskeletal stiffness in mammalian endothelia {{cite key="Evans_et_al__2020" text="Evans et al., 2020"}}

Evans, F. ∙ Hernández, J.A. ∙ Chifflet, S.

Signaling pathways in cytoskeletal responses to plasma membrane depolarization in corneal endothelial cells

J. Cell. Physiol. 2020 235:2947-2962

Crossref Scopus (0 PubMed Google Scholar

close info

) and Drosophila embryogenesis {{cite key="Weiss_and_Bohrmann_2019" text="Weiss and Bohrmann, 2019"}}

Weiss, I. ∙ Bohrmann, J.

Electrochemical patterns during Drosophila oogenesis: ion-transport mechanisms generate stage-specific gradients of pH and membrane potential in the follicle-cell epithelium

BMC Dev. Biol. 2019 19:12

Crossref Scopus (8 PubMed Google Scholar

close info

). In turn, bioelectric states are controlled by tissue biomechanics. Physical forces, such as the Connexin43-dependent bioelectric gradients in mammary epithelium are shaped by patterns of tissue stress required for downstream activation of Yap/Taz signaling [

{{cite key="Silver_et_al__2020" text="Silver et al., 2020"}}

Silver, B.B. ∙ Wolf, A.E. ∙ Lee, J. ...

Epithelial tissue geometry directs emergence of bioelectric field and pattern of proliferation

Mol. Biol. Cell. 2020 31:1691-1702

Crossref Scopus (6 PubMed Google Scholar

close info

]), and by biochemical signals such as IFG-1, insulin, and PDGF {{cite key="Bi_et_al__2013" text="Bi et al., 2013"}}

Bi, D. ∙ Toyama, K. ∙ Lemaître, V. ...

The intermediate conductance calcium-activated potassium channel KCa3.1 regulates vascular smooth muscle cell proliferation via controlling calcium-dependent signaling

J. Biol. Chem. 2013 288:15843-15853

Full Text Full Text (PDF Scopus (55) PubMed Google Scholar

close info

;

Zaika et al., 2015

Zaika, O. ∙ Palygin, O. ∙ Tomilin, V. ...

Insulin and IGF-1 activate Kir4.1/5.1 channels in cortical collecting duct principal cells to control basolateral membrane voltage

Am. J. Physiol. Renal Physiol. 2015; 310:F311-F321

Crossref Scopus (19) PubMed Google Scholar

close info

).

### Bioelectricity is especially relevant as a multicellular coordinating mechanism

Cells connect to their neighbors via gap junctions that allow current and small molecules to propagate among cells and stop at compartment boundaries. The study of large-scale, dynamic bioelectric properties has been advanced significantly by the use of voltage-sensitive fluorescent dyes, ion-channel misexpression, and optogenetics to specifically track and modulate these gradients in vivo {{cite key="Levin_et_al__2002" text="Levin et al., 2002"}}

Levin, M. ∙ Thorlin, T. ∙ Robinson, K.R. ...

Asymmetries in H+/K+-ATPase and cell membrane potentials comprise a very early step in left-right patterning

Cell. 2002 111:77-89

Full Text Full Text (PDF Scopus (317) PubMed Google Scholar

). These tools allow both broader and finer profiling and control over the standing bioelectric distributions across tissues than electrodes and classic electrophysiological impalement techniques.

Anisotropic activity of ion channels and gap junctions within cell sheets result in slow, gradual changes in large-scale bioelectric maps across tissue (Figures 3 A and 3B). Functional experiments altering these patterns by channel misexpression, knockdown, and in-place optical or pharmacological stimulation have shown that they serve as instructive regulators of gradients of morphogens to align anterior-posterior {{cite key="Durant_et_al__2019" text="Durant et al., 2019"}}

Durant, F. ∙ Bischof, J. ∙ Fields, C. ...

The Role of Early Bioelectric Signals in the Regeneration of Planarian Anterior/Posterior Polarity

Biophys. J. 2019 116:948-961

Adams, D.S. ∙ Robinson, K.R. ∙ Fukumoto, T. ...

Early, H+-V-ATPase-dependent proton flux is necessary for consistent left-right patterning of non-mammalian vertebrates

Development. 2006 133:1657-1671

{{cite key="Levin_et_al__2002" text="Levin et al., 2002"}}

Levin, M. ∙ Thorlin, T. ∙ Robinson, K.R. ...

Asymmetries in H+/K+-ATPase and cell membrane potentials comprise a very early step in left-right patterning

Cell. 2002 111:77-89 axes and set the borders of gene-expression domains that establish organs such as limb {{cite key="Atsuta_et_al__2019" text="Atsuta et al., 2019"}}

Atsuta, Y. ∙ Tomizawa, R.R. ∙ Levin, M. ...

L-type voltage-gated Ca2+ channel CaV1.2 regulates chondrogenesis during limb development

Proc. Natl. Acad. Sci. USA. 2019 116:21592-21601

{{cite key="Borgens_1984" text="Borgens, 1984"}}

Borgens, R.B.

Are limb development and limb regeneration both initiated by an integumentary wounding? A hypothesis

Differentiation. 1984 28:87-93

{{cite key="Monteiro_et_al__2014" text="Monteiro et al., 2014"}}

Monteiro, J. ∙ Aires, R. ∙ Becker, J.D. ...

V-ATPase proton pumping activity is required for adult zebrafish appendage regeneration

PLoS ONE. 2014 9:e92594, face {{cite key="Adams_et_al__2016" text="Adams et al., 2016"}}

Adams, D.S. ∙ Uzel, S.G. ∙ Akagi, J. ...

Bioelectric signalling via potassium channels: a mechanism for craniofacial dysmorphogenesis in KCNJ2-associated Andersen-Tawil Syndrome

J. Physiol. 2016 594:3245-3270

{{cite key="Vandenberg_et_al__2011" text="Vandenberg et al., 2011"}}

Vandenberg, L.N. ∙ Morrie, R.D. ∙ Adams, D.S.

V-ATPase-dependent ectodermal voltage and pH regionalization are required for craniofacial morphogenesis

Dev. Dyn. 2011 240:1889-1904, brain {{cite key="Pai_et_al__2015a" text="Pai et al., 2015a"}}

Pai, V.P. ∙ Lemire, J.M. ∙ Chen, Y. ...

Local and long-range endogenous resting potential gradients antagonistically regulate apoptosis and proliferation in the embryonic CNS

Int. J. Dev. Biol. 2015 59:327-340

2015b

Pai, V.P. ∙ Lemire, J.M. ∙ Paré, J.F. ...

Endogenous gradients of resting potential instructively pattern embryonic neural tissue via Notch signaling and regulation of proliferation

J. Neurosci. 2015 35:4366-4385

Pai, V.P. ∙ Pietak, A. ∙ Willocq, V. ...

HCN2 Rescues brain defects by enforcing endogenous voltage pre-patterns

Nat. Commun. 2018 9:998

Pai, V.P. ∙ Cervera, J. ∙ Mafe, S. ...

HCN2 Channel-Induced Rescue of Brain Teratogenesis via Local and Long-Range Bioelectric Repair

Front. Cell. Neurosci. 2020 14:136

{{cite key="Nuckels_et_al__2009" text="Nuckels et al., 2009"}}

Nuckels, R.J. ∙ Ng, A. ∙ Darland, T. ...

The vacuolar-ATPase complex regulates retinoblast proliferation and survival, photoreceptor morphogenesis, and pigmentation in the zebrafish eye

Invest. Ophthalmol. Vis. Sci. 2009 50:893-905

{{cite key="Pai_et_al__2012" text="Pai et al., 2012"}}

Pai, V.P. ∙ Aw, S. ∙ Shomrat, T. ...

Transmembrane voltage potential controls embryonic eye patterning in Xenopus laevis

Development. 2012 139:313-323, and heart {{cite key="Pitcairn_et_al__2017" text="Pitcairn et al., 2017"}}

Pitcairn, E. ∙ Harris, H. ∙ Epiney, J. ...

Coordinating heart morphogenesis: A novel role for hyperpolarization-activated cyclic nucleotide-gated (HCN channels during cardiogenesis in Xenopus laevis

Commun. Integr. Biol. 2017; 10:e1309488

Numerous examples (Figure 4) in diverse model systems (including Drosophila, zebrafish, frog, planaria, chick, and mouse) show that slowly changing spatial distributions of bioelectric parameters across tissue guide organ-level geometry, regulating size {{cite key="Beane_et_al__2013" text="Beane et al., 2013"}}

Beane, W.S. ∙ Morokuma, J. ∙ Lemire, J.M. ...

Bioelectric signaling regulates head and organ size during planarian regeneration

Development. 2013 140:313-322

{{cite key="Iovine_et_al__2005" text="Iovine et al., 2005"}}

Iovine, M.K. ∙ Higgins, E.P. ∙ Hindes, A. ...

Mutations in connexin43 (GJA1 perturb bone growth in zebrafish fins

Dev. Biol. 2005; 278:208-219

Perathoner et al., 2014

119. Perathoner, S. ∙ Daane, J.M. ∙ Henrion, U. ... Bioelectric signaling regulates size in zebrafish fins PLoS Genet. 2014; 10:e1004080

Sims et al., 2009

135. Sims, Jr., K. ∙ Eble, D.M. ∙ Iovine, M.K. Connexin43 regulates joint location in zebrafish fins Dev. Biol. 2009; 327:410-418

), shape of organs such as the limb {{cite key="Atsuta_et_al__2019" text="Atsuta et al., 2019"}}

Atsuta, Y. ∙ Tomizawa, R.R. ∙ Levin, M. ...

L-type voltage-gated Ca2+ channel CaV1.2 regulates chondrogenesis during limb development

Proc. Natl. Acad. Sci. USA. 2019 116:21592-21601

{{cite key="Iovine_et_al__2005" text="Iovine et al., 2005"}}

Iovine, M.K. ∙ Higgins, E.P. ∙ Hindes, A. ...

Mutations in connexin43 (GJA1 perturb bone growth in zebrafish fins

Dev. Biol. 2005; 278:208-219

Pai et al., 2017

Pai, V.P. ∙ Willocq, V. ∙ Pitcairn, E.J. ...

HCN4 ion channel function is required for early events that regulate anatomical left-right patterning in a nodal and lefty asymmetric gene expression-independent manner

Biol. Open. 2017; 6:1445-1457

Pitcairn et al., 2017

Pitcairn, E. ∙ Harris, H. ∙ Epiney, J. ...

Coordinating heart morphogenesis: A novel role for hyperpolarization-activated cyclic nucleotide-gated (HCN) channels during cardiogenesis in Xenopus laevis

Commun. Integr. Biol. 2017; 10:e1309488

), compartment boundaries for organ primordia {{cite key="Emmons_Bell_et_al__2020" text="Emmons-Bell et al., 2020"}}

Emmons-Bell, M. ∙ Yasutomi, R. ∙ Hariharan, I.K.

Membrane potential regulates Hedgehog signaling and compartment boundary maintenance in the < em > Drosophila < /em > wing disc

bioRxiv. 2020 2020.2006.2002.128892

{{cite key="Pai_et_al__2015b" text="Pai et al., 2015b"}}

Pai, V.P. ∙ Lemire, J.M. ∙ Paré, J.F. ...

Endogenous gradients of resting potential instructively pattern embryonic neural tissue via Notch signaling and regulation of proliferation

J. Neurosci. 2015 35:4366-4385

{{cite key="Beane_et_al__2013" text="Beane et al., 2013"}}

Beane, W.S. ∙ Morokuma, J. ∙ Lemire, J.M. ...

Bioelectric signaling regulates head and organ size during planarian regeneration

Development. 2013 140:313-322

{{cite key="Emmons_Bell_et_al__2015" text="Emmons-Bell et al., 2015"}}

Emmons-Bell, M. ∙ Durant, F. ∙ Hammelman, J. ...

Gap Junctional Blockade Stochastically Induces Different Species-Specific Head Anatomies in Genetically Wild-Type Girardia dorotocephala Flatworms

Int. J. Mol. Sci. 2015 16:27865-27896

Figure 4 Ion-channel loss- and gain-of-function developmental phenotypes reveal non-neural functions of bioelectricity across phyla Show full caption Figure viewer Red arrows indicate malformed features. “WT” denotes “wild type” normal morphology for each species’ feature. (A Drosophila wings that develop without functional ion channels such as irk2, which encodes a potassium channel or the Rpk (Ripped Pocket or ENaC) sodium channel have characteristic defects: they exhibit bristle malformations, abnormal vein patterns, hinge defects, and can be reduced in size or almost completely missing. Schematics are based on phenotypic data from Dahal et al. 2012 39. Dahal, G.R. ∙ Rawson, J. ∙ Gassaway, B. ... An inwardly rectifying K+ channel is required for patterning Development. 2012; 139:3653-3664 Crossref Scopus (0) PubMed Google Scholar close info, 2017 40. Dahal, G.R. ∙ Pradhan, S.J. ∙ Bates, E.A. Inwardly rectifying potassium channels influence Drosophila wing morphogenesis by regulating Dpp release Development. 2017 144:2771-2783 Crossref Scopus (34 PubMed Google Scholar close info) and George et al. 2019 56. George, L.F. ∙ Pradhan, S.J. ∙ Mitchell, D. ... Ion Channel Contributions to Wing Development in Drosophila melanogaster G3 (Bethesda). 2019; 9:999-1008 Crossref Scopus (11) PubMed Google Scholar close info. (B) Zebrafish mutants reveal ion channels essential for developmental control of proportion. Compared to wild-type fish (WT), mutations in Connexin43 (shortfin) exhibit reduced fin size, while gain-of-function mutations in kcnh2a (longfin), kcnk5b (another longfin), or kcc4a (schleier) induce increased fin size. Barbels, sensory whiskers of the fish, also show variable proportion in shortfin and other longfin/scheleir mutants, but not in longfin. This difference, as well as different characteristics of growth in the mutant classes, suggests that bioelectrics is regulating separate developmental processes during appendage formation. Schematics are based on phenotypic data from Daane et al. 2018 38. Daane, J.M. ∙ Lanni, J. ∙ Rothenberg, I. ... Bioelectric-calcineurin signaling module regulates allometric growth and size of the zebrafish fin Sci. Rep. 2018; 8:10391 Crossref Scopus (16) PubMed Google Scholar close info, Iovine et al. 2005 64. Iovine, M.K. ∙ Higgins, E.P. ∙ Hindes, A. ... Mutations in connexin43 (GJA1) perturb bone growth in zebrafish fins Dev. Biol. 2005; 278:208-219 Crossref Scopus (87) PubMed Google Scholar close info, Lanni et al. 2019 75. Lanni, J.S. ∙ Peal, D. ∙ Ekstrom, L. ... Integrated K+ channel and K+Cl- cotransporter functions are required for the coordination of size and proportion during development Dev. Biol. 2019; 456:164-178 Crossref Scopus (11) PubMed Google Scholar close info, and Perathoner et al. 2014 119. Perathoner, S. ∙ Daane, J.M. ∙ Henrion, U. ... Bioelectric signaling regulates size in zebrafish fins PLoS Genet. 2014; 10:e1004080 Crossref Scopus (85) PubMed Google Scholar close info. (C) Xenopus embryos in which the function of the HCN4 (hyperpolarization-activated cyclic nucleotide-gated potassium channel) is abrogated exhibit cardiac malformations such as twisting, rotation, failure to loop, and double ventricles {{cite key="Pai_et_al__2017" text="Pai et al., 2017"}} 113. Pai, V.P. ∙ Willocq, V. ∙ Pitcairn, E.J. ... HCN4 ion channel function is required for early events that regulate anatomical left-right patterning in a nodal and lefty asymmetric gene expression-independent manner Biol. Open. 2017 6:1445-1457 Crossref Scopus (11 PubMed Google Scholar close info; Pitcairn et al., 2017 128. Pitcairn, E. ∙ Harris, H. ∙ Epiney, J. ... Coordinating heart morphogenesis: A novel role for hyperpolarization-activated cyclic nucleotide-gated (HCN) channels during cardiogenesis in Xenopus laevis Commun. Integr. Biol. 2017; 10:e1309488 Crossref Scopus (6) PubMed Google Scholar close info). Targeting ATP6 (V-ATPase), ATP4 (H,K-ATPase), KCNJ8 (Kir6.1), or KCNA9 (KCNQ1) results in randomization of left-right asymmetry, including independent reversals of the heart, gut, and gall bladder. (D) Kcnj2 (Kir2.1) potassium channel mutations in mice result in deformations in craniofacial and limb structures. Phenotypes include cleft palate, hypoplastic tympanic ring, nasal bones, maxilla, premaxilla, mandible, and enlarged fontanelle. Limb defects include extra digits and digits that are reduced in size. Schematics are based on phenotypic data from Belus et al. 2018 14. Belus, M.T. ∙ Rogers, M.A. ∙ Elzubeir, A. ... Kir2.1 is important for efficient BMP signaling in mammalian face development Dev. Biol. 2018; 444(Suppl 1):S297-S307 Crossref Scopus (10) PubMed Google Scholar close info and Dahal et al. 2012 39. Dahal, G.R. ∙ Rawson, J. ∙ Gassaway, B. ... An inwardly rectifying K+ channel is required for patterning Development. 2012; 139:3653-3664 Crossref Scopus (0) PubMed Google Scholar close info. (E) Human patients with mutations in kcnj2 (Kir2.1) potassium channels exhibit Andersen-Tawil syndrome, with craniofacial malformations that include a cleft or high arched palate, broad forehead and nose, wide-set eyes (hypertelorism), low-set ears, and a small lower jaw (micrognathia). Individuals with mutations in kcnj2 often also have digit defects such as clinodactyly (abnormal curvature), brachydactyly (shortened digits), and syndactyly (fused digits). Schematics based on Adams et al. 2016 3. Adams, D.S. ∙ Uzel, S.G. ∙ Akagi, J. ... Bioelectric signalling via potassium channels: a mechanism for craniofacial dysmorphogenesis in KCNJ2-associated Andersen-Tawil Syndrome J. Physiol. 2016; 594:3245-3270 Crossref Scopus (0) PubMed Google Scholar close info, Bates 2013 7. Bates, E.A. A potential molecular target for morphological defects of fetal alcohol syndrome: Kir2.1 Curr. Opin. Genet. Dev. 2013; 23:324-329 Crossref PubMed Google Scholar close info, and Yoon et al. 2006 154. Yoon, G. ∙ Oberoi, S. ∙ Tristani-Firouzi, M. ... Andersen-Tawil syndrome: prospective cohort analysis and expansion of the phenotype Am. J. Med. Genet. A. 2006; 140:312-321 Crossref Scopus (64) PubMed Google Scholar close info. All schematics are courtesy of Jeremy Guay of Peregrine Creative.

The importance of endogenous bioelectrics in vivo is reinforced by emerging mouse and human data on genetic channelopathies that present with anatomical defects reviewed in

{{cite key="Srivastava_et_al__2020" text="Srivastava et al., 2020"}}

Srivastava, P. ∙ Kane, A. ∙ Harrison, C. ...

A Meta-Analysis of Bioelectric Data in Cancer, Embryogenesis, and Regeneration

Bioelectricity. 2020 and unique phenotypes in traditional models such as zebrafish, Drosophila, and mouse {{cite key="Belus_et_al__2018" text="Belus et al., 2018"}}

Belus, M.T. ∙ Rogers, M.A. ∙ Elzubeir, A. ...

Kir2.1 is important for efficient BMP signaling in mammalian face development

Dev. Biol. 2018 444(Suppl 1:S297-S307

Crossref Scopus (10) PubMed Google Scholar

Daane et al., 2018

Daane, J.M. ∙ Lanni, J. ∙ Rothenberg, I. ...

Bioelectric-calcineurin signaling module regulates allometric growth and size of the zebrafish fin

Sci. Rep. 2018; 8:10391

Dahal et al., 2012

39. Dahal, G.R. ∙ Rawson, J. ∙ Gassaway, B. ... An inwardly rectifying K+ channel is required for patterning Development. 2012; 139:3653-3664

Dahal, G.R. ∙ Pradhan, S.J. ∙ Bates, E.A.

Inwardly rectifying potassium channels influence Drosophila wing morphogenesis by regulating Dpp release

Development. 2017; 144:2771-2783

George et al., 2019

George, L.F. ∙ Pradhan, S.J. ∙ Mitchell, D. ...

Ion Channel Contributions to Wing Development in Drosophila melanogaster

G3 (Bethesda). 2019; 9:999-1008

Lanni et al., 2019

Lanni, J.S. ∙ Peal, D. ∙ Ekstrom, L. ...

Integrated K+ channel and K+Cl- cotransporter functions are required for the coordination of size and proportion during development

Dev. Biol. 2019; 456:164-178

Perathoner et al., 2014

119. Perathoner, S. ∙ Daane, J.M. ∙ Henrion, U. ... Bioelectric signaling regulates size in zebrafish fins PLoS Genet. 2014; 10:e1004080

Villanueva et al., 2015

Villanueva, S. ∙ Burgos, J. ∙ López-Cayuqueo, K.I. ...

Cleft Palate, Moderate Lung Developmental Retardation and Early Postnatal Lethality in Mice Deficient in the Kir7.1 Inwardly Rectifying K+ Channel

PLoS ONE. 2015; 10:e0139284

). While the developmental bases of these disorders are currently the focus of much research, it is already clear that endogenous non-neural bioelectric signaling via potassium channels and gap junctions is essential for normal development {{cite key="Belus_et_al__2018" text="Belus et al., 2018"}}

Belus, M.T. ∙ Rogers, M.A. ∙ Elzubeir, A. ...

Kir2.1 is important for efficient BMP signaling in mammalian face development

Dev. Biol. 2018 444(Suppl 1:S297-S307

Lanni et al., 2019

Lanni, J.S. ∙ Peal, D. ∙ Ekstrom, L. ...

Integrated K+ channel and K+Cl- cotransporter functions are required for the coordination of size and proportion during development

Dev. Biol. 2019; 456:164-178

Pai et al., 2012

Pai, V.P. ∙ Aw, S. ∙ Shomrat, T. ...

Transmembrane voltage potential controls embryonic eye patterning in Xenopus laevis

Development. 2012; 139:313-323

Pai, V.P. ∙ Willocq, V. ∙ Pitcairn, E.J. ...

HCN4 ion channel function is required for early events that regulate anatomical left-right patterning in a nodal and lefty asymmetric gene expression-independent manner

Biol. Open. 2017; 6:1445-1457

Perathoner et al., 2014

119. Perathoner, S. ∙ Daane, J.M. ∙ Henrion, U. ... Bioelectric signaling regulates size in zebrafish fins PLoS Genet. 2014; 10:e1004080

Pitcairn et al., 2017

Pitcairn, E. ∙ Harris, H. ∙ Epiney, J. ...

Coordinating heart morphogenesis: A novel role for hyperpolarization-activated cyclic nucleotide-gated (HCN) channels during cardiogenesis in Xenopus laevis

Commun. Integr. Biol. 2017; 10:e1309488

) and regeneration {{cite key="Adams_et_al__2007" text="Adams et al., 2007"}}

Adams, D.S. ∙ Masi, A. ∙ Levin, M.

H+ pump-dependent changes in membrane voltage are an early mechanism necessary and sufficient to induce Xenopus tail regeneration

Development. 2007 134:1323-1335

{{cite key="Chan_et_al__2017" text="Chan et al., 2017"}}

Chan, J.D. ∙ Zhang, D. ∙ Liu, X. ...

Utilizing the planarian voltage-gated ion channel transcriptome to resolve a role for a Ca 2+ channel in neuromuscular function and regeneration

Biochim. Biophys. Acta Mol. Cell Res. 2017 1864:1036-1045

{{cite key="Franklin_et_al__2017" text="Franklin et al., 2017"}}

Franklin, B.M. ∙ Voss, S.R. ∙ Osborn, J.L.

Ion channel signaling influences cellular proliferation and phagocyte activity during axolotl tail regeneration

Mech. Dev. 2017 146:42-54. In addition to demonstration of necessity, misexpression of ion channels is sufficient to induce predictable bioelectric changes that push developing systems to novel phenotypes, for example, expanding the map of tissues with competency to form organs such as eyes {{cite key="Pai_et_al__2012" text="Pai et al., 2012"}}

Pai, V.P. ∙ Aw, S. ∙ Shomrat, T. ...

Transmembrane voltage potential controls embryonic eye patterning in Xenopus laevis

Development. 2012 139:313-323. During regeneration, induction of novel bioelectric states can permanently modify anterior-posterior axial determination {{cite key="Durant_et_al__2017" text="Durant et al., 2017"}}

Durant, F. ∙ Morokuma, J. ∙ Fields, C. ...

Long-Term, Stochastic Editing of Regenerative Anatomy via Targeting Endogenous Bioelectric Gradients

Biophys. J. 2017 112:2231-2243

Full Text Full Text (PDF Scopus (54) PubMed Google Scholar

) or induce regeneration of complex anatomical features appropriate to other species {{cite key="Emmons_Bell_et_al__2015" text="Emmons-Bell et al., 2015"}}

Emmons-Bell, M. ∙ Durant, F. ∙ Hammelman, J. ...

Gap Junctional Blockade Stochastically Induces Different Species-Specific Head Anatomies in Genetically Wild-Type Girardia dorotocephala Flatworms

Int. J. Mol. Sci. 2015 16:27865-27896. Thus, human disease variants and mutation of channels and their regulators in model systems have shown that specific bioelectric signaling is both sufficient and necessary for developmental patterning {{cite key="Bates_2015" text="Bates, 2015"}}

8. Bates, E. Ion channels in development and cancer Annu. Rev. Cell Dev. Biol. 2015 31:231-247

Recent work in Xenopus has shown that the strong defects of brain structure and function induced by teratogens can be specifically reversed by reinforcing specific bioelectrical states (

{{cite key="Pai_et_al__2018" text="Pai et al., 2018"}}

Pai, V.P. ∙ Pietak, A. ∙ Willocq, V. ...

HCN2 Rescues brain defects by enforcing endogenous voltage pre-patterns

Nat. Commun. 2018 9:998. Remarkably, even the devastating effects of mutation of key neurogenesis genes such as Notch can be rescued {{cite key="Pai_et_al__2015b" text="Pai et al., 2015b"}}

Pai, V.P. ∙ Lemire, J.M. ∙ Paré, J.F. ...

Endogenous gradients of resting potential instructively pattern embryonic neural tissue via Notch signaling and regulation of proliferation

J. Neurosci. 2015 35:4366-4385, resulting in normal brain morphology and tadpole learning capacity by misexpression or by activation of native, HCN2 (hyperpolarization-activated cyclic nucleotide-gated) channels. These voltage-regulated channels act as context-sensitive “contrast enhancers” that sharpen differences in V mem across compartment boundaries by hyperpolarizing slightly polarized cells and not affecting depolarized ones. The ability to use these channels to reinforce the native V mem difference that demarcates the edges of the nascent brain (thus setting brain size and shape) was made possible by building a computational model of the endogenous circuit that sets the brain prepattern. This allowed us to understand its spatial properties and how they change during teratogenesis, and to simulate potential bioelectric interventions in silico {{cite key="Pai_et_al__2018" text="Pai et al., 2018"}}

Pai, V.P. ∙ Pietak, A. ∙ Willocq, V. ...

HCN2 Rescues brain defects by enforcing endogenous voltage pre-patterns

Nat. Commun. 2018 9:998. The computational modeling not only makes it possible to identify already human-approved bioelectric drugs that reverse severe brain defects in this vertebrate model but also explains why the effect works at long range (via propagation of bioelectric state across tissues), such as from implanted HCN2-overexpressing cells outside the nervous system {{cite key="Pai_et_al__2015a" text="Pai et al., 2015a"}}

Pai, V.P. ∙ Lemire, J.M. ∙ Chen, Y. ...

Local and long-range endogenous resting potential gradients antagonistically regulate apoptosis and proliferation in the embryonic CNS

Int. J. Dev. Biol. 2015 59:327-340

Pai, V.P. ∙ Cervera, J. ∙ Mafe, S. ...

HCN2 Channel-Induced Rescue of Brain Teratogenesis via Local and Long-Range Bioelectric Repair

Front. Cell. Neurosci. 2020 14:136

Thus, the field of developmental bioelectricity is entering a maturation phase in which rational control of growth and form can be induced by bioelectric changes specifically derived from quantitative, predictive models. The development of models is essential to understand the origin of bioelectric patterns, and how their dynamics differ from familiar diffusion-based signaling. Elegant recent advances include the modeling of spatiotemporal coordination of bioelectric states in the proto-bodies formed by bacterial biofilms (

{{cite key="Larkin_et_al__2018" text="Larkin et al., 2018"}}

77. Larkin, J.W. ∙ Zhai, X. ∙ Kikuchi, K. ... Signal Percolation within a Bacterial Community Cell Syst. 2018 7:137-145

Full Text Full Text (PDF Scopus (29) PubMed Google Scholar

Liu et al., 2017

Liu, J. ∙ Martinez-Corral, R. ∙ Prindle, A. ...

Coupling between distant biofilms and emergence of nutrient time-sharing

Science. 2017; 356:638-642

). All of these studies reveal how collective multicellular states show electrical coupling mechanisms that are not readily deduced from biochemical descriptions at the individual cell level {{cite key="Cervera_et_al__2016" text="Cervera et al., 2016"}}

Cervera, J. ∙ Alcaraz, A. ∙ Mafe, S.

Bioelectrical Signals and Ion Channels in the Modeling of Multicellular Patterns and Cancer Biophysics

Sci. Rep. 2016 6:20403

Some of the highest-resolution work merging theory and experiment in this area has been done in synthetic bioelectric tissues, such as cultured cells engineered with a defined set of channels, using optogenetics to control and monitor the establishment and evolution of bioelectric patterns over time (

{{cite key="McNamara_et_al__2016" text="McNamara et al., 2016"}}

McNamara, H.M. ∙ Zhang, H. ∙ Werley, C.A. ...

Optically Controlled Oscillators in an Engineered Bioelectric Tissue

Phys. Rev. X. 2016 6:031001. Computational modeling and validation in real cells have enabled the building of bioelectric circuits from the ground up, demonstrating mechanisms that can stably store information in the dynamical state of the bioelectric pattern {{cite key="Lou_et_al__2016" text="Lou et al., 2016"}}

Lou, S. ∙ Adam, Y. ∙ Weinstein, E.N. ...

Genetically Targeted All-Optical Electrophysiology with a Transgenic Cre-Dependent Optopatch Mouse

J. Neurosci. 2016 36:11059-11073

{{cite key="McNamara_et_al__2016" text="McNamara et al., 2016"}}

McNamara, H.M. ∙ Zhang, H. ∙ Werley, C.A. ...

Optically Controlled Oscillators in an Engineered Bioelectric Tissue

Phys. Rev. X. 2016 6:031001

McNamara, H.M. ∙ Dodson, S. ∙ Huang, Y.L. ...

Geometry-Dependent Arrhythmias in Electrically Excitable Tissues

Cell Syst. 2018 7:359-370.e6

95. McNamara, H.M. ∙ Salegame, R. ∙ Tanoury, Z.A. ... Bioelectrical domain walls in homogeneous tissues Nat. Phys. 2020 16:357-364. Moreover, this synthetic platform has revealed the mechanisms by which different geometries of homogeneous tissues support the emergence of specific bioelectric patterns, including shifting domain walls as observed in developmental compartments in vivo {{cite key="McNamara_et_al__2018" text="McNamara et al., 2018"}}

McNamara, H.M. ∙ Dodson, S. ∙ Huang, Y.L. ...

Geometry-Dependent Arrhythmias in Electrically Excitable Tissues

Cell Syst. 2018 7:359-370.e6

{{cite key="Silver_et_al__2020" text="Silver et al., 2020"}}

Silver, B.B. ∙ Wolf, A.E. ∙ Lee, J. ...

Epithelial tissue geometry directs emergence of bioelectric field and pattern of proliferation

Mol. Biol. Cell. 2020 31:1691-1702. This minimal system, highly amenable to quantitative modeling, demonstrates symmetry breaking and epigenetic information storage in the bioelectric layer of cellular physiology {{cite key="McNamara_et_al__2019" text="McNamara et al., 2019"}}

94. McNamara, H.M. ∙ Salegame, R. ∙ Tanoury, Z.A. ... Bioelectrical signaling via domain wall migration bioRxiv. 2019 570440

95. McNamara, H.M. ∙ Salegame, R. ∙ Tanoury, Z.A. ... Bioelectrical domain walls in homogeneous tissues Nat. Phys. 2020 16:357-364, with numerous implications for understanding endogenous morphogenesis as well as the design of synthetic patterning systems that exploit bioelectric mechanisms.

## The software of life: Bioelectric controls as a unique, reprogrammable medium

Bioelectric controls are a type of epigenetics, in Waddington’s original, broad sense of the word; they constitute control information that resides outside of the genomic sequence. They are tightly integrated into upstream and downstream cascades of canonical regulatory pathways, doing their work within a network of important reciprocal biophysical and biochemical interactions. However, it is crucial to note that bioelectrics is not just another mechanism to simply include in the bewildering cascade of molecular steps that are required for cells to function. Bioelectrics allows evolution to exploit unique and powerful signaling dynamics, as amply illustrated by the importance of electrical circuitry in brains and in engineered computing devices. For example, many channels are themselves voltage-sensitive, implementing feedback loops that enable spatial symmetry breaking (positive feedback) and robustness (negative feedback). Likewise, gap junctions propagate bioelectric signals across cell fields in a manner gated by voltage and other ionic parameters {{cite key="Palacios_Prado_and_Bukauskas_2009" text="Palacios-Prado and Bukauskas, 2009"}}

Palacios-Prado, N. ∙ Bukauskas, F.F.

Heterotypic gap junction channels as voltage-sensitive valves for intercellular signaling

Proc. Natl. Acad. Sci. USA. 2009 106:14855-14860

Crossref Scopus (62 PubMed Google Scholar

), enabling feedback loops to occur on a tissue level, thus setting and responding to changes in large-scale patterns {{cite key="Pietak_and_Levin_2017" text="Pietak and Levin, 2017"}}

Pietak, A. ∙ Levin, M.

Bioelectric gene and reaction networks: computational modelling of genetic, biochemical and bioelectrical dynamics in pattern regulation

J. R. Soc. Interface. 2017 14:14

The ability of ion channels and gap junctions to conditionally propagate signals based on the physiological state established by their prior activity implements a historicity—a memory of physiological state. This experience-dependent plasticity is consistent with their role as the precursors of modern neural synapses and enables a very rich time-dependent evolution of bioelectric patterns over time in a wide range of tissues. Thus, channels and gap junctions, being voltage-gated current conductances, are in effect biological transistors, and enable the de novo formation and maintenance of large-scale complex V mem patterns changing slowly over developmental time.

These dynamics enable powerful advantages over chemical diffusion alone. Recent computational modeling analyses of single-cell and multicellular bioelectric circuits have shown how combinations of ion channels and gap junctions readily implement single-cell voltage memory, synchronized temporal coordination of voltage patterns across distance, and spontaneous spatial symmetry breaking. They readily support the emergence of voltage patterns in a transcriptionally homogeneous cell field that can induce Turing-like patterns of spots and stripes in downstream biochemical layers, regulate the steady-state concentration of electrodiffusing molecules in cells, homeostatic control and re-scaling of bioelectric patterns across tissue fragments, and bi-stability (

{{cite key="Brodsky_2018" text="Brodsky, 2018"}}

Brodsky, M.

Turing-like patterns can arise from purely bioelectric mechanisms

bioRxiv. 2018 336461

{{cite key="Cervera_et_al__2020" text="Cervera et al., 2020"}}

Cervera, J. ∙ Meseguer, S. ∙ Levin, M. ...

Bioelectrical model of head-tail patterning based on cell ion channels and intercellular gap junctions

Bioelectrochemistry. 2020 132:107410

{{cite key="Law_and_Levin_2015" text="Law and Levin, 2015"}}

Law, R. ∙ Levin, M.

Bioelectric memory: modeling resting potential bistability in amphibian embryos and mammalian cells

Theor. Biol. Med. Model. 2015 12:22

{{cite key="Pietak_and_Levin_2016" text="Pietak and Levin, 2016"}}

Pietak, A. ∙ Levin, M.

Exploring Instructive Physiological Signaling with the Bioelectric Tissue Simulation Engine

Front. Bioeng. Biotechnol. 2016 4:55

Pietak, A. ∙ Levin, M.

Bioelectric gene and reaction networks: computational modelling of genetic, biochemical and bioelectrical dynamics in pattern regulation

J. R. Soc. Interface. 2017 14:14. These features in turn enable the dynamic, long-range coordination and anatomical decision making that is required to orient, scale, and sculpt organs precisely in accordance with the rest of the body during embryogenesis, regeneration, and remodeling. While living tissue is not similar to today’s familiar computer architectures, biological regulation exploits three key aspects of the deep concept of “software” as most clearly exploited in computer science. The first of these is reprogrammability—the ability of the exact same hardware to implement different dynamics based on inputs, or experiences/stimuli, not necessarily rewiring of the components or their connections. The second is the separation of instructive data from the machine that acts based on that information. And the third is modularity—the ability to kickstart defined, complex cascades of activity with simple triggers in different spatiotemporal contexts. One of the key aspects of software modularity (and a powerful element of evolvability) is that the trigger that initiates a module does not have to be any one specific gene, mechanistically tied to the mechanisms that follow. In the context of bioelectricity, this is implemented via patterns of V mem: for example, evidence suggests a specific V mem pattern triggers eye development, anywhere in the body, regardless of which ion-channel protein (or even which ion) is used to implement that state {{cite key="Pai_et_al__2012" text="Pai et al., 2012"}}

Pai, V.P. ∙ Aw, S. ∙ Shomrat, T. ...

Transmembrane voltage potential controls embryonic eye patterning in Xenopus laevis

Development. 2012 139:313-323

The ability to stably derive a different anatomical structure from a wild-type genome was originally described in the inheritance of cortical surgical interventions in propagating lines of ciliates (

{{cite key="Beisson_and_Sonneborn_1965" text="Beisson and Sonneborn, 1965"}}

Beisson, J. ∙ Sonneborn, T.M.

Cytoplasmic Inheritance of the Organization of the Cell Cortex in Paramecium Aurelia

Proc. Natl. Acad. Sci. USA. 1965 53:275-282. However, recent work has shown that permanent reprogramming of the entire body plan is possible in complex multicellular organisms as well (Figure 5). A bioelectric V mem prepattern determines head number and position in planaria, acting within 3 h of amputation (the earliest known steps in anterior-posterior axial patterning in planaria), which drives the correct pattern of downstream head- and tail-specific genes {{cite key="Durant_et_al__2019" text="Durant et al., 2019"}}

Durant, F. ∙ Bischof, J. ∙ Fields, C. ...

The Role of Early Bioelectric Signals in the Regeneration of Planarian Anterior/Posterior Polarity

Biophys. J. 2019 116:948-961. Transient perturbation of the circuit via gap-junction blockers that inhibit network connectivity, or via ion-channel drugs that directly reset V mem states, leads to a change of the circuit dynamics that results in a V mem pattern that is depolarized on both ends. This produces viable mirrored two-head worms, and a converse change (targeting the H + /K + -ATPase) can induce no-head worms, illustrating instructive activity of the V mem prepattern {{cite key="Beane_et_al__2011" text="Beane et al., 2011"}}

Beane, W.S. ∙ Morokuma, J. ∙ Adams, D.S. ...

A chemical genetics approach reveals H,K-ATPase-mediated membrane voltage is required for planarian head regeneration

Chem. Biol. 2011 18:77-89

Figure 5 Reprogrammable biological hardware Show full caption Figure viewer (A A standing bioelectrical pattern of resting potentials exhibits one depolarized region in wild-type worms (a′) and a mirror-image bipolar pattern in worms that are, or are going to be, two headed (a′′). (B) An electrical circuit composed of a proton/potassium exchanger pump and several potassium and chloride channels is instructive for anatomy: using RNAi or drugs to target the channels to duplicate or remove the depolarization alters the downstream expression of canonical axial polarity genes and produces two-headed or no-headed worms, respectively. (C) Two-headed worms made this way reveal a permanent revision of the target morphology: subsequent rounds of regeneration in plain water, long after the reagent is gone from the tissue, continue to make two-headed worms. The pattern to which these cells will build upon damage is stably re-written by a brief (∼2-day) modulation of their bioelectric state despite their wild-type genome. (D) A dynamical state portrait of the combined electrochemical circuit illustrates various attractors that represent stable morphologies for this system, as stable primitive pattern memories in a non-neural connectionist network. (E) One way to model how bioelectric circuits encode pattern memories is provided by the field of artificial neural networks, where specific memories are represented by attractors in the state space of the network. The tissue-level bioelectric patterns corresponding to each stable attractor in this network trigger different downstream changes in signaling pathways, distributions of morphogens, and transcription. These changes in turn result in emergent large-scale morphogenetic features. The connectionist paradigm from neuroscience thus facilitates models in which information processing events on multiple scales (pattern memories and cellular signaling events) are functionally integrated in the same model. (A) and (B) are used with permission from Pezzulo et al., 2021 120. Pezzulo, G. ∙ Lapalme, J. ∙ Durant, F. ... Bistability of somatic pattern memories: stochastic outcomes in bioelectric circuits underlying regeneration Philos Trans R Soc Lond B Biol Sci. 2021; 376, 20190765 Crossref Scopus (3) PubMed Google Scholar close info and Beane et al. 2011 9. Beane, W.S. ∙ Morokuma, J. ∙ Adams, D.S. ... A chemical genetics approach reveals H,K-ATPase-mediated membrane voltage is required for planarian head regeneration Chem. Biol. 2011; 18:77-89 Full Text Full Text (PDF) Scopus (124) PubMed Google Scholar close info, respectively. (D) and (E) were drawn by Justin Guay of Peregrine Creative.

One remarkable aspect of this circuit is that it exhibits memory (Figure 5 C), a property that is shared by even bacterial biofilms {{cite key="Yang_et_al__2020" text="Yang et al., 2020"}}

Yang, C.Y. ∙ Bialecka-Fornal, M. ∙ Weatherwax, C. ...

Encoding Membrane-Potential-Based Memory within a Microbial Community

Cell Syst. 2020 10:417-423. The animals that are produced by modulating endogenous bioelectric distributions continue to regenerate as two headed when cut in plain water, in perpetuity, weeks or months after the initial brief drug treatment {{cite key="Oviedo_et_al__2010" text="Oviedo et al., 2010"}}

Oviedo, N.J. ∙ Morokuma, J. ∙ Walentek, P. ...

Long-range neural and gap junction protein-mediated cues control polarity during planarian regeneration

Dev. Biol. 2010 339:188-199. In each cut, despite the fact that the ectopic heads are discarded and the genomic sequence has not been altered, normal trunk fragments re-grow 2 heads consistent with the bioelectric pattern memory that has been altered. It should be noted these lines of two-headed worms are the only permanent “lines” (different from wild-type anatomy) that exist in the planarian model system; no naturally occurring genetic lines of divergent morphology have been recovered in planaria, other than this bioelectric induction. This example reveals how the genome builds tissue that can support large-scale physiological (V mem) distribution patterns that are different from the species’ default pattern; these patterns are used to guide overall growth and form after injury. This stable change of the pattern to which animals regenerate upon damage does not require transgenes. Indeed, in all three cases—one-, two-, or zero-head worms—the information that determines the body’s axial patterning in future rounds of regeneration is invisible at the level of the genomic sequence—it can only be detected (for prediction of morphogenetic outcome) by physiological profiling.

The permanent change of the planarians’ target morphology is triggered by a brief modulation of bioelectric circuit states. The ability of short-term stimuli sensed by ion-channel and electrical synaptic mechanisms to affect long-term behavior is a familiar situation in the nervous system (ranging from LTP to complex memory), utilizing both synaptic (in the case of electrical, or GJ, synapses) and intrinsic plasticity. It is now clear that a precedent for this in behavioral contexts also exists in the morphogenetic arena. Multi-stable bioelectric states in non-neural tissues are thought to be similar to neural memory {{cite key="Pezzulo_and_Levin_2015" text="Pezzulo and Levin, 2015"}}

Pezzulo, G. ∙ Levin, M.

Re-membering the body: applications of computational neuroscience to the top-down control of regeneration of limbs and other complex organs

Integr. Biol. 2015 7:1487-1517 and use the same, conserved ion-channel and electrical synapse machinery; but they have also been observed in skeletal muscle {{cite key="Rosenberg_et_al__2004" text="Rosenberg et al., 2004"}}

Rosenberg, P. ∙ Hawkins, A. ∙ Stiber, J. ...

TRPC3 channels confer cellular memory of recent neuromuscular activity

Proc. Natl. Acad. Sci. USA. 2004 101:9387-9392

Zoghi, M.

Cardiac memory: do the heart and the brain remember the same?

J. Interv. Card. Electrophysiol. 2004 11:177-182

{{cite key="Lansu_and_Gentile_2013" text="Lansu and Gentile, 2013"}}

Lansu, K. ∙ Gentile, S.

Potassium channel activation inhibits proliferation of breast cancer cells by activating a senescence program

Cell Death Dis. 2013 4:e652

Bioelectric control in planaria extends not only to the number of heads but also to their morphology, potentially shedding light on evolutionary transitions. Brief inhibition of gap-junction communication leads to a fragmentation of native bioelectric compartments (

{{cite key="Emmons_Bell_et_al__2015" text="Emmons-Bell et al., 2015"}}

Emmons-Bell, M. ∙ Durant, F. ∙ Hammelman, J. ...

Gap Junctional Blockade Stochastically Induces Different Species-Specific Head Anatomies in Genetically Wild-Type Girardia dorotocephala Flatworms

Int. J. Mol. Sci. 2015 16:27865-27896, resulting in regenerates with radical changes in the external shape of the head (among triangular, rounded, and flat morphologies). Morphometric analysis of the head shape, brain shape, and distribution of neoblasts showed that these regenerates were very similar to other known species of planaria (Figure 6 A): without genomic editing, a planarian fragment can be induced to produce heads appropriate to other species across ∼100 million years of evolutionary distance, including the species-specific distributions of stem cells (Figure 6 B) and brain shapes (Figure 6 C). The specific outcome was stochastic, with frequencies of these different species’ heads being produced proportionally to the evolutionary distance between them {{cite key="Emmons_Bell_et_al__2015" text="Emmons-Bell et al., 2015"}}

Emmons-Bell, M. ∙ Durant, F. ∙ Hammelman, J. ...

Gap Junctional Blockade Stochastically Induces Different Species-Specific Head Anatomies in Genetically Wild-Type Girardia dorotocephala Flatworms

Int. J. Mol. Sci. 2015 16:27865-27896

Figure 6 Exploring regions of morphospace belonging to different species, without genomic change Show full caption Figure viewer Temporary reduction in bioelectrical coupling within G. dorotocephala leads to a regeneration of heads that resemble other species of planaria, including the round heads of S. mediterranea and P. felina (A. The process is stochastic, and the frequency of each type of head is proportional to the evolutionary distance between them and the original species {{cite key="Emmons_Bell_et_al__2015" text="Emmons-Bell et al., 2015"}} 44. Emmons-Bell, M. ∙ Durant, F. ∙ Hammelman, J. ... Gap Junctional Blockade Stochastically Induces Different Species-Specific Head Anatomies in Genetically Wild-Type Girardia dorotocephala Flatworms Int. J. Mol. Sci. 2015 16:27865-27896 Crossref Scopus (52 PubMed Google Scholar close info). One conceptual way to model this is as a morphospace shaped by the bioelectric and biochemical circuits that dictate head shape. This space has several attractors, and the act of decapitation raises the system out of this stable attractor, to a high-energy configuration that it will reduce through regeneration (B). If bioelectric signaling in the network is impeded during the process, the system can stochastically drop into one of the other attractors instead of the system default shape, which it uses reliably during normal regeneration. Cracking the morphogenetic code will involve mapping the circuits to understand all of the endogenous attractors, their role in evolution, and the manipulations that can push the system toward desired ones in biomedical settings. Images of planaria courtesy of Junji Morokuma and Richard Gawne. (B) was used with permission from Sullivan et al. 2016 139. Sullivan, K.G. ∙ Emmons-Bell, M. ∙ Levin, M. Physiological inputs regulate species-specific anatomy during embryogenesis and regeneration Commun. Integr. Biol. 2016; 9:e1192733 Crossref Scopus (0) PubMed Google Scholar close info.

One conceptual framework for understanding these phenomena identifies morphogenetic outcomes with attractors in a high-dimensional landscape. This is a familiar idea in developmental biology with respect to cell properties and transcriptional spaces {{cite key="Huang_et_al__2009" text="Huang et al., 2009"}}

Huang, S. ∙ Ernberg, I. ∙ Kauffman, S.

Cancer attractors: a systems view of tumors from a gene network dynamics and developmental perspective

Semin. Cell Dev. Biol. 2009 20:869-876

{{cite key="Jaeger_and_Monk_2014" text="Jaeger and Monk, 2014"}}

Jaeger, J. ∙ Monk, N.

Bioattractors: dynamical systems theory and the evolution of regulatory processes

J. Physiol. 2014 592:2267-2281 and can now be extended to the coordination of large-scale order by bioelectric properties. Each attractor in the state space of the bioelectric circuits guiding cell behavior during head regeneration (Figures 5 D, 5E, and 6 B) represents a possible stable bioelectric state, which helps drive specific distributions of morphogens and regulates cell migration and proliferation toward unique anatomical outcomes. The strongest attractor corresponds to the species-default shape, but when the network is transiently disconnected and then allowed to settle back down (minimizing free energy in the connectivity space of the network as gap-junctional links re-establish), the system does not always land in the original region of the bioelectric state and may end up in an attractor corresponding to other head shapes. Interestingly, the transitions of body shape through anatomical morphospace by deforming coordinate grids were modeled by classic work of D’Arcy Thompson {{cite key="Briscoe_and_Kicheva_2017" text="Briscoe and Kicheva, 2017"}}

Briscoe, J. ∙ Kicheva, A.

The physics of development 100years after D’Arcy Thompson’s “On Growth and Form”

Mech. Dev. 2017 145:26-31

{{cite key="Stone_1997" text="Stone, 1997"}}

Stone, J.R.

The spirit of D’arcy Thompson dwells in empirical morphospace

Math. Biosci. 1997 142:13-30, but at the time there were no mechanisms known that could underlie this. With the discovery of chemical {{cite key="Niehrs_2010" text="Niehrs, 2010"}}

Niehrs, C.

On growth and form: a Cartesian coordinate system of Wnt and BMP signaling specifies bilaterian body axes

Development. 2010 137:845-857

{{cite key="Shi_and_Borgens_1995" text="Shi and Borgens, 1995"}}

Shi, R. ∙ Borgens, R.B.

Three-dimensional gradients of voltage during development of the nervous system as invisible coordinates for the establishment of embryonic pattern

Dev. Dyn. 1995 202:101-114 coordinate grids, it is now possible to formulate and test quantitative models of the potentially multiple stable modes available to any tissue circuit (genetically specified set of expressed channels). Next efforts in this field will continue to flesh out these modes’ relationship to anatomical deformations and the physical forces that drive them {{cite key="Bessonov_et_al__2015" text="Bessonov et al., 2015"}}

15. Bessonov, N. ∙ Levin, M. ∙ Morozova, N. ... On a model of pattern regeneration based on cell memory PLoS ONE. 2015 10:e0118091

{{cite key="Pietak_and_Levin_2017" text="Pietak and Levin, 2017"}}

Pietak, A. ∙ Levin, M.

Bioelectric gene and reaction networks: computational modelling of genetic, biochemical and bioelectrical dynamics in pattern regulation

J. R. Soc. Interface. 2017 14:14

{{cite key="Tosenberger_et_al__2015" text="Tosenberger et al., 2015"}}

141. Tosenberger, A. ∙ Bessonov, N. ∙ Levin, M. ... A conceptual model of morphogenesis and regeneration Acta Biotheor. 2015 63:283-294

### Separating instructive information from the execution machinery

Recent computational models have compared the self-organization and robustness properties of bioelectric versus biochemical gradient prepatterns (

{{cite key="Cervera_et_al__2018" text="Cervera et al., 2018"}}

Cervera, J. ∙ Pietak, A. ∙ Levin, M. ...

Bioelectrical coupling in multicellular domains regulated by gap junctions: A conceptual approach

Bioelectrochemistry. 2018 123:45-61

{{cite key="Pietak_and_Levin_2017" text="Pietak and Levin, 2017"}}

Pietak, A. ∙ Levin, M.

Bioelectric gene and reaction networks: computational modelling of genetic, biochemical and bioelectrical dynamics in pattern regulation

J. R. Soc. Interface. 2017 14:14

Pietak, A. ∙ Levin, M.

Bioelectrical control of positional information in development and regeneration: A review of conceptual and computational advances

Prog. Biophys. Mol. Biol. 2018 137:52-68. While biochemical, bioelectrical, and biomechanical processes are all crucial and work together for the control of morphogenesis, there are several unique aspects of bioelectrical signaling. In this context, “reprogram” is used in an expanded sense from its familiar meaning in stem cell biology. It denotes changing the logic of complex, multicellular patterning decisions without having to alter the physical structure of the cellular hardware that implements them.

By taking advantage of the ability of bioelectric circuits to spatially integrate, stably store, process, and propagate information, biological systems acquire an important degree of plasticity. The rules governing the dynamic bioelectric patterns in tissues are in effect a versatile physiological “software” layer functioning between the cellular hardware (specified by the genome) and the variety of anatomical outcomes at multiple scales that can emerge from it. Bioelectric circuits enable considerable divergence between the default states associated with wild-type genomes and actual anatomical outcomes in vertebrates as well as planaria. Tissues bearing strong oncogenic KRAS mutations (otherwise sufficient to drive cells toward tumorigenesis) can exhibit completely normal histomorphology if forced to the normal bioelectric state of their neighbors {{cite key="Chernet_and_Levin_2013b" text="Chernet and Levin, 2013b"}}

Chernet, B.T. ∙ Levin, M.

Transmembrane voltage potential is an essential cellular parameter for the detection and control of tumor development in a Xenopus model

Dis. Model. Mech. 2013 6:595-607, while normal (wild-type) genomes can support body-wide metastatic phenotypes in the context of forced alterations of bioelectric communication between cell types without exposure to carcinogens or DNA damage {{cite key="Morokuma_et_al__2008" text="Morokuma et al., 2008"}}

Morokuma, J. ∙ Blackiston, D. ∙ Adams, D.S. ...

Modulation of potassium channel function confers a hyperproliferative invasive phenotype on embryonic stem cells

Proc. Natl. Acad. Sci. USA. 2008 105:16608-16613. Morphogenesis can also be altered in the absence of genetic change by ion-channel-targeting compounds, such as topiramate, which act as teratogens Hernández-Díaz et al., 2012

Hernández-Díaz, S. ∙ Smith, C.R. ∙ Shen, A. ..., North American AED Pregnancy Registry, North American AED Pregnancy Registry

Comparative safety of antiepileptic drugs during pregnancy

Neurology. 2012 78:1692-1699 by modulating bioelectric dynamics despite normal (wild-type) protein machinery. In addition to endogenous (default) bioelectric dynamics during morphogenesis, and their manipulation by experimenters, bioelectric pathways can also be hijacked by genomes other than the host’s—for example, by commensal bacteria that produce compounds such as indole that target ion transport {{cite key="Chimerel_et_al__2013" text="Chimerel et al., 2013"}}

Chimerel, C. ∙ Murray, A.J. ∙ Oldewurtel, E.R. ...

The effect of bacterial signal indole on the electrical properties of lipid membranes

ChemPhysChem. 2013 14:417-423; indeed, indole-producing bacteria species can alter head number and visual system patterning in regenerating planaria {{cite key="Williams_et_al__2020" text="Williams et al., 2020"}}

Williams, K.B. ∙ Bischof, J. ∙ Lee, F.J. ...

Regulation of axial and head patterning during planarian regeneration by a commensal bacterium

Mech. Dev. 2020 163:103614

One key concept is the separation of instructive data from the machine that executes it, a design principle central to many of today’s information technology architectures. Biologically, it means that the same cellular machinery can build one of several anatomies, based on specific information-bearing physiological states (

{{cite key="Pezzulo_et_al__2021" text="Pezzulo et al., 2021"}}

Pezzulo, G. ∙ Lapalme, J. ∙ Durant, F. ...

Bistability of somatic pattern memories: stochastic outcomes in bioelectric circuits underlying regeneration

Philos Trans R Soc Lond B Biol Sci. 2021 376, 20190765. One powerful example is the planarian flatworm, in which several different permanent body plan patterns can be encoded via the bioelectric circuit state. Based on the body-wide pattern of resting potentials, genetically wild-type cells readily build either a default one-headed animal or a two-headed form. The description of head number and layout is contained in the bioelectric circuit and can be permanently edited independently of the genetic specification of the cells themselves {{cite key="Durant_et_al__2017" text="Durant et al., 2017"}}

Durant, F. ∙ Morokuma, J. ∙ Fields, C. ...

Long-Term, Stochastic Editing of Regenerative Anatomy via Targeting Endogenous Bioelectric Gradients

Biophys. J. 2017 112:2231-2243

Full Text Full Text (PDF Scopus (54) PubMed Google Scholar

Durant, F. ∙ Bischof, J. ∙ Fields, C. ...

The Role of Early Bioelectric Signals in the Regeneration of Planarian Anterior/Posterior Polarity

Biophys. J. 2019; 116:948-961

Full Text Full Text (PDF) Scopus (2) PubMed Google Scholar

Oviedo et al., 2010

Oviedo, N.J. ∙ Morokuma, J. ∙ Walentek, P. ...

Long-range neural and gap junction protein-mediated cues control polarity during planarian regeneration

Dev. Biol. 2010; 339:188-199

). In this model, the outcome is defined by the pattern held by the circuit, whether it is the default pattern or a different one. While this has been most clearly seen in planaria, similar phenotypes have been reported for vertebrate face and tail development {{cite key="Sullivan_et_al__2016" text="Sullivan et al., 2016"}}

Sullivan, K.G. ∙ Emmons-Bell, M. ∙ Levin, M.

Physiological inputs regulate species-specific anatomy during embryogenesis and regeneration

Commun. Integr. Biol. 2016 9:e1192733. This exciting aspect of biological control is becoming especially tractable with advances in synthetic morphology {{cite key="Kamm_et_al__2018" text="Kamm et al., 2018"}}

Kamm, R.D. ∙ Bashir, R. ∙ Arora, N. ...

Perspective: The promise of multi-cellular engineered living systems

APL Bioeng. 2018 2:040901 that will push the limits of what wild-type cells are willing and able to make, given appropriate informational inputs. It is an open question as to whether cells are truly universal constructors and could be coaxed to build any desired morphology, once the mapping between bioelectric states and anatomical outcomes is fully understood.

The same advantages that such an architecture offers computer science also greatly improve evolvability of the biological system. It is much easier for evolving organisms to extend phenotypic outcomes if structure and function can arise through plasticity and emergent changes to the set points of anatomical homeostasis; successful variants then can be canalized back into the genome over time. The same property (separation of instructions from execution machinery) has been pointed out for DNA, which can be altered by the experimenter or by evolution and the same cell can execute it. It is tempting to speculate that the massive advantages of bioelectrically based plasticity that brains have capitalized upon had their origins in the somatic discovery of those same advantages for the adaptive navigation of morphospace {{cite key="Fields_et_al__2020" text="Fields et al., 2020"}}

Fields, C. ∙ Bischof, J. ∙ Levin, M.

Morphological Coordination: A Common Ancestral Function Unifying Neural and Non-Neural Signaling

Physiology (Bethesda. 2020; 35:16-30

). The concept of software reprogrammability goes hand-in-hand with anatomical homeostasis: while the machinery that enables cellular collectives to work toward an anatomical set point (and stop remodeling when it has been achieved) can be kept constant, the biophysical specification of that set point can be changed by processes that, while inextricably linked, can evolve separately.

This important aspect facilitates both evolution and biomedicine; the separation of instructive data from execution machinery in bioelectric control implements a more direct encoding of large-scale phenotypes from tractable physical properties (

Lobo et al., 2014

Lobo, D. ∙ Solano, M. ∙ Bubenik, G.A. ...

A linear-encoding model explains the variability of the target morphology in regeneration

J. R. Soc. Interface. 2014;

). Because DNA does not directly specify anatomy, the mapping from genotype to phenotype is highly indirect—it involves many iterative processes that are nonlinear and hard to predict. The genomic sequence does not directly map onto size, shape, symmetry types, and geometry of the body in general. This gives rise to a crucial inverse problem facing genomic editing efforts: which genes do we target, and how do we tweak them, in order to achieve desired changes in a complex anatomy? In contrast, the mapping for information stored in the bioelectric circuits (and their resulting distributions of V mem across tissues) can be more direct: for example, the bioelectric pattern that guides the development of the vertebrate face reveals the components of the facial structure and their number and locations, while the bioelectric prepattern in planaria clearly indicates where heads should be formed. This direct mapping feature is what enabled a straightforward computational model that could be analyzed to extract a highly effective repair intervention for the very complex process of brain patterning (

Pai et al., 2018

Pai, V.P. ∙ Pietak, A. ∙ Willocq, V. ...

HCN2 Rescues brain defects by enforcing endogenous voltage pre-patterns

Nat. Commun. 2018; 9:998

). Of course, prepatterns of transcription factors and morphogens also exploit this direct encoding property.

Other morphogenetic features (e.g., precise shapes of appendages) have not yet been predictably extracted from voltage data, and much opportunity exists in this field to develop computational pipelines that can infer future anatomical outcomes from bioelectric profiling data. It is likely that progress in understanding bioelectric states and how they map to downstream cellular behaviors will make it much easier to achieve desired complex outcomes by editing this physiological encoding—in effect, by programming cellular collectives at the “software level.” This can be done by discovering and triggering modular patterning subroutines (such as “build an eye” or “regenerate a tail”) by using input stimuli: transient bioelectric patterns induced by opening or closing existing channels or gap junctions. Genetic rewiring of the available protein hardware is not necessary to shape the patterns that endogenously define the geometric targets of cellular activity. This strategy has many implications for biomedical strategies. As molecular characterization of bioelectrics has identified capabilities and phenotypes that have proved very difficult to reach using traditional molecular-genetics strategies (eyes forming outside of the anterior neural field, which the molecular “master eye inducer” Pax6 cannot do in vertebrates [

36. Chow, R.L. ∙ Altmann, C.R. ∙ Lang, R.A. ... Pax6 induces ectopic eyes in a vertebrate Development. 1999; 126:4213-4222

], induction of complete appendage regeneration [

Tseng et al., 2010

Tseng, A.S. ∙ Beane, W.S. ∙ Lemire, J.M. ...

Induction of vertebrate regeneration by a transient sodium current

J. Neurosci. 2010; 30:13192-13200

Chernet et al., 2016

Chernet, B.T. ∙ Adams, D.S. ∙ Lobikin, M. ...

Use of genetically encoded, light-gated ion translocators to control tumorigenesis

Oncotarget. 2016; 7:19575-19588

], and permanent lines of animals with altered morphologies [

Oviedo et al., 2010

Oviedo, N.J. ∙ Morokuma, J. ∙ Walentek, P. ...

Long-range neural and gap junction protein-mediated cues control polarity during planarian regeneration

Dev. Biol. 2010; 339:188-199

], etc.) in model systems that otherwise offer no genetic mutant lines with permanently altered anatomy. Of course, the native biological software was not written by a programmer but rather is the result of evolutionary selection for optimal plasticity and control features resulting from specific ion-channels’ exploitation of the laws of physics and computation. Importantly, recent work in evolutionary computation has revealed how flexible, robust, parallel algorithms can emerge without a priori design (

Koza, 1992

Koza, J.R.

Genetic Programming: On the Programming of Computers by Means of Natural Selection

MIT Press, 1992

). The next generation of researchers in synthetic morphology will be able to use a combination of evolutionary and rational design to create and modulate the regulatory logic of existing organisms or synthetic biobots (

Kriegman et al., 2020

Kriegman, S. ∙ Blackiston, D. ∙ Levin, M. ...

A scalable pipeline for designing reconfigurable organisms

Proc. Natl. Acad. Sci. USA. 2020; 117:1853-1859

## Biomedical implications: Toward morphoceuticals

Bioelectric states are an extremely convenient control parameter for rational control of growth and form, thus becoming an attractive target for design of therapeutics in a biomedical context, for four main reasons. First is their ability to trigger morphogenetic cascades that are too complex to micromanage directly. For example, relatively simple voltage states can induce the formation of entire planarian heads (

Beane et al., 2011

Beane, W.S. ∙ Morokuma, J. ∙ Adams, D.S. ...

A chemical genetics approach reveals H,K-ATPase-mediated membrane voltage is required for planarian head regeneration

Chem. Biol. 2011; 18:77-89

Full Text Full Text (PDF) Scopus (124) PubMed Google Scholar

), or frog tails, including the correct pattern of spinal cord, vasculature, muscles, etc. (

Tseng et al., 2010

Tseng, A.S. ∙ Beane, W.S. ∙ Lemire, J.M. ...

Induction of vertebrate regeneration by a transient sodium current

J. Neurosci. 2010; 30:13192-13200

). Second, the bioelectric circuits tend to function as the early decision-making switch that selects among downstream morphogenetic programs that function long after the initial stimulus is gone. For example, prolonged osteogenic effects occur long after discontinuing electrical stimulation (

Eischen-Loges et al., 2018

Eischen-Loges, M. ∙ Oliveira, K.M.C. ∙ Bhavsar, M.B. ...

Pretreating mesenchymal stem cells with electrical stimulation causes sustained long-lasting pro-osteogenic effects

PeerJ. 2018; 6:e4959

), and the 8–10 days of regeneration of planarian heads and tadpole tails is kickstarted by an electrical state occurring during 3 or 1 h, respectively (

Durant et al., 2019

Durant, F. ∙ Bischof, J. ∙ Fields, C. ...

The Role of Early Bioelectric Signals in the Regeneration of Planarian Anterior/Posterior Polarity

Biophys. J. 2019; 116:948-961

Tseng, A.S. ∙ Beane, W.S. ∙ Lemire, J.M. ...

Induction of vertebrate regeneration by a transient sodium current

J. Neurosci. 2010; 30:13192-13200

Third, ion-channel-targeting drugs are the 3 rd best-selling group of prescribed drugs, and only a few of the estimated 400 annotated ion-channel genes predicted in the human genome have yet been targeted (

Wilkinson et al., 2015

150. Wilkinson, T.C. ∙ Gardener, M.J. ∙ Williams, W.A. Discovery of functional antibodies targeting ion channels J. Biomol. Screen. 2015; 20:454-467

). The existence of human-approved reagents that induce organ regeneration, repair of birth defects, and cancer normalization (

Chernet and Levin, 2013b

Chernet, B.T. ∙ Levin, M.

Transmembrane voltage potential is an essential cellular parameter for the detection and control of tumor development in a Xenopus model

Dis. Model. Mech. 2013; 6:595-607

Pai et al., 2018

Pai, V.P. ∙ Pietak, A. ∙ Willocq, V. ...

HCN2 Rescues brain defects by enforcing endogenous voltage pre-patterns

Nat. Commun. 2018; 9:998

Tseng et al., 2010

Tseng, A.S. ∙ Beane, W.S. ∙ Lemire, J.M. ...

Induction of vertebrate regeneration by a transient sodium current

J. Neurosci. 2010; 30:13192-13200

) reveals ion-channel blockers and activators as a powerful toolkit of potential electroceuticals—more versatile than electrode-based devices for triggering nerves. Modulation of native ion-channel circuits in all tissues may be a path forward to rapid repurposing of ion-channel and neurotransmitter drugs for regenerative medicine (

Birmingham et al., 2014

17. Birmingham, K. ∙ Gradinaru, V. ∙ Anikeeva, P. ... Bioelectronic medicines: a research roadmap Nat. Rev. Drug Discov. 2014; 13:399-400

Gupta et al., 2013

Gupta, S.C. ∙ Sung, B. ∙ Prasad, S. ...

Cancer drug discovery by repurposing: teaching new tricks to old dogs

Trends Pharmacol. Sci. 2013; 34:508-517

Full Text Full Text (PDF) Scopus (199) PubMed Google Scholar

). A key component of a operational roadmap (Figure 7) is the development of computational platforms such as EDEn (

Churchill et al., 2019

Churchill, C.D.M. ∙ Winter, P. ∙ Tuszynski, J.A. ...

EDEn-Electroceutical Design Environment: Ion Channel Tissue Expression Database with Small Molecule Modulators

iScience. 2019; 11:42-56

), which uses machine learning and computational modeling of bioelectric circuits to infer which channels should be opened or closed to induce the desired large-scale bioelectric state in a tissue of interest (

Churchill et al., 2019

Churchill, C.D.M. ∙ Winter, P. ∙ Tuszynski, J.A. ...

EDEn-Electroceutical Design Environment: Ion Channel Tissue Expression Database with Small Molecule Modulators

iScience. 2019; 11:42-56

). This is an essential step toward identifying blends of drugs for reversing disease states.

Figure 7 A roadmap for electroceutical biomedicine Show full caption Figure viewer (A) The large set of known ion-channel drugs, many of which are human approved, can be exploited in regenerative medicine. Existing transcriptomic databases reveal which ion channels are potential targets for intervention in any tissue and serve as inputs to a computational environment that simulates bioelectric circuits and thus can predict the large-scale patterns that would result from opening or closing specific channels. These in silico models can be used to derive candidate interventions—blends of specific small-molecule compounds that target tissue-specific ion channels to induce the desired bioelectric state to trigger repair, remodeling, or normalization, as needed. The image was taken with permission from Churchill et al. (2019) 37. Churchill, C.D.M. ∙ Winter, P. ∙ Tuszynski, J.A. ... EDEn-Electroceutical Design Environment: Ion Channel Tissue Expression Database with Small Molecule Modulators iScience. 2019; 11:42-56 Full Text Full Text (PDF) Scopus (0) PubMed Google Scholar close info. (B) The long-term strategy is to achieve a multi-scale understanding of anatomical homeostasis that integrates from transcriptional networks that produce ion-channel and gap-junction proteins, to single-cell voltage states, which scale up to tissue-level bioelectric dynamics and implement body-wide circuits that make modular decisions about large-scale anatomical features. Applying interventions at this level will make it much easier to induce and shape complex anatomical outcomes for regenerative medicine top-down, overcoming the complexity barriers that limit bottom-up rewiring approaches. Panels are by Jeremy Guay, Alexis Pietak, Daniel Lobo, and Jonathan Slack.

Finally, bioelectric circuits are not local in their effects, because voltage patterns propagate (

McNamara et al., 2020

95. McNamara, H.M. ∙ Salegame, R. ∙ Tanoury, Z.A. ... Bioelectrical domain walls in homogeneous tissues Nat. Phys. 2020; 16:357-364

). For example, limb injury is rapidly mirrored in the bioelectric state of the untouched, contralateral limb (

Busse et al., 2018

Busse, S.M. ∙ McMillen, P.T. ∙ Levin, M.

Cross-limb communication during Xenopus hindlimb regenerative response: non-local bioelectric injury signals

Development. 2018; 145

dev164210

), while both brain repair (

Pai et al., 2015a

Pai, V.P. ∙ Lemire, J.M. ∙ Chen, Y. ...

Local and long-range endogenous resting potential gradients antagonistically regulate apoptosis and proliferation in the embryonic CNS

Int. J. Dev. Biol. 2015; 59:327-340

) and tumor normalization (

Chernet and Levin, 2014

Chernet, B.T. ∙ Levin, M.

Transmembrane voltage potential of somatic cells controls oncogene-mediated tumorigenesis at long-range

Oncotarget. 2014; 5:3287-3306

) can be induced by voltage states induced at some distance from the target tissues. These properties suggest the possibility of surrogate site diagnostics and interventions for hard-to-reach locations in vivo. However, it is important to note that biomedical applications will require much more work on basic mechanisms in clinically relevant (mammalian) models. It is important to merge the genetic models with physiological datasets, to truly understand how bioelectric interventions will impact canonical regulatory pathways and ensure that such treatments do no harm while respecifying native bioelectric states, biochemical signaling, and cellular behaviors.

An important corollary to the above features is that the ideal bioelectric interventions will permanently re-set patterns toward which cells work. The role of bioelectric circuits in implementing large-scale decision making in cell collectives offers the opportunity to induce repair of disease states (and not simply to address symptoms) by regulating morphogenetic set points for cellular collectives. This class of top-down interventions—“morphoceuticals”—contrasts and complements most current approaches that target pathways bottom up. Strategies that force outcomes by manipulation at the level of cell control pathways, as opposed to resetting long-term homeostatic set points, tend to ameliorate symptoms only as long as the reagent is present; they also tend to focus on narrow outcomes that are not integrated with other aspects of the organism and may cause incompatibilities and unwanted side effects. In contrast, triggers of high-level anatomical set points can induce highly coordinated downstream effects, such as the simultaneous, integrated control of organ identity and size, which otherwise need to be individually addressed by direct manipulation of the implementation pathways (

Durant et al., 2019

Durant, F. ∙ Bischof, J. ∙ Fields, C. ...

The Role of Early Bioelectric Signals in the Regeneration of Planarian Anterior/Posterior Polarity

Biophys. J. 2019; 116:948-961

Computer science achieved a revolution in information technology by moving from programming by physical rewiring of circuit boards in the 1940s to the implementation of hardware sophisticated enough to be reprogrammable, allowing the device to be controlled by “stimuli”—brief inputs (experiences) that take advantage of its intrinsic modularity, decision-making, and information-processing capacity. Analogous to the maturation of computer science, control of the bioelectric dynamics that regulates “organ”-level anatomical subroutines can help move biomedicine beyond the current focus on rewiring the “hardware” of cells to an exploitation of the flexible “software” that guides multi-scale morphogenesis (Box 2). Offloading much of the complexity of building functional organs onto the system itself, by taking advantage of high-level controls of innate plasticity and modularity, may bring about regenerative outcomes on a much faster timescale than attempting to recreate them by micromanaging individual stem cell derivatives and morphogen gradients by hand.

Box 2 Future steps: Tools, approaches, and opportunities

The future of bioelectrics research includes the following:

(1)

Better integration with genetics: although it is clear that many bioelectric phenotypes involve channel opening/closing, not loss or gain of function at the genetic level, there is still much room for better understanding of the role of mutation in bioelectric regulation, and for understanding the contribution of bioelectrics to genetic change. Transcriptomic analyses often identify channels as differentially expressed genes; for example, in a recent study of positional memory in the zebrafish fin, electrogenic genes were the second highest category observed (

Rabinowitz et al., 2017

Rabinowitz, J.S. ∙ Robitaille, A.M. ∙ Wang, Y. ...

Transcriptomic, proteomic, and metabolomic landscape of positional memory in the caudal fin of zebrafish

Proc. Natl. Acad. Sci. USA. 2017; 114:E717-E726

Crossref Scopus (41) PubMed Google Scholar

close info

). In a recent screen for size control mutants, the only genes identified were all ion channels and GJs—not transcription factors (

Perathoner et al., 2014

119. Perathoner, S. ∙ Daane, J.M. ∙ Henrion, U. ... Bioelectric signaling regulates size in zebrafish fins PLoS Genet. 2014; 10:e1004080

Crossref Scopus (85) PubMed Google Scholar

close info

). Recent work has firmly integrated genetic models such as Drosophila (

Emmons-Bell et al., 2020

Emmons-Bell, M. ∙ Yasutomi, R. ∙ Hariharan, I.K.

Membrane potential regulates Hedgehog signaling and compartment boundary maintenance in the < em > Drosophila < /em > wing disc

bioRxiv. 2020;

2020.2006.2002.128892

Google Scholar

close info

;

George et al., 2019

George, L.F. ∙ Pradhan, S.J. ∙ Mitchell, D. ...

Ion Channel Contributions to Wing Development in Drosophila melanogaster

G3 (Bethesda). 2019; 9:999-1008

Crossref Scopus (11) PubMed Google Scholar

close info

;

Lautemann and Bohrmann, 2016

Lautemann, J. ∙ Bohrmann, J.

Relating proton pumps with gap junctions: colocalization of ductin, the channel-forming subunit c of V-ATPase, with subunit a and with innexins 2 and 3 during Drosophila oogenesis

BMC Dev. Biol. 2016; 16:24

Crossref Scopus (6) PubMed Google Scholar

close info

;

Weiss and Bohrmann, 2019

Weiss, I. ∙ Bohrmann, J.

Electrochemical patterns during Drosophila oogenesis: ion-transport mechanisms generate stage-specific gradients of pH and membrane potential in the follicle-cell epithelium

BMC Dev. Biol. 2019; 19:12

Crossref Scopus (8) PubMed Google Scholar

close info

) and zebrafish (

Inaba et al., 2012

Inaba, M. ∙ Yamanaka, H. ∙ Kondo, S.

Pigment pattern formation by contact-dependent depolarization

Science. 2012; 335:677

Crossref Scopus (118) PubMed Google Scholar

close info

;

Perathoner et al., 2014

119. Perathoner, S. ∙ Daane, J.M. ∙ Henrion, U. ... Bioelectric signaling regulates size in zebrafish fins PLoS Genet. 2014; 10:e1004080

Crossref Scopus (85) PubMed Google Scholar

close info

) with bioelectrics research. The use of optogenetic reporter and actuator lines in these systems, together with the very powerful imaging capabilities, tuned to slowly changing embryo-wide bioelectric states (as opposed to the current focus on neural optogenetics) will lead to significant advances. It’s important to note, however, that due to compensation by different channels, single-channel knockouts exhibit a huge false-negative rate with respect to discovery of bioelectric controls. Drug experiments and introduction of dominant negatives targeting a whole family of channels can be a very effective tool to overcome this. Closely related to the integration with genetics is the need for integrating bioelectric signaling with biomechanics, for example, as part of the pathway that involves stretch-activated ion channels in the control of human neural stem cell lineage choices (

Pathak et al., 2014

Pathak, M.M. ∙ Nourse, J.L. ∙ Tran, T. ...

Stretch-activated ion channel Piezo1 directs lineage choice in human neural stem cells

Proc. Natl. Acad. Sci. USA. 2014; 111:16148-16153

Crossref Scopus (203) PubMed Google Scholar

close info

). As important as the study and discovery of new channelopathies is, it is essential to scale up the models in this field to the understanding of somatic circuit disorders in development and remodeling, as is occurring in neuroscience (

O’Leary et al., 2014

O’Leary, T. ∙ Williams, A.H. ∙ Franci, A. ...

Cell types, network homeostasis, and pathological compensation from a biologically plausible ion channel expression model

Neuron. 2014; 82:809-821

Full Text Full Text (PDF) Scopus (150) PubMed Google Scholar

close info

).

(2)

In addition to drugs and optogenetics, nanomaterials are an exciting new class of tools. Induced bioelectric changes are an important class of effects to consider for bioengineers using nanoparticles (

Warren and Payne, 2015

Warren, E.A. ∙ Payne, C.K.

Cellular binding of nanoparticles disrupts the membrane potential

RSC Advances. 2015; 5:13660-13666

Crossref PubMed Google Scholar

close info

). These new biomaterials are being used to control stem cell function via ionic signals (

Guo et al., 2016

Guo, R. ∙ Zhang, S. ∙ Xiao, M. ...

Accelerating bioelectric functional development of neural stem cells by graphene coupling: Implications for neural interfacing with conductive materials

Biomaterials. 2016; 106:193-204

Crossref Scopus (48) PubMed Google Scholar

close info

). Macroscopic electrode applications are being revisited, moving beyond neural targets to regenerative contexts such as limb repair (

Eischen-Loges et al., 2018

Eischen-Loges, M. ∙ Oliveira, K.M.C. ∙ Bhavsar, M.B. ...

Pretreating mesenchymal stem cells with electrical stimulation causes sustained long-lasting pro-osteogenic effects

PeerJ. 2018; 6:e4959

Crossref Scopus (19) PubMed Google Scholar

close info

;

Leppik et al., 2018

Leppik, L. ∙ Zhihua, H. ∙ Mobini, S. ...

Combining electrical stimulation and tissue engineering to treat large bone defects in a rat model

Sci. Rep. 2018; 8:6307

Crossref Scopus (19) PubMed Google Scholar

close info

).

(3)

One of the big barriers in the field is the lack of physiomic profiling datasets, measuring bioelectric state in large numbers of cells from diverse tissues. Indeed, quantification of bioelectric state is an essential component to understanding cell identity and function in the single-cell era (

Morris, 2019

100. Morris, S.A. The evolving concept of cell identity in the single cell era Development. 2019; 146 dev169748

Crossref Scopus (17) Google Scholar

close info

). New tools are coming on-line and need to be deployed in morphogenetic contexts, such as nanoelectrode arrays (

Staufer et al., 2019

Staufer, O. ∙ Weber, S. ∙ Bengtson, C.P. ...

Adhesion Stabilized en Masse Intracellular Electrical Recordings from Multicellular Assemblies

Nano Lett. 2019; 19:3244-3255

Crossref Scopus (15) PubMed Google Scholar

close info

), photoacoustic imaging (

Rao et al., 2017

Rao, B. ∙ Zhang, R. ∙ Li, L. ...

Photoacoustic imaging of voltage responses beyond the optical diffusion limit

Sci. Rep. 2017; 7:2560

Crossref Scopus (27) PubMed Google Scholar

close info

), new fluorescent voltage indicators (

Treger et al., 2015

Treger, J.S. ∙ Priest, M.F. ∙ Bezanilla, F.

Single-molecule fluorimetry and gating currents inspire an improved optical voltage indicator

eLife. 2015; 4:e10482

Crossref PubMed Google Scholar

close info

), and even label-free V mem imaging (

Oh et al., 2012

Oh, S. ∙ Fang-Yen, C. ∙ Choi, W. ...

Label-free imaging of membrane potential using membrane electromotility

Biophys. J. 2012; 103:11-18

Full Text Full Text (PDF) Scopus (37) PubMed Google Scholar

close info

).

(4)

Conceptually, a key future area is the origin of endogenous bioelectric patterns, such as the electric face or the planarian head-tail voltage map. It’s clear these can be modified by external influence, like neural patterns shaped by experiential input or drugs, but the default bioelectric prepatterns produced by the genetically specified cellular hardware during embryogenesis are very stable (akin to the instinctual behavioral patterns with which many animals are born as a result of the genetic boundary conditions on brain bioelectric circuits). Computational modeling of symmetry breaking and self-organization in bioelectric states (

Brodsky, 2018

Brodsky, M.

Turing-like patterns can arise from purely bioelectric mechanisms

bioRxiv. 2018; 336461

Google Scholar

close info

;

Pietak and Levin, 2017

Pietak, A. ∙ Levin, M.

Bioelectric gene and reaction networks: computational modelling of genetic, biochemical and bioelectrical dynamics in pattern regulation

J. R. Soc. Interface. 2017; 14:14

Crossref Scopus (30) Google Scholar

close info

) needs to catch up to the huge body of work on Turing-like patterns in the biochemical layer, to understand the conditions under which specific patterns can arise in a field of cells with given ion-channel expression. This will likely play a large role in a better appreciation of physiological sources of stochasticity, such as non-genetic variability. Computational analysis is essential to understand complex features such as memory, bi-stability, oscillation, traveling waves, establishment of stable and moving compartment domain walls, and homeostat controls in bioelectric circuits and their control of gene-expression and morphogenetic outcomes (

Cervera et al., 2019

Cervera, J. ∙ Pai, V.P. ∙ Levin, M. ...

From non-excitable single-cell to multicellular bioelectrical states supported by ion channels and gap junction proteins: Electrical potentials as distributed controllers

Prog. Biophys. Mol. Biol. 2019; 149:39-53

Crossref Scopus (10) PubMed Google Scholar

close info

;

McNamara et al., 2016

McNamara, H.M. ∙ Zhang, H. ∙ Werley, C.A. ...

Optically Controlled Oscillators in an Engineered Bioelectric Tissue

Phys. Rev. X. 2016; 6:031001

Google Scholar

close info

). The computational modeling of bioelectric states in the body now also has the opportunity to benefit from information theory, as occurred for the bioelectrics of the brain, using new advances in causal information methods to analyze and better control cellular signaling and collective behavior—not merely the mechanics—of bioelectric events at different scales (

Moore et al., 2018

Moore, D.G. ∙ Valentini, G. ∙ Walker, S.I. ...

Inform: Efficient Information-Theoretic Analysis of Collective Behaviors

Front. Robot. AI. 2018;

Crossref Scopus (12) PubMed Google Scholar

close info

).

(5)

Synthetic morphology: expanding on recent advances in cell-level synthetic biology, the future of this field involves taking advantage of cells’ plasticity to bioengineer novel body architectures (

Kamm et al., 2018

Kamm, R.D. ∙ Bashir, R. ∙ Arora, N. ...

Perspective: The promise of multi-cellular engineered living systems

APL Bioeng. 2018; 2:040901

Crossref PubMed Google Scholar

close info

). By including bioelectric pattern memory reprogramming in the design of these synthetic living machines, it may be possible to achieve top-down programming of their morphogenesis to complex functional specifications with desired behaviors, using a wide variety of cells to explore regions of morphospace far beyond their normal genomic default anatomy.

## Acknowledgments

I thank Matthew Harris, Emily Bates, Kelly McLaughlin, Min Zhao, Joshua Finkelstein, and many other members of the Bioelectricity community for very helpful discussions (especially as took place at the Developmental Biology symposium on Bioelectricity). I also thank three anonymous reviewers for their comments and suggestions. I apologize to those whose work could not be discussed in detail in this perspective due to length limitations. I gratefully acknowledge the support of the following: Templeton World Charity Foundation Inc. (Bahamas), the Elisabeth Giaque Trust (London), and Barton Family Foundation (Seattle, USA).

M.L. is a co-founder of Morphoceuticals Inc.

## References

Adams, D.S. ∙ Robinson, K.R. ∙ Fukumoto, T. ...

Early, H+-V-ATPase-dependent proton flux is necessary for consistent left-right patterning of non-mammalian vertebrates

Development. 2006; 133:1657-1671

Adams, D.S. ∙ Masi, A. ∙ Levin, M.

H+ pump-dependent changes in membrane voltage are an early mechanism necessary and sufficient to induce Xenopus tail regeneration

Development. 2007; 134:1323-1335

Adams, D.S. ∙ Uzel, S.G. ∙ Akagi, J. ...

Bioelectric signalling via potassium channels: a mechanism for craniofacial dysmorphogenesis in KCNJ2-associated Andersen-Tawil Syndrome

J. Physiol. 2016; 594:3245-3270

4. Ashmore, J. ∙ Olsen, H. ∙ Sørensen, N. ... Wnts control membrane potential in mammalian cancer cells J. Physiol. 2019; 597:5899-5914

Atsuta, Y. ∙ Tomizawa, R.R. ∙ Levin, M. ...

L-type voltage-gated Ca2+ channel CaV1.2 regulates chondrogenesis during limb development

Proc. Natl. Acad. Sci. USA. 2019; 116:21592-21601

Bartel, K. ∙ Winzi, M. ∙ Ulrich, M. ...

V-ATPase inhibition increases cancer cell stiffness and blocks membrane related Ras signaling - a new option for HCC therapy

Oncotarget. 2017; 8:9476-9487

Bates, E.A.

A potential molecular target for morphological defects of fetal alcohol syndrome: Kir2.1

Curr. Opin. Genet. Dev. 2013; 23:324-329

8. Bates, E. Ion channels in development and cancer Annu. Rev. Cell Dev. Biol. 2015; 31:231-247

Beane, W.S. ∙ Morokuma, J. ∙ Adams, D.S. ...

A chemical genetics approach reveals H,K-ATPase-mediated membrane voltage is required for planarian head regeneration

Chem. Biol. 2011; 18:77-89

Beane, W.S. ∙ Morokuma, J. ∙ Lemire, J.M. ...

Bioelectric signaling regulates head and organ size during planarian regeneration

Development. 2013; 140:313-322

Becchetti, A. ∙ Crescioli, S. ∙ Zanieri, F. ...

The conformational state of hERG1 channels determines integrin association, downstream signaling, and cancer progression

Sci. Signal. 2017; 10:eaaf3236

Beisson, J. ∙ Sonneborn, T.M.

Cytoplasmic Inheritance of the Organization of the Cell Cortex in Paramecium Aurelia

Proc. Natl. Acad. Sci. USA. 1965; 53:275-282

Belgacem, Y.H. ∙ Borodinsky, L.N.

Inversion of Sonic hedgehog action on its canonical pathway by electrical activity

Proc. Natl. Acad. Sci. USA. 2015; 112:4140-4145

Belus, M.T. ∙ Rogers, M.A. ∙ Elzubeir, A. ...

Kir2.1 is important for efficient BMP signaling in mammalian face development

Dev. Biol. 2018; 444(Suppl 1):S297-S307

15. Bessonov, N. ∙ Levin, M. ∙ Morozova, N. ... On a model of pattern regeneration based on cell memory PLoS ONE. 2015; 10:e0118091

Bi, D. ∙ Toyama, K. ∙ Lemaître, V. ...

The intermediate conductance calcium-activated potassium channel KCa3.1 regulates vascular smooth muscle cell proliferation via controlling calcium-dependent signaling

J. Biol. Chem. 2013; 288:15843-15853

Full Text Full Text (PDF) Scopus (55) PubMed Google Scholar

17. Birmingham, K. ∙ Gradinaru, V. ∙ Anikeeva, P. ... Bioelectronic medicines: a research roadmap Nat. Rev. Drug Discov. 2014; 13:399-400

Blackiston, D.J. ∙ McLaughlin, K.A. ∙ Levin, M.

Bioelectric controls of cell proliferation: ion channels, membrane voltage and the cell cycle

Cell Cycle. 2009; 8:3527-3536

Borgens, R.B.

What is the role of naturally produced electric current in vertebrate regeneration and healing

Int. Rev. Cytol. 1982; 76:245-298

Borgens, R.B.

Are limb development and limb regeneration both initiated by an integumentary wounding? A hypothesis

Differentiation. 1984; 28:87-93

Borodinsky, L.N. ∙ Belgacem, Y.H.

Crosstalk among electrical activity, trophic factors and morphogenetic proteins in the regulation of neurotransmitter phenotype specification

J. Chem. Neuroanat. 2016; 73:3-8

Briscoe, J. ∙ Kicheva, A.

The physics of development 100years after D’Arcy Thompson’s “On Growth and Form”

Mech. Dev. 2017; 145:26-31

Brodsky, M.

Turing-like patterns can arise from purely bioelectric mechanisms

bioRxiv. 2018; 336461

Busse, S.M. ∙ McMillen, P.T. ∙ Levin, M.

Cross-limb communication during Xenopus hindlimb regenerative response: non-local bioelectric injury signals

Development. 2018; 145

dev164210

Cervera, J. ∙ Alcaraz, A. ∙ Mafe, S.

Bioelectrical Signals and Ion Channels in the Modeling of Multicellular Patterns and Cancer Biophysics

Sci. Rep. 2016; 6:20403

Cervera, J. ∙ Pietak, A. ∙ Levin, M. ...

Bioelectrical coupling in multicellular domains regulated by gap junctions: A conceptual approach

Bioelectrochemistry. 2018; 123:45-61

Cervera, J. ∙ Pai, V.P. ∙ Levin, M. ...

From non-excitable single-cell to multicellular bioelectrical states supported by ion channels and gap junction proteins: Electrical potentials as distributed controllers

Prog. Biophys. Mol. Biol. 2019; 149:39-53

Cervera, J. ∙ Meseguer, S. ∙ Levin, M. ...

Bioelectrical model of head-tail patterning based on cell ion channels and intercellular gap junctions

Bioelectrochemistry. 2020; 132:107410

Chan, J.D. ∙ Zhang, D. ∙ Liu, X. ...

Utilizing the planarian voltage-gated ion channel transcriptome to resolve a role for a Ca 2+ channel in neuromuscular function and regeneration

Biochim. Biophys. Acta Mol. Cell Res. 2017; 1864:1036-1045

30. Chang, F. ∙ Minc, N. Electrochemical control of cell and tissue polarity Annu. Rev. Cell Dev. Biol. 2014; 30:317-336

Chernet, B. ∙ Levin, M.

Endogenous Voltage Potentials and the Microenvironment: Bioelectric Signals that Reveal, Induce and Normalize Cancer

J. Clin. Exp. Oncol. 2013;

Chernet, B.T. ∙ Levin, M.

Transmembrane voltage potential is an essential cellular parameter for the detection and control of tumor development in a Xenopus model

Dis. Model. Mech. 2013; 6:595-607

Chernet, B.T. ∙ Levin, M.

Transmembrane voltage potential of somatic cells controls oncogene-mediated tumorigenesis at long-range

Oncotarget. 2014; 5:3287-3306

Chernet, B.T. ∙ Adams, D.S. ∙ Lobikin, M. ...

Use of genetically encoded, light-gated ion translocators to control tumorigenesis

Oncotarget. 2016; 7:19575-19588

Chimerel, C. ∙ Murray, A.J. ∙ Oldewurtel, E.R. ...

The effect of bacterial signal indole on the electrical properties of lipid membranes

ChemPhysChem. 2013; 14:417-423

36. Chow, R.L. ∙ Altmann, C.R. ∙ Lang, R.A. ... Pax6 induces ectopic eyes in a vertebrate Development. 1999; 126:4213-4222

Churchill, C.D.M. ∙ Winter, P. ∙ Tuszynski, J.A. ...

EDEn-Electroceutical Design Environment: Ion Channel Tissue Expression Database with Small Molecule Modulators

iScience. 2019; 11:42-56

Daane, J.M. ∙ Lanni, J. ∙ Rothenberg, I. ...

Bioelectric-calcineurin signaling module regulates allometric growth and size of the zebrafish fin

Sci. Rep. 2018; 8:10391

39. Dahal, G.R. ∙ Rawson, J. ∙ Gassaway, B. ... An inwardly rectifying K+ channel is required for patterning Development. 2012; 139:3653-3664

Dahal, G.R. ∙ Pradhan, S.J. ∙ Bates, E.A.

Inwardly rectifying potassium channels influence Drosophila wing morphogenesis by regulating Dpp release

Development. 2017; 144:2771-2783

Durant, F. ∙ Morokuma, J. ∙ Fields, C. ...

Long-Term, Stochastic Editing of Regenerative Anatomy via Targeting Endogenous Bioelectric Gradients

Biophys. J. 2017; 112:2231-2243

Durant, F. ∙ Bischof, J. ∙ Fields, C. ...

The Role of Early Bioelectric Signals in the Regeneration of Planarian Anterior/Posterior Polarity

Biophys. J. 2019; 116:948-961

Full Text Full Text (PDF) Scopus (2) PubMed Google Scholar

Eischen-Loges, M. ∙ Oliveira, K.M.C. ∙ Bhavsar, M.B. ...

Pretreating mesenchymal stem cells with electrical stimulation causes sustained long-lasting pro-osteogenic effects

PeerJ. 2018; 6:e4959

Emmons-Bell, M. ∙ Durant, F. ∙ Hammelman, J. ...

Gap Junctional Blockade Stochastically Induces Different Species-Specific Head Anatomies in Genetically Wild-Type Girardia dorotocephala Flatworms

Int. J. Mol. Sci. 2015; 16:27865-27896

Emmons-Bell, M. ∙ Yasutomi, R. ∙ Hariharan, I.K.

Membrane potential regulates Hedgehog signaling and compartment boundary maintenance in the < em > Drosophila < /em > wing disc

bioRxiv. 2020;

2020.2006.2002.128892

Evans, F. ∙ Hernández, J.A. ∙ Chifflet, S.

Signaling pathways in cytoskeletal responses to plasma membrane depolarization in corneal endothelial cells

J. Cell. Physiol. 2020; 235:2947-2962

Fankhauser, G.

Maintenance of normal structure in heteroploid salamander larvae, through compensation of changes in cell size by adjustment of cell number and cell shape

J. Exp. Zool. 1945; 100:445-455

Farinella-Ferruzza, N.

The transformation of a tail into a limb after xenoplastic transformation

Experientia. 1956; 15:304-305

49. Feng, J.F. ∙ Liu, J. ∙ Zhang, L. ... Electrical Guidance of Human Stem Cells in the Rat Brain Stem Cell Reports. 2017; 9:177-189

Ferreira, F. ∙ Luxardi, G. ∙ Reid, B. ...

Early bioelectric activities mediate redox-modulated regeneration

Development. 2016; 143:4582-4594

51. Ferreira, F. ∙ Raghunathan, V. ∙ Luxardi, G. ... Early redox activities modulate Xenopus tail regeneration Nat. Commun. 2018; 9:4296

Fields, C. ∙ Bischof, J. ∙ Levin, M.

Morphological Coordination: A Common Ancestral Function Unifying Neural and Non-Neural Signaling

Physiology (Bethesda). 2020; 35:16-30

Fraire-Zamora, J.J. ∙ Simons, M.

Vacuolar ATPase is required for ERK-dependent wound healing in the Drosophila embryo

Wound Repair Regen. 2018; 26:102-107

Franklin, B.M. ∙ Voss, S.R. ∙ Osborn, J.L.

Ion channel signaling influences cellular proliferation and phagocyte activity during axolotl tail regeneration

Mech. Dev. 2017; 146:42-54

Fukumoto, T. ∙ Kema, I.P. ∙ Levin, M.

Serotonin signaling is a very early step in patterning of the left-right axis in chick and frog embryos

Curr. Biol. 2005; 15:794-803

George, L.F. ∙ Pradhan, S.J. ∙ Mitchell, D. ...

Ion Channel Contributions to Wing Development in Drosophila melanogaster

G3 (Bethesda). 2019; 9:999-1008

Guo, R. ∙ Zhang, S. ∙ Xiao, M. ...

Accelerating bioelectric functional development of neural stem cells by graphene coupling: Implications for neural interfacing with conductive materials

Biomaterials. 2016; 106:193-204

Gupta, S.C. ∙ Sung, B. ∙ Prasad, S. ...

Cancer drug discovery by repurposing: teaching new tricks to old dogs

Trends Pharmacol. Sci. 2013; 34:508-517

Hernández-Díaz, S. ∙ Smith, C.R. ∙ Shen, A. ..., North American AED Pregnancy Registry, North American AED Pregnancy Registry

Comparative safety of antiepileptic drugs during pregnancy

Neurology. 2012; 78:1692-1699

60. Holtfreter, J. Transformation of a Tail into a Limb or Gill-Like Structures J. Exp. Zool. 1955; 129:623-648

Huang, S. ∙ Ernberg, I. ∙ Kauffman, S.

Cancer attractors: a systems view of tumors from a gene network dynamics and developmental perspective

Semin. Cell Dev. Biol. 2009; 20:869-876

Inaba, M. ∙ Yamanaka, H. ∙ Kondo, S.

Pigment pattern formation by contact-dependent depolarization

Science. 2012; 335:677

Inaba, M. ∙ Jiang, T.X. ∙ Liang, Y.C. ...

Instructive role of melanocytes during pigment pattern formation of the avian skin

Proc. Natl. Acad. Sci. USA. 2019; 116:6884-6890

Iovine, M.K. ∙ Higgins, E.P. ∙ Hindes, A. ...

Mutations in connexin43 (GJA1) perturb bone growth in zebrafish fins

Dev. Biol. 2005; 278:208-219

Jaeger, J. ∙ Monk, N.

Bioattractors: dynamical systems theory and the evolution of regulatory processes

J. Physiol. 2014; 592:2267-2281

Justet, C. ∙ Evans, F. ∙ Vasilskis, E. ...

ENaC contribution to epithelial wound healing is independent of the healing mode and of any increased expression in the channel

Cell Tissue Res. 2013; 353:53-64

Kamm, R.D. ∙ Bashir, R. ∙ Arora, N. ...

Perspective: The promise of multi-cellular engineered living systems

APL Bioeng. 2018; 2:040901

Konig, S. ∙ Béguet, A. ∙ Bader, C.R. ...

The calcineurin pathway links hyperpolarization (Kir2.1)-induced Ca2+ signals to human myoblast differentiation and fusion

Development. 2006; 133:3107-3114

Koza, J.R.

Genetic Programming: On the Programming of Computers by Means of Natural Selection

MIT Press, 1992

Kriegman, S. ∙ Blackiston, D. ∙ Levin, M. ...

A scalable pipeline for designing reconfigurable organisms

Proc. Natl. Acad. Sci. USA. 2020; 117:1853-1859

Krüger, J. ∙ Bohrmann, J.

Bioelectric patterning during oogenesis: stage-specific distribution of membrane potentials, intracellular pH and ion-transport mechanisms in Drosophila ovarian follicles

BMC Dev. Biol. 2015; 15:1

Kucerova, R. ∙ Dorà, N. ∙ Mort, R.L. ...

Interaction between hedgehog signalling and PAX6 dosage mediates maintenance and regeneration of the corneal epithelium

Mol. Vis. 2012; 18:139-150

Kujawski, S. ∙ Lin, W. ∙ Kitte, F. ...

Calcineurin regulates coordinated outgrowth of zebrafish regenerating fins

Dev. Cell. 2014; 28:573-587

Lange, C. ∙ Prenninger, S. ∙ Knuckles, P. ...

The H(+) vacuolar ATPase maintains neural stem cells in the developing mouse cortex

Stem Cells Dev. 2011; 20:843-850

Lanni, J.S. ∙ Peal, D. ∙ Ekstrom, L. ...

Integrated K+ channel and K+Cl- cotransporter functions are required for the coordination of size and proportion during development

Dev. Biol. 2019; 456:164-178

Lansu, K. ∙ Gentile, S.

Potassium channel activation inhibits proliferation of breast cancer cells by activating a senescence program

Cell Death Dis. 2013; 4:e652

77. Larkin, J.W. ∙ Zhai, X. ∙ Kikuchi, K. ... Signal Percolation within a Bacterial Community Cell Syst. 2018; 7:137-145

Lautemann, J. ∙ Bohrmann, J.

Relating proton pumps with gap junctions: colocalization of ductin, the channel-forming subunit c of V-ATPase, with subunit a and with innexins 2 and 3 during Drosophila oogenesis

BMC Dev. Biol. 2016; 16:24

Law, R. ∙ Levin, M.

Bioelectric memory: modeling resting potential bistability in amphibian embryos and mammalian cells

Theor. Biol. Med. Model. 2015; 12:22

Leppik, L. ∙ Zhihua, H. ∙ Mobini, S. ...

Combining electrical stimulation and tissue engineering to treat large bone defects in a rat model

Sci. Rep. 2018; 8:6307

Levin, M.

Endogenous bioelectrical networks store non-genetic patterning information during development and regeneration

J. Physiol. 2014; 592:2295-2305

Levin, M. ∙ Thorlin, T. ∙ Robinson, K.R. ...

Asymmetries in H+/K+-ATPase and cell membrane potentials comprise a very early step in left-right patterning

Cell. 2002; 111:77-89

Full Text Full Text (PDF) Scopus (317) PubMed Google Scholar

Levin, M. ∙ Pietak, A.M. ∙ Bischof, J.

Planarian regeneration as a model of anatomical homeostasis: Recent progress in biophysical and computational approaches

Semin. Cell Dev. Biol. 2019; 87:125-144

Li, A. ∙ Cho, J.H. ∙ Reid, B. ...

Calcium oscillations coordinate feather mesenchymal cell movement by SHH dependent modulation of gap junction networks

Nat. Commun. 2018; 9:5377

Li, L. ∙ Yang, S. ∙ Zhang, Y. ...

ATP6V1H regulates the growth and differentiation of bone marrow stromal cells

Biochem. Biophys. Res. Commun. 2018; 502:84-90

Liu, J. ∙ Martinez-Corral, R. ∙ Prindle, A. ...

Coupling between distant biofilms and emergence of nutrient time-sharing

Science. 2017; 356:638-642

Lobo, D. ∙ Solano, M. ∙ Bubenik, G.A. ...

A linear-encoding model explains the variability of the target morphology in regeneration

J. R. Soc. Interface. 2014;

Lobo, D. ∙ Lobikin, M. ∙ Levin, M.

Discovering novel phenotypes with automatically inferred dynamic models: a partial melanocyte conversion in Xenopus

Sci. Rep. 2017; 7:41339

Lou, S. ∙ Adam, Y. ∙ Weinstein, E.N. ...

Genetically Targeted All-Optical Electrophysiology with a Transgenic Cre-Dependent Optopatch Mouse

J. Neurosci. 2016; 36:11059-11073

Matzke, A.J.M. ∙ Lin, W.D. ∙ Matzke, M.

Evidence That Ion-Based Signaling Initiating at the Cell Surface Can Potentially Influence Chromatin Dynamics and Chromatin-Bound Proteins in the Nucleus

Front. Plant Sci. 2019; 10:1267

McLaughlin, K.A. ∙ Levin, M.

Bioelectric signaling in regeneration: Mechanisms of ionic controls of growth and form

Dev. Biol. 2018; 433:177-189

McNamara, H.M. ∙ Zhang, H. ∙ Werley, C.A. ...

Optically Controlled Oscillators in an Engineered Bioelectric Tissue

Phys. Rev. X. 2016; 6:031001

McNamara, H.M. ∙ Dodson, S. ∙ Huang, Y.L. ...

Geometry-Dependent Arrhythmias in Electrically Excitable Tissues

Cell Syst. 2018; 7:359-370.e6

94. McNamara, H.M. ∙ Salegame, R. ∙ Tanoury, Z.A. ... Bioelectrical signaling via domain wall migration bioRxiv. 2019; 570440

95. McNamara, H.M. ∙ Salegame, R. ∙ Tanoury, Z.A. ... Bioelectrical domain walls in homogeneous tissues Nat. Phys. 2020; 16:357-364

Meng, X. ∙ Arocena, M. ∙ Penninger, J. ...

PI3K mediated electrotaxis of embryonic and adult neural progenitor cells in the presence of growth factors

Exp. Neurol. 2011; 227:210-217

Monteiro, J. ∙ Aires, R. ∙ Becker, J.D. ...

V-ATPase proton pumping activity is required for adult zebrafish appendage regeneration

PLoS ONE. 2014; 9:e92594

Moore, D.G. ∙ Valentini, G. ∙ Walker, S.I. ...

Inform: Efficient Information-Theoretic Analysis of Collective Behaviors

Front. Robot. AI. 2018;

Morokuma, J. ∙ Blackiston, D. ∙ Adams, D.S. ...

Modulation of potassium channel function confers a hyperproliferative invasive phenotype on embryonic stem cells

Proc. Natl. Acad. Sci. USA. 2008; 105:16608-16613

100. Morris, S.A. The evolving concept of cell identity in the single cell era Development. 2019; 146 dev169748

Newman, S.A.

Inherency of Form and Function in Animal Development and Evolution

Front. Physiol. 2019; 10:702

Niehrs, C.

On growth and form: a Cartesian coordinate system of Wnt and BMP signaling specifies bilaterian body axes

Development. 2010; 137:845-857

Nishimura, O. ∙ Hosoda, K. ∙ Kawaguchi, E. ...

Unusually Large Number of Mutations in Asexually Reproducing Clonal Planarian Dugesia japonica

PLoS ONE. 2015; 10:e0143525

104. Nuccitelli, R. ∙ Robinson, K. ∙ Jaffe, L. On electrical currents in development BioEssays. 1986; 5:292-294

Nuckels, R.J. ∙ Ng, A. ∙ Darland, T. ...

The vacuolar-ATPase complex regulates retinoblast proliferation and survival, photoreceptor morphogenesis, and pigmentation in the zebrafish eye

Invest. Ophthalmol. Vis. Sci. 2009; 50:893-905

Numaga-Tomita, T. ∙ Shimauchi, T. ∙ Oda, S. ...

TRPC6 regulates phenotypic switching of vascular smooth muscle cells through plasma membrane potential-dependent coupling with PTEN

FASEB J. 2019; 33:9785-9796

O’Leary, T. ∙ Williams, A.H. ∙ Franci, A. ...

Cell types, network homeostasis, and pathological compensation from a biologically plausible ion channel expression model

Neuron. 2014; 82:809-821

Full Text Full Text (PDF) Scopus (150) PubMed Google Scholar

Oh, S. ∙ Fang-Yen, C. ∙ Choi, W. ...

Label-free imaging of membrane potential using membrane electromotility

Biophys. J. 2012; 103:11-18

Full Text Full Text (PDF) Scopus (37) PubMed Google Scholar

Oviedo, N.J. ∙ Morokuma, J. ∙ Walentek, P. ...

Long-range neural and gap junction protein-mediated cues control polarity during planarian regeneration

Dev. Biol. 2010; 339:188-199

Pai, V.P. ∙ Aw, S. ∙ Shomrat, T. ...

Transmembrane voltage potential controls embryonic eye patterning in Xenopus laevis

Development. 2012; 139:313-323

Pai, V.P. ∙ Lemire, J.M. ∙ Chen, Y. ...

Local and long-range endogenous resting potential gradients antagonistically regulate apoptosis and proliferation in the embryonic CNS

Int. J. Dev. Biol. 2015; 59:327-340

Pai, V.P. ∙ Lemire, J.M. ∙ Paré, J.F. ...

Endogenous gradients of resting potential instructively pattern embryonic neural tissue via Notch signaling and regulation of proliferation

J. Neurosci. 2015; 35:4366-4385

Pai, V.P. ∙ Willocq, V. ∙ Pitcairn, E.J. ...

HCN4 ion channel function is required for early events that regulate anatomical left-right patterning in a nodal and lefty asymmetric gene expression-independent manner

Biol. Open. 2017; 6:1445-1457

Pai, V.P. ∙ Pietak, A. ∙ Willocq, V. ...

HCN2 Rescues brain defects by enforcing endogenous voltage pre-patterns

Nat. Commun. 2018; 9:998

Pai, V.P. ∙ Cervera, J. ∙ Mafe, S. ...

HCN2 Channel-Induced Rescue of Brain Teratogenesis via Local and Long-Range Bioelectric Repair

Front. Cell. Neurosci. 2020; 14:136

Palacios-Prado, N. ∙ Bukauskas, F.F.

Heterotypic gap junction channels as voltage-sensitive valves for intercellular signaling

Proc. Natl. Acad. Sci. USA. 2009; 106:14855-14860

Panáková, D. ∙ Werdich, A.A. ∙ Macrae, C.A.

Wnt11 patterns a myocardial electrical gradient through regulation of the L-type Ca(2+) channel

Nature. 2010; 466:874-878

Pathak, M.M. ∙ Nourse, J.L. ∙ Tran, T. ...

Stretch-activated ion channel Piezo1 directs lineage choice in human neural stem cells

Proc. Natl. Acad. Sci. USA. 2014; 111:16148-16153

119. Perathoner, S. ∙ Daane, J.M. ∙ Henrion, U. ... Bioelectric signaling regulates size in zebrafish fins PLoS Genet. 2014; 10:e1004080

Pezzulo, G. ∙ Lapalme, J. ∙ Durant, F. ...

Bistability of somatic pattern memories: stochastic outcomes in bioelectric circuits underlying regeneration

Philos Trans R Soc Lond B Biol Sci. 2021; 376, 20190765

Pezzulo, G. ∙ Levin, M.

Re-membering the body: applications of computational neuroscience to the top-down control of regeneration of limbs and other complex organs

Integr. Biol. 2015; 7:1487-1517

Pezzulo, G. ∙ Levin, M.

Top-down models in biology: explanation and control of complex living systems above the molecular level

J. R. Soc. Interface. 2016; 13

20160555

Pietak, A. ∙ Levin, M.

Exploring Instructive Physiological Signaling with the Bioelectric Tissue Simulation Engine

Front. Bioeng. Biotechnol. 2016; 4:55

Pietak, A. ∙ Levin, M.

Bioelectric gene and reaction networks: computational modelling of genetic, biochemical and bioelectrical dynamics in pattern regulation

J. R. Soc. Interface. 2017; 14:14

Pietak, A. ∙ Levin, M.

Bioelectrical control of positional information in development and regeneration: A review of conceptual and computational advances

Prog. Biophys. Mol. Biol. 2018; 137:52-68

Pinet, K. ∙ Deolankar, M. ∙ Leung, B. ...

Adaptive correction of craniofacial defects in pre-metamorphic Xenopus laevis tadpoles involves thyroid hormone-independent tissue remodeling

Development. 2019; 146

dev175893

Pini, J. ∙ Giuliano, S. ∙ Matonti, J. ...

Osteogenic and Chondrogenic Master Genes Expression Is Dependent on the Kir2.1 Potassium Channel Through the Bone Morphogenetic Protein Pathway

J. Bone Miner. Res. 2018; 33:1826-1841

Pitcairn, E. ∙ Harris, H. ∙ Epiney, J. ...

Coordinating heart morphogenesis: A novel role for hyperpolarization-activated cyclic nucleotide-gated (HCN) channels during cardiogenesis in Xenopus laevis

Commun. Integr. Biol. 2017; 10:e1309488

Rabinowitz, J.S. ∙ Robitaille, A.M. ∙ Wang, Y. ...

Transcriptomic, proteomic, and metabolomic landscape of positional memory in the caudal fin of zebrafish

Proc. Natl. Acad. Sci. USA. 2017; 114:E717-E726

Rao, B. ∙ Zhang, R. ∙ Li, L. ...

Photoacoustic imaging of voltage responses beyond the optical diffusion limit

Sci. Rep. 2017; 7:2560

Rosenberg, P. ∙ Hawkins, A. ∙ Stiber, J. ...

TRPC3 channels confer cellular memory of recent neuromuscular activity

Proc. Natl. Acad. Sci. USA. 2004; 101:9387-9392

Shi, R. ∙ Borgens, R.B.

Three-dimensional gradients of voltage during development of the nervous system as invisible coordinates for the establishment of embryonic pattern

Dev. Dyn. 1995; 202:101-114

Silver, B.B. ∙ Nelson, C.M.

The Bioelectric Code: Reprogramming Cancer and Aging From the Interface of Mechanical and Chemical Microenvironments

Front. Cell Dev. Biol. 2018; 6:21

Silver, B.B. ∙ Wolf, A.E. ∙ Lee, J. ...

Epithelial tissue geometry directs emergence of bioelectric field and pattern of proliferation

Mol. Biol. Cell. 2020; 31:1691-1702

135. Sims, Jr., K. ∙ Eble, D.M. ∙ Iovine, M.K. Connexin43 regulates joint location in zebrafish fins Dev. Biol. 2009; 327:410-418

Srivastava, P. ∙ Kane, A. ∙ Harrison, C. ...

A Meta-Analysis of Bioelectric Data in Cancer, Embryogenesis, and Regeneration

Bioelectricity. 2020;

Staufer, O. ∙ Weber, S. ∙ Bengtson, C.P. ...

Adhesion Stabilized en Masse Intracellular Electrical Recordings from Multicellular Assemblies

Nano Lett. 2019; 19:3244-3255

Stone, J.R.

The spirit of D’arcy Thompson dwells in empirical morphospace

Math. Biosci. 1997; 142:13-30

Sullivan, K.G. ∙ Emmons-Bell, M. ∙ Levin, M.

Physiological inputs regulate species-specific anatomy during embryogenesis and regeneration

Commun. Integr. Biol. 2016; 9:e1192733

Tamirisa, S. ∙ Papagiannouli, F. ∙ Rempel, E. ...

Decoding the Regulatory Logic of the Drosophila Male Stem Cell System

Cell Rep. 2018; 24:3072-3086

141. Tosenberger, A. ∙ Bessonov, N. ∙ Levin, M. ... A conceptual model of morphogenesis and regeneration Acta Biotheor. 2015; 63:283-294

Treger, J.S. ∙ Priest, M.F. ∙ Bezanilla, F.

Single-molecule fluorimetry and gating currents inspire an improved optical voltage indicator

eLife. 2015; 4:e10482

Tseng, A.S. ∙ Beane, W.S. ∙ Lemire, J.M. ...

Induction of vertebrate regeneration by a transient sodium current

J. Neurosci. 2010; 30:13192-13200

Vandenberg, L.N. ∙ Morrie, R.D. ∙ Adams, D.S.

V-ATPase-dependent ectodermal voltage and pH regionalization are required for craniofacial morphogenesis

Dev. Dyn. 2011; 240:1889-1904

Vandenberg, L.N. ∙ Adams, D.S. ∙ Levin, M.

Normalized shape and location of perturbed craniofacial structures in the Xenopus tadpole reveal an innate ability to achieve correct morphology

Dev. Dyn. 2012; 241:863-878

Villanueva, S. ∙ Burgos, J. ∙ López-Cayuqueo, K.I. ...

Cleft Palate, Moderate Lung Developmental Retardation and Early Postnatal Lethality in Mice Deficient in the Kir7.1 Inwardly Rectifying K+ Channel

PLoS ONE. 2015; 10:e0139284

Warren, E.A. ∙ Payne, C.K.

Cellular binding of nanoparticles disrupts the membrane potential

RSC Advances. 2015; 5:13660-13666

Weiss, I. ∙ Bohrmann, J.

Electrochemical patterns during Drosophila oogenesis: ion-transport mechanisms generate stage-specific gradients of pH and membrane potential in the follicle-cell epithelium

BMC Dev. Biol. 2019; 19:12

Weng, J. ∙ Li, D.D. ∙ Jiang, B.G. ...

Temporal changes in the spinal cord transcriptome after peripheral nerve injury

Neural Regen. Res. 2020; 15:1360-1367

150. Wilkinson, T.C. ∙ Gardener, M.J. ∙ Williams, W.A. Discovery of functional antibodies targeting ion channels J. Biomol. Screen. 2015; 20:454-467

Williams, K.B. ∙ Bischof, J. ∙ Lee, F.J. ...

Regulation of axial and head patterning during planarian regeneration by a commensal bacterium

Mech. Dev. 2020; 163:103614

Yang, C.Y. ∙ Bialecka-Fornal, M. ∙ Weatherwax, C. ...

Encoding Membrane-Potential-Based Memory within a Microbial Community

Cell Syst. 2020; 10:417-423

Yellin, F. ∙ Li, Y. ∙ Sreenivasan, V.K.A. ...

Electromechanics and Volume Dynamics in Nonexcitable Tissue Cells

Biophys. J. 2018; 114:2231-2242

Yoon, G. ∙ Oberoi, S. ∙ Tristani-Firouzi, M. ...

Andersen-Tawil syndrome: prospective cohort analysis and expansion of the phenotype

Am. J. Med. Genet. A. 2006; 140:312-321

Zaika, O. ∙ Palygin, O. ∙ Tomilin, V. ...

Insulin and IGF-1 activate Kir4.1/5.1 channels in cortical collecting duct principal cells to control basolateral membrane voltage

Am. J. Physiol. Renal Physiol. 2015; 310:F311-F321

Zhou, Y. ∙ Wong, C.O. ∙ Cho, K.J. ...

SIGNAL TRANSDUCTION. Membrane potential modulates plasma membrane phospholipid dynamics and K-Ras signaling

Science. 2015; 349:873-876

Zoghi, M.

Cardiac memory: do the heart and the brain remember the same?

J. Interv. Card. Electrophysiol. 2004; 11:177-182

## Figures (7) Figure Viewer

## Bibliography

- {{cite key="Pezzulo_and_Levin_2016" text="Pezzulo and Levin, 2016"}}
- {{cite key="Pinet_et_al__2019" text="Pinet et al., 2019"}}
- {{cite key="Vandenberg_et_al__2012" text="Vandenberg et al., 2012"}}
- {{cite key="Farinella_Ferruzza_1956" text="Farinella-Ferruzza, 1956"}}
- {{cite key="Nishimura_et_al__2015" text="Nishimura et al., 2015"}}
- {{cite key="Levin_et_al__2019" text="Levin et al., 2019"}}
- {{cite key="Levin_2014" text="Levin, 2014"}}
- {{cite key="Borgens_1982" text="Borgens, 1982"}}
- {{cite key="Fields_et_al__2020" text="Fields et al., 2020"}}
- {{cite key="Palacios_Prado_and_Bukauskas_2009" text="Palacios-Prado and Bukauskas, 2009"}}
- {{cite key="Pezzulo_and_Levin_2015" text="Pezzulo and Levin, 2015"}}
- {{cite key="Blackiston_et_al__2009" text="Blackiston et al., 2009"}}
- {{cite key="Chang_and_Minc_2014" text="Chang and Minc, 2014"}}
- {{cite key="Feng_et_al__2017" text="Feng et al., 2017"}}
- {{cite key="Bates_2015" text="Bates, 2015"}}
- {{cite key="McLaughlin_and_Levin_2018" text="McLaughlin and Levin, 2018"}}
- {{cite key="Silver_and_Nelson_2018" text="Silver and Nelson, 2018"}}
- {{cite key="Levin_et_al__2002" text="Levin et al., 2002"}}
- {{cite key="Bohrmann_2015" text="Bohrmann, 2015"}}
- {{cite key="Inaba_et_al__2019" text="Inaba et al., 2019"}}
- {{cite key="Lobo_et_al__2017" text="Lobo et al., 2017"}}
- {{cite key="Li_et_al__2018a" text="Li et al., 2018a"}}
- {{cite key="Ferreira_et_al__2016" text="Ferreira et al., 2016"}}
- {{cite key="Ferreira_et_al__2018" text="Ferreira et al., 2018"}}
- {{cite key="Kucerova_et_al__2012" text="Kucerova et al., 2012"}}
- {{cite key="Meng_et_al__2011" text="Meng et al., 2011"}}
- {{cite key="Fukumoto_et_al__2005" text="Fukumoto et al., 2005"}}
- {{cite key="Zhou_et_al__2015" text="Zhou et al., 2015"}}
- {{cite key="Numaga_Tomita_et_al__2019" text="Numaga-Tomita et al., 2019"}}
- {{cite key="Becchetti_et_al__2017" text="Becchetti et al., 2017"}}
- {{cite key="Yellin_et_al__2018" text="Yellin et al., 2018"}}
- {{cite key="Matzke_et_al__2019" text="Matzke et al., 2019"}}
- {{cite key="Borodinsky_and_Belgacem_2016" text="Borodinsky and Belgacem, 2016"}}
- {{cite key="Belgacem_and_Borodinsky_2015" text="Belgacem and Borodinsky, 2015"}}
- {{cite key="Atsuta_et_al__2019" text="Atsuta et al., 2019"}}
- {{cite key="Beane_et_al__2011" text="Beane et al., 2011"}}
- {{cite key="Daane_et_al__2018" text="Daane et al., 2018"}}
- {{cite key="Kujawski_et_al__2014" text="Kujawski et al., 2014"}}
- {{cite key="Konig_et_al__2006" text="Konig et al., 2006"}}
- {{cite key="Pai_et_al__2015b" text="Pai et al., 2015b"}}
- {{cite key="Belus_et_al__2018" text="Belus et al., 2018"}}
- {{cite key="Ashmore_et_al__2019" text="Ashmore et al., 2019"}}
- {{cite key="Pai_et_al__2012" text="Pai et al., 2012"}}
- {{cite key="Bi_et_al__2013" text="Bi et al., 2013"}}
- {{cite key="Adams_et_al__2007" text="Adams et al., 2007"}}
- {{cite key="Justet_et_al__2013" text="Justet et al., 2013"}}
- {{cite key="Cervera_et_al__2018" text="Cervera et al., 2018"}}
- {{cite key="Pietak_and_Levin_2016" text="Pietak and Levin, 2016"}}
- {{cite key="Adams_et_al__2006" text="Adams et al., 2006"}}
- {{cite key="Tamirisa_et_al__2018" text="Tamirisa et al., 2018"}}
- {{cite key="Fraire_Zamora_and_Simons_2018" text="Fraire-Zamora and Simons, 2018"}}
- {{cite key="Weng_et_al__2020" text="Weng et al., 2020"}}
- {{cite key="Bartel_et_al__2017" text="Bartel et al., 2017"}}
- {{cite key="Srivastava_et_al__2020" text="Srivastava et al., 2020"}}
- {{cite key="Dahal_et_al__2012" text="Dahal et al., 2012"}}
- {{cite key="Pini_et_al__2018" text="Pini et al., 2018"}}
- {{cite key="Evans_et_al__2020" text="Evans et al., 2020"}}
- {{cite key="Weiss_and_Bohrmann_2019" text="Weiss and Bohrmann, 2019"}}
- {{cite key="Silver_et_al__2020" text="Silver et al., 2020"}}
- {{cite key="Durant_et_al__2019" text="Durant et al., 2019"}}
- {{cite key="Borgens_1984" text="Borgens, 1984"}}
- {{cite key="Monteiro_et_al__2014" text="Monteiro et al., 2014"}}
- {{cite key="Adams_et_al__2016" text="Adams et al., 2016"}}
- {{cite key="Vandenberg_et_al__2011" text="Vandenberg et al., 2011"}}
- {{cite key="Pai_et_al__2015a" text="Pai et al., 2015a"}}
- {{cite key="Nuckels_et_al__2009" text="Nuckels et al., 2009"}}
- {{cite key="Pitcairn_et_al__2017" text="Pitcairn et al., 2017"}}
- {{cite key="Beane_et_al__2013" text="Beane et al., 2013"}}
- {{cite key="Iovine_et_al__2005" text="Iovine et al., 2005"}}
- {{cite key="Emmons_Bell_et_al__2020" text="Emmons-Bell et al., 2020"}}
- {{cite key="Emmons_Bell_et_al__2015" text="Emmons-Bell et al., 2015"}}
- {{cite key="Pai_et_al__2017" text="Pai et al., 2017"}}
- {{cite key="Chan_et_al__2017" text="Chan et al., 2017"}}
- {{cite key="Franklin_et_al__2017" text="Franklin et al., 2017"}}
- {{cite key="Durant_et_al__2017" text="Durant et al., 2017"}}
- {{cite key="Pai_et_al__2018" text="Pai et al., 2018"}}
- {{cite key="Larkin_et_al__2018" text="Larkin et al., 2018"}}
- {{cite key="Cervera_et_al__2016" text="Cervera et al., 2016"}}
- {{cite key="McNamara_et_al__2016" text="McNamara et al., 2016"}}
- {{cite key="Lou_et_al__2016" text="Lou et al., 2016"}}
- {{cite key="McNamara_et_al__2018" text="McNamara et al., 2018"}}
- {{cite key="McNamara_et_al__2019" text="McNamara et al., 2019"}}
- {{cite key="Pietak_and_Levin_2017" text="Pietak and Levin, 2017"}}
- {{cite key="Brodsky_2018" text="Brodsky, 2018"}}
- {{cite key="Cervera_et_al__2020" text="Cervera et al., 2020"}}
- {{cite key="Law_and_Levin_2015" text="Law and Levin, 2015"}}
- {{cite key="Beisson_and_Sonneborn_1965" text="Beisson and Sonneborn, 1965"}}
- {{cite key="Yang_et_al__2020" text="Yang et al., 2020"}}
- {{cite key="Oviedo_et_al__2010" text="Oviedo et al., 2010"}}
- {{cite key="Rosenberg_et_al__2004" text="Rosenberg et al., 2004"}}
- {{cite key="Lansu_and_Gentile_2013" text="Lansu and Gentile, 2013"}}
- {{cite key="Huang_et_al__2009" text="Huang et al., 2009"}}
- {{cite key="Jaeger_and_Monk_2014" text="Jaeger and Monk, 2014"}}
- {{cite key="Briscoe_and_Kicheva_2017" text="Briscoe and Kicheva, 2017"}}
- {{cite key="Stone_1997" text="Stone, 1997"}}
- {{cite key="Niehrs_2010" text="Niehrs, 2010"}}
- {{cite key="Shi_and_Borgens_1995" text="Shi and Borgens, 1995"}}
- {{cite key="Bessonov_et_al__2015" text="Bessonov et al., 2015"}}
- {{cite key="Tosenberger_et_al__2015" text="Tosenberger et al., 2015"}}
- {{cite key="Chernet_and_Levin_2013b" text="Chernet and Levin, 2013b"}}
- {{cite key="Morokuma_et_al__2008" text="Morokuma et al., 2008"}}
- {{cite key="Chimerel_et_al__2013" text="Chimerel et al., 2013"}}
- {{cite key="Williams_et_al__2020" text="Williams et al., 2020"}}
- {{cite key="Pezzulo_et_al__2021" text="Pezzulo et al., 2021"}}
- {{cite key="Sullivan_et_al__2016" text="Sullivan et al., 2016"}}
- {{cite key="Kamm_et_al__2018" text="Kamm et al., 2018"}}
