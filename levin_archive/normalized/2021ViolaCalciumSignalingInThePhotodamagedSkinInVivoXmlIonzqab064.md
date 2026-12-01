---
title: "Calcium Signaling in the Photodamaged Skin: In Vivo Experiments and Mathematical Modeling"
year: "2021"
doi: "10.1093/function/zqab064"
source_format: "xml"
source_path: "levin_archive/papers/2021ViolaCalciumSignalingInThePhotodamagedSkinInVivo.xml"
quality: "ok"
quality_reasons: ""
---

# Calcium Signaling in the Photodamaged Skin: In Vivo Experiments and Mathematical Modeling

## Abstract

The epidermis forms an essential barrier against a variety of insults. The overall goal of this study was to shed light not only on the effects of accidental epidermal injury, but also on the mechanisms that support laser skin resurfacing with intra-epidermal focal laser-induced photodamage, a widespread medical practice used to treat a range of skin conditions. To this end, we selectively photodamaged a single keratinocyte with intense, focused and pulsed laser radiation, triggering Ca2+ waves in the epidermis of live anesthetized mice with ubiquitous expression of a genetically encoded Ca2+ indicator. Waves expanded radially and rapidly, reaching up to eight orders of bystander cells that remained activated for tens of minutes, without displaying oscillations of the cytosolic free Ca2+ concentration (\documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${[ {{\rm{C}}{{\rm{a}}^{2 + }}} ]_c}$\end{document}). By combining in vivo pharmacological dissection with mathematical modeling, we demonstrate that Ca2+ wave propagation depended primarily on the release of ATP, a prime damage-associated molecular patterns (DAMPs), from the hit cell. Increments of the \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${[ {{\rm{C}}{{\rm{a}}^{2 + }}} ]_c}$\end{document} in bystander cells were chiefly due to Ca2+ release from the endoplasmic reticulum (ER), downstream of ATP binding to P2Y purinoceptors. ATP-dependent ATP release though connexin hemichannels (HCs) affected wave propagation at larger distances, where the extracellular ATP concentration was reduced by the combined effect of passive diffusion and hydrolysis due to the action of ectonucleotidases, whereas pannexin channels had no role. Bifurcation analysis suggests basal keratinocytes have too few P2Y receptors (P2YRs) and/or phospholipase C (PLC) to transduce elevated extracellular ATP levels into inositol trisphosphate (IP3) production rates sufficiently large to sustain \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${[ {{\rm{C}}{{\rm{a}}^{2 + }}} ]_c}$\end{document} oscillations.

## Introduction

The epidermis forms an essential barrier against dehydration and pathogens, as well as light, chemical and mechanical injury.{{cite key="bib1" label="1" text="McGrath et al., 2004"}},{{cite key="bib2" doi="10.1111/j.1749-6632.2009.04363.x" pmid="19686098" label="2" text="Koster, 2009"}} It is a stratified epithelium largely composed of keratinocytes (95%), melanocytes (that donate pigment to the keratinocytes), Langerhans’ cells, which have immunological functions, and Merkel cells, also known as Merkel-Ranvier cells or tactile epithelial cells.{{cite key="bib2" doi="10.1111/j.1749-6632.2009.04363.x" pmid="19686098" label="2" text="Koster, 2009"}} It is well established that epidermis’ continuous renewal is sustained by stem cells contained in the *stratum basale*.{{cite key="bib3" doi="10.1016/s0959-437x(00)00211-2" pmid="11448627" label="3" text="Watt, 2001"}} The differentiating keratinocytes are gradually displaced in the outward direction, from *stratum basale* through *stratum spinosum* to *stratum corneum*, where corneocytes are continually shed from the skin surface.{{cite key="bib1" label="1" text="McGrath et al., 2004"}},{{cite key="bib2" doi="10.1111/j.1749-6632.2009.04363.x" pmid="19686098" label="2" text="Koster, 2009"}} In different epithelia, including the epidermis, damage triggers perturbations of the \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${[ {{\rm{C}}{{\rm{a}}^{2 + }}} ]_c}$\end{document} that spread from cell to cell, known as (intercellular) Ca2+ waves (see e.g. Refs.{{cite key="bib9" doi="10.1126/science.1411526" pmid="1411526" label="9" text="Boitano et al., 1992"}}) and considered a fundamental mechanism for coordinating multicellular responses.{{cite key="bib15" doi="10.1152/physrev.00029.2011" pmid="22811430" label="15" text="Leybaert et al., 2012"}} Ca2+ signaling is at the core of epidermal homeostasis,{{cite key="bib16" doi="10.1046/j.1523-1747.2002.19622.x" pmid="12485427" label="16" text="Elias et al., 2002"}} however, the mechanisms underlying Ca2+ wave propagation and their significance in the damaged epidermis are incompletely understood. A gradient of Ca2+ across the epidermis is key for keratinocyte differentiation and formation of the epidermal permeability barrier,{{cite key="bib16" doi="10.1046/j.1523-1747.2002.19622.x" pmid="12485427" label="16" text="Elias et al., 2002"}} maintenance of which relies on a delicate balance between proliferation and differentiation, two Ca2+-dependent cellular processes.{{cite key="bib2" doi="10.1111/j.1749-6632.2009.04363.x" pmid="19686098" label="2" text="Koster, 2009"}},{{cite key="bib8" doi="10.1016/bs.ctdb.2015.11.033" pmid="26970628" label="8" text="Fuchs et al., 2016"}},{{cite key="bib19" doi="10.1080/15384101.2019.1642066" pmid="31291818" label="19" text="Michaletti, 2019"}} Defects of epidermal Ca2+ homeostasis cause skin pathologies, such as Darier's disease for which *ATP2A2* has been identified as the defective gene, indicating that the sarcoplasmic/endoplasmic reticulum Ca2+ ATPase (SERCA)2 plays a key role.{{cite key="bib20" doi="10.1046/j.1523-1747.2003.12410.x" pmid="12925205" label="20" text="Dhitavat, 2003"}}

ATP, which is present at mM concentration in the cytosol whereas its normal concentration in the extracellular environment is in low nM range, is released by most cells as an extracellular signaling molecule.{{cite key="bib21" pmid="4404211" label="21" text="Burnstock, 1972"}},{{cite key="bib22" doi="10.1016/j.imlet.2018.11.006" pmid="30439478" label="22" text="Giuliani et al., 2019"}} ATP release was detected in cultured human neonatal keratinocytes exposed to air,{{cite key="bib23" doi="10.1371/journal.pone.0056744" pmid="23457608" label="23" text="Barr, 2013"}} as well as from injured mouse epidermal keratinocytes,{{cite key="bib24" doi="10.1038/jid.2013.163" pmid="23552799" label="24" text="Takahashi, 2013"}} normal human epidermal keratinocytes (NHEKs) co-cultured with mouse dorsal root ganglion (DRG) neurons,{{cite key="bib25" doi="10.1042/BJ20031089" pmid="14967069" label="25" text="Koizumi, 2004"}} and HaCaT cells{{cite key="bib26" doi="10.1242/jcs.147314" pmid="25097230" label="26" text="Takada et al., 2014"}} (a spontaneously transformed aneuploid immortal keratinocyte cell line from adult human skin, with high capacity to differentiate and proliferate in vitro{{cite key="bib27" doi="10.1083/jcb.106.3.761" pmid="2450098" label="27" text="Boukamp, 1988"}}). Extracellular ATP can affect the \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${[ {{\rm{C}}{{\rm{a}}^{2 + }}} ]_c}$\end{document} by activating Ca2+-permeable P2XRs{{cite key="bib28" doi="10.1038/nature04886" pmid="16885977" label="28" text="Khakh et al., 2006"}} and/or by promoting Ca2+-release from the endoplasmic reticulum (ER) via G-protein coupled P2YRs{{cite key="bib29" doi="10.1124/pr.58.3.3" pmid="16968944" label="29" text="Abbracchio, 2006"}},{{cite key="bib30" doi="10.1002/wmts.62" pmid="25774333" label="30" text="Erb et al., 2012"}} on the surface of keratinocytes and other epidermal cells types.{{cite key="bib31" doi="10.1038/jid.2011.344" pmid="22158558" label="31" text="Burnstock et al., 2012"}} Therefore, ATP release and purinergic signaling have the potential to interfere with epidermal homeostasis and have been implicated in a host of processes, including pain, inflammation and wound healing.{{cite key="bib31" doi="10.1038/jid.2011.344" pmid="22158558" label="31" text="Burnstock et al., 2012"}}

In this study, we evoked Ca2+ waves by selectively photodamaging a single keratinocyte of the epidermal basal layer of the earlobe skin in live anesthetized mice. Our experimental model is related not only to accidental injury, but also to the medical practice of skin resurfacing/rejuvenation based on intra-epidermal focal laser-induced photodamage that is used to treat numerous conditions such as photodamage and acne scars, hidradenitis suppurativa and posttraumatic scarring from basal cell carcinoma excision.{{cite key="bib32" doi="10.1016/j.jaad.2010.02.058" pmid="21167407" label="32" text="Orringer, 2011"}} As detailed in the following Methods and Results sections, we used intravital multiphoton microscopy to visualize Ca2+ waves in mice expressing GCaMP6s, a sensitive and selective genetically encoded Ca2+ indicator.{{cite key="bib36" doi="10.1038/nature12354" pmid="23868258" label="36" text="Chen, 2013"}} To dissect the molecular components contributing to Ca2+ wave propagation, we performed in vivo pharmacological interference experiments by intradermal microinjection of different drugs. With the insight gained from data analysis, we formulated a mathematical model that accounts for the observed Ca2+ dynamics based on ATP release and diffusion, and activation of P2YRs. The significance of our findings for wound healing and skin therapy is discussed in relation to Ca2+ signaling pathway activation in the epidermis.

## Methods

## Animals

Mice were bred and genotyped at the National Research Council-Institute of Biochemistry and Cell Biology (CNR-IBBC), Infrafrontier/ESFRI-European Mouse Mutant Archive (EMMA), Specific Pathogen-Free (SPF) barrier unit (Monterotondo Scalo, Rome). All the experimental procedures were agreed upon, reviewed and approved by local animals welfare oversight bodies and were performed with the approval and direct supervision of the CNR-IBBC/Infrafrontier—Animal Welfare and Ethical Review Body (AWERB), in accordance with general guidelines regarding animal experimentation, approved by the Italian Ministry of Health, in compliance with the Legislative Decree 26/2014 (ref. Project license 603/2018-PR), transposing the 2010/63/EU Directive on protection of animals used in research). In addition, all animal experimentation was conducted in adherence to the NIH Guide for the Care and Use of Laboratory Animals and recommendations from both ARRIVE and PREPARE guidelines.{{cite key="bib37" doi="10.1016/j.joca.2012.02.010" pmid="22424462" label="37" text="Kilkenny et al., 2012"}},{{cite key="bib38" doi="10.1177/0023677217724823" pmid="28771074" label="38" text="Smith et al., 2018"}} Mice were housed in individually ventilated caging systems (Tecniplast, Gazzada, Italy) at a temperature (T) of 21 ± 2°C, relative humidity (RH) of 55 ± 15% with 50–70 air changes per hour (ACH) and under controlled (12 : 12 hour) light–dark cycles (7 am–7 pm). Mice had ad libitum access to water and a standard rodent diet (Emma 23, Mucedola, Settimo Milanese, Italy).

Adult transgenic mice, both male and female, aged between 5 and 40 weeks and ubiquitously expressing the Ca2+ biosensor GCaMP6s{{cite key="bib36" doi="10.1038/nature12354" pmid="23868258" label="36" text="Chen, 2013"}} were used for in vivo Ca2+ imaging experiments. These mice were generated in the animal facility of the laboratory by crossing the Jackson Laboratory strain #024106 (STOCK-Gt(ROSA)26Sor*tm*96(*CAG*−*GCaMP*6*s*)*Hze*/J) with the European Mouse Mutant Archive (EM) Cre-deleter strain EM:01135 (B6.C-Tg(CMVcre) 1*Cgn/CgnCnrm*). Double mutant mice were identified amplifying tail genomic DNA by means of PCR. The presence of the CAG-GCamp6 insertion in the Rosa26 locus and the wild type allele were detected using the primers:

’-ACG-AGT-CGG-ATC-TCC-CTT-TG-3’, 5'- AAG-GGA-GCT-GCA-GTG-GAG-TA-3'

and

’-CCG-AAA-ATC-TGT-GGG-AAG-TC-3’.

The CRE-deleter transgene was detected using the primer pair

’-CGA-GTG-ATG-AGG-TTC-GCA-AG -3’

and

’-TGA-GTG-AAC-GAA-CCT-GGT-CG -3’.

PCR products were run on 2% agarose gels, visualized with ethidium bromide and photographed. Expected band sizes were 450 bp for the CAG-GCamp6 and 297 bp for the wt allele and 390bp for the Cre transgene.

## Multiphoton microscopy

## System description

We used a custom-made multiphoton system (Figure S1) based on a Bergamo II architecture (Thorlabs Imaging System, Sterling, VI, USA), as previously described.{{cite key="bib12" doi="10.1039/d0lc00427h" pmid="32700707" label="12" text="Mazzarda, 2020"}} The system was equipped with two scanning heads, one with resonant-galvo (RG) mirrors and the other with galvo-galvo (GG) mirrors, and was coupled to a mode-locked titanium-sapphire (Ti:Sa) fs pulsed laser (Chameleon Vision II Laser, Coherent, Inc., Santa Clara, CA, USA) (Figure S2). The RG scanner was used for imaging, whereas the GG scanner was used to focally photodamage a pre-defined spot in the field of view (FOV) by focusing the collimated laser beam onto the sample through a 25× water- immersion objective (XLPLN25XWMP2, NA 1.05, Olympus Corporation, Tokyo, Japan; the same objective was also used for imaging).

Multiphoton excitation of GCamp6s was performed at 920 nm, whereas its emission signal was filtered by a single band-pass filter (Cat. No. FF02-525/40-25, Semrock/IDEX, Rochester, NY, USA) placed in front of a non-descanned GaAsP detector (Cat. No. H7422–50, Hamamatsu Photonics K.K., Shizuoka, Japan). Electro-optical modulators (EOM) and mechanical ultra-fast shutters were used to control both photodamage and imaging light exposure using the ThorImage LS 3.1 software (Thorlabs). Parameters used for photodamage and image acquisition are listed in Table 1. Laser excitation intensity and frame averaging were adjusted to minimize photobleaching and phototoxicity, while achieving enough signal to noise ratio and temporal resolution.

## Intravital multiphoton microscopy and drug delivery

Mice were anesthetized with an intraperitoneal (i.p.) injection of physiological solution containing 90 mg/kg ketamine and 0.5 mg/kg medetomidine. If the experiment duration was longer than 2 hours, half-dose of the anesthesia was reinjected to avoid mouse awaking. Mice were positioned on the stage of the multiphoton microscope equipped with a heated pad kept at 35°C for homeothermic control. Ca2+ signals were recorded from the basal keratinocytes of the mouse pinna (earlobe) skin, fixed under the objective with double-sided tape. For optical coupling, a drop of phosphate buffered saline (PBS) solution was placed between the skin and the 25× water-immersion objective lens. The PBS solution was composed of 10 mM Phosphate (as sodium phosphates), 2.68 mM KCl and 140 mM NaCl.

