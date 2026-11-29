---
title: "HCN2 Channel-Induced Rescue of Brain Teratogenesis via Local and Long-Range Bioelectric Repair"
year: "2020"
doi: "10.3389/fncel.2020.00136/full"
source_format: "markdown"
source_path: "levin_archive\papers\2020PaiHcn2ChannelInducedRescueOfBrainTeratogenesisVia.md"
quality: "ok"
quality_reasons: ""
---

# HCN2 Channel-Induced Rescue of Brain Teratogenesis via Local and Long-Range Bioelectric Repair

- V P Vaibhav P. Pai 1

Vaibhav P. Pai 1

- J C Javier Cervera 2

Javier Cervera 2

- S M Salvador Mafe 2

Salvador Mafe 2

- V W Valerie Willocq 1

Valerie Willocq 1

- E K Emma K. Lederer 1

Emma K. Lederer 1

- M L Michael Levin 1,3 *

- 1. Allen Discovery Center at Tufts University, Medford, MA, United States

1. Allen Discovery Center at Tufts University, Medford, MA, United States

- 2. Departament de Termodinamica, Facultat de Fisica, Universitat de Valencia, Burjassot, Spain

2. Departament de Termodinamica, Facultat de Fisica, Universitat de Valencia, Burjassot, Spain

- 3. Wyss Institute for Biologically Inspired Engineering, Harvard University, Boston, MA, United States

3. Wyss Institute for Biologically Inspired Engineering, Harvard University, Boston, MA, United States

- See more

Article metrics

## Abstract

Embryonic exposure to the teratogen nicotine results in brain defects, by disrupting endogenous spatial pre patterns necessary for normal brain size and patterning. Extending prior work in Xenopus laevis that showed that misexpression of ion channels can rescue morphogenesis, we demonstrate and characterize a novel aspect of developmental bioelectricity: channel-dependent repair signals propagate long-range across the embryo. We show that distal HCN2 channel misexpression and distal transplants of HCN2-expressing tissue, non-cell-autonomously reverse profound defects, rescuing brain anatomy, gene expression, and learning. Moreover, such rescue can be induced by small-molecule HCN2 channel activators, even with delayed treatment initiation. We present a simple, versatile computational model of bioelectrical signaling upstream of key patterning genes such as OTX2 and XBF1 , which predicts long-range repair induced by ion channel activity, and experimentally validate the predictions of this model. Our results and quantitative model identify a powerful morphogenetic control mechanism that could be targeted by future regenerative medicine exploiting ion channel modulating drugs approved for human use.

## Introduction

Brain development is a paradigm case of complex organogenesis, requiring precise control of neural progenitor cell behaviors {{cite key="Stanger_2008" text="Stanger, 2008"}} {{cite key="Joseph_and_Hermanson_2010" text="Joseph and Hermanson, 2010"}}. The dorsal ectoderm differentiates into the neural plate, with the anterior region forming the brain under the influence of positive and negative effectors De {{cite key="Robertis_and_Kuroda_2004" text="Robertis and Kuroda, 2004"}} {{cite key="Stern_2005" text="Stern, 2005"}}. Physical forces {{cite key="Thompson_1942" text="Thompson, 1942"}} {{cite key="Stanger_2008" text="Stanger, 2008"}}, gene regulatory networks {{cite key="Zhao_et_al__2011" text="Zhao et al., 2011"}}, and bioelectric signals {{cite key="Pai_et_al__2015a" text="Pai et al., 2015a"}} , b {{cite key="Smith_et_al__2018" text="Smith et al., 2018"}} regulate this complex process.

The membrane voltage potential is a fundamental property of all cells. Endogenous ion fluxes and membrane voltage patterns in embryonic and somatic cells regulate cell behavior and organ-level patterning across eukaryotes {{cite key="Nuccitelli_2003" text="Nuccitelli, 2003"}} {{cite key="Bates_2015" text="Bates, 2015"}} {{cite key="Humphries_et_al__2017" text="Humphries et al., 2017"}} {{cite key="Levin_and_Martyniuk_2018" text="Levin and Martyniuk, 2018"}}. They also play important roles in directing large scale growth and form in vivo , including tissue/organ regeneration {{cite key="Tseng_and_Levin_2012" text="Tseng and Levin, 2012"}} {{cite key="Beane_et_al__2013" text="Beane et al., 2013"}} {{cite key="Perathoner_et_al__2014" text="Perathoner et al., 2014"}}, left-right patterning {{cite key="Levin_et_al__2002" text="Levin et al., 2002"}} {{cite key="Aw_et_al__2010" text="Aw et al., 2010"}} {{cite key="Pai_et_al__2017" text="Pai et al., 2017"}}, craniofacial morphogenesis {{cite key="Adams_et_al__2016" text="Adams et al., 2016"}} {{cite key="Belus_et_al__2018" text="Belus et al., 2018"}}, heart and muscle patterning {{cite key="Lobikin_et_al__2015" text="Lobikin et al., 2015"}} {{cite key="Pitcairn_et_al__2017" text="Pitcairn et al., 2017"}}, and CNS patterning {{cite key="Ribera_1999" text="Ribera, 1999"}} {{cite key="Lange_et_al__2011" text="Lange et al., 2011"}} {{cite key="Aprea_and_Calegari_2012" text="Aprea and Calegari, 2012"}} {{cite key="Pai_et_al__2012a" text="Pai et al., 2012a"}} , b , 2015b {{cite key="Avila_et_al__2013" text="Avila et al., 2013"}} {{cite key="Sequerra_et_al__2018" text="Sequerra et al., 2018"}} {{cite key="Smith_et_al__2018" text="Smith et al., 2018"}}.

Endogenous spatiotemporal patterns of cellular resting potentials regulate neural tissue induction and neural progenitor apoptosis and proliferation in the developing brain, as revealed by loss-of-function experiments in model systems {{cite key="Pai_et_al__2015a" text="Pai et al., 2015a"}} , b and by naturally-occurring genetic channelopathies {{cite key="Smith_et_al__2018" text="Smith et al., 2018"}}. Moreover, establishing correct spatial membrane voltage pre patterns via misexpression of specific channels to control membrane voltage can rescue neural patterning defects caused by aberrant Notch signaling, mechanical damage, or exposure to neuroteratogens, and normalize the expression of canonical brain patterning genes {{cite key="Pai_et_al__2015b" text="Pai et al., 2015b"}} , 2018 {{cite key="Herrera_Rincon_et_al__2017" text="Herrera-Rincon et al., 2017"}}. Changes in membrane voltage are transduced via gap-junctional signaling and calcium dynamics to control the expression of crucial transcription factors necessary for brain patterning {{cite key="Pai_et_al__2015b" text="Pai et al., 2015b"}}.

Hyperpolarization-activated Cyclic nucleotide-gated (HCN) channels are voltage-gated channels, with a threshold voltage that is affected by metabolic state {{cite key="Biel_et_al__2009" text="Biel et al., 2009"}} {{cite key="Wahl_Schott_and_Biel_2009" text="Wahl-Schott and Biel, 2009"}} {{cite key="Benarroch_2013" text="Benarroch, 2013"}}. The HCN channel family includes variants HCN1-4, all of which are known to be expressed in embryonic cells and early Xenopus embryos {{cite key="Yasui_et_al__2001" text="Yasui et al., 2001"}} {{cite key="Qu_et_al__2008" text="Qu et al., 2008"}} {{cite key="Vicente_Steijn_et_al__2011" text="Vicente-Steijn et al., 2011"}} {{cite key="Spater_et_al__2013" text="Spater et al., 2013"}} {{cite key="Session_et_al__2016" text="Session et al., 2016"}} {{cite key="Pai_et_al__2017" text="Pai et al., 2017"}} , 2018 {{cite key="Pitcairn_et_al__2017" text="Pitcairn et al., 2017"}}. However, their roles in embryonic development and possible utility as therapeutic targets are largely unexplored {{cite key="Postea_and_Biel_2011" text="Postea and Biel, 2011"}} {{cite key="Benarroch_2013" text="Benarroch, 2013"}}.

Misexpression of HCN2 channels in Xenopus embryos restored the bioelectric prepattern and brain patterning disrupted by nicotine {{cite key="Pai_et_al__2018" text="Pai et al., 2018"}}. We characterized in detail how nicotine’s teratogenic effects occur via the disruption of endogenous bioelectric patterns and presented a quantitative model of the physiology of the affected cells and their rescue under HCN2 dynamics {{cite key="Pai_et_al__2018" text="Pai et al., 2018"}}. Here, we use this established neuroteratogen {{cite key="Slotkin_et_al__2005" text="Slotkin et al., 2005"}} {{cite key="Huizink_and_Mulder_2006" text="Huizink and Mulder, 2006"}} {{cite key="Slotkin_2008" text="Slotkin, 2008"}} {{cite key="Velazquez_Ulloa_2017" text="Velazquez-Ulloa, 2017"}} to ask important new questions about the spatial properties of non-cell-autonomous bioelectric controls of brain patterning and test the hypothesis that repair can be induced without the need for gene therapy. Remarkably, we found that HCN2-activated repair can be triggered at considerable distance from the brain. We constructed and tested a computational model which explains how repair-inducing bioelectric states can propagate across tissues. Lastly, we found that FDA-approved small-molecule drugs targeting ion channels can induce brain repair, counteracting teratogenic exposure without the need for transgenes. Together, the predictive computational model of bioelectric signal propagation across tissues and the functional data identify a novel long-range regulator of brain organogenesis and suggest molecular bioelectric strategies as interventions to induce repair in a roadmap for regenerative applications targeting birth defects {{cite key="Mathews_and_Levin_2018" text="Mathews and Levin, 2018"}} {{cite key="McLaughlin_and_Levin_2018" text="McLaughlin and Levin, 2018"}}.

## Materials and Methods

Xenopus laevis embryos were fertilized in vitro according to standard protocols in 0.1× Marc’s Modified Ringer’s MMR 10 mM Na + , 0.2 mM K + , 10.5 mM Cl − , 0.2 mM Ca 2+ , pH 7.8 {{cite key="Sive_et_al__2000" text="Sive et al., 2000"}}. Xenopus embryos of both sexes were housed at 14–18°C and staged according to Nieuwkoop and Faber 1958. For animals used in behavior trials, individuals of both sexes were raised under 12 h:12 h light:dark cycle at a temperature of 16°C at no more than 30 individuals per 100 × 25 mm Petri dish. After stage 46, tadpoles were fed twice per day on standard sera micron powdered food until behavioral testing. All experiments were approved by the Tufts University Animal Research Committee M2017-53 following the guide for the care and use of laboratory animals.

Capped synthetic mRNAs generated using the mMessage mMachine kit (Ambion) were dissolved in nuclease-free water and injected into embryos immersed in 3% Ficoll using standard methods {{cite key="Sive_et_al__2000" text="Sive et al., 2000"}}. Each injection delivered between 0.5–1 ng of mRNA (per blastomere) into the embryos at the indicated stages into the middle of a cell in the animal hemisphere. Hcn2-WT and Hcn2-DN were mammalian (mouse) hyperpolarization-activated cyclic nucleotide-gated channel 2, modified as detailed in Pai et al. 2018.

Embryos were incubated in chemicals dissolved in 0.1× MMR during the stages of interest as indicated in the respective experiments followed by several washes with 0.1× MMR. Embryos were exposed to 0.1 mg/ml nicotine (sigma—N3876) from stage 10–35 unless otherwise specified (targeting neurodevelopment while allowing normal cleavage and gastrulation). Embryos were exposed to 200 μM lamotrigine (tocris—2289) and 175 μM gabapentin (tocris—0806) at the specified stages. The dose of lamotrigine and gabapentin drugs were titrated to a level at which no general toxicity was observed, and the survival rate of embryos was similar to untreated controls ( Supplementary Figure S1 ).

Tadpoles used for morphometric analysis were imaged with a Nikon SMZ1500 microscope with a Retiga 2000R camera and Q-capture imaging software. Landmarks were chosen and annotated using ImageJ software {{cite key="Schneider_et_al__2012" text="Schneider et al., 2012"}} based on biological relevance and reproducibility across tadpoles with the varying brain and head morphologies: (1) anterior tip of the head; (2) space between the olfactory bulbs at the beginning of the forebrain; (3) center of the transition line between forebrain and midbrain; (4) center of the transition line between midbrain and hindbrain; (5) transition point between the hindbrain and spinal cord, and (6); and (7) lateral-most points of the head at the eyes. MorphoJ {{cite key="Klingenberg_2011" text="Klingenberg, 2011"}} was used for Canonical Variate Analysis to quantify and graphically represent changes in brain regions relative to head shape. MorphoJ was also used to calculate Procrustes distances and perform statistical analysis. Our analysis was conservative, as nicotine-treated embryos that had such severe defects that we could not identify the landmarks were excluded.

Tadpoles were fed directly before trials and provided food ad-lib during the trials. All behavioral trials involved a color-based associative learning assay, performed as previously described, using an automated behavior analysis platform {{cite key="Blackiston_et_al__2010a" text="Blackiston et al., 2010a"}} {{cite key="Blackiston_and_Levin_2012" text="Blackiston and Levin, 2012"}}. Briefly, individual tadpoles were introduced to the chamber which was half-illuminated with red light and half blue light to probe their innate color preferences for 30 min in the absence of any punishment. In the learning acquisition phase, each tadpole received a 1.2 mA shock whenever it occupied the red area. This duration was 20 min, with colors in the chamber being inverted every 5 min to ensure that immobility is not scored as a success. Then, tadpoles were given a 90 min rest in which the entire chamber is illuminated with blue light and no shock is delivered. Learning was scored by giving the tadpoles a choice between red and blue light for 5 min with no punishment. The entire block of acquisition-rest-probe was repeated six times. A tadpole was determined to have learned if their preference for a red light was below 40% as averaged across the final three probe sessions of the experiment.

Xenopus embryos were collected and fixed in MEMFA 1 h at room temperature {{cite key="Sive_et_al__2000" text="Sive et al., 2000"}}, and in situ hybridization was performed as previously described {{cite key="Sive_et_al__2000" text="Sive et al., 2000"}}. in situ antisense probes were generated in vitro from linearized templates using a DIG (Digoxigenin)-labeling mix (Roche). Chromogenic reaction times were optimized for signal-to-background ratio. Probes used were otx2 {{cite key="Pannese_et_al__1995" text="Pannese et al., 1995"}} and xbf1 {{cite key="Eagleson_and_Theisen_2008" text="Eagleson and Theisen, 2008"}}. A stock solution of each probe was used for all experimental groups, which were incubated together for the same amount of reaction time, to avoid any variability due to probe concentration or length of reaction time.

CC2-DMPE and DiBAC4(3) ratiometric voltage reporter dyes were obtained from Invitrogen and used as per the standard protocol {{cite key="Adams_and_Levin_2013" text="Adams and Levin, 2013"}}. Briefly, CC2-DMPE stock (5 mM) was dissolved 1:1,000 in 0.1× MMR and the embryos were incubated in the dark in this solution for at least 1 h followed by five washes with 0.1× MMR. DiBAC 4 (3) stock (1.9 mM) was dissolved 1:1,000 in 0.1× MMR and the CC2-DMPE-stained embryos were then incubated in the dark in this solution for at least 30 min washed thoroughly in 0.1× MMR followed by visualization under the microscope. An Olympus BX-61 microscope equipped with a Hamamatsu ORCA AG CCD camera and controlled by MetaMorph software (Molecular Devices), was used to collect images. ImageJ was used to quantify the fluorescence intensities of the CC2-DMPE: DiBAC signal along the red line across the image as indicated in the illustrations in Figures 4G , 9E ). Fluorescence values at each point along this line were used to plot graphs.

Figure 1

Both local (CNS) and distant (non-CNS) expression of HCN2 channels rescues nicotine-induced brain morphology defects in Xenopus embryos. (A–J) Representative images of stage 45 tadpoles. (A–D) β-galactosidase expression assessed using X-Gal (blue) in bleached tadpole co-injected with Hcn2-WT and β-galactosidase mRNA. β-galactosidase was observed mainly in the eye, brain, and spinal cord (cyan arrowheads), of dorsal blastomere injections. In ventral blastomere injections, β-galactosidase was absent from the eye, brain, and spinal cord (magenta arrowheads) and was mainly present in the brachial arches, gut, heart, and muscles (cyan arrowheads). (E–J) Control (untreated and uninjected) or nicotine-treated tadpoles with or without microinjection with Hcn2-WT mRNA either in dorsal or ventral blastomeres at the four-cell stage. Blue arrowheads indicate intact nostrils, orange brackets indicate intact forebrain (FB), yellow brackets indicate intact midbrain (MB), cyan brackets indicate intact hindbrain (HB), intact eyes (e), and magenta arrowheads indicate severe brain morphology defects. (K–P) Histological staining (hematoxylin and eosin) of agarose sections through the brain (sagittal and transverse sections through midbrain) of stage 45 tadpoles. Control (untreated and uninjected) or nicotine-treated tadpoles with or without microinjection with Hcn2-WT mRNA in the ventral blastomeres at the four-cell stage. FB-forebrain, MB-midbrain, HB-hindbrain, blue arrowheads indicate intact nostrils, and green arrowheads indicate severe brain morphology defects. (Q) Quantification of stage 45 tadpole brain morphology defects under indicated conditions. Percentage of tadpoles with brain defects for each experimental group are Controls—7%, Nicotine—59%, Nicotine+HCN2-WT 2/4 dorsal—27%, Nicotine+HCN2 2/4 ventral—16%, HCN2 2/4 dorsal—5%, HCN2 2/4 ventral—6%, and HCN2-DN—3%. Data are mean ± SD, **** p < 0.0001, *** p < 0.001, ** p < 0.01, n.s.: non-significant (one-way ANOVA with Tukey’s post hoc test for n = 3 independent experiments with N > 50 embryos per treatment group per experiment).

Figure 2

