---
title: "Membrane potential regulates Hedgehog signalling in the Drosophila wing imaginal disc"
year: "2021"
doi: "10.15252/embr.202051861"
source_format: "xml"
source_path: "levin_archive/papers/2021MayaMembranePotentialRegulatesHedgehogSignallingInTheDrosophila.xml"
quality: "ok"
quality_reasons: ""
---

# Membrane potential regulates Hedgehog signalling in the Drosophila wing imaginal disc

## Abstract

While the membrane potential of cells has been shown to be patterned in some tissues, specific roles for membrane potential in regulating signalling pathways that function during development are still being established. In the Drosophila wing imaginal disc, Hedgehog (Hh) from posterior cells activates a signalling pathway in anterior cells near the boundary which is necessary for boundary maintenance. Here, we show that membrane potential is patterned in the wing disc. Anterior cells near the boundary, where Hh signalling is most active, are more depolarized than posterior cells across the boundary. Elevated expression of the ENaC channel Ripped Pocket (Rpk), observed in these anterior cells, requires Hh. Antagonizing Rpk reduces depolarization and Hh signal transduction. Using genetic and optogenetic manipulations, in both the wing disc and the salivary gland, we show that membrane depolarization promotes membrane localization of Smoothened and augments Hh signalling, independently of Patched. Thus, membrane depolarization and Hh‐dependent signalling mutually reinforce each other in cells immediately anterior to the compartment boundary.

## Introduction

During the development of multicellular organisms, cell–cell interactions have an important role in regulating cell proliferation and cell fate specification. In both invertebrates and vertebrates, the Hedgehog (Hh) signalling pathway has been implicated in patterning a number of tissues during development (Lee *et al,*
{{cite key="embr202051861-bib-0028" doi="10.1242/dev.120154" pmid="26839340" text="embr202051861-bib-0028"}}). Alterations of this pathway have been implicated in human diseases. Reduced Hh signalling can result in congenital abnormalities such as holoprosencephaly (Xavier *et al,*
{{cite key="embr202051861-bib-0057" doi="10.1016/j.ydbio.2016.02.009" pmid="26875496" text="embr202051861-bib-0057"}}), and increased activity of the pathway has been implicated in multiple types of cancer (Wu *et al,*
{{cite key="embr202051861-bib-0056" doi="10.1016/j.chembiol.2017.02.010" pmid="28286127" text="embr202051861-bib-0056"}}; Raleigh & Reiter, {{cite key="embr202051861-bib-0043" doi="10.1172/JCI120850" pmid="30707108" text="embr202051861-bib-0043"}}). In recent years, this pathway has been targeted pharmacologically with the goal of reducing its activity in cancers where the pathway is excessively active. Identifying all the ways that this conserved pathway is regulated is of importance in understanding its role in regulating development and for devising ways to alter its activity in disease states.

Initially discovered for its role in regulating segment polarity in *Drosophila* (reviewed in Ingham, {{cite key="embr202051861-bib-0022" doi="10.1242/dev.168898" pmid="30413531" text="embr202051861-bib-0022"}}), Hh signalling has since been implicated in a multitude of developmental processes. Among the best characterized is the signalling between two populations of cells that make up the *Drosophila* wing imaginal disc, the larval primordium of the adult wing and thorax. The wing disc consists of two compartments of lineage‐restricted cells separated by a smooth boundary. Posterior (P) cells make the morphogen Hedgehog, which binds to its receptor Patched (Ptc), which is expressed exclusively in anterior (A) cells. Hh has a relatively short range either because of its limited diffusion (Tabata & Kornberg, {{cite key="embr202051861-bib-0051" doi="10.1016/0092-8674(94)90175-9" pmid="8287482" text="embr202051861-bib-0051"}}; Strigini & Cohen, {{cite key="embr202051861-bib-0049" doi="10.1242/dev.124.22.4697" pmid="9409685" text="embr202051861-bib-0049"}}), or because it is taken up by nearby target cells via filopodia‐like protrusions known as cytonemes (González‐Méndez *et al,*
{{cite key="embr202051861-bib-0016" doi="10.7554/eLife.24045" pmid="28825565" text="embr202051861-bib-0016"}}). Hh alleviates the repressive effect of Ptc on the seven‐transmembrane protein Smoothened (Smo) in A cells near the boundary, initiating a signalling cascade that culminates in the stabilization of the activator form of the transcription factor Cubitus interruptus (Ci), and expression of target genes such as the long‐range morphogen Dpp (Jiang & Hui, {{cite key="embr202051861-bib-0023" doi="10.1016/j.devcel.2008.11.010" pmid="19081070" text="embr202051861-bib-0023"}}; Lee *et al,*
{{cite key="embr202051861-bib-0028" doi="10.1242/dev.120154" pmid="26839340" text="embr202051861-bib-0028"}}; Petrov *et al,*
{{cite key="embr202051861-bib-0040" doi="10.1146/annurev-cellbio-100616-060847" pmid="28693388" text="embr202051861-bib-0040"}}). In turn, Dpp regulates imaginal disc patterning and growth in both compartments (Hamaratoglu *et al,*
{{cite key="embr202051861-bib-0017" doi="10.1016/j.semcdb.2014.04.036" pmid="24813173" text="embr202051861-bib-0017"}}).

While the role of cell–cell interactions, diffusible morphogens and even mechanical forces have been studied in regulating the growth and patterning of the wing disc, relatively little attention has been paid to another cellular parameter, membrane potential or *Vmem*. *Vmem* is determined by the relative concentrations of different species of ions across the cell membrane, as well as the permeability of the membrane to each of these ions. These parameters are influenced by the abundance and permeability of ion channels, the activity of pumps, and gap junctions. While changes in *Vmem* have been studied most extensively in excitable cells, there is increasing evidence that the *Vmem* of all cells, including epithelial cells, can vary depending on cell‐cycle status and differentiation status (Blackiston *et al,*
{{cite key="embr202051861-bib-0008" doi="10.4161/cc.8.21.9888" pmid="19823012" text="embr202051861-bib-0008"}}; Sundelacruz *et al,*
{{cite key="embr202051861-bib-0050" doi="10.1007/s12015-009-9080-2" pmid="19562527" text="embr202051861-bib-0050"}}). Mutations in genes encoding ion channels in humans (“channelopathies”) can result in congenital malformations (Plaster *et al,*
{{cite key="embr202051861-bib-0041" doi="10.1016/s0092-8674(01)00342-7" pmid="11371347" text="embr202051861-bib-0041"}}). Similarly, experimental manipulation of ion channel permeability can cause developmental abnormalities in mice as well as in *Drosophila* (Dahal *et al,*
{{cite key="embr202051861-bib-0013" doi="10.1242/dev.146647" pmid="28684627" text="embr202051861-bib-0013"}}; Belus *et al,*
{{cite key="embr202051861-bib-0007" doi="10.1016/j.ydbio.2018.02.012" pmid="29571612" text="embr202051861-bib-0007"}}). Only more recently has evidence emerged that *Vmem* can be patterned during normal development. Using fluorescent reporters of membrane potential, it has been shown that specific cells during *Xenopus* gastrulation and *Drosophila* oogenesis appear more depolarized than neighbouring cells (Krüger & Bohrmann, {{cite key="embr202051861-bib-0026" doi="10.1186/s12861-015-0051-3" pmid="25591552" text="embr202051861-bib-0026"}}; Pai *et al,*
{{cite key="embr202051861-bib-0039" doi="10.1523/JNEUROSCI.1877-14.2015" pmid="25762681" text="embr202051861-bib-0039"}}). A recent study established that cells in the vertebrate limb mesenchyme become more depolarized as they differentiate into chondrocytes, and that this depolarization is essential for the expression of genes necessary for chondrocyte fate (Atsuta *et al,*
{{cite key="embr202051861-bib-0004" doi="10.1073/pnas.1908981116" pmid="31591237" text="embr202051861-bib-0004"}}). However, in many of these cases, the relationship between changes in *Vmem* and specific pathways that regulate developmental patterning have not been established.

Here we investigate the patterning of *Vmem* during wing disc development and show that the regulation of *Vmem* has an important role in regulating Hh signalling. We show that the cells immediately anterior to the compartment boundary, a zone of active Hh signalling, are more depolarized than surrounding cells, and that Hh signalling and depolarized *Vmem* mutually reinforce each other. This results in an abrupt change in *Vmem* at the compartment boundary.

## Results

We began by asking whether or not *Vmem* is patterned in the wing imaginal disc. Wing imaginal discs from third‐instar larvae were dissected and incubated in Schneider’s medium containing the *Vmem* reporting dye DiBAC4(3) (hereafter DiBAC) at a concentration of 1.9 µM for 10 min. DiBAC is an anionic, membrane‐permeable, fluorescent molecule that accumulates preferentially in cells which are relatively depolarized compared to surrounding cells due to its negative charge and has been used to investigate patterns of endogenous *Vmem* in non‐excitable cells in a variety of organisms (Adams & Levin, {{cite key="embr202051861-bib-0002" doi="10.1101/pdb.prot067702" pmid="22474652" text="embr202051861-bib-0002"}}; Krüger & Bohrmann, {{cite key="embr202051861-bib-0026" doi="10.1186/s12861-015-0051-3" pmid="25591552" text="embr202051861-bib-0026"}}; Atsuta *et al,*
{{cite key="embr202051861-bib-0004" doi="10.1073/pnas.1908981116" pmid="31591237" text="embr202051861-bib-0004"}}). In contrast to patch‐clamp electrophysiology, utilizing DiBAC allowed us to make comparisons of membrane potential across a field of thousands of cells.