After positioning the animal under the microscope objective lens, we waited 10 minutes to allow intracellular Ca2+ (mobilized during earlobe manipulation) to return to baseline (as judged by low levels of GCaMP6s fluorescence). For each mouse, control photodamage experiments were repeated *n*  ≥ 3 times with similar results in different positions of the earlobe. Next, to block or enhance a specific pathway, the ear surface was gently cleaned and dried and a 4 µl solution containing a selected drug (Table 2) diluted in PBS was microinjected in the earlobe skin using a 10 µl NANOFIL syringe (World Precision Instruments Inc., Sarasota, FL, USA) equipped with a gauge 33 needle. The microinjected PBS solution also contained 1.78 µM of fluorescent Dextran Texas Red (molecular weight, MW = 70,000 Da; single-photon Excitation/Emission wavelengths = 595/615 nm; two-photon excitation wavelength = 920 nm) to confirm that the drug-containing fluid reached the imaged area. Thereafter, the same photodamage protocol used in the previous control recording was used to acquire image sequences in the presence of the selected drug. A dedicated series of experiments was performed to verify that photodamage-evoked Ca2+ waves were insensitive to the presence of the microinjected fluorescent Dextran Texas Red. Due to its large MW, Dextran diffused slowly through the tight layers of keratinocytes and accumulated mainly in the extracellular spaces below the *stratum basale*. The investigator was not blinded during administration of treatments or result assessment. No samples were excluded from analyses. To minimize animal stress and avoid cross-interaction between different drugs, no more than one drug was injected in the same earlobe.

Images acquired with different PMTs of the multiphoton microscope are shown in Figure S3 together with the corresponding composite images. In general, a given focal plane intercepts furrows and bulges, exposing a multitude of cell populations and structures while performing intravital microscopy in the skin. Cells corresponding to different epidermal layers can be distinguished morphologically: smaller polygonal cells are keratinocytes of the *stratum basale*, while increasingly larger cells correspond to the suprabasal layers. Second-harmonic generation (SHG) images were acquired at 460/50 nm emission wavelength, allowing the imaging of collagen fibers (Figure S3 A, E). GCaMP6s fluorescence (and keratinocytes autofluorescence) contributed to the signal detected in the 525/40 nm emission channel (Figure S3 B, F). Images in Figure S3 C, G were acquired in the 647/70 nm emission channel respectively before and after the microinjection of fluorescent Dextran Texas Red.

## Image processing and data analysis

To establish a relationship between the \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${[ {{\rm{C}}{{\rm{a}}^{2 + }}} ]_c}$\end{document} and GCaMP6s fluorescence emission *F*, we treated GCaMP6s as a Ca2+ buffer (denoted as G) that is present in the cytosol at a concentration [G]. Chelation of Ca2+ by buffer G to form a complex CaG is described by the reaction:
\documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}\begin{eqnarray*} \left[ \rm{C} \rm{a}^{2+} \right]_c + \left[ \rm{G} \right] \begin{array}{c} \rm{k}_{\rm{on}}^{\rm{G}}\\ \rightarrow\\ \leftarrow\\ \rm{k}_{\rm{off}}^{\rm{G}} \end{array} \left[\rm{CaG} \right] \end{eqnarray*}\end{document}and the corresponding kinetic equation:
(E1)\documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}\begin{eqnarray*} \frac{{{\rm{d[CaG]}}}}{{{\rm{dt}}}}{\rm{ = k}}_{{\rm{on}}}^{\rm{G}}{\rm{\ \ }}{\left[ {{\rm{C}}{{\rm{a}}^{2 + }}} \right]_c}\left[ {\rm{G}} \right]{\rm{ - k}}_{{\rm{off}}}^{\rm{G}}\left[ {{\rm{CaG}}} \right], \end{eqnarray*}\end{document}where square brackets are used to indicate concentration, \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}$k_{on}^{\rm{G}} = \ 7.78\ \mu {M^{ - 1}}{s^{ - 1}}$\end{document} is the rate constant for Ca2+ binding to G and \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}$k_{off}^{\rm{G}} = \ 1.12\ {s^{ - 1}}$\end{document} is the rate constant for Ca2+ dissociation.{{cite key="bib36" doi="10.1038/nature12354" pmid="23868258" label="36" text="Chen, 2013"}}

At chemical equilibrium \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${\rm{d\ [CaG]/dt\ }} = \ 0$\end{document}, therefore
(E2)\documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}\begin{eqnarray*} \frac{{{{\left[ {{\rm{C}}{{\rm{a}}^{2 + }}} \right]}_c}{\rm{[G]}}}}{{{\rm{[CaG]}}}}{\rm{ = }}\frac{{{\rm{k}}_{{\rm{off}}}^{\rm{G}}}}{{{\rm{k}}_{{\rm{on}}}^{\rm{G}}}}{\rm{\ \ }} \equiv {\rm{\ k}}_{\rm{D}}^{\rm{G}}{\rm{,}} \end{eqnarray*}\end{document}where \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${\rm{k}}_{\rm{D}}^{\rm{G}}\ $\end{document}is the equilibrium or dissociation constant, thus
(E3)\documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}\begin{eqnarray*} {\left[ {{\rm{C}}{{\rm{a}}^{2 + }}} \right]_c}{\rm{ = k}}_{\rm{D}}^{\rm{G}}{\rm{\ \ }}\frac{{{\rm{[CaG]}}}}{{{\rm{[G]}}}}{\rm{.}} \end{eqnarray*}\end{document}

Assuming that [G] is low enough, *F* can be written as the following linear combination:
(E4)\documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}\begin{eqnarray*} F\ = {S_f}\ \left[ {\rm{G}} \right]\ + \ {S_b}\left[ {{\rm{CaG}}} \right], \end{eqnarray*}\end{document}where the proportionality constant *Sf* and *Sb* lump all factors such as the illumination intensity, the efficiency of fluorescence emission, the molar absorption coefficient, and the length of the absorbing medium traversed by the illuminating beam. If *cT* denotes the total (constant) fluorophore concentration, the mass balance equation is:
(E5)\documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}\begin{eqnarray*} {c_T} = \ \left[ {\rm{G}} \right] + \left[ {{\rm{CaG}}} \right]. \end{eqnarray*}\end{document}

Defining the emission under Ca2+-saturating and Ca2+-free conditions respectively as \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${F_{max}} = {S_b}\ {c_T}$\end{document} and \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${F_{min}} = {S_f}\ {c_T}$\end{document}, the expression for *F* can be re-written as
(E6)\documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}\begin{eqnarray*} F\ = {F_{min}}\ + \left( {{S_b} - {S_f}} \right)\left[ {{\rm{CaG}}} \right]\ = \ {F_{max}} - \left( {{S_b} - {S_f}} \right)\left[ {\rm{G}} \right], \end{eqnarray*}\end{document}yielding
(E7)\documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}\begin{eqnarray*} \frac{{F - {F_{min}}}}{{{F_{max}} - F}} = \frac{{\left[ {{\rm{CaG}}} \right]}}{{\left[ {\rm{G}} \right]}}\ . \end{eqnarray*}\end{document}

Combining equations E3 and E7, we conclude that
(E8)\documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}\begin{eqnarray*} {\left[ {{\rm{C}}{{\rm{a}}^{2 + }}} \right]_c} = {\rm{k}}_{\rm{D}}^{\rm{G}}\ \frac{{F - {F_{min}}\ }}{{{F_{max}} - F}}. \end{eqnarray*}\end{document}

Equation E8 can be used to estimate the change in the \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${[ {{\rm{C}}{{\rm{a}}^{2 + }}} ]_c}$\end{document},
(E9)\documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}\begin{eqnarray*} {\rm{\Delta }}{\left[ {{\rm{C}}{{\rm{a}}^{2 + }}} \right]_c} \equiv {\left[ {{\rm{C}}{{\rm{a}}^{2 + }}} \right]_c} - {\left[ {{\rm{C}}{{\rm{a}}^{2 + }}} \right]_0}, \end{eqnarray*}\end{document}where \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${[ {{\rm{C}}{{\rm{a}}^{2 + }}} ]_0}$\end{document} is the pre-stimulus (baseline) concentration. For changes that fall within the approximately linear region of the input/output relation, we may write:
(E10)\documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}\begin{eqnarray*} {\rm{\Delta }}{\left[ {{\rm{C}}{{\rm{a}}^{2 + }}} \right]_c} \cong \frac{{d{{\left[ {{\rm{C}}{{\rm{a}}^{2 + }}} \right]}_c}}}{{dF}}\left( {F - {F_0}} \right) \cong k\frac{{{\rm{\Delta }}F}}{{{F_0}}}, \end{eqnarray*}\end{document}where \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${F_0}$\end{document} is pre-stimulus fluorescence and
(E11)\documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}\begin{eqnarray*} k\ \equiv {\rm{\ k}}_{\rm{D}}^{\rm{G}}\frac{{{F_0}\left( {{F_{max}} - {F_{min}}} \right)}}{{{{\left( {{F_{max}} - {F_0}} \right)}^2}}}. \end{eqnarray*}\end{document}Thus, if imaging experiments are performed in such a way that photobleaching is negligible, and as long *cT* and the optical path length do not change during the measurement, the pixel-by-pixel ratio
(E12)\documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}\begin{eqnarray*} \frac{{{\rm{\Delta }}F}}{{{F_0}}} \equiv \frac{{F - {F_0}}}{{{F_0}}} \end{eqnarray*}\end{document}is a unique function of the stimulus-induced \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${\rm{\Delta }}{[ {{\rm{C}}{{\rm{a}}^{2 + }}} ]_{\rm{c}}}$\end{document}.{{cite key="bib39" label="39" text="Mammano et al., 2010"}}

On this ground, image processing and data analysis used to relate \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${\rm{\Delta }}{[ {{\rm{C}}{{\rm{a}}^{2 + }}} ]_c}$\end{document} and \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}$\Delta F/{F_0}$\end{document} were carried out using the open source ImageJ software, the MATLAB programming environment (R2015a, The MathWorks, Inc., Natick, MA, USA) and Vimmaging, a custom-made software developed under the MATLAB environment by Catalin D. Ciubotaru and Fabio Mammano. To automatically select cell boundaries in an image obtained by averaging all frames in a calcium wave, we used *roiSelection*, a Matlab graphics user interface (GUI) developed by Catalin D. Ciubotaru.

To eliminate contributions independent of GCaMP6s expression, all image analyses were preceded by background subtraction. To define the background-subtraction procedure, four images of basal layer keratinocytes were recorded from a wild type mouse (not expressing GCaMP6s, Figure S4) under the same conditions used for all other experiments (see Table 1). Histograms of pixel intensity \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}$x$\end{document} were extracted from regions of interest (ROIs) of 76×76 pixels with ImageJ and fitted with a Gaussian distribution
(E13)\documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}\begin{eqnarray*} {G_1} = {A_1} \cdot exp\left[ {\frac{{ - {{\left( {x - {\mu _1}} \right)}^2}}}{{2\sigma _1^2}}} \right]. \end{eqnarray*}\end{document}

The fitting parameters for wild type mouse epidermis were *μ*1 = 440 ± 1 and *σ*1 = 31 ± 4.

Next, we examined basal layer keratinocytes in a cohort of *n* = 15 GCaMP6s-expressing mice. The distribution of baseline pixel intensity values in ROIs composed of 76×76 pixels, averaged over the first 5 frames preceding the photodamage stimulus (that occurred at frame 6), followed a bimodal distribution that was well fitted by the sum of two Gaussians, *G*1 + *G*2, where
(E14)\documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}\begin{eqnarray*} {G_2} = {A_2}\ \cdot exp\left[ {\frac{{ - {{\left( {x - {\mu _2}} \right)}^2}}}{{2\sigma _2^2}}} \right]. \end{eqnarray*}\end{document}

The parameters *μ*1 = 440 ± 2 and *σ*1 = 30 ±1 (mean ± s.e.m.) of *G*1 for the GCaMP6s samples were not significantly different from those of the wild type control (p = 0.98 for *μ*1; p = 0.5 for *σ*1; t-test). In contrast, the parameters *μ*2 = 697 ± 9 and *σ*2 = 206 ± 5 (mean ± s.e.m.) of *G*2 differed significantly from those of the wild type control (*P* = 2×10–10 for *μ*1; *P* = 2×10–12 for *σ*1; t-test). Therefore, we attributed the pixel intensity distributions corresponding to *G*1 to the sum of instrument noise/offset plus keratinocyte autofluorescence, and the distributions corresponding to *G*2 to GCaMP6s pre-stimulus (baseline) fluorescence. Based on this analysis, the intersection between the two fitting curves (Figure S5, vertical dash-dotted lines), was selected as the threshold value to be subtracted from each image of the corresponding sequence. All pixel values below threshold were set to 1, thus eliminating autofluorescence and the instrumental offset. Thereafter, Ca2+ signals evoked by photodamage were quantified as the time-dependent background-subtracted pixel-by-pixel relative changes in fluorescence, \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${\rm{\Delta F\ (t)/}}{{\rm{F}}_{\rm{0}}}$\end{document}, where *F*0 is the pre-stimulus fluorescence obtained by averaging over the first 5 (pre-stimulus) frames.

## Statistical analysis

Mean values are quoted ± standard error of the mean (s.e.m.). Comparisons of means for non-Gaussian sample distributions were made using the Wilcoxon Rank sum test (as implemented in the Matlab function *ranksum*). For samples that had Gaussian distribution, the two-sample t-test (as implemented in the Matlab function *ttest2*) was adopted; *P* = *P*-value < 0.05 was assumed as statistically significant.

## Immunofluorescence

Adult mice were euthanized by cervical dislocation. Hair was gently removed from earlobe skin by applying hair removal cream for 3 min. Thereafter the cream was removed with cotton buds and the skin surface was rinsed with PBS. Earlobes were then excised and immersed in PBS.

For whole mount preparations, skin (dermis and epidermis) was mechanically detached from the underlining cartilage and transferred in a Petri dish containing ice-cold PBS. Dermal fat was gently peeled off with a scalpel. The skin sample was then divided in about 3 × 3 mm2 portions, immersed in ice-cold PFA (4%) and shaken gently for 1 hour at 4°C.

For slice preparations, ∼1 mm-thick slices were obtained from the earlobe sample by free-hand cutting with a scalpel. Slices were then immersed in ice-cold PFA (4%) and shaken gently for 1 hour at 4°C.