Both local (CNS) and distant (non-CNS) expression of HCN2 channels restore brain size in proportion to head shape in nicotine-exposed embryos. (A–D) Morphometrics canonical variate analysis of brain size in proportion to head shape of stage 45 tadpoles. Representative image of a stage 45 control tadpole (A) illustrating the seven landmarks used in this analysis. (B) Canonical variate analysis, showing confidence ellipses for means at a 0.95 probability of shape data. Confidence ellipses are colored to correspond with treatment as indicated. N > 20 for each group. Procrustes distances: Control vs. nicotine = 0.1, Control vs. nicotine+dorsal-HCN2-WT = 0.04, Control vs. nicotine+ventral-HCN2-WT = 0.05. ANOVA of centroid shape between the controls, nicotine treatment, and nicotine+HCN2-WT (both dorsal and ventral) showed significant differences between the groupings (dorsal microinjection— F = 10.67, p < 0.0001; ventral microinjection— F = 9.0, p < 0.0001). (C,D) Canonical variate axis legend showing the movement of each of the seven landmarks. Each ball represents the landmark as indicated by the number and the accompanying stick represents the direction and extent of movement of that particular landmark.

Figure 3

Both local (CNS) and distant (non-CNS) HCN2 channel expression restore nicotine exposure-induced mispatterning of brain markers during neural development. (A–H) Representative images of stage 25 embryos as illustrated with the angle of view marked by the black arrow. in situ hybridization with digoxigenin-labeled antisense, riboprobes were used to detect Otx2 and Xbf1 in the indicated experimental groups. Yellow arrows indicate normal expression pattern and magenta arrows indicate significantly mispatterned expression. (I,J) Quantification of in situ hybridized embryos for Otx2 ( N ≥ 25 embryos for each experimental group) and Xbf1 ( N ≥ 20 embryos for each experimental group) from n = 3 independent experiments pooled together. Data are represented as mean with χ 2 squared test for differences in proportions, *** p < 0.001, n.s.: non-significant.

Figure 4

Both local (CNS) and distant (non-CNS) expression of HCN2 channels restore neural developmental membrane voltage prepatterns in nicotine-exposed embryos. (A–F) Representative CC2-DMPE membrane voltage reporter dye images of stage ~15 Xenopus embryos: Control (untreated and uninjected) or nicotine-treated embryos with or without microinjection with Hcn2-WT mRNA either in dorsal or ventral blastomeres at the four-cell stage. Solid yellow arrows indicate characteristic hyperpolarization in the neural plate as previously reported {{cite key="Pai_et_al__2015b" text="Pai et al., 2015b"}} , 2018. Hollow yellow arrows indicate significantly reduced signal (depolarization) within the neural plate in comparison to controls. (G,H) Quantification of fluorescence from CC2-DMPE images of stage 15 Xenopus embryos along with electrophysiology-based membrane voltage approximations [as previously reported in refs {{cite key="Pai_et_al__2015b" text="Pai et al., 2015b"}} , 2018] for the indicated conditions. (G) Quantification obtained along the magenta dotted line indicated in the illustration. (H) Quantification at the point of intersection of the magenta and black dotted line indicated in the illustration. Data represented as mean ± SD, **** p < 0.0001. n.s.: non-significant (one-way ANOVA with Tukey’s post hoc test for N > 5 embryos for each treatment group at each point of the indicated spatial distance).

Figure 5

Model predicts limiting conditions for distant (non-CNS) HCN2 channel-mediated rescue of membrane voltage prepattern in nicotine-exposed embryos. (A–F) Simulations from a physiological model of neurulating Xenopus embryo as detailed in Supplementary Figures S1 – S3 . Maroon color represents the region of polarized membrane voltage. Purple color represents the region of depolarized membrane voltage. The pattern in (A) is analogous to the membrane voltage pattern seen in Xenopus embryos with voltage reporter dyes {{cite key="Pai_et_al__2015b" text="Pai et al., 2015b"}}.

Figure 6

HCN2 donor tissue can rescue brain patterning in nicotine-exposed recipient embryos over long distances. (A) Xenopus animal cap transplant experimental setup. The excised animal caps were transplanted into age-matched sibling embryos. (B–G) Representative images of stage 45 tadpoles from transplant receiving host for indicated treatment conditions. Blue arrowheads indicate intact nostrils, orange brackets indicate intact forebrain (FB), yellow brackets indicate intact midbrain (MB), cyan brackets indicate intact hindbrain (HB), and magenta arrowheads indicate severe brain morphology defects. The red region in (E) and (G) is the tomato tracer indicating the transplanted graft. (H) Quantification of stage 45 tadpole brain morphology defects under indicated conditions. Percentage of tadpoles with brain defects for each experimental group are Controls—5%, Nicotine—58%, Nicotine+HCN2-WT-tomato—22%, Nicotine+tomato—59%, and Nicotine+DN-HCN2-tomato—65%. Data are mean ± SD, *** p < 0.001, n.s.: non-significant (one-way ANOVA with Tukey’s post hoc test for n = 3 experiments with N > 20 host embryos per treatment group per experiment). (I,J) Quantification of brain morphology defects in stage 45 tadpoles exposed to nicotine and receiving Hcn2-WT+tomato mRNA expressing tissue transplant. The tadpoles were either sorted by the size of the transplant (I) or location of transplant (J) based on the tomato signal (red) at stage 45. Percentage of tadpoles with brain defects for each experimental group are: Large—27%, Small—83%, Fin—81%, and Near neural—0%. Data pooled from n = 3 independent experiments are represented as mean with χ 2 squared test for differences in proportions, **** p < 0.0001, ** p < 0.01.

Figure 7

Non-local exposure to Lamotrigine and Gabapentin (HCN channel agonist) rescues nicotine-induced brain morphology defects in Xenopus embryos. (A—F) Representative images of stage 45 tadpoles. Control (untreated and uninjected) or nicotine-treated tadpoles with or without treatment with lamotrigine (LT, stage 10–35) or gabapentin (GP, stage 10–35). Blue arrowheads indicate intact nostrils, orange brackets indicate intact forebrain (FB), yellow brackets indicate intact midbrain (MB), cyan brackets indicate intact hindbrain (HB), and magenta arrowheads indicate severe brain morphology defects. (G,H) Quantification of stage 45 tadpole brain morphology defects under the indicated conditions for lamotrigine (LT; G ) or gabapentin (GP; H ). Percentage of tadpoles with brain defects for each experimental group are: (G) Controls—5%, Nicotine—67%, Nicotine+LT (St10–35)—15%, Nicotine+LT (St25–35)—10%, and LT(St 10–35)—2%; ( H ) Controls—7%, Nicotine—68%, Nicotine+GP (St10–35)—23%, Nicotine+GP(St25–35)—16%, and GP(St 10–35)—11%. Data are mean ± SD, *** p < 0.001, n.s.: non-significant (one-way ANOVA with Tukey’s post hoc test for n = 3 independent experiments with N > 50 embryos per treatment group per experiment).

Figure 8

Lamotrigine and Gabapentin restore the brain size relation to anterior head shape in nicotine-exposed embryos. (A–D) Morphometrics canonical variate analysis of brain size in proportion to head shape of stage 45 tadpoles. Representative image of a stage 45 control tadpole (A) illustrating the seven landmarks used in this analysis. (B) Canonical variate analysis, showing confidence ellipses for means at a 0.95 probability of shape data. Confidence ellipses are colored to correspond with treatment as indicated. Lamotrigine and gabapentin treatments were from stage 10–35. N > 10 for each group. Procrustes distances: Control vs. nicotine = 0.12, control vs. nicotine+lamotrigine = 0.04, control vs. nicotine+gabapentin = 0.06. ANOVA of centroid shape between the controls, nicotine+lamotrigine, and nicotine+gabapentin in relation to nicotine treatment confirmed significant differences between the groups ( F = 8.2, p < 0.0001). (C,D) Canonical variate axis legend showing the movement of each of the seven landmarks. Each ball represents the landmark as indicated by the number and the accompanying stick represents the direction and extent of movement of that particular landmark.

Figure 9

Lamotrigine and Gabapentin restore neural development membrane voltage prepattern in nicotine-exposed embryos. (A–D) Representative CC2-DMPE membrane voltage reporter dye images of stage ~15 Xenopus embryos: Control (untreated and uninjected) and nicotine-treated embryos with or without lamotrigine (stage 10 onwards) or gabapentin (stage 10 onwards) treatment. Solid yellow arrows indicate characteristic hyperpolarization in the neural plate as previously reported {{cite key="Pai_et_al__2015b" text="Pai et al., 2015b"}} , 2018. Hollow yellow arrows indicate significantly reduced signal (depolarization) within the neural plate in comparison to controls. Magenta arrows indicate significantly enhanced hyperpolarization in the neural plate compared to controls. (E,F) Quantification of fluorescence from CC2-DMPE images of stage ~15 Xenopus embryos along with electrophysiology-based membrane voltage approximations [as previously reported in references {{cite key="Pai_et_al__2015b" text="Pai et al., 2015b"}} , 2018] for the indicated conditions (LT-lamotrigine, GP-gabapentin). (E) Quantification obtained along the magenta dotted line indicated in the illustration. (F) Quantification at the point of intersection of the magenta and black dotted line indicated in the illustration. Data represented as mean ± SD, ** p < 0.01, **** p < 0.0001 (one-way ANOVA with Tukey’s post hoc test for N > 10 embryos for each treatment group at each point of the indicated spatial distance).

Transplants were performed as previously described {{cite key="Viczian_and_Zuber_2010" text="Viczian and Zuber, 2010"}}. Animal caps were excised from tdTomato-expressing stage 9 donors in 0.75× MMR and were allowed to heal overnight in 0.75× MMR at 14°C. Sibling uninjected host embryos were treated with nicotine (0.1 ml/ml) beginning stage 10 and incubated overnight at 14°C. At stage 13, the vitelline membranes of nicotine-exposed recipient embryos were removed in 0.1× MMR+nicotine (0.1 mg/ml). A small square piece of tissue was removed from the flank of the recipient, taking care that the excision was only superficial, not exposing the body cavity of the embryo to the external medium. The donor animal cap was cut in half and placed into the recipient at the excision site. The recipient embryos were then carefully placed in agarose molds submerged in 0.1× MMR with nicotine (0.1 mg/ml). The molds hold the graft in place and allow the embryo to heal. Embryos were allowed to heal for 4–8 h, then washed and placed in fresh 0.1× MMR with nicotine at 14°C overnight. Embryos were then cultured at 18°C until analyzed.

Animals injected with β-galactosidase (β-gal) mRNA were fixed (30 min in MEMFA at RT) at the relevant stages, washed twice in PBS with 2 mM MgCl 2 , and stained with X-gal (Roche Applied Sciences, Indianapolis, IN, USA) staining solution at 37°C for 3 h. Tadpoles were then rinsed three times in PBS followed by dehydration through sequential in incubation in 25%, 50%, 75%, and 100% methanol. Tadpoles were then incubated in 30% H 2 O 2 in methanol overnight for bleaching. Tadpoles were then washed in 100% methanol sequentially rehydrated to PBS and imaged.

Agarose sectioning was performed as previously described {{cite key="Blackiston_et_al__2010b" text="Blackiston et al., 2010b"}}. Briefly, stage 45 tadpoles were fixed for 2 days in MEMFA {{cite key="Sive_et_al__2000" text="Sive et al., 2000"}}, washed in PBT, dehydrated in methanol, rehydrated back in PBT, embedded in 4% agarose and sectioned at 100 μm using a Leica vibratome, followed by hematoxylin and eosin staining.

Statistical analyses were performed using GraphPad Prism7. At least three independent experiments were conducted with N > 50 embryos for each treatment group, with embryos collected from multiple animals across independent clutches. Data were analyzed by t -test (for two groups) or ANOVA (for more than two groups, with Tukey’s multiple comparison test) as indicated with each experiment.

All data generated or analyzed during this study are included in this article and Supplementary Material is available from the corresponding author upon request.

## Results

### Overexpression of HCN2 in Both Local (Neural) and Distant (Ventral) Tissue Rescues/Protects Nicotine Exposure-Induced Brain Defects

To test whether HCN2 expression in local or non-local tissues can rescue nicotine-induced brain defects, we injected Hcn2-WT mRNA into precursors of the brain [dorsal blastomeres {{cite key="Moody_2018" text="Moody, 2018"}}] or ventral tissues (ventral blastomeres) at four-cell stage followed by exposure of Xenopus embryos to nicotine {{cite key="Pai_et_al__2018" text="Pai et al., 2018"}}. Untreated, uninjected embryos and untreated, Hcn2-DN (Dominant Negative) mRNA-injected embryos were used as controls. We injected mRNA at the four-cell stage, using the fate map distinguishing dorsal from ventral precursors to establish the first proof-of-principle of long-range activity. To optimize the likelihood of efficient rescue, we sought to target either the whole neural plate region or equivalently a large portion of the non-neural region to achieve the maximum demonstration of long-range repair. Co-injection of lineage tracer β-galactosidase mRNA validated our targeting of neural and non-neural regions ( Figures 1A–D ). Brain morphology was evaluated at stage 45 ( Figures 1E–Q ). Tadpoles from control embryos exhibited correctly patterned {{cite key="Pratt_and_Khakhalin_2013" text="Pratt and Khakhalin, 2013"}} brain tissue ( Figures 1E,K,N,Q ). Nicotine exposure caused an increased incidence of abnormal brain morphology (59% tadpoles with brain defects) in comparison to controls (7% tadpoles with brain defects; Figures 1F,L,O,Q ). Phenotypes included the absence of nostrils, absence of forebrain, absence of forebrain and midbrain, truncated and mispatterned nostrils, forebrain, and midbrain. Eye development was also affected, resulting in absent or incompletely formed eyes {{cite key="Pai_et_al__2012a" text="Pai et al., 2012a"}}. The average distribution of these phenotypes in nicotine-exposed tadpoles is listed in Supplementary Table S1 . In contrast, embryos with dorsal blastomere (neural) Hcn2-WT mRNA injection showed significant rescue or protection of nicotine-induced abnormal brain morphology (27% tadpoles with brain defects), with a large scale brain patterning similar to that of controls ( Figures 1H,Q ). Embryos with only dorsal Hcn2-WT mRNA injection (no nicotine exposure) were not significantly different from the controls (5% tadpoles with brain defects; Figures 1G,Q ). Thus, overexpression of HCN2-WT channels in neural tissue is able to significantly counteract the teratogenic effects of nicotine exposure on brain patterning.

Remarkably, embryos with Hcn2-WT mRNA injected into ventral blastomeres (non-neural precursors, distant from the brain) also showed a near-complete rescue/protection of brain morphology (16% tadpoles with brain defects) with large-scale brain patterning similar to controls ( Figures 1J,M,P,Q ). Embryos with only ventral blastomere Hcn2-WT mRNA injection (no nicotine exposure) were not significantly different from the controls (6% tadpoles with brain defects; Figures 1I,Q ), confirming that HCN2-WT expression in ventral tissues does not harm normal development. Thus, overexpression of HCN2-WT channels in non-CNS tissues can significantly counteract the teratogenic effects of nicotine exposure on brain patterning.

To quantify brain morphology, we used geometric morphometrics at stage 45 {{cite key="Webster_and_Sheets_2010" text="Webster and Sheets, 2010"}} Figure 2. Landmarks were chosen based on transition points between different brain regions and lateral and anterior outermost points of the head ( Figure 2A ) and recorded for tadpoles for each of the controls, nicotine, nicotine + dorsal (local/within neural tissue) Hcn2-WT mRNA, and nicotine + ventral (non-local/within non-neural tissue) Hcn2-WT mRNA. Canonical variate analyses with Procrustes distances between each of the groups quantitatively revealed changes in the length of the brain relative to head shape between treatment conditions ( Figure 2B ) and the direction of changes in shape ( Figures 2C,D ). Control and nicotine + dorsal-HCN2-WT embryos were not significantly different in shape, but both were significantly different from nicotine-exposed embryos ( Figure 2B ). Also, control and nicotine + ventral-HCN2-WT embryos were not significantly different in shape ( Figure 2B ), but both were significantly different from nicotine-exposed embryos. Thus, both dorsal (local, within neural tissue) or ventral (non-local, in non-neural tissue) Hcn2-WT mRNA microinjections protect or rescue brain morphology to the wild-type state despite nicotine exposure.

### Both Local (Neural) and Distant (Ventral) HCN2 Restores Normal Expression of Neural Marker Genes

To gain insight into the molecular mechanisms and determine whether local (neural) and distant (ventral) HCN2 channel interventions affect the known brain patterning transcriptional regulators, we analyzed the expression of canonical factors otx2 forebrain and midbrain {{cite key="Acampora_et_al__1995" text="Acampora et al., 1995"}} and xbf1 forebrain {{cite key="Bourguignon_et_al__1998" text="Bourguignon et al., 1998"}}. Embryos were analyzed at stage 25 by in situ hybridization ( Figure 3 ). Nicotine-exposed embryos showed significantly reduced expression of otx2 (both in area and intensity; Figure 3C ) and reduced or mispatterned xbf1 expression ( Figure 3D ) compared to controls (uninjected and untreated embryos; Figures 3I,J ). Crucially, both dorsal blastomere (local/neural) and ventral blastomere (distant) Hcn2-WT mRNA-injected embryos showed normal otx2 and xbf1 expression ( Figures 3E–J ). Thus, both neural and distal HCN2 channel misexpression induces correction of otx2 and xbf1 expression despite nicotine exposure, suggesting that the action of the bioelectric repair functions upstream of these early brain patterning genes.

### Overexpression of HCN2 in Both Local (Neural) and Distant (Ventral) Tissue Restores Normal Membrane Voltage Prepattern of Nicotine-Treated Embryos