A stripe of cells running through the middle of the pouch of the wing disc appeared more fluorescent, thus indicating increased DiBAC uptake (Fig 1A and B), suggesting that these cells are more depolarized than surrounding cells. This pattern of fluorescence was observed in more than 35 individual wing imaginal discs and was not observed when imaginal discs were cultured in the voltage‐insensitive membrane dye FM4‐64 (Fig 1C–E). Patterned DiBAC fluorescence was observed at both apical (Fig 1A–A′) and basal (Fig 1B–B′) focal planes. Addition of the Na+/K+ ATPase inhibitor ouabain to the cultured discs, which depolarizes cells by collapsing transmembrane Na+ and K+ gradients, resulted in increased, and more uniform, DiBAC fluorescence (Fig 1F and G), indicating that patterned DiBAC fluorescence in wing disc tissue was contingent upon mechanisms that normally maintain *Vmem*.

The position of the stripe of altered *Vmem* is reminiscent of the anteroposterior (A‐P) compartment boundary in the wing disc, which separates two lineage‐restricted populations—the A cells and the P cells. In order to identify the population of depolarized cells with respect to the compartment boundary, we examined discs expressing *UAS‐RFP* under the control of *patched‐Gal4* (*ptc*>RFP) that had been incubated in DiBAC. *ptc*>RFP is expressed in those cells that express the highest levels of endogenous *ptc*, which are immediately anterior to the compartment boundary. The cells in which DiBAC accumulated at higher levels correlated with expression of RFP throughout the third larval instar (Fig 1H–H″), indicating that cells anterior to the compartment boundary are more depolarized than cells across the compartment boundary in the posterior compartment. *ptc*‐expressing cells in the hinge also were more fluorescent upon DiBAC staining (Fig 1H, yellow arrowheads), but for the purposes of this work we focused on the wing pouch (Fig 1H, white arrowhead). As with *ptc‐Gal4* expression, the domain of relative depolarization was broader in early third‐instar wing discs, becoming more and more restricted to cells just anterior to the compartment boundary over the course of developmental time (Fig 1I–I′).

## Expression and function of endogenous ion channels anterior to the compartment boundary

The resting potential, *Vmem*, results from the activity of a large number of different transporters of charged molecules, as well as the permeability of the membrane to each of those molecules. Thus, the relative depolarization of the region immediately anterior to the compartment boundary is unlikely to result simply from a change in the activity of a single pump or channel. However, by identifying transporters expressed in this region, it should be possible to manipulate *Vmem* by altering their expression or properties. To that end, we examined a published transcriptome data set (Willsey *et al,*
{{cite key="embr202051861-bib-0055" doi="10.7554/eLife.11491" pmid="26974344" text="embr202051861-bib-0055"}}), comparing the abundance of transcripts in *ptc*‐expressing cells with those of cells in the posterior compartment. In this data set, we noticed several ion channels with differential expression between the two populations of cells. Among these are two members of the Degenerin Epithelial Na+ Channel (DEG/ENaC) family of channels, *ripped pocket* (*rpk*) (Adams *et al,*
{{cite key="embr202051861-bib-0001" doi="10.1083/jcb.140.1.143" pmid="9425162" text="embr202051861-bib-0001"}}), and *pickpocket 29* (*ppk 29*) (Thistle *et al,*
{{cite key="embr202051861-bib-0052" doi="10.1016/j.cell.2012.03.045" pmid="22632976" text="embr202051861-bib-0052"}}). DEG/ENaC channels are members of a diverse family of amiloride‐sensitive cation channels. An antibody that recognizes the Rpk protein has been characterized previously (Hunter *et al,*
{{cite key="embr202051861-bib-0020" doi="10.1242/dev.097097" pmid="24306105" text="embr202051861-bib-0020"}}), which allowed us to examine its pattern of expression. In late L3 wing discs, we found that Rpk was indeed expressed anterior to the compartment boundary, in a stripe of cells that also express *ptc>RFP* (Fig 2A–A′). In addition, we observed expression of Rpk in cells near the dorsoventral (D‐V) boundary. Expression was most obvious in two rows of cells flanking the D‐V boundary in the anterior compartment, which are likely to be the two rows of cells arrested in the G2 phase of the cell‐cycle (Johnston & Edgar, {{cite key="embr202051861-bib-0024" doi="10.1038/27925" pmid="9665132" text="embr202051861-bib-0024"}}). Indeed, the pattern of DiBAC uptake in this portion of the wing disc also suggests a very thin stripe of low‐fluorescence flanked by two regions of higher fluorescence (see inset in Fig 1D). This is consistent with previous work showing that cells in culture become more depolarized as they progress through S‐phase and peaks at the onset of mitosis (Cone, {{cite key="embr202051861-bib-0012" doi="10.1111/j.2164-0947.1969.tb02926.x" pmid="5257510" text="embr202051861-bib-0012"}}), reviewed in (Blackiston *et al,*
{{cite key="embr202051861-bib-0008" doi="10.4161/cc.8.21.9888" pmid="19823012" text="embr202051861-bib-0008"}}). Thus, at least in principle, the increased expression of Rpk could contribute to the depolarization observed in these regions of the wing disc.

Since Rpk, and possibly Ppk29, are expressed anterior to the compartment boundary, we tested the effect of blocking these channels by treating discs with amiloride. Amiloride is predicted to reduce the permeability of DEG/ENaC family channels (Garty, {{cite key="embr202051861-bib-0015" doi="10.1096/fasebj.8.8.8181670" pmid="8181670" text="embr202051861-bib-0015"}}). Addition of amiloride did not alter the pattern of Rpk protein expression (Fig 2C–C′). However, amiloride addition abolished the stripe of increased DiBAC fluorescence anterior to the compartment boundary (Fig 2B–B″). These findings suggest that a conductance mediated by one or more channels of the DEG/ENaC family contributes to the relative depolarization of this region. Amiloride addition did not, however, seem to affect the increased DiBAC fluorescence observed at the D‐V boundary (Fig 2B″). Since amiloride likely targets multiple ENaC channels, we also depleted Rpk using an RNAi transgene expressed in cells anterior to the compartment boundary using *dpp‐Gal4* and *Gal80TS*, allowing us to express RNAi in only the 48 h prior to dissection. In these discs, we no longer observed the stripe of increased DiBAC fluorescence that ran along the A‐P compartment boundary (Fig 2D and E white arrowhead), while increased fluorescence at the D/V boundary was preserved (Fig 2E, yellow arrowhead). Additionally, we knocked down *rpk* in the wing pouch during the last 48h of larval development using *rotund‐Gal4* and *Gal80TS*. *rpk* knockdown reduced anti‐Rpk antibody staining (Fig EV1B and D), validating the efficacy of the dsRNA, and it also reduced DiBAC staining in the wing pouch (Fig EV1A and C). From these experiments, we conclude that reducing either the expression or permeability of endogenous DEG/ENaC family channels, notably Rpk, can abolish the region of depolarization anterior to the A‐P compartment boundary. Hence, Rpk, and possibly other DEG/ENaC channels, contribute to this local alteration in *Vmem*.

In most cells, the Na+/K+ ATPase is primarily responsible for setting a negative *Vmem*, since it uses ATP hydrolysis to extrude three Na+ ions and bring in two K+ ions per cycle of activity (Morth *et al,*
{{cite key="embr202051861-bib-0033" doi="10.1038/nature06419" pmid="18075585" text="embr202051861-bib-0033"}}). RNA of *ATPα* (Lebovitz *et al,*
{{cite key="embr202051861-bib-0027" doi="10.1002/j.1460-2075.1989.tb03364.x" pmid="2540956" text="embr202051861-bib-0027"}}), which encodes a subunit of the Na+/K+ ATPase, was also detected at higher levels in *ptc*‐expressing cells (Willsey *et al,*
{{cite key="embr202051861-bib-0055" doi="10.7554/eLife.11491" pmid="26974344" text="embr202051861-bib-0055"}}). Using an antibody to ATPα (Roy *et al,*
{{cite key="embr202051861-bib-0046" doi="10.1073/pnas.1208866110" pmid="23248276" text="embr202051861-bib-0046"}}), we once again observed elevated expression anterior to the compartment boundary, with a hint of increased expression at the D‐V boundary (Fig 3A‴). While it is difficult to predict the contribution of patterned expression of each channel to the patterning of *Vmem*, detection of these channels at the anteroposterior compartment boundary of the wing disc allowed us to manipulate their expression or to pharmacologically alter their properties.

## Patterned expression of rpk and ATPα is regulated by Hedgehog signalling