After fixation as described above, whole mount and slice preparations were washed 3 times for 5 min in 1 mL of PBS and incubated for 30 min at room temperature in blocking buffer [PBS complemented with 10% heat-inactivated fetal bovine serum (FBS, 10% v/v, Cat. No. 10270-106, Thermo Fisher Scientific) and 0.2% Tryton X-100 (TX-100, #X100, Sigma)]. Samples were then incubated overnight in a humidified chamber at 4°C with primary anti-P2Y1R or anti-P2Y2R antibodies (#APR-009 and #APR-010, respectively, Polyclonal, knock out-validated, Alomone Labs, Jerusalem, Israel) diluted 1:100 in blocking buffer. The next day, samples were washed 3 times for 15 min at room temperature with washing buffer (2% FBS diluted in PBS with 0.2% TX-100) and incubated with cross-adsorbed Alexa Fluor 488 secondary antibody (1:500, #A-11008, Thermo Fisher Scientific) for 1 h at room temperature. Then, samples were washed 3 times for 15 minutes in washing buffer at room temperature and stained with DAPI (5 µM in washing buffer for 5 min). Samples were finally mounted in a liquid anti-fade medium (Mowiol 4–88) between a microscope slide and a coverslip. After 2 hours, coverslips were sealed with nail polish.

Fluorescence images acquisition was performed with a confocal TCS SP5 microscope (Leica) equipped with a 63× oil immersion objective (HC PL Apo, UV optimized, NA 1.4, Leica). DAPI, Alexa 488 and autofluorescence signal were excited with 405 nm, with 488 nm and with 543 nm laser light, respectively. DAPI fluorescence was collected between 415 nm and 480 nm; Alexa Fluor 488 fluorescence was collected between 500 nm and 540 nm; skin autofluorescence was collected between 625 nm and 700 nm. Images were acquired by averaging each line 32 times in a line-by-line sequential protocol (total pixel dwell time about 2.5 ms; pixel size, 120 nm).

## Mathematical model

The model we developed is based on radial ATP diffusion from the damaged cell, signaling via P2YRs, PLC and IP3Rs, and the following geometrical arrangement. The photodamaged cell was modeled as a cylinder with radius 5 µm, height 10 µm and center at *r* = 0 µm. The upper surface of the cell hit by laser radiation was assumed to burst open at time *t* = 0 seconds, so that its cytosolic ATP content diffused first in the space just above the cell, then radially in the thin (20 nm) clefts between the tightly packed sheets of epidermal keratinocytes.{{cite key="bib40" doi="10.1111/1523-1747.ep12512480" pmid="778296" label="40" text="Wolff et al., 1976"}} We assumed 2-dimensional radial symmetry and discretized the inter-sheet space into 20 rings of radial length \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}$a$\end{document} = 10 µm, corresponding to the cellular diameter. ATP in each ring stimulated IP3 production (via P2YRs and PLC) in the adjacent cells above and below the ring, and – vice versa – these cells were allowed to release ATP via connexin HCs into the inter-sheet clefts. The equations for ATP dynamics are{{cite key="bib41" label="41" text="Crank, 1975"}}
 (M1)\documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}\begin{eqnarray*} \frac{{d{A_c}}}{{dt}} &=& - \frac{D}{{ah}}\left( {{A_c} - {A_0}} \right),\\ \frac{{d{A_0}}}{{dt}} &=& \frac{D}{{{h^2}}}\left( {{A_c} - {A_0}} \right) + \frac{{4D}}{{{d^2}}}\left( {{A_1} - {A_0}} \right) - k{A_0},\\ \frac{{d{A_j}}}{{dt}} &=& \frac{D}{{2j{a^2}}}\left( {\left( {2j + 1} \right){A_{j + 1}} - 4j{A_j} + \left( {2j - 1} \right){A_{j - 1}}} \right) - k{A_j} + {J_{HC,j}},\\ \end{eqnarray*}\end{document}where *Ac* is the ATP concentration in the photodamaged cell, *A*0 is the ATP concentration in the disk above the damaged cell, and *Aj* is the ATP level in ring number *j* of the inter-sheet space, *D* is the effective diffusion constant of ATP, *h* = 0.02 µm is the height of the space between cellular sheets,{{cite key="bib40" doi="10.1111/1523-1747.ep12512480" pmid="778296" label="40" text="Wolff et al., 1976"}}  *k* is the degradation rate of ATP, and *JHC,j* is the flux of ATP via HCs, which is assumed to be a steep Hill-function of the intracellular calcium concentration (*Ca*) in cell *j*,{{cite key="bib42" doi="10.1038/sj.emboj.7600908" pmid="16341088" label="42" text="De Vuyst, 2006"}}
 (M2)\documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}\begin{eqnarray*} {J_{HC,j}} = \frac{{{V_{HC{\rm{\ }}}}Ca_j^8}}{{Ca_j^8 + {{\left( {0.3{\rm{\ }}\mu {\rm{M}}} \right)}^8}}}\ . \end{eqnarray*}\end{document}

ATP binding to P2YRs activates PLC, which produces IP3 from PIP2. All isoforms of PLC depend on Ca2+,{{cite key="bib43" doi="10.5483/bmbrep.2008.41.6.415" pmid="18593525" label="43" text="Suh, 2008"}} and in particular PLC-δ, which is expressed in keratinocytes{{cite key="bib44" doi="10.1111/1523-1747.ep12371682" pmid="8228334" label="44" text="Punnonen, 1993"}} and is activated by intracellular Ca2+.{{cite key="bib45" doi="10.1042/bj3270545" pmid="9359428" label="45" text="Allen et al., 1997"}} We therefore introduced a feedback term \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}$\psi $\end{document} from Ca2+ onto the rate of IP3 production. IP3 dynamics in cell *j* was described by the equations
(M3)\documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}\begin{eqnarray*} \frac{{dI{P_{3,j}}}}{{dt}} = \left( {1 + {\psi _j}} \right)\ \frac{{{V_{PLC}}{\rm{\ }}{A_j}}}{{{A_j} + {K_{PLC}}}} - {k_{IP3}}I{P_{3,j}}, \end{eqnarray*}\end{document}
 (M4)\documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}\begin{eqnarray*} \frac{{d{\psi _j}}}{{dt}} = \frac{{{\psi _\infty }\left( {C{a_j}} \right) - {\psi _j}}}{{{\tau _\psi }}}\ , \end{eqnarray*}\end{document}where \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${\psi _\infty }\ ( {Ca} ) = \ \frac{{{\psi _{max}}\ Ca}}{{Ca\ + \ ( {0.3\ \mu {\rm{M}}} )}}$\end{document} and \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${\tau _\psi } = \ 30$\end{document} s.

Finally, we modelled cytosolic Ca2+ dynamics by treating the cell cytoplasm as a *well stirred* closed compartment. Hence, the equation for cytosolic free Ca2+ in cell *j* reads
(M5)\documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}\begin{eqnarray*} \frac{{dC{a_j}}}{{dt}} = {J_{IP3R}}{\rm{\ }} + {J_{leak}} - {J_{SERCA}} - {J_{buff}}, \end{eqnarray*}\end{document}where *JIP3R* is IP3-dependent Ca2+ flux from the ER to cytosol through IP3Rs, which we modelled in accord with the Li-Rinzel model{{cite key="bib48" doi="10.1006/jtbi.1994.1041" pmid="8176949" label="48" text="Li et al., 1994"}} (see below),
(M6)\documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}\begin{eqnarray*} {J_{leak}} = {\rm{\ }}L\left( {C{a_{ER,j}} - C{a_j}} \right) \end{eqnarray*}\end{document}represents IP3-independent Ca2+ flux from the ER to cytosol, and
(M7)\documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}\begin{eqnarray*} {J_{SERCA}} = \frac{{{V_{SERCA}}Ca_j^2}}{{Ca_j^2 + {{\left( {0.2{\rm{\ }}\mu {\rm{M}}} \right)}^2}}}\ \end{eqnarray*}\end{document}represents pumping from the cytosol to the ER by sarco/endo-plasmic reticulum Ca2+-ATPases (SERCA pumps).

The free Ca2+ concentration in the ER is linked to the \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}$C{a_j}$\end{document} by the conservation equation
(M8)\documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}\begin{eqnarray*} \alpha C\ {a_{ER,j}} = {\rm{\ }}C{a_{TOT}} - C{a_j}, \end{eqnarray*}\end{document}where *α* denotes the ratio of ER to cytosol volume and Ca*TOT* stands for total Ca2+ present within the *j*-th cell (part in the cytosol, part in the ER). Further, *Jbuff* is used to model Ca2+ buffering, where, for simplicity, endogenous buffers are assumed to have total concentration twice the concentration of GCaMP6 and to have the same kinetics as GCaMP6. These assumptions lead to
(M9)\documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}\begin{eqnarray*} {J_{buff}} = {\rm{\ }}3{\rm{\ }}{J_{GCaMP6}} = {\rm{\ }}3\left( {k_{on}^G\left( {{G_T} - Ca{G_j}} \right)C{a_j} - k_{off}^GCa{G_j}} \right). \end{eqnarray*}\end{document}

The Li-Rinzel model for IP3 receptors{{cite key="bib48" doi="10.1006/jtbi.1994.1041" pmid="8176949" label="48" text="Li et al., 1994"}} assumes that Ca2+ and IP3 rapidly and independently activate the channels, whereas Ca2+ more slowly inactivates the channels. The Ca2+ flux from ER to cytosol through the IP3Rs in cell *j* was modeled as
(M10)\documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}\begin{eqnarray*} {J_{IP3R}} = {k_{IP3R}}\ {\left( {\frac{{I{P_{3,j}}}}{{I{P_{3,j}} + {K_i}}}} \right)^{3{\rm{\ }}}}{\left( {\frac{{C{a_j}}}{{C{a_j} + {K_a}}}} \right)^3}h_j^3\left( {C{a_{ER,j}} - C{a_j}} \right),\\ \end{eqnarray*}\end{document}where the inactivation variable *h* follows Hodgkin-Huxley-like dynamics,
(M11)\documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}\begin{eqnarray*} \frac{{d{h_j}}}{{dt}} = {\rm{\ }}A\left[ {{K_d} - \left( {C{a_j} + {K_d}} \right)h} \right]. \end{eqnarray*}\end{document}

To relate model and experimental GCaMP6 signals, we used the following equation representing binding/unbinding of cytosolic Ca2+ to GCaMP6s,
(M12)\documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}\begin{eqnarray*} \frac{{d{\rm{\ }}Ca{G_j}}}{{dt}} = {J_{GCaMP6}}{\rm{\ }} = k_{on}^{\rm{G}}\ \left( {{G_T} - Ca{G_j}} \right)C{a_j} - k_{off}^{\rm{G}}{\rm{\ }}Ca{G_j}, \end{eqnarray*}\end{document}normalized the simulated *CaG* traces within the interval [0,1] and compared them to the corresponding normalized experimental traces.

The differential equations listed above were solved by using the stiff ode15s solver in MATLABTM version 2019a (The MathWorks Inc., Natick, MA, USA). Model parameters in Table 3 were chosen to give reasonable fits, both quantitatively and qualitatively, to a series of experiments.

## Results

## Dynamics of Ca2+ waves elicited by focal intradermal photodamage in the earlobe skin of live anesthetized mice

To photodamage a single keratinocyte in the basal epidermal layer of earlobe skin in live anesthetized mice expressing the GCaMP6s Ca2+ indicator, we used the second scanning head of the multiphoton microscope (GG branch of the optical path, see Methods). Ca2+ waves propagated radially from the damaged to the surrounding/bystander epidermal cells (referred to as expansion phase, Figure 1 A). Fluorescence signals persisted for several minutes in keratinocytes invaded by the Ca2+ wave, and slowly returned to basal levels (referred to as waning phase, Figure 1 B). Mean ± s.e.m. of the area *A*(*t*) invaded by the Ca2+ wave are shown for both expansion and waning phases in Figure 1 C, D. *A*(*t*) was computed by counting all pixels in which \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${\rm{\Delta F\ (t)/}}{{\rm{F}}_{\rm{0}}}$\end{document} (see Methods) exceeded an arbitrary threshold, corresponding to 30% of the maximum signal achieved as a result of photodamage in the given image sequence.

The volume of tissue invaded by the Ca2+ wave at the time of maximal expansion (\documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}$V{\rm{\ }} = {\rm{\ }}1.2{\rm{\ }} \pm {\rm{\ }}0.2 \times {10^5}{\rm{\ }}\mu {{\rm{m}}^3}$\end{document}) was visualized by acquiring through-focus image sequences (also known as *z*-stacks) at 2 µm increments along the optical axis (*z*) of the objective lens (Figure 1 E, F). The graph \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}$A( z )$\end{document} of the invaded area vs. depth (Figure 1 G) shows that Ca2+ waves extended up to ∼10 µm above the photodamage plane, and occasionally stimulated cells with the typical morphology of Langerhans cells, reaching the surface of the thin earlobe mouse skin (corneocyte layer). In the opposite, dermal direction, Ca2+ waves reached down to ∼20 µm below the photodamage plane invading the fibroblast-populated collagen matrix. Given the approximate radial symmetry of Ca2+ waves during the expansion phase in the focal plane, the equivalent radius of the invaded area was computed as
(R1)\documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}\begin{eqnarray*} {\rm{R\ (t)\ = \ }}\sqrt {A\left( t \right)/{\rm{\pi }}} \end{eqnarray*}\end{document}(Figure 2 A). The maximal value *R*max = max[\documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${\rm{R\ (t)}}$\end{document}] averaged over the control experiments that gave the largest waves was 67 ± 1 µm (mean ± s.e.m.; *n* = 21 experiments in 6 mice).

To further characterize the expansion phase, we computed whole-cell \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}$\Delta F( t )/{F_0}$\end{document} responses by spatially averaging pixel signals over individual bystander keratinocytes. Data from different keratinocytes in different experiments were grouped and averaged based on the distance *d* of the cell centroid from the photodamage site in the range from 10 ± 3 µm to 80 ± 3 µm (Figure 3 A). Note that this range exceeds the average value of *R*max given above. The discrepancy is due to the 30% threshold criterion used to select pixels that contributed to the estimate of the area *A*(*t*) invaded by the Ca2+ wave. In general \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}$\Delta F( t )/{F_0}$\end{document} responses at 70 ± 3 µm and 80 ± 3 µm remained subthreshold, and therefore did not contribute to *A*(*t*).

From the analysis of \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}$\Delta F( t )/{F_0}$\end{document} traces, we extracted 3 parameters for each order of bystander keratinocytes. The first parameter is the amplitude reached at time *t* = 20 s,
(R2)\documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}\begin{eqnarray*} {\left. {{a_{20s}} \equiv \frac{{\Delta F}}{{{F_0}}}} \right|_{t = 20{\rm{ s}}}}, \end{eqnarray*}\end{document}which decreased slowly with *d*, up to a critical value *d*stop (typically comprised between 70 µm and 80 µm) beyond which wave propagation ceased abruptly and *a20s* approached zero (Figure 3 B).