To elucidate the biophysical mechanism by which HCN2 overexpression induced corrective changes in brain gene expression, we characterized the effect of nicotine and Hcn2 microinjections on the endogenous bioelectric prepattern (distribution of resting potentials) known to be a critical regulator of the neural transcription factors and brain patterning {{cite key="Pai_et_al__2015b" text="Pai et al., 2015b"}}. We evaluated embryos between stages 15–17 using a combination of in vivo imaging, voltage reporter dyes {{cite key="Adams_and_Levin_2012" text="Adams and Levin, 2012"}}, and whole-cell membrane voltage recordings {{cite key="Pai_et_al__2015b" text="Pai et al., 2015b"}} Figure 4. Whole-cell electrophysiological recordings of membrane voltage from neural plate cells and flanking ectodermal cells were used as calibration points for the voltage reporter dye images, and the fluorescence intensities were analyzed against these calibration points to approximate membrane voltages at different points within the developing embryos ( Figure 4 ).

Nicotine-treated embryos showed a significantly depolarized neural resting membrane potential (depolarized by ~30 mV) in comparison to controls (uninjected and untreated embryos; Figures 4A,B,G,H ). Hcn2-WT mRNA injected embryos (either dorsal or ventral microinjections) were not significantly different from the controls ( Figures 4A,C,E,G,H ). Interestingly, nicotine-exposed embryos that were injected with Hcn2-WT mRNA, either dorsally or ventrally, both showed restored neural plate hyperpolarization in comparison to nicotine-only treated embryos ( Figures 4A,B,D,F,G,H ). Thus, both local (neural) and distant (ventral) HCN2 channel expression restores the correct neural membrane voltage prepattern despite the presence of nicotine. We conclude that bioelectric changes induced in a distant region of the embryo can affect the bioelectric prepattern of the nascent brain and that ventral HCN2 injections are inducing repair by correcting the nicotine-mediated disruption of the neural plate bioelectric prepattern.

### Model of Distant HCN2-Mediated Correction of Membrane Voltage Prepattern Disruption

How does altering the electrophysiological properties of distant cells (HCN2 misexpression in ventral regions) correct the membrane voltage prepattern in the anterior neural plate? Cell-cell connections across tissues can drive highly complex, non-intuitive, spatiotemporal changes in membrane voltage patterns that are best understood via simulations {{cite key="Cervera_et_al__2015" text="Cervera et al., 2015"}} , 2016a , b , 2018 {{cite key="Pietak_and_Levin_2016" text="Pietak and Levin, 2016"}} , 2017 {{cite key="Brodsky_and_Levin_2018" text="Brodsky and Levin, 2018"}}. Hence, we formulated a minimal computational physiological model of spatial membrane voltage patterns to understand long-range rescue/protection by distant ion channel misexpression ( Supplementary Material and Figure 5 ). This model incorporated both, past results {{cite key="Pai_et_al__2015a" text="Pai et al., 2015a"}} , b , 2018 and the novel data reported here ( Figures 1 – 4 ). This model focused specifically on the membrane voltage dynamics, not restricting absolute tissue size or timescale: the objective was specifically to understand non-cell-autonomous membrane voltage propagation. We then extracted from this model specific predictions for experimental membrane voltage perturbations that should or should not be successful in reversing or preventing nicotine-induced brain defects.

The key experimental results on which this model is formulated are as follows. Beginning neurulation the neural plate cells are significantly hyperpolarized in comparison to the surrounding depolarized ectodermal cells {{cite key="Pai_et_al__2015a" text="Pai et al., 2015a"}} , b , 2018. We found that it is not the individual ion fluxes (such as Na + or K + flux) but the membrane voltage of these cells that regulate embryonic patterning {{cite key="Pai_et_al__2012a" text="Pai et al., 2012a"}} , 2015b. In the case of brain patterning, we found that it is not the absolute values of membrane voltage but the contrast/difference in membrane voltage pattern between neural plate and ectoderm that is crucial for proper brain patterning {{cite key="Pai_et_al__2015b" text="Pai et al., 2015b"}}. Eliminating this contrast/difference results in serious brain defects irrespective of the absolute membrane voltage of any given tissue. These membrane voltage patterns act locally and over long-range to control key cell behaviors such as proliferation and apoptosis during brain patterning {{cite key="Pai_et_al__2015a" text="Pai et al., 2015a"}} , b. Also, these membrane voltage signals are transduced through GJs and regulate canonical gene regulatory networks and biochemical signals orchestrating brain patterning {{cite key="Pai_et_al__2015b" text="Pai et al., 2015b"}}. Lastly, these membrane voltage patterns are altered during many developmental brain deformities and these deformities can be corrected by precise modulation of these membrane voltage patterns {{cite key="Pai_et_al__2015b" text="Pai et al., 2015b"}} , 2018.

In our model ( Supplementary Material ), complex developmental membrane voltage patterning is depicted at the multicellular level in cell ensembles. We used an equivalent circuit strategy, sufficient to qualitatively reproduce the observed behavior of the importance of contrast (difference) of membrane voltage patterns during brain patterning as described above and shown in the results of this manuscript {{cite key="Pai_et_al__2015b" text="Pai et al., 2015b"}} , 2018 and Figures 1 – 4. Since individual ion fluxes are important due to their contribution to overall V mem , a single cell’s membrane voltage is represented as controlled by two counteracting voltage-gated ion channel aggregates of maximum conductances G pol and G dep. G pol is regarded as an effective sum of channels that promote the polarized ( pol ) cell state while G dep is regarded as an effective sum of channels that promote the depolarized ( dep ) state. A key characteristic of our approach is that the single-cell state can be modulated at the ensemble level because of the coupling of a given cell with the neighboring cells {{cite key="Cervera_et_al__2016b" text="Cervera et al., 2016b"}} , 2018 , 2019. This coupling is allowed by the intercellular gap junction conductance G ij that permits the transfer of ionic currents and signaling molecules between two adjacent cells {{cite key="Cervera_et_al__2016b" text="Cervera et al., 2016b"}} , 2018 , 2019. Such gap-junction connections between embryonic cells are crucial for proper embryonic tissue patterning {{cite key="Spray_et_al__1981" text="Spray et al., 1981"}} {{cite key="Warner_1985" text="Warner, 1985"}} {{cite key="Pai_et_al__2015b" text="Pai et al., 2015b"}} {{cite key="Mathews_and_Levin_2017" text="Mathews and Levin, 2017"}}.

In the multicellular ensemble, the membrane voltage states are modulated by: (1) the relative values of the single-cell channel conductances G pol and G dep promoting the polarized and depolarized cell states, respectively; (2) the relative values of the maximum intercellular GJ conductance G 0 and the single-cell conductances of the connected cells; (3) the relative size and proximity of the polarized dorsal region (representing the polarized neural tube) and the polarized tissue patch (representing the HCN2-expressing non-neural tissue) that is created within the depolarized non-neural region. A limitation of our approach is that external actions should also produce additional diffusion-reaction processes characterized by experimental transient times much higher than those obtained with purely electrical mechanisms, as previously explained {{cite key="Cervera_et_al__2016b" text="Cervera et al., 2016b"}} , 2018. The results of Figure 5 concern only the steady-state system states. Besides, the particular current-voltage curves of all ion channels and gap-junctions used are also shown in the respective Supplementary Figures S1 – S3 of Supplementary Material .

Our goal was not to construct a maximally-realistic simulation of the Xenopus neural tube but to identify the key drivers of this developmental physiology and understand whether and how HCN channels can underlie the propagation of resting potential changes over long distances in developing tissue. The concerted action of the HCN2 channels is simulated by an effective inward-rectifying conductance which opens to cations at hyperpolarized potentials {{cite key="Biel_et_al__2009" text="Biel et al., 2009"}} {{cite key="Benarroch_2013" text="Benarroch, 2013"}}. For strongly depolarized cells, however, this channel closes giving an almost zero residual conductance. However, given the ionic gradients in Xenopus cells high intracellular Na + and K + ({{cite key="Gillespie_1983" text="Gillespie, 1983"}} in comparison to external media), the resulting effective channel acts to polarize rather than to depolarize the Xenopus cells {{cite key="Pai_et_al__2018" text="Pai et al., 2018"}}. We qualitatively described the membrane voltage states of the cells in two generic dorsal (neural) and ventral (non-neural) regions within this multicellular ensemble.

The control case ( Figure 5A ) represents the endogenous physiological condition. The neural region is marked by the circle and the rest represents the non-neural region of the embryo. Differences in the baseline levels of the G pol and G dep conductances of the cells within these regions result in a hyperpolarized neural plate region (−55 mV) in comparison to the rest of the embryo (−5 mV; Supplementary Material ). This pattern is consistent with the observed membrane voltage patterns in Xenopus embryos Figure 4 and in {{cite key="Pai_et_al__2015b" text="Pai et al., 2015b"}}. Figure 5B corresponds to the depolarization of the neural plate due to nicotine-exposure. The depolarizing effect of nicotine is simulated by lowering the conductance G pol in the neural region, which prevents this neural region from reaching the polarized state of Figure 5A {{cite key="Pai_et_al__2015b" text="Pai et al., 2015b"}} Supplementary Material. The nicotine-exposed multicellular ensemble is then used to test the effect of externally introducing the HCN2 channel in the patch of the non-neural region.

The HCN2 channel misexpression in the non-neural tissue was simulated by increasing the context-specific conductance G pol in the small patch of tissue ( Figures 5C–F ). Remarkably, the ectopic hyperpolarized patch could repolarize the neural region at a distance ( Figure 5C ). However, this neural repolarization did not occur if the polarized patch was too small ( Figures 5C,D ) or was placed too far away ( Figures 5E,F ). Thus, three key predictions arise from the simulations: (1) a patch of HCN2-expressing cells in the non-neural tissue should be able to restore the membrane voltage patterns in the neural plate of nicotine-exposed Xenopus embryos; (2) if the patch of HCN2-expressing cells is small, it should fail to rescue membrane voltage patterns in this neural plate of nicotine-exposed Xenopus embryos; and (3) the patch of HCN2-expressing cells needs to be sufficiently close to the neural plate to rescue the membrane voltage patterns in the nicotine-exposed Xenopus embryos. This model reveals the minimal aspects necessary for long-range bioelectric influence propagation; it explains the ability of HCN2 expression in remote regions to influence the membrane voltage of anterior neural tissues ( Figure 4 ).

### Ectopic HCN2-Expressing Transplants Induce Repair of Nicotine-Induced Defects

To test the model’s predictions and to determine whether HCN2’s repairing activity could operate if it was not present during the very early stages of development, we developed a tissue transplant assay ( Figure 6A ). We microinjected either Hcn2-WT mRNA or Hcn2-DN (dominant-negative) mRNA, with a fluorescent lineage tracer Tomato mRNA ( Figure 6A , red), into donor embryos at the one-cell stage. The animal caps from donor embryos were excised and transplanted into the flank of age-matched (stage 13) nicotine-exposed host embryos (see methods for details). The embryos were allowed to heal and develop to stage 45, and brain morphology was evaluated ( Figures 6B–J ). This transplant assay allowed us to cleanly test the effects of an ectopic patch of HCN2-expressing cells at a well-defined point in developmental time and location.

Control (uninjected, untreated, un-transplanted) tadpoles had correctly patterned brain tissue {{cite key="Pratt_and_Khakhalin_2013" text="Pratt and Khakhalin, 2013"}}, with well-formed nostrils, olfactory bulbs/forebrain, midbrain, and hindbrain ( Figure 6B ). Nicotine exposure induced a significant increase in the incidence of brain defects (58% tadpoles with brain defects) in comparison to controls (5% tadpoles with brain defects; Figures 6C,H ). Strikingly, nicotine-exposed embryos with Hcn2-WT -expressing transplants (appearing in the somatic ventral region; Figure 6E ) showed a significant rescue of brain defects (22% tadpoles with brain defects; Figures 6D,E,H ). In contrast, the nicotine-exposed embryos with Hcn2-DN- or tomato -only expressing transplants caused no rescue (65% and 59% tadpoles with brain defects, respectively; Figures 6F–H ). We conclude that HCN2-WT channel-expressing transplanted donor tissue induces repair of brain morphology defects at a distance and that this rescue is still effective when begun at stage 13. This result also validates the model’s prediction that HCN2-expressing cells in non-neural tissues should be able to rescue nicotine-induced abnormal brain morphology.

Next, we sorted the nicotine-exposed tadpoles that received Hcn2-WT+tomato mRNA transplants based on the size of the red fluorescent tomato patch and assessed the degree of rescue. Nicotine-exposed embryos that received large transplants showed a significantly better rescue (27% tadpoles with brain defects) than the nicotine-exposed embryos that received small transplants (83% tadpoles with brain defects; Figure 6I ). This result validates the theoretical prediction that larger patches of HCN2-expressing cells in non-neural tissues should rescue nicotine-induced brain defects better than smaller patches of HCN2-expressing cells.

Analogously, we sorted the nicotine-exposed tadpoles that received Hcn2-WT + tomato mRNA tissue transplants based on the location of transplant (either in the fin tissue far away from CNS or in tissues close to CNS). Interestingly, nicotine-exposed embryos that received transplants near the CNS showed better rescue (0% tadpoles with brain defects) than those that received transplants in the fin region (81% tadpoles with brain defects; Figure 6J ). This result agrees with the prediction that a patch of HCN2-expressing cells closer to the neural tissue should rescue nicotine-induced brain defects better than the patch of HCN2-expressing cells that are farther away from the neural tissue.

### Endogenous HCN2 Channel Activators Rescue Nicotine-Induced Brain Defects Even After Delayed Treatment

The induction of improvements in brain morphogenesis by transplants occurring well after teratogen exposure revealed that the effect is not simply prevention but also repair. To confirm this and establish a strategy that does not require tissue transplants, we next turned to human-approved ion channel activating drugs. To discover whether small molecule activation of endogenous HCN2 channels would be sufficient to rescue nicotine-induced brain defects, we used two well-known HCN channel activators: lamotrigine (LT) and gabapentin GP {{cite key="Poolos_et_al__2002" text="Poolos et al., 2002"}} {{cite key="Surges_et_al__2003" text="Surges et al., 2003"}} {{cite key="Postea_and_Biel_2011" text="Postea and Biel, 2011"}} {{cite key="Brennan_et_al__2016" text="Brennan et al., 2016"}}. While these drugs may have additional targets besides HCN, we used these reagents not to prove the involvement of HCN2 which we have already shown using highly specific molecular-genetic reagents Figures 1 , 6 {{cite key="Pai_et_al__2018" text="Pai et al., 2018"}}, but to determine whether a small molecule agent that activates native HCN2 channels at later stages is sufficient to overcome teratogen exposure. Much higher concentrations of these drugs than the ones used in this study could affect development adversely. However, we found and used a non-toxic dose of these drugs where the main effect is an improvement of developmental outcomes.

Xenopus embryos were exposed to nicotine (stages 10–35), and then either concurrently (stage 10–35) or after a delay (stage 25–35), treated with lamotrigine or gabapentin. Untreated embryos and only lamotrigine- or gabapentin-treated embryos served as respective controls. The embryos were allowed to develop to stage 45, and brain morphology was evaluated ( Figure 7 ). Control tadpoles had correctly patterned brain tissue, with well-formed nostrils, olfactory bulbs/forebrain, midbrain, and hindbrain ( Figure 7A ), while nicotine exposure caused brain defects (67% and 68% tadpoles with brain defects, respectively) in comparison to controls (5% and 8% tadpoles with brain defects, respectively; Figures 7B,G,H ). Concurrent lamotrigine or gabapentin treatment showed a significant rescue (15% and 23% tadpoles with brain defects, respectively) of nicotine-induced defects ( Figures 7D–H ). Similarly, delayed treatment with lamotrigine and gabapentin showed significant rescue (only 10% and 16% tadpoles with brain defects, respectively) of the brain defects ( Figures 7G,H ). Lamotrigine- and gabapentin-only treated tadpoles showed no difference in brain morphology (2% and 11% tadpoles with brain defects, respectively) compared to controls (5% and 8% tadpoles with brain defects, respectively; Figures 7A,C,E,G,H ), showing that these drugs alone do not impair brain development.

To quantify brain morphology, we used geometric morphometrics {{cite key="Webster_and_Sheets_2010" text="Webster and Sheets, 2010"}} Figure 8. Landmarks were chosen based on transition points between different brain regions and lateral and anterior outermost points of the head at stage 45 ( Figure 8A ), and measurements were recorded for N > 10 tadpoles for each of the following conditions: controls, nicotine, nicotine+lamotrigine, and nicotine+gabapentin. Canonical variate analyses ( Figure 8B ) were run on the data set, with Procrustes distances measured between each of the groups quantitatively revealing changes in the length of the brain relative to the head shape across treatment conditions ( Figures 8B–D ). Control, nicotine+lamotrigine, and nicotine+gabapentin embryos were not significantly different in shape ( Figure 8B , orange, blue, and cyan ellipses), but were significantly different from nicotine-exposed embryos (magenta ellipse). Thus, quantitative shape analysis reveals that the treatment of nicotine-exposed embryos with lamotrigine or gabapentin well after initial teratogen exposure rescues nicotine-induced brain defects to near wild-type.

### Lamotrigine and Gabapentin Treatments Restore Normal Membrane Voltage Prepattern of the Nascent Brain in Nicotine-Treated Embryos

To determine how lamotrigine or gabapentin rescue brain defects, we next tested the hypothesis that they restore the endogenous neural plate membrane voltage prepattern required for brain patterning {{cite key="Pai_et_al__2015b" text="Pai et al., 2015b"}}. by evaluating resting potential distributions in embryos treated from stage 10 ( Figure 9 ). Nicotine-treated embryos showed a significantly depolarized potential (by ~28 mV) vs. controls ( Figures 9A,B,E,F ). In contrast, nicotine-exposed embryos treated with lamotrigine or gabapentin showed a significantly hyperpolarized neural plate (by ~33 mV) compared to controls ( Figures 9C–F ). Thus, both lamotrigine and gabapentin hyperpolarize the neural plate membrane voltage prepattern despite the presence of nicotine, revealing that these compounds repair brain morphology in the same way as does HCN2 overexpression.

### Lamotrigine and Gabapentin Restore Associative Learning in Nicotine-Exposed Tadpoles