Since the increased expression of Rpk and ATPα anterior to the compartment boundary occurs precisely within the region of increased Hh signalling (Fig 3A–A‴), we tested whether manipulating components of Hh signalling pathway could alter expression of Rpk or ATPα. We used a temperature‐sensitive *hh* allele (*hhTS2*) (Ma *et al,*
{{cite key="embr202051861-bib-0032" doi="10.1016/0092-8674(93)90536-y" pmid="8252628" text="embr202051861-bib-0032"}}) in order to decrease Hh signalling for a short period of time. Larvae were raised at a permissive temperature (18°C) to permit normal *hh* function during early development and then shifted to a restrictive temperature (30°C) during the third larval instar in order to reduce *hh* function and dissected 12 h after the temperature shift. Under these conditions, increased expression of either ATPα or Rpk was not observed anterior to the compartment boundary (Fig 3B–C′, controls in Fig EV2A–A″), indicating that a normal level of *hh* activity is necessary for the increased expression of these proteins anterior to the compartment boundary. Interestingly, some expression of Rpk is still visible near the D‐V boundary in the anterior compartment which is likely *hh*‐independent. We then examined the effects of increasing Hh signalling. Since Hh‐dependent gene expression in this region typically results from stabilization of the activator form of Cubitus interruptus (Ci) (Aza‐Blanc *et al,*
{{cite key="embr202051861-bib-0005" doi="10.1016/s0092-8674(00)80292-5" pmid="9215627" text="embr202051861-bib-0005"}}), we generated clones of cells expressing a constitutively active version of Ci (*ci3m* (Price & Kalderon, {{cite key="embr202051861-bib-0042" doi="10.1242/dev.126.19.4331" pmid="10477300" text="embr202051861-bib-0042"}})). The *ci3m* allele has S to A mutations at PKA‐phosphorylation sites 1–3, rendering the protein more resistant to proteolytic cleavage. These clones had modest increases in expression of both of Rpk and ATPα (Fig 3D–E‴). Additionally, these clones showed increased DiBAC fluorescence (Fig 3F–F′), as did clones expressing RNAi against *ptc* (Fig 3G–G′). *ci3m*‐expressing clones showed increased DiBAC fluorescence in both the anterior and posterior compartments (Fig EV3A and A′), consistent with the ability of constitutively active Ci to activate Hh target genes in both compartments. Clones expressing *ptc*‐RNAi only showed increased DiBAC fluorescence in the anterior compartment, as *ptc* is not expressed in the posterior compartment (Fig EV3B and B′). There was not always perfect concordance of increased DiBAC staining with clones, so to describe this variability we quantified the ratio of DiBAC staining in *ci3m*‐expressing clones to DiBAC staining to control tissue (Fig EV3C). Thus, Hh signalling appears to promote expression of both Rpk and ATPα, as well as relative depolarization of *Vmem*.

## Manipulating expression of endogenous ion channels modulates Hedgehog signalling

We then investigated whether a depolarized *Vmem* is required for the high levels of Hh signal transduction that occur immediately anterior to the compartment boundary. To that end, we reduced *rpk* expression in the dorsal compartment of the wing imaginal disc using *ap‐Gal4* (Fig EV4A) and *UAS‐rpkRNAi*. The Hh signal transducer *smo* is transcribed throughout the *Drosophila* wing imaginal disc, but immunostaining for Smo protein reveals that it is most abundant on cell membranes in the posterior compartment, and in cells directly anterior to the compartment boundary (Fig 4A–A‴). Membrane localization of Smo in the anterior compartment is thought to depend on high levels of Hh signalling (Zhu *et al,*
{{cite key="embr202051861-bib-0059" doi="10.1101/gad.1080803" pmid="12730121" text="embr202051861-bib-0059"}}). The Hh signalling pathway is active in several rows of cells immediately anterior to the compartment boundary that receive Hh. Additionally, several components of the Hh signalling pathway are active in the entire posterior compartment, possibly because the absence of Ptc renders Smo constitutively active (Ramírez‐Weber *et al,*
{{cite key="embr202051861-bib-0044" doi="10.1016/s1097-2765(00)00046-0" pmid="10983993" text="embr202051861-bib-0044"}}). However, target genes are not activated in posterior cells because Ci is only expressed in the anterior compartment. Knockdown of *rpk* resulted in a reduction in membrane staining of Smo in the dorsal compartment, as compared to ventral cells (Fig 4B′). This was observed in both posterior cells which do not express *ptc* and in anterior cells which do. Thus, at least in posterior cells, the effect on Smo localization does not require *ptc* function. In anterior cells near the compartment boundary, Hh signalling also results in stabilization of the activator form of Ci. In *ap>rpkRNAi* discs, the level of activated Ci in the dorsal compartment was reduced (Fig 4B″). We also examined the expression of *ptc*, which is a direct transcriptional target of Ci (Alexandre *et al,*
{{cite key="embr202051861-bib-0003" doi="10.1101/gad.10.16.2003" pmid="8769644" text="embr202051861-bib-0003"}}). The stripe of staining with anti‐Ptc was much fainter in the dorsal part of the disc (Fig 4C). Thus, expression of *rpkRNAi* reduces Hh signalling in cells anterior to the compartment boundary. Knockdown of ATPα using *ap>ATPαRNAi* resulted in severely altered tissue morphology (Fig EV4C and D), and a reduction in anti‐Ptc staining (Fig EV4D), suggesting that expression of *ATPαRNAi* also reduces Hh signalling. We have shown earlier that antagonizing the function of the Na/K‐ATPase, of which ATPα is a component, with ouabain completely abolishes the patterned depolarization in this disc (Fig 1G).

To examine the effect of altering *rpk* expression on pathways other than Hh, we reduced *rpk* expression in the wing pouch using *rotund‐Gal4* and *Gal80TS* (hereafter *rnTS*) (Fig EV4B). Larvae were raised at 18°C and then shifted to 30°C for 48 h before dissection and staining. In these discs, anti‐Smo and anti‐Ci staining were clearly reduced in the wing pouch (Fig EV4E–F″). Anti‐Ptc staining was also clearly reduced (Fig EV4G–H′). All of these observations were consistent with reduced Hh signalling. We also observed a modest reduction in the width of the dorsoventral stripe of Wingless expression in discs expressing *rpk*‐RNAi (Fig EV4I–J″). More obvious was the absence of expression of the Notch and Wingless target gene, *cut* along the dorsoventral margin (Fig EV4K–L′). Thus, in addition to Hh signalling, altering *rpk* impacts other pathways as well.

## Manipulating Vmem regulates Smoothened localization in salivary glands

Cells of the wing imaginal disc are quite small and columnar, posing a challenge for subcellular imaging. Cells of the salivary gland are much larger than those of the wing disc, allowing for easier visualization of subcellular protein localization. Additionally, much work characterizing the regulation of Smo has been carried out in this tissue (Zhu *et al,*
{{cite key="embr202051861-bib-0059" doi="10.1101/gad.1080803" pmid="12730121" text="embr202051861-bib-0059"}}). To directly test whether or not altering *Vmem* can modulate Hh signalling, we used the bacterial sodium channel NaChBac, which can be used to cause membrane depolarization in insect cells by overexpression (Ren *et al,*
{{cite key="embr202051861-bib-0045" doi="10.1126/science.1065635" pmid="11743207" text="embr202051861-bib-0045"}}; Luan *et al,*
{{cite key="embr202051861-bib-0031" doi="10.1523/JNEUROSCI.3916-05.2006" pmid="16407556" text="embr202051861-bib-0031"}}; Nitabach *et al,*
{{cite key="embr202051861-bib-0037" doi="10.1523/JNEUROSCI.3915-05.2006" pmid="16407545" text="embr202051861-bib-0037"}}). Expression of NaChBac in the salivary gland using the Gal4 driver line *71B‐Gal4* showed a clear increase in membrane‐associated staining with anti‐Smo (Fig 5A, B and D) as well as increased expression of Ptc (Fig 5E and F). Correspondingly, increased expression of the mammalian potassium channel Kir2.1, which would be predicted to hyperpolarize *Drosophila* cells (Baines *et al,*
{{cite key="embr202051861-bib-0006" doi="10.1523/JNEUROSCI.21-05-01523.2001" pmid="11222642" text="embr202051861-bib-0006"}}; Hodge, {{cite key="embr202051861-bib-0018" doi="10.3389/neuro.02.013.2009" pmid="19750193" text="embr202051861-bib-0018"}}), reduces fluorescence at the cell surface and increases intracellular fluorescence (Fig 5C and D). Thus, sustained alteration in *Vmem* modulates Hh signalling as assessed by Smo localization and Ptc expression.

In order to investigate the short‐term consequences of altering *Vmem*, we used channelrhodopsin ChR2, which when exposed to blue light causes membrane depolarization (Nagel *et al,*
{{cite key="embr202051861-bib-0035" doi="10.1073/pnas.1936192100" pmid="14615590" text="embr202051861-bib-0035"}}; Schroll *et al,*
{{cite key="embr202051861-bib-0047" doi="10.1016/j.cub.2006.07.023" pmid="16950113" text="embr202051861-bib-0047"}}). In addition to providing a second independent way of depolarizing cells, this approach allowed us to examine short‐term changes in Hh signalling that occur in response to depolarization. Dissected, ChR2‐expressing salivary glands were either kept in darkness or exposed to activating light for variable intervals of time. Compared to glands kept in the dark, light‐exposed glands had higher levels of Smo at the cell membrane (Fig 5G–I), suggesting that even relatively short‐term depolarization can facilitate Smo accumulation at the cell surface. A time course showed that an increase in Smo membrane abundance was detectable as early as 10 min and appeared maximal after 25 min of activating light (Fig 5M–Q). A red light‐activated depolarizing channelrhodopsin ReaChR (Lin *et al,*
{{cite key="embr202051861-bib-0030" doi="10.1038/nn.3502" pmid="23995068" text="embr202051861-bib-0030"}}; Inagaki *et al,*
{{cite key="embr202051861-bib-0021" doi="10.1038/nmeth.2765" pmid="24363022" text="embr202051861-bib-0021"}}) also elicited a similar effect (Fig EV5A–C). Activation of ChR2 did not alter membrane abundance of the integrin component Mys (Bunch *et al,*
{{cite key="embr202051861-bib-0010" doi="10.1093/genetics/132.2.519" pmid="1427041" text="embr202051861-bib-0010"}}) or the integrin‐associated protein Talin (Brown *et al,*
{{cite key="embr202051861-bib-0009" doi="10.1016/s1534-5807(02)00290-3" pmid="12408808" text="embr202051861-bib-0009"}}; Fig EV5D–G′). In contrast, expression and activation of ChloC, a blue light‐activated anion channel which hyperpolarizes cells (Wietek *et al,*
{{cite key="embr202051861-bib-0053" doi="10.1126/science.1249375" pmid="24674867" text="embr202051861-bib-0053"}}; Wietek *et al,*
{{cite key="embr202051861-bib-0054" doi="10.1038/s41598-017-14330-y" pmid="29097684" text="embr202051861-bib-0054"}}), resulted in a reduction of Smo on the plasma membrane as well as in internal compartments (Fig 5J–L). This suggests that short‐term hyperpolarization generally reduces Smo levels, perhaps due to the fact that inactivated Smo is targeted for proteasome‐mediated degradation following internalization, as has been reported previously (Li *et al,*
{{cite key="embr202051861-bib-0029" doi="10.1371/journal.pbio.1001239" pmid="22253574" text="embr202051861-bib-0029"}}).