The second parameter is the Ca2+ load imparted on the cell by the Ca2+ wave, computed as the integral
(R3)\documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}\begin{eqnarray*} I \equiv \int\limits_{{{t_1}}}^{{{t_2}}}{{\frac{{\Delta F(t)}}{{{F_0}}}{\rm{ }}}}dt, \end{eqnarray*}\end{document}where *t*1 = 0 and *t*2 = 20 s. *I* increases if the amplitude of \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}$\Delta F( t )/{F_0}$\end{document} increases and/or the velocity of wave propagation increases (due to the fixed limits of the integration interval). For the same reason, due to the progressively delayed rise of the Ca2+ response, *I* decreases with *d* (Figure 3 C).

The third parameter is the response speed of the cell
(R4)\documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}\begin{eqnarray*} s \equiv \max \left[ {\frac{d}{{dt}}\left( {\frac{{\Delta F(t)}}{{{F_0}}}} \right)} \right], \end{eqnarray*}\end{document}computed as the slope of the trace around the inflection point of its rising phase. Clearly, *s* depends both on the velocity of wave propagation and the kinetics of the signal transduction chain that promotes the \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${[ {{\rm{C}}{{\rm{a}}^{2 + }}} ]_c}$\end{document} increase in the given cell. Altogether, a cohort of 17 control mice were used to generate the data presented in Figures 1-3. The results show that *s* was a monotonically decreasing function of *d* (Figure 3 D).

To explore the mechanisms underlying the propagation of Ca2+ waves, we used different drugs (Table 2) that interfere (more or less specifically) with candidate pathways. A different cohort of 18 mice were used for these *in vivo* pharmacological interference experiments, whose results are summarized graphically in Figure 4 and described in detail hereafter and in the Figures S6-S14.

Initially, a dedicated set of experiments were conducted to ascertain the effects of microinjecting solely vehicle solution (VS = PBS supplemented with Dextran Texas Red, 1.78 μM; see Methods) in the earlobe skin proximal to the photodamage site. Statistical analyses of the results indicate that the parameters used to characterize wave expansion after photodamage were largely unaffected by VS microinjection (Figure S6). Because VS injection had no significant influence on the parameters used to characterize quantitatively the expansion phase of Ca2+ waves, all successive experiments were performed in the following way: (1) a certain number of waves (used as reference) were evoked in *n* ≥ 3 non-overlapping areas of the naïve mouse earlobe epidermis; thereafter, (2) different areas of the same earlobe were microinjected with the drug of interest dissolved in VS and a (3) second set of waves were evoked (in *n* ≥ 3 non-overlapping areas reached by Dextran Texas Red), (4) recorded and (5) compared with the previously acquired reference waves.

Based on co-injected Dextran Texas Red fluorescence, microinjected drugs diffused in an area with a diameter of about 3 mm, wide enough to contain more than 20 non-overlapping fields of view (FOVs). In each non-overlapping FOV, a single photodamage experiment was carried out generating a wave that remained completely confined within the FOV (Figure S15).

## Critical role of ATP release in photodamage-induced Ca2+ waves

ATP in the extracellular milieu may couple to P2 purinoceptors on the cell plasma membrane to develop Ca2+ waves with or without involvement of IP3 diffusion through intercellular gap junction channels (IGJCs).{{cite key="bib15" doi="10.1152/physrev.00029.2011" pmid="22811430" label="15" text="Leybaert et al., 2012"}} To test the hypothesis that photodamage triggered Ca2+ waves by promoting ATP release from the photodamaged keratinocyte, we injected 4 µl of VS containing apyrase (500 U/mL), an enzyme that catalyzes ATP hydrolysis.{{cite key="bib49" doi="10.1006/bbrc.1996.0162" pmid="8579614" label="49" text="Handa et al., 1996"}} The presence of microinjected apyrase in the extracellular milieu correlated with a highly significant reduction of the invaded area \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${\rm{A\ (t)}}$\end{document}, therefore also of the equivalent Ca2+ wave radius \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${\rm{R\ (t)}}$\end{document} (Figure S7 A, A’). From the same experiments, we derived and analyzed \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${\rm{\Delta }}F( t )/{F_0}$\end{document} traces from bystander keratinocytes and confirmed that apyrase severely hampered Ca2+ wave propagation, such that keratinocytes at distances *d* > 20 μm from the photodamage site failed to respond (Figure S7 D, D’). Consequently, all three critical parameters used to characterize these responses (*a20s, I* and *s*) were null at *d* > 20 μm (Figure 4A, Figure S7 E-G, E’-G’).

To determine whether P2 purinoceptors contributed to photodamage-evoked Ca2+ waves, we verified P2YR expression in keratinocytes of basal layer of the earlobe epidermis by immunofluorescence analysis with specific knock-out validated antibodies against P2Y1R and P2Y2R (Figure S16). Next, we microinjected 4 µl of VS containing pyridoxal phosphate-6-azo (benzene-2,4-disulfonic acid) tetrasodium salt hydrate (PPADS, 625 µM), a P2 purinoceptor antagonist.{{cite key="bib31" doi="10.1038/jid.2011.344" pmid="22158558" label="31" text="Burnstock et al., 2012"}},{{cite key="bib50" doi="10.1111/j.1474-8673.1996.tb00049.x" pmid="9131412" label="50" text="Lambrecht, 1996"}} PPADS reduced significantly the area invaded by Ca2+ waves following focal photodamage (Figure S8 A, A’) and slowed down significantly \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${\rm{\Delta }}F( t )/{F_0}$\end{document} responses in all bystander keratinocytes (Figure S8 B-D, B’-D’). The parameters *a20s, I* and *s* were significantly reduced in PPADS compared to controls at *d* > 30 μm, and the arrest distance *d*stop decreased from 80 μm (control) to 50 μm (PPADS) (Figure 4 B, Figure S8 E-G, E’-G’).

Once released in the extracellular space, ATP is rapidly hydrolyzed by cell surface-located ectonucleotidases, in particular by members of the ecto-nucleoside triphosphate diphosphohydrolase family (NTPDase1,2,3, and 8).{{cite key="bib51" doi="10.1007/s11302-006-9003-5" pmid="18404480" label="51" text="Robson et al., 2006"}} Therefore, we predicted that interfering with ectonucleotidase function should influence Ca2+ wave propagation. To test this hypothesis, we injected 4 µl of VS containing ARL 67156 trisodium salt hydrate (shortened as ARL, 400 µM), a widely used NTPDase inhibitor.{{cite key="bib54" doi="10.1038/sj.bjp.0707361" pmid="17603550" label="54" text="Levesque et al., 2007"}} The presence of microinject ARL in the extracellular milieu correlated with a significant increase of the area \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}$A( t )$\end{document} invaded by Ca2+ waves, hence of \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}$R( t )$\end{document} (Figure S9 A, A’). ARL increased also the velocity \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}$v( t )$\end{document} of Ca2+ wave propagation (Figure S9 B, C, B’, C’), confirmed by the significantly reduced lag with which \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${\rm{\Delta }}F( t )/{F_0}$\end{document} traces grew after photodamage in bystander keratinocytes at *d* > 20 μm (Figure S9 D, D’). In addition, ARL increased significantly the parameters *a20s, I* and *s* at *d* > 40 μm (Figure 4C, Figure S9 E-G, E’-G’).

Together, the results in Figures S7-S9 indicate that (ii) extracellular ATP is a key signaling molecule underlying Ca2+ wave propagation in the photodamaged epidermis; (ii) the area \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${\rm{A\ (t)}}$\end{document} invaded by the Ca2+ wave and its velocity of propagation \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${\rm{v\ (t)}}$\end{document} depend on degradation of extracellular ATP by NTPDases expressed by epidermal keratinocytes (which can be partially inhibited by ARL).

## Role of extracellular Ca2+

To determine the role of extracellular Ca2+ in the dynamics of photodamage-evoked Ca2+ waves, we microinjected 4 µl of VS containing 5 mM EGTA, a widely used Ca2+ chelator.{{cite key="bib57" doi="10.1002/9780470110195.ch10" pmid="13369167" label="57" text="Raaflaub, 1956"}} Reduction of the extracellular free Ca2+ concentration ([Ca2+]ex) with EGTA caused a paradoxical enhancement of the invaded area, gauged by the effective radius \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${\rm{R\ (t)}}$\end{document} (Figure S10 A, A’), paralleled by a significant increase of \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${\rm{\Delta }}F( t )/{F_0}$\end{document} bystander responses at all distances within 60 μm from the photodamaged cell (Figure S10 D, D’). The parameters *a20s, I* and *s* were significantly increased in EGTA compared to controls, and the arrest distance *d*stop increased from 70 μm (control) to 80 μm (EGTA) (Figure 4D, Figure S10 E-G, E’-G’).

Because EGTA increased Ca2+ responses, Ca2+ influx through plasma membrane channels (including P2XRs{{cite key="bib28" doi="10.1038/nature04886" pmid="16885977" label="28" text="Khakh et al., 2006"}}) did not to contribute significantly to the observed increments of the \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${[ {{\rm{C}}{{\rm{a}}^{2 + }}} ]_c}$\end{document}. Hence, the latter should be attributed chiefly to signal transduction through P2YRs, via the coupling to G proteins, activation of PLC, leading to the formation of IP3 and release of Ca2+ from intracellular stores.{{cite key="bib29" doi="10.1124/pr.58.3.3" pmid="16968944" label="29" text="Abbracchio, 2006"}},{{cite key="bib58" doi="10.1016/s0923-1811(00)00117-1" pmid="11164706" label="58" text="Lee, 2001"}}

## Role of Ca2+ release from the ER

To corroborate the involvement of Ca2+ release from the ER downstream of P2YRs activation by extracellular ATP, we microinjected 4 µl of VS containing 400 nM of thapsigargin (previously dissolved in DMSO), a potent, cell-permeable, selective and irreversible inhibitor of the sarcoplasmic and endoplasmic reticulum Ca2+-ATPase family (SERCA pumps).{{cite key="bib59" pmid="1832668" label="59" text="Lytton et al., 1991"}} As expected, thapsigargin caused a significant increase in the basal level of GCaMP6s fluorescence, \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${F_0}$\end{document}, from \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}$190 \pm 20$\end{document} gray levels (GLs) in control conditions to \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}$335 \pm 5$\end{document} GLs in thapsigargin (P = 0.01, two-sample t-test) due to uncompensated passive leakage of Ca2+ from the ER. Thapsigargin caused Ca2+ waves to propagate over smaller distances, significantly reducing the equivalent radius \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${\rm{R\ (t)}}$\end{document} of the invaded area (Figure S11 A, A’). Moreover, the increased \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${F_0}$\end{document} values caused an evident reduction of \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${\rm{\Delta }}F( t )/{F_0}$\end{document} bystander responses at any order of distance and consequent significantly reduced *a20s* (Figure S11 D, D’, Figure 4 E(i), Figure S11 E, E’). Also the parameters *I* and *s* were significantly reduced in thapsigargin vs. controls at all distances *d* from the photodamage site (Figure 4 E(ii,iii), Figure S11 F, G, F’, G’).

## Role connexin HCs and pannexin 1 channels

Open connexin HCs mediate the diffusive release of paracrine messengers, most importantly ATP.{{cite key="bib60" doi="10.1152/ajpregu.00489.2007" pmid="18401004" label="60" text="Toma, 2008"}} Also pannexin 1 (Panx1) channels{{cite key="bib65" doi="10.1073/pnas.2233464100" pmid="14597722" label="65" text="Bruzzone et al., 2003"}} are permeable to ATP,{{cite key="bib66" doi="10.1038/s41586-020-2357-y" pmid="32494015" label="66" text="Ruan et al., 2020"}} expressed in the epidermis and important for differentiation of keratinocytes and wound healing.{{cite key="bib67" doi="10.1038/jid.2014.86" pmid="24522432" label="67" text="Penuela, 2014"}} In addition, Panx1 channels can be activated by extracellular ATP acting through purinergic receptors of the P2Y group, as well as by cytoplasmic Ca2+.{{cite key="bib68" doi="10.1016/j.febslet.2005.12.004" pmid="16364313" label="68" text="Locovei et al., 2006"}} Therefore, a positive-feedback loop involving the control by cytoplasmic Ca2+ of Panx1{{cite key="bib68" doi="10.1016/j.febslet.2005.12.004" pmid="16364313" label="68" text="Locovei et al., 2006"}} and/or connexin HCs{{cite key="bib42" doi="10.1038/sj.emboj.7600908" pmid="16341088" label="42" text="De Vuyst, 2006"}},{{cite key="bib69" doi="10.1093/hmg/ddx386" pmid="29077882" label="69" text="Carrer, 2018"}},{{cite key="bib70" doi="10.1016/j.ceca.2009.07.002" pmid="19656565" label="70" text="De Vuyst, 2009"}} may lead to an overall augmented ATP-induced ATP-release{{cite key="bib68" doi="10.1016/j.febslet.2005.12.004" pmid="16364313" label="68" text="Locovei et al., 2006"}},{{cite key="bib71" doi="10.1073/pnas.1616061113" pmid="27807138" label="71" text="Ceriani et al., 2016"}} that would increase both the area invaded by Ca2+ waves and the \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${[ {{\rm{C}}{{\rm{a}}^{2 + }}} ]_c}$\end{document} increments in individual keratinocytes. Testing these hypotheses required further pharmacological interventions, as summarized hereafter.

Carbenoxolone (CBX) is a broad-spectrum inhibitor of connexin-made channel (i.e. HCs and IGJCs){{cite key="bib72" doi="10.5698/1535-7511-12.2.66" pmid="22473546" label="72" text="Connors, 2012"}} that inhibits also Panx1 channels{{cite key="bib65" doi="10.1073/pnas.2233464100" pmid="14597722" label="65" text="Bruzzone et al., 2003"}},{{cite key="bib66" doi="10.1038/s41586-020-2357-y" pmid="32494015" label="66" text="Ruan et al., 2020"}} and IP3-dependent Ca2+ release from the ER.{{cite key="bib73" doi="10.1111/bph.15329" pmid="33269468" label="73" text="Buckley et al., 2020"}} We injected 4 µl of VS containing CBX (400 µM), which reduced significantly both the area \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}$A( t )$\end{document} invaded by Ca2+ waves following focal photodamage (Figure S12 A, A’) and the \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${\rm{\Delta }}F( t )/{F_0}$\end{document} responses in all bystander keratinocytes, except those adjected to the photodamage site (Figure S12 D, D’). The parameters *a20s, I* and *s* were significantly reduced by CBX compared to controls at *d* > 10 μm, and the arrest distance *d*stop decreased by 20 μm with respect to control conditions (Figure 4F, Figure S12 E-G, E’-G’).