We next assayed the prospects for the functional rescue of behavioral performance. Using an automated behavior analysis platform {{cite key="Blackiston_et_al__2010a" text="Blackiston et al., 2010a"}} Figure 10A, a tadpole can be trained to avoid a moving red light, enabling quantification of cognitive performance ( Figure 10B ). A tadpole was classified as “having learned” if its preference for red light dropped below 40% of time spent in red light, averaged across the final three probe sessions of the experiment. This approach has been successfully used to quantitatively evaluate brain function and learning performance under surgical, pharmacological, and genetic manipulations {{cite key="Blackiston_and_Levin_2013a" text="Blackiston and Levin, 2013a"}} , b {{cite key="Blackiston_et_al__2017" text="Blackiston et al., 2017"}}.

Figure 10

HCN2 channels (local and distant) and HCN2 channel agonists restore associative learning capacity in nicotine-exposed embryos. Associative learning analysis for stage 45–50 tadpoles with indicated treatments. Lamotrigine (LT, stages 10–35) or gabapentin (GP, stages 10–35). (A) The training regime in the behavior analysis machine consisting of an innate preference test, a training phase (acquisition), a rest period, and a learning probe. Automated software executed a training cycle where animals received a shock when occupying the red half of the arena. Training, rest, and testing sessions were repeated a total of six times across the trial. (B) Quantification of time spent by each tadpole in the red-lit area during the final testing probe for each of the indicated treatments. Percentage of time spent by each tadpole in red light for each experimental group are Controls—24%, Nicotine—60%, Nicotine+HCN2-WT 2/4 dorsal—32%, Nicotine+HCN2-WT 2/4 ventral—27%, Nicotine+LT—28%, and Nicotine+GP—24%. Data represented as mean ± SD, *** p < 0.001, n.s.: non-significant (one-way ANOVA with Tukey’s post hoc test for N > 20 tadpoles for each treatment group).

Forty percent of nicotine-exposed animals showed no obvious motor problems or movement abnormalities, and only these were tested in the learning assay. Morphologically normal nicotine-exposed tadpoles failed to learn to avoid red light with overall ~60% of the time spent in red light ( Figure 10B ). In comparison, control tadpoles learned to avoid red light with overall only ~24% of time spent in red light ( Figure 10B ). However, nicotine-exposed embryos receiving dorsal (local/neural) or ventral (distant/non-neural) Hcn2-WT mRNA at the four-cell stage showed significant improvement in learning ability with overall only ~32% and ~27%, respectively, of time spent in red light ( Figure 10B ). Similarly, nicotine-exposed embryos treated with lamotrigine (stage 10–35) or gabapentin (stage 10–35) also showed significant improvement in learning ability with overall only ~28% and ~24%, respectively, of time spent in red light ( Figure 10B ). Thus, both local (neural) and distant (non-neural) overexpression of HCN2 channels, as well as drug-based activation of native channels, restore cognitive learning abilities in nicotine-exposed tadpoles.

## Discussion

A specific spatial distribution of resting potential is an endogenous prepattern necessary for normal brain development; moreover, externally enforcing this pattern restores brain pattern despite a range of genetic, chemical, and mechanical insults {{cite key="Pai_et_al__2015a" text="Pai et al., 2015a"}} , b , 2018 {{cite key="Herrera_Rincon_et_al__2017" text="Herrera-Rincon et al., 2017"}}. Changes in bioelectric state are transduced by gap-junctions and calcium flux and regulate key brain patterning transcription factors {{cite key="Pai_et_al__2015a" text="Pai et al., 2015a"}} , b. Previously we showed that the classic neuroteratogen nicotine {{cite key="Slotkin_et_al__2005" text="Slotkin et al., 2005"}} {{cite key="Huizink_and_Mulder_2006" text="Huizink and Mulder, 2006"}} {{cite key="Slotkin_2008" text="Slotkin, 2008"}} {{cite key="Velazquez_Ulloa_2017" text="Velazquez-Ulloa, 2017"}} induced brain morphology defects by disrupting these bioelectric prepatterns and presented a detailed model of brain cell physiology and downstream gene expression changes {{cite key="Pai_et_al__2018" text="Pai et al., 2018"}}. Modulating these bioelectric patterns using HCN2 channel overexpression revealed the predicted amelioration of nicotine-induced brain defects. Overexpression of the HCN2 channel itself does not cause any phenotypic defects but instead corrects mild brain deformities seen in control embryos {{cite key="Pai_et_al__2018" text="Pai et al., 2018"}}. This effect of HCN2 is mainly due to their context-specific action, where the channels open only under hyperpolarizing conditions (−40 mV to −70 mV; neural plate) and remain closed in depolarized cells (non-neural ectoderm). Thus, HCN2 channels magnify the voltage differential between two cell fields (neural and non-neural). In areas where these differences are already strong (normal embryos) they have little effect because compartment boundaries are already set and the apposition of their distinct V mem already activates downstream mechanisms. However, in regions where boundaries have become significantly weakened (e.g., because of teratogens like nicotine), HCN2 increases the differential to normal levels, correcting morphogenesis {{cite key="Pai_et_al__2018" text="Pai et al., 2018"}}.

Here, we sought additional insight into endogenous bioelectric controls of brain development and established a proof-of-principle for regenerative medicine approaches, by tackling two key questions that remained open: (1) can patterning be controlled by bioelectric states of distant tissues; and (2) can a repair be induced by targeting native channels instead of over-expressing native HCN2. First, by targeting HCN2 mRNA to dorsal or ventral tissues, followed by marker analysis, physiological profiling, and morphometrics, we found that either local or long-range HCN2 overexpression can restore the normal voltage pattern, the expression of classic neural transcription factors otx 2 a nd xbf1 , and brain morphology—all of which are otherwise disrupted by nicotine exposure ( Figures 3 , 4 ). Our marker analysis revealed the bioelectric influence to operate upstream of the known regulators of brain size and shape ( Otx2, Xbf1 ), likely using the same transduction mechanisms we previously identified {{cite key="Pai_et_al__2015a" text="Pai et al., 2015a"}} , b , 2018. In the future, high-resolution analysis of HCN2 expression in individual blastomeres of 16 and 32 cell embryos could identify the smallest regions that are still sufficient for inducing repair.

How does distant (outside neural plate/non-CNS) HCN2 overexpression in nicotine-exposed embryos restore the membrane voltage pattern? As with many gene-regulatory circuits, membrane voltage control involves many complex (positive and negative) feedback loops, making it difficult to directly predict the time evolution of multicellular tissue (system-level) distributions of resting potentials {{cite key="Adams_and_Levin_2013" text="Adams and Levin, 2013"}} {{cite key="Levin_and_Martyniuk_2018" text="Levin and Martyniuk, 2018"}}; thus, computational modeling is helpful to understand the dynamics and possible behaviors of bioelectric tissues {{cite key="Cervera_et_al__2018" text="Cervera et al., 2018"}} {{cite key="Pietak_and_Levin_2018" text="Pietak and Levin, 2018"}}. We constructed a simulation to map spatial membrane voltage changes to analyze and understand the observed experimental results Supplementary Material {{cite key="Cervera_et_al__2016b" text="Cervera et al., 2016b"}} {{cite key="Cervera_et_al__2018" text="Cervera et al., 2018"}}.

The distant HCN2 overexpression was simulated as a patch of polarized cells in the non-neural region of nicotine-exposed embryos. This polarized patch of cells repolarizes the neural region in nicotine-exposed embryos via the known presence of intercellular gap-junction connections between the polarized patch and the neural region ( Figure 5 ). The patch polarization spreads mainly in the direction of the neural region because the bulk of the region ventral to the patch is depolarized and dynamically buffers against the spread of polarization in this region. A patch of sufficient size spreads polarization into the neural region, while small HCN2-expressing polarized patches fail to restore the neural membrane voltage ( Figure 5 ). The plasticity of Xenopus embryonic development allowed us to test the model’s predictions using embryonic transplant experiments ( Figure 6 ). An ectopic patch of HCN2 tissue transplanted onto nicotine-exposed embryos was sufficient to rescue the brain morphology, definitively confirming the non-cell-autonomous nature of the effect as well as other predictions of the model concerning size and distance of the patch. Our model explains the minimal dynamics necessary for the highly surprising finding that introducing a hyperpolarizing region on an embryo enables control of membrane voltage states (and downstream morphogenesis) in a different region.

Certainly, we do not rule out the possibility of additional biochemical, mechanical, or other signals such as exosomal communication {{cite key="Danilchik_and_Tumarkin_2017" text="Danilchik and Tumarkin, 2017"}}, electrically coupled nanotubes {{cite key="Wang_et_al__2010" text="Wang et al., 2010"}}, and/or cytonemes {{cite key="Danilchik_et_al__2013" text="Danilchik et al., 2013"}} {{cite key="Kornberg_and_Roy_2014" text="Kornberg and Roy, 2014"}} that might propagate the effects of distant membrane voltage changes into downstream effects in vivo . Because this simple equivalent circuit model is compatible with a variety of biological contexts (underlying channel profiles), such long-range propagating influences may be sought in other cases, for example in the propagation of bioelectric states during limb injury {{cite key="Busse_et_al__2018" text="Busse et al., 2018"}} or cancer {{cite key="Chernet_and_Levin_2014" text="Chernet and Levin, 2014"}} {{cite key="Chernet_et_al__2015" text="Chernet et al., 2015"}}. Moreover, it provides the minimal necessary condition to recapitulate such tissue propagation signals in synthetic bioengineering contexts {{cite key="McNamara_et_al__2016" text="McNamara et al., 2016"}} , 2018. Using the insights of such models, future efforts will focus on developing stimulation protocols to maximize the distance at which reparative effects can be induced in a target region in vivo .

Our data show that distant membrane voltage states can rescue brain patterning as long as they are close to neural tissue and are significantly large. These signals can regulate the transcription of key genes, likely due to small molecules or electric current propagating through gap junctions during this long-range communication. One of the remaining open questions concerns why some cells along with the path act as mere relays of information while other cells interpret this information and act because of their different transcriptional states. This is currently a major area of investigation, using synthetic minimal bioelectric tissues to understand how voltage boundaries form and how voltage differences are transduced to regulate downstream transcriptional responses {{cite key="Cervera_et_al__2018" text="Cervera et al., 2018"}} , 2016b {{cite key="McNamara_et_al__2018" text="McNamara et al., 2018"}} , 2020.

To explore the possibility that systemic, human-safe bioelectric drugs can be exploited for new strategies in regenerative medicine, we utilized two FDA-approved molecular activators of HCN channels: lamotrigine {{cite key="Goldsmith_et_al__2003" text="Goldsmith et al., 2003"}} {{cite key="Postea_and_Biel_2011" text="Postea and Biel, 2011"}} and gabapentin {{cite key="Surges_et_al__2003" text="Surges et al., 2003"}} {{cite key="Wiffen_et_al__2017" text="Wiffen et al., 2017"}}, both of which are in wide use in patients (Dolk et al., 2016 ). While these drugs may have additional targets besides HCN, our molecularly-specific experiments with HCN2 mRNA demonstrate that the HCN2 activation activity is sufficient to induce repair. While high doses of these compounds might affect development on their own, we show that it is possible to identify a dose where the main effect is to strengthen membrane voltage boundaries and rescue complex organogenesis. Both lamotrigine and gabapentin successfully rescued brain defects in nicotine-exposed embryos ( Figures 7 – 10 ). Importantly, we did not have to precisely target the drug exposure to a specific region or tissue of the embryo. Soaking the entire embryo in drug-containing media resulted in localized effects without requiring localized exposure, due to the sensitivity of HCN2 to local voltage conditions—it is a context-sensitive reagent having different effects on the membrane voltage of cells in the middle vs. surrounding of the neural tube.

It is possible that lamotrigine and gabapentin might also affect other HCN channels or indeed other ion translocators (e.g., inhibitors of Na + and Ca 2+ channels; Goldsmith et al., 2003 ; Eroglu et al., 2009 ); however, our data ( Figures 1 – 6 , Pai et al., 2018 ) show that HCN2 is sufficient to induce brain repair, while the drugs do not induce any defects on their own. Also, given the ionic gradients in Xenopus cells (high intracellular Na + and Ca 2+ (Gillespie, 1983 ) in comparison to external media), Na + and Ca 2+ channel opening would cause hyperpolarization, and hence the non-HCN action of drug (inhibition of Na + and Ca 2+ channels) would actually prevent the hyperpolarization we observed, further pointing towards HCN2 mediated action of these drugs. As numerous ion channel blockers and openers are already approved for human use for arrhythmias, epilepsy, etc., future efforts at identifying novel and more specific HCN2 drugs may be warranted, as part of a strategy to identify useful electroceuticals (Churchill et al., 2019 ).

Two other aspects should be noted. First, although the nicotine exposure started at stage 10, reparative drug treatment could be initiated after a significant delay (stage 25). We do not know the limit of the delay, but the ability to repair defects significantly later than teratogen exposure began is an attractive feature of this strategy. Second, the repair was not merely morphological but also functional. Remarkably, complex learning behavior can be restored by simple drug treatment, channel misexpression, or implant of HCN2-expressing cells, not requiring high-resolution spatiotemporally patterned manipulation ( Figure 10 ). Thus, a relatively simple bioelectric prepattern can initiate a complex downstream program of gene expression, tissue morphogenesis, and learning behavior ( Figure 11 ). The ability to rescue the function of such a complex, integrated organ, despite the presence of a potent teratogen, underscores the power of capitalizing on biophysical controls of developmental modules. Strategies taking advantage of bioelectric models of health and disease states, as well as the plethora of well-characterized ion channel drugs, could offer a new way to trigger complex patterning modules for applications in birth defects, regenerative medicine, cancer, and bioengineering.

Figure 11

Schematic model of bioelectric signaling in brain teratogenesis and long-range repair. (A) Our new data and those of previous studies (Pai et al., 2015b , 2018 ) show that the membrane voltage difference between the hyperpolarized neural plate and depolarized surrounding ectoderm is crucial for correct gene expression pattern, proper brain morphology, and normal learning behavior. (B) Embryonic nicotine exposure erases this crucial membrane voltage difference and leads to aberrant gene expression patterns, brain morphology defects, and impaired learning behavior. (C) Transplanting HCN2 channel tissue onto nicotine-exposed embryos is sufficient to restore the membrane voltage difference over long-range and rescue gene expression patterns, brain morphology defects and learning behavior in these animals.

## Statements

All data generated or analyzed during this study are included in this article and Supplementary Material is available from the corresponding author upon request.

All experiments were approved by the Tufts University Animal Research Committee (M2017-53) in accordance with the guide for care and use of laboratory animals.

VP performed experiments. VP and ML designed the experiments and interpreted the data. VW assisted with the geometric morphometric analysis and in situ hybridization assays. EL assisted in membrane voltage dye analysis. JC and SM designed and performed the simulations. VP and ML wrote the manuscript together.

We gratefully acknowledge the support of the Allen Discovery Center program through The Paul G. Allen Frontiers Group (12171), the Templeton World Charity Foundation (TWCF0089/AB55), and the National Institutes of Health (AR055993-01, AR061988), as well as the generous support of Judy Pagliuca. JC and SM acknowledge the support from the Ministerio de Ciencia, Innovación y Universidades (Spain), and the European Regional Development Funds (FEDER), project No. PGC2018-097359-B-I00.

We thank Erin Switzer, and Rakela Colon for Xenopus husbandry and general lab assistance, Dany Adams for help with microscopy, Douglas Blackiston for help with learning behavior assay and analysis, Valerie Schneider for otx2 anti-sense probe, Gerald Eagleson for xbf1 anti-sense probe, Nian-Qing Shi and Bin Ye for Hcn2-WT and Hcn2-DN constructs. We thank Jean-Francois Pare and Joan Lemire for assistance with the cloning of cDNAs into injection vectors PCS2. We thank Kelly McLaughlin and Joshua Finkelstein for their helpful suggestions and comments on the manuscript.

The authors declare that the research was conducted in the absence of any commercial or financial relationships that could be construed as a potential conflict of interest.

The Supplementary Material for this article can be found online at: https://www.frontiersin.org/articles/10.3389/fncel.2020.00136/full#supplementary-material .

The ion channel current ( I )–voltage ( V ) curves show the outward and inward-rectifier currents and the total current (central curve) as a function of the voltage V for two effective channels ( G ref = 1 nS; Cervera et al., 2014; Law and Levin, 2015; Cervera et al., 2018 ). (A) Two counteracting voltage gated channels and (B) a leakage channel counteracting a voltage-gated channel. The two stable ( outer filled circles ) and the unstable ( central hollow circle ) membrane potentials shown are particular values of the voltage V obtained from the condition of zero current, V mem = V ( I = 0). The stable values approximately correspond to the polarized and depolarized potentials assumed in these curves. In this model, the inward-rectifying channel of conductance G pol acts to fix the polarized potential E pol while the outward-rectifying channel (A) or the leakage channel (B) of conductance G dep favors the depolarized potential E dep , according to the approximate equation V mem = ( G pol E pol + G dep E dep )/( G pol + G dep ); see Cervera et al. (2014); Law and Levin (2015); Cervera et al. ( 2018 ) and references therein for details.

The voltage-gated conductances as a function of the cell potential (voltage) V .

Experimentally, the gap junction conductance G ij / G ref between two neighboring cells i and j follows a bell-shaped function of the difference V i – V j [ left , (A,C) ] which confers the intercellular plasticity [ right , (B,D) ] of the effective nodes in the multicellular ensemble. The curves show two high and low values of the maximum conductance G o scaled to the reference conductance G ref . This maximum intercellular conductance is attained when the two cells are at the same polarized ( red ) or depolarized ( blue ) potentials. In addition to this internal voltage gating affecting the conductance G ij , the maximum conductance G o could also be decreased by blocking the junction with external agents. The junction parameters are the potential V 0 that determines the width of the bell-shaped function usually employed to fit the experimental distribution of conductances and the residual conductance and G res (Spray et al., 1981 ; Cervera et al., 2018 ). The cases V 0 = 18 mV and G res = 0 (A) and V 0 = 12 mV and G res = 0.05 G o (C) are shown. The current-voltage curves of the junction [ right , (B,D) ] are obtained as the product I = G ij ( V i − V j ). These curves usually show a non-zero residual conductance [ right , (D) ] in the experimental range studied (Spray et al., 1981 ; Cervera et al., 2018 ).