## Vmem regulates Smo membrane localization independently of Ptc in the wing disc

Since a chemiosmotic mechanism has been hypothesized to drive Ptc‐mediated inhibition of Smo (Myers *et al,*
{{cite key="embr202051861-bib-0034" doi="10.1073/pnas.1717891115" pmid="29229834" text="embr202051861-bib-0034"}}), we wondered if depolarization might reduce the inhibitory effect of Ptc on Smo. If this were the case, ectopically depolarizing cells of the posterior compartment of the wing disc should have no effect on Smo membrane localization, since Ptc is not expressed in these cells (Hooper & Scott, {{cite key="embr202051861-bib-0019" doi="10.1016/0092-8674(89)90021-4" pmid="2582494" text="embr202051861-bib-0019"}}; Nakano *et al,*
{{cite key="embr202051861-bib-0036" doi="10.1038/341508a0" pmid="2797178" text="embr202051861-bib-0036"}}). To test this, we expressed ChR2 in the dorsal compartment of the wing disc and exposed dissected wing discs to 25 min of activating light. Smo membrane abundance was increased in the anterior dorsal compartment of these discs as compared to discs not exposed to light (Fig 6A–C), indicating that depolarization has a similar effect on Smo membrane localization in the wing imaginal disc as in the salivary gland. A change in the dorsal portion of the posterior compartment was not readily apparent.

To test the effects of sustained depolarization during development, we expressed the red light‐activated optogenetic channel ReaChR, which is activatable through the larval cuticle, in the dorsal compartment of the wing disc. Animals were raised on a 12‐h light/dark cycle, and imaginal discs were harvested in the third larval instar and stained with an anti‐Smo antibody. Under these conditions, membrane abundance of Smo was markedly increased in the dorsal portion of both anterior and posterior compartments in these discs, as compared to the ventral compartments (Fig 6D and D′), indicating that depolarization can mediate increased Smo membrane abundance independently of Ptc. The tissue was also overgrown, in line with other reported phenotypes of Hh pathway hyperactivation (Christiansen *et al,*
{{cite key="embr202051861-bib-0011" doi="10.1016/j.mod.2012.05.009" pmid="22677792" text="embr202051861-bib-0011"}}). In the wing pouch, expression of the Hh target gene *ptc* was increased in the dorsal compartment of discs expressing *ap>ReaChR* (Fig 6E and E′). Thus, optogenetic manipulation of *Vmem*
*in vivo* can regulate Smo localization and abundance even in cells that do not express Ptc.

## Discussion

In this study, we show that *Vmem* is patterned in a spatiotemporal manner during development of the wing disc of *Drosophila* and that it regulates Hedgehog signalling at the compartment boundary. First, we have shown that cells immediately anterior to the compartment boundary are relatively more depolarized than cells elsewhere in the wing pouch. This region coincides with the A cells where Hh signalling is most active, as evidenced by upregulation of Ptc. Second, we found that the expression of at least two regulators of *Vmem*, the ENaC channel Rpk and the alpha subunit of the Na+/K+ ATPase are expressed at higher levels in this same portion of the disc. Third, by altering Hh signalling, we demonstrate that the expression of both Rpk and ATPα is increased in cells with increased Hh signalling. Fourth, by manipulating Hh signalling in the disc and using optogenetic methods, both in the salivary gland and wing disc, we show that membrane depolarization promotes Hh signalling as assessed by increased membrane localization of Smo, and expression of the target gene *ptc*. Thus, Hh‐induced signalling and membrane depolarization appear to mutually reinforce each other and thus contribute to the mechanisms that maintain the segregation of A and P cells at the compartment boundary.

## Developmentally regulated patterning of Vmem in the wing disc

We have observed two regions of increased DiBAC fluorescence in the wing imaginal disc. We did not observe obvious upregulation of Rpk and ATP*α* in other discs, and therefore, our studies have focused on the region immediately anterior to the A‐P compartment boundary in the wing disc. In the late L3 wing disc, we observed a region of increased DiBAC fluorescence in the A compartment in the vicinity of the D‐V boundary. This corresponds to a “zone of non‐proliferating cells” (ZNC) (O'Brochta & Bryant, {{cite key="embr202051861-bib-0038" doi="10.1038/313138a0" pmid="3917556" text="embr202051861-bib-0038"}}). Interestingly, the ZNC is different in the two compartments. In the A compartment, two rows of cells are arrested in G2 while in the P compartment, a single row of cells is arrested in G1 (Johnston & Edgar, {{cite key="embr202051861-bib-0024" doi="10.1038/27925" pmid="9665132" text="embr202051861-bib-0024"}}). Our observation of increased DiBAC fluorescence in the DV boundary of only the A compartment is consistent with previous reports that cells become increasingly depolarized as they traverse S‐phase and enter G2 (Cone, {{cite key="embr202051861-bib-0012" doi="10.1111/j.2164-0947.1969.tb02926.x" pmid="5257510" text="embr202051861-bib-0012"}}), reviewed in (Blackiston *et al,*
{{cite key="embr202051861-bib-0008" doi="10.4161/cc.8.21.9888" pmid="19823012" text="embr202051861-bib-0008"}}). In contrast, cells in G1 are thought to be more hyperpolarized. Additionally, we observed increased expression of the ENaC channel Rpk in two rows of cells at the D‐V boundary in the anterior compartment (Fig 2A″), indicating that increased expression of Rpk could contribute to the depolarization observed in those cells. We note, however, that the increased DiBAC fluorescence in these cells was not entirely eliminated by exposing discs to amiloride, indicating that other factors are also likely to contribute.

## How does membrane depolarization relate to Hh signalling?

Our data are consistent with a model where membrane depolarization and Hh‐induced signalling mutually reinforce each other in the cells immediately anterior to the compartment boundary. Both membrane depolarization and the presence of Hh seem necessary for normal levels of activation of the Hh signalling pathway in this region; neither alone is sufficient (Fig 7). First, we have shown that Hh signalling promotes membrane depolarization. We have also shown that the expression of Rpk just anterior to the A‐P compartment boundary is dependent upon Hh signalling. Elevated Rpk expression is not observed when a *hhts* allele is shifted to the restrictive temperature, and cells become more depolarized when Hh signalling is constitutively activated through expression of the *ci3m* allele. Previously published microarray data suggest that Rpk as well as another ENaC family channel Ppk29 are both enriched in cells that also express *ptc* (Willsey *et al,*
{{cite key="embr202051861-bib-0055" doi="10.7554/eLife.11491" pmid="26974344" text="embr202051861-bib-0055"}}). However, there is no antibody to assess Ppk29 expression currently. The sensitivity of the depolarization to amiloride indicates that these and other ENaC channels make an important contribution to the membrane depolarization.

Second, we have shown that the depolarization increases Hh signalling. The early stages of Hh signalling are still incompletely understood (reviewed by Petrov *et al,*
{{cite key="embr202051861-bib-0040" doi="10.1146/annurev-cellbio-100616-060847" pmid="28693388" text="embr202051861-bib-0040"}}). Hh is thought to bind to a complex of proteins that includes Ptc together with either Ihog or Boi. This alleviates an inhibitory effect on Smo, possibly by enabling its access to specific membrane sterols. Interestingly, it has recently been proposed that Ptc might function in its inhibitory capacity by a chemiosmotic mechanism where it functions as a Na+ channel (Myers *et al,*
{{cite key="embr202051861-bib-0034" doi="10.1073/pnas.1717891115" pmid="29229834" text="embr202051861-bib-0034"}}). An early outcome of Smo activation is its localization to the membrane where its C‐terminal tail becomes phosphorylated and its ubiquitylation and internalization are prevented (Zhang *et al,*
{{cite key="embr202051861-bib-0058" doi="10.1073/pnas.0408093101" pmid="15598741" text="embr202051861-bib-0058"}}; Li *et al,*
{{cite key="embr202051861-bib-0029" doi="10.1371/journal.pbio.1001239" pmid="22253574" text="embr202051861-bib-0029"}}). By manipulating channel expression in the wing disc, and by optogenetic experiments in both the salivary gland and wing disc, we have shown that membrane depolarization can promote Hh signalling as assessed by increased Smo membrane localization and increased expression of the target gene *ptc*. The time course of Smo activation is relatively rapid (over minutes) and is therefore unlikely to require new transcription and translation. In the P compartment, membrane Smo levels are elevated likely because of the complete absence of Ptc, and some downstream components of the Hh signalling pathway are known to be activated (Ramírez‐Weber *et al,*
{{cite key="embr202051861-bib-0044" doi="10.1016/s1097-2765(00)00046-0" pmid="10983993" text="embr202051861-bib-0044"}}). However, since Ci is not expressed in P cells, target gene expression is not induced. In the cells just anterior to the boundary, the partial inhibition of Ptc by Hh together with membrane depolarization seem to combine to achieve similar levels of Smo membrane localization. More anteriorly, the absence of this mutually reinforcing mechanism appears to result in Smo internalization (Fig 7).