To discriminate between Panx1 and connexin-made channels, we microinjected 4 µl of VS containing 4 mM of probenecid, which affects primarily Panx1 channels.{{cite key="bib74" doi="10.1016/j.febslet.2014.02.004" pmid="24548565" label="74" text="Lohman et al., 2014"}} Probenecid modified slightly the time course of the equivalent radius \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}$R( t )$\end{document} without affecting significantly the area invaded by the Ca2+ waves at their maximal expansion (Figure S13 A, A’). In addition, \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${\rm{\Delta }}F( t )/{F_0}$\end{document} signals were largely unaffected, with the exception of bystander keratinocytes located at 40 μm ≤ *d* ≤ 50 μm where responses appeared increased rather than decreased by the drug (Figure S13 D, D’). Only in this range of distances, the parameters *a20s, I* and *s* were significantly larger in probenecid compared to controls, and the arrest distance *d*stop was not affected (Figure 4G, Figure S13 E-G, E’-G’). These experiments lead us to conclude that (i) Panx1 channels were not involved in the Ca2+ signaling triggered by focal photodamage and (ii) the effect of CBX may reflect inhibition of connexin-made channel{{cite key="bib72" doi="10.5698/1535-7511-12.2.66" pmid="22473546" label="72" text="Connors, 2012"}} and/or IP3-dependent Ca2+ release from the ER.{{cite key="bib73" doi="10.1111/bph.15329" pmid="33269468" label="73" text="Buckley et al., 2020"}}

Various expression profiles of connexins through epidermis layers are reported in the literature, the majority of them agreeing in the predominance of Cx43 in the basal layer of the epidermis.{{cite key="bib75" doi="10.3390/biology10010059" pmid="33466954" label="75" text="Garcia-Vega et al., 2021"}} To discriminate between connexin HCs and IGJCs, we microinjected 4 µl of VS containing 200 µM TAT-Gap19, a peptide that selectively inhibits Cx43 HCs.{{cite key="bib87" doi="10.3389/fncel.2014.00306" pmid="25374505" label="87" text="Abudara, 2014"}} TAT-Gap19 did not change significantly the area invaded by Ca2+ waves (Figure S14 A, A’), whereas \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${\rm{\Delta }}F( t )/{F_0}$\end{document} signals in bystander keratinocytes were attenuated at larger distances (60, 70 µm) (Figure S14 D, D’) compared to controls. The parameters *a20s, I* and s were significantly reduced by Tat-Gap19 compared to controls at *d* > 50 μm, but the arrest distance *d*stop was not affected (Figure 4H, Figure S14 E-G, E’-G’).

## Comparison of experimental results with mathematical model

To overcome the limitations of pharmacological dissection, gain further mechanistic insight into these photodamage-evoked Ca2+ waves and determine whether the conclusions drawn from the experimental results can be reproduced coherently, we formulated a mathematical model (see Methods). To solve the system of model differential equations numerically, we assumed radial symmetry and reduced the problem to one dimension (see Methods). Considering the inter-animal variation (Figures S6-S14) the model with the chosen parameters (Table 3) reproduced well the experimental traces averaged over all control experiments (Figure 5A).

In the model, the simulated \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}$\Delta F/{F_0}$\end{document} signal raised rapidly close to the damaged cell, followed by gradually more shallow and delayed responses at greater distances. The maximum model responses were achieved within 1–2 minutes after photodamage, thereafter \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}$\Delta F/{F_0}$\end{document} signals slowly returned towards baseline on a timescale of more than 20 minutes for the cells closest to the damage site (Figure 5B). In other words, the simulations show a propagating wave that halts at approximately 80 µm from the damaged cell (Figure 5A) in agreement with the experiments, and with an equivalent radius (i.e., location of 30% response) as a function of time that mimics the experimental behavior (Figure 5C), in particular making allowance for the variability between different experimental animals (Figure S17). The model wave then slowly dissipated so that the equivalent radius reduced to 10 μm after about 18 min (Figure 5D).

After photodamage, the relatively large amounts of ATP present in the cytosol of the damaged cell diffused into the tight intercellular space. Near the damaged cells, the model ATP concentration reached tens to hundreds of µM (Figure 6A, B), hence the IP3 producing machinery was completely saturated by ATP (the EC50 parameter in the model is *KPLC* = 1.05 µM). As a result of the saturation of IP3 production near the damaged cell, steady-state IP3 levels are very similar at *d* <50 µm (Figure 6C). The long-lived responses with a duration of tens of minutes (Figure 5B) are due to the high ATP concentrations, which decrease only slowly over time due to the modest degradation rate and relatively low effective diffusion constant, *D*. We used *D* = 65 µm2/s, which is substantially lower than the diffusion constant of ATP in solution (350–400 µm2/s).{{cite key="bib88" doi="10.1016/0304-4165(96)00053-0" pmid="8898871" label="88" text="Hubley et al., 1996"}} However, the extracellular space between adjacent cells is about 20 nm,{{cite key="bib40" doi="10.1111/1523-1747.ep12512480" pmid="778296" label="40" text="Wolff et al., 1976"}} i.e., only an order of magnitude larger than an ATP molecule, and is likely a crowded environment, which may slow down diffusion of ATP.{{cite key="bib89" doi="10.1146/annurev.biophys.37.032807.125824" pmid="18573081" label="89" text="Dix et al., 2008"}} Indeed, the intracellular diffusion coefficient of ATP is ∼3.5 times lower than the extracellular value.{{cite key="bib90" doi="10.1152/ajpcell.00313.2008" pmid="18815224" label="90" text="Vendelin et al., 2008"}} Further, ATP is buffered as it binds to e.g. ectonucleotidases, P2YRs and P2XRs on the cell membranes, and it is well-known that fixed buffers can reduce the effective diffusion constant substantially.{{cite key="bib91" label="91" text="Smith et al., 2002"}}

The slowly increasing Ca2+ concentrations seen in the experiments even at very low distances are reproduced by the model because of slow feedback from cytosolic Ca2+ on PLC activity.{{cite key="bib43" doi="10.5483/bmbrep.2008.41.6.415" pmid="18593525" label="43" text="Suh, 2008"}} Note that this behavior cannot be explained by increased ATP levels, for example due to release from HCs, since any further increase in ATP beyond saturation would not lead to a raise in IP3 and downstream \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${[ {{\rm{C}}{{\rm{a}}^{2 + }}} ]_c}$\end{document} levels. Simulating increased ATP degradation, as in the apyrase experiments, reduced the \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}$\Delta F/{F_0}$\end{document} model responses substantially at *d* >10 µm, and response were basically suppressed at *d* >30 µm (Figure 7A). The lack of model Ca2+ responses follows from the greatly reduced ATP levels at all distances (Figure 7B). Consequently, the waves stopped at 20–30 µm from the damaged cell (Figure 7C). In contrast, reducing the rate of ATP consumption to mimic the ARL experiments yielded larger \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}$\Delta F/{F_0}\ $\end{document} model responses, in particular at larger distances (Figure 7D). The increased model ATP levels seen at all distances (Figure 7E) affected the cells at greater distances more, since their IP3 production was far from saturation. Quantifying, the simulation corresponding to the ARL experiments shows a greater equivalent radius than the control simulation, corresponding to waves that terminate at ∼100 µm (Figure 7F). Together, these model results show that the effects of apyrase and ARL can be explained entirely by interference with extracellular ATP degradation, which controls the extent of extracellular ATP levels.

Inhibition of connexin HCs, mimicking the TAT-Gap19 experiments, reduced the model responses at larger distances compared to the control scenario (Figure 8A), in agreement with experiments. Model cells with closed HCs did not release ATP, hence the extracellular ATP levels decreased (Figure 8B) causing a drop in IP3 production and Ca2+ release from the ER. In control conditions, ATP release from HCs was larger close to the damaged cell since the \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${[ {{\rm{C}}{{\rm{a}}^{2 + }}} ]_c}$\end{document}was higher there than further away. However, the extracellular ATP was already saturating even without the contribution from the HCs, so blocking them had virtually no effect on \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${[ {{\rm{C}}{{\rm{a}}^{2 + }}} ]_c}$\end{document}variations at short distances from the photodamaged cell. On the contrary, at larger distances the contribution to extracellular ATP from HCs was relatively important compared to the ATP diffusion from the site of damage. Consequently, inhibiting HCs has a substantial effect on the simulated response. This explains why HCs blockade lowered the extent of wave propagation in the model (Figure 8C). Increasing the maximal rate of IP3 production, *VPLC,* yielded simulated responses that resembled the experimental data with zero extracellular Ca2+ and EGTA. At all distances, importantly also at the shortest distances from the damaged cell, the \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}$\Delta F/{F_0}$\end{document} signals increased (Figure 8D) partly because of the positive feedback from Ca2+ on ATP release from HCs, which increased ATP levels at the larger distances (Figure 8E). Consequently, the wave propagated ∼10 µm further than in control simulations (Figure 8F).

## Discussion

We have shown here that ATP is released from epidermal keratinocytes of live anesthetized mice following intradermal photodamage caused by intense pulsed IR laser radiation. Kumamoto *et al*. obtained results compatible with those reported here using point laser stimulation of keratinocytes in *ex vivo* human epidermis. In particular, they observed different responses in the various layers of the epidermis after stimulating a keratinocyte of the *stratum granulosum*, with higher responses in the basal layer.{{cite key="bib13" doi="10.1016/j.jdermsci.2017.01.002" pmid="28119009" label="13" text="Kumamoto et al., 2017"}}

## Insight provided by in vivo pharmacological dissection experiments

The largest effects were caused by drugs that interfere with degradation of extracellular ATP or P2 purinoceptors, suggesting that Ca2+ waves in the photodamaged epidermis are primarily due to release of ATP from the target cell whose plasma membrane integrity was compromised by laser irradiation. As \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}$\Delta F( t )/{F_0}\ $\end{document}signals in bystander keratinocytes were augmented by exposure to the Ca2+ chelator EGTA in the extracellular medium, the corresponding transient increments of the \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${[ {{\rm{C}}{{\rm{a}}^{2 + }}} ]_c}$\end{document} should be ascribed primarily to Ca2+ release from the ER, downstream of ATP binding to P2Y purinoceptors with Ca2+ entry through plasma membrane channels playing a comparatively negligible role. The effect of thapsigargin supports this conclusion.

PPADS antagonizes P2Y1,{{cite key="bib92" doi="10.2174/1381612023392973" pmid="12369951" label="92" text="Lambrecht, 2002"}} P2Y4,{{cite key="bib93" doi="10.1111/j.1476-5381.1996.tb15457.x" pmid="8762097" label="93" text="Charlton, 1996"}} P2Y6{{cite key="bib94" pmid="9226417" label="94" text="Robaye et al., 1997"}} and P2Y13{{cite key="bib95" doi="10.1124/mol.64.1.104" pmid="12815166" label="95" text="Marteau, 2003"}} receptors (see also ref.{{cite key="bib29" doi="10.1124/pr.58.3.3" pmid="16968944" label="29" text="Abbracchio, 2006"}}). In contrast, P2Y2Rs are PPADS-insensitive.{{cite key="bib29" doi="10.1124/pr.58.3.3" pmid="16968944" label="29" text="Abbracchio, 2006"}},{{cite key="bib93" doi="10.1111/j.1476-5381.1996.tb15457.x" pmid="8762097" label="93" text="Charlton, 1996"}} Published work on P2Y mRNA expression in murine keratinocytes identified P2Y1R, P2Y2R, P2Y4R and P2Y6R subtypes,{{cite key="bib96" doi="10.1111/j.1743-6109.2006.00105.x" pmid="16630104" label="96" text="Braun et al., 2006"}} therefore P2Y2Rs are likely responsible for the incomplete effect of PPADS administration.

The ineffectiveness of probenecid suggests pannexin channels had no role, whereas the limited effect of TAT-Gap19 suggests ATP-dependent ATP release though connexin HCs affected Ca2+ wave propagation only at larger distances, where the concentration of ATP released from the photodamaged cell was reduced by the combined effect of passive diffusion and hydrolysis due to the action of ecto-ATPases. The fact that CBX exerted a stronger inhibitory action compared to TAT-Gap19 may suggest that IGJCs played a more prevalent role than Cx43 HCs in Ca2+ wave propagation. However, CBX has been recently reported to interference also with IP3Rs,{{cite key="bib97" doi="10.1111/bph.15329" pmid="33269468" label="97" text="Buckley et al., 2020"}} which would instead lend further support to a fundamental role played by the P2Y-dependent pathway and IP3-dependent Ca2+ release from intracellular stores.

## Insight provided by the mathematical model

Our mathematical model reproduced the experimental observations by assuming that extracellular ATP diffusion carried the signal from the damaged to bystander cells, where it activated PLC and increased IP3 levels, which in turn triggered Ca2+ release via IP3Rs. Ca2+ feedback onto PLC caused the slowly rising response during the expansion phase of the Ca2+ waves. Close to the damaged cell, ATP concentrations were saturating for the P2YRs/PLC machinery, whereas the wave stopped further away where degradation and dilution of ATP lowered the ATP concentration to levels insufficient to cause substantial Ca2+ release. Changes in the model degradation rate reproduced experiments with apyrase and ARL. ATP release through connexin HCs contributed comparatively more at longer distances, where the flux of ATP from cytosol raised the extracellular ATP levels sufficiently to yield an intracellular Ca2+ response. However, HCs contribution was eclipsed in the proximity of the damage site by the far preponderant contribution from photodamage.

We also propose a plausible explanation for how chelation of extracellular Ca2+ with EGTA might increase PLC activity. In keratinocytes, extracellular Ca2+ partly activates PKC,{{cite key="bib98" pmid="7756173" label="98" text="Denning, 1995"}} thus removal of extracellular Ca2+ may ensue in a reduced PKC activity. Since PKC inhibits PLC,{{cite key="bib44" doi="10.1111/1523-1747.ep12371682" pmid="8228334" label="44" text="Punnonen, 1993"}},{{cite key="bib99" pmid="2211670" label="99" text="Ryu, 1990"}},{{cite key="bib100" doi="10.1074/jbc.M004276200" pmid="10893237" label="100" text="Yue et al., 2000"}} PKC deactivation would remove the brake on the rate of IP3 production. Note that alternative explanations invoking an increase in extracellular ATP levels following chelation of extracellular Ca2+, for example because of a direct effect of low Ca2+ on connexin HCs, are incompatible with the saturating ATP levels near the damaged cell.

In the proposed model, we neglected intercellular Ca2+ and IP3 diffusion via inter-cellular gap junction channels since our experiments suggested that extracellular ATP diffusion is the major route of signal propagation, in contrast to other physiological systems (e.g. Refs{{cite key="bib101" doi="10.1016/S0006-3495(01)75996-6" pmid="11159384" label="101" text="Hofer et al., 2001"}}). Thus, in our model, the waves are propagating with no communication between the bystander cells, except from a near-negligible contribution due to ATP diffusion through hemichannels.