Distribution of various phenotypes in nicotine-exposed embryos.

## References

- 1 Acampora D. Mazan S. Lallemand Y. Avantaggiato V. Maury M. Simeone A. et al . ( 1995 ). Forebrain and midbrain regions are deleted in Otx2−/− mutants due to a defective anterior neuroectoderm specification during gastrulation . Development 121 , 3279 – 3290 . Pubmed Abstract Google Scholar View reference in article

Acampora D. Mazan S. Lallemand Y. Avantaggiato V. Maury M. Simeone A. et al . ( 1995 ). Forebrain and midbrain regions are deleted in Otx2−/− mutants due to a defective anterior neuroectoderm specification during gastrulation . Development 121 , 3279 – 3290 .

- Pubmed Abstract

- Google Scholar

- View reference in article

- 2 Adams D. S. Levin M. ( 2012 ). Measuring resting membrane potential using the fluorescent voltage reporters DiBAC 4 (3) and CC2-DMPE . Cold Spring Harb. Protoc. 2012 , 459 – 464 . 10.1101/pdb.prot067702 Pubmed Abstract CrossRef Google Scholar View reference in article

Adams D. S. Levin M. ( 2012 ). Measuring resting membrane potential using the fluorescent voltage reporters DiBAC 4 (3) and CC2-DMPE . Cold Spring Harb. Protoc. 2012 , 459 – 464 . 10.1101/pdb.prot067702

- Pubmed Abstract

- CrossRef

- Google Scholar

- View reference in article

- 3 Adams D. S. Levin M. ( 2013 ). Endogenous voltage gradients as mediators of cell-cell communication: strategies for investigating bioelectrical signals during pattern formation . Cell Tissue Res. 352 , 95 – 122 . 10.1007/s00441-012-1329-4 Pubmed Abstract CrossRef Google Scholar View reference in article

Adams D. S. Levin M. ( 2013 ). Endogenous voltage gradients as mediators of cell-cell communication: strategies for investigating bioelectrical signals during pattern formation . Cell Tissue Res. 352 , 95 – 122 . 10.1007/s00441-012-1329-4

- Pubmed Abstract

- CrossRef

- Google Scholar

- View reference in article

- 4 Adams D. S. Uzel S. G. Akagi J. Wlodkowic D. Andreeva V. Yelick P. C. et al . ( 2016 ). Bioelectric signalling via potassium channels: a mechanism for craniofacial dysmorphogenesis in KCNJ2-associated andersen-tawil syndrome . J. Physiol. 594 , 3245 – 3270 . 10.1113/jp271930 Pubmed Abstract CrossRef Google Scholar View reference in article

Adams D. S. Uzel S. G. Akagi J. Wlodkowic D. Andreeva V. Yelick P. C. et al . ( 2016 ). Bioelectric signalling via potassium channels: a mechanism for craniofacial dysmorphogenesis in KCNJ2-associated andersen-tawil syndrome . J. Physiol. 594 , 3245 – 3270 . 10.1113/jp271930

- Pubmed Abstract

- CrossRef

- Google Scholar

- View reference in article

- 5 Aprea J. Calegari F. ( 2012 ). Bioelectric state and cell cycle control of Mammalian neural stem cells . Stem Cells Int. 2012 : 816049 . 10.1155/2012/816049 Pubmed Abstract CrossRef Google Scholar View reference in article

Aprea J. Calegari F. ( 2012 ). Bioelectric state and cell cycle control of Mammalian neural stem cells . Stem Cells Int. 2012 : 816049 . 10.1155/2012/816049

- Pubmed Abstract

- CrossRef

- Google Scholar

- View reference in article

- 6 Avila A. Nguyen L. Rigo J. M. ( 2013 ). Glycine receptors and brain development . Front. Cell. Neurosci. 7 : 184 . 10.3389/fncel.2013.00184 Pubmed Abstract CrossRef Google Scholar View reference in article

Avila A. Nguyen L. Rigo J. M. ( 2013 ). Glycine receptors and brain development . Front. Cell. Neurosci. 7 : 184 . 10.3389/fncel.2013.00184

- Pubmed Abstract

- CrossRef

- Google Scholar

- View reference in article

- 7 Aw S. Koster J. C. Pearson W. Nichols C. G. Shi N. Q. Carneiro K. et al . ( 2010 ). The ATP-sensitive K + -channel (K ATP ) controls early left-right patterning in Xenopus and chick embryos . Dev. Biol. 346 , 39 – 53 . 10.1016/j.ydbio.2010.07.011 Pubmed Abstract CrossRef Google Scholar View reference in article

Aw S. Koster J. C. Pearson W. Nichols C. G. Shi N. Q. Carneiro K. et al . ( 2010 ). The ATP-sensitive K + -channel (K ATP ) controls early left-right patterning in Xenopus and chick embryos . Dev. Biol. 346 , 39 – 53 . 10.1016/j.ydbio.2010.07.011

- Pubmed Abstract

- CrossRef

- Google Scholar

- View reference in article

- 8 Bates E. ( 2015 ). Ion channels in development and cancer . Annu. Rev. Cell Dev. Biol. 31 , 231 – 247 . 10.1146/annurev-cellbio-100814-125338 Pubmed Abstract CrossRef Google Scholar View reference in article

Bates E. ( 2015 ). Ion channels in development and cancer . Annu. Rev. Cell Dev. Biol. 31 , 231 – 247 . 10.1146/annurev-cellbio-100814-125338

- Pubmed Abstract

- CrossRef

- Google Scholar

- View reference in article

- 9 Beane W. S. Morokuma J. Lemire J. M. Levin M. ( 2013 ). Bioelectric signaling regulates head and organ size during planarian regeneration . Development 140 , 313 – 322 . 10.1242/dev.086900 Pubmed Abstract CrossRef Google Scholar View reference in article

Beane W. S. Morokuma J. Lemire J. M. Levin M. ( 2013 ). Bioelectric signaling regulates head and organ size during planarian regeneration . Development 140 , 313 – 322 . 10.1242/dev.086900

- Pubmed Abstract

- CrossRef

- Google Scholar

- View reference in article

- 10 Belus M. T. Rogers M. A. Elzubeir A. Josey M. Rose S. Andreeva V. et al . ( 2018 ). Kir2.1 is important for efficient BMP signaling in mammalian face development . Dev. Biol. 444 , S297 – S307 . 10.1016/j.ydbio.2018.02.012 Pubmed Abstract CrossRef Google Scholar View reference in article

Belus M. T. Rogers M. A. Elzubeir A. Josey M. Rose S. Andreeva V. et al . ( 2018 ). Kir2.1 is important for efficient BMP signaling in mammalian face development . Dev. Biol. 444 , S297 – S307 . 10.1016/j.ydbio.2018.02.012

- Pubmed Abstract

- CrossRef

- Google Scholar

- View reference in article

- 11 Benarroch E. E. ( 2013 ). HCN channels: function and clinical implications . Neurology 80 , 304 – 310 . 10.1212/wnl.0b013e31827dec42 Pubmed Abstract CrossRef Google Scholar View reference in article

Benarroch E. E. ( 2013 ). HCN channels: function and clinical implications . Neurology 80 , 304 – 310 . 10.1212/wnl.0b013e31827dec42

- Pubmed Abstract

- CrossRef

- Google Scholar

- View reference in article

- 12 Biel M. Wahl-Schott C. Michalakis S. Zong X. ( 2009 ). Hyperpolarization-activated cation channels: from genes to function . Physiol. Rev. 89 , 847 – 885 . 10.1152/physrev.00029.2008 Pubmed Abstract CrossRef Google Scholar View reference in article

Biel M. Wahl-Schott C. Michalakis S. Zong X. ( 2009 ). Hyperpolarization-activated cation channels: from genes to function . Physiol. Rev. 89 , 847 – 885 . 10.1152/physrev.00029.2008

- Pubmed Abstract

- CrossRef

- Google Scholar

- View reference in article

- 13 Blackiston D. Shomrat T. Nicolas C. L. Granata C. Levin M. ( 2010a ). A second-generation device for automated training and quantitative behavior analyses of molecularly-tractable model organisms . PLoS One 5 : e14370 . 10.1371/journal.pone.0014370 Pubmed Abstract CrossRef Google Scholar View reference in article

Blackiston D. Shomrat T. Nicolas C. L. Granata C. Levin M. ( 2010a ). A second-generation device for automated training and quantitative behavior analyses of molecularly-tractable model organisms . PLoS One 5 : e14370 . 10.1371/journal.pone.0014370

- Pubmed Abstract

- CrossRef

- Google Scholar

- View reference in article

- 14 Blackiston D. Vandenberg L. N. Levin M. ( 2010b ). High-throughput Xenopus laevis immunohistochemistry using agarose sections . Cold Spring Harb. Protoc. 2010 : pdb.prot5532 . 10.1101/pdb.prot5532 Pubmed Abstract CrossRef Google Scholar View reference in article

Blackiston D. Vandenberg L. N. Levin M. ( 2010b ). High-throughput Xenopus laevis immunohistochemistry using agarose sections . Cold Spring Harb. Protoc. 2010 : pdb.prot5532 . 10.1101/pdb.prot5532

- Pubmed Abstract

- CrossRef

- Google Scholar

- View reference in article

- 15 Blackiston D. J. Levin M. ( 2012 ). Aversive training methods in Xenopus laevis : general principles . Cold Spring Harb. Protoc. 2012 : pdb.top068338 . 10.1101/pdb.top068338 Pubmed Abstract CrossRef Google Scholar View reference in article

Blackiston D. J. Levin M. ( 2012 ). Aversive training methods in Xenopus laevis : general principles . Cold Spring Harb. Protoc. 2012 : pdb.top068338 . 10.1101/pdb.top068338

- Pubmed Abstract

- CrossRef

- Google Scholar

- View reference in article

- 16 Blackiston D. J. Levin M. ( 2013a ). Ectopic eyes outside the head in Xenopus tadpoles provide sensory data for light-mediated learning . J. Exp. Biol. 216 , 1031 – 1040 . 10.1242/jeb.074963 Pubmed Abstract CrossRef Google Scholar View reference in article

Blackiston D. J. Levin M. ( 2013a ). Ectopic eyes outside the head in Xenopus tadpoles provide sensory data for light-mediated learning . J. Exp. Biol. 216 , 1031 – 1040 . 10.1242/jeb.074963

- Pubmed Abstract

- CrossRef

- Google Scholar

- View reference in article

- 17 Blackiston D. J. Levin M. ( 2013b ). Inversion of left-right asymmetry alters performance of Xenopus tadpoles in nonlateralized cognitive tasks . Anim. Behav. 86 , 459 – 466 . 10.1016/j.anbehav.2013.05.043 Pubmed Abstract CrossRef Google Scholar

Blackiston D. J. Levin M. ( 2013b ). Inversion of left-right asymmetry alters performance of Xenopus tadpoles in nonlateralized cognitive tasks . Anim. Behav. 86 , 459 – 466 . 10.1016/j.anbehav.2013.05.043

- Pubmed Abstract

- CrossRef

- Google Scholar

- 18 Blackiston D. Vien K. Levin M. ( 2017 ). Serotonergic stimulation induces nerve growth and promotes visual learning via posterior eye grafts in a vertebrate model of induced sensory plasticity . NPJ Regen. Med. 2 : 8 . 10.1038/s41536-017-0012-5 Pubmed Abstract CrossRef Google Scholar View reference in article

Blackiston D. Vien K. Levin M. ( 2017 ). Serotonergic stimulation induces nerve growth and promotes visual learning via posterior eye grafts in a vertebrate model of induced sensory plasticity . NPJ Regen. Med. 2 : 8 . 10.1038/s41536-017-0012-5

- Pubmed Abstract

- CrossRef

- Google Scholar

- View reference in article

- 19 Bourguignon C. Li J. Papalopulu N. ( 1998 ). XBF-1, a winged helix transcription factor with dual activity, has a role in positioning neurogenesis in Xenopus competent ectoderm . Development 125 , 4889 – 4900 . Pubmed Abstract Google Scholar View reference in article

Bourguignon C. Li J. Papalopulu N. ( 1998 ). XBF-1, a winged helix transcription factor with dual activity, has a role in positioning neurogenesis in Xenopus competent ectoderm . Development 125 , 4889 – 4900 .

- Pubmed Abstract

- Google Scholar

- View reference in article

- 20 Brennan G. P. Baram T. Z. Poolos N. P. ( 2016 ). Hyperpolarization-activated cyclic nucleotide-gated (HCN) channels in epilepsy . Cold Spring Harb. Perspect. Med. 6 : a022384 . 10.1101/cshperspect.a022384 Pubmed Abstract CrossRef Google Scholar View reference in article

Brennan G. P. Baram T. Z. Poolos N. P. ( 2016 ). Hyperpolarization-activated cyclic nucleotide-gated (HCN) channels in epilepsy . Cold Spring Harb. Perspect. Med. 6 : a022384 . 10.1101/cshperspect.a022384

- Pubmed Abstract

- CrossRef

- Google Scholar

- View reference in article

- 21 Brodsky M. Levin M. ( 2018 ). “ From physics to pattern: uncovering pattern formation in tissue electrophysiology ,” in ALIFE 2018 , ed. Ikegami T. Virgo N. Witkowski O. Oka M. Suzuki R. Iizuka H. ( Tokyo : MIT Press ), 351 – 358 . Google Scholar View reference in article

Brodsky M. Levin M. ( 2018 ). “ From physics to pattern: uncovering pattern formation in tissue electrophysiology ,” in ALIFE 2018 , ed. Ikegami T. Virgo N. Witkowski O. Oka M. Suzuki R. Iizuka H. ( Tokyo : MIT Press ), 351 – 358 .

- Google Scholar

- View reference in article

- 22 Busse S. M. McMillen P. T. Levin M. ( 2018 ). Cross-limb communication during Xenopus hindlimb regenerative response: non-local bioelectric injury signals . Development 145 : dev164210 . 10.1242/dev.164210 Pubmed Abstract CrossRef Google Scholar View reference in article

Busse S. M. McMillen P. T. Levin M. ( 2018 ). Cross-limb communication during Xenopus hindlimb regenerative response: non-local bioelectric injury signals . Development 145 : dev164210 . 10.1242/dev.164210

- Pubmed Abstract

- CrossRef

- Google Scholar

- View reference in article

- 23 Cervera J. Alcaraz A. Mafe S. ( 2016a ). Bioelectrical signals and ion channels in the modeling of multicellular patterns and cancer biophysics . Sci. Rep. 6 : 20403 . 10.1038/srep20403 Pubmed Abstract CrossRef Google Scholar View reference in article

Cervera J. Alcaraz A. Mafe S. ( 2016a ). Bioelectrical signals and ion channels in the modeling of multicellular patterns and cancer biophysics . Sci. Rep. 6 : 20403 . 10.1038/srep20403

- Pubmed Abstract

- CrossRef

- Google Scholar

- View reference in article

- 24 Cervera J. Meseguer S. Mafe S. ( 2016b ). The interplay between genetic and bioelectrical signaling permits a spatial regionalisation of membrane potentials in model multicellular ensembles . Sci. Rep. 6 : 35201 . 10.1038/srep35201 Pubmed Abstract CrossRef Google Scholar View reference in article

Cervera J. Meseguer S. Mafe S. ( 2016b ). The interplay between genetic and bioelectrical signaling permits a spatial regionalisation of membrane potentials in model multicellular ensembles . Sci. Rep. 6 : 35201 . 10.1038/srep35201

- Pubmed Abstract

- CrossRef

- Google Scholar

- View reference in article

- 25 Cervera J. Manzanares J. A. Mafe S. ( 2015 ). Electrical coupling in ensembles of nonexcitable cells: modeling the spatial map of single cell potentials . J. Phys. Chem. B 119 , 2968 – 2978 . 10.1021/jp512900x Pubmed Abstract CrossRef Google Scholar View reference in article

Cervera J. Manzanares J. A. Mafe S. ( 2015 ). Electrical coupling in ensembles of nonexcitable cells: modeling the spatial map of single cell potentials . J. Phys. Chem. B 119 , 2968 – 2978 . 10.1021/jp512900x

- Pubmed Abstract

- CrossRef

- Google Scholar

- View reference in article

- 26 Cervera J. Pai V. P. Levin M. Mafe S. ( 2019 ). From non-excitable single-cell to multicellular bioelectrical states supported by ion channels and gap junction proteins: electrical potentials as distributed controllers . Prog. Biophys. Mol. Biol. 149 , 39 – 53 . 10.1016/j.pbiomolbio.2019.06.004 Pubmed Abstract CrossRef Google Scholar View reference in article

Cervera J. Pai V. P. Levin M. Mafe S. ( 2019 ). From non-excitable single-cell to multicellular bioelectrical states supported by ion channels and gap junction proteins: electrical potentials as distributed controllers . Prog. Biophys. Mol. Biol. 149 , 39 – 53 . 10.1016/j.pbiomolbio.2019.06.004

- Pubmed Abstract

- CrossRef

- Google Scholar

- View reference in article

- 27 Cervera J. Pietak A. Levin M. Mafe S. ( 2018 ). Bioelectrical coupling in multicellular domains regulated by gap junctions: a conceptual approach . Bioelectrochemistry 123 , 45 – 61 . 10.1016/j.bioelechem.2018.04.013 Pubmed Abstract CrossRef Google Scholar View reference in article

Cervera J. Pietak A. Levin M. Mafe S. ( 2018 ). Bioelectrical coupling in multicellular domains regulated by gap junctions: a conceptual approach . Bioelectrochemistry 123 , 45 – 61 . 10.1016/j.bioelechem.2018.04.013

- Pubmed Abstract

- CrossRef

- Google Scholar

- View reference in article