Our experiments do not point to a single mechanism by which depolarization promotes Hh signalling. It is possible that depolarization results in increased Ca2+ levels by opening Ca2+channels at the plasma membrane or by promoting release from intracellular sources (e.g. the ER or mitochondria). Indeed, there is evidence that Ca2+ entry into the primary cilium promotes Hh signalling, and recent work shows that targets of Sonic Hedgehog (Shh) signalling during mammalian development is augmented by Ca2+ influx (Delling *et al,*
{{cite key="embr202051861-bib-0014" doi="10.1038/nature12833" pmid="24336288" text="embr202051861-bib-0014"}}; Klatt Shaw *et al,*
{{cite key="embr202051861-bib-0025" doi="10.1016/j.devcel.2018.04.013" pmid="29754802" text="embr202051861-bib-0025"}}). A second possibility is that membrane depolarization could, by a variety of mechanisms, activate the kinases that phosphorylate the C‐terminal tail of Smo and maintain it at the plasma membrane in an activated state. Depolarization could also impact electrostatic interactions at the membrane that make the localization of Smo at the membrane more favourable. Since Rpk and ATP*α* are expressed at higher levels in the cells that receive Hh, which have been postulated to make synapse‐like projections with cells that produce Hh (González‐Méndez *et al,*
{{cite key="embr202051861-bib-0016" doi="10.7554/eLife.24045" pmid="28825565" text="embr202051861-bib-0016"}}), it is conceivable that these channels could modulate synapse function. Additionally, while our work was under review, it has been reported that reducing glycolysis depletes ATP levels and results in depolarization in the wing imaginal disc, reducing the uptake of Hh pathway inhibitors and stabilizing Smo at the cell membrane (Spannl *et al,*
{{cite key="embr202051861-bib-0048" doi="10.15252/embj.2019101767" pmid="33021744" text="embr202051861-bib-0048"}}). Importantly, all these mechanisms are not mutually exclusive and their roles in Hh signalling are avenues for future research.

It is now generally accepted that both cell–cell signalling and mechanical forces have important roles in cell fate specification and morphogenesis. Our work here adds to a growing body of literature suggesting that changes in *Vmem*, a relatively understudied parameter, may also have important roles in development. Integrating such biophysical inputs with information about gene expression and gene regulation will lead to a more holistic understanding of development and morphogenesis.

## Materials and Methods

## Drosophila strains and husbandry

Animals were raised on standard medium as used by the Bloomington *Drosophila* Stock Center. All animals were raised at 25°C, except *ap*>*rpk‐RNAi* crosses, which were raised at 18°C to reduce lethality. Crosses using GAL80TS and the *hhTS2* allele were raised at 18°C and then upshifted to 30°C at the reported timepoints.

Stocks used in this study include the following: *hsFLP;; act<stop<Gal4, UAS‐RFP/S‐T, yw;ap‐Gal4/Cy0; TM2/TM6B*,;*;ap‐Gal4*,;*ptc>RFP;*, *w;;UAS‐Ci3 M*,;*; 71B‐Gal4*, and *w;UAS‐Kir2.1; UAS‐Kir2.1/TM6B* (from Kristin Scott, UC Berkeley, USA).

Stocks obtained from the Bloomington Stock Center (Bloomington, IN, USA) include *UAS‐ArcLight* (BL:51056)*, UAS‐rpk‐RNAi;* (BL:39053, 25847—data using BL:39053 are shown and confirmed with BL:25847)*, UAS‐NaChBac;* (BL:9466)*, UAS‐ChR2::mCherry;* (BL:28995)*, UAS‐ReaChR::Citrine;* (BL:53741)*, UAS‐ChloC::tdTom* (BL:76328)*, en‐Gal4;* (BL:6356),; *UAS‐Ptc‐RNAi;* (BL:55686).

## Live imaging and optogenetics