The mechanism for wave block of the simulated abortive waves that we studied here differs from – but also has similarities to – other systems. For example, in gap-junction coupled pancreatic beta-cells, an externally imposed glucose gradient causes abortive, repetitive Ca2+ waves,{{cite key="bib104" doi="10.1073/pnas.0405149101" pmid="15317941" label="104" text="Rocheleau et al., 2004"}},{{cite key="bib105" doi="10.1529/biophysj.108.140863" pmid="18805925" label="105" text="Benninger et al., 2008"}} which have been proposed to stop because of the gradual reduction in excitability of the cells,{{cite key="bib106" doi="10.1007/s10867-008-9069-0" pmid="19669486" label="106" text="Pedersen et al., 2008"}},{{cite key="bib107" label="107" text="Bulai et al., 2019"}} resembling the ATP gradient observed here, although the waves between beta-cells are driven by electrical communication via gap junctions. Heterogeneity in cellular and gap-junction properties in combination with discretization effects may also lead to propagation failure between coupled cells.{{cite key="bib108" label="108" text="Keener, 1987"}} Such heterogeneity was not considered here, and the model waves stop simply when the concentration of diffusing ATP becomes too low to stimulate sufficient IP3 production to increase the intracellular Ca2+ concentration.

The observed near-steady and long-lived \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${[ {{\rm{C}}{{\rm{a}}^{2 + }}} ]_c}$\end{document} elevations were quantitatively different from the \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${[ {{\rm{C}}{{\rm{a}}^{2 + }}} ]_c}$\end{document} oscillations often observed, for example, in the sensory epithelium of the cochlea following photodamage{{cite key="bib11" doi="10.1016/j.cub.2004.03.002" pmid="15043820" label="11" text="Gale et al., 2004"}},{{cite key="bib12" doi="10.1039/d0lc00427h" pmid="32700707" label="12" text="Mazzarda, 2020"}} or IP3 uncaging.{{cite key="bib71" doi="10.1073/pnas.1616061113" pmid="27807138" label="71" text="Ceriani et al., 2016"}},{{cite key="bib112" doi="10.1073/pnas.0800793105" pmid="19047635" label="112" text="Anselmi, 2008"}} Why are such oscillations not seen in the photodamaged skin? Also in this case, the mathematical model provides a possible explanation. The core of the Ca2+ signaling part of the model is the Li-Rinzel model,{{cite key="bib48" doi="10.1006/jtbi.1994.1041" pmid="8176949" label="48" text="Li et al., 1994"}} which is well-known to sustain oscillations, but only for a range of IP3 concentrations. We therefore investigated how the single-cell model depends on the IP3 production rate *VPLC* (assuming that ATP levels were saturating). The bifurcation diagram in Figure 9 shows that the model has a single stable equilibrium at low *VPLC* values, which becomes unstable due to a subcritical Hopf bifurcation at *VPLC* = 2.02. The equilibrium becomes stable again for values above *VPLC* = 2.44, where another subcritical Hopf bifurcation occurs. The unstable limit cycles born in the Hopf bifurcations become stable at saddle-node of limit cycles bifurcations, thus the model generates stable oscillations for values of *VPLC* between 2.0 and 2.45 (approximately). Hence, the default value of *VPLC* = 1.85, which we used to reproduce the experiments, is too low to sustain oscillations. Biologically, this explanation corresponds to the hypothesis that keratinocytes have too few P2YRs and/or amounts of PLC to transduce the high ATP levels into sufficiently high rates of IP3 production to cause \documentclass[12pt]{minimal}
\usepackage{amsmath}
\usepackage{wasysym}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{amsbsy}
\usepackage{upgreek}
\usepackage{mathrsfs}
\setlength{\oddsidemargin}{-69pt}
\begin{document}
}{}${[ {{\rm{C}}{{\rm{a}}^{2 + }}} ]_c}$\end{document} oscillations.

## Significance of the present findings for skin therapy and wound healing

In laser skin resurfacing with intra-epidermal focal laser-induced photodamage, the targeted micro-regions are thought to promote formation of new dermal collagen and elastin during the repair process,{{cite key="bib32" doi="10.1016/j.jaad.2010.02.058" pmid="21167407" label="32" text="Orringer, 2011"}} but the underlying mechanisms were poorly understood before this study. Our results clearly indicate that P2YRs are activated by ATP downstream of photodamage, and P2YRs regulate cell proliferation, differentiation and migration,{{cite key="bib115" doi="10.1254/jjp.78.113" pmid="9829617" label="115" text="Abbracchio et al., 1998"}} besides being involved in wound healing.{{cite key="bib31" doi="10.1038/jid.2011.344" pmid="22158558" label="31" text="Burnstock et al., 2012"}} A prime target of the associated signaling activity is likely to be the extracellular matrix (ECM). In cultured keratinocytes, ATP caused a rapid and strong but transient activation of hyaluronan synthase 2 (*HAS2*) expression (via PKC-, CaMKII-, MAPK- and CREB-dependent pathways) by activating P2Y2Rs.{{cite key="bib118" doi="10.1042/BCJ20180054" pmid="29626161" label="118" text="Rauhala, 2018"}} Hyaluronan, also named hyaluronic acid, is a major component of the ECM, and its synthesis is rapidly upregulated after tissue wounding.{{cite key="bib119" doi="10.1111/j.0022-202X.2005.23697.x" pmid="15854028" label="119" text="Tammi et al., 2005"}} Thus, epidermal insults are associated with extracellular ATP release, as well as hyaluronan synthesis, and the two phenomena are linked.{{cite key="bib118" doi="10.1042/BCJ20180054" pmid="29626161" label="118" text="Rauhala, 2018"}}

In addition, ATP is well known as one of the DAMPs that, once released from injured cells, activate the immune system.{{cite key="bib120" doi="10.2215/CJN.04680514" pmid="25414319" label="120" text="Hato et al., 2015"}} Besides alerting the body about danger and initiate the immune response, DAMPs also promote regeneration processes.{{cite key="bib120" doi="10.2215/CJN.04680514" pmid="25414319" label="120" text="Hato et al., 2015"}} P2YRs are important also in this context, because they regulate many aspects of immune cell function, including phagocytosis and killing of pathogens, antigen presentation, chemotaxis, degranulation, cytokine production, and lymphocyte activation.{{cite key="bib121" doi="10.1016/j.bcp.2021.114419" pmid="33460626" label="121" text="Lovaszi et al., 2021"}} In the epidermis, Langerhans cells, characterized by the expression of Langerin (CD207) and CD1a, are considered to be macrophages that retain the function of dendritic cells, playing a clear role of antigen-presenting cells in skin inflammation, triggering a series of immune responses by migrating from the epidermis to the lymph nodes and presenting antigens to T-regulatory cells.{{cite key="bib122" doi="10.1097/MOH.0000000000000202" pmid="26554892" label="122" text="Collin et al., 2016"}} A Langerhans cell line (XS106) was shown to express mRNA for P2X1, P2X7, P2Y1, P2Y2, P2Y4, and P2Y11 receptors,{{cite key="bib123" doi="10.4049/jimmunol.174.12.7725" pmid="15944274" label="123" text="Granstein, 2005"}} which is consistent with the increase in GCaMP6s fluorescence in Langerhans cells we observed in some of our *in vivo* experiments. Therefore, it would be interesting, in future studies, to trace the movements of the Langerhans cells invested by damage-evoked Ca2+ waves.

In our experimental model, Ca2+ waves reached into the fibroblast-populated collagen matrix, and this event may activate and coordinate the keratinocyte-fibroblast interaction that is key to wound healing and skin remodeling.{{cite key="bib124" doi="10.1038/sj.jid.5700786" pmid="17435785" label="124" text="Werner et al., 2007"}},{{cite key="bib125" doi="10.1152/physrev.00067.2017" pmid="30475656" label="125" text="Rodrigues et al., 2019"}} Indeed, fibroblasts are well known not only for being the major producers of extracellular matrix, but also as a cell type actively involved in synthesis of inflammatory mediators and tissue repair. ATP or UTP increased the levels of ECM-related proteins through the activation of P2Y2Rs in mouse fibroblasts.{{cite key="bib126" doi="10.1111/exd.12440" pmid="24816122" label="126" text="Jin, 2014"}} Therefore, it is tempting to speculate that response coordination after accidental injury or laser treatment occurs via propagation of the ATP-dependent Ca2+ waves we visualized and analyzed in this article.

## Concluding remarks

Numerous other molecular players contribute to epidermal Ca2+ homeostasis, therefore Ca2+ dynamics may involve a variety of other processes we did not take into account, including Ca2+-sensing receptor, transient receptor potential channels, store-operated calcium entry channel Orai1, endoplasmic Ca2+ depletion sensor (stromal interaction molecule 1 [STIM1]), and voltage-gated calcium channels such as L-type calcium channels.{{cite key="bib18" doi="10.5021/ad.2018.30.3.265" pmid="29853739" label="18" text="Lee et al., 2018"}},{{cite key="bib127" doi="10.1684/ejd.2014.2452" pmid="25514792" label="127" text="Elsholz et al., 2014"}} In addition, further experiments are required to better characterize the dynamics of ATP after it is released into the extracellular space and is degraded rapidly to ADP, AMP, and further to adenosine,{{cite key="bib64" doi="10.1371/journal.pone.0057666" pmid="23536768" label="64" text="Ho et al., 2013"}} which (with the exception of AMP) activate specific receptors even in a self-sustaining fashion.{{cite key="bib128" doi="10.1091/mbc.E05-03-0222" pmid="15944221" label="128" text="Pellegatti et al., 2005"}}

## Data and code availability

Data were archived in a repository handled by the University of Padova and can be accessed at: http://researchdata.cab.unipd.it/id/eprint/547.

The model code is available in the repository managed by the University of Padova at http://researchdata.cab.unipd.it/id/eprint/559 and at http://www.dei.unipd.it/∼pedersen.

The roiSelection GUI code is available on GitHub at https://github.com/DonatiViola/ROISELECTION.git.

## Supplementary Material

zqab064_REV2_PHOTODAMAGE_SUPPLEMENTARY_2021_11_23Click here for additional data file.

## Bibliography