- 28 Chernet B. T. Fields C. Levin M. ( 2015 ). Long-range gap junctional signaling controls oncogene-mediated tumorigenesis in Xenopus laevis embryos . Front. Physiol. 5 : 519 . 10.3389/fphys.2014.00519 Pubmed Abstract CrossRef Google Scholar View reference in article

Chernet B. T. Fields C. Levin M. ( 2015 ). Long-range gap junctional signaling controls oncogene-mediated tumorigenesis in Xenopus laevis embryos . Front. Physiol. 5 : 519 . 10.3389/fphys.2014.00519

- Pubmed Abstract

- CrossRef

- Google Scholar

- View reference in article

- 29 Chernet B. T. Levin M. ( 2014 ). Transmembrane voltage potential of somatic cells controls oncogene-mediated tumorigenesis at long-range . Oncotarget 5 , 3287 – 3306 . 10.18632/oncotarget.1935 Pubmed Abstract CrossRef Google Scholar View reference in article

Chernet B. T. Levin M. ( 2014 ). Transmembrane voltage potential of somatic cells controls oncogene-mediated tumorigenesis at long-range . Oncotarget 5 , 3287 – 3306 . 10.18632/oncotarget.1935

- Pubmed Abstract

- CrossRef

- Google Scholar

- View reference in article

- 30 Churchill C. D. M. Winter P. Tuszynski J. A. Levin M. ( 2019 ). EDEn-electroceutical design environment: an ion channel database with small molecule modulators and tissue expression information . iScience 11 , 42 – 56 . 10.1016/j.isci.2018.12.003 Pubmed Abstract CrossRef Google Scholar View reference in article

Churchill C. D. M. Winter P. Tuszynski J. A. Levin M. ( 2019 ). EDEn-electroceutical design environment: an ion channel database with small molecule modulators and tissue expression information . iScience 11 , 42 – 56 . 10.1016/j.isci.2018.12.003

- Pubmed Abstract

- CrossRef

- Google Scholar

- View reference in article

- 31 Danilchik M. Tumarkin T. ( 2017 ). Exosomal trafficking in Xenopus development . Genesis 55 : e23011 . 10.1002/dvg.23011 Pubmed Abstract CrossRef Google Scholar View reference in article

Danilchik M. Tumarkin T. ( 2017 ). Exosomal trafficking in Xenopus development . Genesis 55 : e23011 . 10.1002/dvg.23011

- Pubmed Abstract

- CrossRef

- Google Scholar

- View reference in article

- 32 Danilchik M. Williams M. Brown E. ( 2013 ). Blastocoel-spanning filopodia in cleavage-stage Xenopus laevis : potential roles in morphogen distribution and detection . Dev. Biol. 382 , 70 – 81 . 10.1016/j.ydbio.2013.07.024 Pubmed Abstract CrossRef Google Scholar View reference in article

Danilchik M. Williams M. Brown E. ( 2013 ). Blastocoel-spanning filopodia in cleavage-stage Xenopus laevis : potential roles in morphogen distribution and detection . Dev. Biol. 382 , 70 – 81 . 10.1016/j.ydbio.2013.07.024

- Pubmed Abstract

- CrossRef

- Google Scholar

- View reference in article

- 33 De Robertis E. M. Kuroda H. ( 2004 ). Dorsal-ventral patterning and neural induction in Xenopus embryos . Annu. Rev. Cell Dev. Biol. 20 , 285 – 308 . 10.1146/annurev.cellbio.20.011403.154124 Pubmed Abstract CrossRef Google Scholar

De Robertis E. M. Kuroda H. ( 2004 ). Dorsal-ventral patterning and neural induction in Xenopus embryos . Annu. Rev. Cell Dev. Biol. 20 , 285 – 308 . 10.1146/annurev.cellbio.20.011403.154124

- Pubmed Abstract

- CrossRef

- Google Scholar

- 34 Dolk H. Wang H. Loane M. Morris J. Garne E. Addor M. C. et al . ( 2016 ). Lamotrigine use in pregnancy and risk of orofacial cleft and other congenital anomalies . Neurology 86 , 1716 – 1725 . 10.1212/WNL.0000000000002540 Pubmed Abstract CrossRef Google Scholar View reference in article

Dolk H. Wang H. Loane M. Morris J. Garne E. Addor M. C. et al . ( 2016 ). Lamotrigine use in pregnancy and risk of orofacial cleft and other congenital anomalies . Neurology 86 , 1716 – 1725 . 10.1212/WNL.0000000000002540

- Pubmed Abstract

- CrossRef

- Google Scholar

- View reference in article

- 35 Eagleson G. W. Theisen S. ( 2008 ). Stage-specific effects of retinoic acid on gene expression during forebrain development . Brain Res. Bull. 75 , 281 – 288 . 10.1016/j.brainresbull.2007.11.014 Pubmed Abstract CrossRef Google Scholar View reference in article

Eagleson G. W. Theisen S. ( 2008 ). Stage-specific effects of retinoic acid on gene expression during forebrain development . Brain Res. Bull. 75 , 281 – 288 . 10.1016/j.brainresbull.2007.11.014

- Pubmed Abstract

- CrossRef

- Google Scholar

- View reference in article

- 36 Eroglu C. Allen N. J. Susman M. W. O’Rourke N. A. Park C. Y. Ozkan E. et al . ( 2009 ). Gabapentin receptor α2δ-1 is a neuronal thrombospondin receptor responsible for excitatory CNS synaptogenesis . Cell 139 , 380 – 392 . 10.1016/j.cell.2009.09.025 Pubmed Abstract CrossRef Google Scholar View reference in article

Eroglu C. Allen N. J. Susman M. W. O’Rourke N. A. Park C. Y. Ozkan E. et al . ( 2009 ). Gabapentin receptor α2δ-1 is a neuronal thrombospondin receptor responsible for excitatory CNS synaptogenesis . Cell 139 , 380 – 392 . 10.1016/j.cell.2009.09.025

- Pubmed Abstract

- CrossRef

- Google Scholar

- View reference in article

- 37 Gillespie J. I. ( 1983 ). The distribution of small ions during the early development of Xenopus laevis and Ambystoma mexicanum embryos . J. Physiol. 344 , 359 – 377 . 10.1113/jphysiol.1983.sp014945 Pubmed Abstract CrossRef Google Scholar View reference in article

Gillespie J. I. ( 1983 ). The distribution of small ions during the early development of Xenopus laevis and Ambystoma mexicanum embryos . J. Physiol. 344 , 359 – 377 . 10.1113/jphysiol.1983.sp014945

- Pubmed Abstract

- CrossRef

- Google Scholar

- View reference in article

- 38 Goldsmith D. R. Wagstaff A. J. Ibbotson T. Perry C. M. ( 2003 ). Lamotrigine: a review of its use in bipolar disorder . Drugs 63 , 2029 – 2050 . 10.2165/00003495-200363190-00009 Pubmed Abstract CrossRef Google Scholar View reference in article

Goldsmith D. R. Wagstaff A. J. Ibbotson T. Perry C. M. ( 2003 ). Lamotrigine: a review of its use in bipolar disorder . Drugs 63 , 2029 – 2050 . 10.2165/00003495-200363190-00009

- Pubmed Abstract

- CrossRef

- Google Scholar

- View reference in article

- 39 Herrera-Rincon C. Pai V. P. Moran K. M. Lemire J. M. Levin M. ( 2017 ). The brain is required for normal muscle and nerve patterning during early Xenopus development . Nat. Commun. 8 : 587 . 10.1038/s41467-017-00597-2 Pubmed Abstract CrossRef Google Scholar View reference in article

Herrera-Rincon C. Pai V. P. Moran K. M. Lemire J. M. Levin M. ( 2017 ). The brain is required for normal muscle and nerve patterning during early Xenopus development . Nat. Commun. 8 : 587 . 10.1038/s41467-017-00597-2

- Pubmed Abstract

- CrossRef

- Google Scholar

- View reference in article

- 40 Huizink A. C. Mulder E. J. ( 2006 ). Maternal smoking, drinking or cannabis use during pregnancy and neurobehavioral and cognitive functioning in human offspring . Neurosci. Biobehav. Rev. 30 , 24 – 41 . 10.1016/j.neubiorev.2005.04.005 Pubmed Abstract CrossRef Google Scholar View reference in article

Huizink A. C. Mulder E. J. ( 2006 ). Maternal smoking, drinking or cannabis use during pregnancy and neurobehavioral and cognitive functioning in human offspring . Neurosci. Biobehav. Rev. 30 , 24 – 41 . 10.1016/j.neubiorev.2005.04.005

- Pubmed Abstract

- CrossRef

- Google Scholar

- View reference in article

- 41 Humphries J. Xiong L. Liu J. Prindle A. Yuan F. Arjes H. A. et al . ( 2017 ). Species-independent attraction to biofilms through electrical signaling . Cell 168 , 200.e12 – 209.e12 . 10.1016/j.cell.2016.12.014 Pubmed Abstract CrossRef Google Scholar View reference in article

Humphries J. Xiong L. Liu J. Prindle A. Yuan F. Arjes H. A. et al . ( 2017 ). Species-independent attraction to biofilms through electrical signaling . Cell 168 , 200.e12 – 209.e12 . 10.1016/j.cell.2016.12.014

- Pubmed Abstract

- CrossRef

- Google Scholar

- View reference in article

- 42 Joseph B. Hermanson O. ( 2010 ). Molecular control of brain size: regulators of neural stem cell life, death and beyond . Exp. Cell Res. 316 , 1415 – 1421 . 10.1016/j.yexcr.2010.03.012 Pubmed Abstract CrossRef Google Scholar View reference in article

Joseph B. Hermanson O. ( 2010 ). Molecular control of brain size: regulators of neural stem cell life, death and beyond . Exp. Cell Res. 316 , 1415 – 1421 . 10.1016/j.yexcr.2010.03.012

- Pubmed Abstract

- CrossRef

- Google Scholar

- View reference in article

- 43 Klingenberg C. P. ( 2011 ). MorphoJ: an integrated software package for geometric morphometrics . Mol. Ecol. Resour. 11 , 353 – 357 . 10.1111/j.1755-0998.2010.02924.x Pubmed Abstract CrossRef Google Scholar View reference in article

Klingenberg C. P. ( 2011 ). MorphoJ: an integrated software package for geometric morphometrics . Mol. Ecol. Resour. 11 , 353 – 357 . 10.1111/j.1755-0998.2010.02924.x

- Pubmed Abstract

- CrossRef

- Google Scholar

- View reference in article

- 44 Kornberg T. B. Roy S. ( 2014 ). Cytonemes as specialized signaling filopodia . Development 141 , 729 – 736 . 10.1242/dev.086223 Pubmed Abstract CrossRef Google Scholar

Kornberg T. B. Roy S. ( 2014 ). Cytonemes as specialized signaling filopodia . Development 141 , 729 – 736 . 10.1242/dev.086223

- Pubmed Abstract

- CrossRef

- Google Scholar

- 45 Lange C. Prenninger S. Knuckles P. Taylor V. Levin M. Calegari F. ( 2011 ). The H + vacuolar atpase maintains neural stem cells in the developing mouse cortex . Stem Cells Dev. 20 , 843 – 850 . 10.1089/scd.2010.0484 Pubmed Abstract CrossRef Google Scholar

Lange C. Prenninger S. Knuckles P. Taylor V. Levin M. Calegari F. ( 2011 ). The H + vacuolar atpase maintains neural stem cells in the developing mouse cortex . Stem Cells Dev. 20 , 843 – 850 . 10.1089/scd.2010.0484

- Pubmed Abstract

- CrossRef

- Google Scholar

- 46 Levin M. Martyniuk C. J. ( 2018 ). The bioelectric code: an ancient computational medium for dynamic control of growth and form . Biosystems 164 , 76 – 93 . 10.1016/j.biosystems.2017.08.009 Pubmed Abstract CrossRef Google Scholar

Levin M. Martyniuk C. J. ( 2018 ). The bioelectric code: an ancient computational medium for dynamic control of growth and form . Biosystems 164 , 76 – 93 . 10.1016/j.biosystems.2017.08.009

- Pubmed Abstract

- CrossRef

- Google Scholar

- 47 Levin M. Thorlin T. Robinson K. R. Nogi T. Mercola M. ( 2002 ). Asymmetries in H + /K + -ATPase and cell membrane potentials comprise a very early step in left-right patterning . Cell 111 , 77 – 89 . 10.1016/s0092-8674(02)00939-x Pubmed Abstract CrossRef Google Scholar

Levin M. Thorlin T. Robinson K. R. Nogi T. Mercola M. ( 2002 ). Asymmetries in H + /K + -ATPase and cell membrane potentials comprise a very early step in left-right patterning . Cell 111 , 77 – 89 . 10.1016/s0092-8674(02)00939-x

- Pubmed Abstract

- CrossRef

- Google Scholar

- 48 Lobikin M. Pare J. F. Kaplan D. L. Levin M. ( 2015 ). Selective depolarization of transmembrane potential alters muscle patterning and muscle cell localization in Xenopus laevis embryos . Int. J. Dev. Biol. 59 , 303 – 311 . 10.1387/ijdb.150198ml Pubmed Abstract CrossRef Google Scholar

Lobikin M. Pare J. F. Kaplan D. L. Levin M. ( 2015 ). Selective depolarization of transmembrane potential alters muscle patterning and muscle cell localization in Xenopus laevis embryos . Int. J. Dev. Biol. 59 , 303 – 311 . 10.1387/ijdb.150198ml

- Pubmed Abstract

- CrossRef

- Google Scholar

- 49 Mathews J. Levin M. ( 2017 ). Gap junctional signaling in pattern regulation: physiological network connectivity instructs growth and form . Dev. Neurobiol. 77 , 643 – 673 . 10.1002/dneu.22405 Pubmed Abstract CrossRef Google Scholar

Mathews J. Levin M. ( 2017 ). Gap junctional signaling in pattern regulation: physiological network connectivity instructs growth and form . Dev. Neurobiol. 77 , 643 – 673 . 10.1002/dneu.22405

- Pubmed Abstract

- CrossRef

- Google Scholar

- 50 Mathews J. Levin M. ( 2018 ). The body electric 2.0: recent advances in developmental bioelectricity for regenerative and synthetic bioengineering . Curr. Opin. Biotechnol. 52 , 134 – 144 . 10.1016/j.copbio.2018.03.008 Pubmed Abstract CrossRef Google Scholar

Mathews J. Levin M. ( 2018 ). The body electric 2.0: recent advances in developmental bioelectricity for regenerative and synthetic bioengineering . Curr. Opin. Biotechnol. 52 , 134 – 144 . 10.1016/j.copbio.2018.03.008

- Pubmed Abstract

- CrossRef

- Google Scholar

- 51 McLaughlin K. A. Levin M. ( 2018 ). Bioelectric signaling in regeneration: mechanisms of ionic controls of growth and form . Dev. Biol. 433 , 177 – 189 . 10.1016/j.ydbio.2017.08.032 Pubmed Abstract CrossRef Google Scholar

McLaughlin K. A. Levin M. ( 2018 ). Bioelectric signaling in regeneration: mechanisms of ionic controls of growth and form . Dev. Biol. 433 , 177 – 189 . 10.1016/j.ydbio.2017.08.032

- Pubmed Abstract

- CrossRef

- Google Scholar

- 52 McNamara H. M. Dodson S. Huang Y. L. Miller E. W. Sandstede B. Cohen A. E. ( 2018 ). Geometry-dependent arrhythmias in electrically excitable tissues . Cell Syst. 7 , 359.e6 – 370.e6 . 10.1016/j.cels.2018.08.013 Pubmed Abstract CrossRef Google Scholar

McNamara H. M. Dodson S. Huang Y. L. Miller E. W. Sandstede B. Cohen A. E. ( 2018 ). Geometry-dependent arrhythmias in electrically excitable tissues . Cell Syst. 7 , 359.e6 – 370.e6 . 10.1016/j.cels.2018.08.013

- Pubmed Abstract

- CrossRef

- Google Scholar

- 53 McNamara H. M. Salegame R. Tanoury Z. A. Haitan X. Begum S. Ortiz G. et al . ( 2020 ). Bioelectrical domain walls in homogeneous tissues . Nautre Physics 16 , 357 – 364 . 10.1038/s41567-019-0765-4 CrossRef Google Scholar

McNamara H. M. Salegame R. Tanoury Z. A. Haitan X. Begum S. Ortiz G. et al . ( 2020 ). Bioelectrical domain walls in homogeneous tissues . Nautre Physics 16 , 357 – 364 . 10.1038/s41567-019-0765-4

- CrossRef

- Google Scholar

- 54 McNamara H. M. Zhang H. Werley C. A. Cohen A. E. ( 2016 ). Optically controlled oscillators in an engineered bioelectric tissue . Phys. Rev. 6 : 031001 . 10.1103/physrevx.6.031001 CrossRef Google Scholar

McNamara H. M. Zhang H. Werley C. A. Cohen A. E. ( 2016 ). Optically controlled oscillators in an engineered bioelectric tissue . Phys. Rev. 6 : 031001 . 10.1103/physrevx.6.031001

- CrossRef

- Google Scholar

- 55 Moody S. A. ( 2018 ). Cleavage blastomere deletion and transplantation to test cell fate commitment in Xenopus . Cold Spring Harb. Protoc. 2019 : 1 . 10.1101/pdb.prot097311 Pubmed Abstract CrossRef Google Scholar

Moody S. A. ( 2018 ). Cleavage blastomere deletion and transplantation to test cell fate commitment in Xenopus . Cold Spring Harb. Protoc. 2019 : 1 . 10.1101/pdb.prot097311

- Pubmed Abstract

- CrossRef

- Google Scholar

- 56 Nieuwkoop P. D. Faber J. ( 1958 ). Normal table of Xenopus laevis (Daudin) . Copeia 1958 : 65 . 10.2307/1439568 CrossRef Google Scholar

Nieuwkoop P. D. Faber J. ( 1958 ). Normal table of Xenopus laevis (Daudin) . Copeia 1958 : 65 . 10.2307/1439568

- CrossRef

- Google Scholar

