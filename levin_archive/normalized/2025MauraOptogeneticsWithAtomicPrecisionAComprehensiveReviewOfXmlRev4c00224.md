---
title: "\\"Optogenetics"
year: "2025"
doi: "10.1021/acs.chemrev.4c00224"
source_format: "xml"
source_path: "levin_archive/papers/2025MauraOptogeneticsWithAtomicPrecisionAComprehensiveReviewOf.xml"
quality: "ok"
quality_reasons: ""
---

# \"Optogenetics
with Atomic Precision—A Comprehensive
Review of Optical Control of Protein Function through Genetic Code
Expansion

## Abstract

Conditional
control of protein activity is important
in order to
elucidate the particular functions and interactions of proteins, their
regulators, and their substrates, as well as their impact on the behavior
of a cell or organism. Optical control provides a perhaps optimal
means of introducing spatiotemporal control over protein function
as it allows for tunable, rapid, and noninvasive activation of protein
activity in its native environment. One method of introducing optical
control over protein activity is through the introduction of photocaged
and photoswitchable noncanonical amino acids (ncAAs) through genetic
code expansion in cells and animals. Genetic incorporation of photoactive
ncAAs at key residues in a protein provides a tool for optical activation,
or sometimes deactivation, of protein activity. Importantly, the incorporation
site can typically be rationally selected based on structural, mechanistic,
or computational information. In this review, we comprehensively summarize
the applications of photocaged lysine, tyrosine, cysteine, serine,
histidine, glutamate, and aspartate derivatives, as well as photoswitchable
phenylalanine analogues. The extensive and diverse list of proteins
that have been placed under optical control demonstrates the broad
applicability of this methodology.

## Introduction

1Conditional control over
protein activity is a critical goal in
the study of the functions and interactions of proteins. Optical control
has several advantages over other control modalities, as it enables
both spatial and temporal control over protein activity, is noninvasive
in cells and animals, and is easily tunable both in wavelength and
amplitude.{{cite key="ref1" doi="10.1021/cb500176x" pmid="24819585" text="Baker et al., 2014"}}−{{cite key="ref3" doi="10.1021/ja413063e" pmid="24456115" text="Velema et al., 2014"}} Photoregulation is also minimally toxic, allowing
for use in living organisms.{{cite key="ref3" doi="10.1021/ja413063e" pmid="24456115" text="Velema et al., 2014"}} A variety
of approaches have been used to introduce optical control over protein
activity.

Traditional optogenetics utilizes naturally occurring
photosensitive
domains genetically fused to proteins of interest.{{cite key="ref1" doi="10.1021/cb500176x" pmid="24819585" text="Baker et al., 2014"}},{{cite key="ref2" doi="10.1515/hsz-2021-0417" pmid="35355495" text="Kneuttinger, 2022"}} These
domains can be linked to protein activity in a variety of ways. Upon
irradiation, these domains can undergo a conformational change that
affects protein activity, can dimerize to bring two halves of a split
protein together, or can release a protein from steric inhibition.{{cite key="ref1" doi="10.1021/cb500176x" pmid="24819585" text="Baker et al., 2014"}},{{cite key="ref2" doi="10.1515/hsz-2021-0417" pmid="35355495" text="Kneuttinger, 2022"}} Commonly utilized photosensitive domains include light-oxygen-voltage
(LOV) domains, cryptochromes, phytochromes, and opsin ion channels.{{cite key="ref1" doi="10.1021/cb500176x" pmid="24819585" text="Baker et al., 2014"}},{{cite key="ref2" doi="10.1515/hsz-2021-0417" pmid="35355495" text="Kneuttinger, 2022"}},{{cite key="ref4" doi="10.1038/ncomms7256" pmid="25708714" text="Kawano et al., 2015"}} These systems have been used in
a wide variety of applications, including introducing photocontrol
over ion channels, recombinases, GTPases, and several other proteins.{{cite key="ref1" doi="10.1021/cb500176x" pmid="24819585" text="Baker et al., 2014"}},{{cite key="ref5" doi="10.1038/nature08241" pmid="19693014" text="Wu et al., 2009"}}−{{cite key="ref9" doi="10.1038/nature12466" pmid="23877069" text="Konermann et al., 2013"}}

Photopharmacology takes an alternate approach to linking protein
activity to light exposure.{{cite key="ref2" doi="10.1515/hsz-2021-0417" pmid="35355495" text="Kneuttinger, 2022"}},{{cite key="ref3" doi="10.1021/ja413063e" pmid="24456115" text="Velema et al., 2014"}},{{cite key="ref10" doi="10.1021/acs.chemrev.8b00037" pmid="29985590" text="Hull et al., 2018"}},{{cite key="ref11" doi="10.1021/acs.accounts.5b00129" pmid="26103428" text="Broichhagen et al., 2015"}} It utilizes photoactive protein
antagonists or agonists that feature either photolabile or photoswitchable
motifs to optically regulate binding. Light irradiation decages or
reversibly isomerizes the ligand, thereby increasing or decreasing
binding affinity. Photoswitchable ligands can also be tethered to
the protein itself.{{cite key="ref2" doi="10.1515/hsz-2021-0417" pmid="35355495" text="Kneuttinger, 2022"}},{{cite key="ref12" doi="10.1016/j.neuron.2019.10.036" pmid="31784287" text="Acosta-Ruiz et al., 2020"}}−{{cite key="ref15" doi="10.1038/nchem.2253" pmid="26100803" text="Tsai et al., 2015"}} Photopharmocological methods
have been applied to a wide range of small molecule ligands, including
cofactors, neurotransmitters, kinase and microtubule inhibitors, as
well as proteolysis targeting chimeras (PROTACs).{{cite key="ref16" doi="10.3390/cancers13133237" pmid="34209493" text="Dunkel et al., 2021"}}−{{cite key="ref19" doi="10.1021/jacs.9b12718" pmid="31927988" text="Naro et al., 2020"}}

A third method for optical
control of protein activity is the incorporation
of photoactive noncanonical amino acids (ncAAs) into proteins via
genetic code expansion in cells and animals.{{cite key="ref20" doi="10.1021/acschembio.8b00520" pmid="30125487" text="Brown et al., 2018"}}−{{cite key="ref25" doi="10.1021/acs.biochem.1c00286" pmid="34196546" text="Shandell et al., 2021"}} These ncAAs include photocaged amino acids, which feature photolabile
protecting groups–so-called caging groups–and photoswitchable
ncAAs, which undergo configurational changes upon irradiation.{{cite key="ref2" doi="10.1515/hsz-2021-0417" pmid="35355495" text="Kneuttinger, 2022"}},{{cite key="ref21" doi="10.1016/j.cbpa.2018.07.011" pmid="30056281" text="Courtney et al., 2018"}},{{cite key="ref26" doi="10.1021/cr300177k" pmid="23256727" text="Klan et al., 2013"}},{{cite key="ref27" doi="10.1016/B978-0-12-817840-9.00009-6" text="Choi, 2020"}} Genetic code expansion allows for the incorporation of small (<300
Da), minimally disruptive caging groups{{cite key="ref28" doi="10.1021/jacsau.2c00654" pmid="36873677" text="Nadendla et al., 2023"}} with genetically determined specificity, allowing for temporary
perturbation of protein activity without major changes to the overall
protein structure, as is the case of fusions with photoactive domains.
Identification of sites for caging can generally be placed on a rational
foundation based on structural or mechanistic information, such as
key residues required for catalytic activity, substrate binding, protein–protein
interactions, etc.{{cite key="ref2" doi="10.1515/hsz-2021-0417" pmid="35355495" text="Kneuttinger, 2022"}},{{cite key="ref5" doi="10.1038/nature08241" pmid="19693014" text="Wu et al., 2009"}},{{cite key="ref7" doi="10.1002/adbi.202000541" pmid="34028213" text="He et al., 2021"}},{{cite key="ref29" doi="10.1002/anie.202300681" pmid="37026576" text="Kobauri et al., 2023"}} Decaging through light exposure generates
the wild-type protein, allowing for the study of protein activity
with spatial and temporal precision, without the need for fusion constructs.{{cite key="ref2" doi="10.1515/hsz-2021-0417" pmid="35355495" text="Kneuttinger, 2022"}},{{cite key="ref30" doi="10.1002/anie.201700171" pmid="28521066" text="Ankenbruck et al., 2018"}},{{cite key="ref31" doi="10.1016/bs.mie.2022.12.003" pmid="36948704" text="Hiefinger et al., 2023"}} While caging groups have also
been introduced into proteins and peptides synthetically, genetic
code expansion eliminates the need for delivery of the caged protein
into cells or animals and dramatically reduces synthetic requirements.{{cite key="ref30" doi="10.1002/anie.201700171" pmid="28521066" text="Ankenbruck et al., 2018"}},{{cite key="ref32" doi="10.1016/j.cbpa.2005.09.002" pmid="16182597" text="Lawrence, 2005"}}−{{cite key="ref34" doi="10.1039/D0CS01434F" pmid="34320043" text="Mangubat-Medina et al., 2021"}}

A wide range of photoactive ncAAs have been
genetically incorporated
into proteins in a number of systems, including bacterial cells, mammalian
cells, yeast, zebrafish, nematodes, frogs, and mice.{{cite key="ref20" doi="10.1021/acschembio.8b00520" pmid="30125487" text="Brown et al., 2018"}},{{cite key="ref35" doi="10.1016/j.copbio.2011.12.027" pmid="22237016" text="Hoesl et al., 2012"}}−{{cite key="ref37" doi="10.1007/978-1-4939-7574-7_17" pmid="29405004" text="Kang et al., 2018"}} A number of amino acids, including lysine, tyrosine,
cysteine, serine, histidine, glutamate, and aspartate have been caged
with photolabile groups, while phenylalanine derivates containing
photoswitchable motifs have also been generated. This review aims
to comprehensively summarize the development and application of genetic
code expansion with photocontrolled amino acids.

## Genetic
Code Expansion

2A brief overview
of genetic code expansion is provided below. For
a more in-depth discussion of the different parts and their engineering,
please see the other reviews in this special issue of *Chem.
Rev.* At its core, genetic code expansion is the reprograming
of a stop codon, most commonly the UAG amber stop codon, for site-specific
incorporation of an ncAA by the ribosome (Figure 1).{{cite key="ref22" doi="10.1016/j.cbpa.2005.10.011" pmid="16260173" text="Xie et al., 2005"}},{{cite key="ref25" doi="10.1021/acs.biochem.1c00286" pmid="34196546" text="Shandell et al., 2021"}},{{cite key="ref38" doi="10.1146/annurev-biochem-060713-035737" pmid="24555827" text="Chin, 2014"}}−{{cite key="ref41" doi="10.1038/nature24031" pmid="28980641" text="Chin, 2017"}} The amber stop codon is the least frequently occurring stop codon
in many organisms, including bacterial and mammalian cells.{{cite key="ref20" doi="10.1021/acschembio.8b00520" pmid="30125487" text="Brown et al., 2018"}} For example, only around 9% of stop codons in *E. coli* are amber codons, allowing for reprogramming without
affecting organism viability.{{cite key="ref20" doi="10.1021/acschembio.8b00520" pmid="30125487" text="Brown et al., 2018"}},{{cite key="ref22" doi="10.1016/j.cbpa.2005.10.011" pmid="16260173" text="Xie et al., 2005"}},{{cite key="ref36" doi="10.1042/EBC20180042" pmid="31092687" text="Nodling et al., 2019"}}

Two components need to be added to a cell for successful
genetic
code expansion: 1) a unique tRNA that recognizes the amber codon,
and 2) a cognate tRNA synthetase (RS) that acylates this tRNA with
the desired ncAA (see Table 1).{{cite key="ref20" doi="10.1021/acschembio.8b00520" pmid="30125487" text="Brown et al., 2018"}} These two parts need to be
orthogonal to the endogenous protein biosynthetic machinery in the
selected organism. Specifically, the tRNA should not be a substrate
for an endogenous synthetase and the synthetase should not recognize
an endogenous amino acid nor acylate an endogenous tRNA. There are
a variety of synthetase/tRNA pairs that have been optimized for this
purpose, including the TyrRS/TyrT pair from the archaea *M.
jannaschii* (*Mj*TyrRS), LeuRS and TyrRS from *E. coli (Ec*LeuRS and *Ec*TyrRS), TrpRS from
yeast, and the PylRS/PylT pair from a variety of archaea including *M. mazei* (*Mm*PylRS), *M. barkeri* (*Mb*PylRS), and *M. alvus* (*Ma*PylRS).{{cite key="ref20" doi="10.1021/acschembio.8b00520" pmid="30125487" text="Brown et al., 2018"}},{{cite key="ref36" doi="10.1042/EBC20180042" pmid="31092687" text="Nodling et al., 2019"}},{{cite key="ref42" doi="10.1002/anie.201301094" pmid="23554007" text="Chatterjee et al., 2013"}}

The greatest limitation of
the *Mj*TyrRS system
is its lack of orthogonality in eukaryotic cells. A number of *E. coli* synthetases have been employed for genetic code
expansion in yeast and mammalian systems, including *Ec*TyrRS and *Ec*LeuRS.{{cite key="ref43" doi="10.1093/nar/gkf589" pmid="12409460" text="Sakamoto et al., 2002"}},{{cite key="ref44" doi="10.1038/nchembio.2007.44" pmid="17965709" text="Lemke et al., 2007"}} While *E. coli* LeuT is directly orthogonal in yeast, *B.
stearothermophilus* TyrT is used in place of the *E.
coli* TyrT for genetic code expansion in mammalian cells due
to the inclusion of a necessary internal promoter sequence.{{cite key="ref43" doi="10.1093/nar/gkf589" pmid="12409460" text="Sakamoto et al., 2002"}} The most common synthetase/tRNA pair used in
modern genetic code expansion is the PylRS/PylT pair.{{cite key="ref45" doi="10.1016/j.bbapap.2014.03.002" pmid="24631543" text="Wan et al., 2014"}} PylT is a natural amber suppressor and PylRS is orthogonal
in both pro- and eukaryotic cells. PylRS also has a large hydrophobic
active site evolved to recognize pyrrolysine{{cite key="ref20" doi="10.1021/acschembio.8b00520" pmid="30125487" text="Brown et al., 2018"}} and does not feature an editing domain, unlike other synthetases.{{cite key="ref45" doi="10.1016/j.bbapap.2014.03.002" pmid="24631543" text="Wan et al., 2014"}} The deep binding pocket of PylRS is distant
from its catalytic core, allowing mutations of residues around the
pocket for recognition of bulkier ncAAs without risking interruption
of catalytic activity.{{cite key="ref45" doi="10.1016/j.bbapap.2014.03.002" pmid="24631543" text="Wan et al., 2014"}}

The most
commonly used PylRS synthetases are those from *M. mazei* and *M. barkeri*.{{cite key="ref20" doi="10.1021/acschembio.8b00520" pmid="30125487" text="Brown et al., 2018"}},{{cite key="ref36" doi="10.1042/EBC20180042" pmid="31092687" text="Nodling et al., 2019"}},{{cite key="ref45" doi="10.1016/j.bbapap.2014.03.002" pmid="24631543" text="Wan et al., 2014"}}*Mm*PylRS and *Mb*PylRS
share a highly conserved catalytic core, but have N-terminal
regions of varying lengths.{{cite key="ref20" doi="10.1021/acschembio.8b00520" pmid="30125487" text="Brown et al., 2018"}} A chimeric
synthetase consisting of the more soluble N-terminal domain of *Mb*PylRS and the more catalytically active C-terminal domain
of *Mm*PylRS has also been used for ncAA incorporation,
and has shown even higher rates of incorporation than either individual
synthetase.{{cite key="ref46" doi="10.1038/nchembio.2474" pmid="29035361" text="Bryson et al., 2017"}} The PylRS from *M.
alvus* has also been recently used for ncAA incorporation.{{cite key="ref47" doi="10.1021/acschembio.2c00639" pmid="36383641" text="Avila-Crump et al., 2022"}}*Ma*PylRS overcomes some of the
limitations of *Mb*PylRS and *Mm*PylRS
as it has a simpler structure than the classic PylRS isoforms, providing
increased solubility and stability.{{cite key="ref47" doi="10.1021/acschembio.2c00639" pmid="36383641" text="Avila-Crump et al., 2022"}}*Ma*PylRS lacks the N-terminal domain of the classic *Mb* or *Mm*PylRS synthetases, which recognizes
the T-arm and variable loop of PylT. Otherwise, the structure of *Ma*PylRS is similar to other PylRS, but only shares around
35% sequence similarity.{{cite key="ref47" doi="10.1021/acschembio.2c00639" pmid="36383641" text="Avila-Crump et al., 2022"}}

For incorporation
of a given ncAA, a synthetase must be found that
is able to acylate the desired tRNA with the ncAA of interest. The
most commonly used method of synthetase optimization involves alternating
rounds of positive and negative genetic selection starting with a
library of synthetase mutants, where incorporation of a ncAA either
results in cell survival or cell death, respectively.{{cite key="ref48" doi="10.1016/bs.mie.2021.03.009" pmid="34120719" text="Galles et al., 2021"}} Chloramphenicol acetyl transferase is often used for positive
selections, as introduction of an amber stop codon into the enzyme
only results in bacterial cell survival in the presence of chloramphenicol
if a ncAA is encoded. Failure to incorporate the ncAA results in cell
death in the presence of the antibiotic.{{cite key="ref48" doi="10.1016/bs.mie.2021.03.009" pmid="34120719" text="Galles et al., 2021"}} This positive selection method does not eliminate synthetase mutants
that may incorporate endogenous amino acids instead of the desired
ncAA, however. To account for this issue, a subsequent round of negative
selection is conducted using a barnase lethality gene or uracil phosphoribosyltransferase
(UPRT) gene with a premature amber stop codon.{{cite key="ref48" doi="10.1016/bs.mie.2021.03.009" pmid="34120719" text="Galles et al., 2021"}},{{cite key="ref49" doi="10.1016/j.bmcl.2009.04.007" pmid="19398201" text="Melancon et al., 2009"}} Cell survival in the absence of the ncAA then validates the lack
of endogenous amino acid incorporation. Repeating this series of positive
and negative selections with a library of mutant synthetases results
in the identification of a mutant that is specific for incorporation
of the desired ncAA with minimal background incorporation of endogenous
amino acids.{{cite key="ref50" doi="10.1126/science.1060077" pmid="11313494" text="Wang et al., 2001"}}

Other selection markers
have also been used in synthetase selections,
such as *LacZ*, *His3*, *Ura3*, or fluorescent markers.{{cite key="ref51" doi="10.1128/jb.00385-22" pmid="36695595" text="Gong et al., 2023"}}−{{cite key="ref53" doi="10.1021/ja040175z" pmid="15521721" text="Wu et al., 2004"}} Fluorescent markers allow for
rapid characterization of hits through methods such as fluorescence
automated cell sorting (FACS).{{cite key="ref51" doi="10.1128/jb.00385-22" pmid="36695595" text="Gong et al., 2023"}} Most phenotypic-based
methods of selection, however, suffer from some level of inconsistency.{{cite key="ref54" doi="10.1016/j.cbpa.2018.07.014" pmid="30059834" text="Vargas-Rodriguez et al., 2018"}} Relative protein expression levels or solubility
of different synthetase mutants may prevent identification of true
hit synthetases. To overcome this limitation, multiplex automated
genome engineering (MAGE) has been employed for synthetase optimization
through the generation of chromosomally integrated libraries of *Mj*TyrRS mutants.{{cite key="ref55" doi="10.1038/nbt.3372" pmid="26571098" text="Amiram et al., 2015"}} In addition
to the aminoacyl tRNA synthetase, a selection marker, specifically
a UAG-containing *tolC,* is also introduced into the
genome, making cells sensitive to the presence of colicin E1. Consistent
amounts of both proteins are expressed, giving a more accurate readout
of amino acid incorporation.{{cite key="ref54" doi="10.1016/j.cbpa.2018.07.014" pmid="30059834" text="Vargas-Rodriguez et al., 2018"}},{{cite key="ref55" doi="10.1038/nbt.3372" pmid="26571098" text="Amiram et al., 2015"}} After a series of rounds
of MAGE using a pool of single stranded DNA oligonucleotides, a round
of negative selection exposing cells expressing *tolC*-UAG to colicin E1 without exposure to the ncAA of interest, followed
by a FACS-based round of positive selection with GFP-UAG, leads to
the identification of optimal synthetases.{{cite key="ref55" doi="10.1038/nbt.3372" pmid="26571098" text="Amiram et al., 2015"}}

Other methods of synthetase engineering include phage-assisted
continuous or noncontinuous evolution (PACE or PANCE), tRNA extension
(tREX) and its derivatives such as tRNA display, and a method that
selects for tRNA-acylation without ribosomal translation (START);
however, these methods have not yet been used to generate a synthetase
for incorporation of photoactive ncAAs.{{cite key="ref46" doi="10.1038/nchembio.2474" pmid="29035361" text="Bryson et al., 2017"}} Next-generation sequencing has enabled tracking of the success of
each synthetase in libraries used in any of these methods, revealing
the relative abundance of each mutant from a pool of those that passed
the selection process.{{cite key="ref56" doi="10.1038/s41586-023-06897-6" pmid="38200312" text="Dunkelmann et al., 2024"}}−{{cite key="ref60" doi="10.1016/j.humimm.2021.02.012" pmid="33745759" text="Hu et al., 2021"}} Some residues that are often mutated in the generation of synthetase
libraries include those that form the amino acid binding pocket in *Mm*PylRS, such as A302, L305, Y306, L309, N346, C348, and
W417.{{cite key="ref45" doi="10.1016/j.bbapap.2014.03.002" pmid="24631543" text="Wan et al., 2014"}} Y384 is also often mutated, as
it is part of the flexible region that restructures from a random
loop to form a cap on top of the binding pocket upon amino acid interaction.
Studies of crystal structures of synthetases bound to their ncAAs
have helped to elucidate these key residues and their interactions
with ncAA substrates to facilitate the design of subsequent synthetase
libraries.{{cite key="ref61" doi="10.3390/ijms231810399" pmid="36142308" text="Hosaka et al., 2022"}} Synthetase libraries might
also be computationally designed based on the likelihood of certain
mutations for introducing ncAA specificity.{{cite key="ref62" doi="10.3390/ijms20092343" pmid="31083552" text="Baumann et al., 2019"}}

Methods of tRNA optimization have also been developed, such
as
the virus-assisted directed evolution strategies (VADER and VADER
2.0) for genetic code expansion in mammalian systems, which use tRNA
libraries paired with adeno-associated virus (AAV) particles with
a TAG codon in their capsid proteins to isolate active tRNA through
the ability of the virus to replicate.{{cite key="ref57" doi="10.1038/s41592-022-01706-w" pmid="36550276" text="Jewel et al., 2023"}},{{cite key="ref58" doi="10.1002/anie.202316428" pmid="38279536" text="Jewel et al., 2024"}} Using an azide-containing
ncAA to test for incorporation, subsequent dibenzocyclooctyne (DBCO)-biotin
treatment and streptavidin pulldown allows for labeling and isolation
of AAV particles with tRNA that incorporated the ncAA and separation
of mutants that only incorporated natural amino acids into capsid
proteins. As current methods of genetic code expansion in mammalian
cells require hundreds of tRNA-expressing genes per cell, optimization
methods such as these that decrease the necessary copies of tRNA will
further streamline synthetase identification.{{cite key="ref63" doi="10.1021/acssynbio.6b00092" pmid="27482719" text="Zheng et al., 2017"}},{{cite key="ref64" doi="10.1080/19420862.2019.1684749" pmid="31775561" text="Roy et al., 2020"}}

With the evolution of many tRNA/RS pairs, genetic code expansion
has been used to encode photoactive ncAAs in a variety of organisms,
including *E. coli*, mammalian cells, *C. elegans*, zebrafish, frogs, and mice.{{cite key="ref20" doi="10.1021/acschembio.8b00520" pmid="30125487" text="Brown et al., 2018"}},{{cite key="ref35" doi="10.1016/j.copbio.2011.12.027" pmid="22237016" text="Hoesl et al., 2012"}},{{cite key="ref36" doi="10.1042/EBC20180042" pmid="31092687" text="Nodling et al., 2019"}},{{cite key="ref65" doi="10.1093/procel/pwad051" pmid="37847216" text="Guo et al., 2024"}} A variety of *E. coli* strains have been designed to increase mutagenesis efficiency, such
as those with all native amber stop codons replaced with alternate
stop codons, or those with release factor 1 (RF1) deleted, preventing
competition between RF1 and the suppressor tRNA for the amber stop
codon.{{cite key="ref23" doi="10.3389/fbioe.2020.598577" pmid="33195171" text="Chung et al., 2020"}},{{cite key="ref25" doi="10.1021/acs.biochem.1c00286" pmid="34196546" text="Shandell et al., 2021"}}

While GCE is a versatile tool that
has allowed for the generation
of a plethora of ncAA-containing proteins, it also faces limitations.
Obtaining synthetases that are specific for a given ncAA can be a
difficult task, and some ncAAs are unable to be incorporated via GCE,
e.g., due to their toxicity.{{cite key="ref24" doi="10.1021/jacs.0c11938" pmid="33756076" text="Manandhar et al., 2021"}},{{cite key="ref66" doi="10.1021/bp060369d" pmid="17269666" text="Liao, 2007"}} While many ncAAs have
become commercially available, that is not universally the case.{{cite key="ref23" doi="10.3389/fbioe.2020.598577" pmid="33195171" text="Chung et al., 2020"}} Lastly, while GCE is most established in cell
culture, it has only been demonstrated in select animals to date.{{cite key="ref20" doi="10.1021/acschembio.8b00520" pmid="30125487" text="Brown et al., 2018"}},{{cite key="ref65" doi="10.1093/procel/pwad051" pmid="37847216" text="Guo et al., 2024"}}

## Lysine

3Caged lysine derivates are frequently
used to achieve optical control
over enzyme activity. Installation of a light-removable protecting
group eliminates its positive charge, preventing electrostatic interactions
such as those with negatively charged nucleic acids, and inhibiting
post-translational modifications such as acetylation, acylation, methylation,
and ubiquitination.{{cite key="ref68" doi="10.1021/ja910688s" pmid="20218600" text="Gautier et al., 2010"}},{{cite key="ref120" doi="10.1002/cbic.201900757" pmid="32187807" text="Zhou et al., 2020"}},{{cite key="ref165" doi="10.3389/fcell.2021.664553" pmid="33996820" text="Baldensperger et al., 2021"}} Photolabile caging groups also add steric bulk to the side-chain,
offering the ability to block a substrate from entering an active
site or interacting with other key residues.{{cite key="ref70" doi="10.1021/acschembio.3c00028" pmid="37272594" text="Brown et al., 2023"}},{{cite key="ref115" doi="10.1002/cbic.201600624" pmid="28120472" text="Luo et al., 2017"}},{{cite key="ref166" doi="10.1021/jo035774n" pmid="15202882" text="Endo et al., 2004"}} The high frequency of essential
lysines in enzymes has allowed photocaged lysines to be utilized in
a variety of applications, including methods to control gene expression,
cell signaling, protein degradation, and protein activity through
the caging of a diverse set of proteins ranging from recombinases
to kinases, helicases, polymerases, and many more (see Table 2).

One of the earliest genetically encoded
photocaged
lysines was
the *o*-nitrobenzyl-caged lysine **ONBK** (Figure 2).{{cite key="ref67" doi="10.1002/anie.200900683" pmid="19378306" text="Chen et al., 2009"}} An optimized *Mm*PylRS for incorporation
of **ONBK** was isolated through a series of chloramphenicol
resistance-based positive selections and barnase-based negative selections
with a library of PylRS mutants containing five randomized residues
around the pyrrolysine binding site. A synthetase with four mutations
was identified (ONBKRS, see Table 1) and used to successfully incorporate **ONBK** into sfGFP and EGFP in *E. coli* and mammalian cells,
respectively, as confirmed by mass spectrometry analysis.{{cite key="ref67" doi="10.1002/anie.200900683" pmid="19378306" text="Chen et al., 2009"}}

Addition of an electron donating group onto the
benzene of the *o*-nitrobenzyl caging group red-shifts
its absorbance.{{cite key="ref26" doi="10.1021/cr300177k" pmid="23256727" text="Klan et al., 2013"}},{{cite key="ref68" doi="10.1021/ja910688s" pmid="20218600" text="Gautier et al., 2010"}},{{cite key="ref143" doi="10.1021/ja4051026" pmid="23931657" text="Hemphill et al., 2013"}} Therefore, the photocaged lysine
genetically encoded for use in the greatest number of applications
is nitropiperonylmethyloxycarbonyl lysine, **PCK** (Figure 2). This ncAA has
been successfully incorporated in a range of organisms, including *E. coli*, yeast, mammalian cells, and *C. elegans*.{{cite key="ref68" doi="10.1021/ja910688s" pmid="20218600" text="Gautier et al., 2010"}},{{cite key="ref134" doi="10.1021/sb400192a" pmid="24933258" text="Engelke et al., 2014"}},{{cite key="ref167" doi="10.7554/eLife.67075" pmid="34350826" text="Davis et al., 2021"}},{{cite key="ref168" doi="10.1021/ja104609m" pmid="20925334" text="Hancock et al., 2010"}} In addition to its red-shifted absorbance, **PCK** also decages to yield a ketone byproduct, in comparison
to the more reactive aldehyde released by **ONBK.**({{cite key="ref68" doi="10.1021/ja910688s" pmid="20218600" text="Gautier et al., 2010"}},{{cite key="ref143" doi="10.1021/ja4051026" pmid="23931657" text="Hemphill et al., 2013"}}) The α-methyl group of **PCK** also enhances its decaging
kinetics.{{cite key="ref169" doi="10.1016/S0925-4005(00)00731-0" text="Berroy et al., 2001"}} As in the case of **ONBK**, a synthetase containing four mutations (PCKRS, Table 1) around the ncAA binding pocket
was obtained through a double-sieve selection process and was confirmed
by electrospray ionization mass spectrometry (ESI-MS) and MS/MS to
incorporate **PCK** into myoglobin in *E. coli*.{{cite key="ref68" doi="10.1021/ja910688s" pmid="20218600" text="Gautier et al., 2010"}}

A number of coumarin-caged lysines
have also been developed.{{cite key="ref69" doi="10.1021/ja5055862" pmid="25341086" text="Luo et al., 2014"}},{{cite key="ref70" doi="10.1021/acschembio.3c00028" pmid="37272594" text="Brown et al., 2023"}} Coumarin acts not only
as a highly light-sensitive caging group,
but also allows the ncAA to serve as a fluorescent probe.{{cite key="ref69" doi="10.1021/ja5055862" pmid="25341086" text="Luo et al., 2014"}} Hydroxycoumarin (**HCK**) and bromo-hydroxycoumarin
lysine, (**BrCK,**Figure 2) were first designed to decage with blue and near-IR
light, respectively.{{cite key="ref69" doi="10.1021/ja5055862" pmid="25341086" text="Luo et al., 2014"}}**HCK** undergoes single photon decaging while **BrCK** undergoes
two-photon decaging, allowing greater spatial control over decaging
and increased tissue penetration from the longer wavelength light.
Both ncAAs were incorporated with an *Mb*PylRS bearing
the mutations Y271A and L274 M (HCKRS, Table 1).{{cite key="ref69" doi="10.1021/ja5055862" pmid="25341086" text="Luo et al., 2014"}} Y271A is
a mutation known to facilitate incorporation of *N*ε-carbamate-linked lysines, while L274 M removes
steric bulk at the back of the hydrophobic pocket, allowing space
for greater flexibility of the ncAA side chain.{{cite key="ref69" doi="10.1021/ja5055862" pmid="25341086" text="Luo et al., 2014"}} These mutations also position the caging group to undergo
a π-stacking interaction with W382, as well as an H-bonding
interaction between the hydroxyl group of the coumarin and D373. Both
ncAAs also maintain key interactions with residues known to play roles
in ncAA recognition, such as H-bonding between the carbamate carbonyl
and N311, and the carboxylic acid and R295.{{cite key="ref69" doi="10.1021/ja5055862" pmid="25341086" text="Luo et al., 2014"}} Both **HCK** and **BrCK** have been incorporated
in *E. coli* and mammalian cells, and **HCK** has additionally been incorporated in zebrafish and *Xenopus*.{{cite key="ref69" doi="10.1021/ja5055862" pmid="25341086" text="Luo et al., 2014"}},{{cite key="ref149" doi="10.1002/cbic.201800040" pmid="29701891" text="Brown et al., 2018"}}

In 2023, aminocoumarin lysine **ACK** (Figure 2) was developed as an improvement
upon the **HCK** scaffold and was predicted to decage 3.4-times
more efficiently than **HCK**.{{cite key="ref70" doi="10.1021/acschembio.3c00028" pmid="37272594" text="Brown et al., 2023"}} The amino analogue **ACK** features a 2.1-fold higher extinction
coefficient, a red-shifted λmax from 330 to 348 nm,
a quantum yield almost twice that of **HCK** (0.04 vs 0.025,
respectively), and a wider pH range in which it can successfully decage
(pH 5–8). Further, **ACK** is recognized by the same
synthetase as **HCK** and **BrCK**, and has been
successfully incorporated into proteins in *E. coli*, mammalian cells, and zebrafish.{{cite key="ref70" doi="10.1021/acschembio.3c00028" pmid="37272594" text="Brown et al., 2023"}} Recent
modifications to **ONBK** have also been made, including
the addition of α-substitutions and expansion of π-electron
systems to improve decaging efficiency.{{cite key="ref170" doi="10.1002/cptc.202300312" text="Wesalo et al., 2024"}} Specifically, 1-(2-nitrophenyl)-ethyl lysine (**NPEK,**Figure 2) was encoded
into proteins in mammalian cells using HCKRS (Table 1). Expansion on the π-electron system
of **ONBK** yielded nitrodibenzylfuranyl lysine (**NDBFK**, Figure 2), which
was also encoded using HCKRS and has fast decaging kinetics.{{cite key="ref170" doi="10.1002/cptc.202300312" text="Wesalo et al., 2024"}}

Photocaged lysines have been used to
introduce photocontrol over
a wide variety of functions ranging from gene expression to post-translational
modifications and cell signaling. Some of the early work utilizing
photocaged lysines involved controlling gene expression with light.{{cite key="ref112" doi="10.1021/ja512664v" pmid="25905628" text="Hemphill et al., 2015"}},{{cite key="ref134" doi="10.1021/sb400192a" pmid="24933258" text="Engelke et al., 2014"}},{{cite key="ref143" doi="10.1021/ja4051026" pmid="23931657" text="Hemphill et al., 2013"}},{{cite key="ref148" doi="10.1039/C6CC03934K" pmid="27277957" text="Luo et al., 2016"}},{{cite key="ref149" doi="10.1002/cbic.201800040" pmid="29701891" text="Brown et al., 2018"}},{{cite key="ref167" doi="10.7554/eLife.67075" pmid="34350826" text="Davis et al., 2021"}},{{cite key="ref171" doi="10.1016/bs.mie.2019.04.004" pmid="31370934" text="Brown et al., 2019"}},{{cite key="ref172" doi="10.1093/nar/gkab1168" pmid="34882769" text="Xi et al., 2022"}} One approach incorporated **PCK** into T7 RNA polymerase
(T7RNAp) to optically activate transcription of DNA into mRNA and
short hairpin RNA (shRNA) in mammalian cells.{{cite key="ref143" doi="10.1021/ja4051026" pmid="23931657" text="Hemphill et al., 2013"}} By introducing a caged bacteriophage polymerase into mammalian
cells, an orthogonal system of gene expression is introduced that
will not be activated by endogenous mammalian machinery.{{cite key="ref143" doi="10.1021/ja4051026" pmid="23931657" text="Hemphill et al., 2013"}} Expression of introduced genes of interest
under a T7 promoter would then solely occur after irradiation activates
the T7RNAp and transcription is initiated (Figure 3A). K631 is a crucial residue that stabilizes
an incoming NTP by forming an H-bond with its α-phosphate (Figure 3B).{{cite key="ref143" doi="10.1021/ja4051026" pmid="23931657" text="Hemphill et al., 2013"}} Introducing a bulky caging group at K631 sterically occludes
NTPs from the active site while also eliminating the positive charge
on lysine, preventing interaction with the NTP. Successful introduction
of optical control was demonstrated through use of firefly luciferase
and EGFP reporters under the control of T7 promoters in HEK293T cells
(Figure 3C).{{cite key="ref143" doi="10.1021/ja4051026" pmid="23931657" text="Hemphill et al., 2013"}} Optical control of
RNA interference was also demonstrated using T7RNAp-K631**PCK** to regulate transcription of a short hairpin RNA (shRNA). Specifically,
Eg5, a gene that encodes a motor protein involved in mitosis, was
silenced through light-triggered shRNA expression as exhibited through
the formation of binucleated cells, a known phenotype of Eg5 inhibition.{{cite key="ref143" doi="10.1021/ja4051026" pmid="23931657" text="Hemphill et al., 2013"}},{{cite key="ref173" doi="10.1091/mbc.e05-02-0167" pmid="15843429" text="Zhu et al., 2005"}},{{cite key="ref174" doi="10.1016/j.semcdb.2010.01.019" pmid="20109572" text="Ferenz et al., 2010"}} RNA inhibition was further shown
through qRT-PCR analysis of cellular RNA extracts before and after
irradiation. A 55% reduction in Eg5 mRNA was observed after irradiation,
matching the gene silencing caused by wild-type T7RNAp.{{cite key="ref143" doi="10.1021/ja4051026" pmid="23931657" text="Hemphill et al., 2013"}} This technology can be paired with any gene
or shRNA of interest under a T7 promoter to control gene expression
or inhibition via light, making it a widely applicable tool. T7RNAp
was also caged with a photocaged tyrosine (section 4).{{cite key="ref144" doi="10.1002/cbic.201000041" pmid="20301166" text="Chou et al., 2010"}}

Another early approach
to activating gene expression
through light
exposure involved optically controlling transcription factor localization.
Three nuclear localization sequences (NLS) were caged with **PCK** or **ONBK** for temporal control over protein translocation
into the nucleus: 1) the NLS of SatB1 (termed OptoNLS), 2) the NLS
of TDP-43, and 3) the bipartite NLS of p53.{{cite key="ref68" doi="10.1021/ja910688s" pmid="20218600" text="Gautier et al., 2010"}},{{cite key="ref134" doi="10.1021/sb400192a" pmid="24933258" text="Engelke et al., 2014"}} OptoNLS was used to control nuclear localization of FOXO3, a transcription
factor regulating apoptosis and implicated in tumorigenesis.{{cite key="ref134" doi="10.1021/sb400192a" pmid="24933258" text="Engelke et al., 2014"}} The OptoNLS is designed such that the NLS is
situated between a gene of interest (EGFP, FOXO3, etc.) and mCherry,
with **PCK** inserted at the critical K29, blocking translocation
until irradiation (Figure 4A). Optical control over nuclear import of FOXO3-OptoNLS-**PCK**-mCherry was demonstrated through mCherry localization
to the nucleus after 120 s of irradiation and subsequent, slower activation
of EGFP expression from an upstream FOXO transcriptional element (Figure 4B). Notably, quantitative translocation of FOXO3-OptoNLS corresponds
to quantitative decaging, demonstrating a unique aspect of optically
controlled nuclear localization compared to caged enzymes.

Similarly, TEV protease was fused to OptoNLS to
optically control
protein cleavage. Initial mislocalization of substrate and enzyme
to two different cellular compartments prevented substrate cleavage,
but simple irradiation induced nuclear import, and proteolysis of
the now colocalized substrate was observed.{{cite key="ref134" doi="10.1021/sb400192a" pmid="24933258" text="Engelke et al., 2014"}} A nuclear-localized mCherry-SATB1TEV-GFP fusion was used
as a reporter for TEV protease activity. Upon irradiation and nuclear
localization of the protease, mCherry is cleaved from GFP, leading
to diffusion of the fluorescent protein throughout the cell, which
is easily imaged. Importantly, no background cleavage was observed
in the absence of light exposure. Thus, this approach could be paired
with any protein that is exclusively functional in the nucleus.

OptoNLS was also fused to Yes-associated protein (YAP) to study
its role in tumor invasion.{{cite key="ref135" doi="10.1016/j.isci.2021.102185" pmid="33718837" text="Illes et al., 2021"}} Although
high nuclear YAP levels have been associated with tumor invasion,
it was unknown whether nuclear localization caused this behavior or
was merely a correlation.{{cite key="ref175" doi="10.1016/j.ccell.2016.05.005" pmid="27300434" text="Zanconato et al., 2016"}} To study this
process, YAP was fused to OptoNLS (optoYAP), and irradiation of tumor
spheroids containing optoYAP led to the display of a larger number
of invading cells than the nonirradiated control.{{cite key="ref135" doi="10.1016/j.isci.2021.102185" pmid="33718837" text="Illes et al., 2021"}} Selective irradiation in a specific area of the spheroid
also exclusively led to localized invasion, further demonstrating
that nuclear localization of YAP was essential to trigger tumor invasion.

Another NLS, derived from TDP-43, was also caged with **ONBK**.{{cite key="ref136" doi="10.1016/j.bpc.2024.107191" pmid="38290242" text="Shadish et al., 2024"}} TDP-43 is a DNA/RNA binding protein
involved in regulation of RNA processing.{{cite key="ref176" doi="10.1038/s12276-020-00513-7" pmid="33051572" text="Jo et al., 2020"}} Although a primarily nuclear protein, it is localized to the cytosol
in times of cellular stress, where it forms protein condensates.{{cite key="ref177" doi="10.1038/s41598-018-25767-0" pmid="29765078" text="Khalfallah et al., 2018"}} To study these condensates, K48 in the NLS
of the protein was caged with **ONBK**.{{cite key="ref136" doi="10.1016/j.bpc.2024.107191" pmid="38290242" text="Shadish et al., 2024"}} Acetylation of this residue is known to prevent TDP-43
nuclear localization, so addition of the bulky caging group at this
position was predicted to have the same effect.{{cite key="ref136" doi="10.1016/j.bpc.2024.107191" pmid="38290242" text="Shadish et al., 2024"}},{{cite key="ref178" doi="10.1038/s41467-022-28822-7" pmid="35264561" text="Garcia Morato et al., 2022"}} Using a caged TDP-43-mRuby fusion reporter, nuclear import was shown
to be dependent upon irradiation. The condensates formed by nonirradiated
caged protein were studied using fluorescence recovery after photobleaching
(FRAP) experiments, which revealed that the condensates included insoluble
aggregates as well as more liquid-like condensates.{{cite key="ref136" doi="10.1016/j.bpc.2024.107191" pmid="38290242" text="Shadish et al., 2024"}}

Finally, the bipartite NLS of the tumor suppressor
p53 was also
caged at the key lysine residue K305, which is located in the basic
domain of the NLS.{{cite key="ref68" doi="10.1021/ja910688s" pmid="20218600" text="Gautier et al., 2010"}} This site is required
for binding of importin α, the nuclear import factor that binds
the NLS in the first step of nuclear translocation.{{cite key="ref179" doi="10.1074/jbc.274.46.32699" pmid="10551826" text="Liang et al., 1999"}} This **PCK**-caged NLS was not as tightly controlled
as OptoNLS and suffered from notable leakage into the nucleus before
decaging; however, nuclear transport after decaging occurred within
seconds and the precise starting time point allowed for kinetic measurements.{{cite key="ref68" doi="10.1021/ja910688s" pmid="20218600" text="Gautier et al., 2010"}} Overall, these studies demonstrate that a photocaged
NLS can act as a broadly applicable tool for controlling the activity
of any nuclear-active protein.

Another prominent target of lysine
photocaging for optical control
over gene expression has been Cre recombinase, an enzyme that can
lead to the insertion, deletion, or inversion of a DNA sequence encoded
between two *loxP* sites, each containing 13-base pair
sequences flanking an 8-base pair asymmetric sequence (Figure 5A).{{cite key="ref148" doi="10.1039/C6CC03934K" pmid="27277957" text="Luo et al., 2016"}},{{cite key="ref149" doi="10.1002/cbic.201800040" pmid="29701891" text="Brown et al., 2018"}},{{cite key="ref167" doi="10.7554/eLife.67075" pmid="34350826" text="Davis et al., 2021"}},{{cite key="ref171" doi="10.1016/bs.mie.2019.04.004" pmid="31370934" text="Brown et al., 2019"}},{{cite key="ref172" doi="10.1093/nar/gkab1168" pmid="34882769" text="Xi et al., 2022"}} Cre recombinase has been widely
used as a genome engineering tool for studying gene function, and
optical control provides an additional layer of precision by providing
temporally and spatially restricted DNA recombination events and thereby
gene expression.{{cite key="ref180" doi="10.1021/acs.chemrev.6b00077" pmid="27163859" text="Meinke et al., 2016"}},{{cite key="ref181" doi="10.1016/j.jbc.2021.100509" pmid="33676891" text="Tian et al., 2021"}} Photocaging of Cre recombinase
using tyrosine and histidine analogues is also discussed in sections 4 and 7, respectively. The enzyme has a critical active site lysine,
K201, that is highly conserved across the Int family of recombinases
and is required for enzyme activity.{{cite key="ref148" doi="10.1039/C6CC03934K" pmid="27277957" text="Luo et al., 2016"}} K201 interacts with the minor groove of the target DNA, forming
hydrogen bonds with the 5′- and 4′-O of the −1
sugar and the N3 of the +1 guanine base (Figure 5B).{{cite key="ref148" doi="10.1039/C6CC03934K" pmid="27277957" text="Luo et al., 2016"}},{{cite key="ref149" doi="10.1002/cbic.201800040" pmid="29701891" text="Brown et al., 2018"}},{{cite key="ref182" doi="10.1093/nar/gkq384" pmid="20462863" text="Gibb et al., 2010"}} Cre recombinase has been caged in mammalian cells, zebrafish, and *C. elegans* through the incorporation of photocaged lysines
at K201.{{cite key="ref148" doi="10.1039/C6CC03934K" pmid="27277957" text="Luo et al., 2016"}},{{cite key="ref149" doi="10.1002/cbic.201800040" pmid="29701891" text="Brown et al., 2018"}},{{cite key="ref167" doi="10.7554/eLife.67075" pmid="34350826" text="Davis et al., 2021"}},{{cite key="ref171" doi="10.1016/bs.mie.2019.04.004" pmid="31370934" text="Brown et al., 2019"}},{{cite key="ref172" doi="10.1093/nar/gkab1168" pmid="34882769" text="Xi et al., 2022"}} Caging of this lysine was first demonstrated in HEK293T cells through
the introduction of **PCK** at this site and confirmed through
use of a Cre-stoplight reporter, in which a DsRed gene is followed
by a stop codon and flanked by *loxP* sites on either
side, all upstream of an EGFP gene (Figure 5A).{{cite key="ref148" doi="10.1039/C6CC03934K" pmid="27277957" text="Luo et al., 2016"}},{{cite key="ref183" doi="10.2144/01315st03" pmid="11730010" text="Yang et al., 2001"}} This reporter therefore
produces red fluorescence in the absence of Cre-mediated recombination
and green fluorescence after DsRed excision by the recombinase. Precise
spatiotemporal control over Cre recombinase activation was demonstrated
through patterned irradiation of a layer of HEK cells (Figure 5C).{{cite key="ref148" doi="10.1039/C6CC03934K" pmid="27277957" text="Luo et al., 2016"}} Further, tuning of DNA recombination based on light exposure was
demonstrated by a longer irradiation of the right eye of the smiley
face than the left eye.

Utilizing the coumarin lysine, **HCK**-photocaged
Cre
recombinase was used to track cell differentiation in zebrafish embryos
(Figure 5D).{{cite key="ref149" doi="10.1002/cbic.201800040" pmid="29701891" text="Brown et al., 2018"}} By selectively irradiating specific cells at
early stages of development in zebrafish embryos, the differentiation
of these early cells and the tissues that they form can be traced
to their final identity during development by tracking their fluorescence
using a Cre-stoplight-like reporter with an EGFP gene followed by
an mCherry gene (Figure 5E).{{cite key="ref149" doi="10.1002/cbic.201800040" pmid="29701891" text="Brown et al., 2018"}},{{cite key="ref183" doi="10.2144/01315st03" pmid="11730010" text="Yang et al., 2001"}} As the reporter is integrated into the zebrafish
genome, the genomic modification by Cre recombinase in the selectively
irradiated cells is passed down to their daughter cells, allowing
for the progeny of these cells to be lineage traced.

Another
application of photocaged Cre recombinase used **PCK**-caged
enzyme to elucidate the roles played by individual cells in
neuronal pathways of *C. elegans*.{{cite key="ref167" doi="10.7554/eLife.67075" pmid="34350826" text="Davis et al., 2021"}} The gene encoding for Chrimson, an optogenetic ion channel,
was placed after a transcriptional terminator that was located between
two *loxP* sites so that the channel would be expressed
in the presence of active Cre recombinase. The individual neurons
PLMR or PLML, the right or left posterior lateral microtubule (PLM)
touch sensory neurons of *C. elegans*, respectively,
were then irradiated to selectively activate DNA recombination in
one cell at a time and lead to bilateral Chrimson expression. These
individual neurons could then be activated by 470 nm irradiation of
the Chrimson optogenetic channel to determine the difference in behavioral
responses caused by just one or both neurons being activated. This
methodology has broad applications as it provides a novel means of
probing the roles played by individual neurons in pathways of interest.

In a second approach to genetic code expansion in *C. elegans*, a quadruplet codon, UAGA, instead of the more common UAG triplet
codon, was suppressed to incorporate **PCK**.{{cite key="ref172" doi="10.1093/nar/gkab1168" pmid="34882769" text="Xi et al., 2022"}} Incorporation was attempted using different
combinations of mutated PylT scaffolds and anticodon loops. A specific
quadruplet tRNA, tRNA(M15/UAGA-1), led to incorporation rates of 30–50%
of those seen with triplet tRNA. Although not as successful as classic
triplet genetic code expansion, the use of quadruplet codons allowed
the use of multiple ncAAs in one organism while preventing native
UAG codons from leading to the incorporation of an ncAA. The success
of this optimized quadruplet tRNA was proven through the incorporation
of **PCK** into the active site of Cre recombinase and testing
of its activity with a previously used channelrhodopsin:mKate2 reporter,
which resulted in red fluorescence upon UV irradiation and Cre-mediated
recombination (Figure 5F). These experiments excitingly showed that
tRNA(M15/UAGA-1)UCUA was as successful in generating red
fluorescence in animals as the most successful triplet tRNA, tRNA(C15)CUA, with around 70% of the specimens displaying red fluorescence
when irradiated. This work represents the first time a quadruplet
codon was used for genetic code expansion in a multicellular organism
and was also applied to encode a photocaged cysteine in *C.
elegans* (section 5).

To optically control protein expression through gene
editing, a
light-activated Cas9 was developed.{{cite key="ref112" doi="10.1021/ja512664v" pmid="25905628" text="Hemphill et al., 2015"}} Type
II CRISPR systems feature a CRISPR RNA (crRNA) and a trans-activating
crRNA (tracrRNA) that can be combined into a single guide RNA (gRNA).{{cite key="ref184" doi="10.1038/s41467-018-04252-2" pmid="29765029" text="Adli, 2018"}}−{{cite key="ref186" doi="10.3390/ijms22073327" pmid="33805113" text="Nidhi et al., 2021"}} Upon sequence recognition, Cas9 cleavage of the target DNA occurs,
followed by nonhomologous end-joining (NHEJ) or homology-directed
repair (HR), allowing for insertion, modification, or deletion of
a target sequence in the genome (Figure 6A). The CRISPR/CAS9 system has been widely
utilized for targeted genome editing.{{cite key="ref184" doi="10.1038/s41467-018-04252-2" pmid="29765029" text="Adli, 2018"}}−{{cite key="ref186" doi="10.3390/ijms22073327" pmid="33805113" text="Nidhi et al., 2021"}} Five lysine residues
in Cas9 were identified as potential targets for caging.{{cite key="ref112" doi="10.1021/ja512664v" pmid="25905628" text="Hemphill et al., 2015"}} Four of them, K76, K163, K510, and K742 are
each highly conserved between different Cas9 isoforms and are located
in close proximity to the gRNA binding site.{{cite key="ref187" doi="10.1016/j.cell.2014.02.001" pmid="24529477" text="Nishimasu et al., 2014"}} A fifth, K866, undergoes a large conformational change upon gRNA
binding to orient the lysine toward the surface of the protein, suggesting
that it might be necessary for target DNA cleavage (Figure 6B). Utilizing a reporter construct
that switches from DsRed to EGFP expression upon interaction with
Cas9 and matching gRNAs, a **PCK** scan at these five positions
was performed. K866 was identified as a critical lysine, as mutation
to **PCK** inactivated the enzyme (Figure 6C).{{cite key="ref112" doi="10.1021/ja512664v" pmid="25905628" text="Hemphill et al., 2015"}} Notably, no background activity
was seen before UV exposure. Optical control over silencing of endogenous
genes was also demonstrated for transmembrane transferrin receptor
CD71 upon UV activation of caged Cas9 in the presence of the appropriate
gRNAs. These results open the door to numerous applications of a photocaged
CRISPR/Cas9 system, such as placing sequence-specific gene insertions,
modifications, or deletions under optical control in cells and multicellular
model organisms whose genetic code has been expanded.{{cite key="ref184" doi="10.1038/s41467-018-04252-2" pmid="29765029" text="Adli, 2018"}},{{cite key="ref188" doi="10.1007/978-1-0716-0755-8_18" pmid="32651924" text="Mathony et al., 2020"}}

Another prominent application of photocaged lysine
has been optical
control over post-translational modifications (PTMs). PTMs are alterations
to amino acid side chains after protein translation has been completed,
and are crucial to a wide range of cellular processes.{{cite key="ref189" doi="10.1016/j.jbc.2023.104572" pmid="36870680" text="Peng et al., 2023"}},{{cite key="ref190" doi="10.1093/database/baab012" pmid="33826699" text="Ramazi et al., 2021"}} Modifications are installed by enzymes called “writers”,
recognized by “readers”, and removed by “erasers”.{{cite key="ref189" doi="10.1016/j.jbc.2023.104572" pmid="36870680" text="Peng et al., 2023"}} Writers have been the main target for introduction
of spatiotemporal control, as they modify proteins with structurally
diverse groups such as phosphates, sulfonates, acetyl groups, methyl
groups, etc. Another method to control PTMs is through caging of the
protein substrate, either at modified side chains or at residues that
perform key interactions with “writers” to further understand
the downstream effects of these PTMs.

For example, the N-terminal
lysine of a peptide degron was caged
with **HCK** to introduce photocontrol over the N-end degradation
pathway, which can determine the half-life of a protein by the identity
of its N-terminal residue(s).{{cite key="ref191" doi="10.1038/nsmb.1894" pmid="20835242" text="Matta-Camacho et al., 2010"}} Proteases
in mammalian cells can expose a natural N-degron, typically a terminal
lysine, which destabilizes the protein and initiates degradation through
recognition by a UBR class E3 ligase for subsequent ubiquitination
and degradation by the proteasome (Figure 7A).{{cite key="ref191" doi="10.1038/nsmb.1894" pmid="20835242" text="Matta-Camacho et al., 2010"}}−{{cite key="ref194" doi="10.1016/j.bbamcr.2013.07.007" pmid="23872423" text="Ciechanover et al., 2014"}} Specifically, this N-terminal lysine undergoes
electrostatic interactions with the negative residues in the binding
pocket of the E3 ligase (Figure 7B). Caging this terminal lysine with **HCK** therefore interrupts these electrostatic interactions, as well as
introduces steric bulk that interferes with E3 ligase, specifically
UBR1, recruitment.{{cite key="ref162" doi="10.1021/jacs.1c04324" pmid="34121391" text="Ryan et al., 2021"}} Degradation of the
protein is then dependent on irradiation with 365 or 405 nm light.
Optical control of this caged degron, termed OptoDeg, was demonstrated
through degradation of OptoDeg-fused Fluc, EGFP (Figure 7C), MKP3 (a phosphatase in the ERK/MAPK signaling pathway;
also see Figure 8C)
and MEK1 (a protein kinase in the Ras/MAPK signaling pathway; also
see Figure 8A) selectively
upon irradiation. Control over MKP3 and MEK1 highlights the ability
of the OptoDeg to regulate cellular pathways upon irradiation without
the need to specifically design photocaged analogues of proteins in
each pathway of interest, as OptoDeg can be encoded on the N-terminus
of different proteins of interest without further engineering.

Another category of photocaged
lysines include
those that generate *N*-methyl-lysine upon decaging.{{cite key="ref71" doi="10.1002/cbic.200900690" pmid="20422671" text="Groff et al., 2010"}},{{cite key="ref72" doi="10.1039/c002155e" pmid="20711534" text="Wang et al., 2010"}} Lysine methylation is a prominent PTM that controls protein activity,
stability, localization, and interactions, and is especially critical
for its role in gene expression through histone methylation.{{cite key="ref71" doi="10.1002/cbic.200900690" pmid="20422671" text="Groff et al., 2010"}} However, it would be difficult to directly incorporate
an *N*-methyl-lysine using genetic code expansion,
as it would be challenging to obtain a synthetase that would not also
recognize native lysine.{{cite key="ref72" doi="10.1039/c002155e" pmid="20711534" text="Wang et al., 2010"}} Thus, the *o*-nitrobenzyl caged methyl-lysine, **MeONBK,** was
synthesized and an *Mb*PylRS mutant for incorporation
of **MeONBK** was identified through a double-sieve selection.
The synthetase, MeONBKRS (Table 1), was able to selectively incorporate **MeONBK** into myoglobin in *E. coli* and EGFP in CHO cells,
as confirmed by mass spectrometry.{{cite key="ref71" doi="10.1002/cbic.200900690" pmid="20422671" text="Groff et al., 2010"}} An
alternative *Mm*PylRS, MeONBKRS2 (Table 1) was also identified through
a selection with a library of mutants with six residues randomly mutated.{{cite key="ref71" doi="10.1002/cbic.200900690" pmid="20422671" text="Groff et al., 2010"}},{{cite key="ref72" doi="10.1039/c002155e" pmid="20711534" text="Wang et al., 2010"}} The function of MeONBKRS2 was confirmed through incorporation of **MeONBK** into GFP in *E. coli* and further verified
by mass spectrometry.{{cite key="ref72" doi="10.1039/c002155e" pmid="20711534" text="Wang et al., 2010"}} Future applications
investigating site-specific lysine methylation on protein function
with temporal precision are expected.

PTMs, especially phosphorylation
and dephosphorylation, play a
major role in cell signaling cascades.{{cite key="ref195" doi="10.1002/mco2.175" pmid="36349142" text="Pang et al., 2022"}} While signaling cascades are the backbone of cell decision making
in response to external stimuli, their high complexity hinders full
understanding of these intricate networks.{{cite key="ref123" doi="10.1021/ja1109979" pmid="21271704" text="Gautier et al., 2011"}} The introduction of photocontrol into cell signaling cascades allows
for investigation into the connections and kinetics behind these complex
networks. Kinases, writers of phosphorylation, have been a frequent
target of photocontrol, as the phosphorylation of proteins and lipids
is a key method of communication within these cascades.{{cite key="ref70" doi="10.1021/acschembio.3c00028" pmid="37272594" text="Brown et al., 2023"}},{{cite key="ref120" doi="10.1002/cbic.201900757" pmid="32187807" text="Zhou et al., 2020"}},{{cite key="ref121" doi="10.1038/nsmb.3492" pmid="29083415" text="Liaunardy-Jopeace et al., 2017"}},{{cite key="ref123" doi="10.1021/ja1109979" pmid="21271704" text="Gautier et al., 2011"}} Many methods for regulation of kinase activity have been developed,
such as small molecule inhibitors, chemical rescue of an inactivating
mutation, destruction of a kinase inhibitor, and activation through
an installed rapamycin binding domain.{{cite key="ref123" doi="10.1021/ja1109979" pmid="21271704" text="Gautier et al., 2011"}},{{cite key="ref196" doi="10.1038/35030148" pmid="11014197" text="Bishop et al., 2000"}}−{{cite key="ref199" doi="10.1038/nbt.1639" pmid="20581846" text="Karginov et al., 2010"}} However, many methods of investigation into kinase activity are
performed *in vitro*, preventing the full complexity
of cellular interactions from impacting results.{{cite key="ref121" doi="10.1038/nsmb.3492" pmid="29083415" text="Liaunardy-Jopeace et al., 2017"}} Introducing optical control to the kinase activation toolbox
allows for an alternate approach for rapid and specific activation
of individual kinases in cells to determine the roles they play in
signaling pathways and the kinetics of these interactions. To see
examples of other photocaged kinases, see sections 4, 5, and 8.

For example, the kinase MEK1, a key member
of the Raf/MEK/ERK signaling
pathway, has been caged with both **PCK** and **HCK**.{{cite key="ref123" doi="10.1021/ja1109979" pmid="21271704" text="Gautier et al., 2011"}},{{cite key="ref124" doi="10.1021/jacs.7b02145" pmid="28657738" text="Liu et al., 2017"}} Natively, the Raf/MEK/ERK cascade is triggered
by external stimuli such as growth factors and leads to final cellular
responses like cell proliferation or differentiation.{{cite key="ref200" doi="10.1016/j.bbamcr.2006.10.005" pmid="17112607" text="Shaul et al., 2007"}} MEK1 is activated by phosphorylation by Raf,
and in turn activates kinases ERK1/2 through phosphorylation (Figure 8A).

In one
approach to optically control MEK1, a lysine that is highly
conserved across the kinome, K97, was identified and photocaged.{{cite key="ref123" doi="10.1021/ja1109979" pmid="21271704" text="Gautier et al., 2011"}} The applicability and transferability of caging
conserved lysine K97 created a tool that could allow optical control
of activity of almost any protein kinase of interest.{{cite key="ref123" doi="10.1021/ja1109979" pmid="21271704" text="Gautier et al., 2011"}},{{cite key="ref201" doi="10.1126/science.1075762" pmid="12471243" text="Manning et al., 2002"}} K97 is located in the ATP binding pocket of the enzyme and helps
to bind and orient the ATP (Figure 8B), and is thus required for phosphorylation to occur.{{cite key="ref123" doi="10.1021/ja1109979" pmid="21271704" text="Gautier et al., 2011"}},{{cite key="ref124" doi="10.1021/jacs.7b02145" pmid="28657738" text="Liu et al., 2017"}},{{cite key="ref201" doi="10.1126/science.1075762" pmid="12471243" text="Manning et al., 2002"}} Optical control via **PCK** incorporation into a constitutively active MEK1 mutant, in which
residues 30–49 are deleted (A-MEK1-ΔN), was confirmed
in HEK293ET cells.{{cite key="ref123" doi="10.1021/ja1109979" pmid="21271704" text="Gautier et al., 2011"}} Increasing irradiation
times of MEK1-K97**PCK** were shown to restore phosphorylation
of an EGFP-ERK2 fusion, proving successful optical control of the
protein. To further validate photoactivation of MEK1 and downstream
signaling, phosphorylation of ERK1/2 substrates, the p90 ribosomal
S6 kinase (p90RSK) and the transcription factor Elk-1, were probed
and shown to only be phosphorylated after irradiation.

The power
of this tool was demonstrated through its use elucidating
the behavior of the Raf/MEK/ERK signaling pathway; specifically, in
confirming the hypothesis that upstream factors, such as Raf desensitization,
are responsible for the sigmoidal kinetics of ERK1/2 nuclear localization.{{cite key="ref123" doi="10.1021/ja1109979" pmid="21271704" text="Gautier et al., 2011"}} Before phosphorylation by MEK1, ERK1/2 is bound
to a series of cytoplasmic anchors including MEK1 itself.{{cite key="ref123" doi="10.1021/ja1109979" pmid="21271704" text="Gautier et al., 2011"}},{{cite key="ref202" doi="10.1074/jbc.274.43.30349" pmid="10521408" text="Rubinfeld et al., 1999"}} ERK1/2 then localizes to the nucleus upon dual phosphorylation,
but after increasing nuclear accumulation upon added stimuli, nuclear
levels of ERK1/2 eventually plateau and fall back to resting levels
as more protein is dephosphorylated by nuclear MAPK phosphatases (MKPs)
than is phosphorylated by MEK1 (Figure 8C), even with continued external stimuli such as exposure
to epidermal growth factor (EGF).{{cite key="ref123" doi="10.1021/ja1109979" pmid="21271704" text="Gautier et al., 2011"}},{{cite key="ref202" doi="10.1074/jbc.274.43.30349" pmid="10521408" text="Rubinfeld et al., 1999"}} The desensitization
to continued stimulus was hypothesized to be dependent on factors
upstream of MEK1 and ERK1/2.{{cite key="ref203" doi="10.1074/jbc.M110.148759" pmid="20847054" text="Cirit et al., 2010"}}

To
confirm this hypothesis, a different constitutively active MEK1
mutant bearing dual serine to aspartate mutations to mimic phosphorylation
(see also Figure 39B), C-MEK1-DD, was caged with **PCK** at K97.{{cite key="ref123" doi="10.1021/ja1109979" pmid="21271704" text="Gautier et al., 2011"}} After irradiating C-MEK1-DD-**PCK** with 365 nm light, confocal fluorescence imaging confirmed significant
nuclear localization of EGFP-ERK2 after 10 min at a rate 3-fold greater
than that of EGF-stimulated localization (Figure 8D). Through optical control of MEK1, nuclear localization
was also sustained for long periods and did not display the typical
desensitization to continued stimuli. This discovery supports the
above proposed hypothesis, as photoactivation of the pathway through
direct activation of MEK1 is free from influence by upstream factors
such as Raf, suggesting these upstream factors are necessary for desensitization
to occur. The success of kinase perturbation through caging of a conserved,
active site lysine elucidated the behaviors of this complex signaling
pathway and demonstrated the potential of this tool for expanding
the knowledge of other cell signaling pathways.

MEK1 was also
caged with **HCK** at K97 (Figure 8B) in zebrafish.{{cite key="ref124" doi="10.1021/jacs.7b02145" pmid="28657738" text="Liu et al., 2017"}} MEK/ERK signaling is known to play a role in
establishing dorsal and ventral polarity in early embryo development.{{cite key="ref204" doi="10.1242/dev.01156" pmid="15151985" text="Furthauer et al., 2004"}} Caging of MEK allowed it to be optically activated
at different time points in embryogenesis, providing temporal precision
for the identification of a specific developmental window in which
the MEK/ERK pathway establishes polarity in the embryo.{{cite key="ref124" doi="10.1021/jacs.7b02145" pmid="28657738" text="Liu et al., 2017"}} This approach also has the potential to be
generalized to study the effects of activating different pathways
at different points in zebrafish development.

The RAS/MAPK pathway
was further placed under optical control through
the caging of protein kinase A (PKA) (Figure 8A), a GTPase activator of Raf and NRAS.{{cite key="ref70" doi="10.1021/acschembio.3c00028" pmid="37272594" text="Brown et al., 2023"}} The aminocoumarin lysine **ACK** was
used to cage K72 in PKA, a critical lysine that interacts with the
α- and β-phosphates of ATP (Figure 9A).{{cite key="ref205" doi="10.1074/jbc.M407586200" pmid="15618230" text="Iyer et al., 2005"}} Caged PKA
was expressed in zebrafish embryos in order to investigate the roles
of PKA in embryonic development.{{cite key="ref70" doi="10.1021/acschembio.3c00028" pmid="37272594" text="Brown et al., 2023"}} Injection
of mRNA for a constitutively active form of PKA eliminated the necessity
of upstream activation and led to body axis defects in zebrafish embryos
(Figure 9B). When injected
with mRNA encoding for PKA-K72**ACK**, however, the embryos
retained a normal phenotype until irradiated 4 h post fertilization
(hpf). Following **ACK** decaging, phenotypes returned to
the same body axis defect exhibited when uncaged PKA was expressed.

Similarly, NRAS was caged with **ACK** at K16, a key lysine
that binds and orients GTP by forming hydrogen bonds with the two
oxygens in the β- and γ- phosphates of GTP (Figure 9C).{{cite key="ref70" doi="10.1021/acschembio.3c00028" pmid="37272594" text="Brown et al., 2023"}},{{cite key="ref206" doi="10.1039/D1RA07936K" pmid="35425180" text="Chen et al., 2022"}} NRAS activates the RAS/MAPK pathway when bound to GTP, but hydrolysis
of GTP to GDP inactivates NRAS binding to downstream signaling nodes.{{cite key="ref207" doi="10.3389/fonc.2019.00965" pmid="31681559" text="Gimple et al., 2019"}},{{cite key="ref208" doi="10.1177/1947601911411084" pmid="21779504" text="Fernandez-Medarde et al., 2011"}} A mutant NRAS, G60E, is known to decrease binding between the protein
and its assistant protein, GTPase activating protein (GAP), in human
RASopathies.{{cite key="ref209" doi="10.1073/pnas.1615651114" pmid="28049852" text="Jindal et al., 2017"}}−{{cite key="ref211" doi="10.1038/ng.497" pmid="19966803" text="Cirstea et al., 2010"}} This therefore increases RAS/MAPK signaling
and has been shown to cause dorsalization defects in zebrafish.{{cite key="ref70" doi="10.1021/acschembio.3c00028" pmid="37272594" text="Brown et al., 2023"}},{{cite key="ref211" doi="10.1038/ng.497" pmid="19966803" text="Cirstea et al., 2010"}} Irradiating zebrafish embryos expressing caged protein at different
times post fertilization revealed that defects only occurred if NRAS
was activated early after fertilization, revealing that the G60E mutation
must also lead to RASopathy characteristics such as heart defects
during early embryo development (Figure 9D).{{cite key="ref70" doi="10.1021/acschembio.3c00028" pmid="37272594" text="Brown et al., 2023"}} These results demonstrate the use of **ACK** to
study the mechanisms through which embryonic defects develop, which
could aid in the development of therapies for these defects. Similarly,
optical control of NRAS caged with **HCK** at K16 has also
been demonstrated in *Xenopus laevis* embryos.{{cite key="ref106" doi="10.1021/acschembio.3c00686" pmid="38277773" text="Brown et al., 2024"}}

Isoforms of signaling proteins can play
different or overlapping
roles within a signaling pathway and may have varying regulatory mechanisms
or downstream targets.{{cite key="ref212" doi="10.3389/fcell.2016.00067" pmid="27446918" text="Saba-El-Leil et al., 2016"}} These differences
are often difficult to study, as development of isoform-specific inhibitors
or activators can be elusive. The MAPK signaling protein p38, for
example, has four isoforms, although their differences in function
have not been well-understood.{{cite key="ref213" doi="10.1038/sj.cr.7290257" pmid="15686620" text="Zarubin et al., 2005"}} Introduction
of **HCK** into each isoform allowed selective perturbation
of activity to study interactions with other members of the p38/MAPK
pathway, as well as to track crosstalk with proteins in other MAPK
cascades such as the MEK/ERK pathway (Figure 10A).{{cite key="ref127" doi="10.1039/D2CB00157H" pmid="37799579" text="Zhou et al., 2023"}} Photocaging
with **HCK** was performed at a conserved lysine in the ATP-binding
pocket of all four isoforms: K53 in p38α and p38β, K56
in p38γ, and K54 in p38δ.{{cite key="ref214" doi="10.1074/jbc.270.49.29043" pmid="7493921" text="Kumar et al., 1995"}},{{cite key="ref215" doi="10.1128/MCB.01205-10" pmid="21444723" text="Pillai et al., 2011"}} Introduction
of **HCK** at these residues sterically blocks ATP from entering
the active site, as well as removes the positive charge of the native
lysine, preventing electrostatic interaction with the α-phosphate
of ATP as well as a stabilizing salt bridge interaction with the conserved
residue E71 of the protein.{{cite key="ref216" doi="10.7554/eLife.22175" pmid="28445123" text="Kuzmanic et al., 2017"}} Caging the
critical lysine prevented activity in all four isoforms until irradiated,
as shown by Western blot of the phosphorylated substrate ATF2 and
by ERK-KTR-Clover reporter activity (Figure 10B-D).{{cite key="ref127" doi="10.1039/D2CB00157H" pmid="37799579" text="Zhou et al., 2023"}} This
reporter consists of the ERK binding domain of Elk-1, an NLS, and
a nuclear export signal (NES), so that upon activation and nuclear
localization of ERK, phosphorylation of the reporter leads to activation
of the NES, deactivation of the NLS, and resultant cytoplasmic localization
of the Clover fluorescent signal.{{cite key="ref217" doi="10.1016/j.cell.2014.04.039" pmid="24949979" text="Regot et al., 2014"}}

Notably, investigation of the effects of selectively
activating
individual isoforms of p38 revealed their differing roles: while p38α/β
selectively activated the p38/MAPK pathway, p38γ/δ only
activated the ERK/MAPK pathway, providing the first evidence of positive
ERK crosstalk by p38.{{cite key="ref127" doi="10.1039/D2CB00157H" pmid="37799579" text="Zhou et al., 2023"}} Further investigation
into the signaling node at which the crosstalk occurred was conducted
using small molecule inhibitors for different signaling proteins in
the ERK/MAPK pathway, including Raf, MEK, and ERK (Figure 10E).{{cite key="ref127" doi="10.1039/D2CB00157H" pmid="37799579" text="Zhou et al., 2023"}} Ultimately, inhibition of any of these nodes prevented crosstalk,
leading to the conclusion that crosstalk must occur at, or further
upstream than Raf. The unique temporal control of photocaged signaling
proteins provides complete genetic specificity over interactions with
proteins in other pathways. When combined with small molecule inhibitors,
this approach presents the potential for a broadly applicable method
to better understand the dynamic interactions between signaling pathways
in cells.

The p38/MAPK pathway was further probed through caging
of MAP kinase
kinase 6 (MKK6) with **PCK** at the conserved active site
lysine K82.{{cite key="ref125" doi="10.1074/jbc.RA119.012079" pmid="32371393" text="Rahman et al., 2020"}} MKK6 phosphorylates p38
(Figure 10A), which
is known to result in apoptosis.{{cite key="ref218" doi="10.1074/jbc.273.3.1741" pmid="9430721" text="Enslen et al., 1998"}} Acute
temporal control over MKK6 activation allowed investigation into the
kinetics of p38 phosphorylation, as well as location of the points
of crosstalk between the p38/MAPK pathway and other MAPK cascades,{{cite key="ref125" doi="10.1074/jbc.RA119.012079" pmid="32371393" text="Rahman et al., 2020"}} while constitutive activation would lead to
cell death. Apoptosis, characterized by cytochrome *c* release from the mitochondria into the cytoplasm,{{cite key="ref219" doi="10.1038/35004029" pmid="10707086" text="Goldstein et al., 2000"}} was observed after optical activation of MKK6-**PCK** (Figure 10F-G) but
suppressed through administration of a p53 inhibitor,{{cite key="ref125" doi="10.1074/jbc.RA119.012079" pmid="32371393" text="Rahman et al., 2020"}} confirming that MKK6-triggered apoptosis is
p53-dependent.

To study the effect of MKK6 activation on the
Raf/MEK/ERK pathway,
activity of ERK kinase was first shown to be downregulated upon MKK6-**PCK** decaging using an ERK kinase translocation reporter (Figure 10B).{{cite key="ref125" doi="10.1074/jbc.RA119.012079" pmid="32371393" text="Rahman et al., 2020"}} This interaction was further studied by addition
of the p38 inhibitor **SB** after MKK6 decaging, which unexpectedly
did not lead to the recovery of ERK activity (Figure 10H).{{cite key="ref125" doi="10.1074/jbc.RA119.012079" pmid="32371393" text="Rahman et al., 2020"}} Addition of the p53 inhibitor
before MKK6 activation still led to negative regulation of ERK activity,
proving that MKK6 regulates the ERK pathway in a p38-independent manner,
a previously unknown interaction. These results were also corroborated
with an MKK6 caged at the same position with **HCK**.{{cite key="ref126" doi="10.1002/cbic.202300551" pmid="37856284" text="Rahman et al., 2024"}} The combination of optical control to activate
a member of a pathway and small molecule inhibition to prevent the
activity of another provides a method with great potential to investigate
the intricacies of cell signaling kinetics and interactions.

Another kinase that has been placed under optical control through
the introduction of photocaged lysine is the lymphocyte-specific protein
tyrosine kinase (LCK).{{cite key="ref121" doi="10.1038/nsmb.3492" pmid="29083415" text="Liaunardy-Jopeace et al., 2017"}} LCK is a member
of the SRC family of tyrosine kinases involved in T-cell receptor
signaling.{{cite key="ref121" doi="10.1038/nsmb.3492" pmid="29083415" text="Liaunardy-Jopeace et al., 2017"}},{{cite key="ref220" doi="10.1146/annurev.immunol.021908.132706" pmid="19132916" text="Smith-Garvin et al., 2009"}} T-cell receptor (TCR) binding
to major histocompatibility complex proteins on the surface of host
cells triggers phosphorylation of the intracellular regions of the
TCR by LCK, which then triggers recruitment and subsequent phosphorylation
of ZAP70, a tyrosine kinase.{{cite key="ref221" doi="10.1038/nri2887" pmid="21127503" text="van der Merwe et al., 2011"}} LCK was
caged with **PCK** at K273, an active site lysine required
for substrate phosphorylation.{{cite key="ref121" doi="10.1038/nsmb.3492" pmid="29083415" text="Liaunardy-Jopeace et al., 2017"}},{{cite key="ref222" doi="10.1073/pnas.90.2.442" pmid="8421674" text="Carrera et al., 1993"}} After caging, no phosphorylation
of ZAP70 was seen via phospho-western, while irradiation with 350–400
nm light restored phosphorylation in a direct relationship with the
duration of irradiation.{{cite key="ref121" doi="10.1038/nsmb.3492" pmid="29083415" text="Liaunardy-Jopeace et al., 2017"}}

Additionally,
adenylate kinase was caged with **HCK** to
generate an optically controlled regulator of cellular ATP levels.{{cite key="ref120" doi="10.1002/cbic.201900757" pmid="32187807" text="Zhou et al., 2020"}} Adk is a critical enzyme involved in the interconversion
of adenine nucleotides, the regeneration of ATP in the cell from ADP,
as well as *de novo* synthesis of adenine nucleotides
and phospholipid biosynthesis.{{cite key="ref223" doi="10.1021/bi00530a032" pmid="6277367" text="Goelz et al., 1982"}} By photocaging
at K13, a critical lysine involved in orienting the γ-phosphate
of ATP, that is required for enzyme activity, ATP binding is blocked.{{cite key="ref120" doi="10.1002/cbic.201900757" pmid="32187807" text="Zhou et al., 2020"}} Caged Adk was shown to prevent ATP homeostasis
in an *E. coli* strain with thermosensitive endogenous
Adk until irradiation and subsequent decaging. Similarly, ATP levels
were shown to decrease dramatically in mammalian (HEK293T) cells upon
Adk-K13**HCK** decaging, demonstrating the extensive potential
of this tool for perturbation of cellular ATP levels.

Another
enzyme critical in cell signaling, the dual specificity
phosphatase 6 (DUSP6 or MKP3), was also caged with **HCK**.{{cite key="ref224" doi="10.1038/s41467-019-12260-z" pmid="31558717" text="Courtney et al., 2019"}} MKP3 dephosphorylates dually phosphorylated
ERK (see Figure 7C).{{cite key="ref225" doi="10.1038/sj.onc.1210412" pmid="17496916" text="Owens et al., 2007"}} Photocaging was used to investigate the effect
of MKP3 on ERK activity, specifically to study if the phosphatase
completely blocks ERK signaling after accumulating above a certain
concentration in a switch-like mechanism, or if MKP3 dampens stimulation
in a dose-dependent fashion. To study this question, MKP3 was caged
at its interface with ERK2 through the introduction of **HCK** at R65, a residue that undergoes an electrostatic interaction with
negatively charged D319 of its substrate, ERK2 (Figure 11A).{{cite key="ref224" doi="10.1038/s41467-019-12260-z" pmid="31558717" text="Courtney et al., 2019"}} Although most other caged signaling enzymes have been caged at lysine-phosphate
interfaces, caging at the protein–protein interface of the
phosphatase provides new opportunities to expand the caging approach.
Optical control of DUSP6 activity was demonstrated (Figure 11B) using an ERK-KTR translocation
reporter (Figure 10B). The effect of different concentrations of active MKP3 in the
cell was then studied using different irradiation times of the caged
phosphatase, which uniquely allows for the titration of activated
enzyme (Figure 11C). The cytoplasmic/nuclear ratio of the
reporter progressively decreased after longer irradiation times, showing
that MKP3 displays a graded response in the regulation of ERK signaling.
In an alternative approach, MKP3 was also caged with a cysteine derivative
(section 5).

Based on the success of caging MKP3, another phosphatase,
Src-homology
2 (SH2) domain-containing protein tyrosine phosphatase 2 (SHP2), was
also photocontrolled through introduction of **HCK**, further
demonstrating general applicability of the approach.{{cite key="ref140" doi="10.1021/acs.biochem.2c00387" pmid="36346979" text="Ryan et al., 2022"}} SHP2 includes a catalytic protein tyrosine phosphatase
(PTP) domain and two SH2 domains (C-SH2 and N-SH2).{{cite key="ref226" doi="10.1007/s13402-022-00698-1" pmid="36066752" text="Asmamaw et al., 2022"}} SH2 domains recognize and bind to phosphotyrosine motifs
and are found in a variety of proteins involved in cell signaling.{{cite key="ref227" doi="10.1073/pnas.88.2.627" pmid="1703304" text="Mayer et al., 1991"}},{{cite key="ref228" doi="10.1074/mcp.M110.001586" pmid="20627867" text="Liu et al., 2010"}} In the closed, inactive form of SHP2, the N-SH2 domain sterically
blocks the PTP domain, but upon SH2-mediated phosphotyrosine binding,
the enzyme moves to its open conformation and the PTP domain is accessible.{{cite key="ref229" doi="10.1016/j.ejmg.2015.08.005" pmid="26341048" text="Tajan et al., 2015"}} R138 in the C-SH2 domain of the enzyme undergoes
an electrostatic interaction with the phosphate of pTyr to facilitate
this interaction.{{cite key="ref230" doi="10.1126/sciadv.aay4458" pmid="32064351" text="Marasco et al., 2020"}} An ERK KTR-mCherry
(similar to the reporter described in Figure 10B) was used to visualize the effects of
the phosphatase on the ERK pathway.{{cite key="ref217" doi="10.1016/j.cell.2014.04.039" pmid="24949979" text="Regot et al., 2014"}} SHP2
activates ERK signaling through Ras-GDP dephosphorylation and subsequent
Raf recruitment.{{cite key="ref231" doi="10.1038/ncomms9859" pmid="26617336" text="Bunda et al., 2015"}} Using an ERK-KTR-mCherry
reporter, SHP2-R138 K was shown to have a similar activating effect
on ERK signaling as expression of wild-type SHP2, suggesting that
the lysine scar left from decaging of **HCK**138 would not
affect enzyme activity.{{cite key="ref140" doi="10.1021/acs.biochem.2c00387" pmid="36346979" text="Ryan et al., 2022"}} Caging of this
residue with **HCK** resulted in an inactive SHP2, as no
ERK signaling was detected in serum starved cells. Irradiation then
showed reporter activation through triggering of ERK function. This
method of caging an allosteric site that undergoes phosphotyrosine
interaction has the potential to be applied to other proteins with
SH2 domains. SHP2 was also light-activated through introduction of
a caged tyrosine derivative (see section 4).

Similarly, a different SH2 domain
was caged with **ONBK**.{{cite key="ref164" doi="10.1039/C6RA06211C" text="Song et al., 2016"}} Two
positively charged arginine residues
in the SH2 domain, R5 and R35, undergo electrostatic interactions
with the negatively charged phosphotyrosine, and mutation of either
arginine to glutamine resulted in a 40-fold decrease in affinity toward
a phosphopeptide probe.{{cite key="ref164" doi="10.1039/C6RA06211C" text="Song et al., 2016"}},{{cite key="ref232" doi="10.1016/0092-8674(93)90405-F" pmid="7680960" text="Waksman et al., 1993"}},{{cite key="ref233" doi="10.1038/358646a0" pmid="1379696" text="Waksman et al., 1992"}} An R35K mutation maintained the critical positive charge of the
residue and was shown to minimally affect probe affinity. Therefore, **ONBK** was inserted at this position and photocontrol of phosphotyrosine
recognition was demonstrated through affinity measurement using fluorescence
polarization.{{cite key="ref164" doi="10.1039/C6RA06211C" text="Song et al., 2016"}}

Beyond kinases,
other post-translational modification writers have
been placed under optical control. For example, **PCK** was
introduced into O-GlcNAc transferase (OGT), the writer for the O-linked *N*-acetylglucosamine (O-GlcNAc) protein modification.{{cite key="ref159" doi="10.1021/jacs.1c11041" pmid="35138101" text="He et al., 2022"}} K842, a critical lysine involved in stabilizing
interactions with phosphates in both the donor cofactor, uridine-diphosphate *N*-acetylglucosamine, as well as in the acceptor substrate,
was the target of photocaging (Figure 12A).{{cite key="ref234" doi="10.1038/nature09638" pmid="21240259" text="Lazarus et al., 2011"}} After
O-GlcNAcylated proteins showed GalNAc incorporation and were conjugated
with alkynyl-biotin, a streptavidin pull down and subsequent proteolytic
digestion followed by mass spectrometry was used to identify the relative
rates of modification of O-GlcNAcylated proteins after OGT photoactivation.{{cite key="ref159" doi="10.1021/jacs.1c11041" pmid="35138101" text="He et al., 2022"}} To provide a phenotypic readout of OGT activity,
NIH3T3 cells were treated with sphingosine-1-phosphate (S1P), which
is known to cause cell contraction in the absence of OGT activity
(Figure 12B).{{cite key="ref235" doi="10.1038/s41589-020-0640-8" pmid="32929277" text="Pedowitz et al., 2021"}} Specifically, O-GlcNAcylation of MYPT1 prevents
its phosphorylation, leading to dephosphorylation of myosin light
chain and preventing subsequent actin contraction when the signaling
pathway is activated by S1P. Caging of OGT activity then results in
cellular contraction until irradiation and decaging. To account for
endogenous OGT, treatment with a known OGT inhibitor, OSMI-4, suppressed
endogenous O-GlcNAcylation.{{cite key="ref236" doi="10.1021/jacs.8b07328" pmid="30285435" text="Martin et al., 2018"}} Thus, treating
cells containing photocaged OGT with S1P led to cell contraction,
proving the absence of O-GlcNAc modifications.{{cite key="ref159" doi="10.1021/jacs.1c11041" pmid="35138101" text="He et al., 2022"}} The observed loss of cell contraction and recovery of a
normal phenotype after irradiation with 365 nm light further validated
the optical activation of OGT (Figure 12C).{{cite key="ref159" doi="10.1021/jacs.1c11041" pmid="35138101" text="He et al., 2022"}},{{cite key="ref235" doi="10.1038/s41589-020-0640-8" pmid="32929277" text="Pedowitz et al., 2021"}}

Several other cellular processes or protein activities
have been
put under optical control through the introduction of a photocaged
lysine. For example, phosphatidylinositol phosphate (PIP)-binding
domains, including the pleckstrin homology (PH) domain of phospholipase
C delta 1 (PLCδ1), which recognizes PI(4,5)P2, and
the phox (PX) domain of sorting nexin 3 (SNX3), which binds to PI(3)P,
have been caged with **HCK**.{{cite key="ref142" doi="10.1021/acssynbio.1c00328" pmid="34748306" text="Ryan et al., 2021"}},{{cite key="ref237" doi="10.1016/j.str.2011.11.012" pmid="22193136" text="Moravcevic et al., 2012"}},{{cite key="ref238" doi="10.1038/s41467-019-09355-y" pmid="30948714" text="Chandra et al., 2019"}} PIPs play a role in protein localization to membranous
organelles through differential recognition of PIP composition by
PIP-binding domains.{{cite key="ref239" doi="10.1042/BCJ20180022" pmid="30617162" text="Dickson et al., 2019"}} The PH domain of
PLCδ1 was caged at K30, which undergoes electrostatic interactions
with the phosphoinositol head of PI(4,5)P2 and forms hydrogen
bonds with the 4′- and 5′-phosphates (Figure 13A), while the PX domain of
SNX3 was caged at K95, which undergoes hydrogen bonding with the 1′-phosphate
of the headgroup of PI(3)P (Figure 13B).{{cite key="ref240" doi="10.1016/0092-8674(95)90219-8" pmid="8521504" text="Ferguson et al., 1995"}},{{cite key="ref241" doi="10.1038/s41467-018-03370-1" pmid="29520003" text="Lenoir et al., 2018"}} Introduction of **HCK** at either of these sites blocked PIP binding through the introduction
of steric bulk, removal of the positive charge of the lysine, and
disruption of the hydrogen bonding network. Light-activated membrane
localization of PH-K30**HCK**-EGFP and SNX3-K95**HCK**-EGFP was demonstrated through fluorescence imaging, and minimal
background localization was seen.{{cite key="ref142" doi="10.1021/acssynbio.1c00328" pmid="34748306" text="Ryan et al., 2021"}} A
light-triggered plasma membrane translocation approach was applied
to SOS2, a guanine nucleotide exchange factor, fused to caged PH,
resulting in optical activation of colocalized Ras within the membrane
as seen by membrane localization of a fluorescent label and ERK-KTR-mCherry
reporter activity (Figures 10B and 13C).{{cite key="ref142" doi="10.1021/acssynbio.1c00328" pmid="34748306" text="Ryan et al., 2021"}},{{cite key="ref217" doi="10.1016/j.cell.2014.04.039" pmid="24949979" text="Regot et al., 2014"}}

LepB is an effector
protein with PI(3)P 4-OH kinase
activity that
converts PI(3)P to PI(3,4)P2.{{cite key="ref122" doi="10.1083/jcb.201809026" pmid="30591513" text="Goulden et al., 2019"}},{{cite key="ref242" doi="10.1038/nmicrobiol.2016.236" pmid="27941800" text="Dong et al., 2017"}} During the development of a biosensor for PI(3,4)P2,
a method was needed to test its affinity.{{cite key="ref122" doi="10.1083/jcb.201809026" pmid="30591513" text="Goulden et al., 2019"}} Thus, LepB was caged with **HCK** at K39, a key active
site lysine that directly contacts the α-phosphate of ATP, providing
spatiotemporally controlled generation of PI(3,4)P2 and
corresponding spatiotemporal biosensor recruitment, thereby confirming
the function of the biosensor for further PI(3,4)P2 studies.{{cite key="ref122" doi="10.1083/jcb.201809026" pmid="30591513" text="Goulden et al., 2019"}},{{cite key="ref242" doi="10.1038/nmicrobiol.2016.236" pmid="27941800" text="Dong et al., 2017"}} Such studies involved investigating the method of PI(3,4)P2 recruitment by *Salmonella* outer protein B (SopB)
to probe the role of the effector molecule in bacterial invasion of
human cells.{{cite key="ref141" doi="10.1038/s41556-022-00895-y" pmid="35484249" text="Walpole et al., 2022"}} SopB was caged with **HCK** at K464 to sterically block its active site and allow
for temporal control over enzyme activity and study of PI(3,4)P2 response kinetics in the presence or absence of other PIPs.
The biosensor showed that PI(3,4)P2 is rapidly generated
upon SopB activation exclusively in the presence of PI(4,5)P2, and that carbachol-mediated depletion of cellular PI(4,5)P2 prevents PI(3,4)P2 generation after SopB decaging
(Figure 13D). These experiments helped reveal the unexpected
role of SopB as a phosphotransferase with a sole substrate of PI(4,5)P2.

Photocontrol over nucleotide excision repair (NER)
has also been
established through the incorporation of **HCK** into UvrD,
an SF1 helicase.{{cite key="ref115" doi="10.1002/cbic.201600624" pmid="28120472" text="Luo et al., 2017"}} UvrD is a helicase
responsible for unwinding DNA in the 3′ to 5′ direction
to separate a damaged DNA strand from an undamaged one.{{cite key="ref243" doi="10.1016/j.jmb.2004.10.005" pmid="15561144" text="Fischer et al., 2004"}} UvrD was caged with **HCK** at K37,
a residue highly conserved across helicases that helps bind the γ-phosphate
of ATP.{{cite key="ref244" doi="10.1016/j.cell.2006.10.049" pmid="17190599" text="Lee et al., 2006"}} Successful caging was demonstrated
through two fluorescence-based assays, verifying ATPase and helicase
activity after light exposure, but not before.{{cite key="ref115" doi="10.1002/cbic.201600624" pmid="28120472" text="Luo et al., 2017"}} As UvrD is an ATPase, success in implementing photocontrol
over this enzyme introduces the possibility to do the same in other
ATPases, a broad class of enzymes spanning a multitude of biological
roles.{{cite key="ref245" doi="10.1038/nrc3560" pmid="23842644" text="Brosh, 2013"}}

ATP binding was also caged
in the transporter associated with antigen
processing to study the kinetics of antigen presentation via major
histocompatibility complex class I (MHC I).{{cite key="ref104" doi="10.1038/s42003-021-01890-z" pmid="33785857" text="Brunnberg et al., 2021"}} TAP is part of the peptide loading complex on the ER membrane that
funnels antigenic peptides from the cytosol to the ER lumen, where
they are eventually loaded onto MHC I and trafficked to the cell surface.{{cite key="ref246" doi="10.1146/annurev-immunol-032712-095910" pmid="23298205" text="Blum et al., 2013"}} To study the kinetics of this process, the
conserved lysine K509 in the ATP-binding site of TAP was caged with **PCK**, preventing interactions between the lysine and the β-
and γ-phosphate of ATP.{{cite key="ref104" doi="10.1038/s42003-021-01890-z" pmid="33785857" text="Brunnberg et al., 2021"}},{{cite key="ref247" doi="10.1074/jbc.M009448200" pmid="11099504" text="Lapinski et al., 2001"}} Photocontrol of TAP
revealed that MHC I presentation steadily increased after irradiation,
following a 1 h lag phase.{{cite key="ref104" doi="10.1038/s42003-021-01890-z" pmid="33785857" text="Brunnberg et al., 2021"}} Notably,
when compared to a shortened coreTAP-K509**PCK** construct,
containing only the catalytic domain of TAP, the full TAP-K509**PCK** resulted in greater MHC I surface presentation even before
irradiation. This finding illustrated that TAP can act as a scaffold
for peptide loading complex formation and promote TAP-independent
antigen presentation even when inactive.

In another application
to control protein–protein interactions
with light, **PCK** was incorporated into the capsid of adeno-associated
virus (AAV).{{cite key="ref161" doi="10.1002/anie.201700683" pmid="28294501" text="Erickson et al., 2017"}} Two arginine residues in
AAV are known to play a role in heparan sulfate proteoglycan (HSPG)
binding, a key interaction between the virus and host cells crucial
to the ability of the virus to infect HEK293T cells. After R to K
mutants were shown to retain infectivity, introduction of **PCK** blocked this interaction until irradiation, and decaging reestablished
host cell binding.{{cite key="ref161" doi="10.1002/anie.201700683" pmid="28294501" text="Erickson et al., 2017"}},{{cite key="ref248" doi="10.1007/978-1-61779-370-7_3" pmid="22034026" text="Agbandje-McKenna et al., 2011"}} The use of photocaged lysine
allows for more precise perturbation of virus-host interactions that
may allow for elucidation of further details of the infection process.
This discovery is especially useful considering the use of AAVs as
prominent gene delivery vectors.{{cite key="ref161" doi="10.1002/anie.201700683" pmid="28294501" text="Erickson et al., 2017"}},{{cite key="ref248" doi="10.1007/978-1-61779-370-7_3" pmid="22034026" text="Agbandje-McKenna et al., 2011"}}

**PCK** has also been used to investigate the kinetics
of disease-causing mutations.{{cite key="ref109" doi="10.1021/jacs.5b07627" pmid="26761588" text="Walker et al., 2016"}} Isocitrate
dehydrogenase (IDH), a citric acid cycle protein that catalyzes the
oxidative decarboxylation of isocitrate to α-ketoglutarate,
is known to contain an R to K mutation at key active site residue
R172 in many cancers.{{cite key="ref249" doi="10.1074/jbc.M807084200" pmid="19193639" text="Dong et al., 2009"}} This mutation
allows the enzyme to reduce α-ketoglutarate to (*R*)-2-hydroxyglutarate, a known oncometabolite which competitively
inhibits ten-11-translocation enzymes from converting 5-methylcytosine
to 5-hydroxymethylcytosine (5-hmC).{{cite key="ref250" doi="10.1038/nature08617" pmid="19935646" text="Dang et al., 2009"}},{{cite key="ref251" doi="10.1126/science.1231677" pmid="23393090" text="Losman et al., 2013"}} A decrease
in 5-hmC levels is characteristic of many cancers, but the kinetics
of decreasing 5-hmC levels after IDH mutation were not well studied.{{cite key="ref109" doi="10.1021/jacs.5b07627" pmid="26761588" text="Walker et al., 2016"}},{{cite key="ref252" doi="10.1016/j.ccr.2010.11.015" pmid="21130701" text="Figueroa et al., 2010"}} To investigate this process, **PCK** was incorporated at
R172 to allow for generation of IDH-R172 K upon irradiation and investigation
of the subsequent rates of changing 5-hmC levels.{{cite key="ref109" doi="10.1021/jacs.5b07627" pmid="26761588" text="Walker et al., 2016"}} This investigation revealed that decreasing 5-hmC levels
were an early response to IDH mutation, with levels dropping significantly
in the first 24 h after irradiation.

Additionally, the kinetics
of the effects of talin on cell mobility
were investigated through use of an **HCK**-caged SpyCatcher.{{cite key="ref151" doi="10.1021/jacs.3c07827" pmid="38104267" text="Rahikainen et al., 2023"}} SpyCatcher is a self-labeling protein that
forms isopeptide bonds with SpyTag, its peptide partner (Figure 14A).{{cite key="ref253" doi="10.1073/pnas.1909653116" pmid="31822621" text="Keeble et al., 2019"}} By attaching one binding partner to either
half of a split protein and photocaging the activity of SpyCatcher,
reconstitution of the attached protein was placed under optical control
(Figure 14B).{{cite key="ref151" doi="10.1021/jacs.3c07827" pmid="38104267" text="Rahikainen et al., 2023"}} Specifically, SpyCatcher was caged with **HCK** at K31, the key residue that covalently reacts with an
aspartic acid in SpyTag (Figure 14C).{{cite key="ref253" doi="10.1073/pnas.1909653116" pmid="31822621" text="Keeble et al., 2019"}} SpyCatcher has also
been optically controlled using photocaged glutamate analogues (see section 8). This tool was
used to investigate the activity of talin, the “molecular clutch”
that bridges β-integrin to the actin cytoskeleton and coordinates
actin-dependent cell spreading upon force sensing (Figure 14D).{{cite key="ref254" doi="10.1038/ncb1765" pmid="19160486" text="Zhang et al., 2008"}} The protein was split and caged SpyCatcher was fused to the talin
head and EGFP, while SpyTag was fused to the talin rod and mCherry,
so that the reaction between the two halves could be tracked via fluorescence
microscopy, as well as by anti-EGFP and anti-mCherry Western blots
(Figure 14B).{{cite key="ref151" doi="10.1021/jacs.3c07827" pmid="38104267" text="Rahikainen et al., 2023"}} Reconstitution of talin was observed after
only 5 s of 405 nm irradiation. This precise temporal control allowed
for investigation into the kinetics of lamellipodia extension upon
talin reconstitution, where a biphasic extension with an initial fast
phase and slower secondary phase was observed (Figure 14E). The
kinetics of other cell adhesion processes, such as actin treadmilling
and recruitment of other cell adhesion components upon talin activity
were also elucidated using this method. The phosphorylation of focal
adhesion kinase was revealed among the first activated steps, and
recruitment of vasodilator-stimulated phosphoprotein among the last.
These studies were uniquely enabled by the precise temporal reconstitution
of talin, an approach that might be applicable to other proteins as
well.

Finally, a photocaged
lysine was used in the development
of a tool
for the characterization of the ER-specific phosphoproteome.{{cite key="ref105" doi="10.1073/pnas.2025299118" pmid="34135121" text="Liu et al., 2021"}} TurboID is a latest-generation biotin ligase
used in proximity labeling.{{cite key="ref255" doi="10.1038/s41596-020-0399-0" pmid="33139955" text="Cho et al., 2020"}} In this
technique, proteins in the vicinity of TurboID within a cellular compartment
of interest are labeled with biotin and can then be purified via streptavidin
pull-down and identified with mass spectrometry. An additional enrichment
of phosphoproteins can be achieved through use of TiO2-coated
beads.{{cite key="ref105" doi="10.1073/pnas.2025299118" pmid="34135121" text="Liu et al., 2021"}} However, use of TurboID can lead
to cellular stress and toxicity due to biotin sequestration and excessive
biotinylation of endogenous proteins.{{cite key="ref255" doi="10.1038/s41596-020-0399-0" pmid="33139955" text="Cho et al., 2020"}} To overcome this limitation, photoTurbo was designed with **PCK** incorporated at K182, a catalytic lysine residue that
is necessary for stabilization of ATP during the formation of the
reactive biotinyl-5′-AMP intermediate.{{cite key="ref105" doi="10.1073/pnas.2025299118" pmid="34135121" text="Liu et al., 2021"}},{{cite key="ref256" doi="10.1016/j.tibs.2017.02.001" pmid="28268045" text="Sternicki et al., 2017"}} PhotoTurbo was then selectively activated to limit the amount of
background biotinylation that could occur. Using this tool, the phosphoproteome
of the ER was characterized, and the effects of cellular stress on
ER protein phosphorylation patterns were elucidated.{{cite key="ref105" doi="10.1073/pnas.2025299118" pmid="34135121" text="Liu et al., 2021"}}

Overall, photocaged lysines have been used in several
applications
to introduce optical control over a wide variety of proteins to perturb
and study systems ranging from gene expression to cell signaling,
protein degradation, and a range of other protein functions in *E. coli*, mammalian cell lines, zebrafish, and *C.
elegans*. The prevalence of key lysines that are critical
for enzymatic activity makes the residue a great target for caging.
Caging removes the basicity of the amino group through the presence
of a carbamate, thereby eliminating the positive charge of lysine
and thus its ability to undergo electrostatic interactions.{{cite key="ref68" doi="10.1021/ja910688s" pmid="20218600" text="Gautier et al., 2010"}},{{cite key="ref70" doi="10.1021/acschembio.3c00028" pmid="37272594" text="Brown et al., 2023"}},{{cite key="ref115" doi="10.1002/cbic.201600624" pmid="28120472" text="Luo et al., 2017"}},{{cite key="ref120" doi="10.1002/cbic.201900757" pmid="32187807" text="Zhou et al., 2020"}},{{cite key="ref165" doi="10.3389/fcell.2021.664553" pmid="33996820" text="Baldensperger et al., 2021"}},{{cite key="ref166" doi="10.1021/jo035774n" pmid="15202882" text="Endo et al., 2004"}} For example, these unique considerations allow optical control to
be established over nearly any NTP-dependent enzyme, as caging key
lysines in NTP binding sites prevents interaction with the negatively
charged species.{{cite key="ref104" doi="10.1038/s42003-021-01890-z" pmid="33785857" text="Brunnberg et al., 2021"}},{{cite key="ref115" doi="10.1002/cbic.201600624" pmid="28120472" text="Luo et al., 2017"}} Caging also prevents key lysines
from undergoing key reactions such as post-translational modifications
or isopeptide bond formation.{{cite key="ref151" doi="10.1021/jacs.3c07827" pmid="38104267" text="Rahikainen et al., 2023"}} Caging
can also block H-bond formation and overall imposes steric demand
in the vicinity of the caging site. Caged lysine derivatives can also
at times be used to replace arginine residues, due to their similarity
in charge and the lack of a currently developed caged arginine derivative,
as long as the K to R mutation is shown to not affect protein activity.{{cite key="ref161" doi="10.1002/anie.201700683" pmid="28294501" text="Erickson et al., 2017"}} There is significant potential in future applications
of photocaged lysines for further study of the behavior of proteins
that rely on a key lysine for activity.

## Tyrosine

4The first photocaged ncAAs
that were introduced into proteins via
genetic code expansion were tyrosine derivatives. Tyrosine is an important
amino acid to cage due to its prevalence in enzyme active sites and
in hot spots of protein–protein interfaces.{{cite key="ref257" doi="10.1039/b719689j" pmid="18535687" text="Gauthier et al., 2008"}} It is also a crucial residue in cell signaling, as its
phosphorylation state plays a major role in signal transduction.{{cite key="ref258" doi="10.3892/ijmm.2017.3036" pmid="28656226" text="Ardito et al., 2017"}} Native tyrosines can also undergo other post-translational
modifications such as nitration and sulfation.{{cite key="ref259" doi="10.1016/j.jprot.2012.01.041" pmid="22387128" text="Bischoff et al., 2012"}} Caging tyrosine not only introduces steric bulk to the
residue, but eliminates its ability to H-bond and to act as a nucleophile.{{cite key="ref259" doi="10.1016/j.jprot.2012.01.041" pmid="22387128" text="Bischoff et al., 2012"}},{{cite key="ref260" doi="10.1006/jmbi.2001.4956" pmid="11554795" text="Pace et al., 2001"}}

The first genetically encoded caged tyrosine was *o*-nitrobenzyl tyrosine (**ONBY**, Figure 15).{{cite key="ref73" doi="10.1002/anie.200600264" pmid="16548032" text="Deiters et al., 2006"}} It has been
incorporated into proteins in *E. coli*, mammalian
cells, and *C. elegans* with *Mb* and *Mm*PylRS mutants, as well as *Mj*TyrRS mutants
(Table 1). However, **ONBY** has a number of limitations. For example, the absorption
maximum of the *o*-nitrobenzyl caging group is 254
nm, blue-shifted from the often used 365 nm wavelength for decaging.{{cite key="ref26" doi="10.1021/cr300177k" pmid="23256727" text="Klan et al., 2013"}} Further, the nitro group of **ONBY** is susceptible to reduction to the corresponding amine in certain
proteins and bacterial environments, preventing decaging.{{cite key="ref131" doi="10.1002/cbic.202200079" pmid="35411584" text="Jedlitzke et al., 2022"}},{{cite key="ref153" doi="10.1002/cbic.202100490" pmid="34633135" text="Kropp et al., 2022"}}−{{cite key="ref155" doi="10.3390/ijms20205106" pmid="31618845" text="Kneuttinger et al., 2019"}} To accommodate this limitation, a strain
of *E. coli* with nitroreductases removed has recently
been developed.{{cite key="ref261" doi="10.3389/fmolb.2022.992748" pmid="36353730" text="Koch et al., 2022"}} Despite these potential
drawbacks, **ONBY** has been instrumental in introducing
optical control over the activity of a broad range of proteins, and
is the most prevalent photocaged ncAA of all analogues of any amino
acid (Table 2).

A synthetase for the incorporation of **ONBY** was identified
via rounds of double-sieve selection of a library of *Mj*TyrRS mutants.{{cite key="ref73" doi="10.1002/anie.200600264" pmid="16548032" text="Deiters et al., 2006"}} Approximately 108 mutants were generated through the randomization of six residues
within the tyrosine binding pocket of the native synthetase (Y32,
L65, F108, Q109, D158, and L162). As Y32 and D158 form hydrogen bonds
with the hydroxyl group of tyrosine, their mutation was predicted
to make native tyrosine binding unfavorable. Selections converged
on a synthetase (ONBYRS, Table 1) with five mutations around the binding pocket which did
not recognize any endogenous amino acids but selectively incorporated **ONBY** into model proteins in *E. coli*, as confirmed
by mass spectrometry. The success of the synthetase was further confirmed
by **ONBY** incorporation at Y503 of β-galactosidase,
a key residue known to decrease activity 104–106 fold upon mutation.{{cite key="ref262" doi="10.1139/o99-042" pmid="10505794" text="Penner et al., 1999"}} Caging
this tyrosine reduced enzyme activity by ∼95%, as observed
using a modified Miller assay.{{cite key="ref73" doi="10.1002/anie.200600264" pmid="16548032" text="Deiters et al., 2006"}},{{cite key="ref263" text="Miller, 1972"}} Activity was restored
to 67% of wild-type levels after 30 min of irradiation with 365 nm
light, although this is an unusually long time to irradiate when compared
to later applications of **ONBY**.{{cite key="ref73" doi="10.1002/anie.200600264" pmid="16548032" text="Deiters et al., 2006"}}

Early applications of **ONBY** utilized an *Mj*TyrRS mutant, but this synthetase is limited by its lack
of orthogonality
in mammalian cells (see section 2). To allow for incorporation of **ONBY** in
eukaryotic systems, an *Mb*PylRS was engineered for **ONBY** incorporation through three rounds of alternating positive
and negative selection using a library of mutants with L270, Y271,
L274, N311 and N313 mutated to all possible amino acids.{{cite key="ref74" doi="10.1021/ja3046958" pmid="22758385" text="Arbely et al., 2012"}} The final isolated synthetase contained the
mutations L270F, L274M, N311G, and C313G (ONBYRS2, Table 1).

Later analogues of
caged tyrosines included **NPY**, **MNPY** and **NPPY**, which carry caging groups with
red-shifted absorption spectra, faster decaging kinetics, higher quantum
yields, and produce less reactive photolysis byproducts, or feature
a combination of these attributes.{{cite key="ref75" doi="10.1002/cbic.201700147" pmid="28608946" text="Luo et al., 2017"}},{{cite key="ref133" doi="10.1002/cbic.202200321" pmid="35731601" text="O’Shea et al., 2022"}} Incorporation
efficiencies of the four photocaged Tyr analogues (**ONBY**, **NPY**, **MNPY**, and **NPPY**) were
compared in HEK293T cells using an mCherry-TAG-EGFP reporter together
with a derivative of ONBYRS2, ONBYRS3, which contains an extra Y349F
mutation for improved efficiency (Table 1).{{cite key="ref75" doi="10.1002/cbic.201700147" pmid="28608946" text="Luo et al., 2017"}},{{cite key="ref264" doi="10.1016/j.chembiol.2008.10.004" pmid="19022179" text="Yanagisawa et al., 2008"}} With this reporter,
EGFP is only expressed if an ncAA is incorporated; otherwise, translation
is terminated at the amber stop codon and only mCherry is expressed.
In this comparison, **NPY** and **ONBY** were found
to exhibit the greatest incorporation efficiency with this synthetase,
while **NPPY** and **MNPY** showed decreased levels
of incorporation, as seen by poor EGFP fluorescence. After confirming
incorporation of **NPY**, **MNPY**, and **NPPY** through mass spectrometry, the decaging efficiencies of the four
tyrosine derivatives were tested using a photocaged firefly luciferase
(Fluc) reporter. The key catalytic residue Y340, which is involved
in the substrate orientation in the binding pocket (Figure 16A), was mutated to each caged
tyrosine analogue.{{cite key="ref75" doi="10.1002/cbic.201700147" pmid="28608946" text="Luo et al., 2017"}},{{cite key="ref265" doi="10.1016/S0969-2126(96)00033-0" pmid="8805533" text="Conti et al., 1996"}} Each ncAA successfully suppressed
Fluc activity before irradiation, as luminescence levels were similar
to those of a negative control containing no ncAA. Irradiation of
the caged Fluc mutants with 365 nm light for 120 s revealed that Y340**NPY** displayed the best recovery of enzymatic activity, while **NPY** and **MNPY** showed faster decaging compared
to **ONBY** and **NPPY**. Overall, **NPY** displayed the best compromise between incorporation and decaging
efficiencies. Spatial control over activation of Fluc in HEK293T cells
was demonstrated though localized irradiation of a cell culture dish
(Figure 16B). Optical control over Fluc-Y340**NPY** has
also been demonstrated in *Xenopus laevis* embryos.{{cite key="ref106" doi="10.1021/acschembio.3c00686" pmid="38277773" text="Brown et al., 2024"}}

Photocaged tyrosines have been utilized in a wide
range of applications
in a variety of organisms, including to optically control gene expression
through regulation of nuclease and polymerase function, as well as
post-transcriptionally and epigenetically through regulation of methyltransferases.
Zinc-finger nucleases (ZFNs) are chimeric enzymes consisting of an
N-terminal zinc-finger domain and a C-terminal nuclease domain developed
for targeted gene editing.{{cite key="ref266" doi="10.1016/j.tibtech.2009.11.007" pmid="20015561" text="Le Provost et al., 2010"}} The N-terminal
domain recognizes specific DNA sequences through a series of Cys2His2 fingers that hydrogen bond to the major groove,
followed by nuclease-catalyzed nicking of the DNA. Through binding
of two ZFNs, a double-strand break (DSB) between the two recognized
sites can be achieved.{{cite key="ref267" doi="10.1002/cbic.200900040" pmid="19396851" text="Katada et al., 2009"}} To introduce
an additional level of control over nuclease activity, **ONBY** was introduced into Y471 of the nuclease domain, a residue at the
DNA binding cleft of the protein.{{cite key="ref137" doi="10.1002/anie.201101157" pmid="21671316" text="Chou et al., 2011"}},{{cite key="ref268" doi="10.1073/pnas.95.18.10564" pmid="9724743" text="Wah et al., 1998"}} Optical control
of the caged ZFN was demonstrated in HEK293T cells using a reporter
gene that produces a functional luciferase enzyme upon gene editing
through DSB (Figure 17A).{{cite key="ref137" doi="10.1002/anie.201101157" pmid="21671316" text="Chou et al., 2011"}},{{cite key="ref269" doi="10.1007/978-1-60761-753-2_1" pmid="20680825" text="Bhakta et al., 2010"}} The caged ZFN showed no background activity,
while brief irradiation resulted in full restoration of wild-type
levels of gene editing, as demonstrated through full restoration of
luciferase activity (Figure 17B).{{cite key="ref137" doi="10.1002/anie.201101157" pmid="21671316" text="Chou et al., 2011"}} This method could be used with zinc-fingers designed to target any
desired DNA sequence for site specific DNA editing with high spatiotemporal
control.

Another method of optically controlling gene expression
using caged
tyrosine is the photocaging of Cre recombinase, an important tool
in the study of gene function and cell lineage tracing, as discussed
in further detail in section 3.{{cite key="ref148" doi="10.1039/C6CC03934K" pmid="27277957" text="Luo et al., 2016"}},{{cite key="ref150" doi="10.1021/cb900041s" pmid="19413301" text="Edwards et al., 2009"}} The enzyme can lead to the insertion,
deletion, or inversion of a DNA sequence between two *loxP* sites (Figure 5A).{{cite key="ref180" doi="10.1021/acs.chemrev.6b00077" pmid="27163859" text="Meinke et al., 2016"}} To cage Cre recombinase, **ONBY** was
encoded at Y324, a key tyrosine residue that catalyzes sequential
strand exchange between the two cognate *loxP* sites.{{cite key="ref148" doi="10.1039/C6CC03934K" pmid="27277957" text="Luo et al., 2016"}},{{cite key="ref150" doi="10.1021/cb900041s" pmid="19413301" text="Edwards et al., 2009"}} Specifically, the phosphodiester backbone of the target DNA undergoes
a nucleophilic attack by Y324, which results in the formation of a
covalent bond between the 3′-O of guanosine and the hydroxyl
group of the tyrosine (Figure 18A).{{cite key="ref270" doi="10.1073/pnas.96.13.7143" pmid="10377382" text="Guo et al., 1999"}},{{cite key="ref271" doi="10.1038/37925" pmid="9288963" text="Guo et al., 1997"}} Introduction of a caging group
onto this tyrosine blocks nucleophilicity of the hydroxyl group and
therefore inactivates the enzyme. Mutants of *Mj*TyrRS, *Mb*PylRS, and *Mm*PylRS have been used to
introduce **ONBY** into Cre-Y324TAG in bacterial and mammalian
cells.{{cite key="ref148" doi="10.1039/C6CC03934K" pmid="27277957" text="Luo et al., 2016"}},{{cite key="ref150" doi="10.1021/cb900041s" pmid="19413301" text="Edwards et al., 2009"}} The **ONBY**-caged Cre recombinase
was first expressed in *E. coli* cells and delivered
into HEK293T cells, and later expressed directly in the mammalian
cells; in both cases, its activity was visualized through a Cre-stoplight
reporter (See Figure 5A in section 3 and Figure 18B).{{cite key="ref148" doi="10.1039/C6CC03934K" pmid="27277957" text="Luo et al., 2016"}},{{cite key="ref150" doi="10.1021/cb900041s" pmid="19413301" text="Edwards et al., 2009"}},{{cite key="ref183" doi="10.2144/01315st03" pmid="11730010" text="Yang et al., 2001"}} Excellent optical off-to-on
switching, reaching wild-type protein levels, and virtually no background
activity of the caged enzyme was observed in the absence of light.{{cite key="ref148" doi="10.1039/C6CC03934K" pmid="27277957" text="Luo et al., 2016"}},{{cite key="ref150" doi="10.1021/cb900041s" pmid="19413301" text="Edwards et al., 2009"}} Other photocontrolled Cre recombinases were generated using caged
lysine and histidine (see sections 3 and 7, respectively) and implemented
in developing zebrafish embryos for lineage tracing experiments (see section 3).

Optical control of gene expression has also been
achieved through
genetic code expansion in polymerases. Bacteriophage T7 polymerase
is orthogonal to both prokaryotic and eukaryotic systems, allowing
for the introduction of an orthogonal expression system into these
cells.{{cite key="ref272" doi="10.1002/adbi.202200218" pmid="36464626" text="Wang et al., 2023"}} Through strategic placement of
a caged tyrosine in T7 RNA polymerase, transcription and gene expression
of genes under T7 promoter control were photocontrolled (see Figure 3A in section 3). Specifically, **ONBY** was encoded at Y634, a critical residue that coordinates the Mg2+ which interacts with the 2’–OH of the incoming
NTP and is responsible for driving the synthesized RNA out of the
polymerase active site during a conformational change of the enzyme
(Figure 18C).{{cite key="ref273" doi="10.1016/S0092-8674(04)00059-5" pmid="15016373" text="Temiakov et al., 2004"}}−{{cite key="ref275" doi="10.1016/j.sbi.2009.09.001" pmid="19811903" text="Steitz, 2009"}} Through an *in vitro* transcription assay, the caged
enzyme showed virtually no activity, with restoration following ∼2
min of irradiation with 365 nm light.{{cite key="ref144" doi="10.1002/cbic.201000041" pmid="20301166" text="Chou et al., 2010"}} A maximum of 78% of wild-type activity was achieved after 10 min
of irradiation as seen through an *in vitro* transcription/translation
assay. Expression of EGFP under a T7 promoter was then shown to be
dependent upon irradiation of engineered *E. coli* cells,
as demonstrated by spatially restricted irradiation, which only yielded
fluorescence in irradiated areas of a plate (Figure 18D). A firefly luciferase gene was also placed
under a T7 promoter in HEK293T cells, and Fluc expression was shown
to increase 5-fold after irradiation when cells were transfected with
caged T7 polymerase (Figure 18E). This supports the general
applicability of an **ONBY**-caged T7 RNA polymerase to introduce
photocontrol over the expression of any gene of interest placed under
a T7 promoter in bacterial or mammalian expression systems. See section 3 for discussion
of a lysine-caged T7 RNA polymerase in which the entire expression
system, including the caged polymerase, genetic code expansion machinery,
and protein of interest under a T7 promoter was genetically encoded
in mammalian cells.{{cite key="ref143" doi="10.1021/ja4051026" pmid="23931657" text="Hemphill et al., 2013"}} Additionally, a
DNA polymerase, Taq, was caged with **ONBY**, as discussed
later in this section.{{cite key="ref145" doi="10.1002/anie.200901115" pmid="19569148" text="Chou et al., 2009"}}

Another
method of optically controlling gene expression is the
development of a light-activated methyltransferase.{{cite key="ref158" doi="10.1039/D1SC00159K" pmid="34163701" text="Reichert et al., 2021"}} In eukaryotes, mRNA is processed through 5′ capping,
splicing, and polyadenylation.{{cite key="ref276" doi="10.1101/cshperspect.a000752" pmid="20961978" text="Hocine et al., 2010"}} Methylation
of the mRNA cap is necessary for efficient recognition by cap-binding
proteins such as eukaryotic translation initiation factor (eIF4E).{{cite key="ref276" doi="10.1101/cshperspect.a000752" pmid="20961978" text="Hocine et al., 2010"}} By regulating activity of a methyltransferase,
gene expression can be controlled, albeit on a global, not gene-specific,
level.

To date, two methyltransferases have been caged through
the introduction
of **ONBY**.{{cite key="ref158" doi="10.1039/D1SC00159K" pmid="34163701" text="Reichert et al., 2021"}},{{cite key="ref160" doi="10.3390/molecules26165072" pmid="34443661" text="King et al., 2021"}} Guanine N7MTase Ecm1 was caged
in *E. coli* with **ONBY** at Y284, a highly
conserved residue in the enzyme active site that coordinates the cap
guanosine through H-bonds with the 2’–OH and N3 of the
cap.{{cite key="ref158" doi="10.1039/D1SC00159K" pmid="34163701" text="Reichert et al., 2021"}} A biochemical assay revealed that
irradiated enzyme showed 97% conversion of a 5′ cap analogue
after an hour, while nonirradiated enzyme only saw about 5% conversion,
confirming the success of the caging group in modulating enzyme activity.
Protein/histone arginine methyltransferase 1 (PRMT1) has also been
caged with **ONBY**.{{cite key="ref160" doi="10.3390/molecules26165072" pmid="34443661" text="King et al., 2021"}} PRMTs
transfer a methyl group from S-adenosyl-l-methionine to histones,
determining which sections of the genome are transcriptionally active.{{cite key="ref277" doi="10.1021/acs.chemrev.5b00003" pmid="25970731" text="Fuhrmann et al., 2015"}} PRMTs also play a role in disease pathogenesis,
as incorrect methylation of histones adversely affects gene expression,
mitosis, and DNA repair, which correlate with cancer.{{cite key="ref277" doi="10.1021/acs.chemrev.5b00003" pmid="25970731" text="Fuhrmann et al., 2015"}} PRMT1 is the most prevalent protein in the
PRMT family and plays a critical role in neuronal development.{{cite key="ref278" doi="10.1074/jbc.275.11.7723" pmid="10713084" text="Tang et al., 2000"}} The protein was caged at Y291, a site chosen
based on natural enzyme regulation, as phosphorylation at this site
restricts activity by blocking substrate binding.{{cite key="ref160" doi="10.3390/molecules26165072" pmid="34443661" text="King et al., 2021"}} Introduction of the caging group decreased methyltransferase
activity by 7-fold and irradiation with 365 nm light for as little
as 2 min restored wild-type levels of enzymatic activity as measured
by biochemical assays. Methyltransferases were also optically controlled
using photocaged cysteine (see section 5).

As discussed in detail in sections 3 and 8, photocaged ncAAs are
often used to perturb cell signaling pathways. Tyrosine phosphorylation
serves as a means of signal transduction dependent on its phosphorylation
state.{{cite key="ref258" doi="10.3892/ijmm.2017.3036" pmid="28656226" text="Ardito et al., 2017"}} Caging critical tyrosines prevents
phosphorylation and allows investigation into the roles and kinetics
of individual steps in signaling pathways.{{cite key="ref74" doi="10.1021/ja3046958" pmid="22758385" text="Arbely et al., 2012"}},{{cite key="ref279" doi="10.1016/j.gde.2008.09.002" pmid="18840523" text="Brown et al., 2008"}} For example, Y701 of signal transducer and activator of transcription
1 (STAT1), which is phosphorylated by Janus kinases (JAK) in the JAK/STAT
signaling pathway, has been caged with **ONBY**.{{cite key="ref74" doi="10.1021/ja3046958" pmid="22758385" text="Arbely et al., 2012"}} The JAK/STAT pathway is activated through cytokine
binding to cell surface receptors and ultimately results in the transcription
of target genes (Figure 19A).{{cite key="ref280" doi="10.1038/nrm909" pmid="12209125" text="Levy et al., 2002"}} To demonstrate the utility
of **ONBY** for the optical control of cell signaling, STAT1-Y701**ONBY** was expressed in HEK293 cells.{{cite key="ref74" doi="10.1021/ja3046958" pmid="22758385" text="Arbely et al., 2012"}} To activate the JAK/STAT pathway, cells were treated with interferon,
and phosphorylation was detected by Western blot. In the absence of
light, phosphorylation of endogenous STAT1 but not of STAT1-Y701**ONBY**-EGFP was observed, and only when treated with interferon
and light was photocaged STAT1 phosphorylated. No background phosphorylation
in the absence of light was observed. These results represented the
first time that **ONBY** had been genetically encoded in
mammalian cells and showed the potential for optical control of sites
modified by PTMs.

The JAK/STAT pathway
was further investigated through
the photocaging
of human interleukin 24 (IL-24) receptors with **ONBY**.
The binding of IL-24, a cytokine which binds to membrane receptors
such as the IL-20 receptor (IL-20R1/IL-20R2) (Figure 19A),{{cite key="ref281" doi="10.1074/jbc.M205114200" pmid="12351624" text="Parrish-Novak et al., 2002"}} was photocontrolled
using IL-20R-**ONBY** and demonstrated through microscale
thermophoresis. IL-20R2D, an IL-20R2 derivative optimized for *E. coli* expression, was caged at Y70 and showed a 300-fold
decrease in binding affinity.{{cite key="ref146" doi="10.3389/fmolb.2023.1214235" pmid="37484532" text="Pham et al., 2023"}} Site Y70
is located on the binding interface between IL-24 and its receptor,
and its hydroxyl group forms a hydrogen bond with K135 in IL-24 (Figure 19B).{{cite key="ref146" doi="10.3389/fmolb.2023.1214235" pmid="37484532" text="Pham et al., 2023"}},{{cite key="ref282" doi="10.4049/jimmunol.1800726" pmid="30111632" text="Lubkowski et al., 2018"}} Subsequent irradiation restored
levels of binding to near wild-type activity. Caging at this site
therefore disrupts key interactions between IL-20R and its substrate,
preventing binding until irradiated and creating an additional tool
for future studies of the JAK/STAT pathway.{{cite key="ref146" doi="10.3389/fmolb.2023.1214235" pmid="37484532" text="Pham et al., 2023"}}

Another study into the optical control of cell signaling utilized **ONBY** for light-activation of protein phosphatase-1 (PP1)-disrupting
peptide (PDP) in the mitogen-activated protein kinase (MAPK) pathway.{{cite key="ref138" doi="10.1021/acs.joc.9b02548" pmid="31841001" text="Trebacz et al., 2020"}} PDP-*Nal*, an optimized, cell
permeable form of PDP, modulates PP1 activity and prevents phosphorylation
of PP1 substrates.{{cite key="ref283" doi="10.1002/anie.201204308" pmid="22962028" text="Chatterjee et al., 2012"}},{{cite key="ref284" doi="10.1002/cbic.201800541" pmid="30338897" text="Wang et al., 2019"}} As no tyrosine residues were
available to cage along the interface between PP1 and PDP-*Nal*, the phenylalanine in the RVTF binding motif was replaced
with **ONBY**, as mutation to tyrosine showed minimal effect
on PDP-*Nal* binding.{{cite key="ref138" doi="10.1021/acs.joc.9b02548" pmid="31841001" text="Trebacz et al., 2020"}} The steric bulk of **ONBY** prevented most PP1/PDP-*Nal* interaction until irradiated, as evidenced by in-cell
western for phosphorylated histone H3, a substrate for PP1. Development
of this caged PDP-*Nal* allows for future studies into
the effects of selectively activating PP1 at different stages of mitosis.

Phosphatases have also been caged with photocaged tyrosines.{{cite key="ref140" doi="10.1021/acs.biochem.2c00387" pmid="36346979" text="Ryan et al., 2022"}} As discussed in section 3, Src-homology 2 domain-containing protein
tyrosine phosphatase 2 (SHP2) is a key phosphatase in the ERK/MAPK
signaling pathway, although its mechanism of action is not entirely
understood.{{cite key="ref229" doi="10.1016/j.ejmg.2015.08.005" pmid="26341048" text="Tajan et al., 2015"}},{{cite key="ref285" text="ref285"}} To create a tool for further
investigation of its function, SHP2 was caged with **NPY** at Y279, a residue in the key KNRY motif of SHP2 that is responsible
for phosphotyrosine recognition and stabilization through stacking
interactions with the aromatic ring of the substrate.{{cite key="ref140" doi="10.1021/acs.biochem.2c00387" pmid="36346979" text="Ryan et al., 2022"}},{{cite key="ref286" text="Wei et al., 2014"}},{{cite key="ref287" doi="10.1186/1472-6807-14-10" pmid="24628801" text="Qiu et al., 2014"}} Disrupting the H-bonding interactions
between Y279 and the other members of the KNRY motif destabilizes
the region and prevents substrate binding. Caging this residue sterically
blocks the substrate from interacting with the active site of SHP2
until irradiated.{{cite key="ref140" doi="10.1021/acs.biochem.2c00387" pmid="36346979" text="Ryan et al., 2022"}} Optical control over
SHP2 activity was demonstrated using the fluorogenic phosphatase substrate
DiFUMP in a biochemical assay, and the effect of decaging on ERK signaling
was assessed using an ERK KTR-mCherry reporter in human cells (see Figure 10B in section 3). Nonirradiated SHP2-Y279**NPY** was shown to be present in the nucleus with a similar
N/C ratio to the negative, reporter-only control. After irradiation,
cytoplasmic localization of the reporter occurred rapidly and plateaued
after about 40 min. The mechanism of the effects of SHP2 on ERK/MAPK
signaling were then further studied using a photocaged lysine, as
discussed in section 3.

Antibodies have also been targets for photocaged tyrosine
incorporation
to optically control antigen binding.{{cite key="ref128" doi="10.1002/anie.201908655" pmid="31609054" text="Bridge et al., 2019"}}−{{cite key="ref133" doi="10.1002/cbic.202200321" pmid="35731601" text="O’Shea et al., 2022"}},{{cite key="ref288" doi="10.1007/978-1-0716-2075-5_21" pmid="35157286" text="Yilmaz et al., 2022"}},{{cite key="ref289" doi="10.1007/978-1-0716-3251-2_2" pmid="37277622" text="Bridge et al., 2023"}} In particular, nanobodies, which are single-domain antibody fragments
composed of the variable domains of the heavy-chain-only antibodies
of camelids, have been expressed with **ONBY**, **NPY**, and **MNPY** to introduce a method of temporal control
over antibody binding.{{cite key="ref128" doi="10.1002/anie.201908655" pmid="31609054" text="Bridge et al., 2019"}}−{{cite key="ref133" doi="10.1002/cbic.202200321" pmid="35731601" text="O’Shea et al., 2022"}},{{cite key="ref288" doi="10.1007/978-1-0716-2075-5_21" pmid="35157286" text="Yilmaz et al., 2022"}}−{{cite key="ref290" doi="10.1146/annurev-biochem-063011-092449" pmid="23495938" text="Muyldermans, 2013"}} Control of antibody binding after translation has potential to achieve
spatiotemporal activation over common uses of nanobodies such as the
detection, masking, or inhibition of target antigens, as well as investigation
into antigen function through nanobodies used with targeted proteasomal
degradation systems.{{cite key="ref128" doi="10.1002/anie.201908655" pmid="31609054" text="Bridge et al., 2019"}},{{cite key="ref131" doi="10.1002/cbic.202200079" pmid="35411584" text="Jedlitzke et al., 2022"}},{{cite key="ref291" doi="10.1021/acscentsci.0c01448" pmid="34079893" text="Lucchi et al., 2021"}}−{{cite key="ref293" doi="10.1038/nrd3003" pmid="20305665" text="Hansel et al., 2010"}}

Tyrosine is commonly found along the
paratope-epitope interface
of nanobodies, making it a good target for photocaging.{{cite key="ref130" doi="10.1002/anie.201912286" pmid="31755215" text="Jedlitzke et al., 2020"}},{{cite key="ref294" doi="10.1038/s41594-018-0028-6" pmid="29434346" text="McMahon et al., 2018"}} For example, the nanobody 7D12, which targets the epidermal growth
factor receptor (EGFR), was caged through the incorporation of **ONBY** in *E. coli*.{{cite key="ref128" doi="10.1002/anie.201908655" pmid="31609054" text="Bridge et al., 2019"}} Using human epidermal cells with high expression levels of EGFR
(A431 cells), whole-cell ELISA and on-cell western-type assays demonstrated
no binding when 7D12 was photocaged with **ONBY** at Y32
or Y113, even when high concentrations of nanobody were used.{{cite key="ref128" doi="10.1002/anie.201908655" pmid="31609054" text="Bridge et al., 2019"}} After irradiation with 365 nm light, binding
was restored to near wild-type levels. Notably, however, 7D12-Y109**ONBY** still recognized EGFR. As Y32, Y113, and Y109 were all
located at the binding interface of the antigen, each was predicted
to be a suitable target for caging. Molecular dynamics simulations
revealed more movement, or breakage of key interactions, from the
starting conformation in 7D12-Y31**ONBY** and 7D12-Y113**ONBY** compared to Y109**ONBY**.{{cite key="ref128" doi="10.1002/anie.201908655" pmid="31609054" text="Bridge et al., 2019"}} Residue Y109 was also revealed to be positioned largely
parallel to the antigen surface, leading to limited antigen interactions.
These results revealed that although the plasticity of protein–protein
interactions can sometimes accommodate significant structural modifications,
such as caging groups, optical control can typically be achieved through
caging of alternate residues. Other photocaged nanobodies were generated
following the same strategy, including those targeting sfGFP and HER2.{{cite key="ref130" doi="10.1002/anie.201912286" pmid="31755215" text="Jedlitzke et al., 2020"}}

Another category of photocaged nanobodies
are those that target
short peptide epitope tags.{{cite key="ref131" doi="10.1002/cbic.202200079" pmid="35411584" text="Jedlitzke et al., 2022"}} These antibodies
allow for recognition of any tagged protein and are commonly used
in methods such as immunoblotting, immunofluorescence, and protein
purification.{{cite key="ref295" doi="10.1146/annurev.genet.32.1.601" pmid="9928493" text="Jarvik et al., 1998"}} Their photocaging allows
for optical control over methods such as fluorescent labeling of any
tagged protein. Specifically, a photocaged antibody for ALFA-tag (ALFA-Pb, Figure 20A), an ultrahigh
affinity nanobody for a tag absent in the human proteome, was generated
by incorporating **ONBY** in place of Y42, a residue located
in the binding site that undergoes hydrogen bonding with R11 of the
tag (Figure 20B).{{cite key="ref131" doi="10.1002/cbic.202200079" pmid="35411584" text="Jedlitzke et al., 2022"}} Optical control was demonstrated by two experiments:
1) treating *E. coli* displaying ALFA–Pb-Y42**ONBY** with ALFA-tagged sfGFP, as measured by flow cytometry,
and 2) imaging of HeLa cells expressing a fluorescently tagged ALFA–Pb-Y42**ONBY** and cell surface-localized mCherry-ALFA-tag (Figure 20A). Both studies
showed no binding of the photocaged nanobody and restoration of full
binding after irradiation with 365 nm light for 20–45 s (Figure 20C).

Intriguingly, the aim of creating an **ONBY**-caged
GFP
nanobody required GCE troubleshooting.{{cite key="ref132" doi="10.1021/acssynbio.1c00471" pmid="35060375" text="Joest et al., 2022"}} When mutating the codon for Y37 in the nanobody to an amber stop
codon, read-though of the stop codon was observed, as seen by high
levels of protein expression and antibody binding in HeLa cells even
in the absence of the synthetase or **ONBY**. It has been
shown that translation accuracy toward the 5′ region of mRNA
is notably reduced compared to later translation.{{cite key="ref296" doi="10.1371/journal.pcbi.1002755" pmid="23133360" text="Dana et al., 2012"}}−{{cite key="ref299" doi="10.1016/j.gde.2017.03.005" pmid="28363112" text="Gobet et al., 2017"}} To address the observed readthrough, an EGFP gene was appended upstream
of the nanobody, followed by an F2A ribosomal skipping site.{{cite key="ref132" doi="10.1021/acssynbio.1c00471" pmid="35060375" text="Joest et al., 2022"}} This allowed for both EGFP and the nanobody
to be translated in a single ribosomal passage, while moving the amber
stop codon away from the lower fidelity 5′ region.{{cite key="ref300" doi="10.1099/0022-1317-82-5-1013" pmid="11297676" text="Donnelly et al., 2001"}} Successful incorporation of **ONBY** and **NPY** with minimal background incorporation was then
possible, providing the first example of photocontrol over nanobodies
expressed in mammalian cells.{{cite key="ref132" doi="10.1021/acssynbio.1c00471" pmid="35060375" text="Joest et al., 2022"}}

A recent attempt to introduce photocaged nanobodies into *C. elegans* exposed an interesting reliance on the cellular
environment for successful photocaging.{{cite key="ref133" doi="10.1002/cbic.202200321" pmid="35731601" text="O’Shea et al., 2022"}} As in the example above, an anti-GFP nanobody was photocaged at
Y37 with both **ONBY** and **NPY** and expressed
in *C. elegans* using an *Mm*PylRS mutant
with the same mutations as ONBYRS3; in contrast to other approaches,
this anti-GFP nanobody construct did not feature a ribosomal skipping
site.{{cite key="ref132" doi="10.1021/acssynbio.1c00471" pmid="35060375" text="Joest et al., 2022"}},{{cite key="ref133" doi="10.1002/cbic.202200321" pmid="35731601" text="O’Shea et al., 2022"}} While identical photocaged nanobodies did
not show antigen binding in HeLa cells until irradiated, when expressed
in *C. elegans*, the caged nanobodies were able to
bind GFP even before irradiation.{{cite key="ref133" doi="10.1002/cbic.202200321" pmid="35731601" text="O’Shea et al., 2022"}} However,
no clear conclusion could be drawn as to why this caging was successful
when the caged nanobody was expressed in HeLa cells, but failed in *C. elegans*. To address this, computational alanine scanning
was used to determine which residues could be mutated to decrease
the caged-nanobody binding affinity, while still retaining enough
affinity to bind the antigen after decaging.{{cite key="ref133" doi="10.1002/cbic.202200321" pmid="35731601" text="O’Shea et al., 2022"}} EGFP with a nuclear localization sequence was coexpressed with the
photocaged nanobody fused to mCherry, and the nuclear to cytoplasm
ratio (N/C) was used to measure the level of nanobody binding before
and after light irradiation (Figure 20D). Upon the addition of an E103A mutation, background
binding prior to light decaging was abolished, as measured by a low
N/C ratio (Figure 20E). Residue E103 lies along the nanobody/GFP
interface, and engages in stabilizing interactions with EGFP, as seen
by its high negative binding free energy.{{cite key="ref301" doi="10.1038/s41598-021-01019-6" pmid="34728738" text="Matsuzaki et al., 2021"}} After irradiation, decaged nanobody localized to the nucleus, although
the **ONBY**-containing mutant required a significantly longer
irradiation time (640 s) than the **NPY**-containing mutant
(160 s) to reach the same N/C ratio of ∼2.3.

Controlling
protein–protein interactions with light was
also applied to tobacco etch virus (TEV) protease through introduction
of **NPY** at Y178, a key residue involved in hydrogen bonding
with peptide substrates.{{cite key="ref75" doi="10.1002/cbic.201700147" pmid="28608946" text="Luo et al., 2017"}},{{cite key="ref302" doi="10.1074/jbc.M207224200" pmid="12377789" text="Phan et al., 2002"}} Activity was measured
through a GloSensor reporter, which uses a circularly permuted luciferase
wherein the N- and C-termini are linked by a protease cleavage site.
This reporter increases in luminescence once cleaved by TEV protease,
as the conformational constraints on the protein are relieved.{{cite key="ref101" doi="10.1021/jacs.3c03701" pmid="37632461" text="Zhang et al., 2023"}} Caged TEV protease produced negligible GloSensor
activity, similar to that of a minus ncAA control, while irradiation
restored protease activity.{{cite key="ref75" doi="10.1002/cbic.201700147" pmid="28608946" text="Luo et al., 2017"}} Activity
of a wild-type positive control was not investigated, however, so
the percentage of activity restoration upon irradiation was not quantified.
TEV protease has also been rendered light-responsive through cysteine
caging (see section 5), and its optical control could be used for a variety of molecular
biology applications such as light-dependent protein cleavage or affinity
tag removal.{{cite key="ref303" doi="10.1016/j.pep.2011.08.005" pmid="21871965" text="Waugh, 2011"}},{{cite key="ref304" doi="10.1016/j.jbiotec.2016.06.012" pmid="27312702" text="Cesaratto et al., 2016"}}

A final example of protein–protein
interactions being placed
under optical control through the use of a photocaged tyrosine is
the caging of the innate immune receptor TLR8.{{cite key="ref147" doi="10.1002/cbic.202100344" pmid="34460982" text="Yang et al., 2022"}} TLR8 is a member of the toll-like receptor (TLR) family,
which triggers innate and adaptive immune responses following recognition
of pathogen-associated and danger-associated molecular patterns.{{cite key="ref305" doi="10.1016/j.cell.2010.01.022" pmid="20303872" text="Takeuchi et al., 2010"}} Using **ONBY**, each tyrosine residue
in TLR8, 34 in total, was probed for its impact on activity using
a secreted alkaline phosphatase (SEAP) reporter gene.{{cite key="ref147" doi="10.1002/cbic.202100344" pmid="34460982" text="Yang et al., 2022"}} The caging group installations were expected
to either 1) sterically block ligands from entering the two pockets
of the receptor, 2) prevent proper interaction between two TLR8 protomers,
or 3) prevent TLR8 cytosolic domains from properly interacting with
downstream adaptors. TLR8 function was blocked until irradiation yielded
the decaged tyrosine for 11 of the tested sites.{{cite key="ref147" doi="10.1002/cbic.202100344" pmid="34460982" text="Yang et al., 2022"}} Importantly, this screen discovered residues at the interface
dimer that could completely prevent TLR8 activity through caging,
a finding that had not been previously discovered through conventional
mutagenesis methods such as alanine scanning.

In addition to
light-regulation of protein–protein interactions
as discussed above, **ONBY** was also applied to achieve
optical control of protein-nucleic acid interactions, specifically
those of Taq DNA polymerase (Figure 21A).{{cite key="ref145" doi="10.1002/anie.200901115" pmid="19569148" text="Chou et al., 2009"}} Y671 is a residue
crucial for positioning the primer-template pair in the active site
and aligning the first base of the template with the incoming dNTP
after the enzyme undergoes an open-closed conformational change (Figure 21B).{{cite key="ref145" doi="10.1002/anie.200901115" pmid="19569148" text="Chou et al., 2009"}},{{cite key="ref306" doi="10.1093/emboj/17.24.7514" pmid="9857206" text="Li et al., 1998"}} Photocaging at Y671 completely
eliminated Taq function, while a 5 min irradiation of the recombinantly
expressed polymerase was able to restore 71% activity, as seen by
comparison of the PCR products produced by caged, irradiated, and
wild-type enzymes.{{cite key="ref145" doi="10.1002/anie.200901115" pmid="19569148" text="Chou et al., 2009"}} This photocaged enzyme
proved useful for hot-start PCR, a method where the polymerase is
inactivated until the PCR temperature is high enough to prevent nonspecific
primer binding and the synthesis of the resulting nonspecific DNA
amplification products.{{cite key="ref307" doi="10.1093/nar/19.13.3749" pmid="1852616" text="D’Aquila et al., 1991"}},{{cite key="ref308" doi="10.1093/nar/20.7.1717" pmid="1579465" text="Chou et al., 1992"}} As this critical tyrosine
residue is conserved in many other DNA and RNA polymerases, caging
with **ONBY** is likely transferable to many other polymerases.{{cite key="ref309" doi="10.1002/bies.10127" pmid="12210533" text="Cramer, 2002"}} Bacteriophage T7 RNA polymerase was similarly
caged with **ONBY**, as discussed earlier in this section.{{cite key="ref144" doi="10.1002/cbic.201000041" pmid="20301166" text="Chou et al., 2010"}}

Another method of controlling enzymatic function
is to cage the
interface of a protein that requires oligomerization for full catalytic
activity. This was demonstrated with geranylgeranylglyceryl phosphate
synthase (GGGPS), a hexameric enzyme that has previously shown a 380-fold
decrease in catalytic activity when mutations were introduced at the
subunit interfaces, limiting the protein to dimerization.{{cite key="ref153" doi="10.1002/cbic.202100490" pmid="34633135" text="Kropp et al., 2022"}},{{cite key="ref310" doi="10.1021/acs.biochem.7b01284" pmid="29600842" text="Linde et al., 2018"}} GGGPS features three interfaces involved in the formation of its
hexameric complex: 1) the dimer module interface, 2) the interconnecting
interface, and 3) the ring interface.{{cite key="ref310" doi="10.1021/acs.biochem.7b01284" pmid="29600842" text="Linde et al., 2018"}} A key association at the ring interface is a cation-π interaction
between an aromatic tryptophan (W139) of one monomer and a cationic
lysine of another. Since a W139Y mutant was shown to still form hexamers,
a W139**ONBY** mutation was used to cage the enyzme.{{cite key="ref153" doi="10.1002/cbic.202100490" pmid="34633135" text="Kropp et al., 2022"}} Steric clashing introduced by **ONBY** at this position prevented the residues from orienting correctly
for the cation-π interaction to occur (Figure 22A). Nonirradiated GGGPS-W139**ONBY** expressed in *E. coli* was then shown to exclusively
form dimers and be enzymatically inactive, as shown through size exclusion
chromatography and a colorimetric assay measuring a pyrophosphate
byproduct, respectively. After 3 min of 365 nm irradiation, approximately
30% of the protein formed hexamers, restoring about 27% of wild-type
activity. Incomplete activation was due to the reduction of **ONBY** in cells as seen by protein sequencing, which caused
the ncAA to become unresponsive to irradiation.

In addition to the often-used approach of blocking
the active site
of proteins with a caging group, blocking an allosteric site has also
been explored, as discussed extensively in section 9. Briefly, the introduction of a photocaged
tyrosine into loop 1 of the imidazole glycerol phosphate synthase
(ImGPS) provided allosteric photocontrol of this bienzyme complex.{{cite key="ref154" doi="10.1016/j.chembiol.2019.08.006" pmid="31495713" text="Kneuttinger et al., 2019"}} Initial expression of ImGPS-Y39**ONBY** in *E. coli* saw successful blocking of ImGPS activity,
but only ∼20% of wild-type activity was restored after irradiation.
Mass spectrometry revealed that 20–60% of the incorporated *o*-nitrobenzyl was reduced to the corresponding aniline,
preventing full decaging and recovery of activity. When **ONBY** was replaced with **NPY** at residue Y39, activity matched
the negative control prior to activation, with near wild-type levels
of activity (6-fold increase) restored following irradiation.{{cite key="ref154" doi="10.1016/j.chembiol.2019.08.006" pmid="31495713" text="Kneuttinger et al., 2019"}} Mass spectrometry revealed that <10% of **NPY** at this site was reduced compared to the 20–60%
of the **ONBY**-containing mutant, suggesting **NPY** incorporation is a possible means of overcoming nitro-stability
and subsequent decaging issues linked to **ONBY**.

Another protein complex that has been photocontrolled via **ONBY** incorporation at a site that affects allosteric regulation
is tryptophan synthetase (TS).{{cite key="ref155" doi="10.3390/ijms20205106" pmid="31618845" text="Kneuttinger et al., 2019"}} TS is
a heterotetrameric complex consisting of two monomeric TrpA subunits
that enclose a homodimeric TrpB subunit, and is highly allosterically
regulated.{{cite key="ref311" doi="10.1007/s00018-009-0028-0" pmid="19387555" text="Raboni et al., 2009"}},{{cite key="ref312" doi="10.1021/bi9920533" pmid="10600108" text="Weyand et al., 1999"}} Indole-3-glycerol phosphate
(IGP) binding to TrpA lowers the Km for serine binding
in TrpB leading to subsequent aminoacrylate (AA) formation in TrpB
from the condensation of serine and internal aldimine (IA), increasing
TrpA catalytic activity toward IGP (Figure 22B).{{cite key="ref311" doi="10.1007/s00018-009-0028-0" pmid="19387555" text="Raboni et al., 2009"}},{{cite key="ref313" doi="10.1021/bi00489a015" pmid="2271543" text="Dunn et al., 1990"}},{{cite key="ref314" doi="10.1016/S0021-9258(18)92934-0" pmid="1902468" text="Anderson et al., 1991"}} Structural changes in a communication (COMM) domain between the
subunits allows the transfer of this allosteric communication to occur.{{cite key="ref315" doi="10.1016/S0021-9258(18)99073-3" pmid="1904055" text="Miles, 1991"}} A residue located near the COMM domain, L58
in TrpA, was mutated to **ONBY** after an L58Y mutation demonstrated
no effect on TrpA activity.{{cite key="ref155" doi="10.3390/ijms20205106" pmid="31618845" text="Kneuttinger et al., 2019"}} The effect
of the tyrosine mutation was probed because decaging of **ONBY** leaves behind a tyrosine scar at this residue. In this position, **ONBY** sits in the intramolecular indole channel in the protein
complex through which indole is passed from TrpA to TrpB, where it
orients in a pinwheel arrangement with Y279 and F280 in TrpB, two
residues that serve as gating residues for the channel (Figure 22C).{{cite key="ref316" doi="10.1021/bi9728957" pmid="9548921" text="Schneider et al., 1998"}},{{cite key="ref317" doi="10.1021/bi952506d" pmid="8672457" text="Rhee et al., 1996"}} These π–π interactions likely have a significant
effect on allosteric communication within the protein complex.{{cite key="ref318" doi="10.1074/jbc.273.25.15458" pmid="9624131" text="McGaughey et al., 1998"}} It was found, however, that around 50% of **ONBY** incorporated at this site was reduced and could not be
decaged, preventing full restoration of enzyme activity (Figure 22D).{{cite key="ref155" doi="10.3390/ijms20205106" pmid="31618845" text="Kneuttinger et al., 2019"}} Further experiments investigating
the activities of TrpA and TrpB individually supported the conclusion
that **ONBY** inhibited allosteric communication between
the subunits in three primary ways: 1) by limiting activation of TrpA
upon binding with TrpB, 2) by suppressing aminoacrylate formation
upon IGP binding, and 3) by limiting the activation of TrpA activity
caused by serine binding. Indole movement through the intermolecular
channel between TrpA and TrpB also appeared to be blocked by the caging
group. Overall, these results show the potential of suppressing allosteric
regulation in a protein complex by caging a key site involved in allosteric
communication.

Inteins have also been the target of photocaging
with **ONBY**.{{cite key="ref116" doi="10.1039/C8CC09204D" pmid="30633261" text="Bocker et al., 2019"}},{{cite key="ref117" doi="10.1002/anie.201409848" pmid="25557882" text="Bocker et al., 2015"}} Inteins are protein
domains that autocatalytically
excise themselves from a precursor protein, allowing the remaining
exteins to ligate in a process called protein splicing, as further
discussed in section 5.{{cite key="ref319" doi="10.3389/fbioe.2022.810180" pmid="35265596" text="Wang et al., 2022"}} Gp41–1, a fast *trans*-splicing intein, was the target of this caging approach.{{cite key="ref116" doi="10.1039/C8CC09204D" pmid="30633261" text="Bocker et al., 2019"}},{{cite key="ref320" doi="10.1074/jbc.M112.372680" pmid="22753413" text="Carvajal-Vallejos et al., 2012"}},{{cite key="ref321" doi="10.1093/nar/gkp095" pmid="19264795" text="Dassa et al., 2009"}} The caged protein had to be
produced in the periplasm of *E. coli*, as cytoplasmic
expression led to significant amounts of reduced, nonphotoactive **ONBY**.{{cite key="ref116" doi="10.1039/C8CC09204D" pmid="30633261" text="Bocker et al., 2019"}} F65 is a highly conserved
and structurally critical residue that stabilizes the key histidine
near the splicing site that activates the thiol to initiate the N–S
acyl shift that begins intein splicing (see Figure 27A in section 5).{{cite key="ref322" doi="10.1074/jbc.M109.069567" pmid="19940146" text="Tori et al., 2010"}},{{cite key="ref323" doi="10.1021/ja904318w" pmid="19630416" text="Du et al., 2009"}} This stabilization occurs through
a cation-π interaction, and mutation of this histidine to another
residue, or F65 mutation to a nonaromatic amino acid, have both been
shown to abolish intein splicing activity.{{cite key="ref322" doi="10.1074/jbc.M109.069567" pmid="19940146" text="Tori et al., 2010"}},{{cite key="ref323" doi="10.1021/ja904318w" pmid="19630416" text="Du et al., 2009"}} Irradiation of Gp41–1-F65**ONBY** yielded close
to wild-type levels of splicing activity, while no activity was observed
in the absence of light, as shown by SDS-PAGE.{{cite key="ref116" doi="10.1039/C8CC09204D" pmid="30633261" text="Bocker et al., 2019"}} In another application of photocaged inteins, peptide circularization
was optically controlled.{{cite key="ref117" doi="10.1002/anie.201409848" pmid="25557882" text="Bocker et al., 2015"}} An intein
has also been placed under optical control using a photocaged cysteine,
which enabled optical control of a variety of proteins in mammalian
cells (see section 5).

Photocaging has also been used in bottom-up designs to study
the
mechanics of key biological systems. Filamenting temperature-sensitive
mutant Z (FtsZ) is a highly conserved prokaryotic division protein
and is a key target for efforts toward building a synthetic minimal
cell.{{cite key="ref324" doi="10.1038/nrm1745" pmid="16227976" text="Margolin, 2005"}},{{cite key="ref325" doi="10.1016/j.cell.2021.03.008" pmid="33784496" text="Pelletier et al., 2021"}} FtsZ was caged with **ONBY** at
Y222, a tyrosine in the interdomain region between the N- and C-terminal
domains of FtsZ shown to be critical for filament formation through
its role in promoting the hinge-like movements of these domains that
allow the protein to shift between its straight and curved forms.{{cite key="ref163" doi="10.1002/anie.202008691" pmid="33155720" text="Sun et al., 2021"}},{{cite key="ref326" doi="10.1016/j.freeradbiomed.2017.07.014" pmid="28733212" text="Escobar-Alvarez et al., 2017"}}−{{cite key="ref328" doi="10.1021/bi200106d" pmid="21510681" text="Chen et al., 2011"}} Mutation of this residue to a bulkier tryptophan
has been shown to sterically constrain this movement, as well as decrease
the enzyme’s GTPase activity.{{cite key="ref327" doi="10.1016/j.bbapap.2014.03.012" pmid="24704635" text="Montecinos-Franjola et al., 2014"}},{{cite key="ref328" doi="10.1021/bi200106d" pmid="21510681" text="Chen et al., 2011"}} Caging FtsZ-Y222
with **ONBY** resulted in an over 95% decrease in GTPase
activity of the enzyme compared to wild-type, while a 5 min irradiation
increased activity of the mutant over 22-fold, as measured by released
inorganic phosphate in a GTPase activity assay.{{cite key="ref163" doi="10.1002/anie.202008691" pmid="33155720" text="Sun et al., 2021"}} The ability of the mutant to self-organize was then analyzed
using total internal reflection fluorescence (TIRF) microscopy. TIRF
imaging revealed that FtsZ-Y222**ONBY** was unable to form
the circular structures characteristic of wild-type protein, instead
forming a chaotic mesh (Figure 23A-B). After irradiation, the protein could again self-assemble
into its characteristic circular structures (Figure 23B). Interestingly, although the Y222**ONBY** mutant
showed successful control over activity, only 38% of FtsZ-Y339**ONBY**, another tested mutant, was decaged. ESI-MS confirmed
approximately 48% of Y339**ONBY** had been reduced and was
therefore inactive toward photolysis. The difference in stability
observed between Y222**ONBY** and Y339**ONBY** further
highlights the effects of local protein microenvironment on the suitability
of the *o*-nitrobenzyl caging group. Overall, this
work allows for tunable control over FtsZ filamentation and paves
the way for conditional control over other systems used in creating
a minimal synthetic cell.

Another unique use of photocaged tyrosines was
the caging of a
critical residue in a toxic protein to allow overexpression and purification
in *E. coli*.{{cite key="ref156" doi="10.1021/bi4008098" pmid="24279911" text="Larson et al., 2014"}} YoeBSa1 is a toxin produced by *Staphylococcus aureus*, and its full mechanism of toxicity has not been studied due to
its inherent toxicity and inability to be overexpressed for purification.{{cite key="ref156" doi="10.1021/bi4008098" pmid="24279911" text="Larson et al., 2014"}},{{cite key="ref329" doi="10.1128/JB.01713-08" pmid="19181798" text="Donegan et al., 2009"}},{{cite key="ref330" doi="10.1128/JB.00233-09" pmid="20038589" text="Donegan et al., 2010"}}**ONBY** was used to
cage a tyrosine critical for protein toxicity, Y88. Mutation to **ONBY** allowed YoeBSa1 to be expressed in an inert
state before toxicity was restored for later experiments.{{cite key="ref156" doi="10.1021/bi4008098" pmid="24279911" text="Larson et al., 2014"}} This new method for isolating proteins facilitated
the discovery that YoeBSa1 possesses only ribosome-dependent,
not independent, RNase activity, despite previous predictions based
on the similarity of YoeBSa1 to other toxins featuring
ribosome-independent RNase activity.{{cite key="ref156" doi="10.1021/bi4008098" pmid="24279911" text="Larson et al., 2014"}},{{cite key="ref331" doi="10.1016/j.molcel.2005.07.004" pmid="16109374" text="Kamada et al., 2005"}},{{cite key="ref332" doi="10.1074/jbc.M808779200" pmid="19124462" text="Zhang et al., 2009"}}

As exemplified by the numerous applications
discussed in this review,
optical control over protein function has frequently been achieved
through rational selection of a caging site, based on structural and/or
mechanistic information on the protein of interest. In cases where
a site is not obvious, a computational approach for the identification
of “cageable” residues, initially developed using **ONBY**, could provide a solution.{{cite key="ref107" doi="10.1038/s41586-019-1188-1" pmid="31068699" text="Wang et al., 2019"}},{{cite key="ref333" doi="10.1002/cpz1.180" pmid="34165886" text="Wang et al., 2021"}} The approach first computationally generates a list of potential
anchor sites, or residues near the functional site of the protein,
that are likely to block activity when caged and restore activity
when decaged to tyrosine. Tyrosine was chosen as the anchor residue,
or residue that is left behind at the anchor site after decaging,
due to its prevalence in active sites. This is an important consideration
as the ideal anchor residue would be identical to the original anchor
residue, or at least have minimal effect on protein activity. Rosetta
can then be used to determine which of these sites meets a series
of geometric and energetic parameters. The sites generated from these
computations are then subjected to experimental validation to assess
the ability of **ONBY** to introduce optical control over
protein activity. This method was used to generate a variety of caged
proteins, including a kinase, a GTPase, a caspase, an RNA demethylase,
and a luciferase.{{cite key="ref107" doi="10.1038/s41586-019-1188-1" pmid="31068699" text="Wang et al., 2019"}}

Photoactivatable
fluorescent probes have also been generated using
caged tyrosines. The chromophore of sfGFP, for example, was caged
with **ONBY** at the central residue Y66.{{cite key="ref113" doi="10.1002/anie.201003797" pmid="20836111" text="Groff et al., 2010"}},{{cite key="ref114" doi="10.1111/febs.14797" pmid="30817081" text="Kesgin-Schaefer et al., 2019"}} When caged with **ONBY**, no fluorescence was observed
despite confirmation of chromophore maturation.{{cite key="ref114" doi="10.1111/febs.14797" pmid="30817081" text="Kesgin-Schaefer et al., 2019"}} The lack of fluorescence was likely caused by the steric
bulk of the *o*-nitrobenzyl group interrupting the
proton-wire and quenching the singlet excited state of the chromophore.{{cite key="ref113" doi="10.1002/anie.201003797" pmid="20836111" text="Groff et al., 2010"}},{{cite key="ref114" doi="10.1111/febs.14797" pmid="30817081" text="Kesgin-Schaefer et al., 2019"}},{{cite key="ref334" doi="10.1038/nature08527" pmid="19907490" text="Fang et al., 2009"}} Fluorescence was re-established
upon irradiation with 365 nm light.{{cite key="ref113" doi="10.1002/anie.201003797" pmid="20836111" text="Groff et al., 2010"}} The
crystal structure of sfGFP-Y66**ONBY** revealed a unique
domain-swapped dimeric structure, where domain 1 of one molecule associates
with domain 2 of another molecule due to backbone rearrangement caused
by the steric interference of **ONBY**.{{cite key="ref114" doi="10.1111/febs.14797" pmid="30817081" text="Kesgin-Schaefer et al., 2019"}} sfGFP-Y66**ONBY** is therefore notably less stable
and more prone to aggregation than wild-type sfGFP. This residue has
also been caged with fluorotyrosine derivatives, as discussed below.{{cite key="ref78" doi="10.1021/bi100013s" pmid="20136096" text="Wilkins et al., 2010"}}

In addition to the many uses of **ONBY** and **NPY** for optical control, other analogues
of tyrosine have been caged
for unique applications. One example is a class of photocaged tyrosines
that utilizes fluorinated analogues of the amino acid. Fluorine is
useful as a biological probe due to its high electronegativity and
small size, yielding minimal structural impact. Adding fluorines also
allows for tuning of the p*K*a of the side
chain; while the p*K*a of the phenolic proton
of tyrosine is ∼10, the pKas of fluorotyrosines can be as low
as 5.{{cite key="ref335" doi="10.1021/bi980454x" pmid="9657686" text="Brooks et al., 1998"}},{{cite key="ref336" doi="10.1038/nprot.2007.159" pmid="17546018" text="Seyedsayamdost et al., 2007"}} Photocaging these near-natural ncAAs for
incorporation masks them from endogenous cellular machinery, preventing
global incorporation into proteins.{{cite key="ref78" doi="10.1021/bi100013s" pmid="20136096" text="Wilkins et al., 2010"}} Photocaged
fluorotyrosines employed for optical control of proteins include **ONB2FY**, **ONB3FY**, and **ONBDFY** (Figure 15).{{cite key="ref78" doi="10.1021/bi100013s" pmid="20136096" text="Wilkins et al., 2010"}} Two *Mj*TyrRS were evolved for these ncAAs
through a series of chloramphenicol acetyl transferase-based selections.{{cite key="ref78" doi="10.1021/bi100013s" pmid="20136096" text="Wilkins et al., 2010"}} The first synthetase identified, ONB2FYRS (Table 1), was able to incorporate **ONB2FY** and **ONB3FY**, while the second synthetase,
ONBDFYRS (Table 1),
could incorporate all three fluorine-containing ncAAs. The successful
incorporation and decaging of these ncAAs was confirmed by expression
into sfGFP at the chromophore tyrosine, Y66. After decaging with 365
nm, **ONB2FY** and **ONBDFY**, which contain fluorines
at the *ortho* position, were shown to blue-shift the
λem from 513 nm (wild-type) to 503 and 509 nm, respectively.
However, **ONB3FY** caused a slight red-shift of the chromophore
with its *meta*-positioned fluorine, shifting the λem to 515 nm. Thus, encoding and subsequent activation of **ONB2FY**, **ONBDFY**, and **ONB3FY** highlights
the magnitude of the effect of the insertion of a single fluorine
into a protein.

In another approach to mask near-natural tyrosines
for selective
incorporation, isotopically labeled **ONBY** was used in
NMR structural studies of protein interactions.{{cite key="ref152" doi="10.1021/ja801602q" pmid="18576636" text="Cellitti et al., 2008"}} Introduction of an isotopically labeled ncAA into an active
site greatly simplifies its NMR spectrum, as it provides an “assignment”
to the NMR signal for that specific residue.{{cite key="ref337" doi="10.1016/0076-6879(89)77005-1" pmid="2691846" text="Muchmore et al., 1989"}} This can further be used to study the interactions between specific
residues of a protein and its substrate, as the chemical shift of
the single resonance corresponding to the labeled residue can be tracked.{{cite key="ref338" doi="10.1021/ja039480v" pmid="14982445" text="Hajduk et al., 2004"}} As native synthetases would recognize an isotopically
labeled tyrosine and incorporate it systemically, using an isotopically
labeled **ONBY** allowed for site-specific incorporation
of the near-natural, labeled amino acid and regeneration of the native,
now labeled, protein after irradiation. Isotopically labeled **ONBY** was incorporated into the thioesterase domain of fatty
acid synthase and facilitated investigation of the interactions between
the protein and an inhibitor.{{cite key="ref152" doi="10.1021/ja801602q" pmid="18576636" text="Cellitti et al., 2008"}},{{cite key="ref339" doi="10.1158/0008-5472.CAN-03-3645" pmid="15026345" text="Kridel et al., 2004"}}

Another class
of photocaged tyrosines includes those that become
reactive upon decaging to form covalent cross-links for identification
of interacting proteins.{{cite key="ref76" doi="10.1021/jacs.9b01738" pmid="31184146" text="Liu et al., 2019"}} The ncAA *o*-2-nitrobenzyl-β-fluorotyrosine (**FnbY**) was designed to generate a quinone methide (QM) upon photoactivation,
which acts as a highly reactive electrophile, creating covalent bonds
with proximal nucleophilic amino acids (Figures 15 and 24A).{{cite key="ref340" doi="10.1002/ejoc.201901796" text="Lima et al., 2020"}} A main difference between **FnbY** and traditional photo-cross-linkers, such as phenyl azides, diazirines,
or benzophenones is the much longer half-life of the resulting electrophile,
which is on the scale of seconds rather than nano- or microseconds.{{cite key="ref341" doi="10.1021/bi00185a001" pmid="8180191" text="Dorman et al., 1994"}}−{{cite key="ref344" doi="10.1021/jo015792+" pmid="11597232" text="Zhou et al., 2001"}} Incorporation of **FnbY** into proteins in both *E. coli* and HeLa cells was achieved using an *Mb*PylRS synthetase mutant (FnbYRS, Table 1).{{cite key="ref76" doi="10.1021/jacs.9b01738" pmid="31184146" text="Liu et al., 2019"}} For proof
of concept, **FnbY** was incorporated into glutathione transferase
(GST) at residue 103, located along the dimerization interface. Irradiation
caused covalent binding of **FnbY** with K107 of the opposite
GST monomer, as confirmed by mass spectrometry. Mutating its binding
partner to other amino acids suggests the ability of **FnbY** to cross-link to other residues as well.

Another application
of QM-generating ncAAs was
as a general handle
for protein modification with nucleophilic molecules.{{cite key="ref77" doi="10.1021/jacs.0c06820" pmid="32915556" text="Liu et al., 2020"}} As **FnbY** and a related ncAA, *o*-2-nitrobenzyl-3-fluoromethyl tyrosine (**FmnbY**, Figure 15), create short
linkages between the protein backbone and a nucleophile, they are
useful for structural studies examining the distance and orientation
of conjugation partners with methods such as NMR, electron paramagnetic
resonance, or Förster resonance energy transfer (FRET). An *Ma*PylRS was engineered for incorporation of **FmnbY** (FmnbYRS, Table 1).{{cite key="ref77" doi="10.1021/jacs.0c06820" pmid="32915556" text="Liu et al., 2020"}} Both **FnbY** and **FmnbY** were shown to allow protein labeling with a variety
of amine and thiol derivatives through a 1,4-addition. Introduced
labels included fluorophores, biotin, and PTM mimics (Figure 24B,C). *In vitro* labeling was also efficient
at 0 °C, making these ncAAs ideal for use with unstable proteins
that must be kept cold.

Another application of photocaged ncAAs
in biomaterials are 3,4-dihydroxyphenylalanine
(DOPA)-containing adhesives. DOPA is a molecule found in the adhesive
proteins of marine mussels and is responsible for the extreme underwater
adhesion capabilities of the organisms.{{cite key="ref345" doi="10.1073/pnas.0605552103" pmid="16920796" text="Lee et al., 2006"}},{{cite key="ref346" doi="10.1002/cbic.201900030" pmid="30830997" text="Budisa et al., 2019"}} Genetic encoding of ONB-caged DOPA analogues with the caging group
at either the *meta* or *para* positions
revealed that *m***-ONB-DOPA** (Figure 15) displayed
more efficient incorporation than *p***-ONB-DOPA**.{{cite key="ref79" doi="10.1002/cbic.201700327" pmid="28650092" text="Hauf et al., 2017"}} After exposure to
365 nm light for 45 min, more than 50% of the ncAA decaged; as with
other ONB-caged ncAAs, the metabolic reduction of the nitro group
was a limiting factor. To further prove the utility of this ncAA, *m***-ONB-DOPA** was incorporated into
the muscle adhesive protein foot protein-5 (fp-5). Replacing 5 or
10 tyrosine residues in the protein with *m***-ONB-DOPA** permitted successful expression of the multicaged
protein in a strain of *E. coli* mutated to lack release
factor;{{cite key="ref347" doi="10.1038/srep09699" pmid="25982672" text="Mukai et al., 2015"}} however, replacing all 19 of
the tyrosine in the protein sequence with caged DOPA prevented the
expression of the protein, likely due to competition of release factor
1 or steric clashing between the ncAAs and other residues of the protein.{{cite key="ref79" doi="10.1002/cbic.201700327" pmid="28650092" text="Hauf et al., 2017"}} Atomic force microscopy revealed 12- and 6.5-fold
increases in adhesion of the proteins containing 5 and 10 instances
of the ncAA, respectively, upon irradiation. These findings highlight
the potential of *m***-ONB-DOPA** for creating a strong, photoactivatable underwater adhesive, and
the possibility for other DOPA analogues to be genetically incorporated
into proteins.

Overall, photocaged tyrosines have been used
in a broad range of
applications to introduce optical control over proteins. Its prevalence
in active sites makes tyrosine a prominent amino acid to cage. Through
photocaging, tyrosine loses the ability to H-bond, act as a nucleophile,
or undergo post-translational modifications, such as phosphorylation.{{cite key="ref257" doi="10.1039/b719689j" pmid="18535687" text="Gauthier et al., 2008"}}−{{cite key="ref260" doi="10.1006/jmbi.2001.4956" pmid="11554795" text="Pace et al., 2001"}} With the many key functions of the native amino acid, photocaging
offers a variety of ways to connect the activity of a protein to its
irradiation state in addition to just introducing steric bulk into
an active site. A range of caged tyrosine analogues have been designed
that serve different purposes and allow control over and investigation
into the behaviors of many proteins and pathways. While **ONBY** is the most commonly used photocaged tyrosine, its instability in
bacterial environments poses room for improvement.{{cite key="ref131" doi="10.1002/cbic.202200079" pmid="35411584" text="Jedlitzke et al., 2022"}},{{cite key="ref153" doi="10.1002/cbic.202100490" pmid="34633135" text="Kropp et al., 2022"}}−{{cite key="ref155" doi="10.3390/ijms20205106" pmid="31618845" text="Kneuttinger et al., 2019"}} The reduction of the **ONBY** nitro
group to the corresponding amine in prokaryotic cells prevents decaging,
which has limited its applicability. The prevalence of this reduction
is dependent on the protein of interest and the specific site of introduction;
even two sites within the same protein may result in very different
amounts of the reduced ncAA.{{cite key="ref163" doi="10.1002/anie.202008691" pmid="33155720" text="Sun et al., 2021"}}**NPY** serves as an alternate caged tyrosine with efficient decaging and
high rates of incorporation, ultimately yielding an improved alternative
to **ONBY** for future applications of photocaged tyrosine.{{cite key="ref75" doi="10.1002/cbic.201700147" pmid="28608946" text="Luo et al., 2017"}} Expression in *E. coli* strains
lacking nitroreductases or applications strictly in eukaryotic cells
may also decrease the amount of reduced **ONBY**.{{cite key="ref261" doi="10.3389/fmolb.2022.992748" pmid="36353730" text="Koch et al., 2022"}} Overall, caged tyrosines exemplify the range
of possible applications of photocaged ncAAs in introducing optical
control over protein function through rational design paired with
genetic code expansion.

## Cysteine

5Although
one of the least
abundant amino acids in the proteome,
cysteine frequently functions as a nucleophile in enzyme active sites
and plays important roles in redox signaling, metal binding, and protein
folding through disulfide bond formation.{{cite key="ref348" doi="10.1021/cb3005269" pmid="23163700" text="Pace et al., 2013"}} Selenocysteine (U) is a functionally similar but rare amino acid
that has also been targeted for optical control of protein function;
it has a lower p*K*a, lower redox potential,
and higher nucleophilicity compared to cysteine.{{cite key="ref349" doi="10.1016/j.freeradbiomed.2018.05.081" pmid="29807162" text="Ren et al., 2018"}} By replacing the thiol and selenol protons with light-removable
protecting groups, a unified approach to optically controlling the
diverse functions of these amino acids has been achieved in proteins.

The first synthetase evolved for a caged cysteine was developed
using *Ec*LeuRS/tRNA machinery and was applied in yeast.{{cite key="ref53" doi="10.1021/ja040175z" pmid="15521721" text="Wu et al., 2004"}} The LeuRS was chosen based on analysis of its
crystal structure, which features a large hydrophobic pocket, allowing
for expected accommodation of diverse unnatural side chains.{{cite key="ref53" doi="10.1021/ja040175z" pmid="15521721" text="Wu et al., 2004"}} Five residues in the LeuRS binding pocket (M40,
L41, Y499, Y527, and H537) were randomized and the resulting library
was used in a genetic selection with *o*-nitrobenzyl
cysteine (**ONBC**, Figure 25A). After three rounds of alternating positive and
negative selection using *URA3* and *HIS3* as genetic markers,{{cite key="ref350" doi="10.1021/ja0370037" pmid="14505376" text="Deiters et al., 2003"}} respectively,
a selective synthetase was obtained (ONBCRS, Table 1).

Separately, **ONBC** was genetically encoded
with the
PylRS system.{{cite key="ref80" doi="10.1021/ja412191m" pmid="24479649" text="Nguyen et al., 2014"}} Specifically, the *Mb*PylRS/PylT pair was engineered through randomization of
residues around the synthetase binding pocket (N311, C313, V366, W382,
and G386) and three rounds of positive and negative selection, yielding
PCC1RS (Table 1). Simultaneously,
a synthetase for the nitropiperonyl caged cysteine **NPC** was identified and named PCC2RS (Table 1), and was later used to genetically encode
the nitropiperonyl caged selenocysteine **NPU**.{{cite key="ref86" doi="10.1021/acs.bioconjchem.8b00254" pmid="29874064" text="Welegedara et al., 2018"}}

Two more photoactive ncAAs, 4,5-dimethoxy-2-nitrobenzyl
cysteine
(**DMNBC**) and 1-(4,5-dimethoxy-2-nitrophenyl)ethyl cysteine
(**DMMNBC**, Figure 25A), were both genetically encoded using *Ec*Leu DMNBSRS (Table 1), a synthetase that was originally used to incorporate photocaged
serine **DMNBS** (see section 6).{{cite key="ref44" doi="10.1038/nchembio.2007.44" pmid="17965709" text="Lemke et al., 2007"}} These caging groups
are attractive because methoxy groups provide a slightly red-shifted
absorption spectrum relative to **ONBC**. Further, the methyl
group present in **DMMNBC** increases the rate of photolysis
and yields a less reactive ketone byproduct.{{cite key="ref26" doi="10.1021/cr300177k" pmid="23256727" text="Klan et al., 2013"}} The synthetase DMNBSRS was also used to incorporate 4,5-dimethoxy-2-nitrobenzyl
caged selenocysteine (**DMNBU**, Figure 25B).{{cite key="ref87" doi="10.1021/acschembio.0c00147" pmid="32330002" text="Peeler et al., 2020"}},{{cite key="ref88" doi="10.1039/C4CC07910H" pmid="25679146" text="Rakauskaitė et al., 2015"}}

In a different approach,
analogues of a nitropiperonyl caged cysteine
(**NP-CA-C**) and homocysteine (**NP-CA-HC**, Figure 25A) were specifically
designed with aminomethylene linkers so the photocaging group would
structurally mimic the photocaged lysine **PCK** (Figure 2).{{cite key="ref85" doi="10.1002/cbic.201400073" pmid="24976145" text="Uprety et al., 2014"}} The goal was to utilize the previously identified PCKRS
(Table 1) for incorporation.
Expression experiments with PCKRS showed that **NP-CA-HC** was incorporated at similar levels to **PCK**, but **NP-CA-C** was incorporated with slightly reduced yields likely
due to is shorter cysteine side chain.{{cite key="ref85" doi="10.1002/cbic.201400073" pmid="24976145" text="Uprety et al., 2014"}}

As the main role of cysteine in biology is to act as a nucleophile,
several examples exist that utilize a photocaged cysteine to control
this functionality, particularly in the context of generating light
activated proteases. As the first example of an enzymatically encoded
photocaged cysteine, an active site cysteine in human proapoptotic
protein caspase 3 was replaced with **ONBC** using the *E. coli*-derived ONBCRS in yeast.{{cite key="ref53" doi="10.1021/ja040175z" pmid="15521721" text="Wu et al., 2004"}} Caspase 3 is a cysteine protease involved in programmed cell death,
and typically exists as a zymogen in the cytosol of cells.{{cite key="ref53" doi="10.1021/ja040175z" pmid="15521721" text="Wu et al., 2004"}} When active, C163 interacts with H121 in a catalytic
dyad, where histidine abstracts a proton from cysteine, allowing for
nucleophilic attack of the peptide substrate.{{cite key="ref351" doi="10.1038/sj.cdd.4400599" pmid="10578173" text="Stennicke et al., 1999"}} When recombinant caspase 3 was expressed with **ONBC** at site 163, no activity was observed. After 10 min of irradiation
with UV light, protease activity was detected at 40% of wild-type
levels.{{cite key="ref53" doi="10.1021/ja040175z" pmid="15521721" text="Wu et al., 2004"}} The requirement for long irradiation
times and observed incomplete decaging have caused alternate photocaging
groups to be favored over ONB for further caging of cysteine.

The same constitutively active human caspase 3 was also caged with **NPC** to control protease function in *C. elegans*.{{cite key="ref84" doi="10.1093/nar/gkab1168" pmid="34882769" text="Xi et al., 2022"}} Of note, this site directed incorporation
of **NPC** used a quadruplet codon rather than the classic
triplet codon approach (as discussed in section 3). Mutations matching that of PCC2RS were
encoded in an *Mm*PylRS for the genetic encoding of **NPC** in *C. elegans*. Optical control of caspase
3 permitted light-activated apoptosis in worms, including spatial
control using cell-specific promoters.{{cite key="ref352" doi="10.1073/pnas.0610877104" pmid="17283333" text="Chelur et al., 2007"}}

Another cysteine protease, TEV protease, was also targeted
for
caging.{{cite key="ref80" doi="10.1021/ja412191m" pmid="24479649" text="Nguyen et al., 2014"}} TEV protease is a widely used
enzyme due to its high substrate specificity and efficiency, and has
been utilized across industrial and cellular applications for fusion
protein cleavage, tag removal, and purification.{{cite key="ref353" doi="10.1016/j.jbiotec.2016.06.012" pmid="27312702" text="Cesaratto et al., 2016"}} TEV protease has a catalytically active cysteine (C151)
which is positioned in a triad with H46 and D81 (Figure 26A).{{cite key="ref354" doi="10.1371/journal.pone.0067915" pmid="23826349" text="Renicke et al., 2013"}} When TEV protease-C151**NPC** was expressed in HEK293T
cells using PCC2RS, a FRET-based reporter bearing a TEV cut site (CFP-TevS-YFP)
indicated a completely inactive enzyme. Irradiation with 365 nm light
for 1 min recovered TEV protease activity and live cell imaging revealed
80% cleavage of the FRET sensor after 15 min (Figure 26C–D).{{cite key="ref80" doi="10.1021/ja412191m" pmid="24479649" text="Nguyen et al., 2014"}} A light activatable
TEV protease could be a useful system to control engineered outcomes
of protease-catalyzed cleavage, such as protein translocation and
signal transduction.{{cite key="ref355" doi="10.1038/s41592-020-0891-z" pmid="32661424" text="Chung et al., 2020"}} TEV protease activity
was also controlled using the photocaged tyrosine **NPY**; see section 4.{{cite key="ref75" doi="10.1002/cbic.201700147" pmid="28608946" text="Luo et al., 2017"}}

Like proteases, inteins also rely on a nucleophilic
cysteine for
activity and are therefore good targets for photocaging. Inteins are
internal protein segments that are post-translationally excised to
splice together flanking sequences, or exteins, through peptide bond
formation (see also section 4).{{cite key="ref319" doi="10.3389/fbioe.2022.810180" pmid="35265596" text="Wang et al., 2022"}},{{cite key="ref356" doi="10.1074/jbc.M111.277350" pmid="21832069" text="Appleby-Tagoe et al., 2011"}} Splicing events can result either
from split inteins (*trans*-splicing inteins) that
contain two fragments that are transcribed and translated independently,
or through *cis*-splicing inteins that are expressed
as one polypeptide domain.{{cite key="ref357" doi="10.3389/fbioe.2022.810180" pmid="35265596" text="Wang et al., 2022"}} The splicing
process starts with nucleophilic attack of cysteine (or serine) onto
an amide carbonyl (Figure 27A). By blocking the nucleophilicity of this cysteine with
a caging group, intein splicing was suppressed until photolysis.{{cite key="ref118" doi="10.1021/ja508597d" pmid="25647354" text="Ren et al., 2015"}} The *Nostoc punctiforme* (*Npu)* DnaE intein was selected for caging as it is a well
characterized, efficient intein, and is compatible with a wide range
of extein sequences.{{cite key="ref358" doi="10.1074/jbc.M112.433094" pmid="23306197" text="Cheriyan et al., 2013"}} Placement of this
intein within a protein of interest results in the expression of an
inactive protein that is then activated by a splicing event (Figure 27B).

To validate the optical control of *Npu* DnaE for
the activation of protein assembly, *Npu* DnaE was
placed within mCherry so that a cysteine was present at both the N-
and C-terminus of the intein, as is required for the second step of
splicing, transesterification (Figure 27A).{{cite key="ref118" doi="10.1021/ja508597d" pmid="25647354" text="Ren et al., 2015"}},{{cite key="ref359" doi="10.1074/jbc.R113.540310" pmid="24695729" text="Mills et al., 2014"}} The N-terminal cysteine
was mutated to an amber stop codon, and **DMMNBC** was incorporated
into this construct using DMNBSRS in HEK293T cells. Before irradiation,
nearly no background florescence of the split mCherry was seen; however,
red florescence was observed within 1 h after irradiation, aligning
with the rate of mCherry chromophore maturation (Figure 27C).{{cite key="ref118" doi="10.1021/ja508597d" pmid="25647354" text="Ren et al., 2015"}} The use of photocaged inteins
may provide a general method that could theoretically place any protein
of interest, regardless of its active site residues or caging compatibility,
under optical control. Unfortunately, there are limitations to this
approach. For example, one risk of expressing an intein-containing
protein is that it may misfold and result in an inactive protein product
or the formation of inclusion bodies in the case of bacterial expressions.{{cite key="ref319" doi="10.3389/fbioe.2022.810180" pmid="35265596" text="Wang et al., 2022"}},{{cite key="ref360" doi="10.1515/hsz-2018-0309" pmid="30226200" text="Ventura et al., 2019"}} Further, the need for a cysteine at the N-terminus of the C-extein
may require additional mutations to the protein of interest.

As a proof-of-concept, the human tyrosine kinase Src was controlled
using this photoactivatable intein (for an in-depth discussion of
optical control of kinases, see section 3). Src is a proto-oncogene involved in cell
proliferation and growth, and Src pathway activation is seen in upward
of 50% of tumors derived from colon, liver, lung, and breast cancers.{{cite key="ref361" doi="10.1139/o03-077" pmid="15060621" text="Dehm et al., 2004"}} The caged DnaE was placed within the sequence
of Src at three sites. As previously stated, a strategic cysteine
must be present; thus, two of the selected sites utilized native cysteine
residues, generating a wild-type Src protein after the splicing event,
while the third site utilized an S to C mutation. Src activity was
assayed using a KRas-Src sensor based on FRET signal between ECFP
and YPet, where kinase activity results in a decrease in the YPet/ECFP
ratio.{{cite key="ref362" doi="10.1016/j.chembiol.2008.11.007" pmid="19171305" text="Seong et al., 2009"}} When applied in HEK293T cells,
all three Src mutants showed no activity in the absence of light.
After irradiation with 365 nm light for 10 min, wild-type activity
was restored as measured by decreasing FRET ratios, demonstrating
successful intein splicing and protein activation.

DNA methyltransferases
(DNMTs) are another class of proteins that
rely on cysteine for catalytic activity. DNMTs introduce 5-methylcytosine
(5mC) into DNA, a modification that is important for control of gene
expression. DNMTs use a catalytic cysteine (C710) for activation of
the cytosine nucleobase via 1,4-addition, which then attacks the methyl
group of the S-adenosylmethionine (SAM) cofactor at the C6 atom (Figure 28A). DNMT3a is responsible
for *de novo* methylation and is commonly mutated in
hematological malignancies, although the effects of mutations on this
protein are not well understood *in vivo*.{{cite key="ref363" doi="10.1038/nrc3895" pmid="25693834" text="Yang et al., 2015"}},{{cite key="ref364" doi="10.1093/nar/gku1075" pmid="25355519" text="Forbes et al., 2015"}} The catalytic domain of DNMT3a was fused to its activating partner
DNMT3L to render it constitutively active, and the active site cysteine
was photocaged.{{cite key="ref365" doi="10.1016/j.jmb.2012.11.038" pmid="23220192" text="Siddique et al., 2013"}} Colon cancer cells with
native DNMT1 and DNMT3b genes knocked out were cotransfected with *E. coli* machinery DMNBSRS and the DNMT-C710TAG fusion construct.
Successful amber suppression with **DMNBC** was read out
through anti-HA immunostaining and flow cytometry. Further, replacement
of C710 with **DMNBC** inactivated the DNMT construct, and
illumination with UV light for 5 min recovered activity, as measured
by anti-5mC immunostaining. Optical control of DNMTs provides high
temporal resolution and tunability not offered by small molecule transcriptional
modulators toward the ultimate goal of understanding early translational
responses of methylation with little to no background.{{cite key="ref157" doi="10.1002/anie.202103945" pmid="33826797" text="Wolffgramm et al., 2021"}}

As a first application of photoactivatable DNMT,
a range of cancer-associated
mutations (S714C, R736H, R771Q, or R836A) were made in caged DNMT3a,
and the relative activities of these mutants were compared 24 h after
light activation.{{cite key="ref366" doi="10.1002/anie.202103945" pmid="33826797" text="Wolffgramm et al., 2021"}} Next, the light activated
DNMT was applied for selective 5mC formation through fusion to a transcription-activator-like
effector{{cite key="ref211" doi="10.1038/ng.497" pmid="19966803" text="Cirstea et al., 2010"}} targeted to the sequence of
satellite III (SATIII) DNA, which shows unusual methylation in multiple
cancers.{{cite key="ref211" doi="10.1038/ng.497" pmid="19966803" text="Cirstea et al., 2010"}},{{cite key="ref367" doi="10.1159/000106440" pmid="17901699" text="Enukashvily et al., 2007"}} Prior to irradiation, the light
activatable DNMT diminished background methylation, allowing for a
time-resolved analysis of site-specific methylation over 24 h (Figure 28B,C). A unique
advantage of using light as a trigger is the ability to strictly control
the dose of activation, which could be useful for controlling the
strength of the 5mC-downstream effects.

Further, because the
ultimate effect of DNA methylation is gene
downregulation, light controlled 5mC formation was also used to investigate
early transcriptional responses.{{cite key="ref366" doi="10.1002/anie.202103945" pmid="33826797" text="Wolffgramm et al., 2021"}} DNMT3a-C710**DMNBC** was light-activated in HEK293T cells and mRNA-seq was
conducted 0, 4, and 8 h later. As a result, insight was gained into
the initial targets of photocontrolled DNMT3a and the transcriptome
response to *de novo* methylation. This approach can
also be applied to control other DNMTs, as many share catalytic activity.

The first example of optical control of a protein phosphatase was
developed using caged cysteine incorporation. MKP3, or mitogen-activated
protein kinase (MAPK) phosphatase, was optically regulated by photocaging
the catalytic cysteine C293 with **DMNBC**.{{cite key="ref139" doi="10.1038/s41467-019-12260-z" pmid="31558717" text="Courtney et al., 2019"}} The thiol acts as a nucleophile in the dephosphorylation
reaction of its target pERK, alongside an arginine that stabilizes
the phosphate group in the transition state.{{cite key="ref139" doi="10.1038/s41467-019-12260-z" pmid="31558717" text="Courtney et al., 2019"}} The MAPK signaling pathway is described in section 3, and has been extensively investigated through
incorporation of photocaged ncAAs. MKP3 recognizes phosphorylated
ERK (pERK) and dephosphorylates it at two sites to prevent nuclear
inclusion and downstream gene activation.{{cite key="ref368" doi="10.4110/in.2016.16.2.85" pmid="27162525" text="Low et al., 2016"}}−{{cite key="ref370" doi="10.1038/sj.onc.1210412" pmid="17496916" text="Owens et al., 2007"}} To improve understanding of the role that MKP3 dephosphorylation
plays in the MAPK pathway, MKP3-C293**DMNBC** fused to HA-tagged
GFP was expressed in HEK293T cells using DMNBSRS.

To investigate
the photoactivatable dephosphorylation of pERK by
MKP3, an ERK activity reporter, ERK-KTR-mCherry (similar to the reporter
described in Figure 10B), was used.{{cite key="ref224" doi="10.1038/s41467-019-12260-z" pmid="31558717" text="Courtney et al., 2019"}} Prior to ERK phosphorylation,
the reporter remains in the nucleus due to an active NLS. Upon generation
of pERK, KTR is phosphorylated twice to both deactivate the NLS and
activate the NES, resulting in nuclear exclusion. After pathway stimulation
with epidermal growth factor (EGF) and before light activation, the
reporter was transported out of the nucleus as the inactive MKP3 allowed
for continued pERK generation and downstream phosphorylation of the
reporter. These results closely mimicked the translocation of the
reporter when no MKP3 was present, indicating complete deactivation
prior to light irradiation, as quantified by the cytoplasm/nuclear
(C/N) ratio of red fluorescence. After light activation, MKP3 then
dephosphorylated pERK and prevented its activity on the reporter,
resulting in maintained nuclear inclusion, as seen in the bottom panels
of Figure 28C. The C/N ratio observed upon decaging mimicked that
of wild-type MKP3 expression, indicating near complete decaging. In
addition to optically controlling catalytic activity with photocaged
cysteine, the interaction between MKP3 and its substrate was rendered
light activatable using a caged lysine, as discussed in section 3. Compared to prior methods
of phosphatase deactivation, such as gene knock down, the introduction
of optogenetic methods through photocaged ncAAs allows for tunability
dependent on light exposure and greater control over temporal activation.
Further, this approach is generalizable to a wide range of similar
phosphatases.

Light-control of the nucleophilicity of cysteine
can not only be
used to modulate protein activity, but also to control protein conjugation
reactions.{{cite key="ref83" doi="10.1002/cbic.201600042" pmid="27113245" text="Yang et al., 2016"}} Ubiquitination is a biological
process that results in covalent attachment of ubiquitin to a protein
of interest, with roles in protein degradation, localization, kinase
activation, and more.{{cite key="ref371" pmid="32310512" text="Guo et al., 2023"}} To study the role
of ubiquitin, homogeneously ubiquitinated protein is required but
difficult to achieve, especially for monoubiquitinated proteins. A
photocaged cysteine was used to direct ubiquitin ligation to a single
site on a protein of interest that has many solvent exposed cysteines,
taking advantage of differential protecting group chemistry.{{cite key="ref83" doi="10.1002/cbic.201600042" pmid="27113245" text="Yang et al., 2016"}}

**NPC** was incorporated into
proliferating cell nuclear
antigen (PCNA) at the site of ubiquitination (K164) using the synthetase
PCC2RS in *E. coli*.{{cite key="ref83" doi="10.1002/cbic.201600042" pmid="27113245" text="Yang et al., 2016"}} After
purification of PCNA-K164**NPC**, the remaining surface cysteines
were protected with methyl methanoethiosulfonate. Following treatment
with an alpha halogen modified ubiquitin generated through expressed
protein ligation,{{cite key="ref372" doi="10.1021/cb9000348" pmid="19256548" text="Love et al., 2009"}} nonirradiated protein
showed no ubiquitination, as observed through a gel shift assay. After
1 min irradiation with UV light, 80% conversion to the ubiquitinated
product was achieved. Finally, all cysteines were deprotected with
DTT to result in a permanently monoubiquitinated protein for further
study. This method is likely to be generally applicable to other proteins
of interest and is an interesting use of orthogonal protecting groups
within molecular biology to control protein side chain reactivity.

Caged cysteine has also been used to control protein activity through
simple steric occlusion of an active site as seen in the application
of the extended linkage utilized in **NP-CA-HYC** and **NP-CA-C**.{{cite key="ref85" doi="10.1002/cbic.201400073" pmid="24976145" text="Uprety et al., 2014"}}*Renilla* luciferase (Rluc) was chosen as a target due to its easily read
out activity, and incorporation of both **NP-CA-HYC** and **NP-CA-C** with the synthetase PCKRS resulted in an inactive
enzyme in HEK293T cells. After illumination for 4 min with 365 nm
light, **NP-CA-C** showed a higher increase of function (150-fold)
than **NP-CA-HYC** (20-fold), even though incorporation efficiencies
of **NP-CA-HYC** were more favorable. This is likely because
the extra CH2 present in homocysteine still perturbed the
active site after decaging. The site-specific incorporation of photocaged
homocysteine may be applied to understand the steric limitation and
reaction trajectories of other cysteine-based active sites in the
future.

**DMNBC** has also been utilized for the steric
occlusion
of potassium channel function, specifically of Kir2.1, for precise
control of activation in an embryonic mouse neocortex (Figure 29A).{{cite key="ref81" doi="10.1016/j.neuron.2013.08.016" pmid="24139041" text="Kang et al., 2013"}} This also represents one of only few applications of ncAAs in mammalian
neurons or mouse brains. Photocontrol of Kir2.1 was possible as cysteine
introductions at multiple sites within the intermembrane channel had
no effect on activity, meaning the system would accommodate a cysteine
scar after photolysis. Several sites (T142, I143, D172, I176, A184,
and E224) and two native cysteine residues (C149 and C169) were mutated
to a TAG amber stop codon for the incorporation of **DMNBC** using the synthetase DMNBSRS. Kir2.1-C169**DMNBC** was
selected for further investigation, as no channel activity was observed
for the caged protein until irradiation in HEK293T cells, as measured
by whole cell voltage sensitivity to Ba2+, an inhibitor
of Kir2.1 activity (Figure 29B).{{cite key="ref373" doi="10.1111/j.1469-7793.2001.00381.x" pmid="11454958" text="Alagem et al., 2001"}} It was determined that ion
channel activity could be tightly tuned by altering the duration of
irradiation and the number of light pulses applied (Figure 29C).

After developing this photoactivatable Kir2.1 channel
in mammalian
cells, experiments were then conducted *in vivo*. Up
to this point, genetic code expansion had not been shown in a mammalian
brain.{{cite key="ref81" doi="10.1016/j.neuron.2013.08.016" pmid="24139041" text="Kang et al., 2013"}} First, plasmids encoding the ncAA
machinery and the protein of interest were electroporated into the
mouse embryo *in utero*, and 2 days later, the ncAA
was injected directly into the lateral ventricle of the mouse brain
(Figure 29D). **DMNBC** was used to control the Kir2.1 channel *in vivo* by electroplating three plasmids *in utero*: one
encoding the photocaged Kir2.1 and the tRNA, the second encoding the
synthetase and mCherry, and the third encoding EGFP-Y182TAG. Green
fluorescence in cells confirmed the delivery of all three plasmids
and suggested that Kir2.1-**DMNBC** was also expressed. The
successful incorporation of **DMNBC** into Kir2.1 was further
confirmed by whole-cell readings of brain slices, which showed no
Ba2+ sensitivity prior to light activation, and upon irradiation,
showed a significant increase in Ba2+ sensitivity (Figure 29E). As a proof of concept for genetic code expansion in a
mammalian brain, this method expanded the toolbox for neuroscience
research and could be applied to investigate other ion channels and
ncAAs in mammals. Genetic code expansion in mice was subsequently
applied to a photocaged lysine (section 3) and a photoswitchable azobenzene-phenylalanine
(section 9).{{cite key="ref374" doi="10.1038/nchembio.2160" pmid="27571478" text="Ernst et al., 2016"}},{{cite key="ref375" doi="10.7554/eLife.25808" pmid="28534738" text="Klippenstein et al., 2017"}}

In addition to caged cysteine, caged selenocysteine incorporation
has also been achieved. Proteins engineered with selenocysteine can
yield enhanced enzymatic activity and add new sites for folding, dimerization,
and labeling.{{cite key="ref376" doi="10.1002/anie.201706876" pmid="28857389" text="Mousa et al., 2017"}} Natively, selenocysteine
is incorporated into proteins through selenocysteine insertion sequences,
or SECIS, that must be in proximity to a UAG codon.{{cite key="ref377" doi="10.1152/physrev.00039.2013" pmid="24987004" text="Labunskyy et al., 2014"}} The tRNA[Ser]Sec is aminoacylated with a serine
first, which is then converted to a selenocysteine.{{cite key="ref377" doi="10.1152/physrev.00039.2013" pmid="24987004" text="Labunskyy et al., 2014"}} The complex process of selenocysteine incorporation into
proteins has resulted in difficulties overexpressing these targets.
Through genetic encoding of a photocaged selenocysteine, a generalizable
method for the synthesis of seleno-proteins was developed.

In
addition to providing a recognition handle for the synthetase,
the caging groups protect against undesirable side reactions (U–C
or U–U bridge formation) in the cell. Using the synthetase
DMNBSRS, **DMNBU** was successfully incorporated into EGFP
at residue Y39, a solvent exposed permissive site, in yeast cells.{{cite key="ref88" doi="10.1039/C4CC07910H" pmid="25679146" text="Rakauskaitė et al., 2015"}} A time course of photolysis over 80 min showed
that irradiation with 330–385 nm light resulted in greater
than 95% decaging, as observed by HPLC and mass spectrometry. Further,
it was demonstrated that only after decaging was protein dimerization
via a diselenide bond possible, which was demonstrated through semi-native
SDS-PAGE.

A photocaged selenocysteine bearing a nitropiperonyl
group (**NPU**, Figure 25B) was also encoded in *E. coli* using
the synthetase
PCC2RS (Table 1).{{cite key="ref86" doi="10.1021/acs.bioconjchem.8b00254" pmid="29874064" text="Welegedara et al., 2018"}} Peptidyl-prolyl *cis*-*trans* isomerase B (PpiB) and the Zika virus NS2B-NS3 protease
(ZiPro) were selected as recombinantly expressed targets and a decaged,
solvent exposed selenocysteine was labeled with trimethylsilyl. Decaged
selenocysteine sites were selected proximal to the active site of
the enzymes, which was important for subsequent protein NMR experiments
after site specific labeling. **NPU** incorporation and selective
labeling after decaging (365 nm light, 60 min) of the seleno-protein
was confirmed through mass spectrometry and NMR studies.

The
most recent application of a photocaged seleno-protein extends
its applications into mammalian systems using **DMNBU** and
synthetase DMNBSRS in HEK293T cells.{{cite key="ref87" doi="10.1021/acschembio.0c00147" pmid="32330002" text="Peeler et al., 2020"}} This
is also the first example of a photocaged selenocysteine placed within
the active site of a protein. After demonstrating function of the
synthetase for **DMNBU** by expressing EGFP-Y39**DMNBU** and validating decaging (365 nm, 5 min) through mass spectrometric
analysis, **DMNBU** was incorporated into a known seleno-protein,
MsrB1. This protein utilizes an active site selenocysteine for reduction
of methionine-*R*-sulfoxide and engages in downstream
signaling and labeling.{{cite key="ref378" doi="10.1073/pnas.072603099" pmid="11929995" text="Kryukov et al., 2002"}} The active site
selenocysteine (U95) forms a catalytic triad with R93 and D85, thus
controlling MsrB1 activity.{{cite key="ref379" doi="10.1371/journal.pbio.0030375" pmid="16262444" text="Kim et al., 2005"}} In cells, **DMNBU** decaging was monitored by isotopically labeling the
now reactive selenocysteine followed by mass spectrometry. The activity
of caged MsrB1 after light exposure was confirmed in a biochemical
assay after pull-down. Unfortunately, a dark control was not included,
making it impossible to assess if the caged enzyme was inactive. As
this was a proof-of-concept study showing that photocaged selenocysteine
can be incorporated into proteins in mammalian cells, applications
of optical control of seleno-proteins can be expected in future studies.

Because cysteine is essential in the function of many enzymes and
is important for metal binding, protein folding and protein–protein
interactions through disulfide bond formation, redox signaling, and
nucleophilic attack of a substrate, there is a wide range of potential
targets that can be placed under light control. Selenocysteine photoactivation
is a highly underexplored topic, and further investigations into the
consequences of seleno-protein temporal activation are needed.

## Serine

6Serine bears a polar side chain
and is important as a nucleophilic
active site amino acid. It engages in a catalytic triad with aspartate
and histidine and is often post-translationally modified through phosphorylation
and o-glycosylation.{{cite key="ref380" doi="10.1007/s00018-005-5160-x" pmid="16003488" text="Polgár, 2005"}},{{cite key="ref381" doi="10.1016/j.sbi.2017.10.013" pmid="29100108" text="Csizmok et al., 2018"}} One prominent enzyme class that
relies on serine for activity is the serine protease.{{cite key="ref382" doi="10.1021/cr000033x" pmid="12475199" text="Hedstrom, 2002"}} Generation of a photoactivatable serine is
an attractive tool for the conditional control of protein activity.

Thus far, only one photocaged serine has been incorporated into
proteins via genetic code expansion. Here, a 4,5-dimethoxy-2-nitrobenzyl
(DMNB) photocaging group was utilized, as the methoxy groups red-shift
the absorption spectrum relative to the common *o*-nitrobenzyl
group.{{cite key="ref44" doi="10.1038/nchembio.2007.44" pmid="17965709" text="Lemke et al., 2007"}} A synthetase selective for **DMNBS** was developed in yeast using an orthogonal *Ec*LeuRS/LeuT pair. The tRNA was mutated to an amber suppressor and
the synthetase was engineered through randomization of five residues
near the leucine binding pocket (M40, L41, Y499, Y527, and H537) and
a subsequent double-sieve selection.{{cite key="ref53" doi="10.1021/ja040175z" pmid="15521721" text="Wu et al., 2004"}},{{cite key="ref383" doi="10.1128/jb.161.1.219-222.1985" pmid="2981802" text="Thorbjarnardóttir et al., 1985"}} The synthetase
was tested through the incorporation of **DMNBS** into human
superoxide dismutase but showed background incorporation of natural
amino acids.{{cite key="ref53" doi="10.1021/ja040175z" pmid="15521721" text="Wu et al., 2004"}} Endogenous amino acid recognition
was rectified by adding a T252A mutation, which has shown to reduce
tRNA acylation with leucine and isoleucine.{{cite key="ref384" doi="10.1016/S1097-2765(03)00098-4" pmid="12718881" text="Lincecum et al., 2003"}},{{cite key="ref385" doi="10.1021/ja025879s" pmid="12071734" text="Mursinna et al., 2002"}} This resulted in the development of DMNBSRS (Table 1), a highly selective synthetase for **DMNBS** over endogenous amino acids, as confirmed by mass spectrometry
analysis of expressed proteins.{{cite key="ref44" doi="10.1038/nchembio.2007.44" pmid="17965709" text="Lemke et al., 2007"}} DMNBSRS
has also been used to encode photocaged cysteine and selenocysteine
(see section 5).

An early application for **DMNBS** was the photoregulation
of phosphorylation, first demonstrated using Pho4, a transcription
factor in yeast (Figure 30A).{{cite key="ref44" doi="10.1038/nchembio.2007.44" pmid="17965709" text="Lemke et al., 2007"}} Pho4 is shuttled between
the cytoplasm and the nucleus based on phosphorylation at two sites:
S114 and S128.{{cite key="ref386" doi="10.1126/science.284.5416.977" pmid="10320381" text="Komeili et al., 1999"}} Site-specific caging
of each of these sites represents a clever approach to gain a deeper
understanding of how differential phosphorylation controls Pho4 export
from the nucleus.{{cite key="ref44" doi="10.1038/nchembio.2007.44" pmid="17965709" text="Lemke et al., 2007"}} Incorporation of **DMNBS** into Pho4-GFP at each site blocked phosphorylation,
resulting in GFP accumulation in the nucleus, validating that **DMNBS** is recognized as a nonphosphorylated serine in the cell
(Figure 30B). Further, after decaging with 488 nm light, Pho4
was phosphorylated and completely transported out of the nucleus,
showing near wild-type recovery. The export rates after phosphorylation
at each site were compared, revealing that decaged Pho4-S114**DMNBS**-GFP had slower export kinetics than S128**DMNBS**. To further isolate the effects of phosphorylation at a single site,
serine caging was paired with alanine mutations. This first application
of **DMNBS** demonstrated that phosphorylation can be conditionally
controlled in cells with this caged ncAA.

Recently, **DMNBS** was used to control
phosphorylation
at sites in cystic fibrosis transmembrane conductance regulator (CFTR),
a protein which causes cystic fibrosis when mutated.{{cite key="ref119" doi="10.1085/jgp.202213216" pmid="36695813" text="Infield et al., 2023"}},{{cite key="ref387" doi="10.1136/bmj.39391.713229.AD" pmid="18079549" text="Davies et al., 2007"}} CFTR is a transepithelial channel responsible for regulating Cl– flow and plays important roles in fluid and electrolyte
secretion, sweat gland and airway epithelia, and electrolyte absorption.{{cite key="ref388" doi="10.1152/physrev.1999.79.1.S23" pmid="9922375" text="Sheppard et al., 1999"}} Phosphorylation of CFTR occurs at multiple
sites, making it difficult to discern their individual consequences
on activity. One such region of heavy phosphorylation is the R domain
of CFTR (Figure 31A).{{cite key="ref389" doi="10.3389/fphys.2021.690247" pmid="34211404" text="Della Sala et al., 2021"}} Photocaged serine is an attractive
tool to study CFTR phosphorylation because data suggest that alanine
mutations in the R domain may more closely mimic phosphorylated CFTR
than not.{{cite key="ref390" doi="10.1006/bbrc.1995.1029" pmid="7529497" text="Dulhanty et al., 1995"}} Furthermore, PKA (protein
kinase A), the kinase responsible for the phosphorylation of CFTR,
can activate the channel by simply binding to the R domain without
phosphorylation, and **DMNBS** may interrupt this binding
through steric hindrance.{{cite key="ref391" doi="10.1073/pnas.2007910117" pmid="32817533" text="Mihályi et al., 2020"}}

The activity of CFTR
was assessed by whole cell
voltage.{{cite key="ref392" doi="10.1016/j.jcf.2008.05.003" pmid="18818127" text="Moran et al., 2008"}} Alanine mutations previously
revealed that
mutating S700, S795, and S813 caused a decrease in channel opening,
while mutations at S737 and S768 resulted in an increase in activity.{{cite key="ref389" doi="10.3389/fphys.2021.690247" pmid="34211404" text="Della Sala et al., 2021"}} An S813**DMNBS** mutation led to dramatically
reduced channel activity (<10% of wild-type).{{cite key="ref119" doi="10.1085/jgp.202213216" pmid="36695813" text="Infield et al., 2023"}} Following decaging with a 250 ms pulse of 385 nm light,
channel activity increased 12-fold over ∼3 min due to phosphorylation,
supporting previously determined activation kinetics as seen in Figure 31B.{{cite key="ref393" doi="10.1016/j.bbamem.2009.03.015" pmid="19328185" text="Hegedűs et al., 2009"}} Further, protein binding
studies showed that **DMNBS** sterically hinders PKA binding.{{cite key="ref119" doi="10.1085/jgp.202213216" pmid="36695813" text="Infield et al., 2023"}} This suggested that both the lack of phosphorylation
and inhibited binding of PKA may contribute to the silencing of CFTR
when **DMNBS** is incorporated at S813.

The other previously
mentioned sites (S700, S795, S737 and S768)
were also mutated to TAG stop codons for the incorporation of **DMNBS**.{{cite key="ref119" doi="10.1085/jgp.202213216" pmid="36695813" text="Infield et al., 2023"}} Photocontrol of these
sites revealed interplay between phosphorylation of different serines
in CFTR activation and is an example of how photocaged serine can
be used to better understand complex post-translational modification
events. The techniques developed for CFTR photocaging can likely be
applied to other membrane proteins with activities that have a strong
connection to phosphorylation.

As well as being used to block
phosphorylation, the bulky caging
group of **DMNBS** lends its use to sterically hinder the
active site of proteins. 5-Methylcytosine (5mC) is important for genomic
regulation and both hyper- and hypomethylation is present in cancers.{{cite key="ref394" doi="10.2217/epi.09.33" pmid="20495664" text="Ehrlich, 2009"}} In mammalian cells, ten-11-translocation (TET)
dioxygenases catalyze DNA demethylation.{{cite key="ref395" doi="10.1101/gad.276568.115" pmid="27036965" text="Rasmussen et al., 2016"}} For example, TET2 is mutated in multiple cancers and alters the
level of 5mC oxidation, affecting the availability of genes for expression.
Understanding the downstream effects of TET mutation and its impact
on differentiation and transformation to malignancy requires the precise
control of protein function, which has previously been limited to
the use of small molecule inhibitors, which presents challenges relating
to selectivity.{{cite key="ref111" doi="10.1021/jacs.0c01193" pmid="32286069" text="Palei et al., 2020"}}

To develop a light
activatable TET2, different active site serine
residues were replaced with **DMNBS** to inhibit catalysis
and cofactor binding.{{cite key="ref111" doi="10.1021/jacs.0c01193" pmid="32286069" text="Palei et al., 2020"}} This inactive
TET would lead to limited 5hmC formation, and upon irradiation, the
regenerated active TET would stimulate 5mC oxidation (Figure 32A). First, using murine TET2
(mTET2) as a model, S1812 was selected for mutation to **DMNBS** because, according to computational modeling experiments, it would
completely displace alpha-ketoglutarate and alter the position of
iron and 5mC in the active site. Interestingly, mTET2-S1812**DMNBS** had little to no background activity prior to irradiation (Figure 32B) and displayed
the highest recovery of the different mutations made (55% of wild-type, Figure 32C), as read out
by 5hmC immunostaining and flow cytometry.{{cite key="ref111" doi="10.1021/jacs.0c01193" pmid="32286069" text="Palei et al., 2020"}}

After caging and light activation of mTET2 was
demonstrated, the
investigation moved to human TET2 (hTET2). The respective TAG site
was introduced at S1898 and **DMNBS** was encoded.{{cite key="ref111" doi="10.1021/jacs.0c01193" pmid="32286069" text="Palei et al., 2020"}} After saturation and light activation of hTET2-S1898**DMNBS**, a linear formation of 5hmC over time was observed in
HEK293T cells. Known malignant mutations were added and their effects
on TET2 function were assessed after decaging (Figure 32D). Importantly, this investigation revealed the effects of
multiple previously uncharacterized mutations on the activity of TET2
in cells. Because of the high control over background activity of
TET2 afforded by **DMNBS**, previously unreported intricacies
in the initial reaction rate of TET2 mutants were revealed. As 5mC
is an important factor in chromatin regulation for control of DNA
transcription, photocaged hTET2 was also used to monitor gene upregulation
in response to light activation.{{cite key="ref111" doi="10.1021/jacs.0c01193" pmid="32286069" text="Palei et al., 2020"}}

Based on the previous success of photocaging of TET2, TET1 was
also caged with **DMNBS**.{{cite key="ref110" doi="10.1021/acschembio.2c00245" pmid="35709470" text="Lin et al., 2022"}} Similarly
to TET2, TET1 is important for the regulation of 5mC oxidation and
relies on oxygen, iron, and alpha-ketoglutarate for activity.{{cite key="ref110" doi="10.1021/acschembio.2c00245" pmid="35709470" text="Lin et al., 2022"}} A second class of enzyme, methyl-CpG binding
domain (MBD) containing proteins, act alongside TETs to read for cytosine
methylation in DNA.{{cite key="ref396" doi="10.2217/epi.15.39" pmid="25927341" text="Du et al., 2015"}} The interactions
between these proteins for chromatin regulation is an important process
in cells, and understanding this interplay is vital for studying mechanisms
related to diseases. Again, **DMNBS** was useful for turning
on the activity of TET1 to measure the levels of oxidized 5mC after
irradiation with no background and was used to elucidate the interplay
of TET and MBD in 5mC oxidations.{{cite key="ref110" doi="10.1021/acschembio.2c00245" pmid="35709470" text="Lin et al., 2022"}}

The development of a photocaged serine has contributed to a deeper
understanding of biological processes, not only through blocking and
monitoring of the kinetics and effects of phosphorylation, but also
through steric hindrance at the active site of proteins to precisely
control activity. Although the DMNB caging group has been shown to
be effective, there is room for improvement. For example, the addition
of an alpha methyl group would expedite decaging and yield a less
reactive acetophenone byproduct.{{cite key="ref68" doi="10.1021/ja910688s" pmid="20218600" text="Gautier et al., 2010"}},{{cite key="ref143" doi="10.1021/ja4051026" pmid="23931657" text="Hemphill et al., 2013"}},{{cite key="ref169" doi="10.1016/S0925-4005(00)00731-0" text="Berroy et al., 2001"}} Decaging could be further facilitated through installation
of a carbonate linker, which in turn would enable the use of a coumarin
caging group with a further red-shifted absorption spectrum.{{cite key="ref26" doi="10.1021/cr300177k" pmid="23256727" text="Klan et al., 2013"}} It would be of interest to expand the scope
of targets for photocaged serines to include enzymes such as serine
proteases.

## Histidine

7Histidine is a vital amino
acid in many proteases and metalloproteins
and is important for a range of functions such as protein folding,
protein–protein interactions, and is critical as a general
base to catalyze biological reactions.{{cite key="ref397" doi="10.1186/1752-153X-7-44" pmid="23452343" text="Liao et al., 2013"}} Its diverse roles arise from its unique molecular structure, as
the imidazole ring (Figure 33) is both aromatic and slightly acidic with a p*K*a = 6.5. This aids its ability to interact with other
amino acids, small molecules, and metal cations through hydrogen bond
donor and acceptor relationships, π–π stacking,
cation-π interactions, hydrogen-π interactions, and coordinate
bond interactions.{{cite key="ref397" doi="10.1186/1752-153X-7-44" pmid="23452343" text="Liao et al., 2013"}} Surprisingly, the
genetic incorporation of caged histidine has been sparse. Recently,
two photocaged histidines have been successfully incorporated into
proteins utilizing the 6-nitropiperonyloxymethyl (**NPOMH**) and *o*-nitrobenzyl (**ONBH**) caging groups
attached at the τ nitrogen of the histidine ring (Figure 33).

The only photocaged histidine
that has been incorporated
into proteins
using an engineered tRNA synthetase is **ONBH**, an ncAA
with a protecting group that is not ideal for nitrogen heterocycles
due to low decaging yields.{{cite key="ref398" doi="10.1055/s-2006-942424" text="Lusic et al., 2006"}} Upon HPLC
analysis prior to genetic incorporation, it was found that decaging
of this molecule yields roughly 30% recovery of histidine after 30
min of irradiation with 365 nm light in aqueous solution.{{cite key="ref89" doi="10.1002/cbic.202200721" pmid="36642698" text="Cheung et al., 2023"}},{{cite key="ref399" doi="10.1021/ja00835a046" pmid="1133363" text="Kalbag et al., 1975"}} Although decaging was slow, an orthogonal synthetase was selected
for **ONBH** through directed evolution of an *Mb*PylRS to randomize active site adjacent amino acids (N311, C313,
V366, W382, and G386).{{cite key="ref89" doi="10.1002/cbic.202200721" pmid="36642698" text="Cheung et al., 2023"}} After multiple
rounds of double-sieve selections, an efficient synthetase for **ONBH** (ONBHRS, Table 1) was developed.

The synthetase was validated through
expression of sfGFP-Y151**ONBH** and Ubiquitin-K11**ONBH** in *E. coli*. Incorporation and decaging of **ONBH** were confirmed
by whole protein mass spectrometry. While studies in *E. coli* suggested high specificity of the synthetase for **ONBH**, incorporation experiments in mammalian cells using an mCherry-TAG-EGFP
reporter revealed background incorporation of endogenous amino acids.{{cite key="ref89" doi="10.1002/cbic.202200721" pmid="36642698" text="Cheung et al., 2023"}}

Next, decaging of blue fluorescent protein
(BFP) containing **ONBH** was tested. The BFP mutant H66**ONBH** was expressed,
as previous experiments using ONB-caged tyrosine at the Y66 position
in GFP resulted in quenched fluorescence likely due to steric interference
with β-sheet packing and photon-induced electron transfer from
the fluorophore to the ONB group.{{cite key="ref113" doi="10.1002/anie.201003797" pmid="20836111" text="Groff et al., 2010"}} BFP-H66**ONBH** displayed reduced fluorescence until light-exposure,
although activation reached only 10% of wild-type BFP fluorescence
even after a 5 min irradiation at 365 nm, reflecting the limited decaging
seen by HPLC.{{cite key="ref89" doi="10.1002/cbic.202200721" pmid="36642698" text="Cheung et al., 2023"}} Longer irradiations resulted
in photobleaching of BFP.

Although decaging yields of **ONBH** were low, enzymatic
activity of type I chloramphenicol acetyltransferase (CATI) was controlled by incorporating **ONBH** at the catalytic
residue H193.{{cite key="ref89" doi="10.1002/cbic.202200721" pmid="36642698" text="Cheung et al., 2023"}} This histidine acts as
a general base and engages in important hydrogen bonding to stabilize
the CATI substrate, chloramphenicol, in its binding pocket
(Figure 34A).{{cite key="ref400" doi="10.1002/pro.2036" pmid="22294317" text="Biswas et al., 2012"}} Caged CATI showed no background
activity, importantly; however, upon decaging with 365 nm light for
5 min, the highest recovered activity was 12% that of the wild-type
enzyme (Figure 34B).{{cite key="ref89" doi="10.1002/cbic.202200721" pmid="36642698" text="Cheung et al., 2023"}} After 10 min of irradiation, the activity of
the enzyme began to decrease, likely due to protein damage from extended
exposure to UV light. Both experiments demonstrate the utility of
caging a histidine residue to control side chain interactions such
as hydrogen bonding and acid/base activity, which are main functions
of histidine in proteins. However, optimization of the ncAA is needed
as such a low decaging yield limits the control over enzyme activity.
To apply this ncAA in mammalian cells, *Renilla* luciferase
(Rluc) was investigated as a proof-of-principle target for photocaging
experiments. When H285 was replaced with **ONBH**, Rluc activity
was decreased to nearly zero and showed roughly a 3-fold increase
in activity when irradiated with 365 nm light.{{cite key="ref89" doi="10.1002/cbic.202200721" pmid="36642698" text="Cheung et al., 2023"}}

While ONB showed limited applicability in the caging
of His, the
NPOM caging group exhibited highly favorable decaging yields of 97%,
presumably due to the CH2O functionality being a better
leaving group.{{cite key="ref398" doi="10.1055/s-2006-942424" text="Lusic et al., 2006"}},{{cite key="ref401" doi="10.1016/j.bmcl.2006.02.034" pmid="16513347" text="Young et al., 2006"}} Surprisingly, synthetase screens
for the genetic encoding of **NPOMH** (Figure 33) have failed. This is likely
due to steric restrictions of the synthetase binding pocket regarding
alterations to an amino acid core.{{cite key="ref402" doi="10.1021/cb200057a" pmid="21545173" text="Takimoto et al., 2011"}} To
circumvent the limitations of synthetase engineering, chemical acylation
was used as an alternative method to incorporate **NPOMH** into proteins *in vivo*.{{cite key="ref108" doi="10.1021/jacs.2c11452" pmid="36669466" text="Brown et al., 2023"}} Chemical acylation was introduced as the first method of *in vitro* ncAA mutagenesis in 1989 and relies on the synthesis
of an amino-acylated tRNA, bypassing the need to develop a selective
orthogonal synthetase.{{cite key="ref403" doi="10.1126/science.2649980" pmid="2649980" text="Noren et al., 1989"}} Chemically acylated
tRNAs have been shown to be functional for cell-free synthesis, in
cells, and in unfertilized frog oocytes.{{cite key="ref108" doi="10.1021/jacs.2c11452" pmid="36669466" text="Brown et al., 2023"}},{{cite key="ref404" doi="10.3389/fbioe.2020.00863" pmid="32793583" text="Wu et al., 2020"}} In 2023, it was demonstrated that chemically acylated tRNAs are
active in zebrafish embryos and enabled the first incorporation of **NPOMH** into proteins *in vivo*.{{cite key="ref108" doi="10.1021/jacs.2c11452" pmid="36669466" text="Brown et al., 2023"}}

Using Rluc-H285**NPOMH**, optical
control of protein function
in zebrafish was demonstrated. Rluc oxidizes its coelenterazine substrate,
leading to photon emission.{{cite key="ref405" doi="10.1110/ps.073355508" pmid="18359861" text="Woo et al., 2008"}} In the Rluc
active site, H285 acts as a general base to assist with oxidative
decarboxylation, and has been shown to be essential for protein function
based on alanine mutation.{{cite key="ref405" doi="10.1110/ps.073355508" pmid="18359861" text="Woo et al., 2008"}},{{cite key="ref406" doi="10.1038/s41929-022-00895-z" text="Schenkmayerova et al., 2023"}} Further, the structure
of the active site suggests that H285 plays a role in a catalytic
triad with D120 and E144 (Figure 35A). Rluc-H285TAG mRNA was coinjected into zebrafish
embryos with PylT**NPOMH**.{{cite key="ref108" doi="10.1021/jacs.2c11452" pmid="36669466" text="Brown et al., 2023"}} Following 1 min of irradiation at 5 h post fertilization
(hpf), Rluc showed a roughly 6-fold increase in activity when compared
to nonirradiated samples (Figure 35B). The increase in Rluc activity following **NPOMH** decaging is roughly double the change in activity following **ONBH** decaging in the same reporter.{{cite key="ref89" doi="10.1002/cbic.202200721" pmid="36642698" text="Cheung et al., 2023"}} Also, as was observed with Rluc-H285**ONBH**, there was
notable background activity of the nonirradiated, caged Rluc-H285**NPOMH** when compared to the control without ncAA, likely due
to incomplete deactivation of Rluc when H285 is caged.{{cite key="ref108" doi="10.1021/jacs.2c11452" pmid="36669466" text="Brown et al., 2023"}}

As a second application
of **NPOMH** for
light control
of protein activity in zebrafish, an active site histidine (H289)
within Cre recombinase was mutated.{{cite key="ref108" doi="10.1021/jacs.2c11452" pmid="36669466" text="Brown et al., 2023"}} H289
in Cre recombinase has been shown to be unable to accommodate bulky
aromatic residues, making it an attractive choice for **NPOMH** introduction to demonstrate the utility of the ncAA to block protein
activity due to steric hindrance imposed on an active site.{{cite key="ref182" doi="10.1093/nar/gkq384" pmid="20462863" text="Gibb et al., 2010"}} When active, Cre recombinase excises the EGFP
and stop codon from a Cre-stoplight reporter, resulting in exclusive
expression of mCherry (discussed in more detail in section 3, Figure 5A). Nonirradiated samples of Cre recombinase-H289**NPOMH** showed high green fluorescence and no red florescence,
as expected.{{cite key="ref108" doi="10.1021/jacs.2c11452" pmid="36669466" text="Brown et al., 2023"}} After irradiation with
405 nm light at 5 hpf, mCherry fluorescence and some retained green
florescence (due to EGFP production prior to irradiation) was observed,
indicating successful off-to-on switching of DNA recombination.

Proteases are an attractive target for histidine caging as many
rely on histidine as a general base, including serine proteases like
hepatitis C virus protease (HCVp).{{cite key="ref407" doi="10.1110/ps.035436.108" pmid="18824507" text="Ekici et al., 2008"}} HCVp
was placed under optical control *in vivo* by replacing
the active site histidine (H57) with **NPOMH** (Figure 35C) in zebrafish
embryos.{{cite key="ref108" doi="10.1021/jacs.2c11452" pmid="36669466" text="Brown et al., 2023"}} HCVp-H57 is involved in a catalytic
triad with D81 and S139, where D81 forms a hydrogen bond with H57,
which in turn deprotonates S139 for nucleophilic attack of the protein
substrate.{{cite key="ref408" doi="10.1080/07391102.2013.800001" pmid="23768174" text="Rimmert et al., 2014"}} To measure the activity of
HCVp-H57**NPOMH**, a fluorescent membrane translocation reporter
bearing an HCVp-specific cut site between the membrane and mCherry
was used.{{cite key="ref108" doi="10.1021/jacs.2c11452" pmid="36669466" text="Brown et al., 2023"}} Active HCVp results in homogeneous
distribution of mCherry florescence in cells. At 24 hpf, expression
of the reporter peaked, and embryos were irradiated with 405 nm light
followed by a 3-h incubation. Embryo brain and eye cells were imaged,
and the cytoplasm-to-membrane (C/M) ratio was determined. As seen
in Figure 35D,E, prior to light exposure there was no HCVp activity,
and after irradiation near complete protein activity was recovered.

The NPOM caging group showed significantly improved decaging for
histidine in contrast to ONB. However, because selections have not
yet yielded a synthetase specific for **NPOMH**, chemical
tRNA synthesis was instead used to encode this ncAA. This represented
the first application of a chemically acylated tRNA for genetic code
expansion in a multicellular model organism, the zebrafish embryo.
Chemically acylated tRNAs, however, are not as easily delivered into
mammalian or bacterial cells.{{cite key="ref409" doi="10.1021/ol101408f" pmid="20687605" text="Duffy et al., 2010"}},{{cite key="ref410" doi="10.1073/pnas.94.20.11025" pmid="9380753" text="England et al., 1997"}} Photocaged histidines
have been used to control protein activity by masking hydrogen bonding
capabilities as well as acid–base chemistry. There are additional
avenues of controlling histidine function that have not been explored,
such as histidine phosphorylation and histidine metal chelation.{{cite key="ref411" doi="10.1016/S0304-3835(02)00499-8" pmid="12536071" text="Steeg et al., 2003"}},{{cite key="ref412" doi="10.1016/j.jinorgbio.2021.111606" pmid="34555600" text="Mathis et al., 2021"}}

## Glutamate/Aspartate

8Aspartic and glutamic
acid are critical residues in many enzymes,
as their negatively charged side chains play key roles in proton transfer
and substrate binding through cation stabilization.{{cite key="ref99" doi="10.1002/anie.202308472" pmid="37587083" text="Yang et al., 2023"}},{{cite key="ref413" doi="10.1110/ps.035436.108" pmid="18824507" text="Ekici et al., 2008"}} Interestingly, the genetic incorporation of photocaged glutamate
and aspartate for optical control of enzyme function was not achieved
until 2023. One approach utilized the *o*-nitrobenzyl
and nitropiperonyl caging groups to synthesize the photocaged glutamates **ONBE** and **NPE**, respectively (Figure 36A).{{cite key="ref99" doi="10.1002/anie.202308472" pmid="37587083" text="Yang et al., 2023"}} In another approach, commercially available 4-methoxy-7-nitroindolinyl
caged glutamate (**MNIE**, Figure 36A), which was adopted from neurochemical
applications of the same light-activated glutamate, was genetically
encoded.{{cite key="ref100" doi="10.31635/ccschem.023.202202471" text="Ling et al., 2023"}} The nitroindoline moiety of **MNIE** is known for its two-photon photolysis mechanism for
improved spatiotemporal activation and is preferred for the caging
of carboxylic acids due to its stability toward hydrolysis.{{cite key="ref26" doi="10.1021/cr300177k" pmid="23256727" text="Klan et al., 2013"}},{{cite key="ref414" doi="10.1021/acs.accounts.0c00292" pmid="32692149" text="Ellis-Davies, 2020"}},{{cite key="ref415" doi="10.1021/acschemneuro.2c00492" pmid="36484374" text="Puppala et al., 2022"}} Two different caging groups
were installed on aspartate, *o*-nitrobenzyl (**ONBD**) and methyl-*o*-nitrobenzyl (**MeONBD**, Figure 36B),{{cite key="ref101" doi="10.1021/jacs.3c03701" pmid="37632461" text="Zhang et al., 2023"}} which might be susceptible to esterases in
the same way as **ONBE** and **NPE**.{{cite key="ref416" doi="10.1021/jacs.7b06597" pmid="28976737" text="Mix et al., 2017"}}

To encode **ONBE** and **NPE**, five active
site
residues of *Mb*PylRS were randomized and subjected
to a double-sieve selection.{{cite key="ref99" doi="10.1002/anie.202308472" pmid="37587083" text="Yang et al., 2023"}} An efficient
synthetase for **ONBE** was identified through this process
(ONBERS, Table 1),
but no hits were identified for **NPE**. Luckily, when ONBERS
was tested with **NPE**, ncAA-dependent expression was observed,
yielding a synthetase with excellent selectivity for **ONBE** or **NPE** over endogenous amino acids. ONBERS selectivity
was validated through mass spectrometric analysis of sfGFP-Y151ncAA
expressed in bacteria and EGFP-Y39ncAA expressed in mammalian cells,
where negligible detection of canonical glutamic acid was observed.

Further, **ONBE** and **NPE** were applied for
the optical control of SpyCatcher binding to SpyTag. The SpyCatcher-SpyTag
system allows for covalent protein conjugation through isopeptide
bond formation between K31 of SpyCatcher and D117 of SpyTag, catalyzed
by E77 of SpyCatcher (see Figure 14A in section 3).{{cite key="ref417" doi="10.3390/ijms20092129" pmid="31052154" text="Hatlem et al., 2019"}} In this version of a photoactivatable
SpyCatcher, the essential glutamate E77 was replaced with **ONBE** or **NPE** (Figure 37A) for complete inhibition of covalent modification.
Irradiation of recombinant caged-SpyCatcher with 365 nm light for
an extended period of 60 min yielded ∼60% active SpyCatcher,
as measured via gel shift assay after treatment with SpyTag. Further,
a membrane-bound mCherry-photoactivatable-SpyCatcher fusion was used
for fluorescent labeling with SpyTag-sfGFP (Figure 37B). In the absence of light, only red fluorescence
was detected at the cell membrane. UV irradiation (30–60 min)
yielded the active SpyCatcher for localization of SpyTag-sfGFP to
the cell surface. Despite unusually long irradiation times, the precise
and light-controlled fusion of two proteins in mammalian cells was
achieved. A photoactivated SpyCatcher was also generated by caging
K31 (see section 3, Figure 14) and in a complementary
approach, the carboxy group could possibly be substituted with a caged
aspartate (see below).

The synthetase encoding **MNIE**, MNIERS
(Table 1), was evolved
using the *Ec*LeuRS/tRNA system.{{cite key="ref100" doi="10.31635/ccschem.023.202202471" text="Ling et al., 2023"}} Four
positions within the LeuRS binding pocket were randomized and subjected
to positive and negative selection rounds using URA3 and HIS3 reporters
in yeast auxotrophs.{{cite key="ref418" doi="10.3389/fbioe.2020.569191" pmid="33042970" text="Tan et al., 2020"}} Incorporation of **MNIE** into EGFP-Y39TAG showed minimal background from incorporation
of endogenous amino acids in bacterial cells expressing the MNIERS/LeuT
pair, and efficient decaging with 5 min of 365 nm irradiation was
observed by mass spectrometry.

**MNIE** was further
applied for the optical control of
enzyme function by incorporation into the catalytic triad (H40-E71-C146)
of human rhinovirus 3C protease (HRV3C protease, Figure 37C). A catalytic triad hydrolyzes or transfers a substrate
and requires 1) a nucleophile (C, S, or T), 2) a general base (H,
K, or S), and 3) a general acid (H, E, or D). In the HRV3C protease
triad, the negative charge of E71 is key for the orientation of H40
in the transition state.{{cite key="ref413" doi="10.1110/ps.035436.108" pmid="18824507" text="Ekici et al., 2008"}},{{cite key="ref419" doi="10.1007/s00018-005-5160-x" pmid="16003488" text="Polgar, 2005"}} Activity of photoactivatable
HRV3C protease was measured through fusion to a self-assembling split-GFP
(Flip-GFP) separated by an HRV3C protease-cleavable linker. In the
absence of light, the steric encumbrance and neutral charge of **MNIE** in the catalytic triad was sufficient to block protease
activity. Irradiation with 365 nm light for 10–30 s converted **MNIE** to glutamate and activated 50% of HRV3C.{{cite key="ref100" doi="10.31635/ccschem.023.202202471" text="Ling et al., 2023"}} This represents another intriguing solution
to the generation of light-activated proteases, in addition to the
use of caged tyrosine, caged cysteine and caged histidine discussed
in sections 4, 5, and 7, respectively.

Two photocaged aspartates have been genetically encoded for optical
control of protein function, **ONBD** and **MeONBD** (Figure 36B). The
additional methyl group of **MeONBD** improved quantum yield,{{cite key="ref26" doi="10.1021/cr300177k" pmid="23256727" text="Klan et al., 2013"}} thus improving decaging efficiency, with complete
photolysis occurring after only 1 min of UV irradiation, instead of
5 min for **ONBD**.

For genetic incorporation of **ONBD** and **MeONBD**, computational analysis of **ONBD** binding by *Mb*PylRS determined four residues
to be involved in **ONBD** recognition. A synthetase known
for encoding aspartic
acid benzyl ester (BnDRS) was then randomized at those four positions
to create a library of enzymes that were passed through positive selections
with **ONBD** and **MeONBD**. The resultant synthetase,
ONBDRS (Table 1), was
highly selective for both **ONBD** and **MeONBD** over endogenous amino acids when coexpressed with TAG-containing
fluorescent reporters in both bacterial and mammalian cells.{{cite key="ref101" doi="10.1021/jacs.3c03701" pmid="37632461" text="Zhang et al., 2023"}}

Light-activated aspartate was then used
to engineer optical control
of cell signaling. Two enzymes of the Ras/MAPK pathway (Figure 38A), the kinase
BRAF (Figure 38B)
and the GTPase KRAS (Figure 38D), have key aspartate residues
in their highly conserved, activity-regulating DFG and DTAG motifs,
respectively. In both cases, aspartate coordinates magnesium, which
is essential for respective GTP and ATP binding and the regulation
of enzyme activity.{{cite key="ref420" doi="10.1021/cb500696t" pmid="25420233" text="Ung et al., 2015"}},{{cite key="ref421" doi="10.1021/bi00233a001" pmid="2029511" text="Valencia et al., 1991"}} Through caging of these aspartates,
downstream target phosphorylation was controlled with excellent temporal
resolution, as MEK, ERK (Figure 38C), and 90RSK phosphorylation were absent until irradiation.

Further comparison of wild-type
versus oncogenic
mutants of BRAF
and KRAS was enabled through acute optical activation. Oncogenic BRAF-V600E
resulted in increased levels of pERK relative to wild-type (Figure 38C), matching previous
reports.{{cite key="ref422" doi="10.1007/82_2011_162" pmid="21818706" text="Pratilas et al., 2010"}} In the side-by-side comparison
of multiple oncogenic mutants (G12C, G12V, G12D, and G13D) of KRAS-D57**MeONBD**, each showed faster phosphorylation cascades than that
of wild-type KRAS-D57**MeONBD**. Additionally, the G13D mutant,
which is less frequent than the G12 mutants in cancer patients, showed
the highest level of downstream phosphorylation in this study.{{cite key="ref423" doi="10.1038/s41575-019-0245-4" pmid="32005945" text="Buscail et al., 2020"}} Modulating enzyme activity by optically controlling
magnesium binding may be broadly applicable to other metal binding
aspartates. Another GTPase, NRAS, has also been optically controlled
in mammalian cells and zebrafish embryos through caging of K16 with **ACK** (section 3, Figure 9C–D).{{cite key="ref70" doi="10.1021/acschembio.3c00028" pmid="37272594" text="Brown et al., 2023"}}

In addition to upstream regulation of
the Ras/MAPK pathway, photocaged
aspartate was utilized for its structural and electronic similarities
to phosphorylated serine/threonine after decaging (Figure 39B),{{cite key="ref424" doi="10.1016/j.cbpa.2015.07.001" pmid="26196731" text="Chen et al., 2015"}} with the goal of further
elucidating the dual phosphorylation mechanism of MEK. Native signal
transduction from RAF yields phosphorylation at S218 and S222 of MEK1
(Figure 39A). The
double aspartate mutation (S218D and S222D) mimics MEK1 phosphorylation
and produces a constitutively active MEK1.{{cite key="ref425" doi="10.1073/pnas.91.19.8960" pmid="8090753" text="Huang et al., 1994"}} Through incorporation of the caged aspartates **ONBD** or **MeONBD** at either or both S218 and S222, time-resolved control
of “phosphorylation” at each position was possible,
enabling comparison of its effect on MEK1 activity (Figure 39C). Decaging of MEK1-S218**ONBD** yielded substantial ERK phosphorylation, while decaging
of MEK1-S222**ONBD** yielded negligible activity comparable
to both the wild-type and double alanine (S218A/S222A) negative control
mutants (Figure 39D). In combination with the known requirement of dual phosphorylation
for MEK1 activation,{{cite key="ref426" doi="10.1002/j.1460-2075.1994.tb06361.x" pmid="8131746" text="Zheng et al., 1994"}} these results suggest
that phosphorylation at S218 may induce phosphorylation at S222.

At the time of this review, optical control of
protein function
using photocaged glutamate and aspartate was just recently reported.
As additional caging groups are explored for these two amino acids,
the decaging efficiencies may be improved for fast activation in increasingly
complex environments. With the prevalence of glutamate and aspartate
in catalytic triads and their roles in cation coordination, protein
solubility, and stabilizing functions like salt bridges and hydrogen
bonding, these photocaged ncAAs are expected to be important tools
for the future study of a wide range of protein functions with spatial
and temporal precision.

## Phenylalanine

9Most
optically controlled
ncAAs contain a photolabile caging group
which exclusively allows for a one-directional light response, typically
as an irreversible on-switch upon decaging. While photodecaging is
broadly applicable to optically control protein function, the reversible
control provided via photoswitchable ncAAs offers multiple advantages.
Similar to the reversible nature provided by optogenetics,{{cite key="ref427" doi="10.1038/nmeth.f.326" pmid="21191370" text="Toettcher et al., 2011"}} photoswitchable ncAAs benefit from 1) improved
spatial control as activated proteins revert back to their inactive
dark state when diffusing away from the light beam, 2) pulsed enzymatic
function triggering systems in a nonsustained, transient fashion,
and 3) mimicry of native biological processes, which are often reversible.
The chemistry of photoswitchable ncAAs also benefits from not producing
byproducts upon irradiation and shows greater tunability for activating
wavelengths.{{cite key="ref428" doi="10.1002/9783527827626.ch36" text="Thorn-Seshold, 2022"}} In order to provide reversible
off-to-on and on-to-off switching of protein function, azobenzene-containing
amino acids, or azo-ncAAs, such as azobenzene phenylalanine (**AzoF**, Figure 40A) have been developed and genetically encoded.{{cite key="ref90" doi="10.1021/ja055467u" pmid="16402807" text="Bose et al., 2006"}}

Azobenzenes undergo characteristic switching between *cis* and *trans* isomers (Figure 40A), which each have distinct
geometries
and dipole moments.{{cite key="ref429" doi="10.1021/cr300179f" pmid="23614556" text="Szymanski et al., 2013"}} Azobenzenes have
two absorbance maxima, with a strong band representing the π–π*
transition and a red-shifted band representing the n-π* transition.{{cite key="ref429" doi="10.1021/cr300179f" pmid="23614556" text="Szymanski et al., 2013"}} Irradiation with the wavelength corresponding
to the π–π* transition induces rotation about the
N = N bond to form the *cis*-isomer, while either irradiation
with the longer wavelength corresponding to the n-π* transition
or thermal relaxation yields reversion back to the *trans*-isomer.{{cite key="ref429" doi="10.1021/cr300179f" pmid="23614556" text="Szymanski et al., 2013"}},{{cite key="ref430" doi="10.1021/jp108341a" pmid="21210694" text="Revilla-Lopez et al., 2011"}} Sufficient irradiation leads
to the establishment of a photostationary state (PSS). Ideally, the
PSS of an azo-ncAA would reach 100% of the specified isomer with irradiation
at nondamaging, tissue-permeable wavelengths.{{cite key="ref429" doi="10.1021/cr300179f" pmid="23614556" text="Szymanski et al., 2013"}},{{cite key="ref431" doi="10.1021/acs.accounts.5b00270" pmid="26415024" text="Dong et al., 2015"}} The thermal stability of the higher energy isomer is important,
and different stabilities can be desired depending on the goal of
an experiment. For applications in which the high energy isomer must
persist but has a short thermal half-life, for example, prolonged
irradiation would be necessary. Additionally, azobenzenes have been
extensively applied in photopharmacology, providing optical control
of drug activity.{{cite key="ref3" doi="10.1021/ja413063e" pmid="24456115" text="Velema et al., 2014"}},{{cite key="ref10" doi="10.1021/acs.chemrev.8b00037" pmid="29985590" text="Hull et al., 2018"}},{{cite key="ref11" doi="10.1021/acs.accounts.5b00129" pmid="26103428" text="Broichhagen et al., 2015"}} Through direct incorporation of the azobenzene functionality onto
proteins via genetic code expansion, reversible optical control of
protein function has been studied.

Depending on the intended
effect of irradiation on protein activity,
namely photoactivation or photodeactivation, the photochemical properties
of azo-ncAAs are necessary to consider. When utilizing photoswitchable
ncAAs for photodeactivation, the biologically inactive isomer should
be achievable in high yields to avoid background activity. Conversely,
near complete photoswitching is less important in photoactivation
applications if the lower energy (dark state) isomer is biologically
inactive.{{cite key="ref428" doi="10.1002/9783527827626.ch36" text="Thorn-Seshold, 2022"}} The original **AzoF** achieved switching to 78% *cis* after 365 nm irradiation,
meaning any protein-based optical OFF-switch with AzoF would be limited
to that PSS.{{cite key="ref90" doi="10.1021/ja055467u" pmid="16402807" text="Bose et al., 2006"}},{{cite key="ref432" doi="10.1016/j.bmcl.2014.12.035" pmid="25563892" text="Padilla et al., 2015"}} To improve the photophysical
properties, including both PSS and thermal stability, of azobenzene
chromophores and azo-ncAAs, *ortho* substituents such
as fluorine, chlorine, or other electron withdrawing groups can be
added. To red-shift the n-π* absorption of the original **AzoF** scaffold and increase the half-life of the *cis*-isomer, *ortho*-fluorination was employed (**F****2****AzoF**, **F****4****AzoF**, Figure 40B).{{cite key="ref92" doi="10.1021/acs.orglett.5b03268" pmid="26650435" text="John et al., 2015"}},{{cite key="ref431" doi="10.1021/acs.accounts.5b00270" pmid="26415024" text="Dong et al., 2015"}} Fluorine substituents further
benefit from their small size, making them amenable to synthetase
evolution.{{cite key="ref91" doi="10.1002/cbic.201800226" pmid="30277634" text="Luo et al., 2018"}}

To selectively encode **AzoF**, six residues in the tyrosine
binding site of *Mj*TyrRS were randomized and the resulting
library was subjected to three positive and two negative rounds of
selection.{{cite key="ref90" doi="10.1021/ja055467u" pmid="16402807" text="Bose et al., 2006"}} The resultant synthetase,
termed AzoFRS (Table 1), has been used to encode **AzoF** into a catabolite activator
protein{{cite key="ref90" doi="10.1021/ja055467u" pmid="16402807" text="Bose et al., 2006"}} and sfGFP,{{cite key="ref432" doi="10.1016/j.bmcl.2014.12.035" pmid="25563892" text="Padilla et al., 2015"}} both expressed in *E. coli*. Concurrent
with the design of newer **AzoF** analogues, additional synthetases
were also identified for these ncAAs, the engineering of which is
discussed below.

As discussed in previous sections, optical
control of enzyme function
is most commonly achieved through installation of caging groups at
active site residues. Interestingly, only a few enzymes have been
optically controlled through genetic incorporation of photoresponsive
amino acids at allosteric positions (Figure 41A).{{cite key="ref433" doi="10.1016/j.chembiol.2019.11.001" pmid="31756329" text="Courtney et al., 2019"}} As allosteric
enzyme regulation is prevalent in biology, minimally invasive tools
for probing enzyme allostery are important. In addition to the optical
control of allostery demonstrated by caging tyrosine in tryptophan
synthetase (see section 4), photocontrolled enzyme allostery was also achieved with azo-ncAA
encoding in mammalian cells.

Reversible regulation
of the chemiluminescence
of firefly luciferase
(Fluc) was accomplished via the introduction of **AzoF**, **F****2****AzoF**, and **F****4****AzoF** (Figure 41B) in mammalian cells.{{cite key="ref91" doi="10.1002/cbic.201800226" pmid="30277634" text="Luo et al., 2018"}} A mammalian optimized synthetase selective for these azo-ncAA
analogues, AzoFRS2 (Table 1,) was identified by screening a library of *Mb*PylRS mutants with random mutations at L270, Y271, L274, N311, C313,
and Y349 with a fluorescent reporter.{{cite key="ref91" doi="10.1002/cbic.201800226" pmid="30277634" text="Luo et al., 2018"}} Reversible allosteric control of Fluc seeks to destabilize the protein
when the ncAA is in one configuration such that the necessary protein
conformational changes for the bioluminescence reaction are inhibited.
Photoswitching then allows the protein to regain activity. Experimental
and computational validation demonstrated decreased favorability for
the d-luciferyl-AMP substrate when Fluc-W417**AzoF** was in its *cis* configuration and improved bioluminescence
when in its *trans* configuration. Further, as observed
with azobenzene chromophores,{{cite key="ref434" doi="10.1021/ja310323y" pmid="23236950" text="Bleger et al., 2012"}},{{cite key="ref435" doi="10.1021/jacs.6b00484" pmid="26972671" text="Stricker et al., 2016"}} the introduction of
two or four *ortho*-fluorines to the azo-ncAA provided
a red-shift of the wavelength necessary for *trans*-to-*cis* isomerization and improved its overall PSS
and thermostability (Figure 40B).

The third application of optically controlled allostery
utilized
the bienzyme complex of imidazole glycerol phosphate synthase (ImGPS).{{cite key="ref154" doi="10.1016/j.chembiol.2019.08.006" pmid="31495713" text="Kneuttinger et al., 2019"}} In a bacterial system, both photocleavable
(see section 4) and
photoswitchable ncAAs were encoded into HisF, the cyclase subunit
of ImGPS which allosterically activates the glutaminase HisH. Three
HisF regions, namely loop 1, the ammonia channel, and the hinge region,
were selected for ncAA incorporation based on their known roles in
HisF allostery and distance from the HisH active site. Following characterization
of HisF-**AzoF** mutants for stability, structure, and function,
light regulation of enzymatic function was explored. When **AzoF** was in its *trans* configuration, the HisF-**AzoF** enzyme complex was active. Irradiation and subsequent
isomerization of **AzoF** to its *cis* geometry
prevented HisF from recognizing its substrate, thus blocking enzymatic
function. Finally, irradiation with visible light reverted **AzoF** back to the *trans* state for reversible control
of the enzyme function with light (Figure 41C). Further analysis
of HisF-**AzoF** with molecular dynamic studies revealed
the importance of HisH residue H178 for glutaminase activity, challenging
a previously accepted mechanism of action.

While both approaches
relied on crystal structures for computational
predictions of allosteric control, thus limiting the scope of available
targets, two applications of genetically encoded azo-ncAAs have provided
reversible optical control of enzyme allostery for different systems.

Another application of photoswitchable ncAAs was toward optical
control of translation using two unique analogues of **AzoF**, arylazopyrazole phenylalanine (**AAPF**) and dibenzo[*c,g*][1,2]diazocine alanine (**DBDAA**). The first
instance of a photoswitchable ncAA bearing an azo-heterocycle functionality
(**AAPF**), specifically arylazopyrazole (Figure 40D), demonstrated an improved
PSS and longer thermal stability (91% *cis* at 365
nm, 96% *trans* at 530 nm, *t*1/2 ∼ 36 h) compared to **AzoF** (78% *cis* at 365 nm, 76% *trans* at 450 nm, *t*1/2 ∼ 13 h).{{cite key="ref435" doi="10.1021/jacs.6b00484" pmid="26972671" text="Stricker et al., 2016"}},{{cite key="ref436" doi="10.1021/jacs.6b11626" pmid="28009517" text="Calbo et al., 2017"}} Through screening
of previously utilized tRNA synthetases, **AAPF** was found
to be encoded by AzoFRS2{{cite key="ref91" doi="10.1002/cbic.201800226" pmid="30277634" text="Luo et al., 2018"}} (Table 1) with only minor background
incorporation of canonical amino acids. Interestingly, in an attempt
to encode *cis*-**AAPF**, selectivity for *trans*-**AAPF** was observed.{{cite key="ref97" doi="10.1021/acsomega.3c03512" pmid="37521667" text="Janosko et al., 2023"}} As supported by computational analysis of AzoFRS2 binding
energies to *cis* versus *trans*-**AAPF** (Figure 42A), the experimental bacterial expression of sfGFP-Y151**AAPF** was not possible when cells were persistently irradiated with 365
nm light, as *cis*-**AAPF** was maintained
and the isomer was not a substrate for the synthetase. However, isomerization
from *cis* back to *trans*-**AAPF** yielded sfGFP production (Figure 42B). While this provided a unique approach for the optical
control of translation, the poor stability of *cis*-**AAPF** in media containing glutathione (known to reduce
azobenzenes and force *cis* to *trans* isomerization{{cite key="ref437" doi="10.1002/cbic.200600495" pmid="17361978" text="Boulegue et al., 2007"}}) limits its applicability
for the optical control of translation in live cells.

Another azo-ncAA approach
for the optical control
of translation
utilized dibenzodiazocine (**DBDAA**, Figure 40B), an eight-membered cyclic chromophore
with a rigid structure such that the ground state is the *cis* isomer.{{cite key="ref94" doi="10.1039/D2CC06738B" pmid="36629150" text="Zheng et al., 2023"}} To selectively encode *cis*-**DBDAA**, a semi-rationally designed pool
of synthetases was subjected to three rounds of selection, identifying *cis-*DBDAARS (Table 1).{{cite key="ref94" doi="10.1039/D2CC06738B" pmid="36629150" text="Zheng et al., 2023"}} Notably, irradiation of *cis*-**DBDAA** with 405 nm light produced *trans*-**DBDAA** and decreased expressed protein
yields by 48%. Synthetase screening for *trans*-**DBDAA** identified a unique *Mm*PylRS mutant, *trans-*DBDAARS, with improved specificity for the *trans* isomer. Molecular modeling depicted a planarized binding
cavity in *trans-*DBDAARS, which better fit the crown
structure of *trans*-**DBDAA** (Figure 42C); however, some synthetase leakiness was observed, as protein
was expressed in both no ncAA and *cis*-**DBDAA** conditions. The encoding of *trans*-**DBDAA** was further confirmed by the photoclick labeling with sydnone-Cy3
for validation via in-gel fluorescence. Through evolution of two distinct
synthetases specific to either the *cis* or *trans* isomers of **DBDAA**, optical control of
genetic code expansion was achieved.{{cite key="ref94" doi="10.1039/D2CC06738B" pmid="36629150" text="Zheng et al., 2023"}}

Similar to the ground-state *cis* isomer in the
case of **DBDAA**, a dibenzothiadiazepine chromophore was
employed in the photoswitchable **DBDTA** (Figure 40B).{{cite key="ref93" doi="10.1039/D1SC05710C" pmid="35432856" text="Xiong et al., 2022"}} The dibenzothiadiazepine of **DBDTA** acts as a dipolarophile
for cycloaddition with nitrile imines formed from the photolysis of
diarylsydnone (DASyd) for photoclick labeling of proteins containing **DBDTA**. Further, isomerization of **DBDTA** to its *trans* isomer increases its ring strain and accelerates *in situ* labeling. To encode **DBDTA**, DBTDARS
(Table 1) was evolved
from a library of *Mm*PylRS mutants rationally designed
from the synthetase for *p*-benzoyl-phenylalanine.
Bacterial expression of sfGFP bearing **DBTDA** at three
sites (K3, N149, and Q204) allowed for subsequent photoclick chemistry
between **DBTDA** and the DASyd-Cy3 for in-gel and live cell
fluorescent labeling.

In addition to optical control of enzyme
allostery and translation,
photoswitchable ncAAs have also been genetically encoded for applications
in light-responsive materials.{{cite key="ref438" doi="10.1002/adfm.202011276" text="Israeli et al., 2021"}} Elastin-like
proteins (ELPs) are a class of protein-based biomaterials bearing
a repeating VPGXG motif, which can be functionalized at X with a desired
natural or noncanonical amino acid.{{cite key="ref439" doi="10.1002/bip.21327" pmid="20091871" text="MacEwan et al., 2010"}} ELPs
undergo a reversible, soluble-to-insoluble phase transition at their
lower critical transition temperature (Tt), which is dependent on
ELP composition and hydrophobicity.{{cite key="ref439" doi="10.1002/bip.21327" pmid="20091871" text="MacEwan et al., 2010"}}−{{cite key="ref441" doi="10.1021/mz400227y" pmid="35581788" text="Seuring et al., 2013"}} The distinct dipole
moments and geometries of *cis* and *trans* azo-ncAAs presented a unique approach for optical control of ELP
turbidity.{{cite key="ref98" doi="10.1021/acssynbio.3c00146" pmid="37714526" text="Strugach et al., 2023"}},{{cite key="ref438" doi="10.1002/adfm.202011276" text="Israeli et al., 2021"}} Additionally, the repeating
nature of ELPs presents the opportunity for multiple instances of
ncAA placement and thus an amplified response to optical switching;
however, it also requires a system for efficient multisite genetic
code expansion, which is nontrivial.{{cite key="ref40" doi="10.1038/s41576-020-00307-7" pmid="33318706" text="de
la Torre et al., 2021"}},{{cite key="ref55" doi="10.1038/nbt.3372" pmid="26571098" text="Amiram et al., 2015"}},{{cite key="ref442" doi="10.1016/j.addr.2022.114460" pmid="36030987" text="Gueta et al., 2022"}} The efficient encoding of 3–30 instances of
a ncAA per protein was made possible through genome-wide recoding
of an *E. coli* strain to remove all native UAG codons
and the associated release factor, RF-1.{{cite key="ref55" doi="10.1038/nbt.3372" pmid="26571098" text="Amiram et al., 2015"}}

To characterize the effect of multiple hydrophobic azo-ncAAs
on
the Tt of ELPs, a hydrophilic ELP bearing alternating glycine and
alanine residues at the X position was selected. Four ELP variants,
each with 60 pentapeptides, were designed with either 0, 2, 6, or
10 TAG codons and expressed with either **AzoF**, **F****3****AzoF**, **F****4****AzoF**, or **AAPF** (Figure 40**A, B, and
D**).{{cite key="ref98" doi="10.1021/acssynbio.3c00146" pmid="37714526" text="Strugach et al., 2023"}},{{cite key="ref438" doi="10.1002/adfm.202011276" text="Israeli et al., 2021"}} The effect of isomerization
on ELP turbidity profiles was then determined (Figure 43A). Switching to the more hydrophilic *cis* isomer (365 nm) led to a higher Tt than that of ELPs
bearing the more hydrophobic *trans* isomer (405 nm),
with 10 instances of AAPF demonstrating the largest Δ*T*t when applied to a glycine-modified ELP (Figure 43B).{{cite key="ref98" doi="10.1021/acssynbio.3c00146" pmid="37714526" text="Strugach et al., 2023"}} The increased presence of multiple ncAAs correlated to a larger
shift in Δ*T*t, demonstrating the amplified effect
of photoisomerization on the solubility of the ELP. Optical control
of ELPs provides a promising springboard for the development of novel,
tunable, and customizable light-responsive biomaterials.

Azo-ncAAs were further modified
to include reactive
handles for
stapling to cysteine such that a covalent, photoswitchable bridge
is formed in the protein of interest for an amplified effect on conformational
changes after irradiation (Figure 40C).{{cite key="ref95" doi="10.1002/anie.201400001" pmid="24615769" text="Hoppmann et al., 2014"}},{{cite key="ref96" doi="10.1021/jacs.5b06234" pmid="26301538" text="Hoppmann et al., 2015"}} Cross-linking azobenzenes have
been used extensively for the optical control of synthetic peptides,
providing noninvasive structure manipulation for studies of function.{{cite key="ref443" doi="10.1021/ar040091v" pmid="15966715" text="Woolley, 2005"}}−{{cite key="ref445" doi="10.1038/s41570-021-00338-6" pmid="37117294" text="Bozovic et al., 2022"}} Symmetric, bifunctional cross-linkers require strategically placed
cysteines for nucleophilic attack onto the ligand, such that isomerization
of the azo-bridge induces a large change in helical content, dependent
on the positioning of the two cysteines.{{cite key="ref446" doi="10.1039/D2OB01656G" pmid="36300379" text="Yasuike et al., 2022"}}−{{cite key="ref448" doi="10.1002/bip.22877" pmid="27178225" text="Fairlie et al., 2016"}} The applicability of bifunctional cross-linkers can be limited by
poor water solubility and diminished impact on protein conformation.{{cite key="ref448" doi="10.1002/bip.22877" pmid="27178225" text="Fairlie et al., 2016"}} Additionally, bifunctional azobenzenes cannot
staple peptides in cells due to the high and promiscuous reactivity
of their electrophilic groups,{{cite key="ref449" doi="10.1002/anie.201303324" pmid="23775788" text="Nevola et al., 2013"}},{{cite key="ref450" doi="10.1002/anie.201000909" pmid="20419720" text="Zhang et al., 2010"}} an issue that has
been elegantly addressed through genetic encoding of thiol-reactive
azo-ncAAs (Figure 44A). This enables the use of a less reactive electrophile due to the
proximity of the cross-linking cysteine and minimizes the flexibility
of the staple, as fewer rotational bonds are present, thus magnifying
the effect of isomerization and expanding photoswitchable control
into live cell systems. To date, four cross-linking azo-ncAAs, also
called photoswitchable click amino acids or PSCaas, have been reported: **PSCaa** containing a reactive vinyl, the ketone **Keto-PSCaa**, the benzyl chloride **Cl-PSCaa**, and the pentafluorobenzene **F-PSCaa** (Figure 40C). This approach has been utilized to demonstrate optical
control of protein folding in live cells.{{cite key="ref95" doi="10.1002/anie.201400001" pmid="24615769" text="Hoppmann et al., 2014"}},{{cite key="ref96" doi="10.1021/jacs.5b06234" pmid="26301538" text="Hoppmann et al., 2015"}}

As the added reactive handles necessary for cysteine
reactivity
elongated the structure of each ncAA, new synthetases needed to be
evolved. Using the *o*-methyl-tyrosine synthetase from *M. mazei* as a guide, residues that interacted with **PSCaa** were computationally determined and semi-rationally
randomized to build a library with 4 × 107 mutants.
The library was passed through negative and positive rounds of selection
to yield PSCaaRS, which encoded **PSCaa**, **Cl-PSCaa**, and **F-PSCaa**, and Keto-PSCaaRS, which encoded **Keto-PSCaa** (Table 1).{{cite key="ref95" doi="10.1002/anie.201400001" pmid="24615769" text="Hoppmann et al., 2014"}} The fidelity and specificity
of these synthetases was confirmed via bacterial expression of myoglobin
and mammalian expression of GFP. Further, **PSCaa** encoded
with PSCaaRS was investigated as a photoswitchable ncAA in the NMDA
receptor in mammalian cells, but it was not used for stapling with
cysteine.{{cite key="ref375" doi="10.7554/eLife.25808" pmid="28534738" text="Klippenstein et al., 2017"}} A conserved proline residue
(P532) in the agonist-binding domain of GluN1 was mutated to **PSCaa** to control receptor activity at the interface with GluN2.{{cite key="ref375" doi="10.7554/eLife.25808" pmid="28534738" text="Klippenstein et al., 2017"}}

As PSCaaRS was also functional for **Cl-PSCaa**, the chlorinated
ncAA was genetically incorporated into the α helix of calmodulin
(CaM), a small protein with a well-characterized helical structure
that expresses well in *E. coli*.{{cite key="ref95" doi="10.1002/anie.201400001" pmid="24615769" text="Hoppmann et al., 2014"}} CaM was further modified with a cysteine at the i+7 position,
allowing *in situ* azo-bridge formation by **Cl-PSCaa** (Figure 44B), which
was quantitative as measured by mass spectrometry. While the PSS and
thermal stability values of **PSCaa**, **Keto-PSCaa**, and **Cl-PSCaa** ncAAs alone were not reported, the absorbance
of CaM stapled with **Cl-PSCaa** indicated efficient isomerization
from the *trans* to the *cis* isomer
upon irradiation with 365 nm light. However, no stapling was reported
for **Keto-PSCaa**, nor was reverse isomerization from *cis* to *trans* of proteins stapled with **PSCaa** or **Cl-PSCaa**.

Further evolution of
the photoswitchable and cross-linking azobenzene-ncAA
provided additional insight on the applicability of reversible control
of protein structure. The second generation **PSCaa** was
a pentafluoro analogue of **AzoF**, **F-PSCaa** (Figure 40C), which undergoes
nucleophilic aromatic substitution with cysteine.{{cite key="ref96" doi="10.1021/jacs.5b06234" pmid="26301538" text="Hoppmann et al., 2015"}} Reversible switching was demonstrated for **F-PSCaa** stapled CaM using successive irradiations with 540 and 470 nm light
(Figure 44C). Additionally, the fewer number of rotational, single
bonds in **F-PSCaa** produced a more rigid staple, which
might be beneficial in the optical control of protein secondary structure.

Although not through direct incorporation of a photoswitchable
ncAA, genetic code expansion and azobenzenes have been combined to
achieve reversible optical control over kinase activity.{{cite key="ref15" doi="10.1038/nchem.2253" pmid="26100803" text="Tsai et al., 2015"}} A bioorthogonal ncAA, a class of ncAAs which
have been reviewed elsewhere,{{cite key="ref451" doi="10.1021/acs.bioconjchem.1c00461" pmid="34846126" text="Bird et al., 2021"}}−{{cite key="ref453" doi="10.1038/s43586-021-00028-z" pmid="34585143" text="Scinto et al., 2021"}} was encoded into the kinase
MEK1/2 for site-specific bioconjugation to a ligand that was linked
to an inhibitor for MEK1/2 via an azobenzene derivative. Through irradiation
of the photoswitchable inhibitor bound MEK, the activity of the protein
was reversibly controlled, as demonstrated by a decrease in downstream
phosphorylation. The bioorthogonal addition of a photoswitchable moiety
to a protein of interest provides an interesting avenue for further
exploration, as this strategic design can be used to develop either
cis-ON or cis-OFF applications for a wide array of protein targets.
Importantly, as enzyme specificity is conveyed through the bioconjugation
reaction, promiscuous enzyme inhibitors can be used for this purpose.

Because of the differences in shape, size, and dipole moment of *cis* versus *trans* azobenzenes, the strategic
placement of the photoswitchable chromophore into proteins has been
used to directly impact protein folding through allosteric means.
Photoswitchable ncAAs have also been used to optically control translation,
utilizing the structural variation of *cis* and *trans* configurations of azo-ncAAs for differential synthetase
recognition. Further, enhanced structure manipulation was achieved
through isomerization of azo-bridges formed via ncAA-cysteine staples,
amplifying the structural changes achieved through *cis/trans* isomerization. As photoswitchable ncAAs continue to evolve, there
remains ample room for new applications. Azo-ncAAs have not yet been
applied to sterically block active sites when in one configuration,
nor have clickable azo-ncAAs been used to staple proteins *in cellulo*. The ability to genetically encode small biorthogonal
handles for attachment of photoswitchable and photocleavable chromophores
has generally been underexplored, and small conjugation handles might
be particularly useful for this.{{cite key="ref124" doi="10.1021/jacs.7b02145" pmid="28657738" text="Liu et al., 2017"}},{{cite key="ref454" doi="10.3390/ijms20102577" pmid="31130675" text="Syed et al., 2019"}},{{cite key="ref455" doi="10.1002/cbic.201600537" pmid="27862817" text="Exner et al., 2017"}} The reversible control afforded with photoswitchable
ncAAs provides high spatial accuracy and allows for flexible and repeated
protein activation and deactivation to mimic the reversibility of
many biological processes.

## Miscellaneous

10In
addition to the photocaging
of native amino acids and near-natural
amino acids, entirely non-native amino acids have also been photocaged.
These include 2,3-diaminopropionic acid (**DAP**) and citrulline
(**CIT**).

Hydrolytic enzymes, such as proteases or
esterases, containing
active site serine or cysteine residues often utilize ester or thioester
intermediates, respectively. As the half-lives of these intermediates
are short (minutes to hours),{{cite key="ref456" doi="10.1021/ja010726a" pmid="11686705" text="Yang et al., 2001"}} the enzyme
substrates cannot be captured for further analysis. In an effort to
trap these intermediates, active site serine/cysteine residues were
mutated to 2,3-diaminopropionic acid (**DAP**), yielding
an amine side chain that reacts with the substrate of the enzyme to
form an amide bond.{{cite key="ref102" doi="10.1038/s41586-018-0781-z" pmid="30542153" text="Huguenin-Dezot et al., 2019"}} In order to encode **DAP** into proteins via genetic code expansion, a protected
analogue was required to provide a structural handle for synthetase
engineering. A series of five protected **DAP** analogues
was screened, with only one identified to reach sufficient incorporation
concentrations in *E. coli*. The selected ncAA, termed
here as photocaged-**DAP** or **PC-DAP**, was designed
such that photolysis of the 6-nitropiperonal caging group yields a
self-immolative thio-ethoxy intermediate which fragments to yield **DAP** (Figure 45A). An *Mb*PylRS synthetase specific for **PC-DAP** was evolved through five rounds of positive and negative selection
(PC-DAPRS, Table 1)
and proof of specificity was demonstrated by encoding **PC-DAP** into sfGFP in *E. coli.* Decaging of sfGFP-150**PC-DAP** was further confirmed by mass spectrometry.{{cite key="ref102" doi="10.1038/s41586-018-0781-z" pmid="30542153" text="Huguenin-Dezot et al., 2019"}}

The trapping capacity
of **DAP** was first
demonstrated
with the tobacco etch virus (TEV) protease by replacing the catalytically
active cysteine residue with **DAP**, covalently trapping
the substrate due to the inability of the enzyme to then hydrolyze
an amide (in contrast to the natural thioester), thereby enabling
pull-down and mass spectrometry analysis. In a second example, the
function of the thioesterase domain of valinomycin synthetase was
investigated. This enzyme oligomerizes tetradepsipeptides into a dodecadepsipeptide
for cyclization and production of valinomycin, a potassium ionophore
known for its antimicrobial and cytotoxic properties.{{cite key="ref457" doi="10.1021/sb400082j" pmid="24350980" text="Jaitzig et al., 2014"}} As a secondary-metabolite-producing nonribosomal
peptide synthetase, the catalytic cycle of valinomycin synthetase
utilizes many acyl-enzyme intermediates that are too unstable for
classical structure charaterization.{{cite key="ref102" doi="10.1038/s41586-018-0781-z" pmid="30542153" text="Huguenin-Dezot et al., 2019"}} To generate high-resolution structures of valinomycin synthetase
intermediates, specifically in the thioesterase domain, the active
site serine (S2463) was mutated to **DAP** to trap the first
and last acyl-enzyme intermediates in this biosynthetic pathway. Successful
trapping of these intermediates with **DAP** led to structure
elucidation using X-ray diffraction (Figure 45B–C). The structure of the tetradepsipeptide
intermediate closely matched that of the substrate-free thioesterase,
where the “lid” region is highly ordered and does not
interact with the tetradepsipeptide (Figure 45B). Upon elongation to the dodecadepsipeptide,
the lid undergoes a significant conformational change (Figure 45C) such that the dodecadepsipeptide is forced back on itself,
rather than extending out, which likely facilitates the necessary
cyclization step to yield valinomycin. While the photocaging properties
of **PC-DAP** conveying spatial and temporal control are
not used here, this application of **PC-DAP** yielded key
mechanistic insight into a previously illusive biosynthetic pathway.
This approach provides an interesting adaptation of photocaged ncAAs
and will hopefully be used to add temporal control to capturing other
unique targets.

In addition to the several post-translational
modifications mentioned
in this review, citrullination is a noteworthy modification, wherein
arginine is hydrolyzed to a neutral urea to produce citrulline (**CIT**).{{cite key="ref277" doi="10.1021/acs.chemrev.5b00003" pmid="25970731" text="Fuhrmann et al., 2015"}} The deimination of arginine
impacts protein function, protein–protein interactions, and
hydrogen-bonding ability,{{cite key="ref458" doi="10.1155/2019/7592851" pmid="31886309" text="Alghamdi et al., 2019"}} thus greatly
affecting the protein phenotype. Native citrullination is catalyzed
by protein arginine deiminases (PADs), which regulate many cellular
processes.{{cite key="ref459" doi="10.1021/cb500933j" pmid="25621824" text="Slade et al., 2015"}} Aberrant PADs correlate with
several autoimmune diseases and cancers.{{cite key="ref103" doi="10.1038/s41467-020-20279-w" pmid="33398026" text="Mondal et al., 2021"}},{{cite key="ref458" doi="10.1155/2019/7592851" pmid="31886309" text="Alghamdi et al., 2019"}},{{cite key="ref459" doi="10.1021/cb500933j" pmid="25621824" text="Slade et al., 2015"}}

Prior to genetic code
expansion techniques, experimental citrullination
of proteins was achieved through treatment with PADs. While efficient,
this approach inferred global, rather than site-specific citrullination.{{cite key="ref103" doi="10.1038/s41467-020-20279-w" pmid="33398026" text="Mondal et al., 2021"}} With intentions like those employed for encoding **PC-DAP** above and fluoro-tyrosines in section 4, a photocaging approach was used to mask
this near-natural amino acid and to generate a hydrophobic handle
for the synthetase. Thus, an *o*-nitrobenzyl caging
group was installed to yield the photocaged citrulline (**PC–CIT**, Figure 46A).

Genetic encoding of **PC–CIT** was
possible with
an *Ec*LeuRS mutant (PC–CITRS, Table 1) that was identified through
a screen of preexisting synthetase mutants.{{cite key="ref103" doi="10.1038/s41467-020-20279-w" pmid="33398026" text="Mondal et al., 2021"}} Following the robust, selective expression of EGFP-39**PC–CIT** in mammalian cells with PC–CITRS, **PC–CIT** was incorporated into PAD4 to investigate a previously debated effect
of citrullination on PAD4 activity.{{cite key="ref460" doi="10.1021/bi200309e" pmid="21466234" text="Slack et al., 2011"}},{{cite key="ref461" doi="10.1002/art.27439" pmid="20201080" text="Andrade et al., 2010"}} As native
citrullination by PAD4 is calcium dependent, the effect on activity
due to individual citrullination events on PAD4, now possible with
this genetic code expansion approach, could be studied in a calcium-free
environment. Incorporation of **PC–CIT** at R372 and
R374 in PAD4, followed by irradiation and decaging, represented the
first example of site-specific citrullination. The aforementioned
sites were selected for their role in autocitrullination (self-deimination)
and for their location within the active site of PAD4. Site-specific
citrullination of these active site residues resulted in a decrease
in substrate conversion (Figure 46B), likely due to the conformational changes that occurred
upon loss of the positive charge of arginine. This result contrasted
the change in activity that is observed when PAD4 is citrullinated
at multiple sites (generated through calcium treatment to initiate
autocitrulliantion). Autocitrullinated PAD4 maintains activity levels
similar to noncitrullinated PAD4, thus indicating that citrullination
at R372 and R374 may not be the main driving forces of activity.{{cite key="ref103" doi="10.1038/s41467-020-20279-w" pmid="33398026" text="Mondal et al., 2021"}} An additional quantitative proteomics analysis
of autocitrullinated PAD4 validated that R372 and R374 are indeed
autocitrullinated, but other arginines (212/218, 484/488/495, and
650/651) undergo citrullination at a higher rate (Figure 46C).

Though not applied for the standard means of optical
control, the
photocaged analogues of **DAP** and **CIT** were
used as incorporation handles to expand the genetic code with near-natural
amino acids. These applications provided valuable insight into the
mechanism of valinomycin synthetase oligomerization and cyclization{{cite key="ref102" doi="10.1038/s41586-018-0781-z" pmid="30542153" text="Huguenin-Dezot et al., 2019"}} and yielded the first study of site-specific
versus global citrullination of the deiminase PAD4.{{cite key="ref103" doi="10.1038/s41467-020-20279-w" pmid="33398026" text="Mondal et al., 2021"}} With the ability to incorporate small, reactive ncAAs,
the scope of genetic code expansion is greatly widened and will continue
to prove a valuable tool for the investigation of many biological
processes. Future works are also expected to take advantage of the
temporal control provided with these photolabile motifs.

## Conclusions and Future Perspectives

11Optical control of protein
function provides precise, temporal
control of protein activation in response to a noninvasive light stimulus
for investigation independent of other cellular factors. Interactions
between proteins and their regulators and substrates are highly complex
and can lead to a number of possible cellular responses, making the
investigation of the exact roles played by individual proteins a historically
difficult task. Moreover, protein functions and their interactions
are highly dynamic and are often regulated in a temporal and spatial
fashion. A single protein involved in cell signaling, for example,
is a member of a highly complex network whose activity can have implications
on the up- or down-regulation of dozens of other signaling molecules
in numerous other pathways, and this activation and deactivation can
depend on the state of the cell cycle and the localization of the
protein within the cell. Light represents an ideal tool to dissect
these mechanisms, as it can be readily controlled temporally and spatially.
It triggers biological processes with unrivaled speed and provides
tunability based on intensity and wavelength. The ability to selectively
turn on the activity of a given protein without perturbing the cell
in any other way allows for the precise investigation into the effects
of the function of an individual protein on cellular behavior, providing
insights into the natural and disease function of complex cellular
mechanisms.

In this review, we discussed the genetic encoding
and applications
of the different photocaged amino acids used to date to achieve optical
control of protein function, often through rational design. Caging
groups are light-removable protecting groups that are strategically
placed on biologically active molecules, such as proteins, to block
their function until the caging group is removed through exposure
to light. In addition, photoswitchable amino acids have been developed
that provide reversible light-control of protein function. Photolabile
caging groups and photoswitchable motifs have been used to optically
regulate lysine, tyrosine, cysteine, serine, histidine, glutamate,
aspartate, and phenylalanine derivatives. The evolution of orthogonal
tRNA and aminoacyl tRNA synthetases to selectively encode these noncanonical
amino acids has allowed for expansion of the genetic code in bacteria,
mammalian cells, yeast, zebrafish, frogs, mice, and nematodes, and
thus generation of light-activated proteins directly in these biological
systems.

The introduction of caging groups onto the side chains
of critical
amino acid residues can introduce steric blocking and provide control
over varying molecular interactions, including 1) key electrostatic
interactions with neighboring residues within an active site, 2) hydrogen
bonding with an enzyme substrate or cofactor, 3) metal ion coordination,
4) functions such as nucleophilicity, basicity, or acidity, or 5)
protein folding. Because of the wide range of functionalities that
can be controlled via caging groups, many proteins have been placed
under optical control, including those involved in cell signaling
pathways, regulators of gene expression, protein localization sequences,
post-translational modification writers, nanobodies, and more (see Table 2).

The site-specific
placement of photoresponsive amino acids provides
distinct advantages compared to other methods of protein control.
The genetically defined caging group placement afforded by genetic
code expansion allows for rational design of light-triggered proteins,
as key residues can be blocked and their function investigated. Further,
the small size of the caging group relative to larger protein fusions
used in classic optogenetic approaches yields minimal perturbation
of protein folding, thus improving the translation of the observed
effects to native systems. A related advantage is the generation of
the wild-type protein with no scarring or sequence alterations upon
photolytic cleavage of the caging group. An additional layer of photocaged
amino acid tunability is available in the decaging wavelengths for
each synthetic caging group. Some caging groups are most efficiently
activated through irradiation with 365 nm light, which allows handling
of the caged protein under ambient light with no specific precautions.
Many photocaging groups can be cleaved with blue light (405 nm), which
enables use of standard confocal imaging lasers for protein activation
with exquisite spatial resolution. In general, the caging groups used
in noncanonical amino acid mutagenesis are stable to excitation wavelengths
used in the imaging of standard fluorescent reporters, such as EGFP,
mCherry, and DsRed. Further, while beyond the scope of this review,
the design principles for generating light-activated proteins can
be directly utilized in the generation of small molecule-activated
proteins, simply by utilizing amino acids that carry small molecule-cleavable
groups in conjunction with their matching tRNA/tRNA synthetase machinery.{{cite key="ref462" doi="10.1038/nchem.2573" pmid="27768095" text="Luo et al., 2016"}}−{{cite key="ref467" doi="10.1021/acscentsci.6b00024" pmid="27280167" text="Zhang et al., 2016"}}

These benefits render genetic code expansion complementary
to other
optogenetic approaches. However, limitations exist as well. While
a wide range of caged amino acids have been genetically encoded, the
evolution of selective aminoacyl tRNA synthetases for new amino acids
may not always succeed. The resultant expression of ncAA-containing
proteins may also require optimization, depending on sequence, caging
group installation site, and organism. Further, while the photochemistry
of optically activated amino acids is continuously being improved,
the susceptibility of nitro groups to reduction in bacterial cells
can limit their applicability in certain contexts.

While biological
insights have been gained from genetic code expansion
with photocaged amino acids, in particular in cell signaling, the
field has not yet made the transition from methodology development
to hypothesis-driven studies. As genetic code expansion materials
become increasingly accessible, we foresee a plethora of novel applications
expanding our collective knowledge of the dynamics and spatiotemporal
intricacies of protein function. Additionally, we expect computational
design of photocaged proteins and synthetases to play an increasing
role in the future. With the broad range of ncAAs available for genetic
code expansion, the introduction of optical control to any protein
will provide the spatiotemporal control necessary for precise investigation
of protein function and will inevitably lead to substantial discoveries
in biological processes relevant to human physiology and disease.

## Bibliography

- {{cite key="ref1" doi="10.1021/cb500176x" pmid="24819585" text="Baker et al., 2014"}} Baker, Deiters (2014). Optical Control of
Protein Function through Unnatural
Amino Acid Mutagenesis and Other Optogenetic Approaches ACS Chem. Biol.
- {{cite key="ref2" doi="10.1515/hsz-2021-0417" pmid="35355495" text="Kneuttinger et al., 2022"}} Kneuttinger (2022). A Guide
to Designing Photocontrol in Proteins: Methods, Strategies and Applications Biol. Chem.
- {{cite key="ref3" doi="10.1021/ja413063e" pmid="24456115" text="Velema et al., 2014"}} Velema, Szymanski, Feringa (2014). Photopharmacology: Beyond Proof of
Principle J. Am. Chem. Soc.
- {{cite key="ref4" doi="10.1038/ncomms7256" pmid="25708714" text="Kawano et al., 2015"}} Kawano, Suzuki, Furuya et al. (2015). Engineered Pairs of
Distinct Photoswitches for Optogenetic Control of Cellular Proteins Nat. Commun.
- {{cite key="ref5" doi="10.1038/nature08241" pmid="19693014" text="Wu et al., 2009"}} Wu, Frey, Lungu et al. (2009). A Genetically
Encoded Photoactivatable
Rac Controls the Motility of Living Cells Nature
- {{cite key="ref6" doi="10.1038/s41592-019-0592-7" pmid="31611691" text="Yu et al., 2019"}} Yu, Lee, Hong et al. (2019). Optogenetic Activation of Intracellular
Antibodies for Direct Modulation of Endogenous Proteins Nat. Methods
- {{cite key="ref7" doi="10.1002/adbi.202000541" pmid="34028213" text="He et al., 2021"}} He, Tan, Huang et al. (2021). Design of Smart Antibody Mimetics
with Photosensitive Switches Adv. Biol.
- {{cite key="ref8" doi="10.1038/nature09159" pmid="20613723" text="Kravitz et al., 2010"}} Kravitz, Freeze, Parker et al. (2010). Regulation of Parkinsonian
Motor
Behaviours by Optogenetic Control of Basal Ganglia Circuitry Nature
- {{cite key="ref9" doi="10.1038/nature12466" pmid="23877069" text="Konermann et al., 2013"}} Konermann, Brigham, Trevino et al. (2013). Optical Control of
Mammalian Endogenous Transcription and Epigenetic
States Nature
- {{cite key="ref10" doi="10.1021/acs.chemrev.8b00037" pmid="29985590" text="Hull et al., 2018"}} Hull, Morstein, Trauner (2018). In Vivo Photopharmacology Chem. Rev.
- {{cite key="ref11" doi="10.1021/acs.accounts.5b00129" pmid="26103428" text="Broichhagen et al., 2015"}} Broichhagen, Frank, Trauner (2015). A Roadmap
to Success in Photopharmacology Acc. Chem.
Res.
- {{cite key="ref12" doi="10.1016/j.neuron.2019.10.036" pmid="31784287" text="Acosta-Ruiz et al., 2020"}} Acosta-Ruiz, Gutzeit, Skelly et al. (2020). Branched Photoswitchable Tethered
Ligands Enable Ultra-Efficient Optical Control and Detection of G
Protein-Coupled Receptors in Vivo Neuron
- {{cite key="ref13" doi="10.1021/jacs.7b07659" pmid="29166564" text="Donthamsetti et al., 2017"}} Donthamsetti, Winter, Schonberger et al. (2017). Optical Control of
Dopamine Receptors Using a Photoswitchable Tethered Inverse Agonist J. Am. Chem. Soc.
- {{cite key="ref14" doi="10.1021/jacs.8b03942" pmid="29874068" text="Lin et al., 2018"}} Lin, Tsai, Rajappa et al. (2018). Design of a Highly
Bistable Photoswitchable Tethered Ligand for Rapid and Sustained Manipulation
of Neurotransmission J. Am. Chem. Soc.
- {{cite key="ref15" doi="10.1038/nchem.2253" pmid="26100803" text="Tsai et al., 2015"}} Tsai, Essig, James et al. (2015). Selective,
Rapid and Optically Switchable Regulation of Protein Function in Live
Mammalian Cells Nat. Chem.
- {{cite key="ref16" doi="10.3390/cancers13133237" pmid="34209493" text="Dunkel et al., 2021"}} Dunkel, Ilas (2021). Targeted Cancer Therapy
Using Compounds Activated by Light Cancers
(Basel)
- {{cite key="ref17" doi="10.3390/ijms21238961" pmid="33255816" text="Heintze et al., 2020"}} Heintze, Schmidt, Rodat et al. (2020). Photoswitchable Azo-
and Diazocine-Functionalized Derivatives of the VEGFR-2 Inhibitor
Axitinib Int. J. Mol. Sci.
- {{cite key="ref18" doi="10.1016/j.chembiol.2020.11.007" pmid="33275880" text="Gao et al., 2021"}} Gao, Meiring, Kraus et al. (2021). A Robust, GFP-Orthogonal Photoswitchable
Inhibitor
Scaffold Extends Optical Control over the Microtubule Cytoskeleton Cell Chem. Biol.
- {{cite key="ref19" doi="10.1021/jacs.9b12718" pmid="31927988" text="Naro et al., 2020"}} Naro, Darrah, Deiters (2020). Optical Control
of Small Molecule-Induced
Protein Degradation J. Am. Chem. Soc.
- {{cite key="ref20" doi="10.1021/acschembio.8b00520" pmid="30125487" text="Brown et al., 2018"}} Brown, Liu, Deiters (2018). Genetic Code Expansion in Animals ACS Chem. Biol.
- {{cite key="ref21" doi="10.1016/j.cbpa.2018.07.011" pmid="30056281" text="Courtney et al., 2018"}} Courtney, Deiters (2018). Recent Advances in
the Optical Control of Protein Function
through Genetic Code Expansion Curr. Opin Chem.
Biol.
- {{cite key="ref22" doi="10.1016/j.cbpa.2005.10.011" pmid="16260173" text="Xie et al., 2005"}} Xie, Schultz (2005). Adding
Amino Acids to the Genetic Repertoire Curr.
Opin Chem. Biol.
- {{cite key="ref23" doi="10.3389/fbioe.2020.598577" pmid="33195171" text="Chung et al., 2020"}} Chung, Amikura, Soll (2020). Using Genetic Code
Expansion for
Protein Biochemical Studies Front. Bioeng.
Biotechnol.
- {{cite key="ref24" doi="10.1021/jacs.0c11938" pmid="33756076" text="Manandhar et al., 2021"}} Manandhar, Chun, Romesberg (2021). Genetic
Code Expansion: Inception,
Development, Commercialization J. Am. Chem.
Soc.
- {{cite key="ref25" doi="10.1021/acs.biochem.1c00286" pmid="34196546" text="Shandell et al., 2021"}} Shandell, Tan, Cornish (2021). Genetic Code Expansion: A Brief History and Perspective Biochemistry
- {{cite key="ref26" doi="10.1021/cr300177k" pmid="23256727" text="Klan et al., 2013"}} Klan, Solomek, Bochet et al. (2013). Photoremovable
Protecting Groups in Chemistry and Biology: Reaction Mechanisms and
Efficacy Chem. Rev.
- {{cite key="ref27" doi="10.1016/B978-0-12-817840-9.00009-6" text="Choi et al., 2020"}} Choi (2020). Photocleavable
Linkers Photonanotechnology for Therapeutics
and Imaging
- {{cite key="ref28" doi="10.1021/jacsau.2c00654" pmid="36873677" text="Nadendla et al., 2023"}} Nadendla, Simpson, Becher et al. (2023). Strategies
for Conditional Regulation
of Proteins JACS Au
- {{cite key="ref29" doi="10.1002/anie.202300681" pmid="37026576" text="Kobauri et al., 2023"}} Kobauri, Dekker, Szymanski et al. (2023). Rational Design
in Photopharmacology with Molecular Photoswitches Angew. Chem., Int. Ed.
- {{cite key="ref30" doi="10.1002/anie.201700171" pmid="28521066" text="Ankenbruck et al., 2018"}} Ankenbruck, Courtney, Naro et al. (2018). Optochemical Control
of Biological Processes in Cells and Animals Angew. Chem., Int. Ed.
- {{cite key="ref31" doi="10.1016/bs.mie.2022.12.003" pmid="36948704" text="Hiefinger et al., 2023"}} Hiefinger, Mandl, Wieland et al. (2023). Rational Design,
Production and in Vitro Analysis of Photoxenoproteins Methods Enzymol
- {{cite key="ref32" doi="10.1016/j.cbpa.2005.09.002" pmid="16182597" text="Lawrence et al., 2005"}} Lawrence (2005). The Preparation
and in Vivo Applications of Caged Peptides and Proteins Curr. Opin Chem. Biol.
- {{cite key="ref33" doi="10.1016/j.tibs.2004.10.010" pmid="15653323" text="Hahn et al., 2005"}} Hahn, Muir (2005). Manipulating Proteins
with Chemistry: A Cross-Section
of Chemical Biology Trends Biochem. Sci.
- {{cite key="ref34" doi="10.1039/D0CS01434F" pmid="34320043" text="Mangubat-Medina et al., 2021"}} Mangubat-Medina, Ball (2021). Triggering Biological Processes: Methods and Applications
of Photocaged Peptides and Proteins Chem. Soc.
Rev.
- {{cite key="ref35" doi="10.1016/j.copbio.2011.12.027" pmid="22237016" text="Hoesl et al., 2012"}} Hoesl, Budisa (2012). Recent Advances in Genetic Code Engineering in Escherichia
Coli Curr. Opin Biotechnol
- {{cite key="ref36" doi="10.1042/EBC20180042" pmid="31092687" text="Nodling et al., 2019"}} Nodling, Spear, Williams et al. (2019). Using Genetically
Incorporated Unnatural Amino Acids to Control Protein Functions in
Mammalian Cells Essays Biochem
- {{cite key="ref37" doi="10.1007/978-1-4939-7574-7_17" pmid="29405004" text="Kang et al., 2018"}} Kang, Kawaguchi, Wang et al. (2018). Genetically Encoding Unnatural
Amino Acids in Neurons in Vitro and in the Embryonic Mouse Brain for
Optical Control of Neuronal Proteins Noncanonical
Amino Acids: Methods and Protocols
- {{cite key="ref38" doi="10.1146/annurev-biochem-060713-035737" pmid="24555827" text="Chin et al., 2014"}} Chin (2014). Expanding
and Reprogramming the Genetic Code of Cells and Animals Annu. Rev. Biochem.
- {{cite key="ref39" doi="10.1021/acschembio.7b00974" pmid="29345901" text="Young et al., 2018"}} Young, Schultz (2018). Playing with the
Molecules of Life ACS Chem. Biol.
- {{cite key="ref40" doi="10.1038/s41576-020-00307-7" pmid="33318706" text="de et al., 2021"}} de
la Torre, Chin (2021). Reprogramming the Genetic Code Nat. Rev. Genet
- {{cite key="ref41" doi="10.1038/nature24031" pmid="28980641" text="Chin et al., 2017"}} Chin (2017). Expanding
and Reprogramming the Genetic Code Nature
- {{cite key="ref42" doi="10.1002/anie.201301094" pmid="23554007" text="Chatterjee et al., 2013"}} Chatterjee, Xiao, Yang et al. (2013). A Tryptophanyl-tRNA Synthetase/tRNA Pair for Unnatural
Amino Acid Mutagenesis in E. Coli Angew. Chem.,
Int. Ed.
- {{cite key="ref43" doi="10.1093/nar/gkf589" pmid="12409460" text="Sakamoto et al., 2002"}} Sakamoto, Hayashi, Sakamoto et al. (2002). Site-Specific Incorporation of an Unnatural Amino Acid
into Proteins in Mammalian Cells Nucleic Acids
Res.
- {{cite key="ref44" doi="10.1038/nchembio.2007.44" pmid="17965709" text="Lemke et al., 2007"}} Lemke, Summerer, Geierstanger et al. (2007). Control
of Protein Phosphorylation with a Genetically Encoded Photocaged Amino
Acid Nat. Chem. Biol.
- {{cite key="ref45" doi="10.1016/j.bbapap.2014.03.002" pmid="24631543" text="Wan et al., 2014"}} Wan, Tharp, Liu (2014). Pyrrolysyl-Trna
Synthetase: An Ordinary
Enzyme but an Outstanding Genetic Code Expansion Tool Biochim. Biophys. Acta
- {{cite key="ref46" doi="10.1038/nchembio.2474" pmid="29035361" text="Bryson et al., 2017"}} Bryson, Fan, Guo et al. (2017). Continuous
Directed Evolution of Aminoacyl-tRNA Synthetases Nat. Chem. Biol.
- {{cite key="ref47" doi="10.1021/acschembio.2c00639" pmid="36383641" text="Avila-Crump et al., 2022"}} Avila-Crump, Hemshorn, Jones et al. (2022). Generating Efficient
Methanomethylophilus Alvus Pyrrolysyl-tRNA
Synthetases for Structurally Diverse Non-Canonical Amino Acids ACS Chem. Biol.
- {{cite key="ref48" doi="10.1016/bs.mie.2021.03.009" pmid="34120719" text="Galles et al., 2021"}} Galles, Infield, Mehl et al. (2021). Selection and Validation
of Orthogonal tRNA/Synthetase Pairs for the Encoding of Unnatural
Amino Acids across Kingdoms Methods Enzymol
- {{cite key="ref49" doi="10.1016/j.bmcl.2009.04.007" pmid="19398201" text="Melancon et al., 2009"}} Melancon, Schultz (2009). One Plasmid
Selection System for
the Rapid Evolution of Aminoacyl-tRNA Synthetases Bioorg. Med. Chem. Lett.
- {{cite key="ref50" doi="10.1126/science.1060077" pmid="11313494" text="Wang et al., 2001"}} Wang, Brock, Herberich et al. (2001). Expanding the Genetic
Code of Escherichia Coli Science
- {{cite key="ref51" doi="10.1128/jb.00385-22" pmid="36695595" text="Gong et al., 2023"}} Gong, Zhang, Shen et al. (2023). Update of the Pyrrolysyl-tRNA
Synthetase/tRNApyl Pair and Derivatives for Genetic Code Expansion J. Bacteriol.
- {{cite key="ref52" doi="10.1002/cbic.201700039" pmid="28383180" text="Owens et al., 2017"}} Owens, Grasso, Ziegler et al. (2017). Two-Tier Screening
Platform for Directed Evolution of Aminoacyl-tRNA Synthetases with
Enhanced Stop Codon Suppression Efficiency ChemBioChem
- {{cite key="ref53" doi="10.1021/ja040175z" pmid="15521721" text="Wu et al., 2004"}} Wu, Deiters, Cropp et al. (2004). A Genetically
Encoded Photocaged Amino Acid J. Am. Chem.
Soc.
- {{cite key="ref54" doi="10.1016/j.cbpa.2018.07.014" pmid="30059834" text="Vargas-Rodriguez et al., 2018"}} Vargas-Rodriguez, Sevostyanova, Soll et al. (2018). Upgrading Aminoacyl-tRNA
Synthetases for Genetic Code Expansion Curr.
Opin Chem. Biol.
- {{cite key="ref55" doi="10.1038/nbt.3372" pmid="26571098" text="Amiram et al., 2015"}} Amiram, Haimovich, Fan et al. (2015). Evolution
of Translation
Machinery in Recoded Bacteria Enables Multi-Site Incorporation of
Nonstandard Amino Acids Nat. Biotechnol.
- {{cite key="ref56" doi="10.1038/s41586-023-06897-6" pmid="38200312" text="Dunkelmann et al., 2024"}} Dunkelmann, Piedrafita, Dickson et al. (2024). Adding Alpha, Alpha-Disubstituted and Beta-Linked Monomers
to the Genetic Code of an Organism Nature
- {{cite key="ref57" doi="10.1038/s41592-022-01706-w" pmid="36550276" text="Jewel et al., 2023"}} Jewel, Kelemen, Huang et al. (2023). Virus-Assisted Directed Evolution
of Enhanced Suppressor tRNAs in Mammalian Cells Nat. Methods
- {{cite key="ref58" doi="10.1002/anie.202316428" pmid="38279536" text="Jewel et al., 2024"}} Jewel, Kelemen, Huang et al. (2024). Enhanced Directed
Evolution in Mammalian
Cells Yields a Hyperefficient Pyrrolysyl tRNA for Noncanonical Amino
Acid Mutagenesis Angew. Chem., Int. Ed.
- {{cite key="ref59" doi="10.1021/acscentsci.3c01557" pmid="38947215" text="Soni et al., 2024"}} Soni, Prywes, Hall et al. (2024). A Translation-Independent Directed
Evolution Strategy to Engineer Aminoacyl-tRNA Synthetases ACS Cent Sci.
- {{cite key="ref60" doi="10.1016/j.humimm.2021.02.012" pmid="33745759" text="Hu et al., 2021"}} Hu, Chitnis, Monos et al. (2021). Next-Generation Sequencing
Technologies: An Overview Hum. Immunol.
- {{cite key="ref61" doi="10.3390/ijms231810399" pmid="36142308" text="Hosaka et al., 2022"}} Hosaka, Katsura, Ishizuka-Katsura et al. (2022). Crystal Structure of an Archaeal Tyrosyl-tRNA Synthetase
Bound to Photocaged L-Tyrosine and Its Potential Application to Time-Resolved
X-Ray Crystallography Int. J. Mol. Sci.
- {{cite key="ref62" doi="10.3390/ijms20092343" pmid="31083552" text="Baumann et al., 2019"}} Baumann, Hauf, Richter et al. (2019). Computational
Aminoacyl-tRNA Synthetase
Library Design for Photocaged Tyrosine Int.
J. Mol. Sci.
- {{cite key="ref63" doi="10.1021/acssynbio.6b00092" pmid="27482719" text="Zheng et al., 2017"}} Zheng, Lewis, Igo et al. (2017). Virus-Enabled Optimization and Delivery of the Genetic
Machinery for Efficient Unnatural Amino Acid Mutagenesis in Mammalian
Cells and Tissues ACS Synth. Biol.
- {{cite key="ref64" doi="10.1080/19420862.2019.1684749" pmid="31775561" text="Roy et al., 2020"}} Roy, Reier, Garcia et al. (2020). Development of a High
Yielding Expression Platform for the Introduction of Non-Natural Amino
Acids in Protein Sequences mAbs
- {{cite key="ref65" doi="10.1093/procel/pwad051" pmid="37847216" text="Guo et al., 2024"}} Guo, Cao (2024). Applications of
Genetic Code Expansion Technology in
Eukaryotes Protein Cell
- {{cite key="ref66" doi="10.1021/bp060369d" pmid="17269666" text="Liao et al., 2007"}} Liao (2007). Protein and
Cellular Engineering with Unnatural Amino Acids Biotechnol. Prog.
- {{cite key="ref67" doi="10.1002/anie.200900683" pmid="19378306" text="Chen et al., 2009"}} Chen, Groff, Guo et al. (2009). A Facile System for Encoding Unnatural
Amino Acids in Mammalian Cells Angew. Chem.,
Int. Ed.
- {{cite key="ref68" doi="10.1021/ja910688s" pmid="20218600" text="Gautier et al., 2010"}} Gautier, Nguyen, Lusic et al. (2010). Genetically Encoded Photocontrol of Protein Localization
in Mammalian Cells J. Am. Chem. Soc.
- {{cite key="ref69" doi="10.1021/ja5055862" pmid="25341086" text="Luo et al., 2014"}} Luo, Uprety, Naro et al. (2014). Genetically
Encoded Optochemical
Probes for Simultaneous Fluorescence Reporting and Light Activation
of Protein Function with Two-Photon Excitation J. Am. Chem. Soc.
- {{cite key="ref70" doi="10.1021/acschembio.3c00028" pmid="37272594" text="Brown et al., 2023"}} Brown, Wesalo, Samanta et al. (2023). Genetically Encoded
Aminocoumarin
Lysine for Optical Control of Protein-Nucleotide Interactions in Zebrafish
Embryos ACS Chem. Biol.
- {{cite key="ref71" doi="10.1002/cbic.200900690" pmid="20422671" text="Groff et al., 2010"}} Groff, Chen, Peters et al. (2010). A Genetically Encoded
Epsilon-N-Methyl Lysine in Mammalian Cells ChemBioChem
- {{cite key="ref72" doi="10.1039/c002155e" pmid="20711534" text="Wang et al., 2010"}} Wang, Wu, Wang et al. (2010). A Genetically
Encoded Photocaged N epsilon-Methyl-L-Lysine Mol. Biosyst
- {{cite key="ref73" doi="10.1002/anie.200600264" pmid="16548032" text="Deiters et al., 2006"}} Deiters, Groff, Ryu et al. (2006). A Genetically
Encoded Photocaged Tyrosine Angew. Chem., Int.
Ed.
- {{cite key="ref74" doi="10.1021/ja3046958" pmid="22758385" text="Arbely et al., 2012"}} Arbely, Torres-Kolbus, Deiters et al. (2012). Photocontrol of
Tyrosine Phosphorylation in Mammalian Cells Via Genetic Encoding of
Photocaged Tyrosine J. Am. Chem. Soc.
- {{cite key="ref75" doi="10.1002/cbic.201700147" pmid="28608946" text="Luo et al., 2017"}} Luo, Torres-Kolbus, Liu et al. (2017). Genetic Encoding of
Photocaged Tyrosines with Improved Light-Activation Properties for
the Optical Control of Protease Function ChemBioChem.
- {{cite key="ref76" doi="10.1021/jacs.9b01738" pmid="31184146" text="Liu et al., 2019"}} Liu, Li, Aslam et al. (2019). Genetically Encoding Photocaged Quinone Methide to Multitarget Protein
Residues Covalently in Vivo J. Am. Chem. Soc.
- {{cite key="ref77" doi="10.1021/jacs.0c06820" pmid="32915556" text="Liu et al., 2020"}} Liu, Cheng, Van Eps et al. (2020). Genetically
Encoded Quinone Methides Enabling Rapid, Site-Specific,
and Photocontrolled Protein Modification with Amine Reagents J. Am. Chem. Soc.
- {{cite key="ref78" doi="10.1021/bi100013s" pmid="20136096" text="Wilkins et al., 2010"}} Wilkins, Marionni, Young et al. (2010). Site-Specific
Incorporation
of Fluorotyrosines into Proteins in Escherichia Coli by Photochemical
Disguise Biochemistry
- {{cite key="ref79" doi="10.1002/cbic.201700327" pmid="28650092" text="Hauf et al., 2017"}} Hauf, Richter, Schneider et al. (2017). Photoactivatable
Mussel-Based Underwater
Adhesive Proteins by an Expanded Genetic Code ChemBioChem
- {{cite key="ref80" doi="10.1021/ja412191m" pmid="24479649" text="Nguyen et al., 2014"}} Nguyen, Mahesh, Elsässer et al. (2014). Genetic Encoding of Photocaged Cysteine Allows Photoactivation
of TEV Protease in Live Mammalian Cells J.
Am. Chem. Soc.
- {{cite key="ref81" doi="10.1016/j.neuron.2013.08.016" pmid="24139041" text="Kang et al., 2013"}} Kang, Kawaguchi, Coin et al. (2013). In Vivo Expression of a Light-Activatable
Potassium Channel Using Unnatural Amino Acids Neuron
- {{cite key="ref82" doi="10.1021/ja508597d" pmid="25647354" text="Ren et al., 2015"}} Ren, Ji, Ai (2015). Light Activation of Protein Splicing
with a Photocaged
Fast Intein J. Am. Chem. Soc.
- {{cite key="ref83" doi="10.1002/cbic.201600042" pmid="27113245" text="Yang et al., 2016"}} Yang, Li, Gong et al. (2016). Chemical Protein
Ubiquitylation with Preservation of the Native Cysteine Residues ChemBioChem.
- {{cite key="ref84" doi="10.1093/nar/gkab1168" pmid="34882769" text="Xi et al., 2022"}} Xi, Davis, Baxter et al. (2022). Using a Quadruplet
Codon to Expand the Genetic Code
of an Animal Nucleic Acids Res.
- {{cite key="ref85" doi="10.1002/cbic.201400073" pmid="24976145" text="Uprety et al., 2014"}} Uprety, Luo, Liu et al. (2014). Genetic Encoding
of Caged Cysteine and Caged Homocysteine in Bacterial and Mammalian
Cells ChemBioChem.
- {{cite key="ref86" doi="10.1021/acs.bioconjchem.8b00254" pmid="29874064" text="Welegedara et al., 2018"}} Welegedara, Adams, Huber et al. (2018). Site-Specific
Incorporation of Selenocysteine by Genetic Encoding as a Photocaged
Unnatural Amino Acid Bioconjugate Chem.
- {{cite key="ref87" doi="10.1021/acschembio.0c00147" pmid="32330002" text="Peeler et al., 2020"}} Peeler, Falco, Kelemen et al. (2020). Generation of Recombinant Mammalian Selenoproteins
through Genetic Code Expansion with Photocaged Selenocysteine ACS Chem. Biol.
- {{cite key="ref88" doi="10.1039/C4CC07910H" pmid="25679146" text="Rakauskaitė et al., 2015"}} Rakauskaitė, Urbanavičiu̅tė, Rukšėnaitė et al. (2015). Biosynthetic Selenoproteins with
Genetically-Encoded Photocaged Selenocysteines Chem. Commun.
- {{cite key="ref89" doi="10.1002/cbic.202200721" pmid="36642698" text="Cheung et al., 2023"}} Cheung, Kinney, Wesalo et al. (2023). Genetic
Encoding of a Photocaged
Histidine for Light-Control of Protein Activity ChemBioChem
- {{cite key="ref90" doi="10.1021/ja055467u" pmid="16402807" text="Bose et al., 2006"}} Bose, Groff, Xie et al. (2006). The Incorporation
of a Photoisomerizable Amino Acid into Proteins in E Coli. J. Am. Chem. Soc.
- {{cite key="ref91" doi="10.1002/cbic.201800226" pmid="30277634" text="Luo et al., 2018"}} Luo, Samanta, Convertino et al. (2018). Reversible and Tunable Photoswitching of Protein Function
through Genetic Encoding of Azobenzene Amino Acids in Mammalian Cells ChemBioChem
- {{cite key="ref92" doi="10.1021/acs.orglett.5b03268" pmid="26650435" text="John et al., 2015"}} John, Ramil, Tian et al. (2015). Synthesis
and Site-Specific Incorporation of Red-Shifted Azobenzene Amino Acids
into Proteins Org. Lett.
- {{cite key="ref93" doi="10.1039/D1SC05710C" pmid="35432856" text="Xiong et al., 2022"}} Xiong, Zheng, Shen et al. (2022). Expanding
the Functionality
of Proteins with Genetically Encoded Dibenzo[B,F][1,4,5]Thiadiazepine:
A Photo-Transducer for Photo-Click Decoration Chem. Sci.
- {{cite key="ref94" doi="10.1039/D2CC06738B" pmid="36629150" text="Zheng et al., 2023"}} Zheng, Fu, Xiong et al. (2023). Photo-Regulated Genetic Encoding of Dibenzo[C,G][1,2]Diazocine on
Proteins Via Configuration Switching Chem.
Commun.
- {{cite key="ref95" doi="10.1002/anie.201400001" pmid="24615769" text="Hoppmann et al., 2014"}} Hoppmann, Lacey, Louie et al. (2014). Genetically Encoding Photoswitchable Click Amino Acids in Escherichia
Coli and Mammalian Cells Angew. Chem., Int.
Ed.
- {{cite key="ref96" doi="10.1021/jacs.5b06234" pmid="26301538" text="Hoppmann et al., 2015"}} Hoppmann, Maslennikov, Choe et al. (2015). In Situ Formation of
an Azo Bridge on Proteins Controllable by Visible Light J. Am. Chem. Soc.
- {{cite key="ref97" doi="10.1021/acsomega.3c03512" pmid="37521667" text="Janosko et al., 2023"}} Janosko, Shade, Courtney et al. (2023). Genetic Encoding
of Arylazopyrazole
Phenylalanine for Optical Control of Translation ACS Omega
- {{cite key="ref98" doi="10.1021/acssynbio.3c00146" pmid="37714526" text="Strugach et al., 2023"}} Strugach, Hadar, Amiram (2023). Robust Photocontrol
of Elastin-Like
Polypeptide Phase Transition with a Genetically Encoded Arylazopyrazole ACS Synth. Biol.
- {{cite key="ref99" doi="10.1002/anie.202308472" pmid="37587083" text="Yang et al., 2023"}} Yang, Zhao, Wang et al. (2023). Constructing Photoactivatable
Protein
with Genetically Encoded Photocaged Glutamic Acid Angew. Chem., Int. Ed.
- {{cite key="ref100" doi="10.31635/ccschem.023.202202471" text="Ling et al., 2023"}} Ling, Zuo, Chen et al. (2023). Genetic Encoding of
a Photocaged Glutamate for Optical Control of Protein Functions CCS Chemistry
- {{cite key="ref101" doi="10.1021/jacs.3c03701" pmid="37632461" text="Zhang et al., 2023"}} Zhang, Huang, Liu et al. (2023). Optical Control
of Protein Functions Via Genetically Encoded Photocaged Aspartic Acids J. Am. Chem. Soc.
- {{cite key="ref102" doi="10.1038/s41586-018-0781-z" pmid="30542153" text="Huguenin-Dezot et al., 2019"}} Huguenin-Dezot, Alonzo, Heberlig et al. (2019). Trapping Biosynthetic Acyl-Enzyme
Intermediates with
Encoded 2,3-Diaminopropionic Acid Nature
- {{cite key="ref103" doi="10.1038/s41467-020-20279-w" pmid="33398026" text="Mondal et al., 2021"}} Mondal, Wang, Zheng et al. (2021). Site-Specific Incorporation of Citrulline
into Proteins in Mammalian Cells Nat. Commun.
- {{cite key="ref104" doi="10.1038/s42003-021-01890-z" pmid="33785857" text="Brunnberg et al., 2021"}} Brunnberg, Herbring, Gunther
Castillo et al. (2021). Light Control
of the
Peptide-Loading Complex Synchronizes Antigen Translocation and MHC
I Trafficking Commun. Biol.
- {{cite key="ref105" doi="10.1073/pnas.2025299118" pmid="34135121" text="Liu et al., 2021"}} Liu, Zeng, Wang et al. (2021). Spatiotemporally
Resolved Subcellular Phosphoproteomics Proc.
Natl. Acad. Sci. U. S. A.
- {{cite key="ref106" doi="10.1021/acschembio.3c00686" pmid="38277773" text="Brown et al., 2024"}} Brown, Davidson, Deiters (2024). Expanding the Genetic
Code of Xenopus Laevis Embryos ACS Chem. Biol.
- {{cite key="ref107" doi="10.1038/s41586-019-1188-1" pmid="31068699" text="Wang et al., 2019"}} Wang, Liu, Liu et al. (2019). Time-Resolved
Protein Activation
by Proximal Decaging in Living Systems Nature
- {{cite key="ref108" doi="10.1021/jacs.2c11452" pmid="36669466" text="Brown et al., 2023"}} Brown, Galpin, Rosenblum et al. (2023). Chemically Acylated
tRNAs Are Functional in Zebrafish Embryos J.
Am. Chem. Soc.
- {{cite key="ref109" doi="10.1021/jacs.5b07627" pmid="26761588" text="Walker et al., 2016"}} Walker, Elsasser, Mahesh et al. (2016). Photoactivation
of Mutant Isocitrate
Dehydrogenase 2 Reveals Rapid Cancer-Associated Metabolic and Epigenetic
Changes J. Am. Chem. Soc.
- {{cite key="ref110" doi="10.1021/acschembio.2c00245" pmid="35709470" text="Lin et al., 2022"}} Lin, Palei, Summerer (2022). Optochemical
Control
of Tet Dioxygenases Enables Kinetic Insights into the Domain-Dependent
Interplay of TET1 and MBD1 While Oxidizing and Reading 5-Methylcytosine ACS Chem. Biol.
- {{cite key="ref111" doi="10.1021/jacs.0c01193" pmid="32286069" text="Palei et al., 2020"}} Palei, Buchmuller, Wolffgramm et al. (2020). Light-Activatable Tet-Dioxygenases Reveal Dynamics
of 5-Methylcytosine Oxidation and Transcriptome Reorganization J. Am. Chem. Soc.
- {{cite key="ref112" doi="10.1021/ja512664v" pmid="25905628" text="Hemphill et al., 2015"}} Hemphill, Borchardt, Brown et al. (2015). Optical Control of
CRISPR/Cas9 Gene Editing J. Am. Chem. Soc.
- {{cite key="ref113" doi="10.1002/anie.201003797" pmid="20836111" text="Groff et al., 2010"}} Groff, Wang, Jockusch et al. (2010). A New Strategy to Photoactivate Green
Fluorescent Protein Angew. Chem., Int. Ed.
- {{cite key="ref114" doi="10.1111/febs.14797" pmid="30817081" text="Kesgin-Schaefer et al., 2019"}} Kesgin-Schaefer, Heidemann, Puchert et al. (2019). Crystal Structure
of a Domain-Swapped Photoactivatable sfGFP Variant
Provides Evidence for GFP Folding Pathway FEBS
J.
- {{cite key="ref115" doi="10.1002/cbic.201600624" pmid="28120472" text="Luo et al., 2017"}} Luo, Kong, Liu et al. (2017). Optical Control of DNA Helicase Function through Genetic
Code Expansion ChemBioChem
- {{cite key="ref116" doi="10.1039/C8CC09204D" pmid="30633261" text="Bocker et al., 2019"}} Bocker, Dorner, Mootz (2019). Light-Control
of
the Ultra-Fast Gp41–1 Split Intein with Preserved Stability
of a Genetically Encoded Photo-Caged Amino Acid in Bacterial Cells Chem. Commun.
- {{cite key="ref117" doi="10.1002/anie.201409848" pmid="25557882" text="Bocker et al., 2015"}} Bocker, Friedel, Matern et al. (2015). Generation of a Genetically Encoded,
Photoactivatable
Intein for the Controlled Production of Cyclic Peptides Angew. Chem., Int. Ed.
- {{cite key="ref118" doi="10.1021/ja508597d" pmid="25647354" text="Ren et al., 2015"}} Ren, Ji, Ai (2015). Light Activation
of Protein Splicing
with a Photocaged Fast Intein J. Am. Chem.
Soc.
- {{cite key="ref119" doi="10.1085/jgp.202213216" pmid="36695813" text="Infield et al., 2023"}} Infield, Schene, Fazan et al. (2023). Real-Time Observation of Functional
Specialization among Phosphorylation Sites in Cftr J. Gen. Physiol.
- {{cite key="ref120" doi="10.1002/cbic.201900757" pmid="32187807" text="Zhou et al., 2020"}} Zhou, Hankinson, Deiters (2020). Optical Control of
Cellular ATP Levels with a Photocaged Adenylate Kinase ChemBioChem
- {{cite key="ref121" doi="10.1038/nsmb.3492" pmid="29083415" text="Liaunardy-Jopeace et al., 2017"}} Liaunardy-Jopeace, Murton, Mahesh et al. (2017). Encoding Optical Control in LCK Kinase
to Quantitatively
Investigate Its Activity in Live Cells Nat.
Struct Mol. Biol.
- {{cite key="ref122" doi="10.1083/jcb.201809026" pmid="30591513" text="Goulden et al., 2019"}} Goulden, Pacheco, Dull et al. (2019). A High-Avidity
Biosensor Reveals
Plasma Membrane Pi(3,4)P(2) Is Predominantly a Class I PI3K Signaling
Product J. Cell Biol.
- {{cite key="ref123" doi="10.1021/ja1109979" pmid="21271704" text="Gautier et al., 2011"}} Gautier, Deiters, Chin (2011). Light-Activated
Kinases Enable Temporal Dissection of Signaling Networks in Living
Cells J. Am. Chem. Soc.
- {{cite key="ref124" doi="10.1021/jacs.7b02145" pmid="28657738" text="Liu et al., 2017"}} Liu, Hemphill, Samanta et al. (2017). Genetic Code
Expansion in Zebrafish Embryos and Its Application to Optical Control
of Cell Signaling J. Am. Chem. Soc.
- {{cite key="ref125" doi="10.1074/jbc.RA119.012079" pmid="32371393" text="Rahman et al., 2020"}} Rahman, Zhou, Deiters et al. (2020). Optical
Control of Map Kinase Kinase 6 (MKK6) Reveals That It Has Divergent
Roles in Pro-Apoptotic and Anti-Proliferative Signaling J. Biol. Chem.
- {{cite key="ref126" doi="10.1002/cbic.202300551" pmid="37856284" text="Rahman et al., 2024"}} Rahman, Zhou, Deiters et al. (2024). Dissection
of MKK6 and P38 Signaling Using Light-Activated Protein Kinases ChemBioChem
- {{cite key="ref127" doi="10.1039/D2CB00157H" pmid="37799579" text="Zhou et al., 2023"}} Zhou, Ryan, Janosko et al. (2023). Isoform-Specific Optical
Activation of Kinase Function Reveals P38-Erk Signaling Crosstalk RSC Chem. Biol.
- {{cite key="ref128" doi="10.1002/anie.201908655" pmid="31609054" text="Bridge et al., 2019"}} Bridge, Shaikh, Thomas et al. (2019). Site-Specific Encoding
of Photoactivity
in Antibodies Enables Light-Mediated Antibody-Antigen Binding on Live
Cells Angew. Chem., Int. Ed.
- {{cite key="ref129" doi="10.1038/s41589-022-01251-9" pmid="36797401" text="Bridge et al., 2023"}} Bridge, Wegmann, Crack et al. (2023). Site-Specific
Encoding of Photoactivity and Photoreactivity
into Antibody Fragments Nat. Chem. Biol.
- {{cite key="ref130" doi="10.1002/anie.201912286" pmid="31755215" text="Jedlitzke et al., 2020"}} Jedlitzke, Yilmaz, Dorner et al. (2020). Photobodies:
Light-Activatable Single-Domain Antibody Fragments Angew. Chem., Int. Ed.
- {{cite key="ref131" doi="10.1002/cbic.202200079" pmid="35411584" text="Jedlitzke et al., 2022"}} Jedlitzke, Mootz (2022). A Light-Activatable
Photocaged Variant
of the Ultra-High Affinity Alfa-Tag Nanobody ChemBioChem
- {{cite key="ref132" doi="10.1021/acssynbio.1c00471" pmid="35060375" text="Joest et al., 2022"}} Joest, Winter, Wesalo et al. (2022). Efficient Amber Suppression Via Ribosomal Skipping for in Situ Synthesis
of Photoconditional Nanobodies ACS Synth. Biol.
- {{cite key="ref133" doi="10.1002/cbic.202200321" pmid="35731601" text="O’Shea et al., 2022"}} O’Shea, Goutou, Brydon et al. (2022). Generation of Photocaged Nanobodies
for Intracellular Applications in an Animal Using Genetic Code Expansion
and Computationally Guided Protein Engineering ChemBioChem
- {{cite key="ref134" doi="10.1021/sb400192a" pmid="24933258" text="Engelke et al., 2014"}} Engelke, Chou, Uprety et al. (2014). Control of Protein Function through Optochemical Translocation ACS Synth. Biol.
- {{cite key="ref135" doi="10.1016/j.isci.2021.102185" pmid="33718837" text="Illes et al., 2021"}} Illes, Fuchs, Gegenfurtner et al. (2021). Spatio-Selective
Activation of Nuclear Translocation of Yap with Light Directs Invasion
of Cancer Cell Spheroids iScience
- {{cite key="ref136" doi="10.1016/j.bpc.2024.107191" pmid="38290242" text="Shadish et al., 2024"}} Shadish, Lee (2024). Genetically Encoded
Lysine Photocage
for Spatiotemporal Control of TDP-43 Nuclear Import Biophys Chem.
- {{cite key="ref137" doi="10.1002/anie.201101157" pmid="21671316" text="Chou et al., 2011"}} Chou, Deiters (2011). Light-Activated Gene Editing with
a Photocaged Zinc-Finger Nuclease Angew. Chem.,
Int. Ed.
- {{cite key="ref138" doi="10.1021/acs.joc.9b02548" pmid="31841001" text="Trebacz et al., 2020"}} Trebacz, Wang, Makotta et al. (2020). Development of a Photoactivatable Protein Phosphatase-1-Disrupting
Peptide J. Org. Chem.
- {{cite key="ref139" doi="10.1038/s41467-019-12260-z" pmid="31558717" text="Courtney et al., 2019"}} Courtney, Deiters (2019). Optical Control of
Protein Phosphatase
Function Nat. Commun.
- {{cite key="ref140" doi="10.1021/acs.biochem.2c00387" pmid="36346979" text="Ryan et al., 2022"}} Ryan, Janosko, Courtney et al. (2022). Engineering
Shp2 Phosphatase for Optical Control Biochemistry
- {{cite key="ref141" doi="10.1038/s41556-022-00895-y" pmid="35484249" text="Walpole et al., 2022"}} Walpole, Pacheco, Chauhan et al. (2022). Kinase-Independent Synthesis of 3-Phosphorylated
Phosphoinositides by a Phosphotransferase Nat.
Cell Biol.
- {{cite key="ref142" doi="10.1021/acssynbio.1c00328" pmid="34748306" text="Ryan et al., 2021"}} Ryan, Hammond, Deiters (2021). Optical Control of
Phosphoinositide Binding: Rapid Activation of Subcellular Protein
Translocation and Cell Signaling ACS Synth.
Biol.
- {{cite key="ref143" doi="10.1021/ja4051026" pmid="23931657" text="Hemphill et al., 2013"}} Hemphill, Chou, Chin et al. (2013). Genetically
Encoded Light-Activated Transcription for Spatiotemporal Control of
Gene Expression and Gene Silencing in Mammalian Cells J. Am. Chem. Soc.
- {{cite key="ref144" doi="10.1002/cbic.201000041" pmid="20301166" text="Chou et al., 2010"}} Chou, Young, Deiters (2010). Photocaged
T7 RNA Polymerase
for the Light Activation of Transcription and Gene Function in Pro-
and Eukaryotic Cells ChemBioChem
- {{cite key="ref145" doi="10.1002/anie.200901115" pmid="19569148" text="Chou et al., 2009"}} Chou, Young, Deiters (2009). A Light-Activated
DNA
Polymerase Angew. Chem., Int. Ed.
- {{cite key="ref146" doi="10.3389/fmolb.2023.1214235" pmid="37484532" text="Pham et al., 2023"}} Pham, Zahradnik, Kolarova et al. (2023). Regulation of IL-24/IL-20R2 Complex Formation Using
Photocaged Tyrosines and Uv Light Front. Mol.
Biosci.
- {{cite key="ref147" doi="10.1002/cbic.202100344" pmid="34460982" text="Yang et al., 2022"}} Yang, Luo, Huang et al. (2022). Photoactivation
of Innate Immunity
Receptor TLR8 in Live Mammalian Cells by Genetic Encoding of Photocaged
Tyrosine ChemBioChem
- {{cite key="ref148" doi="10.1039/C6CC03934K" pmid="27277957" text="Luo et al., 2016"}} Luo, Arbely, Zhang et al. (2016). Genetically
Encoded Optical Activation
of DNA Recombination in Human Cells Chem. Commun.
- {{cite key="ref149" doi="10.1002/cbic.201800040" pmid="29701891" text="Brown et al., 2018"}} Brown, Liu, Tsang et al. (2018). Cell-Lineage
Tracing in Zebrafish Embryos with an Expanded Genetic Code ChemBioChem
- {{cite key="ref150" doi="10.1021/cb900041s" pmid="19413301" text="Edwards et al., 2009"}} Edwards, Young, Deiters (2009). Light-Activated
Cre
Recombinase as a Tool for the Spatial and Temporal Control of Gene
Function in Mammalian Cells ACS Chem. Biol.
- {{cite key="ref151" doi="10.1021/jacs.3c07827" pmid="38104267" text="Rahikainen et al., 2023"}} Rahikainen, Vester, Turkki et al. (2023). Visible Light-Induced
Specific Protein Reaction Delineates Early Stages of Cell Adhesion J. Am. Chem. Soc.
- {{cite key="ref152" doi="10.1021/ja801602q" pmid="18576636" text="Cellitti et al., 2008"}} Cellitti, Jones, Lagpacan et al. (2008). In Vivo
Incorporation of Unnatural Amino Acids to Probe Structure, Dynamics,
and Ligand Binding in a Large Protein by Nuclear Magnetic Resonance
Spectroscopy J. Am. Chem. Soc.
- {{cite key="ref153" doi="10.1002/cbic.202100490" pmid="34633135" text="Kropp et al., 2022"}} Kropp, Bruckmann, Babinger (2022). Controlling Enzymatic
Activity by Modulating the Oligomerization State Via Chemical Rescue
and Optical Control ChemBioChem
- {{cite key="ref154" doi="10.1016/j.chembiol.2019.08.006" pmid="31495713" text="Kneuttinger et al., 2019"}} Kneuttinger, Straub, Bittner et al. (2019). Light Regulation of Enzyme Allostery
through Photo-Responsive Unnatural Amino Acids Cell Chem. Biol.
- {{cite key="ref155" doi="10.3390/ijms20205106" pmid="31618845" text="Kneuttinger et al., 2019"}} Kneuttinger, Zwisele, Straub et al. (2019). Light-Regulation
of Tryptophan Synthase
by Combining Protein Design and Enzymology Int. J. Mol. Sci.
- {{cite key="ref156" doi="10.1021/bi4008098" pmid="24279911" text="Larson et al., 2014"}} Larson, Hergenrother (2014). Light Activation of Staphylococcus
Aureus Toxin YoeBSa1 Reveals Guanosine-Specific Endoribonuclease Activity Biochemistry
- {{cite key="ref157" doi="10.1002/anie.202103945" pmid="33826797" text="Wolffgramm et al., 2021"}} Wolffgramm, Buchmuller, Palei et al. (2021). Light-Activation of DNA-Methyltransferases Angew. Chem., Int. Ed.
- {{cite key="ref158" doi="10.1039/D1SC00159K" pmid="34163701" text="Reichert et al., 2021"}} Reichert, Mootz, Rentmeister (2021). Light-Control
of Cap Methylation and mRNA Translation Via Genetic Code Expansion
of Ecm1 Chem. Sci.
- {{cite key="ref159" doi="10.1021/jacs.1c11041" pmid="35138101" text="He et al., 2022"}} He, Fan, Tian et al. (2022). Spatiotemporal Activation
of Protein O-Glcnacylation in Living Cells J. Am. Chem. Soc.
- {{cite key="ref160" doi="10.3390/molecules26165072" pmid="34443661" text="King et al., 2021"}} King, Peairs, Uthappa et al. (2021). Photoregulation of PRMT-1 Using a
Photolabile Non-Canonical
Amino Acid Molecules
- {{cite key="ref161" doi="10.1002/anie.201700683" pmid="28294501" text="Erickson et al., 2017"}} Erickson, Mukherjee, Kelemen et al. (2017). Precise Photoremovable
Perturbation of a Virus-Host
Interaction Angew. Chem., Int. Ed.
- {{cite key="ref162" doi="10.1021/jacs.1c04324" pmid="34121391" text="Ryan et al., 2021"}} Ryan, Liu, Deiters (2021). Targeted Protein Degradation
through Fast Optogenetic Activation and Its Application to the Control
of Cell Signaling J. Am. Chem. Soc.
- {{cite key="ref163" doi="10.1002/anie.202008691" pmid="33155720" text="Sun et al., 2021"}} Sun, Jia, Ramirez-Diaz et al. (2021). Fine-Tuning
Protein Self-Organization by Orthogonal Chemo-Optogenetic Tools Angew. Chem., Int. Ed.
- {{cite key="ref164" doi="10.1039/C6RA06211C" text="Song et al., 2016"}} Song, Shang, Ju et al. (2016). A Photoactivatable
Src Homology 2 (SH2) Domain RSC Adv.
- {{cite key="ref165" doi="10.3389/fcell.2021.664553" pmid="33996820" text="Baldensperger et al., 2021"}} Baldensperger, Glomb (2021). Pathways of Non-Enzymatic Lysine
Acylation Front. Cell Dev. Biol.
- {{cite key="ref166" doi="10.1021/jo035774n" pmid="15202882" text="Endo et al., 2004"}} Endo, Nakayama, Majima (2004). Design and
Synthesis
of Photochemically Controllable Restriction Endonuclease Bamhi by
Manipulating the Salt-Bridge Network in the Dimer Interface J. Org. Chem.
- {{cite key="ref167" doi="10.7554/eLife.67075" pmid="34350826" text="Davis et al., 2021"}} Davis, Radman, Goutou et al. (2021). Precise Optical
Control of Gene Expression
in C Elegans Using Improved Genetic Code Expansion and Cre Recombinase eLife
- {{cite key="ref168" doi="10.1021/ja104609m" pmid="20925334" text="Hancock et al., 2010"}} Hancock, Uprety, Deiters et al. (2010). Expanding
the Genetic Code of Yeast for Incorporation of Diverse Unnatural Amino
Acids Via a Pyrrolysyl-tRNA Synthetase/tRNA Pair J. Am. Chem. Soc.
- {{cite key="ref169" doi="10.1016/S0925-4005(00)00731-0" text="Berroy et al., 2001"}} Berroy, Viriot, Carré (2001). Photolabile
Group for 5′-OH Protection of Nucleosides: Synthesis and Photodeprotection
Rate Sens. Actuators B
- {{cite key="ref170" doi="10.1002/cptc.202300312" text="Wesalo et al., 2024"}} Wesalo, Liu, Luo et al. (2024). Genetically Encoded Lysine Analogues
with Differential
Light Sensitivity for Activation of Protein Function ChemPhotoChem.
- {{cite key="ref171" doi="10.1016/bs.mie.2019.04.004" pmid="31370934" text="Brown et al., 2019"}} Brown, Deiters (2019). Light-Activation of Cre Recombinase
in Zebrafish Embryos through Genetic Code Expansion Methods Enzymol
- {{cite key="ref172" doi="10.1093/nar/gkab1168" pmid="34882769" text="Xi et al., 2022"}} Xi, Davis, Baxter et al. (2022). Using a Quadruplet Codon to Expand
the Genetic Code
of an Animal Nucleic Acids Res.
- {{cite key="ref173" doi="10.1091/mbc.e05-02-0167" pmid="15843429" text="Zhu et al., 2005"}} Zhu, Zhao, Bibikova et al. (2005). Functional Analysis
of Human Microtubule-Based Motor Proteins, the Kinesins and Dyneins,
in Mitosis/Cytokinesis Using RNA Interference Mol. Biol. Cell
- {{cite key="ref174" doi="10.1016/j.semcdb.2010.01.019" pmid="20109572" text="Ferenz et al., 2010"}} Ferenz, Gable, Wadsworth (2010). Mitotic Functions
of Kinesin-5 Semin Cell Dev. Biol.
- {{cite key="ref175" doi="10.1016/j.ccell.2016.05.005" pmid="27300434" text="Zanconato et al., 2016"}} Zanconato, Cordenonsi, Piccolo (2016). YAP/TAZ. at the Roots
of Cancer Cancer Cell
- {{cite key="ref176" doi="10.1038/s12276-020-00513-7" pmid="33051572" text="Jo et al., 2020"}} Jo, Lee, Jeon et al. (2020). The Role of TDP-43 Propagation in
Neurodegenerative
Diseases: Integrating Insights from Clinical and Experimental Studies Exp Mol. Med.
- {{cite key="ref177" doi="10.1038/s41598-018-25767-0" pmid="29765078" text="Khalfallah et al., 2018"}} Khalfallah, Kuta, Grasmuck et al. (2018). TDP-43 Regulation
of Stress Granule
Dynamics in Neurodegenerative Disease-Relevant Cell Types Sci. Rep
- {{cite key="ref178" doi="10.1038/s41467-022-28822-7" pmid="35264561" text="Garcia et al., 2022"}} Garcia Morato, Hans, von Zweydorf et al. (2022). Sirtuin-1 Sensitive
Lysine-136 Acetylation Drives Phase Separation and Pathological Aggregation
of TDP-43 Nat. Commun.
- {{cite key="ref179" doi="10.1074/jbc.274.46.32699" pmid="10551826" text="Liang et al., 1999"}} Liang, Clarke (1999). A Bipartite Nuclear
Localization
Signal Is Required for P53 Nuclear Import Regulated by a Carboxyl-Terminal
Domain J. Biol. Chem.
- {{cite key="ref180" doi="10.1021/acs.chemrev.6b00077" pmid="27163859" text="Meinke et al., 2016"}} Meinke, Bohm, Hauber et al. (2016). Cre Recombinase and Other Tyrosine
Recombinases Chem. Rev.
- {{cite key="ref181" doi="10.1016/j.jbc.2021.100509" pmid="33676891" text="Tian et al., 2021"}} Tian, Zhou (2021). Strategies for Site-Specific
Recombination
with High Efficiency and Precise Spatiotemporal Resolution J. Biol. Chem.
- {{cite key="ref182" doi="10.1093/nar/gkq384" pmid="20462863" text="Gibb et al., 2010"}} Gibb, Gupta, Ghosh et al. (2010). Requirements for Catalysis in the
Cre Recombinase Active Site Nucleic Acids Res.
- {{cite key="ref183" doi="10.2144/01315st03" pmid="11730010" text="Yang et al., 2001"}} Yang, Hughes (2001). Cre Stoplight: A Red/ Green Fluorescent
Reporter of Cre Recombinase Expression in Living Cells BioTechniques
- {{cite key="ref184" doi="10.1038/s41467-018-04252-2" pmid="29765029" text="Adli et al., 2018"}} Adli (2018). The CRISPR Tool Kit for Genome Editing
and Beyond Nat. Commun.
- {{cite key="ref185" doi="10.1038/s41581-022-00636-2" pmid="36280707" text="Chavez et al., 2023"}} Chavez, Chen, Finn et al. (2023). Advances
in CRISPR Therapeutics Nat. Rev. Nephrol
- {{cite key="ref186" doi="10.3390/ijms22073327" pmid="33805113" text="Nidhi et al., 2021"}} Nidhi, Anand, Oleksak et al. (2021). Novel CRISPR-Cas
Systems: An Updated Review of the Current Achievements, Applications,
and Future Research Perspectives Int. J. Mol.
Sci.
- {{cite key="ref187" doi="10.1016/j.cell.2014.02.001" pmid="24529477" text="Nishimasu et al., 2014"}} Nishimasu, Ran, Hsu et al. (2014). Crystal Structure of Cas9 in Complex
with Guide RNA
and Target DNA Cell
- {{cite key="ref188" doi="10.1007/978-1-0716-0755-8_18" pmid="32651924" text="Mathony et al., 2020"}} Mathony, Hoffmann, Niopek et al. (2020). Optogenetics and
Crispr: A New Relationship Built to Last Photoswitching Proteins
- {{cite key="ref189" doi="10.1016/j.jbc.2023.104572" pmid="36870680" text="Peng et al., 2023"}} Peng, Liu, Inuzuka et al. (2023). Targeted Protein
Posttranslational Modifications by Chemically Induced Proximity for
Cancer Therapy J. Biol. Chem.
- {{cite key="ref190" doi="10.1093/database/baab012" pmid="33826699" text="Ramazi et al., 2021"}} Ramazi, Zahiri (2021). Posttranslational Modifications
in
Proteins: Resources, Tools and Prediction Methods Database
- {{cite key="ref191" doi="10.1038/nsmb.1894" pmid="20835242" text="Matta-Camacho et al., 2010"}} Matta-Camacho, Kozlov, Li et al. (2010). Structural
Basis of Substrate Recognition and Specificity in the N-End Rule Pathway Nat. Struct Mol. Biol.
- {{cite key="ref192" doi="10.1016/j.bbamcr.2011.07.002" pmid="21781991" text="Dougan et al., 2012"}} Dougan, Micevski, Truscott (2012). The N-End
Rule Pathway:
From Recognition by N-Recognins, to Destruction by AAA+Proteases Biochim. Biophys. Acta
- {{cite key="ref193" doi="10.1002/pro.666" pmid="21633985" text="Varshavsky et al., 2011"}} Varshavsky (2011). The N-End Rule Pathway and Regulation
by Proteolysis Protein Sci.
- {{cite key="ref194" doi="10.1016/j.bbamcr.2013.07.007" pmid="23872423" text="Ciechanover et al., 2014"}} Ciechanover, Stanhill (2014). The Complexity of Recognition
of
Ubiquitinated Substrates by the 26s Proteasome Biochim. Biophys. Acta
- {{cite key="ref195" doi="10.1002/mco2.175" pmid="36349142" text="Pang et al., 2022"}} Pang, Wang, Qin et al. (2022). Role of
Protein Phosphorylation in
Cell Signaling, Disease, and the Intervention Therapy MedComm
- {{cite key="ref196" doi="10.1038/35030148" pmid="11014197" text="Bishop et al., 2000"}} Bishop, Ubersax, Petsch et al. (2000). A Chemical
Switch for Inhibitorsensitive Alleles of
Any Protein Kinase Nature
- {{cite key="ref197" doi="10.1126/science.1122224" pmid="16513984" text="Qiao et al., 2006"}} Qiao, Molina, Pandey et al. (2006). Chemical Rescue of a Mutant Enzyme
in Living Cells Science
- {{cite key="ref198" doi="10.1021/ja803395d" pmid="18642802" text="Li et al., 2008"}} Li, Hah, Lawrence (2008). Light-Mediated
Liberation of Enzymatic
Activity: “Small Molecule” Caged Protein Equivalents J. Am. Chem. Soc.
- {{cite key="ref199" doi="10.1038/nbt.1639" pmid="20581846" text="Karginov et al., 2010"}} Karginov, Ding, Kota et al. (2010). Engineered Allosteric Activation of Kinases in Living
Cells Nat. Biotechnol.
- {{cite key="ref200" doi="10.1016/j.bbamcr.2006.10.005" pmid="17112607" text="Shaul et al., 2007"}} Shaul, Seger (2007). The MEK/ERK Cascade:
From Signaling
Specificity to Diverse Functions Biochim. Biophys.
Acta
- {{cite key="ref201" doi="10.1126/science.1075762" pmid="12471243" text="Manning et al., 2002"}} Manning, Whyte, Martinez et al. (2002). The Protein Kinase Complement of the Human Genome Science
- {{cite key="ref202" doi="10.1074/jbc.274.43.30349" pmid="10521408" text="Rubinfeld et al., 1999"}} Rubinfeld, Hanoch, Seger (1999). Identification
of a
Cytoplasmic-Retention Sequence in ERK2 J. Biol.
Chem.
- {{cite key="ref203" doi="10.1074/jbc.M110.148759" pmid="20847054" text="Cirit et al., 2010"}} Cirit, Wang, Haugh (2010). Systematic Quantification
of Negative Feedback Mechanisms in the Extracellular Signal-Regulated
Kinase (ERK) Signaling Network J. Biol. Chem.
- {{cite key="ref204" doi="10.1242/dev.01156" pmid="15151985" text="Furthauer et al., 2004"}} Furthauer, Van Celst, Thisse et al. (2004). FGF Signalling
Controls the Dorsoventral Patterning of the Zebrafish Embryo Development
- {{cite key="ref205" doi="10.1074/jbc.M407586200" pmid="15618230" text="Iyer et al., 2005"}} Iyer, Moore, Taylor (2005). Consequences
of
Lysine 72 Mutation on the Phosphorylation and Activation State of
CAMP-Dependent Kinase J. Biol. Chem.
- {{cite key="ref206" doi="10.1039/D1RA07936K" pmid="35425180" text="Chen et al., 2022"}} Chen, Zeng, Wang et al. (2022). Q61 Mutant-Mediated
Dynamics Changes of the GTP-KRAS Complex Probed
by Gaussian Accelerated Molecular Dynamics and Free Energy Landscapes RSC Adv.
- {{cite key="ref207" doi="10.3389/fonc.2019.00965" pmid="31681559" text="Gimple et al., 2019"}} Gimple, Wang (2019). Ras: Striking at the
Core of the
Oncogenic Circuitry Front. Oncol
- {{cite key="ref208" doi="10.1177/1947601911411084" pmid="21779504" text="Fernandez-Medarde et al., 2011"}} Fernandez-Medarde, Santos (2011). Ras in Cancer and Developmental
Diseases Genes Cancer
- {{cite key="ref209" doi="10.1073/pnas.1615651114" pmid="28049852" text="Jindal et al., 2017"}} Jindal, Goyal, Yamaya et al. (2017). In Vivo Severity Ranking of Ras Pathway
Mutations Associated with Developmental Disorders Proc. Natl. Acad. Sci. U. S. A.
- {{cite key="ref210" doi="10.1242/dmm.007112" pmid="21263000" text="Runtuwene et al., 2011"}} Runtuwene, van Eekelen, Overvoorde et al. (2011). Noonan Syndrome
Gain-of-Function Mutations in Nras Cause Zebrafish Gastrulation Defects Dis Model Mech
- {{cite key="ref211" doi="10.1038/ng.497" pmid="19966803" text="Cirstea et al., 2010"}} Cirstea, Kutsche, Dvorsky et al. (2010). A Restricted Spectrum of NRAS Mutations Causes Noonan
Syndrome Nat. Genet.
- {{cite key="ref212" doi="10.3389/fcell.2016.00067" pmid="27446918" text="Saba-El-Leil et al., 2016"}} Saba-El-Leil, Fremin, Meloche (2016). Redundancy
in the World
of Map Kinases: All for One Front. Cell Dev.
Biol.
- {{cite key="ref213" doi="10.1038/sj.cr.7290257" pmid="15686620" text="Zarubin et al., 2005"}} Zarubin, Han (2005). Activation and Signaling
of the P38
Map Kinase Pathway Cell Res.
- {{cite key="ref214" doi="10.1074/jbc.270.49.29043" pmid="7493921" text="Kumar et al., 1995"}} Kumar, McLaughlin, McDonnell et al. (1995). Human Mitogen-Activated
Protein Kinase CSBP1, but Not CSBP2, Complements a hog1 Deletion in
Yeast J. Biol. Chem.
- {{cite key="ref215" doi="10.1128/MCB.01205-10" pmid="21444723" text="Pillai et al., 2011"}} Pillai, Sundaresan, Samant et al. (2011). Acetylation
of a Conserved Lysine
Residue in the ATP Binding Pocket of p38 Augments Its Kinase Activity
During Hypertrophy of Cardiomyocytes Mol. Cell.
Biol.
- {{cite key="ref216" doi="10.7554/eLife.22175" pmid="28445123" text="Kuzmanic et al., 2017"}} Kuzmanic, Sutto, Saladino et al. (2017). Changes in the Free-Energy Landscape
of p38α MAP Kinase through Its Canonical Activation and Binding
Events as Studied by Enhanced Molecular Dynamics Simulations eLife
- {{cite key="ref217" doi="10.1016/j.cell.2014.04.039" pmid="24949979" text="Regot et al., 2014"}} Regot, Hughey, Bajar et al. (2014). High-Sensitivity Measurements of
Multiple Kinase Activities
in Live Single Cells Cell
- {{cite key="ref218" doi="10.1074/jbc.273.3.1741" pmid="9430721" text="Enslen et al., 1998"}} Enslen, Raingeaud, Davis (1998). Selective Activation
of P38 Mitogen-Activated Protein (MAP) Kinase Isoforms by the MAP
Kinase Kinases MKK3 and MKK6 J. Biol. Chem.
- {{cite key="ref219" doi="10.1038/35004029" pmid="10707086" text="Goldstein et al., 2000"}} Goldstein, Waterhouse, Juin et al. (2000). The Coordinate
Release of Cytochrome C During Apoptosis
Is Rapid, Complete and Kinetically Invariant Nat. Cell Biol.
- {{cite key="ref220" doi="10.1146/annurev.immunol.021908.132706" pmid="19132916" text="Smith-Garvin et al., 2009"}} Smith-Garvin, Koretzky, Jordan (2009). T Cell Activation Annu. Rev. Immunol.
- {{cite key="ref221" doi="10.1038/nri2887" pmid="21127503" text="van et al., 2011"}} van der Merwe, Dushek (2011). Mechanisms for T Cell
Receptor Triggering Nat. Rev. Immunol
- {{cite key="ref222" doi="10.1073/pnas.90.2.442" pmid="8421674" text="Carrera et al., 1993"}} Carrera, Alexandrov, Roberts (1993). The Conserved Lysine
of the Catalytic Domain of Protein Kinases Is Actively Involved in
the Phosphotransfer Reaction and Not Required for Anchoring ATP Proc. Natl. Acad. Sci. U.S.A.
- {{cite key="ref223" doi="10.1021/bi00530a032" pmid="6277367" text="Goelz et al., 1982"}} Goelz, Cronan (1982). Adenylate Kinase
of Escherichia Coli: Evidence for a Functional Interaction in Phospholipid
Synthesis Biochemistry
- {{cite key="ref224" doi="10.1038/s41467-019-12260-z" pmid="31558717" text="Courtney et al., 2019"}} Courtney, Deiters (2019). Optical Control of
Protein Phosphatase
Function Nat. Commun.
- {{cite key="ref225" doi="10.1038/sj.onc.1210412" pmid="17496916" text="Owens et al., 2007"}} Owens, Keyse (2007). Differential Regulation
of MAP Kinase
Signalling by Dual-Specificity Protein Phosphatases Oncogene
- {{cite key="ref226" doi="10.1007/s13402-022-00698-1" pmid="36066752" text="Asmamaw et al., 2022"}} Asmamaw, Shi, Zhang et al. (2022). A Comprehensive
Review of SHP2 and Its Role in Cancer Cell
Oncol.
- {{cite key="ref227" doi="10.1073/pnas.88.2.627" pmid="1703304" text="Mayer et al., 1991"}} Mayer, Jackson, Baltimore (1991). The Noncatalytic
Src Homology Region 2 Segment of ABL Tyrosine Kinase Binds to Tyrosine-Phosphorylated
Cellular Proteins with High Affinity Proc.
Natl. Acad. Sci. U. S. A.
- {{cite key="ref228" doi="10.1074/mcp.M110.001586" pmid="20627867" text="Liu et al., 2010"}} Liu, Jablonowski, Shah et al. (2010). SH2 Domains Recognize Contextual
Peptide Sequence Information to Determine Selectivity Mol. Cell Proteomics
- {{cite key="ref229" doi="10.1016/j.ejmg.2015.08.005" pmid="26341048" text="Tajan et al., 2015"}} Tajan, de Rocca Serra, Valet et al. (2015). SHP2 Sails from Physiology
to Pathology Eur.
J. Med. Genet
- {{cite key="ref230" doi="10.1126/sciadv.aay4458" pmid="32064351" text="Marasco et al., 2020"}} Marasco, Berteotti, Weyershaeuser et al. (2020). Molecular Mechanism of SHP2 Activation by Pd-1 Stimulation Sci. Adv.
- {{cite key="ref231" doi="10.1038/ncomms9859" pmid="26617336" text="Bunda et al., 2015"}} Bunda, Burrell, Heir et al. (2015). Inhibition of SHP2-Mediated Dephosphorylation
of Ras Suppresses Oncogenesis Nat. Commun.
- {{cite key="ref232" doi="10.1016/0092-8674(93)90405-F" pmid="7680960" text="Waksman et al., 1993"}} Waksman, Shoelson, Pant et al. (1993). Binding of a High Affinity Phosphotyrosyl
Peptide to
the Src SH2 Domain: Crystal Structures of the Complexed and Peptide-Free
Forms Cell
- {{cite key="ref233" doi="10.1038/358646a0" pmid="1379696" text="Waksman et al., 1992"}} Waksman, Kominos, Robertson et al. (1992). Crystal Structure of
the Phosphotyrosine Recognition Domain SH2 of V-Src Complexed with
Tyrosine-Phosphorylated Peptides Nature
- {{cite key="ref234" doi="10.1038/nature09638" pmid="21240259" text="Lazarus et al., 2011"}} Lazarus, Nam, Jiang et al. (2011). Structure of Human O-Glcnac Transferase
and Its Complex
with a Peptide Substrate Nature
- {{cite key="ref235" doi="10.1038/s41589-020-0640-8" pmid="32929277" text="Pedowitz et al., 2021"}} Pedowitz, Batt, Darabedian et al. (2021). MYPT1 O-Glcnac Modification
Regulates Sphingosine-1-Phosphate
Mediated Contraction Nat. Chem. Biol.
- {{cite key="ref236" doi="10.1021/jacs.8b07328" pmid="30285435" text="Martin et al., 2018"}} Martin, Tan, Itkonen et al. (2018). Structure-Based
Evolution of Low Nanomolar O-Glcnac
Transferase Inhibitors J. Am. Chem. Soc.
- {{cite key="ref237" doi="10.1016/j.str.2011.11.012" pmid="22193136" text="Moravcevic et al., 2012"}} Moravcevic, Oxley, Lemmon (2012). Conditional Peripheral
Membrane Proteins: Facing up to Limited Specificity Structure
- {{cite key="ref238" doi="10.1038/s41467-019-09355-y" pmid="30948714" text="Chandra et al., 2019"}} Chandra, Chin, Mas et al. (2019). Classification
of the Human Phox Homology (Px) Domains Based on Their Phosphoinositide
Binding Specificities Nat. Commun.
- {{cite key="ref239" doi="10.1042/BCJ20180022" pmid="30617162" text="Dickson et al., 2019"}} Dickson, Hille (2019). Understanding Phosphoinositides:
Rare, Dynamic, and Essential Membrane Phospholipids Biochem. J.
- {{cite key="ref240" doi="10.1016/0092-8674(95)90219-8" pmid="8521504" text="Ferguson et al., 1995"}} Ferguson, Lemmon, Schlessinger et al. (1995). Structure of the High Affinity Complex of Lnositol
Trisphosphate with a Phospholipase C Pleckstrin Homology Domain Cell
- {{cite key="ref241" doi="10.1038/s41467-018-03370-1" pmid="29520003" text="Lenoir et al., 2018"}} Lenoir, Ustunel, Rajesh et al. (2018). Phosphorylation of
Conserved Phosphoinositide Binding Pocket Regulates Sorting Nexin
Membrane Targeting Nat. Commun.
- {{cite key="ref242" doi="10.1038/nmicrobiol.2016.236" pmid="27941800" text="Dong et al., 2017"}} Dong, Niu, Hu et al. (2017). Modulation of Membrane Phosphoinositide
Dynamics by the Phosphatidylinositide 4-Kinase Activity of the Legionella
LepB Effector Nat. Microbiol
- {{cite key="ref243" doi="10.1016/j.jmb.2004.10.005" pmid="15561144" text="Fischer et al., 2004"}} Fischer, Maluf, Lohman (2004). Mechanism
of ATP-Dependent
Translocation of E.Coli UvrD Monomers Along Single-Stranded DNA J. Mol. Biol.
- {{cite key="ref244" doi="10.1016/j.cell.2006.10.049" pmid="17190599" text="Lee et al., 2006"}} Lee, Yang (2006). UvrD Helicase Unwinds
DNA One Base
Pair at a Time by a Two-Part Power Stroke Cell
- {{cite key="ref245" doi="10.1038/nrc3560" pmid="23842644" text="Brosh et al., 2013"}} Brosh (2013). DNA Helicases Involved in DNA Repair
and Their Roles in Cancer Nat. Rev. Cancer
- {{cite key="ref246" doi="10.1146/annurev-immunol-032712-095910" pmid="23298205" text="Blum et al., 2013"}} Blum, Wearsch, Cresswell (2013). Pathways of
Antigen Processing Annu. Rev. Immunol.
- {{cite key="ref247" doi="10.1074/jbc.M009448200" pmid="11099504" text="Lapinski et al., 2001"}} Lapinski, Neubig, Raghavan (2001). Walker A Lysine
Mutations
of TAP1 and TAP2 Interfere with Peptide Translocation but Not Peptide
Binding J. Biol. Chem.
- {{cite key="ref248" doi="10.1007/978-1-61779-370-7_3" pmid="22034026" text="Agbandje-McKenna et al., 2011"}} Agbandje-McKenna, Kleinschmidt, Snyder et al. (2011). AAV
Capsid Structure and Cell Interactions Adeno-Associated Virus
- {{cite key="ref249" doi="10.1074/jbc.M807084200" pmid="19193639" text="Dong et al., 2009"}} Dong, Dimopoulos (2009). Anopheles
Fibrinogen-Related Proteins
Provide Expanded Pattern Recognition Capacity against Bacteria and
Malaria Parasites J. Biol. Chem.
- {{cite key="ref250" doi="10.1038/nature08617" pmid="19935646" text="Dang et al., 2009"}} Dang, White, Gross et al. (2009). Cancer-Associated Idh1Mutations Produce 2-Hydroxyglutarate Nature
- {{cite key="ref251" doi="10.1126/science.1231677" pmid="23393090" text="Losman et al., 2013"}} Losman, Looper, Koivunen et al. (2013). (R)-2-Hydroxyglutarate
Is Sufficient to Promote Leukemogenesis and Its Effects Are Reversible Science
- {{cite key="ref252" doi="10.1016/j.ccr.2010.11.015" pmid="21130701" text="Figueroa et al., 2010"}} Figueroa, Abdel-Wahab, Lu et al. (2010). Leukemic Idh1 and Idh2Mutations
Result in a Hypermethylation Phenotype, Disrupt TET2 Function, and
Impair Hematopoietic Differentiation Cancer
Cell
- {{cite key="ref253" doi="10.1073/pnas.1909653116" pmid="31822621" text="Keeble et al., 2019"}} Keeble, Turkki, Stokes et al. (2019). Approaching
Infinite Affinity through Engineering of Peptide-Protein Interaction Proc. Natl. Acad. Sci. U. S. A.
- {{cite key="ref254" doi="10.1038/ncb1765" pmid="19160486" text="Zhang et al., 2008"}} Zhang, Jiang, Cai et al. (2008). Talin Depletion
Reveals Independence
of Initial Cell Spreading from Integrin Activation and Traction Nat. Cell Biol.
- {{cite key="ref255" doi="10.1038/s41596-020-0399-0" pmid="33139955" text="Cho et al., 2020"}} Cho, Branon, Udeshi et al. (2020). Proximity Labeling
in Mammalian Cells
with Turboid and Split-Turboid Nat. Protoc
- {{cite key="ref256" doi="10.1016/j.tibs.2017.02.001" pmid="28268045" text="Sternicki et al., 2017"}} Sternicki, Wegener, Bruning et al. (2017). Mechanisms
Governing Precise Protein Biotinylation Trends
Biochem. Sci.
- {{cite key="ref257" doi="10.1039/b719689j" pmid="18535687" text="Gauthier et al., 2008"}} Gauthier, Klok (2008). Peptide/Protein-Polymer Conjugates:
Synthetic Strategies and Design Concepts Chem.
Commun.
- {{cite key="ref258" doi="10.3892/ijmm.2017.3036" pmid="28656226" text="Ardito et al., 2017"}} Ardito, Giuliani, Perrone et al. (2017). The Crucial Role of Protein Phosphorylation
in Cell
Signaling and Its Use as Targeted Therapy (Review) Int. J. Mol. Med.
- {{cite key="ref259" doi="10.1016/j.jprot.2012.01.041" pmid="22387128" text="Bischoff et al., 2012"}} Bischoff, Schluter (2012). Amino Acids: Chemistry,
Functionality
and Selected Non-Enzymatic Post-Translational Modifications J. Proteomics
- {{cite key="ref260" doi="10.1006/jmbi.2001.4956" pmid="11554795" text="Pace et al., 2001"}} Pace, Horn, Hebert et al. (2001). Tyrosine Hydrogen
Bonds Make a Large Contribution to Protein Stability J. Mol. Biol.
- {{cite key="ref261" doi="10.3389/fmolb.2022.992748" pmid="36353730" text="Koch et al., 2022"}} Koch, Baumann, Nickling et al. (2022). Engineered Bacterial Host for Genetic
Encoding of Physiologically
Stable Protein Nitration Front. Mol. Biosci
- {{cite key="ref262" doi="10.1139/o99-042" pmid="10505794" text="Penner et al., 1999"}} Penner, Roth, Rob et al. (1999). Tyr-503 of Β-Galactosidase (Escherichia Coli)
Plays an Important Role in Degalactosylation Biochem. Cell Biol.
- {{cite key="ref263" text="Miller et al., 1972"}} Miller (1972).  Experiments in Molecular
Genetics
- {{cite key="ref264" doi="10.1016/j.chembiol.2008.10.004" pmid="19022179" text="Yanagisawa et al., 2008"}} Yanagisawa, Ishii, Fukunaga et al. (2008). Multistep Engineering
of Pyrrolysyl-Trna
Synthetase to Genetically Encode N(Epsilon)-(O-Azidobenzyloxycarbonyl)
Lysine for Site-Specific Protein Modification Chem. Biol.
- {{cite key="ref265" doi="10.1016/S0969-2126(96)00033-0" pmid="8805533" text="Conti et al., 1996"}} Conti, Franks, Brick (1996). Crystal Structure
of
Firefly Luciferase Throws Light on a Superfamily of Adenylate-Forming
Enzymes Structure
- {{cite key="ref266" doi="10.1016/j.tibtech.2009.11.007" pmid="20015561" text="Le et al., 2010"}} Le Provost, Lillico, Passet et al. (2010). Zinc Finger Nuclease
Technology Heralds
a New Era in Mammalian Transgenesis Trends
Biotechnol
- {{cite key="ref267" doi="10.1002/cbic.200900040" pmid="19396851" text="Katada et al., 2009"}} Katada, Komiyama (2009). Artificial Restriction DNA Cutters
as New Tools for Gene Manipulation ChemBioChem
- {{cite key="ref268" doi="10.1073/pnas.95.18.10564" pmid="9724743" text="Wah et al., 1998"}} Wah, Bitinaite, Schildkraut et al. (1998). Structure of FokI
Has Implications for DNA Cleavage Proc. Natl.
Acad. Sci. U. S. A.
- {{cite key="ref269" doi="10.1007/978-1-60761-753-2_1" pmid="20680825" text="Bhakta et al., 2010"}} Bhakta, Segal, Mackay et al. (2010). The Generation
of Zinc Finger Proteins by Modular Assembly Engineered Zinc Finger Proteins
- {{cite key="ref270" doi="10.1073/pnas.96.13.7143" pmid="10377382" text="Guo et al., 1999"}} Guo, Gopaul, Van Duyne (1999). Asymmetric DNA Bending in the Cre-LoxP
Site-Specific Recombination Synapse Proc. Natl.
Acad. Sci. U. S. A.
- {{cite key="ref271" doi="10.1038/37925" pmid="9288963" text="Guo et al., 1997"}} Guo, Gopaul, Van Duyne (1997). Structure of Cre Recombinase Complexed
with DNA in a Sitespecific Recombination Synapse Nature
- {{cite key="ref272" doi="10.1002/adbi.202200218" pmid="36464626" text="Wang et al., 2023"}} Wang, An, Yan et al. (2023). Construction
and Application of Orthogonal T7 Expression System in Eukaryote: An
Overview Adv. Biol.
- {{cite key="ref273" doi="10.1016/S0092-8674(04)00059-5" pmid="15016373" text="Temiakov et al., 2004"}} Temiakov, Anikin, Patlan et al. (2004). Structural
Basis for Substrate Selection
by T7 RNA Polymerase Cell
- {{cite key="ref274" doi="10.2174/1389201043376751" pmid="15320762" text="Achenbach et al., 2004"}} Achenbach, Chiuman, Cruz et al. (2004). DNAzymes:
From Creation in Vitro to Application in Vivo Curr. Pharm. Biotechnol
- {{cite key="ref275" doi="10.1016/j.sbi.2009.09.001" pmid="19811903" text="Steitz et al., 2009"}} Steitz (2009). The Structural Changes of T7 RNA
Polymerase from Transcription
Initiation to Elongation Curr. Opin Struct
Biol.
- {{cite key="ref276" doi="10.1101/cshperspect.a000752" pmid="20961978" text="Hocine et al., 2010"}} Hocine, Singer, Grunwald (2010). RNA Processing and
Export Cold Spring Harb Perspect Biol.
- {{cite key="ref277" doi="10.1021/acs.chemrev.5b00003" pmid="25970731" text="Fuhrmann et al., 2015"}} Fuhrmann, Clancy, Thompson (2015). Chemical
Biology
of Protein Arginine Modifications in Epigenetic Regulation Chem. Rev.
- {{cite key="ref278" doi="10.1074/jbc.275.11.7723" pmid="10713084" text="Tang et al., 2000"}} Tang, Frankel, Cook et al. (2000). PRMT1 Is
the Predominant Type I Protein Arginine Methyltransferase in Mammalian
Cells J. Biol. Chem.
- {{cite key="ref279" doi="10.1016/j.gde.2008.09.002" pmid="18840523" text="Brown et al., 2008"}} Brown, Zeidler (2008). Unphosphorylated
Stats Go Nuclear Curr. Opin Genet Dev
- {{cite key="ref280" doi="10.1038/nrm909" pmid="12209125" text="Levy et al., 2002"}} Levy, Darnell (2002). Stats: Transcriptional
Control and Biological Impact Nat. Rev. Mol.
Cell Biol.
- {{cite key="ref281" doi="10.1074/jbc.M205114200" pmid="12351624" text="Parrish-Novak et al., 2002"}} Parrish-Novak, Xu, Brender et al. (2002). Interleukins
19, 20, and 24 Signal through Two Distinct
Receptor Complexes. Differences in Receptor-Ligand Interactions Mediate
Unique Biological Functions J. Biol. Chem.
- {{cite key="ref282" doi="10.4049/jimmunol.1800726" pmid="30111632" text="Lubkowski et al., 2018"}} Lubkowski, Sonmez, Smirnov et al. (2018). Crystal Structure of the Labile Complex
of Il-24 with the Extracellular Domains of Il-22r1 and Il-20r2 J. Immunol
- {{cite key="ref283" doi="10.1002/anie.201204308" pmid="22962028" text="Chatterjee et al., 2012"}} Chatterjee, Beullens, Sukackaite et al. (2012). Development of a Peptide That Selectively Activates Protein Phosphatase-1
in Living Cells Angew. Chem., Int. Ed.
- {{cite key="ref284" doi="10.1002/cbic.201800541" pmid="30338897" text="Wang et al., 2019"}} Wang, Hoermann, Pavic et al. (2019). Interrogating PP1 Activity in the
MAPK Pathway with Optimized Pp1-Disrupting Peptides ChemBioChem
- {{cite key="ref285" text="ref285"}}  (2016).  Protein Tyrosine Phosphatases in Cancer
- {{cite key="ref286" text="Wei et al., 2014"}} Wei, Ryu (2014). Structural Mobility of the Active
Site in Classical Protein Tyrosine Phosphatases and Dual Specificity
Phosphatases Biodesign
- {{cite key="ref287" doi="10.1186/1472-6807-14-10" pmid="24628801" text="Qiu et al., 2014"}} Qiu, Wang, Romanov et al. (2014). Structural
Insights into Noonan/Leopard Syndrome-Related
Mutants of Protein-Tyrosine Phosphatase SHP2 (PTPN11) BMC Structural Biology
- {{cite key="ref288" doi="10.1007/978-1-0716-2075-5_21" pmid="35157286" text="Yilmaz et al., 2022"}} Yilmaz, Jedlitzke, Mootz et al. (2022). Design and Preparation
of Photobodies: Light-Activated Single-Domain Antibody Fragments Single-Domain Antibodies
- {{cite key="ref289" doi="10.1007/978-1-0716-3251-2_2" pmid="37277622" text="Bridge et al., 2023"}} Bridge, Sachdeva, Tsai et al. (2023). Engineering Homogeneous
Photoactive Antibody Fragments Genetically
Incorporated Non-Canonical Amino Acids
- {{cite key="ref290" doi="10.1146/annurev-biochem-063011-092449" pmid="23495938" text="Muyldermans et al., 2013"}} Muyldermans (2013). Nanobodies:
Natural Single-Domain Antibodies Annu. Rev.
Biochem.
- {{cite key="ref291" doi="10.1021/acscentsci.0c01448" pmid="34079893" text="Lucchi et al., 2021"}} Lucchi, Bentanachs, Oller-Salvia (2021). The Masking
Game: Design of Activatable Antibodies and Mimetics for Selective
Therapeutics and Cell Control ACS Cent Sci.
- {{cite key="ref292" doi="10.1038/nrc3236" pmid="22437872" text="Scott et al., 2012"}} Scott, Wolchok, Old (2012). Antibody Therapy
of Cancer Nat. Rev. Cancer
- {{cite key="ref293" doi="10.1038/nrd3003" pmid="20305665" text="Hansel et al., 2010"}} Hansel, Kropshofer, Singer et al. (2010). The Safety and Side
Effects of Monoclonal Antibodies Nat. Rev.
Drug Discov
- {{cite key="ref294" doi="10.1038/s41594-018-0028-6" pmid="29434346" text="McMahon et al., 2018"}} McMahon, Baier, Pascolutti et al. (2018). Yeast Surface Display
Platform for Rapid Discovery
of Conformationally Selective Nanobodies Nat.
Struct Mol. Biol.
- {{cite key="ref295" doi="10.1146/annurev.genet.32.1.601" pmid="9928493" text="Jarvik et al., 1998"}} Jarvik, Telmer (1998). Epitope Tagging Annual Review of Genetics
- {{cite key="ref296" doi="10.1371/journal.pcbi.1002755" pmid="23133360" text="Dana et al., 2012"}} Dana, Tuller (2012). Determinants of Translation
Elongation
Speed and Ribosomal Profiling Biases in Mouse Embryonic Stem Cells PLoS Comput. Biol.
- {{cite key="ref297" doi="10.1371/journal.pcbi.1007070" pmid="31120880" text="Sharma et al., 2019"}} Sharma, Sormanni, Ahmed et al. (2019). A Chemical
Kinetic Basis for Measuring Translation Initiation and Elongation
Rates from Ribosome Profiling Data PLoS Comput.
Biol.
- {{cite key="ref298" doi="10.1073/pnas.1817299116" pmid="31292258" text="Riba et al., 2019"}} Riba, Di Nanni, Mittal et al. (2019). Protein Synthesis Rates and Ribosome
Occupancies Reveal Determinants of Translation Elongation Rates Proc. Natl. Acad. Sci. U. S. A.
- {{cite key="ref299" doi="10.1016/j.gde.2017.03.005" pmid="28363112" text="Gobet et al., 2017"}} Gobet, Naef (2017). Ribosome Profiling
and Dynamic Regulation
of Translation in Mammals Curr. Opin Genet
Dev
- {{cite key="ref300" doi="10.1099/0022-1317-82-5-1013" pmid="11297676" text="Donnelly et al., 2001"}} Donnelly, Luke, Mehrotra et al. (2001). Analysis of the
Aphthovirus 2A/2B Polyprotein ‘Cleavage’ Mechanism Indicates
Not a Proteolytic Reaction, but a Novel Translational Effect: A Putative
Ribosomal ‘Skip’ J. Gen. Virol.
- {{cite key="ref301" doi="10.1038/s41598-021-01019-6" pmid="34728738" text="Matsuzaki et al., 2021"}} Matsuzaki, Aoki, Miyazaki et al. (2021). Peptide Barcoding for
One-Pot Evaluation of Sequence–Function Relationships of Nanobodies Sci. Rep.
- {{cite key="ref302" doi="10.1074/jbc.M207224200" pmid="12377789" text="Phan et al., 2002"}} Phan, Zdanov, Evdokimov et al. (2002). Structural Basis for the Substrate
Specificity of Tobacco Etch Virus Protease J. Biol. Chem.
- {{cite key="ref303" doi="10.1016/j.pep.2011.08.005" pmid="21871965" text="Waugh et al., 2011"}} Waugh (2011). An Overview of Enzymatic Reagents
for the Removal of
Affinity Tags Protein Expr Purif
- {{cite key="ref304" doi="10.1016/j.jbiotec.2016.06.012" pmid="27312702" text="Cesaratto et al., 2016"}} Cesaratto, Burrone, Petris (2016). Tobacco Etch
Virus
Protease: A Shortcut across Biotechnologies J. Biotechnol.
- {{cite key="ref305" doi="10.1016/j.cell.2010.01.022" pmid="20303872" text="Takeuchi et al., 2010"}} Takeuchi, Akira (2010). Pattern Recognition Receptors and
Inflammation Cell
- {{cite key="ref306" doi="10.1093/emboj/17.24.7514" pmid="9857206" text="Li et al., 1998"}} Li, Korolev, Waksman (1998). Crystal Structures
of Open and Closed
Forms of Binary and Ternary Complexes of the Large Fragment of Thermus
Aquaticus DNA Polymerase I: Structural Basis for Nucleotide Incorporation EMBO J.
- {{cite key="ref307" doi="10.1093/nar/19.13.3749" pmid="1852616" text="D’Aquila et al., 1991"}} D’Aquila, Bechtel, Videler et al. (1991). Maximizing Sensitivity
and Specificity
of PCR by Preamplification Heating Nucleic
Acids Res.
- {{cite key="ref308" doi="10.1093/nar/20.7.1717" pmid="1579465" text="Chou et al., 1992"}} Chou, Russell, Birch et al. (1992). Prevention
of Pre-PCR Mis-Priming and Primer Dimerization Improves
Low-Copy-Number Amplifications Nucleic Acids
Res.
- {{cite key="ref309" doi="10.1002/bies.10127" pmid="12210533" text="Cramer et al., 2002"}} Cramer (2002). Common Structural Features of Nucleic Acid Polymerases Bioessays
- {{cite key="ref310" doi="10.1021/acs.biochem.7b01284" pmid="29600842" text="Linde et al., 2018"}} Linde, Heyn, Merkl et al. (2018). Hexamerization
of Geranylgeranylglyceryl Phosphate
Synthase Ensures Structural Integrity and Catalytic Activity at High
Temperatures Biochemistry
- {{cite key="ref311" doi="10.1007/s00018-009-0028-0" pmid="19387555" text="Raboni et al., 2009"}} Raboni, Bettati, Mozzarelli (2009). Tryptophan
Synthase: A Mine for Enzymologists Cell. Mol.
Life Sci.
- {{cite key="ref312" doi="10.1021/bi9920533" pmid="10600108" text="Weyand et al., 1999"}} Weyand, Schlichting (1999). Crystal Structure of Wild-Type Tryptophan
Synthase Complexed with the Natural Substrate Indole-3-Glycerol Phosphate Biochemistry
- {{cite key="ref313" doi="10.1021/bi00489a015" pmid="2271543" text="Dunn et al., 1990"}} Dunn, Aguilar, Brzovic et al. (1990). The Tryptophan Synthase
Bienzyme Complex Transfers Indole between the Α- and Β-Sites
Via a 25–30 Å Long Tunnel Biochemistry
- {{cite key="ref314" doi="10.1016/S0021-9258(18)92934-0" pmid="1902468" text="Anderson et al., 1991"}} Anderson, Miles, Johnson (1991). Serine
Modulates
Substrate Channeling in Tryptophan Synthase. A Novel Intersubunit
Triggering Mechanism J. Biol. Chem.
- {{cite key="ref315" doi="10.1016/S0021-9258(18)99073-3" pmid="1904055" text="Miles et al., 1991"}} Miles (1991). The Tryptophan
Synthase Alpha 2 Beta 2 Complex. Cleavage
of a Flexible Loop in the Alpha Subunit Alters Allosteric Properties J. Biol. Chem.
- {{cite key="ref316" doi="10.1021/bi9728957" pmid="9548921" text="Schneider et al., 1998"}} Schneider, Gerhardt, Lee et al. (1998). Loop Closure
and Intersubunit Communication
in Tryptophan Synthase Biochemistry
- {{cite key="ref317" doi="10.1021/bi952506d" pmid="8672457" text="Rhee et al., 1996"}} Rhee, Parris, Ahmed et al. (1996). Exchange of K+ or Cs+ for Na+ Induces
Local and Long-Range
Changes in the Three-Dimensional Structure of the Tryptophan Synthase
Α2β2 Complex Biochemistry
- {{cite key="ref318" doi="10.1074/jbc.273.25.15458" pmid="9624131" text="McGaughey et al., 1998"}} McGaughey, Gagne, Rappe (1998). Pi-Stacking
Interactions.
Alive and Well in Proteins J. Biol. Chem.
- {{cite key="ref319" doi="10.3389/fbioe.2022.810180" pmid="35265596" text="Wang et al., 2022"}} Wang, Wang, Zhong et al. (2022). Protein Splicing
of Inteins: A Powerful Tool in Synthetic Biology Front. Bioeng. Biotechnol
- {{cite key="ref320" doi="10.1074/jbc.M112.372680" pmid="22753413" text="Carvajal-Vallejos et al., 2012"}} Carvajal-Vallejos, Pallisse, Mootz et al. (2012). Unprecedented
Rates and Efficiencies Revealed for New Natural Split Inteins from
Metagenomic Sources J. Biol. Chem.
- {{cite key="ref321" doi="10.1093/nar/gkp095" pmid="19264795" text="Dassa et al., 2009"}} Dassa, London, Stoddard et al. (2009). Fractured Genes: A Novel Genomic Arrangement Involving
New Split Inteins and a New Homing Endonuclease Family Nucleic Acids Res.
- {{cite key="ref322" doi="10.1074/jbc.M109.069567" pmid="19940146" text="Tori et al., 2010"}} Tori, Dassa, Johnson et al. (2010). Splicing of the Mycobacteriophage Bethlehem DnaB Intein:
Identification of a New Mechanistic Class of Inteins That Contain
an Obligate Block F Nucleophile J. Biol. Chem.
- {{cite key="ref323" doi="10.1021/ja904318w" pmid="19630416" text="Du et al., 2009"}} Du, Shemella, Liu et al. (2009). Highly Conserved
Histidine Plays a Dual Catalytic Role in Protein Splicing: A pKa Shift
Mechanism J. Am. Chem. Soc.
- {{cite key="ref324" doi="10.1038/nrm1745" pmid="16227976" text="Margolin et al., 2005"}} Margolin (2005). Ftsz and the Division of Prokaryotic
Cells and Organelles Nat. Rev. Mol. Cell Biol.
- {{cite key="ref325" doi="10.1016/j.cell.2021.03.008" pmid="33784496" text="Pelletier et al., 2021"}} Pelletier, Sun, Wise et al. (2021). Genetic
Requirements for Cell Division in a Genomically Minimal Cell Cell
- {{cite key="ref326" doi="10.1016/j.freeradbiomed.2017.07.014" pmid="28733212" text="Escobar-Alvarez et al., 2017"}} Escobar-Alvarez, Leinisch, Araya et al. (2017). The Peroxyl
Radical-Induced Oxidation of Escherichia Coli Ftsz and Its Single
Tryptophan Mutant (Y222W) Modifies Specific Side-Chains, Generates
Protein Cross-Links and Affects Biological Function Free Radic Biol. Med.
- {{cite key="ref327" doi="10.1016/j.bbapap.2014.03.012" pmid="24704635" text="Montecinos-Franjola et al., 2014"}} Montecinos-Franjola, James, Concha-Marambio et al. (2014). Single Tryptophan Mutants of FtsZ: Nucleotide Binding/Exchange
and Conformational Transitions Biochim. Biophys.
Acta
- {{cite key="ref328" doi="10.1021/bi200106d" pmid="21510681" text="Chen et al., 2011"}} Chen, Erickson (2011). Conformational Changes of Ftsz Reported
by Tryptophan Mutants Biochemistry
- {{cite key="ref329" doi="10.1128/JB.01713-08" pmid="19181798" text="Donegan et al., 2009"}} Donegan, Cheung (2009). Regulation
of the mazEF Toxin-Antitoxin
Module in Staphylococcus Aureus and Its Impact on sigB Expression J. Bacteriol.
- {{cite key="ref330" doi="10.1128/JB.00233-09" pmid="20038589" text="Donegan et al., 2010"}} Donegan, Thompson, Fu et al. (2010). Proteolytic
Regulation of Toxin-Antitoxin Systems by Clppc in Staphylococcus Aureus J. Bacteriol.
- {{cite key="ref331" doi="10.1016/j.molcel.2005.07.004" pmid="16109374" text="Kamada et al., 2005"}} Kamada, Hanaoka (2005). Conformational Change
in the Catalytic
Site of the Ribonuclease YoeB Toxin by YefM Antitoxin Mol. Cell
- {{cite key="ref332" doi="10.1074/jbc.M808779200" pmid="19124462" text="Zhang et al., 2009"}} Zhang, Inouye (2009). The Inhibitory Mechanism of Protein
Synthesis by YoeB, an Escherichia Coli Toxin J. Biol. Chem.
- {{cite key="ref333" doi="10.1002/cpz1.180" pmid="34165886" text="Wang et al., 2021"}} Wang, Liu, Liu et al. (2021). Cage-Prox: A Unified Approach for
Time-Resolved Protein
Activation in Living Systems Curr. Protoc
- {{cite key="ref334" doi="10.1038/nature08527" pmid="19907490" text="Fang et al., 2009"}} Fang, Frontiera, Tran et al. (2009). Mapping
GFP Structure Evolution During Proton Transfer with Femtosecond Raman
Spectroscopy Nature
- {{cite key="ref335" doi="10.1021/bi980454x" pmid="9657686" text="Brooks et al., 1998"}} Brooks, Phillips, Benisek (1998). High-Efficiency
Incorporation in Vivo of Tyrosine Analogues with Altered Hydroxyl
Acidity in Place of the Catalytic Tyrosine-14 of Δ5–3-Ketosteroid
Isomerase of Comamonas (Pseudomonas) Testosteroni: Effects of the
Modifications on Isomerase Kinetics Biochemistry
- {{cite key="ref336" doi="10.1038/nprot.2007.159" pmid="17546018" text="Seyedsayamdost et al., 2007"}} Seyedsayamdost, Yee, Stubbe (2007). Site-Specific
Incorporation
of Fluorotyrosines into the R2 Subunit of E. Coli Ribonucleotide Reductase
by Expressed Protein Ligation Nat. Protoc
- {{cite key="ref337" doi="10.1016/0076-6879(89)77005-1" pmid="2691846" text="Muchmore et al., 1989"}} Muchmore, McIntosh, Russell et al. (1989). Expression
and Nitrogen-15 Labeling of Proteins for
Proton and Nitrogen-15 Nuclear Magnetic Resonance Methods Enzymol
- {{cite key="ref338" doi="10.1021/ja039480v" pmid="14982445" text="Hajduk et al., 2004"}} Hajduk, Mack, Olejniczak et al. (2004). Sos-Nmr: A Saturation
Transfer NMR-Based Method for Determining the Structures of Protein-Ligand
Complexes J. Am. Chem. Soc.
- {{cite key="ref339" doi="10.1158/0008-5472.CAN-03-3645" pmid="15026345" text="Kridel et al., 2004"}} Kridel, Axelrod, Rozenkrantz et al. (2004). Orlistat Is a Novel Inhibitor of Fatty Acid Synthase
with Antitumor Activity Cancer Res.
- {{cite key="ref340" doi="10.1002/ejoc.201901796" text="Lima et al., 2020"}} Lima, Pauli, Costa et al. (2020). Para-Quinone Methides as Acceptors in 1,6-Nucleophilic
Conjugate Addition Reactions for the Synthesis of Structurally Diverse
Molecules Eur. J. Org. Chem.
- {{cite key="ref341" doi="10.1021/bi00185a001" pmid="8180191" text="Dorman et al., 1994"}} Dorman, Prestwich (1994). Benzophenone
Photophores in Biochemistry Biochemistry
- {{cite key="ref342" doi="10.1021/ar50052a006" text="Knowles et al., 1972"}} Knowles (1972). Photogenerated
Reagents for Biological Receptor-Site
Labeling Acc. Chem. Res.
- {{cite key="ref343" doi="10.1021/ja020020w" pmid="12033864" text="Chiang et al., 2002"}} Chiang, Kresge, Zhu (2002). Flash Photolytic
Generation
and Study of P-Quinone Methide in Aqueous Solution. An Estimate of
Rate and Equilibrium Constants for Heterolysis of the Carbon-Bromine
Bond in p-Hydroxybenzyl Bromide J. Am. Chem.
Soc.
- {{cite key="ref344" doi="10.1021/jo015792+" pmid="11597232" text="Zhou et al., 2001"}} Zhou, Turnbull (2001). Quinone Methide
Phosphodiester Alkylations
under Aqueous Conditions J. Org. Chem.
- {{cite key="ref345" doi="10.1073/pnas.0605552103" pmid="16920796" text="Lee et al., 2006"}} Lee, Scherer, Messersmith (2006). Single-Molecule
Mechanics of Mussel
Adhesion Proc. Natl. Acad. Sci. U.S.A.
- {{cite key="ref346" doi="10.1002/cbic.201900030" pmid="30830997" text="Budisa et al., 2019"}} Budisa, Schneider (2019). Expanding the Dopa Universe with
Genetically Encoded, Mussel-Inspired Bioadhesives for Material Sciences
and Medicine ChemBioChem
- {{cite key="ref347" doi="10.1038/srep09699" pmid="25982672" text="Mukai et al., 2015"}} Mukai, Hoshi, Ohtake et al. (2015). Highly Reproductive
Escherichia Coli Cells with No Specific Assignment to the UAG Codon Sci. Rep
- {{cite key="ref348" doi="10.1021/cb3005269" pmid="23163700" text="Pace et al., 2013"}} Pace, Weerapana (2013). Diverse Functional
Roles of Reactive
Cysteines ACS Chem. Biol.
- {{cite key="ref349" doi="10.1016/j.freeradbiomed.2018.05.081" pmid="29807162" text="Ren et al., 2018"}} Ren, Zou, Lu et al. (2018). Selenocysteine in Mammalian
Thioredoxin Reductase and Application of Ebselen as a Therapeutic Free Radical Biol. Med.
- {{cite key="ref350" doi="10.1021/ja0370037" pmid="14505376" text="Deiters et al., 2003"}} Deiters, Cropp, Mukherji et al. (2003). Adding Amino Acids
with Novel Reactivity
to the Genetic Code of Saccharomyces Cerevisiae J. Am. Chem. Soc.
- {{cite key="ref351" doi="10.1038/sj.cdd.4400599" pmid="10578173" text="Stennicke et al., 1999"}} Stennicke, Salvesen (1999). Catalytic Properties
of the Caspases Cell Death & Differentiation
- {{cite key="ref352" doi="10.1073/pnas.0610877104" pmid="17283333" text="Chelur et al., 2007"}} Chelur, Chalfie (2007). Targeted Cell Killing by Reconstituted
Caspases Proc. Natl. Acad. Sci. U. S. A.
- {{cite key="ref353" doi="10.1016/j.jbiotec.2016.06.012" pmid="27312702" text="Cesaratto et al., 2016"}} Cesaratto, Burrone, Petris (2016). Tobacco Etch Virus
Protease: A Shortcut across Biotechnologies J. Biotechnol.
- {{cite key="ref354" doi="10.1371/journal.pone.0067915" pmid="23826349" text="Renicke et al., 2013"}} Renicke, Spadaccini, Taxis (2013). A Tobacco Etch Virus
Protease with Increased Substrate Tolerance at the P1’ Position PLoS One
- {{cite key="ref355" doi="10.1038/s41592-020-0891-z" pmid="32661424" text="Chung et al., 2020"}} Chung, Lin (2020). On the Cutting Edge: Protease-Based
Methods for Sensing and Controlling Cell Biology Nat. Methods
- {{cite key="ref356" doi="10.1074/jbc.M111.277350" pmid="21832069" text="Appleby-Tagoe et al., 2011"}} Appleby-Tagoe, Thiel, Wang et al. (2011). Highly Efficient
and More General
Cis- and Trans-Splicing Inteins through Sequential Directed Evolution J. Biol. Chem.
- {{cite key="ref357" doi="10.3389/fbioe.2022.810180" pmid="35265596" text="Wang et al., 2022"}} Wang, Wang, Zhong et al. (2022). Protein Splicing
of Inteins: A Powerful Tool in Synthetic Biology Front. Bioeng. Biotechnol.
- {{cite key="ref358" doi="10.1074/jbc.M112.433094" pmid="23306197" text="Cheriyan et al., 2013"}} Cheriyan, Pedamallu, Tori et al. (2013). Faster Protein
Splicing with the Nostoc Punctiforme DnaE Intein Using Non-Native
Extein Residues J. Biol. Chem.
- {{cite key="ref359" doi="10.1074/jbc.R113.540310" pmid="24695729" text="Mills et al., 2014"}} Mills, Johnson, Perler (2014). Protein Splicing:
How Inteins Escape from Precursor Proteins J. Biol. Chem.
- {{cite key="ref360" doi="10.1515/hsz-2018-0309" pmid="30226200" text="Ventura et al., 2019"}} Ventura, Mootz (2019). Switchable Inteins
for Conditional
Protein Splicing Biol. Chem.
- {{cite key="ref361" doi="10.1139/o03-077" pmid="15060621" text="Dehm et al., 2004"}} Dehm, Bonham (2004). Src Gene Expression in Human Cancer:
The Role of Transcriptional Activation Biochemistry
and Cell Biology
- {{cite key="ref362" doi="10.1016/j.chembiol.2008.11.007" pmid="19171305" text="Seong et al., 2009"}} Seong, Lu, Ouyang et al. (2009). Visualization of Src
Activity at Different Compartments of the Plasma Membrane by Fret
Imaging Chemistry & biology
- {{cite key="ref363" doi="10.1038/nrc3895" pmid="25693834" text="Yang et al., 2015"}} Yang, Rau, Goodell (2015). DNMT3A
in Haematological
Malignancies Nature Reviews Cancer
- {{cite key="ref364" doi="10.1093/nar/gku1075" pmid="25355519" text="Forbes et al., 2015"}} Forbes, Beare, Gunasekaran et al. (2015). Cosmic: Exploring
the World’s Knowledge of Somatic Mutations in Human Cancer Nucleic Acids Res.
- {{cite key="ref365" doi="10.1016/j.jmb.2012.11.038" pmid="23220192" text="Siddique et al., 2013"}} Siddique, Nunna, Rajavelu et al. (2013). Targeted Methylation and Gene Silencing
of Vegf-a in Human Cells by Using a Designed DNMT3A–DNMT3L
Single-Chain Fusion Protein with Increased DNA Methylation Activity Journal of molecular biology
- {{cite key="ref366" doi="10.1002/anie.202103945" pmid="33826797" text="Wolffgramm et al., 2021"}} Wolffgramm, Buchmuller, Palei et al. (2021). Light-Activation of
DNA-Methyltransferases Angew. Chem., Int. Ed.
- {{cite key="ref367" doi="10.1159/000106440" pmid="17901699" text="Enukashvily et al., 2007"}} Enukashvily, Donev, Waisertreiger et al. (2007). Human Chromosome
1 Satellite 3 DNA
Is Decondensed, Demethylated and Transcribed in Senescent Cells and
in A431 Epithelial Carcinoma Cells Cytogenetic
and Genome Research
- {{cite key="ref368" doi="10.4110/in.2016.16.2.85" pmid="27162525" text="Low et al., 2016"}} Low, Zhang (2016). Regulatory Roles of MAPK Phosphatases
in Cancer Immune network
- {{cite key="ref369" doi="10.1007/978-1-4939-3649-6_7" text="Kidger et al., 2016"}} Kidger, Keyse (2016). Dual-Specificity
Map Kinase (MAPK)
Phosphatases (MKPS) and Their Involvement in Cancer Protein Tyrosine Phosphatases in Cancer
- {{cite key="ref370" doi="10.1038/sj.onc.1210412" pmid="17496916" text="Owens et al., 2007"}} Owens, Keyse (2007). Differential Regulation of Map Kinase
Signalling by Dual-Specificity Protein Phosphatases Oncogene
- {{cite key="ref371" pmid="32310512" text="Guo et al., 2023"}} Guo, Rahimi, Tadi (2023).  Biochemistry, Ubiquitination
- {{cite key="ref372" doi="10.1021/cb9000348" pmid="19256548" text="Love et al., 2009"}} Love, Pandya, Spooner et al. (2009). Ubiquitin
C-Terminal Electrophiles Are Activity-Based Probes for Identification
and Mechanistic Study of Ubiquitin Conjugating Machinery ACS Chem. Biol.
- {{cite key="ref373" doi="10.1111/j.1469-7793.2001.00381.x" pmid="11454958" text="Alagem et al., 2001"}} Alagem, Dvir, Reuveny (2001). Mechanism
of Ba(2+)
Block of a Mouse Inwardly Rectifying K+ Channel: Differential Contribution
by Two Discrete Residues J. Physiol
- {{cite key="ref374" doi="10.1038/nchembio.2160" pmid="27571478" text="Ernst et al., 2016"}} Ernst, Krogager, Maywood et al. (2016). Genetic
Code Expansion in the Mouse Brain Nat. Chem.
Biol.
- {{cite key="ref375" doi="10.7554/eLife.25808" pmid="28534738" text="Klippenstein et al., 2017"}} Klippenstein, Hoppmann, Ye et al. (2017). Optocontrol of Glutamate Receptor Activity by Single
Side-Chain Photoisomerization eLife
- {{cite key="ref376" doi="10.1002/anie.201706876" pmid="28857389" text="Mousa et al., 2017"}} Mousa, Notis Dardashti, Metanis (2017). Selenium and Selenocysteine
in Protein Chemistry Angew. Chem., Int. Ed.
- {{cite key="ref377" doi="10.1152/physrev.00039.2013" pmid="24987004" text="Labunskyy et al., 2014"}} Labunskyy, Hatfield, Gladyshev (2014). Selenoproteins:
Molecular Pathways and Physiological Roles Physiol Rev.
- {{cite key="ref378" doi="10.1073/pnas.072603099" pmid="11929995" text="Kryukov et al., 2002"}} Kryukov, Kumar, Koc et al. (2002). Selenoprotein R Is a Zinc-Containing Stereo-Specific
Methionine Sulfoxide Reductase Proc. Natl.
Acad. Sci. U. S. A.
- {{cite key="ref379" doi="10.1371/journal.pbio.0030375" pmid="16262444" text="Kim et al., 2005"}} Kim, Gladyshev (2005). Different
Catalytic Mechanisms in
Mammalian Selenocysteine- and Cysteine-Containing Methionine-R-Sulfoxide
Reductases PLoS Biol.
- {{cite key="ref380" doi="10.1007/s00018-005-5160-x" pmid="16003488" text="Polgár et al., 2005"}} Polgár (2005). The Catalytic Triad of Serine Peptidases Cellular and molecular life sciences CMLS
- {{cite key="ref381" doi="10.1016/j.sbi.2017.10.013" pmid="29100108" text="Csizmok et al., 2018"}} Csizmok, Forman-Kay (2018). Complex
Regulatory Mechanisms Mediated
by the Interplay of Multiple Post-Translational Modifications Curr. Opin. Struct. Biol.
- {{cite key="ref382" doi="10.1021/cr000033x" pmid="12475199" text="Hedstrom et al., 2002"}} Hedstrom (2002). Serine Protease Mechanism and Specificity Chem. Rev.
- {{cite key="ref383" doi="10.1128/jb.161.1.219-222.1985" pmid="2981802" text="Thorbjarnardóttir et al., 1985"}} Thorbjarnardóttir, Dingermann, Rafnar et al. (1985). Leucine tRNA Family of Escherichia Coli: Nucleotide
Sequence of the SupP (Am) Suppressor Gene Journal
of bacteriology
- {{cite key="ref384" doi="10.1016/S1097-2765(03)00098-4" pmid="12718881" text="Lincecum et al., 2003"}} Lincecum, Tukalo, Yaremchuk et al. (2003). Structural and Mechanistic Basis of Pre-and
Posttransfer Editing by Leucyl-tRNA Synthetase Molecular Cell
- {{cite key="ref385" doi="10.1021/ja025879s" pmid="12071734" text="Mursinna et al., 2002"}} Mursinna, Martinis (2002). Rational Design to Block Amino Acid
Editing of a tRNA Synthetase J. Am. Chem. Soc.
- {{cite key="ref386" doi="10.1126/science.284.5416.977" pmid="10320381" text="Komeili et al., 1999"}} Komeili, O’Shea (1999). Roles of
Phosphorylation Sites in
Regulating Activity of the Transcription Factor Pho4 Science
- {{cite key="ref387" doi="10.1136/bmj.39391.713229.AD" pmid="18079549" text="Davies et al., 2007"}} Davies, Alton, Bush (2007). Cystic Fibrosis Bmj
- {{cite key="ref388" doi="10.1152/physrev.1999.79.1.S23" pmid="9922375" text="Sheppard et al., 1999"}} Sheppard, Welsh (1999). Structure and Function of the CFTR
Chloride Channel Physiol. Rev.
- {{cite key="ref389" doi="10.3389/fphys.2021.690247" pmid="34211404" text="Della et al., 2021"}} Della Sala, Prono, Hirsch et al. (2021). Role of Protein
Kinase A-Mediated Phosphorylation in CFTR Channel Activity Regulation Frontiers in Physiology
- {{cite key="ref390" doi="10.1006/bbrc.1995.1029" pmid="7529497" text="Dulhanty et al., 1995"}} Dulhanty, Chang, Riordan (1995). Mutation of Potential
Phosphorylation Sites in the Recombinant R Domain of the Cystic Fibrosis
Transmembrane Conductance Regulator Has Significant Effects on Domain
Conformation Biochemical and biophysical research
communications
- {{cite key="ref391" doi="10.1073/pnas.2007910117" pmid="32817533" text="Mihályi et al., 2020"}} Mihályi, Iordanov, Töröcsik et al. (2020). Simple Binding of Protein Kinase A Prior to Phosphorylation
Allows CFTR Anion Channels to Be Opened by Nucleotides Proc. Natl. Acad. Sci. U. S. A.
- {{cite key="ref392" doi="10.1016/j.jcf.2008.05.003" pmid="18818127" text="Moran et al., 2008"}} Moran, Zegarra-Moran (2008). On the Measurement
of the Functional
Properties of the CFTR Journal of Cystic Fibrosis
- {{cite key="ref393" doi="10.1016/j.bbamem.2009.03.015" pmid="19328185" text="Hegedűs et al., 2009"}} Hegedűs, Aleksandrov, Mengos et al. (2009). Role of Individual R Domain Phosphorylation
Sites in CFTR Regulation by Protein Kinase A Biochimica et Biophysica Acta (BBA)-Biomembranes
- {{cite key="ref394" doi="10.2217/epi.09.33" pmid="20495664" text="Ehrlich et al., 2009"}} Ehrlich (2009). DNA Hypomethylation in Cancer Cells Epigenomics
- {{cite key="ref395" doi="10.1101/gad.276568.115" pmid="27036965" text="Rasmussen et al., 2016"}} Rasmussen, Helin (2016). Role of Tet Enzymes in DNA Methylation,
Development, and Cancer Genes Dev.
- {{cite key="ref396" doi="10.2217/epi.15.39" pmid="25927341" text="Du et al., 2015"}} Du, Luu, Stirzaker et al. (2015). Methyl-CPG-Binding
Domain Proteins: Readers of the Epigenome Epigenomics
- {{cite key="ref397" doi="10.1186/1752-153X-7-44" pmid="23452343" text="Liao et al., 2013"}} Liao, Du, Meng et al. (2013). The Multiple Roles of Histidine in
Protein Interactions Chemistry Central Journal
- {{cite key="ref398" doi="10.1055/s-2006-942424" text="Lusic et al., 2006"}} Lusic, Deiters (2006). A New Photocaging Group
for Aromatic
N-Heterocycles Synthesis
- {{cite key="ref399" doi="10.1021/ja00835a046" pmid="1133363" text="Kalbag et al., 1975"}} Kalbag, Roeske (1975). Photolabile Protecting
Group for
Histidine J. Am. Chem. Soc.
- {{cite key="ref400" doi="10.1002/pro.2036" pmid="22294317" text="Biswas et al., 2012"}} Biswas, Houghton, Garneau-Tsodikova et al. (2012). The Structural Basis for Substrate Versatility of Chloramphenicol
Acetyltransferase CATI Protein Sci.
- {{cite key="ref401" doi="10.1016/j.bmcl.2006.02.034" pmid="16513347" text="Young et al., 2006"}} Young, Deiters (2006). Photochemical
Hammerhead Ribozyme
Activation Bioorg. Med. Chem. Lett.
- {{cite key="ref402" doi="10.1021/cb200057a" pmid="21545173" text="Takimoto et al., 2011"}} Takimoto, Dellas, Noel et al. (2011). Stereochemical
Basis for Engineered Pyrrolysyl-tRNA Synthetase and the Efficient
in Vivo Incorporation of Structurally Divergent Non-Native Amino Acids ACS Chem. Biol.
- {{cite key="ref403" doi="10.1126/science.2649980" pmid="2649980" text="Noren et al., 1989"}} Noren, Anthony-Cahill, Griffith et al. (1989). A General
Method for Site-Specific Incorporation of Unnatural Amino Acids into
Proteins Science
- {{cite key="ref404" doi="10.3389/fbioe.2020.00863" pmid="32793583" text="Wu et al., 2020"}} Wu, Wang, Qiao et al. (2020). Emerging Methods for Efficient and
Extensive Incorporation of Non-Canonical
Amino Acids Using Cell-Free Systems Front.
Bioeng. Biotechnol.
- {{cite key="ref405" doi="10.1110/ps.073355508" pmid="18359861" text="Woo et al., 2008"}} Woo, Howell, von Arnim (2008). Structure-Function
Studies on the
Active Site of the Coelenterazine-Dependent Luciferase from Renilla Protein Sci.
- {{cite key="ref406" doi="10.1038/s41929-022-00895-z" text="Schenkmayerova et al., 2023"}} Schenkmayerova, Toul, Pluskal et al. (2023). Catalytic
Mechanism for Renilla-Type Luciferases Nature
Catalysis
- {{cite key="ref407" doi="10.1110/ps.035436.108" pmid="18824507" text="Ekici et al., 2008"}} Ekici, Paetzel, Dalbey (2008). Unconventional
Serine
Proteases: Variations on the Catalytic Ser/His/Asp Triad Configuration Protein Sci.
- {{cite key="ref408" doi="10.1080/07391102.2013.800001" pmid="23768174" text="Rimmert et al., 2014"}} Rimmert, Sabet, Ackad et al. (2014). A 3D Structural
Model and Dynamics of Hepatitis C Virus NS3/4A Protease (Genotype
4a, Strain ED43) Suggest Conformational Instability of the Catalytic
Triad: Implications in Catalysis and Drug Resistivity J. Biomol Struct Dyn
- {{cite key="ref409" doi="10.1021/ol101408f" pmid="20687605" text="Duffy et al., 2010"}} Duffy, Dougherty (2010). Preparation
of Translationally Competent
tRNA by Direct Chemical Acylation Org. Lett.
- {{cite key="ref410" doi="10.1073/pnas.94.20.11025" pmid="9380753" text="England et al., 1997"}} England, Lester, Davidson et al. (1997). Site-Specific,
Photochemical Proteolysis Applied to Ion Channels in Vivo Proc. Natl. Acad. Sci. U. S. A.
- {{cite key="ref411" doi="10.1016/S0304-3835(02)00499-8" pmid="12536071" text="Steeg et al., 2003"}} Steeg, Palmieri, Ouatas et al. (2003). Histidine
Kinases and Histidine Phosphorylated Proteins in Mammalian Cell Biology Signal Transduction and Cancer. Cancer Letters
- {{cite key="ref412" doi="10.1016/j.jinorgbio.2021.111606" pmid="34555600" text="Mathis et al., 2021"}} Mathis, Barrios (2021). Histidine Phosphorylation
in Metalloprotein
Binding Sites Journal of Inorganic Biochemistry
- {{cite key="ref413" doi="10.1110/ps.035436.108" pmid="18824507" text="Ekici et al., 2008"}} Ekici, Paetzel, Dalbey (2008). Unconventional
Serine
Proteases: Variations on the Catalytic Ser/His/Asp Triad Configuration Protein Sci.
- {{cite key="ref414" doi="10.1021/acs.accounts.0c00292" pmid="32692149" text="Ellis-Davies et al., 2020"}} Ellis-Davies (2020). Useful Caged Compounds for Cell Physiology Acc. Chem. Res.
- {{cite key="ref415" doi="10.1021/acschemneuro.2c00492" pmid="36484374" text="Puppala et al., 2022"}} Puppala, Carrothers, Asad et al. (2022). Sensitized 1-Acyl-7-Nitroindolines
with Enhanced Two-Photon Cross Sections for Release of Neurotransmitters ACS Chem. Neurosci.
- {{cite key="ref416" doi="10.1021/jacs.7b06597" pmid="28976737" text="Mix et al., 2017"}} Mix, Lomax, Raines (2017). Cytosolic
Delivery
of Proteins by Bioreversible Esterification J. Am. Chem. Soc.
- {{cite key="ref417" doi="10.3390/ijms20092129" pmid="31052154" text="Hatlem et al., 2019"}} Hatlem, Trunk, Linke et al. (2019). Catching
a Spy: Using the Spycatcher-Spytag and Related Systems for Labeling
and Localizing Bacterial Proteins Int. J. Mol.
Sci.
- {{cite key="ref418" doi="10.3389/fbioe.2020.569191" pmid="33042970" text="Tan et al., 2020"}} Tan, Zheng, Xu et al. (2020). Efficient Selection Scheme for Incorporating
Noncanonical Amino Acids into Proteins in Saccharomyces Cerevisiae Front. Bioeng. Biotechnol
- {{cite key="ref419" doi="10.1007/s00018-005-5160-x" pmid="16003488" text="Polgar et al., 2005"}} Polgar (2005). The Catalytic Triad of Serine Peptidases Cell. Mol. Life Sci.
- {{cite key="ref420" doi="10.1021/cb500696t" pmid="25420233" text="Ung et al., 2015"}} Ung, Schlessinger (2015). Dfgmodel:
Predicting Protein Kinase
Structures in Inactive States for Structure-Based Discovery of Type-II
Inhibitors ACS Chem. Biol.
- {{cite key="ref421" doi="10.1021/bi00233a001" pmid="2029511" text="Valencia et al., 1991"}} Valencia, Chardin, Wittinghofer et al. (1991). The Ras Protein Family: Evolutionary Tree and Role
of Conserved Amino Acids Biochemistry
- {{cite key="ref422" doi="10.1007/82_2011_162" pmid="21818706" text="Pratilas et al., 2010"}} Pratilas, Xing, Solit (2010). Targeting Oncogenic
BRAF in Human Cancer Curr. Top Microbiol Immunol
- {{cite key="ref423" doi="10.1038/s41575-019-0245-4" pmid="32005945" text="Buscail et al., 2020"}} Buscail, Bournet, Cordelier (2020). Role of Oncogenic
Kras in the Diagnosis, Prognosis and Treatment of Pancreatic Cancer Nat. Rev. Gastroenterol Hepatol
- {{cite key="ref424" doi="10.1016/j.cbpa.2015.07.001" pmid="26196731" text="Chen et al., 2015"}} Chen, Cole (2015). Synthetic Approaches
to Protein Phosphorylation Curr. Opin Chem.
Biol.
- {{cite key="ref425" doi="10.1073/pnas.91.19.8960" pmid="8090753" text="Huang et al., 1994"}} Huang, Erikson (1994). Constitutive Activation of MEK1 by
Mutation of Serine Phosphorylation Sites Proc.
Natl. Acad. Sci. U. S. A.
- {{cite key="ref426" doi="10.1002/j.1460-2075.1994.tb06361.x" pmid="8131746" text="Zheng et al., 1994"}} Zheng, Guan (1994). Activation of MEK
Family Kinases
Requires Phosphorylation of Two Conserved Ser/Thr Residues EMBO J.
- {{cite key="ref427" doi="10.1038/nmeth.f.326" pmid="21191370" text="Toettcher et al., 2011"}} Toettcher, Voigt, Weiner et al. (2011). The Promise
of Optogenetics in Cell Biology: Interrogating Molecular Circuits
in Space and Time Nat. Methods
- {{cite key="ref428" doi="10.1002/9783527827626.ch36" text="Thorn-Seshold et al., 2022"}} Thorn-Seshold (2022). Photoswitchable Cytotoxins Molecular
Photoswitches
- {{cite key="ref429" doi="10.1021/cr300179f" pmid="23614556" text="Szymanski et al., 2013"}} Szymanski, Beierle, Kistemaker et al. (2013). Reversible Photocontrol of Biological
Systems by the Incorporation of Molecular Photoswitches Chem. Rev.
- {{cite key="ref430" doi="10.1021/jp108341a" pmid="21210694" text="Revilla-Lopez et al., 2011"}} Revilla-Lopez, Laurent, Perpete et al. (2011). Key Building
Block
of Photoresponsive Biomimetic Systems J. Phys.
Chem. B
- {{cite key="ref431" doi="10.1021/acs.accounts.5b00270" pmid="26415024" text="Dong et al., 2015"}} Dong, Babalhavaeji, Samanta et al. (2015). Red-Shifting
Azobenzene Photoswitches for in Vivo Use Acc.
Chem. Res.
- {{cite key="ref432" doi="10.1016/j.bmcl.2014.12.035" pmid="25563892" text="Padilla et al., 2015"}} Padilla, Young (2015). Photosensitive GFP Mutants Containing
an Azobenzene Unnatural Amino Acid Bioorg.
Med. Chem. Lett.
- {{cite key="ref433" doi="10.1016/j.chembiol.2019.11.001" pmid="31756329" text="Courtney et al., 2019"}} Courtney, Deiters (2019). Enzyme Allostery: Now Controllable
by Light Cell Chem. Biol.
- {{cite key="ref434" doi="10.1021/ja310323y" pmid="23236950" text="Bleger et al., 2012"}} Bleger, Schwarz, Brouwer et al. (2012). O-Fluoroazobenzenes
as Readily Synthesized Photoswitches Offering Nearly Quantitative
Two-Way Isomerization with Visible Light J.
Am. Chem. Soc.
- {{cite key="ref435" doi="10.1021/jacs.6b00484" pmid="26972671" text="Stricker et al., 2016"}} Stricker, Fritz, Peterlechner et al. (2016). Arylazopyrazoles as Light-Responsive
Molecular Switches in Cyclodextrin-Based Supramolecular Systems J. Am. Chem. Soc.
- {{cite key="ref436" doi="10.1021/jacs.6b11626" pmid="28009517" text="Calbo et al., 2017"}} Calbo, Weston, White et al. (2017). Tuning Azoheteroarene
Photoswitch
Performance through Heteroaryl Design J. Am.
Chem. Soc.
- {{cite key="ref437" doi="10.1002/cbic.200600495" pmid="17361978" text="Boulegue et al., 2007"}} Boulegue, Loweneck, Renner et al. (2007). Redox Potential
of Azobenzene as an Amino Acid Residue in Peptides ChemBioChem
- {{cite key="ref438" doi="10.1002/adfm.202011276" text="Israeli et al., 2021"}} Israeli, Strugach, Gelkop et al. (2021). Genetically Encoding Light-Responsive
Protein-Polymers Using Translation Machinery for the Multi-Site Incorporation
of Photo-Switchable Unnatural Amino Acids Adv.
Funct. Mater.
- {{cite key="ref439" doi="10.1002/bip.21327" pmid="20091871" text="MacEwan et al., 2010"}} MacEwan, Chilkoti (2010). Elastin-Like Polypeptides: Biomedical
Applications of Tunable Biopolymers Biopolymers
- {{cite key="ref440" doi="10.1002/pro.157" pmid="19533768" text="Christensen et al., 2009"}} Christensen, Amiram, Dagher et al. (2009). Fusion Order Controls
Expression Level and Activity of Elastin-Like Polypeptide Fusion Proteins Protein Sci.
- {{cite key="ref441" doi="10.1021/mz400227y" pmid="35581788" text="Seuring et al., 2013"}} Seuring, Agarwal (2013). Polymers with Upper
Critical Solution
Temperature in Aqueous Solution: Unexpected Properties from Known
Building Blocks ACS Macro Lett.
- {{cite key="ref442" doi="10.1016/j.addr.2022.114460" pmid="36030987" text="Gueta et al., 2022"}} Gueta, Amiram (2022). Expanding the Chemical
Repertoire
of Protein-Based Polymers for Drug-Delivery Applications Adv. Drug Deliv Rev.
- {{cite key="ref443" doi="10.1021/ar040091v" pmid="15966715" text="Woolley et al., 2005"}} Woolley (2005). Photocontrolling
Peptide Α Helices Acc. Chem. Res.
- {{cite key="ref444" doi="10.1021/acs.chemrev.0c00532" pmid="32794722" text="Li et al., 2020"}} Li, Chen, Zhang et al. (2020). Stapled Helical
Peptides Bearing Different Anchoring Residues Chem. Rev.
- {{cite key="ref445" doi="10.1038/s41570-021-00338-6" pmid="37117294" text="Bozovic et al., 2022"}} Bozovic, Jankovic, Hamm (2022). Using Azobenzene Photocontrol
to Set Proteins in Motion Nat. Rev. Chem.
- {{cite key="ref446" doi="10.1039/D2OB01656G" pmid="36300379" text="Yasuike et al., 2022"}} Yasuike, Kachi-Terajima, Karin et al. (2022). Modification
of Proteins with Azobenzene Crosslinkers
Using Reversible Covalent Bonds Org. Biomol
Chem.
- {{cite key="ref447" doi="10.1016/bs.mie.2019.04.006" pmid="31370927" text="Yasuike et al., 2019"}} Yasuike, Lu, Xia et al. (2019). Intramolecular
Cross-Linking of Proteins with Azobenzene-Based Cross-Linkers Methods Enzymol
- {{cite key="ref448" doi="10.1002/bip.22877" pmid="27178225" text="Fairlie et al., 2016"}} Fairlie, Dantas de Araujo (2016). Review Stapling Peptides Using Cysteine
Crosslinking Biopolymers
- {{cite key="ref449" doi="10.1002/anie.201303324" pmid="23775788" text="Nevola et al., 2013"}} Nevola, Martin-Quiros, Eckelt et al. (2013). Light-Regulated
Stapled Peptides to Inhibit Protein-Protein Interactions Involved
in Clathrin-Mediated Endocytosis Angew. Chem.,
Int. Ed.
- {{cite key="ref450" doi="10.1002/anie.201000909" pmid="20419720" text="Zhang et al., 2010"}} Zhang, Timm, Arndt et al. (2010). Photocontrol
of Coiled-Coil Proteins in Living Cells Angew.
Chem., Int. Ed.
- {{cite key="ref451" doi="10.1021/acs.bioconjchem.1c00461" pmid="34846126" text="Bird et al., 2021"}} Bird, Lemmel, Yu et al. (2021). Bioorthogonal
Chemistry and Its Applications Bioconjug Chem.
- {{cite key="ref452" doi="10.1021/cr400355w" pmid="24655057" text="Lang et al., 2014"}} Lang, Chin (2014). Cellular Incorporation of Unnatural
Amino Acids and Bioorthogonal Labeling of Proteins Chem. Rev.
- {{cite key="ref453" doi="10.1038/s43586-021-00028-z" pmid="34585143" text="Scinto et al., 2021"}} Scinto, Bilodeau, Hincapie et al. (2021). Bioorthogonal Chemistry Nat. Rev. Methods Primers
- {{cite key="ref454" doi="10.3390/ijms20102577" pmid="31130675" text="Syed et al., 2019"}} Syed, Palani, Clarke et al. (2019). Expanding
the Zebrafish Genetic Code through Site-Specific Introduction of Azido-Lysine,
Bicyclononyne-Lysine, and Diazirine-Lysine Int. J. Mol. Sci.
- {{cite key="ref455" doi="10.1002/cbic.201600537" pmid="27862817" text="Exner et al., 2017"}} Exner, Kuenzl, To et al. (2017). Design of S-Allylcysteine
in Situ Production and Incorporation Based on a Novel Pyrrolysyl-tRNA
Synthetase Variant ChemBioChem
- {{cite key="ref456" doi="10.1021/ja010726a" pmid="11686705" text="Yang et al., 2001"}} Yang, Drueckhammer (2001). Understanding
the Relative Acyl-Transfer
Reactivity of Oxoesters and Thioesters: Computational Analysis of
Transition State Delocalization Effects J.
Am. Chem. Soc.
- {{cite key="ref457" doi="10.1021/sb400082j" pmid="24350980" text="Jaitzig et al., 2014"}} Jaitzig, Li, Sussmuth et al. (2014). Reconstituted
Biosynthesis of the Nonribosomal Macrolactone Antibiotic Valinomycin
in Escherichia Coli ACS Synth. Biol.
- {{cite key="ref458" doi="10.1155/2019/7592851" pmid="31886309" text="Alghamdi et al., 2019"}} Alghamdi, Alasmari, Assiri et al. (2019). An Overview of the
Intrinsic Role of Citrullination in Autoimmune Disorders J. Immunol Res.
- {{cite key="ref459" doi="10.1021/cb500933j" pmid="25621824" text="Slade et al., 2015"}} Slade, Fang, Dreyton et al. (2015). Protein
Arginine Deiminase 2 Binds Calcium in an Ordered Fashion: Implications
for Inhibitor Design ACS Chem. Biol.
- {{cite key="ref460" doi="10.1021/bi200309e" pmid="21466234" text="Slack et al., 2011"}} Slack, Jones, Bhatia et al. (2011). Autodeimination
of Protein Arginine Deiminase 4 Alters
Protein-Protein Interactions but Not Activity Biochemistry
- {{cite key="ref461" doi="10.1002/art.27439" pmid="20201080" text="Andrade et al., 2010"}} Andrade, Darrah, Gucek et al. (2010). Autocitrullination of Human Peptidyl
Arginine Deiminase Type 4 Regulates Protein Citrullination During
Cell Activation Arthritis Rheum
- {{cite key="ref462" doi="10.1038/nchem.2573" pmid="27768095" text="Luo et al., 2016"}} Luo, Liu, Morihiro et al. (2016). Small-Molecule Control
of Protein Function through Staudinger Reduction Nat. Chem.
- {{cite key="ref463" doi="10.1021/jacs.2c11366" pmid="36662675" text="Brown et al., 2023"}} Brown, Wesalo, Tsang et al. (2023). Engineering
Small Molecule Switches of Protein Function in Zebrafish Embryos J. Am. Chem. Soc.
- {{cite key="ref464" doi="10.1002/cbic.201900464" pmid="31664790" text="Wesalo et al., 2020"}} Wesalo, Luo, Morihiro et al. (2020). Phosphine-Activated Lysine Analogues for Fast Chemical
Control of Protein Subcellular Localization and Protein Sumoylation ChemBioChem
- {{cite key="ref465" doi="10.1002/anie.201608009" pmid="27735133" text="Fan et al., 2016"}} Fan, Ge, Lin et al. (2016). Optimized Tetrazine
Derivatives for Rapid Bioorthogonal Decaging in Living Cells Angew. Chem., Int. Ed.
- {{cite key="ref466" doi="10.1021/acscentsci.8b00751" pmid="30693333" text="Zhao et al., 2019"}} Zhao, Liu, Lin et al. (2019). Bioorthogonal
Engineering
of Bacterial Effectors for Spatial-Temporal Modulation of Cell Signaling ACS Cent Sci.
- {{cite key="ref467" doi="10.1021/acscentsci.6b00024" pmid="27280167" text="Zhang et al., 2016"}} Zhang, Li, Xie et al. (2016). Bioorthogonal Chemical
Activation of Kinases in Living Systems ACS
Cent Sci.