- {{cite key="bib1" label="1" text="McGrath et al., 2004"}} McGrath, Eady, Pope (2004). Anatomy and Organization of Human Skin Rook's Textbook of Dermatology
- {{cite key="bib2" doi="10.1111/j.1749-6632.2009.04363.x" pmid="19686098" label="2" text="Koster et al., 2009"}} Koster (2009). Making an epidermis Ann N Y Acad Sci
- {{cite key="bib3" doi="10.1016/s0959-437x(00)00211-2" pmid="11448627" label="3" text="Watt et al., 2001"}} Watt (2001). Stem cell fate and patterning in mammalian epidermis Curr Opin Genet Dev
- {{cite key="bib4" doi="10.1073/pnas.1734203100" pmid="12913119" label="4" text="Alonso et al., 2003"}} Alonso, Fuchs (2003). Stem cells of the skin epithelium Proc Natl Acad Sci
- {{cite key="bib5" doi="10.1016/j.cell.2004.08.012" pmid="15339667" label="5" text="Blanpain et al., 2004"}} Blanpain, Lowry, Geoghegan et al. (2004). Self-renewal, multipotency, and the existence of two cell populations within an epithelial stem cell niche Cell
- {{cite key="bib6" doi="10.1016/j.cell.2006.06.048" pmid="16901790" label="6" text="Horsley et al., 2006"}} Horsley (2006). Blimp1 defines a progenitor population that governs cellular input to the sebaceous gland Cell
- {{cite key="bib7" doi="10.1038/nrm2636" pmid="19209183" label="7" text="Blanpain et al., 2009"}} Blanpain, Fuchs (2009). Epidermal homeostasis: a balancing act of stem cells in the skin. Nature reviews Molecular cell biology
- {{cite key="bib8" doi="10.1016/bs.ctdb.2015.11.033" pmid="26970628" label="8" text="Fuchs et al., 2016"}} Fuchs, Wassarman (2016).  Current Topics in Developmental Biology
- {{cite key="bib9" doi="10.1126/science.1411526" pmid="1411526" label="9" text="Boitano et al., 1992"}} Boitano, Dirksen, Sanderson (1992). Intercellular propagation of calcium waves mediated by inositol trisphosphate Science
- {{cite key="bib10" doi="10.1242/jcs.114.23.4185" pmid="11739651" label="10" text="Klepeis et al., 2001"}} Klepeis, Cornell-Bell, Trinkaus-Randall (2001). Growth factors but not gap junctions play a role in injury-induced Ca2+ waves in epithelial cells J Cell Sci
- {{cite key="bib11" doi="10.1016/j.cub.2004.03.002" pmid="15043820" label="11" text="Gale et al., 2004"}} Gale, Piazza, Ciubotaru et al. (2004). A mechanism for sensing noise damage in the inner ear Curr Biol
- {{cite key="bib12" doi="10.1039/d0lc00427h" pmid="32700707" label="12" text="Mazzarda et al., 2020"}} Mazzarda (2020). Organ-on-chip model shows that ATP release through connexin hemichannels drives spontaneous Ca(2+) signaling in non-sensory cells of the greater epithelial ridge in the developing cochlea Lab Chip
- {{cite key="bib13" doi="10.1016/j.jdermsci.2017.01.002" pmid="28119009" label="13" text="Kumamoto et al., 2017"}} Kumamoto, Goto, Nagayama et al. (2017). Real-time imaging of human epidermal calcium dynamics in response to point laser stimulation J Dermatol Sci
- {{cite key="bib14" doi="10.1091/mbc.E16-10-0695" pmid="28404746" label="14" text="Handly et al., 2017"}} Handly, Wollman (2017). Wound-induced Ca(2+) wave propagates through a simple release and diffusion mechanism Mol Biol Cell
- {{cite key="bib15" doi="10.1152/physrev.00029.2011" pmid="22811430" label="15" text="Leybaert et al., 2012"}} Leybaert, Sanderson (2012). Intercellular Ca2+ waves: mechanisms and function Physiol Rev
- {{cite key="bib16" doi="10.1046/j.1523-1747.2002.19622.x" pmid="12485427" label="16" text="Elias et al., 2002"}} Elias, Ahn, Brown et al. (2002). Origin of the epidermal calcium gradient: regulation by barrier status and role of active vs passive mechanisms J Invest Dermatol
- {{cite key="bib17" doi="10.1046/j.1523-1747.2002.19512.x" pmid="12445203" label="17" text="Elias et al., 2002"}} Elias (2002). Modulations in epidermal calcium regulate the expression of differentiation-specific markers J Invest Dermatol
- {{cite key="bib18" doi="10.5021/ad.2018.30.3.265" pmid="29853739" label="18" text="Lee et al., 2018"}} Lee, Lee (2018). Skin Barrier and Calcium Annals of dermatology
- {{cite key="bib19" doi="10.1080/15384101.2019.1642066" pmid="31291818" label="19" text="Michaletti et al., 2019"}} Michaletti (2019). Multi-omics profiling of calcium-induced human keratinocytes differentiation reveals modulation of unfolded protein response signaling pathways Cell Cycle
- {{cite key="bib20" doi="10.1046/j.1523-1747.2003.12410.x" pmid="12925205" label="20" text="Dhitavat et al., 2003"}} Dhitavat (2003). Mutations in the sarcoplasmic/endoplasmic reticulum Ca2+ ATPase isoform cause Darier's disease J Invest Dermatol
- {{cite key="bib21" pmid="4404211" label="21" text="Burnstock et al., 1972"}} Burnstock (1972). Purinergic nerves Pharmacol Rev
- {{cite key="bib22" doi="10.1016/j.imlet.2018.11.006" pmid="30439478" label="22" text="Giuliani et al., 2019"}} Giuliani, Sarti, Di Virgilio (2019). Extracellular nucleotides and nucleosides as signalling molecules Immunol Lett
- {{cite key="bib23" doi="10.1371/journal.pone.0056744" pmid="23457608" label="23" text="Barr et al., 2013"}} Barr (2013). Air-stimulated ATP release from keratinocytes occurs through connexin hemichannels PLoS One
- {{cite key="bib24" doi="10.1038/jid.2013.163" pmid="23552799" label="24" text="Takahashi et al., 2013"}} Takahashi (2013). In vivo imaging demonstrates ATP release from murine keratinocytes and its involvement in cutaneous inflammation after tape stripping J Invest Dermatol
- {{cite key="bib25" doi="10.1042/BJ20031089" pmid="14967069" label="25" text="Koizumi et al., 2004"}} Koizumi (2004). Ca2+ waves in keratinocytes are transmitted to sensory neurons: the involvement of extracellular ATP and P2Y2 receptor activation Biochem J
- {{cite key="bib26" doi="10.1242/jcs.147314" pmid="25097230" label="26" text="Takada et al., 2014"}} Takada, Furuya, Sokabe (2014). Mechanosensitive ATP release from hemichannels and Ca(2)(+) influx through TRPC6 accelerate wound closure in keratinocytes J Cell Sci
- {{cite key="bib27" doi="10.1083/jcb.106.3.761" pmid="2450098" label="27" text="Boukamp et al., 1988"}} Boukamp (1988). Normal keratinization in a spontaneously immortalized aneuploid human keratinocyte cell line J Cell Biol
- {{cite key="bib28" doi="10.1038/nature04886" pmid="16885977" label="28" text="Khakh et al., 2006"}} Khakh, North (2006). P2X receptors as cell-surface ATP sensors in health and disease Nature
- {{cite key="bib29" doi="10.1124/pr.58.3.3" pmid="16968944" label="29" text="Abbracchio et al., 2006"}} Abbracchio (2006). International Union of Pharmacology LVIII: update on the P2Y G protein-coupled nucleotide receptors: from molecular mechanisms and pathophysiology to therapy Pharmacol Rev
- {{cite key="bib30" doi="10.1002/wmts.62" pmid="25774333" label="30" text="Erb et al., 2012"}} Erb, Weisman (2012). Coupling of P2Y receptors to G proteins and other signaling pathways Wiley Interdisciplinary Reviews: Membrane Transport and Signaling
- {{cite key="bib31" doi="10.1038/jid.2011.344" pmid="22158558" label="31" text="Burnstock et al., 2012"}} Burnstock, Knight, Greig (2012). Purinergic signaling in healthy and diseased skin J Invest Dermatol
- {{cite key="bib32" doi="10.1016/j.jaad.2010.02.058" pmid="21167407" label="32" text="Orringer et al., 2011"}} Orringer (2011). Intraepidermal erbium:YAG laser resurfacing: impact on the dermal matrix J Am Acad Dermatol
- {{cite key="bib33" doi="10.1002/lsm.22540" pmid="27252086" label="33" text="Tanghetti et al., 2016"}} Tanghetti (2016). The histology of skin treated with a picosecond alexandrite laser and a fractional lens array Lasers Surg Med
- {{cite key="bib34" doi="10.1002/lsm.22655" pmid="28333369" label="34" text="Balu et al., 2017"}} Balu (2017). In vivo multiphoton-microscopy of picosecond-laser-induced optical breakdown in human skin Lasers Surg Med
- {{cite key="bib35" doi="10.1002/lsm.23390" pmid="33644902" label="35" text="Connor et al., 2021"}} Connor, Cho, Chung (2021). Wound Healing Profile After 1064- and 532-nm Picosecond Lasers With Microlens Array of In Vivo Human Skin Lasers Surg Med
- {{cite key="bib36" doi="10.1038/nature12354" pmid="23868258" label="36" text="Chen et al., 2013"}} Chen (2013). Ultrasensitive fluorescent proteins for imaging neuronal activity Nature
- {{cite key="bib37" doi="10.1016/j.joca.2012.02.010" pmid="22424462" label="37" text="Kilkenny et al., 2012"}} Kilkenny, Browne, Cuthill et al. (2012). Improving bioscience research reporting: the ARRIVE guidelines for reporting animal research Osteoarthritis Cartilage
- {{cite key="bib38" doi="10.1177/0023677217724823" pmid="28771074" label="38" text="Smith et al., 2018"}} Smith, Clutton, Lilley et al. (2018). PREPARE: guidelines for planning animal research and testing Lab Anim
- {{cite key="bib39" label="39" text="Mammano et al., 2010"}} Mammano, Bortolozzi (2010).  Calcium Measurement Methods
- {{cite key="bib40" doi="10.1111/1523-1747.ep12512480" pmid="778296" label="40" text="Wolff et al., 1976"}} Wolff, Wolff-Schreiner (1976). Trends in electron microscopy of skin J Invest Dermatol
- {{cite key="bib41" label="41" text="Crank et al., 1975"}} Crank (1975).  The Mathematics of Diffusion. second edn
- {{cite key="bib42" doi="10.1038/sj.emboj.7600908" pmid="16341088" label="42" text="De et al., 2006"}} De Vuyst (2006). Intracellular calcium changes trigger connexin 32 hemichannel opening EMBO J
- {{cite key="bib43" doi="10.5483/bmbrep.2008.41.6.415" pmid="18593525" label="43" text="Suh et al., 2008"}} Suh (2008). Multiple roles of phosphoinositide-specific phospholipase C isozymes BMB reports
- {{cite key="bib44" doi="10.1111/1523-1747.ep12371682" pmid="8228334" label="44" text="Punnonen et al., 1993"}} Punnonen (1993). Keratinocyte differentiation is associated with changes in the expression and regulation of phospholipase C isoenzymes J Invest Dermatol
- {{cite key="bib45" doi="10.1042/bj3270545" pmid="9359428" label="45" text="Allen et al., 1997"}} Allen, Swigart, Cheung et al. (1997). Regulation of inositol lipid-specific phospholipase cdelta by changes in Ca2+ ion concentrations Biochem J
- {{cite key="bib46" doi="10.1074/jbc.274.37.26127" pmid="10473563" label="46" text="Kim et al., 1999"}} Kim (1999). Phospholipase C-delta1 is activated by capacitative calcium entry that follows phospholipase C-beta activation upon bradykinin stimulation J Biol Chem
- {{cite key="bib47" doi="10.1242/jcs.02577" pmid="16159958" label="47" text="Thore et al., 2005"}} Thore, Dyachok, Gylfe et al. (2005). Feedback activation of phospholipase C via intracellular mobilization and store-operated influx of Ca2+ in insulin-secreting beta-cells J Cell Sci
- {{cite key="bib48" doi="10.1006/jtbi.1994.1041" pmid="8176949" label="48" text="Li et al., 1994"}} Li, Rinzel (1994). Equations for InsP3 receptor-mediated [Ca2+]i oscillations derived from a detailed kinetic model: a Hodgkin-Huxley like formalism J Theor Biol
- {{cite key="bib49" doi="10.1006/bbrc.1996.0162" pmid="8579614" label="49" text="Handa et al., 1996"}} Handa, Guidotti (1996). Purification and cloning of a soluble ATP-diphosphohydrolase (apyrase) from potato tubers (Solanum tuberosum) Biochem Biophys Res Commun
- {{cite key="bib50" doi="10.1111/j.1474-8673.1996.tb00049.x" pmid="9131412" label="50" text="Lambrecht et al., 1996"}} Lambrecht (1996). Design and pharmacology of selective P2-purinoceptor antagonists J Auton Pharmacol
- {{cite key="bib51" doi="10.1007/s11302-006-9003-5" pmid="18404480" label="51" text="Robson et al., 2006"}} Robson, Sevigny, Zimmermann (2006). The E-NTPDase family of ectonucleotidases: Structure function relationships and pathophysiological significance Purinergic Signal
- {{cite key="bib52" doi="10.1074/jbc.M801516200" pmid="18662982" label="52" text="Zuo et al., 2008"}} Zuo (2008). Mathematical model of nucleotide regulation on airway epithelia. Implications for airway homeostasis J Biol Chem
- {{cite key="bib53" doi="10.1007/s11302-005-6217-x" pmid="18404504" label="53" text="Kukulski et al., 2005"}} Kukulski (2005). Comparative hydrolysis of P2 receptor agonists by NTPDases 1, 2, 3 and 8 Purinergic signalling
- {{cite key="bib54" doi="10.1038/sj.bjp.0707361" pmid="17603550" label="54" text="Levesque et al., 2007"}} Levesque, Lavoie, Lecka et al. (2007). Specificity of the ecto-ATPase inhibitor ARL 67156 on human and mouse ectonucleotidases Br J Pharmacol
- {{cite key="bib55" doi="10.1111/j.1476-5381.1996.tb15273.x" pmid="8851503" label="55" text="Westfall et al., 1996"}} Westfall, Kennedy, Sneddon (1996). Enhancement of sympathetic purinergic neurotransmission in the guinea-pig isolated vas deferens by the novel ecto-ATPase inhibitor ARL 67156 Br J Pharmacol
- {{cite key="bib56" doi="10.2174/1389557515666150219115141" pmid="25694081" label="56" text="Baqi et al., 2015"}} Baqi (2015). Ecto-nucleotidase inhibitors: recent developments in drug discovery Mini Rev Med Chem
- {{cite key="bib57" doi="10.1002/9780470110195.ch10" pmid="13369167" label="57" text="Raaflaub et al., 1956"}} Raaflaub (1956). Applications of Metal Buffers and Metal Indicators in Biochemistry Methods Biochem Anal
- {{cite key="bib58" doi="10.1016/s0923-1811(00)00117-1" pmid="11164706" label="58" text="Lee et al., 2001"}} Lee (2001). Purinoceptor-mediated calcium mobilization and proliferation in HaCaT keratinocytes J Dermatol Sci
- {{cite key="bib59" pmid="1832668" label="59" text="Lytton et al., 1991"}} Lytton, Westlin, Hanley (1991). Thapsigargin inhibits the sarcoplasmic or endoplasmic reticulum Ca-ATPase family of calcium pumps J Biol Chem
- {{cite key="bib60" doi="10.1152/ajpregu.00489.2007" pmid="18401004" label="60" text="Toma et al., 2008"}} Toma (2008). Connexin 40 and ATP-dependent intercellular calcium wave in renal glomerular endothelial cells American Journal of Physiology-Regulatory, Integrative and Comparative Physiology
- {{cite key="bib61" doi="10.1073/pnas.95.26.15735" pmid="9861039" label="61" text="Cotrina et al., 1998"}} Cotrina (1998). Connexins regulate calcium signaling by controlling ATP release Proc Natl Acad Sci
- {{cite key="bib62" doi="10.1074/jbc.M109902200" pmid="11790776" label="62" text="Stout et al., 2002"}} Stout, Costantin, Naus et al. (2002). Intercellular calcium signaling in astrocytes via ATP release through connexin hemichannels J Biol Chem
- {{cite key="bib63" doi="10.1016/j.neuron.2005.04.024" pmid="15924860" label="63" text="Pearson et al., 2005"}} Pearson, Dale, Llaudet et al. (2005). ATP released via gap junction hemichannels from the pigment epithelium regulates neural retinal progenitor proliferation Neuron
- {{cite key="bib64" doi="10.1371/journal.pone.0057666" pmid="23536768" label="64" text="Ho et al., 2013"}} Ho, Yang, Lin et al. (2013). Ecto-nucleoside triphosphate diphosphohydrolase 2 modulates local ATP-induced calcium signaling in human HaCaT keratinocytes PLoS One
- {{cite key="bib65" doi="10.1073/pnas.2233464100" pmid="14597722" label="65" text="Bruzzone et al., 2003"}} Bruzzone, Hormuzdi, Barbe et al. (2003). Pannexins, a family of gap junction proteins expressed in brain Proc Natl Acad Sci
- {{cite key="bib66" doi="10.1038/s41586-020-2357-y" pmid="32494015" label="66" text="Ruan et al., 2020"}} Ruan, Orozco, Du et al. (2020). Structures of human pannexin 1 reveal ion pathways and mechanism of gating Nature
- {{cite key="bib67" doi="10.1038/jid.2014.86" pmid="24522432" label="67" text="Penuela et al., 2014"}} Penuela (2014). Panx1 regulates cellular properties of keratinocytes and dermal fibroblasts in skin development and wound healing J Invest Dermatol
- {{cite key="bib68" doi="10.1016/j.febslet.2005.12.004" pmid="16364313" label="68" text="Locovei et al., 2006"}} Locovei, Wang, Dahl (2006). Activation of pannexin 1 channels by ATP through P2Y receptors and by cytoplasmic calcium FEBS Lett
- {{cite key="bib69" doi="10.1093/hmg/ddx386" pmid="29077882" label="69" text="Carrer et al., 2018"}} Carrer (2018). Cx32 hemichannel opening by cytosolic Ca2+ is inhibited by the R220X mutation that causes Charcot-Marie-Tooth disease Hum Mol Genet
- {{cite key="bib70" doi="10.1016/j.ceca.2009.07.002" pmid="19656565" label="70" text="De et al., 2009"}} De Vuyst (2009). Ca(2+) regulation of connexin 43 hemichannels in C6 glioma and glial cells Cell Calcium
- {{cite key="bib71" doi="10.1073/pnas.1616061113" pmid="27807138" label="71" text="Ceriani et al., 2016"}} Ceriani, Pozzan, Mammano (2016). Critical role of ATP-induced ATP release for Ca2+ signaling in nonsensory cell networks of the developing cochlea Proc Natl Acad Sci
- {{cite key="bib72" doi="10.5698/1535-7511-12.2.66" pmid="22473546" label="72" text="Connors et al., 2012"}} Connors (2012). Tales of a dirty drug: carbenoxolone, gap junctions, and seizures Epilepsy currents
- {{cite key="bib73" doi="10.1111/bph.15329" pmid="33269468" label="73" text="Buckley et al., 2020"}} Buckley, Zhang, Wilson et al. (2020). Carbenoxolone and 18beta-Glycyrrhetinic acid inhibit IP3 -mediated endothelial cell calcium signalling and depolarise mitochondria Br J Pharmacol
- {{cite key="bib74" doi="10.1016/j.febslet.2014.02.004" pmid="24548565" label="74" text="Lohman et al., 2014"}} Lohman, Isakson (2014). Differentiating connexin hemichannels and pannexin channels in cellular ATP release FEBS Lett
- {{cite key="bib75" doi="10.3390/biology10010059" pmid="33466954" label="75" text="Garcia-Vega et al., 2021"}} Garcia-Vega, O'Shaughnessy, Albuloushi et al. (2021). Connexins and the epithelial tissue barrier: a focus on connexin 26 Biology
- {{cite key="bib76" doi="10.1038/sj.jid.5700770" pmid="17934503" label="76" text="Mese et al., 2007"}} Mese, Richard, White (2007). Gap junctions: basic structure and function J Invest Dermatol
- {{cite key="bib77" doi="10.1016/j.febslet.2014.02.048" pmid="24607543" label="77" text="Martin et al., 2014"}} Martin, Easton, Hodgins et al. (2014). Connexins: sensors of epidermal integrity that are therapeutic targets FEBS Lett
- {{cite key="bib78" doi="10.1152/physiol.00058.2012" pmid="23636264" label="78" text="Churko et al., 2013"}} Churko, Laird (2013). Gap junction remodeling in skin repair following wounding and disease Physiology
- {{cite key="bib79" doi="10.3389/fphys.2016.00596" pmid="27999549" label="79" text="Wong et al., 2016"}} Wong (2016). The role of connexins in wound healing and repair: novel therapeutic approaches Frontiers in physiology
- {{cite key="bib80" doi="10.1111/j.1600-0625.2009.01013.x" pmid="20002174" label="80" text="Wang et al., 2010"}} Wang, Ramirez, Budunova (2010). Overexpression of connexin26 in the basal keratinocytes reduces sensitivity to tumor promoter TPA Exp Dermatol
- {{cite key="bib81" doi="10.1002/aja.1002000102" pmid="8081010" label="81" text="Goliger et al., 1994"}} Goliger, Paul (1994). Expression of gap junction proteins Cx26, Cx31.1, Cx37, and Cx43 in developing and mature rat epidermis Dev Dyn
- {{cite key="bib82" doi="10.1101/cshperspect.a029348" pmid="28778872" label="82" text="Delmar et al., 2017"}} Delmar (2017). Connexins and disease Cold Spring Harb Perspect Biol
- {{cite key="bib83" doi="10.1007/s00018-015-1969-0" pmid="26091749" label="83" text="Faniku et al., 2015"}} Faniku, Wright, Martin (2015). Connexins and pannexins in the integumentary system: The skin and appendages Cell Mol Life Sci
- {{cite key="bib84" doi="10.1038/sj.jid.5701125" pmid="17960178" label="84" text="Kandyba et al., 2008"}} Kandyba, Hodgins, Martin (2008). A murine living skin equivalent amenable to live-cell imaging: analysis of the roles of connexins in the epidermis J Invest Dermatol
- {{cite key="bib85" doi="10.1242/jcs.00638" pmid="12840073" label="85" text="Kretz et al., 2003"}} Kretz (2003). Altered connexin expression and wound healing in the epidermis of connexin-deficient mice J Cell Sci
- {{cite key="bib86" doi="10.1080/15419060500511818" pmid="16531317" label="86" text="Maher et al., 2005"}} Maher (2005). Rat epidermal keratinocytes as an organotypic model for examining the role of Cx43 and Cx26 in skin differentiation Cell Commun Adhes
- {{cite key="bib87" doi="10.3389/fncel.2014.00306" pmid="25374505" label="87" text="Abudara et al., 2014"}} Abudara (2014). The connexin43 mimetic peptide Gap19 inhibits hemichannels without altering gap junctional communication in astrocytes Frontiers in cellular neuroscience
- {{cite key="bib88" doi="10.1016/0304-4165(96)00053-0" pmid="8898871" label="88" text="Hubley et al., 1996"}} Hubley, Locke, Moerland (1996). The effects of temperature, pH, and magnesium on the diffusion coefficient of ATP in solutions of physiological ionic strength Biochimica et biophysica acta
- {{cite key="bib89" doi="10.1146/annurev.biophys.37.032807.125824" pmid="18573081" label="89" text="Dix et al., 2008"}} Dix, Verkman (2008). Crowding effects on diffusion in solutions and cells Annu Rev Biophys
- {{cite key="bib90" doi="10.1152/ajpcell.00313.2008" pmid="18815224" label="90" text="Vendelin et al., 2008"}} Vendelin, Birkedal (2008). Anisotropic diffusion of fluorescently labeled ATP in rat cardiomyocytes determined by raster image correlation spectroscopy. American journal of physiology Cell physiology
- {{cite key="bib91" label="91" text="Smith et al., 2002"}} Smith, Pearson, Keizer et al. (2002).  Computational Cell Biology
- {{cite key="bib92" doi="10.2174/1381612023392973" pmid="12369951" label="92" text="Lambrecht et al., 2002"}} Lambrecht (2002). Structure-activity relationships of suramin and pyridoxal-5'-phosphate derivatives as P2 receptor antagonists Curr Pharm Des
- {{cite key="bib93" doi="10.1111/j.1476-5381.1996.tb15457.x" pmid="8762097" label="93" text="Charlton et al., 1996"}} Charlton (1996). PPADS and suramin as antagonists at cloned P2Y- and P2U-purinoceptors Br J Pharmacol
- {{cite key="bib94" pmid="9226417" label="94" text="Robaye et al., 1997"}} Robaye, Boeynaems, Communi (1997). Slow desensitization of the human P2Y6 receptor Eur J Pharmacol
- {{cite key="bib95" doi="10.1124/mol.64.1.104" pmid="12815166" label="95" text="Marteau et al., 2003"}} Marteau (2003). Pharmacological characterization of the human P2Y13 receptor Mol Pharmacol
- {{cite key="bib96" doi="10.1111/j.1743-6109.2006.00105.x" pmid="16630104" label="96" text="Braun et al., 2006"}} Braun, Lelieur, Kietzmann (2006). Purinergic substances promote murine keratinocyte proliferation and enhance impaired wound healing in mice Wound Repair Regen
- {{cite key="bib97" doi="10.1111/bph.15329" pmid="33269468" label="97" text="Buckley et al., 2020"}} Buckley, Zhang, Wilson et al. (2020). Carbenoxolone and 18β-glycyrrhetinic acid inhibit inositol 1, 4, 5-trisphosphate-mediated endothelial cell calcium signalling and depolarise mitochondria
- {{cite key="bib98" pmid="7756173" label="98" text="Denning et al., 1995"}} Denning (1995). Specific protein kinase C isozymes mediate the induction of keratinocyte differentiation markers by calcium Cell growth & differentiation : the molecular biology journal of the American Association for Cancer Research
- {{cite key="bib99" pmid="2211670" label="99" text="Ryu et al., 1990"}} Ryu (1990). Feedback regulation of phospholipase C-beta by protein kinase C J Biol Chem
- {{cite key="bib100" doi="10.1074/jbc.M004276200" pmid="10893237" label="100" text="Yue et al., 2000"}} Yue, Ku, Liu et al. (2000). Molecular mechanism of the inhibition of phospholipase C beta 3 by protein kinase C J Biol Chem
- {{cite key="bib101" doi="10.1016/S0006-3495(01)75996-6" pmid="11159384" label="101" text="Hofer et al., 2001"}} Hofer, Politi, Heinrich (2001). Intercellular Ca2+ wave propagation through gap-junctional Ca2+ diffusion: a theoretical study Biophys J
- {{cite key="bib102" doi="10.1016/j.jtbi.2009.12.002" pmid="20005235" label="102" text="Edwards et al., 2010"}} Edwards, Gibson (2010). A model for Ca2+ waves in networks of glial cells incorporating both intercellular and extracellular communication pathways J Theor Biol
- {{cite key="bib103" doi="10.1152/ajpcell.1995.268.6.C1537" pmid="7611375" label="103" text="Sneyd et al., 1995"}} Sneyd, Wetton, Charles et al. (1995). Intercellular calcium waves mediated by diffusion of inositol trisphosphate: a two-dimensional model American Journal of Physiology-Cell Physiology
- {{cite key="bib104" doi="10.1073/pnas.0405149101" pmid="15317941" label="104" text="Rocheleau et al., 2004"}} Rocheleau, Walker, Head et al. (2004). Microfluidic glucose stimulation reveals limited coordination of intracellular Ca2+ activity oscillations in pancreatic islets Proc Natl Acad Sci
- {{cite key="bib105" doi="10.1529/biophysj.108.140863" pmid="18805925" label="105" text="Benninger et al., 2008"}} Benninger, Zhang, Head et al. (2008). Gap junction coupling and calcium waves in the pancreatic islet Biophys J
- {{cite key="bib106" doi="10.1007/s10867-008-9069-0" pmid="19669486" label="106" text="Pedersen et al., 2008"}} Pedersen, Sorensen (2008). Wave-block due to a threshold gradient underlies limited coordination in pancreatic islets J Biol Phys
- {{cite key="bib107" label="107" text="Bulai et al., 2019"}} Bulai, Pedersen (2019). Stopping waves: geometric analysis of coupled bursters in an asymmetric excitation field Nonlinear Dyn
- {{cite key="bib108" label="108" text="Keener et al., 1987"}} Keener (1987). Propagation and its failure in coupled systems of discrete excitable cells SIAM J Appl Math
- {{cite key="bib109" doi="10.1016/s0022-5193(05)80465-5" pmid="2016885" label="109" text="Keener et al., 1991"}} Keener (1991). The effects of discrete gap junction coupling on propagation in myocardium J Theor Biol
- {{cite key="bib110" doi="10.1023/B:JOBP.0000046727.28337.f4" pmid="23345873" label="110" text="Pedersen et al., 2004"}} Pedersen (2004). Homogenization of heterogeneously coupled bistable ODE's-applied to excitation waves in pancreatic islets of langerhans J Biol Phys
- {{cite key="bib111" doi="10.1063/1.4949020" pmid="27249943" label="111" text="Cappon et al., 2016"}} Cappon, Pedersen (2016). Heterogeneity and nearest-neighbor coupling can explain small-worldness and wave properties in pancreatic islets Chaos
- {{cite key="bib112" doi="10.1073/pnas.0800793105" pmid="19047635" label="112" text="Anselmi et al., 2008"}} Anselmi (2008). ATP release through connexin hemichannels and gap junction transfer of second messengers propagate Ca2+ signals across the inner ear Proc Natl Acad Sci
- {{cite key="bib113" doi="10.1007/s11302-010-9192-9" pmid="20806010" label="113" text="Majumder et al., 2010"}} Majumder (2010). ATP-mediated cell-cell signaling in the organ of Corti: the role of connexin channels Purinergic Signal
- {{cite key="bib114" doi="10.1073/pnas.1211869109" pmid="22891314" label="114" text="Rodriguez et al., 2012"}} Rodriguez (2012). Reduced phosphatidylinositol 4,5-bisphosphate synthesis impairs inner ear Ca2+ signaling and high-frequency hearing acquisition Proc Natl Acad Sci
- {{cite key="bib115" doi="10.1254/jjp.78.113" pmid="9829617" label="115" text="Abbracchio et al., 1998"}} Abbracchio, Burnstock (1998). Purinergic signalling: pathophysiological roles Jpn J Pharmacol
- {{cite key="bib116" doi="10.1523/JNEUROSCI.19-11-04211.1999" pmid="10341225" label="116" text="Neary et al., 1999"}} Neary (1999). Mitogenic signaling by ATP/P2Y purinergic receptors in astrocytes: involvement of a calcium-independent protein kinase C, extracellular signal-regulated protein kinase pathway distinct from the phosphatidylinositol-specific phospholipase C/calcium pathway The Journal of Neuroscience
- {{cite key="bib117" doi="10.1002/jcb.20258" pmid="15449317" label="117" text="Klepeis et al., 2004"}} Klepeis, Weinger, Kaczmarek et al. (2004). P2Y receptors play a critical role in epithelial cell communication and migration J Cell Biochem
- {{cite key="bib118" doi="10.1042/BCJ20180054" pmid="29626161" label="118" text="Rauhala et al., 2018"}} Rauhala (2018). Extracellular ATP activates hyaluronan synthase 2 (HAS2) in epidermal keratinocytes via P2Y2, Ca(2+) signaling, and MAPK pathways Biochem J
- {{cite key="bib119" doi="10.1111/j.0022-202X.2005.23697.x" pmid="15854028" label="119" text="Tammi et al., 2005"}} Tammi, Pasonen-Seppänen, Kolehmainen et al. (2005). Hyaluronan synthase induction and hyaluronan accumulation in mouse epidermis following skin injury J Invest Dermatol
- {{cite key="bib120" doi="10.2215/CJN.04680514" pmid="25414319" label="120" text="Hato et al., 2015"}} Hato, Dagher (2015). How the innate immune system senses trouble and causes trouble Clinical Journal of the American Society of Nephrology
- {{cite key="bib121" doi="10.1016/j.bcp.2021.114419" pmid="33460626" label="121" text="Lovaszi et al., 2021"}} Lovaszi, Branco Haas, Antonioli et al. (2021). The role of P2Y receptors in regulating immunity and metabolism Biochem Pharmacol
- {{cite key="bib122" doi="10.1097/MOH.0000000000000202" pmid="26554892" label="122" text="Collin et al., 2016"}} Collin, Milne (2016). Langerhans cell origin and regulation Curr Opin Hematol
- {{cite key="bib123" doi="10.4049/jimmunol.174.12.7725" pmid="15944274" label="123" text="Granstein et al., 2005"}} Granstein (2005). Augmentation of cutaneous immune responses by ATP gamma S: purinergic agonists define a novel class of immunologic adjuvants J Immunol
- {{cite key="bib124" doi="10.1038/sj.jid.5700786" pmid="17435785" label="124" text="Werner et al., 2007"}} Werner, Krieg, Smola (2007). Keratinocyte-fibroblast interactions in wound healing J Invest Dermatol
- {{cite key="bib125" doi="10.1152/physrev.00067.2017" pmid="30475656" label="125" text="Rodrigues et al., 2019"}} Rodrigues, Kosaric, Bonham et al. (2019). Wound healing: a cellular perspective Physiol Rev
- {{cite key="bib126" doi="10.1111/exd.12440" pmid="24816122" label="126" text="Jin et al., 2014"}} Jin (2014). P2Y2 R activation by nucleotides promotes skin wound-healing process Exp Dermatol
- {{cite key="bib127" doi="10.1684/ejd.2014.2452" pmid="25514792" label="127" text="Elsholz et al., 2014"}} Elsholz, Harteneck, Muller et al. (2014). Calcium–a central regulator of keratinocyte differentiation in health and disease European journal of dermatology : EJD
- {{cite key="bib128" doi="10.1091/mbc.E05-03-0222" pmid="15944221" label="128" text="Pellegatti et al., 2005"}} Pellegatti, Falzoni, Pinton et al. (2005). A novel recombinant plasma membrane-targeted luciferase reveals a new pathway for ATP secretion Mol Biol Cell
- {{cite key="bib129" doi="10.1038/nature12354" pmid="23868258" label="129" text="Chen et al., 2013"}} Chen (2013). Ultrasensitive fluorescent proteins for imaging neuronal activity Nature
- {{cite key="bib130" label="130" text="Greenberg et al., 2018"}} Greenberg, Kay-Michael Voit, Wuertenberger (2018). Accurate action potential inference from a calcium sensor protein through biophysical modeling