- 57 Nuccitelli R. ( 2003 ). Endogenous electric fields in embryos during development, regeneration and wound healing . Radiat. Prot. Dosimetry 106 , 375 – 383 . 10.1093/oxfordjournals.rpd.a006375 Pubmed Abstract CrossRef Google Scholar

Nuccitelli R. ( 2003 ). Endogenous electric fields in embryos during development, regeneration and wound healing . Radiat. Prot. Dosimetry 106 , 375 – 383 . 10.1093/oxfordjournals.rpd.a006375

- Pubmed Abstract

- CrossRef

- Google Scholar

- 58 Pai V. P. Aw S. Shomrat T. Lemire J. M. Levin M. ( 2012a ). Transmembrane voltage potential controls embryonic eye patterning in Xenopus laevis . Development 139 , 313 – 323 . 10.1242/dev.073759 Pubmed Abstract CrossRef Google Scholar

Pai V. P. Aw S. Shomrat T. Lemire J. M. Levin M. ( 2012a ). Transmembrane voltage potential controls embryonic eye patterning in Xenopus laevis . Development 139 , 313 – 323 . 10.1242/dev.073759

- Pubmed Abstract

- CrossRef

- Google Scholar

- 59 Pai V. P. Vandenberg L. N. Blackiston D. Levin M. ( 2012b ). Neurally derived tissues in Xenopus laevis embryos exhibit a consistent bioelectrical left-right asymmetry . Stem Cells Int. 2012 : 353491 . 10.1155/2012/353491 Pubmed Abstract CrossRef Google Scholar

Pai V. P. Vandenberg L. N. Blackiston D. Levin M. ( 2012b ). Neurally derived tissues in Xenopus laevis embryos exhibit a consistent bioelectrical left-right asymmetry . Stem Cells Int. 2012 : 353491 . 10.1155/2012/353491

- Pubmed Abstract

- CrossRef

- Google Scholar

- 60 Pai V. P. Lemire J. M. Chen Y. Lin G. Levin M. ( 2015a ). Local and long-range endogenous resting potential gradients antagonistically regulate apoptosis and proliferation in the embryonic CNS . Int. J. Dev. Biol. 59 , 327 – 340 . 10.1387/ijdb.150197ml Pubmed Abstract CrossRef Google Scholar

Pai V. P. Lemire J. M. Chen Y. Lin G. Levin M. ( 2015a ). Local and long-range endogenous resting potential gradients antagonistically regulate apoptosis and proliferation in the embryonic CNS . Int. J. Dev. Biol. 59 , 327 – 340 . 10.1387/ijdb.150197ml

- Pubmed Abstract

- CrossRef

- Google Scholar

- 61 Pai V. P. Lemire J. M. Pare J. F. Lin G. Chen Y. Levin M. ( 2015b ). Endogenous gradients of resting potential instructively pattern embryonic neural tissue via notch signaling and regulation of proliferation . J. Neurosci. 35 , 4366 – 4385 . 10.1523/JNEUROSCI.1877-14.2015 Pubmed Abstract CrossRef Google Scholar

Pai V. P. Lemire J. M. Pare J. F. Lin G. Chen Y. Levin M. ( 2015b ). Endogenous gradients of resting potential instructively pattern embryonic neural tissue via notch signaling and regulation of proliferation . J. Neurosci. 35 , 4366 – 4385 . 10.1523/JNEUROSCI.1877-14.2015

- Pubmed Abstract

- CrossRef

- Google Scholar

- 62 Pai V. P. Pietak A. Willocq V. Ye B. Shi N. Q. Levin M. ( 2018 ). HCN2 Rescues brain defects by enforcing endogenous voltage pre-patterns . Nat. Commun. 9 : 998 . 10.1038/s41467-018-03334-5 Pubmed Abstract CrossRef Google Scholar

Pai V. P. Pietak A. Willocq V. Ye B. Shi N. Q. Levin M. ( 2018 ). HCN2 Rescues brain defects by enforcing endogenous voltage pre-patterns . Nat. Commun. 9 : 998 . 10.1038/s41467-018-03334-5

- Pubmed Abstract

- CrossRef

- Google Scholar

- 63 Pai V. P. Willocq V. Pitcairn E. J. Lemire J. M. Pare J. F. Shi N. Q. et al . ( 2017 ). HCN4 ion channel function is required for early events that regulate anatomical left-right patterning in a Nodal- and Lefty asymmetric gene expression-independent manner . Biol. Open 6 , 1445 – 1457 . 10.1242/bio.025957 Pubmed Abstract CrossRef Google Scholar

Pai V. P. Willocq V. Pitcairn E. J. Lemire J. M. Pare J. F. Shi N. Q. et al . ( 2017 ). HCN4 ion channel function is required for early events that regulate anatomical left-right patterning in a Nodal- and Lefty asymmetric gene expression-independent manner . Biol. Open 6 , 1445 – 1457 . 10.1242/bio.025957

- Pubmed Abstract

- CrossRef

- Google Scholar

- 64 Pannese M. Polo C. Andreazzoli M. Vignali R. Kablar B. Barsacchi G. et al . ( 1995 ). The Xenopus homologue of Otx2 is a maternal homeobox gene that demarcates and specifies anterior body regions . Development 121 , 707 – 720 . Pubmed Abstract Google Scholar

Pannese M. Polo C. Andreazzoli M. Vignali R. Kablar B. Barsacchi G. et al . ( 1995 ). The Xenopus homologue of Otx2 is a maternal homeobox gene that demarcates and specifies anterior body regions . Development 121 , 707 – 720 .

- Pubmed Abstract

- Google Scholar

- 65 Perathoner S. Daane J. M. Henrion U. Seebohm G. Higdon C. W. Johnson S. L. et al . ( 2014 ). Bioelectric signaling regulates size in zebrafish fins . PLoS Genet. 10 : e1004080 . 10.1371/journal.pgen.1004080 Pubmed Abstract CrossRef Google Scholar

Perathoner S. Daane J. M. Henrion U. Seebohm G. Higdon C. W. Johnson S. L. et al . ( 2014 ). Bioelectric signaling regulates size in zebrafish fins . PLoS Genet. 10 : e1004080 . 10.1371/journal.pgen.1004080

- Pubmed Abstract

- CrossRef

- Google Scholar

- 66 Pietak A. Levin M. ( 2016 ). Exploring instructive physiological signaling with the bioelectric tissue simulation engine (BETSE) . Front. Bioeng. Biotechnol. 4 : 55 . 10.3389/fbioe.2016.00055 Pubmed Abstract CrossRef Google Scholar

Pietak A. Levin M. ( 2016 ). Exploring instructive physiological signaling with the bioelectric tissue simulation engine (BETSE) . Front. Bioeng. Biotechnol. 4 : 55 . 10.3389/fbioe.2016.00055

- Pubmed Abstract

- CrossRef

- Google Scholar

- 67 Pietak A. Levin M. ( 2017 ). Bioelectric gene and reaction networks: computational modelling of genetic, biochemical and bioelectrical dynamics in pattern regulation . J. R. Soc. Interface 14 : 20170425 . 10.1098/rsif.2017.0425 Pubmed Abstract CrossRef Google Scholar

Pietak A. Levin M. ( 2017 ). Bioelectric gene and reaction networks: computational modelling of genetic, biochemical and bioelectrical dynamics in pattern regulation . J. R. Soc. Interface 14 : 20170425 . 10.1098/rsif.2017.0425

- Pubmed Abstract

- CrossRef

- Google Scholar

- 68 Pietak A. Levin M. ( 2018 ). Bioelectrical control of positional information in development and regeneration: a review of conceptual and computational advances . Prog. Biophys. Mol. Biol. 137 , 52 – 68 . 10.1016/j.pbiomolbio.2018.03.008 Pubmed Abstract CrossRef Google Scholar

Pietak A. Levin M. ( 2018 ). Bioelectrical control of positional information in development and regeneration: a review of conceptual and computational advances . Prog. Biophys. Mol. Biol. 137 , 52 – 68 . 10.1016/j.pbiomolbio.2018.03.008

- Pubmed Abstract

- CrossRef

- Google Scholar

- 69 Pitcairn E. Harris H. Epiney J. Pai V. P. Lemire J. M. Ye B. et al . ( 2017 ). Coordinating heart morphogenesis: a novel role for hyperpolarization-activated cycleic neucleotide-gated (HCN) channels during cardiogenesis in Xenopus laevis . Commun. Integr. Biol. 10 : e1309488 . 10.1080/19420889.2017.1309488 Pubmed Abstract CrossRef Google Scholar

Pitcairn E. Harris H. Epiney J. Pai V. P. Lemire J. M. Ye B. et al . ( 2017 ). Coordinating heart morphogenesis: a novel role for hyperpolarization-activated cycleic neucleotide-gated (HCN) channels during cardiogenesis in Xenopus laevis . Commun. Integr. Biol. 10 : e1309488 . 10.1080/19420889.2017.1309488

- Pubmed Abstract

- CrossRef

- Google Scholar

- 70 Poolos N. P. Migliore M. Johnston D. ( 2002 ). Pharmacological upregulation of h-channels reduces the excitability of pyramidal neuron dendrites . Nat. Neurosci. 5 , 767 – 774 . 10.1038/nn891 Pubmed Abstract CrossRef Google Scholar

Poolos N. P. Migliore M. Johnston D. ( 2002 ). Pharmacological upregulation of h-channels reduces the excitability of pyramidal neuron dendrites . Nat. Neurosci. 5 , 767 – 774 . 10.1038/nn891

- Pubmed Abstract

- CrossRef

- Google Scholar

- 71 Postea O. Biel M. ( 2011 ). Exploring HCN channels as novel drug targets . Nat. Rev. Drug Discov. 10 , 903 – 914 . 10.1038/nrd3576 Pubmed Abstract CrossRef Google Scholar

Postea O. Biel M. ( 2011 ). Exploring HCN channels as novel drug targets . Nat. Rev. Drug Discov. 10 , 903 – 914 . 10.1038/nrd3576

- Pubmed Abstract

- CrossRef

- Google Scholar

- 72 Pratt K. G. Khakhalin A. S. ( 2013 ). Modeling human neurodevelopmental disorders in the Xenopus tadpole: from mechanisms to therapeutic targets . Dis. Model. Mech. 6 , 1057 – 1065 . 10.1242/dmm.012138 Pubmed Abstract CrossRef Google Scholar

Pratt K. G. Khakhalin A. S. ( 2013 ). Modeling human neurodevelopmental disorders in the Xenopus tadpole: from mechanisms to therapeutic targets . Dis. Model. Mech. 6 , 1057 – 1065 . 10.1242/dmm.012138

- Pubmed Abstract

- CrossRef

- Google Scholar

- 73 Qu Y. Whitaker G. M. Hove-Madsen L. Tibbits G. F. Accili E. A. ( 2008 ). Hyperpolarization-activated cyclic nucleotide-modulated ‘HCN’ channels confer regular and faster rhythmicity to beating mouse embryonic stem cells . J. Physiol. 586 , 701 – 716 . 10.1113/jphysiol.2007.144329 Pubmed Abstract CrossRef Google Scholar

Qu Y. Whitaker G. M. Hove-Madsen L. Tibbits G. F. Accili E. A. ( 2008 ). Hyperpolarization-activated cyclic nucleotide-modulated ‘HCN’ channels confer regular and faster rhythmicity to beating mouse embryonic stem cells . J. Physiol. 586 , 701 – 716 . 10.1113/jphysiol.2007.144329

- Pubmed Abstract

- CrossRef

- Google Scholar

- 74 Ribera A. B. ( 1999 ). Potassium currents in developing neurons . Ann. N Y Acad. Sci. 868 , 399 – 405 . 10.1111/j.1749-6632.1999.tb11301.x Pubmed Abstract CrossRef Google Scholar

Ribera A. B. ( 1999 ). Potassium currents in developing neurons . Ann. N Y Acad. Sci. 868 , 399 – 405 . 10.1111/j.1749-6632.1999.tb11301.x

- Pubmed Abstract

- CrossRef

- Google Scholar

- 75 Schneider C. A. Rasband W. S. Eliceiri K. W. ( 2012 ). NIH Image to ImageJ: 25 years of image analysis . Nat. Methods 9 , 671 – 675 . 10.1038/nmeth.2089 Pubmed Abstract CrossRef Google Scholar

Schneider C. A. Rasband W. S. Eliceiri K. W. ( 2012 ). NIH Image to ImageJ: 25 years of image analysis . Nat. Methods 9 , 671 – 675 . 10.1038/nmeth.2089

- Pubmed Abstract

- CrossRef

- Google Scholar

- 76 Sequerra E. B. Goyal R. Castro P. A. Levin J. B. Borodinsky L. N. ( 2018 ). NMDA receptor signaling is important for neural tube formation and for preventing antiepileptic drug-induced neural tube defects . J. Neurosci. 38 , 4762 – 4773 . 10.1523/JNEUROSCI.2634-17.2018 Pubmed Abstract CrossRef Google Scholar

Sequerra E. B. Goyal R. Castro P. A. Levin J. B. Borodinsky L. N. ( 2018 ). NMDA receptor signaling is important for neural tube formation and for preventing antiepileptic drug-induced neural tube defects . J. Neurosci. 38 , 4762 – 4773 . 10.1523/JNEUROSCI.2634-17.2018

- Pubmed Abstract

- CrossRef

- Google Scholar

- 77 Session A. M. Uno Y. Kwon T. Chapman J. A. Toyoda A. Takahashi S. et al . ( 2016 ). Genome evolution in the allotetraploid frog Xenopus laevis . Nature 538 , 336 – 343 . 10.1038/nature19840 Pubmed Abstract CrossRef Google Scholar

Session A. M. Uno Y. Kwon T. Chapman J. A. Toyoda A. Takahashi S. et al . ( 2016 ). Genome evolution in the allotetraploid frog Xenopus laevis . Nature 538 , 336 – 343 . 10.1038/nature19840

- Pubmed Abstract

- CrossRef

- Google Scholar

- 78 Sive H. Grainger R. M. Harland R. ( 2000 ). Early Development of Xenopus laevis. New York, NY : Cold Spring Harbor Laboratory Press . Google Scholar

Sive H. Grainger R. M. Harland R. ( 2000 ). Early Development of Xenopus laevis. New York, NY : Cold Spring Harbor Laboratory Press .

- Google Scholar

- 79 Slotkin T. A. ( 2008 ). If nicotine is a developmental neurotoxicant in animal studies, dare we recommend nicotine replacement therapy in pregnant women and adolescents? Neurotoxicol. Teratol. 30 , 1 – 19 . 10.1016/j.ntt.2007.09.002 Pubmed Abstract CrossRef Google Scholar

Slotkin T. A. ( 2008 ). If nicotine is a developmental neurotoxicant in animal studies, dare we recommend nicotine replacement therapy in pregnant women and adolescents? Neurotoxicol. Teratol. 30 , 1 – 19 . 10.1016/j.ntt.2007.09.002

- Pubmed Abstract

- CrossRef

- Google Scholar

- 80 Slotkin T. A. Seidler F. J. Qiao D. Aldridge J. E. Tate C. A. Cousins M. M. et al . ( 2005 ). Effects of prenatal nicotine exposure on primate brain development and attempted amelioration with supplemental choline or vitamin C: neurotransmitter receptors, cell signaling and cell development biomarkers in fetal brain regions of rhesus monkeys . Neuropsychopharmacology 30 , 129 – 144 . 10.1038/sj.npp.1300544 Pubmed Abstract CrossRef Google Scholar

Slotkin T. A. Seidler F. J. Qiao D. Aldridge J. E. Tate C. A. Cousins M. M. et al . ( 2005 ). Effects of prenatal nicotine exposure on primate brain development and attempted amelioration with supplemental choline or vitamin C: neurotransmitter receptors, cell signaling and cell development biomarkers in fetal brain regions of rhesus monkeys . Neuropsychopharmacology 30 , 129 – 144 . 10.1038/sj.npp.1300544

- Pubmed Abstract

- CrossRef

- Google Scholar

- 81 Smith R. S. Kenny C. J. Ganesh V. Jang A. Borges-Monroy R. Partlow J. N. et al . ( 2018 ). Sodium channel SCN3A (Na V 1.3) regulation of human cerebral cortical folding and oral motor development . Neuron 99 , 905.e7 – 913.e7 . 10.1016/j.neuron.2018.07.052 Pubmed Abstract CrossRef Google Scholar

Smith R. S. Kenny C. J. Ganesh V. Jang A. Borges-Monroy R. Partlow J. N. et al . ( 2018 ). Sodium channel SCN3A (Na V 1.3) regulation of human cerebral cortical folding and oral motor development . Neuron 99 , 905.e7 – 913.e7 . 10.1016/j.neuron.2018.07.052

- Pubmed Abstract

- CrossRef

- Google Scholar

- 82 Spater D. Abramczuk M. K. Buac K. Zangi L. Stachel M. W. Clarke J. et al . ( 2013 ). A HCN4+ cardiomyogenic progenitor derived from the first heart field and human pluripotent stem cells . Nat. Cell Biol. 15 , 1098 – 1106 . 10.1038/ncb2824 Pubmed Abstract CrossRef Google Scholar

Spater D. Abramczuk M. K. Buac K. Zangi L. Stachel M. W. Clarke J. et al . ( 2013 ). A HCN4+ cardiomyogenic progenitor derived from the first heart field and human pluripotent stem cells . Nat. Cell Biol. 15 , 1098 – 1106 . 10.1038/ncb2824

- Pubmed Abstract

- CrossRef

- Google Scholar

- 83 Spray D. C. Harris A. L. Bennett M. V. ( 1981 ). Equilibrium properties of a voltage-dependent junctional conductance . J. Gen. Physiol. 77 , 77 – 93 . 10.1085/jgp.77.1.77 Pubmed Abstract CrossRef Google Scholar

Spray D. C. Harris A. L. Bennett M. V. ( 1981 ). Equilibrium properties of a voltage-dependent junctional conductance . J. Gen. Physiol. 77 , 77 – 93 . 10.1085/jgp.77.1.77

- Pubmed Abstract