Larvae were washed with 70% EtOH and PBS prior to dissection. Live tissue was dissected in Schneider’s media (#21720001, Gibco), and care was taken to not damage or stretch tissue. For DiBAC staining, imaginal discs were incubated in 1.9 µM DiBAC4(3) (bis‐(1,3‐dibutylbarbituric acid) trimethine oxonol; DiBAC4(3); Molecular Probes)) in Schneider’s media for 10 min with gentle rotation. A small amount media was used to mount the discs, such that the addition of a coverslip did not destroy the tissue, and discs were imaged right away. 100 µM amiloride (#A7419, Sigma‐Aldrich) and 100 µM ouabain (#O3125, Sigma‐Aldrich) were added to DiBAC solution for pharmacology experiments. Discs imaged in FM4‐64 dye (#T13320, Thermo Fisher) were incubated in 9 µM FM4‐64, and imaged without washing, to preserve staining of the cell membrane.

For optogenetics experiments in the salivary gland, carcasses were dissected and cleaned (fat body removed) in Schneider’s medium. Carcasses were loaded onto a glass cover slip in a large drop of Schneider’s, and either kept in the dark (control condition) or exposed to activating light (480 nm for ChR2 and ChloC experiments, 647 nm for ReaChR experiments). After exposure, carcasses were immediately fixed and prepared for immunohistochemistry. For optogenetics experiments using the ChR2 channel in the wing imaginal disc, carcasses were dissected and cleaned (fat body removed) in Schneider’s medium, then either fixed (0 min activating light condition), or loaded onto a glass cover slip in a large drop of Schneider’s, and exposed to 25 min of activating light (480 nm). Following activation, discs were fixed and prepared for immunohistochemistry. For experiments using the ReaChR channel in the wing imaginal disc, flies were raised on a 12‐h light/dark cycle, and imaginal discs were harvested and prepared for immunohistochemistry during the third larval instar.

## Immunohistochemistry

Imaginal discs were dissected in phosphate‐buffered saline, fixed for 20 min in 4% PFA at room temperature, permeabilized in phosphate‐buffered saline with 0.1% Triton X‐100, and blocked in 10% Normal Goat Serum. Primary antibodies used were: rat anti‐Ci (1:10, #2A1; Developmental Studies Hybridoma Bank, DSHB), mouse anti‐Smo (1:10, #20C6; DSHB), rabbit anti‐Rpk (1:500) (gift from Dan Kiehart), mouse anti‐ATP*α* (1:100, #a5; DSHB), mouse anti‐Cut (1:100, #2B10; DSHB), mouse anti‐Wg (1:100, #4D4 DSHB), and mouse anti‐Ptc (1:50, #Apa1; DSHB). Secondary antibodies used were: goat anti‐rabbit 488 (#A32731; Invitrogen), goat anti‐mouse 488 (#A32723; Invitrogen), goat anti‐mouse 555 (#A32727; Invitrogen), goat anti‐rat 555 (#A‐21434; Invitrogen), goat anti‐mouse 647 (#A32728; Invitrogen), goat anti‐rabbit 647 (#A32733; Invitrogen) and goat anti‐rat 647 (#A‐21247; Invitrogen). Nuclei were stained with DAPI (1:1,000, Cell Signaling). Samples were imaged on a Zeiss Axio Imager.M2 with Apotome.2.

## Quantification and statistical analysis

Fluorescence intensity measurements were recorded using FIJI software (NIH, Bethesda, USA). *P* values were obtained using ANOVA and unpaired Student’s *t*‐tests (GraphPad). Error bars in all graphs are standard deviation. *P* value significance < 0.001: ***; 0.001 to 0.01: **; 0.01 to 0.05: *; > 0.05: not significant.

## Mosaic tissue generation

To generate clones expressing *ci3m* or *ptcRNAi*, *hsFLP;;act<STOP<UAS‐RFP/S‐T* virgin females were crossed to *UAS‐Ci3m* or *UAS‐PtcRNAi* males. Larvae were collected as described above, and vials were subjected to a 10 min heat shock in a 37°C water bath 48 h before dissection and live imaging in DiBAC, or fixation and preparation for immunohistochemistry.

## Author contributions

ME‐B and IKH conceived the study. ME‐B designed experiments, collected and analysed data, and prepared figures. ME‐B and IKH wrote the manuscript.

## Conflict of interest

The authors declare that they have no conflicts of interest.

## Supporting information

Expanded View Figures PDF

Click here for additional data file.

Review Process File

Click here for additional data file.

## Acknowledgements

We are indebted to Riku Yasutomi, who conducted related experiments that helped shape our thinking about this work, other members of the Hariharan laboratory, Ehud Isacoff, Diana Bautista, David Bilder, Kristin Scott, Henk Roelink, Michael Levin, Evan Miller, and Julia Lazzari‐Dean for helpful discussions and feedback. We also thank Diana Bautista, David Bilder, Kristin Scott, and Dan Kiehart for reagents and fly stocks. This work was funded by NIH grant R35 GM122490.

EMBO Reports (2021) 22: e51861.

## Data availability

This study includes no data deposited in external repositories.

## References

DrosophilaAdams DS, Levin M (2012) Measuring resting membrane potential using the fluorescent voltage reporters DiBAC4(3) and CC2‐DMPE. Cold Spring Harb Protoc
2012: 459–464DrosophilaAtsuta Y, Tomizawa RR, Levin M, Tabin CJ (2019) L‐type voltage‐gated Ca(2+) channel Ca(V)1.2 regulates chondrogenesis during limb development. Proc Natl Acad Sci USA
116: 21592–21601Aza‐Blanc P, Ramírez‐Weber FA, Laget MP, Schwartz C, Kornberg TB (1997) Proteolysis that is inhibited by hedgehog targets Cubitus interruptus protein to the nucleus and converts it to a repressor. Cell
89: 1043–1053DrosophilaBelus MT, Rogers MA, Elzubeir A, Josey M, Rose S, Andreeva V, Yelick PC, Bates EA (2018) Kir2.1 is important for efficient BMP signaling in mammalian face development. Dev Biol
444(Suppl 1): S297–s307Blackiston DJ, McLaughlin KA, Levin M (2009) Bioelectric controls of cell proliferation: ion channels, membrane voltage and the cell cycle. Cell Cycle
8: 3527–3536DrosophilaDrosophilaDrosophilain vitroDrosophilaDelling M, DeCaen PG, Doerner JF, Febvay S, Clapham DE (2013) Primary cilia are specialized calcium signalling organelles. Nature
504: 311–314Garty H (1994) Molecular properties of epithelial, amiloride‐blockable Na+ channels. FASEB J
8: 522–528González‐Méndez L, Seijo‐Barandiarán I, Guerrero I (2017) Cytoneme‐mediated cell‐cell contacts for Hedgehog reception. Elife
6: e24045Hamaratoglu F, Affolter M, Pyrowolakis G (2014) Dpp/BMP signaling in flies: from molecules to biology. Semin Cell Dev Biol
32: 128–136DrosophilaDrosophilaDrosophilaDrosophilaDrosophilaJiang J, Hui CC (2008) Hedgehog signaling in development and cancer. Dev Cell
15: 801–812DrosophilaKlatt Shaw D, Gunther D, Jurynec MJ, Chagovetz AA, Ritchie E, Grunwald DJ (2018) Intracellular calcium mobilization is required for sonic hedgehog signaling. Dev Cell
45: 512–525DrosophilaDrosophila melanogasterLee RT, Zhao Z, Ingham PW (2016) Hedgehog signalling. Development
143: 367–372DrosophilaLin JY, Knutsen PM, Muller A, Kleinfeld D, Tsien RY (2013) ReaChR: a red‐shifted variant of channelrhodopsin enables deep transcranial optogenetic excitation. Nat Neurosci
16: 1499–1508DrosophilaDrosophilaMorth JP, Pedersen BP, Toustrup‐Jensen MS, Sørensen TL, Petersen J, Andersen JP, Vilsen B, Nissen P (2007) Crystal structure of the sodium‐potassium pump. Nature
450: 1043–1049Myers BR, Neahring L, Zhang Y, Roberts KJ, Beachy PA (2017) Rapid, direct activity assays for Smoothened reveal Hedgehog pathway regulation by membrane cholesterol and extracellular sodium. Proc Natl Acad Sci USA
114: E11141–e11150Nagel G, Szellas T, Huhn W, Kateriya S, Adeishvili N, Berthold P, Ollig D, Hegemann P, Bamberg E (2003) Channelrhodopsin‐2, a directly light‐gated cation‐selective membrane channel. Proc Natl Acad Sci USA
100: 13940–13945DrosophilaNitabach MN, Wu Y, Sheeba V, Lemon WC, Strumbos J, Zelensky PK, White BH, Holmes TC (2006) Electrical hyperexcitation of lateral ventral pacemaker neurons desynchronizes downstream circadian oscillators in the fly circadian circuit and induces multiple behavioral periods. J Neurosci
26: 479–489DrosophilaPai VP, Lemire JM, Paré JF, Lin G, Chen Y, Levin M (2015) Endogenous gradients of resting potential instructively pattern embryonic neural tissue via Notch signaling and regulation of proliferation. J Neurosci
35: 4366–4385Petrov K, Wierbowski BM, Salic A (2017) Sending and receiving Hedgehog signals. Annu Rev Cell Dev Biol
33: 145–168et alDrosophilaRaleigh DR, Reiter JF (2019) Misactivation of Hedgehog signaling causes inherited and sporadic cancers. J Clin Invest
129: 465–475DrosophilaRen D, Navarro B, Xu H, Yue L, Shi Q, Clapham DE (2001) A prokaryotic voltage‐gated sodium channel. Science
294: 2372–2375Drosophilaet alDrosophilaSpannl S, Buhl T, Nellas I, Zeidan SA, Iyer KV, Khaliullina H, Schultz C, Nadler A, Dye NA, Eaton S (2020) Glycolysis regulates Hedgehog signalling via the plasma membrane potential. The EMBO Journal
39: e101767DrosophilaSundelacruz S, Levin M, Kaplan DL (2009) Role of membrane potential in the regulation of cell proliferation and differentiation. Stem Cell Rev Rep
5: 231–246DrosophilaDrosophilaWietek J, Wiegert JS, Adeishvili N, Schneider F, Watanabe H, Tsunoda SP, Vogt A, Elstner M, Oertner TG, Hegemann P (2014) Conversion of channelrhodopsin into a light‐gated chloride channel. Science
344: 409–412Wietek J, Rodriguez‐Rozada S, Tutas J, Tenedini F, Grimm C, Oertner TG, Soba P, Hegemann P, Wiegert JS (2017) Anion‐conducting channelrhodopsins with tuned spectra and modified kinetics engineered for optogenetic manipulation of behavior. Sci Rep
7: 14957Willsey HR, Zheng X, Carlos Pastor‐Pareja J, Willsey AJ, Beachy PA, Xu T (2016) Localized JNK signaling regulates organ size during development. Elife
5: e11491Wu F, Zhang Y, Sun B, McMahon AP, Wang Y (2017) Hedgehog signaling: from basic biology to cancer therapy. Cell Chem Biol
24: 252–280Xavier GM, Seppala M, Barrell W, Birjandi AA, Geoghegan F, Cobourne MT (2016) Hedgehog receptor function during craniofacial development. Dev Biol
415: 198–215Zhang C, Williams EH, Guo Y, Lum L, Beachy PA (2004) Extensive phosphorylation of Smoothened in Hedgehog pathway activation. Proc Natl Acad Sci USA
101: 17900–17907Drosophila

## Associated Data

## Supplementary Materials

Expanded View Figures PDF

Click here for additional data file.

Review Process File

Click here for additional data file.

## Data Availability Statement

This study includes no data deposited in external repositories.

## Bibliography

- {{cite key="embr202051861-bib-0001" doi="10.1083/jcb.140.1.143" pmid="9425162" text="embr202051861-bib-0001"}}  (1998). Adams CM, Anderson MG, Motto DG, Price MP, Johnson WA, Welsh MJ (1998) Ripped pocket and pickpocket, novel Drosophila DEG/ENaC subunits expressed in early development and in mechanosensory neurons. J Cell Biol
140: 143–152
- {{cite key="embr202051861-bib-0002" doi="10.1101/pdb.prot067702" pmid="22474652" text="embr202051861-bib-0002"}}  (2012). Adams DS, Levin M (2012) Measuring resting membrane potential using the fluorescent voltage reporters DiBAC4(3) and CC2‐DMPE. Cold Spring Harb Protoc
2012: 459–464
- {{cite key="embr202051861-bib-0003" doi="10.1101/gad.10.16.2003" pmid="8769644" text="embr202051861-bib-0003"}}  (1996). Alexandre C, Jacinto A, Ingham PW (1996) Transcriptional activation of hedgehog target genes in Drosophila is mediated directly by the cubitus interruptus protein, a member of the GLI family of zinc finger DNA‐binding proteins. Genes Dev
10
- {{cite key="embr202051861-bib-0004" doi="10.1073/pnas.1908981116" pmid="31591237" text="embr202051861-bib-0004"}}  (2019). Atsuta Y, Tomizawa RR, Levin M, Tabin CJ (2019) L‐type voltage‐gated Ca(2+) channel Ca(V)1.2 regulates chondrogenesis during limb development. Proc Natl Acad Sci USA
116: 21592–21601
- {{cite key="embr202051861-bib-0005" doi="10.1016/s0092-8674(00)80292-5" pmid="9215627" text="embr202051861-bib-0005"}}  (1997). Aza‐Blanc P, Ramírez‐Weber FA, Laget MP, Schwartz C, Kornberg TB (1997) Proteolysis that is inhibited by hedgehog targets Cubitus interruptus protein to the nucleus and converts it to a repressor. Cell
89: 1043–1053
- {{cite key="embr202051861-bib-0006" doi="10.1523/JNEUROSCI.21-05-01523.2001" pmid="11222642" text="embr202051861-bib-0006"}}  (2001). Baines RA, Uhler JP, Thompson A, Sweeney ST, Bate M (2001) Altered electrical properties in Drosophila neurons developing without synaptic transmission. J Neurosci
21: 1523–1531
- {{cite key="embr202051861-bib-0007" doi="10.1016/j.ydbio.2018.02.012" pmid="29571612" text="embr202051861-bib-0007"}}  (2018). Belus MT, Rogers MA, Elzubeir A, Josey M, Rose S, Andreeva V, Yelick PC, Bates EA (2018) Kir2.1 is important for efficient BMP signaling in mammalian face development. Dev Biol
444(Suppl 1): S297–s307
- {{cite key="embr202051861-bib-0008" doi="10.4161/cc.8.21.9888" pmid="19823012" text="embr202051861-bib-0008"}}  (2009). Blackiston DJ, McLaughlin KA, Levin M (2009) Bioelectric controls of cell proliferation: ion channels, membrane voltage and the cell cycle. Cell Cycle
8: 3527–3536
- {{cite key="embr202051861-bib-0009" doi="10.1016/s1534-5807(02)00290-3" pmid="12408808" text="embr202051861-bib-0009"}}  (2002). Brown NH, Gregory SL, Rickoll WL, Fessler LI, Prout M, White RA, Fristrom JW (2002) Talin is essential for integrin function in Drosophila
. Dev Cell
3: 569–579
- {{cite key="embr202051861-bib-0010" doi="10.1093/genetics/132.2.519" pmid="1427041" text="embr202051861-bib-0010"}}  (1992). Bunch TA, Salatino R, Engelsgjerd MC, Mukai L, West RF, Brower DL (1992) Characterization of mutant alleles of myospheroid, the gene encoding the β subunit of the Drosophila PS integrins. Genetics
132: 519–528
- {{cite key="embr202051861-bib-0011" doi="10.1016/j.mod.2012.05.009" pmid="22677792" text="embr202051861-bib-0011"}}  (2012). Christiansen AE, Ding T, Bergmann A (2012) Ligand‐independent activation of the Hedgehog pathway displays non‐cell autonomous proliferation during eye development in Drosophila
. Mech Dev
129: 98–108
- {{cite key="embr202051861-bib-0012" doi="10.1111/j.2164-0947.1969.tb02926.x" pmid="5257510" text="embr202051861-bib-0012"}}  (1969). Cone CD Jr (1969) Electroosmotic interactions accompanying mitosis initation in sarcoma cells in vitro
. Trans N Y Acad Sci
31: 404–427
- {{cite key="embr202051861-bib-0013" doi="10.1242/dev.146647" pmid="28684627" text="embr202051861-bib-0013"}}  (2017). Dahal GR, Pradhan SJ, Bates EA (2017) Inwardly rectifying potassium channels influence Drosophila wing morphogenesis by regulating Dpp release. Development
144: 2771–2783
- {{cite key="embr202051861-bib-0014" doi="10.1038/nature12833" pmid="24336288" text="embr202051861-bib-0014"}}  (2013). Delling M, DeCaen PG, Doerner JF, Febvay S, Clapham DE (2013) Primary cilia are specialized calcium signalling organelles. Nature
504: 311–314
- {{cite key="embr202051861-bib-0015" doi="10.1096/fasebj.8.8.8181670" pmid="8181670" text="embr202051861-bib-0015"}}  (1994). Garty H (1994) Molecular properties of epithelial, amiloride‐blockable Na+ channels. FASEB J
8: 522–528
- {{cite key="embr202051861-bib-0016" doi="10.7554/eLife.24045" pmid="28825565" text="embr202051861-bib-0016"}}  (2017). González‐Méndez L, Seijo‐Barandiarán I, Guerrero I (2017) Cytoneme‐mediated cell‐cell contacts for Hedgehog reception. Elife
6: e24045
- {{cite key="embr202051861-bib-0017" doi="10.1016/j.semcdb.2014.04.036" pmid="24813173" text="embr202051861-bib-0017"}}  (2014). Hamaratoglu F, Affolter M, Pyrowolakis G (2014) Dpp/BMP signaling in flies: from molecules to biology. Semin Cell Dev Biol
32: 128–136
- {{cite key="embr202051861-bib-0018" doi="10.3389/neuro.02.013.2009" pmid="19750193" text="embr202051861-bib-0018"}}  (2009). Hodge JJ (2009) Ion channels to inactivate neurons in Drosophila
. Front Mol Neurosci
2: 13
- {{cite key="embr202051861-bib-0019" doi="10.1016/0092-8674(89)90021-4" pmid="2582494" text="embr202051861-bib-0019"}}  (1989). Hooper JE, Scott MP (1989) The Drosophila patched gene encodes a putative membrane protein required for segmental patterning. Cell
59: 751–765
- {{cite key="embr202051861-bib-0020" doi="10.1242/dev.097097" pmid="24306105" text="embr202051861-bib-0020"}}  (2014). Hunter GL, Crawford JM, Genkins JZ, Kiehart DP (2014) Ion channels contribute to the regulation of cell sheet forces during Drosophila dorsal closure. Development
141: 325–334
- {{cite key="embr202051861-bib-0021" doi="10.1038/nmeth.2765" pmid="24363022" text="embr202051861-bib-0021"}}  (2014). Inagaki HK, Jung Y, Hoopfer ED, Wong AM, Mishra N, Lin JY, Tsien RY, Anderson DJ (2014) Optogenetic control of Drosophila using a red‐shifted channelrhodopsin reveals experience‐dependent influences on courtship. Nat Methods
11: 325–332
- {{cite key="embr202051861-bib-0022" doi="10.1242/dev.168898" pmid="30413531" text="embr202051861-bib-0022"}}  (2018). Ingham PW (2018) From Drosophila segmentation to human cancer therapy. Development
145: dev168898
- {{cite key="embr202051861-bib-0023" doi="10.1016/j.devcel.2008.11.010" pmid="19081070" text="embr202051861-bib-0023"}}  (2008). Jiang J, Hui CC (2008) Hedgehog signaling in development and cancer. Dev Cell
15: 801–812
- {{cite key="embr202051861-bib-0024" doi="10.1038/27925" pmid="9665132" text="embr202051861-bib-0024"}}  (1998). Johnston LA, Edgar BA (1998) Wingless and Notch regulate cell‐cycle arrest in the developing Drosophila wing. Nature
394: 82–84
- {{cite key="embr202051861-bib-0025" doi="10.1016/j.devcel.2018.04.013" pmid="29754802" text="embr202051861-bib-0025"}}  (2018). Klatt Shaw D, Gunther D, Jurynec MJ, Chagovetz AA, Ritchie E, Grunwald DJ (2018) Intracellular calcium mobilization is required for sonic hedgehog signaling. Dev Cell
45: 512–525
- {{cite key="embr202051861-bib-0026" doi="10.1186/s12861-015-0051-3" pmid="25591552" text="embr202051861-bib-0026"}}  (2015). Krüger J, Bohrmann J (2015) Bioelectric patterning during oogenesis: stage‐specific distribution of membrane potentials, intracellular pH and ion‐transport mechanisms in Drosophila ovarian follicles. BMC Dev Biol
15: 1
- {{cite key="embr202051861-bib-0027" doi="10.1002/j.1460-2075.1989.tb03364.x" pmid="2540956" text="embr202051861-bib-0027"}}  (1989). Lebovitz RM, Takeyasu K, Fambrough DM (1989) Molecular characterization and expression of the (Na+ + K+)‐ATPase alpha‐subunit in Drosophila melanogaster
. EMBO J
8: 193–202
- {{cite key="embr202051861-bib-0028" doi="10.1242/dev.120154" pmid="26839340" text="embr202051861-bib-0028"}}  (2016). Lee RT, Zhao Z, Ingham PW (2016) Hedgehog signalling. Development
143: 367–372
- {{cite key="embr202051861-bib-0029" doi="10.1371/journal.pbio.1001239" pmid="22253574" text="embr202051861-bib-0029"}}  (2012). Li S, Chen Y, Shi Q, Yue T, Wang B, Jiang J (2012) Hedgehog‐regulated ubiquitination controls smoothened trafficking and cell surface expression in Drosophila
. PLoS Biol
10: e1001239
- {{cite key="embr202051861-bib-0030" doi="10.1038/nn.3502" pmid="23995068" text="embr202051861-bib-0030"}}  (2013). Lin JY, Knutsen PM, Muller A, Kleinfeld D, Tsien RY (2013) ReaChR: a red‐shifted variant of channelrhodopsin enables deep transcranial optogenetic excitation. Nat Neurosci
16: 1499–1508
- {{cite key="embr202051861-bib-0031" doi="10.1523/JNEUROSCI.3916-05.2006" pmid="16407556" text="embr202051861-bib-0031"}}  (2006). Luan H, Lemon WC, Peabody NC, Pohl JB, Zelensky PK, Wang D, Nitabach MN, Holmes TC, White BH (2006) Functional dissection of a neuronal network required for cuticle tanning and wing expansion in Drosophila
. J Neurosci
26: 573–584
- {{cite key="embr202051861-bib-0032" doi="10.1016/0092-8674(93)90536-y" pmid="8252628" text="embr202051861-bib-0032"}}  (1993). Ma C, Zhou Y, Beachy PA, Moses K (1993) The segment polarity gene hedgehog is required for progression of the morphogenetic furrow in the developing Drosophila eye. Cell
75: 927–938
- {{cite key="embr202051861-bib-0033" doi="10.1038/nature06419" pmid="18075585" text="embr202051861-bib-0033"}}  (2007). Morth JP, Pedersen BP, Toustrup‐Jensen MS, Sørensen TL, Petersen J, Andersen JP, Vilsen B, Nissen P (2007) Crystal structure of the sodium‐potassium pump. Nature
450: 1043–1049
- {{cite key="embr202051861-bib-0034" doi="10.1073/pnas.1717891115" pmid="29229834" text="embr202051861-bib-0034"}}  (2017). Myers BR, Neahring L, Zhang Y, Roberts KJ, Beachy PA (2017) Rapid, direct activity assays for Smoothened reveal Hedgehog pathway regulation by membrane cholesterol and extracellular sodium. Proc Natl Acad Sci USA
114: E11141–e11150
- {{cite key="embr202051861-bib-0035" doi="10.1073/pnas.1936192100" pmid="14615590" text="embr202051861-bib-0035"}}  (2003). Nagel G, Szellas T, Huhn W, Kateriya S, Adeishvili N, Berthold P, Ollig D, Hegemann P, Bamberg E (2003) Channelrhodopsin‐2, a directly light‐gated cation‐selective membrane channel. Proc Natl Acad Sci USA
100: 13940–13945
- {{cite key="embr202051861-bib-0036" doi="10.1038/341508a0" pmid="2797178" text="embr202051861-bib-0036"}}  (1989). Nakano Y, Guerrero I, Hidalgo A, Taylor A, Whittle JR, Ingham PW (1989) A protein with several possible membrane‐spanning domains encoded by the Drosophila segment polarity gene patched. Nature
341: 508–513
- {{cite key="embr202051861-bib-0037" doi="10.1523/JNEUROSCI.3915-05.2006" pmid="16407545" text="embr202051861-bib-0037"}}  (2006). Nitabach MN, Wu Y, Sheeba V, Lemon WC, Strumbos J, Zelensky PK, White BH, Holmes TC (2006) Electrical hyperexcitation of lateral ventral pacemaker neurons desynchronizes downstream circadian oscillators in the fly circadian circuit and indu
- {{cite key="embr202051861-bib-0038" doi="10.1038/313138a0" pmid="3917556" text="embr202051861-bib-0038"}}  (1985). O'Brochta DA, Bryant PJ (1985) A zone of non‐proliferating cells at a lineage restriction boundary in Drosophila
. Nature
313: 138–141
- {{cite key="embr202051861-bib-0039" doi="10.1523/JNEUROSCI.1877-14.2015" pmid="25762681" text="embr202051861-bib-0039"}}  (2015). Pai VP, Lemire JM, Paré JF, Lin G, Chen Y, Levin M (2015) Endogenous gradients of resting potential instructively pattern embryonic neural tissue via Notch signaling and regulation of proliferation. J Neurosci
35: 4366–4385
- {{cite key="embr202051861-bib-0040" doi="10.1146/annurev-cellbio-100616-060847" pmid="28693388" text="embr202051861-bib-0040"}}  (2017). Petrov K, Wierbowski BM, Salic A (2017) Sending and receiving Hedgehog signals. Annu Rev Cell Dev Biol
33: 145–168
- {{cite key="embr202051861-bib-0041" doi="10.1016/s0092-8674(01)00342-7" pmid="11371347" text="embr202051861-bib-0041"}}  (2001). Plaster NM, Tawil R, Tristani‐Firouzi M, Canún S, Bendahhou S, Tsunoda A, Donaldson MR, Iannaccone ST, Brunt E, Barohn R
et al (2001) Mutations in Kir2.1 cause the developmental and episodic electrical phenotypes of Andersen's syndrome. Cel
- {{cite key="embr202051861-bib-0042" doi="10.1242/dev.126.19.4331" pmid="10477300" text="embr202051861-bib-0042"}}  (1999). Price MA, Kalderon D (1999) Proteolysis of cubitus interruptus in Drosophila requires phosphorylation by protein kinase A. Development
126: 4331–4339
- {{cite key="embr202051861-bib-0043" doi="10.1172/JCI120850" pmid="30707108" text="embr202051861-bib-0043"}}  (2019). Raleigh DR, Reiter JF (2019) Misactivation of Hedgehog signaling causes inherited and sporadic cancers. J Clin Invest
129: 465–475
- {{cite key="embr202051861-bib-0044" doi="10.1016/s1097-2765(00)00046-0" pmid="10983993" text="embr202051861-bib-0044"}}  (2000). Ramírez‐Weber FA, Casso DJ, Aza‐Blanc P, Tabata T, Kornberg TB (2000) Hedgehog signal transduction in the posterior compartment of the Drosophila wing imaginal disc. Mol Cell
6: 479–485
- {{cite key="embr202051861-bib-0045" doi="10.1126/science.1065635" pmid="11743207" text="embr202051861-bib-0045"}}  (2001). Ren D, Navarro B, Xu H, Yue L, Shi Q, Clapham DE (2001) A prokaryotic voltage‐gated sodium channel. Science
294: 2372–2375
- {{cite key="embr202051861-bib-0046" doi="10.1073/pnas.1208866110" pmid="23248276" text="embr202051861-bib-0046"}}  (2013). Roy M, Sivan‐Loukianova E, Eberl DF (2013) Cell‐type‐specific roles of Na+/K+ ATPase subunits in Drosophila auditory mechanosensation. Proc Natl Acad Sci USA
110: 181–186
- {{cite key="embr202051861-bib-0047" doi="10.1016/j.cub.2006.07.023" pmid="16950113" text="embr202051861-bib-0047"}}  (2006). Schroll C, Riemensperger T, Bucher D, Ehmer J, Völler T, Erbguth K, Gerber B, Hendel T, Nagel G, Buchner E
et al (2006) Light‐induced activation of distinct modulatory neurons triggers appetitive or aversive learning in Drosophila larvae. C
- {{cite key="embr202051861-bib-0048" doi="10.15252/embj.2019101767" pmid="33021744" text="embr202051861-bib-0048"}}  (2020). Spannl S, Buhl T, Nellas I, Zeidan SA, Iyer KV, Khaliullina H, Schultz C, Nadler A, Dye NA, Eaton S (2020) Glycolysis regulates Hedgehog signalling via the plasma membrane potential. The EMBO Journal
39: e101767
- {{cite key="embr202051861-bib-0049" doi="10.1242/dev.124.22.4697" pmid="9409685" text="embr202051861-bib-0049"}}  (1997). Strigini M, Cohen SM (1997) A Hedgehog activity gradient contributes to AP axial patterning of the Drosophila wing. Development
124: 4697–4705
- {{cite key="embr202051861-bib-0050" doi="10.1007/s12015-009-9080-2" pmid="19562527" text="embr202051861-bib-0050"}}  (2009). Sundelacruz S, Levin M, Kaplan DL (2009) Role of membrane potential in the regulation of cell proliferation and differentiation. Stem Cell Rev Rep
5: 231–246
- {{cite key="embr202051861-bib-0051" doi="10.1016/0092-8674(94)90175-9" pmid="8287482" text="embr202051861-bib-0051"}}  (1994). Tabata T, Kornberg TB (1994) Hedgehog is a signaling protein with a key role in patterning Drosophila imaginal discs. Cell
76: 89–102
- {{cite key="embr202051861-bib-0052" doi="10.1016/j.cell.2012.03.045" pmid="22632976" text="embr202051861-bib-0052"}}  (2012). Thistle R, Cameron P, Ghorayshi A, Dennison L, Scott K (2012) Contact chemoreceptors mediate male‐male repulsion and male‐female attraction during Drosophila courtship. Cell
149: 1140–1151
- {{cite key="embr202051861-bib-0053" doi="10.1126/science.1249375" pmid="24674867" text="embr202051861-bib-0053"}}  (2014). Wietek J, Wiegert JS, Adeishvili N, Schneider F, Watanabe H, Tsunoda SP, Vogt A, Elstner M, Oertner TG, Hegemann P (2014) Conversion of channelrhodopsin into a light‐gated chloride channel. Science
344: 409–412
- {{cite key="embr202051861-bib-0054" doi="10.1038/s41598-017-14330-y" pmid="29097684" text="embr202051861-bib-0054"}}  (2017). Wietek J, Rodriguez‐Rozada S, Tutas J, Tenedini F, Grimm C, Oertner TG, Soba P, Hegemann P, Wiegert JS (2017) Anion‐conducting channelrhodopsins with tuned spectra and modified kinetics engineered for optogenetic manipulation of behavior. S
- {{cite key="embr202051861-bib-0055" doi="10.7554/eLife.11491" pmid="26974344" text="embr202051861-bib-0055"}}  (2016). Willsey HR, Zheng X, Carlos Pastor‐Pareja J, Willsey AJ, Beachy PA, Xu T (2016) Localized JNK signaling regulates organ size during development. Elife
5: e11491
- {{cite key="embr202051861-bib-0056" doi="10.1016/j.chembiol.2017.02.010" pmid="28286127" text="embr202051861-bib-0056"}}  (2017). Wu F, Zhang Y, Sun B, McMahon AP, Wang Y (2017) Hedgehog signaling: from basic biology to cancer therapy. Cell Chem Biol
24: 252–280
- {{cite key="embr202051861-bib-0057" doi="10.1016/j.ydbio.2016.02.009" pmid="26875496" text="embr202051861-bib-0057"}}  (2016). Xavier GM, Seppala M, Barrell W, Birjandi AA, Geoghegan F, Cobourne MT (2016) Hedgehog receptor function during craniofacial development. Dev Biol
415: 198–215
- {{cite key="embr202051861-bib-0058" doi="10.1073/pnas.0408093101" pmid="15598741" text="embr202051861-bib-0058"}}  (2004). Zhang C, Williams EH, Guo Y, Lum L, Beachy PA (2004) Extensive phosphorylation of Smoothened in Hedgehog pathway activation. Proc Natl Acad Sci USA
101: 17900–17907
- {{cite key="embr202051861-bib-0059" doi="10.1101/gad.1080803" pmid="12730121" text="embr202051861-bib-0059"}}  (2003). Zhu AJ, Zheng L, Suyama K, Scott MP (2003) Altered localization of Drosophila smoothened protein activates hedgehog signal transduction. Genes Dev
17: 1240–1252