- CrossRef

- Google Scholar

- 84 Stanger B. Z. ( 2008 ). Organ size determination and the limits of regulation . Cell Cycle 7 , 318 – 324 . 10.4161/cc.7.3.5348 Pubmed Abstract CrossRef Google Scholar

Stanger B. Z. ( 2008 ). Organ size determination and the limits of regulation . Cell Cycle 7 , 318 – 324 . 10.4161/cc.7.3.5348

- Pubmed Abstract

- CrossRef

- Google Scholar

- 85 Stern C. D. ( 2005 ). Neural induction: old problem, new findings, yet more questions . Development 132 , 2007 – 2021 . 10.1242/dev.01794 Pubmed Abstract CrossRef Google Scholar

Stern C. D. ( 2005 ). Neural induction: old problem, new findings, yet more questions . Development 132 , 2007 – 2021 . 10.1242/dev.01794

- Pubmed Abstract

- CrossRef

- Google Scholar

- 86 Surges R. Freiman T. M. Feuerstein T. J. ( 2003 ). Gabapentin increases the hyperpolarization-activated cation current Ih in rat CA1 pyramidal cells . Epilepsia 44 , 150 – 156 . 10.1046/j.1528-1157.2003.36802.x Pubmed Abstract CrossRef Google Scholar

Surges R. Freiman T. M. Feuerstein T. J. ( 2003 ). Gabapentin increases the hyperpolarization-activated cation current Ih in rat CA1 pyramidal cells . Epilepsia 44 , 150 – 156 . 10.1046/j.1528-1157.2003.36802.x

- Pubmed Abstract

- CrossRef

- Google Scholar

- 87 Thompson D. ( 1942 ). On Growith and Form. Cambridge, England : Cambridge University Press . Google Scholar

Thompson D. ( 1942 ). On Growith and Form. Cambridge, England : Cambridge University Press .

- Google Scholar

- 88 Tseng A. S. Levin M. ( 2012 ). Transducing bioelectric signals into epigenetic pathways during tadpole tail regeneration . Anat. Rec. 295 , 1541 – 1551 . 10.1002/ar.22495 Pubmed Abstract CrossRef Google Scholar

Tseng A. S. Levin M. ( 2012 ). Transducing bioelectric signals into epigenetic pathways during tadpole tail regeneration . Anat. Rec. 295 , 1541 – 1551 . 10.1002/ar.22495

- Pubmed Abstract

- CrossRef

- Google Scholar

- 89 Velazquez-Ulloa N. A. ( 2017 ). A Drosophila model for developmental nicotine exposure . PLoS One 12 : e0177710 . 10.1371/journal.pone.0177710 Pubmed Abstract CrossRef Google Scholar

Velazquez-Ulloa N. A. ( 2017 ). A Drosophila model for developmental nicotine exposure . PLoS One 12 : e0177710 . 10.1371/journal.pone.0177710

- Pubmed Abstract

- CrossRef

- Google Scholar

- 90 Vicente-Steijn R. Passier R. Wisse L. J. Schalij M. J. Poelmann R. E. Gittenberger-De Groot A. C. et al . ( 2011 ). Funny current channel HCN4 delineates the developing cardiac conduction system in chicken heart . Heart Rhythm 8 , 1254 – 1263 . 10.1016/j.hrthm.2011.03.043 Pubmed Abstract CrossRef Google Scholar

Vicente-Steijn R. Passier R. Wisse L. J. Schalij M. J. Poelmann R. E. Gittenberger-De Groot A. C. et al . ( 2011 ). Funny current channel HCN4 delineates the developing cardiac conduction system in chicken heart . Heart Rhythm 8 , 1254 – 1263 . 10.1016/j.hrthm.2011.03.043

- Pubmed Abstract

- CrossRef

- Google Scholar

- 91 Viczian A. S. Zuber M. E. ( 2010 ). Tissue determination using the animal cap transplant (ACT) assay in Xenopus laevis . J. Vis. Exp. 39 : e1932 . 10.3791/1932 Pubmed Abstract CrossRef Google Scholar

Viczian A. S. Zuber M. E. ( 2010 ). Tissue determination using the animal cap transplant (ACT) assay in Xenopus laevis . J. Vis. Exp. 39 : e1932 . 10.3791/1932

- Pubmed Abstract

- CrossRef

- Google Scholar

- 92 Wahl-Schott C. Biel M. ( 2009 ). HCN channels: structure, cellular regulation and physiological function . Cell. Mol. Life Sci. 66 , 470 – 494 . 10.1007/s00018-008-8525-0 Pubmed Abstract CrossRef Google Scholar

Wahl-Schott C. Biel M. ( 2009 ). HCN channels: structure, cellular regulation and physiological function . Cell. Mol. Life Sci. 66 , 470 – 494 . 10.1007/s00018-008-8525-0

- Pubmed Abstract

- CrossRef

- Google Scholar

- 93 Wang X. Veruki M. L. Bukoreshtliev N. V. Hartveit E. Gerdes H. H. ( 2010 ). Animal cells connected by nanotubes can be electrically coupled through interposed gap-junction channels . Proc. Natl. Acad. Sci. U S A 107 , 17194 – 17199 . 10.1073/pnas.1006785107 Pubmed Abstract CrossRef Google Scholar

Wang X. Veruki M. L. Bukoreshtliev N. V. Hartveit E. Gerdes H. H. ( 2010 ). Animal cells connected by nanotubes can be electrically coupled through interposed gap-junction channels . Proc. Natl. Acad. Sci. U S A 107 , 17194 – 17199 . 10.1073/pnas.1006785107

- Pubmed Abstract

- CrossRef

- Google Scholar

- 94 Warner A. E. ( 1985 ). The role of gap junctions in amphibian development . J. Embryol. Exp. Morphol. 89 , 365 – 380 . Pubmed Abstract Google Scholar

Warner A. E. ( 1985 ). The role of gap junctions in amphibian development . J. Embryol. Exp. Morphol. 89 , 365 – 380 .

- Pubmed Abstract

- Google Scholar

- 95 Webster M. Sheets H. D. ( 2010 ). A practical introduction to larmark-based geometric morphometrics . Quantitative Methods Paleobiology vol. 16 , eds Alroy J. Hunt G. ( Boulder, CO : The Paleontological Society ), 163 – 188 . Google Scholar

Webster M. Sheets H. D. ( 2010 ). A practical introduction to larmark-based geometric morphometrics . Quantitative Methods Paleobiology vol. 16 , eds Alroy J. Hunt G. ( Boulder, CO : The Paleontological Society ), 163 – 188 .

- Google Scholar

- 96 Wiffen P. J. Derry S. Bell R. F. Rice A. S. Tölle T. R. Phillips T. et al . ( 2017 ). Gabapentin for chronic neuropathic pain in adults . Cochrane Database Syst. Rev. 6 : CD007938 . 10.1002/14651858 Pubmed Abstract CrossRef Google Scholar

Wiffen P. J. Derry S. Bell R. F. Rice A. S. Tölle T. R. Phillips T. et al . ( 2017 ). Gabapentin for chronic neuropathic pain in adults . Cochrane Database Syst. Rev. 6 : CD007938 . 10.1002/14651858

- Pubmed Abstract

- CrossRef

- Google Scholar

- 97 Yasui K. Liu W. Opthof T. Kada K. Lee J. K. Kamiya K. et al . ( 2001 ). I f current and spontaneous activity in mouse embryonic ventricular myocytes . Circ. Res. 88 , 536 – 542 . 10.1161/01.res.88.5.536 Pubmed Abstract CrossRef Google Scholar

Yasui K. Liu W. Opthof T. Kada K. Lee J. K. Kamiya K. et al . ( 2001 ). I f current and spontaneous activity in mouse embryonic ventricular myocytes . Circ. Res. 88 , 536 – 542 . 10.1161/01.res.88.5.536

- Pubmed Abstract

- CrossRef

- Google Scholar

- 98 Zhao B. Tumaneng K. Guan K. L. ( 2011 ). The Hippo pathway in organ size control, tissue regeneration and stem cell self-renewal . Nat. Cell Biol. 13 , 877 – 883 . 10.1038/ncb2303 Pubmed Abstract CrossRef Google Scholar

Zhao B. Tumaneng K. Guan K. L. ( 2011 ). The Hippo pathway in organ size control, tissue regeneration and stem cell self-renewal . Nat. Cell Biol. 13 , 877 – 883 . 10.1038/ncb2303

- Pubmed Abstract

- CrossRef

- Google Scholar

## Summary

Keywords

ion channel , bioelectric , teratogen , nicotine , non-local , long-range , regenerative medicine

Citation

Pai VP, Cervera J, Mafe S, Willocq V, Lederer EK and Levin M (2020) HCN2 Channel-Induced Rescue of Brain Teratogenesis via Local and Long-Range Bioelectric Repair . Front. Cell. Neurosci. 14:136. doi: 10.3389/fncel.2020.00136

Received

10 December 2019

Accepted

22 April 2020

Published

26 May 2020

Volume

14 - 2020

Edited by

Arianna Maffei, Stony Brook University, United States

Reviewed by

De-Lai Qiu, Yanbian University, China; Margaret S. Saha, College of William & Mary, United States

Updates

Check for updates

Copyright

© 2020 Pai, Cervera, Mafe, Willocq, Lederer and Levin.

This is an open-access article distributed under the terms of the Creative Commons Attribution License (CC BY) . The use, distribution or reproduction in other forums is permitted, provided the original author(s) and the copyright owner(s) are credited and that the original publication in this journal is cited, in accordance with accepted academic practice. No use, distribution or reproduction is permitted which does not comply with these terms.

*Correspondence: Michael Levin michael.levin@tufts.edu

Specialty section: This article was submitted to Cellular Neurophysiology, a section of the journal Frontiers in Cellular Neuroscience

Disclaimer

All claims expressed in this article are solely those of the authors and do not necessarily represent those of their affiliated organizations, or those of the publisher, the editors and the reviewers. Any product that may be evaluated in this article or claim that may be made by its manufacturer is not guaranteed or endorsed by the publisher.

## Outline

## Figures

## Cite article

Copy to clipboard

Export citation file

- BibTex

- EndNote

- Reference Manager

- Simple Text file

## Share article

- Email

- WeChat

Share on WeChat

Scan with WeChat to share this article

## Article metrics

## Bibliography

- {{cite key="Stanger_2008" text="Stanger, 2008"}}
- {{cite key="Joseph_and_Hermanson_2010" text="Joseph and Hermanson, 2010"}}
- {{cite key="Robertis_and_Kuroda_2004" text="Robertis and Kuroda, 2004"}}
- {{cite key="Stern_2005" text="Stern, 2005"}}
- {{cite key="Thompson_1942" text="Thompson, 1942"}}
- {{cite key="Zhao_et_al__2011" text="Zhao et al., 2011"}}
- {{cite key="Pai_et_al__2015a" text="Pai et al., 2015a"}}
- {{cite key="Smith_et_al__2018" text="Smith et al., 2018"}}
- {{cite key="Nuccitelli_2003" text="Nuccitelli, 2003"}}
- {{cite key="Bates_2015" text="Bates, 2015"}}
- {{cite key="Humphries_et_al__2017" text="Humphries et al., 2017"}}
- {{cite key="Levin_and_Martyniuk_2018" text="Levin and Martyniuk, 2018"}}
- {{cite key="Tseng_and_Levin_2012" text="Tseng and Levin, 2012"}}
- {{cite key="Beane_et_al__2013" text="Beane et al., 2013"}}
- {{cite key="Perathoner_et_al__2014" text="Perathoner et al., 2014"}}
- {{cite key="Levin_et_al__2002" text="Levin et al., 2002"}}
- {{cite key="Aw_et_al__2010" text="Aw et al., 2010"}}
- {{cite key="Pai_et_al__2017" text="Pai et al., 2017"}}
- {{cite key="Adams_et_al__2016" text="Adams et al., 2016"}}
- {{cite key="Belus_et_al__2018" text="Belus et al., 2018"}}
- {{cite key="Lobikin_et_al__2015" text="Lobikin et al., 2015"}}
- {{cite key="Pitcairn_et_al__2017" text="Pitcairn et al., 2017"}}
- {{cite key="Ribera_1999" text="Ribera, 1999"}}
- {{cite key="Lange_et_al__2011" text="Lange et al., 2011"}}
- {{cite key="Aprea_and_Calegari_2012" text="Aprea and Calegari, 2012"}}
- {{cite key="Pai_et_al__2012a" text="Pai et al., 2012a"}}
- {{cite key="Avila_et_al__2013" text="Avila et al., 2013"}}
- {{cite key="Sequerra_et_al__2018" text="Sequerra et al., 2018"}}
- {{cite key="Pai_et_al__2015b" text="Pai et al., 2015b"}}
- {{cite key="Herrera_Rincon_et_al__2017" text="Herrera-Rincon et al., 2017"}}
- {{cite key="Biel_et_al__2009" text="Biel et al., 2009"}}
- {{cite key="Wahl_Schott_and_Biel_2009" text="Wahl-Schott and Biel, 2009"}}
- {{cite key="Benarroch_2013" text="Benarroch, 2013"}}
- {{cite key="Yasui_et_al__2001" text="Yasui et al., 2001"}}
- {{cite key="Qu_et_al__2008" text="Qu et al., 2008"}}
- {{cite key="Vicente_Steijn_et_al__2011" text="Vicente-Steijn et al., 2011"}}
- {{cite key="Spater_et_al__2013" text="Spater et al., 2013"}}
- {{cite key="Session_et_al__2016" text="Session et al., 2016"}}
- {{cite key="Postea_and_Biel_2011" text="Postea and Biel, 2011"}}
- {{cite key="Pai_et_al__2018" text="Pai et al., 2018"}}
- {{cite key="Slotkin_et_al__2005" text="Slotkin et al., 2005"}}
- {{cite key="Huizink_and_Mulder_2006" text="Huizink and Mulder, 2006"}}
- {{cite key="Slotkin_2008" text="Slotkin, 2008"}}
- {{cite key="Velazquez_Ulloa_2017" text="Velazquez-Ulloa, 2017"}}
- {{cite key="Mathews_and_Levin_2018" text="Mathews and Levin, 2018"}}
- {{cite key="McLaughlin_and_Levin_2018" text="McLaughlin and Levin, 2018"}}
- {{cite key="Sive_et_al__2000" text="Sive et al., 2000"}}
- {{cite key="Schneider_et_al__2012" text="Schneider et al., 2012"}}
- {{cite key="Klingenberg_2011" text="Klingenberg, 2011"}}
- {{cite key="Blackiston_et_al__2010a" text="Blackiston et al., 2010a"}}
- {{cite key="Blackiston_and_Levin_2012" text="Blackiston and Levin, 2012"}}
- {{cite key="Pannese_et_al__1995" text="Pannese et al., 1995"}}
- {{cite key="Eagleson_and_Theisen_2008" text="Eagleson and Theisen, 2008"}}
- {{cite key="Adams_and_Levin_2013" text="Adams and Levin, 2013"}}
- {{cite key="Viczian_and_Zuber_2010" text="Viczian and Zuber, 2010"}}
- {{cite key="Blackiston_et_al__2010b" text="Blackiston et al., 2010b"}}
- {{cite key="Moody_2018" text="Moody, 2018"}}
- {{cite key="Pratt_and_Khakhalin_2013" text="Pratt and Khakhalin, 2013"}}
- {{cite key="Webster_and_Sheets_2010" text="Webster and Sheets, 2010"}}
- {{cite key="Acampora_et_al__1995" text="Acampora et al., 1995"}}
- {{cite key="Bourguignon_et_al__1998" text="Bourguignon et al., 1998"}}
- {{cite key="Adams_and_Levin_2012" text="Adams and Levin, 2012"}}
- {{cite key="Cervera_et_al__2015" text="Cervera et al., 2015"}}
- {{cite key="Pietak_and_Levin_2016" text="Pietak and Levin, 2016"}}
- {{cite key="Brodsky_and_Levin_2018" text="Brodsky and Levin, 2018"}}
- {{cite key="Cervera_et_al__2016b" text="Cervera et al., 2016b"}}
- {{cite key="Spray_et_al__1981" text="Spray et al., 1981"}}
- {{cite key="Warner_1985" text="Warner, 1985"}}
- {{cite key="Mathews_and_Levin_2017" text="Mathews and Levin, 2017"}}
- {{cite key="Gillespie_1983" text="Gillespie, 1983"}}
- {{cite key="Poolos_et_al__2002" text="Poolos et al., 2002"}}
- {{cite key="Surges_et_al__2003" text="Surges et al., 2003"}}
- {{cite key="Brennan_et_al__2016" text="Brennan et al., 2016"}}
- {{cite key="Blackiston_and_Levin_2013a" text="Blackiston and Levin, 2013a"}}
- {{cite key="Blackiston_et_al__2017" text="Blackiston et al., 2017"}}
- {{cite key="Cervera_et_al__2018" text="Cervera et al., 2018"}}
- {{cite key="Pietak_and_Levin_2018" text="Pietak and Levin, 2018"}}
- {{cite key="Danilchik_and_Tumarkin_2017" text="Danilchik and Tumarkin, 2017"}}
- {{cite key="Wang_et_al__2010" text="Wang et al., 2010"}}
- {{cite key="Danilchik_et_al__2013" text="Danilchik et al., 2013"}}
- {{cite key="Kornberg_and_Roy_2014" text="Kornberg and Roy, 2014"}}
- {{cite key="Busse_et_al__2018" text="Busse et al., 2018"}}
- {{cite key="Chernet_and_Levin_2014" text="Chernet and Levin, 2014"}}
- {{cite key="Chernet_et_al__2015" text="Chernet et al., 2015"}}
- {{cite key="McNamara_et_al__2016" text="McNamara et al., 2016"}}
- {{cite key="McNamara_et_al__2018" text="McNamara et al., 2018"}}
- {{cite key="Goldsmith_et_al__2003" text="Goldsmith et al., 2003"}}
- {{cite key="Wiffen_et_al__2017" text="Wiffen et al., 2017"}}
